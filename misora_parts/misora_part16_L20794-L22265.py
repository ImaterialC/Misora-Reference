# misora.py PART 16/19 | ORIG L20794-L22265/26399 | SHA:30d1c07530fa
# SYMS: L20794:MisoraApp._show_paste_preview_and_apply, L21142:MisoraApp.on_paste_cross_box, L21156:MisoraApp.on_import_script, L21199:MisoraApp._get_xuat_index_roots, L21208:MisoraApp._refresh_xuat_index_async, L21267:MisoraApp._poll_xuat_index_queue, L21323:MisoraApp._get_or_build_xuat_index, L21334:MisoraApp.on_import_from_xuat, L21359:MisoraApp._get_xuat_archive_dir, L21366:MisoraApp._on_toggle_xuat_safety_backup, L21396:MisoraApp._on_xuat_cleanup_settings_dialog, L21411:MisoraApp._close_existing_xuat_cleanup_dialog, L21457:MisoraApp.on_clean_archive_xuat, L21487:MisoraApp.on_export_script, L21531:MisoraApp._get_word_wrap_params, L21537:MisoraApp.apply_auto_word_wrap, L21675:MisoraApp.on_open_auto_word_wrap, L21685:MisoraApp.on_clear_dialogue_skeleton, L21747:MisoraApp.on_register_unity3d_association, L21812:MisoraApp.on_about, L21923:MisoraApp.on_support_me, L21940:class SupportMeDialog, L21943:SupportMeDialog.__init__, L22050:SupportMeDialog._hex_to_rgb, L22060:SupportMeDialog._open_external_url, L22064:SupportMeDialog._init_gif_player, L22079:SupportMeDialog._render_static_fallback, L22099:SupportMeDialog._render_gif_frame, L22140:SupportMeDialog._advance_gif_frame, L22152:SupportMeDialog._close_gif_handle, L22166:SupportMeDialog._cleanup_resources, L22180:SupportMeDialog.close, L22188:SupportMeDialog.destroy, L22196:class ScriptPastePreviewDialog, L22199:ScriptPastePreviewDialog.__init__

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

    def on_about(self) -> None:
        """Show modal About dialog with Support Me launcher (U05, Rule 3)."""
        existing = getattr(self, "_about_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_set()
                    return
            except Exception:
                pass

        t = self.theme
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_muted = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], fg_panel)

        dlg = tk.Toplevel(self)
        self._about_dialog = dlg
        dlg.title("About Misora: Story Editor")
        dlg.resizable(False, False)
        dlg.transient(self)
        dlg.configure(bg=t["bg_panel"])
        apply_window_icon(dlg)

        body = tk.Frame(dlg, bg=t["bg_panel"], padx=22, pady=18)
        body.pack(fill="both", expand=True)

        tk.Label(
            body,
            text="PriconneRe:TL",
            font=("Segoe UI", 16, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(anchor="center")

        tk.Label(
            body,
            text="Misora: Story Editor",
            font=("Segoe UI", 13, "bold"),
            bg=t["bg_panel"],
            fg=fg_panel,
        ).pack(anchor="center", pady=(2, 0))

        tk.Label(
            body,
            text=f"v{__version__}",
            font=("Segoe UI", 10, "bold"),
            bg=t["bg_panel"],
            fg=fg_panel,
        ).pack(anchor="center", pady=(2, 10))

        tk.Label(
            body,
            text=(
                "A specialized GUI text editor for Princess Connect! Re:Dive\n"
                "Unity3D story bundles (.unity3d) and XUAT translation files.\n\n"
                "Created by Cornelia · PriconneRe:TL\n"
                "MIT License — Built for the Princess Connect! Re:Dive Modding Community."
            ),
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_muted,
            justify="center",
        ).pack(anchor="center", pady=(0, 14))

        def _close_about(_e: Optional[tk.Event] = None) -> None:
            if self._about_dialog is dlg:
                self._about_dialog = None
            safe_grab_release(dlg)
            try:
                if dlg.winfo_exists():
                    dlg.destroy()
            except Exception:
                pass

        def _launch_support() -> None:
            _close_about()
            self.on_support_me()

        btn_row = tk.Frame(body, bg=t["bg_panel"])
        btn_row.pack(fill="x")

        ttk.Button(
            btn_row,
            text="Support the Creator",
            style="Pink.TButton",
            command=_launch_support,
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))

        ttk.Button(
            btn_row,
            text="Close",
            style="TButton",
            command=_close_about,
        ).pack(side="right", expand=True, fill="x", padx=(6, 0))

        dlg.protocol("WM_DELETE_WINDOW", _close_about)
        dlg.bind("<Escape>", _close_about)

        dlg.update_idletasks()
        try:
            px = self.winfo_rootx() + (self.winfo_width() - dlg.winfo_width()) // 2
            py = self.winfo_rooty() + (self.winfo_height() - dlg.winfo_height()) // 2
            dlg.geometry(f"+{max(0, px)}+{max(0, py)}")
        except Exception:
            pass
        try:
            dlg.grab_set()
        except Exception:
            pass

    def on_support_me(self) -> None:
        """Open the SupportMeDialog with sequential-frame GIF streaming (U05)."""
        existing = getattr(self, "_support_me_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_set()
                    return
            except Exception:
                pass
        self._support_me_dialog = SupportMeDialog(self)


# =============================================================================
# Support Me Dialog (U05 — Sequential-Frame GIF Streaming)
# =============================================================================
class SupportMeDialog(tk.Toplevel):
    """Modal Support Me dialog with memory-bounded sequential GIF playback (U05)."""

    def __init__(self, parent: "MisoraApp", gif_path: Optional[Path] = None) -> None:
        super().__init__(parent)
        self.app = parent
        self._gif_path: Path = (
            Path(gif_path)
            if gif_path is not None
            else (SCRIPT_DIR / "assets" / "Service.gif")
        )
        self._gif_image: Optional[Any] = None
        self._gif_frame_count: int = 0
        self._gif_frame_idx: int = 0
        self._gif_after_id: Optional[str] = None
        self._current_frame_photo: Optional[Any] = None
        self._fallback_photo: Optional[Any] = None
        self._closed: bool = False
        self.support_buttons: Dict[str, tk.Widget] = {}

        self.title("Support the Creator — Misora: Story Editor")
        self.resizable(False, False)
        self.transient(parent)
        apply_window_icon(self)

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_muted = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], fg_panel)

        container = tk.Frame(self, bg=t["bg_panel"], padx=20, pady=16)
        container.pack(fill="both", expand=True)

        self.lbl_gif = tk.Label(
            container,
            bg=t["bg_panel"],
            fg=t["misora_pink"],
            bd=0,
            highlightthickness=0,
        )
        self.lbl_gif.pack(pady=(0, 12))

        tk.Label(
            container,
            text=SUPPORT_CAPTION_EN,
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_panel,
            wraplength=580,
            justify="center",
        ).pack(pady=(0, 14))

        btn_row = tk.Frame(container, bg=t["bg_panel"])
        btn_row.pack(fill="x", pady=(0, 8))

        providers: List[Tuple[str, str, str]] = [
            ("Ko-fi", "kofi", SUPPORT_URL_KOFI),
            ("Patreon", "patreon", SUPPORT_URL_PATREON),
        ]
        if SHOW_PAYPAL_BUTTON:
            providers.append(("PayPal", "paypal", SUPPORT_URL_PAYPAL))

        for label, icon_name, url in providers:
            ico = get_icon(icon_name, (18, 18), master=self)
            btn = ttk.Button(
                btn_row,
                text=f" {label}" if ico is not None else label,
                image=ico if ico is not None else "",
                compound="left" if ico is not None else "none",
                style="TButton",
                command=lambda u=url: self._open_external_url(u),
            )
            if ico is not None:
                setattr(btn, "_support_icon_ref", ico)
            btn.pack(side="left", expand=True, fill="x", padx=4)
            self.support_buttons[label] = btn

        tk.Label(
            container,
            text="Links open in your browser. Misora does not process payments.",
            font=("Segoe UI", 8),
            bg=t["bg_panel"],
            fg=fg_muted,
            justify="center",
        ).pack(pady=(2, 10))

        ttk.Button(
            container,
            text="Close",
            style="Pink.TButton",
            command=self.close,
        ).pack(anchor="center")

        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda _e: self.close())

        self._init_gif_player()

        self.update_idletasks()
        try:
            px = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
            py = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 2
            self.geometry(f"+{max(0, px)}+{max(0, py)}")
        except Exception:
            pass
        try:
            self.grab_set()
        except Exception:
            pass

    @staticmethod
    def _hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
        hx = (hex_color or "#ffffff").strip().lstrip("#")
        if len(hx) != 6:
            return (255, 255, 255)
        try:
            return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))
        except Exception:
            return (255, 255, 255)

    @staticmethod
    def _open_external_url(url: str) -> None:
        webbrowser.open(url, new=2)

    def _init_gif_player(self) -> None:
        """Open Service.gif lazily and start sequential single-PhotoImage streaming."""
        if Image is None or ImageTk is None or not self._gif_path.is_file():
            self._render_static_fallback()
            return
        try:
            img = Image.open(self._gif_path)
            self._gif_image = img
            self._gif_frame_count = max(1, int(getattr(img, "n_frames", 1)))
            self._gif_frame_idx = 0
            self._render_gif_frame(0)
        except Exception:
            self._close_gif_handle()
            self._render_static_fallback()

    def _render_static_fallback(self) -> None:
        """Render a clean static placeholder when Service.gif is absent or unreadable."""
        if not hasattr(self, "lbl_gif") or not self.lbl_gif.winfo_exists():
            return
        ico = get_icon("sparkle", (48, 48), master=self)
        if ico is not None:
            self._fallback_photo = ico
            self.lbl_gif.configure(
                image=ico,
                text="  Misora: Story Editor",
                compound="left",
                font=("Segoe UI", 11, "bold"),
            )
        else:
            self.lbl_gif.configure(
                image="",
                text="Misora: Story Editor",
                font=("Segoe UI", 11, "bold"),
            )

    def _render_gif_frame(self, frame_idx: int) -> None:
        """Seek a single GIF frame, composite onto bg_panel RGB, and paste into one PhotoImage."""
        if self._closed or self._gif_image is None or Image is None or ImageTk is None:
            return
        try:
            self._gif_image.seek(frame_idx)
            rgba = self._gif_image.convert("RGBA")
            w, h = rgba.size
            sw = self.winfo_screenwidth()
            sh = self.winfo_screenheight()
            screen_max_w = max(320, sw - 80) if sw > 0 else 600
            screen_max_h = max(220, sh - 260) if sh > 0 else 360
            target_w = min(600, screen_max_w)
            scale = min(float(target_w) / max(1, w), float(screen_max_h) / max(1, h))
            tw = max(1, int(round(w * scale)))
            th = max(1, int(round(h * scale)))
            if (w, h) != (tw, th):
                rgba = rgba.resize((tw, th), Image.Resampling.LANCZOS)

            bg_rgb = self._hex_to_rgb(self.app.theme.get("bg_panel", "#ffffff"))
            composite = Image.new("RGB", (tw, th), bg_rgb)
            composite.paste(rgba, (0, 0), mask=rgba.split()[3])

            if (
                self._current_frame_photo is None
                or self._current_frame_photo.width() != tw
                or self._current_frame_photo.height() != th
            ):
                self._current_frame_photo = ImageTk.PhotoImage(composite, master=self)
                if self.lbl_gif.winfo_exists():
                    self.lbl_gif.configure(image=self._current_frame_photo, text="")
            else:
                self._current_frame_photo.paste(composite)

            delay_ms = max(40, int(self._gif_image.info.get("duration", 80) or 80))
            if self._gif_frame_count > 1 and not self._closed:
                self._gif_after_id = self.after(delay_ms, self._advance_gif_frame)
        except Exception:
            self._close_gif_handle()
            self._render_static_fallback()

    def _advance_gif_frame(self) -> None:
        self._gif_after_id = None
        if self._closed or self._gif_image is None or self._gif_frame_count <= 1:
            return
        try:
            if not self.winfo_exists():
                return
        except Exception:
            return
        self._gif_frame_idx = (self._gif_frame_idx + 1) % self._gif_frame_count
        self._render_gif_frame(self._gif_frame_idx)

    def _close_gif_handle(self) -> None:
        if self._gif_after_id is not None:
            try:
                self.after_cancel(self._gif_after_id)
            except Exception:
                pass
            self._gif_after_id = None
        if self._gif_image is not None:
            try:
                self._gif_image.close()
            except Exception:
                pass
            self._gif_image = None

    def _cleanup_resources(self) -> None:
        self._closed = True
        self._close_gif_handle()
        self._current_frame_photo = None
        self._fallback_photo = None
        try:
            if hasattr(self, "lbl_gif") and self.lbl_gif.winfo_exists():
                self.lbl_gif.configure(image="")
        except Exception:
            pass
        if getattr(self.app, "_support_me_dialog", None) is self:
            self.app._support_me_dialog = None
        safe_grab_release(self)

    def close(self) -> None:
        self._cleanup_resources()
        try:
            if self.winfo_exists():
                self.destroy()
        except Exception:
            pass

    def destroy(self) -> None:
        self._cleanup_resources()
        super().destroy()


