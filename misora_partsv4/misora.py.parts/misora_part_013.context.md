# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `13` — original lines `5845:1` to `6337:3`
- Original byte range: `[ 267366, 289638 )`
- Exact source file: `misora_part_013_L5845-L6337.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6463` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._open_speaker_autocomplete`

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
### `MisoraApp._open_speaker_autocomplete` (function, L5845–L5893)
```text
    def _open_speaker_autocomplete(self) -> None:
        """Open or refresh the lightweight Google-style speaker autocomplete popup beneath entry_speaker."""
        if getattr(self, "_destroyed", False):
            return
        if getattr(self, "is_box0_active", False) or not self.current_doc or not self.current_doc.boxes:
            return
        if not hasattr(self, "entry_speaker") or not self.entry_speaker.winfo_exists():
            return
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._open_speaker_autocomplete** (function, L5845–L5893)
  - Signature: `def _open_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.withdraw`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_focus_in`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_on_speaker_escape`, `_on_speaker_focus_out`, `_refresh_speaker_autocomplete`, `_speaker_ac_initial_text`, `_speaker_ac_user_typed`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_navigated`, `current_doc`, `entry_speaker`, `speaker_var`, `theme`
- **MisoraApp._open_speaker_autocomplete.t** (assignment, L5857–L5857)
  - Signature: `t`
- **MisoraApp._open_speaker_autocomplete.editor_fg** (assignment, L5858–L5858)
  - Signature: `editor_fg`
- **MisoraApp._open_speaker_autocomplete.hl_fg** (assignment, L5859–L5859)
  - Signature: `hl_fg`
- **MisoraApp._open_speaker_autocomplete.popup** (assignment, L5861–L5861)
  - Signature: `popup`
- **MisoraApp._open_speaker_autocomplete.lb** (assignment, L5867–L5879)
  - Signature: `lb`
- **MisoraApp._get_monitor_work_area** (function, L5895–L5905)
  - Signature: `def _get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]:`
  - Calls: `_get_work_area`, `int`, `self.winfo_screenheight`, `self.winfo_screenwidth`
  - Called by: `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `winfo_screenheight`, `winfo_screenwidth`
- **MisoraApp._get_monitor_work_area.sw** (assignment, L5901–L5901)
  - Signature: `sw`
- **MisoraApp._get_monitor_work_area.sh** (assignment, L5902–L5902)
  - Signature: `sh`
