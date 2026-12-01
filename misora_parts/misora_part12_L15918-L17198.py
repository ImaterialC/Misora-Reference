# misora.py PART 12/19 | ORIG L15918-L17198/26021 | SHA:0024fa1c3c60
# SYMS: L15918:MisoraApp.on_show_find, L15929:MisoraApp.on_show_find_in_files, L15933:MisoraApp.on_show_replace, L15943:MisoraApp._hide_search_bar, L15950:MisoraApp._apply_compiled_replacement, L15997:MisoraApp._replace_box_preserving_segments, L16067:MisoraApp._confirm_closed_files_for_op, L16107:MisoraApp.on_replace_next, L16224:MisoraApp.on_replace_all, L16850:MisoraApp._restore_failed_undo_op, L16868:MisoraApp.on_undo, L16928:MisoraApp.on_redo, L16988:MisoraApp._restore_bundle_atomic, L17019:MisoraApp._ensure_delta_target_active, L17040:MisoraApp._sync_open_bundle_after_disk_restore, L17122:MisoraApp._sync_open_text_after_disk_restore

    def on_show_find(self) -> None:
        if not getattr(self, "_search_bar_visible", False):
            # search_frame and h_paned are both direct children of self (root)
            self.search_frame.pack(before=self.h_paned, fill="x", padx=8, pady=(6, 4))
            self._search_bar_visible = True
        self._sync_scope_widgets()
        if getattr(self, "_replace_row_visible", False):
            self._hide_replace_row()
        self.search_entry.focus_set()
        self.search_entry.select_range(0, tk.END)

    def on_show_find_in_files(self) -> None:
        self.scope_var.set("project")
        self.on_show_find()

    def on_show_replace(self) -> None:
        if not getattr(self, "_search_bar_visible", False):
            self.search_frame.pack(before=self.h_paned, fill="x", padx=8, pady=(6, 4))
            self._search_bar_visible = True
        self._sync_scope_widgets()
        if not getattr(self, "_replace_row_visible", False):
            self._show_replace_row()
        self.search_entry.focus_set()
        self.search_entry.select_range(0, tk.END)

    def _hide_search_bar(self) -> None:
        if hasattr(self, "search_frame"):
            self.search_frame.pack_forget()
            self._search_bar_visible = False
            target = self.txt_continuous if self.var_continuous_view.get() else self.txt_dialogue
            target.focus_set()

    def _apply_compiled_replacement(
        self,
        text: str,
        matcher: Callable[[str], List[Any]],
        replacement: str,
        is_regex: bool = False,
        ignore_ws: bool = False,
        count: int = 0,
        regex_pattern: Optional[re.Pattern] = None,
    ) -> Tuple[str, int]:
        """Apply replacement across text honoring Match Case, Regex, and Ignore Whitespace (BUG-24 / QW-R06).

        Replaces non-overlapping spans returned by matcher in reverse order to preserve indexing.
        When is_regex is True, supports group backreferences via regex substitution.
        Returns (new_text, occurrences_replaced).
        """
        if not text:
            return text, 0

        if is_regex:
            rx = regex_pattern
            if rx is None:
                if hasattr(matcher, "__closure__") and matcher.__closure__:
                    for cell in matcher.__closure__:
                        if isinstance(cell.cell_contents, re.Pattern):
                            rx = cell.cell_contents
                            break
            if rx is None:
                q = getattr(self, "search_var", None).get() if getattr(self, "search_var", None) else ""
                flags = 0 if getattr(self, "var_case", None) and self.var_case.get() else re.IGNORECASE
                rx = re.compile(q, flags)
            new_text, num = rx.subn(replacement, text, count=count)
            return new_text, num

        matches = matcher(text)
        if not matches:
            return text, 0

        if count > 0:
            matches = matches[:count]

        res = text
        for item in reversed(matches):
            start, end = item[0], item[1]
            res = res[:start] + replacement + res[end:]
        return res, len(matches)

    def _replace_box_preserving_segments(
        self,
        doc: Any,
        box_index: int,
        matcher: Callable[[str], List[Any]],
        replace_text: str,
        is_regex: bool = False,
        ignore_ws: bool = False,
        regex_pattern: Optional[re.Pattern] = None,
    ) -> Tuple[bool, int, bool]:
        """Replace matches in a box while preserving multi-segment pause boundaries (MAP-011 / STAB-W1-02).

        When len(box.segs) > 1, applies replacement independently per segment and passes
        uniform clean/XUAT seg_texts to doc.inject_box(). If matcher hits box.clean_text
        across a segment boundary with 0 per-segment hits, skips that boundary-spanning
        match so pause boundaries are never flattened.
        Returns (modified, replacements_applied, skipped_cross_segment).
        """
        box = doc.boxes[box_index]
        flat_matches = matcher(box.clean_text)
        if not flat_matches:
            return False, 0, False

        segs = getattr(box, "segs", None) or []
        if len(segs) <= 1:
            new_tx, hits = self._apply_compiled_replacement(
                box.clean_text,
                matcher,
                replace_text,
                is_regex=is_regex,
                ignore_ws=ignore_ws,
                count=0,
                regex_pattern=regex_pattern,
            )
            if hits <= 0 or new_tx == box.clean_text:
                return False, 0, False
            doc.inject_box(box_index, None, new_tx)
            return True, hits, False

        new_seg_texts: List[str] = []
        orig_seg_cleans: List[str] = []
        total_seg_hits = 0
        for seg in segs:
            seg_clean = game_to_xuat(seg.text)
            orig_seg_cleans.append(seg_clean)
            new_seg_tx, seg_hits = self._apply_compiled_replacement(
                seg_clean,
                matcher,
                replace_text,
                is_regex=is_regex,
                ignore_ws=ignore_ws,
                count=0,
                regex_pattern=regex_pattern,
            )
            if seg_hits > 0:
                new_seg_texts.append(new_seg_tx)
                total_seg_hits += seg_hits
            else:
                new_seg_texts.append(seg_clean)

        if total_seg_hits <= 0:
            return False, 0, True

        if new_seg_texts == orig_seg_cleans:
            return False, 0, False

        new_flat_text = "".join(new_seg_texts)
        doc.inject_box(box_index, None, new_flat_text, seg_texts=new_seg_texts)
        return True, total_seg_hits, False

    def _confirm_closed_files_for_op(self, op: Any, is_undo: bool = True) -> bool:
        """Prompt before modifying closed files on disk during Undo/Redo (BUG-24 / AGENTS.md §16)."""
        if not op or not hasattr(op, "deltas"):
            return True

        closed_paths: List[Path] = []
        all_paths: List[Path] = []
        for delta in op.deltas:
            if isinstance(delta, BulkFileDelta):
                for item in delta.per_file:
                    fp = Path(item[0]).resolve()
                    all_paths.append(fp)
                    if self._find_open_doc_key(fp) is None:
                        closed_paths.append(fp)

        if not closed_paths:
            return True

        action = "Undo" if is_undo else "Redo"
        file_lines = []
        for p in all_paths:
            status = " (closed - will touch disk)" if p in closed_paths else " (open tab)"
            file_lines.append(f"  • {p.name}{status}")

        msg = (
            f"{action} across multiple files:\n\n"
            f"Operation: {getattr(op, 'label', 'Bulk Operation')}\n\n"
            f"The following {len(all_paths)} file(s) will be modified on disk,\n"
            f"including {len(closed_paths)} file(s) not currently open:\n\n"
            + "\n".join(file_lines)
            + f"\n\nProceed with {action} across these files?"
        )
        ans = messagebox.askyesno(
            f"Confirm Multi-File {action}",
            msg,
            default=messagebox.NO,
            icon=messagebox.WARNING,
        )
        return bool(ans)

    def on_replace_next(self) -> None:
        """Find and replace the next occurrence in the active file."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        if not self.current_file_path:
            messagebox.showinfo("Replace", "No active file open to replace in.")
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

        if self.current_doc and self.current_doc.boxes:
            self._flush_quick_edit_session()
            box = self.current_doc.boxes[self.current_box_idx]
            matches = matcher(box.clean_text)
            if matches:
                if self.is_box_locked(self.current_box_idx):
                    self.show_toast(f"🔒 Box {self.current_box_idx + 1} is locked against edits.")
                else:
                    old_sp = box.speaker
                    old_tx = box.clean_text
                    box_uid = box.uid
                    old_segs = [s.text for s in box.segs] if len(box.segs) > 1 else None
                    new_tx, _ = self._apply_compiled_replacement(
                        box.clean_text, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=1
                    )
                    try:
                        self.current_doc.inject_box(self.current_box_idx, None, new_tx)
                    except Exception as e:
                        self.logger.exception(f"Failed to replace in box {self.current_box_idx}:", e)
                        self.set_status(f"Error replacing in box #{self.current_box_idx + 1}: {e}", is_error=True)
                        return

                    new_segs = None
                    if old_segs is not None:
                        refreshed_box = next((b for b in self.current_doc.boxes if b.segs and b.segs[0].record.uid == box_uid), None)
                        if refreshed_box:
                            new_segs = [s.text for s in refreshed_box.segs]

                    self.undo_journal.record(
                        BoxEditDelta(
                            box_index=self.current_box_idx,
                            old_speaker=old_sp,
                            new_speaker=old_sp,
                            old_text=old_tx,
                            new_text=new_tx,
                            file_path=str(self.current_file_path),
                            box_uid=box.uid,
                            source="replace",
                            old_seg_texts=old_segs,
                            new_seg_texts=new_segs,
                        ),
                        label=f"Replace in box #{self.current_box_idx + 1}"
                    )
                    self._modified_boxes.add(self.current_box_idx)
                    self._mark_document_dirty(self.current_file_path)
                    self._dirty_state_changed()
                    self._update_views()
                    self.lbl_status.config(text=f"Replaced 1 occurrence in Box #{self.current_box_idx + 1}")
                    return

            total = len(self.current_doc.boxes)
            for i in range(1, total):
                next_idx = (self.current_box_idx + i) % total
                if self.is_box_locked(next_idx):
                    continue
                if matcher(self.current_doc.boxes[next_idx].clean_text):
                    self.current_box_idx = next_idx
                    self._update_views()
                    self.lbl_status.config(text=f"Found match in Box #{next_idx + 1}. Press Replace again to replace.")
                    return
            messagebox.showinfo("Replace", f"No more occurrences of '{find_text}' found.")
        elif not self.current_doc and self.current_file_path:
            cur_tx = self._plain_text_content
            matches = matcher(cur_tx)
            if matches:
                new_tx, _ = self._apply_compiled_replacement(
                    cur_tx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=1
                )
                self.undo_journal.record(
                    PlainTextDelta(
                        file_path=str(self.current_file_path),
                        old_content=cur_tx,
                        new_content=new_tx,
                    ),
                    label=f"Replace in {self.current_file_path.name}"
                )
                self._plain_text_content = new_tx
                matched_k = self._find_open_doc_key(self.current_file_path)
                if matched_k and matched_k in self.open_documents:
                    self.open_documents[matched_k]["plain_text"] = new_tx
                self._mark_document_dirty(self.current_file_path)
                self._dirty_state_changed()
                self._update_views()
                self.lbl_status.config(text=f"Replaced 1 occurrence in {self.current_file_path.name}")
            else:
                messagebox.showinfo("Replace", f"'{find_text}' not found in current file.")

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

