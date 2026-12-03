# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `27` — original lines `12682:1` to `13184:3`
- Original byte range: `[ 591736, 615593 )`
- Exact source file: `misora_part_027_L12682-L13184.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6590` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_box0_metadata_edited`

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
### `MisoraApp._on_box0_metadata_edited` (function, L12682–L12725)
```text
    def _on_box0_metadata_edited(self) -> bool:
        """Triggered on keystroke when editing Episode Title, Subtitle, or Synopsis in Box 0. Returns True if mutated (BUG-30)."""
        if not self.current_doc or not self.current_doc.has_metadata():
            return False
        if not getattr(self, "is_box0_active", False):
            return False
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            return False
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_box0_metadata_edited** (function, L12682–L12725)
  - Signature: `def _on_box0_metadata_edited(self) -> bool:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._insert_text_wrapper`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_flush_quick_edit_session`, `_is_widget_packed`, `_mark_document_dirty`, `_update_box0_char_counter`, `_update_raw_view`, `current_doc`, `current_file_path`, `panel_box0_metadata`, `txt_box0_summary`, `undo_journal`, `var_box0_subtitle`, `var_box0_title`, `var_continuous_view`
- **MisoraApp._on_box0_metadata_edited.meta** (assignment, L12693–L12693)
  - Signature: `meta`
- **MisoraApp._on_box0_metadata_edited.old_title** (assignment, L12694–L12694)
  - Signature: `old_title`
- **MisoraApp._on_box0_metadata_edited.old_subtitle** (assignment, L12695–L12695)
  - Signature: `old_subtitle`
- **MisoraApp._on_box0_metadata_edited.old_summary** (assignment, L12696–L12696)
  - Signature: `old_summary`
- **MisoraApp._on_box0_metadata_edited.new_title** (assignment, L12698–L12698)
  - Signature: `new_title`
- **MisoraApp._on_box0_metadata_edited.new_subtitle** (assignment, L12699–L12699)
  - Signature: `new_subtitle`
- **MisoraApp._on_box0_metadata_edited.new_summary** (assignment, L12700–L12700)
  - Signature: `new_summary`
- **MisoraApp._on_box0_metadata_edited.c0_txt** (assignment, L12718–L12718)
  - Signature: `c0_txt`
- **MisoraApp._navigate_pinned_speaker** (function, L12727–L12763)
  - Signature: `def _navigate_pinned_speaker(self, direction: str) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_focus_continuous_box`, `_pinned_speaker_name`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `show_toast`, `var_continuous_view`
- **MisoraApp._navigate_pinned_speaker.doc** (assignment, L12730–L12730)
  - Signature: `doc`
- **MisoraApp._navigate_pinned_speaker.target_sp** (assignment, L12733–L12733)
  - Signature: `target_sp`
- **MisoraApp._navigate_pinned_speaker.matches** (assignment, L12734–L12734)
  - Signature: `matches`
- **MisoraApp._navigate_pinned_speaker.disp** (assignment, L12735–L12735)
  - Signature: `disp`
- **MisoraApp._navigate_pinned_speaker.total_m** (assignment, L12736–L12736)
  - Signature: `total_m`
- **MisoraApp._navigate_pinned_speaker.start** (assignment, L12739–L12739)
  - Signature: `start`
- **MisoraApp._navigate_pinned_speaker.nxt** (assignment, L12740–L12740)
  - Signature: `nxt`
- **MisoraApp._navigate_pinned_speaker.k** (assignment, L12746–L12746)
  - Signature: `k`
- **MisoraApp._navigate_pinned_speaker.prv** (assignment, L12751–L12751)
  - Signature: `prv`
- **MisoraApp._navigate_pinned_speaker.k** (assignment, L12757–L12757)
  - Signature: `k`
- **MisoraApp.on_prev_box** (function, L12765–L12788)
  - Signature: `def on_prev_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_up`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_navigate_pinned_speaker`, `_pinned_speaker_name`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `var_continuous_view`
