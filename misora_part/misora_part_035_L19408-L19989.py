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
        if self.safe_clipboard_set(full_prompt) is False:
            self.show_toast("Failed to copy AI prompt to clipboard", is_error=True)
            self.set_status("Failed to copy AI prompt to clipboard (OS clipboard busy).", is_error=True)
            return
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

