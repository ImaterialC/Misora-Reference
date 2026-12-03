# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `16` — original lines `7305:1` to `7770:3`
- Original byte range: `[ 333988, 355552 )`
- Exact source file: `misora_part_016_L7305-L7770.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6362` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._open_fonts_folder`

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
### `MisoraApp._open_fonts_folder` (function, L7305–L7315)
```text
    def _open_fonts_folder(self) -> None:
        """Create assets/fonts/ if missing and open it in the file explorer."""
        fonts_dir = SCRIPT_DIR / "assets" / "fonts"
        try:
            fonts_dir.mkdir(parents=True, exist_ok=True)
            if sys.platform == "win32":
                os.startfile(str(fonts_dir))
            else:
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._open_fonts_folder** (function, L7305–L7315)
  - Signature: `def _open_fonts_folder(self) -> None:`
  - Calls: `MisoraApp.set_status`
  - `self`/`cls` attributes referenced: `set_status`
- **MisoraApp._open_fonts_folder.fonts_dir** (assignment, L7307–L7307)
  - Signature: `fonts_dir`
- **MisoraApp._adjust_dialogue_font_size** (function, L7317–L7323)
  - Signature: `def _adjust_dialogue_font_size(self, delta: int) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `prefs`, `var_dlg_font_sz`
- **MisoraApp._adjust_dialogue_font_size.cur** (assignment, L7318–L7318)
  - Signature: `cur`
- **MisoraApp._adjust_dialogue_font_size.new_sz** (assignment, L7319–L7319)
  - Signature: `new_sz`
- **MisoraApp._pick_theme_color** (function, L7325–L7340)
  - Signature: `def _pick_theme_color(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `_detect_active_preset_name`, `_shift_hex`, `_theme_hex_vars`, `_theme_swatch_buttons`, `theme`, `var_preset`
- **MisoraApp._pick_theme_color.cur** (assignment, L7326–L7326)
  - Signature: `cur`
- **MisoraApp._pick_theme_color.chosen** (assignment, L7327–L7327)
  - Signature: `chosen`
- **MisoraApp._pick_theme_color.hex_val** (assignment, L7329–L7329)
  - Signature: `hex_val`
- **MisoraApp._commit_theme_hex** (function, L7342–L7362)
  - Signature: `def _commit_theme_hex(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp._apply_theme_preset`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `_detect_active_preset_name`, `_shift_hex`, `_theme_hex_vars`, `_theme_swatch_buttons`, `theme`, `var_preset`
- **MisoraApp._commit_theme_hex.hvar** (assignment, L7343–L7343)
  - Signature: `hvar`
- **MisoraApp._commit_theme_hex.val** (assignment, L7346–L7346)
  - Signature: `val`
- **MisoraApp._commit_theme_hex.val** (assignment, L7348–L7348)
  - Signature: `val`
- **MisoraApp._commit_theme_hex.hex_val** (assignment, L7350–L7350)
  - Signature: `hex_val`
- **MisoraApp._apply_theme_preset** (function, L7364–L7385)
  - Signature: `def _apply_theme_preset(self, preset_name: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_theme_hex`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `_commit_theme_hex`, `_theme_swatch_buttons`, `lbl_status`, `logger`, `theme`, `var_preset`
- **MisoraApp._apply_theme_preset.preset** (assignment, L7372–L7372)
  - Signature: `preset`
- **MisoraApp._reset_customization_defaults** (function, L7387–L7409)
  - Signature: `def _reset_customization_defaults(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `lbl_status`, `logger`, `prefs`, `theme`, `var_custom_font`, `var_dlg_font_sz`, `var_font_family`, `var_preset`, `var_raw_font_sz`, `var_ui_font_sz`
- **MisoraApp._filter_glossary** (function, L7411–L7424)
  - Signature: `def _filter_glossary(self) -> None:`
  - Calls: `MisoraApp._render_glossary_list`
  - `self`/`cls` attributes referenced: `_filtered_glossary_items`, `_render_glossary_list`, `_selected_glossary_idx`, `var_glossary_filter`
- **MisoraApp._filter_glossary.q** (assignment, L7412–L7412)
  - Signature: `q`
- **MisoraApp._render_glossary_list** (function, L7426–L7448)
  - Signature: `def _render_glossary_list(self) -> None:`
  - Calls: `enumerate`, `range`, `self._glossary_line_map.clear`, `self.txt_glossary.config`, `self.txt_glossary.delete`, `self.txt_glossary.insert`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_glossary_tab`, `MisoraApp._filter_glossary`, `MisoraApp._on_glossary_click`
  - `self`/`cls` attributes referenced: `_filtered_glossary_items`, `_glossary_line_map`, `_selected_glossary_idx`, `txt_glossary`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7431–L7431)
  - Signature: `line_no`