# =============================================================================
# Script Paste / Import Preview Dialog (Phase 4)
# =============================================================================
class ScriptPastePreviewDialog(tk.Toplevel):
    """Interactive preview and confirmation dialog for script paste and import operations (Part C.5 / Phase 4)."""

    def __init__(
        self,
        parent: "MisoraApp",
        parsed_result,
        start_idx: int,
        source_label: str = "Script Paste",
    ):
        super().__init__(parent)
        self.app = parent
        self.result = parsed_result
        self.start_idx = start_idx
        self.source_label = source_label
        self.confirmed = False

        self.title("Paste / Import Script Preview")
        self.geometry("860x640")
        self.minsize(720, 480)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        total_doc_boxes = len(self.app.current_doc.boxes) if self.app.current_doc else 0
        blocks = self.result.blocks
        if self.result.is_sparse:
            self.count = len(blocks)
            has_speakers = any(
                bool(b.speaker.strip())
                or (self.result.format == "csif" and b.is_narration and bool(b.raw_header))
                for b in blocks
            )
        else:
            self.count = min(len(blocks), max(0, total_doc_boxes - start_idx))
            has_speakers = any(
                bool(b.speaker.strip())
                or (self.result.format == "csif" and b.is_narration and bool(b.raw_header))
                for b in blocks[:self.count]
            )
        has_meta = not self.result.metadata.is_empty()

        self.var_apply_speakers = tk.BooleanVar(master=self, value=has_speakers)
        self.var_apply_metadata = tk.BooleanVar(master=self, value=has_meta)
        self.var_auto_word_wrap = tk.BooleanVar(master=self, value=False)

        self.apply_speakers = has_speakers
        self.apply_metadata = has_meta
        self.auto_word_wrap = False

        self._build_ui(t, fg_panel, fg_editor, total_doc_boxes, blocks, has_meta)

        # Center on parent window
        self.update_idletasks()
        try:
            px = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
            py = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 2
            self.geometry(f"+{max(0, px)}+{max(0, py)}")
        except Exception:
            pass

        self.protocol("WM_DELETE_WINDOW", self.on_cancel)
        self.bind("<Escape>", lambda _e=None: self.on_cancel())

