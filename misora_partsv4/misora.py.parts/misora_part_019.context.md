# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `19` — original lines `8757:1` to `9297:3`
- Original byte range: `[ 401130, 429184 )`
- Exact source file: `misora_part_019_L8757-L9297.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `7377` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._update_views`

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
### `MisoraApp._update_views` (function, L8757–L8953)
```text
    def _update_views(self) -> None:
        """Update Game Display View (Page or Continuous, Raw or Compiled Preview) and Raw AST View."""
        self._update_empty_state_visibility()
        self._sync_preview_toggle_availability()
        self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        if hasattr(self, "_sync_raw_edit_buttons"):
            self._sync_raw_edit_buttons()
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._update_views** (function, L8757–L8953)
  - Signature: `def _update_views(self) -> None:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._clear_card_registry`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._focus_continuous_box`, `MisoraApp._hide_dialogue_preview_and_restore_editor`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._highlight_secret_whitespace`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._is_widget_packed`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._render_continuous_view`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._sync_raw_edit_buttons`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_empty_state_visibility`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp._update_select_all_boxes_ui`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._poll_mtl_queue`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._select_result_index`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`, `MisoraApp.on_redo`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_toggle_lock_current_box`, `MisoraApp.on_undo`, `MisoraApp.open_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_clear_card_registry`, `_clear_hidden_box0_widgets`, `_focus_continuous_box`, `_hide_dialogue_preview_and_restore_editor`, `_highlight_continuous_matches`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_highlight_secret_whitespace`, `_insert_compiled_ngui_text`, `_is_widget_packed`, `_locked_boxes`, `_plain_text_content`, `_refresh_mtl_drawer_box`, `_refresh_quick_edit_pane`, `_render_continuous_view`, `_render_dialogue_preview_frame`, `_speaker_ac_user_typed`, `_sync_gd_scroll_bounds`, `_sync_preview_toggle_availability`, `_sync_raw_edit_buttons`, `_translator_dialog`, `_update_box0_char_counter`, `_update_char_overflow_indicator`, `_update_dialogue_select_box_ui`, `_update_empty_state_visibility`, `_update_gutter_clean`, `_update_raw_view`, `_update_select_all_boxes_ui`, `btn_lock_box`, `btn_next`, `btn_prev`, `btn_speaker_dropdown`, `clean_editor_row`, `current_box_idx`, `current_doc`, `current_file_path`, `dialogue_preview_canvas`, `entry_speaker`, `gd_canvas`, `gd_inner`, `is_box0_active`, `lbl_box_counter`, `lbl_segs_badge`, `lbl_voice_cue`, `panel_box0_metadata`, `ruler_clean`, `speaker_var`, `theme`, `txt_box0_summary`
- **MisoraApp._update_views.compiled** (assignment, L8765–L8765)
  - Signature: `compiled`
- **MisoraApp._update_views.total_boxes** (assignment, L8837–L8837)
  - Signature: `total_boxes`
- **MisoraApp._update_views.meta** (assignment, L8863–L8863)
  - Signature: `meta`
- **MisoraApp._update_views.total_boxes** (assignment, L8892–L8892)
  - Signature: `total_boxes`
- **MisoraApp._update_views.box** (assignment, L8894–L8894)
  - Signature: `box`
- **MisoraApp._update_views.is_locked** (assignment, L8909–L8909)
  - Signature: `is_locked`
- **MisoraApp._update_views.lock_bg** (assignment, L8910–L8910)
  - Signature: `lock_bg`
- **MisoraApp._update_views.lock_fg** (assignment, L8911–L8911)
  - Signature: `lock_fg`
- **MisoraApp._update_views.can_prev** (assignment, L8922–L8922)
  - Signature: `can_prev`
- **MisoraApp._update_raw_view** (function, L8955–L8991)
  - Signature: `def _update_raw_view(self) -> None:`
  - Calls: `active_rec_indices.add`, `enumerate`, `getattr`, `join`, `len`, `raw_lines.append`, `self.txt_raw.config`, `self.txt_raw.delete`, `self.txt_raw.insert`, `self.txt_raw.see`, `set`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_focus_in`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `MisoraApp.on_toggle_lock_current_box`
  - `self`/`cls` attributes referenced: `current_box_idx`, `current_doc`, `txt_raw`
