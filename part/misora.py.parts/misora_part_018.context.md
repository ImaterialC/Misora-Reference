# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `18` — original lines `12409:1` to `13073:3`
- Original byte range: `[ 578909, 610015 )`
- Exact source file: `misora_part_018_L12409-L13073.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `8361` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_speaker_edited`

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
### `MisoraApp._on_speaker_edited` (function, L12409–L12411)
```text
    def _on_speaker_edited(self) -> None:
        """Triggered when editing the pinned Speaker entry in either Page or Continuous mode."""
        self._commit_speaker_edit()

    def _refresh_continuous_box_header(self, box_idx: int) -> None:
        """Update a single box header in Continuous View in-place when its speaker changes."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_speaker_edited** (function, L12409–L12411)
  - Signature: `def _on_speaker_edited(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._append_speaker_attribute`
  - `self`/`cls` attributes referenced: `_commit_speaker_edit`
- **MisoraApp._refresh_continuous_box_header** (function, L12413–L12426)
  - Signature: `def _refresh_continuous_box_header(self, box_idx: int) -> None:`
  - Calls: `card_info.get`, `hasattr`, `lbl_sp.config`, `len`
  - Called by: `MisoraApp._commit_speaker_edit`
  - `self`/`cls` attributes referenced: `_card_widgets`, `current_doc`, `theme`
- **MisoraApp._refresh_continuous_box_header.box** (assignment, L12419–L12419)
  - Signature: `box`
- **MisoraApp._refresh_continuous_box_header.card_info** (assignment, L12420–L12420)
  - Signature: `card_info`
- **MisoraApp._refresh_continuous_box_header.lbl_sp** (assignment, L12421–L12421)
  - Signature: `lbl_sp`
- **MisoraApp._refresh_continuous_box_header.t** (assignment, L12423–L12423)
  - Signature: `t`
- **MisoraApp._refresh_continuous_box_header.speaker_disp** (assignment, L12424–L12424)
  - Signature: `speaker_disp`
- **MisoraApp._refresh_continuous_box_header.speaker_color** (assignment, L12425–L12425)
  - Signature: `speaker_color`
- **MisoraApp._on_dialogue_key_up** (function, L12428–L12436)
  - Signature: `def _on_dialogue_key_up(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `current_box_idx`, `on_prev_box`, `txt_dialogue`
- **MisoraApp._on_dialogue_key_down** (function, L12438–L12446)
  - Signature: `def _on_dialogue_key_down(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_next_box`
  - `self`/`cls` attributes referenced: `current_box_idx`, `current_doc`, `on_next_box`, `txt_dialogue`
- **MisoraApp._commit_widget_edit** (function, L12448–L12559)
  - Signature: `def _commit_widget_edit(self, widget: Optional[tk.Widget] = None) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_active_text_widget`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._card_shortcut_wrap`, `MisoraApp._flush_active_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_open_auto_word_wrap`, `MisoraApp.on_redo`, `MisoraApp.on_text_cut`, `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_commit_speaker_edit`, `_dirty_state_changed`, `_flush_quick_edit_session`, `_get_active_text_widget`, `_is_widget_packed`, `_mark_document_dirty`, `_on_box0_metadata_edited`, `_on_card_text_edited`, `_on_dialogue_edited`, `_on_quick_edit_changed`, `_plain_text_content`, `_update_box0_char_counter`, `_update_raw_view`, `current_doc`, `current_file_path`, `open_documents`, `panel_box0_metadata`, `txt_box0_summary`, `undo_journal`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._commit_widget_edit.widget** (assignment, L12456–L12456)
  - Signature: `widget`
- **MisoraApp._commit_widget_edit.new_sum** (assignment, L12477–L12477)
  - Signature: `new_sum`
- **MisoraApp._commit_widget_edit.meta** (assignment, L12478–L12478)
  - Signature: `meta`
- **MisoraApp._commit_widget_edit.old_sum** (assignment, L12479–L12479)
  - Signature: `old_sum`
- **MisoraApp._commit_widget_edit.is_box0** (assignment, L12503–L12510)
  - Signature: `is_box0`
- **MisoraApp._commit_widget_edit.gutter** (assignment, L12537–L12537)
  - Signature: `gutter`
- **MisoraApp._commit_widget_edit.new_tx** (assignment, L12544–L12544)
  - Signature: `new_tx`
- **MisoraApp._on_dialogue_edited** (function, L12561–L12648)
  - Signature: `def _on_dialogue_edited(self) -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_flush_quick_edit_session`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_mark_document_dirty`, `_modified_boxes`, `_plain_text_content`, `_refresh_quick_edit_pane`, `_update_char_overflow_indicator`, `_update_gutter_clean`, `_update_raw_view`, `current_box_idx`, `current_doc`, `current_file_path`, `logger`, `open_documents`, `set_status`, `txt_dialogue`, `undo_journal`, `var_preview_compiled`
- **MisoraApp._on_dialogue_edited.idx** (assignment, L12572–L12572)
  - Signature: `idx`
- **MisoraApp._on_dialogue_edited.box** (assignment, L12573–L12573)
  - Signature: `box`
- **MisoraApp._on_dialogue_edited.old_sp** (assignment, L12574–L12574)
  - Signature: `old_sp`
- **MisoraApp._on_dialogue_edited.old_tx** (assignment, L12575–L12575)
  - Signature: `old_tx`
- **MisoraApp._on_dialogue_edited.new_tx** (assignment, L12576–L12576)
  - Signature: `new_tx`
- **MisoraApp._on_dialogue_edited.box_uid** (assignment, L12583–L12583)
  - Signature: `box_uid`
- **MisoraApp._on_dialogue_edited.old_segs** (assignment, L12584–L12584)
  - Signature: `old_segs`
- **MisoraApp._on_dialogue_edited.new_segs** (assignment, L12592–L12592)
  - Signature: `new_segs`
- **MisoraApp._on_dialogue_edited.refreshed_box** (assignment, L12594–L12594)
  - Signature: `refreshed_box`
- **MisoraApp._on_dialogue_edited.new_segs** (assignment, L12596–L12596)
  - Signature: `new_segs`
- **MisoraApp._on_dialogue_edited.delta** (assignment, L12598–L12609)
  - Signature: `delta`
- **MisoraApp._on_dialogue_edited.old_content** (assignment, L12625–L12625)
  - Signature: `old_content`
- **MisoraApp._on_dialogue_edited.new_content** (assignment, L12626–L12626)
  - Signature: `new_content`
- **MisoraApp._update_box0_char_counter** (function, L12650–L12658)
  - Signature: `def _update_box0_char_counter(self) -> None:`
  - Calls: `hasattr`, `len`, `self.lbl_box0_summary_len.config`, `self.txt_box0_summary.get`, `txt.count`
  - Called by: `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._commit_widget_edit`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `lbl_box0_summary_len`, `txt_box0_summary`
- **MisoraApp._update_box0_char_counter.txt** (assignment, L12653–L12653)
  - Signature: `txt`
- **MisoraApp._update_box0_char_counter.chars** (assignment, L12654–L12654)
  - Signature: `chars`
- **MisoraApp._update_box0_char_counter.lines** (assignment, L12655–L12655)
  - Signature: `lines`
- **MisoraApp._on_box0_metadata_edited** (function, L12660–L12703)
  - Signature: `def _on_box0_metadata_edited(self) -> bool:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._insert_text_wrapper`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_flush_quick_edit_session`, `_is_widget_packed`, `_mark_document_dirty`, `_update_box0_char_counter`, `_update_raw_view`, `current_doc`, `current_file_path`, `panel_box0_metadata`, `txt_box0_summary`, `undo_journal`, `var_box0_subtitle`, `var_box0_title`, `var_continuous_view`
- **MisoraApp._on_box0_metadata_edited.meta** (assignment, L12671–L12671)
  - Signature: `meta`
- **MisoraApp._on_box0_metadata_edited.old_title** (assignment, L12672–L12672)
  - Signature: `old_title`
- **MisoraApp._on_box0_metadata_edited.old_subtitle** (assignment, L12673–L12673)
  - Signature: `old_subtitle`
- **MisoraApp._on_box0_metadata_edited.old_summary** (assignment, L12674–L12674)
  - Signature: `old_summary`
- **MisoraApp._on_box0_metadata_edited.new_title** (assignment, L12676–L12676)
  - Signature: `new_title`
- **MisoraApp._on_box0_metadata_edited.new_subtitle** (assignment, L12677–L12677)
  - Signature: `new_subtitle`
- **MisoraApp._on_box0_metadata_edited.new_summary** (assignment, L12678–L12678)
  - Signature: `new_summary`
- **MisoraApp._on_box0_metadata_edited.c0_txt** (assignment, L12696–L12696)
  - Signature: `c0_txt`
- **MisoraApp._navigate_pinned_speaker** (function, L12705–L12741)
  - Signature: `def _navigate_pinned_speaker(self, direction: str) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_focus_continuous_box`, `_pinned_speaker_name`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `show_toast`, `var_continuous_view`
- **MisoraApp._navigate_pinned_speaker.doc** (assignment, L12708–L12708)
  - Signature: `doc`
- **MisoraApp._navigate_pinned_speaker.target_sp** (assignment, L12711–L12711)
  - Signature: `target_sp`
- **MisoraApp._navigate_pinned_speaker.matches** (assignment, L12712–L12712)
  - Signature: `matches`
- **MisoraApp._navigate_pinned_speaker.disp** (assignment, L12713–L12713)
  - Signature: `disp`
- **MisoraApp._navigate_pinned_speaker.total_m** (assignment, L12714–L12714)
  - Signature: `total_m`
- **MisoraApp._navigate_pinned_speaker.start** (assignment, L12717–L12717)
  - Signature: `start`
- **MisoraApp._navigate_pinned_speaker.nxt** (assignment, L12718–L12718)
  - Signature: `nxt`
- **MisoraApp._navigate_pinned_speaker.k** (assignment, L12724–L12724)
  - Signature: `k`
- **MisoraApp._navigate_pinned_speaker.prv** (assignment, L12729–L12729)
  - Signature: `prv`
- **MisoraApp._navigate_pinned_speaker.k** (assignment, L12735–L12735)
  - Signature: `k`
- **MisoraApp.on_prev_box** (function, L12743–L12766)
  - Signature: `def on_prev_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_up`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_navigate_pinned_speaker`, `_pinned_speaker_name`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `var_continuous_view`
- **MisoraApp.on_next_box** (function, L12768–L12788)
  - Signature: `def on_next_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_down`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_navigate_pinned_speaker`, `_pinned_speaker_name`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `var_continuous_view`
- **MisoraApp.is_box_locked** (function, L12790–L12796)
  - Signature: `def is_box_locked(self, box_idx: int) -> bool:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._patch_as_card_header`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_translate_current_box`
  - `self`/`cls` attributes referenced: `current_doc`
- **MisoraApp.is_box_locked.b_uid** (assignment, L12793–L12793)
  - Signature: `b_uid`
- **MisoraApp._on_toggle_card_lock** (function, L12798–L12806)
  - Signature: `def _on_toggle_card_lock(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.on_toggle_lock_current_box`
  - Called by: `MisoraApp._on_as_card_lock_click`
  - `self`/`cls` attributes referenced: `current_box_idx`, `current_doc`, `is_box0_active`, `on_toggle_lock_current_box`
- **MisoraApp.on_toggle_lock_current_box** (function, L12808–L12849)
  - Signature: `def on_toggle_lock_current_box(self) -> None:`
  - Calls: `MisoraApp._patch_as_visible_card_header`, `MisoraApp._sync_as_active_highlight`, `MisoraApp._update_raw_view`, `MisoraApp._update_views`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._on_toggle_card_lock`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_locked_boxes`, `_patch_as_visible_card_header`, `_sync_as_active_highlight`, `_update_raw_view`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `open_documents`, `show_toast`, `var_continuous_view`
- **MisoraApp.on_toggle_lock_current_box.b_idx** (assignment, L12815–L12815)
  - Signature: `b_idx`
- **MisoraApp.on_toggle_lock_current_box.box** (assignment, L12818–L12818)
  - Signature: `box`
- **MisoraApp.on_toggle_lock_current_box.b_uid** (assignment, L12819–L12819)
  - Signature: `b_uid`
- **MisoraApp.on_toggle_lock_current_box.is_currently_locked** (assignment, L12826–L12826)
  - Signature: `is_currently_locked`
- **MisoraApp.on_toggle_lock_current_box.cur_p** (assignment, L12839–L12839)
  - Signature: `cur_p`
- **MisoraApp._resync_box_indices_from_uids** (function, L12851–L12863)
  - Signature: `def _resync_box_indices_from_uids(self) -> None:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_card_paste_caret`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_replace_all`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_original_box_texts`, `_original_jp_by_uid`, `current_doc`
- **MisoraApp._get_dialogue_measure_font** (function, L12865–L12885)
  - Signature: `def _get_dialogue_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._render_dialogue_preview_frame`
  - `self`/`cls` attributes referenced: `_dialogue_measure_font`, `_resolve_active_dialogue_font_parts`, `dialogue_font_size`
- **MisoraApp._get_dialogue_measure_font.d_sz** (assignment, L12868–L12868)
  - Signature: `d_sz`
- **MisoraApp._get_dialogue_measure_font.weight** (assignment, L12869–L12869)
  - Signature: `weight`
- **MisoraApp._get_dialogue_measure_font.cached** (assignment, L12870–L12870)
  - Signature: `cached`
- **MisoraApp._get_dialogue_measure_font.cached** (assignment, L12872–L12872)
  - Signature: `cached`
- **MisoraApp._get_dialogue_measure_font.cached** (assignment, L12883–L12883)
  - Signature: `cached`
- **MisoraApp._get_ruler_measure_font** (function, L12887–L12912)
  - Signature: `def _get_ruler_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._get_available_font_families`
  - Called by: `MisoraApp._get_54d_reference_safe_w`
  - `self`/`cls` attributes referenced: `_get_available_font_families`, `_ruler_measure_font`, `dialogue_font_size`, `font_manager`
- **MisoraApp._get_ruler_measure_font.r_sz** (assignment, L12895–L12895)
  - Signature: `r_sz`
- **MisoraApp._get_ruler_measure_font.weight** (assignment, L12896–L12896)
  - Signature: `weight`
- **MisoraApp._get_ruler_measure_font.cached** (assignment, L12897–L12897)
  - Signature: `cached`
- **MisoraApp._get_ruler_measure_font.cached** (assignment, L12899–L12899)
  - Signature: `cached`
- **MisoraApp._get_ruler_measure_font.cached** (assignment, L12910–L12910)
  - Signature: `cached`
- **MisoraApp._get_54d_reference_safe_w** (function, L12914–L12918)
  - Signature: `def _get_54d_reference_safe_w(self) -> int:`
  - Calls: `MisoraApp._get_ruler_measure_font`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._draw_single_pixel_ruler`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`
  - `self`/`cls` attributes referenced: `_get_ruler_measure_font`
- **MisoraApp._get_54d_reference_safe_w.rf** (assignment, L12916–L12916)
  - Signature: `rf`
- **MisoraApp._get_54d_reference_safe_w.sample** (assignment, L12917–L12917)
  - Signature: `sample`
- **MisoraApp._measure_dialogue_metrics** (function, L12920–L12987)
  - Signature: `def _measure_dialogue_metrics(self, text: str) -> Dict[str, Any]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._apply_overflow_highlights`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp.apply_auto_word_wrap`
  - `self`/`cls` attributes referenced: `_get_54d_reference_safe_w`, `_get_dialogue_measure_font`
- **MisoraApp._measure_dialogue_metrics.f** (assignment, L12927–L12927)
  - Signature: `f`
- **MisoraApp._measure_dialogue_metrics.safe_w** (assignment, L12928–L12928)
  - Signature: `safe_w`
- **MisoraApp._measure_dialogue_metrics.digit_w** (assignment, L12929–L12929)
  - Signature: `digit_w`
- **MisoraApp._measure_dialogue_metrics.placeholder_sample** (assignment, L12930–L12930)
  - Signature: `placeholder_sample`
- **MisoraApp._measure_dialogue_metrics.raw_lines** (assignment, L12932–L12932)
  - Signature: `raw_lines`
- **MisoraApp._measure_dialogue_metrics.line_metrics** (assignment, L12933–L12933)
  - Signature: `line_metrics`
- **MisoraApp._measure_dialogue_metrics.units** (assignment, L12936–L12936)
  - Signature: `units`
- **MisoraApp._measure_dialogue_metrics.pos** (assignment, L12937–L12937)
  - Signature: `pos`
- **MisoraApp._measure_dialogue_metrics.tok** (assignment, L12942–L12942)
  - Signature: `tok`
- **MisoraApp._measure_dialogue_metrics.ruby_m** (assignment, L12943–L12943)
  - Signature: `ruby_m`
- **MisoraApp._measure_dialogue_metrics.base_start** (assignment, L12945–L12945)
  - Signature: `base_start`
- **MisoraApp._measure_dialogue_metrics.base_end** (assignment, L12946–L12946)
  - Signature: `base_end`
- **MisoraApp._measure_dialogue_metrics.pos** (assignment, L12952–L12952)
  - Signature: `pos`
- **MisoraApp._measure_dialogue_metrics.full_rendered** (assignment, L12957–L12957)
  - Signature: `full_rendered`
- **MisoraApp._measure_dialogue_metrics.pixel_width** (assignment, L12958–L12958)
  - Signature: `pixel_width`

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
- Previous: `MisoraApp._commit_speaker_edit.disp_sp` (L12403–L12403)
- Next: `MisoraApp._draw_single_pixel_ruler` (L13074–L13125)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 12385–12408
```text
                    self._highlight_dialogue_matches()
                    self._auto_resize_dialogue_box()
                    self._update_gutter_clean()
                    self._update_char_overflow_indicator(resolved_box.clean_text)
                finally:
                    self._suppress_continuous_events = prev_sup

        if not merged:
            if hasattr(self, "_refresh_continuous_box_header"):
                self._refresh_continuous_box_header(target_idx)
            elif hasattr(self, "_card_widgets") and target_idx in self._card_widgets:
                lbl_sp = self._card_widgets[target_idx].get("lbl_sp")
                if lbl_sp and lbl_sp.winfo_exists():
                    lbl_sp.config(text=updated_sp if updated_sp else "(Narration)")

        self._update_raw_view()
        self._dirty_state_changed()
        if pin_released:
            disp_sp = updated_sp or "(Narration)"
            self.show_toast(f"Speaker Pin released — speaker changed to {disp_sp}. Click 📌 to pin {disp_sp}.")
        else:
            self.show_toast(f"Renamed Box #{idx + 1} speaker to {updated_sp or '(Narration)'}")
        return True

```
### After — source lines 13074–13097
```text
    def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:
        """Render tick marks and constant 54 digit-width overflow zone on a Canvas ruler (U19)."""
        if not canvas or not canvas.winfo_exists():
            return
        t = self.theme
        light = self._is_light_theme()
        gutter_bg = "#e8e8e8" if light else "#2d2d30"
        gutter_fg = "#707070" if light else "#858585"
        red_zone_bg = "#ffd6dc" if light else "#4a1c24"
        red_fg = "#c9184a" if light else "#ff5c7c"
        marker_fg = t["misora_pink"]

        canvas.configure(bg=gutter_bg)
        canvas.delete("all")

        safe_w = self._get_54d_reference_safe_w()
        digit_w = safe_w / float(DIALOGUE_MAX_DIGITS)
        ch = max(20, int(canvas.winfo_height() or 20))
        cw = max(int(canvas.winfo_width() or 0), int(x0 + safe_w + 180))

        # Red overflow zone past 54 digit-widths
        ov_x = x0 + safe_w
        canvas.create_rectangle(ov_x, 0, cw, ch, fill=red_zone_bg, outline="")
        canvas.create_line(x0, ch - 1, cw, ch - 1, fill=gutter_fg)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
