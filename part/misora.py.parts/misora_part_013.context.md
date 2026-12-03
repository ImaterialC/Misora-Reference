# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `13` — original lines `8710:1` to `9451:3`
- Original byte range: `[ 398110, 436970 )`
- Exact source file: `misora_part_013_L8710-L9451.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10270` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._update_empty_state_visibility`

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
### `MisoraApp._update_empty_state_visibility` (function, L8710–L8733)
```text
    def _update_empty_state_visibility(self) -> None:
        """Show centered empty-state frame when 0 documents are open; pack only active view when >=1."""
        has_docs = bool(self.open_documents) or bool(self.current_doc) or bool(self.current_file_path)
        if not has_docs:
            if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() == "pack":
                self.gd_scroll_wrap.pack_forget()
            if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() == "pack":
                self.continuous_wrap.pack_forget()
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._update_empty_state_visibility** (function, L8710–L8733)
  - Signature: `def _update_empty_state_visibility(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.continuous_wrap.pack`, `self.continuous_wrap.pack_forget`, `self.continuous_wrap.winfo_manager`, `self.empty_state_frame.pack`, `self.empty_state_frame.pack_forget`, `self.empty_state_frame.winfo_manager`, `self.gd_scroll_wrap.pack`, `self.gd_scroll_wrap.pack_forget`, `self.gd_scroll_wrap.winfo_manager`, `self.var_continuous_view.get`
  - Called by: `MisoraApp.__init__`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `continuous_wrap`, `current_doc`, `current_file_path`, `empty_state_frame`, `gd_scroll_wrap`, `open_documents`, `var_continuous_view`
- **MisoraApp._update_empty_state_visibility.has_docs** (assignment, L8712–L8712)
  - Signature: `has_docs`
- **MisoraApp._update_empty_state_visibility.is_cont** (assignment, L8723–L8723)
  - Signature: `is_cont`
- **MisoraApp._update_views** (function, L8735–L8931)
  - Signature: `def _update_views(self) -> None:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._clear_card_registry`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._focus_continuous_box`, `MisoraApp._hide_dialogue_preview_and_restore_editor`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._highlight_secret_whitespace`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._is_widget_packed`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._render_continuous_view`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._sync_raw_edit_buttons`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_empty_state_visibility`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp._update_select_all_boxes_ui`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._poll_mtl_queue`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._select_result_index`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`, `MisoraApp.on_redo`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_toggle_lock_current_box`, `MisoraApp.on_undo`, `MisoraApp.open_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_clear_card_registry`, `_clear_hidden_box0_widgets`, `_focus_continuous_box`, `_hide_dialogue_preview_and_restore_editor`, `_highlight_continuous_matches`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_highlight_secret_whitespace`, `_insert_compiled_ngui_text`, `_is_widget_packed`, `_locked_boxes`, `_plain_text_content`, `_refresh_mtl_drawer_box`, `_refresh_quick_edit_pane`, `_render_continuous_view`, `_render_dialogue_preview_frame`, `_speaker_ac_user_typed`, `_sync_gd_scroll_bounds`, `_sync_preview_toggle_availability`, `_sync_raw_edit_buttons`, `_translator_dialog`, `_update_box0_char_counter`, `_update_char_overflow_indicator`, `_update_dialogue_select_box_ui`, `_update_empty_state_visibility`, `_update_gutter_clean`, `_update_raw_view`, `_update_select_all_boxes_ui`, `btn_lock_box`, `btn_next`, `btn_prev`, `btn_speaker_dropdown`, `clean_editor_row`, `current_box_idx`, `current_doc`, `current_file_path`, `dialogue_preview_canvas`, `entry_speaker`, `gd_canvas`, `gd_inner`, `is_box0_active`, `lbl_box_counter`, `lbl_segs_badge`, `lbl_voice_cue`, `panel_box0_metadata`, `ruler_clean`, `speaker_var`, `theme`, `txt_box0_summary`
- **MisoraApp._update_views.compiled** (assignment, L8743–L8743)
  - Signature: `compiled`
