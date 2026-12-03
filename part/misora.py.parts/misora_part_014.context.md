# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `14` — original lines `9452:1` to `10205:3`
- Original byte range: `[ 436970, 474029 )`
- Exact source file: `misora_part_014_L9452-L10205.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10191` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_card_text_edited`

## Enclosing declaration headers
### `MisoraApp` (class, L708–L20590)
```text
class MisoraApp(tk.Tk):
    """Main Application Window for Misora: Story Editor."""

    def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):
        super().__init__()
        self._startup_init_complete: bool = False
        self._caller_withdrew: bool = False
        self._splash: Optional[MisoraSplashScreen] = None
```
- Constructor signature: `def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):`
- Attributes seen in constructor: `_MTL_DRAWER_ENGINE_ORDER`, `_about_dialog`, `_active_ngui_color`, `_active_ngui_grad_end`, `_all_script_block_ranges`, `_all_script_body_starts`, `_all_script_line_to_box`, `_all_script_lock_ranges`, `_all_script_render_images`, `_all_script_sel_ranges`, `_apply_styles`, `_apply_theme_and_fonts_live`, `_as_body_h`, `_as_body_w`, `_as_box0_card`, `_as_card_pool`, `_as_card_slot_h`, `_as_highlighted_idx`, `_as_pool_overscan`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_as_visible_cards`, `_bind_shortcuts`, `_bottom_tab`, `_box_clipboard`, `_box_clipboard_jp_keys`, `_build_main_panels`, `_build_menu`, `_build_search_bar`, `_build_side_drawer`, `_build_status_bar`, `_caller_withdrew`, `_card_widgets`, `_color_picker_win`, `_cont_header_spans`, `_cont_resize_job`, `_current_project_path`, `_datamine_confirm_skip`, `_default_status_text`, `_detect_environment`, `_dialogue_preview_images`, `_dnd_in_progress`, `_dock_collapsed`, `_drop_hwnd`, `_exit_in_progress`, `_file_group_lookup`, `_filtered_glossary_items`, `_font_migration_notice`, `_get_box_uid`, `_get_monitor_work_area`, `_glossary_line_map`, `_hash_mtl_source`, `_icon_cache`, `_idx_view_preview`, `_import_xuat_dialog`, `_init_drag_and_drop`, `_install_exception_hooks`, `_is_searching`, `_is_speaker_pinned`, `_latest_applied_mtl_seq`, `_left_dock_tab`, `_left_dock_width`, `_load_user_prefs`, `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_mtl_all_batch_cancel`, `_mtl_all_batch_gen`, `_mtl_all_block_ranges`, `_mtl_all_errors`, `_mtl_all_executor`, `_mtl_all_last_ctx`, `_mtl_all_req_seqs`, `_mtl_all_results`, `_mtl_all_selected_uid`, `_mtl_all_statuses`
### `MisoraApp._on_card_text_edited` (function, L9452–L9527)
```text
    def _on_card_text_edited(self, box_idx: int, txt_w: tk.Text, gutter: Optional[tk.Text] = None) -> bool:
        """Handle inline typing inside a Box Card. Returns True if content was mutated (BUG-30)."""
        if getattr(self, "_suppress_continuous_events", False) or self.var_preview_compiled.get():
            return False
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return False

        self._flush_quick_edit_session()
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_card_text_edited** (function, L9452–L9527)
  - Signature: `def _on_card_text_edited(self, box_idx: int, txt_w: tk.Text, gutter: Optional[tk.Text] = None) -> bool:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_ngui_tags_for_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
  - `self`/`cls` attributes referenced: `_apply_gutter_overflow_tag`, `_flush_quick_edit_session`, `_highlight_ngui_tags_for_widget`, `_mark_document_dirty`, `_modified_boxes`, `_refresh_quick_edit_pane`, `_update_raw_view`, `cont_canvas`, `current_doc`, `current_file_path`, `logger`, `set_status`, `undo_journal`, `var_preview_compiled`
