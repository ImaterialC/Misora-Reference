# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `24` — original lines `11225:1` to `11690:3`
- Original byte range: `[ 522096, 544966 )`
- Exact source file: `misora_part_024_L11225-L11690.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6425` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._populate_as_card_body`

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
### `MisoraApp._populate_as_card_body` (function, L11225–L11266)
```text
    def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:
        """Write read-only 54d x 3 dialogue body with zero red overflow markers."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[box_idx]
        t = self.theme
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._populate_as_card_body** (function, L11225–L11266)
  - Signature: `def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`
  - Called by: `MisoraApp._bind_as_pool_card`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._patch_as_visible_card_body`
  - `self`/`cls` attributes referenced: `_as_body_h`, `_as_body_w`, `_configure_editor_rich_tags`, `_get_dialogue_font_tuple`, `active_search_options`, `current_doc`, `prefs`, `search_engine`, `theme`
- **MisoraApp._populate_as_card_body.box** (assignment, L11229–L11229)
  - Signature: `box`
- **MisoraApp._populate_as_card_body.t** (assignment, L11230–L11230)
  - Signature: `t`
- **MisoraApp._populate_as_card_body.d_fam** (assignment, L11231–L11231)
  - Signature: `d_fam`
- **MisoraApp._populate_as_card_body.d_sz** (assignment, L11232–L11232)
  - Signature: `d_sz`
- **MisoraApp._populate_as_card_body.d_font_tuple** (assignment, L11233–L11233)
  - Signature: `d_font_tuple`
- **MisoraApp._populate_as_card_body.editor_fg** (assignment, L11234–L11234)
  - Signature: `editor_fg`
- **MisoraApp._populate_as_card_body.txt** (assignment, L11237–L11237)
  - Signature: `txt`
- **MisoraApp._populate_as_card_body.body_text** (assignment, L11250–L11250)
  - Signature: `body_text`
- **MisoraApp._populate_as_card_body.matcher** (assignment, L11260–L11260)
  - Signature: `matcher`
- **MisoraApp._bind_as_pool_card** (function, L11268–L11287)
  - Signature: `def _bind_as_pool_card(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._populate_as_card_body`, `_get_box_uid`
  - Called by: `MisoraApp._layout_as_visible_cards`
  - `self`/`cls` attributes referenced: `_patch_as_card_header`, `_populate_as_card_body`, `current_doc`
- **MisoraApp._bind_as_pool_card.box** (assignment, L11272–L11272)
  - Signature: `box`
- **MisoraApp._bind_as_pool_card.new_uid** (assignment, L11273–L11273)
  - Signature: `new_uid`
- **MisoraApp._bind_as_pool_card.prev_idx** (assignment, L11274–L11274)
  - Signature: `prev_idx`
- **MisoraApp._bind_as_pool_card.prev_uid** (assignment, L11275–L11275)
  - Signature: `prev_uid`
- **MisoraApp._patch_as_visible_card_body** (function, L11289–L11295)
  - Signature: `def _patch_as_visible_card_body(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._populate_as_card_body`
  - Called by: `MisoraApp._on_quick_edit_changed`
  - `self`/`cls` attributes referenced: `_as_visible_cards`, `_patch_as_card_header`, `_populate_as_card_body`
- **MisoraApp._patch_as_visible_card_body.card** (assignment, L11291–L11291)
  - Signature: `card`
- **MisoraApp._patch_as_visible_card_header** (function, L11297–L11302)
  - Signature: `def _patch_as_visible_card_header(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp.on_toggle_lock_current_box`
  - `self`/`cls` attributes referenced: `_as_visible_cards`, `_patch_as_card_header`
- **MisoraApp._patch_as_visible_card_header.card** (assignment, L11299–L11299)
  - Signature: `card`
- **MisoraApp._refresh_as_visible_selection_slots** (function, L11304–L11312)
  - Signature: `def _refresh_as_visible_selection_slots(self) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`
  - Called by: `MisoraApp._on_as_box0_sel_click`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp.on_select_whole_story`
  - `self`/`cls` attributes referenced: `_as_box0_card`, `_as_visible_cards`, `_patch_as_card_header`, `_selected_boxes`, `current_doc`, `var_select_box_mode`
- **MisoraApp._refresh_as_visible_selection_slots.sel_mode** (assignment, L11307–L11307)
  - Signature: `sel_mode`
- **MisoraApp._refresh_as_visible_selection_slots.sel_tok** (assignment, L11308–L11308)
  - Signature: `sel_tok`
- **MisoraApp._sync_as_active_highlight** (function, L11314–L11331)
  - Signature: `def _sync_as_active_highlight(self, force_box0: bool = False) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp._bind_as_box0_card`
  - Called by: `MisoraApp._set_as_active_card`, `MisoraApp.on_toggle_lock_current_box`
  - `self`/`cls` attributes referenced: `_apply_as_card_visual_state`, `_as_highlighted_idx`, `_bind_as_box0_card`, `current_doc`
- **MisoraApp._sync_as_active_highlight.is_box0** (assignment, L11316–L11316)
  - Signature: `is_box0`
- **MisoraApp._sync_as_active_highlight.cur_idx** (assignment, L11317–L11317)
  - Signature: `cur_idx`
- **MisoraApp._sync_as_active_highlight.target_idx** (assignment, L11318–L11318)
  - Signature: `target_idx`
- **MisoraApp._sync_as_active_highlight.box0** (assignment, L11320–L11320)
  - Signature: `box0`
- **MisoraApp._sync_as_active_highlight.vis_cards** (assignment, L11325–L11325)
  - Signature: `vis_cards`
- **MisoraApp._sync_as_active_highlight.is_active** (assignment, L11328–L11328)
  - Signature: `is_active`
- **MisoraApp._set_as_active_card** (function, L11333–L11335)
  - Signature: `def _set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None:`
  - Calls: `MisoraApp._sync_as_active_highlight`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`
  - `self`/`cls` attributes referenced: `_sync_as_active_highlight`
- **MisoraApp._update_as_scrollbar_thumb** (function, L11337–L11346)
  - Signature: `def _update_as_scrollbar_thumb(self, viewport_h: int) -> None:`
  - Calls: `hasattr`, `int`, `max`, `min`, `self.cont_scroll_y.set`, `self.cont_scroll_y.winfo_exists`
  - Called by: `MisoraApp._layout_as_visible_cards`
  - `self`/`cls` attributes referenced: `_as_scroll_y`, `_as_total_height`, `cont_scroll_y`
- **MisoraApp._update_as_scrollbar_thumb.total** (assignment, L11340–L11340)
  - Signature: `total`
- **MisoraApp._update_as_scrollbar_thumb.first** (assignment, L11344–L11344)
  - Signature: `first`
- **MisoraApp._update_as_scrollbar_thumb.last** (assignment, L11345–L11345)
  - Signature: `last`
- **MisoraApp._layout_as_visible_cards** (function, L11348–L11463)
  - Signature: `def _layout_as_visible_cards(          self,          viewport_w_override: Optional[int] = None,          viewport_h_override: Optional[int] = None,          force_rebind: bool = False,      ) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp._bind_as_box0_card`, `MisoraApp._bind_as_pool_card`, `MisoraApp._ensure_as_box0_card`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._update_as_scrollbar_thumb`, `_get_box_uid`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_mousewheel`, `MisoraApp._on_as_scrollbar`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_apply_as_card_visual_state`, `_as_body_w`, `_as_box0_card`, `_as_card_pool`, `_as_highlighted_idx`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_as_visible_cards`, `_bind_as_box0_card`, `_bind_as_pool_card`, `_ensure_as_box0_card`, `_ensure_as_pool_capacity`, `_get_as_viewport_size`, `_update_as_scrollbar_thumb`, `cont_canvas`, `current_box_idx`, `current_doc`
- **MisoraApp._layout_as_visible_cards.vw** (assignment, L11372–L11372)
  - Signature: `vw`
- **MisoraApp._layout_as_visible_cards.vh** (assignment, L11374–L11374)
  - Signature: `vh`
- **MisoraApp._layout_as_visible_cards.max_scroll** (assignment, L11376–L11376)
  - Signature: `max_scroll`
- **MisoraApp._layout_as_visible_cards.card_w** (assignment, L11380–L11380)
  - Signature: `card_w`
- **MisoraApp._layout_as_visible_cards.pad_x** (assignment, L11381–L11381)
  - Signature: `pad_x`
- **MisoraApp._layout_as_visible_cards.top_edge** (assignment, L11382–L11382)
  - Signature: `top_edge`
- **MisoraApp._layout_as_visible_cards.bot_edge** (assignment, L11383–L11383)
  - Signature: `bot_edge`
- **MisoraApp._layout_as_visible_cards.dlg_start_slot** (assignment, L11386–L11386)
  - Signature: `dlg_start_slot`
- **MisoraApp._layout_as_visible_cards.dlg_start_slot** (assignment, L11388–L11388)
  - Signature: `dlg_start_slot`
- **MisoraApp._layout_as_visible_cards.b0_top** (assignment, L11389–L11389)
  - Signature: `b0_top`
- **MisoraApp._layout_as_visible_cards.b0_h** (assignment, L11390–L11390)
  - Signature: `b0_h`
- **MisoraApp._layout_as_visible_cards.box0** (assignment, L11391–L11391)
  - Signature: `box0`
- **MisoraApp._layout_as_visible_cards.was_box0** (assignment, L11392–L11392)
  - Signature: `was_box0`
- **MisoraApp._layout_as_visible_cards.is_box0_now** (assignment, L11393–L11393)
  - Signature: `is_box0_now`
- **MisoraApp._layout_as_visible_cards.desired_slots** (assignment, L11406–L11406)
  - Signature: `desired_slots`
- **MisoraApp._layout_as_visible_cards.dlg_offsets** (assignment, L11408–L11408)
  - Signature: `dlg_offsets`
- **MisoraApp._layout_as_visible_cards.first_rel** (assignment, L11409–L11409)
  - Signature: `first_rel`
- **MisoraApp._layout_as_visible_cards.s_idx** (assignment, L11411–L11411)
  - Signature: `s_idx`
- **MisoraApp._layout_as_visible_cards.s_top** (assignment, L11412–L11412)
  - Signature: `s_top`
- **MisoraApp._layout_as_visible_cards.s_h** (assignment, L11413–L11413)
  - Signature: `s_h`
- **MisoraApp._layout_as_visible_cards.desired_by_box** (assignment, L11423–L11423)
  - Signature: `desired_by_box`
- **MisoraApp._layout_as_visible_cards.reused_cards** (assignment, L11424–L11424)
  - Signature: `reused_cards`
- **MisoraApp._layout_as_visible_cards.free_cards** (assignment, L11425–L11425)
  - Signature: `free_cards`
- **MisoraApp._layout_as_visible_cards.b_idx** (assignment, L11428–L11428)
  - Signature: `b_idx`
- **MisoraApp._layout_as_visible_cards.new_visible** (assignment, L11436–L11436)
  - Signature: `new_visible`
- **MisoraApp._layout_as_visible_cards.b_idx** (assignment, L11438–L11438)
  - Signature: `b_idx`
- **MisoraApp._layout_as_visible_cards.s_top** (assignment, L11439–L11439)
  - Signature: `s_top`
- **MisoraApp._layout_as_visible_cards.s_h** (assignment, L11440–L11440)
  - Signature: `s_h`
- **MisoraApp._layout_as_visible_cards.card** (assignment, L11441–L11441)
  - Signature: `card`
- **MisoraApp._layout_as_visible_cards.card** (assignment, L11445–L11445)
  - Signature: `card`
- **MisoraApp._layout_as_visible_cards.is_active** (assignment, L11450–L11450)
  - Signature: `is_active`
- **MisoraApp._on_as_scrollbar** (function, L11465–L11483)
  - Signature: `def _on_as_scrollbar(self, *args: Any) -> None:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`
  - `self`/`cls` attributes referenced: `_as_scroll_y`, `_as_total_height`, `_get_as_viewport_size`, `_layout_as_visible_cards`
- **MisoraApp._on_as_scrollbar.max_scroll** (assignment, L11470–L11470)
  - Signature: `max_scroll`
- **MisoraApp._on_as_scrollbar.op** (assignment, L11471–L11471)
  - Signature: `op`
- **MisoraApp._on_as_scrollbar.frac** (assignment, L11473–L11473)
  - Signature: `frac`
- **MisoraApp._on_as_scrollbar.count** (assignment, L11479–L11479)
  - Signature: `count`
- **MisoraApp._on_as_scrollbar.what** (assignment, L11480–L11480)
  - Signature: `what`
- **MisoraApp._on_as_scrollbar.step** (assignment, L11481–L11481)
  - Signature: `step`
- **MisoraApp._on_as_mousewheel** (function, L11485–L11499)
  - Signature: `def _on_as_mousewheel(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_card_shift_mousewheel`
  - `self`/`cls` attributes referenced: `_as_scroll_y`, `_as_total_height`, `_get_as_viewport_size`, `_layout_as_visible_cards`, `_on_as_card_shift_mousewheel`
- **MisoraApp._on_as_mousewheel.w** (assignment, L11488–L11488)
  - Signature: `w`
- **MisoraApp._on_as_mousewheel.card** (assignment, L11489–L11489)
  - Signature: `card`
- **MisoraApp._on_as_mousewheel.delta** (assignment, L11492–L11492)
  - Signature: `delta`
- **MisoraApp._on_as_mousewheel.step** (assignment, L11494–L11494)
  - Signature: `step`
- **MisoraApp._on_as_mousewheel.max_scroll** (assignment, L11496–L11496)
  - Signature: `max_scroll`
- **MisoraApp._on_as_card_shift_mousewheel** (function, L11501–L11507)
  - Signature: `def _on_as_card_shift_mousewheel(self, event: tk.Event, card: _AllScriptPoolCard) -> str:`
  - Calls: `abs`, `card.txt_body.winfo_exists`, `card.txt_body.yview_scroll`, `getattr`, `int`
  - Called by: `MisoraApp._on_as_mousewheel`
- **MisoraApp._on_as_card_shift_mousewheel.delta** (assignment, L11503–L11503)
  - Signature: `delta`
- **MisoraApp._on_as_card_shift_mousewheel.step** (assignment, L11505–L11505)
  - Signature: `step`
- **MisoraApp._on_as_card_key_scroll** (function, L11509–L11531)
  - Signature: `def _on_as_card_key_scroll(self, card: _AllScriptPoolCard, direction: str) -> str:`
  - Calls: `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `on_next_box`, `on_prev_box`
- **MisoraApp._on_as_card_key_scroll.line_cnt** (assignment, L11514–L11514)
  - Signature: `line_cnt`
- **MisoraApp._on_as_card_key_scroll.line_cnt** (assignment, L11516–L11516)
  - Signature: `line_cnt`
- **MisoraApp._on_as_card_sel_click** (function, L11533–L11543)
  - Signature: `def _on_as_card_sel_click(self, card: _AllScriptPoolCard) -> str:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._update_dialogue_select_box_ui`
  - `self`/`cls` attributes referenced: `_patch_as_card_header`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `var_select_box_mode`
- **MisoraApp._on_as_card_sel_click.box_idx** (assignment, L11534–L11534)
  - Signature: `box_idx`
- **MisoraApp._on_as_card_lock_click** (function, L11545–L11551)
  - Signature: `def _on_as_card_lock_click(self, card: _AllScriptPoolCard) -> str:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_card_lock`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_on_toggle_card_lock`
- **MisoraApp._on_as_card_lock_click.box_idx** (assignment, L11546–L11546)
  - Signature: `box_idx`
- **MisoraApp._on_as_box0_sel_click** (function, L11553–L11562)
  - Signature: `def _on_as_box0_sel_click(self) -> str:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `var_select_box_mode`
- **MisoraApp._on_as_box0_click** (function, L11564–L11575)
  - Signature: `def _on_as_box0_click(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_refresh_mtl_drawer_box`, `_refresh_quick_edit_pane`, `_set_as_active_card`, `_sync_header_controls_for_card`, `_update_char_overflow_indicator`, `_update_raw_view`, `current_box_idx`, `current_doc`, `is_box0_active`
- **MisoraApp._on_as_box0_click.old_idx** (assignment, L11568–L11568)
  - Signature: `old_idx`
- **MisoraApp._on_as_box0_double_click** (function, L11577–L11583)
  - Signature: `def _on_as_box0_double_click(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_continuous_view`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_on_toggle_continuous_view`, `current_doc`, `is_box0_active`, `var_continuous_view`
- **MisoraApp._on_as_card_click** (function, L11585–L11598)
  - Signature: `def _on_as_card_click(self, card: _AllScriptPoolCard) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_refresh_mtl_drawer_box`, `_refresh_quick_edit_pane`, `_set_as_active_card`, `_sync_header_controls_for_card`, `_update_char_overflow_indicator`, `_update_raw_view`, `current_box_idx`, `current_doc`, `is_box0_active`
- **MisoraApp._on_as_card_click.box_idx** (assignment, L11586–L11586)
  - Signature: `box_idx`
- **MisoraApp._on_as_card_click.old_idx** (assignment, L11590–L11590)
  - Signature: `old_idx`
- **MisoraApp._on_as_card_double_click** (function, L11600–L11608)
  - Signature: `def _on_as_card_double_click(self, card: _AllScriptPoolCard) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_continuous_view`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_on_toggle_continuous_view`, `current_box_idx`, `current_doc`, `is_box0_active`, `var_continuous_view`
- **MisoraApp._on_as_card_double_click.box_idx** (assignment, L11601–L11601)
  - Signature: `box_idx`
- **MisoraApp._render_continuous_view** (function, L11610–L11689)
  - Signature: `def _render_continuous_view(self) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._highlight_ngui_tags_for_widget`, `MisoraApp._is_widget_packed`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`, `MisoraApp._redraw_pixel_rulers`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._update_views`, `MisoraApp.on_box_new`
  - `self`/`cls` attributes referenced: `_all_script_block_ranges`, `_all_script_body_ends`, `_all_script_body_starts`, `_all_script_line_to_box`, `_all_script_lock_ranges`, `_all_script_render_images`, `_all_script_sel_ranges`, `_as_body_w`, `_as_highlighted_idx`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_card_widgets`, `_compute_as_card_metrics`, `_ensure_as_pool_capacity`, `_get_as_viewport_size`, `_highlight_ngui_tags_for_widget`, `_is_widget_packed`, `_layout_as_visible_cards`, `_on_as_scrollbar`, `_on_continuous_vscroll`, `_plain_text_content`, `_rebuild_as_slots`, `_redraw_pixel_rulers`, `_suppress_continuous_events`, `cont_canvas`, `cont_scroll_y`, `cont_stream_frame`, `current_doc`, `gutter_cont`, `is_bundle_file`, `prefs`, `theme`, `txt_all_script`, `txt_continuous`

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
- Previous: `MisoraApp._patch_as_card_header.is_active` (L11222–L11222)
- Next: `MisoraApp._focus_continuous_box` (L11691–L11750)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 11201–11224
```text
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        sel_mode = bool(self.var_select_box_mode.get())
        sel_tok = ("[x] " if box_idx in self._selected_boxes else "[ ] ") if sel_mode else "    "
        is_locked = self.is_box_locked(box_idx)
        lk_tok = "🔒" if is_locked else "🔓"

        card.lbl_sel.config(text=sel_tok)
        card.lbl_lock.config(text=lk_tok)
        card.lbl_speaker.config(
            text=box.speaker if box.speaker else "(Narration)",
            font=(d_fam, max(9, d_sz - 1), "bold") if box.speaker else (d_fam, max(8, d_sz - 2), "italic"),
        )
        card.lbl_voice.config(
            text=f"♪ {box.voice_cue}" if box.voice_cue else "",
            font=("Segoe UI", max(7, d_sz - 3)),
        )
        card.lbl_segs.config(
            text=f"[{len(box.segs)} segs]" if len(box.segs) > 1 else "",
            font=("Segoe UI", max(7, d_sz - 3), "bold"),
        )
        is_active = (not getattr(self, "is_box0_active", False)) and (self.current_box_idx == box_idx)
        self._apply_as_card_visual_state(card, is_active)

```
### After — source lines 11691–11714
```text
    def _focus_continuous_box(
        self,
        box_idx: int,
        move_cursor: bool = True,
        char_offset: int = 0,
        explicit_span: Optional[Tuple[int, int]] = None
    ) -> None:
        """Scroll virtualized All Script to `box_idx`, highlight in-place, and sync metadata (Guardrail #3)."""
        if not self.current_doc:
            return

        total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        if box_idx == -1:
            self.is_box0_active = True
            target_idx = -1
        else:
            self.is_box0_active = False
            self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
            target_idx = self.current_box_idx

        # Scroll virtualized list to bring target slot into view
        as_slots = getattr(self, "_as_slots", ())
        as_offsets = getattr(self, "_as_slot_offsets", ())
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