- **MisoraApp._update_raw_view.active_rec_indices** (assignment, L8965–L8965)
  - Signature: `active_rec_indices`
- **MisoraApp._update_raw_view.active_box** (assignment, L8973–L8973)
  - Signature: `active_box`
- **MisoraApp._update_raw_view.active_uids** (assignment, L8974–L8974)
  - Signature: `active_uids`
- **MisoraApp._update_raw_view.active_rec_indices** (assignment, L8975–L8975)
  - Signature: `active_rec_indices`
- **MisoraApp._update_raw_view.raw_lines** (assignment, L8977–L8977)
  - Signature: `raw_lines`
- **MisoraApp._update_raw_view.first_active_line** (assignment, L8978–L8978)
  - Signature: `first_active_line`
- **MisoraApp._update_raw_view.args_str** (assignment, L8980–L8980)
  - Signature: `args_str`
- **MisoraApp._update_raw_view.is_active** (assignment, L8981–L8981)
  - Signature: `is_active`
- **MisoraApp._update_raw_view.first_active_line** (assignment, L8983–L8983)
  - Signature: `first_active_line`
- **MisoraApp._update_raw_view.marker** (assignment, L8984–L8984)
  - Signature: `marker`
- **MisoraApp._sync_raw_edit_buttons** (function, L8993–L9015)
  - Signature: `def _sync_raw_edit_buttons(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.btn_apply_raw.pack`, `self.btn_apply_raw.pack_forget`, `self.btn_apply_raw.winfo_exists`, `self.btn_apply_raw.winfo_manager`, `self.btn_cancel_raw.pack`, `self.btn_cancel_raw.pack_forget`, `self.btn_cancel_raw.winfo_exists`, `self.btn_cancel_raw.winfo_manager`, `self.btn_edit_raw.config`, `self.btn_edit_raw.pack`, `self.btn_edit_raw.pack_forget`, `self.btn_edit_raw.winfo_exists`, `self.btn_edit_raw.winfo_manager`
  - Called by: `MisoraApp._exit_raw_edit_mode`, `MisoraApp._update_views`, `MisoraApp.on_enter_raw_edit_mode`
  - `self`/`cls` attributes referenced: `btn_apply_raw`, `btn_cancel_raw`, `btn_edit_raw`, `current_doc`
- **MisoraApp._sync_raw_edit_buttons.in_edit** (assignment, L8995–L8995)
  - Signature: `in_edit`
- **MisoraApp._sync_raw_edit_buttons.has_doc** (assignment, L8996–L8996)
  - Signature: `has_doc`
- **MisoraApp._exit_raw_edit_mode** (function, L9017–L9025)
  - Signature: `def _exit_raw_edit_mode(self, refresh: bool = True) -> None:`
  - Calls: `MisoraApp._sync_raw_edit_buttons`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._switch_bottom_tab`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_cancel_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_raw_edit_mode`, `_sync_raw_edit_buttons`, `_update_raw_view`, `txt_raw`
