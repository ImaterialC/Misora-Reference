# misora.py PART 12/18 | ORIG L15647-L17120/24804 | SHA:dcc7cb5b91ed
# SYMS: L15647:MisoraApp.on_replace_all, L16273:MisoraApp.on_undo, L16302:MisoraApp.on_redo, L16331:MisoraApp._restore_bundle_atomic, L16362:MisoraApp._apply_delta, L16720:MisoraApp._sync_edit_menu_states, L16738:MisoraApp._switch_dock_tab, L16757:MisoraApp._set_left_panel_visible, L16797:MisoraApp._on_toggle_left_panel, L16802:MisoraApp._toggle_dock_collapse, L16807:MisoraApp._refresh_opened_files_list, L16839:MisoraApp._on_opened_files_click, L16856:MisoraApp._prune_document_caches, L16945:MisoraApp.close_file, L17029:MisoraApp.close_others, L17037:MisoraApp.close_all_unmodified, L17048:MisoraApp.close_all_files, L17054:MisoraApp._close_all_documents_without_prompt, L17098:MisoraApp.on_save_project

    def on_replace_all(self) -> None:
        """Replace all occurrences in current file or across project/folder (BUG-24)."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        match_case = bool(getattr(self, "var_case", None) and self.var_case.get())
        use_regex = bool(getattr(self, "var_regex", None) and self.var_regex.get())
        ignore_ws = bool(getattr(self, "var_ignore_ws", None) and self.var_ignore_ws.get()) if getattr(self, "var_ignore_ws", None) is not None else False

        try:
            opts = SearchOptions(
                query=find_text,
                match_case=match_case,
                use_regex=use_regex,
                ignore_whitespace=ignore_ws,
            )
            search_engine = getattr(self, "search_engine", None)
            compile_fn = search_engine._compile_matcher if search_engine else ProjectSearchEngine._compile_matcher
            matcher = compile_fn(opts)
        except Exception as e:
            self.set_status(f"Invalid search pattern: {e}", is_error=True)
            messagebox.showerror("Search Error", f"Invalid search pattern:\n{e}")
            return

        self._flush_quick_edit_session()
        scope = self.scope_var.get()
        if scope == "current":
            if not self.current_file_path:
                messagebox.showinfo("Replace All", "No active file open.")
                return
            if self.current_doc and self.current_doc.boxes:
                count = 0
                skipped_locked = 0
                cross_segment_skipped_count = 0
                unchanged_matches = 0
                replace_exc: Optional[Exception] = None
                self.undo_journal.begin_batch(
                    f"Replace All '{find_text}' in {self.current_file_path.name}",
                    file_path=self.current_file_path,
                )
                try:
                    for idx in range(len(self.current_doc.boxes)):
                        box = self.current_doc.boxes[idx]
                        flat_matches = matcher(box.clean_text)
                        if not flat_matches:
                            continue
                        if self.is_box_locked(idx):
                            skipped_locked += 1
                            continue
                        old_sp = box.speaker
                        old_tx = box.clean_text
                        box_uid = _get_box_uid(box)
                        old_seg_texts = [game_to_xuat(s.text) for s in box.segs] if len(box.segs) > 1 else None
                        box_mod, _, skipped_cross = self._replace_box_preserving_segments(
                            self.current_doc,
                            idx,
                            matcher,
                            replace_text,
                            is_regex=use_regex,
                            ignore_ws=ignore_ws,
                        )
                        if skipped_cross:
                            cross_segment_skipped_count += 1
                            continue
                        if not box_mod:
                            unchanged_matches += 1
                            continue
                        updated_box = next(
                            (b for b in self.current_doc.boxes if _get_box_uid(b) == box_uid),
                            self.current_doc.boxes[idx],
                        )
                        new_tx = updated_box.clean_text
                        new_seg_texts = [game_to_xuat(s.text) for s in updated_box.segs] if len(updated_box.segs) > 1 else None
                        if new_tx == old_tx and new_seg_texts == old_seg_texts:
                            unchanged_matches += 1
                            continue
                        try:
                            self.undo_journal.record(
                                BoxEditDelta(
                                    box_index=idx,
                                    old_speaker=old_sp,
                                    new_speaker=old_sp,
                                    old_text=old_tx,
                                    new_text=new_tx,
                                    file_path=str(self.current_file_path),
                                    box_uid=box_uid,
                                    source="replace",
                                    old_seg_texts=old_seg_texts,
                                    new_seg_texts=new_seg_texts,
                                )
                            )
                        except Exception:
                            try:
                                rollback_idx = next(
                                    (i for i, b in enumerate(self.current_doc.boxes) if _get_box_uid(b) == box_uid),
                                    idx,
                                )
                                self.current_doc.inject_box(rollback_idx, None, old_tx, seg_texts=old_seg_texts)
                            except Exception as rb_exc:
                                if getattr(self, "logger", None):
                                    self.logger.exception(f"Rollback failed for box {idx}:", rb_exc)
                            raise
                        count += 1
                        self._modified_boxes.add(idx)
                        if box_uid is not None:
                            if not hasattr(self, "_modified_box_uids"):
                                self._modified_box_uids = set()
                            self._modified_box_uids.add(box_uid)
                except Exception as exc:
                    replace_exc = exc
                finally:
                    self.undo_journal.end_batch()
                if count > 0:
                    self._mark_document_dirty(self.current_file_path)
                    self._dirty_state_changed()
                    self._update_views()
                if replace_exc is not None:
                    err_msg = f"Replace All error after {count} replacement(s): {replace_exc}"
                    if getattr(self, "logger", None):
                        self.logger.exception("Replace All error:", replace_exc)
                    self.set_status(err_msg, is_error=True)
                    messagebox.showerror("Replace All Error", err_msg)
                    return
                if count > 0:
                    msg = f"Replaced in {count} box(es) in {self.current_file_path.name}"
                    if skipped_locked > 0:
                        msg += f" ({skipped_locked} locked box(es) preserved)"
                    if cross_segment_skipped_count > 0:
                        msg += f" ({cross_segment_skipped_count} cross-segment match(es) skipped)"
                    self.set_status(msg)
                    self.show_toast(f"✓ {msg}")
                    if getattr(self, "logger", None):
                        self.logger.info("Search", f"Replaced all '{find_text}' -> '{replace_text}' in {count} boxes of {self.current_file_path.name}")
                elif skipped_locked > 0 and cross_segment_skipped_count > 0:
                    self.set_status(f"All matching boxes: {skipped_locked} locked, {cross_segment_skipped_count} cross-segment skipped.")
                    messagebox.showinfo(
                        "Replace All",
                        f"Matches were found, but {skipped_locked} box(es) are locked and {cross_segment_skipped_count} match(es) span across segment boundaries.",
                    )
                elif skipped_locked > 0:
                    self.set_status(f"All matching boxes ({skipped_locked}) are locked.")
                    messagebox.showinfo("Replace All", f"Matches were found in {skipped_locked} box(es), but they are all protected by Translation Lock.")
                elif cross_segment_skipped_count > 0:
                    self.set_status(f"{cross_segment_skipped_count} cross-segment match(es) skipped to preserve pause boundaries.")
                    messagebox.showinfo(
                        "Replace All",
                        f"{cross_segment_skipped_count} match(es) span across segment boundaries and were skipped to preserve pause boundaries.",
                    )
                elif unchanged_matches > 0:
                    self.set_status(f"No changes needed — {unchanged_matches} match(es) already equal replacement.")
                    messagebox.showinfo(
                        "Replace All",
                        f"'{find_text}' found in {unchanged_matches} box(es), but no changes needed (text already matches replacement).",
                    )
                else:
                    messagebox.showinfo("Replace All", f"'{find_text}' not found in current file.")
            elif not self.current_doc and self.current_file_path:
                cur_tx = self._plain_text_content
                matches = matcher(cur_tx)
                if matches:
                    occurrences = len(matches)
                    new_tx, _ = self._apply_compiled_replacement(
                        cur_tx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=0
                    )
                    self.undo_journal.record(
                        PlainTextDelta(
                            file_path=str(self.current_file_path),
                            old_content=cur_tx,
                            new_content=new_tx,
                        ),
                        label=f"Replace All in {self.current_file_path.name}"
                    )
                    self._plain_text_content = new_tx
                    matched_k = self._find_open_doc_key(self.current_file_path)
                    if matched_k and matched_k in self.open_documents:
                        self.open_documents[matched_k]["plain_text"] = new_tx
                    self._mark_document_dirty(self.current_file_path)
                    self._dirty_state_changed()
                    self._update_views()
                    self.lbl_status.config(text=f"Replaced {occurrences} occurrence(s) in {self.current_file_path.name}")
                else:
                    messagebox.showinfo("Replace All", f"'{find_text}' not found in current file.")
        else:
            # Multi-file Replace All (MAP-010 / MAP-011 / DEC-21)
            self._save_active_document_state()
            target_roots: List[Path] = []
            if scope == "folder":
                fp = self.folder_path_var.get().strip() or (str(self.selected_search_folder) if self.selected_search_folder else "")
                if fp and Path(fp).exists():
                    target_roots = [Path(fp)]
                else:
                    messagebox.showerror("Replace All", "Please select a valid folder for Folder scope.")
                    return
            else:
                target_roots = list(self.xuat_search_roots)
                active_proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
                if active_proj and active_proj.exists():
                    text_dir = active_proj / "Text"
                    root = text_dir if text_dir.exists() else active_proj
                    if root not in target_roots:
                        target_roots.insert(0, root)

            inc_bdl = bool(getattr(self, "var_inc_bundles", None) and self.var_inc_bundles.get())
            inc_txt = bool(getattr(self, "var_inc_text", None) and self.var_inc_text.get()) if getattr(self, "var_inc_text", None) is not None else True

            seen_paths: Set[str] = set()
            candidate_files: List[Path] = []
            for root in target_roots:
                root_p = Path(root).resolve()
                if root_p.is_file():
                    norm_fp = os.path.normcase(os.path.abspath(str(root_p)))
                    if norm_fp not in seen_paths:
                        seen_paths.add(norm_fp)
                        candidate_files.append(root_p)
                elif root_p.is_dir():
                    if inc_bdl:
                        for pat in ("*.unity3d", "*.asset"):
                            for f in root_p.rglob(pat):
                                fp = f.resolve()
                                norm_fp = os.path.normcase(os.path.abspath(str(fp)))
                                if norm_fp not in seen_paths and fp.is_file():
                                    seen_paths.add(norm_fp)
                                    candidate_files.append(fp)
                    if inc_txt:
                        for f in root_p.rglob("*.txt"):
                            fp = f.resolve()
                            norm_fp = os.path.normcase(os.path.abspath(str(fp)))
                            if norm_fp not in seen_paths and fp.is_file():
                                seen_paths.add(norm_fp)
                                candidate_files.append(fp)

            active_k = self._find_open_doc_key(self.current_file_path) if self.current_file_path else None
            matching_files: Dict[Path, int] = {}
            total_matches = 0
            scan_errors: List[Tuple[str, str]] = []

            for cf in candidate_files:
                try:
                    if cf.suffix.lower() in (".unity3d", ".asset"):
                        bundle_env = None
                        try:
                            b_doc, bundle_env, _, _ = load_bundle_story(cf)
                            open_k = self._find_open_doc_key(cf)
                            locked_uids: Set[int] = set()
                            if open_k and open_k in self.open_documents:
                                entry = self.open_documents[open_k]
                                old_doc = entry.get("doc")
                                old_locked_uids = set(entry.get("locked_box_uids", set()) or ())
                                is_entry_dirty = bool(entry.get("dirty", False)) or (
                                    open_k == active_k and bool(getattr(self, "is_dirty", False))
                                )
                                if old_doc is not None and old_locked_uids:
                                    if not is_entry_dirty:
                                        ok, target_locked_uids, _, _, err_reason = self._snapshot_and_remap_doc_metadata(
                                            old_doc, entry, b_doc
                                        )
                                        if not ok:
                                            scan_errors.append((str(cf), f"Locked box verification failed: {err_reason}"))
                                            if getattr(self, "logger", None):
                                                self.logger.warning(
                                                    "Search",
                                                    f"Skipped '{cf}' during Replace All scan: {err_reason}",
                                                )
                                            continue
                                        locked_uids = target_locked_uids
                                    else:
                                        old_boxes = getattr(old_doc, "boxes", None) or []
                                        disk_boxes = getattr(b_doc, "boxes", None) or []
                                        if len(old_boxes) == len(disk_boxes):
                                            for i, ob in enumerate(old_boxes):
                                                ouid = _get_box_uid(ob)
                                                if ouid in old_locked_uids and (
                                                    self._box_structural_signature(disk_boxes[i])
                                                    == self._box_structural_signature(ob)
                                                ):
                                                    duid = _get_box_uid(disk_boxes[i])
                                                    if duid is not None:
                                                        locked_uids.add(duid)
                            elif open_k is not None and open_k == active_k:
                                locked_uids = set(getattr(self, "_locked_box_uids", set()) or ())

                            c = 0
                            for box in b_doc.boxes:
                                b_uid = _get_box_uid(box)
                                if b_uid is not None and b_uid in locked_uids:
                                    continue
                                c += len(matcher(box.clean_text))
                            if c > 0:
                                matching_files[cf] = c
                                total_matches += c
                        finally:
                            if bundle_env is not None:
                                dispose_unity_env(bundle_env)
                    else:
                        decoded = read_text_file_strictly(cf)
                        c = len(matcher(decoded.text))
                        if c > 0:
                            matching_files[cf] = c
                            total_matches += c
                except Exception as scan_ex:
                    scan_errors.append((str(cf), str(scan_ex)))
                    if getattr(self, "logger", None):
                        self.logger.warning("Search", f"Failed scanning '{cf}' during Replace All: {scan_ex}")

            if not matching_files:
                no_match_msg = f"No matches for '{find_text}' found across {len(candidate_files)} files."
                if scan_errors:
                    err_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in scan_errors[:5])
                    if len(scan_errors) > 5:
                        err_lines += f"\n  ... and {len(scan_errors) - 5} more (see log)"
                    no_match_msg += f"\n\nSkipped/unreadable file(s) ({len(scan_errors)}):\n{err_lines}"
                    self.lbl_status.config(
                        text=f"Replace All: 0 matches ({len(scan_errors)} file(s) skipped/failed)."
                    )
                messagebox.showinfo("Replace All", no_match_msg)
                return

            # Refuse/prompt before overwriting dirty open documents (BUG-24)
            dirty_open: List[Path] = []
            for fp in matching_files:
                open_k = self._find_open_doc_key(fp)
                if open_k and open_k in self.open_documents:
                    is_active_dirty = (open_k == active_k and getattr(self, "is_dirty", False))
                    if self.open_documents[open_k].get("dirty", False) or is_active_dirty:
                        dirty_open.append(open_k)

            if dirty_open:
                dirty_list = "\n".join(f"  • {p.name} ({p})" for p in dirty_open)
                ans = messagebox.askyesno(
                    "Unsaved Changes in Open Files",
                    f"The following {len(dirty_open)} open document(s) have unsaved changes that would be overwritten by Replace All:\n\n"
                    f"{dirty_list}\n\n"
                    f"Proceed and overwrite these unsaved changes?",
                    default=messagebox.NO,
                    icon=messagebox.WARNING,
                )
                if not ans:
                    self.lbl_status.config(text="Replace All cancelled: open documents have unsaved changes.")
                    return

            confirm_msg = (
                f"Replace All across multiple files:\n\n"
                f"Search query: '{find_text}'\n"
                f"Replacement:  '{replace_text}'\n\n"
                f"Found ~{total_matches} match(es) across {len(matching_files)} file(s)."
            )
            if scan_errors:
                err_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in scan_errors[:5])
                if len(scan_errors) > 5:
                    err_lines += f"\n  ... and {len(scan_errors) - 5} more (see log)"
                confirm_msg += (
                    f"\n\nWarning: {len(scan_errors)} file(s) failed scan/verification and will be skipped:\n"
                    f"{err_lines}"
                )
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

                                save_bundle_story(bundle_env, obj, doc, fpath, backup_dir=None)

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
        for delta in reversed(op.deltas):
            self._apply_delta(delta, reverse=True, refresh_ui=False)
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
        for delta in op.deltas:
            self._apply_delta(delta, reverse=False, refresh_ui=False)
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

    def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> None:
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
            if target_file and target_file != self.current_file_path:
                self.open_file(target_file)
            if self.current_doc:
                target_idx = delta.box_index
                if delta.box_uid is not None:
                    found_idx = next(
                        (i for i, b in enumerate(self.current_doc.boxes) if b.segs and b.segs[0].record.uid == delta.box_uid),
                        None
                    )
                    if found_idx is not None:
                        target_idx = found_idx
                if 0 <= target_idx < len(self.current_doc.boxes):
                    self.current_doc.inject_box(target_idx, target_sp, target_tx, seg_texts=target_segs)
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
            if target_file and target_file != self.current_file_path:
                self.open_file(target_file)
            if self.current_doc:
                self.current_doc.set_metadata(title=target_title, subtitle=target_sub, summary=target_summary)
                self.is_box0_active = True
                self.current_box_idx = 0
                self._mark_document_dirty(target_file or self.current_file_path)
                if refresh_ui:
                    self._update_views()
        elif isinstance(delta, DocumentRecordsDelta):
            target_file = Path(delta.file_path) if delta.file_path else None
            if target_file and target_file != self.current_file_path:
                self.open_file(target_file)
            self._exit_raw_edit_mode(refresh=False)
            if self.current_doc:
                target_recs = delta.old_records if reverse else delta.new_records
                target_removed = delta.old_removed_records if reverse else delta.new_removed_records
                self.current_doc.records = copy.deepcopy(target_recs)
                self.current_doc.removed_records = set(target_removed)
                self.current_doc._rebuild_boxes()

                self._locked_box_uids = set(delta.old_locked_uids if reverse else delta.new_locked_uids)
                self._original_jp_by_uid = dict(delta.old_jp_by_uid if reverse else delta.new_jp_by_uid)
                if hasattr(self, "sync_manager") and self.sync_manager is not None:
                    for b_uid, jp_txt in self._original_jp_by_uid.items():
                        self.sync_manager.register_jp_key(b_uid, jp_txt)
                target_p = target_file or self.current_file_path
                if target_p:
                    cur_p = Path(target_p).resolve()
                    if cur_p in self.open_documents:
                        self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
                        self.open_documents[cur_p]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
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
            if target_file and target_file != self.current_file_path:
                self.open_file(target_file)
            if self.current_doc and 0 <= delta.box_index < len(self.current_doc.boxes):
                old_uid = self.current_doc.boxes[delta.box_index].uid
                self.current_doc.replace_box(delta.box_index, target_snap)
                new_uid = self.current_doc.boxes[delta.box_index].uid
                target_p = target_file or self.current_file_path
                cur_p = Path(target_p).resolve() if target_p else None
                if hasattr(self, "_original_jp_by_uid") and old_uid in self._original_jp_by_uid:
                    jp_val = self._original_jp_by_uid.pop(old_uid)
                    self._original_jp_by_uid[new_uid] = jp_val
                    if hasattr(self, "sync_manager") and self.sync_manager is not None:
                        if hasattr(self.sync_manager, "unregister_jp_keys"):
                            self.sync_manager.unregister_jp_keys([old_uid])
                        self.sync_manager.register_jp_key(new_uid, jp_val)
                    if cur_p and cur_p in self.open_documents:
                        self.open_documents[cur_p]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                if hasattr(self, "_locked_box_uids") and old_uid in self._locked_box_uids:
                    self._locked_box_uids.discard(old_uid)
                    self._locked_box_uids.add(new_uid)
                    if cur_p and cur_p in self.open_documents:
                        self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
                if hasattr(self, "_modified_box_uids"):
                    self._modified_box_uids.discard(old_uid)
                    self._modified_box_uids.add(new_uid)
                    if cur_p and cur_p in self.open_documents:
                        self.open_documents[cur_p]["modified_box_uids"] = set(self._modified_box_uids)
                self.is_box0_active = False
                self.current_box_idx = delta.box_index
                self._resync_box_indices_from_uids()
                self._mark_document_dirty(target_p)
                if refresh_ui:
                    self._update_views()
        elif isinstance(delta, BoxStructuralDelta):
            target_file = Path(delta.file_path) if delta.file_path else None
            if target_file and target_file != self.current_file_path:
                self.open_file(target_file)
            if self.current_doc:
                is_insert = (delta.op_type == "insert") if not reverse else (delta.op_type != "insert")
                indices = getattr(delta, "indices", None)
                if is_insert:
                    if indices is not None and len(indices) == len(delta.snapshots):
                        for idx, snap in zip(indices, delta.snapshots):
                            self.current_doc.insert_box(idx, snap)
                        self.current_box_idx = indices[0] if indices else delta.box_index
                    else:
                        for offset, snap in enumerate(delta.snapshots):
                            self.current_doc.insert_box(delta.box_index + offset, snap)
                        self.current_box_idx = delta.box_index
                else:
                    if indices is not None:
                        delete_indices = list(indices)
                    else:
                        delete_indices = list(range(delta.box_index, delta.box_index + len(delta.snapshots)))
                    self.current_doc.delete_boxes(delete_indices)
                    target_box = indices[0] if indices else delta.box_index
                    self.current_box_idx = max(0, min(target_box, len(self.current_doc.boxes) - 1))
                self._resync_box_indices_from_uids()
                self._mark_document_dirty(target_file or self.current_file_path)
                if refresh_ui:
                    self._update_views()
                    self._sync_clean_view_to_current_box()
                    self._dirty_state_changed()
        elif isinstance(delta, PlainTextDelta):
            target_tx = delta.old_content if reverse else delta.new_content
            target_file = Path(delta.file_path) if delta.file_path else None
            if target_file and target_file != self.current_file_path:
                self.open_file(target_file)
            self._plain_text_content = target_tx
            target_p = target_file or self.current_file_path
            if target_p:
                p_res = Path(target_p).resolve()
                if p_res in self.open_documents:
                    self.open_documents[p_res]["plain_text"] = target_tx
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

                        # S9b & S09 & S01 BONUS-03: Synchronize in-memory cache using canonical keys 'env' and 'obj'
                        open_k = self._find_open_doc_key(fp)
                        if open_k and open_k in self.open_documents:
                            try:
                                b_doc, b_env, b_obj, _ = load_bundle_story(fp)
                                entry = self.open_documents[open_k]
                                old_doc = entry.get("doc")
                                old_env = entry.get("env")
                                old_jp_uids = (
                                    entry.get("original_jp_by_uid", {}).keys()
                                    if isinstance(entry.get("original_jp_by_uid"), dict)
                                    else ()
                                )
                                if hasattr(self, "_prune_document_caches"):
                                    self._prune_document_caches(open_k, old_doc, extra_uids=old_jp_uids)
                                if old_env is not None and old_env is not b_env:
                                    dispose_unity_env(old_env)
                                new_jp_by_uid = (
                                    {_get_box_uid(b): b.clean_text for b in b_doc.boxes if _get_box_uid(b) is not None}
                                    if b_doc and b_doc.boxes
                                    else {}
                                )
                                if hasattr(self, "sync_manager") and self.sync_manager is not None:
                                    for b_uid, jp_txt in new_jp_by_uid.items():
                                        self.sync_manager.register_jp_key(b_uid, jp_txt)
                                entry["doc"] = b_doc
                                entry["env"] = b_env
                                entry["obj"] = b_obj
                                entry["dirty"] = False
                                entry["boxes_count"] = len(b_doc.boxes)
                                entry["original_jp_by_uid"] = dict(new_jp_by_uid)
                                entry["modified_box_uids"] = set()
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
                                    self.is_bundle_file = True
                                    self._plain_text_content = ""
                                    self.is_dirty = False
                                    self._original_jp_by_uid = dict(new_jp_by_uid)
                                    self._modified_box_uids = set()
                                    self._modified_boxes = set()
                                    self.current_box_idx = entry["current_box_idx"]
                                    self.is_box0_active = bool(entry.get("is_box0_active", False) and b_doc.has_metadata())
                                    if hasattr(self, "_resync_box_indices_from_uids"):
                                        self._resync_box_indices_from_uids()
                                    active_updated = True
                            except Exception as ex_load:
                                self.logger.error("File I/O", f"Failed reloading bundle cache for {fp}: {ex_load}")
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

                        # S5 & S09: Synchronize in-memory cache and checkpoints if open
                        if open_k and open_k in self.open_documents:
                            entry = self.open_documents[open_k]
                            if text_to_set.startswith("#!priconne-story") and entry.get("doc") is not None:
                                try:
                                    v2_doc = StoryDocument.from_v2_text(text_to_set)
                                    old_doc = entry.get("doc")
                                    if hasattr(self, "_prune_document_caches"):
                                        self._prune_document_caches(open_k, old_doc)
                                    entry["doc"] = v2_doc
                                    entry["plain_text"] = ""
                                    entry["dirty"] = False
                                    entry["boxes_count"] = len(v2_doc.boxes)
                                    new_jp_by_uid = {
                                        _get_box_uid(b): b.clean_text
                                        for b in v2_doc.boxes
                                        if _get_box_uid(b) is not None
                                    }
                                    entry["original_jp_by_uid"] = dict(new_jp_by_uid)
                                    self._record_saved_checkpoint(open_k, v2_doc)
                                    if open_k == active_k:
                                        self.current_doc = v2_doc
                                        self._plain_text_content = ""
                                        self.is_dirty = False
                                        self._original_jp_by_uid = dict(new_jp_by_uid)
                                        if hasattr(self, "_resync_box_indices_from_uids"):
                                            self._resync_box_indices_from_uids()
                                        active_updated = True
                                    continue
                                except Exception:
                                    pass
                            entry["plain_text"] = text_to_set
                            entry["dirty"] = False
                            self._record_saved_checkpoint(open_k, None, plain_text=text_to_set)
                            if open_k == active_k:
                                self._plain_text_content = text_to_set
                                self.is_dirty = False
                                active_updated = True
            except Exception as ex:
                self.logger.error("File I/O", f"Failed applying bulk delta: {ex}")
                # S5/S9b: Rollback applied files in reverse order to ensure all-or-nothing transaction safety
                for rolled_fp, is_bdl, prev_val, r_enc, r_bom, r_nl in reversed(applied_files):
                    try:
                        open_k = self._find_open_doc_key(rolled_fp)
                        if is_bdl:
                            self._restore_bundle_atomic(prev_val, rolled_fp)
                            if open_k and open_k in self.open_documents:
                                try:
                                    rb_doc, rb_env, rb_obj, _ = load_bundle_story(rolled_fp)
                                    old_env = self.open_documents[open_k].get("env")
                                    if old_env is not None and old_env is not rb_env:
                                        dispose_unity_env(old_env)
                                    self.open_documents[open_k]["doc"] = rb_doc
                                    self.open_documents[open_k]["env"] = rb_env
                                    self.open_documents[open_k]["obj"] = rb_obj
                                    self.open_documents[open_k]["dirty"] = False
                                    self._record_saved_checkpoint(open_k, rb_doc)
                                    if open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
                                        self.current_doc = rb_doc
                                        self.current_unity_env = rb_env
                                        self.current_text_obj = rb_obj
                                        self.is_dirty = False
                                except Exception:
                                    pass
                        else:
                            if r_bom or (r_nl and r_nl != "\n"):
                                write_atomic_utf8(rolled_fp, prev_val, encoding=r_enc, has_bom=r_bom, newline=r_nl)
                            else:
                                write_atomic_utf8(rolled_fp, prev_val, encoding=r_enc)
                            if open_k and open_k in self.open_documents:
                                self.open_documents[open_k]["plain_text"] = prev_val
                                self.open_documents[open_k]["dirty"] = False
                                self._record_saved_checkpoint(open_k, None, plain_text=prev_val)
                                if open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
                                    self._plain_text_content = prev_val
                                    self.is_dirty = False
                    except Exception as rb_ex:
                        self.logger.critical("File I/O", f"Rollback failed for '{rolled_fp}': {rb_ex}")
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

    def close_file(self, file_path: Path) -> bool:
        """Close an opened file from in-memory cache, prompting if dirty (S3).

        Returns True if the file was closed, False if close was cancelled or aborted.
        """
        file_path = Path(file_path).resolve()
        if file_path == self.current_file_path:
            if not self._flush_active_widget():
                return False

        info = self.open_documents.get(file_path)
        is_dirty = (file_path == self.current_file_path and self.is_dirty) or (info and info.get("dirty", False))

        if is_dirty:
            ans = messagebox.askyesnocancel(
                "Unsaved Changes",
                f"'{file_path.name}' has unsaved changes.\nSave before closing?",
                parent=self,
            )
            if ans is None:
                return False
            if ans:
                if not self._save_document_entry(file_path):
                    return False

        if file_path == self.current_file_path and hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()

        closed_env = None
        closed_doc = None
        closed_jp_uids: Iterable[Any] = ()
        if file_path in self.open_documents:
            entry_dict = self.open_documents[file_path] if isinstance(self.open_documents[file_path], dict) else {}
            closed_env = entry_dict.get("env")
            closed_doc = entry_dict.get("doc")
            orig_jp = entry_dict.get("original_jp_by_uid")
            if isinstance(orig_jp, dict):
                closed_jp_uids = list(orig_jp.keys())
            del self.open_documents[file_path]
            self.undo_journal.prune_file(str(file_path))
            if closed_env is not None:
                dispose_unity_env(closed_env)

        if file_path == self.current_file_path and closed_doc is None:
            closed_doc = getattr(self, "current_doc", None)
        if file_path == self.current_file_path and not closed_jp_uids:
            closed_jp_uids = list(getattr(self, "_original_jp_by_uid", {}).keys())
        self._prune_document_caches(file_path, closed_doc, extra_uids=closed_jp_uids)

        self._saved_state_checkpoints.pop(str(file_path), None)

        if file_path == self.current_file_path:
            if self.current_unity_env is not None and (self.current_unity_env is closed_env or not self.open_documents):
                dispose_unity_env(self.current_unity_env)
                self.current_unity_env = None
                self.current_text_obj = None
            if self.open_documents:
                next_file = next(iter(self.open_documents))
                self.open_file(next_file)
            else:
                self._current_project_path = None
                self.current_file_path = None
                self.current_doc = None
                self.current_unity_env = None
                self.current_text_obj = None
                self.is_bundle_file = False
                self.is_dirty = False
                self._plain_text_content = ""
                if hasattr(self, "_reset_speaker_pin"):
                    self._reset_speaker_pin(notify=False)
                self._clear_card_registry()  # S4: prune stale card refs before view reset
                if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
                    self.undo_journal.set_active_file("")
                self._update_views()
                self._sync_edit_menu_states()
                try:
                    self.title(self._build_window_title())
                except Exception:
                    pass
                self.lbl_status.config(text="Ready. No files open.")

        self._refresh_opened_files_list()
        return True

    def close_others(self, keep_path: Path) -> None:
        """Close all opened files except keep_path."""
        keep_path = Path(keep_path).resolve()
        to_close = [p for p in list(self.open_documents.keys()) if p != keep_path]
        for p in to_close:
            if not self.close_file(p):
                break

    def close_all_unmodified(self) -> None:
        """Close all opened files that do not have unsaved changes."""
        to_close = []
        for p, info in list(self.open_documents.items()):
            is_dirty = (p == self.current_file_path and self.is_dirty) or info.get("dirty", False)
            if not is_dirty:
                to_close.append(p)
        for p in to_close:
            if not self.close_file(p):
                break

    def close_all_files(self) -> None:
        """Close all opened files, prompting on any unsaved changes."""
        for p in list(self.open_documents.keys()):
            if not self.close_file(p):
                break

    def _close_all_documents_without_prompt(self) -> None:
        """Close all open documents cleanly without prompting (used after ProjectDiffDialog confirmation)."""
        if hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()
        for p, info in list(self.open_documents.items()):
            env = info.get("env") if isinstance(info, dict) else None
            doc = info.get("doc") if isinstance(info, dict) else None
            jp_uids = list(info.get("original_jp_by_uid", {}).keys()) if isinstance(info, dict) and isinstance(info.get("original_jp_by_uid"), dict) else ()
            if hasattr(self, "_prune_document_caches"):
                self._prune_document_caches(p, doc, extra_uids=jp_uids)
            if env is not None:
                dispose_unity_env(env)
            if hasattr(self, "undo_journal"):
                self.undo_journal.prune_file(str(p))
            if hasattr(self, "_saved_state_checkpoints"):
                self._saved_state_checkpoints.pop(str(p), None)
        if hasattr(self, "_prune_document_caches") and (self.current_file_path or self.current_doc):
            self._prune_document_caches(
                self.current_file_path,
                self.current_doc,
                extra_uids=getattr(self, "_original_jp_by_uid", {}).keys(),
            )
        self.open_documents.clear()
        if self.current_unity_env is not None:
            dispose_unity_env(self.current_unity_env)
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
        self._original_metadata_by_path = {}
        self._clear_card_registry()
        if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
            self.undo_journal.set_active_file("")

    def on_save_project(self, save_as: bool = False) -> bool:
        """Save current workspace session to _current_project_path (Ctrl+S), or prompt (first save / Save As)."""
        if not self.open_documents:
            messagebox.showinfo("Save Project", "No files are currently open to save in a project.", parent=self)
            return False
        cur_ws = getattr(self, "_current_project_path", None)
        if not save_as and cur_ws is not None:
            return self.save_project(cur_ws)
        init_dir = str(cur_ws.parent) if cur_ws is not None else (
            str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) and self.last_opened_dir.exists() else None
        )
        init_file = cur_ws.name if cur_ws is not None else ""
        target = filedialog.asksaveasfilename(
            initialdir=init_dir,
            initialfile=init_file,
            title="Save Misora Project",
            defaultextension=MISORA_WORKSPACE_EXT,
            filetypes=[("Misora Project", f"*{MISORA_WORKSPACE_EXT}"), ("All Files", "*.*")],
        )
        if target:
            return self.save_project(Path(target))
        return False