- **MisoraApp._update_views.total_boxes** (assignment, L8815–L8815)
  - Signature: `total_boxes`
- **MisoraApp._update_views.meta** (assignment, L8841–L8841)
  - Signature: `meta`
- **MisoraApp._update_views.total_boxes** (assignment, L8870–L8870)
  - Signature: `total_boxes`
- **MisoraApp._update_views.box** (assignment, L8872–L8872)
  - Signature: `box`
- **MisoraApp._update_views.is_locked** (assignment, L8887–L8887)
  - Signature: `is_locked`
- **MisoraApp._update_views.lock_bg** (assignment, L8888–L8888)
  - Signature: `lock_bg`
- **MisoraApp._update_views.lock_fg** (assignment, L8889–L8889)
  - Signature: `lock_fg`
- **MisoraApp._update_views.can_prev** (assignment, L8900–L8900)
  - Signature: `can_prev`
- **MisoraApp._update_raw_view** (function, L8933–L8969)
  - Signature: `def _update_raw_view(self) -> None:`
  - Calls: `active_rec_indices.add`, `enumerate`, `getattr`, `join`, `len`, `raw_lines.append`, `self.txt_raw.config`, `self.txt_raw.delete`, `self.txt_raw.insert`, `self.txt_raw.see`, `set`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_focus_in`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `MisoraApp.on_toggle_lock_current_box`
  - `self`/`cls` attributes referenced: `current_box_idx`, `current_doc`, `txt_raw`
- **MisoraApp._update_raw_view.active_rec_indices** (assignment, L8943–L8943)
  - Signature: `active_rec_indices`
- **MisoraApp._update_raw_view.active_box** (assignment, L8951–L8951)
  - Signature: `active_box`
- **MisoraApp._update_raw_view.active_uids** (assignment, L8952–L8952)
  - Signature: `active_uids`
- **MisoraApp._update_raw_view.active_rec_indices** (assignment, L8953–L8953)
  - Signature: `active_rec_indices`
- **MisoraApp._update_raw_view.raw_lines** (assignment, L8955–L8955)
  - Signature: `raw_lines`
- **MisoraApp._update_raw_view.first_active_line** (assignment, L8956–L8956)
  - Signature: `first_active_line`
- **MisoraApp._update_raw_view.args_str** (assignment, L8958–L8958)
  - Signature: `args_str`
- **MisoraApp._update_raw_view.is_active** (assignment, L8959–L8959)
  - Signature: `is_active`
- **MisoraApp._update_raw_view.first_active_line** (assignment, L8961–L8961)
  - Signature: `first_active_line`
- **MisoraApp._update_raw_view.marker** (assignment, L8962–L8962)
  - Signature: `marker`
- **MisoraApp._sync_raw_edit_buttons** (function, L8971–L8993)
  - Signature: `def _sync_raw_edit_buttons(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.btn_apply_raw.pack`, `self.btn_apply_raw.pack_forget`, `self.btn_apply_raw.winfo_exists`, `self.btn_apply_raw.winfo_manager`, `self.btn_cancel_raw.pack`, `self.btn_cancel_raw.pack_forget`, `self.btn_cancel_raw.winfo_exists`, `self.btn_cancel_raw.winfo_manager`, `self.btn_edit_raw.config`, `self.btn_edit_raw.pack`, `self.btn_edit_raw.pack_forget`, `self.btn_edit_raw.winfo_exists`, `self.btn_edit_raw.winfo_manager`
  - Called by: `MisoraApp._exit_raw_edit_mode`, `MisoraApp._update_views`, `MisoraApp.on_enter_raw_edit_mode`
  - `self`/`cls` attributes referenced: `btn_apply_raw`, `btn_cancel_raw`, `btn_edit_raw`, `current_doc`
- **MisoraApp._sync_raw_edit_buttons.in_edit** (assignment, L8973–L8973)
  - Signature: `in_edit`
- **MisoraApp._sync_raw_edit_buttons.has_doc** (assignment, L8974–L8974)
  - Signature: `has_doc`
- **MisoraApp._exit_raw_edit_mode** (function, L8995–L9003)
  - Signature: `def _exit_raw_edit_mode(self, refresh: bool = True) -> None:`
  - Calls: `MisoraApp._sync_raw_edit_buttons`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._switch_bottom_tab`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_cancel_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_raw_edit_mode`, `_sync_raw_edit_buttons`, `_update_raw_view`, `txt_raw`
- **MisoraApp.on_enter_raw_edit_mode** (function, L9005–L9019)
  - Signature: `def on_enter_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._flush_active_widget`, `MisoraApp._sync_raw_edit_buttons`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_flush_active_widget`, `_raw_edit_mode`, `_sync_raw_edit_buttons`, `current_doc`, `lbl_status`, `show_toast`, `txt_raw`
- **MisoraApp.on_cancel_raw_edit_mode** (function, L9021–L9025)
  - Signature: `def on_cancel_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._exit_raw_edit_mode`
  - `self`/`cls` attributes referenced: `_exit_raw_edit_mode`, `lbl_status`
- **MisoraApp._parse_and_validate_raw_v2** (function, L9027–L9105)
  - Signature: `@staticmethod      def _parse_and_validate_raw_v2(v2_text: str) -> StoryDocument:`
  - Calls: `StoryDocument.from_binary`, `StoryDocument.from_v2_text`, `ValueError`, `_ast_unescape_arg`, `candidate.to_binary`, `cid_str.isdigit`, `enumerate`, `header.split`, `header.startswith`, `int`, `isinstance`, `l.rstrip`, `l.startswith`, `l.strip`, `len`, `lines.pop`, `startswith`, `strip`, `v2_text.splitlines`, `v2_text.strip`, `zip`
  - Called by: `MisoraApp.on_apply_raw_commands`
- **MisoraApp._parse_and_validate_raw_v2.lines** (assignment, L9033–L9033)
  - Signature: `lines`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9039–L9039)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.has_record_blocks** (assignment, L9040–L9040)
  - Signature: `has_record_blocks`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9043–L9043)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.has_record_blocks** (assignment, L9046–L9046)
  - Signature: `has_record_blocks`
