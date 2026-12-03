# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `3` — original lines `1304:1` to `1917:3`
- Original byte range: `[ 57738, 89710 )`
- Exact source file: `misora_part_003_L1304-L1917.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `8539` (heuristic only; not model-tokenizer exact)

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
- **MisoraApp._TK_VAR_ATTRS** (assignment, L1304–L1315)
  - Signature: `_TK_VAR_ATTRS`
- **MisoraApp._teardown_app_resources** (function, L1317–L1473)
  - Signature: `def _teardown_app_resources(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._close_splash_safely`, `MisoraApp.destroy`
  - Called by: `MisoraApp._on_root_destroy`, `MisoraApp.destroy`
  - `self`/`cls` attributes referenced: `_TK_VAR_ATTRS`, `__dict__`, `_cancel_mtl_all_batch`, `_cleanup_drag_and_drop`, `_close_speaker_autocomplete`, `_close_splash_safely`, `_destroyed`, `_progress_mgr`, `_search_cancel_event`, `_teardown_done`, `_toast_active`, `_toast_queue`, `_toast_widget`, `_xuat_index_cancel`, `_xuat_index_thread`, `after_cancel`, `search_cancel_flag`, `tk`, `winfo_children`
- **MisoraApp._teardown_app_resources.prev** (assignment, L1331–L1331)
  - Signature: `prev`
- **MisoraApp._teardown_app_resources.installed** (assignment, L1332–L1332)
  - Signature: `installed`
- **MisoraApp._teardown_app_resources.job_id** (assignment, L1371–L1371)
  - Signature: `job_id`
- **MisoraApp._teardown_app_resources._tk_or_img_types** (assignment, L1418–L1422)
  - Signature: `_tk_or_img_types`
- **MisoraApp._teardown_app_resources.sig** (assignment, L1428–L1428)
  - Signature: `sig`
- **MisoraApp._teardown_app_resources.c** (assignment, L1466–L1466)
  - Signature: `c`
- **MisoraApp._on_root_destroy** (function, L1475–L1477)
  - Signature: `def _on_root_destroy(self, event: tk.Event) -> None:`
  - Calls: `MisoraApp._teardown_app_resources`
  - `self`/`cls` attributes referenced: `_teardown_app_resources`
- **MisoraApp.destroy** (function, L1479–L1559)
  - Signature: `def destroy(self) -> None:`
  - Calls: `MisoraApp._clear_card_registry`, `MisoraApp._teardown_app_resources`, `MisoraApp.destroy`
  - Called by: `MisoraApp._clear_card_registry`, `MisoraApp._close_existing_xuat_cleanup_dialog`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._on_app_exit`, `MisoraApp._on_dnd_settings_dialog._safe_close`, `MisoraApp._on_dnd_settings_dialog._save`, `MisoraApp._prompt_append_speaker_attribute._safe_close`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._render_continuous_view`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._show_box_paste_mode_dialog._choose`, `MisoraApp._show_csif_paste_chooser._choose`, `MisoraApp._teardown_app_resources`, `MisoraApp.destroy`, `MisoraApp.on_about._close_about`, `MisoraApp.on_insert_ruby._safe_close`, `MisoraApp.on_launch_datamine._cancel`, `MisoraApp.on_launch_datamine._ok`, `MisoraApp.on_open_paths_dialog._safe_close`
  - `self`/`cls` attributes referenced: `__dict__`, `_all_menus`, `_all_script_render_images`, `_as_box0_card`, `_as_card_pool`, `_clear_card_registry`, `_dialogue_preview_images`, `_progress_mgr`, `_qe_seg_widgets`, `_qe_session`, `_teardown_app_resources`, `children`, `current_unity_env`, `font_manager`, `logger`
- **MisoraApp.destroy._dead_widgets** (assignment, L1514–L1514)
  - Signature: `_dead_widgets`
- **MisoraApp.destroy._w_stack** (assignment, L1515–L1515)
  - Signature: `_w_stack`
- **MisoraApp.destroy._w** (assignment, L1517–L1517)
  - Signature: `_w`
- **MisoraApp.destroy._ch** (assignment, L1519–L1519)
  - Signature: `_ch`
- **MisoraApp.destroy._ch** (assignment, L1535–L1535)
  - Signature: `_ch`
- **MisoraApp._cleanup_config_tmp_file** (function, L1564–L1591)
  - Signature: `def _cleanup_config_tmp_file(self, tmp_path: Path) -> bool:`
  - Calls: `getattr`, `os.chmod`, `self.logger.warning`, `tmp_path.exists`, `tmp_path.unlink`
  - Called by: `MisoraApp._load_user_prefs`, `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._load_user_prefs** (function, L1593–L1744)
  - Signature: `def _load_user_prefs(self) -> Dict[str, Any]:`
  - Calls: `MisoraApp._cleanup_config_tmp_file`, `MisoraApp._load_user_prefs._load_path`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_cleanup_config_tmp_file`, `_datamine_confirm_skip`, `_font_migration_notice`, `_left_dock_tab`, `_left_dock_width`, `_mtl_drawer_enabled_engines`, `_saved_active_file`, `_saved_continuous_view`, `_saved_geometry`, `_saved_opened_files`, `_saved_show_ngui_ribbon`, `_saved_sync_xuat`, `backup_folder`, `bepinex_project_folder`, `datamine_exe`, `dnd_batch_threshold`, `dnd_filter_binary`, `dnd_size_threshold_mb`, `external_editor_path`, `font_manager`, `last_opened_dir`, `logger`, `mtl_config`, `notepadpp_path`, `project_folder`, `recent_files`, `selected_search_folder`, `show_column_ruler`, `show_line_numbers`, `xuat_archive_dir`, `xuat_archive_ext`, `xuat_archive_strategy`, `xuat_safety_backup_enabled`
- **MisoraApp._load_user_prefs.orphan_tmp** (assignment, L1595–L1595)
  - Signature: `orphan_tmp`
- **MisoraApp._load_user_prefs.merged_theme** (assignment, L1602–L1602)
  - Signature: `merged_theme`
- **MisoraApp._load_user_prefs.merged_debug** (assignment, L1603–L1607)
  - Signature: `merged_debug`
- **MisoraApp._load_user_prefs.prefs** (assignment, L1608–L1615)
  - Signature: `prefs`
- **MisoraApp._load_user_prefs.raw** (assignment, L1618–L1618)
  - Signature: `raw`
- **MisoraApp._load_user_prefs.raw_fam** (assignment, L1621–L1621)
  - Signature: `raw_fam`
- **MisoraApp._load_user_prefs.val** (assignment, L1637–L1637)
  - Signature: `val`
- **MisoraApp._load_user_prefs.saved_theme** (assignment, L1640–L1640)
  - Signature: `saved_theme`
- **MisoraApp._load_user_prefs.hv** (assignment, L1643–L1643)
  - Signature: `hv`
- **MisoraApp._load_user_prefs.saved_dbg** (assignment, L1646–L1646)
  - Signature: `saved_dbg`
- **MisoraApp._load_user_prefs.scats** (assignment, L1653–L1653)
  - Signature: `scats`
- **MisoraApp._load_user_prefs._load_path** (function, L1662–L1664)
  - Signature: `def _load_path(key: str) -> Optional[Path]:`
  - Calls: `Path`, `isinstance`, `raw.get`
  - Called by: `MisoraApp._load_user_prefs`
- **MisoraApp._load_user_prefs._load_path.v** (assignment, L1663–L1663)
  - Signature: `v`
- **MisoraApp._load_user_prefs.defaults** (assignment, L1709–L1715)
  - Signature: `defaults`
- **MisoraApp._load_user_prefs.val** (assignment, L1717–L1717)
  - Signature: `val`
- **MisoraApp._load_user_prefs.raw_xc** (assignment, L1721–L1721)
  - Signature: `raw_xc`
- **MisoraApp._load_user_prefs.arch_dir_str** (assignment, L1725–L1725)
  - Signature: `arch_dir_str`
- **MisoraApp._load_user_prefs.arch_ext_str** (assignment, L1728–L1728)
  - Signature: `arch_ext_str`
- **MisoraApp._load_user_prefs.ext_clean** (assignment, L1730–L1730)
  - Signature: `ext_clean`
- **MisoraApp._load_user_prefs.arch_strat** (assignment, L1732–L1732)
  - Signature: `arch_strat`
- **MisoraApp._load_user_prefs.ts** (assignment, L1738–L1738)
  - Signature: `ts`
- **MisoraApp._load_user_prefs.bak_path** (assignment, L1739–L1739)
  - Signature: `bak_path`
- **MisoraApp._save_user_prefs** (function, L1746–L1836)
  - Signature: `def _save_user_prefs(self, silent: bool = False) -> bool:`
  - Calls: `MisoraApp._cleanup_config_tmp_file`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._clear_recent_files`, `MisoraApp._on_app_exit`, `MisoraApp._on_debug_settings_changed`, `MisoraApp._on_mtl_drawer_engine_toggled`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._on_toggle_ngui_ribbon`, `MisoraApp._on_toggle_xuat_safety_backup`, `MisoraApp._process_opened_folder`, `MisoraApp._set_mtl_drawer_engine_enabled`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_clear_external_editor`, `MisoraApp.on_open_file`, `MisoraApp.on_select_datamine_exe`, `MisoraApp.on_set_external_editor`
  - `self`/`cls` attributes referenced: `_cleanup_config_tmp_file`, `_datamine_confirm_skip`, `_left_dock_tab`, `_left_dock_width`, `backup_folder`, `bepinex_project_folder`, `current_file_path`, `datamine_exe`, `external_editor_path`, `last_opened_dir`, `logger`, `mtl_config`, `notepadpp_path`, `prefs`, `project_folder`, `selected_search_folder`, `show_column_ruler`, `show_line_numbers`, `show_toast`, `theme`, `var_continuous_view`, `var_show_column_ruler`, `var_show_line_numbers`, `var_show_ngui_ribbon`, `var_sync_xuat`, `var_xuat_safety_backup`, `winfo_exists`, `xuat_archive_dir`, `xuat_archive_strategy`
- **MisoraApp._save_user_prefs.tmp_path** (assignment, L1748–L1748)
  - Signature: `tmp_path`
- **MisoraApp._save_user_prefs.dbg_snapshot** (assignment, L1750–L1750)
  - Signature: `dbg_snapshot`
- **MisoraApp._save_user_prefs.payload** (assignment, L1753–L1805)
  - Signature: `payload`
- **MisoraApp._save_user_prefs.encoded_payload** (assignment, L1807–L1807)
  - Signature: `encoded_payload`
- **MisoraApp._save_user_prefs.tmp_path** (assignment, L1809–L1809)
  - Signature: `tmp_path`
- **MisoraApp._detect_active_preset_name** (function, L1838–L1843)
  - Signature: `def _detect_active_preset_name(self) -> str:`
  - Calls: `THEME_PRESETS.items`, `all`, `preset.items`, `self.theme.get`, `self.theme.get.lower`, `v.lower`
  - Called by: `MisoraApp._build_customize_tab`, `MisoraApp._commit_theme_hex`, `MisoraApp._pick_theme_color`
  - `self`/`cls` attributes referenced: `theme`
- **MisoraApp._is_dark_color** (function, L1845–L1848)
  - Signature: `@staticmethod      def _is_dark_color(hex_color: str) -> bool:`
  - Calls: `wcag_relative_luminance`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._build_main_panels`, `MisoraApp._is_light_theme`
- **MisoraApp._is_light_theme** (function, L1850–L1852)
  - Signature: `def _is_light_theme(self) -> bool:`
  - Calls: `MisoraApp._is_dark_color`
  - Called by: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_as_box0_card`, `MisoraApp._build_main_panels`, `MisoraApp._configure_editor_rich_tags`, `MisoraApp._draw_single_pixel_ruler`, `MisoraApp._highlight_active_card_header`, `MisoraApp._update_char_overflow_indicator`
  - `self`/`cls` attributes referenced: `_is_dark_color`, `theme`
- **MisoraApp._shift_hex** (function, L1854–L1862)
  - Signature: `@staticmethod      def _shift_hex(hex_color: str, delta: int) -> str:`
  - Calls: `HEX_COLOR_RE.match`, `int`, `max`, `min`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_main_panels`, `MisoraApp._commit_theme_hex`, `MisoraApp._pick_theme_color`
- **MisoraApp._shift_hex.r** (assignment, L1859–L1859)
  - Signature: `r`
- **MisoraApp._shift_hex.g** (assignment, L1860–L1860)
  - Signature: `g`
- **MisoraApp._shift_hex.b** (assignment, L1861–L1861)
  - Signature: `b`
- **MisoraApp._tag_role** (function, L1864–L1867)
  - Signature: `def _tag_role(self, widget: tk.Widget, role: str) -> tk.Widget:`
  - Calls: `setattr`
  - Called by: `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._rebuild_mtl_drawer_cards`
- **MisoraApp.dialogue_font_family** (function, L1869–L1872)
  - Signature: `@property      def dialogue_font_family(self) -> str:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - `self`/`cls` attributes referenced: `_resolve_active_dialogue_font_parts`
- **MisoraApp.dialogue_font_family** (function, L1874–L1879)
  - Signature: `@dialogue_font_family.setter      def dialogue_font_family(self, value: str) -> None:`
  - Calls: `hasattr`, `self.var_font_family.set`, `str`, `str.strip`
  - `self`/`cls` attributes referenced: `prefs`, `var_font_family`
- **MisoraApp.dialogue_font_family.val** (assignment, L1876–L1876)
  - Signature: `val`
- **MisoraApp.dialogue_font_size** (function, L1881–L1884)
  - Signature: `@property      def dialogue_font_size(self) -> int:`
  - Calls: `int`, `self.prefs.get`
  - `self`/`cls` attributes referenced: `prefs`
- **MisoraApp.dialogue_font_size** (function, L1886–L1891)
  - Signature: `@dialogue_font_size.setter      def dialogue_font_size(self, value: int) -> None:`
  - Calls: `hasattr`, `int`, `max`, `min`, `self.var_dlg_font_sz.set`
  - `self`/`cls` attributes referenced: `prefs`, `var_dlg_font_sz`
- **MisoraApp.dialogue_font_size.sz** (assignment, L1888–L1888)
  - Signature: `sz`
- **MisoraApp._get_available_font_families** (function, L1893–L1897)
  - Signature: `def _get_available_font_families(self) -> Tuple[str, ...]:`
  - Calls: `tkfont.families`, `tuple`
  - Called by: `MisoraApp._get_ruler_measure_font`, `MisoraApp._resolve_active_dialogue_font_parts`
- **MisoraApp._resolve_active_dialogue_font_parts** (function, L1899–L1903)
  - Signature: `def _resolve_active_dialogue_font_parts(self) -> Tuple[str, Optional[str]]:`
  - Calls: `MisoraApp._get_available_font_families`
  - Called by: `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._get_dialogue_measure_font`, `MisoraApp.dialogue_font_family`
  - `self`/`cls` attributes referenced: `_get_available_font_families`, `font_manager`, `prefs`
- **MisoraApp._resolve_active_dialogue_font_parts.sel** (assignment, L1900–L1900)
  - Signature: `sel`
- **MisoraApp._get_dialogue_font_tuple** (function, L1905–L1916)
  - Signature: `def _get_dialogue_font_tuple(self, size: Optional[int] = None, *styles: str) -> Tuple[Any, ...]:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - Called by: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_as_box0_card`, `MisoraApp._build_main_panels`, `MisoraApp._populate_as_card_body`
  - `self`/`cls` attributes referenced: `_resolve_active_dialogue_font_parts`, `dialogue_font_size`
- **MisoraApp._get_dialogue_font_tuple.sz** (assignment, L1907–L1907)
  - Signature: `sz`
- **MisoraApp._get_dialogue_font_tuple.style_list** (assignment, L1908–L1908)
  - Signature: `style_list`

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
- Previous: `MisoraApp._on_app_exit.completed_destroy` (L1298–L1298)
- Next: `MisoraApp._apply_theme_and_fonts_live` (L1918–L2281)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 1280–1303
```text
                pass

            self.logger.info("UI / Theme / Config", "Saving configuration on exit...")
            if not self._save_user_prefs(silent=True):
                if getattr(self, "logger", None):
                    self.logger.warning(
                        "UI / Theme / Config",
                        f"Preferences could not be saved on exit ('{CONFIG_PATH}'); continuing exit.",
                    )
                try:
                    if hasattr(self, "winfo_exists") and self.winfo_exists():
                        if hasattr(self, "set_status"):
                            self.set_status("Warning: Failed to save preferences on exit.", is_error=True)
                        elif hasattr(self, "lbl_status") and self.lbl_status is not None and self.lbl_status.winfo_exists():
                            self.lbl_status.config(text="Warning: Failed to save preferences on exit.")
                except tk.TclError:
                    pass
            self._cleanup_drag_and_drop()
            completed_destroy = True
            self.destroy()
        finally:
            if not completed_destroy:
                self._exit_in_progress = False

```
### After — source lines 1918–1941
```text
    def _apply_theme_and_fonts_live(self, save: bool = True) -> None:
        """Re-apply current theme colors (with WCAG contrast) and font sizes across all active widgets."""
        THEME.update(self.theme)
        self._apply_styles()

        t = self.theme
        d_fam = self.dialogue_font_family
        d_sz = self.dialogue_font_size
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        r_sz = int(self.prefs["raw_font_size"])
        u_sz = int(self.prefs["ui_font_size"])

        accent_fg = best_contrast_fg(t["misora_pink"])
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.configure(bg=t["bg_dark"])

        for menu_obj in getattr(self, "_all_menus", []):
            try:
                menu_obj.configure(
                    bg=t["bg_panel"],
                    fg=panel_fg,
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
