# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `17` — original lines `11669:1` to `12408:3`
- Original byte range: `[ 543778, 578909 )`
- Exact source file: `misora_part_017_L11669-L12408.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9452` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._focus_continuous_box`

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
### `MisoraApp._focus_continuous_box` (function, L11669–L11728)
```text
    def _focus_continuous_box(
        self,
        box_idx: int,
        move_cursor: bool = True,
        char_offset: int = 0,
        explicit_span: Optional[Tuple[int, int]] = None
    ) -> None:
        """Scroll virtualized All Script to `box_idx`, highlight in-place, and sync metadata (Guardrail #3)."""
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._focus_continuous_box** (function, L11669–L11728)
  - Signature: `def _focus_continuous_box(          self,          box_idx: int,          move_cursor: bool = True,          char_offset: int = 0,          explicit_span: Optional[Tuple[int, int]] = None      ) -> None:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._select_result_index`, `MisoraApp._update_views`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `_as_scroll_y`, `_get_as_viewport_size`, `_layout_as_visible_cards`, `_refresh_quick_edit_pane`, `_set_as_active_card`, `_sync_header_controls_for_card`, `_update_char_overflow_indicator`, `_update_raw_view`, `current_box_idx`, `current_doc`, `is_box0_active`
- **MisoraApp._focus_continuous_box.total** (assignment, L11680–L11680)
  - Signature: `total`
- **MisoraApp._focus_continuous_box.old_idx** (assignment, L11681–L11681)
  - Signature: `old_idx`
- **MisoraApp._focus_continuous_box.target_idx** (assignment, L11684–L11684)
  - Signature: `target_idx`
- **MisoraApp._focus_continuous_box.target_idx** (assignment, L11688–L11688)
  - Signature: `target_idx`
- **MisoraApp._focus_continuous_box.as_slots** (assignment, L11691–L11691)
  - Signature: `as_slots`
- **MisoraApp._focus_continuous_box.as_offsets** (assignment, L11692–L11692)
  - Signature: `as_offsets`
- **MisoraApp._focus_continuous_box.as_heights** (assignment, L11693–L11693)
  - Signature: `as_heights`
- **MisoraApp._focus_continuous_box.slot_pos** (assignment, L11694–L11694)
  - Signature: `slot_pos`
- **MisoraApp._focus_continuous_box.s_top** (assignment, L11696–L11696)
  - Signature: `s_top`
- **MisoraApp._focus_continuous_box.s_h** (assignment, L11697–L11697)
  - Signature: `s_h`
- **MisoraApp._focus_continuous_box.total_h** (assignment, L11699–L11699)
  - Signature: `total_h`
- **MisoraApp._focus_continuous_box.cur_y** (assignment, L11700–L11700)
  - Signature: `cur_y`
- **MisoraApp._focus_continuous_box.max_scroll** (assignment, L11701–L11701)
  - Signature: `max_scroll`
- **MisoraApp._focus_continuous_box.card** (assignment, L11719–L11719)
  - Signature: `card`
