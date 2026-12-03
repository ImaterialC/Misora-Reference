# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `25` — original lines `17549:1` to `18298:3`
- Original byte range: `[ 840115, 874677 )`
- Exact source file: `misora_part_025_L17549-L18298.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10644` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_open_paths_dialog`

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
### `MisoraApp.on_open_paths_dialog` (function, L17549–L17751)
```text
    def on_open_paths_dialog(self) -> None:
        """Dialog to configure Backup Folder, Project/Mod Folder, Datamine Tool, External Editors, Config, and Debug Log."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Configure Paths, Backups & Folders")
        dlg.geometry("660x540")
        dlg.minsize(600, 480)
        dlg.transient(self)
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_open_paths_dialog** (function, L17549–L17751)
  - Signature: `def on_open_paths_dialog(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp.on_open_paths_dialog.make_row`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_project_folder`
  - `self`/`cls` attributes referenced: `_get_project_display_path`, `_on_open_debug_log_file`, `backup_folder`, `datamine_exe`, `external_editor_path`, `notepadpp_path`, `project_folder`, `theme`
- **MisoraApp.on_open_paths_dialog.t** (assignment, L17551–L17551)
  - Signature: `t`
- **MisoraApp.on_open_paths_dialog.dlg** (assignment, L17552–L17552)
  - Signature: `dlg`
- **MisoraApp.on_open_paths_dialog.fg_panel** (assignment, L17560–L17560)
  - Signature: `fg_panel`
- **MisoraApp.on_open_paths_dialog.fg_editor** (assignment, L17561–L17561)
  - Signature: `fg_editor`
- **MisoraApp.on_open_paths_dialog.btn_bar** (assignment, L17564–L17564)
  - Signature: `btn_bar`
- **MisoraApp.on_open_paths_dialog.content** (assignment, L17568–L17568)
  - Signature: `content`
- **MisoraApp.on_open_paths_dialog.make_row** (function, L17571–L17584)
  - Signature: `def make_row(parent, label_text: str, browse_cmd=None, open_cmd=None, browse_text="Browse..."):`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_paths_dialog`
- **MisoraApp.on_open_paths_dialog.make_row.r** (assignment, L17572–L17572)
  - Signature: `r`
- **MisoraApp.on_open_paths_dialog.make_row.lbl** (assignment, L17574–L17574)
  - Signature: `lbl`
- **MisoraApp.on_open_paths_dialog.make_row.btn_b** (assignment, L17577–L17577)
  - Signature: `btn_b`
- **MisoraApp.on_open_paths_dialog.make_row.btn_o** (assignment, L17580–L17580)
  - Signature: `btn_o`
- **MisoraApp.on_open_paths_dialog.make_row.ent** (assignment, L17582–L17582)
  - Signature: `ent`
- **MisoraApp.on_open_paths_dialog._browse_bak** (function, L17587–L17592)
  - Signature: `def _browse_bak():`
  - Calls: `ent_backup.delete`, `ent_backup.insert`, `filedialog.askdirectory`, `var_use_default_bak.set`
- **MisoraApp.on_open_paths_dialog._browse_bak.d** (assignment, L17588–L17588)
  - Signature: `d`
- **MisoraApp.on_open_paths_dialog._open_bak_folder** (function, L17594–L17598)
  - Signature: `def _open_bak_folder():`
  - Calls: `Path`, `ent_backup.get`, `ent_backup.get.strip`, `p.mkdir`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_paths_dialog._open_bak_folder.b** (assignment, L17595–L17595)
  - Signature: `b`
- **MisoraApp.on_open_paths_dialog._open_bak_folder.p** (assignment, L17596–L17596)
  - Signature: `p`
- **MisoraApp.on_open_paths_dialog.cur_bak** (assignment, L17601–L17601)
  - Signature: `cur_bak`
- **MisoraApp.on_open_paths_dialog.var_use_default_bak** (assignment, L17603–L17603)
  - Signature: `var_use_default_bak`
- **MisoraApp.on_open_paths_dialog.cb_bak** (assignment, L17605–L17614)
  - Signature: `cb_bak`
- **MisoraApp.on_open_paths_dialog._browse_project** (function, L17618–L17623)
  - Signature: `def _browse_project():`
  - Calls: `ent_project.delete`, `ent_project.get`, `ent_project.get.strip`, `ent_project.insert`, `filedialog.askdirectory`, `self._get_project_display_path`
  - `self`/`cls` attributes referenced: `_get_project_display_path`
- **MisoraApp.on_open_paths_dialog._browse_project.init_d** (assignment, L17619–L17619)
  - Signature: `init_d`
- **MisoraApp.on_open_paths_dialog._browse_project.d** (assignment, L17620–L17620)
  - Signature: `d`
- **MisoraApp.on_open_paths_dialog._open_project_folder_ui** (function, L17625–L17630)
  - Signature: `def _open_project_folder_ui():`
  - Calls: `Path`, `Path.exists`, `ent_project.get`, `ent_project.get.strip`, `messagebox.showinfo`, `self._get_project_display_path`, `str`, `subprocess.Popen`
  - `self`/`cls` attributes referenced: `_get_project_display_path`
- **MisoraApp.on_open_paths_dialog._open_project_folder_ui.b** (assignment, L17626–L17626)
  - Signature: `b`
- **MisoraApp.on_open_paths_dialog.cur_proj** (assignment, L17633–L17633)
  - Signature: `cur_proj`
- **MisoraApp.on_open_paths_dialog.lbl_proj_hint** (assignment, L17636–L17642)
  - Signature: `lbl_proj_hint`
- **MisoraApp.on_open_paths_dialog._browse_datamine** (function, L17646–L17653)
  - Signature: `def _browse_datamine():`
  - Calls: `ent_datamine.delete`, `ent_datamine.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_datamine.f** (assignment, L17647–L17650)
  - Signature: `f`
- **MisoraApp.on_open_paths_dialog._browse_npp** (function, L17660–L17667)
  - Signature: `def _browse_npp():`
  - Calls: `ent_npp.delete`, `ent_npp.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_npp.f** (assignment, L17661–L17664)
  - Signature: `f`
- **MisoraApp.on_open_paths_dialog._browse_editor** (function, L17674–L17681)
  - Signature: `def _browse_editor():`
  - Calls: `ent_editor.delete`, `ent_editor.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_editor.f** (assignment, L17675–L17678)
  - Signature: `f`
- **MisoraApp.on_open_paths_dialog.r_cfg** (assignment, L17691–L17691)
  - Signature: `r_cfg`
- **MisoraApp.on_open_paths_dialog.r_log** (assignment, L17698–L17698)
  - Signature: `r_log`
- **MisoraApp.on_open_paths_dialog._safe_close** (function, L17705–L17708)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp.on_open_paths_dialog._save_and_close** (function, L17710–L17745)
  - Signature: `def _save_and_close():`
  - Calls: `Path`, `_safe_close`, `ent_backup.get`, `ent_backup.get.strip`, `ent_datamine.get`, `ent_datamine.get.strip`, `ent_editor.get`, `ent_editor.get.strip`, `ent_npp.get`, `ent_npp.get.strip`, `ent_project.get`, `ent_project.get.strip`, `messagebox.showinfo`, `self._save_user_prefs`, `self._set_project_folder`, `self.folder_path_var.set`, `self.lbl_status.config`, `self.scope_var.get`, `self.show_toast`, `str`, `var_use_default_bak.get`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `_set_project_folder`, `backup_folder`, `bepinex_project_folder`, `datamine_exe`, `external_editor_path`, `folder_path_var`, `lbl_status`, `notepadpp_path`, `project_folder`, `scope_var`, `show_toast`, `xuat_search_roots`
- **MisoraApp.on_open_paths_dialog._save_and_close.b_val** (assignment, L17714–L17714)
  - Signature: `b_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.proj_val** (assignment, L17717–L17717)
  - Signature: `proj_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.p** (assignment, L17719–L17719)
  - Signature: `p`
- **MisoraApp.on_open_paths_dialog._save_and_close.dm_val** (assignment, L17728–L17728)
  - Signature: `dm_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.npp_val** (assignment, L17731–L17731)
  - Signature: `npp_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.ed_val** (assignment, L17734–L17734)
  - Signature: `ed_val`
- **MisoraApp._toggle_side_drawer_pin** (function, L17756–L17761)
  - Signature: `def _toggle_side_drawer_pin(self) -> None:`
  - Calls: `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_side_drawer_pinned`, `btn_drawer_pin`, `show_toast`
- **MisoraApp._toggle_side_drawer_pin.pin_icon** (assignment, L17758–L17758)
  - Signature: `pin_icon`
- **MisoraApp.on_open_mtl_settings** (function, L17766–L17768)
  - Signature: `def on_open_mtl_settings(self) -> None:`
  - Calls: `MTLSettingsDialog`
- **MisoraApp.on_open_ai_prompt_settings** (function, L17770–L17772)
  - Signature: `def on_open_ai_prompt_settings(self) -> None:`
  - Calls: `AIPromptSettingsDialog`
- **MisoraApp.on_open_translator_assistant** (function, L17774–L17776)
  - Signature: `def on_open_translator_assistant(self) -> None:`
  - Calls: `MisoraApp._toggle_side_drawer`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_toggle_side_drawer`
- **MisoraApp._MTL_DRAWER_ENGINE_ORDER** (assignment, L17781–L17787)
  - Signature: `_MTL_DRAWER_ENGINE_ORDER`
- **MisoraApp._MTL_DRAWER_PAID_ENGINES** (assignment, L17788–L17788)
  - Signature: `_MTL_DRAWER_PAID_ENGINES`
- **MisoraApp._MTL_DRAWER_CACHE_MAX** (assignment, L17789–L17789)
  - Signature: `_MTL_DRAWER_CACHE_MAX`
- **MisoraApp._MTL_GLOBE_URLS** (assignment, L17790–L17793)
  - Signature: `_MTL_GLOBE_URLS`
- **MisoraApp._build_mtl_tab** (function, L17795–L17885)
  - Signature: `def _build_mtl_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
  - `self`/`cls` attributes referenced: `_build_mtl_all_script_pane`, `_mtl_dialogue_ctx_bar`, `_mtl_dialogue_wrap`, `_mtl_drawer_canvas`, `_on_mtl_drawer_refresh_all`, `_rebuild_mtl_drawer_cards`, `_tag_role`, `btn_mtl_mode_all_script`, `btn_mtl_mode_dialogue`, `btn_mtl_refresh_all`, `get_icon`, `ico_refresh`, `lbl_mtl_box_info`, `lbl_mtl_source_preview`, `mtl_cards_body`, `theme`
- **MisoraApp._build_mtl_tab.t** (assignment, L17797–L17797)
  - Signature: `t`
- **MisoraApp._build_mtl_tab.hdr** (assignment, L17800–L17800)
  - Signature: `hdr`
- **MisoraApp._build_mtl_tab.ctx_bar** (assignment, L17834–L17834)
  - Signature: `ctx_bar`
- **MisoraApp._build_mtl_tab.wrap** (assignment, L17859–L17859)
  - Signature: `wrap`
- **MisoraApp._build_mtl_tab.vscroll** (assignment, L17867–L17867)
  - Signature: `vscroll`
- **MisoraApp._build_mtl_tab.win_id** (assignment, L17873–L17873)
  - Signature: `win_id`
- **MisoraApp._build_mtl_all_script_pane** (function, L17887–L18036)
  - Signature: `def _build_mtl_all_script_pane(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_apply_mtl_all_script_theme_tags`, `_on_mtl_all_engine_changed`, `_on_mtl_all_list_click`, `_on_mtl_all_script_apply_all`, `_on_mtl_all_script_apply_selected`, `_on_mtl_all_script_refresh_selected`, `_on_mtl_all_script_translate_all`, `_tag_role`, `btn_mtl_all_apply_all`, `btn_mtl_all_apply_sel`, `btn_mtl_all_refresh_sel`, `btn_mtl_all_translate`, `cmb_mtl_all_engine`, `lbl_mtl_all_scratch_hdr`, `mtl_all_script_frame`, `mtl_config`, `theme`, `txt_mtl_all_list`, `txt_mtl_all_scratchpad`, `var_mtl_all_engine`
- **MisoraApp._build_mtl_all_script_pane.t** (assignment, L17889–L17889)
  - Signature: `t`
- **MisoraApp._build_mtl_all_script_pane.editor_fg** (assignment, L17890–L17890)
  - Signature: `editor_fg`
- **MisoraApp._build_mtl_all_script_pane.pane** (assignment, L17892–L17892)
  - Signature: `pane`
- **MisoraApp._build_mtl_all_script_pane.top_bar** (assignment, L17896–L17896)
  - Signature: `top_bar`
- **MisoraApp._build_mtl_all_script_pane.default_eng** (assignment, L17904–L17904)
  - Signature: `default_eng`
- **MisoraApp._build_mtl_all_script_pane.default_eng** (assignment, L17906–L17906)
  - Signature: `default_eng`
- **MisoraApp._build_mtl_all_script_pane.act_bar** (assignment, L17920–L17920)
  - Signature: `act_bar`
- **MisoraApp._build_mtl_all_script_pane.act_bar2** (assignment, L17943–L17943)
  - Signature: `act_bar2`
- **MisoraApp._build_mtl_all_script_pane.list_wrap** (assignment, L17965–L17965)
  - Signature: `list_wrap`
- **MisoraApp._build_mtl_all_script_pane.list_scroll** (assignment, L17983–L17983)
  - Signature: `list_scroll`
- **MisoraApp._build_mtl_all_script_pane._local_all_undo** (function, L18015–L18020)
  - Signature: `def _local_all_undo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_undo`
  - `self`/`cls` attributes referenced: `txt_mtl_all_scratchpad`
- **MisoraApp._build_mtl_all_script_pane._local_all_redo** (function, L18022–L18027)
  - Signature: `def _local_all_redo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_redo`
  - `self`/`cls` attributes referenced: `txt_mtl_all_scratchpad`
- **MisoraApp._apply_mtl_all_script_theme_tags** (function, L18038–L18059)
  - Signature: `def _apply_mtl_all_script_theme_tags(self) -> None:`
  - Calls: `best_contrast_fg`, `hasattr`, `self.txt_mtl_all_list.configure`, `self.txt_mtl_all_list.tag_configure`, `self.txt_mtl_all_list.winfo_exists`, `self.txt_mtl_all_scratchpad.configure`, `self.txt_mtl_all_scratchpad.winfo_exists`, `t.get`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_mtl_all_script_pane`
  - `self`/`cls` attributes referenced: `theme`, `txt_mtl_all_list`, `txt_mtl_all_scratchpad`
- **MisoraApp._apply_mtl_all_script_theme_tags.t** (assignment, L18042–L18042)
  - Signature: `t`
- **MisoraApp._apply_mtl_all_script_theme_tags.editor_fg** (assignment, L18043–L18043)
  - Signature: `editor_fg`
- **MisoraApp._apply_mtl_all_script_theme_tags.hl_fg** (assignment, L18044–L18044)
  - Signature: `hl_fg`
- **MisoraApp._set_mtl_drawer_mode** (function, L18061–L18103)
  - Signature: `def _set_mtl_drawer_mode(self, mode: str) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._is_widget_packed`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp.destroy`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._on_toggle_continuous_view`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_flush_mtl_all_scratchpad`, `_is_widget_packed`, `_mtl_dialogue_ctx_bar`, `_mtl_dialogue_wrap`, `_mtl_drawer_cards`, `_mtl_drawer_mode`, `_rebuild_mtl_drawer_cards`, `_refresh_mtl_drawer_box`, `btn_mtl_mode_all_script`, `btn_mtl_mode_dialogue`, `btn_mtl_refresh_all`, `mtl_all_script_frame`
- **MisoraApp._set_mtl_drawer_mode.w** (assignment, L18071–L18071)
  - Signature: `w`
- **MisoraApp._set_mtl_drawer_mode.body** (assignment, L18074–L18074)
  - Signature: `body`
- **MisoraApp._set_mtl_drawer_engine_enabled** (function, L18105–L18112)
  - Signature: `def _set_mtl_drawer_engine_enabled(self, engine_name: str, enabled: bool) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_mtl_drawer_enabled_engines`, `_mtl_drawer_engine_vars`, `_rebuild_mtl_drawer_cards`, `_save_user_prefs`
- **MisoraApp._on_mtl_drawer_engine_toggled** (function, L18114–L18119)
  - Signature: `def _on_mtl_drawer_engine_toggled(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_mtl_drawer_enabled_engines`, `_mtl_drawer_engine_vars`, `_rebuild_mtl_drawer_cards`, `_save_user_prefs`
- **MisoraApp._on_mtl_drawer_engine_toggled.var** (assignment, L18115–L18115)
  - Signature: `var`
- **MisoraApp._rebuild_mtl_drawer_cards** (function, L18121–L18266)
  - Signature: `def _rebuild_mtl_drawer_cards(self) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._tag_role`, `MisoraApp.destroy`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`, `MisoraApp._on_mtl_drawer_engine_toggled`, `MisoraApp._set_mtl_drawer_engine_enabled`, `MisoraApp._set_mtl_drawer_mode`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_MTL_GLOBE_URLS`, `_mtl_drawer_active_context`, `_mtl_drawer_cards`, `_mtl_drawer_enabled_engines`, `_refresh_mtl_drawer_box`, `_tag_role`, `theme`
- **MisoraApp._rebuild_mtl_drawer_cards.body** (assignment, L18123–L18123)
  - Signature: `body`
- **MisoraApp._rebuild_mtl_drawer_cards.t** (assignment, L18130–L18130)
  - Signature: `t`
- **MisoraApp._rebuild_mtl_drawer_cards.editor_fg** (assignment, L18131–L18131)
  - Signature: `editor_fg`
- **MisoraApp._rebuild_mtl_drawer_cards.enabled_engines** (assignment, L18132–L18132)
  - Signature: `enabled_engines`
- **MisoraApp._rebuild_mtl_drawer_cards.card** (assignment, L18149–L18159)
  - Signature: `card`
- **MisoraApp._rebuild_mtl_drawer_cards.card_hdr** (assignment, L18162–L18162)
  - Signature: `card_hdr`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_apply** (assignment, L18165–L18171)
  - Signature: `btn_apply`
- **MisoraApp._rebuild_mtl_drawer_cards.lbl_engine** (assignment, L18175–L18178)
  - Signature: `lbl_engine`
- **MisoraApp._rebuild_mtl_drawer_cards.lbl_status** (assignment, L18181–L18184)
  - Signature: `lbl_status`
- **MisoraApp._rebuild_mtl_drawer_cards.ico_ref** (assignment, L18187–L18187)
  - Signature: `ico_ref`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_refresh** (assignment, L18188–L18196)
  - Signature: `btn_refresh`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_globe** (assignment, L18200–L18200)
  - Signature: `btn_globe`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_globe** (assignment, L18202–L18208)
  - Signature: `btn_globe`
- **MisoraApp._rebuild_mtl_drawer_cards.scratch** (assignment, L18212–L18228)
  - Signature: `scratch`
- **MisoraApp._rebuild_mtl_drawer_cards._local_undo** (function, L18232–L18237)
  - Signature: `def _local_undo(_event=None, w=scratch):`
  - Calls: `w.edit_undo`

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
- Previous: `MisoraApp.on_open_selected_search_folder` (L17542–L17547)
- Next: `MisoraApp._refresh_mtl_drawer_box` (L18299–L18355)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 17525–17548
```text
            proj_path = Path(proj)
            candidates = [
                proj_path / "RedirectedResources",
                proj_path.parent / "RedirectedResources",
                proj_path / "Translation" / "en" / "RedirectedResources",
                proj_path / "UserData" / "RedirectedResources",
                proj_path / "Mods" / "RedirectedResources",
            ]
            for cand in candidates:
                if cand.is_dir():
                    p = cand
                    break
        if p and p.exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            messagebox.showinfo("Redirected Resources Folder", "RedirectedResources folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_selected_search_folder(self) -> None:
        """Open the currently selected search folder in Windows Explorer."""
        if getattr(self, "selected_search_folder", None) and Path(self.selected_search_folder).is_dir():
            subprocess.Popen(["explorer.exe", str(self.selected_search_folder)])
        else:
            messagebox.showinfo("Search Folder", "No search folder is currently set. Choose one using the [...] button in the search bar or drag & drop a folder.")

```
### After — source lines 18299–18322
```text
    def _refresh_mtl_drawer_box(self) -> None:
        """Sync MTL drawer box header, source preview, and cached scratchpads with active box."""
        if getattr(self, "_mtl_drawer_mode", "dialogue") == "all_script":
            if hasattr(self, "_refresh_mtl_all_script_view"):
                self._refresh_mtl_all_script_view()
            return
        if not hasattr(self, "lbl_mtl_box_info") or not self.lbl_mtl_box_info.winfo_exists():
            return
        active = self._get_mtl_drawer_active_box()
        if active is None:
            self._mtl_drawer_active_context = None
            if getattr(self, "is_box0_active", False) and self.current_doc:
                self.lbl_mtl_box_info.config(text=f"Box 0 / {len(self.current_doc.boxes)} (Metadata)")
                self.lbl_mtl_source_preview.config(text="Select a dialogue box to translate.")
            else:
                self.lbl_mtl_box_info.config(text="Box 0 / 0")
                self.lbl_mtl_source_preview.config(text="Open a story document to translate.")
            for card in self._mtl_drawer_cards.values():
                w = card["scratchpad"]
                if w.winfo_exists():
                    w.delete("1.0", tk.END)
                    w.edit_reset()
                if card["lbl_status"].winfo_exists():
                    card["lbl_status"].config(text="Ready")
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