- **MisoraApp._parse_and_validate_raw_v2.header** (assignment, L9047–L9047)
  - Signature: `header`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9048–L9048)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.cid** (assignment, L9054–L9054)
  - Signature: `cid`
- **MisoraApp._parse_and_validate_raw_v2.cid_str** (assignment, L9058–L9058)
  - Signature: `cid_str`
- **MisoraApp._parse_and_validate_raw_v2.cid** (assignment, L9061–L9061)
  - Signature: `cid`
- **MisoraApp._parse_and_validate_raw_v2.l** (assignment, L9069–L9069)
  - Signature: `l`
- **MisoraApp._parse_and_validate_raw_v2.i** (assignment, L9070–L9070)
  - Signature: `i`
- **MisoraApp._parse_and_validate_raw_v2.candidate** (assignment, L9081–L9081)
  - Signature: `candidate`
- **MisoraApp._parse_and_validate_raw_v2.binary_bytes** (assignment, L9089–L9089)
  - Signature: `binary_bytes`
- **MisoraApp._parse_and_validate_raw_v2.roundtrip** (assignment, L9090–L9090)
  - Signature: `roundtrip`
- **MisoraApp._parse_and_validate_raw_v2.expected_args** (assignment, L9100–L9100)
  - Signature: `expected_args`
- **MisoraApp._remap_locks_and_jp_keys** (function, L9107–L9274)
  - Signature: `def _remap_locks_and_jp_keys(          self,          stable_locks: List[Tuple[int, str]],          old_jp_by_ordinal: Dict[int, Optional[str]],          old_clean_by_ordinal: Dict[int, str],          old_boxes: Optional[List[Any]] = None,          old_locked_uids: Optional[Set[int]] = None...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._find_open_doc_key`, `MisoraApp._remap_locks_and_jp_keys._box_shell`, `MisoraApp._resync_box_indices_from_uids`, `_get_box_uid`, `restore_stable_locks`
  - Called by: `MisoraApp.on_apply_raw_commands`
  - `self`/`cls` attributes referenced: `_box_structural_signature`, `_find_open_doc_key`, `_locked_box_uids`, `_modified_box_uids`, `_original_jp_by_uid`, `_resync_box_indices_from_uids`, `current_doc`, `current_file_path`, `logger`, `open_documents`, `sync_manager`
