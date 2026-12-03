# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `12` — original lines `7907:1` to `8709:3`
- Original byte range: `[ 362620, 398110 )`
- Exact source file: `misora_part_012_L7907-L8709.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9675` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_misora_shortcut`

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
### `MisoraApp._on_misora_shortcut` (function, L7907–L8031)
```text
    def _on_misora_shortcut(self, event: tk.Event) -> Optional[str]:
        """Central shortcut dispatcher on the MisoraShortcuts bindtag (Rule 12)."""
        # 1. Skip if modal grab is active (unless it's self)
        current_grab = self.grab_current()
        if current_grab is not None and current_grab != self:
            return None

        # 2. Skip IME composition / dead keys / empty keysyms
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_misora_shortcut** (function, L7907–L8031)
  - Signature: `def _on_misora_shortcut(self, event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp._get_active_text_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._shortcut_wrap`, `MisoraApp.on_box_copy`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_import_script`, `MisoraApp.on_insert_playername`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_open_file`, `MisoraApp.on_open_translator_assistant`, `MisoraApp.on_paste_cross_box`, `MisoraApp.on_redo`, `MisoraApp.on_save`, `MisoraApp.on_save_project`, `MisoraApp.on_select_whole_story`, `MisoraApp.on_show_find`, `MisoraApp.on_show_replace`, `MisoraApp.on_toggle_lock_current_box`, `MisoraApp.on_undo`, `MisoraApp.safe_clipboard_get`
  - `self`/`cls` attributes referenced: `_get_active_text_widget`, `_handle_editor_csif_paste`, `_shortcut_wrap`, `grab_current`, `on_box_copy`, `on_box_cut`, `on_box_new`, `on_box_paste`, `on_copy_ai_prompt`, `on_copy_script`, `on_export_script`, `on_import_script`, `on_insert_playername`, `on_insert_ruby`, `on_open_file`, `on_open_translator_assistant`, `on_paste_cross_box`, `on_redo`, `on_save`, `on_save_project`, `on_select_whole_story`, `on_show_find`, `on_show_replace`, `on_toggle_lock_current_box`, `on_undo`, `safe_clipboard_get`
- **MisoraApp._on_misora_shortcut.current_grab** (assignment, L7910–L7910)
  - Signature: `current_grab`
- **MisoraApp._on_misora_shortcut.keysym** (assignment, L7915–L7915)
  - Signature: `keysym`
- **MisoraApp._on_misora_shortcut.key_lower** (assignment, L7919–L7919)
  - Signature: `key_lower`
- **MisoraApp._on_misora_shortcut.state** (assignment, L7920–L7920)
  - Signature: `state`
- **MisoraApp._on_misora_shortcut.is_shift** (assignment, L7928–L7928)
  - Signature: `is_shift`
- **MisoraApp._on_misora_shortcut.is_ctrl** (assignment, L7929–L7929)
  - Signature: `is_ctrl`
- **MisoraApp._on_misora_shortcut.is_alt** (assignment, L7930–L7930)
  - Signature: `is_alt`
- **MisoraApp._on_misora_shortcut.clip_text** (assignment, L7956–L7956)
  - Signature: `clip_text`
- **MisoraApp._on_misora_shortcut.w** (assignment, L7958–L7958)
  - Signature: `w`
- **MisoraApp._show_csif_paste_chooser** (function, L8033–L8172)
  - Signature: `def _show_csif_paste_chooser(self, clip_text: str) -> Optional[str]:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._handle_editor_csif_paste`
  - `self`/`cls` attributes referenced: `theme`, `wait_window`, `winfo_height`, `winfo_rootx`, `winfo_rooty`, `winfo_width`
- **MisoraApp._show_csif_paste_chooser.t** (assignment, L8035–L8035)
  - Signature: `t`
- **MisoraApp._show_csif_paste_chooser.dlg** (assignment, L8036–L8036)
  - Signature: `dlg`
