# misora.py PART 13/19 | ORIG L17199-L18522/25845 | SHA:fa13ca30b83a
# SYMS: L17199:MisoraApp._apply_delta, L17552:MisoraApp._sync_edit_menu_states, L17570:MisoraApp._switch_dock_tab, L17589:MisoraApp._set_left_panel_visible, L17629:MisoraApp._on_toggle_left_panel, L17634:MisoraApp._toggle_dock_collapse, L17639:MisoraApp._refresh_opened_files_list, L17671:MisoraApp._on_opened_files_click, L17688:MisoraApp._prune_document_caches, L17777:MisoraApp._reset_editor_to_empty_state, L17813:MisoraApp.close_file, L17895:MisoraApp.close_others, L17903:MisoraApp.close_all_unmodified, L17914:MisoraApp.close_all_files, L17920:MisoraApp._close_all_documents_without_prompt, L17964:MisoraApp.on_save_project, L17987:MisoraApp.save_project, L18046:MisoraApp.on_open_project, L18057:MisoraApp.open_project, L18198:MisoraApp._on_results_right_click, L18216:MisoraApp._on_opened_files_right_click, L18225:MisoraApp._show_file_context_menu, L18279:MisoraApp._open_containing_folder, L18289:MisoraApp._launch_editor_on_file, L18305:MisoraApp._choose_app_and_open, L18311:MisoraApp._copy_to_clipboard, L18316:MisoraApp._sync_external_editor_menu, L18326:MisoraApp.on_set_external_editor, L18337:MisoraApp.on_clear_external_editor, L18345:MisoraApp.on_launch_datamine, L18415:MisoraApp.on_select_datamine_exe, L18431:MisoraApp.on_open_datamine_folder, L18440:MisoraApp.on_open_backups_folder, L18444:MisoraApp.on_open_project_folder, L18457:MisoraApp.on_open_bepinex_folder, L18461:MisoraApp.on_open_program_folder, L18464:MisoraApp.on_open_xuat_text_folder, L18494:MisoraApp.on_open_redirected_resources_folder, L18516:MisoraApp.on_open_selected_search_folder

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
        if hasattr(self, "_reset_speaker_pin"):
            self._reset_speaker_pin(notify=False)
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

    def close_file(self, file_path: Path) -> bool:
        """Close an opened file from in-memory cache, prompting if dirty (S3).

        Returns True if the file was closed, False if close was cancelled or aborted.
        """
        file_path = Path(file_path).resolve()
        matched_k = self._find_open_doc_key(file_path) if hasattr(self, "_find_open_doc_key") else None
        doc_key = matched_k if matched_k is not None else file_path
        is_active = bool(
            self.current_file_path
            and self._norm_meta_path_key(file_path) == self._norm_meta_path_key(self.current_file_path)
        )
        if is_active:
            if not self._flush_active_widget():
                return False

        info = self.open_documents.get(doc_key)
        is_dirty = (is_active and self.is_dirty) or bool(info and info.get("dirty", False))

        if is_dirty:
            ans = messagebox.askyesnocancel(
                "Unsaved Changes",
                f"'{file_path.name}' has unsaved changes.\nSave before closing?",
                parent=self,
            )
            if ans is None:
                return False
            if ans:
                if not self._save_document_entry(doc_key):
                    return False

        if is_active and hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()

        closed_env = None
        closed_doc = None
        closed_jp_uids: Iterable[Any] = ()
        if doc_key in self.open_documents:
            entry_dict = self.open_documents[doc_key] if isinstance(self.open_documents[doc_key], dict) else {}
            closed_env = entry_dict.get("env")
            closed_doc = entry_dict.get("doc")
            orig_jp = entry_dict.get("original_jp_by_uid")
            if isinstance(orig_jp, dict):
                closed_jp_uids = list(orig_jp.keys())
            del self.open_documents[doc_key]
            self.undo_journal.prune_file(str(doc_key))
            if closed_env is not None:
                dispose_unity_env(closed_env)

        if is_active and closed_doc is None:
            closed_doc = getattr(self, "current_doc", None)
        if is_active:
            closed_jp_uids = set(closed_jp_uids) | set(getattr(self, "_original_jp_by_uid", {}).keys())
        self._prune_document_caches(doc_key, closed_doc, extra_uids=closed_jp_uids)

        self._saved_state_checkpoints.pop(str(file_path), None)
        self._saved_state_checkpoints.pop(str(doc_key), None)

        if is_active:
            if self.current_unity_env is not None and (self.current_unity_env is closed_env or not self.open_documents):
                dispose_unity_env(self.current_unity_env)
                self.current_unity_env = None
                self.current_text_obj = None
            if self.open_documents:
                switched = False
                for candidate_file in list(self.open_documents.keys()):
                    if self.open_file(candidate_file):
                        switched = True
                        break
                    if getattr(self, "logger", None):
                        self.logger.warning(
                            "File I/O",
                            f"Could not activate remaining open tab '{candidate_file}' after closing '{file_path.name}'",
                        )
                if not switched:
                    self._reset_editor_to_empty_state()
            else:
                self._reset_editor_to_empty_state()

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

    def save_project(self, workspace_path: Union[str, Path]) -> bool:
        """Save .misora v1 workspace session (strictly refs + state + stable locks ONLY)."""
        if not self._flush_active_widget():
            return False
        self._save_active_document_state()
        self._exit_raw_edit_mode(refresh=False)
        if hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()

        ws_path = Path(workspace_path).resolve()
        ws_dir = ws_path.parent

        file_entries: List[WorkspaceFileEntry] = []
        for raw_p, entry in self.open_documents.items():
            p = Path(raw_p).resolve()
            rel = safe_relpath(p, ws_dir)
            doc = entry.get("doc") if isinstance(entry, dict) else None
            locked_uids = set(entry.get("locked_box_uids", set())) if isinstance(entry, dict) else set()
            orig_jp_by_uid = dict(entry.get("original_jp_by_uid", {})) if isinstance(entry, dict) else {}
            stable_pairs = get_document_stable_locks(doc, locked_uids, orig_jp_by_uid)
            locked_keys = [LockedKeyEntry(box_ordinal=o, jp_sha256=h) for o, h in stable_pairs]
            file_entries.append(WorkspaceFileEntry(rel_path=rel, abs_path=str(p), locked_keys=locked_keys))

        active_file_str: Optional[str] = None
        if self.current_file_path is not None:
            cur_p = Path(self.current_file_path).resolve()
            rel_active = safe_relpath(cur_p, ws_dir)
            active_file_str = rel_active if rel_active else str(cur_p)

        view_mode = "continuous" if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get() else "dialogue"
        search_scope = self.scope_var.get() if hasattr(self, "scope_var") else "project"

        session = WorkspaceSession(
            files=file_entries,
            active_file=active_file_str,
            active_box_idx=int(getattr(self, "current_box_idx", 0)),
            is_box0_active=bool(getattr(self, "is_box0_active", False)),
            view_mode=view_mode,
            search_scope=search_scope,
        )
        try:
            save_workspace(ws_path, session)
        except Exception as exc:
            self.logger.exception(f"Failed to save project '{ws_path.name}':", exc)
            messagebox.showerror("Save Project Error", f"Could not save project '{ws_path.name}':\n{exc}", parent=self)
            return False

        self._current_project_path = ws_path
        self.lbl_status.config(
            text=(
                f"Saved project '{ws_path.name}' ({len(file_entries)} file(s)) — "
                "story edits are not yet written to bundle/XUAT (Ctrl+Shift+S to save file)."
            )
        )
        self.show_toast(
            "Project (.misora) saved — story edits are not yet written to bundle/XUAT (use Ctrl+Shift+S to save file)."
        )
        return True

    def on_open_project(self) -> None:
        """Prompt for a .misora file and open the workspace session."""
        init_dir = str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) and self.last_opened_dir.exists() else None
        target = filedialog.askopenfilename(
            initialdir=init_dir,
            title="Open Misora Project",
            filetypes=[("Misora Project", f"*{MISORA_WORKSPACE_EXT}"), ("All Files", "*.*")],
        )
        if target:
            self.open_project(Path(target))

    def open_project(self, workspace_path: Union[str, Path]) -> bool:
        """Open a .misora v1 workspace session with U-B18 diff dialog and stable lock matching."""
        ws_path = Path(workspace_path).resolve()
        ws_dir = ws_path.parent
        try:
            session = load_workspace(ws_path)
        except (WorkspaceError, UnicodeDecodeError, OSError) as exc:
            self.logger.error("Workspace", f"Failed to load '{ws_path}': {exc}")
            messagebox.showerror("Open Project Error", f"Could not open project '{ws_path.name}':\n{exc}", parent=self)
            return False

        resolved_entries: List[Tuple[WorkspaceFileEntry, Optional[Path]]] = []
        missing_labels: List[str] = []
        for entry in session.files:
            resolved = resolve_workspace_file_path(ws_dir, entry.rel_path, entry.abs_path)
            resolved_entries.append((entry, resolved))
            if resolved is None:
                missing_labels.append(entry.rel_path or entry.abs_path)

        target_paths = [resolved for _, resolved in resolved_entries if resolved is not None]

        # Safeguard 3: Flush active widget & save active state BEFORE computing diff
        if self.open_documents:
            if not self._flush_active_widget():
                return False
            self._save_active_document_state()
            diff_entries = compute_workspace_diff(
                self.open_documents,
                target_paths,
                current_file_path=self.current_file_path,
                current_is_dirty=getattr(self, "is_dirty", False),
            )
            dlg = ProjectDiffDialog(self, diff_entries, ws_path.name)
            choice = getattr(dlg, "result", "cancel")
            if choice == "cancel":
                return False
            if choice == "save":
                for p in list(self.open_documents.keys()):
                    info = self.open_documents.get(p, {})
                    is_doc_dirty = (p == self.current_file_path and getattr(self, "is_dirty", False)) or bool(
                        info.get("dirty", False) if isinstance(info, dict) else False
                    )
                    if is_doc_dirty and not self._save_document_entry(p):
                        return False

        self._close_all_documents_without_prompt()

        unresolved_notices: List[str] = []
        opened_entries: List[Tuple[WorkspaceFileEntry, Path]] = []
        for entry, resolved in resolved_entries:
            if resolved is None:
                continue
            try:
                self.open_file(resolved, refresh_ui=False)
            except Exception as exc:
                self.logger.error("Workspace", f"Failed opening '{resolved}': {exc}")
                missing_labels.append(str(resolved))
                continue

            doc_key = self._find_open_doc_key(resolved)
            if doc_key is not None and doc_key in self.open_documents:
                opened_entries.append((entry, doc_key))
                doc_entry = self.open_documents[doc_key]
                doc = doc_entry.get("doc")
                orig_map = doc_entry.get("original_jp_by_uid", {})
                stable_pairs = [(lk.box_ordinal, lk.jp_sha256) for lk in entry.locked_keys]
                if stable_pairs:
                    matched_uids, unresolved = restore_stable_locks(doc, stable_pairs, orig_map)
                    doc_entry["locked_box_uids"] = set(matched_uids)
                    if doc_key == self.current_file_path:
                        self._locked_box_uids = set(matched_uids)
                        self._resync_box_indices_from_uids()
                    if unresolved:
                        unresolved_notices.append(
                            f"{doc_key.name}: {len(unresolved)} lock(s) unresolved"
                        )

        # Restore view_mode & search_scope (Safeguard 4)
        if hasattr(self, "var_continuous_view"):
            self.var_continuous_view.set(session.view_mode == "continuous")
        if hasattr(self, "scope_var"):
            self.scope_var.set(session.search_scope)

        # Safeguard 3: All files missing grace -> restore empty state cleanly
        if not opened_entries:
            self._current_project_path = None
            self._update_top_header_title()
            self._sync_scope_widgets()
            self._update_views()
            self._refresh_opened_files_list()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            if missing_labels:
                msg = f"All {len(missing_labels)} file(s) referenced by '{ws_path.name}' were not found on disk."
                self.logger.warning("Workspace", msg)
                messagebox.showwarning("Missing Project Files", msg, parent=self)
                self.lbl_status.config(text=msg)
            return True

        # Safeguard 1 & 2: Match active_file against rel_path & abs_path, then apply cursor AFTER activation
        target_active = match_active_file(session.active_file, ws_dir, resolved_entries)
        if target_active is None:
            target_active = opened_entries[0][1]
        self.open_file(target_active, refresh_ui=False)

        if self.current_doc and self.current_doc.boxes:
            self.current_box_idx = max(0, min(session.active_box_idx, len(self.current_doc.boxes) - 1))
        else:
            self.current_box_idx = 0
        self.is_box0_active = bool(session.is_box0_active)

        active_key = self._find_open_doc_key(target_active)
        if active_key is not None and active_key in self.open_documents:
            self._locked_box_uids = set(self.open_documents[active_key].get("locked_box_uids", set()))
            self._resync_box_indices_from_uids()

        # Safeguard 4: Sync view, header title, and scope UI controls together
        self._update_top_header_title()
        self._sync_scope_widgets()
        self._update_views()
        self._refresh_opened_files_list()
        self._dirty_state_changed()
        self._sync_edit_menu_states()

        notices: List[str] = []
        if missing_labels:
            notices.append(f"Missing file(s) skipped ({len(missing_labels)}): " + ", ".join(missing_labels[:5]))
        if unresolved_notices:
            notices.append("Unresolved Translation Locks (not transferred): " + "; ".join(unresolved_notices))
        if notices:
            full_notice = "\n".join(notices)
            self.logger.warning("Workspace", full_notice)
            messagebox.showwarning("Project Open Notice", full_notice, parent=self)

        self._current_project_path = ws_path
        self.lbl_status.config(text=f"Opened project '{ws_path.name}' ({len(opened_entries)} file(s)).")
        return True

    # -------------------------------------------------------------------------
    # Right-Click Context Menus & External Editor Launching (#4D)
    # -------------------------------------------------------------------------
    def _on_results_right_click(self, event: tk.Event) -> str:
        """Right-click in search results shows file actions context menu."""
        idx_str = self.txt_results.index(f"@{event.x},{event.y}")
        line_no = int(idx_str.split(".")[0])
        entry = self._result_line_map.get(line_no)
        target_path: Optional[Path] = None
        if entry:
            kind, payload = entry
            if kind == "header":
                target_path = Path(payload)
            elif kind == "item":
                res_idx = int(payload)
                if 0 <= res_idx < len(self.active_search_results):
                    target_path = self.active_search_results[res_idx].file_path
        if target_path and target_path.exists():
            self._show_file_context_menu(event, target_path)
        return "break"

    def _on_opened_files_right_click(self, event: tk.Event) -> str:
        """Right-click in opened files list shows file actions context menu."""
        idx_str = self.txt_opened_files.index(f"@{event.x},{event.y}")
        line_no = int(idx_str.split(".")[0])
        fpath = getattr(self, "_opened_files_line_map", {}).get(line_no)
        if fpath and fpath.exists():
            self._show_file_context_menu(event, fpath)
        return "break"

    def _show_file_context_menu(self, event: tk.Event, target_path: Path) -> None:
        """Show right-click context menu with Close, Close Others, Reveal in Explorer, etc."""
        t = self.theme
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        accent_fg = best_contrast_fg(t["misora_pink"])

        menu = tk.Menu(self, tearoff=0, bg=t["bg_panel"], fg=panel_fg, activebackground=t["misora_pink"], activeforeground=accent_fg)

        menu.add_command(label=f"Switch to '{target_path.name}'", command=lambda: self.open_file(target_path))
        if target_path in self.open_documents:
            menu.add_command(label="Close File", command=lambda: self.close_file(target_path))
            menu.add_command(label="Close Others", command=lambda: self.close_others(target_path))
            menu.add_command(label="Close All Unmodified", command=self.close_all_unmodified)
            menu.add_command(label="Close All", command=self.close_all_files)
            menu.add_separator()
            doc_info = self.open_documents.get(target_path, {})
            is_bundle_target = (
                (isinstance(doc_info, dict) and bool(doc_info.get("is_bundle", False)))
                or target_path.suffix.lower() == ".unity3d"
            )
            save_label = (
                "Save & Patch Bundle (Ctrl+Shift+S)"
                if is_bundle_target
                else "Save File (Ctrl+Shift+S)"
            )
            save_cmd = (
                self.on_save
                if target_path == self.current_file_path
                else (lambda p=target_path: self._save_document_entry(p))
            )
            menu.add_command(label=save_label, command=save_cmd)

        menu.add_separator()
        menu.add_command(label="Reveal in File Explorer", command=lambda: self._open_containing_folder(target_path))

        open_with = tk.Menu(menu, tearoff=0, bg=t["bg_panel"], fg=panel_fg, activebackground=t["misora_pink"], activeforeground=accent_fg)
        open_with.add_command(label="Notepad", command=lambda: self._launch_editor_on_file("notepad.exe", target_path))
        if self.notepadpp_path and Path(self.notepadpp_path).exists():
            open_with.add_command(label="Notepad++", command=lambda: self._launch_editor_on_file(str(self.notepadpp_path), target_path))
        if self.external_editor_path and Path(self.external_editor_path).exists():
            open_with.add_command(label=f"Custom: {Path(self.external_editor_path).stem}", command=lambda: self._launch_editor_on_file(str(self.external_editor_path), target_path))
        open_with.add_separator()
        open_with.add_command(label="Choose another app...", command=lambda: self._choose_app_and_open(target_path))
        menu.add_cascade(label="Open With", menu=open_with)

        menu.add_separator()
        menu.add_command(label="Copy Full Path", command=lambda: self._copy_to_clipboard(str(target_path)))
        menu.add_command(label="Copy File Name", command=lambda: self._copy_to_clipboard(target_path.name))

        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()

    def _open_containing_folder(self, target_path: Path) -> None:
        """Reveal file in Windows Explorer."""
        try:
            if target_path.exists():
                subprocess.Popen(["explorer.exe", f"/select,{target_path}"])
            else:
                subprocess.Popen(["explorer.exe", str(target_path.parent)])
        except Exception as e:
            self.logger.error("File I/O", f"Failed to reveal in explorer: {e}")

    def _launch_editor_on_file(self, exe: str, target_path: Path) -> None:
        """Launch an external editor on target_path, warning if unsaved in Misora."""
        if target_path == self.current_file_path and self.is_dirty:
            warn = messagebox.askokcancel(
                "Unsaved Changes",
                f"'{target_path.name}' has unsaved changes in Misora.\nOpening in an external editor will show the version currently on disk.\nContinue?"
            )
            if not warn:
                return
        try:
            subprocess.Popen([exe, str(target_path)], shell=False)
            self.logger.info("External Tools", f"Opened {target_path.name} in {exe}")
        except Exception as ex:
            self.logger.exception(f"Failed to launch {exe}:", ex)
            messagebox.showerror("Launch Error", f"Failed to launch external editor:\n{ex}")

    def _choose_app_and_open(self, target_path: Path) -> None:
        """One-time browse for application to open file."""
        app = filedialog.askopenfilename(title="Choose Application to Open File", filetypes=[("Executables", "*.exe;*.bat;*.cmd"), ("All Files", "*.*")])
        if app:
            self._launch_editor_on_file(app, target_path)

    def _copy_to_clipboard(self, text: str) -> None:
        self.clipboard_clear()
        self.clipboard_append(text)
        self.lbl_status.config(text=f"Copied to clipboard: {text}")

    def _sync_external_editor_menu(self) -> None:
        if not hasattr(self, "_ext_editor_menu"):
            return
        self._ext_editor_menu.delete(0, "end")
        self._ext_editor_menu.add_command(label="Set / Change Editor Program...", command=self.on_set_external_editor)
        self._ext_editor_menu.add_command(label="Clear Editor Selection", command=self.on_clear_external_editor)
        self._ext_editor_menu.add_separator()
        cur_desc = f"Current: {self.external_editor_path.name}" if self.external_editor_path else "Current: (None - default)"
        self._ext_editor_menu.add_command(label=cur_desc, state="disabled")

    def on_set_external_editor(self) -> None:
        f = filedialog.askopenfilename(
            title="Select External Text Editor Executable",
            filetypes=[("Executables", "*.exe;*.bat;*.cmd"), ("All Files", "*.*")]
        )
        if f:
            self.external_editor_path = Path(f)
            self._save_user_prefs(silent=True)
            self.lbl_status.config(text=f"External editor set to: {self.external_editor_path.name}")
            self.logger.info("External Tools", f"Configured external editor: {self.external_editor_path}")

    def on_clear_external_editor(self) -> None:
        self.external_editor_path = None
        self._save_user_prefs(silent=True)
        self.lbl_status.config(text="External editor selection cleared.")

    # -------------------------------------------------------------------------
    # Datamine Tool Launcher (#4C)
    # -------------------------------------------------------------------------
    def on_launch_datamine(self) -> None:
        """Launch the external Datamine executable or Python script with confirmation."""
        if not self.datamine_exe or not Path(self.datamine_exe).exists():
            ans = messagebox.askyesno("Datamine Tool Not Set", "No datamine executable has been configured yet.\nWould you like to select one now?")
            if ans:
                self.on_select_datamine_exe()
            return

        exe_path = Path(self.datamine_exe)
        if not self._datamine_confirm_skip:
            dlg = tk.Toplevel(self)
            dlg.title("Confirm Datamine Launch")
            dlg.geometry("440x180")
            dlg.transient(self)
            dlg.grab_set()
            dlg.resizable(False, False)
            t = self.theme
            dlg.configure(bg=t["bg_panel"])

            confirmed = [False]
            skip_var = tk.BooleanVar(master=dlg, value=False)

            msg = f"Launch external datamine tool?\n\nProgram: {exe_path.name}\nPath: {exe_path}"
            tk.Label(dlg, text=msg, bg=t["bg_panel"], fg=best_contrast_fg(t["bg_panel"]), justify="left", wraplength=400).pack(padx=16, pady=(16, 8), fill="x")

            cb = tk.Checkbutton(dlg, text="Don't ask again this session", variable=skip_var, bg=t["bg_panel"], fg=best_contrast_fg(t["bg_panel"]), selectcolor=t["bg_dark"])
            cb.pack(padx=16, pady=4, anchor="w")

            btn_frame = tk.Frame(dlg, bg=t["bg_panel"])
            btn_frame.pack(fill="x", padx=16, pady=(8, 12), side="bottom")

            def _cancel(_e: Optional[tk.Event] = None) -> None:
                safe_grab_release(dlg)
                if dlg.winfo_exists():
                    dlg.destroy()

            def _ok() -> None:
                confirmed[0] = True
                if skip_var.get():
                    self._datamine_confirm_skip = True
                safe_grab_release(dlg)
                if dlg.winfo_exists():
                    dlg.destroy()

            dlg.protocol("WM_DELETE_WINDOW", _cancel)
            dlg.bind("<Escape>", _cancel)

            btn_cancel = ttk.Button(btn_frame, text="Cancel", style="TButton", command=_cancel)
            btn_cancel.pack(side="right", padx=4)
            btn_ok = ttk.Button(btn_frame, text="Launch Tool", style="Pink.TButton", command=_ok)
            btn_ok.pack(side="right", padx=4)
            btn_cancel.focus_set()

            self.wait_window(dlg)
            if not confirmed[0]:
                return

        try:
            cwd = str(exe_path.parent)
            if exe_path.suffix.lower() == ".py":
                cmd = [sys.executable, str(exe_path)]
            else:
                cmd = [str(exe_path)]
            subprocess.Popen(cmd, cwd=cwd, shell=False)
            self.logger.info("External Tools", f"Launched datamine tool: {exe_path}")
            self.lbl_status.config(text=f"Launched datamine tool: {exe_path.name}")
        except Exception as exc:
            self.logger.exception("Failed to launch datamine tool:", exc)
            messagebox.showerror("Datamine Launch Failed", f"Could not launch {exe_path.name}:\n{exc}")

    def on_select_datamine_exe(self) -> None:
        f = filedialog.askopenfilename(
            title="Select Datamine Executable or Script",
            filetypes=[
                ("Executables & Scripts", "*.exe;*.py;*.bat;*.cmd"),
                ("Applications", "*.exe"),
                ("Python Scripts", "*.py"),
                ("All Files", "*.*")
            ]
        )
        if f:
            self.datamine_exe = Path(f)
            self._save_user_prefs(silent=True)
            self.lbl_status.config(text=f"Datamine tool set to: {self.datamine_exe.name}")
            self.logger.info("External Tools", f"Configured datamine executable: {self.datamine_exe}")

    def on_open_datamine_folder(self) -> None:
        if self.datamine_exe and Path(self.datamine_exe).exists():
            subprocess.Popen(["explorer.exe", str(Path(self.datamine_exe).parent)])
        else:
            messagebox.showinfo("Datamine Folder", "No datamine executable is currently configured.")

    # -------------------------------------------------------------------------
    # Folders & Files Configuration Dialog (#4B)
    # -------------------------------------------------------------------------
    def on_open_backups_folder(self) -> None:
        bak_dir = self._get_backup_dir()
        subprocess.Popen(["explorer.exe", str(bak_dir)])

    def on_open_project_folder(self) -> None:
        """Open the Project Root / Mod Translation directory in Windows Explorer."""
        p = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if not p or not Path(p).exists():
            if getattr(self, "xuat_search_roots", None) and self.xuat_search_roots:
                p = self.xuat_search_roots[0]
        if p and Path(p).exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            ans = messagebox.askyesno("Project Folder", "Project / Mod translation folder is not set. Configure it now?")
            if ans:
                self.on_open_paths_dialog()

    def on_open_bepinex_folder(self) -> None:
        """Backward-compatible alias for on_open_project_folder."""
        self.on_open_project_folder()

    def on_open_program_folder(self) -> None:
        subprocess.Popen(["explorer.exe", str(SCRIPT_DIR)])

    def on_open_xuat_text_folder(self) -> None:
        """Open the Text translation directory in Windows Explorer (supports XUAT, MelonLoader, BepInEx)."""
        p: Optional[Path] = None
        proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if proj:
            proj_path = Path(proj)
            candidates = [
                proj_path / "Text",
                proj_path if proj_path.name.lower() == "text" else None,
                proj_path / "Translation" / "en" / "Text",
                proj_path / "UserData" / "Text",
            ]
            for cand in candidates:
                if cand and cand.is_dir():
                    p = cand
                    break
        if not p and getattr(self, "xuat_search_roots", None):
            for r in self.xuat_search_roots:
                if r.is_dir():
                    if r.name.lower() == "text":
                        p = r
                        break
                    if (r / "Text").is_dir():
                        p = r / "Text"
                        break
        if p and p.exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            messagebox.showinfo("Text Translation Folder", "Text translation folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_redirected_resources_folder(self) -> None:
        """Open the RedirectedResources directory in Windows Explorer (supports BepInEx, MelonLoader, custom)."""
        p: Optional[Path] = None
        proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if proj:
            proj_path = Path(proj)
            candidates = [
                proj_path / "RedirectedResources",
                proj_path.parent / "RedirectedResources",
                proj_path / "Translation" / "en" / "RedirectedResources",
                proj_path / "UserData" / "RedirectedResources",
                proj_path / "Mods" / "RedirectedResources",
            ]
            for cand in candidates:
                if cand.is_dir():
                    p = cand
                    break
        if p and p.exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            messagebox.showinfo("Redirected Resources Folder", "RedirectedResources folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_selected_search_folder(self) -> None:
        """Open the currently selected search folder in Windows Explorer."""
        if getattr(self, "selected_search_folder", None) and Path(self.selected_search_folder).is_dir():
            subprocess.Popen(["explorer.exe", str(self.selected_search_folder)])
        else:
            messagebox.showinfo("Search Folder", "No search folder is currently set. Choose one using the [...] button in the search bar or drag & drop a folder.")

