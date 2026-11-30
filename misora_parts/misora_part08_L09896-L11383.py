# misora.py PART 08/18 | ORIG L9896-L11383/24804 | SHA:dcc7cb5b91ed
# SYMS: L9896:MisoraApp._update_views, L10087:MisoraApp._update_raw_view, L10125:MisoraApp._sync_raw_edit_buttons, L10149:MisoraApp._exit_raw_edit_mode, L10159:MisoraApp.on_enter_raw_edit_mode, L10175:MisoraApp.on_cancel_raw_edit_mode, L10181:MisoraApp._parse_and_validate_raw_v2, L10261:MisoraApp._remap_locks_and_jp_keys, L10294:MisoraApp.on_apply_raw_commands, L10389:MisoraApp._flush_continuous_card_edits, L10457:MisoraApp._on_card_text_edited, L10534:MisoraApp._on_card_focus_in, L10547:MisoraApp._clear_card_registry, L10592:MisoraApp._highlight_active_card_header, L10614:MisoraApp._sync_header_controls_for_card, L10651:MisoraApp._copy_single_card_dialogue, L10659:MisoraApp._card_shortcut_wrap, L10671:MisoraApp._highlight_ngui_tags_for_widget, L10685:MisoraApp.on_copy_script, L10700:MisoraApp._on_cont_mousewheel, L10708:MisoraApp._resize_cont_canvas, L10717:MisoraApp._on_toggle_select_box_mode, L10734:MisoraApp._update_select_all_boxes_ui, L10760:MisoraApp._on_select_all_boxes, L10773:MisoraApp._on_deselect_all_boxes, L10784:MisoraApp._update_dialogue_select_box_ui, L10803:MisoraApp._on_dialogue_box_sel_toggle, L10813:MisoraApp._reset_speaker_pin, L10825:MisoraApp._on_toggle_pin_speaker, L10847:MisoraApp.on_select_whole_story, L10868:MisoraApp.on_text_cut, L10882:MisoraApp.on_text_copy, L10892:MisoraApp.on_text_paste, L10905:MisoraApp._push_undo, L10913:MisoraApp._mark_document_dirty, L10927:MisoraApp._build_window_title, L10955:MisoraApp._dirty_state_changed, L10979:MisoraApp._record_saved_checkpoint, L11001:MisoraApp._evaluate_checkpoints_for_op, L11063:MisoraApp._sync_clean_view_to_current_box, L11106:MisoraApp.on_box_new, L11143:MisoraApp.on_box_copy, L11171:MisoraApp.on_box_cut, L11212:MisoraApp._clone_box_snapshot, L11224:MisoraApp._show_box_paste_mode_dialog

    def _update_views(self) -> None:
        """Update Game Display View (Page or Continuous, Raw or Compiled Preview) and Raw AST View."""
        self._update_empty_state_visibility()
        self._sync_preview_toggle_availability()
        self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        if hasattr(self, "_sync_raw_edit_buttons"):
            self._sync_raw_edit_buttons()
        compiled = self.var_preview_compiled.get()

        if not self.current_doc:
            self._hide_dialogue_preview_and_restore_editor()
            self._clear_card_registry()  # S4: prune stale card refs on plain-text / empty state
            self.speaker_var.set("")
            self.lbl_box_counter.config(text="Box: 0 / 0")
            self.lbl_voice_cue.config(text="")

            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            if compiled:
                self._insert_compiled_ngui_text(self.txt_dialogue, "1.0", self._plain_text_content)
                self.txt_dialogue.config(state="disabled")
            else:
                self.txt_dialogue.insert("1.0", self._plain_text_content)
                self._highlight_ngui_tags()
                self._highlight_dialogue_matches()
            self._auto_resize_dialogue_box()

            self.txt_continuous.config(state="normal")
            self.txt_continuous.delete("1.0", tk.END)
            if compiled:
                self._insert_compiled_ngui_text(self.txt_continuous, "1.0", self._plain_text_content)
                self.txt_continuous.config(state="disabled")
            else:
                self.txt_continuous.insert("1.0", self._plain_text_content)
                self._highlight_ngui_tags()
                self._highlight_continuous_matches()

            try:
                self.txt_raw.config(state="normal")
                self.txt_raw.delete("1.0", tk.END)
                if self.current_file_path:
                    self.txt_raw.insert("1.0", f"(Plain text file: {self.current_file_path})")
            finally:
                self.txt_raw.config(state="disabled")
            self._refresh_mtl_drawer_box()
            if hasattr(self, "_refresh_quick_edit_pane"):
                self._refresh_quick_edit_pane()
            return

        if not self.current_doc.boxes:
            self._hide_dialogue_preview_and_restore_editor()
            self.speaker_var.set("")
            self.lbl_voice_cue.config(text="")
            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            self.txt_continuous.config(state="normal")
            self.txt_continuous.delete("1.0", tk.END)
            try:
                self.txt_raw.config(state="normal")
                self.txt_raw.delete("1.0", tk.END)
            finally:
                self.txt_raw.config(state="disabled")
            self.lbl_box_counter.config(text="Box: 0 / 0")
            self._auto_resize_dialogue_box()
            self._refresh_mtl_drawer_box()
            if hasattr(self, "_refresh_quick_edit_pane"):
                self._refresh_quick_edit_pane()
            return

        if self.is_box0_active:
            if not self.current_doc or not self.current_doc.has_metadata():
                self.is_box0_active = False
            else:
                total_boxes = len(self.current_doc.boxes)
                self.speaker_var.set("")
                if hasattr(self, "entry_speaker"):
                    self.entry_speaker.config(state="disabled")
                if hasattr(self, "btn_speaker_dropdown"):
                    self.btn_speaker_dropdown.config(state="disabled")
                self.lbl_box_counter.config(text=f"Box: 0 / {total_boxes} (Story Metadata)")
                self.lbl_voice_cue.config(text="")
                if hasattr(self, "btn_prev"):
                    self.btn_prev.config(state="disabled")
                if hasattr(self, "btn_next"):
                    self.btn_next.config(state="normal" if total_boxes > 0 else "disabled")

                if self.var_continuous_view.get():
                    self._render_continuous_view()
                    self._focus_continuous_box(-1, move_cursor=True)
                else:
                    if hasattr(self, "dialogue_preview_canvas") and self._is_widget_packed(self.dialogue_preview_canvas):
                        self.dialogue_preview_canvas.pack_forget()
                    if hasattr(self, "clean_editor_row") and self._is_widget_packed(self.clean_editor_row):
                        self.clean_editor_row.pack_forget()
                    if hasattr(self, "ruler_clean") and self._is_widget_packed(self.ruler_clean):
                        self.ruler_clean.pack_forget()
                    if hasattr(self, "panel_box0_metadata") and not self._is_widget_packed(self.panel_box0_metadata):
                        self.panel_box0_metadata.pack(fill="both", expand=True)

                    meta = self.current_doc.get_metadata()
                    self.var_box0_title.set(meta.get("title", ""))
                    self.var_box0_subtitle.set(meta.get("subtitle", ""))
                    self.txt_box0_summary.delete("1.0", tk.END)
                    self.txt_box0_summary.insert("1.0", meta.get("summary", ""))
                    self._update_box0_char_counter()
                    self.gd_canvas.yview_moveto(0.0)

                self._update_raw_view()
                self._update_char_overflow_indicator()
                if hasattr(self, "_refresh_quick_edit_pane"):
                    self._refresh_quick_edit_pane()
                if hasattr(self, "_translator_dialog") and self._translator_dialog and self._translator_dialog.winfo_exists():
                    self._translator_dialog.refresh_box()
                return

        if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
            self.panel_box0_metadata.pack_forget()
        if compiled and not self.var_continuous_view.get():
            if hasattr(self, "clean_editor_row") and self._is_widget_packed(self.clean_editor_row):
                self.clean_editor_row.pack_forget()
            if hasattr(self, "ruler_clean") and self._is_widget_packed(self.ruler_clean):
                self.ruler_clean.pack_forget()
            if hasattr(self, "dialogue_preview_canvas") and not self._is_widget_packed(self.dialogue_preview_canvas):
                self.dialogue_preview_canvas.pack(fill="both", expand=True)
        else:
            self._hide_dialogue_preview_and_restore_editor()

        total_boxes = len(self.current_doc.boxes)
        self.current_box_idx = max(0, min(self.current_box_idx, total_boxes - 1))
        box = self.current_doc.boxes[self.current_box_idx]

        if hasattr(self, "entry_speaker"):
            self.entry_speaker.config(state="normal")
        if hasattr(self, "btn_speaker_dropdown"):
            self.btn_speaker_dropdown.config(state="normal")
        self.speaker_var.set(box.speaker)
        self._speaker_ac_user_typed = False
        self.lbl_box_counter.config(text=f"Box: {self.current_box_idx + 1} / {total_boxes}")
        if hasattr(self, "lbl_voice_cue"):
            self.lbl_voice_cue.config(text=f"Voice Cue: {box.voice_cue}" if box.voice_cue else "")
        if hasattr(self, "lbl_segs_badge"):
            self.lbl_segs_badge.config(text=f"{len(box.segs)} segs" if len(box.segs) > 1 else "")

        if hasattr(self, "btn_lock_box") and self.btn_lock_box.winfo_exists():
            is_locked = self.current_box_idx in self._locked_boxes
            lock_bg = self.theme["accent_yellow"] if is_locked else self.theme["bg_panel"]
            lock_fg = best_contrast_fg(lock_bg, self.theme["fg_text"], "#ffffff")
            self.btn_lock_box.config(
                text="🔒" if is_locked else "🔓",
                bg=lock_bg,
                fg=lock_fg,
                bd=0,
                relief="flat",
                highlightthickness=0,
            )

        if hasattr(self, "btn_prev"):
            can_prev = (self.current_box_idx > 0) or (self.current_doc and self.current_doc.has_metadata())
            self.btn_prev.config(state="normal" if can_prev else "disabled")
        if hasattr(self, "btn_next"):
            self.btn_next.config(state="normal" if self.current_box_idx < total_boxes - 1 else "disabled")

        if self.var_continuous_view.get():
            self._render_continuous_view()
            self._focus_continuous_box(self.current_box_idx, move_cursor=True)
        elif compiled:
            self._render_dialogue_preview_frame(box.speaker, box.clean_text)
            self.gd_canvas.yview_moveto(0.0)
            self.gd_inner.update_idletasks()
            self._sync_gd_scroll_bounds()
        else:
            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            self.txt_dialogue.insert("1.0", box.clean_text)
            self.txt_dialogue.edit_modified(False)
            self._highlight_ngui_tags()
            self._highlight_dialogue_matches()
            self._highlight_secret_whitespace(self.txt_dialogue)
            self._update_gutter_clean()
            self.gd_canvas.yview_moveto(0.0)
            self._auto_resize_dialogue_box()

        self._update_raw_view()
        self._update_char_overflow_indicator()
        self._refresh_mtl_drawer_box()
        if hasattr(self, "_refresh_quick_edit_pane"):
            self._refresh_quick_edit_pane()
        if hasattr(self, "_translator_dialog") and self._translator_dialog and self._translator_dialog.winfo_exists():
            self._translator_dialog.refresh_box()

    def _update_raw_view(self) -> None:
        """Render Raw AST View and highlight records associated with current_box_idx or Box 0."""
        if getattr(self, "_raw_edit_mode", False):
            return
        self.txt_raw.config(state="normal")
        try:
            self.txt_raw.delete("1.0", tk.END)
            if not self.current_doc:
                return

            active_rec_indices = set()
            if getattr(self, "is_box0_active", False) and self.current_doc:
                for idx, r in enumerate(self.current_doc.records):
                    if (r.cmd_id == 0 and len(r.args) > 0 and r.args[0]) or \
                       (r.cmd_id == 32 and len(r.args) > 0 and r.args[0]) or \
                       (r.cmd_id == 1 and len(r.args) > 0 and r.args[0]):
                        active_rec_indices.add(idx)
            elif self.current_doc and self.current_doc.boxes and 0 <= self.current_box_idx < len(self.current_doc.boxes):
                active_box = self.current_doc.boxes[self.current_box_idx]
                active_uids = {s.record.uid for s in active_box.segs}
                active_rec_indices = {i for i, r in enumerate(self.current_doc.records) if r.uid in active_uids}

            raw_lines = []
            first_active_line = None
            for i, r in enumerate(self.current_doc.records):
                args_str = "  ".join(f"'{a}'" for a in r.args)
                is_active = i in active_rec_indices
                if is_active and first_active_line is None:
                    first_active_line = i + 1
                marker = " >> " if is_active else "    "
                raw_lines.append(f"{marker}[{i:03d}] {r.cmd_name:<14} {args_str}")

            self.txt_raw.insert("1.0", "\n".join(raw_lines))
            if first_active_line is not None:
                self.txt_raw.see(f"{first_active_line}.0")
        finally:
            self.txt_raw.config(state="disabled")

    def _sync_raw_edit_buttons(self) -> None:
        """Sync visibility and enabled state of Raw Commands edit/apply/cancel buttons."""
        in_edit = bool(getattr(self, "_raw_edit_mode", False))
        has_doc = self.current_doc is not None
        if hasattr(self, "btn_edit_raw") and self.btn_edit_raw.winfo_exists():
            if in_edit:
                self.btn_edit_raw.pack_forget()
            else:
                self.btn_edit_raw.config(state="normal" if has_doc else "disabled")
                if not self.btn_edit_raw.winfo_manager():
                    self.btn_edit_raw.pack(side="right", padx=(4, 0))
        if hasattr(self, "btn_apply_raw") and self.btn_apply_raw.winfo_exists():
            if in_edit:
                if not self.btn_apply_raw.winfo_manager():
                    self.btn_apply_raw.pack(side="right", padx=(4, 0))
            else:
                self.btn_apply_raw.pack_forget()
        if hasattr(self, "btn_cancel_raw") and self.btn_cancel_raw.winfo_exists():
            if in_edit:
                if not self.btn_cancel_raw.winfo_manager():
                    self.btn_cancel_raw.pack(side="right", padx=(4, 0))
            else:
                self.btn_cancel_raw.pack_forget()

    def _exit_raw_edit_mode(self, refresh: bool = True) -> None:
        """Exit Raw Commands edit mode cleanly and restore read-only state (BUG-37)."""
        self._raw_edit_mode = False
        if hasattr(self, "txt_raw") and self.txt_raw.winfo_exists():
            self.txt_raw.config(state="disabled")
        if hasattr(self, "_sync_raw_edit_buttons"):
            self._sync_raw_edit_buttons()
        if refresh:
            self._update_raw_view()

    def on_enter_raw_edit_mode(self) -> None:
        """Enter whole-file lossless v2 editing mode in Raw Commands (FEAT-11)."""
        if not self.current_doc:
            self.show_toast("No story document loaded")
            return
        self._flush_active_widget()
        self._raw_edit_mode = True
        self.txt_raw.config(state="normal")
        self.txt_raw.delete("1.0", tk.END)
        self.txt_raw.insert("1.0", self.current_doc.to_v2_text())
        self._sync_raw_edit_buttons()
        if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
            self.lbl_status.config(
                text="Raw Commands Edit Mode (v2) — click Apply Raw to commit or Revert / Cancel to discard."
            )

    def on_cancel_raw_edit_mode(self) -> None:
        """Discard Raw Commands v2 edits and return to read-only view."""
        self._exit_raw_edit_mode(refresh=True)
        if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
            self.lbl_status.config(text="Raw Commands edit cancelled.")

    @staticmethod
    def _parse_and_validate_raw_v2(v2_text: str) -> StoryDocument:
        """Parse and structurally validate lossless v2 text via binary round-trip (NO-07, DEF-02)."""
        if not isinstance(v2_text, str) or not v2_text.strip():
            raise ValueError("Raw Commands v2 text is empty.")

        lines = [l.rstrip("\r\n") for l in v2_text.splitlines()]
        if lines and lines[0].startswith("#!priconne-story"):
            lines.pop(0)

        from core.story_ast import DEFAULT_CATEGORIES  # local import to avoid top-level churn

        i = 0
        has_record_blocks = False
        while i < len(lines):
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i >= len(lines):
                break
            has_record_blocks = True
            header = lines[i].strip()
            i += 1

            if "#" in header:
                _cmd_name, cid_str = header.split("#", 1)
                if not cid_str.isdigit():
                    raise ValueError(f"Invalid numeric command ID in header '{header}'.")
                cid = int(cid_str)
                if not (0 <= cid <= 65535):
                    raise ValueError(f"Command ID {cid} out of uint16 range (0..65535) in '{header}'.")
            elif header.startswith("cmd_"):
                cid_str = header[4:]
                if not cid_str.isdigit():
                    raise ValueError(f"Invalid numeric command header '{header}'.")
                cid = int(cid_str)
                if not (0 <= cid <= 65535):
                    raise ValueError(f"Command ID {cid} out of uint16 range (0..65535) in '{header}'.")
            else:
                if header not in _AST_INV_CMD_MAP:
                    raise ValueError(f"Unknown command name '{header}' without explicit #<id>.")

            while i < len(lines):
                l = lines[i]
                i += 1
                if not l.strip():
                    break
                if l in DEFAULT_CATEGORIES and not l.startswith("\\"):
                    break
                if l.startswith("\\b64:"):
                    _ast_unescape_arg(l)

        if not has_record_blocks:
            raise ValueError("Raw Commands v2 text contains no command records.")

        candidate = StoryDocument.from_v2_text(v2_text)
        if not candidate.records:
            raise ValueError("Parsed v2 document contains zero records.")

        for idx, rec in enumerate(candidate.records):
            if not (0 <= rec.cmd_id <= 65535):
                raise ValueError(f"Record {idx} ({rec.cmd_name}) has out-of-range cmd_id {rec.cmd_id}.")

        binary_bytes = candidate.to_binary()
        roundtrip = StoryDocument.from_binary(binary_bytes)
        if len(roundtrip.records) != len(candidate.records):
            raise ValueError(
                f"Binary round-trip record count mismatch ({len(roundtrip.records)} != {len(candidate.records)})."
            )
        for idx, (orig_r, rt_r) in enumerate(zip(candidate.records, roundtrip.records)):
            if orig_r.cmd_id != rt_r.cmd_id:
                raise ValueError(
                    f"Binary round-trip cmd_id mismatch at record {idx}: {rt_r.cmd_id} != {orig_r.cmd_id}."
                )
            expected_args = [a if a != "" else " " for a in orig_r.args]
            if rt_r.args != expected_args:
                raise ValueError(
                    f"Binary round-trip argument parity mismatch at record {idx} ({orig_r.cmd_name})."
                )
        return candidate

    def _remap_locks_and_jp_keys(
        self,
        stable_locks: List[Tuple[int, str]],
        old_jp_by_ordinal: Dict[int, str],
        old_clean_by_ordinal: Dict[int, str],
    ) -> None:
        """Remap _original_jp_by_uid and _locked_box_uids via stable composite keys (CLAUDE-N02)."""
        new_jp_by_uid: Dict[int, str] = {}
        if self.current_doc and self.current_doc.boxes:
            for i, box in enumerate(self.current_doc.boxes):
                new_uid = _get_box_uid(box)
                if new_uid is None:
                    continue
                if i in old_jp_by_ordinal and box.clean_text == old_clean_by_ordinal.get(i):
                    new_jp_by_uid[new_uid] = old_jp_by_ordinal[i]
                else:
                    new_jp_by_uid[new_uid] = box.clean_text

        matched_uids, _unresolved = restore_stable_locks(self.current_doc, stable_locks, new_jp_by_uid)
        self._locked_box_uids = set(matched_uids)
        self._original_jp_by_uid = new_jp_by_uid

        if hasattr(self, "sync_manager") and self.sync_manager is not None:
            for b_uid, jp_txt in new_jp_by_uid.items():
                self.sync_manager.register_jp_key(b_uid, jp_txt)

        if self.current_file_path:
            cur_p = Path(self.current_file_path).resolve()
            if cur_p in self.open_documents:
                self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
                self.open_documents[cur_p]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
        self._resync_box_indices_from_uids()

    def on_apply_raw_commands(self) -> None:
        """Confirm, validate, and atomically commit whole-file Raw Commands v2 edits (FEAT-11)."""
        if not self.current_doc:
            return
        self._flush_quick_edit_session()
        confirmed = messagebox.askyesno(
            "Apply Raw Commands",
            "Applying Raw Commands will replace all workspace records for the current document.\n\n"
            "Do you want to validate and apply these changes?",
            parent=self,
        )
        if not confirmed:
            return

        raw_text = self.txt_raw.get("1.0", "end-1c")
        try:
            candidate = self._parse_and_validate_raw_v2(raw_text)
        except Exception as exc:
            self._exit_raw_edit_mode(refresh=True)
            messagebox.showerror(
                "Raw Commands Validation Error",
                f"Failed to parse or validate Raw Commands v2 script:\n\n{exc}\n\n"
                "No changes were applied; Raw Commands has been reverted.",
                parent=self,
            )
            if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
                self.lbl_status.config(text=f"Raw Commands error: {exc}")
            return

        # Snapshot pre-edit state before mutating
        old_records = copy.deepcopy(self.current_doc.records)
        old_removed = set(self.current_doc.removed_records)
        old_box_idx = int(getattr(self, "current_box_idx", 0))
        old_is_box0 = bool(getattr(self, "is_box0_active", False))
        old_locked_uids = set(getattr(self, "_locked_box_uids", set()))
        old_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))

        stable_locks = get_document_stable_locks(self.current_doc, old_locked_uids, old_jp_by_uid)
        old_jp_by_ordinal = {
            i: old_jp_by_uid.get(_get_box_uid(b), b.clean_text)
            for i, b in enumerate(self.current_doc.boxes)
        }
        old_clean_by_ordinal = {i: b.clean_text for i, b in enumerate(self.current_doc.boxes)}

        # Mutate AST & rebuild Box projection
        self.current_doc.records = copy.deepcopy(candidate.records)
        self.current_doc.removed_records = set()
        self.current_doc._rebuild_boxes()

        # Remap stable locks & immutable JP keys
        self._remap_locks_and_jp_keys(stable_locks, old_jp_by_ordinal, old_clean_by_ordinal)

        # Clamp cursor bounds safely
        if self.current_doc.boxes:
            self.current_box_idx = max(0, min(old_box_idx, len(self.current_doc.boxes) - 1))
        else:
            self.current_box_idx = 0
        self.is_box0_active = bool(old_is_box0 and self.current_doc.has_metadata())

        new_records = copy.deepcopy(self.current_doc.records)
        new_locked_uids = set(getattr(self, "_locked_box_uids", set()))
        new_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))

        # Record single atomic DocumentRecordsDelta
        self.undo_journal.record(
            DocumentRecordsDelta(
                file_path=str(self.current_file_path or ""),
                old_records=old_records,
                new_records=new_records,
                old_removed_records=old_removed,
                new_removed_records=set(),
                old_box_idx=old_box_idx,
                new_box_idx=self.current_box_idx,
                old_is_box0=old_is_box0,
                new_is_box0=self.is_box0_active,
                old_locked_uids=old_locked_uids,
                new_locked_uids=new_locked_uids,
                old_jp_by_uid=old_jp_by_uid,
                new_jp_by_uid=new_jp_by_uid,
            ),
            label="Edit Raw Commands",
        )

        self._mark_document_dirty(self.current_file_path)
        self._exit_raw_edit_mode(refresh=False)
        self._update_views()
        self._sync_clean_view_to_current_box()
        self._dirty_state_changed()
        if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
            self.lbl_status.config(text="Applied Raw Commands v2 changes.")
        self.logger.info("Edit", "Applied Raw Commands v2 edits.")

    # -------------------------------------------------------------------------
    # Continuous View: Box Card Stream Architecture & Two-Way Sync
    # -------------------------------------------------------------------------
    def _flush_continuous_card_edits(self) -> None:
        """Flush any uncommitted edits from active Box Cards or plain text back into model."""
        if not self.current_doc:
            if hasattr(self, "txt_continuous") and self.txt_continuous.winfo_exists():
                if not getattr(self, "var_preview_compiled", None) or not self.var_preview_compiled.get():
                    new_tx = self.txt_continuous.get("1.0", "end-1c")
                    if self._plain_text_content != new_tx:
                        old_tx = self._plain_text_content
                        self.undo_journal.record(
                            PlainTextDelta(
                                file_path=str(self.current_file_path or ""),
                                old_content=old_tx,
                                new_content=new_tx,
                            ),
                            label=f"Edit {self.current_file_path.name if self.current_file_path else 'text'}"
                        )
                        self._plain_text_content = new_tx
                        if self.current_file_path and self.current_file_path in self.open_documents:
                            self.open_documents[self.current_file_path]["plain_text"] = new_tx
                        self._mark_document_dirty(self.current_file_path)
            return

        self._flush_quick_edit_session()
        if not getattr(self, "_card_widgets", None):
            return

        for b_idx, card_info in list(self._card_widgets.items()):
            if b_idx == -1:
                continue
            if 0 <= b_idx < len(self.current_doc.boxes):
                txt_w = card_info.get("txt")
                if txt_w and txt_w.winfo_exists():
                    new_tx = txt_w.get("1.0", "end-1c")
                    box = self.current_doc.boxes[b_idx]
                    if box.clean_text != new_tx:
                        old_sp = box.speaker
                        old_tx = box.clean_text
                        box_uid = box.segs[0].record.uid if box.segs else None
                        old_segs = [s.text for s in box.segs] if len(box.segs) > 1 else None
                        try:
                            self.current_doc.inject_box(b_idx, None, new_tx)
                        except Exception as e:
                            self.logger.exception(f"Failed to flush card edit for box {b_idx}:", e)
                            self.set_status(f"Error flushing box #{b_idx + 1}: {e}", is_error=True)
                            continue

                        new_segs = None
                        if old_segs is not None:
                            refreshed_box = next((b for b in self.current_doc.boxes if b.segs and b.segs[0].record.uid == box_uid), None)
                            if refreshed_box:
                                new_segs = [s.text for s in refreshed_box.segs]

                        delta = BoxEditDelta(
                            box_index=b_idx,
                            old_speaker=old_sp,
                            new_speaker=old_sp,
                            old_text=old_tx,
                            new_text=new_tx,
                            file_path=str(self.current_file_path or ""),
                            box_uid=box_uid,
                            source=getattr(self, "_current_edit_source", "keyboard"),
                            old_seg_texts=old_segs,
                            new_seg_texts=new_segs,
                        )
                        self.undo_journal.record(delta, label=f"Edit box #{b_idx + 1}")
                        self._modified_boxes.add(b_idx)
                        self._mark_document_dirty(self.current_file_path)

    def _on_card_text_edited(self, box_idx: int, txt_w: tk.Text, gutter: Optional[tk.Text] = None) -> bool:
        """Handle inline typing inside a Box Card. Returns True if content was mutated (BUG-30)."""
        if getattr(self, "_suppress_continuous_events", False) or self.var_preview_compiled.get():
            return False
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return False

        self._flush_quick_edit_session()
        new_tx = txt_w.get("1.0", "end-1c")
        box = self.current_doc.boxes[box_idx]
        mutated = False
        if box.clean_text != new_tx:
            old_sp = box.speaker
            old_tx = box.clean_text
            box_uid = box.segs[0].record.uid if box.segs else None
            old_segs = [s.text for s in box.segs] if len(box.segs) > 1 else None
            try:
                self.current_doc.inject_box(box_idx, None, new_tx)
            except Exception as e:
                self.logger.exception(f"Failed to inject box {box_idx}:", e)
                self.set_status(f"Error updating box #{box_idx + 1}: {e}", is_error=True)
                return False

            new_segs = None
            if old_segs is not None:
                refreshed_box = next((b for b in self.current_doc.boxes if b.segs and b.segs[0].record.uid == box_uid), None)
                if refreshed_box:
                    new_segs = [s.text for s in refreshed_box.segs]

            delta = BoxEditDelta(
                box_index=box_idx,
                old_speaker=old_sp,
                new_speaker=old_sp,
                old_text=old_tx,
                new_text=new_tx,
                file_path=str(self.current_file_path or ""),
                box_uid=box_uid,
                source=getattr(self, "_current_edit_source", "keyboard"),
                old_seg_texts=old_segs,
                new_seg_texts=new_segs,
            )
            self.undo_journal.record(delta, label=f"Edit box #{box_idx + 1}")
            self._modified_boxes.add(box_idx)
            self._mark_document_dirty(self.current_file_path)
            try:
                self._update_raw_view()
            except Exception:
                pass
            mutated = True

        # Dynamically adjust text widget height to fit content (min 2, max 10)
        line_count = max(1, new_tx.count("\n") + 1)
        eff_height = max(2, min(10, line_count))
        try:
            if int(txt_w.cget("height")) != eff_height:
                txt_w.config(height=eff_height)
        except Exception:
            pass

        if gutter:
            try:
                gutter.config(state="normal", height=eff_height)
                gutter.delete("1.0", tk.END)
                gutter.insert("1.0", "\n".join(str(n) for n in range(1, line_count + 1)))
                self._apply_gutter_overflow_tag(gutter)
                gutter.config(state="disabled")
            except Exception:
                pass

        if hasattr(self, "cont_canvas"):
            self.cont_canvas.configure(scrollregion=self.cont_canvas.bbox("all"))

        self._highlight_ngui_tags_for_widget(txt_w)
        if mutated and box_idx == getattr(self, "current_box_idx", -1):
            self._refresh_quick_edit_pane()
        return mutated

    def _on_card_focus_in(self, box_idx: int) -> None:
        """Update active indicators and controls when a Box Card gains focus."""
        if getattr(self, "_suppress_continuous_events", False) or not self.current_doc:
            return

        self.is_box0_active = (box_idx == -1)
        if box_idx != -1 and 0 <= box_idx < len(self.current_doc.boxes):
            self.current_box_idx = box_idx

        self._highlight_active_card_header(box_idx)
        self._sync_header_controls_for_card(box_idx)
        self._update_raw_view()

    def _clear_card_registry(self) -> None:
        """Destroy/prune stale card refs and reset virtualized pool bindings (S4 / S10)."""
        for _b_idx, card_info in list(self._card_widgets.items()):
            card = card_info.get("card")
            try:
                if card is not None and card.winfo_exists():
                    card.destroy()
            except Exception:
                pass
        self._card_widgets.clear()
        if hasattr(self, "_as_visible_cards"):
            self._as_visible_cards.clear()
        if hasattr(self, "_as_slots"):
            self._as_slots.clear()
        if hasattr(self, "_as_slot_offsets"):
            self._as_slot_offsets.clear()
        if hasattr(self, "_as_slot_heights"):
            self._as_slot_heights.clear()
        self._as_total_height = 0
        self._as_scroll_y = 0.0
        for card in getattr(self, "_as_card_pool", []):
            card.bound_box_idx = None
            card.bound_box_uid = None
            try:
                if card.win_id is not None and hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
                    self.cont_canvas.itemconfigure(card.win_id, state="hidden")
                if card.txt_body.winfo_exists():
                    card.txt_body.config(state="normal")
                    card.txt_body.delete("1.0", tk.END)
                    card.txt_body.config(state="disabled")
            except Exception:
                pass
        box0 = getattr(self, "_as_box0_card", None)
        if box0 is not None:
            try:
                if box0.win_id is not None and hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
                    self.cont_canvas.itemconfigure(box0.win_id, state="hidden")
                if box0.txt_summary.winfo_exists():
                    box0.txt_summary.config(state="normal")
                    box0.txt_summary.delete("1.0", tk.END)
                    box0.txt_summary.config(state="disabled")
            except Exception:
                pass
        self._qe_session = None

    def _highlight_active_card_header(self, active_idx: int) -> None:
        """Highlight the header background of the active card in Continuous View."""
        t = self.theme
        if not hasattr(self, "_card_widgets"):
            return
        for b_idx, card_info in self._card_widgets.items():
            hdr = card_info.get("hdr")
            if not hdr or not hdr.winfo_exists():
                continue
            is_active = (b_idx == active_idx)
            if b_idx == -1:
                bg_col = t["highlight_bg"] if is_active else ("#dfd1f5" if self._is_light_theme() else "#2d1d29")
            else:
                bg_col = t["highlight_bg"] if is_active else t["bg_panel"]
            try:
                hdr.configure(bg=bg_col)
                for child in hdr.winfo_children():
                    if isinstance(child, (tk.Label, tk.Frame)):
                        child.configure(bg=bg_col)
            except Exception:
                pass

    def _sync_header_controls_for_card(self, box_idx: int) -> None:
        """Sync top ribbon controls (speaker, voice cue, box counter) to active card."""
        if not self.current_doc:
            return
        total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
        if box_idx == -1:
            self.speaker_var.set("")
            self._speaker_ac_user_typed = False
            if hasattr(self, "entry_speaker"):
                self.entry_speaker.config(state="disabled")
            if hasattr(self, "btn_speaker_dropdown"):
                self.btn_speaker_dropdown.config(state="disabled")
            self.lbl_box_counter.config(text=f"Box: 0 / {total} (Story Metadata)")
            self.lbl_voice_cue.config(text="")
            if hasattr(self, "btn_prev"):
                self.btn_prev.config(state="disabled")
            if hasattr(self, "btn_next"):
                self.btn_next.config(state="normal" if total > 0 else "disabled")
        elif 0 <= box_idx < total:
            box = self.current_doc.boxes[box_idx]
            if hasattr(self, "entry_speaker"):
                self.entry_speaker.config(state="normal")
            if hasattr(self, "btn_speaker_dropdown"):
                self.btn_speaker_dropdown.config(state="normal")
            self.speaker_var.set(box.speaker)
            self._speaker_ac_user_typed = False
            self.lbl_box_counter.config(text=f"Box: {box_idx + 1} / {total}")
            if hasattr(self, "lbl_voice_cue"):
                self.lbl_voice_cue.config(text=f"Voice Cue: {box.voice_cue}" if box.voice_cue else "")
            if hasattr(self, "lbl_segs_badge"):
                self.lbl_segs_badge.config(text=f"{len(box.segs)} segs" if len(box.segs) > 1 else "")
            if hasattr(self, "btn_prev"):
                can_prev = (box_idx > 0) or (self.current_doc and self.current_doc.has_metadata())
                self.btn_prev.config(state="normal" if can_prev else "disabled")
            if hasattr(self, "btn_next"):
                self.btn_next.config(state="normal" if box_idx < total - 1 else "disabled")

    def _copy_single_card_dialogue(self, box_idx: int) -> None:
        """Copy dialogue from a single Box Card to clipboard."""
        if self.current_doc and 0 <= box_idx < len(self.current_doc.boxes):
            text = self.current_doc.boxes[box_idx].clean_text
            self.clipboard_clear()
            self.clipboard_append(text)
            self.show_toast(f"📋 Copied dialogue from Box #{box_idx + 1}")

    def _card_shortcut_wrap(self, w: tk.Text, open_t: str, close_t: str) -> None:
        """Wrap selected text in card editor with NGUI tags."""
        try:
            sel_first = w.index("sel.first")
            sel_last = w.index("sel.last")
            txt = w.get(sel_first, sel_last)
            w.delete(sel_first, sel_last)
            w.insert(sel_first, f"{open_t}{txt}{close_t}")
        except tk.TclError:
            w.insert(tk.INSERT, f"{open_t}{close_t}")
        self._commit_widget_edit(w)

    def _highlight_ngui_tags_for_widget(self, w: tk.Text) -> None:
        """Syntax-color NGUI tags and pixel-calibrated overflow within a specific Text widget."""
        if not w.winfo_exists():
            return
        if self.var_preview_compiled.get():
            self._apply_overflow_highlights(w)
            return
        w.tag_remove("ngui_tag", "1.0", tk.END)
        tx = w.get("1.0", "end-1c")
        for m in NGUI_TAG_RE.finditer(tx):
            w.tag_add("ngui_tag", f"1.0 + {m.start()}c", f"1.0 + {m.end()}c")
        self._apply_overflow_highlights(w)
        w.tag_raise("ngui_tag")

    def on_copy_script(self) -> None:
        """Copy dialogue across all boxes using CSIF format (Part C.3)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return

        self._commit_widget_edit()
        csif_text = serialize(self.current_doc, scope="all", include_metadata="auto")
        self.safe_clipboard_set(csif_text)
        box_count = len(self.current_doc.boxes)
        self.show_toast(f"📋 Copied {box_count} boxes (CSIF format)")
        self.lbl_status.config(text=f"Copied script ({box_count} boxes in CSIF format) to clipboard")

    on_copy_script_triple_enter = on_copy_script

    def _on_cont_mousewheel(self, event) -> str:
        """Scroll continuous stream canvas smoothly and prevent child widgets from eating the scroll event."""
        if hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
            delta = getattr(event, "delta", 0)
            if delta:
                self.cont_canvas.yview_scroll(int(-1 * (delta / 120)), "units")
        return "break"

    def _resize_cont_canvas(self, width: int) -> None:
        """Debounced canvas window resize to eliminate sash-drag stutter."""
        self._cont_resize_job = None
        if hasattr(self, "cont_canvas") and hasattr(self, "cont_canvas_window") and self.cont_canvas.winfo_exists():
            try:
                self.cont_canvas.itemconfig(self.cont_canvas_window, width=width)
            except Exception:
                pass

    def _on_toggle_select_box_mode(self) -> None:
        """Toggle multi-box selection mode in both Dialogue and All Script views."""
        enabled = bool(self.var_select_box_mode.get())
        if not enabled:
            self._selected_boxes.clear()
        if self.var_continuous_view.get():
            if self.current_doc and hasattr(self, "_refresh_as_visible_selection_slots"):
                self._refresh_as_visible_selection_slots()
            else:
                self._render_continuous_view()
            if hasattr(self, "cb_dialogue_select") and self.cb_dialogue_select.winfo_exists():
                self.cb_dialogue_select.pack_forget()
        else:
            self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        self.show_toast(f"Select Box mode {'enabled' if enabled else 'disabled'}")

    def _update_select_all_boxes_ui(self) -> None:
        """Idempotently show/hide All/None Box selection buttons across Dialogue & All Script views (Q-10)."""
        if not (hasattr(self, "btn_select_all_boxes") and hasattr(self, "btn_deselect_all_boxes")):
            return
        if not (self.btn_select_all_boxes.winfo_exists() and self.btn_deselect_all_boxes.winfo_exists()):
            return
        show = bool(getattr(self, "var_select_box_mode", None) and self.var_select_box_mode.get()) and bool(self.current_doc)
        if show:
            anchor = (
                self.cb_dialogue_select
                if hasattr(self, "cb_dialogue_select") and self._is_widget_packed(self.cb_dialogue_select)
                else (self.lbl_gd_title if hasattr(self, "lbl_gd_title") and self.lbl_gd_title.winfo_exists() else None)
            )
            if not self._is_widget_packed(self.btn_select_all_boxes):
                kw: Dict[str, Any] = {"side": "left", "padx": (4, 0)}
                if anchor is not None:
                    kw["after"] = anchor
                self.btn_select_all_boxes.pack(**kw)
            if not self._is_widget_packed(self.btn_deselect_all_boxes):
                self.btn_deselect_all_boxes.pack(side="left", padx=(2, 0), after=self.btn_select_all_boxes)
        else:
            if self._is_widget_packed(self.btn_select_all_boxes):
                self.btn_select_all_boxes.pack_forget()
            if self._is_widget_packed(self.btn_deselect_all_boxes):
                self.btn_deselect_all_boxes.pack_forget()

    def _on_select_all_boxes(self) -> None:
        """Select all dialogue boxes (0..N-1), strictly excluding Box 0 (-1) and preserving locks (Q-10)."""
        if not self.current_doc or not self.current_doc.boxes:
            return
        self._selected_boxes = set(range(len(self.current_doc.boxes)))
        if self.var_continuous_view.get():
            if hasattr(self, "_refresh_as_visible_selection_slots"):
                self._refresh_as_visible_selection_slots()
        else:
            self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        self.show_toast(f"Selected all {len(self.current_doc.boxes)} dialogue boxes")

    def _on_deselect_all_boxes(self) -> None:
        """Clear all box selections while keeping Translation Lock states untouched (Q-10)."""
        self._selected_boxes.clear()
        if self.var_continuous_view.get():
            if hasattr(self, "_refresh_as_visible_selection_slots"):
                self._refresh_as_visible_selection_slots()
        else:
            self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        self.show_toast("Deselected all boxes")

    def _update_dialogue_select_box_ui(self) -> None:
        """Update inline Select Box checkbox in Dialogue view header."""
        if not hasattr(self, "cb_dialogue_select") or not self.cb_dialogue_select.winfo_exists():
            return
        if not self.var_select_box_mode.get() or self.var_continuous_view.get() or not self.current_doc:
            self.cb_dialogue_select.pack_forget()
            return
        is_box0 = getattr(self, "is_box0_active", False)
        b_idx = -1 if is_box0 else self.current_box_idx
        b_num = 0 if is_box0 else (self.current_box_idx + 1)
        self.var_dialogue_box_sel.set(b_idx in self._selected_boxes)
        sel_count = len(self._selected_boxes)
        self.cb_dialogue_select.config(text=f"Select Box #{b_num} ({sel_count} selected)")
        if not self.cb_dialogue_select.winfo_ismapped():
            if hasattr(self, "lbl_gd_title") and self.lbl_gd_title.winfo_exists():
                self.cb_dialogue_select.pack(side="left", padx=(10, 0), after=self.lbl_gd_title)
            else:
                self.cb_dialogue_select.pack(side="left", padx=(10, 0))

    def _on_dialogue_box_sel_toggle(self) -> None:
        """Toggle selection of current box in Dialogue view."""
        is_box0 = getattr(self, "is_box0_active", False)
        b_idx = -1 if is_box0 else self.current_box_idx
        if self.var_dialogue_box_sel.get():
            self._selected_boxes.add(b_idx)
        else:
            self._selected_boxes.discard(b_idx)
        self._update_dialogue_select_box_ui()

    def _reset_speaker_pin(self, notify: bool = False) -> None:
        """Clear pinned speaker state and restore button visual styling."""
        was_pinned = bool(getattr(self, "_is_speaker_pinned", False))
        self._is_speaker_pinned = False
        self._pinned_speaker_name = None
        if hasattr(self, "btn_pin_speaker") and self.btn_pin_speaker.winfo_exists():
            t = self.theme
            btn_bg = t.get("bg_panel", "#faf8fe")
            self.btn_pin_speaker.config(bg=btn_bg, relief="flat")
        if notify and was_pinned:
            self.show_toast("Speaker Unpinned")

    def _on_toggle_pin_speaker(self) -> None:
        """Toggle persistent speaker pinning (captures canonical speaker identity; U-02)."""
        if self._is_speaker_pinned:
            self._reset_speaker_pin(notify=True)
            return
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        if getattr(self, "is_box0_active", False):
            captured = ""
        elif 0 <= self.current_box_idx < len(self.current_doc.boxes):
            captured = self.current_doc.boxes[self.current_box_idx].speaker
        else:
            captured = ""
        self._is_speaker_pinned = True
        self._pinned_speaker_name = captured
        t = self.theme
        if hasattr(self, "btn_pin_speaker") and self.btn_pin_speaker.winfo_exists():
            self.btn_pin_speaker.config(bg=t["highlight_bg"], relief="sunken")
        disp = captured if captured else "(Narration)"
        self.show_toast(f"📌 Speaker Pinned: '{disp}' locked for Next/Prev & New Box")

    def on_select_whole_story(self) -> None:
        """Select whole story / all text across document."""
        if self.var_continuous_view.get():
            if self.current_doc:
                if not self.var_select_box_mode.get():
                    self.var_select_box_mode.set(True)
                self._selected_boxes = set(range(len(self.current_doc.boxes)))
                self._update_select_all_boxes_ui()
                if hasattr(self, "_refresh_as_visible_selection_slots"):
                    self._refresh_as_visible_selection_slots()
                self.show_toast(f"Selected all {len(self.current_doc.boxes)} boxes")
            elif hasattr(self, "txt_continuous") and self.txt_continuous.winfo_exists():
                self.txt_continuous.focus_set()
                self.txt_continuous.tag_add("sel", "1.0", "end-1c")
                self.show_toast("Selected active story")
        else:
            if hasattr(self, "txt_dialogue"):
                self.txt_dialogue.focus_set()
                self.txt_dialogue.tag_add("sel", "1.0", "end-1c")
                self.show_toast("Selected all text in current box")

    def on_text_cut(self) -> None:
        """Cut text in active editor to clipboard and commit immediately."""
        target = self.txt_dialogue
        if self.var_continuous_view.get() and hasattr(self, "_card_widgets") and self.current_box_idx in self._card_widgets:
            target = self._get_card_text_widget(self.current_box_idx)
        self._current_edit_source = "cut"
        try:
            target.event_generate("<<Cut>>")
            self._commit_widget_edit(target)
        except Exception:
            pass
        finally:
            self._current_edit_source = "keyboard"

    def on_text_copy(self) -> None:
        """Copy text in active editor to clipboard."""
        target = self.txt_dialogue
        if self.var_continuous_view.get() and hasattr(self, "_card_widgets") and self.current_box_idx in self._card_widgets:
            target = self._get_card_text_widget(self.current_box_idx)
        try:
            target.event_generate("<<Copy>>")
        except Exception:
            pass

    def on_text_paste(self) -> None:
        """Paste text in active editor with delimiter-awareness."""
        target = self.txt_dialogue
        idx = self.current_box_idx
        if self.var_continuous_view.get() and hasattr(self, "_card_widgets") and self.current_box_idx in self._card_widgets:
            target = self._get_card_text_widget(self.current_box_idx)
        res = self._on_card_paste_caret(idx, target)
        if res != "break":
            try:
                target.event_generate("<<Paste>>")
            except Exception:
                pass

    def _push_undo(self, label: str = "Edit") -> None:
        """Fallback hook for callers expecting _push_undo; structural handlers record typed deltas."""
        pass

    # -------------------------------------------------------------------------
    # S2: Per-Document Dirty Contract Helpers
    # -------------------------------------------------------------------------

    def _mark_document_dirty(self, file_path: Optional[Union[str, Path]]) -> None:
        """Flag-only dirty marker — ZERO Tk calls, ZERO dock/title rebuilds (Rule 13 / S2).

        Mutates only open_documents[path]["dirty"] and self.is_dirty.
        Safe to call from worker threads (BatchTranslateDialog.worker) provided ZERO Tk ops follow.
        """
        if not file_path:
            return
        p = Path(file_path).resolve()
        if p in self.open_documents:
            self.open_documents[p]["dirty"] = True
        if self.current_file_path and Path(self.current_file_path).resolve() == p:
            self.is_dirty = True

    def _build_window_title(self) -> str:
        """Build dynamic window title with filename, dirty *, and sanitized <=65-char Box 0 metadata (Q-12)."""
        base = "Misora: Story Editor"
        if not self.current_file_path:
            return base
        dirty_marker = "*" if self.is_dirty else ""
        file_name = self.current_file_path.name
        title = f"{base} - {file_name}{dirty_marker}"
        doc = getattr(self, "current_doc", None)
        if doc and callable(getattr(doc, "get_metadata", None)):
            try:
                meta = doc.get_metadata() or {}
            except Exception:
                meta = {}
            ep_title = " ".join(str(meta.get("title", "") or "").split())
            ep_sub = " ".join(str(meta.get("subtitle", "") or "").split())
            if ep_title or ep_sub:
                if ep_title and ep_sub:
                    meta_str = f"{ep_title} ({ep_sub})"
                elif ep_title:
                    meta_str = ep_title
                else:
                    meta_str = ep_sub
                if len(meta_str) > 65:
                    meta_str = meta_str[:64] + "…"
                title += f" — {meta_str}"
        return title

    def _dirty_state_changed(self) -> None:
        """Pure UI synchronization: title *, Opened Files dock, undo/redo menu states (S2).

        Mirrors self.is_dirty from open_documents[path]["dirty"] when the active document is cached.
        When the active path is NOT in open_documents (e.g., test_34 synthetic tmp path), PRESERVES
        the current self.is_dirty value unchanged.
        Calls _refresh_opened_files_list() exactly once.
        NEVER derives dirty state from undo_journal.is_clean() — that was the cross-file clobber bug.
        """
        if self.current_file_path:
            p = Path(self.current_file_path).resolve()
            if p in self.open_documents:
                # Mirror from authoritative per-document entry
                self.is_dirty = bool(self.open_documents[p].get("dirty", False))
            # If NOT in open_documents: preserve self.is_dirty unchanged (do not reset to False)

        try:
            self.title(self._build_window_title())
        except Exception:
            pass

        self._refresh_opened_files_list()
        self._sync_edit_menu_states()

    def _record_saved_checkpoint(self, file_path: Optional[Union[str, Path]],
                                  doc: Optional[Any], plain_text: str = "") -> None:
        """Record saved-state fingerprint for a document (S2 / Rule 13).

        Story docs: SHA-256 of doc.to_v2_text(). Plain-text: SHA-256 of plain_text.
        Called at: open_file() fresh load, open_file() reload_from_disk=True, on_save() primary success.
        Never mutates dirty flags; purely stores a comparison baseline.
        """
        if not file_path:
            return
        key = str(Path(file_path).resolve())
        try:
            if doc is not None:
                content = doc.to_v2_text()
            else:
                content = plain_text
            self._saved_state_checkpoints[key] = hashlib.sha256(
                content.encode("utf-8", errors="replace")
            ).hexdigest()
        except Exception:
            pass

    def _evaluate_checkpoints_for_op(self, op: Any) -> None:
        """After undo/redo delta loop: compare live fingerprints to saved checkpoints (S2).

        For each path touched by the op:
        - If a checkpoint exists and the live fingerprint matches → mark clean.
        - If no checkpoint exists → leave dirty as set by _mark_document_dirty (never clear speculatively).
        """
        touched: set = set()
        for delta in op.deltas:
            fp = getattr(delta, "file_path", None)
            if fp:
                try:
                    touched.add(Path(fp).resolve())
                except Exception:
                    pass
            elif hasattr(delta, "per_file"):
                for item in delta.per_file:
                    try:
                        fpath_str = item[0]
                        touched.add(Path(fpath_str).resolve())
                    except Exception:
                        pass
        if self.current_file_path:
            try:
                touched.add(Path(self.current_file_path).resolve())
            except Exception:
                pass

        for p in touched:
            key = str(p)
            entry = self.open_documents.get(p)
            if entry is not None:
                if key not in self._saved_state_checkpoints:
                    # No baseline — cannot determine clean; leave dirty flag as-is
                    continue
                saved_fp = self._saved_state_checkpoints[key]
                try:
                    doc = entry.get("doc")
                    if doc is not None:
                        live_content = doc.to_v2_text()
                    else:
                        live_content = entry.get("plain_text", "")
                    live_fp = hashlib.sha256(live_content.encode("utf-8", errors="replace")).hexdigest()
                except Exception:
                    continue

                is_clean = (live_fp == saved_fp)
                entry["dirty"] = not is_clean
                if self.current_file_path:
                    try:
                        if Path(self.current_file_path).resolve() == p:
                            self.is_dirty = not is_clean
                    except Exception:
                        pass
            elif self.current_file_path:
                try:
                    if Path(self.current_file_path).resolve() == p and hasattr(self, "undo_journal"):
                        is_clean = self.undo_journal.is_clean(p)
                        self.is_dirty = not is_clean
                except Exception:
                    pass

    def _sync_clean_view_to_current_box(self) -> None:
        """
        Synchronize Page View dialogue and header controls to current_box_idx
        without tearing down the entire Continuous View canvas.
        """
        if not self.current_doc or not self.current_doc.boxes:
            return
        total = len(self.current_doc.boxes)
        self.current_box_idx = max(0, min(self.current_box_idx, total - 1))
        box = self.current_doc.boxes[self.current_box_idx]

        if hasattr(self, "speaker_var"):
            self.speaker_var.set(box.speaker)
        self._speaker_ac_user_typed = False
        if hasattr(self, "lbl_box_counter"):
            self.lbl_box_counter.config(text=f"Box: {self.current_box_idx + 1} / {total}")
        if hasattr(self, "lbl_voice_cue"):
            self.lbl_voice_cue.config(text=f"Voice Cue: {box.voice_cue}" if box.voice_cue else "")
        if hasattr(self, "lbl_segs_badge"):
            self.lbl_segs_badge.config(text=f"{len(box.segs)} segs" if len(box.segs) > 1 else "")
        self._update_dialogue_select_box_ui()

        if hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists() and not self.var_continuous_view.get():
            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            if self.var_preview_compiled.get():
                self._insert_compiled_ngui_text(self.txt_dialogue, "1.0", box.clean_text)
                self.txt_dialogue.config(state="disabled")
            else:
                self.txt_dialogue.insert("1.0", box.clean_text)
                self._highlight_ngui_tags()
                self._highlight_dialogue_matches()
            self._auto_resize_dialogue_box()
        self._update_char_overflow_indicator()

        if hasattr(self, "btn_prev"):
            can_prev = (self.current_box_idx > 0) or (self.current_doc and self.current_doc.has_metadata())
            self.btn_prev.config(state="normal" if can_prev else "disabled")
        if hasattr(self, "btn_next"):
            self.btn_next.config(state="normal" if self.current_box_idx < total - 1 else "disabled")

        self._update_raw_view()

    def on_box_new(self) -> None:
        """Create and insert a new dialogue box after current box."""
        if not self.current_doc:
            self.show_toast("No story document loaded")
            return
        self._flush_quick_edit_session()

        if getattr(self, "_is_speaker_pinned", False) and self._pinned_speaker_name is not None:
            cur_sp = self._pinned_speaker_name
        else:
            cur_sp = ""
        ins_idx = self.current_box_idx + 1 if self.current_doc.boxes else 0
        new_snap = BoxSnapshot(
            speaker=cur_sp,
            voice_cue="",
            kind="print" if cur_sp else "tag",
            seg_texts=[""],
        )
        self.current_doc.insert_box(ins_idx, new_snap)
        self.undo_journal.record(
            BoxStructuralDelta(
                op_type="insert",
                box_index=ins_idx,
                snapshots=[new_snap],
                file_path=str(self.current_file_path or ""),
            ),
            label="New Box"
        )
        self.current_box_idx = ins_idx
        self._mark_document_dirty(self.current_file_path)
        self._modified_boxes.add(ins_idx)
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            self._render_continuous_view()
        self._sync_clean_view_to_current_box()
        self._dirty_state_changed()
        self.show_toast(f"➕ Created new Box #{ins_idx + 1}")

    def on_box_copy(self) -> None:
        """Copy selected box(es) or current box to box clipboard using CSIF format (Part C.1)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._commit_widget_edit()
        targets = sorted(self._selected_boxes) if self._selected_boxes else [self.current_box_idx]
        targets = [idx for idx in targets if 0 <= idx < len(self.current_doc.boxes)]
        if not targets:
            return

        include_meta = "auto"
        if getattr(self, "is_box0_active", False) or (-1 in getattr(self, "_selected_boxes", set())):
            include_meta = True

        csif_str = serialize(
            self.current_doc,
            scope="selection",
            box_indices=targets,
            include_metadata=include_meta
        )

        self._box_clipboard = [BoxSnapshot.from_box(self.current_doc.boxes[idx]) for idx in targets]
        self._box_clipboard_text = csif_str
        self.safe_clipboard_set(csif_str)
        self.show_toast(f"📋📦 Copied {len(targets)} box(es) (CSIF)")
        self.lbl_status.config(text=f"Copied {len(targets)} box(es) in CSIF format to clipboard")

    def on_box_cut(self) -> None:
        """Cut selected box(es) or current box in one undo batch."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._flush_quick_edit_session()
        raw_targets = sorted(self._selected_boxes) if self._selected_boxes else [self.current_box_idx]
        raw_targets = [idx for idx in raw_targets if 0 <= idx < len(self.current_doc.boxes)]
        if not raw_targets:
            return

        unlocked_targets = [idx for idx in raw_targets if not self.is_box_locked(idx)]
        locked_count = len(raw_targets) - len(unlocked_targets)
        if locked_count > 0:
            self.show_toast(f"🔒 Skipped {locked_count} locked box(es).")
        if not unlocked_targets:
            return

        targets = unlocked_targets
        self._selected_boxes = set(targets)
        self.on_box_copy()
        deleted_snapshots = self.current_doc.delete_boxes(targets)
        self.undo_journal.record(
            BoxStructuralDelta(
                op_type="delete",
                box_index=targets[0],
                snapshots=deleted_snapshots,
                indices=list(targets),
                file_path=str(self.current_file_path or ""),
            ),
            label="Cut Box(es)"
        )
        self._selected_boxes.clear()
        self._resync_box_indices_from_uids()
        if self.current_box_idx >= len(self.current_doc.boxes):
            self.current_box_idx = max(0, len(self.current_doc.boxes) - 1)
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()
        self.show_toast(f"✂📦 Cut {len(targets)} box(es)")

    @staticmethod
    def _clone_box_snapshot(snap: BoxSnapshot) -> BoxSnapshot:
        """Return an independent deep copy of a BoxSnapshot preserving all 6 fields."""
        return BoxSnapshot(
            speaker=snap.speaker,
            voice_cue=snap.voice_cue,
            kind=snap.kind,
            seg_texts=list(snap.seg_texts),
            raw_breaks=list(snap.raw_breaks) if snap.raw_breaks is not None else None,
            extra_args=[list(ea) for ea in snap.extra_args] if snap.extra_args is not None else None,
        )

    def _show_box_paste_mode_dialog(
        self,
        block_count: int,
        sp_desc: str,
        selected_targets: List[int],
        total_boxes: int,
        is_box0: bool = False,
    ) -> Optional[str]:
        """Modal 3-way Paste Box chooser: Insert after Box #N (or before #1 on Box 0), Replace selected, or Cancel."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Paste Box(es)")
        dlg.transient(self)
        dlg.resizable(False, False)
        dlg.configure(bg=t["bg_panel"])

        choice: List[Optional[str]] = [None]

        def _choose(val: Optional[str]) -> None:
            choice[0] = val
            safe_grab_release(dlg)
            if dlg.winfo_exists():
                dlg.destroy()

        frame = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=14)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text=f"Paste {block_count} Box(es) from Clipboard",
            font=("Segoe UI", 11, "bold"),
            fg=t["misora_pink"],
            bg=t["bg_panel"],
        ).pack(anchor="w", pady=(0, 6))

        if is_box0 or total_boxes == 0:
            ins_desc = "before Box #1" if total_boxes > 0 else "at beginning"
        else:
            ins_desc = f"after Box #{self.current_box_idx + 1}"

        sel_count = len(selected_targets)
        has_box0_sel = any(i < 0 for i in selected_targets)
        locked_targets = [i for i in selected_targets if 0 <= i < total_boxes and self.is_box_locked(i)]
        can_replace = (
            total_boxes > 0
            and sel_count > 0
            and not has_box0_sel
            and sel_count == block_count
            and not locked_targets
        )

        notes = [f"Speakers: {sp_desc}"]
        if sel_count == 0:
            notes.append("Select target box(es) first to Replace")
        elif has_box0_sel:
            notes.append("Box 0 (metadata) cannot be replaced.")
        elif sel_count != block_count:
            notes.append(f"Selected {sel_count} boxes, but clipboard contains {block_count} boxes.")
        elif locked_targets:
            locked_str = ", ".join(f"#{i + 1}" for i in locked_targets)
            notes.append(f"Locked target(s) {locked_str} block Replace.")
        else:
            sel_str = ", ".join(f"#{i + 1}" for i in selected_targets[:5])
            if sel_count > 5:
                sel_str += f", ... (+{sel_count - 5})"
            notes.append(f"Replace targets: {sel_str}")

        tk.Label(
            frame,
            text="\n".join(notes),
            font=("Segoe UI", 9),
            fg=t["fg_text"],
            bg=t["bg_panel"],
            justify="left",
        ).pack(anchor="w", pady=(0, 12))

        ico_ins = self.get_icon("BoxInsert", (20, 20), dpi_aware=True)
        ico_rep = self.get_icon("BoxReplace", (20, 20), dpi_aware=True)
        setattr(dlg, "_paste_mode_icons", (ico_ins, ico_rep))

        btn_ins_kw: Dict[str, Any] = {}
        if ico_ins is not None:
            btn_ins_kw["image"] = ico_ins
            btn_ins_kw["compound"] = "left"

        btn_ins = tk.Button(
            frame,
            text=f"Insert {ins_desc}",
            font=("Segoe UI", 9, "bold"),
            bg=t["highlight_bg"],
            fg=best_contrast_fg(t["highlight_bg"]),
            relief="raised",
            bd=1,
            padx=10,
            pady=5,
            cursor="hand2",
            command=lambda: _choose("insert"),
            **btn_ins_kw,
        )
        btn_ins.pack(fill="x", pady=2)

        rep_label = (
            f"Replace {sel_count} Selected Box(es)"
            if sel_count > 0
            else "Replace (Select target box(es) first to Replace)"
        )
        btn_rep_kw: Dict[str, Any] = {}
        if ico_rep is not None:
            btn_rep_kw["image"] = ico_rep
            btn_rep_kw["compound"] = "left"

        btn_rep = tk.Button(
            frame,
            text=rep_label,
            font=("Segoe UI", 9),
            bg=t["bg_editor"],
            fg=t["fg_text"] if can_replace else t["fg_muted"],
            relief="raised",
            bd=1,
            padx=10,
            pady=5,
            cursor="hand2" if can_replace else "arrow",
            state="normal" if can_replace else "disabled",
            command=lambda: _choose("replace"),
            **btn_rep_kw,
        )
        btn_rep.pack(fill="x", pady=2)

        btn_cancel = tk.Button(
            frame,
            text="Cancel",
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
            relief="groove",
            bd=1,
            padx=10,
            pady=5,
            cursor="hand2",
            command=lambda: _choose(None),
        )
        btn_cancel.pack(fill="x", pady=(6, 0))

        dlg.bind("<Escape>", lambda e: _choose(None))
        dlg.protocol("WM_DELETE_WINDOW", lambda: _choose(None))
        dlg.update_idletasks()
        try:
            px = self.winfo_rootx() + max(0, (self.winfo_width() - dlg.winfo_width()) // 2)
            py = self.winfo_rooty() + max(0, (self.winfo_height() - dlg.winfo_height()) // 2)
            dlg.geometry(f"+{px}+{py}")
        except Exception:
            pass
        try:
            dlg.grab_set()
            dlg.focus_set()
            self.wait_window(dlg)
        except Exception:
            pass
        return choice[0]