- **MisoraApp._show_csif_paste_chooser.choice** (assignment, L8042–L8042)
  - Signature: `choice`
- **MisoraApp._show_csif_paste_chooser._choose** (function, L8044–L8050)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp._show_csif_paste_chooser.parsed** (assignment, L8052–L8052)
  - Signature: `parsed`
- **MisoraApp._show_csif_paste_chooser.block_count** (assignment, L8053–L8053)
  - Signature: `block_count`
- **MisoraApp._show_csif_paste_chooser.first_sp** (assignment, L8054–L8056)
  - Signature: `first_sp`
- **MisoraApp._show_csif_paste_chooser.first_sp** (assignment, L8058–L8058)
  - Signature: `first_sp`
- **MisoraApp._show_csif_paste_chooser.frame** (assignment, L8060–L8060)
  - Signature: `frame`
- **MisoraApp._show_csif_paste_chooser.lbl_hdr** (assignment, L8063–L8069)
  - Signature: `lbl_hdr`
- **MisoraApp._show_csif_paste_chooser.info_txt** (assignment, L8072–L8076)
  - Signature: `info_txt`
- **MisoraApp._show_csif_paste_chooser.lbl_info** (assignment, L8077–L8084)
  - Signature: `lbl_info`
- **MisoraApp._show_csif_paste_chooser.btn_box** (assignment, L8087–L8087)
  - Signature: `btn_box`
- **MisoraApp._show_csif_paste_chooser.btn_ins** (assignment, L8090–L8102)
  - Signature: `btn_ins`
- **MisoraApp._show_csif_paste_chooser.btn_rep** (assignment, L8105–L8117)
  - Signature: `btn_rep`
- **MisoraApp._show_csif_paste_chooser.btn_txt** (assignment, L8120–L8132)
  - Signature: `btn_txt`
- **MisoraApp._show_csif_paste_chooser.btn_cancel** (assignment, L8135–L8147)
  - Signature: `btn_cancel`
- **MisoraApp._show_csif_paste_chooser.pw** (assignment, L8155–L8155)
  - Signature: `pw`
- **MisoraApp._show_csif_paste_chooser.ph** (assignment, L8156–L8156)
  - Signature: `ph`
- **MisoraApp._show_csif_paste_chooser.px** (assignment, L8157–L8157)
  - Signature: `px`
- **MisoraApp._show_csif_paste_chooser.py** (assignment, L8158–L8158)
  - Signature: `py`
- **MisoraApp._show_csif_paste_chooser.dw** (assignment, L8159–L8159)
  - Signature: `dw`
- **MisoraApp._show_csif_paste_chooser.dh** (assignment, L8160–L8160)
  - Signature: `dh`
- **MisoraApp._handle_editor_csif_paste** (function, L8174–L8190)
  - Signature: `def _handle_editor_csif_paste(self, widget: tk.Widget, clip_text: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._show_csif_paste_chooser`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_show_csif_paste_chooser`, `on_box_paste`, `on_paste_cross_box`
- **MisoraApp._handle_editor_csif_paste.res** (assignment, L8176–L8176)
  - Signature: `res`
- **MisoraApp._handle_editor_csif_paste.sel** (assignment, L8184–L8184)
  - Signature: `sel`
- **MisoraApp._bind_shortcuts** (function, L8192–L8251)
  - Signature: `def _bind_shortcuts(self) -> None:`
  - Calls: `MisoraApp._install_shortcuts_bindtag`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_install_shortcuts_bindtag`, `_on_ctrl_f`, `_on_ctrl_h`, `_on_ctrl_shift_f`, `_on_misora_shortcut`, `bind`, `bind_all`, `bind_class`
- **MisoraApp._toggle_continuous_shortcut** (function, L8253–L8255)
  - Signature: `def _toggle_continuous_shortcut(self) -> None:`
  - Calls: `MisoraApp._on_toggle_continuous_view`
  - `self`/`cls` attributes referenced: `_on_toggle_continuous_view`, `var_continuous_view`