- **MisoraApp.on_enter_raw_edit_mode** (function, L9027–L9041)
  - Signature: `def on_enter_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._flush_active_widget`, `MisoraApp._sync_raw_edit_buttons`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_flush_active_widget`, `_raw_edit_mode`, `_sync_raw_edit_buttons`, `current_doc`, `lbl_status`, `show_toast`, `txt_raw`
- **MisoraApp.on_cancel_raw_edit_mode** (function, L9043–L9047)
  - Signature: `def on_cancel_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._exit_raw_edit_mode`
  - `self`/`cls` attributes referenced: `_exit_raw_edit_mode`, `lbl_status`
- **MisoraApp._parse_and_validate_raw_v2** (function, L9049–L9127)
  - Signature: `@staticmethod      def _parse_and_validate_raw_v2(v2_text: str) -> StoryDocument:`
  - Calls: `StoryDocument.from_binary`, `StoryDocument.from_v2_text`, `ValueError`, `_ast_unescape_arg`, `candidate.to_binary`, `cid_str.isdigit`, `enumerate`, `header.split`, `header.startswith`, `int`, `isinstance`, `l.rstrip`, `l.startswith`, `l.strip`, `len`, `lines.pop`, `startswith`, `strip`, `v2_text.splitlines`, `v2_text.strip`, `zip`
  - Called by: `MisoraApp.on_apply_raw_commands`
- **MisoraApp._parse_and_validate_raw_v2.lines** (assignment, L9055–L9055)
  - Signature: `lines`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9061–L9061)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.has_record_blocks** (assignment, L9062–L9062)
  - Signature: `has_record_blocks`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9065–L9065)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.has_record_blocks** (assignment, L9068–L9068)
  - Signature: `has_record_blocks`
- **MisoraApp._parse_and_validate_raw_v2.header** (assignment, L9069–L9069)
  - Signature: `header`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9070–L9070)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.cid** (assignment, L9076–L9076)
  - Signature: `cid`
- **MisoraApp._parse_and_validate_raw_v2.cid_str** (assignment, L9080–L9080)
  - Signature: `cid_str`
- **MisoraApp._parse_and_validate_raw_v2.cid** (assignment, L9083–L9083)
  - Signature: `cid`
- **MisoraApp._parse_and_validate_raw_v2.l** (assignment, L9091–L9091)
  - Signature: `l`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9092–L9092)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.candidate** (assignment, L9103–L9103)
  - Signature: `candidate`
- **MisoraApp._parse_and_validate_raw_v2.binary_bytes** (assignment, L9111–L9111)
  - Signature: `binary_bytes`
- **MisoraApp._parse_and_validate_raw_v2.roundtrip** (assignment, L9112–L9112)
  - Signature: `roundtrip`
- **MisoraApp._parse_and_validate_raw_v2.expected_args** (assignment, L9122–L9122)
  - Signature: `expected_args`
- **MisoraApp._remap_locks_and_jp_keys** (function, L9129–L9296)
  - Signature: `def _remap_locks_and_jp_keys(          self,          stable_locks: List[Tuple[int, str]],          old_jp_by_ordinal: Dict[int, Optional[str]],          old_clean_by_ordinal: Dict[int, str],          old_boxes: Optional[List[Any]] = None,          old_locked_uids: Optional[Set[int]] = None...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._find_open_doc_key`, `MisoraApp._remap_locks_and_jp_keys._box_shell`, `MisoraApp._resync_box_indices_from_uids`, `_get_box_uid`, `restore_stable_locks`
  - Called by: `MisoraApp.on_apply_raw_commands`
  - `self`/`cls` attributes referenced: `_box_structural_signature`, `_find_open_doc_key`, `_locked_box_uids`, `_modified_box_uids`, `_original_jp_by_uid`, `_resync_box_indices_from_uids`, `current_doc`, `current_file_path`, `logger`, `open_documents`, `sync_manager`
- **MisoraApp._remap_locks_and_jp_keys.new_jp_by_uid** (assignment, L9138–L9138)
  - Signature: `new_jp_by_uid`
- **MisoraApp._remap_locks_and_jp_keys.new_boxes** (assignment, L9139–L9139)
  - Signature: `new_boxes`
- **MisoraApp._remap_locks_and_jp_keys.prev_boxes** (assignment, L9140–L9140)
  - Signature: `prev_boxes`
- **MisoraApp._remap_locks_and_jp_keys.verified_old_to_new** (assignment, L9141–L9141)
  - Signature: `verified_old_to_new`
- **MisoraApp._remap_locks_and_jp_keys.matched_old** (assignment, L9144–L9144)
  - Signature: `matched_old`
- **MisoraApp._remap_locks_and_jp_keys.handled_new** (assignment, L9145–L9145)
  - Signature: `handled_new`
- **MisoraApp._remap_locks_and_jp_keys.old_buckets** (assignment, L9148–L9148)
  - Signature: `old_buckets`
- **MisoraApp._remap_locks_and_jp_keys.sig** (assignment, L9150–L9150)
  - Signature: `sig`
- **MisoraApp._remap_locks_and_jp_keys.new_buckets** (assignment, L9153–L9153)
  - Signature: `new_buckets`
- **MisoraApp._remap_locks_and_jp_keys.sig** (assignment, L9155–L9155)
  - Signature: `sig`
- **MisoraApp._remap_locks_and_jp_keys.old_idxs** (assignment, L9160–L9160)
  - Signature: `old_idxs`
- **MisoraApp._remap_locks_and_jp_keys.oi** (assignment, L9164–L9164)
  - Signature: `oi`
- **MisoraApp._remap_locks_and_jp_keys.ni** (assignment, L9165–L9165)
  - Signature: `ni`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9169–L9169)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9170–L9170)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.vo_old** (assignment, L9174–L9174)
  - Signature: `vo_old`
- **MisoraApp._remap_locks_and_jp_keys.vo_new** (assignment, L9175–L9175)
  - Signature: `vo_new`
- **MisoraApp._remap_locks_and_jp_keys.rem_old** (assignment, L9180–L9180)
  - Signature: `rem_old`
- **MisoraApp._remap_locks_and_jp_keys.rem_new** (assignment, L9181–L9181)
  - Signature: `rem_new`
- **MisoraApp._remap_locks_and_jp_keys.vc** (assignment, L9183–L9183)
  - Signature: `vc`
- **MisoraApp._remap_locks_and_jp_keys.o_cand** (assignment, L9184–L9184)
  - Signature: `o_cand`
- **MisoraApp._remap_locks_and_jp_keys.n_cand** (assignment, L9185–L9185)
  - Signature: `n_cand`
- **MisoraApp._remap_locks_and_jp_keys.oi** (assignment, L9187–L9187)
  - Signature: `oi`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9191–L9191)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9192–L9192)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.cand_jps** (assignment, L9201–L9201)
  - Signature: `cand_jps`
- **MisoraApp._remap_locks_and_jp_keys.only_jp** (assignment, L9203–L9203)
  - Signature: `only_jp`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9205–L9205)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys._box_shell** (function, L9219–L9221)
  - Signature: `def _box_shell(b: Any) -> Tuple[str, str, int, Tuple[int, ...]]:`
  - Calls: `self._box_structural_signature`
  - Called by: `MisoraApp._remap_locks_and_jp_keys`
  - `self`/`cls` attributes referenced: `_box_structural_signature`
- **MisoraApp._remap_locks_and_jp_keys._box_shell.s** (assignment, L9220–L9220)
  - Signature: `s`
- **MisoraApp._remap_locks_and_jp_keys.prev_voice_cues** (assignment, L9223–L9227)
  - Signature: `prev_voice_cues`
- **MisoraApp._remap_locks_and_jp_keys.ob** (assignment, L9231–L9231)
  - Signature: `ob`
- **MisoraApp._remap_locks_and_jp_keys.old_vc** (assignment, L9233–L9233)
  - Signature: `old_vc`
- **MisoraApp._remap_locks_and_jp_keys.new_vc** (assignment, L9234–L9234)
  - Signature: `new_vc`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9243–L9243)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9244–L9244)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9249–L9249)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9253–L9253)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.new_locked_uids** (assignment, L9258–L9258)
  - Signature: `new_locked_uids`
- **MisoraApp._remap_locks_and_jp_keys.o_uid** (assignment, L9260–L9260)
  - Signature: `o_uid`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9261–L9261)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.old_mod_uids** (assignment, L9270–L9270)
  - Signature: `old_mod_uids`
- **MisoraApp._remap_locks_and_jp_keys.new_box_uids** (assignment, L9271–L9271)
  - Signature: `new_box_uids`
- **MisoraApp._remap_locks_and_jp_keys.new_mod_uids** (assignment, L9272–L9272)
  - Signature: `new_mod_uids`
- **MisoraApp._remap_locks_and_jp_keys.o_uid** (assignment, L9275–L9275)
  - Signature: `o_uid`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9276–L9276)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.open_k** (assignment, L9287–L9291)
  - Signature: `open_k`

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
- Previous: `MisoraApp._update_empty_state_visibility.is_cont` (L8745–L8745)
- Next: `MisoraApp.on_apply_raw_commands` (L9298–L9401)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 8733–8756
```text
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
### After — source lines 9298–9321
```text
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
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