- **MisoraApp._find_continuous_box_at_index** (function, L11730–L11734)
  - Signature: `def _find_continuous_box_at_index(self, tk_index: str) -> Optional[int]:`
  - Calls: `getattr`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_insert_ruby`
  - `self`/`cls` attributes referenced: `current_box_idx`
- **MisoraApp._nearest_continuous_box_to_index** (function, L11736–L11738)
  - Signature: `def _nearest_continuous_box_to_index(self, tk_index: str) -> int:`
  - `self`/`cls` attributes referenced: `current_box_idx`
- **MisoraApp._on_continuous_cursor_moved** (function, L11740–L11741)
  - Signature: `def _on_continuous_cursor_moved(self, event: Optional[tk.Event] = None) -> None:`
- **MisoraApp._on_continuous_key_guard** (function, L11743–L11744)
  - Signature: `def _on_continuous_key_guard(self, event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_copy** (function, L11746–L11747)
  - Signature: `def _on_continuous_copy(self, _event: Optional[tk.Event] = None) -> Optional[str]:`
- **MisoraApp._on_continuous_paste_guard** (function, L11749–L11750)
  - Signature: `def _on_continuous_paste_guard(self, _event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_cut_guard** (function, L11752–L11753)
  - Signature: `def _on_continuous_cut_guard(self, _event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_key_release** (function, L11755–L11756)
  - Signature: `def _on_continuous_key_release(self, _event: tk.Event) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`
  - `self`/`cls` attributes referenced: `_flush_continuous_card_edits`
- **MisoraApp._sync_continuous_box_from_widget** (function, L11758–L11759)
  - Signature: `def _sync_continuous_box_from_widget(self) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_flush_continuous_card_edits`
- **MisoraApp._highlight_dialogue_matches** (function, L11761–L11793)
  - Signature: `def _highlight_dialogue_matches(self, explicit_span: Optional[Tuple[int, int]] = None) -> None:`
  - Calls: `matcher`, `self.active_search_options.query.strip`, `self.search_engine._compile_matcher`, `self.txt_dialogue.get`, `self.txt_dialogue.see`, `self.txt_dialogue.tag_add`, `self.txt_dialogue.tag_remove`, `self.var_preview_compiled.get`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._process_search_queue`, `MisoraApp._select_result_index`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `active_search_options`, `search_engine`, `txt_dialogue`, `var_preview_compiled`
- **MisoraApp._highlight_dialogue_matches.start_idx** (assignment, L11771–L11771)
  - Signature: `start_idx`
- **MisoraApp._highlight_dialogue_matches.end_idx** (assignment, L11772–L11772)
  - Signature: `end_idx`
- **MisoraApp._highlight_dialogue_matches.text** (assignment, L11780–L11780)
  - Signature: `text`
- **MisoraApp._highlight_dialogue_matches.matcher** (assignment, L11785–L11785)
  - Signature: `matcher`
- **MisoraApp._highlight_dialogue_matches.matches** (assignment, L11786–L11786)
  - Signature: `matches`
- **MisoraApp._highlight_continuous_matches** (function, L11795–L11801)
  - Signature: `def _highlight_continuous_matches(self) -> None:`
  - Calls: `MisoraApp._populate_as_card_body`
  - Called by: `MisoraApp._process_search_queue`, `MisoraApp._update_views`, `MisoraApp.on_clear_search`
  - `self`/`cls` attributes referenced: `_as_visible_cards`, `_populate_as_card_body`, `current_doc`
- **MisoraApp._update_bottom_tab_styles** (function, L11806–L11833)
  - Signature: `def _update_bottom_tab_styles(self) -> None:`
  - Calls: `best_contrast_fg`, `getattr`, `hasattr`, `self.btn_tab_quick_edit.configure`, `self.btn_tab_raw_commands.configure`, `self.lbl_qe_placeholder.configure`, `self.lbl_qe_placeholder.winfo_exists`, `self.lbl_qe_segs_badge.configure`, `self.lbl_qe_segs_badge.winfo_exists`, `self.qe_body_wrap.configure`, `self.qe_body_wrap.winfo_exists`, `self.txt_quick_edit.configure`, `self.txt_quick_edit.winfo_exists`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._switch_bottom_tab`
  - `self`/`cls` attributes referenced: `btn_tab_quick_edit`, `btn_tab_raw_commands`, `lbl_qe_placeholder`, `lbl_qe_segs_badge`, `qe_body_wrap`, `theme`, `txt_quick_edit`
- **MisoraApp._update_bottom_tab_styles.t** (assignment, L11809–L11809)
  - Signature: `t`
- **MisoraApp._update_bottom_tab_styles.active_fg** (assignment, L11810–L11810)
  - Signature: `active_fg`
- **MisoraApp._update_bottom_tab_styles.normal_fg** (assignment, L11811–L11811)
  - Signature: `normal_fg`
- **MisoraApp._update_bottom_tab_styles.qe_fg** (assignment, L11825–L11825)
  - Signature: `qe_fg`
- **MisoraApp._update_bottom_tab_styles.qe_hl_fg** (assignment, L11826–L11826)
  - Signature: `qe_hl_fg`
- **MisoraApp._switch_bottom_tab** (function, L11835–L11855)
  - Signature: `def _switch_bottom_tab(self, tab_name: str, flush: bool = True) -> None:`
  - Calls: `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_packed`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_bottom_tab_styles`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp._on_toggle_continuous_view`
  - `self`/`cls` attributes referenced: `_bottom_tab`, `_exit_raw_edit_mode`, `_flush_quick_edit_session`, `_is_widget_packed`, `_refresh_quick_edit_pane`, `_update_bottom_tab_styles`, `tab_quick_edit_frame`, `tab_raw_frame`
- **MisoraApp._switch_bottom_tab.prev_tab** (assignment, L11837–L11837)
  - Signature: `prev_tab`
- **MisoraApp._rebuild_quick_edit_widgets** (function, L11857–L11926)
  - Signature: `def _rebuild_quick_edit_widgets(self, box: Optional[Box], box_idx: Optional[int]) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `_ReplaceRowProxy.pack_forget`, `_get_box_uid`
  - Called by: `MisoraApp._refresh_quick_edit_pane`
  - `self`/`cls` attributes referenced: `_is_widget_packed`, `_qe_seg_widgets`, `_qe_session`, `_qe_stale`, `_suppress_qe_events`, `current_doc`, `current_file_path`, `lbl_qe_placeholder`, `lbl_qe_segs_badge`, `lbl_qe_title`, `qe_scroll_x`, `qe_scroll_y`, `txt_quick_edit`
- **MisoraApp._rebuild_quick_edit_widgets.placeholder_msg** (assignment, L11882–L11882)
  - Signature: `placeholder_msg`
- **MisoraApp._rebuild_quick_edit_widgets.placeholder_msg** (assignment, L11885–L11885)
  - Signature: `placeholder_msg`
- **MisoraApp._rebuild_quick_edit_widgets.sp_disp** (assignment, L11906–L11906)
  - Signature: `sp_disp`
- **MisoraApp._rebuild_quick_edit_widgets.n_segs** (assignment, L11907–L11907)
  - Signature: `n_segs`
- **MisoraApp._refresh_quick_edit_pane** (function, L11928–L11988)
  - Signature: `def _refresh_quick_edit_pane(self, force: bool = False) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._rebuild_quick_edit_widgets`, `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._switch_bottom_tab`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_qe_seg_widgets`, `_qe_session`, `_qe_stale`, `_rebuild_quick_edit_widgets`, `_suppress_qe_events`, `current_box_idx`, `current_doc`, `current_file_path`, `lbl_qe_segs_badge`, `lbl_qe_title`, `txt_quick_edit`
- **MisoraApp._refresh_quick_edit_pane.idx** (assignment, L11936–L11936)
  - Signature: `idx`
- **MisoraApp._refresh_quick_edit_pane.box** (assignment, L11937–L11937)
  - Signature: `box`
- **MisoraApp._refresh_quick_edit_pane.b_uid** (assignment, L11938–L11938)
  - Signature: `b_uid`
- **MisoraApp._refresh_quick_edit_pane.sess** (assignment, L11939–L11939)
  - Signature: `sess`
- **MisoraApp._refresh_quick_edit_pane.widget_text** (assignment, L11950–L11950)
  - Signature: `widget_text`
- **MisoraApp._refresh_quick_edit_pane.model_text** (assignment, L11951–L11951)
  - Signature: `model_text`
- **MisoraApp._refresh_quick_edit_pane.live_sess** (assignment, L11962–L11962)
  - Signature: `live_sess`
- **MisoraApp._refresh_quick_edit_pane.snap** (assignment, L11963–L11963)
  - Signature: `snap`
- **MisoraApp._refresh_quick_edit_pane.sp_disp** (assignment, L11983–L11983)
  - Signature: `sp_disp`
- **MisoraApp._refresh_quick_edit_pane.n_segs** (assignment, L11984–L11984)
  - Signature: `n_segs`
- **MisoraApp._on_quick_edit_focus_out** (function, L11990–L12005)
  - Signature: `def _on_quick_edit_focus_out(self, _event: tk.Event) -> None:`
  - Calls: `self.after_idle`
  - `self`/`cls` attributes referenced: `after_idle`
- **MisoraApp._on_quick_edit_focus_out._deferred** (function, L11992–L12001)
  - Signature: `def _deferred() -> None:`
  - Calls: `getattr`, `self._flush_quick_edit_session`, `self.focus_get`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `focus_get`
- **MisoraApp._on_quick_edit_focus_out._deferred.focused** (assignment, L11996–L11996)
  - Signature: `focused`
- **MisoraApp._on_quick_edit_focus_out._deferred.focused** (assignment, L11998–L11998)
  - Signature: `focused`
- **MisoraApp._on_quick_edit_changed** (function, L12007–L12101)
  - Signature: `def _on_quick_edit_changed(self) -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._dirty_state_changed`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._patch_as_visible_card_body`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`, `_get_box_uid`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_dirty_state_changed`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_patch_as_visible_card_body`, `_qe_seg_widgets`, `_qe_session`, `_render_dialogue_preview_frame`, `_suppress_continuous_events`, `_update_char_overflow_indicator`, `_update_gutter_clean`, `_update_raw_view`, `current_box_idx`, `current_doc`, `current_file_path`, `is_dirty`, `lbl_qe_segs_badge`, `logger`, `set_status`, `txt_dialogue`, `txt_quick_edit`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._on_quick_edit_changed.sess** (assignment, L12016–L12016)
  - Signature: `sess`
- **MisoraApp._on_quick_edit_changed.box_idx** (assignment, L12018–L12018)
  - Signature: `box_idx`
- **MisoraApp._on_quick_edit_changed.box** (assignment, L12019–L12019)
  - Signature: `box`
- **MisoraApp._on_quick_edit_changed.box_uid** (assignment, L12020–L12020)
  - Signature: `box_uid`
- **MisoraApp._on_quick_edit_changed.sess** (assignment, L12021–L12028)
  - Signature: `sess`
- **MisoraApp._on_quick_edit_changed.box_uid** (assignment, L12031–L12031)
  - Signature: `box_uid`
- **MisoraApp._on_quick_edit_changed.box_idx** (assignment, L12032–L12032)
  - Signature: `box_idx`
- **MisoraApp._on_quick_edit_changed.found_idx** (assignment, L12034–L12037)
  - Signature: `found_idx`
- **MisoraApp._on_quick_edit_changed.box_idx** (assignment, L12039–L12039)
  - Signature: `box_idx`
- **MisoraApp._on_quick_edit_changed.box** (assignment, L12042–L12042)
  - Signature: `box`
- **MisoraApp._on_quick_edit_changed.new_tx** (assignment, L12046–L12046)
  - Signature: `new_tx`
- **MisoraApp._on_quick_edit_changed.updated_box** (assignment, L12057–L12057)
  - Signature: `updated_box`
- **MisoraApp._on_quick_edit_changed.was_session_dirty** (assignment, L12058–L12058)
  - Signature: `was_session_dirty`
- **MisoraApp._on_quick_edit_changed.n_segs** (assignment, L12065–L12065)
  - Signature: `n_segs`
- **MisoraApp._on_quick_edit_changed.prev_sup** (assignment, L12082–L12082)
  - Signature: `prev_sup`
- **MisoraApp._flush_quick_edit_session** (function, L12103–L12169)
  - Signature: `def _flush_quick_edit_session(self, sync_from_widget: bool = True) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._mark_document_dirty`, `MisoraApp._on_quick_edit_changed`, `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_active_widget`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_box0_double_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_as_card_double_click`, `MisoraApp._on_as_card_lock_click`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._select_result_index`, `MisoraApp._switch_bottom_tab`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_mark_document_dirty`, `_on_quick_edit_changed`, `_qe_seg_widgets`, `_qe_session`, `current_doc`, `current_file_path`, `txt_quick_edit`, `undo_journal`
- **MisoraApp._flush_quick_edit_session.sess** (assignment, L12105–L12105)
  - Signature: `sess`
- **MisoraApp._flush_quick_edit_session.doc** (assignment, L12121–L12121)
  - Signature: `doc`
- **MisoraApp._flush_quick_edit_session.box_uid** (assignment, L12126–L12126)
  - Signature: `box_uid`
- **MisoraApp._flush_quick_edit_session.box_idx** (assignment, L12127–L12127)
  - Signature: `box_idx`
- **MisoraApp._flush_quick_edit_session.found_idx** (assignment, L12129–L12132)
  - Signature: `found_idx`
- **MisoraApp._flush_quick_edit_session.box_idx** (assignment, L12134–L12134)
  - Signature: `box_idx`
- **MisoraApp._flush_quick_edit_session.updated_box** (assignment, L12139–L12139)
  - Signature: `updated_box`
- **MisoraApp._flush_quick_edit_session.old_snap** (assignment, L12140–L12140)
  - Signature: `old_snap`
- **MisoraApp._flush_quick_edit_session.new_snap** (assignment, L12141–L12141)
  - Signature: `new_snap`
- **MisoraApp._commit_speaker_edit** (function, L12171–L12407)
  - Signature: `def _commit_speaker_edit(self, source: str = "keyboard") -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._patch_as_visible_card_header`, `MisoraApp._refresh_continuous_box_header`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._reset_speaker_pin`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._set_as_active_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._assign_speaker_to_current_box`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_edited`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._on_speaker_virtual_edit`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_card_widgets`, `_dirty_state_changed`, `_flush_quick_edit_session`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_patch_as_visible_card_header`, `_refresh_continuous_box_header`, `_refresh_quick_edit_pane`, `_render_dialogue_preview_frame`, `_reset_speaker_pin`, `_resync_box_indices_from_uids`, `_set_as_active_card`, `_suppress_continuous_events`, `_update_char_overflow_indicator`, `_update_gutter_clean`, `_update_raw_view`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `logger`, `show_toast`, `speaker_var`, `txt_dialogue`, `undo_journal`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._commit_speaker_edit.idx** (assignment, L12185–L12185)
  - Signature: `idx`
- **MisoraApp._commit_speaker_edit.box** (assignment, L12186–L12186)
  - Signature: `box`
- **MisoraApp._commit_speaker_edit.old_sp** (assignment, L12187–L12187)
  - Signature: `old_sp`
- **MisoraApp._commit_speaker_edit.new_sp** (assignment, L12188–L12188)
  - Signature: `new_sp`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12193–L12193)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12195–L12195)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12198–L12198)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12200–L12200)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12202–L12202)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.old_text** (assignment, L12204–L12204)
  - Signature: `old_text`
- **MisoraApp._commit_speaker_edit.norm_new_sp** (assignment, L12205–L12205)
  - Signature: `norm_new_sp`
- **MisoraApp._commit_speaker_edit.norm_cur_tx** (assignment, L12206–L12206)
  - Signature: `norm_cur_tx`
- **MisoraApp._commit_speaker_edit.box_uid** (assignment, L12220–L12220)
  - Signature: `box_uid`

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
- Previous: `MisoraApp._render_continuous_view.card_w` (L11662–L11662)
- Next: `MisoraApp._on_speaker_edited` (L12409–L12411)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 11645–11668
```text
                if not self._is_widget_packed(self.cont_scroll_y):
                    self.cont_scroll_y.pack(side="right", fill="y")
            if not self._is_widget_packed(canvas):
                canvas.pack(side="left", fill="both", expand=True)

            if not self.current_doc or (not self.current_doc.boxes and not self.current_doc.has_metadata()):
                self._as_slots = []
                self._as_slot_offsets = []
                self._as_slot_heights = []
                self._as_total_height = 0
                self._as_scroll_y = 0.0
                self._layout_as_visible_cards()
                return

            self._compute_as_card_metrics()
            vw, vh = self._get_as_viewport_size()
            self._ensure_as_pool_capacity(vh)
            card_w = max(self._as_body_w + 28, vw - 24)
            self._rebuild_as_slots(card_w)
            self._layout_as_visible_cards(viewport_w_override=vw, viewport_h_override=vh, force_rebind=True)
            self._redraw_pixel_rulers()
        finally:
            self._suppress_continuous_events = False

```
### After — source lines 12409–12432
```text
    def _on_speaker_edited(self) -> None:
        """Triggered when editing the pinned Speaker entry in either Page or Continuous mode."""
        self._commit_speaker_edit()

    def _refresh_continuous_box_header(self, box_idx: int) -> None:
        """Update a single box header in Continuous View in-place when its speaker changes."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        if not hasattr(self, "_card_widgets") or box_idx not in self._card_widgets:
            return
        box = self.current_doc.boxes[box_idx]
        card_info = self._card_widgets[box_idx]
        lbl_sp = card_info.get("lbl_sp")
        if lbl_sp:
            t = self.theme
            speaker_disp = box.speaker if box.speaker else "(Narration)"
            speaker_color = t["misora_pink"] if box.speaker else t["fg_muted"]
            lbl_sp.config(text=speaker_disp, fg=speaker_color)

    def _on_dialogue_key_up(self, _event: tk.Event) -> Optional[str]:
        """Navigate to previous box when pressing Up at top line of Clean Dialogue View."""
        if self.txt_dialogue.compare("insert linestart", "==", "1.0"):
            if self.current_box_idx > 0:
                self.on_prev_box()
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