- **MisoraApp._on_ctrl_h** (function, L8257–L8260)
  - Signature: `def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_replace`
  - `self`/`cls` attributes referenced: `on_show_replace`
- **MisoraApp._on_ctrl_f** (function, L8262–L8265)
  - Signature: `def _on_ctrl_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find`
  - `self`/`cls` attributes referenced: `on_show_find`
- **MisoraApp._on_ctrl_shift_f** (function, L8267–L8270)
  - Signature: `def _on_ctrl_shift_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find_in_files`
  - `self`/`cls` attributes referenced: `on_show_find_in_files`
- **MisoraApp._clear_hidden_box0_widgets** (function, L8275–L8326)
  - Signature: `def _clear_hidden_box0_widgets(self) -> None:`
  - Calls: `MisoraApp._update_box0_char_counter`
  - Called by: `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `_update_box0_char_counter`, `focus_get`, `focus_set`, `var_box0_subtitle`, `var_box0_title`, `var_continuous_view`
- **MisoraApp._clear_hidden_box0_widgets.txt_sum** (assignment, L8287–L8287)
  - Signature: `txt_sum`
- **MisoraApp._clear_hidden_box0_widgets.box0_widgets** (assignment, L8298–L8305)
  - Signature: `box0_widgets`
- **MisoraApp._clear_hidden_box0_widgets.focused** (assignment, L8308–L8308)
  - Signature: `focused`
- **MisoraApp._clear_hidden_box0_widgets.focused** (assignment, L8310–L8310)
  - Signature: `focused`
- **MisoraApp._clear_hidden_box0_widgets.target_w** (assignment, L8312–L8312)
  - Signature: `target_w`
- **MisoraApp._clear_hidden_box0_widgets.dlg_w** (assignment, L8314–L8314)
  - Signature: `dlg_w`
- **MisoraApp._clear_hidden_box0_widgets.target_w** (assignment, L8317–L8317)
  - Signature: `target_w`
- **MisoraApp._clear_hidden_box0_widgets.target_w** (assignment, L8319–L8319)
  - Signature: `target_w`
- **MisoraApp._flush_active_widget** (function, L8328–L8372)
  - Signature: `def _flush_active_widget(self) -> bool:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_in_speaker_popup`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.on_enter_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_commit_widget_edit`, `_flush_quick_edit_session`, `_is_widget_in_speaker_popup`, `focus_get`, `logger`, `var_continuous_view`
- **MisoraApp._flush_active_widget.widget** (assignment, L8337–L8337)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.is_cont** (assignment, L8338–L8338)
  - Signature: `is_cont`
- **MisoraApp._flush_active_widget.cards** (assignment, L8339–L8339)
  - Signature: `cards`
- **MisoraApp._flush_active_widget.candidate** (assignment, L8343–L8343)
  - Signature: `candidate`
- **MisoraApp._flush_active_widget.widget** (assignment, L8345–L8345)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.candidate** (assignment, L8349–L8349)
  - Signature: `candidate`
- **MisoraApp._flush_active_widget.widget** (assignment, L8351–L8351)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.candidate** (assignment, L8353–L8353)
  - Signature: `candidate`
- **MisoraApp._flush_active_widget.widget** (assignment, L8355–L8355)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.focused** (assignment, L8366–L8366)
  - Signature: `focused`