- **MisoraApp._refresh_speaker_autocomplete** (function, L5907–L5943)
  - Signature: `def _refresh_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._get_monitor_work_area`, `MisoraApp._get_speaker_autocomplete_candidates`, `MisoraApp._is_speaker_popup_open`, `MisoraApp.deiconify`
  - Called by: `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_get_monitor_work_area`, `_get_speaker_autocomplete_candidates`, `_is_speaker_popup_open`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_items`, `_speaker_popup_navigated`, `entry_speaker`, `speaker_var`
- **MisoraApp._refresh_speaker_autocomplete.popup** (assignment, L5911–L5911)
  - Signature: `popup`
- **MisoraApp._refresh_speaker_autocomplete.lb** (assignment, L5912–L5912)
  - Signature: `lb`
- **MisoraApp._refresh_speaker_autocomplete.cur_txt** (assignment, L5916–L5916)
  - Signature: `cur_txt`
- **MisoraApp._refresh_speaker_autocomplete.candidates** (assignment, L5917–L5917)
  - Signature: `candidates`
- **MisoraApp._refresh_speaker_autocomplete.raw_x** (assignment, L5931–L5931)
  - Signature: `raw_x`
- **MisoraApp._refresh_speaker_autocomplete.raw_y** (assignment, L5932–L5932)
  - Signature: `raw_y`
- **MisoraApp._refresh_speaker_autocomplete.w** (assignment, L5933–L5933)
  - Signature: `w`
- **MisoraApp._refresh_speaker_autocomplete.row_h** (assignment, L5934–L5934)
  - Signature: `row_h`
- **MisoraApp._refresh_speaker_autocomplete.h** (assignment, L5935–L5935)
  - Signature: `h`
- **MisoraApp._refresh_speaker_autocomplete.x** (assignment, L5937–L5937)
  - Signature: `x`
- **MisoraApp._refresh_speaker_autocomplete.y** (assignment, L5938–L5938)
  - Signature: `y`
- **MisoraApp._close_speaker_autocomplete** (function, L5945–L5964)
  - Signature: `def _close_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp.withdraw`
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._flush_active_widget`, `MisoraApp._jump_to_speaker`, `MisoraApp._on_speaker_dropdown_clicked`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_escape`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp._teardown_app_resources`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `_speaker_focus_out_after_id`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_items`, `_speaker_popup_navigated`, `after_cancel`
- **MisoraApp._close_speaker_autocomplete.popup** (assignment, L5953–L5953)
  - Signature: `popup`
- **MisoraApp._on_speaker_focus_in** (function, L5966–L5976)
  - Signature: `def _on_speaker_focus_in(self) -> None:`
  - Calls: `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_open_speaker_autocomplete`, `_speaker_focus_out_after_id`, `_suppress_speaker_popup`, `after_cancel`
- **MisoraApp._on_speaker_entry_clicked** (function, L5978–L5982)
  - Signature: `def _on_speaker_entry_clicked(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_open_speaker_autocomplete`
- **MisoraApp._on_speaker_key_release** (function, L5984–L5999)
  - Signature: `def _on_speaker_key_release(self, event: Optional[tk.Event]) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_open_speaker_autocomplete`, `_refresh_speaker_autocomplete`, `_speaker_ac_user_typed`, `speaker_var`
- **MisoraApp._on_speaker_key_release.keysym** (assignment, L5986–L5986)
  - Signature: `keysym`
- **MisoraApp._on_speaker_nav_down** (function, L6001–L6013)
  - Signature: `def _on_speaker_nav_down(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_open_speaker_autocomplete`, `_speaker_popup_navigated`
- **MisoraApp._on_speaker_nav_down.lb** (assignment, L6004–L6004)
  - Signature: `lb`
- **MisoraApp._on_speaker_nav_down.sel** (assignment, L6006–L6006)
  - Signature: `sel`
- **MisoraApp._on_speaker_nav_down.idx** (assignment, L6007–L6007)
  - Signature: `idx`
- **MisoraApp._on_speaker_nav_up** (function, L6015–L6027)
  - Signature: `def _on_speaker_nav_up(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_speaker_popup_navigated`
- **MisoraApp._on_speaker_nav_up.lb** (assignment, L6018–L6018)
  - Signature: `lb`
- **MisoraApp._on_speaker_nav_up.sel** (assignment, L6020–L6020)
  - Signature: `sel`
- **MisoraApp._on_speaker_nav_up.idx** (assignment, L6021–L6021)
  - Signature: `idx`
- **MisoraApp._on_speaker_enter** (function, L6029–L6042)
  - Signature: `def _on_speaker_enter(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`
  - `self`/`cls` attributes referenced: `_accept_speaker_autocomplete_selection`, `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_is_speaker_popup_open`
- **MisoraApp._on_speaker_enter.lb** (assignment, L6030–L6030)
  - Signature: `lb`
- **MisoraApp._on_speaker_escape** (function, L6044–L6046)
  - Signature: `def _on_speaker_escape(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`
- **MisoraApp._on_speaker_listbox_click** (function, L6048–L6054)
  - Signature: `def _on_speaker_listbox_click(self, event: tk.Event) -> None:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`
  - `self`/`cls` attributes referenced: `_accept_speaker_autocomplete_selection`
- **MisoraApp._on_speaker_listbox_click.lb** (assignment, L6049–L6049)
  - Signature: `lb`
- **MisoraApp._on_speaker_listbox_click.idx** (assignment, L6051–L6051)
  - Signature: `idx`
- **MisoraApp._accept_speaker_autocomplete_selection** (function, L6056–L6075)
  - Signature: `def _accept_speaker_autocomplete_selection(self) -> Optional[str]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_listbox_click`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_restore_speaker_entry_focus`, `_suppress_speaker_popup`, `after_idle`, `speaker_var`
- **MisoraApp._accept_speaker_autocomplete_selection.lb** (assignment, L6057–L6057)
  - Signature: `lb`
- **MisoraApp._accept_speaker_autocomplete_selection.items** (assignment, L6058–L6058)
  - Signature: `items`
- **MisoraApp._accept_speaker_autocomplete_selection.chosen_val** (assignment, L6059–L6059)
  - Signature: `chosen_val`
- **MisoraApp._accept_speaker_autocomplete_selection.sel** (assignment, L6061–L6061)
  - Signature: `sel`
- **MisoraApp._accept_speaker_autocomplete_selection.idx** (assignment, L6062–L6062)
  - Signature: `idx`
- **MisoraApp._accept_speaker_autocomplete_selection.chosen_val** (assignment, L6064–L6064)
  - Signature: `chosen_val`
- **MisoraApp._restore_speaker_entry_focus** (function, L6077–L6095)
  - Signature: `def _restore_speaker_entry_focus(self) -> None:`
  - Calls: `getattr`, `hasattr`, `self.entry_speaker.cget`, `self.entry_speaker.focus_force`, `self.entry_speaker.icursor`, `self.entry_speaker.winfo_exists`, `str`
  - `self`/`cls` attributes referenced: `entry_speaker`
- **MisoraApp._on_speaker_focus_out** (function, L6097–L6106)
  - Signature: `def _on_speaker_focus_out(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `getattr`, `self.after`, `self.after_cancel`
  - `self`/`cls` attributes referenced: `_on_speaker_focus_out_deferred`, `_speaker_focus_out_after_id`, `after`, `after_cancel`
- **MisoraApp._on_speaker_focus_out_deferred** (function, L6108–L6119)
  - Signature: `def _on_speaker_focus_out_deferred(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_widget_in_speaker_popup`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_is_widget_in_speaker_popup`, `_speaker_focus_out_after_id`, `focus_get`
- **MisoraApp._on_speaker_focus_out_deferred.focused** (assignment, L6113–L6113)
  - Signature: `focused`
- **MisoraApp._on_speaker_focus_out_deferred.focused** (assignment, L6115–L6115)
  - Signature: `focused`
- **MisoraApp._on_speaker_virtual_edit** (function, L6121–L6125)
  - Signature: `def _on_speaker_virtual_edit(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_commit_speaker_edit`, `_is_speaker_popup_open`, `_refresh_speaker_autocomplete`
- **MisoraApp._assign_speaker_to_current_box** (function, L6127–L6131)
  - Signature: `def _assign_speaker_to_current_box(self, new_speaker: str) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
  - `self`/`cls` attributes referenced: `_commit_speaker_edit`, `speaker_var`
- **MisoraApp._append_speaker_attribute** (function, L6133–L6138)
  - Signature: `def _append_speaker_attribute(self, attr_suffix: str) -> None:`
  - Calls: `MisoraApp._on_speaker_edited`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_on_speaker_edited`, `show_toast`, `speaker_var`
- **MisoraApp._append_speaker_attribute.cur** (assignment, L6134–L6134)
  - Signature: `cur`
- **MisoraApp._append_speaker_attribute.new_val** (assignment, L6135–L6135)
  - Signature: `new_val`
- **MisoraApp._prompt_append_speaker_attribute** (function, L6140–L6176)
  - Signature: `def _prompt_append_speaker_attribute(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `theme`
- **MisoraApp._prompt_append_speaker_attribute.t** (assignment, L6142–L6142)
  - Signature: `t`
- **MisoraApp._prompt_append_speaker_attribute.dlg** (assignment, L6143–L6143)
  - Signature: `dlg`
- **MisoraApp._prompt_append_speaker_attribute.var_attr** (assignment, L6153–L6153)
  - Signature: `var_attr`
- **MisoraApp._prompt_append_speaker_attribute.ent** (assignment, L6154–L6154)
  - Signature: `ent`
- **MisoraApp._prompt_append_speaker_attribute.btn_row** (assignment, L6159–L6159)
  - Signature: `btn_row`
- **MisoraApp._prompt_append_speaker_attribute._safe_close** (function, L6162–L6164)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None):`
  - Calls: `dlg.destroy`, `safe_grab_release`
- **MisoraApp._prompt_append_speaker_attribute._commit** (function, L6166–L6170)
  - Signature: `def _commit():`
  - Calls: `_safe_close`, `self._append_speaker_attribute`, `var_attr.get`, `var_attr.get.strip`
  - `self`/`cls` attributes referenced: `_append_speaker_attribute`
- **MisoraApp._prompt_append_speaker_attribute._commit.val** (assignment, L6167–L6167)
  - Signature: `val`
- **MisoraApp._is_widget_packed** (function, L6181–L6186)
  - Signature: `@staticmethod      def _is_widget_packed(w: tk.Widget) -> bool:`
  - Calls: `bool`, `w.pack_info`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._get_active_text_widget`, `MisoraApp._hide_dialogue_preview_and_restore_editor`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._on_toggle_ngui_ribbon`, `MisoraApp._rebuild_quick_edit_widgets`, `MisoraApp._render_continuous_view`, `MisoraApp._set_left_panel_visible`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_bottom_tab`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp._update_views`
- **MisoraApp._on_toggle_line_numbers** (function, L6188–L6239)
  - Signature: `def _on_toggle_line_numbers(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp._update_gutter_clean`, `MisoraApp.show_toast`, `_ReplaceRowProxy.pack`, `_ReplaceRowProxy.pack_forget`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_is_widget_packed`, `_redraw_pixel_rulers`, `_save_user_prefs`, `_sync_gd_scroll_bounds`, `_update_gutter_clean`, `cont_canvas`, `gd_inner`, `gutter_clean`, `gutter_cont`, `show_line_numbers`, `show_toast`, `txt_continuous`, `txt_dialogue`, `var_show_line_numbers`
- **MisoraApp._on_toggle_line_numbers.visible** (assignment, L6190–L6190)
  - Signature: `visible`
- **MisoraApp._on_toggle_line_numbers.gutter** (assignment, L6209–L6209)
  - Signature: `gutter`
- **MisoraApp._on_toggle_line_numbers.txt** (assignment, L6210–L6210)
  - Signature: `txt`
- **MisoraApp._on_toggle_column_ruler** (function, L6241–L6271)
  - Signature: `def _on_toggle_column_ruler(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_is_widget_packed`, `_redraw_pixel_rulers`, `_save_user_prefs`, `_sync_gd_scroll_bounds`, `clean_editor_row`, `cont_editor_row`, `gd_inner`, `ruler_clean`, `ruler_cont`, `show_column_ruler`, `show_toast`, `var_show_column_ruler`
- **MisoraApp._on_toggle_column_ruler.visible** (assignment, L6243–L6243)
  - Signature: `visible`
- **MisoraApp._update_gutter_clean** (function, L6273–L6286)
  - Signature: `def _update_gutter_clean(self) -> None:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_apply_gutter_overflow_tag`, `gutter_clean`, `txt_dialogue`
- **MisoraApp._update_gutter_clean.total_lines** (assignment, L6278–L6278)
  - Signature: `total_lines`
- **MisoraApp._update_gutter_clean.numbers** (assignment, L6279–L6279)
  - Signature: `numbers`
- **MisoraApp._sync_continuous_gutter_scroll** (function, L6288–L6294)
  - Signature: `def _sync_continuous_gutter_scroll(self, *args) -> None:`
  - Calls: `hasattr`, `self.gutter_cont.yview_moveto`
  - `self`/`cls` attributes referenced: `gutter_cont`, `show_line_numbers`
- **MisoraApp._on_continuous_vscroll** (function, L6296–L6303)
  - Signature: `def _on_continuous_vscroll(self, *args) -> None:`
  - Calls: `hasattr`, `self.gutter_cont.yview`, `self.txt_continuous.yview`
  - `self`/`cls` attributes referenced: `gutter_cont`, `show_line_numbers`, `txt_continuous`
- **MisoraApp._highlight_secret_whitespace** (function, L6305–L6310)
  - Signature: `def _highlight_secret_whitespace(self, text_widget: tk.Text) -> None:`
  - Calls: `text_widget.tag_remove`
  - Called by: `MisoraApp._update_views`
- **MisoraApp._shortcut_wrap** (function, L6315–L6317)
  - Signature: `def _shortcut_wrap(self, open_tag: str, close_tag: str) -> str:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `apply_ngui_wrapper`
- **MisoraApp._shortcut_undo** (function, L6319–L6321)
  - Signature: `def _shortcut_undo(self) -> str:`
  - Calls: `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `on_undo`
- **MisoraApp._shortcut_redo** (function, L6323–L6325)
  - Signature: `def _shortcut_redo(self) -> str:`
  - Calls: `MisoraApp.on_redo`
  - `self`/`cls` attributes referenced: `on_redo`
- **MisoraApp._set_ribbon_colors** (function, L6327–L6336)
  - Signature: `def _set_ribbon_colors(self, primary_hex: str, secondary_hex: str) -> None:`
  - Calls: `HEX_COLOR_RE.match`, `hasattr`, `primary_hex.lower`, `secondary_hex.lower`, `self.btn_ribbon_swatch.configure`
  - `self`/`cls` attributes referenced: `_active_ngui_color`, `_active_ngui_grad_end`, `btn_ribbon_swatch`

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
- Previous: `MisoraApp._get_speaker_autocomplete_candidates.val_l` (L5838–L5838)
- Next: `MisoraApp._apply_active_ribbon_color` (L6338–L6340)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 5821–5844
```text
        if self.current_doc:
            for act in sorted(self.current_doc.actors()):
                if act and act not in seen_vals:
                    seen_vals.add(act)
                    items.append((act, act))
        if "{playername}" not in seen_vals and "{0}" not in seen_vals:
            items.append(("{playername}", "{playername}"))
        items.append(("(Narration — Clear Speaker)", ""))

        q = (filter_text or "").strip().lower()
        if not q:
            return items

        prefix_hits: List[Tuple[str, str]] = []
        substr_hits: List[Tuple[str, str]] = []
        for label, val in items:
            lbl_l = label.lower()
            val_l = val.lower()
            if lbl_l.startswith(q) or (val_l and val_l.startswith(q)):
                prefix_hits.append((label, val))
            elif q in lbl_l or (val_l and q in val_l):
                substr_hits.append((label, val))
        return prefix_hits + substr_hits

```
### After — source lines 6338–6361
```text
    def _apply_active_ribbon_color(self) -> None:
        code = self._active_ngui_color[1:].upper()
        self.apply_ngui_wrapper(f"[{code}]", "[-]")

    def _apply_active_ribbon_gradient(self) -> None:
        c0 = self._active_ngui_color[1:].upper()
        c1 = self._active_ngui_grad_end[1:].upper()
        self.apply_ngui_wrapper(f"[{c0}-{c1}]", "[-]")

    def on_open_color_picker(self) -> None:
        self.logger.info(
            "UI / Theme / Config",
            f"Opening NGUI Color & Gradient Picker (primary={self._active_ngui_color}, secondary={self._active_ngui_grad_end})",
        )
        if self._color_picker_win is not None and self._color_picker_win.winfo_exists():
            self._color_picker_win.lift()
            self._color_picker_win.focus_set()
            return
        self._color_picker_win = NguiColorPickerPopup(
            self,
            primary_hex=self._active_ngui_color,
            secondary_hex=self._active_ngui_grad_end,
        )

```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
