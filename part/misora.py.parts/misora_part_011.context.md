# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `11` — original lines `7174:1` to `7906:3`
- Original byte range: `[ 328067, 362620 )`
- Exact source file: `misora_part_011_L7174-L7906.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10148` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._open_side_drawer`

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
### `MisoraApp._open_side_drawer` (function, L7174–L7184)
```text
    def _open_side_drawer(self, tab: str = "customize") -> None:
        if not hasattr(self, "h_paned") or not self.h_paned.winfo_exists():
            return
        if not hasattr(self, "side_drawer") or not self.side_drawer.winfo_exists():
            return
        panes = [str(p) for p in self.h_paned.panes()]
        if not self._side_drawer_visible:
            if str(self.side_drawer) not in panes:
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._open_side_drawer** (function, L7174–L7184)
  - Signature: `def _open_side_drawer(self, tab: str = "customize") -> None:`
  - Calls: `MisoraApp._switch_side_drawer_tab`
  - Called by: `MisoraApp._toggle_side_drawer`
  - `self`/`cls` attributes referenced: `_side_drawer_visible`, `_switch_side_drawer_tab`, `h_paned`, `side_drawer`
- **MisoraApp._open_side_drawer.panes** (assignment, L7179–L7179)
  - Signature: `panes`
- **MisoraApp._close_side_drawer** (function, L7186–L7195)
  - Signature: `def _close_side_drawer(self) -> None:`
  - Calls: `hasattr`, `self.h_paned.forget`, `self.h_paned.panes`, `self.h_paned.winfo_exists`, `self.side_drawer.winfo_exists`, `str`
  - Called by: `MisoraApp._toggle_side_drawer`, `MisoraApp.on_import_from_xuat`
  - `self`/`cls` attributes referenced: `_side_drawer_visible`, `h_paned`, `side_drawer`
- **MisoraApp._close_side_drawer.panes** (assignment, L7192–L7192)
  - Signature: `panes`
- **MisoraApp._toggle_side_drawer** (function, L7197–L7201)
  - Signature: `def _toggle_side_drawer(self, tab: str) -> None:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._open_side_drawer`
  - Called by: `MisoraApp.on_open_translator_assistant`
  - `self`/`cls` attributes referenced: `_close_side_drawer`, `_open_side_drawer`, `_side_drawer_tab`, `_side_drawer_visible`
- **MisoraApp._switch_side_drawer_tab** (function, L7203–L7229)
  - Signature: `def _switch_side_drawer_tab(self, tab: str) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._build_side_drawer`, `MisoraApp._open_side_drawer`
  - `self`/`cls` attributes referenced: `_refresh_mtl_drawer_box`, `_side_drawer_tab`, `btn_tab_customize`, `btn_tab_glossary`, `btn_tab_mtl`, `tab_customize_frame`, `tab_glossary_frame`, `tab_mtl_frame`