- **MisoraApp._norm_meta_path_key** (function, L8374–L8382)
  - Signature: `@staticmethod      def _norm_meta_path_key(fp: Optional[Union[str, Path]]) -> str:`
  - Calls: `Path`, `Path.resolve`, `os.path.abspath`, `os.path.normcase`, `os.path.normpath`, `str`
  - Called by: `MisoraApp._ensure_delta_target_active`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._prune_document_caches`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_active_document_state`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.close_file`, `MisoraApp.open_file`
- **MisoraApp._extract_or_compute_bundle_fingerprint** (function, L8384–L8401)
  - Signature: `def _extract_or_compute_bundle_fingerprint(          self, doc: Any, file_path: Path      ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp.on_replace_all`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._extract_or_compute_bundle_fingerprint.stamped** (assignment, L8388–L8388)
  - Signature: `stamped`
- **MisoraApp._extract_or_compute_bundle_fingerprint.p** (assignment, L8392–L8392)
  - Signature: `p`
- **MisoraApp._refresh_entry_source_fingerprint** (function, L8403–L8421)
  - Signature: `def _refresh_entry_source_fingerprint(          self, entry: Optional[Dict[str, Any]], file_path: Path      ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._refresh_entry_source_fingerprint.fp** (assignment, L8407–L8407)
  - Signature: `fp`
- **MisoraApp._refresh_entry_source_fingerprint.p** (assignment, L8409–L8409)
  - Signature: `p`
- **MisoraApp._refresh_entry_source_fingerprint.fp** (assignment, L8411–L8411)
  - Signature: `fp`
- **MisoraApp._refresh_entry_source_fingerprint.fp** (assignment, L8418–L8418)
  - Signature: `fp`
- **MisoraApp.open_file** (function, L8423–L8708)
  - Signature: `def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._reset_speaker_pin`, `MisoraApp._save_active_document_state`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `_get_box_uid`
  - Called by: `MisoraApp._ensure_delta_target_active`, `MisoraApp._handle_dropped_paths`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_opened_files_click`, `MisoraApp._process_opened_folder`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._select_result_index`, `MisoraApp.close_file`, `MisoraApp.on_force_open_file`, `MisoraApp.on_open_file`, `MisoraApp.on_reload`, `MisoraApp.on_revert_box`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_build_window_title`, `_cancel_mtl_all_batch`, `_clear_hidden_box0_widgets`, `_dirty_state_changed`, `_exit_raw_edit_mode`, `_extract_or_compute_bundle_fingerprint`, `_find_open_doc_key`, `_flush_active_widget`, `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_norm_meta_path_key`, `_original_box_texts`, `_original_jp_by_uid`, `_original_metadata_by_path`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_reset_speaker_pin`, `_save_active_document_state`, `_selected_boxes`, `_sync_edit_menu_states`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_box0_active`, `is_bundle_file`, `is_dirty`, `last_opened_dir`, `lbl_status`, `logger`, `open_documents`, `recent_files`, `sync_manager`, `title`, `undo_journal`
- **MisoraApp.open_file.file_path** (assignment, L8425–L8425)
  - Signature: `file_path`
- **MisoraApp.open_file.staged** (assignment, L8431–L8431)
  - Signature: `staged`
- **MisoraApp.open_file.ext** (assignment, L8432–L8432)
  - Signature: `ext`
- **MisoraApp.open_file.cache_k** (assignment, L8436–L8440)
  - Signature: `cache_k`
- **MisoraApp.open_file.entry** (assignment, L8442–L8442)
  - Signature: `entry`
- **MisoraApp.open_file.staged** (assignment, L8443–L8453)
  - Signature: `staged`
- **MisoraApp.open_file.fp** (assignment, L8457–L8457)
  - Signature: `fp`
- **MisoraApp.open_file.staged** (assignment, L8458–L8482)
  - Signature: `staged`
- **MisoraApp.open_file.decoded** (assignment, L8489–L8489)
  - Signature: `decoded`
- **MisoraApp.open_file.content** (assignment, L8490–L8490)
  - Signature: `content`
- **MisoraApp.open_file.doc** (assignment, L8492–L8492)
  - Signature: `doc`
- **MisoraApp.open_file.staged** (assignment, L8493–L8514)
  - Signature: `staged`
- **MisoraApp.open_file.staged** (assignment, L8516–L8537)
  - Signature: `staged`
- **MisoraApp.open_file.doc** (assignment, L8553–L8553)
  - Signature: `doc`
- **MisoraApp.open_file.is_bundle** (assignment, L8554–L8554)
  - Signature: `is_bundle`
- **MisoraApp.open_file.plain_text** (assignment, L8555–L8555)
  - Signature: `plain_text`
- **MisoraApp.open_file.entry** (assignment, L8570–L8570)
  - Signature: `entry`
- **MisoraApp.open_file.raw_sel** (assignment, L8574–L8574)
  - Signature: `raw_sel`
- **MisoraApp.open_file.doc_len** (assignment, L8576–L8576)
  - Signature: `doc_len`
- **MisoraApp.open_file.has_meta** (assignment, L8577–L8577)
  - Signature: `has_meta`
- **MisoraApp.open_file.meta_key** (assignment, L8587–L8587)
  - Signature: `meta_key`
- **MisoraApp.open_file.orig_m** (assignment, L8589–L8589)
  - Signature: `orig_m`
- **MisoraApp.open_file.staged_cache** (assignment, L8604–L8604)
  - Signature: `staged_cache`
- **MisoraApp.open_file.prior_k** (assignment, L8617–L8621)
  - Signature: `prior_k`
- **MisoraApp.open_file.prior_entry** (assignment, L8623–L8623)
  - Signature: `prior_entry`
- **MisoraApp.open_file.prior_doc** (assignment, L8625–L8625)
  - Signature: `prior_doc`
- **MisoraApp.open_file.prior_jp_uids** (assignment, L8626–L8630)
  - Signature: `prior_jp_uids`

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
- Previous: `MisoraApp._install_shortcuts_bindtag.current_tags` (L7901–L7901)
- Next: `MisoraApp._update_empty_state_visibility` (L8710–L8733)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 7883–7906
```text
        """Return the card Text widget for box_idx if it exists, else txt_dialogue fallback (S4).

        Guards with winfo_exists() before returning the card widget to avoid stale references
        (STALE-CARD-REGISTRY / Rule 3 widget aliasing guard).
        """
        if hasattr(self, "_card_widgets") and box_idx in self._card_widgets:
            w = self._card_widgets[box_idx].get("txt")
            if w is not None:
                try:
                    if w.winfo_exists():
                        return w
                except Exception:
                    pass
        return self.txt_dialogue

    def _install_shortcuts_bindtag(self, widget: tk.Widget) -> None:
        """Install MisoraShortcuts as the FIRST bindtag on an editor widget (Rule 12)."""
        try:
            current_tags = list(widget.bindtags())
            if "MisoraShortcuts" not in current_tags:
                widget.bindtags(("MisoraShortcuts",) + tuple(current_tags))
        except Exception:
            pass

```
### After — source lines 8710–8733
```text
    def _update_empty_state_visibility(self) -> None:
        """Show centered empty-state frame when 0 documents are open; pack only active view when >=1."""
        has_docs = bool(self.open_documents) or bool(self.current_doc) or bool(self.current_file_path)
        if not has_docs:
            if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() == "pack":
                self.gd_scroll_wrap.pack_forget()
            if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() == "pack":
                self.continuous_wrap.pack_forget()
            if hasattr(self, "empty_state_frame") and self.empty_state_frame.winfo_manager() != "pack":
                self.empty_state_frame.pack(fill="both", expand=True, padx=4, pady=(0, 4))
        else:
            if hasattr(self, "empty_state_frame") and self.empty_state_frame.winfo_manager() == "pack":
                self.empty_state_frame.pack_forget()
            is_cont = bool(getattr(self, "var_continuous_view", None) and self.var_continuous_view.get())
            if is_cont:
                if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() == "pack":
                    self.gd_scroll_wrap.pack_forget()
                if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() != "pack":
                    self.continuous_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))
            else:
                if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() == "pack":
                    self.continuous_wrap.pack_forget()
                if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() != "pack":
                    self.gd_scroll_wrap.pack(fill="both", expand=True, padx=4, pady=(0, 4))
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
