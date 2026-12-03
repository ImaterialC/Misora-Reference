# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `20` — lines `9298:1` to `9793:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6804` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_apply_raw_commands`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_apply_raw_commands** (function, L9298–L9401)
  - Signature: `def on_apply_raw_commands(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._parse_and_validate_raw_v2`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `_get_box_uid`, `get_document_stable_locks`
- **MisoraApp._flush_continuous_card_edits** (function, L9406–L9472)
  - Signature: `def _flush_continuous_card_edits(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_continuous_key_release`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._sync_continuous_box_from_widget`
- **MisoraApp._on_card_text_edited** (function, L9474–L9549)
  - Signature: `def _on_card_text_edited(self, box_idx: int, txt_w: tk.Text, gutter: Optional[tk.Text] = None) -> bool:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_ngui_tags_for_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
- **MisoraApp._on_card_focus_in** (function, L9551–L9562)
  - Signature: `def _on_card_focus_in(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._highlight_active_card_header`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_raw_view`
- **MisoraApp._clear_card_registry** (function, L9564–L9608)
  - Signature: `def _clear_card_registry(self) -> None:`
  - Calls: `box0.txt_summary.config`, `box0.txt_summary.delete`, `box0.txt_summary.winfo_exists`, `card.destroy`, `card.txt_body.config`, `card.txt_body.delete`, `card.txt_body.winfo_exists`, `card.winfo_exists`, `card_info.get`, `getattr`, `hasattr`, `list` (+8 more)
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.destroy`
- **MisoraApp._highlight_active_card_header** (function, L9610–L9630)
  - Signature: `def _highlight_active_card_header(self, active_idx: int) -> None:`
  - Calls: `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._on_card_focus_in`
- **MisoraApp._sync_header_controls_for_card** (function, L9632–L9667)
  - Signature: `def _sync_header_controls_for_card(self, box_idx: int) -> None:`
  - Calls: `hasattr`, `len`, `self.btn_next.config`, `self.btn_prev.config`, `self.btn_speaker_dropdown.config`, `self.current_doc.has_metadata`, `self.entry_speaker.config`, `self.lbl_box_counter.config`, `self.lbl_segs_badge.config`, `self.lbl_voice_cue.config`, `self.speaker_var.set`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_card_focus_in`
- **MisoraApp._copy_single_card_dialogue** (function, L9669–L9675)
  - Signature: `def _copy_single_card_dialogue(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.show_toast`
- **MisoraApp._card_shortcut_wrap** (function, L9677–L9687)
  - Signature: `def _card_shortcut_wrap(self, w: tk.Text, open_t: str, close_t: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`
- **MisoraApp._highlight_ngui_tags_for_widget** (function, L9689–L9701)
  - Signature: `def _highlight_ngui_tags_for_widget(self, w: tk.Text) -> None:`
  - Calls: `MisoraApp._apply_overflow_highlights`
  - Called by: `MisoraApp._on_card_text_edited`, `MisoraApp._render_continuous_view`
- **MisoraApp.on_copy_script** (function, L9703–L9717)
  - Signature: `def on_copy_script(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._on_cont_mousewheel** (function, L9721–L9727)
  - Signature: `def _on_cont_mousewheel(self, event) -> str:`
  - Calls: `getattr`, `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.yview_scroll`
- **MisoraApp._resize_cont_canvas** (function, L9729–L9736)
  - Signature: `def _resize_cont_canvas(self, width: int) -> None:`
  - Calls: `hasattr`, `self.cont_canvas.itemconfig`, `self.cont_canvas.winfo_exists`
- **MisoraApp._on_toggle_select_box_mode** (function, L9738–L9753)
  - Signature: `def _on_toggle_select_box_mode(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._render_continuous_view`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
- **MisoraApp._update_select_all_boxes_ui** (function, L9755–L9779)
  - Signature: `def _update_select_all_boxes_ui(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._update_views`, `MisoraApp.on_select_whole_story`
- **MisoraApp._on_select_all_boxes** (function, L9781–L9792)
  - Signature: `def _on_select_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`

## Nearby declarations
- Previous: `MisoraApp._remap_locks_and_jp_keys._box_shell` (L9219–L9221)
- Next: `MisoraApp._on_deselect_all_boxes` (L9794–L9803)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 9274–9297
```text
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

```

### After — source lines 9794–9817
```text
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
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
