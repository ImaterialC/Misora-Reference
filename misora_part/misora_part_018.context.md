# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `18` — lines `9542:1` to `10102:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7705` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._clear_card_registry`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._clear_card_registry** (function, L9542–L9586)
  - Signature: `def _clear_card_registry(self) -> None:`
  - Calls: `MisoraApp.destroy`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.destroy`
- **MisoraApp._highlight_active_card_header** (function, L9588–L9608)
  - Signature: `def _highlight_active_card_header(self, active_idx: int) -> None:`
  - Calls: `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._on_card_focus_in`
- **MisoraApp._sync_header_controls_for_card** (function, L9610–L9645)
  - Signature: `def _sync_header_controls_for_card(self, box_idx: int) -> None:`
  - Calls: `hasattr`, `len`, `self.btn_next.config`, `self.btn_prev.config`, `self.btn_speaker_dropdown.config`, `self.current_doc.has_metadata`, `self.entry_speaker.config`, `self.lbl_box_counter.config`, `self.lbl_segs_badge.config`, `self.lbl_voice_cue.config`, `self.speaker_var.set`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_card_focus_in`
- **MisoraApp._copy_single_card_dialogue** (function, L9647–L9653)
  - Signature: `def _copy_single_card_dialogue(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.show_toast`
- **MisoraApp._card_shortcut_wrap** (function, L9655–L9665)
  - Signature: `def _card_shortcut_wrap(self, w: tk.Text, open_t: str, close_t: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`
- **MisoraApp._highlight_ngui_tags_for_widget** (function, L9667–L9679)
  - Signature: `def _highlight_ngui_tags_for_widget(self, w: tk.Text) -> None:`
  - Calls: `MisoraApp._apply_overflow_highlights`
  - Called by: `MisoraApp._on_card_text_edited`, `MisoraApp._render_continuous_view`
- **MisoraApp.on_copy_script** (function, L9681–L9695)
  - Signature: `def on_copy_script(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._on_cont_mousewheel** (function, L9699–L9705)
  - Signature: `def _on_cont_mousewheel(self, event) -> str:`
  - Calls: `getattr`, `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.yview_scroll`
- **MisoraApp._resize_cont_canvas** (function, L9707–L9714)
  - Signature: `def _resize_cont_canvas(self, width: int) -> None:`
  - Calls: `hasattr`, `self.cont_canvas.itemconfig`, `self.cont_canvas.winfo_exists`
- **MisoraApp._on_toggle_select_box_mode** (function, L9716–L9731)
  - Signature: `def _on_toggle_select_box_mode(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._render_continuous_view`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
- **MisoraApp._update_select_all_boxes_ui** (function, L9733–L9757)
  - Signature: `def _update_select_all_boxes_ui(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._update_views`, `MisoraApp.on_select_whole_story`
- **MisoraApp._on_select_all_boxes** (function, L9759–L9770)
  - Signature: `def _on_select_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
- **MisoraApp._on_deselect_all_boxes** (function, L9772–L9781)
  - Signature: `def _on_deselect_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
- **MisoraApp._update_dialogue_select_box_ui** (function, L9783–L9804)
  - Signature: `def _update_dialogue_select_box_ui(self) -> None:`
  - Calls: `getattr`, `hasattr`, `len`, `self.cb_dialogue_select.config`, `self.cb_dialogue_select.pack`, `self.cb_dialogue_select.pack_forget`, `self.cb_dialogue_select.winfo_exists`, `self.cb_dialogue_select.winfo_manager`, `self.lbl_gd_title.winfo_exists`, `self.lbl_gd_title.winfo_manager`, `self.var_continuous_view.get`, `self.var_dialogue_box_sel.set` (+1 more)
  - Called by: `MisoraApp._on_as_box0_sel_click`, `MisoraApp._on_as_card_sel_click`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_dialogue_box_sel_toggle`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._on_dialogue_box_sel_toggle** (function, L9806–L9814)
  - Signature: `def _on_dialogue_box_sel_toggle(self) -> None:`
  - Calls: `MisoraApp._update_dialogue_select_box_ui`
- **MisoraApp._reset_speaker_pin** (function, L9816–L9826)
  - Signature: `def _reset_speaker_pin(self, notify: bool = False) -> None:`
  - Calls: `MisoraApp.show_toast`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_toggle_pin_speaker`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
- **MisoraApp._on_toggle_pin_speaker** (function, L9828–L9848)
  - Signature: `def _on_toggle_pin_speaker(self) -> None:`
  - Calls: `MisoraApp._reset_speaker_pin`, `MisoraApp.show_toast`
- **MisoraApp.on_select_whole_story** (function, L9850–L9869)
  - Signature: `def on_select_whole_story(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_text_cut** (function, L9871–L9883)
  - Signature: `def on_text_cut(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._get_card_text_widget`
- **MisoraApp.on_text_copy** (function, L9885–L9893)
  - Signature: `def on_text_copy(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`
- **MisoraApp.on_text_paste** (function, L9895–L9906)
  - Signature: `def on_text_paste(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`, `MisoraApp._on_card_paste_caret`
- **MisoraApp._push_undo** (function, L9908–L9910)
  - Signature: `def _push_undo(self, label: str = "Edit") -> None:`
- **MisoraApp._mark_document_dirty** (function, L9916–L9928)
  - Signature: `def _mark_document_dirty(self, file_path: Optional[Union[str, Path]]) -> None:`
  - Calls: `Path`, `Path.resolve`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine` (+11 more)
- **MisoraApp._build_window_title** (function, L9930–L9956)
  - Signature: `def _build_window_title(self) -> str:`
  - Calls: `callable`, `doc.get_metadata`, `getattr`, `join`, `len`, `meta.get`, `str`, `str.split`
  - Called by: `MisoraApp._dirty_state_changed`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
- **MisoraApp._dirty_state_changed** (function, L9958–L9980)
  - Signature: `def _dirty_state_changed(self) -> None:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._sync_edit_menu_states`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._poll_mtl_queue`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap` (+12 more)
- **MisoraApp._record_saved_checkpoint** (function, L9982–L10004)
  - Signature: `def _record_saved_checkpoint(self, file_path: Optional[Union[str, Path]], doc: Optional[Any], plain_text: str = "") -> None:`
  - Calls: `Path`, `Path.resolve`, `content.encode`, `doc.to_v2_text`, `getattr`, `hashlib.sha256`, `hashlib.sha256.hexdigest`, `self._saved_state_checkpoints.pop`, `self.logger.warning`, `str`
  - Called by: `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_document_entry`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`, `MisoraApp.open_file`
- **MisoraApp._evaluate_checkpoints_for_op** (function, L10006–L10101)
  - Signature: `def _evaluate_checkpoints_for_op(self, op: Any) -> None:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._norm_meta_path_key`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`

## Nearby declarations
- Previous: `MisoraApp._on_card_focus_in` (L9529–L9540)
- Next: `MisoraApp._sync_clean_view_to_current_box` (L10103–L10144)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 9518–9541
```text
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

```

### After — source lines 10103–10126
```text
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
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
