# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `21` — original lines `9794:1` to `10284:3`
- Original byte range: `[ 453909, 478054 )`
- Exact source file: `misora_part_021_L9794-L10284.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6483` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_deselect_all_boxes`

## Enclosing declaration headers
### `MisoraApp` (class, L730–L20612)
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
### `MisoraApp._on_deselect_all_boxes` (function, L9794–L9803)
```text
    def _on_deselect_all_boxes(self) -> None:
        """Clear all box selections while keeping Translation Lock states untouched (Q-10)."""
        self._selected_boxes.clear()
        if self.var_continuous_view.get():
            if hasattr(self, "_refresh_as_visible_selection_slots"):
                self._refresh_as_visible_selection_slots()
        else:
            self._update_dialogue_select_box_ui()
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_deselect_all_boxes** (function, L9794–L9803)
  - Signature: `def _on_deselect_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `_update_select_all_boxes_ui`, `show_toast`, `var_continuous_view`
- **MisoraApp._update_dialogue_select_box_ui** (function, L9805–L9826)
  - Signature: `def _update_dialogue_select_box_ui(self) -> None:`
  - Calls: `getattr`, `hasattr`, `len`, `self.cb_dialogue_select.config`, `self.cb_dialogue_select.pack`, `self.cb_dialogue_select.pack_forget`, `self.cb_dialogue_select.winfo_exists`, `self.cb_dialogue_select.winfo_manager`, `self.lbl_gd_title.winfo_exists`, `self.lbl_gd_title.winfo_manager`, `self.var_continuous_view.get`, `self.var_dialogue_box_sel.set`, `self.var_select_box_mode.get`
  - Called by: `MisoraApp._on_as_box0_sel_click`, `MisoraApp._on_as_card_sel_click`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_dialogue_box_sel_toggle`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_selected_boxes`, `cb_dialogue_select`, `current_box_idx`, `current_doc`, `lbl_gd_title`, `var_continuous_view`, `var_dialogue_box_sel`, `var_select_box_mode`
- **MisoraApp._update_dialogue_select_box_ui.is_box0** (assignment, L9812–L9812)
  - Signature: `is_box0`
- **MisoraApp._update_dialogue_select_box_ui.b_idx** (assignment, L9813–L9813)
  - Signature: `b_idx`
- **MisoraApp._update_dialogue_select_box_ui.b_num** (assignment, L9814–L9814)
  - Signature: `b_num`
- **MisoraApp._update_dialogue_select_box_ui.sel_count** (assignment, L9816–L9816)
  - Signature: `sel_count`
- **MisoraApp._on_dialogue_box_sel_toggle** (function, L9828–L9836)
  - Signature: `def _on_dialogue_box_sel_toggle(self) -> None:`
  - Calls: `MisoraApp._update_dialogue_select_box_ui`
  - `self`/`cls` attributes referenced: `_selected_boxes`, `_update_dialogue_select_box_ui`, `current_box_idx`, `var_dialogue_box_sel`
- **MisoraApp._on_dialogue_box_sel_toggle.is_box0** (assignment, L9830–L9830)
  - Signature: `is_box0`
- **MisoraApp._on_dialogue_box_sel_toggle.b_idx** (assignment, L9831–L9831)
  - Signature: `b_idx`
- **MisoraApp._reset_speaker_pin** (function, L9838–L9848)
  - Signature: `def _reset_speaker_pin(self, notify: bool = False) -> None:`
  - Calls: `MisoraApp.show_toast`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_toggle_pin_speaker`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `_is_speaker_pinned`, `_pinned_speaker_name`, `btn_pin_speaker`, `show_toast`, `theme`
- **MisoraApp._reset_speaker_pin.was_pinned** (assignment, L9840–L9840)
  - Signature: `was_pinned`
- **MisoraApp._reset_speaker_pin.t** (assignment, L9844–L9844)
  - Signature: `t`
- **MisoraApp._reset_speaker_pin.btn_bg** (assignment, L9845–L9845)
  - Signature: `btn_bg`