- **MisoraApp._on_font_pref_changed** (function, L7231–L7258)
  - Signature: `def _on_font_pref_changed(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `prefs`, `var_custom_font`, `var_dlg_font_sz`, `var_font_family`, `var_raw_font_sz`, `var_ui_font_sz`
- **MisoraApp._on_font_pref_changed.fam** (assignment, L7233–L7233)
  - Signature: `fam`
- **MisoraApp._on_font_pref_changed.d_sz** (assignment, L7237–L7237)
  - Signature: `d_sz`
- **MisoraApp._on_font_pref_changed.d_sz** (assignment, L7239–L7239)
  - Signature: `d_sz`
- **MisoraApp._on_font_pref_changed.r_sz** (assignment, L7243–L7243)
  - Signature: `r_sz`
- **MisoraApp._on_font_pref_changed.r_sz** (assignment, L7245–L7245)
  - Signature: `r_sz`
- **MisoraApp._on_font_pref_changed.u_sz** (assignment, L7249–L7249)
  - Signature: `u_sz`
- **MisoraApp._on_font_pref_changed.u_sz** (assignment, L7251–L7251)
  - Signature: `u_sz`
- **MisoraApp._on_custom_font_selected** (function, L7260–L7268)
  - Signature: `def _on_custom_font_selected(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `prefs`, `var_custom_font`
- **MisoraApp._on_custom_font_selected.fam** (assignment, L7264–L7264)
  - Signature: `fam`
- **MisoraApp._refresh_custom_fonts** (function, L7270–L7281)
  - Signature: `def _refresh_custom_fonts(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `cb_custom_font`, `font_manager`, `set_status`, `show_toast`
- **MisoraApp._refresh_custom_fonts.fams** (assignment, L7274–L7274)
  - Signature: `fams`
- **MisoraApp._open_fonts_folder** (function, L7283–L7293)
  - Signature: `def _open_fonts_folder(self) -> None:`
  - Calls: `MisoraApp.set_status`
  - `self`/`cls` attributes referenced: `set_status`
- **MisoraApp._open_fonts_folder.fonts_dir** (assignment, L7285–L7285)
  - Signature: `fonts_dir`
- **MisoraApp._adjust_dialogue_font_size** (function, L7295–L7301)
  - Signature: `def _adjust_dialogue_font_size(self, delta: int) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `prefs`, `var_dlg_font_sz`
- **MisoraApp._adjust_dialogue_font_size.cur** (assignment, L7296–L7296)
  - Signature: `cur`
- **MisoraApp._adjust_dialogue_font_size.new_sz** (assignment, L7297–L7297)
  - Signature: `new_sz`
- **MisoraApp._pick_theme_color** (function, L7303–L7318)
  - Signature: `def _pick_theme_color(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `_detect_active_preset_name`, `_shift_hex`, `_theme_hex_vars`, `_theme_swatch_buttons`, `theme`, `var_preset`
- **MisoraApp._pick_theme_color.cur** (assignment, L7304–L7304)
  - Signature: `cur`
- **MisoraApp._pick_theme_color.chosen** (assignment, L7305–L7305)
  - Signature: `chosen`
- **MisoraApp._pick_theme_color.hex_val** (assignment, L7307–L7307)
  - Signature: `hex_val`
- **MisoraApp._commit_theme_hex** (function, L7320–L7340)
  - Signature: `def _commit_theme_hex(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp._apply_theme_preset`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `_detect_active_preset_name`, `_shift_hex`, `_theme_hex_vars`, `_theme_swatch_buttons`, `theme`, `var_preset`
- **MisoraApp._commit_theme_hex.hvar** (assignment, L7321–L7321)
  - Signature: `hvar`
- **MisoraApp._commit_theme_hex.val** (assignment, L7324–L7324)
  - Signature: `val`
- **MisoraApp._commit_theme_hex.val** (assignment, L7326–L7326)
  - Signature: `val`
- **MisoraApp._commit_theme_hex.hex_val** (assignment, L7328–L7328)
  - Signature: `hex_val`
- **MisoraApp._apply_theme_preset** (function, L7342–L7363)
  - Signature: `def _apply_theme_preset(self, preset_name: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_theme_hex`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `_commit_theme_hex`, `_theme_swatch_buttons`, `lbl_status`, `logger`, `theme`, `var_preset`
- **MisoraApp._apply_theme_preset.preset** (assignment, L7350–L7350)
  - Signature: `preset`
- **MisoraApp._reset_customization_defaults** (function, L7365–L7387)
  - Signature: `def _reset_customization_defaults(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `lbl_status`, `logger`, `prefs`, `theme`, `var_custom_font`, `var_dlg_font_sz`, `var_font_family`, `var_preset`, `var_raw_font_sz`, `var_ui_font_sz`
- **MisoraApp._filter_glossary** (function, L7389–L7402)
  - Signature: `def _filter_glossary(self) -> None:`
  - Calls: `MisoraApp._render_glossary_list`
  - `self`/`cls` attributes referenced: `_filtered_glossary_items`, `_render_glossary_list`, `_selected_glossary_idx`, `var_glossary_filter`
- **MisoraApp._filter_glossary.q** (assignment, L7390–L7390)
  - Signature: `q`
- **MisoraApp._render_glossary_list** (function, L7404–L7426)
  - Signature: `def _render_glossary_list(self) -> None:`
  - Calls: `enumerate`, `range`, `self._glossary_line_map.clear`, `self.txt_glossary.config`, `self.txt_glossary.delete`, `self.txt_glossary.insert`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_glossary_tab`, `MisoraApp._filter_glossary`, `MisoraApp._on_glossary_click`
  - `self`/`cls` attributes referenced: `_filtered_glossary_items`, `_glossary_line_map`, `_selected_glossary_idx`, `txt_glossary`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7409–L7409)
  - Signature: `line_no`
- **MisoraApp._render_glossary_list.sel_tags** (assignment, L7411–L7411)
  - Signature: `sel_tags`
- **MisoraApp._render_glossary_list.start_line** (assignment, L7412–L7412)
  - Signature: `start_line`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7416–L7416)
  - Signature: `line_no`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7419–L7419)
  - Signature: `line_no`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7424–L7424)
  - Signature: `line_no`
- **MisoraApp._on_glossary_click** (function, L7428–L7435)
  - Signature: `def _on_glossary_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._render_glossary_list`
  - Called by: `MisoraApp._on_glossary_double_click`
  - `self`/`cls` attributes referenced: `_glossary_line_map`, `_render_glossary_list`, `_selected_glossary_idx`, `txt_glossary`
- **MisoraApp._on_glossary_click.idx_str** (assignment, L7429–L7429)
  - Signature: `idx_str`
- **MisoraApp._on_glossary_click.line_no** (assignment, L7430–L7430)
  - Signature: `line_no`
- **MisoraApp._on_glossary_click.item_idx** (assignment, L7431–L7431)
  - Signature: `item_idx`
- **MisoraApp._on_glossary_double_click** (function, L7437–L7440)
  - Signature: `def _on_glossary_double_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_glossary_click`
  - `self`/`cls` attributes referenced: `_insert_selected_glossary_tag`, `_on_glossary_click`
- **MisoraApp._insert_selected_glossary_tag** (function, L7442–L7455)
  - Signature: `def _insert_selected_glossary_tag(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_insert_ruby`
  - Called by: `MisoraApp._on_glossary_double_click`
  - `self`/`cls` attributes referenced: `_filtered_glossary_items`, `_selected_glossary_idx`, `apply_ngui_wrapper`, `on_insert_ruby`
- **MisoraApp._insert_selected_glossary_tag.idx** (assignment, L7446–L7446)
  - Signature: `idx`
- **MisoraApp._insert_selected_glossary_tag.item** (assignment, L7447–L7447)
  - Signature: `item`
- **MisoraApp._insert_selected_glossary_tag.open_tag** (assignment, L7453–L7453)
  - Signature: `open_tag`
- **MisoraApp._insert_selected_glossary_tag.close_tag** (assignment, L7454–L7454)
  - Signature: `close_tag`
- **MisoraApp._insert_text_wrapper** (function, L7457–L7519)
  - Signature: `def _insert_text_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._focus_continuous_box`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._sync_continuous_box_from_widget`
  - Called by: `MisoraApp.apply_ngui_wrapper`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_current_edit_source`, `_find_continuous_box_at_index`, `_focus_continuous_box`, `_get_card_text_widget`, `_on_box0_metadata_edited`, `_sync_continuous_box_from_widget`, `current_box_idx`, `is_box0_active`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7462–L7462)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7464–L7464)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7465–L7465)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7466–L7466)
  - Signature: `selected_txt`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7477–L7477)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7479–L7479)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7480–L7480)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7481–L7481)
  - Signature: `selected_txt`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7488–L7488)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.box_idx** (assignment, L7489–L7489)
  - Signature: `box_idx`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7493–L7493)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7494–L7494)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.b1** (assignment, L7495–L7495)
  - Signature: `b1`
- **MisoraApp._insert_text_wrapper.b2** (assignment, L7496–L7496)
  - Signature: `b2`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7498–L7498)
  - Signature: `selected_txt`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7508–L7508)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7510–L7510)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7511–L7511)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7512–L7512)
  - Signature: `selected_txt`
- **MisoraApp.on_insert_ruby** (function, L7521–L7661)
  - Signature: `def on_insert_ruby(self) -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_find_continuous_box_at_index`, `_get_card_text_widget`, `_on_toggle_continuous_view`, `_update_views`, `current_box_idx`, `current_doc`, `is_box_locked`, `show_toast`, `theme`, `txt_continuous`, `txt_dialogue`, `update_idletasks`, `var_continuous_view`, `var_preview_compiled`, `winfo_height`, `winfo_rootx`, `winfo_rooty`, `winfo_width`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7534–L7534)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.target** (assignment, L7537–L7537)
  - Signature: `target`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7539–L7539)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.target** (assignment, L7543–L7543)
  - Signature: `target`
- **MisoraApp.on_insert_ruby.sel_first** (assignment, L7545–L7545)
  - Signature: `sel_first`
- **MisoraApp.on_insert_ruby.sel_last** (assignment, L7546–L7546)
  - Signature: `sel_last`
- **MisoraApp.on_insert_ruby.b1** (assignment, L7547–L7547)
  - Signature: `b1`
- **MisoraApp.on_insert_ruby.b2** (assignment, L7548–L7548)
  - Signature: `b2`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7550–L7550)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.target** (assignment, L7554–L7554)
  - Signature: `target`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7556–L7556)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.t** (assignment, L7560–L7560)
  - Signature: `t`
- **MisoraApp.on_insert_ruby.panel_fg** (assignment, L7561–L7561)
  - Signature: `panel_fg`
- **MisoraApp.on_insert_ruby.editor_fg** (assignment, L7562–L7562)
  - Signature: `editor_fg`
- **MisoraApp.on_insert_ruby.dlg** (assignment, L7564–L7564)
  - Signature: `dlg`
- **MisoraApp.on_insert_ruby.x** (assignment, L7572–L7572)
  - Signature: `x`
- **MisoraApp.on_insert_ruby.y** (assignment, L7573–L7573)
  - Signature: `y`
- **MisoraApp.on_insert_ruby.row_base** (assignment, L7584–L7584)
  - Signature: `row_base`
- **MisoraApp.on_insert_ruby.var_base** (assignment, L7587–L7587)
  - Signature: `var_base`
- **MisoraApp.on_insert_ruby.ent_base** (assignment, L7588–L7598)
  - Signature: `ent_base`
- **MisoraApp.on_insert_ruby.row_ruby** (assignment, L7601–L7601)
  - Signature: `row_ruby`
- **MisoraApp.on_insert_ruby.var_ruby** (assignment, L7604–L7604)
  - Signature: `var_ruby`
- **MisoraApp.on_insert_ruby.ent_ruby** (assignment, L7605–L7615)
  - Signature: `ent_ruby`
- **MisoraApp.on_insert_ruby.lbl_preview** (assignment, L7618–L7625)
  - Signature: `lbl_preview`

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
- Previous: `MisoraApp._build_glossary_tab.ins_bar` (L7160–L7160)
- Next: `MisoraApp._on_misora_shortcut` (L7907–L8031)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 7150–7173
```text

        self.txt_glossary.tag_configure("gl_tag", font=("Consolas", u_sz, "bold"), foreground=t["misora_pink"])
        self.txt_glossary.tag_configure("gl_title", font=("Segoe UI", u_sz, "bold"), foreground=t["fg_text"])
        self.txt_glossary.tag_configure("gl_syntax", font=("Consolas", max(8, u_sz - 1)), foreground=t["accent_blue"])
        self.txt_glossary.tag_configure("gl_desc", font=("Segoe UI", max(8, u_sz - 1)), foreground=t["fg_muted"])
        self.txt_glossary.tag_configure("gl_selected", background=t["highlight_bg"])

        self.txt_glossary.bind("<Button-1>", self._on_glossary_click)
        self.txt_glossary.bind("<Double-Button-1>", self._on_glossary_double_click)

        ins_bar = self._tag_role(tk.Frame(parent, bg=t["bg_panel"]), "panel")
        ins_bar.pack(fill="x", padx=6, pady=(0, 6))

        self.btn_insert_glossary = ttk.Button(
            ins_bar,
            text="Insert / Wrap Selected Tag into Dialogue",
            style="Pink.TButton",
            command=self._insert_selected_glossary_tag,
        )
        self.btn_insert_glossary.pack(fill="x")
        create_tooltip(self.btn_insert_glossary, "Insert / Wrap Selected Tag — Apply the selected NGUI or Ruby tag in active dialogue")

        self._render_glossary_list()

```
### After — source lines 7907–7930
```text
    def _on_misora_shortcut(self, event: tk.Event) -> Optional[str]:
        """Central shortcut dispatcher on the MisoraShortcuts bindtag (Rule 12)."""
        # 1. Skip if modal grab is active (unless it's self)
        current_grab = self.grab_current()
        if current_grab is not None and current_grab != self:
            return None

        # 2. Skip IME composition / dead keys / empty keysyms
        keysym = getattr(event, "keysym", "")
        if not keysym or keysym.startswith("dead_") or keysym in ("Next_Virtual_Key", "VoidSymbol"):
            return None

        key_lower = keysym.lower()
        state = getattr(event, "state", 0)

        # Modifier bitmasks (Windows Tkinter standard):
        # Shift: 0x0001
        # CapsLock: 0x0002 (mask out)
        # Control: 0x0004
        # Alt: 0x0008 (Mod1) or 0x0020 (Mod3)
        # NumLock: 0x0100 (mask out)
        is_shift = bool(state & 0x0001)
        is_ctrl = bool(state & 0x0004)
        is_alt = bool((state & 0x0008) or (state & 0x0020))
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