- **MisoraApp._remap_locks_and_jp_keys.new_jp_by_uid** (assignment, L9116–L9116)
  - Signature: `new_jp_by_uid`
- **MisoraApp._remap_locks_and_jp_keys.new_boxes** (assignment, L9117–L9117)
  - Signature: `new_boxes`
- **MisoraApp._remap_locks_and_jp_keys.prev_boxes** (assignment, L9118–L9118)
  - Signature: `prev_boxes`
- **MisoraApp._remap_locks_and_jp_keys.verified_old_to_new** (assignment, L9119–L9119)
  - Signature: `verified_old_to_new`
- **MisoraApp._remap_locks_and_jp_keys.matched_old** (assignment, L9122–L9122)
  - Signature: `matched_old`
- **MisoraApp._remap_locks_and_jp_keys.handled_new** (assignment, L9123–L9123)
  - Signature: `handled_new`
- **MisoraApp._remap_locks_and_jp_keys.old_buckets** (assignment, L9126–L9126)
  - Signature: `old_buckets`
- **MisoraApp._remap_locks_and_jp_keys.sig** (assignment, L9128–L9128)
  - Signature: `sig`
- **MisoraApp._remap_locks_and_jp_keys.new_buckets** (assignment, L9131–L9131)
  - Signature: `new_buckets`
- **MisoraApp._remap_locks_and_jp_keys.sig** (assignment, L9133–L9133)
  - Signature: `sig`
- **MisoraApp._remap_locks_and_jp_keys.old_idxs** (assignment, L9138–L9138)
  - Signature: `old_idxs`
- **MisoraApp._remap_locks_and_jp_keys.oi** (assignment, L9142–L9142)
  - Signature: `oi`
- **MisoraApp._remap_locks_and_jp_keys.ni** (assignment, L9143–L9143)
  - Signature: `ni`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9147–L9147)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9148–L9148)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.vo_old** (assignment, L9152–L9152)
  - Signature: `vo_old`
- **MisoraApp._remap_locks_and_jp_keys.vo_new** (assignment, L9153–L9153)
  - Signature: `vo_new`
- **MisoraApp._remap_locks_and_jp_keys.rem_old** (assignment, L9158–L9158)
  - Signature: `rem_old`
- **MisoraApp._remap_locks_and_jp_keys.rem_new** (assignment, L9159–L9159)
  - Signature: `rem_new`
- **MisoraApp._remap_locks_and_jp_keys.vc** (assignment, L9161–L9161)
  - Signature: `vc`
- **MisoraApp._remap_locks_and_jp_keys.o_cand** (assignment, L9162–L9162)
  - Signature: `o_cand`
- **MisoraApp._remap_locks_and_jp_keys.n_cand** (assignment, L9163–L9163)
  - Signature: `n_cand`
- **MisoraApp._remap_locks_and_jp_keys.oi** (assignment, L9165–L9165)
  - Signature: `oi`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9169–L9169)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9170–L9170)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.cand_jps** (assignment, L9179–L9179)
  - Signature: `cand_jps`
- **MisoraApp._remap_locks_and_jp_keys.only_jp** (assignment, L9181–L9181)
  - Signature: `only_jp`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9183–L9183)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys._box_shell** (function, L9197–L9199)
  - Signature: `def _box_shell(b: Any) -> Tuple[str, str, int, Tuple[int, ...]]:`
  - Calls: `self._box_structural_signature`
  - Called by: `MisoraApp._remap_locks_and_jp_keys`
  - `self`/`cls` attributes referenced: `_box_structural_signature`
