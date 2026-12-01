# misora.py PART 15/19 | ORIG L19951-L21436/26021 | SHA:0024fa1c3c60
# SYMS: L19951:MisoraApp._on_mtl_all_script_translate_all, L20144:MisoraApp._on_mtl_all_script_apply_all, L20223:MisoraApp.on_translate_current_box, L20271:MisoraApp._poll_mtl_queue, L20380:MisoraApp.on_batch_translate, L20387:MisoraApp.on_copy_ai_prompt, L20419:MisoraApp._show_paste_preview_and_apply, L20767:MisoraApp.on_paste_cross_box, L20781:MisoraApp.on_import_script, L20824:MisoraApp._get_xuat_index_roots, L20833:MisoraApp._refresh_xuat_index_async, L20892:MisoraApp._poll_xuat_index_queue, L20948:MisoraApp._get_or_build_xuat_index, L20959:MisoraApp.on_import_from_xuat, L20984:MisoraApp._get_xuat_archive_dir, L20991:MisoraApp._on_toggle_xuat_safety_backup, L21021:MisoraApp._on_xuat_cleanup_settings_dialog, L21036:MisoraApp._close_existing_xuat_cleanup_dialog, L21082:MisoraApp.on_clean_archive_xuat, L21112:MisoraApp.on_export_script, L21156:MisoraApp._get_word_wrap_params, L21162:MisoraApp.apply_auto_word_wrap, L21300:MisoraApp.on_open_auto_word_wrap, L21310:MisoraApp.on_clear_dialogue_skeleton, L21372:MisoraApp.on_register_unity3d_association

    def _on_mtl_all_script_translate_all(self) -> None:
        """Batch-translate all unlocked, non-empty boxes using bounded workers + finite pending backpressure (BUG-02)."""
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document to translate.")
            return
        eng = self.var_mtl_all_engine.get()

        if eng in self._MTL_DRAWER_PAID_ENGINES:
            uncached_count = 0
            for idx, box in enumerate(doc.boxes):
                if self.is_box_locked(idx) or self._is_mtl_empty_or_punct(box.clean_text):
                    continue
                if (eng, _hash_mtl_source(box.clean_text)) not in self._mtl_drawer_cache:
                    uncached_count += 1
            if uncached_count > 0:
                ok = messagebox.askyesno(
                    "Confirm Paid API Batch Call",
                    f"Translate All will call paid API '{eng}' for {uncached_count} uncached box(es).\n\nContinue?",
                    parent=self,
                )
                if not ok:
                    return

        self._cancel_mtl_all_batch()
        batch_cancel = threading.Event()
        self._mtl_all_batch_cancel = batch_cancel
        batch_gen = self._mtl_all_batch_gen

        file_p_str = str(self.current_file_path or "")
        doc_id = id(doc)
        xuat_cache = getattr(self, "xuat_entries", None)
        base_cfg = MTLConfig.from_dict(self.mtl_config.to_dict())
        base_cfg.active_engine = eng
        base_cfg.protect_tags = True

        tasks: List[Tuple[str, Tuple[Any, ...]]] = []
        for idx, box in enumerate(doc.boxes):
            b_uid = _get_box_uid(box)
            ctx = self._mtl_all_ctx_key(b_uid, eng)
            orig_text = box.clean_text
            if self.is_box_locked(idx):
                self._mtl_all_statuses[ctx] = "locked"
                continue
            if self._is_mtl_empty_or_punct(orig_text):
                self._mtl_all_statuses[ctx] = "empty"
                continue
            src_hash = _hash_mtl_source(orig_text)
            if (eng, src_hash) in self._mtl_drawer_cache:
                self._mtl_drawer_cache.move_to_end((eng, src_hash))
                self._mtl_all_results[ctx] = self._mtl_drawer_cache[(eng, src_hash)]
                self._mtl_all_statuses[ctx] = "ready"
                continue

            self._mtl_all_statuses[ctx] = "translating"
            self._mtl_drawer_req_seq += 1
            req_seq = self._mtl_drawer_req_seq
            self._mtl_all_req_seqs[(b_uid, eng)] = req_seq
            req_meta = (file_p_str, doc_id, b_uid, src_hash, req_seq, eng, "all_script", batch_gen)
            tasks.append((orig_text, req_meta))

        if tasks:
            self._mtl_batch_pending[batch_gen] = self._mtl_batch_pending.get(batch_gen, 0) + len(tasks)
            out_q = self._mtl_drawer_queue
            use_monkeypatched_async = translate_async is not _ORIG_TRANSLATE_ASYNC
            pending_sem = threading.Semaphore(8)  # Finite pending-work bound (never 100s of queued Futures)
            worker_local = threading.local()

            def _run_one(orig_text: str, req_meta: Tuple[Any, ...]) -> None:
                try:
                    if batch_cancel.is_set():
                        return
                    count = getattr(worker_local, "count", 0)
                    delay = float(getattr(base_cfg, "rate_limit_delay", 0.0) or 0.0)
                    if count > 0 and delay > 0.0:
                        if batch_cancel.wait(delay):
                            return
                    worker_local.count = count + 1
                    if use_monkeypatched_async:
                        t = translate_async(
                            orig_text,
                            base_cfg,
                            out_queue=out_q,
                            metadata=req_meta,
                            xuat_cache=xuat_cache,
                        )
                        if isinstance(t, threading.Thread) and t.is_alive():
                            t.join()
                    else:
                        try:
                            engine = MTLEngine(base_cfg)
                            res = engine.translate(orig_text, config=base_cfg, xuat_cache=xuat_cache)
                            if not batch_cancel.is_set():
                                out_q.put(("success", req_meta, res))
                        except Exception as exc:
                            if not batch_cancel.is_set():
                                out_q.put(("error", req_meta, str(exc)))
                finally:
                    pending_sem.release()

            class _DaemonMTLPool:
                """Lightweight daemon-thread worker pool replacing ThreadPoolExecutor (MAP-004)."""

                def __init__(self, max_workers: int, cancel_ev: threading.Event):
                    self._q: queue.Queue = queue.Queue(maxsize=max_workers * 4)
                    self._batch_cancel = cancel_ev
                    self._shutdown_ev = threading.Event()
                    self._cancel_ev = threading.Event()
                    self._workers: List[threading.Thread] = []
                    for i in range(max_workers):
                        t = threading.Thread(
                            target=self._worker_loop,
                            name=f"MisoraMTLAll-{i}",
                            daemon=True,
                        )
                        t.start()
                        self._workers.append(t)

                def _worker_loop(self) -> None:
                    while not self._cancel_ev.is_set():
                        if self._shutdown_ev.is_set() and self._q.empty():
                            break
                        try:
                            fn, args = self._q.get(timeout=0.05)
                        except queue.Empty:
                            if self._shutdown_ev.is_set():
                                break
                            continue
                        if self._cancel_ev.is_set():
                            break
                        try:
                            fn(*args)
                        except Exception:
                            pass

                def submit(self, fn: Any, *args: Any) -> None:
                    if self._shutdown_ev.is_set() or self._cancel_ev.is_set():
                        raise RuntimeError("Pool is shut down")
                    while not self._shutdown_ev.is_set() and not self._cancel_ev.is_set():
                        try:
                            self._q.put((fn, args), timeout=0.05)
                            return
                        except queue.Full:
                            continue
                    raise RuntimeError("Pool is shut down")

                def shutdown(self, wait: bool = False, cancel_futures: bool = False) -> None:
                    self._shutdown_ev.set()
                    if cancel_futures:
                        self._cancel_ev.set()
                        while not self._q.empty():
                            try:
                                self._q.get_nowait()
                            except queue.Empty:
                                break
                    if wait:
                        for t in self._workers:
                            if t.is_alive():
                                t.join(timeout=1.0)

            executor = _DaemonMTLPool(max_workers=3, cancel_ev=batch_cancel)
            self._mtl_all_executor = executor  # type: ignore[assignment]

            def _dispatch_loop() -> None:
                try:
                    for orig_text, req_meta in tasks:
                        if batch_cancel.is_set():
                            break
                        while not pending_sem.acquire(timeout=0.05):
                            if batch_cancel.is_set():
                                return
                        if batch_cancel.is_set():
                            pending_sem.release()
                            break
                        try:
                            executor.submit(_run_one, orig_text, req_meta)
                        except RuntimeError:
                            pending_sem.release()
                            break
                finally:
                    try:
                        executor.shutdown(wait=False, cancel_futures=batch_cancel.is_set())
                    except Exception:
                        pass
                    if getattr(self, "_mtl_all_executor", None) is executor:
                        self._mtl_all_executor = None

            threading.Thread(target=_dispatch_loop, name="MisoraMTLDispatcher", daemon=True).start()
            if self._mtl_drawer_poll_id is None and self.winfo_exists():
                self._mtl_drawer_poll_id = self.after(50, self._poll_mtl_drawer_queue)

        self._refresh_mtl_all_script_view(preserve_scroll=True)

    def _on_mtl_all_script_apply_all(self) -> int:
        """Apply all ready/edited translations to unlocked boxes in one Undo batch."""
        self._flush_quick_edit_session(sync_from_widget=False)
        self._flush_mtl_all_scratchpad()
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document first.")
            return 0
        eng = self.var_mtl_all_engine.get()

        candidates: List[Tuple[Any, str]] = []
        for idx, box in enumerate(doc.boxes):
            if self.is_box_locked(idx):
                continue
            b_uid = _get_box_uid(box)
            ctx = self._mtl_all_ctx_key(b_uid, eng)
            st = self._mtl_all_statuses.get(ctx)
            if st in ("locked", "translating", "error"):
                continue
            tr_text = self._mtl_all_results.get(ctx)
            if tr_text is None:
                src_hash = _hash_mtl_source(box.clean_text)
                if (eng, src_hash) in self._mtl_drawer_cache:
                    tr_text = self._mtl_drawer_cache[(eng, src_hash)]
            if tr_text is None or tr_text == "":
                continue
            candidates.append((b_uid, tr_text))

        if not candidates:
            self.show_toast("No ready translations to apply.")
            return 0

        applied_count = 0
        self.undo_journal.begin_batch("MTL Apply All")
        try:
            for b_uid, new_text in candidates:
                found = self._find_box_index_by_uid(b_uid)
                if found is None:
                    continue
                b_idx, old_box = found
                if self.is_box_locked(b_idx):
                    continue
                old_sp = old_box.speaker
                old_tx = old_box.clean_text
                old_segs = [s.text for s in old_box.segs]
                try:
                    doc.inject_box(b_idx, old_sp, new_text)
                except Exception as exc:
                    self.logger.exception(f"MTL Apply All failed for box {b_idx}:", exc)
                    continue
                new_segs = [s.text for s in doc.boxes[b_idx].segs]
                self.undo_journal.record(
                    BoxEditDelta(
                        box_index=b_idx,
                        old_speaker=old_sp,
                        new_speaker=old_sp,
                        old_text=old_tx,
                        new_text=new_text,
                        file_path=str(self.current_file_path) if self.current_file_path else "",
                        box_uid=b_uid,
                        source="mtl",
                        old_seg_texts=old_segs,
                        new_seg_texts=new_segs,
                    )
                )
                self._modified_boxes.add(b_idx)
                applied_count += 1
        finally:
            self.undo_journal.end_batch()

        if applied_count > 0:
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()
            self.show_toast(f"✓ Applied {eng} translations to {applied_count} box(es)")
        else:
            self.show_toast("No translations were applied.")
        return applied_count

    def on_translate_current_box(self) -> None:
        """Translate the dialogue in the active box using configured active engine (F8 / Rule 15 / BUG-27)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        b_idx = self.current_box_idx
        if b_idx < 0 or b_idx >= len(self.current_doc.boxes):
            return
        if self.is_box_locked(b_idx):
            self.show_toast(f"🔒 Box {b_idx + 1} is locked against translation edits.")
            return
        box = self.current_doc.boxes[b_idx]
        orig_text = box.clean_text.strip()
        if not orig_text:
            self.show_toast("Current box has no text to translate")
            return

        engine_name = self.mtl_config.active_engine
        self.show_toast(f"Translating Box {b_idx + 1} with {engine_name}...")
        self.lbl_status.config(text=f"Translating Box {b_idx + 1} with {engine_name}...")

        b_uid = _get_box_uid(box)
        doc_id = id(self.current_doc)
        file_path_str = str(self.current_file_path or "")
        src_hash = _hash_mtl_source(orig_text)
        self._mtl_request_seq += 1
        req_seq = self._mtl_request_seq
        req_meta = (file_path_str, doc_id, b_uid, src_hash, req_seq)

        mtl_q = self._mtl_queue

        def on_success(result: str):
            mtl_q.put(("box_success", req_meta, result, engine_name))

        def on_error(err: str):
            mtl_q.put(("box_error", req_meta, str(err), engine_name))

        self._mtl_pending = getattr(self, "_mtl_pending", 0) + 1
        translate_async(
            orig_text,
            self.mtl_config,
            on_success=on_success,
            on_error=on_error,
            xuat_cache=getattr(self, "xuat_entries", None),
        )
        if getattr(self, "_mtl_poll_job", None) is None and self.winfo_exists():
            self._mtl_poll_job = self.after(50, self._poll_mtl_queue)

    def _poll_mtl_queue(self) -> None:
        """Poll queued machine translation results on the main UI thread (Rule 15 / BUG-27 / BONUS-03)."""
        self._mtl_poll_job = None
        if not self.winfo_exists() or getattr(self, "_destroyed", False):
            return

        try:
            while True:
                msg = self._mtl_queue.get_nowait()
                self._mtl_pending = max(0, getattr(self, "_mtl_pending", 0) - 1)
                kind = msg[0]
                if kind in ("box_success", "success"):
                    if kind == "box_success":
                        _, req_meta, result, engine_name = msg
                    else:
                        _, req_meta, result = msg
                        engine_name = self.mtl_config.active_engine
                    file_path_str, doc_id, b_uid, src_hash, req_seq = req_meta

                    # Identity guard 1: Verify active document has not changed
                    if not self.current_doc or id(self.current_doc) != doc_id:
                        self.logger.info("MTL", f"Discarded stale MTL result for doc_id {doc_id} (active doc switched)")
                        continue
                    if str(self.current_file_path or "") != file_path_str:
                        self.logger.info("MTL", f"Discarded stale MTL result for path {file_path_str} (path changed)")
                        continue

                    # Identity guard 2: Re-resolve target box by box_uid
                    found_idx = None
                    if b_uid is not None:
                        for idx, b in enumerate(self.current_doc.boxes):
                            if _get_box_uid(b) == b_uid:
                                found_idx = idx
                                break
                    if found_idx is None:
                        self.logger.info("MTL", f"Discarded stale MTL result: box_uid {b_uid} not found in document")
                        continue

                    # Identity guard 3: Re-verify source text has not changed in flight
                    target_box = self.current_doc.boxes[found_idx]
                    curr_hash = _hash_mtl_source(target_box.clean_text)
                    if curr_hash != src_hash:
                        self.logger.info("MTL", f"Discarded stale MTL result: source text for box {found_idx + 1} changed in flight")
                        continue

                    # Identity guard 4: Re-verify box is not locked against edits
                    if self.is_box_locked(found_idx):
                        self.logger.info("MTL", f"Discarded MTL result: box {found_idx + 1} is locked")
                        continue

                    # Identity guard 5: Re-verify monotonic request sequence
                    latest_seq = self._latest_applied_mtl_seq.get(b_uid, 0)
                    if req_seq < latest_seq:
                        self.logger.info("MTL", f"Discarded superseded MTL seq {req_seq} < {latest_seq} for box {b_uid}")
                        continue
                    self._latest_applied_mtl_seq[b_uid] = req_seq

                    # Mutate AST first (S07 / BUG-13 mutate-before-undo)
                    self._flush_quick_edit_session(sync_from_widget=False)
                    old_speaker = target_box.speaker
                    old_text = target_box.clean_text
                    old_segs = [s.text for s in target_box.segs]
                    self.current_doc.inject_box(found_idx, old_speaker, result)
                    new_box = self.current_doc.boxes[found_idx]
                    new_segs = [s.text for s in new_box.segs]

                    self.undo_journal.record(
                        BoxEditDelta(
                            box_index=found_idx,
                            old_speaker=old_speaker,
                            new_speaker=old_speaker,
                            old_text=old_text,
                            new_text=result,
                            file_path=str(self.current_file_path) if self.current_file_path else "",
                            box_uid=b_uid,
                            source="mtl",
                            old_seg_texts=old_segs,
                            new_seg_texts=new_segs,
                        )
                    )
                    self._modified_boxes.add(found_idx)
                    self._mark_document_dirty(self.current_file_path)
                    self._dirty_state_changed()
                    self._update_views()
                    self.show_toast(f"✓ Translated Box {found_idx + 1} via {engine_name}")
                    self.lbl_status.config(text=f"Box {found_idx + 1} translated via {engine_name}")

                elif kind in ("box_error", "error"):
                    if kind == "box_error":
                        _, req_meta, err_str, engine_name = msg
                    else:
                        _, req_meta, err_str = msg
                        engine_name = self.mtl_config.active_engine
                    file_path_str, doc_id, b_uid, src_hash, req_seq = req_meta
                    if self.current_doc and id(self.current_doc) == doc_id:
                        self.logger.error("MTL", f"Translation failed via {engine_name}: {err_str}")
                        self.show_toast(f"❌ Translation failed: {err_str}")
                        self.lbl_status.config(text=f"Translation failed: {err_str}")

        except queue.Empty:
            pass
        finally:
            if (
                (getattr(self, "_mtl_pending", 0) > 0 or not self._mtl_queue.empty())
                and self.winfo_exists()
                and not getattr(self, "_destroyed", False)
            ):
                self._mtl_poll_job = self.after(50, self._poll_mtl_queue)

    def on_batch_translate(self) -> None:
        """Open automated batch translation dialog."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return
        BatchTranslateDialog(self)

    def on_copy_ai_prompt(self) -> None:
        """Export active story in CSIF format with AI system rules and delimiters (Part C.5)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return

        self._commit_widget_edit()
        lines: List[str] = []
        if getattr(self.mtl_config, "ai_prompt_include_header", True):
            hdr = getattr(self.mtl_config, "llm_system_prompt", "").strip()
            if hdr:
                lines.append(hdr)
                lines.append("")
            lines.append("=" * 60)
            lines.append("TRANSLATION INSTRUCTIONS & RULES:")
            lines.append("1. Maintain character personalities, tone, and visual novel style.")
            lines.append("2. Strictly preserve all CSIF headers: @@Speaker and @@_ (narration).")
            lines.append("3. Strictly preserve NGUI tags: [b], [i], [u], [s], [sub], [sup], [c]...[/c], [rub:ruby]base[/rub], [-]")
            lines.append("4. Strictly preserve tokens: {playername}, {0}, and line breaks.")
            lines.append("5. Output ONLY the translated story blocks in CSIF format.")
            lines.append("=" * 60)
            lines.append("")

        csif_body = serialize(self.current_doc, scope="all", include_metadata="auto")
        lines.append(csif_body)

        full_prompt = "\n".join(lines)
        self.safe_clipboard_set(full_prompt)
        box_count = len(self.current_doc.boxes)
        self.show_toast(f"📋 Copied AI prompt for {box_count} boxes (CSIF)")
        self.lbl_status.config(text=f"Copied AI prompt ({box_count} boxes in CSIF) to clipboard")

    def _show_paste_preview_and_apply(
        self,
        script_text: str,
        source_label: str = "Script Paste",
        confirm: bool = True,
        auto_word_wrap: bool = False,
    ) -> bool:
        """Unified method to parse, preview, and atomically apply script content to the open document (Phase 4 / Phase 5)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return False

        if not script_text or not script_text.strip():
            messagebox.showwarning("Empty Script", "The provided script text contains no readable content.")
            return False

        result = parse(script_text)

        # Route @@! metadata-only payloads to Box 0 (AGENTS.md Rule 20 D4)
        if not result.blocks and not result.metadata.is_empty():
            self._commit_widget_edit()
            old_meta = self.current_doc.get_metadata()
            saved_records = copy.deepcopy(self.current_doc.records)
            saved_removed = set(self.current_doc.removed_records)
            self.undo_journal.begin_batch("Paste Metadata (Box 0)", file_path=self.current_file_path)
            with self.undo_journal._lock:
                batch_start_len = len(self.undo_journal._batch.deltas) if self.undo_journal._batch else 0
            try:
                self.current_doc.set_metadata(
                    title=result.metadata.title,
                    subtitle=result.metadata.subtitle,
                    summary=result.metadata.summary,
                )
                post_meta = self.current_doc.get_metadata()
                if post_meta == old_meta:
                    self.current_doc.records = saved_records
                    self.current_doc.removed_records = saved_removed
                    self.current_doc._rebuild_boxes()
                    self.show_toast("Metadata unchanged")
                    return False
                self.undo_journal.record(
                    MetadataDelta(
                        file_path=str(self.current_file_path or ""),
                        old_title=old_meta.get("title", ""),
                        old_subtitle=old_meta.get("subtitle", ""),
                        old_summary=old_meta.get("summary", ""),
                        new_title=post_meta.get("title", ""),
                        new_subtitle=post_meta.get("subtitle", ""),
                        new_summary=post_meta.get("summary", ""),
                    )
                )
            except Exception as ex:
                self.current_doc.records = saved_records
                self.current_doc.removed_records = saved_removed
                self.current_doc._rebuild_boxes()
                with self.undo_journal._lock:
                    if self.undo_journal._batch is not None:
                        del self.undo_journal._batch.deltas[batch_start_len:]
                self.logger.exception("Failed applying metadata paste:", ex)
                self.set_status(f"Failed applying metadata paste: {ex}", is_error=True)
                messagebox.showerror("Paste Failed", f"Failed to apply metadata:\n{ex}")
                return False
            finally:
                self.undo_journal.end_batch()
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()
            self.show_toast("✓ Metadata applied to Box 0")
            return True

        if not result.blocks:
            messagebox.showwarning("No Dialogue Found", "No valid dialogue blocks found in script.")
            return False

        total_boxes = len(self.current_doc.boxes)
        if result.is_sparse:
            targets = []
            for blk in result.blocks:
                if blk.index is None or not (1 <= blk.index <= total_boxes):
                    raise IndexError(f"Sparse index #{blk.index} is out of range. Document has {total_boxes} boxes.")
                targets.append((blk.index - 1, blk))
            count = len(targets)
            start_idx = 0
        else:
            start_idx = max(0, self.current_box_idx)
            if start_idx >= total_boxes:
                start_idx = 0
            count = min(len(result.blocks), total_boxes - start_idx)
            if count <= 0:
                messagebox.showwarning("Target Full", "No remaining boxes available to paste into.")
                return False
            targets = [(start_idx + k, result.blocks[k]) for k in range(count)]

        apply_speakers = any(
            bool(b.speaker.strip())
            or (result.format == "csif" and b.is_narration and bool(b.raw_header))
            for _, b in targets
        )
        apply_meta = not result.metadata.is_empty()
        wrap_enabled = bool(auto_word_wrap)

        if confirm:
            # Headless / mocked test compatibility check
            if messagebox.askyesno.__module__ != "tkinter.messagebox" or getattr(self, "_test_bypass_dialogs", False):
                preview_lines = []
                for i in range(min(len(targets), 3)):
                    t_idx, blk = targets[i]
                    target_box_num = t_idx + 1
                    snippet = " ".join(blk.text.splitlines())[:50]
                    preview_lines.append(f"  Box {target_box_num} [{blk.speaker or 'Narration'}]: {snippet}")
                if len(targets) > 3:
                    preview_lines.append(f"  ... and {len(targets) - 3} more boxes")
                if result.is_sparse:
                    target_desc = ", ".join(f"Box {t_idx + 1}" for t_idx, _ in targets)
                    prompt = (
                        f"Detected {len(result.blocks)} blocks ({result.format}).\n\n"
                        f"Target boxes: {target_desc} (sparse, of {total_boxes}).\n\n"
                        f"Preview:\n" + "\n".join(preview_lines) + "\n\n"
                        "Apply this script across these boxes?"
                    )
                else:
                    prompt = (
                        f"Detected {len(result.blocks)} blocks ({result.format}).\n\n"
                        f"Target range: Box {start_idx + 1} to Box {start_idx + count} (of {total_boxes}).\n\n"
                        f"Preview:\n" + "\n".join(preview_lines) + "\n\n"
                    )
                    if len(result.blocks) > count:
                        prompt += f"Note: {len(result.blocks) - count} excess blocks will be ignored.\n\n"
                    prompt += "Apply this script across these boxes?"
                if not messagebox.askyesno("Paste Across Boxes", prompt, parent=self):
                    return False
            else:
                dlg = ScriptPastePreviewDialog(self, result, start_idx if not result.is_sparse else 0, source_label=source_label)
                self.wait_window(dlg)
                if not dlg.confirmed:
                    return False
                apply_speakers = dlg.apply_speakers
                apply_meta = dlg.apply_metadata
                wrap_enabled = bool(getattr(dlg, "auto_word_wrap", False))

        # Atomic commit via batch undo
        self._commit_widget_edit()
        locked_set = {
            idx for idx in range(total_boxes) if self.is_box_locked(idx)
        }
        skipped_locked = 0
        still_over_3 = 0

        effective_result = result
        effective_targets = targets
        if wrap_enabled:
            measure_fn, safe_w = self._get_word_wrap_params()
            wrapped_blocks: List[DialogueBlock] = []
            for blk in result.blocks:
                w_res = wrap_text(blk.text, measure_fn, safe_w, reflow_existing_breaks=False)
                wrapped_blocks.append(
                    DialogueBlock(
                        speaker=blk.speaker,
                        text=w_res.wrapped_text,
                        is_narration=blk.is_narration,
                        index=blk.index,
                        raw_header=blk.raw_header,
                    )
                )
            effective_result = ParseResult(
                blocks=wrapped_blocks,
                metadata=result.metadata,
                is_sparse=result.is_sparse,
                format=result.format,
                warnings=list(result.warnings),
            )
            if result.is_sparse:
                effective_targets = [
                    (blk.index - 1, blk) for blk in wrapped_blocks if blk.index is not None
                ]
            else:
                effective_targets = [(start_idx + k, wrapped_blocks[k]) for k in range(count)]

        old_meta = self.current_doc.get_metadata()
        pre_box_count = len(self.current_doc.boxes)
        saved_records = copy.deepcopy(self.current_doc.records)
        saved_removed = set(self.current_doc.removed_records)
        saved_locked_uids = set(getattr(self, "_locked_box_uids", set()))
        saved_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))
        saved_box_idx = self.current_box_idx
        saved_is_box0 = getattr(self, "is_box0_active", False)
        new_box_idx = saved_box_idx

        target_snapshots = []
        for b_idx, new_blk in effective_targets:
            if b_idx in locked_set:
                skipped_locked += 1
                continue
            old_box = self.current_doc.boxes[b_idx]
            old_uid = _get_box_uid(old_box)
            old_seg_texts = [game_to_xuat(s.text) for s in old_box.segs] if len(old_box.segs) > 1 else None
            if wrap_enabled and self._measure_dialogue_metrics(new_blk.text)["has_line_overflow"]:
                still_over_3 += 1
            target_snapshots.append(
                (b_idx, old_uid, old_box.speaker, old_box.clean_text, old_seg_texts, len(old_box.segs), new_blk)
            )

        self.undo_journal.begin_batch(f"Apply Script ({source_label})", file_path=self.current_file_path)
        with self.undo_journal._lock:
            batch_start_len = len(self.undo_journal._batch.deltas) if self.undo_journal._batch else 0
        applied_count = 0
        meta_applied = False
        has_changes = False
        try:
            applied_count = apply_to_document(
                self.current_doc,
                effective_result,
                mode="replace",
                overflow="ignore",
                start_box_index=start_idx if not effective_result.is_sparse else 0,
                apply_speakers=apply_speakers,
                apply_metadata=apply_meta,
                locked_indices=locked_set,
            )

            post_meta = self.current_doc.get_metadata()
            meta_applied = bool(apply_meta and not effective_result.metadata.is_empty() and post_meta != old_meta)

            resolved_targets = []
            merged = (len(self.current_doc.boxes) != pre_box_count)
            for b_idx, old_uid, old_sp, old_tx, old_seg_texts, orig_seg_count, _new_blk in target_snapshots:
                updated_idx = None
                updated_box = None
                if old_uid is not None:
                    for cur_i, cur_b in enumerate(self.current_doc.boxes):
                        if _get_box_uid(cur_b) == old_uid:
                            updated_idx = cur_i
                            updated_box = cur_b
                            break
                if updated_box is None and not merged and 0 <= b_idx < len(self.current_doc.boxes):
                    updated_idx = b_idx
                    updated_box = self.current_doc.boxes[b_idx]
                if updated_box is None or len(updated_box.segs) != orig_seg_count:
                    merged = True
                    break
                resolved_targets.append((updated_idx, old_uid, old_sp, old_tx, old_seg_texts, updated_box))

            pending_deltas: List[Any] = []
            mutated_box_uids: List[Tuple[int, Optional[int]]] = []
            if merged:
                new_box_idx = max(0, min(saved_box_idx, len(self.current_doc.boxes) - 1)) if self.current_doc.boxes else 0
                pending_deltas.append(
                    DocumentRecordsDelta(
                        file_path=str(self.current_file_path or ""),
                        old_records=saved_records,
                        new_records=copy.deepcopy(self.current_doc.records),
                        old_removed_records=saved_removed,
                        new_removed_records=set(self.current_doc.removed_records),
                        old_box_idx=saved_box_idx,
                        new_box_idx=new_box_idx,
                        old_is_box0=saved_is_box0,
                        new_is_box0=saved_is_box0,
                        old_locked_uids=saved_locked_uids,
                        new_locked_uids=set(getattr(self, "_locked_box_uids", saved_locked_uids)),
                        old_jp_by_uid=saved_jp_by_uid,
                        new_jp_by_uid=dict(getattr(self, "_original_jp_by_uid", saved_jp_by_uid)),
                    )
                )
                for _b_idx, old_uid, _osp, _otx, _osegs, _osc, _nblk in target_snapshots:
                    if old_uid is None:
                        continue
                    for cur_i, cur_b in enumerate(self.current_doc.boxes):
                        if any(getattr(s.record, "uid", None) == old_uid for s in cur_b.segs):
                            mutated_box_uids.append((cur_i, _get_box_uid(cur_b)))
                            break
            else:
                if meta_applied:
                    pending_deltas.append(
                        MetadataDelta(
                            file_path=str(self.current_file_path or ""),
                            old_title=old_meta.get("title", ""),
                            old_subtitle=old_meta.get("subtitle", ""),
                            old_summary=old_meta.get("summary", ""),
                            new_title=post_meta.get("title", ""),
                            new_subtitle=post_meta.get("subtitle", ""),
                            new_summary=post_meta.get("summary", ""),
                        )
                    )
                for updated_idx, old_uid, old_sp, old_tx, old_seg_texts, updated_box in resolved_targets:
                    new_sp = updated_box.speaker
                    new_tx = updated_box.clean_text
                    new_seg_texts = [game_to_xuat(s.text) for s in updated_box.segs] if len(updated_box.segs) > 1 else None
                    if new_sp == old_sp and new_tx == old_tx and new_seg_texts == old_seg_texts:
                        continue
                    pending_deltas.append(
                        BoxEditDelta(
                            box_index=updated_idx,
                            old_speaker=old_sp,
                            new_speaker=new_sp,
                            old_text=old_tx,
                            new_text=new_tx,
                            file_path=str(self.current_file_path or ""),
                            box_uid=old_uid,
                            old_seg_texts=old_seg_texts,
                            new_seg_texts=new_seg_texts,
                            source="paste_script",
                        )
                    )
                    mutated_box_uids.append((updated_idx, _get_box_uid(updated_box)))

            for d_obj in pending_deltas:
                self.undo_journal.record(d_obj)

            has_changes = bool(pending_deltas)
            if mutated_box_uids:
                if not hasattr(self, "_modified_box_uids"):
                    self._modified_box_uids = set()
                for m_idx, m_uid in mutated_box_uids:
                    self._modified_boxes.add(m_idx)
                    if m_uid is not None:
                        self._modified_box_uids.add(m_uid)
            if merged:
                self.current_box_idx = new_box_idx
                if hasattr(self, "_resync_box_indices_from_uids"):
                    self._resync_box_indices_from_uids()
        except Exception as ex:
            self.current_doc.records = saved_records
            self.current_doc.removed_records = saved_removed
            self.current_doc._rebuild_boxes()
            with self.undo_journal._lock:
                if self.undo_journal._batch is not None:
                    del self.undo_journal._batch.deltas[batch_start_len:]
            self.logger.exception("Failed applying script paste:", ex)
            self.set_status(f"Failed applying script paste: {ex}", is_error=True)
            messagebox.showerror("Paste Failed", f"Failed to apply script:\n{ex}")
            return False
        finally:
            self.undo_journal.end_batch()

        if applied_count > 0 or meta_applied:
            if has_changes:
                self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()
        msg = f"✓ Applied script across {applied_count} boxes"
        if skipped_locked > 0:
            msg += f" ({skipped_locked} locked boxes preserved)"
        if wrap_enabled:
            msg += f" | {still_over_3} still >3 lines"
        self.show_toast(msg)
        self.lbl_status.config(text=f"Applied {source_label} across {applied_count} boxes.")
        return True

    def on_paste_cross_box(self, confirm: bool = True) -> None:
        """Apply multi-box translation from clipboard using CSIF codec with mode='replace' (Part C.3 / Phase 4)."""
        self._flush_quick_edit_session()
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return

        clip = self.safe_clipboard_get()
        if not clip.strip():
            messagebox.showwarning("Clipboard Empty", "Clipboard does not contain any readable text.")
            return

        self._show_paste_preview_and_apply(clip, source_label="Clipboard Paste", confirm=confirm)

    def on_import_script(self, file_path: Optional[Union[str, Path]] = None, confirm: bool = True) -> None:
        """Import script from a file (CSIF / Text) and apply it via preview dialog (Ctrl+Shift+I)."""
        self._flush_quick_edit_session()
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return

        if not file_path:
            file_types = [
                ("CSIF / Text Files", "*.txt;*.csif;*.md"),
                ("Text Files (*.txt)", "*.txt"),
                ("CSIF Files (*.csif)", "*.csif"),
                ("All Files (*.*)", "*.*"),
            ]
            selected = filedialog.askopenfilename(
                title="Import Script (CSIF / Text)",
                filetypes=file_types,
                parent=self,
            )
            if not selected:
                return
            target_file = Path(selected)
        else:
            target_file = Path(file_path)

        if not target_file.is_file():
            messagebox.showerror("File Not Found", f"Cannot find import file:\n{target_file}", parent=self)
            return

        try:
            decoded = read_text_file_strictly(target_file)
            content = decoded.text
        except UnicodeDecodeError as exc:
            self.logger.exception("Failed to decode import file:", exc)
            messagebox.showerror("Import Failed", f"Could not decode script file:\n{exc}", parent=self)
            return
        except Exception as exc:
            self.logger.exception("Failed to read import file:", exc)
            messagebox.showerror("Import Failed", f"Could not read script file:\n{exc}", parent=self)
            return

        self._show_paste_preview_and_apply(content, source_label=f"Import ({target_file.name})", confirm=confirm)

    def _get_xuat_index_roots(self) -> List[Path]:
        """Collect candidate roots for strict BepInEx\\Translation\\en\\Text XUAT indexing."""
        roots: List[Path] = []
        if getattr(self, "xuat_search_roots", None):
            roots.extend(self.xuat_search_roots)
        elif getattr(self, "project_folder", None):
            roots.append(self.project_folder)
        return resolve_xuat_text_roots(roots)

    def _refresh_xuat_index_async(
        self,
        on_ready: Optional[Callable[[Optional[XuatIndex], Optional[str]], None]] = None,
        show_progress: bool = True,
    ) -> int:
        """Start background XUAT dictionary indexing and report via unified progress controller (Rule 15 / U-13)."""
        if getattr(self, "_xuat_index_cancel", None) is not None:
            try:
                self._xuat_index_cancel.set()
            except Exception:
                pass
        strict_roots = self._get_xuat_index_roots()
        if not strict_roots:
            self.xuat_index = None
            self.xuat_entries = None
            self._xuat_index_cancel = None
            if on_ready is not None:
                try:
                    on_ready(None, None)
                except Exception:
                    pass
            return self._xuat_index_seq

        self._xuat_index_seq += 1
        seq = self._xuat_index_seq
        cancel_ev = threading.Event()
        self._xuat_index_cancel = cancel_ev
        if on_ready is not None:
            self._xuat_index_callbacks.append((seq, on_ready))

        mgr = getattr(self, "_progress_mgr", None) if show_progress else None
        if mgr is not None:
            mgr.start("reload_xuat", seq, "Reloading XUAT translations...", cancel_event=cancel_ev)

        # Capture pure-Python locals only (NEVER capture self/Tk widgets in worker closure!)
        out_q = self._xuat_index_queue
        progress_lock = mgr._progress_lock if mgr is not None else None
        latest_progress = mgr._latest_progress if mgr is not None else None

        def _on_idx_progress(cnt: int, fname: str) -> None:
            if cancel_ev.is_set() or progress_lock is None or latest_progress is None:
                return
            with progress_lock:
                latest_progress["reload_xuat"] = (seq, -1.0, f"Reloading XUAT ({cnt} files): {fname}")

        def _worker() -> None:
            try:
                idx = build_xuat_index(strict_roots, cancel_event=cancel_ev, progress_cb=_on_idx_progress)
                out_q.put(("xuat_index_ready", seq, idx))
            except Exception as exc:
                out_q.put(("xuat_index_error", seq, str(exc)))

        t = threading.Thread(target=_worker, daemon=True)
        t.start()
        self._xuat_index_thread = t
        if self._xuat_index_poll_id is None and self.winfo_exists():
            self._xuat_index_poll_id = self.after(50, self._poll_xuat_index_queue)
        return seq

    def _poll_xuat_index_queue(self) -> None:
        """Poll background XUAT index builds strictly while a build is in flight (BUG-27 / U-13)."""
        self._xuat_index_poll_id = None
        if not self.winfo_exists() or getattr(self, "_destroyed", False):
            return
        latest_applied = False
        latest_idx: Optional[XuatIndex] = None
        latest_err: Optional[str] = None
        mgr = getattr(self, "_progress_mgr", None)

        try:
            while True:
                kind, seq, payload = self._xuat_index_queue.get_nowait()
                if seq != self._xuat_index_seq:
                    continue
                if kind == "xuat_index_ready":
                    self.xuat_index = payload
                    self.xuat_entries = payload
                    latest_idx = payload
                    latest_applied = True
                    if mgr is not None:
                        n_indexed = len(getattr(payload, "files_indexed", ())) if payload is not None else 0
                        n_scanned = getattr(payload, "files_scanned", n_indexed) if payload is not None else 0
                        n_skipped = len(getattr(payload, "skipped_files", ())) if payload is not None else 0
                        n_entries = getattr(payload, "entries_read", getattr(payload, "entry_count", 0)) if payload is not None else 0
                        n_unique = getattr(payload, "unique_keys", 0) if payload is not None else 0
                        n_dup = getattr(payload, "duplicate_entries", 0) if payload is not None else 0
                        skip_part = f", Skipped: {n_skipped}" if n_skipped else ""
                        mgr.complete(
                            "reload_xuat",
                            seq,
                            (
                                f"XUAT index reloaded (Scanned: {n_scanned}, Indexed: {n_indexed}"
                                f"{skip_part} | Entries: {n_entries}, Unique: {n_unique}, Dup: {n_dup})."
                            ),
                        )
                elif kind == "xuat_index_error":
                    self.logger.warning("XUAT Index", f"Background XUAT index failed: {payload}")
                    latest_err = str(payload)
                    latest_applied = True
                    if mgr is not None:
                        mgr.fail("reload_xuat", seq, f"XUAT index reload failed: {payload}")
        except queue.Empty:
            pass

        if latest_applied:
            pending_cbs = list(getattr(self, "_xuat_index_callbacks", ()))
            self._xuat_index_callbacks = []
            for _cb_seq, cb in pending_cbs:
                try:
                    cb(latest_idx, latest_err)
                except Exception:
                    pass
        elif self.winfo_exists() and not getattr(self, "_destroyed", False):
            self._xuat_index_poll_id = self.after(50, self._poll_xuat_index_queue)

    def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:
        """Return unified XuatIndex (D11), building synchronously if not yet cached."""
        strict_roots = self._get_xuat_index_roots()
        if not force_rebuild and isinstance(getattr(self, "xuat_index", None), XuatIndex):
            if self.xuat_index.roots == strict_roots:
                return self.xuat_index
        idx = build_xuat_index(strict_roots)
        self.xuat_index = idx
        self.xuat_entries = idx
        return idx

    def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:
        """Open separate floating Import from XUAT resolver; auto-closes MTL drawer (FEAT-14 / U-B34)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None

        # Auto-close docked MTL drawer when opening Import from XUAT
        if getattr(self, "_side_drawer_visible", False) and getattr(self, "_side_drawer_tab", "") == "mtl":
            self._close_side_drawer()

        idx = xuat_index if xuat_index is not None else self._get_or_build_xuat_index()
        existing = getattr(self, "_import_xuat_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_force()
                    return existing
            except Exception:
                pass

        dlg = ImportFromXUATDialog(self, idx)
        self._import_xuat_dialog = dlg
        return dlg

    def _get_xuat_archive_dir(self) -> Path:
        """Return configured XUAT archive directory, defaulting to SCRIPT_DIR/backups/xuat_archive."""
        raw_dir = getattr(self, "xuat_archive_dir", None)
        if raw_dir:
            return Path(raw_dir)
        return default_archive_dir(SCRIPT_DIR)

    def _on_toggle_xuat_safety_backup(self) -> None:
        """Toggle automatic XUAT safety backups (Debug > Safety), requiring confirmation to turn OFF."""
        new_val = bool(self.var_xuat_safety_backup.get())
        if not new_val:
            ok = messagebox.askyesno(
                "Disable Automatic XUAT Safety Backups?",
                "Disabling 'Auto-backup XUAT files before cleanup edits' means modified or emptied "
                "XUAT files will NOT receive a per-file safety backup before cleanup writes.\n\n"
                "Disable automatic XUAT safety backups?",
                icon="warning",
                default=messagebox.NO,
                parent=self,
            )
            if not ok:
                self.var_xuat_safety_backup.set(True)
                self.xuat_safety_backup_enabled = True
                return
        self.xuat_safety_backup_enabled = new_val
        self._save_user_prefs(silent=True)
        state_lbl = "ON" if new_val else "OFF (Not Recommended)"
        self.logger.info("UI / Theme / Config", f"XUAT cleanup safety backup toggled: {state_lbl}")
        self.lbl_status.config(text=f"XUAT cleanup safety backup: {state_lbl}")
        cleanup_dlg = getattr(self, "_xuat_cleanup_dialog", None)
        if cleanup_dlg is not None:
            try:
                if cleanup_dlg.winfo_exists():
                    cleanup_dlg._refresh_safety_banner()
            except Exception:
                pass

    def _on_xuat_cleanup_settings_dialog(self) -> Optional["XuatCleanupSettingsDialog"]:
        """Open Debug > Safety > XUAT Cleanup & Archive Settings... modal dialog."""
        existing = getattr(self, "_xuat_cleanup_settings_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_force()
                    return existing
            except Exception:
                pass
        dlg = XuatCleanupSettingsDialog(self)
        self._xuat_cleanup_settings_dialog = dlg
        return dlg

    def _close_existing_xuat_cleanup_dialog(self) -> bool:
        """Close any existing _xuat_cleanup_dialog safely; clear reference only when destroyed (MAP-019)."""
        existing = getattr(self, "_xuat_cleanup_dialog", None)
        if existing is None:
            return True
        still_exists = False
        try:
            still_exists = bool(existing.winfo_exists())
        except tk.TclError:
            still_exists = False
        except Exception as exc:
            if getattr(self, "logger", None):
                self.logger.warning("XUAT Cleanup", f"Failed checking XUAT cleanup dialog state: {exc}")
            return False

        if still_exists:
            try:
                if hasattr(existing, "_on_close"):
                    existing._on_close(interactive=False)
                else:
                    existing.destroy()
            except tk.TclError as exc:
                if getattr(self, "logger", None):
                    self.logger.warning("XUAT Cleanup", f"TclError closing XUAT cleanup dialog: {exc}")
            except Exception as exc:
                if getattr(self, "logger", None):
                    self.logger.error("XUAT Cleanup", f"Failed closing existing XUAT cleanup dialog: {exc}")
                return False

            try:
                still_exists = bool(existing.winfo_exists())
            except tk.TclError:
                still_exists = False
            except Exception as exc:
                if getattr(self, "logger", None):
                    self.logger.warning("XUAT Cleanup", f"Failed verifying XUAT cleanup dialog teardown: {exc}")
                return False

        if still_exists:
            if getattr(self, "logger", None):
                self.logger.warning("XUAT Cleanup", "Existing XUAT cleanup dialog remains alive after close; keeping reference.")
            return False

        self._xuat_cleanup_dialog = None
        return True

    def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:
        """Open XUAT Translation Archiving dialog asynchronously against the active story (Tools -> XUAT Translation Archiving...)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None

        if not self._close_existing_xuat_cleanup_dialog():
            existing = getattr(self, "_xuat_cleanup_dialog", None)
            if existing is not None:
                try:
                    if existing.winfo_exists():
                        existing.lift()
                        existing.focus_force()
                except tk.TclError:
                    pass
            return existing

        fps = dict(getattr(xuat_index, "file_fingerprints", {}) or {}) if xuat_index is not None else {}
        dlg = XuatCleanupDialog(
            self,
            xuat_index=xuat_index,
            doc=self.current_doc,
            applied_records=(),
            source_fingerprints=fps,
            mode="manual",
            xuat_roots=self._get_xuat_index_roots() if xuat_index is None else None,
        )
        self._xuat_cleanup_dialog = dlg
        return dlg

    def on_export_script(self, file_path: Optional[Union[str, Path]] = None) -> Optional[Path]:
        """Export active story in CSIF format to a file (Ctrl+Shift+E)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return None

        if not file_path:
            init_name = f"{self.current_file_path.stem}.csif.txt" if self.current_file_path else "story_export.csif.txt"
            file_types = [
                ("CSIF Text File (*.txt)", "*.txt"),
                ("CSIF Script (*.csif)", "*.csif"),
                ("All Files (*.*)", "*.*"),
            ]
            selected = filedialog.asksaveasfilename(
                title="Export Script (CSIF)",
                defaultextension=".txt",
                initialfile=init_name,
                filetypes=file_types,
                parent=self,
            )
            if not selected:
                return None
            target_path = Path(selected)
        else:
            target_path = Path(file_path)

        self._commit_widget_edit()
        try:
            csif_text = serialize(self.current_doc, scope="all", include_metadata="auto")
            target_path.parent.mkdir(parents=True, exist_ok=True)
            write_atomic_encoded(target_path, csif_text, encoding="utf-8", newline="\n")
        except Exception as exc:
            self.logger.exception("Failed to export script:", exc)
            messagebox.showerror("Export Failed", f"Could not write export file:\n{exc}", parent=self)
            return None

        box_count = len(self.current_doc.boxes)
        self.show_toast(f"✓ Exported {box_count} boxes to {target_path.name}")
        self.lbl_status.config(text=f"Exported script to {target_path}")
        return target_path

    # Universal alias for cross-box script pasting
    on_apply_translation_clipboard = on_paste_cross_box

    def _get_word_wrap_params(self) -> Tuple[Callable[[str], int], int]:
        """Return (measure_fn, constant_54d_safe_width) calibrated to Nunito Bold 54d."""
        f = self._get_dialogue_measure_font()
        safe_w = self._get_54d_reference_safe_w()
        return f.measure, safe_w

    def apply_auto_word_wrap(
        self,
        scope: str = "all",
        reflow_existing_breaks: bool = False,
    ) -> Dict[str, int]:
        """Apply lossless pixel-calibrated Auto Word Wrap across selected dialogue scope in ONE Undo batch."""
        stats = {"wrapped": 0, "skipped_locked": 0, "still_over_3": 0, "total_targets": 0}
        doc = self.current_doc
        if not doc or not doc.boxes:
            self.show_toast("No story document loaded")
            return stats

        self._commit_widget_edit()
        self._flush_quick_edit_session()
        total = len(doc.boxes)
        if scope == "current":
            if getattr(self, "is_box0_active", False):
                self.show_toast("Box 0 metadata cannot be word-wrapped.")
                return stats
            targets = [self.current_box_idx] if 0 <= self.current_box_idx < total else []
        elif scope == "selected":
            targets = sorted(i for i in getattr(self, "_selected_boxes", set()) if 0 <= i < total)
        else:
            targets = list(range(total))

        stats["total_targets"] = len(targets)
        if not targets:
            self.show_toast("No dialogue boxes selected for Auto Word Wrap.")
            return stats

        measure_fn, safe_w = self._get_word_wrap_params()
        wrapped_count = 0
        skipped_locked = 0
        still_over_3 = 0

        self.undo_journal.begin_batch("Auto Word Wrap")
        try:
            for b_idx in targets:
                if not (0 <= b_idx < len(doc.boxes)):
                    continue
                if self.is_box_locked(b_idx):
                    skipped_locked += 1
                    continue

                box = doc.boxes[b_idx]
                b_uid = _get_box_uid(box)
                old_sp = box.speaker
                old_tx = box.clean_text

                if len(box.segs) > 1:
                    old_segs = [game_to_xuat(s.text) for s in box.segs]
                    new_segs = [
                        wrap_text(
                            seg_tx,
                            measure_fn,
                            safe_w,
                            reflow_existing_breaks=reflow_existing_breaks,
                        ).wrapped_text
                        if seg_tx
                        else ""
                        for seg_tx in old_segs
                    ]
                    if new_segs != old_segs:
                        joined_tx = "".join(new_segs)
                        doc.inject_box(b_idx, old_sp, joined_tx, seg_texts=new_segs)
                        refreshed_box = doc.boxes[b_idx]
                        committed_tx = refreshed_box.clean_text
                        committed_new_segs = [game_to_xuat(s.text) for s in refreshed_box.segs]
                        self.undo_journal.record(
                            BoxEditDelta(
                                box_index=b_idx,
                                old_speaker=old_sp,
                                new_speaker=old_sp,
                                old_text=old_tx,
                                new_text=committed_tx,
                                file_path=str(self.current_file_path or ""),
                                box_uid=b_uid,
                                source="word_wrap",
                                old_seg_texts=old_segs,
                                new_seg_texts=committed_new_segs,
                            )
                        )
                        self._modified_boxes.add(b_idx)
                        if b_uid is not None and hasattr(self, "_modified_box_uids"):
                            self._modified_box_uids.add(b_uid)
                        wrapped_count += 1
                else:
                    res = wrap_text(
                        old_tx,
                        measure_fn,
                        safe_w,
                        reflow_existing_breaks=reflow_existing_breaks,
                    )
                    if res.changed:
                        doc.inject_box(b_idx, old_sp, res.wrapped_text)
                        refreshed_box = doc.boxes[b_idx]
                        committed_tx = refreshed_box.clean_text
                        self.undo_journal.record(
                            BoxEditDelta(
                                box_index=b_idx,
                                old_speaker=old_sp,
                                new_speaker=old_sp,
                                old_text=old_tx,
                                new_text=committed_tx,
                                file_path=str(self.current_file_path or ""),
                                box_uid=b_uid,
                                source="word_wrap",
                                old_seg_texts=None,
                                new_seg_texts=None,
                            )
                        )
                        self._modified_boxes.add(b_idx)
                        if b_uid is not None and hasattr(self, "_modified_box_uids"):
                            self._modified_box_uids.add(b_uid)
                        wrapped_count += 1

                if self._measure_dialogue_metrics(doc.boxes[b_idx].clean_text)["has_line_overflow"]:
                    still_over_3 += 1
        finally:
            self.undo_journal.end_batch()

        if wrapped_count > 0:
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()
            self._update_char_overflow_indicator()

        summary = f"Wrapped {wrapped_count} | Skipped {skipped_locked} locked | {still_over_3} still >3 lines"
        self.show_toast(summary)
        if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
            self.lbl_status.config(text=summary)
        return {
            "wrapped": wrapped_count,
            "skipped_locked": skipped_locked,
            "still_over_3": still_over_3,
            "total_targets": len(targets),
        }

    def on_open_auto_word_wrap(self) -> Optional["AutoWordWrapDialog"]:
        """Open the Auto Word Wrap dialog (Tools -> Auto Word Wrap...)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None
        self._commit_widget_edit()
        dlg = AutoWordWrapDialog(self)
        self._auto_word_wrap_dialog = dlg
        return dlg

    def on_clear_dialogue_skeleton(self) -> None:
        """Clear all dialogue text across all boxes, keeping speaker names and skeleton intact."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        total = len(self.current_doc.boxes)
        ans = messagebox.askyesno(
            "Clear Dialogue Skeleton",
            f"Clear all dialogue text across all {total} boxes?\n\n"
            "This preserves speaker names, tags, and box timing while resetting dialogue to blank for a fresh translation pass.\n\n"
            "This operation can be undone via Ctrl+Z."
        )
        if not ans:
            return

        cleared_count = 0
        preserved_count = 0
        self._flush_quick_edit_session()
        self.undo_journal.begin_batch("Clear Dialogue Skeleton")
        try:
            for i, box in enumerate(self.current_doc.boxes):
                if self.is_box_locked(i):
                    preserved_count += 1
                    continue
                if box.clean_text:
                    old_sp = box.speaker
                    old_tx = box.clean_text
                    box_uid = box.uid
                    try:
                        self.current_doc.inject_box(i, old_sp, "")
                    except Exception as e:
                        self.logger.exception(f"Failed to clear box {i}:", e)
                        continue

                    self.undo_journal.record(
                        BoxEditDelta(
                            box_index=i,
                            old_speaker=old_sp,
                            new_speaker=old_sp,
                            old_text=old_tx,
                            new_text="",
                            file_path=str(self.current_file_path) if self.current_file_path else "",
                            box_uid=box_uid,
                            source="clear",
                        )
                    )
                    self._modified_boxes.add(i)
                    cleared_count += 1
        finally:
            self.undo_journal.end_batch()

        if cleared_count > 0:
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()

        msg = f"Cleared dialogue skeleton for {cleared_count} boxes"
        if preserved_count > 0:
            msg += f" (preserved {preserved_count} locked)"
        self.show_toast(f"✓ {msg}")
        self.lbl_status.config(text=f"{msg}.")

    def on_register_unity3d_association(self) -> None:
        """Register or verify .unity3d file association for current Windows user (#8)."""
        bat_path = SCRIPT_DIR / "misora.bat"
        if not bat_path.exists():
            messagebox.showerror("Association Error", f"Cannot find {bat_path}")
            return

        cmd_str = f'"{bat_path}" "%1"'
        try:
            already_registered = False
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d") as key:
                    val, _ = winreg.QueryValueEx(key, "")
                    if val == "Misora.Unity3dBundle":
                        already_registered = True
            except OSError:
                pass

            if already_registered:
                ans = messagebox.askyesno(
                    ".unity3d File Association",
                    ".unity3d files are currently associated with Misora.\n\nDo you want to unregister (remove) this association?"
                )
                if ans:
                    try:
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open\command")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d")
                        self.show_toast("✓ Removed .unity3d file association")
                        messagebox.showinfo("Success", ".unity3d association removed successfully.")
                    except Exception as exc:
                        self.logger.exception("Failed to remove .unity3d association:", exc)
                        messagebox.showerror("Error", f"Failed to remove association:\n{exc}")
                return

            ans = messagebox.askyesno(
                "Register .unity3d File Association",
                f"Associate .unity3d story files with Misora for the current user?\n\nTarget launcher:\n{bat_path}\n\nThis does not require Administrator privileges."
            )
            if not ans:
                return

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d") as k1:
                winreg.SetValueEx(k1, "", 0, winreg.REG_SZ, "Misora.Unity3dBundle")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle") as k2:
                winreg.SetValueEx(k2, "", 0, winreg.REG_SZ, "Unity3D Story Bundle (Misora)")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open\command") as k3:
                winreg.SetValueEx(k3, "", 0, winreg.REG_SZ, cmd_str)

            try:
                ctypes.windll.shell32.SHChangeNotify(0x08000000, 0, 0, 0)
            except Exception:
                pass

            self.logger.info("Config", "Registered .unity3d file association for HKCU")
            self.show_toast("✓ Registered .unity3d file association")
            messagebox.showinfo("Success", ".unity3d story bundles are now associated with Misora!")
        except Exception as exc:
            self.logger.exception("Failed to register .unity3d association:", exc)
            messagebox.showerror("Registration Failed", f"Could not write registry keys:\n{exc}")