- **MisoraApp._render_glossary_list.sel_tags** (assignment, L7433–L7433)
  - Signature: `sel_tags`
- **MisoraApp._render_glossary_list.start_line** (assignment, L7434–L7434)
  - Signature: `start_line`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7438–L7438)
  - Signature: `line_no`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7441–L7441)
  - Signature: `line_no`
- **MisoraApp._render_glossary_list.line_no** (assignment, L7446–L7446)
  - Signature: `line_no`
- **MisoraApp._on_glossary_click** (function, L7450–L7457)
  - Signature: `def _on_glossary_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._render_glossary_list`
  - Called by: `MisoraApp._on_glossary_double_click`
  - `self`/`cls` attributes referenced: `_glossary_line_map`, `_render_glossary_list`, `_selected_glossary_idx`, `txt_glossary`
- **MisoraApp._on_glossary_click.idx_str** (assignment, L7451–L7451)
  - Signature: `idx_str`
- **MisoraApp._on_glossary_click.line_no** (assignment, L7452–L7452)
  - Signature: `line_no`
- **MisoraApp._on_glossary_click.item_idx** (assignment, L7453–L7453)
  - Signature: `item_idx`
- **MisoraApp._on_glossary_double_click** (function, L7459–L7462)
  - Signature: `def _on_glossary_double_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_glossary_click`
  - `self`/`cls` attributes referenced: `_insert_selected_glossary_tag`, `_on_glossary_click`
- **MisoraApp._insert_selected_glossary_tag** (function, L7464–L7477)
  - Signature: `def _insert_selected_glossary_tag(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_insert_ruby`
  - Called by: `MisoraApp._on_glossary_double_click`
  - `self`/`cls` attributes referenced: `_filtered_glossary_items`, `_selected_glossary_idx`, `apply_ngui_wrapper`, `on_insert_ruby`
- **MisoraApp._insert_selected_glossary_tag.idx** (assignment, L7468–L7468)
  - Signature: `idx`
- **MisoraApp._insert_selected_glossary_tag.item** (assignment, L7469–L7469)
  - Signature: `item`
- **MisoraApp._insert_selected_glossary_tag.open_tag** (assignment, L7475–L7475)
  - Signature: `open_tag`
- **MisoraApp._insert_selected_glossary_tag.close_tag** (assignment, L7476–L7476)
  - Signature: `close_tag`
- **MisoraApp._insert_text_wrapper** (function, L7479–L7541)
  - Signature: `def _insert_text_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._focus_continuous_box`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._sync_continuous_box_from_widget`
  - Called by: `MisoraApp.apply_ngui_wrapper`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_current_edit_source`, `_find_continuous_box_at_index`, `_focus_continuous_box`, `_get_card_text_widget`, `_on_box0_metadata_edited`, `_sync_continuous_box_from_widget`, `current_box_idx`, `is_box0_active`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7484–L7484)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7486–L7486)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7487–L7487)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7488–L7488)
  - Signature: `selected_txt`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7499–L7499)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7501–L7501)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7502–L7502)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7503–L7503)
  - Signature: `selected_txt`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7510–L7510)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.box_idx** (assignment, L7511–L7511)
  - Signature: `box_idx`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7515–L7515)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7516–L7516)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.b1** (assignment, L7517–L7517)
  - Signature: `b1`
- **MisoraApp._insert_text_wrapper.b2** (assignment, L7518–L7518)
  - Signature: `b2`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7520–L7520)
  - Signature: `selected_txt`
- **MisoraApp._insert_text_wrapper.target** (assignment, L7530–L7530)
  - Signature: `target`
- **MisoraApp._insert_text_wrapper.sel_first** (assignment, L7532–L7532)
  - Signature: `sel_first`
- **MisoraApp._insert_text_wrapper.sel_last** (assignment, L7533–L7533)
  - Signature: `sel_last`