- **MisoraApp._on_card_text_edited.new_tx** (assignment, L9460–L9460)
  - Signature: `new_tx`
- **MisoraApp._on_card_text_edited.box** (assignment, L9461–L9461)
  - Signature: `box`
- **MisoraApp._on_card_text_edited.mutated** (assignment, L9462–L9462)
  - Signature: `mutated`
- **MisoraApp._on_card_text_edited.old_sp** (assignment, L9464–L9464)
  - Signature: `old_sp`
- **MisoraApp._on_card_text_edited.old_tx** (assignment, L9465–L9465)
  - Signature: `old_tx`
- **MisoraApp._on_card_text_edited.box_uid** (assignment, L9466–L9466)
  - Signature: `box_uid`
- **MisoraApp._on_card_text_edited.old_segs** (assignment, L9467–L9467)
  - Signature: `old_segs`
- **MisoraApp._on_card_text_edited.new_segs** (assignment, L9475–L9475)
  - Signature: `new_segs`
- **MisoraApp._on_card_text_edited.refreshed_box** (assignment, L9477–L9477)
  - Signature: `refreshed_box`
- **MisoraApp._on_card_text_edited.new_segs** (assignment, L9479–L9479)
  - Signature: `new_segs`
- **MisoraApp._on_card_text_edited.delta** (assignment, L9481–L9492)
  - Signature: `delta`
- **MisoraApp._on_card_text_edited.mutated** (assignment, L9500–L9500)
  - Signature: `mutated`
- **MisoraApp._on_card_text_edited.line_count** (assignment, L9503–L9503)
  - Signature: `line_count`
- **MisoraApp._on_card_text_edited.eff_height** (assignment, L9504–L9504)
  - Signature: `eff_height`
- **MisoraApp._on_card_focus_in** (function, L9529–L9540)
  - Signature: `def _on_card_focus_in(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._highlight_active_card_header`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_raw_view`
  - `self`/`cls` attributes referenced: `_highlight_active_card_header`, `_sync_header_controls_for_card`, `_update_raw_view`, `current_box_idx`, `current_doc`, `is_box0_active`
- **MisoraApp._clear_card_registry** (function, L9542–L9586)
  - Signature: `def _clear_card_registry(self) -> None:`
  - Calls: `MisoraApp.destroy`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.destroy`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_as_visible_cards`, `_card_widgets`, `_qe_session`, `cont_canvas`
- **MisoraApp._clear_card_registry.card** (assignment, L9545–L9545)
  - Signature: `card`
- **MisoraApp._clear_card_registry.box0** (assignment, L9575–L9575)
  - Signature: `box0`
- **MisoraApp._highlight_active_card_header** (function, L9588–L9608)
  - Signature: `def _highlight_active_card_header(self, active_idx: int) -> None:`
  - Calls: `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._on_card_focus_in`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_is_light_theme`, `theme`
- **MisoraApp._highlight_active_card_header.t** (assignment, L9590–L9590)
  - Signature: `t`
- **MisoraApp._highlight_active_card_header.hdr** (assignment, L9594–L9594)
  - Signature: `hdr`
- **MisoraApp._highlight_active_card_header.is_active** (assignment, L9597–L9597)
  - Signature: `is_active`
- **MisoraApp._highlight_active_card_header.bg_col** (assignment, L9599–L9599)
  - Signature: `bg_col`
- **MisoraApp._highlight_active_card_header.bg_col** (assignment, L9601–L9601)
  - Signature: `bg_col`
