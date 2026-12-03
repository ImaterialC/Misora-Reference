# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `5` — original lines `2692:1` to `3437:3`
- Original byte range: `[ 124814, 157853 )`
- Exact source file: `misora_part_005_L2692-L3437.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `section_comment`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9664` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_dnd_settings_dialog`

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
### `MisoraApp._on_dnd_settings_dialog` (function, L2692–L2780)
```text
    def _on_dnd_settings_dialog(self) -> None:
        """Dialog to configure Drag & Drop safety thresholds and filters."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Drag & Drop Safety Settings")
        dlg.geometry("480x280")
        dlg.minsize(440, 240)
        dlg.transient(self)
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_dnd_settings_dialog** (function, L2692–L2780)
  - Signature: `def _on_dnd_settings_dialog(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `theme`
- **MisoraApp._on_dnd_settings_dialog.t** (assignment, L2694–L2694)
  - Signature: `t`
- **MisoraApp._on_dnd_settings_dialog.dlg** (assignment, L2695–L2695)
  - Signature: `dlg`
- **MisoraApp._on_dnd_settings_dialog.fg_panel** (assignment, L2703–L2703)
  - Signature: `fg_panel`
- **MisoraApp._on_dnd_settings_dialog.fg_editor** (assignment, L2704–L2704)
  - Signature: `fg_editor`
- **MisoraApp._on_dnd_settings_dialog.content** (assignment, L2706–L2706)
  - Signature: `content`
- **MisoraApp._on_dnd_settings_dialog.var_filter** (assignment, L2717–L2717)
  - Signature: `var_filter`
- **MisoraApp._on_dnd_settings_dialog.cb** (assignment, L2718–L2726)
  - Signature: `cb`
- **MisoraApp._on_dnd_settings_dialog.r1** (assignment, L2730–L2730)
  - Signature: `r1`
- **MisoraApp._on_dnd_settings_dialog.var_batch** (assignment, L2733–L2733)
  - Signature: `var_batch`
- **MisoraApp._on_dnd_settings_dialog.ent_batch** (assignment, L2734–L2734)
  - Signature: `ent_batch`
- **MisoraApp._on_dnd_settings_dialog.r2** (assignment, L2739–L2739)
  - Signature: `r2`
- **MisoraApp._on_dnd_settings_dialog.var_size** (assignment, L2742–L2742)
  - Signature: `var_size`
- **MisoraApp._on_dnd_settings_dialog.ent_size** (assignment, L2743–L2743)
  - Signature: `ent_size`
- **MisoraApp._on_dnd_settings_dialog.btn_bar** (assignment, L2748–L2748)
  - Signature: `btn_bar`
- **MisoraApp._on_dnd_settings_dialog._safe_close** (function, L2751–L2753)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None):`
  - Calls: `MisoraApp.destroy`
- **MisoraApp._on_dnd_settings_dialog._save** (function, L2755–L2775)
  - Signature: `def _save():`
  - Calls: `MisoraApp.destroy`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `dnd_batch_threshold`, `dnd_filter_binary`, `dnd_size_threshold_mb`, `lbl_status`
- **MisoraApp._on_dnd_settings_dialog._save.b_val** (assignment, L2757–L2757)
  - Signature: `b_val`
- **MisoraApp._on_dnd_settings_dialog._save.b_val** (assignment, L2759–L2759)
  - Signature: `b_val`
- **MisoraApp._on_dnd_settings_dialog._save.s_val** (assignment, L2761–L2761)
  - Signature: `s_val`
- **MisoraApp._on_dnd_settings_dialog._save.s_val** (assignment, L2763–L2763)
  - Signature: `s_val`
- **MisoraApp._handle_dropped_paths** (function, L2782–L2870)
  - Signature: `def _handle_dropped_paths(self, paths: List[Path]) -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._process_opened_folder`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_check_batch_safety`, `_dnd_in_progress`, `_process_opened_folder`, `lbl_status`, `logger`, `open_file`, `open_project`, `show_toast`
- **MisoraApp._handle_dropped_paths.known_binary_exts** (assignment, L2790–L2798)
  - Signature: `known_binary_exts`
- **MisoraApp._handle_dropped_paths.files** (assignment, L2800–L2800)
  - Signature: `files`
- **MisoraApp._handle_dropped_paths.dirs** (assignment, L2801–L2801)
  - Signature: `dirs`
- **MisoraApp._handle_dropped_paths.empty_files** (assignment, L2805–L2805)
  - Signature: `empty_files`
- **MisoraApp._handle_dropped_paths.misora_files** (assignment, L2818–L2818)
  - Signature: `misora_files`
- **MisoraApp._handle_dropped_paths.regular_files** (assignment, L2819–L2819)
  - Signature: `regular_files`
- **MisoraApp._handle_dropped_paths.files** (assignment, L2822–L2822)
  - Signature: `files`
- **MisoraApp._handle_dropped_paths.filter_bin** (assignment, L2825–L2825)
  - Signature: `filter_bin`
- **MisoraApp._handle_dropped_paths.to_open** (assignment, L2827–L2827)
  - Signature: `to_open`
- **MisoraApp._handle_dropped_paths.skipped** (assignment, L2828–L2828)
  - Signature: `skipped`
- **MisoraApp._handle_dropped_paths.to_open** (assignment, L2830–L2830)
  - Signature: `to_open`
- **MisoraApp._handle_dropped_paths.skipped** (assignment, L2831–L2831)
  - Signature: `skipped`
- **MisoraApp._handle_dropped_paths.opened** (assignment, L2840–L2840)
  - Signature: `opened`
- **MisoraApp._handle_dropped_paths.opened** (assignment, L2844–L2844)
  - Signature: `opened`
- **MisoraApp._handle_dropped_paths.msg** (assignment, L2847–L2847)
  - Signature: `msg`
- **MisoraApp._handle_dropped_paths.msg** (assignment, L2849–L2849)
  - Signature: `msg`
- **MisoraApp._handle_dropped_paths.extra_count** (assignment, L2857–L2857)
  - Signature: `extra_count`
- **MisoraApp._handle_dropped_paths.extra_names** (assignment, L2858–L2858)
  - Signature: `extra_names`
- **MisoraApp._handle_dropped_paths.extra_names** (assignment, L2860–L2860)
  - Signature: `extra_names`
- **MisoraApp._handle_dropped_paths.warn_msg** (assignment, L2861–L2861)
  - Signature: `warn_msg`
- **MisoraApp._process_opened_folder** (function, L2872–L2972)
  - Signature: `def _process_opened_folder(self, folder: Path, source_label: str = "Folder") -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_scope_widgets`, `MisoraApp.open_file`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_folder`
  - `self`/`cls` attributes referenced: `_check_batch_safety`, `_save_user_prefs`, `_sync_scope_widgets`, `folder_path_var`, `last_opened_dir`, `lbl_status`, `logger`, `open_file`, `scope_var`, `selected_search_folder`, `show_toast`
- **MisoraApp._process_opened_folder.folder** (assignment, L2874–L2874)
  - Signature: `folder`
- **MisoraApp._process_opened_folder.story_files** (assignment, L2876–L2880)
  - Signature: `story_files`
- **MisoraApp._process_opened_folder.ans** (assignment, L2900–L2900)
  - Signature: `ans`
- **MisoraApp._process_opened_folder.ans** (assignment, L2902–L2908)
  - Signature: `ans`
- **MisoraApp._process_opened_folder.ans** (assignment, L2933–L2940)
  - Signature: `ans`
- **MisoraApp._process_opened_folder.opened** (assignment, L2943–L2943)
  - Signature: `opened`
- **MisoraApp._process_opened_folder.opened** (assignment, L2947–L2947)
  - Signature: `opened`
- **MisoraApp._set_project_folder** (function, L2977–L2985)
  - Signature: `def _set_project_folder(self, folder: Union[str, Path]) -> None:`
  - Calls: `MisoraApp._refresh_xuat_index_async`, `MisoraApp._resolve_xuat_text_root`
  - Called by: `MisoraApp._detect_environment`, `MisoraApp._on_folder_path_var_trace`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_start_search`
  - `self`/`cls` attributes referenced: `_refresh_xuat_index_async`, `_resolve_xuat_text_root`, `bepinex_project_folder`, `project_folder`, `xuat_search_roots`
- **MisoraApp._set_project_folder.p** (assignment, L2979–L2979)
  - Signature: `p`
- **MisoraApp._set_project_folder.xuat_dir** (assignment, L2982–L2982)
  - Signature: `xuat_dir`
- **MisoraApp._resolve_xuat_text_root** (function, L2987–L3000)
  - Signature: `def _resolve_xuat_text_root(self, proj_dir: Optional[Path]) -> Optional[Path]:`
  - Calls: `c.is_dir`, `proj_dir.is_dir`
  - Called by: `MisoraApp._set_project_folder`
- **MisoraApp._resolve_xuat_text_root.candidates** (assignment, L2991–L2996)
  - Signature: `candidates`
- **MisoraApp._resolve_project_search_roots** (function, L3002–L3037)
  - Signature: `def _resolve_project_search_roots(self, proj_dir: Optional[Path]) -> List[Path]:`
  - Calls: `Path`, `Path.exists`, `base.is_dir`, `p.is_dir`, `p.name.lower`, `r_dir.is_dir`, `roots.append`, `t_dir.is_dir`
  - Called by: `MisoraApp.on_start_search`
- **MisoraApp._resolve_project_search_roots.p** (assignment, L3010–L3010)
  - Signature: `p`
- **MisoraApp._resolve_project_search_roots.sub_bases** (assignment, L3013–L3017)
  - Signature: `sub_bases`
- **MisoraApp._resolve_project_search_roots.t_dir** (assignment, L3020–L3020)
  - Signature: `t_dir`
- **MisoraApp._resolve_project_search_roots.r_dir** (assignment, L3021–L3021)
  - Signature: `r_dir`
- **MisoraApp._resolve_project_search_roots.roots** (assignment, L3022–L3022)
  - Signature: `roots`
- **MisoraApp._detect_environment** (function, L3039–L3067)
  - Signature: `def _detect_environment(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_set_project_folder`, `notepadpp_path`, `project_folder`
- **MisoraApp._detect_environment.candidates** (assignment, L3041–L3044)
  - Signature: `candidates`
- **MisoraApp._detect_environment.active_proj** (assignment, L3045–L3045)
  - Signature: `active_proj`
- **MisoraApp._detect_environment.found_proj** (assignment, L3049–L3049)
  - Signature: `found_proj`
- **MisoraApp._detect_environment.found_proj** (assignment, L3052–L3052)
  - Signature: `found_proj`
- **MisoraApp._detect_environment.candidate** (assignment, L3064–L3064)
  - Signature: `candidate`
- **MisoraApp._get_backup_dir** (function, L3069–L3077)
  - Signature: `def _get_backup_dir(self) -> Path:`
  - Calls: `Path`, `default_bak.mkdir`, `p.mkdir`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_open_backups_folder`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `backup_folder`
- **MisoraApp._get_backup_dir.p** (assignment, L3072–L3072)
  - Signature: `p`
- **MisoraApp._get_backup_dir.default_bak** (assignment, L3075–L3075)
  - Signature: `default_bak`
- **MisoraApp._apply_styles** (function, L3079–L3436)
  - Signature: `def _apply_styles(self) -> None:`
  - Calls: `MisoraApp._apply_styles._configure_toggle_style`, `MisoraApp._is_dark_color`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp.__init__`, `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_is_dark_color`, `_shift_hex`, `prefs`, `theme`
- **MisoraApp._apply_styles.t** (assignment, L3081–L3081)
  - Signature: `t`
- **MisoraApp._apply_styles.u_sz** (assignment, L3082–L3082)
  - Signature: `u_sz`
- **MisoraApp._apply_styles.dark_panel** (assignment, L3083–L3083)
  - Signature: `dark_panel`
- **MisoraApp._apply_styles.fg_on_dark** (assignment, L3086–L3086)
  - Signature: `fg_on_dark`
- **MisoraApp._apply_styles.fg_on_panel** (assignment, L3087–L3087)
  - Signature: `fg_on_panel`
- **MisoraApp._apply_styles.fg_on_editor** (assignment, L3088–L3088)
  - Signature: `fg_on_editor`
- **MisoraApp._apply_styles.accent_bg** (assignment, L3090–L3090)
  - Signature: `accent_bg`
- **MisoraApp._apply_styles.accent_hover** (assignment, L3091–L3091)
  - Signature: `accent_hover`
- **MisoraApp._apply_styles.accent_press** (assignment, L3092–L3092)
  - Signature: `accent_press`
- **MisoraApp._apply_styles.fg_accent** (assignment, L3093–L3093)
  - Signature: `fg_accent`
- **MisoraApp._apply_styles.fg_accent_hover** (assignment, L3094–L3094)
  - Signature: `fg_accent_hover`
- **MisoraApp._apply_styles.fg_accent_press** (assignment, L3095–L3095)
  - Signature: `fg_accent_press`
- **MisoraApp._apply_styles.btn_bg** (assignment, L3097–L3097)
  - Signature: `btn_bg`
- **MisoraApp._apply_styles.btn_hover** (assignment, L3098–L3098)
  - Signature: `btn_hover`
- **MisoraApp._apply_styles.btn_press** (assignment, L3099–L3099)
  - Signature: `btn_press`
- **MisoraApp._apply_styles.fg_btn** (assignment, L3100–L3100)
  - Signature: `fg_btn`
- **MisoraApp._apply_styles.fg_btn_hover** (assignment, L3101–L3101)
  - Signature: `fg_btn_hover`
- **MisoraApp._apply_styles.fg_btn_press** (assignment, L3102–L3102)
  - Signature: `fg_btn_press`
- **MisoraApp._apply_styles.small_bg** (assignment, L3104–L3104)
  - Signature: `small_bg`
- **MisoraApp._apply_styles.fg_small** (assignment, L3105–L3105)
  - Signature: `fg_small`
- **MisoraApp._apply_styles.hl_bg** (assignment, L3107–L3107)
  - Signature: `hl_bg`
- **MisoraApp._apply_styles.fg_hl** (assignment, L3108–L3108)
  - Signature: `fg_hl`
- **MisoraApp._apply_styles.style** (assignment, L3110–L3110)
  - Signature: `style`
- **MisoraApp._apply_styles.ind_bg_unsel** (assignment, L3126–L3126)
  - Signature: `ind_bg_unsel`
- **MisoraApp._apply_styles.ind_fg_unsel** (assignment, L3127–L3127)
  - Signature: `ind_fg_unsel`
- **MisoraApp._apply_styles.ind_bg_sel** (assignment, L3128–L3128)
  - Signature: `ind_bg_sel`
- **MisoraApp._apply_styles.ind_fg_sel** (assignment, L3129–L3129)
  - Signature: `ind_fg_sel`
- **MisoraApp._apply_styles.ind_bg_dis** (assignment, L3130–L3130)
  - Signature: `ind_bg_dis`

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
- Previous: `MisoraApp._check_batch_safety.ok` (L2681–L2687)
- Next: `MisoraApp._build_menu` (L3441–L3856)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 2668–2691
```text
        if size_thresh_mb > 0:
            large_files: List[Tuple[Path, float]] = []
            for f in files:
                try:
                    sz_mb = f.stat().st_size / (1024 * 1024)
                    if sz_mb >= size_thresh_mb:
                        large_files.append((f, sz_mb))
                except Exception:
                    pass
            if large_files:
                sample_list = "\n".join(f"• {f.name} ({sz:.1f} MB)" for f, sz in large_files[:5])
                if len(large_files) > 5:
                    sample_list += f"\n• ... and {len(large_files) - 5} more"
                ok = messagebox.askyesno(
                    "Confirm Large File(s)",
                    f"The following file(s) exceed {size_thresh_mb:g} MB:\n\n"
                    f"{sample_list}\n\n"
                    f"Opening very large files may consume extra memory. Proceed?",
                    default=messagebox.YES,
                )
                if not ok:
                    return False
        return True

```
### After — source lines 3438–3461
```text
    # -------------------------------------------------------------------------
    # Menu Bar (Includes NGUI Glossary Top-Level Menu #6 & Debug Menu #14)
    # -------------------------------------------------------------------------
    def _build_menu(self) -> None:
        t = self.theme
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        accent_fg = best_contrast_fg(t["misora_pink"])

        self.var_continuous_view = tk.BooleanVar(master=self, value=False)
        self.var_preview_compiled = tk.BooleanVar(master=self, value=False)
        self.var_show_ngui_ribbon = tk.BooleanVar(master=self, value=getattr(self, "_saved_show_ngui_ribbon", False))
        self.var_show_left_panel = tk.BooleanVar(master=self, value=True)
        self._all_menus: List[tk.Menu] = []

        menubar = tk.Menu(
            self,
            bg=t["bg_panel"],
            fg=panel_fg,
            activebackground=t["misora_pink"],
            activeforeground=accent_fg,
        )
        self._all_menus.append(menubar)

        self.file_menu = file_menu = tk.Menu(menubar, tearoff=0, bg=t["bg_panel"], fg=panel_fg, activebackground=t["misora_pink"], activeforeground=accent_fg)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
