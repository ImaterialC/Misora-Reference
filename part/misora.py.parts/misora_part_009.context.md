# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `9` — original lines `5639:1` to `6410:3`
- Original byte range: `[ 258467, 293403 )`
- Exact source file: `misora_part_009_L5639-L6410.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `section_comment`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10247` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`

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

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_debug_settings_changed** (function, L5642–L5653)
  - Signature: `def _on_debug_settings_changed(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `logger`, `var_log_categories`, `var_log_level`, `var_log_to_file`
- **MisoraApp._on_debug_settings_changed.cats** (assignment, L5643–L5643)
  - Signature: `cats`
- **MisoraApp._sync_debug_menu_states** (function, L5655–L5661)
  - Signature: `def _sync_debug_menu_states(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `self.debug_menu.entryconfig`
  - `self`/`cls` attributes referenced: `_idx_clear_log`, `_idx_open_log`, `debug_menu`
- **MisoraApp._sync_debug_menu_states.exists_state** (assignment, L5656–L5656)
  - Signature: `exists_state`
- **MisoraApp._on_open_debug_log_file** (function, L5663–L5673)
  - Signature: `def _on_open_debug_log_file(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `messagebox.showinfo`, `os.startfile`, `self.logger.error`, `str`, `subprocess.Popen`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._on_clear_debug_log_file** (function, L5675–L5678)
  - Signature: `def _on_clear_debug_log_file(self) -> None:`
  - Calls: `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `logger`, `show_toast`
- **MisoraApp._on_speaker_dropdown_clicked** (function, L5683–L5731)
  - Signature: `def _on_speaker_dropdown_clicked(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `btn_speaker_dropdown`, `current_doc`, `theme`
- **MisoraApp._on_speaker_dropdown_clicked.counts** (assignment, L5692–L5692)
  - Signature: `counts`
- **MisoraApp._on_speaker_dropdown_clicked.sp** (assignment, L5694–L5694)
  - Signature: `sp`
- **MisoraApp._on_speaker_dropdown_clicked.t** (assignment, L5697–L5697)
  - Signature: `t`
- **MisoraApp._on_speaker_dropdown_clicked.panel_fg** (assignment, L5698–L5698)
  - Signature: `panel_fg`
- **MisoraApp._on_speaker_dropdown_clicked.menu** (assignment, L5699–L5706)
  - Signature: `menu`
- **MisoraApp._on_speaker_dropdown_clicked.actors** (assignment, L5708–L5708)
  - Signature: `actors`
- **MisoraApp._on_speaker_dropdown_clicked.cnt** (assignment, L5710–L5710)
  - Signature: `cnt`
- **MisoraApp._on_speaker_dropdown_clicked.narr_cnt** (assignment, L5717–L5717)
  - Signature: `narr_cnt`
- **MisoraApp._on_speaker_dropdown_clicked.x** (assignment, L5727–L5727)
  - Signature: `x`
- **MisoraApp._on_speaker_dropdown_clicked.y** (assignment, L5728–L5728)
  - Signature: `y`
- **MisoraApp._jump_to_speaker** (function, L5733–L5767)
  - Signature: `def _jump_to_speaker(self, speaker_name: str) -> Optional[int]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_focus_continuous_box`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `show_toast`, `var_continuous_view`
- **MisoraApp._jump_to_speaker.matching_indices** (assignment, L5739–L5741)
  - Signature: `matching_indices`
- **MisoraApp._jump_to_speaker.disp** (assignment, L5742–L5742)
  - Signature: `disp`
- **MisoraApp._jump_to_speaker.on_same_speaker** (assignment, L5747–L5751)
  - Signature: `on_same_speaker`
- **MisoraApp._jump_to_speaker.next_idx** (assignment, L5753–L5753)
  - Signature: `next_idx`
- **MisoraApp._jump_to_speaker.next_idx** (assignment, L5755–L5755)
  - Signature: `next_idx`
- **MisoraApp._jump_to_speaker.occ_pos** (assignment, L5764–L5764)
  - Signature: `occ_pos`
- **MisoraApp._jump_to_speaker.occ_total** (assignment, L5765–L5765)
  - Signature: `occ_total`
- **MisoraApp._is_widget_in_speaker_popup** (function, L5769–L5784)
  - Signature: `def _is_widget_in_speaker_popup(self, widget: Optional[tk.Misc]) -> bool:`
  - Calls: `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_focus_out_deferred`
- **MisoraApp._is_widget_in_speaker_popup.popup** (assignment, L5771–L5771)
  - Signature: `popup`
- **MisoraApp._is_widget_in_speaker_popup.cur** (assignment, L5779–L5779)
  - Signature: `cur`
- **MisoraApp._is_widget_in_speaker_popup.cur** (assignment, L5783–L5783)
  - Signature: `cur`
- **MisoraApp._is_speaker_popup_open** (function, L5786–L5793)
  - Signature: `def _is_speaker_popup_open(self) -> bool:`
  - Calls: `bool`, `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`, `MisoraApp._on_speaker_nav_up`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._is_speaker_popup_open.popup** (assignment, L5787–L5787)
  - Signature: `popup`
- **MisoraApp._get_speaker_autocomplete_candidates** (function, L5795–L5821)
  - Signature: `def _get_speaker_autocomplete_candidates(self, filter_text: str) -> List[Tuple[str, str]]:`
  - Calls: `items.append`, `label.lower`, `lbl_l.startswith`, `prefix_hits.append`, `seen_vals.add`, `self.current_doc.actors`, `set`, `sorted`, `strip`, `strip.lower`, `substr_hits.append`, `val.lower`, `val_l.startswith`
  - Called by: `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `current_doc`
- **MisoraApp._get_speaker_autocomplete_candidates.items** (assignment, L5797–L5797)
  - Signature: `items`
- **MisoraApp._get_speaker_autocomplete_candidates.seen_vals** (assignment, L5798–L5798)
  - Signature: `seen_vals`
- **MisoraApp._get_speaker_autocomplete_candidates.q** (assignment, L5808–L5808)
  - Signature: `q`
- **MisoraApp._get_speaker_autocomplete_candidates.prefix_hits** (assignment, L5812–L5812)
  - Signature: `prefix_hits`
- **MisoraApp._get_speaker_autocomplete_candidates.substr_hits** (assignment, L5813–L5813)
  - Signature: `substr_hits`
- **MisoraApp._get_speaker_autocomplete_candidates.lbl_l** (assignment, L5815–L5815)
  - Signature: `lbl_l`
- **MisoraApp._get_speaker_autocomplete_candidates.val_l** (assignment, L5816–L5816)
  - Signature: `val_l`
- **MisoraApp._open_speaker_autocomplete** (function, L5823–L5871)
  - Signature: `def _open_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.withdraw`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_focus_in`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_on_speaker_escape`, `_on_speaker_focus_out`, `_refresh_speaker_autocomplete`, `_speaker_ac_initial_text`, `_speaker_ac_user_typed`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_navigated`, `current_doc`, `entry_speaker`, `speaker_var`, `theme`
- **MisoraApp._open_speaker_autocomplete.t** (assignment, L5835–L5835)
  - Signature: `t`
- **MisoraApp._open_speaker_autocomplete.editor_fg** (assignment, L5836–L5836)
  - Signature: `editor_fg`
- **MisoraApp._open_speaker_autocomplete.hl_fg** (assignment, L5837–L5837)
  - Signature: `hl_fg`
- **MisoraApp._open_speaker_autocomplete.popup** (assignment, L5839–L5839)
  - Signature: `popup`
- **MisoraApp._open_speaker_autocomplete.lb** (assignment, L5845–L5857)
  - Signature: `lb`
- **MisoraApp._get_monitor_work_area** (function, L5873–L5883)
  - Signature: `def _get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]:`
  - Calls: `_get_work_area`, `int`, `self.winfo_screenheight`, `self.winfo_screenwidth`
  - Called by: `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `winfo_screenheight`, `winfo_screenwidth`
- **MisoraApp._get_monitor_work_area.sw** (assignment, L5879–L5879)
  - Signature: `sw`
- **MisoraApp._get_monitor_work_area.sh** (assignment, L5880–L5880)
  - Signature: `sh`
- **MisoraApp._refresh_speaker_autocomplete** (function, L5885–L5921)
  - Signature: `def _refresh_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._get_monitor_work_area`, `MisoraApp._get_speaker_autocomplete_candidates`, `MisoraApp._is_speaker_popup_open`, `MisoraApp.deiconify`
  - Called by: `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_get_monitor_work_area`, `_get_speaker_autocomplete_candidates`, `_is_speaker_popup_open`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_items`, `_speaker_popup_navigated`, `entry_speaker`, `speaker_var`
- **MisoraApp._refresh_speaker_autocomplete.popup** (assignment, L5889–L5889)
  - Signature: `popup`
- **MisoraApp._refresh_speaker_autocomplete.lb** (assignment, L5890–L5890)
  - Signature: `lb`
- **MisoraApp._refresh_speaker_autocomplete.cur_txt** (assignment, L5894–L5894)
  - Signature: `cur_txt`
- **MisoraApp._refresh_speaker_autocomplete.candidates** (assignment, L5895–L5895)
  - Signature: `candidates`
- **MisoraApp._refresh_speaker_autocomplete.raw_x** (assignment, L5909–L5909)
  - Signature: `raw_x`
- **MisoraApp._refresh_speaker_autocomplete.raw_y** (assignment, L5910–L5910)
  - Signature: `raw_y`
- **MisoraApp._refresh_speaker_autocomplete.w** (assignment, L5911–L5911)
  - Signature: `w`
- **MisoraApp._refresh_speaker_autocomplete.row_h** (assignment, L5912–L5912)
  - Signature: `row_h`
- **MisoraApp._refresh_speaker_autocomplete.h** (assignment, L5913–L5913)
  - Signature: `h`
- **MisoraApp._refresh_speaker_autocomplete.x** (assignment, L5915–L5915)
  - Signature: `x`
- **MisoraApp._refresh_speaker_autocomplete.y** (assignment, L5916–L5916)
  - Signature: `y`
- **MisoraApp._close_speaker_autocomplete** (function, L5923–L5942)
  - Signature: `def _close_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp.destroy`, `MisoraApp.withdraw`
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._flush_active_widget`, `MisoraApp._jump_to_speaker`, `MisoraApp._on_speaker_dropdown_clicked`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_escape`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp._teardown_app_resources`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `_speaker_focus_out_after_id`, `_speaker_listbox`, `_speaker_popup`, `_speaker_popup_items`, `_speaker_popup_navigated`, `after_cancel`
- **MisoraApp._close_speaker_autocomplete.popup** (assignment, L5931–L5931)
  - Signature: `popup`
- **MisoraApp._on_speaker_focus_in** (function, L5944–L5954)
  - Signature: `def _on_speaker_focus_in(self) -> None:`
  - Calls: `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_open_speaker_autocomplete`, `_speaker_focus_out_after_id`, `_suppress_speaker_popup`, `after_cancel`
- **MisoraApp._on_speaker_entry_clicked** (function, L5956–L5960)
  - Signature: `def _on_speaker_entry_clicked(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_open_speaker_autocomplete`
- **MisoraApp._on_speaker_key_release** (function, L5962–L5977)
  - Signature: `def _on_speaker_key_release(self, event: Optional[tk.Event]) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_open_speaker_autocomplete`, `_refresh_speaker_autocomplete`, `_speaker_ac_user_typed`, `speaker_var`
- **MisoraApp._on_speaker_key_release.keysym** (assignment, L5964–L5964)
  - Signature: `keysym`
- **MisoraApp._on_speaker_nav_down** (function, L5979–L5991)
  - Signature: `def _on_speaker_nav_down(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_open_speaker_autocomplete`, `_speaker_popup_navigated`
- **MisoraApp._on_speaker_nav_down.lb** (assignment, L5982–L5982)
  - Signature: `lb`
- **MisoraApp._on_speaker_nav_down.sel** (assignment, L5984–L5984)
  - Signature: `sel`
- **MisoraApp._on_speaker_nav_down.idx** (assignment, L5985–L5985)
  - Signature: `idx`
- **MisoraApp._on_speaker_nav_up** (function, L5993–L6005)
  - Signature: `def _on_speaker_nav_up(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`
  - `self`/`cls` attributes referenced: `_is_speaker_popup_open`, `_speaker_popup_navigated`
- **MisoraApp._on_speaker_nav_up.lb** (assignment, L5996–L5996)
  - Signature: `lb`
- **MisoraApp._on_speaker_nav_up.sel** (assignment, L5998–L5998)
  - Signature: `sel`
- **MisoraApp._on_speaker_nav_up.idx** (assignment, L5999–L5999)
  - Signature: `idx`
- **MisoraApp._on_speaker_enter** (function, L6007–L6020)
  - Signature: `def _on_speaker_enter(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`
  - `self`/`cls` attributes referenced: `_accept_speaker_autocomplete_selection`, `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_is_speaker_popup_open`
- **MisoraApp._on_speaker_enter.lb** (assignment, L6008–L6008)
  - Signature: `lb`
- **MisoraApp._on_speaker_escape** (function, L6022–L6024)
  - Signature: `def _on_speaker_escape(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`
- **MisoraApp._on_speaker_listbox_click** (function, L6026–L6032)
  - Signature: `def _on_speaker_listbox_click(self, event: tk.Event) -> None:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`
  - `self`/`cls` attributes referenced: `_accept_speaker_autocomplete_selection`
- **MisoraApp._on_speaker_listbox_click.lb** (assignment, L6027–L6027)
  - Signature: `lb`
- **MisoraApp._on_speaker_listbox_click.idx** (assignment, L6029–L6029)
  - Signature: `idx`
- **MisoraApp._accept_speaker_autocomplete_selection** (function, L6034–L6053)
  - Signature: `def _accept_speaker_autocomplete_selection(self) -> Optional[str]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_listbox_click`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_restore_speaker_entry_focus`, `_suppress_speaker_popup`, `after_idle`, `speaker_var`
- **MisoraApp._accept_speaker_autocomplete_selection.lb** (assignment, L6035–L6035)
  - Signature: `lb`
- **MisoraApp._accept_speaker_autocomplete_selection.items** (assignment, L6036–L6036)
  - Signature: `items`
- **MisoraApp._accept_speaker_autocomplete_selection.chosen_val** (assignment, L6037–L6037)
  - Signature: `chosen_val`
- **MisoraApp._accept_speaker_autocomplete_selection.sel** (assignment, L6039–L6039)
  - Signature: `sel`
- **MisoraApp._accept_speaker_autocomplete_selection.idx** (assignment, L6040–L6040)
  - Signature: `idx`
- **MisoraApp._accept_speaker_autocomplete_selection.chosen_val** (assignment, L6042–L6042)
  - Signature: `chosen_val`
- **MisoraApp._restore_speaker_entry_focus** (function, L6055–L6073)
  - Signature: `def _restore_speaker_entry_focus(self) -> None:`
  - Calls: `getattr`, `hasattr`, `self.entry_speaker.cget`, `self.entry_speaker.focus_force`, `self.entry_speaker.icursor`, `self.entry_speaker.winfo_exists`, `str`
  - `self`/`cls` attributes referenced: `entry_speaker`
- **MisoraApp._on_speaker_focus_out** (function, L6075–L6084)
  - Signature: `def _on_speaker_focus_out(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `getattr`, `self.after`, `self.after_cancel`
  - `self`/`cls` attributes referenced: `_on_speaker_focus_out_deferred`, `_speaker_focus_out_after_id`, `after`, `after_cancel`
- **MisoraApp._on_speaker_focus_out_deferred** (function, L6086–L6097)
  - Signature: `def _on_speaker_focus_out_deferred(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_widget_in_speaker_popup`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_is_widget_in_speaker_popup`, `_speaker_focus_out_after_id`, `focus_get`
- **MisoraApp._on_speaker_focus_out_deferred.focused** (assignment, L6091–L6091)
  - Signature: `focused`
- **MisoraApp._on_speaker_focus_out_deferred.focused** (assignment, L6093–L6093)
  - Signature: `focused`
- **MisoraApp._on_speaker_virtual_edit** (function, L6099–L6103)
  - Signature: `def _on_speaker_virtual_edit(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_commit_speaker_edit`, `_is_speaker_popup_open`, `_refresh_speaker_autocomplete`
- **MisoraApp._assign_speaker_to_current_box** (function, L6105–L6109)
  - Signature: `def _assign_speaker_to_current_box(self, new_speaker: str) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
  - `self`/`cls` attributes referenced: `_commit_speaker_edit`, `speaker_var`
- **MisoraApp._append_speaker_attribute** (function, L6111–L6116)
  - Signature: `def _append_speaker_attribute(self, attr_suffix: str) -> None:`
  - Calls: `MisoraApp._on_speaker_edited`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_on_speaker_edited`, `show_toast`, `speaker_var`
- **MisoraApp._append_speaker_attribute.cur** (assignment, L6112–L6112)
  - Signature: `cur`
- **MisoraApp._append_speaker_attribute.new_val** (assignment, L6113–L6113)
  - Signature: `new_val`
- **MisoraApp._prompt_append_speaker_attribute** (function, L6118–L6154)
  - Signature: `def _prompt_append_speaker_attribute(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `theme`
- **MisoraApp._prompt_append_speaker_attribute.t** (assignment, L6120–L6120)
  - Signature: `t`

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
- Previous: `MisoraApp._build_main_panels.raw_scroll_x` (L5616–L5616)
- Next: `MisoraApp._on_dialogue_preview_configure` (L6411–L6420)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 5615–5638
```text
        raw_scroll_y.pack(side="right", fill="y")
        raw_scroll_x = tk.Scrollbar(raw_container, orient="horizontal")
        raw_scroll_x.pack(side="bottom", fill="x")

        self.txt_raw = tk.Text(
            raw_container,
            wrap="none",
            state="disabled",
            font=("Consolas", r_sz),
            bg=self._shift_hex(t["bg_editor"], -6),
            fg=t["fg_muted"],
            insertbackground=t["misora_pink"],
            padx=8,
            pady=6,
            bd=1,
            relief="solid",
            yscrollcommand=raw_scroll_y.set,
            xscrollcommand=raw_scroll_x.set
        )
        self.txt_raw.pack(fill="both", expand=True)
        raw_scroll_y.config(command=self.txt_raw.yview)
        raw_scroll_x.config(command=self.txt_raw.xview)
        self._switch_bottom_tab("raw", flush=False)

```
### After — source lines 6411–6434
```text
    def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:
        """Keep Dialogue Preview scrollregion synced on resize without accumulating canvas items."""
        if not hasattr(self, "dialogue_preview_canvas") or not self.dialogue_preview_canvas.winfo_exists():
            return
        try:
            bbox = self.dialogue_preview_canvas.bbox("all")
            if bbox:
                self.dialogue_preview_canvas.configure(scrollregion=bbox)
        except Exception:
            pass

    def _hide_dialogue_preview_and_restore_editor(self) -> None:
        """Hide Dialogue Preview canvas and restore ruler_clean above clean_editor_row in exact pack order."""
        if hasattr(self, "dialogue_preview_canvas") and self._is_widget_packed(self.dialogue_preview_canvas):
            self.dialogue_preview_canvas.pack_forget()
        if hasattr(self, "clean_editor_row") and not self._is_widget_packed(self.clean_editor_row):
            if self.show_column_ruler and hasattr(self, "ruler_clean"):
                if self._is_widget_packed(self.ruler_clean):
                    self.ruler_clean.pack_forget()
                self.ruler_clean.pack(side="top", fill="x", pady=(0, 2))
            self.clean_editor_row.pack(fill="both", expand=True)

    def _render_dialogue_preview_frame(self, speaker: str, raw_text: str) -> None:
        """Render clean-room Pillow Priconne-style dialogue frame on single Canvas + embedded read-only Text."""
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