- **MisoraApp._sync_header_controls_for_card** (function, L9610–L9645)
  - Signature: `def _sync_header_controls_for_card(self, box_idx: int) -> None:`
  - Calls: `hasattr`, `len`, `self.btn_next.config`, `self.btn_prev.config`, `self.btn_speaker_dropdown.config`, `self.current_doc.has_metadata`, `self.entry_speaker.config`, `self.lbl_box_counter.config`, `self.lbl_segs_badge.config`, `self.lbl_voice_cue.config`, `self.speaker_var.set`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_card_focus_in`
  - `self`/`cls` attributes referenced: `_speaker_ac_user_typed`, `btn_next`, `btn_prev`, `btn_speaker_dropdown`, `current_doc`, `entry_speaker`, `lbl_box_counter`, `lbl_segs_badge`, `lbl_voice_cue`, `speaker_var`
- **MisoraApp._sync_header_controls_for_card.total** (assignment, L9614–L9614)
  - Signature: `total`
- **MisoraApp._sync_header_controls_for_card.box** (assignment, L9629–L9629)
  - Signature: `box`
- **MisoraApp._sync_header_controls_for_card.can_prev** (assignment, L9642–L9642)
  - Signature: `can_prev`
- **MisoraApp._copy_single_card_dialogue** (function, L9647–L9653)
  - Signature: `def _copy_single_card_dialogue(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `clipboard_append`, `clipboard_clear`, `current_doc`, `show_toast`
- **MisoraApp._copy_single_card_dialogue.text** (assignment, L9650–L9650)
  - Signature: `text`
- **MisoraApp._card_shortcut_wrap** (function, L9655–L9665)
  - Signature: `def _card_shortcut_wrap(self, w: tk.Text, open_t: str, close_t: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`
- **MisoraApp._card_shortcut_wrap.sel_first** (assignment, L9658–L9658)
  - Signature: `sel_first`
- **MisoraApp._card_shortcut_wrap.sel_last** (assignment, L9659–L9659)
  - Signature: `sel_last`
- **MisoraApp._card_shortcut_wrap.txt** (assignment, L9660–L9660)
  - Signature: `txt`
- **MisoraApp._highlight_ngui_tags_for_widget** (function, L9667–L9679)
  - Signature: `def _highlight_ngui_tags_for_widget(self, w: tk.Text) -> None:`
  - Calls: `MisoraApp._apply_overflow_highlights`
  - Called by: `MisoraApp._on_card_text_edited`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_apply_overflow_highlights`, `var_preview_compiled`
- **MisoraApp._highlight_ngui_tags_for_widget.tx** (assignment, L9675–L9675)
  - Signature: `tx`
- **MisoraApp.on_copy_script** (function, L9681–L9695)
  - Signature: `def on_copy_script(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `current_doc`, `lbl_status`, `safe_clipboard_set`, `set_status`, `show_toast`
- **MisoraApp.on_copy_script.csif_text** (assignment, L9688–L9688)
  - Signature: `csif_text`
- **MisoraApp.on_copy_script.box_count** (assignment, L9693–L9693)
  - Signature: `box_count`
- **MisoraApp.on_copy_script_triple_enter** (assignment, L9697–L9697)
  - Signature: `on_copy_script_triple_enter`
- **MisoraApp._on_cont_mousewheel** (function, L9699–L9705)
  - Signature: `def _on_cont_mousewheel(self, event) -> str:`
  - Calls: `getattr`, `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.yview_scroll`
  - `self`/`cls` attributes referenced: `cont_canvas`
- **MisoraApp._on_cont_mousewheel.delta** (assignment, L9702–L9702)
  - Signature: `delta`
- **MisoraApp._resize_cont_canvas** (function, L9707–L9714)
  - Signature: `def _resize_cont_canvas(self, width: int) -> None:`
  - Calls: `hasattr`, `self.cont_canvas.itemconfig`, `self.cont_canvas.winfo_exists`
  - `self`/`cls` attributes referenced: `_cont_resize_job`, `cont_canvas`, `cont_canvas_window`
- **MisoraApp._on_toggle_select_box_mode** (function, L9716–L9731)
  - Signature: `def _on_toggle_select_box_mode(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._render_continuous_view`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_render_continuous_view`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `_update_select_all_boxes_ui`, `cb_dialogue_select`, `current_doc`, `show_toast`, `var_continuous_view`, `var_select_box_mode`
- **MisoraApp._on_toggle_select_box_mode.enabled** (assignment, L9718–L9718)
  - Signature: `enabled`
- **MisoraApp._update_select_all_boxes_ui** (function, L9733–L9757)
  - Signature: `def _update_select_all_boxes_ui(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._update_views`, `MisoraApp.on_select_whole_story`
  - `self`/`cls` attributes referenced: `_is_widget_packed`, `btn_deselect_all_boxes`, `btn_select_all_boxes`, `cb_dialogue_select`, `current_doc`, `lbl_gd_title`, `var_select_box_mode`
- **MisoraApp._update_select_all_boxes_ui.show** (assignment, L9739–L9739)
  - Signature: `show`
- **MisoraApp._update_select_all_boxes_ui.anchor** (assignment, L9741–L9745)
  - Signature: `anchor`
- **MisoraApp._update_select_all_boxes_ui.kw** (assignment, L9747–L9747)
  - Signature: `kw`
- **MisoraApp._on_select_all_boxes** (function, L9759–L9770)
  - Signature: `def _on_select_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `_update_select_all_boxes_ui`, `current_doc`, `show_toast`, `var_continuous_view`
- **MisoraApp._on_deselect_all_boxes** (function, L9772–L9781)
  - Signature: `def _on_deselect_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `_update_select_all_boxes_ui`, `show_toast`, `var_continuous_view`
- **MisoraApp._update_dialogue_select_box_ui** (function, L9783–L9804)
  - Signature: `def _update_dialogue_select_box_ui(self) -> None:`
  - Calls: `getattr`, `hasattr`, `len`, `self.cb_dialogue_select.config`, `self.cb_dialogue_select.pack`, `self.cb_dialogue_select.pack_forget`, `self.cb_dialogue_select.winfo_exists`, `self.cb_dialogue_select.winfo_manager`, `self.lbl_gd_title.winfo_exists`, `self.lbl_gd_title.winfo_manager`, `self.var_continuous_view.get`, `self.var_dialogue_box_sel.set`, `self.var_select_box_mode.get`
  - Called by: `MisoraApp._on_as_box0_sel_click`, `MisoraApp._on_as_card_sel_click`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_dialogue_box_sel_toggle`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_selected_boxes`, `cb_dialogue_select`, `current_box_idx`, `current_doc`, `lbl_gd_title`, `var_continuous_view`, `var_dialogue_box_sel`, `var_select_box_mode`
- **MisoraApp._update_dialogue_select_box_ui.is_box0** (assignment, L9790–L9790)
  - Signature: `is_box0`
- **MisoraApp._update_dialogue_select_box_ui.b_idx** (assignment, L9791–L9791)
  - Signature: `b_idx`
- **MisoraApp._update_dialogue_select_box_ui.b_num** (assignment, L9792–L9792)
  - Signature: `b_num`
- **MisoraApp._update_dialogue_select_box_ui.sel_count** (assignment, L9794–L9794)
  - Signature: `sel_count`
- **MisoraApp._on_dialogue_box_sel_toggle** (function, L9806–L9814)
  - Signature: `def _on_dialogue_box_sel_toggle(self) -> None:`
  - Calls: `MisoraApp._update_dialogue_select_box_ui`
  - `self`/`cls` attributes referenced: `_selected_boxes`, `_update_dialogue_select_box_ui`, `current_box_idx`, `var_dialogue_box_sel`
- **MisoraApp._on_dialogue_box_sel_toggle.is_box0** (assignment, L9808–L9808)
  - Signature: `is_box0`
- **MisoraApp._on_dialogue_box_sel_toggle.b_idx** (assignment, L9809–L9809)
  - Signature: `b_idx`
- **MisoraApp._reset_speaker_pin** (function, L9816–L9826)
  - Signature: `def _reset_speaker_pin(self, notify: bool = False) -> None:`
  - Calls: `MisoraApp.show_toast`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_toggle_pin_speaker`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `_is_speaker_pinned`, `_pinned_speaker_name`, `btn_pin_speaker`, `show_toast`, `theme`
- **MisoraApp._reset_speaker_pin.was_pinned** (assignment, L9818–L9818)
  - Signature: `was_pinned`
- **MisoraApp._reset_speaker_pin.t** (assignment, L9822–L9822)
  - Signature: `t`
- **MisoraApp._reset_speaker_pin.btn_bg** (assignment, L9823–L9823)
  - Signature: `btn_bg`
- **MisoraApp._on_toggle_pin_speaker** (function, L9828–L9848)
  - Signature: `def _on_toggle_pin_speaker(self) -> None:`
  - Calls: `MisoraApp._reset_speaker_pin`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_is_speaker_pinned`, `_pinned_speaker_name`, `_reset_speaker_pin`, `btn_pin_speaker`, `current_box_idx`, `current_doc`, `show_toast`, `theme`
- **MisoraApp._on_toggle_pin_speaker.captured** (assignment, L9837–L9837)
  - Signature: `captured`
- **MisoraApp._on_toggle_pin_speaker.captured** (assignment, L9839–L9839)
  - Signature: `captured`
- **MisoraApp._on_toggle_pin_speaker.captured** (assignment, L9841–L9841)
  - Signature: `captured`
- **MisoraApp._on_toggle_pin_speaker.t** (assignment, L9844–L9844)
  - Signature: `t`
- **MisoraApp._on_toggle_pin_speaker.disp** (assignment, L9847–L9847)
  - Signature: `disp`
- **MisoraApp.on_select_whole_story** (function, L9850–L9869)
  - Signature: `def on_select_whole_story(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_selected_boxes`, `_update_select_all_boxes_ui`, `current_doc`, `show_toast`, `txt_continuous`, `txt_dialogue`, `var_continuous_view`, `var_select_box_mode`
- **MisoraApp.on_text_cut** (function, L9871–L9883)
  - Signature: `def on_text_cut(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._get_card_text_widget`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_commit_widget_edit`, `_current_edit_source`, `_get_card_text_widget`, `current_box_idx`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp.on_text_cut.target** (assignment, L9873–L9873)
  - Signature: `target`
- **MisoraApp.on_text_cut.target** (assignment, L9875–L9875)
  - Signature: `target`
- **MisoraApp.on_text_copy** (function, L9885–L9893)
  - Signature: `def on_text_copy(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_get_card_text_widget`, `current_box_idx`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp.on_text_copy.target** (assignment, L9887–L9887)
  - Signature: `target`
- **MisoraApp.on_text_copy.target** (assignment, L9889–L9889)
  - Signature: `target`
- **MisoraApp.on_text_paste** (function, L9895–L9906)
  - Signature: `def on_text_paste(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`, `MisoraApp._on_card_paste_caret`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_get_card_text_widget`, `_on_card_paste_caret`, `current_box_idx`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp.on_text_paste.target** (assignment, L9897–L9897)
  - Signature: `target`
- **MisoraApp.on_text_paste.idx** (assignment, L9898–L9898)
  - Signature: `idx`
- **MisoraApp.on_text_paste.target** (assignment, L9900–L9900)
  - Signature: `target`
- **MisoraApp.on_text_paste.res** (assignment, L9901–L9901)
  - Signature: `res`
- **MisoraApp._push_undo** (function, L9908–L9910)
  - Signature: `def _push_undo(self, label: str = "Edit") -> None:`
- **MisoraApp._mark_document_dirty** (function, L9916–L9928)
  - Signature: `def _mark_document_dirty(self, file_path: Optional[Union[str, Path]]) -> None:`
  - Calls: `Path`, `Path.resolve`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._poll_mtl_queue`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`
  - `self`/`cls` attributes referenced: `current_file_path`, `is_dirty`, `open_documents`
- **MisoraApp._mark_document_dirty.p** (assignment, L9924–L9924)
  - Signature: `p`
- **MisoraApp._build_window_title** (function, L9930–L9956)
  - Signature: `def _build_window_title(self) -> str:`
  - Calls: `callable`, `doc.get_metadata`, `getattr`, `join`, `len`, `meta.get`, `str`, `str.split`
  - Called by: `MisoraApp._dirty_state_changed`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `current_file_path`, `is_dirty`
- **MisoraApp._build_window_title.base** (assignment, L9932–L9932)
  - Signature: `base`
- **MisoraApp._build_window_title.dirty_marker** (assignment, L9935–L9935)
  - Signature: `dirty_marker`
- **MisoraApp._build_window_title.file_name** (assignment, L9936–L9936)
  - Signature: `file_name`
- **MisoraApp._build_window_title.title** (assignment, L9937–L9937)
  - Signature: `title`
- **MisoraApp._build_window_title.doc** (assignment, L9938–L9938)
  - Signature: `doc`
- **MisoraApp._build_window_title.meta** (assignment, L9941–L9941)
  - Signature: `meta`
- **MisoraApp._build_window_title.meta** (assignment, L9943–L9943)
  - Signature: `meta`
- **MisoraApp._build_window_title.ep_title** (assignment, L9944–L9944)
  - Signature: `ep_title`
- **MisoraApp._build_window_title.ep_sub** (assignment, L9945–L9945)
  - Signature: `ep_sub`
- **MisoraApp._build_window_title.meta_str** (assignment, L9948–L9948)
  - Signature: `meta_str`
- **MisoraApp._build_window_title.meta_str** (assignment, L9950–L9950)
  - Signature: `meta_str`
- **MisoraApp._build_window_title.meta_str** (assignment, L9952–L9952)
  - Signature: `meta_str`
- **MisoraApp._build_window_title.meta_str** (assignment, L9954–L9954)
  - Signature: `meta_str`

## Imports found in source (including guarded/nested imports)
- `from PIL import Image, ImageGrab, ImageTk`
- `from __future__ import annotations`
- `from assets.icon import THEME, apply_window_icon, get_icon, prune_icon_cache`
- `from assets.preview_frames import get_dialogue_capsule_image, get_dialogue_nameplate_image, get_dialogue_triangle_image, prune_preview_cache`
- `from assets.splash import MisoraSplashScreen`
- `from core import ALWAYS_ON_CATEGORY, LOG_CATEGORIES, LOG_LEVELS, Box, BoxSnapshot, BundleIOError, ExternalBundleModifiedError, FileFingerprint, compute_file_fingerprint, BoxEditDelta, BoxSnapshotReplaceDelta, BoxStructuralDelta, BulkFileDelta, DocumentRecordsDelta, MetadataDelta, LogEntry, MasterUndoJournal, MisoraLogger, PlainTextDelta, ProjectSearchEngine, Record, SearchOptions, SearchResult, StoryDocument, UndoOperation, XUnitySyncManager, load_bundle_story, save_bundle_story, dispose_unity_env, MTLConfig, MTLEngine, TagMasker, translate_async, MTL_ENGINES, DEFAULT_LLM_PROMPT, serialize, parse, sniff_format, apply_to_document, sanitize_speaker, DialogueBlock, MetadataBlock, ParseResult, NGUI_TAG_RE, NGUI_TOKEN_RE, RUBY_RE, PLACEHOLDER_RE, normalize_gradient_syntax, strip_tags, get_rendered_length, measure_line_lengths, protect_secret, unprotect_secret, redact_secret, DecodedText, detect_encoding_and_decode, encode_with_metadata, read_text_file_strictly, write_atomic_encoded, WORKSPACE_SCHEMA_VERSION, MISORA_WORKSPACE_EXT, WorkspaceError, LockedKeyEntry, WorkspaceFileEntry, WorkspaceDiffEntry, WorkspaceSession, safe_relpath, resolve_workspace_file_path, match_active_file, compute_workspace_diff, save_workspace, load_workspace, XuatIndex, build_xuat_index, build_xuat_index_async, resolve_xuat_text_roots, analyze_story_matches, normalize_xuat_key, DEFAULT_ARCHIVE_EXT, VALID_ARCHIVE_STRATEGIES, VALID_LINEBREAK_POLICIES, VALID_DUPLICATE_SCOPES, StaleSourceError, ArchiveTargetError, AppliedXuatRecord, CleanupCandidate, CleanupAnalysis, ArchiveTargetValidation, EmptyFileInfo, CleanupReport, default_archive_dir, validate_archive_target, apply_duplicate_scope, classify_cleanup_candidates, execute_cleanup, delete_empty_xuat_files, FontManager, PRESET_GLOBAL, PRESET_JP, BUILTIN_FONT_PRESETS, game_to_xuat, WrapResult, wrap_text`
- `from core.security import DPAPISecurityError`
- `from core.story_ast import DEFAULT_CATEGORIES`
- `from core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, PLAYER_PLACEHOLDER_RE, norm_search, unescape_arg as _ast_unescape_arg`
- `from core.xuat_index import _is_excluded_xuat_file`
- `from core.xunity_sync import BatchConflictItem, BatchSyncResult, BatchSyncTarget`
- `from ctypes import wintypes`
- `from dataclasses import dataclass`
- `from datetime import datetime`
- `from misora.assets.icon import THEME, apply_window_icon, get_icon, prune_icon_cache`
- `from misora.assets.preview_frames import get_dialogue_capsule_image, get_dialogue_nameplate_image, get_dialogue_triangle_image, prune_preview_cache`
- `from misora.assets.splash import MisoraSplashScreen`
- `from misora.core import ALWAYS_ON_CATEGORY, LOG_CATEGORIES, LOG_LEVELS, Box, BoxSnapshot, BundleIOError, ExternalBundleModifiedError, FileFingerprint, compute_file_fingerprint, BoxEditDelta, BoxSnapshotReplaceDelta, BoxStructuralDelta, BulkFileDelta, DocumentRecordsDelta, MetadataDelta, LogEntry, MasterUndoJournal, MisoraLogger, PlainTextDelta, ProjectSearchEngine, Record, SearchOptions, SearchResult, StoryDocument, UndoOperation, XUnitySyncManager, load_bundle_story, save_bundle_story, dispose_unity_env, MTLConfig, MTLEngine, TagMasker, translate_async, MTL_ENGINES, DEFAULT_LLM_PROMPT, serialize, parse, sniff_format, apply_to_document, sanitize_speaker, DialogueBlock, MetadataBlock, ParseResult, NGUI_TAG_RE, NGUI_TOKEN_RE, RUBY_RE, PLACEHOLDER_RE, normalize_gradient_syntax, strip_tags, get_rendered_length, measure_line_lengths, protect_secret, unprotect_secret, redact_secret, DecodedText, detect_encoding_and_decode, encode_with_metadata, read_text_file_strictly, write_atomic_encoded, WORKSPACE_SCHEMA_VERSION, MISORA_WORKSPACE_EXT, WorkspaceError, LockedKeyEntry, WorkspaceFileEntry, WorkspaceDiffEntry, WorkspaceSession, safe_relpath, resolve_workspace_file_path, match_active_file, compute_workspace_diff, save_workspace, load_workspace, XuatIndex, build_xuat_index, build_xuat_index_async, resolve_xuat_text_roots, analyze_story_matches, normalize_xuat_key, DEFAULT_ARCHIVE_EXT, VALID_ARCHIVE_STRATEGIES, VALID_LINEBREAK_POLICIES, VALID_DUPLICATE_SCOPES, StaleSourceError, ArchiveTargetError, AppliedXuatRecord, CleanupCandidate, CleanupAnalysis, ArchiveTargetValidation, EmptyFileInfo, CleanupReport, default_archive_dir, validate_archive_target, apply_duplicate_scope, classify_cleanup_candidates, execute_cleanup, delete_empty_xuat_files, FontManager, PRESET_GLOBAL, PRESET_JP, BUILTIN_FONT_PRESETS, game_to_xuat, WrapResult, wrap_text`
- `from misora.core.security import DPAPISecurityError`
- `from misora.core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, PLAYER_PLACEHOLDER_RE, norm_search, unescape_arg as _ast_unescape_arg`
- `from misora.core.xuat_index import _is_excluded_xuat_file`
- `from misora.core.xunity_sync import BatchConflictItem, BatchSyncResult, BatchSyncTarget`
- `from pathlib import Path`
- `from tkinter import colorchooser, filedialog, font as tkfont, messagebox, ttk`
- `from typing import Any, Callable, Dict, Iterable, List, Optional, Set, Tuple, Union`
- `from ui.dialogs.common import safe_grab_release, ProjectDiffDialog, SupportMeDialog, ScriptPastePreviewDialog, AutoWordWrapDialog, DIALOGUE_MAX_DIGITS, DIALOGUE_MAX_LINES, SUPPORT_URL_KOFI, SUPPORT_URL_PATREON, SUPPORT_URL_PAYPAL, SUPPORT_CAPTION_EN, SUPPORT_CAPTION_ID`
- `from ui.dialogs.mtl import MTLSettingsDialog, AIPromptSettingsDialog, TranslatorAssistantDialog, BatchTranslateDialog`
- `from ui.dialogs.xuat import ImportFromXUATDialog, XuatCleanupSettingsDialog, XuatCleanupDialog, _XuatBoxSnapshot, _XuatDocSnapshot`
- `from ui.geometry import _get_work_area, init_process_dpi_awareness, _parse_tk_geometry, _resolve_persistable_window_geometry, sanitize_window_geometry`
- `from ui.theme_utils import HEX_COLOR_RE, THEME_PRESETS, wcag_relative_luminance, wcag_contrast_ratio, best_contrast_fg, _ensure_wcag_fg, _wcag_muted_fg`
- `from ui.widgets import ToolTip, create_tooltip, NguiColorPickerPopup, _ProgressTask, _ProgressTaskManager, PRICONNE_SWATCHES`
- `import __init__ as _root_init`
- `import bisect`
- `import collections`
- `import colorsys`
- `import concurrent.futures`
- `import copy`
- `import ctypes`
- `import gc`
- `import hashlib`
- `import inspect`
- `import json`
- `import math`
- `import os`
- `import queue`
- `import re`
- `import shutil`
- `import subprocess`
- `import sys`
- `import threading`
- `import time`
- `import tkinter as tk`
- `import weakref`
- `import webbrowser`
- `import winreg`

## Adjacent symbol/context hints
- Previous: `MisoraApp._flush_continuous_card_edits.delta` (L9436–L9447)
- Next: `MisoraApp.on_box_copy` (L10206–L10261)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 9428–9451
```text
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

```
### After — source lines 10206–10229
```text
    def on_box_copy(self) -> None:
        """Copy selected box(es) or current box to box clipboard using CSIF format (Part C.1)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._commit_widget_edit()
        sel_set = set(getattr(self, "_selected_boxes", set()) or ())
        box0_active = bool(getattr(self, "is_box0_active", False))
        copy_meta_only = (not sel_set) and box0_active
        if sel_set:
            targets = sorted(sel_set)
        elif box0_active:
            targets = []
        else:
            targets = [self.current_box_idx]
        targets = [idx for idx in targets if 0 <= idx < len(self.current_doc.boxes)]
        if not targets:
            if (copy_meta_only or -1 in sel_set) and self.current_doc.has_metadata():
                meta_csif = serialize(self.current_doc, scope="metadata", include_metadata=True)
                if meta_csif:
                    if self.safe_clipboard_set(meta_csif) is False:
                        self.show_toast("Failed to copy Box 0 metadata to clipboard", is_error=True)
                        self.set_status("Failed to copy Box 0 metadata (OS clipboard busy).", is_error=True)
                        return
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