- **MisoraApp._remap_locks_and_jp_keys._box_shell.s** (assignment, L9198–L9198)
  - Signature: `s`
- **MisoraApp._remap_locks_and_jp_keys.prev_voice_cues** (assignment, L9201–L9205)
  - Signature: `prev_voice_cues`
- **MisoraApp._remap_locks_and_jp_keys.ob** (assignment, L9209–L9209)
  - Signature: `ob`
- **MisoraApp._remap_locks_and_jp_keys.old_vc** (assignment, L9211–L9211)
  - Signature: `old_vc`
- **MisoraApp._remap_locks_and_jp_keys.new_vc** (assignment, L9212–L9212)
  - Signature: `new_vc`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9221–L9221)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9222–L9222)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9227–L9227)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.jp_val** (assignment, L9231–L9231)
  - Signature: `jp_val`
- **MisoraApp._remap_locks_and_jp_keys.new_locked_uids** (assignment, L9236–L9236)
  - Signature: `new_locked_uids`
- **MisoraApp._remap_locks_and_jp_keys.o_uid** (assignment, L9238–L9238)
  - Signature: `o_uid`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9239–L9239)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.old_mod_uids** (assignment, L9248–L9248)
  - Signature: `old_mod_uids`
- **MisoraApp._remap_locks_and_jp_keys.new_box_uids** (assignment, L9249–L9249)
  - Signature: `new_box_uids`
- **MisoraApp._remap_locks_and_jp_keys.new_mod_uids** (assignment, L9250–L9250)
  - Signature: `new_mod_uids`
- **MisoraApp._remap_locks_and_jp_keys.o_uid** (assignment, L9253–L9253)
  - Signature: `o_uid`
- **MisoraApp._remap_locks_and_jp_keys.n_uid** (assignment, L9254–L9254)
  - Signature: `n_uid`
- **MisoraApp._remap_locks_and_jp_keys.open_k** (assignment, L9265–L9269)
  - Signature: `open_k`
- **MisoraApp.on_apply_raw_commands** (function, L9276–L9379)
  - Signature: `def on_apply_raw_commands(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._parse_and_validate_raw_v2`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `_get_box_uid`, `get_document_stable_locks`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_exit_raw_edit_mode`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_parse_and_validate_raw_v2`, `_remap_locks_and_jp_keys`, `_sync_clean_view_to_current_box`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `lbl_status`, `logger`, `sync_manager`, `txt_raw`, `undo_journal`
- **MisoraApp.on_apply_raw_commands.confirmed** (assignment, L9281–L9286)
  - Signature: `confirmed`
- **MisoraApp.on_apply_raw_commands.raw_text** (assignment, L9290–L9290)
  - Signature: `raw_text`
- **MisoraApp.on_apply_raw_commands.candidate** (assignment, L9292–L9292)
  - Signature: `candidate`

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
- Previous: `MisoraApp.open_file.orig_m` (L8683–L8687)
- Next: `MisoraApp._on_card_text_edited` (L9452–L9527)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 8686–8709
```text
                    else {}
                )
                staged["cache"]["original_metadata"] = dict(orig_m)
                self._original_metadata_by_path[meta_key] = dict(orig_m)
            # Record a fresh saved-state checkpoint for newly loaded documents
            self._record_saved_checkpoint(file_path, staged.get("doc"), staged.get("plain_text", ""))

        if refresh_ui:
            self._update_views()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            self.lbl_status.config(text=staged["status"])

        if staged["kind"] == "bundle":
            self.logger.info(
                "File I/O",
                f"Opened bundle '{file_path}' (asset={staged['asset_name']}, boxes={len(doc.boxes)})",
            )
        elif staged["kind"] == "v2":
            self.logger.info("File I/O", f"Opened v2 script '{file_path}' (boxes={len(doc.boxes)})")
        elif staged["kind"] == "text":
            self.logger.info("File I/O", f"Opened plain text file '{file_path}' ({len(plain_text)} chars)")
        return True

```
### After — source lines 9452–9475
```text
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
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