- **MisoraApp._on_toggle_pin_speaker** (function, L9850–L9870)
  - Signature: `def _on_toggle_pin_speaker(self) -> None:`
  - Calls: `MisoraApp._reset_speaker_pin`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_is_speaker_pinned`, `_pinned_speaker_name`, `_reset_speaker_pin`, `btn_pin_speaker`, `current_box_idx`, `current_doc`, `show_toast`, `theme`
- **MisoraApp._on_toggle_pin_speaker.captured** (assignment, L9859–L9859)
  - Signature: `captured`
- **MisoraApp._on_toggle_pin_speaker.captured** (assignment, L9861–L9861)
  - Signature: `captured`
- **MisoraApp._on_toggle_pin_speaker.captured** (assignment, L9863–L9863)
  - Signature: `captured`
- **MisoraApp._on_toggle_pin_speaker.t** (assignment, L9866–L9866)
  - Signature: `t`
- **MisoraApp._on_toggle_pin_speaker.disp** (assignment, L9869–L9869)
  - Signature: `disp`
- **MisoraApp.on_select_whole_story** (function, L9872–L9891)
  - Signature: `def on_select_whole_story(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_selected_boxes`, `_update_select_all_boxes_ui`, `current_doc`, `show_toast`, `txt_continuous`, `txt_dialogue`, `var_continuous_view`, `var_select_box_mode`
- **MisoraApp.on_text_cut** (function, L9893–L9905)
  - Signature: `def on_text_cut(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._get_card_text_widget`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_commit_widget_edit`, `_current_edit_source`, `_get_card_text_widget`, `current_box_idx`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp.on_text_cut.target** (assignment, L9895–L9895)
  - Signature: `target`
- **MisoraApp.on_text_cut.target** (assignment, L9897–L9897)
  - Signature: `target`
- **MisoraApp.on_text_copy** (function, L9907–L9915)
  - Signature: `def on_text_copy(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_get_card_text_widget`, `current_box_idx`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp.on_text_copy.target** (assignment, L9909–L9909)
  - Signature: `target`
- **MisoraApp.on_text_copy.target** (assignment, L9911–L9911)
  - Signature: `target`
- **MisoraApp.on_text_paste** (function, L9917–L9928)
  - Signature: `def on_text_paste(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`, `MisoraApp._on_card_paste_caret`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_get_card_text_widget`, `_on_card_paste_caret`, `current_box_idx`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp.on_text_paste.target** (assignment, L9919–L9919)
  - Signature: `target`
- **MisoraApp.on_text_paste.idx** (assignment, L9920–L9920)
  - Signature: `idx`
- **MisoraApp.on_text_paste.target** (assignment, L9922–L9922)
  - Signature: `target`
- **MisoraApp.on_text_paste.res** (assignment, L9923–L9923)
  - Signature: `res`
- **MisoraApp._push_undo** (function, L9930–L9932)
  - Signature: `def _push_undo(self, label: str = "Edit") -> None:`
- **MisoraApp._mark_document_dirty** (function, L9938–L9950)
  - Signature: `def _mark_document_dirty(self, file_path: Optional[Union[str, Path]]) -> None:`
  - Calls: `Path`, `Path.resolve`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._poll_mtl_queue`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`
  - `self`/`cls` attributes referenced: `current_file_path`, `is_dirty`, `open_documents`
- **MisoraApp._mark_document_dirty.p** (assignment, L9946–L9946)
  - Signature: `p`
- **MisoraApp._build_window_title** (function, L9952–L9978)
  - Signature: `def _build_window_title(self) -> str:`
  - Calls: `_XuatDocSnapshot.get_metadata`
  - Called by: `MisoraApp._dirty_state_changed`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `current_file_path`, `is_dirty`
- **MisoraApp._build_window_title.base** (assignment, L9954–L9954)
  - Signature: `base`
- **MisoraApp._build_window_title.dirty_marker** (assignment, L9957–L9957)
  - Signature: `dirty_marker`
- **MisoraApp._build_window_title.file_name** (assignment, L9958–L9958)
  - Signature: `file_name`
- **MisoraApp._build_window_title.title** (assignment, L9959–L9959)
  - Signature: `title`
- **MisoraApp._build_window_title.doc** (assignment, L9960–L9960)
  - Signature: `doc`
- **MisoraApp._build_window_title.meta** (assignment, L9963–L9963)
  - Signature: `meta`
- **MisoraApp._build_window_title.meta** (assignment, L9965–L9965)
  - Signature: `meta`
- **MisoraApp._build_window_title.ep_title** (assignment, L9966–L9966)
  - Signature: `ep_title`
- **MisoraApp._build_window_title.ep_sub** (assignment, L9967–L9967)
  - Signature: `ep_sub`
- **MisoraApp._build_window_title.meta_str** (assignment, L9970–L9970)
  - Signature: `meta_str`
- **MisoraApp._build_window_title.meta_str** (assignment, L9972–L9972)
  - Signature: `meta_str`
- **MisoraApp._build_window_title.meta_str** (assignment, L9974–L9974)
  - Signature: `meta_str`
- **MisoraApp._build_window_title.meta_str** (assignment, L9976–L9976)
  - Signature: `meta_str`
- **MisoraApp._build_window_title.title** (assignment, L9977–L9977)
  - Signature: `title`
- **MisoraApp._dirty_state_changed** (function, L9980–L10002)
  - Signature: `def _dirty_state_changed(self) -> None:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._sync_edit_menu_states`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._poll_mtl_queue`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`, `MisoraApp.on_redo`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_save`, `MisoraApp.on_undo`, `MisoraApp.open_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_build_window_title`, `_refresh_opened_files_list`, `_sync_edit_menu_states`, `current_file_path`, `is_dirty`, `open_documents`, `title`
- **MisoraApp._dirty_state_changed.p** (assignment, L9990–L9990)
  - Signature: `p`
- **MisoraApp._record_saved_checkpoint** (function, L10004–L10026)
  - Signature: `def _record_saved_checkpoint(self, file_path: Optional[Union[str, Path]],                                    doc: Optional[Any], plain_text: str = "") -> None:`
  - Calls: `Path`, `Path.resolve`, `content.encode`, `doc.to_v2_text`, `getattr`, `hashlib.sha256`, `hashlib.sha256.hexdigest`, `self._saved_state_checkpoints.pop`, `self.logger.warning`, `str`
  - Called by: `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_document_entry`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `_saved_state_checkpoints`, `logger`
- **MisoraApp._record_saved_checkpoint.key** (assignment, L10014–L10014)
  - Signature: `key`
- **MisoraApp._record_saved_checkpoint.content** (assignment, L10017–L10017)
  - Signature: `content`
- **MisoraApp._record_saved_checkpoint.content** (assignment, L10019–L10019)
  - Signature: `content`
- **MisoraApp._evaluate_checkpoints_for_op** (function, L10028–L10123)
  - Signature: `def _evaluate_checkpoints_for_op(self, op: Any) -> None:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._norm_meta_path_key`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `_find_open_doc_key`, `_norm_meta_path_key`, `_saved_state_checkpoints`, `current_file_path`, `is_dirty`, `logger`, `open_documents`, `undo_journal`
- **MisoraApp._evaluate_checkpoints_for_op.touched** (assignment, L10035–L10035)
  - Signature: `touched`
- **MisoraApp._evaluate_checkpoints_for_op.fp** (assignment, L10037–L10037)
  - Signature: `fp`
- **MisoraApp._evaluate_checkpoints_for_op.fpath_str** (assignment, L10046–L10046)
  - Signature: `fpath_str`
- **MisoraApp._evaluate_checkpoints_for_op.key** (assignment, L10057–L10057)
  - Signature: `key`
- **MisoraApp._evaluate_checkpoints_for_op.entry** (assignment, L10058–L10058)
  - Signature: `entry`
- **MisoraApp._evaluate_checkpoints_for_op.open_k** (assignment, L10060–L10060)
  - Signature: `open_k`
- **MisoraApp._evaluate_checkpoints_for_op.entry** (assignment, L10062–L10062)
  - Signature: `entry`
- **MisoraApp._evaluate_checkpoints_for_op.key** (assignment, L10063–L10063)
  - Signature: `key`
- **MisoraApp._evaluate_checkpoints_for_op.saved_fp** (assignment, L10074–L10074)
  - Signature: `saved_fp`
- **MisoraApp._evaluate_checkpoints_for_op.journal** (assignment, L10078–L10078)
  - Signature: `journal`
- **MisoraApp._evaluate_checkpoints_for_op.j_state** (assignment, L10082–L10082)
  - Signature: `j_state`
- **MisoraApp._evaluate_checkpoints_for_op.has_history** (assignment, L10083–L10083)
  - Signature: `has_history`
- **MisoraApp._evaluate_checkpoints_for_op.is_clean** (assignment, L10084–L10084)
  - Signature: `is_clean`
- **MisoraApp._evaluate_checkpoints_for_op.doc** (assignment, L10098–L10098)
  - Signature: `doc`
- **MisoraApp._evaluate_checkpoints_for_op.live_content** (assignment, L10100–L10100)
  - Signature: `live_content`
- **MisoraApp._evaluate_checkpoints_for_op.live_content** (assignment, L10102–L10102)
  - Signature: `live_content`
- **MisoraApp._evaluate_checkpoints_for_op.live_fp** (assignment, L10103–L10103)
  - Signature: `live_fp`
- **MisoraApp._evaluate_checkpoints_for_op.is_clean** (assignment, L10109–L10109)
  - Signature: `is_clean`
- **MisoraApp._evaluate_checkpoints_for_op.is_clean** (assignment, L10120–L10120)
  - Signature: `is_clean`
- **MisoraApp._sync_clean_view_to_current_box** (function, L10125–L10166)
  - Signature: `def _sync_clean_view_to_current_box(self) -> None:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._on_card_paste_caret`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_new`, `MisoraApp.on_redo`, `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_insert_compiled_ngui_text`, `_speaker_ac_user_typed`, `_update_char_overflow_indicator`, `_update_dialogue_select_box_ui`, `_update_raw_view`, `btn_next`, `btn_prev`, `current_box_idx`, `current_doc`, `lbl_box_counter`, `lbl_segs_badge`, `lbl_voice_cue`, `speaker_var`, `txt_dialogue`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._sync_clean_view_to_current_box.total** (assignment, L10132–L10132)
  - Signature: `total`
- **MisoraApp._sync_clean_view_to_current_box.box** (assignment, L10134–L10134)
  - Signature: `box`
- **MisoraApp._sync_clean_view_to_current_box.can_prev** (assignment, L10161–L10161)
  - Signature: `can_prev`
- **MisoraApp._sync_modified_uids_from_indices** (function, L10168–L10178)
  - Signature: `def _sync_modified_uids_from_indices(self) -> None:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`
  - `self`/`cls` attributes referenced: `_modified_box_uids`, `current_doc`
- **MisoraApp._sync_modified_uids_from_indices.b_uid** (assignment, L10176–L10176)
  - Signature: `b_uid`
- **MisoraApp.on_box_new** (function, L10180–L10226)
  - Signature: `def on_box_new(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._render_continuous_view`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_pinned_speaker_name`, `_render_continuous_view`, `_sync_clean_view_to_current_box`, `_sync_modified_uids_from_indices`, `current_box_idx`, `current_doc`, `current_file_path`, `open_documents`, `show_toast`, `undo_journal`, `var_continuous_view`
- **MisoraApp.on_box_new.cur_sp** (assignment, L10189–L10189)
  - Signature: `cur_sp`
- **MisoraApp.on_box_new.cur_sp** (assignment, L10191–L10191)
  - Signature: `cur_sp`
- **MisoraApp.on_box_new.ins_idx** (assignment, L10192–L10192)
  - Signature: `ins_idx`
- **MisoraApp.on_box_new.new_snap** (assignment, L10193–L10198)
  - Signature: `new_snap`
- **MisoraApp.on_box_new.inserted_box** (assignment, L10199–L10199)
  - Signature: `inserted_box`
- **MisoraApp.on_box_new.new_uid** (assignment, L10200–L10200)
  - Signature: `new_uid`
- **MisoraApp.on_box_new.open_k** (assignment, L10206–L10206)
  - Signature: `open_k`
- **MisoraApp.on_box_copy** (function, L10228–L10283)
  - Signature: `def on_box_copy(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_cut`
  - `self`/`cls` attributes referenced: `_box_clipboard`, `_box_clipboard_jp_keys`, `_box_clipboard_text`, `_commit_widget_edit`, `current_box_idx`, `current_doc`, `lbl_status`, `safe_clipboard_set`, `set_status`, `show_toast`
- **MisoraApp.on_box_copy.sel_set** (assignment, L10234–L10234)
  - Signature: `sel_set`
- **MisoraApp.on_box_copy.box0_active** (assignment, L10235–L10235)
  - Signature: `box0_active`
- **MisoraApp.on_box_copy.copy_meta_only** (assignment, L10236–L10236)
  - Signature: `copy_meta_only`
- **MisoraApp.on_box_copy.targets** (assignment, L10238–L10238)
  - Signature: `targets`
- **MisoraApp.on_box_copy.targets** (assignment, L10240–L10240)
  - Signature: `targets`
- **MisoraApp.on_box_copy.targets** (assignment, L10242–L10242)
  - Signature: `targets`
- **MisoraApp.on_box_copy.targets** (assignment, L10243–L10243)
  - Signature: `targets`
- **MisoraApp.on_box_copy.meta_csif** (assignment, L10246–L10246)
  - Signature: `meta_csif`
- **MisoraApp.on_box_copy.include_meta** (assignment, L10261–L10261)
  - Signature: `include_meta`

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
- Previous: `MisoraApp._on_select_all_boxes` (L9781–L9792)
- Next: `MisoraApp.on_box_cut` (L10285–L10349)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 9770–9793
```text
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

```
### After — source lines 10285–10308
```text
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

        self._sync_modified_uids_from_indices()
        targets = unlocked_targets
        self._selected_boxes = set(targets)
        self.on_box_copy()
        orig_jp_map = getattr(self, "_original_jp_by_uid", None)
        deleted_uids = [_get_box_uid(self.current_doc.boxes[idx]) for idx in targets]
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