- **MisoraApp.on_next_box** (function, L12790–L12810)
  - Signature: `def on_next_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_down`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_navigate_pinned_speaker`, `_pinned_speaker_name`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `var_continuous_view`
- **MisoraApp.is_box_locked** (function, L12812–L12818)
  - Signature: `def is_box_locked(self, box_idx: int) -> bool:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._patch_as_card_header`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_clear_dialogue_skeleton`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_translate_current_box`
  - `self`/`cls` attributes referenced: `current_doc`
- **MisoraApp.is_box_locked.b_uid** (assignment, L12815–L12815)
  - Signature: `b_uid`
- **MisoraApp._on_toggle_card_lock** (function, L12820–L12828)
  - Signature: `def _on_toggle_card_lock(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.on_toggle_lock_current_box`
  - Called by: `MisoraApp._on_as_card_lock_click`
  - `self`/`cls` attributes referenced: `current_box_idx`, `current_doc`, `is_box0_active`, `on_toggle_lock_current_box`
- **MisoraApp.on_toggle_lock_current_box** (function, L12830–L12871)
  - Signature: `def on_toggle_lock_current_box(self) -> None:`
  - Calls: `MisoraApp._patch_as_visible_card_header`, `MisoraApp._sync_as_active_highlight`, `MisoraApp._update_raw_view`, `MisoraApp._update_views`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._on_toggle_card_lock`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_locked_boxes`, `_patch_as_visible_card_header`, `_sync_as_active_highlight`, `_update_raw_view`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `open_documents`, `show_toast`, `var_continuous_view`
- **MisoraApp.on_toggle_lock_current_box.b_idx** (assignment, L12837–L12837)
  - Signature: `b_idx`
- **MisoraApp.on_toggle_lock_current_box.box** (assignment, L12840–L12840)
  - Signature: `box`
- **MisoraApp.on_toggle_lock_current_box.b_uid** (assignment, L12841–L12841)
  - Signature: `b_uid`
- **MisoraApp.on_toggle_lock_current_box.is_currently_locked** (assignment, L12848–L12848)
  - Signature: `is_currently_locked`
- **MisoraApp.on_toggle_lock_current_box.cur_p** (assignment, L12861–L12861)
  - Signature: `cur_p`
- **MisoraApp._resync_box_indices_from_uids** (function, L12873–L12885)
  - Signature: `def _resync_box_indices_from_uids(self) -> None:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_card_paste_caret`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_replace_all`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_original_box_texts`, `_original_jp_by_uid`, `current_doc`
- **MisoraApp._get_dialogue_measure_font** (function, L12887–L12907)
  - Signature: `def _get_dialogue_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._render_dialogue_preview_frame`
  - `self`/`cls` attributes referenced: `_dialogue_measure_font`, `_resolve_active_dialogue_font_parts`, `dialogue_font_size`
- **MisoraApp._get_dialogue_measure_font.d_sz** (assignment, L12890–L12890)
  - Signature: `d_sz`
- **MisoraApp._get_dialogue_measure_font.weight** (assignment, L12891–L12891)
  - Signature: `weight`
- **MisoraApp._get_dialogue_measure_font.cached** (assignment, L12892–L12892)
  - Signature: `cached`
- **MisoraApp._get_dialogue_measure_font.cached** (assignment, L12894–L12894)
  - Signature: `cached`
- **MisoraApp._get_dialogue_measure_font.cached** (assignment, L12905–L12905)
  - Signature: `cached`
- **MisoraApp._get_ruler_measure_font** (function, L12909–L12934)
  - Signature: `def _get_ruler_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._get_available_font_families`
  - Called by: `MisoraApp._get_54d_reference_safe_w`
  - `self`/`cls` attributes referenced: `_get_available_font_families`, `_ruler_measure_font`, `dialogue_font_size`, `font_manager`
- **MisoraApp._get_ruler_measure_font.r_sz** (assignment, L12917–L12917)
  - Signature: `r_sz`
- **MisoraApp._get_ruler_measure_font.weight** (assignment, L12918–L12918)
  - Signature: `weight`
- **MisoraApp._get_ruler_measure_font.cached** (assignment, L12919–L12919)
  - Signature: `cached`
- **MisoraApp._get_ruler_measure_font.cached** (assignment, L12921–L12921)
  - Signature: `cached`
- **MisoraApp._get_ruler_measure_font.cached** (assignment, L12932–L12932)
  - Signature: `cached`
- **MisoraApp._get_54d_reference_safe_w** (function, L12936–L12940)
  - Signature: `def _get_54d_reference_safe_w(self) -> int:`
  - Calls: `MisoraApp._get_ruler_measure_font`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._draw_single_pixel_ruler`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`
  - `self`/`cls` attributes referenced: `_get_ruler_measure_font`
- **MisoraApp._get_54d_reference_safe_w.rf** (assignment, L12938–L12938)
  - Signature: `rf`
- **MisoraApp._get_54d_reference_safe_w.sample** (assignment, L12939–L12939)
  - Signature: `sample`
- **MisoraApp._measure_dialogue_metrics** (function, L12942–L13009)
  - Signature: `def _measure_dialogue_metrics(self, text: str) -> Dict[str, Any]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._apply_overflow_highlights`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp.apply_auto_word_wrap`
  - `self`/`cls` attributes referenced: `_get_54d_reference_safe_w`, `_get_dialogue_measure_font`
- **MisoraApp._measure_dialogue_metrics.f** (assignment, L12949–L12949)
  - Signature: `f`
- **MisoraApp._measure_dialogue_metrics.safe_w** (assignment, L12950–L12950)
  - Signature: `safe_w`
- **MisoraApp._measure_dialogue_metrics.digit_w** (assignment, L12951–L12951)
  - Signature: `digit_w`
- **MisoraApp._measure_dialogue_metrics.placeholder_sample** (assignment, L12952–L12952)
  - Signature: `placeholder_sample`
- **MisoraApp._measure_dialogue_metrics.raw_lines** (assignment, L12954–L12954)
  - Signature: `raw_lines`
- **MisoraApp._measure_dialogue_metrics.line_metrics** (assignment, L12955–L12955)
  - Signature: `line_metrics`
- **MisoraApp._measure_dialogue_metrics.units** (assignment, L12958–L12958)
  - Signature: `units`
- **MisoraApp._measure_dialogue_metrics.pos** (assignment, L12959–L12959)
  - Signature: `pos`
- **MisoraApp._measure_dialogue_metrics.tok** (assignment, L12964–L12964)
  - Signature: `tok`
- **MisoraApp._measure_dialogue_metrics.ruby_m** (assignment, L12965–L12965)
  - Signature: `ruby_m`
- **MisoraApp._measure_dialogue_metrics.base_start** (assignment, L12967–L12967)
  - Signature: `base_start`
- **MisoraApp._measure_dialogue_metrics.base_end** (assignment, L12968–L12968)
  - Signature: `base_end`
- **MisoraApp._measure_dialogue_metrics.pos** (assignment, L12974–L12974)
  - Signature: `pos`
- **MisoraApp._measure_dialogue_metrics.full_rendered** (assignment, L12979–L12979)
  - Signature: `full_rendered`
- **MisoraApp._measure_dialogue_metrics.pixel_width** (assignment, L12980–L12980)
  - Signature: `pixel_width`
- **MisoraApp._measure_dialogue_metrics.overflow_raw_start** (assignment, L12981–L12981)
  - Signature: `overflow_raw_start`
- **MisoraApp._measure_dialogue_metrics.mid** (assignment, L12986–L12986)
  - Signature: `mid`
- **MisoraApp._measure_dialogue_metrics.w_mid** (assignment, L12987–L12987)
  - Signature: `w_mid`
- **MisoraApp._measure_dialogue_metrics.hi** (assignment, L12989–L12989)
  - Signature: `hi`
- **MisoraApp._measure_dialogue_metrics.lo** (assignment, L12991–L12991)
  - Signature: `lo`
- **MisoraApp._measure_dialogue_metrics.overflow_raw_start** (assignment, L12992–L12992)
  - Signature: `overflow_raw_start`
- **MisoraApp._measure_dialogue_metrics.line_count** (assignment, L13001–L13001)
  - Signature: `line_count`
- **MisoraApp._update_char_overflow_indicator** (function, L13011–L13036)
  - Signature: `def _update_char_overflow_indicator(self, text: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._is_light_theme`, `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `MisoraApp.apply_auto_word_wrap`
  - `self`/`cls` attributes referenced: `_is_light_theme`, `_measure_dialogue_metrics`, `theme`, `txt_dialogue`
- **MisoraApp._update_char_overflow_indicator.lbl** (assignment, L13013–L13013)
  - Signature: `lbl`
- **MisoraApp._update_char_overflow_indicator.t** (assignment, L13016–L13016)
  - Signature: `t`
- **MisoraApp._update_char_overflow_indicator.text** (assignment, L13022–L13022)
  - Signature: `text`
- **MisoraApp._update_char_overflow_indicator.text** (assignment, L13024–L13024)
  - Signature: `text`
- **MisoraApp._update_char_overflow_indicator.metrics** (assignment, L13025–L13025)
  - Signature: `metrics`
- **MisoraApp._update_char_overflow_indicator.digit_w** (assignment, L13026–L13026)
  - Signature: `digit_w`
- **MisoraApp._update_char_overflow_indicator.max_px** (assignment, L13027–L13027)
  - Signature: `max_px`
- **MisoraApp._update_char_overflow_indicator.d_equiv** (assignment, L13028–L13028)
  - Signature: `d_equiv`
- **MisoraApp._update_char_overflow_indicator.line_count** (assignment, L13029–L13029)
  - Signature: `line_count`
- **MisoraApp._update_char_overflow_indicator.is_ov** (assignment, L13030–L13030)
  - Signature: `is_ov`
- **MisoraApp._update_char_overflow_indicator.ov_fg** (assignment, L13031–L13031)
  - Signature: `ov_fg`
- **MisoraApp._update_char_overflow_indicator.d_prefix** (assignment, L13032–L13032)
  - Signature: `d_prefix`
- **MisoraApp._apply_overflow_highlights** (function, L13038–L13069)
  - Signature: `def _apply_overflow_highlights(self, widget: Optional[tk.Text]) -> None:`
  - Calls: `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._highlight_ngui_tags_for_widget`
  - `self`/`cls` attributes referenced: `_measure_dialogue_metrics`
- **MisoraApp._apply_overflow_highlights.text** (assignment, L13059–L13059)
  - Signature: `text`
- **MisoraApp._apply_overflow_highlights.metrics** (assignment, L13060–L13060)
  - Signature: `metrics`
- **MisoraApp._apply_overflow_highlights.ln** (assignment, L13062–L13062)
  - Signature: `ln`
- **MisoraApp._apply_overflow_highlights.ov_start** (assignment, L13063–L13063)
  - Signature: `ov_start`
- **MisoraApp._apply_gutter_overflow_tag** (function, L13071–L13094)
  - Signature: `def _apply_gutter_overflow_tag(self, gutter_widget: Optional[tk.Text]) -> None:`
  - Calls: `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_card_text_edited`, `MisoraApp._update_gutter_clean`
  - `self`/`cls` attributes referenced: `_get_dialogue_font_tuple`, `_is_light_theme`, `dialogue_font_size`
- **MisoraApp._apply_gutter_overflow_tag.ov_fg** (assignment, L13082–L13082)
  - Signature: `ov_fg`
- **MisoraApp._apply_gutter_overflow_tag.d_sz** (assignment, L13083–L13083)
  - Signature: `d_sz`
- **MisoraApp._apply_gutter_overflow_tag.total_lines** (assignment, L13090–L13090)
  - Signature: `total_lines`
- **MisoraApp._draw_single_pixel_ruler** (function, L13096–L13147)
  - Signature: `def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._redraw_pixel_rulers`
  - `self`/`cls` attributes referenced: `_get_54d_reference_safe_w`, `_is_light_theme`, `theme`
- **MisoraApp._draw_single_pixel_ruler.t** (assignment, L13100–L13100)
  - Signature: `t`
- **MisoraApp._draw_single_pixel_ruler.light** (assignment, L13101–L13101)
  - Signature: `light`
- **MisoraApp._draw_single_pixel_ruler.gutter_bg** (assignment, L13102–L13102)
  - Signature: `gutter_bg`
- **MisoraApp._draw_single_pixel_ruler.gutter_fg** (assignment, L13103–L13103)
  - Signature: `gutter_fg`
- **MisoraApp._draw_single_pixel_ruler.red_zone_bg** (assignment, L13104–L13104)
  - Signature: `red_zone_bg`
- **MisoraApp._draw_single_pixel_ruler.red_fg** (assignment, L13105–L13105)
  - Signature: `red_fg`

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
- Previous: `MisoraApp._update_box0_char_counter.lines` (L12677–L12677)
- Next: `MisoraApp._build_xuat_batch_targets` (L13185–L13258)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 12658–12681
```text
                ),
                label=f"Edit {self.current_file_path.name if self.current_file_path else 'text'}"
            )
            self._plain_text_content = new_content
            if self.current_file_path and self.current_file_path in self.open_documents:
                self.open_documents[self.current_file_path]["plain_text"] = new_content
            self._mark_document_dirty(self.current_file_path)
            self._auto_resize_dialogue_box()
            self._highlight_ngui_tags()
            self._highlight_dialogue_matches()
            self._update_gutter_clean()
            self._update_char_overflow_indicator(new_content)
            return True

    def _update_box0_char_counter(self) -> None:
        if not hasattr(self, "lbl_box0_summary_len") or not hasattr(self, "txt_box0_summary"):
            return
        txt = self.txt_box0_summary.get("1.0", "end-1c")
        chars = len(txt)
        lines = txt.count("\n") + (1 if txt else 0)
        self.lbl_box0_summary_len.config(
            text=f"Summary: {chars} chars | {lines} lines (In-game display: ~3-4 lines)"
        )

```
### After — source lines 13185–13208
```text
    def _build_xuat_batch_targets(
        self,
        doc: Any,
        boxes_or_indices: Iterable[Any],
        orig_jp_map: Dict[int, str],
    ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:
        """Resolve modified boxes/indices to deterministic BatchSyncTargets and caller metadata."""
        targets: List[BatchSyncTarget] = []
        meta: Dict[str, Any] = {
            "uid_to_indices": {},
            "index_to_uid": {},
            "token_to_indices": {},
            "token_to_uid": {},
            "ineligible_indices": set(),
            "ineligible_uids": set(),
            "ineligible_box_count": 0,
        }
        ineligible_tokens: Set[str] = set()
        boxes = getattr(doc, "boxes", None) if doc else None
        for seq, item in enumerate(boxes_or_indices):
            if isinstance(item, int):
                b_idx = item
                if not boxes or not (0 <= b_idx < len(boxes)):
                    meta["ineligible_indices"].add(b_idx)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