- **MisoraApp._insert_text_wrapper.selected_txt** (assignment, L7534–L7534)
  - Signature: `selected_txt`
- **MisoraApp.on_insert_ruby** (function, L7543–L7683)
  - Signature: `def on_insert_ruby(self) -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_find_continuous_box_at_index`, `_get_card_text_widget`, `_on_toggle_continuous_view`, `_update_views`, `current_box_idx`, `current_doc`, `is_box_locked`, `show_toast`, `theme`, `txt_continuous`, `txt_dialogue`, `update_idletasks`, `var_continuous_view`, `var_preview_compiled`, `winfo_height`, `winfo_rootx`, `winfo_rooty`, `winfo_width`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7556–L7556)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.target** (assignment, L7559–L7559)
  - Signature: `target`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7561–L7561)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.target** (assignment, L7565–L7565)
  - Signature: `target`
- **MisoraApp.on_insert_ruby.sel_first** (assignment, L7567–L7567)
  - Signature: `sel_first`
- **MisoraApp.on_insert_ruby.sel_last** (assignment, L7568–L7568)
  - Signature: `sel_last`
- **MisoraApp.on_insert_ruby.b1** (assignment, L7569–L7569)
  - Signature: `b1`
- **MisoraApp.on_insert_ruby.b2** (assignment, L7570–L7570)
  - Signature: `b2`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7572–L7572)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.target** (assignment, L7576–L7576)
  - Signature: `target`
- **MisoraApp.on_insert_ruby.selected_base** (assignment, L7578–L7578)
  - Signature: `selected_base`
- **MisoraApp.on_insert_ruby.t** (assignment, L7582–L7582)
  - Signature: `t`
- **MisoraApp.on_insert_ruby.panel_fg** (assignment, L7583–L7583)
  - Signature: `panel_fg`
- **MisoraApp.on_insert_ruby.editor_fg** (assignment, L7584–L7584)
  - Signature: `editor_fg`
- **MisoraApp.on_insert_ruby.dlg** (assignment, L7586–L7586)
  - Signature: `dlg`
- **MisoraApp.on_insert_ruby.x** (assignment, L7594–L7594)
  - Signature: `x`
- **MisoraApp.on_insert_ruby.y** (assignment, L7595–L7595)
  - Signature: `y`
- **MisoraApp.on_insert_ruby.row_base** (assignment, L7606–L7606)
  - Signature: `row_base`
- **MisoraApp.on_insert_ruby.var_base** (assignment, L7609–L7609)
  - Signature: `var_base`
- **MisoraApp.on_insert_ruby.ent_base** (assignment, L7610–L7620)
  - Signature: `ent_base`
- **MisoraApp.on_insert_ruby.row_ruby** (assignment, L7623–L7623)
  - Signature: `row_ruby`
- **MisoraApp.on_insert_ruby.var_ruby** (assignment, L7626–L7626)
  - Signature: `var_ruby`
- **MisoraApp.on_insert_ruby.ent_ruby** (assignment, L7627–L7637)
  - Signature: `ent_ruby`
- **MisoraApp.on_insert_ruby.lbl_preview** (assignment, L7640–L7647)
  - Signature: `lbl_preview`
- **MisoraApp.on_insert_ruby._update_preview** (function, L7650–L7651)
  - Signature: `def _update_preview(*_args: Any) -> None:`
  - Calls: `lbl_preview.config`, `var_base.get`, `var_ruby.get`
- **MisoraApp.on_insert_ruby._safe_close** (function, L7656–L7659)
  - Signature: `def _safe_close(_event: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp.on_insert_ruby._commit** (function, L7661–L7673)
  - Signature: `def _commit(_event: Optional[tk.Event] = None) -> None:`
  - Calls: `_safe_close`, `self._commit_widget_edit`, `self._get_active_text_widget`, `self._insert_text_wrapper`, `var_base.get`, `var_ruby.get`, `var_ruby.get.strip`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_get_active_text_widget`, `_insert_text_wrapper`
- **MisoraApp.on_insert_ruby._commit.r_txt** (assignment, L7662–L7662)
  - Signature: `r_txt`
- **MisoraApp.on_insert_ruby._commit.b_txt** (assignment, L7663–L7663)
  - Signature: `b_txt`
- **MisoraApp.on_insert_ruby._commit.target** (assignment, L7671–L7671)
  - Signature: `target`
