    def _restore_failed_undo_op(self, cur_fp: Optional[str], op: Any, was_undo: bool) -> None:
        """Restore undo_journal stack & revision if applying an operation fails or aborts (MAP-013/032)."""
        journal = getattr(self, "undo_journal", None)
        if journal is None or not hasattr(journal, "_lock"):
            return
        with journal._lock:
            state = journal._get_state(cur_fp)
            if was_undo:
                if state.redo_stack and state.redo_stack[-1] is op:
                    state.redo_stack.pop()
                    state.undo_stack.append(op)
                    state.revision += 1
            else:
                if state.undo_stack and state.undo_stack[-1] is op:
                    state.undo_stack.pop()
                    state.redo_stack.append(op)
                    state.revision -= 1

    def on_undo(self) -> None:
        """Undo the most recent operation from MasterUndoJournal (Rule 13, Part B.6)."""
        self._flush_quick_edit_session()
        self._commit_widget_edit()
        cur_fp = str(self.current_file_path) if self.current_file_path else None

        # Inspect next undo op before popping to avoid corrupting undo/redo stack on cancellation (BUG-24)
        with self.undo_journal._lock:
            state = self.undo_journal._get_state(cur_fp)
            next_op = state.undo_stack[-1] if state.undo_stack else None

        if next_op and not self._confirm_closed_files_for_op(next_op, is_undo=True):
            self.lbl_status.config(text="Undo cancelled.")
            return

        op = self.undo_journal.pop_undo(cur_fp)
        if not op:
            self.lbl_status.config(text="Nothing to undo.")
            return
        applied_count = 0
        try:
            for delta in reversed(op.deltas):
                if self._apply_delta(delta, reverse=True, refresh_ui=False) is False:
                    if applied_count == 0:
                        self._restore_failed_undo_op(cur_fp, op, was_undo=True)
                    self._update_views()
                    self._sync_clean_view_to_current_box()
                    self._dirty_state_changed()
                    self._sync_edit_menu_states()
                    msg = f"Undo aborted: {op.label}"
                    if hasattr(self, "set_status"):
                        self.set_status(msg, is_error=True)
                    elif getattr(self, "lbl_status", None) is not None:
                        self.lbl_status.config(text=msg)
                    if getattr(self, "logger", None):
                        self.logger.warning("Edit", msg)
                    return
                applied_count += 1
        except Exception as exc:
            self._restore_failed_undo_op(cur_fp, op, was_undo=True)
            self._update_views()
            self._sync_clean_view_to_current_box()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            msg = f"Undo failed ({op.label}): {exc}"
            if hasattr(self, "set_status"):
                self.set_status(msg, is_error=True)
            elif getattr(self, "lbl_status", None) is not None:
                self.lbl_status.config(text=msg)
            if getattr(self, "logger", None):
                self.logger.error("Edit", msg)
            return
        self._update_views()
        self._sync_clean_view_to_current_box()
        self._evaluate_checkpoints_for_op(op)
        self._dirty_state_changed()
        self._sync_edit_menu_states()
        self.lbl_status.config(text=f"Undid: {op.label}")
        self.logger.info("Edit", f"Undid operation: {op.label}")

    def on_redo(self) -> None:
        """Redo the most recent undone operation from MasterUndoJournal (Rule 13, Part B.6)."""
        self._flush_quick_edit_session()
        self._commit_widget_edit()
        cur_fp = str(self.current_file_path) if self.current_file_path else None

        # Inspect next redo op before popping to avoid corrupting undo/redo stack on cancellation (BUG-24)
        with self.undo_journal._lock:
            state = self.undo_journal._get_state(cur_fp)
            next_op = state.redo_stack[-1] if state.redo_stack else None

        if next_op and not self._confirm_closed_files_for_op(next_op, is_undo=False):
            self.lbl_status.config(text="Redo cancelled.")
            return

        op = self.undo_journal.pop_redo(cur_fp)
        if not op:
            self.lbl_status.config(text="Nothing to redo.")
            return
        applied_count = 0
        try:
            for delta in op.deltas:
                if self._apply_delta(delta, reverse=False, refresh_ui=False) is False:
                    if applied_count == 0:
                        self._restore_failed_undo_op(cur_fp, op, was_undo=False)
                    self._update_views()
                    self._sync_clean_view_to_current_box()
                    self._dirty_state_changed()
                    self._sync_edit_menu_states()
                    msg = f"Redo aborted: {op.label}"
                    if hasattr(self, "set_status"):
                        self.set_status(msg, is_error=True)
                    elif getattr(self, "lbl_status", None) is not None:
                        self.lbl_status.config(text=msg)
                    if getattr(self, "logger", None):
                        self.logger.warning("Edit", msg)
                    return
                applied_count += 1
        except Exception as exc:
            self._restore_failed_undo_op(cur_fp, op, was_undo=False)
            self._update_views()
            self._sync_clean_view_to_current_box()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            msg = f"Redo failed ({op.label}): {exc}"
            if hasattr(self, "set_status"):
                self.set_status(msg, is_error=True)
            elif getattr(self, "lbl_status", None) is not None:
                self.lbl_status.config(text=msg)
            if getattr(self, "logger", None):
                self.logger.error("Edit", msg)
            return
        self._update_views()
        self._sync_clean_view_to_current_box()
        self._evaluate_checkpoints_for_op(op)
        self._dirty_state_changed()
        self._sync_edit_menu_states()
        self.lbl_status.config(text=f"Redid: {op.label}")
        self.logger.info("Edit", f"Redid operation: {op.label}")

    @staticmethod
    def _restore_bundle_atomic(src_bak_path: Union[str, Path], dst_path: Path) -> None:
        """Atomically restore a binary bundle file from a backup snapshot (S9b)."""
        src_p = Path(src_bak_path)
        if not src_p.is_file():
            raise FileNotFoundError(f"Bundle backup file not found: {src_p}")
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = dst_path.with_name(f"{dst_path.name}.{os.getpid()}_{time.time_ns()}.tmp")
        shutil.copy2(src_p, tmp_path)
        retries = 5
        for attempt in range(retries):
            try:
                os.replace(tmp_path, dst_path)
                break
            except PermissionError:
                if attempt == retries - 1:
                    if tmp_path.exists():
                        try:
                            tmp_path.unlink()
                        except Exception:
                            pass
                    raise
                time.sleep(0.05 * (attempt + 1))
            except Exception:
                if tmp_path.exists():
                    try:
                        tmp_path.unlink()
                    except Exception:
                        pass
                raise

    def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:
        """Ensure target_file is canonically active before applying a delta (MAP-014/032)."""
        if not target_file:
            return True
        target_norm = self._norm_meta_path_key(target_file)
        cur_path = getattr(self, "current_file_path", None)
        cur_norm = self._norm_meta_path_key(cur_path) if cur_path else ""
        if target_norm == cur_norm:
            return True
        opened = self.open_file(target_file)
        new_cur = getattr(self, "current_file_path", None)
        new_norm = self._norm_meta_path_key(new_cur) if new_cur else ""
        if opened is False or new_norm != target_norm:
            msg = f"Undo/Redo aborted: could not activate '{target_file.name}'"
            if getattr(self, "logger", None):
                self.logger.warning("Undo", f"{msg} (opened={opened!r}, active={new_cur!r})")
            if hasattr(self, "set_status"):
                self.set_status(msg, is_error=True)
            return False
        return True

    def _sync_open_bundle_after_disk_restore(
        self, open_k: Path, fp: Path, active_k: Optional[Path]
    ) -> Tuple[bool, bool]:
        """Reload open bundle entry after disk restore; set stale_disk_diverged on failure (MAP-012/013, DEC-21)."""
        entry = self.open_documents[open_k]
        try:
            b_doc, b_env, b_obj, _ = load_bundle_story(fp)
            new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, fp)
            old_doc = entry.get("doc")
            old_env = entry.get("env")
            old_jp_map = entry.get("original_jp_by_uid", {})
            old_jp_uids = old_jp_map.keys() if isinstance(old_jp_map, dict) else ()
            old_locked = set(entry.get("locked_box_uids", set()) or ())
            if old_doc is not None and hasattr(self, "_snapshot_and_remap_doc_metadata"):
                old_boxes = getattr(old_doc, "boxes", None) or []
                new_boxes = getattr(b_doc, "boxes", None) or []
                allow_mismatch = (not old_locked) and (len(old_boxes) != len(new_boxes))
                remap_ok, new_locked_uids, new_jp_by_uid, _, remap_err = self._snapshot_and_remap_doc_metadata(
                    old_doc,
                    entry,
                    b_doc,
                    expected_doc=b_doc,
                    allow_unlocked_mismatch=allow_mismatch,
                )
                if not remap_ok:
                    raise RuntimeError(f"Metadata remap verification failed: {remap_err}")
            else:
                new_locked_uids = set(old_locked)
                new_jp_by_uid = (
                    {_get_box_uid(b): b.clean_text for b in b_doc.boxes if _get_box_uid(b) is not None}
                    if b_doc and b_doc.boxes
                    else {}
                )
            if hasattr(self, "_prune_document_caches"):
                self._prune_document_caches(open_k, old_doc, extra_uids=old_jp_uids)
            if old_env is not None and old_env is not b_env:
                dispose_unity_env(old_env)
            if hasattr(self, "sync_manager") and self.sync_manager is not None:
                for b_uid, jp_txt in new_jp_by_uid.items():
                    self.sync_manager.register_jp_key(b_uid, jp_txt)
            entry["doc"] = b_doc
            entry["env"] = b_env
            entry["obj"] = b_obj
            entry["dirty"] = False
            entry["stale_disk_diverged"] = False
            entry["source_fingerprint"] = new_fp
            entry["boxes_count"] = len(b_doc.boxes)
            entry["locked_box_uids"] = set(new_locked_uids)
            entry["original_jp_by_uid"] = dict(new_jp_by_uid)
            entry["modified_box_uids"] = set()
            if b_doc.boxes:
                entry["current_box_idx"] = max(0, min(int(entry.get("current_box_idx", 0)), len(b_doc.boxes) - 1))
            else:
                entry["current_box_idx"] = 0
                entry["is_box0_active"] = False
            self._record_saved_checkpoint(open_k, b_doc)
            is_active = active_k is not None and self._norm_meta_path_key(open_k) == self._norm_meta_path_key(active_k)
            if is_active:
                self.current_doc = b_doc
                self.current_unity_env = b_env
                self.current_text_obj = b_obj
                self.is_bundle_file = True
                self._plain_text_content = ""
                self.is_dirty = False
                self._locked_box_uids = set(new_locked_uids)
                self._original_jp_by_uid = dict(new_jp_by_uid)
                self._modified_box_uids = set()
                self._modified_boxes = set()
                self.current_box_idx = entry["current_box_idx"]
                self.is_box0_active = bool(entry.get("is_box0_active", False) and b_doc.has_metadata())
                if hasattr(self, "_resync_box_indices_from_uids"):
                    self._resync_box_indices_from_uids()
                return True, True
            return True, False
        except Exception as ex_load:
            entry["stale_disk_diverged"] = True
            entry["dirty"] = True
            is_active = active_k is not None and self._norm_meta_path_key(open_k) == self._norm_meta_path_key(active_k)
            if is_active:
                self.is_dirty = True
            if getattr(self, "logger", None):
                self.logger.error("File I/O", f"Failed reloading bundle cache for {fp}: {ex_load}")
            return False, is_active

    def _sync_open_text_after_disk_restore(
        self, open_k: Path, fp: Path, text_to_set: str, active_k: Optional[Path]
    ) -> Tuple[bool, bool]:
        """Reload open v2 or plain-text entry after disk restore; never fall back v2 to plain_text (MAP-012)."""
        entry = self.open_documents[open_k]
        is_active = active_k is not None and self._norm_meta_path_key(open_k) == self._norm_meta_path_key(active_k)
        if text_to_set.startswith("#!priconne-story") and entry.get("doc") is not None:
            try:
                v2_doc = StoryDocument.from_v2_text(text_to_set)
                old_doc = entry.get("doc")
                old_jp_map = entry.get("original_jp_by_uid", {})
                old_jp_uids = old_jp_map.keys() if isinstance(old_jp_map, dict) else ()
                old_locked = set(entry.get("locked_box_uids", set()) or ())
                if old_doc is not None and hasattr(self, "_snapshot_and_remap_doc_metadata"):
                    old_boxes = getattr(old_doc, "boxes", None) or []
                    new_boxes = getattr(v2_doc, "boxes", None) or []
                    allow_mismatch = (not old_locked) and (len(old_boxes) != len(new_boxes))
                    remap_ok, new_locked_uids, new_jp_by_uid, _, remap_err = self._snapshot_and_remap_doc_metadata(
                        old_doc,
                        entry,
                        v2_doc,
                        expected_doc=v2_doc,
                        allow_unlocked_mismatch=allow_mismatch,
                    )
                    if not remap_ok:
                        raise RuntimeError(f"v2 metadata remap verification failed: {remap_err}")
                else:
                    new_locked_uids = set(old_locked)
                    new_jp_by_uid = {
                        _get_box_uid(b): b.clean_text
                        for b in v2_doc.boxes
                        if _get_box_uid(b) is not None
                    }
                if hasattr(self, "_prune_document_caches"):
                    self._prune_document_caches(open_k, old_doc, extra_uids=old_jp_uids)
                if hasattr(self, "sync_manager") and self.sync_manager is not None:
                    for b_uid, jp_txt in new_jp_by_uid.items():
                        self.sync_manager.register_jp_key(b_uid, jp_txt)
                entry["doc"] = v2_doc
                entry["plain_text"] = ""
                entry["dirty"] = False
                entry["stale_disk_diverged"] = False
                entry["boxes_count"] = len(v2_doc.boxes)
                entry["locked_box_uids"] = set(new_locked_uids)
                entry["original_jp_by_uid"] = dict(new_jp_by_uid)
                self._record_saved_checkpoint(open_k, v2_doc)
                if is_active:
                    self.current_doc = v2_doc
                    self._plain_text_content = ""
                    self.is_dirty = False
                    self._locked_box_uids = set(new_locked_uids)
                    self._original_jp_by_uid = dict(new_jp_by_uid)
                    if hasattr(self, "_resync_box_indices_from_uids"):
                        self._resync_box_indices_from_uids()
                    return True, True
                return True, False
            except Exception as ex_v2:
                entry["stale_disk_diverged"] = True
                entry["dirty"] = True
                if is_active:
                    self.is_dirty = True
                msg = f"Failed parsing v2 script cache for '{fp.name}': {ex_v2}"
                if getattr(self, "logger", None):
                    self.logger.error("File I/O", msg)
                if hasattr(self, "set_status"):
                    self.set_status(msg, is_error=True)
                return False, is_active
        entry["plain_text"] = text_to_set
        entry["dirty"] = False
        entry["stale_disk_diverged"] = False
        self._record_saved_checkpoint(open_k, None, plain_text=text_to_set)
        if is_active:
            self._plain_text_content = text_to_set
            self.is_dirty = False
            return True, True
        return True, False

    def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> bool:
        """Apply a recorded delta forwards or backwards, preserving cursor position."""
        prev_caret = None
        try:
            target_w = self._get_active_text_widget()
            if target_w and target_w.winfo_exists():
                prev_caret = target_w.index(tk.INSERT)
        except Exception:
            pass

        if isinstance(delta, BoxEditDelta):
            target_sp = delta.old_speaker if reverse else delta.new_speaker
            target_tx = delta.old_text if reverse else delta.new_text
            target_segs = delta.old_seg_texts if reverse else delta.new_seg_texts
            target_file = Path(delta.file_path) if delta.file_path else None
            if not self._ensure_delta_target_active(target_file):
                return False
            if not self.current_doc:
                return False
            target_idx = delta.box_index
            if delta.box_uid is not None:
                found_idx = next(
                    (i for i, b in enumerate(self.current_doc.boxes) if b.segs and b.segs[0].record.uid == delta.box_uid),
                    None
                )
                if found_idx is not None:
                    target_idx = found_idx
            if not (0 <= target_idx < len(self.current_doc.boxes)):
                if getattr(self, "logger", None):
                    self.logger.warning("Undo", f"Undo/Redo skipped: box index {target_idx} out of range")
                return False
            target_box = self.current_doc.boxes[target_idx]
            if target_segs is not None and len(target_segs) != len(target_box.segs):
                msg = (
                    f"Undo/Redo skipped for box #{target_idx + 1}: segment count mismatch "
                    f"(delta={len(target_segs)}, box={len(target_box.segs)})"
                )
                if getattr(self, "logger", None):
                    self.logger.warning("Undo", msg)
                if hasattr(self, "set_status"):
                    self.set_status(msg, is_error=True)
                return False
            try:
                self.current_doc.inject_box(target_idx, target_sp, target_tx, seg_texts=target_segs)
            except ValueError as exc:
                msg = f"Undo/Redo aborted for box #{target_idx + 1}: {exc}"
                if getattr(self, "logger", None):
                    self.logger.warning("Undo", msg)
                if hasattr(self, "set_status"):
                    self.set_status(msg, is_error=True)
                return False
            self.current_box_idx = target_idx
            self._modified_boxes.add(target_idx)
            self._mark_document_dirty(target_file or self.current_file_path)
            if refresh_ui:
                self._update_views()
        elif isinstance(delta, MetadataDelta):
            target_title = delta.old_title if reverse else delta.new_title
            target_sub = delta.old_subtitle if reverse else delta.new_subtitle
            target_summary = delta.old_summary if reverse else delta.new_summary
            target_file = Path(delta.file_path) if delta.file_path else None
            if not self._ensure_delta_target_active(target_file):
                return False
            if not self.current_doc:
                return False
            self.current_doc.set_metadata(title=target_title, subtitle=target_sub, summary=target_summary)
            self.is_box0_active = True
            self.current_box_idx = 0
            self._mark_document_dirty(target_file or self.current_file_path)
            if refresh_ui:
                self._update_views()
        elif isinstance(delta, DocumentRecordsDelta):
            target_file = Path(delta.file_path) if delta.file_path else None
            if not self._ensure_delta_target_active(target_file):
                return False
            self._exit_raw_edit_mode(refresh=False)
            if not self.current_doc:
                return False
            prev_box_uids = {_get_box_uid(b) for b in (self.current_doc.boxes or ()) if _get_box_uid(b) is not None}
            prev_jp_uids = set(getattr(self, "_original_jp_by_uid", {}) or ())
            target_recs = delta.old_records if reverse else delta.new_records
            target_removed = delta.old_removed_records if reverse else delta.new_removed_records
            self.current_doc.records = copy.deepcopy(target_recs)
            self.current_doc.removed_records = set(target_removed)
            self.current_doc._rebuild_boxes()

            self._locked_box_uids = set(delta.old_locked_uids if reverse else delta.new_locked_uids)
            self._original_jp_by_uid = dict(delta.old_jp_by_uid if reverse else delta.new_jp_by_uid)
            new_box_uids = {_get_box_uid(b) for b in (self.current_doc.boxes or ()) if _get_box_uid(b) is not None}
            outgoing_uids = (prev_box_uids | prev_jp_uids) - (new_box_uids | set(self._original_jp_by_uid.keys()))
            if hasattr(self, "sync_manager") and self.sync_manager is not None:
                if outgoing_uids and hasattr(self.sync_manager, "unregister_jp_keys"):
                    self.sync_manager.unregister_jp_keys(outgoing_uids)
                for b_uid, jp_txt in self._original_jp_by_uid.items():
                    if jp_txt:
                        self.sync_manager.register_jp_key(b_uid, jp_txt)
            target_p = target_file or self.current_file_path
            if target_p and hasattr(self, "open_documents"):
                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
            self._resync_box_indices_from_uids()

            target_box_idx = delta.old_box_idx if reverse else delta.new_box_idx
            if self.current_doc.boxes:
                self.current_box_idx = max(0, min(target_box_idx, len(self.current_doc.boxes) - 1))
            else:
                self.current_box_idx = 0
            target_is_box0 = delta.old_is_box0 if reverse else delta.new_is_box0
            self.is_box0_active = bool(target_is_box0 and self.current_doc.has_metadata())
            self._mark_document_dirty(target_p)
            if refresh_ui:
                self._update_views()
        elif isinstance(delta, BoxSnapshotReplaceDelta):
            target_snap = delta.old_snapshot if reverse else delta.new_snapshot
            target_file = Path(delta.file_path) if delta.file_path else None
            if not self._ensure_delta_target_active(target_file):
                return False
            if not self.current_doc or not (0 <= delta.box_index < len(self.current_doc.boxes)):
                return False
            old_uid = self.current_doc.boxes[delta.box_index].uid
            self.current_doc.replace_box(delta.box_index, target_snap)
            new_uid = self.current_doc.boxes[delta.box_index].uid
            target_p = target_file or self.current_file_path
            open_k = None
            if target_p and hasattr(self, "open_documents"):
                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
            if hasattr(self, "_original_jp_by_uid") and old_uid in self._original_jp_by_uid:
                jp_val = self._original_jp_by_uid.pop(old_uid)
                self._original_jp_by_uid[new_uid] = jp_val
                if hasattr(self, "sync_manager") and self.sync_manager is not None:
                    if hasattr(self.sync_manager, "unregister_jp_keys"):
                        self.sync_manager.unregister_jp_keys([old_uid])
                    self.sync_manager.register_jp_key(new_uid, jp_val)
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
            if hasattr(self, "_locked_box_uids") and old_uid in self._locked_box_uids:
                self._locked_box_uids.discard(old_uid)
                self._locked_box_uids.add(new_uid)
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
            if hasattr(self, "_modified_box_uids"):
                self._modified_box_uids.discard(old_uid)
                self._modified_box_uids.add(new_uid)
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
            self.is_box0_active = False
            self.current_box_idx = delta.box_index
            self._resync_box_indices_from_uids()
            self._mark_document_dirty(target_p)
            if refresh_ui:
                self._update_views()
        elif isinstance(delta, BoxStructuralDelta):
            target_file = Path(delta.file_path) if delta.file_path else None
            if not self._ensure_delta_target_active(target_file):
                return False
            if not self.current_doc:
                return False
            is_insert = (delta.op_type == "insert") if not reverse else (delta.op_type != "insert")
            indices = getattr(delta, "indices", None)
            delta_jp_keys = getattr(delta, "jp_keys", None)
            if not hasattr(self, "_original_jp_by_uid") or self._original_jp_by_uid is None:
                self._original_jp_by_uid = {}
            if not hasattr(self, "_modified_box_uids"):
                self._modified_box_uids = set()
            if is_insert:
                if indices is not None and len(indices) == len(delta.snapshots):
                    iter_pairs = list(zip(indices, delta.snapshots))
                    self.current_box_idx = indices[0] if indices else delta.box_index
                else:
                    iter_pairs = [(delta.box_index + offset, snap) for offset, snap in enumerate(delta.snapshots)]
                    self.current_box_idx = delta.box_index
                for offset, (idx, snap) in enumerate(iter_pairs):
                    inserted_box = self.current_doc.insert_box(idx, snap)
                    new_uid = _get_box_uid(inserted_box)
                    jp_val = (
                        delta_jp_keys[offset]
                        if isinstance(delta_jp_keys, list) and offset < len(delta_jp_keys)
                        else None
                    )
                    if new_uid is not None:
                        self._modified_box_uids.add(new_uid)
                        if jp_val:
                            self._original_jp_by_uid[new_uid] = jp_val
                            if hasattr(self, "sync_manager") and self.sync_manager is not None:
                                self.sync_manager.register_jp_key(new_uid, jp_val)
            else:
                if indices is not None:
                    delete_indices = list(indices)
                else:
                    delete_indices = list(range(delta.box_index, delta.box_index + len(delta.snapshots)))
                deleted_uids = [
                    _get_box_uid(self.current_doc.boxes[i])
                    for i in delete_indices
                    if 0 <= i < len(self.current_doc.boxes)
                ]
                self.current_doc.delete_boxes(delete_indices)
                for duid in deleted_uids:
                    if duid is not None:
                        self._original_jp_by_uid.pop(duid, None)
                        self._modified_box_uids.discard(duid)
                        if hasattr(self, "_locked_box_uids"):
                            self._locked_box_uids.discard(duid)
                if deleted_uids and hasattr(self, "sync_manager") and self.sync_manager is not None:
                    if hasattr(self.sync_manager, "unregister_jp_keys"):
                        self.sync_manager.unregister_jp_keys(deleted_uids)
                target_box = indices[0] if indices else delta.box_index
                self.current_box_idx = max(0, min(target_box, len(self.current_doc.boxes) - 1))
            target_p = target_file or self.current_file_path
            if target_p and hasattr(self, "open_documents"):
                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
                    if hasattr(self, "_locked_box_uids"):
                        self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
            self._resync_box_indices_from_uids()
            self._mark_document_dirty(target_file or self.current_file_path)
            if refresh_ui:
                self._update_views()
                self._sync_clean_view_to_current_box()
                self._dirty_state_changed()
        elif isinstance(delta, PlainTextDelta):
            target_tx = delta.old_content if reverse else delta.new_content
            target_file = Path(delta.file_path) if delta.file_path else None
            if not self._ensure_delta_target_active(target_file):
                return False
            self._plain_text_content = target_tx
            target_p = target_file or self.current_file_path
            if target_p and hasattr(self, "open_documents"):
                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["plain_text"] = target_tx
            self._mark_document_dirty(target_p)
            if refresh_ui:
                self._update_views()
        elif isinstance(delta, BulkFileDelta):
            applied_files: List[Tuple[Path, bool, Any, Optional[str], bool, Optional[str]]] = []
            active_k = self._find_open_doc_key(self.current_file_path) if self.current_file_path else None
            active_updated = False
            try:
                for item in delta.per_file:
                    is_bundle = len(item) >= 4 and bool(item[3])
                    fpath_str = item[0]
                    fp = Path(fpath_str).resolve()
                    if is_bundle:
                        orig_bak_str = item[1]
                        mod_bak_str = item[2]
                        src_bak = orig_bak_str if reverse else mod_bak_str
                        prev_bak = mod_bak_str if reverse else orig_bak_str
                        self._restore_bundle_atomic(src_bak, fp)
                        applied_files.append((fp, True, prev_bak, None, False, None))

                        open_k = self._find_open_doc_key(fp)
                        if open_k and open_k in self.open_documents:
                            _ok, was_active = self._sync_open_bundle_after_disk_restore(open_k, fp, active_k)
                            if was_active:
                                active_updated = True
                    else:
                        old_tx = item[1]
                        new_tx = item[2]
                        text_to_set = old_tx if reverse else new_tx
                        prev_text = new_tx if reverse else old_tx
                        open_k = self._find_open_doc_key(fp)
                        doc_entry = self.open_documents.get(open_k, {}) if open_k else {}
                        enc = doc_entry.get("encoding")
                        has_bom = doc_entry.get("has_bom")
                        nl = doc_entry.get("newline")
                        if enc is None and fp.is_file():
                            try:
                                det = read_text_file_strictly(fp)
                                enc = det.encoding
                                has_bom = det.has_bom if has_bom is None else has_bom
                                nl = det.newline if nl is None else nl
                            except Exception:
                                enc = "utf-8"
                        enc = enc or "utf-8"
                        has_bom = bool(has_bom) if has_bom is not None else False
                        if has_bom or (nl and nl != "\n"):
                            write_atomic_utf8(fp, text_to_set, encoding=enc, has_bom=has_bom, newline=nl)
                        else:
                            write_atomic_utf8(fp, text_to_set, encoding=enc)
                        applied_files.append((fp, False, prev_text, enc, has_bom, nl))

                        if open_k and open_k in self.open_documents:
                            _ok, was_active = self._sync_open_text_after_disk_restore(open_k, fp, text_to_set, active_k)
                            if was_active:
                                active_updated = True
            except Exception as ex:
                self.logger.error("File I/O", f"Failed applying bulk delta: {ex}")
                rollback_disk_failures: List[Tuple[Path, str]] = []
                rollback_reload_failures: List[Tuple[Path, str]] = []
                # S5/S9b: Rollback applied files in reverse order to ensure all-or-nothing transaction safety
                for rolled_fp, is_bdl, prev_val, r_enc, r_bom, r_nl in reversed(applied_files):
                    try:
                        open_k = self._find_open_doc_key(rolled_fp)
                        if is_bdl:
                            self._restore_bundle_atomic(prev_val, rolled_fp)
                            if open_k and open_k in self.open_documents:
                                rb_ok, _ = self._sync_open_bundle_after_disk_restore(open_k, rolled_fp, active_k)
                                if not rb_ok:
                                    rollback_reload_failures.append((rolled_fp, "bundle cache reload failed"))
                        else:
                            if r_bom or (r_nl and r_nl != "\n"):
                                write_atomic_utf8(rolled_fp, prev_val, encoding=r_enc, has_bom=r_bom, newline=r_nl)
                            else:
                                write_atomic_utf8(rolled_fp, prev_val, encoding=r_enc)
                            if open_k and open_k in self.open_documents:
                                rb_ok, _ = self._sync_open_text_after_disk_restore(open_k, rolled_fp, prev_val, active_k)
                                if not rb_ok:
                                    rollback_reload_failures.append((rolled_fp, "v2 cache reload failed"))
                    except Exception as rb_ex:
                        self.logger.critical("File I/O", f"Rollback failed for '{rolled_fp}': {rb_ex}")
                        rollback_disk_failures.append((rolled_fp, str(rb_ex)))
                if rollback_disk_failures or rollback_reload_failures:
                    detail_parts = []
                    if rollback_disk_failures:
                        detail_parts.append(
                            f"Disk rollback failed for {len(rollback_disk_failures)} file(s): "
                            + ", ".join(p.name for p, _ in rollback_disk_failures)
                        )
                    if rollback_reload_failures:
                        detail_parts.append(
                            f"Cache reload failed (stale_disk_diverged set) for {len(rollback_reload_failures)} file(s): "
                            + ", ".join(p.name for p, _ in rollback_reload_failures)
                        )
                    err_text = f"Failed applying bulk file changes:\n{ex}\n\n" + "\n".join(detail_parts)
                    if hasattr(self, "set_status"):
                        self.set_status("Undo/Redo rollback incomplete — see error details.", is_error=True)
                    messagebox.showerror("Undo/Redo Error", err_text)
                else:
                    messagebox.showerror(
                        "Undo/Redo Error",
                        f"Failed applying bulk file changes:\n{ex}\n\nOperation was safely rolled back."
                    )
                raise

            if active_updated and refresh_ui:
                self._update_views()
                self._dirty_state_changed()
                if hasattr(self, "_sync_edit_menu_states"):
                    self._sync_edit_menu_states()

        if prev_caret:
            try:
                target_w = self._get_active_text_widget()
                if target_w and target_w.winfo_exists():
                    target_w.mark_set(tk.INSERT, prev_caret)
            except Exception:
                pass
        return True

    def _sync_edit_menu_states(self) -> None:
        """Dynamically update Undo/Redo labels and states in Edit menu."""
        if not hasattr(self, "edit_menu"):
            return
        try:
            cur_fp = str(self.current_file_path) if self.current_file_path else None
            can_u = self.undo_journal.can_undo(cur_fp)
            u_lbl = self.undo_journal.undo_label(cur_fp)
            self.edit_menu.entryconfigure(0, label=f"Undo {u_lbl}" if u_lbl else "Undo", state="normal" if can_u else "disabled")
            can_r = self.undo_journal.can_redo(cur_fp)
            r_lbl = self.undo_journal.redo_label(cur_fp)
            self.edit_menu.entryconfigure(1, label=f"Redo {r_lbl}" if r_lbl else "Redo", state="normal" if can_r else "disabled")
        except Exception:
            pass

    # -------------------------------------------------------------------------
    # Left Dock Tabs & Opened Files Cache Actions (#3B)
    # -------------------------------------------------------------------------
    def _switch_dock_tab(self, tab_name: str) -> None:
        """Switch left dock between Search Results and Opened Files."""
        self._left_dock_tab = tab_name
        t = self.theme
        active_fg = best_contrast_fg(t["misora_pink"])
        normal_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")

        if tab_name == "files":
            self.tab_search_frame.pack_forget()
            self.tab_files_frame.pack(fill="both", expand=True)
            self.btn_tab_files.configure(bg=t["misora_pink"], fg=active_fg)
            self.btn_tab_search.configure(bg=t["bg_panel"], fg=normal_fg)
            self._refresh_opened_files_list()
        else:
            self.tab_files_frame.pack_forget()
            self.tab_search_frame.pack(fill="both", expand=True)
            self.btn_tab_search.configure(bg=t["misora_pink"], fg=active_fg)
            self.btn_tab_files.configure(bg=t["bg_panel"], fg=normal_fg)

    def _set_left_panel_visible(self, visible: bool) -> None:
        """Show or hide left_frame via h_paned.forget/add without destroying child widgets or rebuilding views (U03)."""
        if not hasattr(self, "h_paned") or not self.h_paned.winfo_exists():
            return
        if not hasattr(self, "left_frame") or not self.left_frame.winfo_exists():
            return
        panes = [str(p) for p in self.h_paned.panes()]
        if visible:
            self._dock_collapsed = False
            if hasattr(self, "var_show_left_panel"):
                self.var_show_left_panel.set(True)
            if hasattr(self, "btn_reopen_left") and self.btn_reopen_left.winfo_exists():
                self.btn_reopen_left.pack_forget()
            target_w = max(160, int(getattr(self, "_left_dock_width", 340) or 340))
            if str(self.left_frame) not in panes:
                if hasattr(self, "right_frame") and self.right_frame.winfo_exists() and str(self.right_frame) in panes:
                    self.h_paned.add(self.left_frame, before=self.right_frame, minsize=160, width=target_w, stretch="never")
                else:
                    self.h_paned.add(self.left_frame, minsize=160, width=target_w, stretch="never")
            self.h_paned.paneconfigure(self.left_frame, minsize=160, width=target_w)
            try:
                self.h_paned.sash_place(0, target_w, 0)
            except Exception:
                pass
        else:
            if str(self.left_frame) in panes:
                current_w = self.left_frame.winfo_width()
                if current_w >= 100:
                    self._left_dock_width = current_w
                self.h_paned.forget(self.left_frame)
            self._dock_collapsed = True
            if hasattr(self, "var_show_left_panel"):
                self.var_show_left_panel.set(False)
            if hasattr(self, "btn_reopen_left") and self.btn_reopen_left.winfo_exists():
                if not self._is_widget_packed(self.btn_reopen_left):
                    if hasattr(self, "v_paned") and self.v_paned.winfo_exists() and self._is_widget_packed(self.v_paned):
                        self.btn_reopen_left.pack(side="left", anchor="n", padx=(2, 2), pady=(6, 2), before=self.v_paned)
                    else:
                        self.btn_reopen_left.pack(side="left", anchor="n", padx=(2, 2), pady=(6, 2))

    def _on_toggle_left_panel(self) -> None:
        """Toggle Left Panel visibility from View > Show Left Panel menu checkbutton (U03)."""
        show = bool(self.var_show_left_panel.get()) if hasattr(self, "var_show_left_panel") else True
        self._set_left_panel_visible(show)

    def _toggle_dock_collapse(self) -> None:
        """Toggle left dock between hidden (0px forgotten from h_paned) and expanded (U03)."""
        is_collapsed = bool(getattr(self, "_dock_collapsed", False))
        self._set_left_panel_visible(is_collapsed)

    def _refresh_opened_files_list(self) -> None:
        """Re-render the list of cached opened files in the Opened Files dock tab."""
        if not hasattr(self, "txt_opened_files"):
            return
        self.txt_opened_files.config(state="normal")
        self.txt_opened_files.delete("1.0", tk.END)
        self._opened_files_line_map: Dict[int, Path] = {}

        count = len(self.open_documents)
        self.lbl_files_title.config(text=f"Opened Files ({count})")

        for idx, (fpath, info) in enumerate(self.open_documents.items(), start=1):
            line_no = idx
            self._opened_files_line_map[line_no] = fpath
            is_active = (fpath == self.current_file_path)
            is_dirty = bool(info.get("dirty", False))

            prefix = "● " if is_active else "  "
            dirty_mark = "* " if is_dirty else "  "
            tag_name = "file_active" if is_active else ("file_dirty" if is_dirty else "file_normal")

            self.txt_opened_files.insert(tk.END, prefix, ("file_close",))
            self.txt_opened_files.insert(tk.END, dirty_mark, ("file_dirty" if is_dirty else "file_dim",))
            self.txt_opened_files.insert(tk.END, fpath.name, (tag_name,))

            boxes = info.get("boxes_count", 0)
            detail = f" ({boxes} boxes)" if boxes else f" ({fpath.suffix})"
            self.txt_opened_files.insert(tk.END, detail, ("file_dim",))
            self.txt_opened_files.insert(tk.END, "  [×]\n", ("file_close",))

        self.txt_opened_files.config(state="disabled")

    def _on_opened_files_click(self, event: tk.Event) -> str:
        """Clicking an opened file switches to it; clicking [×] closes it."""
        idx_str = self.txt_opened_files.index(f"@{event.x},{event.y}")
        line_no = int(idx_str.split(".")[0])
        col_no = int(idx_str.split(".")[1])
        fpath = getattr(self, "_opened_files_line_map", {}).get(line_no)
        if not fpath:
            return "break"

        line_text = self.txt_opened_files.get(f"{line_no}.0", f"{line_no}.end")
        if "[×]" in line_text and col_no >= line_text.rfind("[×]"):
            self.close_file(fpath)
        else:
            if fpath != self.current_file_path:
                self.open_file(fpath)
        return "break"

    def _prune_document_caches(
        self,
        file_path: Optional[Union[str, Path]],
        doc: Optional[Any],
        extra_uids: Optional[Iterable[Any]] = None,
    ) -> None:
        """Prune all document-scoped MTL & XUAT JP caches for a closed or reloaded document (BUG-03 / BONUS-01)."""
        fp_str = str(Path(file_path).resolve()) if file_path else ""
        doc_id = id(doc) if doc is not None else None
        meta_key = self._norm_meta_path_key(file_path) if file_path else ""
        if meta_key and hasattr(self, "_original_metadata_by_path"):
            self._original_metadata_by_path.pop(meta_key, None)

        doc_uids: Set[Any] = set()
        if doc is not None and getattr(doc, "boxes", None):
            for b in doc.boxes:
                u = _get_box_uid(b)
                if u is not None:
                    doc_uids.add(u)
        if extra_uids is not None:
            for u in extra_uids:
                if u is not None:
                    doc_uids.add(u)

        # Exclude any UIDs still referenced by other open documents
        other_uids: Set[Any] = set()
        for open_p, open_entry in getattr(self, "open_documents", {}).items():
            if fp_str and str(Path(open_p).resolve()) == fp_str:
                continue
            if not isinstance(open_entry, dict):
                continue
            other_doc = open_entry.get("doc")
            if other_doc is doc:
                continue
            if other_doc is not None and getattr(other_doc, "boxes", None):
                for ob in other_doc.boxes:
                    ou = _get_box_uid(ob)
                    if ou is not None:
                        other_uids.add(ou)
            other_jp = open_entry.get("original_jp_by_uid")
            if isinstance(other_jp, dict):
                other_uids.update(other_jp.keys())
        uids_to_prune = doc_uids - other_uids

        def _matches_ctx(k: Any) -> bool:
            if not isinstance(k, tuple) or len(k) < 2:
                return False
            if fp_str and k[0] == fp_str:
                return True
            if doc_id is not None and k[1] == doc_id:
                return True
            return False

        for attr in ("_mtl_all_results", "_mtl_all_statuses", "_mtl_all_errors"):
            mapping = getattr(self, attr, None)
            if isinstance(mapping, dict):
                for k in [key for key in mapping if _matches_ctx(key)]:
                    mapping.pop(k, None)

        req_seqs = getattr(self, "_mtl_all_req_seqs", None)
        if isinstance(req_seqs, dict) and uids_to_prune:
            for k in [key for key in req_seqs if isinstance(key, tuple) and key and key[0] in uids_to_prune]:
                req_seqs.pop(k, None)

        latest_seq_map = getattr(self, "_latest_applied_mtl_seq", None)
        if isinstance(latest_seq_map, dict) and uids_to_prune:
            for u in uids_to_prune:
                latest_seq_map.pop(u, None)

        last_ctx = getattr(self, "_mtl_all_last_ctx", None)
        if last_ctx is not None and _matches_ctx(last_ctx):
            self._mtl_all_last_ctx = None

        is_active_match = (
            (fp_str and str(getattr(self, "current_file_path", "") or "") == fp_str)
            or (doc is not None and getattr(self, "current_doc", None) is doc)
        )
        if is_active_match:
            self._mtl_all_selected_uid = None
            self._mtl_all_block_ranges = []
            self._mtl_all_last_ctx = None
            self._mtl_drawer_active_context = None
            if hasattr(self, "_mtl_drawer_latest_seq") and isinstance(self._mtl_drawer_latest_seq, dict):
                self._mtl_drawer_latest_seq.clear()

        if hasattr(self, "sync_manager") and self.sync_manager is not None and uids_to_prune:
            if hasattr(self.sync_manager, "unregister_jp_keys"):
                self.sync_manager.unregister_jp_keys(uids_to_prune)

    def _reset_editor_to_empty_state(self) -> None:
        """Reset active editor state cleanly when no open tab can be activated (MAP-014/039)."""
        self._current_project_path = None
        self.current_file_path = None
        self.current_doc = None
        self.current_unity_env = None
        self.current_text_obj = None
        self.is_bundle_file = False
        self.is_dirty = False
        self._plain_text_content = ""
        self._locked_boxes = set()
        self._locked_box_uids = set()
        self._modified_boxes = set()
        self._modified_box_uids = set()
        self._original_box_texts = {}
        self._original_jp_by_uid = {}
        if hasattr(self, "_selected_boxes") and isinstance(self._selected_boxes, set):
            self._selected_boxes.clear()
        if hasattr(self, "_clear_hidden_box0_widgets"):
            self._clear_hidden_box0_widgets()
        if hasattr(self, "_reset_speaker_pin"):
            self._reset_speaker_pin(notify=False)
        self._as_highlighted_idx = None
        if hasattr(self, "_clear_card_registry"):
            self._clear_card_registry()  # S4: prune stale card refs before view reset
        if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
            self.undo_journal.set_active_file("")
        self._update_views()
        self._sync_edit_menu_states()
        try:
            self.title(self._build_window_title())
        except Exception:
            pass
        if getattr(self, "lbl_status", None) is not None:
            try:
                self.lbl_status.config(text="Ready. No files open.")
            except tk.TclError:
                pass

