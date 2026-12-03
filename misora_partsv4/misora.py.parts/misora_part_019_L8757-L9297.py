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
            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
                self.panel_box0_metadata.pack_forget()
            self._clear_hidden_box0_widgets()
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
            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
                self.panel_box0_metadata.pack_forget()
            self._clear_hidden_box0_widgets()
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
        self._clear_hidden_box0_widgets()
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
        old_jp_by_ordinal: Dict[int, Optional[str]],
        old_clean_by_ordinal: Dict[int, str],
        old_boxes: Optional[List[Any]] = None,
        old_locked_uids: Optional[Set[int]] = None,
    ) -> None:
        """Remap _original_jp_by_uid, _locked_box_uids, and _modified_box_uids via structural signature (MAP-026)."""
        new_jp_by_uid: Dict[int, str] = {}
        new_boxes = list(self.current_doc.boxes) if (self.current_doc and self.current_doc.boxes) else []
        prev_boxes = list(old_boxes) if old_boxes is not None else []
        verified_old_to_new: Dict[int, int] = {}

        if new_boxes:
            matched_old: Set[int] = set()
            handled_new: Set[int] = set()

            if prev_boxes:
                old_buckets: Dict[Tuple[Any, ...], List[int]] = {}
                for oi, ob in enumerate(prev_boxes):
                    sig = self._box_structural_signature(ob)
                    old_buckets.setdefault(sig, []).append(oi)

                new_buckets: Dict[Tuple[Any, ...], List[int]] = {}
                for ni, nb in enumerate(new_boxes):
                    sig = self._box_structural_signature(nb)
                    new_buckets.setdefault(sig, []).append(ni)

                # Pass 1: Exact structural signature across any position
                for sig, new_idxs in new_buckets.items():
                    old_idxs = old_buckets.get(sig, [])
                    if not old_idxs:
                        continue
                    if len(old_idxs) == 1 and len(new_idxs) == 1:
                        oi = old_idxs[0]
                        ni = new_idxs[0]
                        matched_old.add(oi)
                        handled_new.add(ni)
                        verified_old_to_new[oi] = ni
                        n_uid = _get_box_uid(new_boxes[ni])
                        jp_val = old_jp_by_ordinal.get(oi)
                        if n_uid is not None and jp_val is not None:
                            new_jp_by_uid[n_uid] = jp_val
                    else:
                        vo_old: Dict[str, List[int]] = {}
                        vo_new: Dict[str, List[int]] = {}
                        for oi in old_idxs:
                            vo_old.setdefault(str(getattr(prev_boxes[oi], "voice_cue", "") or ""), []).append(oi)
                        for ni in new_idxs:
                            vo_new.setdefault(str(getattr(new_boxes[ni], "voice_cue", "") or ""), []).append(ni)
                        rem_old: List[int] = []
                        rem_new: List[int] = []
                        for ni in new_idxs:
                            vc = str(getattr(new_boxes[ni], "voice_cue", "") or "")
                            o_cand = vo_old.get(vc, [])
                            n_cand = vo_new.get(vc, [])
                            if len(o_cand) == 1 and len(n_cand) == 1:
                                oi = o_cand[0]
                                matched_old.add(oi)
                                handled_new.add(ni)
                                verified_old_to_new[oi] = ni
                                n_uid = _get_box_uid(new_boxes[ni])
                                jp_val = old_jp_by_ordinal.get(oi)
                                if n_uid is not None and jp_val is not None:
                                    new_jp_by_uid[n_uid] = jp_val
                            else:
                                rem_new.append(ni)
                        for oi in old_idxs:
                            if oi not in matched_old:
                                rem_old.append(oi)
                        if rem_new and rem_old:
                            cand_jps = {old_jp_by_ordinal.get(oi) for oi in rem_old}
                            if len(cand_jps) == 1:
                                only_jp = next(iter(cand_jps))
                                for ni in rem_new:
                                    n_uid = _get_box_uid(new_boxes[ni])
                                    if n_uid is not None and only_jp is not None:
                                        new_jp_by_uid[n_uid] = only_jp
                            else:
                                if getattr(self, "logger", None):
                                    self.logger.warning(
                                        "Raw Commands",
                                        f"Left {len(rem_new)} ambiguous duplicate box(es) unregistered after Raw v2 remap.",
                                    )
                            matched_old.update(rem_old)
                            handled_new.update(rem_new)

                # Pass 2: In-place text-only edit with voice_cue swap-detection guard
                if len(new_boxes) == len(prev_boxes):
                    def _box_shell(b: Any) -> Tuple[str, str, int, Tuple[int, ...]]:
                        s = self._box_structural_signature(b)
                        return (s[0], s[1], s[2], s[4])

                    prev_voice_cues = {
                        str(getattr(b, "voice_cue", "") or "")
                        for b in prev_boxes
                        if getattr(b, "voice_cue", "")
                    }
                    for ni, nb in enumerate(new_boxes):
                        if ni in handled_new or ni in matched_old:
                            continue
                        ob = prev_boxes[ni]
                        if _box_shell(nb) == _box_shell(ob):
                            old_vc = str(getattr(ob, "voice_cue", "") or "")
                            new_vc = str(getattr(nb, "voice_cue", "") or "")
                            if old_vc and new_vc and old_vc != new_vc and new_vc in prev_voice_cues:
                                if getattr(self, "logger", None):
                                    self.logger.warning(
                                        "Raw Commands",
                                        f"Skipped Pass 2 remap for box #{ni + 1} due to swapped voice_cue '{new_vc}'.",
                                    )
                                continue
                            verified_old_to_new[ni] = ni
                            n_uid = _get_box_uid(nb)
                            jp_val = old_jp_by_ordinal.get(ni)
                            if n_uid is not None and jp_val is not None:
                                new_jp_by_uid[n_uid] = jp_val
            else:
                for i, box in enumerate(new_boxes):
                    n_uid = _get_box_uid(box)
                    if n_uid is None:
                        continue
                    if i in old_jp_by_ordinal and box.clean_text == old_clean_by_ordinal.get(i):
                        jp_val = old_jp_by_ordinal[i]
                        if jp_val is not None:
                            new_jp_by_uid[n_uid] = jp_val

        if prev_boxes and old_locked_uids is not None:
            new_locked_uids: Set[int] = set()
            for oi, ni in verified_old_to_new.items():
                o_uid = _get_box_uid(prev_boxes[oi])
                n_uid = _get_box_uid(new_boxes[ni])
                if o_uid is not None and n_uid is not None and o_uid in old_locked_uids:
                    new_locked_uids.add(n_uid)
            self._locked_box_uids = new_locked_uids
        else:
            matched_uids, _unresolved = restore_stable_locks(self.current_doc, stable_locks, new_jp_by_uid)
            self._locked_box_uids = set(matched_uids)
        self._original_jp_by_uid = new_jp_by_uid

        old_mod_uids = set(getattr(self, "_modified_box_uids", set()) or ())
        new_box_uids = {_get_box_uid(nb) for nb in new_boxes if _get_box_uid(nb) is not None}
        new_mod_uids = {u for u in old_mod_uids if u in new_box_uids}
        if prev_boxes:
            for oi, ni in verified_old_to_new.items():
                o_uid = _get_box_uid(prev_boxes[oi])
                n_uid = _get_box_uid(new_boxes[ni])
                if o_uid is not None and n_uid is not None and o_uid in old_mod_uids:
                    new_mod_uids.add(n_uid)
        self._modified_box_uids = new_mod_uids

        if hasattr(self, "sync_manager") and self.sync_manager is not None:
            for b_uid, jp_txt in new_jp_by_uid.items():
                if jp_txt:
                    self.sync_manager.register_jp_key(b_uid, jp_txt)

        if self.current_file_path:
            open_k = (
                self._find_open_doc_key(self.current_file_path)
                if hasattr(self, "_find_open_doc_key")
                else Path(self.current_file_path).resolve()
            )
            if open_k and open_k in self.open_documents:
                self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
                self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
        self._resync_box_indices_from_uids()