- **MisoraApp.on_insert_ruby.btn_row** (assignment, L7675–L7675)
  - Signature: `btn_row`
- **MisoraApp._prompt_insert_ruby** (assignment, L7685–L7685)
  - Signature: `_prompt_insert_ruby`
- **MisoraApp._highlight_ngui_tags** (function, L7687–L7718)
  - Signature: `def _highlight_ngui_tags(self) -> None:`
  - Calls: `MisoraApp._apply_overflow_highlights`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_apply_overflow_highlights`, `current_doc`, `txt_continuous`, `txt_dialogue`, `var_preview_compiled`
- **MisoraApp._highlight_ngui_tags.text** (assignment, L7693–L7693)
  - Signature: `text`
- **MisoraApp._highlight_ngui_tags.cont_tx** (assignment, L7701–L7701)
  - Signature: `cont_tx`
- **MisoraApp._highlight_ngui_tags.marks** (assignment, L7705–L7705)
  - Signature: `marks`
- **MisoraApp._highlight_ngui_tags.s_mark** (assignment, L7707–L7707)
  - Signature: `s_mark`
- **MisoraApp._highlight_ngui_tags.e_mark** (assignment, L7708–L7708)
  - Signature: `e_mark`
- **MisoraApp._highlight_ngui_tags.box_tx** (assignment, L7710–L7710)
  - Signature: `box_tx`
- **MisoraApp._sync_gd_scroll_bounds** (function, L7720–L7731)
  - Signature: `def _sync_gd_scroll_bounds(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `max`, `self.gd_canvas.configure`, `self.gd_canvas.itemconfigure`, `self.gd_canvas.winfo_height`, `self.gd_canvas.winfo_width`, `self.gd_canvas.yview_moveto`, `self.gd_inner.winfo_reqheight`
  - Called by: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_gd_canvas_win`, `gd_canvas`, `gd_inner`
- **MisoraApp._sync_gd_scroll_bounds.canvas_w** (assignment, L7722–L7722)
  - Signature: `canvas_w`
- **MisoraApp._sync_gd_scroll_bounds.canvas_h** (assignment, L7723–L7723)
  - Signature: `canvas_h`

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
- Previous: `MisoraApp._refresh_custom_fonts.fams` (L7296–L7296)
- Next: `MisoraApp._on_toggle_continuous_view` (L7771–L7826)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 7281–7304
```text

    def _on_custom_font_selected(self) -> None:
        """Select a user-managed custom font from assets/fonts or custom_fonts.txt."""
        if not hasattr(self, "var_custom_font"):
            return
        fam = self.var_custom_font.get().strip()
        if not fam:
            return
        self.prefs["dialogue_font_family"] = fam
        self._apply_theme_and_fonts_live(save=True)

    def _refresh_custom_fonts(self) -> None:
        """Rescan assets/fonts/ for .ttf/.otf and custom_fonts.txt without Admin rights."""
        if not hasattr(self, "font_manager"):
            return
        fams = self.font_manager.refresh()
        if hasattr(self, "cb_custom_font"):
            self.cb_custom_font.configure(values=fams)
        if self.font_manager.load_errors:
            self.set_status(self.font_manager.load_errors[0], is_error=True)
        else:
            self.show_toast(f"Loaded {len(fams)} custom font(s).")
        self._apply_theme_and_fonts_live(save=False)

```
### After — source lines 7771–7794
```text
    def _on_toggle_continuous_view(self) -> None:
        """Switch Game Display between Dialogue mode and Virtualized All Script mode (U-05 / S10)."""
        self._flush_quick_edit_session()
        self._as_highlighted_idx = None
        if self.var_continuous_view.get():
            char_offset = 0
            try:
                target_w = self.txt_box0_summary if self.is_box0_active else self.txt_dialogue
                diff = target_w.count("1.0", "insert", "chars")
                char_offset = max(0, diff[0] if diff else 0)
            except Exception:
                char_offset = 0

            # U-05: Entering All Script removes/disables All Script Preview
            if getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
                self.var_preview_compiled.set(False)
            self._sync_preview_toggle_availability()

            self.gd_scroll_wrap.pack_forget()
            self.continuous_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))
            self._update_top_header_title()
            self._update_views()
            if hasattr(self, "_switch_bottom_tab"):
                self._switch_bottom_tab("quick_edit", flush=False)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
