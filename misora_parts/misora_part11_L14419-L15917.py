# misora.py PART 11/19 | ORIG L14419-L15917/25845 | SHA:fa13ca30b83a
# SYMS: L14419:MisoraApp._clearable_xuat_sets, L14441:MisoraApp._sync_modified_boxes_to_xuat, L14534:MisoraApp._box_structural_signature, L14552:MisoraApp._build_doc_structural_signatures, L14567:MisoraApp._snapshot_and_remap_doc_metadata, L14677:MisoraApp._reload_diverged_entry_from_disk, L14795:MisoraApp._handle_stale_disk_diverged_before_save, L14835:MisoraApp.on_save, L15020:MisoraApp._save_active_document_state, L15059:MisoraApp._find_open_doc_key, L15076:MisoraApp._save_document_entry, L15178:MisoraApp.on_reload, L15185:MisoraApp.on_start_search, L15331:MisoraApp._reset_search_results_state, L15343:MisoraApp.on_cancel_search, L15355:MisoraApp._run_background_search, L15447:MisoraApp._process_search_queue, L15559:MisoraApp._render_search_results, L15622:MisoraApp._on_results_click, L15641:MisoraApp._on_results_step, L15654:MisoraApp._select_result_index, L15742:MisoraApp.on_clear_search, L15755:MisoraApp._sync_recent_files_menu, L15776:MisoraApp._clear_recent_files, L15781:MisoraApp.on_open_file, L15819:MisoraApp.on_open_folder, L15828:MisoraApp._get_project_display_path, L15844:MisoraApp._on_folder_path_var_trace, L15861:MisoraApp._sync_scope_widgets, L15895:MisoraApp.on_browse_scope_path, L15903:MisoraApp.on_browse_project_folder

    @staticmethod
    def _clearable_xuat_sets(result: BatchSyncResult, meta: Dict[str, Any], extra_uids: Optional[Set[int]] = None) -> Tuple[Set[int], Set[int], Set[str]]:
        """Map BatchSyncResult token outcomes back to clearable UIDs, indices, and retained failed tokens."""
        clearable_tokens = result.succeeded_tokens | result.unmatched_tokens
        failed_tokens = (
            result.conflict_skipped_tokens
            | result.freshness_failed_tokens
            | result.io_failed_tokens
        )
        clearable_uids: Set[int] = {
            uid for tok, uid in meta["token_to_uid"].items()
            if uid is not None and tok in clearable_tokens
        } | set(meta["ineligible_uids"]) | (set(extra_uids) if extra_uids else set())

        clearable_indices: Set[int] = set(meta["ineligible_indices"])
        for tok in clearable_tokens:
            clearable_indices.update(meta["token_to_indices"].get(tok, ()))
        for uid, idxs in meta["uid_to_indices"].items():
            if uid in clearable_uids:
                clearable_indices.update(idxs)
        return clearable_uids, clearable_indices, failed_tokens

    def _sync_modified_boxes_to_xuat(
        self,
        doc: Any,
        boxes_or_indices: Iterable[Any],
        orig_jp_map: Dict[int, str],
        backup_dir: Optional[Path] = None,
    ) -> Tuple[BatchSyncResult, Dict[str, Any]]:
        """
        Synchronize modified boxes to XUAT dictionaries in a single bounded pass (S11b2 / Q-02b)
        with immutable JP keys, strict Translation\\en\\Text alignment, single batched conflict gate,
        pre-write freshness check, and granular outcome reporting.
        """
        targets, meta = self._build_xuat_batch_targets(doc, boxes_or_indices, orig_jp_map)
        ineligible_count = int(meta.get("ineligible_box_count", 0) or 0)
        if not self.var_sync_xuat.get() or not self.xuat_search_roots or not doc or not getattr(doc, "boxes", None):
            return BatchSyncResult(), meta
        if not targets:
            if ineligible_count > 0:
                self.logger.info(
                    "XUAT Sync",
                    f"Synced 0/0 box(es) across 0 XUAT file(s) in 0.000s (scanned 0 files, 0 lines); "
                    f"skipped {ineligible_count} ineligible box(es) without JP key",
                )
            return BatchSyncResult(), meta

        def _prompt_c1_batch(conflicts: List[BatchConflictItem]) -> bool:
            if len(conflicts) == 1:
                c = conflicts[0]
                files_str = ", ".join(c.matched_files)
                prompt_msg = (
                    f"Conflicting translations found in XUAT dictionaries for:\n"
                    f"'{c.jp_key}'\n\n"
                    f"Conflicting file(s): {files_str}\n\n"
                    f"Do you want to overwrite all occurrences with:\n"
                    f"'{c.new_english}'?"
                )
            else:
                preview_lines = [
                    f"- '{c.jp_key}' ({', '.join(c.matched_files)})"
                    for c in conflicts[:8]
                ]
                if len(conflicts) > 8:
                    preview_lines.append(f"...and {len(conflicts) - 8} more key(s)")
                prompt_msg = (
                    f"Conflicting translations found in XUAT dictionaries for {len(conflicts)} keys:\n"
                    + "\n".join(preview_lines)
                    + "\n\nDo you want to overwrite all conflicting occurrences with the new translations?"
                )
            return bool(messagebox.askyesno("XUAT Translation Conflict", prompt_msg))

        result = self.sync_manager.batch_sync(
            targets=targets,
            search_roots=self.xuat_search_roots,
            backup=True,
            backup_dir=backup_dir,
            conflict_callback=_prompt_c1_batch,
            is_excluded_fn=_is_excluded_xuat_file,
            resolve_roots_fn=resolve_xuat_text_roots,
            backup_path_fn=make_collision_resistant_backup_path,
        )

        if result.c3_conflict_keys:
            self.logger.warning(
                "XUAT Sync",
                f"Skipped C3 (Same-JP/Different-EN) conflict key(s) and retained boxes for retry: {', '.join(result.c3_conflict_keys)}",
            )
        if result.c1_declined_keys:
            self.logger.warning(
                "XUAT Sync",
                f"Skipped declined C1 conflict key(s) and retained boxes for retry: {', '.join(result.c1_declined_keys)}",
            )
        if result.freshness_aborted_files:
            self.logger.warning(
                "XUAT Sync",
                f"Aborted Stage 4 freshness-modified XUAT file(s) and retained boxes for retry: {', '.join(result.freshness_aborted_files)}",
            )
        if result.io_failed_files:
            self.logger.warning(
                "XUAT Sync",
                f"Failed atomic write on XUAT file(s) and retained boxes for retry: {', '.join(result.io_failed_files)}",
            )

        ineligible_suffix = f"; skipped {ineligible_count} ineligible box(es) without JP key" if ineligible_count > 0 else ""
        self.logger.info(
            "XUAT Sync",
            f"Synced {len(result.succeeded_tokens)}/{len(targets)} box(es) across {len(result.synced_files)} XUAT file(s) "
            f"in {result.elapsed_seconds:.3f}s (scanned {result.files_scanned} files, {result.total_lines_scanned} lines){ineligible_suffix}",
        )
        return result, meta

    # -------------------------------------------------------------------------
    # Save & Patch Actions (Byte-Exact In-Place Repack)
    # -------------------------------------------------------------------------
    @staticmethod
    def _box_structural_signature(
        box: Any,
        text_override: Optional[str] = None,
    ) -> Tuple[str, str, int, str, Tuple[int, ...]]:
        """Build per-box structural identity signature (MAP-011 / DEC-21)."""
        kind = str(getattr(box, "kind", "") or "")
        speaker = str(getattr(box, "speaker", "") or "")
        segs = getattr(box, "segs", None) or []
        seg_count = len(segs)
        text_val = getattr(box, "clean_text", "") if text_override is None else text_override
        cmd_ids = tuple(
            int(seg.record.cmd_id)
            for seg in segs
            if getattr(seg, "record", None) is not None
        )
        return (kind, speaker, seg_count, text_val, cmd_ids)

    @classmethod
    def _build_doc_structural_signatures(
        cls,
        doc: Any,
        text_overrides: Optional[Dict[int, str]] = None,
    ) -> List[Tuple[str, str, int, str, Tuple[int, ...]]]:
        """Return ordered per-box structural signatures for a StoryDocument (MAP-011)."""
        if not doc or not getattr(doc, "boxes", None):
            return []
        overrides = text_overrides or {}
        return [
            cls._box_structural_signature(box, text_override=overrides.get(i))
            for i, box in enumerate(doc.boxes)
        ]

    def _snapshot_and_remap_doc_metadata(
        self,
        old_doc: Any,
        old_entry: Optional[Dict[str, Any]],
        new_doc: Any,
        expected_doc: Optional[Any] = None,
        allow_unlocked_mismatch: bool = False,
    ) -> Tuple[bool, Set[int], Dict[int, str], Set[int], str]:
        """Verify structural box identity and remap locks, JP keys, and modified UIDs (MAP-011).

        len(new_doc.boxes) == len(old_doc.boxes) is ONLY a necessary pre-check, never
        sufficient proof of identity. Requires full ordered structural signature parity
        (allowing ordinal tie-breaking only when the full box sequence is unchanged)
        alongside get_document_stable_locks() / restore_stable_locks().
        Returns (ok, new_locked_uids, new_jp_by_uid, new_modified_uids, error_reason).
        """
        entry = old_entry if isinstance(old_entry, dict) else {}
        old_locked_uids = set(entry.get("locked_box_uids", set()) or ())
        old_jp_by_uid = dict(entry.get("original_jp_by_uid", {}) or {})
        old_modified_uids = set(entry.get("modified_box_uids", set()) or ())

        new_boxes = getattr(new_doc, "boxes", None) or []
        if old_doc is None:
            new_jp = {
                _get_box_uid(b): b.clean_text
                for b in new_boxes
                if _get_box_uid(b) is not None
            }
            return True, set(), new_jp, set(), ""

        old_boxes = getattr(old_doc, "boxes", None) or []
        ref_doc = expected_doc if expected_doc is not None else old_doc
        ref_boxes = getattr(ref_doc, "boxes", None) or []

        stable_locks = get_document_stable_locks(old_doc, old_locked_uids, old_jp_by_uid)

        if len(new_boxes) != len(ref_boxes):
            return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(ref_boxes)})"

        if len(new_boxes) != len(old_boxes):
            if old_locked_uids or not allow_unlocked_mismatch:
                return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(old_boxes)})"

        ref_sigs = self._build_doc_structural_signatures(ref_doc)
        new_sigs = self._build_doc_structural_signatures(new_doc)

        if new_sigs != ref_sigs:
            if old_locked_uids or expected_doc is not None or not allow_unlocked_mismatch:
                if sorted(new_sigs) == sorted(ref_sigs):
                    reason = "boxes reordered or swapped on disk"
                else:
                    old_sigs = self._build_doc_structural_signatures(old_doc)
                    locked_ambiguous = any(
                        old_sigs.count(old_sigs[i]) > 1 or new_sigs.count(old_sigs[i]) > 1
                        for i, b in enumerate(old_boxes)
                        if _get_box_uid(b) in old_locked_uids
                    )
                    reason = (
                        "ambiguous duplicate locked box under changed layout"
                        if locked_ambiguous
                        else "structural box signature mismatch"
                    )
                return False, set(), {}, set(), reason
            new_jp = {
                _get_box_uid(b): b.clean_text
                for b in new_boxes
                if _get_box_uid(b) is not None
            }
            return True, set(), new_jp, set(), ""

        if not old_locked_uids and allow_unlocked_mismatch:
            new_jp = {
                _get_box_uid(b): b.clean_text
                for b in new_boxes
                if _get_box_uid(b) is not None
            }
            return True, set(), new_jp, set(), ""

        for i, old_box in enumerate(old_boxes):
            old_uid = _get_box_uid(old_box)
            if old_uid is not None and old_uid in old_locked_uids:
                if self._box_structural_signature(new_boxes[i]) != self._box_structural_signature(old_box):
                    return False, set(), {}, set(), f"locked box {i} changed content or structure"

        new_locked_uids: Set[int] = set()
        new_jp_by_uid: Dict[int, str] = {}
        new_modified_uids: Set[int] = set()

        for i, new_box in enumerate(new_boxes):
            new_uid = _get_box_uid(new_box)
            if new_uid is None:
                continue
            old_box = old_boxes[i]
            old_uid = _get_box_uid(old_box)
            if old_uid is not None and old_uid in old_locked_uids:
                new_locked_uids.add(new_uid)
            if old_uid is not None and old_uid in old_modified_uids:
                new_modified_uids.add(new_uid)
            if old_uid is not None and old_uid in old_jp_by_uid:
                new_jp_by_uid[new_uid] = old_jp_by_uid[old_uid]
            else:
                new_jp_by_uid[new_uid] = new_box.clean_text

        if stable_locks:
            verified_uids, unresolved = restore_stable_locks(new_doc, stable_locks, new_jp_by_uid)
            if unresolved or verified_uids != new_locked_uids:
                return False, set(), {}, set(), "stable lock verification failed"

        return True, new_locked_uids, new_jp_by_uid, new_modified_uids, ""

    def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:
        """Reload an inactive diverged open_documents entry from disk without switching tabs (DEC-21)."""
        new_env = None
        try:
            old_doc = entry.get("doc")
            old_env = entry.get("env")
            old_jp = entry.get("original_jp_by_uid", {})
            old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
            sync_mgr = getattr(self, "sync_manager", None)

            if entry.get("is_bundle", False):
                b_doc, new_env, b_obj, _ = load_bundle_story(file_path)
                new_jp = {
                    _get_box_uid(b): b.clean_text
                    for b in (getattr(b_doc, "boxes", None) or [])
                    if _get_box_uid(b) is not None
                }
                if sync_mgr is not None:
                    if hasattr(sync_mgr, "register_jp_keys"):
                        sync_mgr.register_jp_keys(new_jp)
                    elif hasattr(sync_mgr, "register_jp_key"):
                        for b_uid, jp_txt in new_jp.items():
                            sync_mgr.register_jp_key(b_uid, jp_txt)
                if old_doc is not b_doc and hasattr(self, "_prune_document_caches"):
                    self._prune_document_caches(
                        file_path,
                        old_doc,
                        extra_uids=[u for u in old_uids if u not in new_jp],
                    )
                if hasattr(self, "_norm_meta_path_key") and hasattr(self, "_original_metadata_by_path"):
                    meta_key = self._norm_meta_path_key(file_path)
                    if meta_key:
                        self._original_metadata_by_path.pop(meta_key, None)
                if old_env is not None and old_env is not new_env:
                    dispose_unity_env(old_env)
                entry["doc"] = b_doc
                entry["env"] = new_env
                entry["obj"] = b_obj
                entry["plain_text"] = ""
                entry["dirty"] = False
                entry["stale_disk_diverged"] = False
                entry["boxes_count"] = len(b_doc.boxes)
                entry["locked_box_uids"] = set()
                entry["modified_box_uids"] = set()
                entry["original_jp_by_uid"] = dict(new_jp)
                entry["current_box_idx"] = 0
                entry["is_box0_active"] = False
                self._record_saved_checkpoint(file_path, b_doc, "")
                self._refresh_opened_files_list()
                return True

            decoded = read_text_file_strictly(file_path)
            v2_doc = StoryDocument.from_v2_text(decoded.text) if decoded.text.startswith("#!priconne-story") else None
            if v2_doc is not None:
                new_jp = {
                    _get_box_uid(b): b.clean_text
                    for b in (getattr(v2_doc, "boxes", None) or [])
                    if _get_box_uid(b) is not None
                }
                if sync_mgr is not None:
                    if hasattr(sync_mgr, "register_jp_keys"):
                        sync_mgr.register_jp_keys(new_jp)
                    elif hasattr(sync_mgr, "register_jp_key"):
                        for b_uid, jp_txt in new_jp.items():
                            sync_mgr.register_jp_key(b_uid, jp_txt)
            else:
                new_jp = {}

            if old_doc is not v2_doc and hasattr(self, "_prune_document_caches"):
                self._prune_document_caches(
                    file_path,
                    old_doc,
                    extra_uids=[u for u in old_uids if u not in new_jp],
                )
            if hasattr(self, "_norm_meta_path_key") and hasattr(self, "_original_metadata_by_path"):
                meta_key = self._norm_meta_path_key(file_path)
                if meta_key:
                    self._original_metadata_by_path.pop(meta_key, None)
            if old_env is not None:
                dispose_unity_env(old_env)

            entry["encoding"] = decoded.encoding
            entry["has_bom"] = decoded.has_bom
            entry["newline"] = decoded.newline
            if v2_doc is not None:
                entry["doc"] = v2_doc
                entry["env"] = None
                entry["obj"] = None
                entry["plain_text"] = ""
                entry["boxes_count"] = len(v2_doc.boxes)
                entry["original_jp_by_uid"] = dict(new_jp)
                self._record_saved_checkpoint(file_path, v2_doc, "")
            else:
                entry["doc"] = None
                entry["env"] = None
                entry["obj"] = None
                entry["plain_text"] = decoded.text
                entry["boxes_count"] = 0
                entry["original_jp_by_uid"] = {}
                self._record_saved_checkpoint(file_path, None, decoded.text)
            entry["dirty"] = False
            entry["stale_disk_diverged"] = False
            entry["locked_box_uids"] = set()
            entry["modified_box_uids"] = set()
            entry["current_box_idx"] = 0
            entry["is_box0_active"] = False
            self._refresh_opened_files_list()
            return True
        except Exception as ex_reload:
            if new_env is not None and new_env is not entry.get("env"):
                try:
                    dispose_unity_env(new_env)
                except Exception:
                    pass
            self.logger.exception(f"Failed reloading diverged file '{file_path.name}':", ex_reload)
            messagebox.showerror("Reload Failed", f"Failed to reload '{file_path.name}' from disk:\n{ex_reload}")
        return False

    def _handle_stale_disk_diverged_before_save(
        self,
        file_path: Path,
        entry: Optional[Dict[str, Any]],
        is_active: bool,
    ) -> Tuple[bool, bool]:
        """Enforce DEC-21 save guard before DEC-18 or disk write when stale_disk_diverged is set.

        Returns (proceed_with_save, restore_flag_if_save_fails).
        """
        if not isinstance(entry, dict) or not entry.get("stale_disk_diverged", False):
            return True, False

        ans = messagebox.askyesnocancel(
            "Disk Copy Diverged",
            f"'{file_path.name}' was updated on disk, but reloading its in-memory cache failed.\n\n"
            "Yes: Reload from Disk (discard stale in-memory state)\n"
            "No: Overwrite Disk with Stale Memory\n"
            "Cancel: Abort Save",
            default=messagebox.CANCEL,
            icon=messagebox.WARNING,
        )
        if ans is None:
            return False, False
        if ans:
            if is_active:
                old_doc = entry.get("doc")
                self.open_file(file_path, reload_from_disk=True)
                matched_k = self._find_open_doc_key(file_path)
                if matched_k and matched_k in self.open_documents:
                    reloaded_entry = self.open_documents[matched_k]
                    if reloaded_entry is not entry or reloaded_entry.get("doc") is not old_doc:
                        reloaded_entry["stale_disk_diverged"] = False
            else:
                self._reload_diverged_entry_from_disk(file_path, entry)
            return False, False

        entry["stale_disk_diverged"] = False
        return True, True

    def on_save(self) -> bool:
        """Repack and save the active file in-place, with optional XUAT dictionary sync.

        Returns True on successful primary save, False on failure or no active file (S2).
        Secondary XUAT failure logs a warning, retains _modified_boxes, and returns True.
        """
        if not self.current_file_path:
            messagebox.showinfo("Nothing to Save", "No active file is open.")
            return False

        self._flush_quick_edit_session()
        cur_p = Path(self.current_file_path).resolve()
        matched_k = self._find_open_doc_key(cur_p)
        active_entry = self.open_documents.get(matched_k) if matched_k else None
        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
            cur_p, active_entry, is_active=True
        )
        if not proceed_save:
            return False

        try:
            backup_dir = self._get_backup_dir()

            if not self.is_bundle_file and not self.current_doc:
                if self.current_file_path.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(self.current_file_path, backup_dir, tag="bak")
                    shutil.copy2(self.current_file_path, bak_path)
                if not getattr(self, "var_preview_compiled", None) or not self.var_preview_compiled.get():
                    content = self.txt_continuous.get("1.0", "end-1c") if self.var_continuous_view.get() else self.txt_dialogue.get("1.0", "end-1c")
                    self._plain_text_content = content
                else:
                    content = self._plain_text_content
                doc_entry = self.open_documents.get(cur_p, {})
                enc = doc_entry.get("encoding", "utf-8")
                has_bom = bool(doc_entry.get("has_bom", False))
                nl = doc_entry.get("newline", None)
                write_atomic_encoded(self.current_file_path, content, encoding=enc, has_bom=has_bom, newline=nl)
                if cur_p in self.open_documents:
                    self.open_documents[cur_p]["dirty"] = False
                    self.open_documents[cur_p]["plain_text"] = content
                self.is_dirty = False
                self._record_saved_checkpoint(self.current_file_path, None, content)
                self.undo_journal.mark_saved(str(self.current_file_path))
                self._dirty_state_changed()
                self.lbl_status.config(text=f"[SAVED] {self.current_file_path.name} saved successfully!")
                self.logger.info("File I/O", f"Saved plain text file '{self.current_file_path}' (backup in {backup_dir.name if backup_dir else 'none'})")
                return True

            if getattr(self, "is_box0_active", False):
                self._on_box0_metadata_edited()
            elif not self.current_doc.boxes:
                # 0-box metadata-only story (BUG-19)
                pass
            elif self.var_preview_compiled.get():
                if 0 <= self.current_box_idx < len(self.current_doc.boxes):
                    box = self.current_doc.boxes[self.current_box_idx]
                    new_sp = self.speaker_var.get()
                    if new_sp != box.speaker:
                        self.current_doc.inject_box(self.current_box_idx, new_sp, box.clean_text)
            elif self.var_continuous_view.get():
                self._sync_continuous_box_from_widget()
                if 0 <= self.current_box_idx < len(self.current_doc.boxes):
                    box = self.current_doc.boxes[self.current_box_idx]
                    new_sp = self.speaker_var.get()
                    if new_sp != box.speaker:
                        self.current_doc.inject_box(self.current_box_idx, new_sp, box.clean_text)
            else:
                if 0 <= self.current_box_idx < len(self.current_doc.boxes):
                    box = self.current_doc.boxes[self.current_box_idx]
                    new_sp = self.speaker_var.get()
                    new_tx = self.txt_dialogue.get("1.0", "end-1c")
                    if new_tx != box.clean_text or new_sp != box.speaker:
                        self.current_doc.inject_box(self.current_box_idx, new_sp, new_tx)
                        self._modified_boxes.add(self.current_box_idx)
                        box = self.current_doc.boxes[self.current_box_idx]
                        b_uid = _get_box_uid(box)
                        if b_uid is not None:
                            if not hasattr(self, "_modified_box_uids"):
                                self._modified_box_uids = set()
                            self._modified_box_uids.add(b_uid)

            if self.is_bundle_file:
                if self.current_file_path.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(self.current_file_path, backup_dir, tag="bak")
                    shutil.copy2(self.current_file_path, bak_path)
                written_size = save_bundle_story(
                    self.current_unity_env,
                    self.current_text_obj,
                    self.current_doc,
                    self.current_file_path,
                    backup_dir=None
                )
                if cur_p in self.open_documents:
                    self.open_documents[cur_p]["dirty"] = False
                self.is_dirty = False
                self._record_saved_checkpoint(self.current_file_path, self.current_doc, "")
                self.undo_journal.mark_saved(str(self.current_file_path))
                self._dirty_state_changed()
                self.lbl_status.config(text=f"[SAVED & PATCHED] {self.current_file_path.name} ({written_size / 1024:.1f} KB) in-place successfully!")
                self.logger.info("File I/O", f"Patched bundle '{self.current_file_path}' ({written_size} bytes)")
            else:
                if self.current_file_path.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(self.current_file_path, backup_dir, tag="bak")
                    shutil.copy2(self.current_file_path, bak_path)
                v2_text = self.current_doc.to_v2_text()
                doc_entry = self.open_documents.get(cur_p, {})
                enc = doc_entry.get("encoding", "utf-8")
                has_bom = bool(doc_entry.get("has_bom", False))
                nl = doc_entry.get("newline", None)
                write_atomic_utf8(self.current_file_path, v2_text, encoding=enc, has_bom=has_bom, newline=nl)
                if cur_p in self.open_documents:
                    self.open_documents[cur_p]["dirty"] = False
                self.is_dirty = False
                self._record_saved_checkpoint(self.current_file_path, self.current_doc, "")
                self.undo_journal.mark_saved(str(self.current_file_path))
                self._dirty_state_changed()
                self.lbl_status.config(text=f"[SAVED] {self.current_file_path.name} saved successfully!")
                self.logger.info("File I/O", f"Saved v2 script '{self.current_file_path}'")

            if self.var_sync_xuat.get() and self.xuat_search_roots:
                try:
                    if self.current_doc and getattr(self.current_doc, "boxes", None) and getattr(self, "_original_jp_by_uid", None) is None:
                        self._original_jp_by_uid = {
                            _get_box_uid(b): b.clean_text for b in self.current_doc.boxes if _get_box_uid(b) is not None
                        }
                        for b_uid, jp in self._original_jp_by_uid.items():
                            self.sync_manager.register_jp_key(b_uid, jp)

                    if self._modified_boxes:
                        boxes_to_sync = sorted(self._modified_boxes)
                    elif (
                        self.current_doc
                        and getattr(self.current_doc, "boxes", None)
                        and not getattr(self, "is_box0_active", False)
                        and 0 <= self.current_box_idx < len(self.current_doc.boxes)
                    ):
                        boxes_to_sync = [self.current_box_idx]
                    else:
                        boxes_to_sync = []
                    result, meta = self._sync_modified_boxes_to_xuat(
                        doc=self.current_doc,
                        boxes_or_indices=boxes_to_sync,
                        orig_jp_map=getattr(self, "_original_jp_by_uid", {}),
                        backup_dir=backup_dir,
                    )
                    if result.synced_files:
                        files_str = ", ".join(sorted(result.synced_files))
                        self.lbl_status.config(text=self.lbl_status.cget("text") + f" | Synced XUAT file(s): {files_str}")
                        self.logger.info("XUAT Sync", f"Synced XUAT file(s): {files_str}")

                    clearable_uids, clearable_indices, failed_tokens = self._clearable_xuat_sets(result, meta)
                    if failed_tokens:
                        self.lbl_status.config(text=self.lbl_status.cget("text") + f" | (XUAT retained {len(failed_tokens)} box(es))")
                    ineligible_count = int(meta.get("ineligible_box_count", 0) or 0)
                    lbl = getattr(self, "lbl_status", None)
                    if ineligible_count > 0 and lbl is not None and (not hasattr(lbl, "winfo_exists") or lbl.winfo_exists()):
                        lbl.config(
                            text=lbl.cget("text") + f" | (XUAT skipped {ineligible_count} box(es) without JP key)"
                        )

                    self._modified_boxes -= clearable_indices
                    if hasattr(self, "_modified_box_uids"):
                        self._modified_box_uids -= clearable_uids
                    if cur_p in self.open_documents:
                        cached_uids = self.open_documents[cur_p].get("modified_box_uids", set())
                        self.open_documents[cur_p]["modified_box_uids"] = cached_uids - clearable_uids
                except Exception as xuat_err:
                    self.logger.warning("XUAT Sync", f"Secondary XUAT sync failed (primary save succeeded): {xuat_err}")
                    self.lbl_status.config(text=self.lbl_status.cget("text") + f" | (XUAT sync failed: {xuat_err})")
            else:
                self._modified_boxes.clear()
                if hasattr(self, "_modified_box_uids"):
                    self._modified_box_uids.clear()
                if cur_p in self.open_documents:
                    self.open_documents[cur_p]["modified_box_uids"] = set()

            return True

        except Exception as e:
            if restore_stale_on_fail and isinstance(active_entry, dict):
                active_entry["stale_disk_diverged"] = True
            self.logger.exception(f"Save/Patch failed for '{self.current_file_path}':", e)
            messagebox.showerror("Save Failed", f"Failed to repack or save:\n{e}")
            return False

    def _save_active_document_state(self) -> None:
        """Save mutable UI/view state for active document into open_documents cache (S06 / BUG-12)."""
        if not self.current_file_path:
            return
        cur_p = Path(self.current_file_path).resolve()
        if cur_p not in self.open_documents:
            return

        if not hasattr(self, "_modified_box_uids"):
            self._modified_box_uids = set()
        if not hasattr(self, "_locked_box_uids"):
            self._locked_box_uids = set()

        if self.current_doc and self.current_doc.boxes:
            for idx in getattr(self, "_modified_boxes", set()):
                if 0 <= idx < len(self.current_doc.boxes):
                    b_uid = _get_box_uid(self.current_doc.boxes[idx])
                    if b_uid is not None:
                        self._modified_box_uids.add(b_uid)
            for idx in getattr(self, "_locked_boxes", set()):
                if 0 <= idx < len(self.current_doc.boxes):
                    b_uid = _get_box_uid(self.current_doc.boxes[idx])
                    if b_uid is not None:
                        self._locked_box_uids.add(b_uid)

        entry = self.open_documents[cur_p]
        entry["current_box_idx"] = getattr(self, "current_box_idx", 0)
        entry["is_box0_active"] = getattr(self, "is_box0_active", False)
        entry["locked_box_uids"] = set(getattr(self, "_locked_box_uids", set()))
        entry["modified_box_uids"] = set(getattr(self, "_modified_box_uids", set()))
        if hasattr(self, "_original_jp_by_uid"):
            entry["original_jp_by_uid"] = dict(self._original_jp_by_uid)
        meta_key = self._norm_meta_path_key(cur_p)
        if meta_key and "original_metadata" not in entry and meta_key in getattr(self, "_original_metadata_by_path", {}):
            entry["original_metadata"] = dict(self._original_metadata_by_path[meta_key])
        if not self.current_doc:
            entry["plain_text"] = getattr(self, "_plain_text_content", "")
        entry["dirty"] = getattr(self, "is_dirty", False)

    def _find_open_doc_key(self, path: Union[str, Path]) -> Optional[Path]:
        """Find matching canonical Path key in open_documents normalized for Windows path casing (BUG-24)."""
        if not path or not hasattr(self, "open_documents") or not self.open_documents:
            return None
        try:
            target_norm = os.path.normcase(str(Path(path).resolve()))
        except Exception:
            target_norm = os.path.normcase(str(path))
        for k in self.open_documents.keys():
            try:
                k_norm = os.path.normcase(str(Path(k).resolve()))
            except Exception:
                k_norm = os.path.normcase(str(k))
            if k_norm == target_norm:
                return k if isinstance(k, Path) else Path(k)
        return None

    def _save_document_entry(self, path: Union[str, Path]) -> bool:
        """Save an open document entry to disk without switching active UI context (S06 / BUG-12)."""
        cur_p = Path(path).resolve()
        if cur_p == (Path(self.current_file_path).resolve() if self.current_file_path else None):
            return self.on_save()

        matched_k = self._find_open_doc_key(cur_p)
        if matched_k is None or matched_k not in self.open_documents:
            self.logger.warning("File I/O", f"Cannot save non-open document: {cur_p}")
            return False

        entry = self.open_documents[matched_k]
        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
            cur_p, entry, is_active=False
        )
        if not proceed_save:
            return False

        backup_dir = self._get_backup_dir()
        modified_uids = set(entry.get("modified_box_uids", set()))

        try:
            if entry.get("is_bundle", False):
                env = entry.get("env")
                obj = entry.get("obj")
                doc = entry.get("doc")
                if not doc:
                    if restore_stale_on_fail and isinstance(entry, dict):
                        entry["stale_disk_diverged"] = True
                    return False
                if cur_p.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(cur_p, backup_dir, tag="bak")
                    shutil.copy2(cur_p, bak_path)
                written_size = save_bundle_story(
                    env, obj, doc, cur_p, backup_dir=None
                )
                entry["dirty"] = False
                self._record_saved_checkpoint(cur_p, doc, "")
                self.undo_journal.mark_saved(str(cur_p))
                self.logger.info("File I/O", f"Saved inactive bundle '{cur_p}' ({written_size} bytes)")
            elif entry.get("doc") is not None:
                doc = entry.get("doc")
                if cur_p.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(cur_p, backup_dir, tag="bak")
                    shutil.copy2(cur_p, bak_path)
                v2_text = doc.to_v2_text()
                enc = entry.get("encoding", "utf-8")
                has_bom = bool(entry.get("has_bom", False))
                nl = entry.get("newline", None)
                write_atomic_encoded(cur_p, v2_text, encoding=enc, has_bom=has_bom, newline=nl)
                entry["dirty"] = False
                self._record_saved_checkpoint(cur_p, doc, "")
                self.undo_journal.mark_saved(str(cur_p))
                self.logger.info("File I/O", f"Saved inactive v2 script '{cur_p}'")
            else:
                if cur_p.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(cur_p, backup_dir, tag="bak")
                    shutil.copy2(cur_p, bak_path)
                content = entry.get("plain_text", "")
                enc = entry.get("encoding", "utf-8")
                has_bom = bool(entry.get("has_bom", False))
                nl = entry.get("newline", None)
                write_atomic_encoded(cur_p, content, encoding=enc, has_bom=has_bom, newline=nl)
                entry["dirty"] = False
                self._record_saved_checkpoint(cur_p, None, content)
                self.undo_journal.mark_saved(str(cur_p))
                self.logger.info("File I/O", f"Saved inactive plain text file '{cur_p}'")

            if self.var_sync_xuat.get() and self.xuat_search_roots and entry.get("doc") and modified_uids:
                doc = entry.get("doc")
                orig_by_uid = entry.get("original_jp_by_uid", {})
                try:
                    boxes_to_sync = [b for b in doc.boxes if _get_box_uid(b) in modified_uids]
                    found_uids = {_get_box_uid(b) for b in boxes_to_sync if _get_box_uid(b) is not None}
                    orphan_uids = modified_uids - found_uids
                    result, meta = self._sync_modified_boxes_to_xuat(
                        doc=doc,
                        boxes_or_indices=boxes_to_sync,
                        orig_jp_map=orig_by_uid,
                        backup_dir=backup_dir,
                    )
                    if orphan_uids:
                        self.logger.info(
                            "XUAT Sync",
                            f"Cleared {len(orphan_uids)} orphan modified box UID(s) for '{cur_p.name}' without active status mutation.",
                        )
                    clearable_uids, _clear_idx, _failed = self._clearable_xuat_sets(result, meta, extra_uids=orphan_uids)
                    entry["modified_box_uids"] = modified_uids - clearable_uids
                except Exception as e:
                    entry["modified_box_uids"] = modified_uids
                    self.logger.warning("XUAT Sync", f"Secondary XUAT sync failed for inactive doc: {e}")
            else:
                entry["modified_box_uids"] = set()

            self._refresh_opened_files_list()
            return True
        except Exception as exc:
            if restore_stale_on_fail and isinstance(entry, dict):
                entry["stale_disk_diverged"] = True
            self.logger.exception(f"Failed saving document entry '{cur_p}':", exc)
            return False

    def on_reload(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    # -------------------------------------------------------------------------
    # Search Engine, Background Worker & Substring Result Highlighting
    # -------------------------------------------------------------------------
    def on_start_search(self) -> None:
        if getattr(self, "_is_searching", False) and getattr(self, "_search_thread", None) and self._search_thread.is_alive():
            return

        query = self.search_var.get().strip()
        if not query:
            self._is_searching = False
            return

        if self.var_regex.get():
            try:
                flags = 0 if self.var_case.get() else re.IGNORECASE
                re.compile(query, flags)
            except re.error as e:
                self._is_searching = False
                messagebox.showerror("Search", f"Invalid regular expression:\n{e}")
                return

        opts = SearchOptions(
            query=query,
            match_case=self.var_case.get(),
            use_regex=self.var_regex.get(),
            ignore_whitespace=self.var_ignore_ws.get(),
            include_bundles=self.var_inc_bundles.get(),
            include_text=self.var_inc_text.get()
        )
        self.active_search_options = opts

        scope = self.scope_var.get()
        target_paths: List[Path] = []

        if scope == "current":
            if getattr(self, "open_documents", None):
                target_paths = list(self.open_documents.keys())
            elif self.current_file_path:
                target_paths = [self.current_file_path]
            else:
                self._is_searching = False
                messagebox.showinfo("Search", "No file is currently open.")
                return
        elif scope == "folder":
            ent_val = self.folder_path_var.get().strip() if hasattr(self, "folder_path_var") else ""
            if ent_val and Path(ent_val).is_dir():
                self.selected_search_folder = Path(ent_val)
            if self.selected_search_folder and self.selected_search_folder.is_dir():
                target_paths = [self.selected_search_folder]
            else:
                fld = filedialog.askdirectory(title="Select Folder to Search In")
                if not fld:
                    self._is_searching = False
                    return
                self.selected_search_folder = Path(fld)
                self.folder_path_var.set(str(fld))
                target_paths = [self.selected_search_folder]
        else:
            ent_val = self.folder_path_var.get().strip() if hasattr(self, "folder_path_var") else ""
            if ent_val and Path(ent_val).is_dir():
                self._set_project_folder(Path(ent_val))
            active_proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
            target_paths = self._resolve_project_search_roots(active_proj)

        self._reset_search_results_state()
        self._switch_dock_tab("search")
        self.lbl_results_title.config(text="Searching...")
        self.btn_find.config(state="disabled")
        self.btn_cancel.config(state="normal")
        cancel_event = threading.Event()
        self._search_cancel_event = cancel_event
        self.search_cancel_flag = False
        self._search_seq = getattr(self, "_search_seq", 0) + 1
        current_seq = self._search_seq
        self._is_searching = True
        if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
            self._progress_mgr.start("search", current_seq, f"Searching '{query}'...", cancel_event=cancel_event)
        self.logger.info("Search", f"Started search query='{query}' scope={scope} roots={len(target_paths)}")

        mem_docs: Dict[Path, Any] = {}
        skip_paths: set = set()
        initial_skipped: List[Tuple[Path, str]] = []

        if getattr(self, "open_documents", None):
            for fp, entry in self.open_documents.items():
                resolved_fp = Path(fp).resolve()
                if isinstance(entry, dict):
                    if entry.get("doc"):
                        orig_doc = entry["doc"]
                        # Capture immutable snapshot on UI thread before thread start (Rule 15 / SEARCH-RACE)
                        try:
                            snap_records = [
                                Record(cmd_id=r.cmd_id, cmd_name=r.cmd_name, args=list(r.args), category=r.category)
                                for r in orig_doc.records
                            ]
                            mem_docs[resolved_fp] = StoryDocument(snap_records)
                        except Exception as ex:
                            self.logger.warning("Search", f"Failed to snapshot open document {fp}: {ex}")
                            # Grok-E02: NEVER pass live orig_doc; isolate and skip
                            skip_paths.add(resolved_fp)
                            skip_paths.add(Path(fp))
                            initial_skipped.append((Path(fp), f"Snapshot error: {ex}"))
                    elif entry.get("plain_text") is not None:
                        txt_val = str(entry["plain_text"])
                        mem_docs[resolved_fp] = txt_val

        target_fn = self._run_background_search
        try:
            import inspect
            eff = getattr(target_fn, "side_effect", None)
            fn_to_check = eff if callable(eff) else target_fn
            sig = inspect.signature(fn_to_check)
            params = list(sig.parameters.values())
            has_varargs = any(p.kind == inspect.Parameter.VAR_POSITIONAL for p in params)
            has_varkw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params)

            if has_varargs or len(params) >= 7:
                t_args = (target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped, cancel_event)
                t_kwargs = {}
            elif len(params) == 6:
                t_args = (target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped)
                t_kwargs = {"cancel_event": cancel_event} if has_varkw else {}
            elif has_varkw:
                t_args = (target_paths, opts, mem_docs)
                t_kwargs = {
                    "search_seq": current_seq,
                    "skip_paths": skip_paths,
                    "initial_skipped": initial_skipped,
                    "cancel_event": cancel_event,
                }
            else:
                avail_args = [target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped, cancel_event]
                t_args = tuple(avail_args[:len(params)])
                t_kwargs = {}
        except Exception:
            t_args = (target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped, cancel_event)
            t_kwargs = {}

        t = threading.Thread(
            target=target_fn,
            args=t_args,
            kwargs=t_kwargs,
            daemon=True
        )
        self._search_thread = t
        t.start()
        if getattr(self, "_search_poll_job", None) is None and self.winfo_exists():
            self._search_poll_job = self.after(100, self._process_search_queue)

    def _reset_search_results_state(self) -> None:
        self.active_search_results.clear()
        self.search_file_groups.clear()
        self._file_group_lookup.clear()
        self._result_line_map.clear()
        self._result_idx_to_line.clear()
        self._selected_result_idx = None

        self.txt_results.config(state="normal")
        self.txt_results.delete("1.0", tk.END)
        self.txt_results.config(state="disabled")

    def on_cancel_search(self) -> None:
        self.search_cancel_flag = True
        if hasattr(self, "_search_cancel_event") and self._search_cancel_event is not None:
            self._search_cancel_event.set()
        self._is_searching = False
        self.btn_cancel.config(state="disabled")
        if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
            self._progress_mgr.cancel("search", getattr(self, "_search_seq", 0), "Cancelling search...")
        else:
            self.lbl_status.config(text="Cancelling search...")
        self.logger.info("Search", "Search cancelled by user.")

    def _run_background_search(
        self,
        paths: List[Path],
        options: SearchOptions,
        mem_docs: Optional[Dict[Path, Any]] = None,
        search_seq: int = 1,
        skip_paths: Optional[set] = None,
        initial_skipped: Optional[List[Tuple[Path, str]]] = None,
        cancel_event: Optional[threading.Event] = None,
    ) -> None:
        """Executed inside a background daemon thread (Rule 15, Part B.8, BUG-01)."""
        total_found = 0
        skipped_entries: List[Tuple[Path, str]] = list(initial_skipped or [])

        if cancel_event is not None:
            def _is_cancelled() -> bool:
                return cancel_event.is_set() or bool(getattr(self, "_destroyed", False))
        else:
            def _is_cancelled() -> bool:
                ev = getattr(self, "_search_cancel_event", None)
                return (
                    (ev is not None and ev.is_set())
                    or bool(getattr(self, "search_cancel_flag", False))
                    or bool(getattr(self, "_destroyed", False))
                )

        def on_prog(cur, tot, filename):
            if _is_cancelled():
                return
            if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
                frac = (cur / tot) if tot > 0 else -1.0
                self._progress_mgr.post_progress("search", search_seq, frac, f"Searching ({cur}/{tot}): {filename}")
                return
            _put_queue_cancellable(
                self.search_queue,
                ("progress", cur, tot, filename, search_seq),
                cancel_event=cancel_event,
                legacy_flag_getter=_is_cancelled if cancel_event is None else None,
            )

        def on_err(fp, reason):
            skipped_entries.append((Path(fp), str(reason)))

        try:
            for target in paths:
                if _is_cancelled():
                    break
                try:
                    if not target.exists():
                        skipped_entries.append((Path(target), "Path not found"))
                        continue
                    if target.is_file():
                        resolved_target = target.resolve()
                        if skip_paths and (target in skip_paths or resolved_target in skip_paths):
                            continue
                        mem_doc = None
                        if mem_docs:
                            mem_doc = mem_docs.get(target) or mem_docs.get(resolved_target)
                        results = self.search_engine.search_file(
                            target,
                            options,
                            doc=mem_doc,
                            on_error=on_err,
                            should_cancel=_is_cancelled,
                        )
                    else:
                        results = self.search_engine.search_directory(
                            target, options, recursive=True,
                            on_progress=on_prog,
                            should_cancel=_is_cancelled,
                            in_memory_docs=mem_docs,
                            on_error=on_err,
                            skip_paths=skip_paths,
                        )
                    total_found += len(results)
                    if not _put_queue_cancellable(
                        self.search_queue,
                        ("batch", results, search_seq),
                        cancel_event=cancel_event,
                        legacy_flag_getter=_is_cancelled if cancel_event is None else None,
                    ):
                        break
                except Exception as ex:
                    skipped_entries.append((Path(target), str(ex)))
        finally:
            _put_queue_cancellable(
                self.search_queue,
                ("finished", total_found, skipped_entries, search_seq),
                cancel_event=cancel_event,
                legacy_flag_getter=_is_cancelled if cancel_event is None else None,
            )

    def _process_search_queue(self) -> None:
        """Polls results from background worker thread and renders highlighted hits."""
        try:
            while True:
                msg = self.search_queue.get_nowait()
                kind = msg[0]

                # Drop stale search messages (BUG-22)
                seq = None
                if kind == "batch" and len(msg) >= 3:
                    seq = msg[2]
                elif kind == "progress" and len(msg) >= 5:
                    seq = msg[4]
                elif kind == "finished" and len(msg) >= 4:
                    seq = msg[3]

                if seq is not None and hasattr(self, "_search_seq") and seq != self._search_seq:
                    continue

                if kind == "progress":
                    _, cur, tot, fname, *_ = msg
                    if tot > 0 and hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
                        self._progress_mgr.update("search", seq or getattr(self, "_search_seq", 0), cur / tot, f"Searching ({cur}/{tot}): {fname}")

                elif kind == "batch":
                    batch_results: List[SearchResult] = msg[1]
                    if batch_results:
                        for r in batch_results:
                            res_idx = len(self.active_search_results)
                            self.active_search_results.append(r)
                            fkey = str(r.file_path)
                            grp = self._file_group_lookup.get(fkey)
                            if grp is None:
                                grp = {
                                    "key": fkey,
                                    "path": r.file_path,
                                    "collapsed": False,
                                    "indices": [],
                                }
                                self._file_group_lookup[fkey] = grp
                                self.search_file_groups.append(grp)
                            grp["indices"].append(res_idx)
                        self._render_search_results()

                elif kind == "finished":
                    self._is_searching = False
                    total = len(self.active_search_results)
                    skipped = msg[2] if len(msg) > 2 else []
                    skip_count = len(skipped)
                    cancel_ev = getattr(self, "_search_cancel_event", None)
                    is_cancelled = (cancel_ev is not None and cancel_ev.is_set()) or bool(getattr(self, "search_cancel_flag", False))

                    if is_cancelled:
                        skip_info = f" ({skip_count} skipped)" if skip_count else ""
                        self.lbl_results_title.config(text=f"Search Cancelled ({total} matches{skip_info})")
                        status_msg = f"Search cancelled. Found {total} matches{skip_info}."
                    elif total == 0:
                        if skip_count:
                            self.lbl_results_title.config(text=f"Search Results (0 matches, {skip_count} skipped)")
                            status_msg = f"Search complete. 0 matches ({skip_count} skipped)."
                        else:
                            self.lbl_results_title.config(text="Search Results (0 matches)")
                            status_msg = "Search complete. No matches found."
                    else:
                        skip_info = f" ({skip_count} skipped)" if skip_count else ""
                        self.lbl_results_title.config(text=f"Search Results ({total} matches{skip_info})")
                        status_msg = f"Search complete. Found {total} matches{skip_info}."

                    self.btn_find.config(state="normal")
                    self.btn_cancel.config(state="disabled")
                    if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
                        msg_seq = seq if seq is not None else getattr(self, "_search_seq", 0)
                        if is_cancelled:
                            self._progress_mgr.cancel("search", msg_seq, status_msg)
                        else:
                            self._progress_mgr.complete("search", msg_seq, status_msg)
                    else:
                        self.progress_bar.pack_forget()
                        self.lbl_status.config(text=status_msg)
                    if skipped:
                        formatted_skipped = [
                            f"{p.name if isinstance(p, Path) else p} ({reason})"
                            if isinstance(item, tuple) and len(item) == 2 and (p := item[0], reason := item[1])
                            else str(item)
                            for item in skipped
                        ]
                        self.logger.warning("Search", f"Skipped inaccessible paths: {', '.join(formatted_skipped)}")
                    self.logger.info("Search", f"Search finished. Total matches={total}, skipped={skip_count}")
                    if not self.var_preview_compiled.get():
                        if self.var_continuous_view.get():
                            self._highlight_continuous_matches()
                        else:
                            self._highlight_dialogue_matches()

        except queue.Empty:
            pass

        self._search_poll_job = None
        try:
            if getattr(self, "_destroyed", False) or not self.winfo_exists():
                return
            search_th = getattr(self, "_search_thread", None)
            keep_polling = (
                bool(getattr(self, "_is_searching", False))
                or (search_th is not None and search_th.is_alive())
                or (not self.search_queue.empty())
            )
            if keep_polling:
                self._search_poll_job = self.after(100, self._process_search_queue)
        except Exception:
            pass

    def _render_search_results(self) -> None:
        """Render grouped search hits with WCAG contrast-safe inline keyword highlighting."""
        y_frac = self.txt_results.yview()[0]
        self._result_line_map.clear()
        self._result_idx_to_line.clear()

        self.txt_results.config(state="normal")
        self.txt_results.delete("1.0", tk.END)

        line_no = 1
        for grp in self.search_file_groups:
            fp: Path = grp["path"]
            indices: List[int] = grp["indices"]
            collapsed: bool = grp["collapsed"]
            arrow = "▶" if collapsed else "▼"
            count_word = "match" if len(indices) == 1 else "matches"
            header_text = f"{arrow} {fp.name} ({len(indices)} {count_word})\n"

            self.txt_results.insert(f"{line_no}.0", header_text, ("file_header",))
            self._result_line_map[line_no] = ("header", grp["key"])
            line_no += 1

            if collapsed:
                continue

            for res_idx in indices:
                r = self.active_search_results[res_idx]
                box_str = f"[Box #{r.box_index + 1}]" if r.box_index is not None else f"[Line {r.line_number}]"
                prefix_indent = "  "
                speaker_prefix = f" {r.speaker}: " if r.speaker else " "
                snippet = r.match_snippet

                row_tags = ("selected_row",) if res_idx == self._selected_result_idx else ()

                self.txt_results.insert(f"{line_no}.0", prefix_indent, row_tags)
                self.txt_results.insert(f"{line_no}.end", box_str, ("box_badge",) + row_tags)
                if r.speaker:
                    self.txt_results.insert(f"{line_no}.end", speaker_prefix, ("speaker_tag",) + row_tags)
                else:
                    self.txt_results.insert(f"{line_no}.end", speaker_prefix, row_tags)

                snip_col_start = len(prefix_indent) + len(box_str) + len(speaker_prefix)
                self.txt_results.insert(f"{line_no}.end", snippet + "\n", row_tags)

                if r.match_in_speaker and r.speaker:
                    sp_offset = len(prefix_indent) + len(box_str) + 1
                    hs = sp_offset + max(0, r.snippet_start)
                    he = sp_offset + max(r.snippet_start, r.snippet_end)
                    if he > hs:
                        self.txt_results.tag_add("match_hl", f"{line_no}.{hs}", f"{line_no}.{he}")
                else:
                    hs = snip_col_start + max(0, r.snippet_start)
                    he = snip_col_start + max(r.snippet_start, r.snippet_end)
                    if he > hs:
                        self.txt_results.tag_add("match_hl", f"{line_no}.{hs}", f"{line_no}.{he}")

                self._result_line_map[line_no] = ("item", res_idx)
                self._result_idx_to_line[res_idx] = line_no
                line_no += 1

        self.txt_results.config(state="disabled")
        self.txt_results.yview_moveto(y_frac)

    def _on_results_click(self, event: tk.Event) -> str:
        """Handle clicking a file header (collapse/expand) or a match row (jump & highlight)."""
        self.txt_results.focus_set()
        idx_str = self.txt_results.index(f"@{event.x},{event.y}")
        line_no = int(idx_str.split(".")[0])
        entry = self._result_line_map.get(line_no)
        if not entry:
            return "break"

        kind, payload = entry
        if kind == "header":
            grp = self._file_group_lookup.get(payload)
            if grp is not None:
                grp["collapsed"] = not grp["collapsed"]
                self._render_search_results()
        elif kind == "item":
            self._select_result_index(int(payload), jump=True)
        return "break"

    def _on_results_step(self, delta: int) -> str:
        """Navigate up/down through visible search hits using keyboard arrow keys."""
        if not self.active_search_results:
            return "break"

        if self._selected_result_idx is None:
            next_idx = 0
        else:
            next_idx = max(0, min(len(self.active_search_results) - 1, self._selected_result_idx + delta))

        self._select_result_index(next_idx, jump=True)
        return "break"

    def _select_result_index(self, idx: int, jump: bool = True) -> None:
        """Highlight selected search row and jump to the matching file/box."""
        if not (0 <= idx < len(self.active_search_results)):
            return

        self._selected_result_idx = idx
        res = self.active_search_results[idx]

        grp = self._file_group_lookup.get(str(res.file_path))
        if grp and grp["collapsed"]:
            grp["collapsed"] = False
            self._render_search_results()
        else:
            self.txt_results.config(state="normal")
            self.txt_results.tag_remove("selected_row", "1.0", tk.END)
            target_line = self._result_idx_to_line.get(idx)
            if target_line is not None:
                self.txt_results.tag_add("selected_row", f"{target_line}.0", f"{target_line}.end")
                self.txt_results.see(f"{target_line}.0")
            self.txt_results.config(state="disabled")

        if not jump:
            return

        self._flush_quick_edit_session()
        if self.var_preview_compiled.get():
            self.var_preview_compiled.set(False)

        if not self.current_file_path or self.current_file_path != res.file_path:
            self.open_file(res.file_path)

        if (res.box_index == -1 or res.line_number == 0) and self.current_doc and self.current_doc.has_metadata():
            self.is_box0_active = True
            if self.var_continuous_view.get():
                self._update_views()
                self._focus_continuous_box(-1, move_cursor=True, char_offset=res.start_pos)
            else:
                self._update_views()
                if "Title" in res.speaker:
                    self.entry_box0_title.focus_set()
                    self.entry_box0_title.selection_range(res.start_pos, res.end_pos)
                elif "Subtitle" in res.speaker:
                    self.entry_box0_subtitle.focus_set()
                    self.entry_box0_subtitle.selection_range(res.start_pos, res.end_pos)
                else:
                    self.txt_box0_summary.focus_set()
                    self.txt_box0_summary.tag_remove("search_hit", "1.0", tk.END)
                    self.txt_box0_summary.tag_add(
                        "search_hit",
                        f"1.0 + {res.start_pos}c",
                        f"1.0 + {res.end_pos}c"
                    )
            return

        self.is_box0_active = False
        if res.box_index is not None and self.current_doc:
            self.current_box_idx = res.box_index
            if self.var_continuous_view.get():
                self._update_views()
                if res.match_in_speaker:
                    self._focus_continuous_box(res.box_index, move_cursor=True)
                    self.entry_speaker.focus_set()
                    self.entry_speaker.selection_range(res.start_pos, res.end_pos)
                else:
                    self._focus_continuous_box(
                        res.box_index,
                        move_cursor=True,
                        char_offset=res.start_pos,
                        explicit_span=(res.start_pos, res.end_pos),
                    )
            else:
                self._update_views()
                if res.match_in_speaker:
                    self.entry_speaker.focus_set()
                    self.entry_speaker.selection_range(res.start_pos, res.end_pos)
                else:
                    self._highlight_dialogue_matches((res.start_pos, res.end_pos))
                    self.txt_dialogue.focus_set()
        elif not self.current_doc and res.line_number > 0:
            self._update_views()
            target_widget = self.txt_continuous if self.var_continuous_view.get() else self.txt_dialogue
            target_widget.tag_remove("search_hit", "1.0", tk.END)
            s_idx = f"{res.line_number}.{res.start_pos}"
            e_idx = f"{res.line_number}.{res.end_pos}"
            target_widget.tag_add("search_hit", s_idx, e_idx)
            target_widget.see(s_idx)
            target_widget.focus_set()

    def on_clear_search(self) -> None:
        self._is_searching = False
        self.active_search_options = None
        self._reset_search_results_state()
        self.txt_dialogue.tag_remove("search_hit", "1.0", tk.END)
        self.txt_continuous.tag_remove("search_hit", "1.0", tk.END)
        if hasattr(self, "_highlight_continuous_matches"):
            self._highlight_continuous_matches()
        self.lbl_results_title.config(text="Search Results (0 matches)")

    # -------------------------------------------------------------------------
    # Dialogs & Helpers
    # -------------------------------------------------------------------------
    def _sync_recent_files_menu(self) -> None:
        """Dynamically populate Recent Files submenu."""
        if not hasattr(self, "recent_menu"):
            return
        self.recent_menu.delete(0, tk.END)
        recents = getattr(self, "recent_files", [])
        valid_recents = [p for p in recents if isinstance(p, Path) and p.exists()]
        if not valid_recents:
            self.recent_menu.add_command(label="(No recent files)", state="disabled")
            return
        for fp in valid_recents[:12]:
            self.recent_menu.add_command(
                label=f"{fp.name}  ({fp.parent})",
                command=lambda p=fp: self.open_file(p),
            )
        self.recent_menu.add_separator()
        self.recent_menu.add_command(
            label="Clear Recent Files",
            command=self._clear_recent_files,
        )

    def _clear_recent_files(self) -> None:
        self.recent_files = []
        self._save_user_prefs(silent=True)
        self.show_toast("Cleared recent files history")

    def on_open_file(self) -> None:
        init_dir = str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) and self.last_opened_dir.exists() else None
        raw_files = filedialog.askopenfilenames(
            initialdir=init_dir,
            title="Open Story Asset or Script",
            filetypes=[
                ("Priconne Assets & Scripts", "*.unity3d;*.asset;*.txt;*.json"),
                ("Unity3D Bundles", "*.unity3d;*.asset"),
                ("Text Scripts", "*.txt;*.json"),
                ("All Files", "*.*")
            ]
        )
        if not raw_files:
            return
        if isinstance(raw_files, str):
            files = [raw_files] if raw_files else []
        else:
            files = [f for f in raw_files if f]
        if not files:
            return

        opened_any = False
        last_success: Optional[Path] = None
        for f in files:
            try:
                p = Path(f).resolve()
                self.open_file(p, refresh_ui=False)
                if p in self.open_documents:
                    opened_any = True
                    last_success = p
            except Exception as e:
                self.logger.exception(f"Failed to open '{f}':", e)

        if opened_any and last_success is not None:
            self.last_opened_dir = last_success.parent
            self.open_file(last_success, refresh_ui=True)
            self._save_user_prefs(silent=True)

    def on_open_folder(self) -> None:
        """Open a folder from menu; prompts user to open all files or set search scope."""
        init_dir = str(self.selected_search_folder) if getattr(self, "selected_search_folder", None) and self.selected_search_folder.exists() else (
            str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) and self.last_opened_dir.exists() else None
        )
        f = filedialog.askdirectory(initialdir=init_dir, title="Open Folder (Story Files or Search Scope)")
        if f:
            self._process_opened_folder(Path(f), source_label="Open Folder")

    def _get_project_display_path(self) -> str:
        """Return the effective project directory path (BepInEx, MelonLoader, XUAT, etc.)."""
        p = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if p and Path(p).exists():
            return str(p)
        if getattr(self, "xuat_search_roots", None) and self.xuat_search_roots:
            first_root = self.xuat_search_roots[0]
            if first_root.exists():
                self.project_folder = first_root
                self.bepinex_project_folder = first_root
                return str(first_root)
        parent_dir = SCRIPT_DIR.parent
        self.project_folder = parent_dir
        self.bepinex_project_folder = parent_dir
        return str(parent_dir)

    def _on_folder_path_var_trace(self) -> None:
        """Synchronize project_folder or selected_search_folder when user edits folder_path_var."""
        if getattr(self, "_syncing_folder_path_var", False):
            return
        scope_v = getattr(self, "scope_var", None)
        if not scope_v:
            return
        s = scope_v.get()
        val = self.folder_path_var.get().strip()
        if s == "project":
            if val:
                p = Path(val)
                self._set_project_folder(p)
        elif s == "folder":
            if val:
                self.selected_search_folder = Path(val)

    def _sync_scope_widgets(self) -> None:
        """Update folder/project path entry and browse button based on scope selection."""
        if not (hasattr(self, "folder_path_entry") and hasattr(self, "btn_browse_search_folder")):
            return
        scope = self.scope_var.get()
        self._syncing_folder_path_var = True
        try:
            if scope == "folder":
                if not self.btn_browse_search_folder.winfo_manager():
                    self.btn_browse_search_folder.pack(side="left", padx=(0, 2))
                if not self.folder_path_entry.winfo_manager():
                    self.folder_path_entry.pack(side="left", fill="x", expand=True, padx=(0, 2))
                self.folder_path_entry.config(state="normal")
                self.btn_browse_search_folder.config(state="normal")
                if getattr(self, "selected_search_folder", None):
                    self.folder_path_var.set(str(self.selected_search_folder))
                else:
                    self.folder_path_var.set("")
            elif scope == "project":
                if not self.btn_browse_search_folder.winfo_manager():
                    self.btn_browse_search_folder.pack(side="left", padx=(0, 2))
                if not self.folder_path_entry.winfo_manager():
                    self.folder_path_entry.pack(side="left", fill="x", expand=True, padx=(0, 2))
                self.folder_path_entry.config(state="normal")
                self.btn_browse_search_folder.config(state="normal")
                self.folder_path_var.set(self._get_project_display_path())
            else:  # "current"
                self.btn_browse_search_folder.pack_forget()
                self.folder_path_entry.pack_forget()
                self.folder_path_entry.config(state="readonly")
                self.btn_browse_search_folder.config(state="disabled")
        finally:
            self._syncing_folder_path_var = False

    def on_browse_scope_path(self) -> None:
        """Browse button handler for the active search scope ([...] on left of directory entry)."""
        scope = self.scope_var.get()
        if scope == "project":
            self.on_browse_project_folder()
        elif scope == "folder":
            self.on_open_folder()

    def on_browse_project_folder(self) -> None:
        """Browse and configure the Project Root / Mod Translation Folder."""
        init_dir = self._get_project_display_path()
        d = filedialog.askdirectory(initialdir=init_dir, title="Select Project Root / Mod Folder (BepInEx, MelonLoader, etc.)")
        if d:
            p = Path(d)
            self._set_project_folder(p)
            self.folder_path_var.set(str(p))
            self._save_user_prefs(silent=True)
            self.lbl_status.config(text=f"Project folder set to: {p}")
            self.show_toast(f"Project folder set to: {p.name}")

    # -------------------------------------------------------------------------
    # Search & Replace Actions (Find, Replace, Replace All, Multi-File Confirmation)
    # -------------------------------------------------------------------------
