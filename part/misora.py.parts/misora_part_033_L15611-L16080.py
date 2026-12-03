            confirm_msg += "\n\nProceed with replacement?"
            ans = messagebox.askyesno(
                "Confirm Multi-File Replace All",
                confirm_msg,
                default=messagebox.NO,
                icon=messagebox.WARNING
            )
            if not ans:
                return

            replaced_files_count = 0
            per_file_deltas: List[Any] = []
            replace_errors: List[Tuple[str, str]] = []
            refresh_errors: List[Tuple[str, str]] = []
            cross_segment_skipped_count = 0
            pre_replace_snapshots: Dict[Path, Dict[str, Any]] = {}
            dirty_open_set = set(dirty_open)

            for fpath in matching_files:
                try:
                    if fpath.suffix.lower() in (".unity3d", ".asset"):
                        bundle_env = None
                        try:
                            doc, bundle_env, obj, _ = load_bundle_story(fpath)
                            rep_fp = self._extract_or_compute_bundle_fingerprint(doc, fpath)
                            open_k = self._find_open_doc_key(fpath)
                            locked_uids = set()
                            if open_k and open_k in self.open_documents:
                                entry = self.open_documents[open_k]
                                old_doc = entry.get("doc")
                                old_locked_uids = set(entry.get("locked_box_uids", set()) or ())
                                old_jp_by_uid = dict(entry.get("original_jp_by_uid", {}) or {})
                                old_modified_uids = set(entry.get("modified_box_uids", set()) or {})
                                was_dirty = open_k in dirty_open_set
                                if old_doc is not None:
                                    if old_locked_uids or not was_dirty:
                                        ok, mapped_locked_uids, _, _, err_reason = self._snapshot_and_remap_doc_metadata(
                                            old_doc, entry, doc, allow_unlocked_mismatch=was_dirty
                                        )
                                        if not ok:
                                            replace_errors.append((str(fpath), f"Aborted ({err_reason})"))
                                            if getattr(self, "logger", None):
                                                self.logger.warning(
                                                    "Search",
                                                    f"Aborted Replace All for '{fpath}': {err_reason}",
                                                )
                                            continue
                                        locked_uids = mapped_locked_uids
                                    pre_replace_snapshots[open_k] = {
                                        "doc": old_doc,
                                        "locked_box_uids": old_locked_uids,
                                        "original_jp_by_uid": old_jp_by_uid,
                                        "modified_box_uids": old_modified_uids,
                                        "was_dirty": was_dirty,
                                    }
                            elif open_k is not None and open_k == active_k:
                                locked_uids = set(getattr(self, "_locked_box_uids", set()) or ())

                            modified = False
                            for idx, _box in enumerate(doc.boxes):
                                b_uid = _get_box_uid(_box)
                                if b_uid is not None and b_uid in locked_uids:
                                    continue
                                box_mod, _, skipped_cross = self._replace_box_preserving_segments(
                                    doc,
                                    idx,
                                    matcher,
                                    replace_text,
                                    is_regex=use_regex,
                                    ignore_ws=ignore_ws,
                                )
                                if skipped_cross:
                                    cross_segment_skipped_count += 1
                                if box_mod:
                                    modified = True

                            if modified:
                                bak_dir = self._get_backup_dir()
                                orig_bak_path = make_collision_resistant_backup_path(fpath, bak_dir, tag="orig")
                                shutil.copy2(fpath, orig_bak_path)

                                save_bundle_story(
                                    bundle_env,
                                    obj,
                                    doc,
                                    fpath,
                                    backup_dir=None,
                                    expected_source_sha256=(rep_fp.sha256 if rep_fp is not None else None),
                                )

                                mod_bak_path = make_collision_resistant_backup_path(fpath, bak_dir, tag="mod")
                                shutil.copy2(fpath, mod_bak_path)

                                if open_k and open_k in pre_replace_snapshots:
                                    pre_replace_snapshots[open_k]["expected_doc"] = doc

                                per_file_deltas.append((str(fpath), str(orig_bak_path), str(mod_bak_path), True))
                                replaced_files_count += 1
                        finally:
                            if bundle_env is not None:
                                dispose_unity_env(bundle_env)
                    else:
                        decoded = read_text_file_strictly(fpath)
                        old_txt = decoded.text
                        if matcher(old_txt):
                            new_txt, _ = self._apply_compiled_replacement(
                                old_txt, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=0
                            )
                            bak_dir = self._get_backup_dir()
                            bak_path = make_collision_resistant_backup_path(fpath, bak_dir, tag="bak")
                            shutil.copy2(fpath, bak_path)
                            if decoded.has_bom or (decoded.newline and decoded.newline != "\n"):
                                write_atomic_utf8(
                                    fpath,
                                    new_txt,
                                    encoding=decoded.encoding,
                                    has_bom=decoded.has_bom,
                                    newline=decoded.newline,
                                )
                            else:
                                write_atomic_utf8(fpath, new_txt, encoding=decoded.encoding)
                            per_file_deltas.append((str(fpath), old_txt, new_txt))
                            replaced_files_count += 1
                except Exception as ex:
                    replace_errors.append((str(fpath), str(ex)))
                    if getattr(self, "logger", None):
                        self.logger.error("Search", f"Failed replacing in {fpath}: {ex}")

            # Refresh ALL affected open document caches (including inactive tabs) & do NOT mark disk-saved files dirty
            for item in per_file_deltas:
                fpath_str = item[0]
                fp = Path(fpath_str).resolve()
                open_k = self._find_open_doc_key(fp)
                if open_k and open_k in self.open_documents:
                    entry = self.open_documents[open_k]
                    is_bdl = len(item) >= 4 and bool(item[3])
                    if is_bdl:
                        try:
                            b_doc, b_env, b_obj, _ = load_bundle_story(fp)
                            new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, fp)
                            snap = pre_replace_snapshots.get(open_k)
                            old_doc = snap["doc"] if snap else entry.get("doc")
                            old_env = entry.get("env")
                            old_jp_map = snap["original_jp_by_uid"] if snap else entry.get("original_jp_by_uid", {})
                            old_uids_set: Set[int] = set()
                            if isinstance(old_jp_map, dict):
                                for u in old_jp_map.keys():
                                    if u is not None:
                                        old_uids_set.add(u)
                            if old_doc is not None and getattr(old_doc, "boxes", None):
                                for ob in old_doc.boxes:
                                    ou = _get_box_uid(ob)
                                    if ou is not None:
                                        old_uids_set.add(ou)
                            old_uids = list(old_uids_set)

                            expected_doc = snap.get("expected_doc") if snap else None
                            was_dirty = bool(snap.get("was_dirty")) if snap else False
                            if snap is not None and old_doc is not None:
                                remap_ok, new_locked_uids, new_jp_by_uid, new_mod_uids, remap_err = (
                                    self._snapshot_and_remap_doc_metadata(
                                        old_doc,
                                        snap,
                                        b_doc,
                                        expected_doc=expected_doc,
                                        allow_unlocked_mismatch=was_dirty,
                                    )
                                )
                                if not remap_ok:
                                    raise RuntimeError(f"Post-replace reload verification failed: {remap_err}")
                            else:
                                new_locked_uids = set(entry.get("locked_box_uids", set()) or ())
                                new_jp_by_uid = {
                                    _get_box_uid(b): b.clean_text
                                    for b in (getattr(b_doc, "boxes", None) or [])
                                    if _get_box_uid(b) is not None
                                }
                                new_mod_uids = set()

                            has_prune = hasattr(self, "_prune_document_caches")
                            if has_prune:
                                self._prune_document_caches(open_k, old_doc, extra_uids=old_uids)
                            if old_env is not None and old_env is not b_env:
                                dispose_unity_env(old_env)

                            sync_mgr = getattr(self, "sync_manager", None)
                            if sync_mgr is not None:
                                if not has_prune and hasattr(sync_mgr, "unregister_jp_keys") and old_uids:
                                    sync_mgr.unregister_jp_keys(old_uids)
                                if hasattr(sync_mgr, "register_jp_keys"):
                                    sync_mgr.register_jp_keys(new_jp_by_uid)
                                elif hasattr(sync_mgr, "register_jp_key"):
                                    for b_uid, jp_txt in new_jp_by_uid.items():
                                        sync_mgr.register_jp_key(b_uid, jp_txt)

                            entry["doc"] = b_doc
                            entry["env"] = b_env
                            entry["obj"] = b_obj
                            entry["dirty"] = False
                            entry["stale_disk_diverged"] = False
                            entry["source_fingerprint"] = new_fp
                            entry["boxes_count"] = len(b_doc.boxes)
                            entry["locked_box_uids"] = set(new_locked_uids)
                            entry["original_jp_by_uid"] = dict(new_jp_by_uid)
                            entry["modified_box_uids"] = set(new_mod_uids)
                            if b_doc.boxes:
                                entry["current_box_idx"] = max(0, min(int(entry.get("current_box_idx", 0)), len(b_doc.boxes) - 1))
                            else:
                                entry["current_box_idx"] = 0
                                entry["is_box0_active"] = False
                            self._record_saved_checkpoint(open_k, b_doc)
                            if open_k == active_k:
                                self.current_doc = b_doc
                                self.current_unity_env = b_env
                                self.current_text_obj = b_obj
                                self.is_dirty = False
                                self._locked_box_uids = set(new_locked_uids)
                                self._original_jp_by_uid = dict(new_jp_by_uid)
                                self._modified_box_uids = set(new_mod_uids)
                                self.current_box_idx = entry["current_box_idx"]
                                self.is_box0_active = bool(entry.get("is_box0_active", False) and b_doc.has_metadata())
                                if hasattr(self, "_resync_box_indices_from_uids"):
                                    self._resync_box_indices_from_uids()
                        except Exception as ex_refresh:
                            entry["stale_disk_diverged"] = True
                            refresh_errors.append(
                                (str(fp), f"Cache refresh failed (stale_disk_diverged): {ex_refresh}")
                            )
                            if getattr(self, "logger", None):
                                self.logger.error("Search", f"Failed refreshing bundle cache for {fp}: {ex_refresh}")
                    else:
                        new_txt = item[2]
                        entry["plain_text"] = new_txt
                        entry["dirty"] = False
                        entry["stale_disk_diverged"] = False
                        self._record_saved_checkpoint(open_k, None, plain_text=new_txt)
                        if open_k == active_k:
                            self._plain_text_content = new_txt
                            self.is_dirty = False

            if per_file_deltas:
                self.undo_journal.record(
                    BulkFileDelta(
                        description=f"Replace '{find_text}' -> '{replace_text}' in {len(per_file_deltas)} files",
                        per_file=per_file_deltas,
                    )
                )

            if active_k and any(Path(it[0]).resolve() == active_k for it in per_file_deltas):
                self._update_views()
                self._dirty_state_changed()

            all_issues = scan_errors + replace_errors + refresh_errors
            status_msg = f"Bulk Replace Complete: Updated {replaced_files_count} file(s)."
            summary_msg = f"Successfully replaced '{find_text}' across {replaced_files_count} file(s)."
            if cross_segment_skipped_count > 0:
                status_msg += f" ({cross_segment_skipped_count} cross-segment skipped)"
                summary_msg += (
                    f"\n\nSkipped {cross_segment_skipped_count} cross-segment match(es) "
                    f"to preserve pause boundaries."
                )
            if all_issues:
                issue_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in all_issues[:8])
                if len(all_issues) > 8:
                    issue_lines += f"\n  ... and {len(all_issues) - 8} more (see log)"
                status_msg += f" | {len(all_issues)} warning(s)/error(s)"
                summary_msg += f"\n\nWarnings / Errors ({len(all_issues)}):\n{issue_lines}"

            self.lbl_status.config(text=status_msg)
            if getattr(self, "logger", None):
                self.logger.info(
                    "Search",
                    f"Bulk replaced '{find_text}' -> '{replace_text}' in {replaced_files_count} file(s) "
                    f"(issues={len(all_issues)}, cross_seg_skipped={cross_segment_skipped_count})",
                )
            messagebox.showinfo("Replace All Complete", summary_msg)

    # -------------------------------------------------------------------------
    # Undo / Redo Actions (#3A)
    # -------------------------------------------------------------------------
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

