# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `6` — original lines `2468:1` to `2995:3`
- Original byte range: `[ 115134, 140369 )`
- Exact source file: `misora_part_006_L2468-L2995.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `section_comment`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `7028` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._sweep_cstyle_tags`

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
### `MisoraApp._sweep_cstyle_tags` (function, L2468–L2474)
```text
    def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:
        """Delete all cached compiled NGUI style tags (`cstyle_*`) from `widget` (GEM-E03)."""
        if not widget or not widget.winfo_exists():
            return
        for tag_name in list(widget.tag_names()):
            if tag_name.startswith("cstyle_"):
                widget.tag_delete(tag_name)

```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._sweep_cstyle_tags** (function, L2468–L2474)
  - Signature: `def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:`
  - Calls: `list`, `tag_name.startswith`, `widget.tag_delete`, `widget.tag_names`, `widget.winfo_exists`
  - Called by: `MisoraApp._configure_editor_rich_tags`
- **MisoraApp._configure_editor_rich_tags** (function, L2476–L2523)
  - Signature: `def _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None:`
  - Calls: `MisoraApp._is_light_theme`, `MisoraApp._sweep_cstyle_tags`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_main_panels`, `MisoraApp._populate_as_card_body`, `MisoraApp._render_dialogue_preview_frame`
  - `self`/`cls` attributes referenced: `_is_light_theme`, `_sweep_cstyle_tags`, `theme`
- **MisoraApp._configure_editor_rich_tags.t** (assignment, L2478–L2478)
  - Signature: `t`
- **MisoraApp._configure_editor_rich_tags.hl_fg** (assignment, L2479–L2479)
  - Signature: `hl_fg`
- **MisoraApp._configure_editor_rich_tags.ov_bg** (assignment, L2502–L2502)
  - Signature: `ov_bg`
- **MisoraApp._configure_editor_rich_tags.ov_fg** (assignment, L2503–L2507)
  - Signature: `ov_fg`
- **MisoraApp._init_drag_and_drop** (function, L2528–L2638)
  - Signature: `def _init_drag_and_drop(self) -> None:`
  - Calls: `MisoraApp._init_drag_and_drop._make_wndproc`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_drop_hwnd`, `_wndprocs`, `logger`, `update_idletasks`, `winfo_id`
- **MisoraApp._init_drag_and_drop.user32** (assignment, L2535–L2535)
  - Signature: `user32`
- **MisoraApp._init_drag_and_drop.shell32** (assignment, L2536–L2536)
  - Signature: `shell32`
- **MisoraApp._init_drag_and_drop.is_64bit** (assignment, L2538–L2538)
  - Signature: `is_64bit`
- **MisoraApp._init_drag_and_drop.GWLP_WNDPROC** (assignment, L2539–L2539)
  - Signature: `GWLP_WNDPROC`
- **MisoraApp._init_drag_and_drop.WM_DROPFILES** (assignment, L2540–L2540)
  - Signature: `WM_DROPFILES`
- **MisoraApp._init_drag_and_drop.WM_COPYDATA** (assignment, L2541–L2541)
  - Signature: `WM_COPYDATA`
- **MisoraApp._init_drag_and_drop.WM_COPYGLOBALDATA** (assignment, L2542–L2542)
  - Signature: `WM_COPYGLOBALDATA`
- **MisoraApp._init_drag_and_drop.MSGFLT_ALLOW** (assignment, L2543–L2543)
  - Signature: `MSGFLT_ALLOW`
- **MisoraApp._init_drag_and_drop.LRESULT** (assignment, L2545–L2545)
  - Signature: `LRESULT`
- **MisoraApp._init_drag_and_drop.LONG_PTR** (assignment, L2546–L2546)
  - Signature: `LONG_PTR`
- **MisoraApp._init_drag_and_drop.get_wnd_proc** (assignment, L2568–L2568)
  - Signature: `get_wnd_proc`
- **MisoraApp._init_drag_and_drop.set_wnd_proc** (assignment, L2572–L2572)
  - Signature: `set_wnd_proc`
- **MisoraApp._init_drag_and_drop.inner_hwnd** (assignment, L2576–L2576)
  - Signature: `inner_hwnd`
- **MisoraApp._init_drag_and_drop.parent_hwnd** (assignment, L2577–L2577)
  - Signature: `parent_hwnd`
- **MisoraApp._init_drag_and_drop.target_hwnd** (assignment, L2578–L2578)
  - Signature: `target_hwnd`
- **MisoraApp._init_drag_and_drop.WNDPROC** (assignment, L2592–L2595)
  - Signature: `WNDPROC`
- **MisoraApp._init_drag_and_drop._make_wndproc** (function, L2599–L2627)
  - Signature: `def _make_wndproc(orig_proc_addr: int):`
  - Calls: `WNDPROC`
  - Called by: `MisoraApp._init_drag_and_drop`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc** (function, L2600–L2625)
  - Signature: `def _wndproc(hwnd, msg, wparam, lparam):`
  - Calls: `Path`, `ctypes.create_unicode_buffer`, `dropped.append`, `range`, `self.after`, `self.logger.exception`, `shell32.DragFinish`, `shell32.DragQueryFileW`, `user32.CallWindowProcW`, `wintypes.HANDLE`
  - `self`/`cls` attributes referenced: `_dnd_in_progress`, `_handle_dropped_paths`, `after`, `logger`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc.hdrop** (assignment, L2603–L2603)
  - Signature: `hdrop`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc.dropped** (assignment, L2604–L2604)
  - Signature: `dropped`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc.count** (assignment, L2606–L2606)
  - Signature: `count`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc.length** (assignment, L2608–L2608)
  - Signature: `length`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc.buf** (assignment, L2610–L2610)
  - Signature: `buf`
- **MisoraApp._init_drag_and_drop.orig_addr** (assignment, L2630–L2630)
  - Signature: `orig_addr`
- **MisoraApp._init_drag_and_drop.cb** (assignment, L2632–L2632)
  - Signature: `cb`
- **MisoraApp._init_drag_and_drop.cb_addr** (assignment, L2633–L2633)
  - Signature: `cb_addr`
- **MisoraApp._cleanup_drag_and_drop** (function, L2640–L2661)
  - Signature: `def _cleanup_drag_and_drop(self) -> None:`
  - Calls: `ctypes.sizeof`, `list`, `self._wndprocs.clear`, `self._wndprocs.items`, `set_wnd_proc`, `user32.IsWindow`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp._teardown_app_resources`
  - `self`/`cls` attributes referenced: `_wndprocs`
- **MisoraApp._cleanup_drag_and_drop.user32** (assignment, L2645–L2645)
  - Signature: `user32`
- **MisoraApp._cleanup_drag_and_drop.is_64bit** (assignment, L2646–L2646)
  - Signature: `is_64bit`
- **MisoraApp._cleanup_drag_and_drop.GWLP_WNDPROC** (assignment, L2647–L2647)
  - Signature: `GWLP_WNDPROC`
- **MisoraApp._cleanup_drag_and_drop.LONG_PTR** (assignment, L2648–L2648)
  - Signature: `LONG_PTR`
- **MisoraApp._cleanup_drag_and_drop.set_wnd_proc** (assignment, L2649–L2649)
  - Signature: `set_wnd_proc`
- **MisoraApp.on_force_open_file** (function, L2663–L2671)
  - Signature: `def on_force_open_file(self) -> None:`
  - Calls: `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `last_opened_dir`, `open_file`
- **MisoraApp.on_force_open_file.p** (assignment, L2665–L2669)
  - Signature: `p`
- **MisoraApp._check_batch_safety** (function, L2673–L2712)
  - Signature: `def _check_batch_safety(self, files: List[Path]) -> bool:`
  - Calls: `f.stat`, `getattr`, `join`, `large_files.append`, `len`, `messagebox.askyesno`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp._process_opened_folder`
- **MisoraApp._check_batch_safety.batch_thresh** (assignment, L2675–L2675)
  - Signature: `batch_thresh`
- **MisoraApp._check_batch_safety.size_thresh_mb** (assignment, L2676–L2676)
  - Signature: `size_thresh_mb`
- **MisoraApp._check_batch_safety.ok** (assignment, L2680–L2685)
  - Signature: `ok`
- **MisoraApp._check_batch_safety.large_files** (assignment, L2691–L2691)
  - Signature: `large_files`
- **MisoraApp._check_batch_safety.sz_mb** (assignment, L2694–L2694)
  - Signature: `sz_mb`
- **MisoraApp._check_batch_safety.sample_list** (assignment, L2700–L2700)
  - Signature: `sample_list`
- **MisoraApp._check_batch_safety.sample_list** (assignment, L2702–L2702)
  - Signature: `sample_list`
- **MisoraApp._check_batch_safety.ok** (assignment, L2703–L2709)
  - Signature: `ok`
- **MisoraApp._on_dnd_settings_dialog** (function, L2714–L2802)
  - Signature: `def _on_dnd_settings_dialog(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `theme`
- **MisoraApp._on_dnd_settings_dialog.t** (assignment, L2716–L2716)
  - Signature: `t`
- **MisoraApp._on_dnd_settings_dialog.dlg** (assignment, L2717–L2717)
  - Signature: `dlg`
- **MisoraApp._on_dnd_settings_dialog.fg_panel** (assignment, L2725–L2725)
  - Signature: `fg_panel`
- **MisoraApp._on_dnd_settings_dialog.fg_editor** (assignment, L2726–L2726)
  - Signature: `fg_editor`
- **MisoraApp._on_dnd_settings_dialog.content** (assignment, L2728–L2728)
  - Signature: `content`
- **MisoraApp._on_dnd_settings_dialog.var_filter** (assignment, L2739–L2739)
  - Signature: `var_filter`
- **MisoraApp._on_dnd_settings_dialog.cb** (assignment, L2740–L2748)
  - Signature: `cb`
- **MisoraApp._on_dnd_settings_dialog.r1** (assignment, L2752–L2752)
  - Signature: `r1`
- **MisoraApp._on_dnd_settings_dialog.var_batch** (assignment, L2755–L2755)
  - Signature: `var_batch`
- **MisoraApp._on_dnd_settings_dialog.ent_batch** (assignment, L2756–L2756)
  - Signature: `ent_batch`
- **MisoraApp._on_dnd_settings_dialog.r2** (assignment, L2761–L2761)
  - Signature: `r2`
- **MisoraApp._on_dnd_settings_dialog.var_size** (assignment, L2764–L2764)
  - Signature: `var_size`
- **MisoraApp._on_dnd_settings_dialog.ent_size** (assignment, L2765–L2765)
  - Signature: `ent_size`
- **MisoraApp._on_dnd_settings_dialog.btn_bar** (assignment, L2770–L2770)
  - Signature: `btn_bar`
- **MisoraApp._on_dnd_settings_dialog._safe_close** (function, L2773–L2775)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None):`
  - Calls: `dlg.destroy`, `safe_grab_release`
- **MisoraApp._on_dnd_settings_dialog._save** (function, L2777–L2797)
  - Signature: `def _save():`
  - Calls: `bool`, `dlg.destroy`, `float`, `int`, `max`, `messagebox.showinfo`, `safe_grab_release`, `self._save_user_prefs`, `self.lbl_status.config`, `var_batch.get`, `var_batch.get.strip`, `var_filter.get`, `var_size.get`, `var_size.get.strip`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `dnd_batch_threshold`, `dnd_filter_binary`, `dnd_size_threshold_mb`, `lbl_status`
- **MisoraApp._on_dnd_settings_dialog._save.b_val** (assignment, L2779–L2779)
  - Signature: `b_val`
- **MisoraApp._on_dnd_settings_dialog._save.b_val** (assignment, L2781–L2781)
  - Signature: `b_val`
- **MisoraApp._on_dnd_settings_dialog._save.s_val** (assignment, L2783–L2783)
  - Signature: `s_val`
- **MisoraApp._on_dnd_settings_dialog._save.s_val** (assignment, L2785–L2785)
  - Signature: `s_val`
- **MisoraApp._handle_dropped_paths** (function, L2804–L2892)
  - Signature: `def _handle_dropped_paths(self, paths: List[Path]) -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._process_opened_folder`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_check_batch_safety`, `_dnd_in_progress`, `_process_opened_folder`, `lbl_status`, `logger`, `open_file`, `open_project`, `show_toast`
- **MisoraApp._handle_dropped_paths.known_binary_exts** (assignment, L2812–L2820)
  - Signature: `known_binary_exts`
- **MisoraApp._handle_dropped_paths.files** (assignment, L2822–L2822)
  - Signature: `files`
- **MisoraApp._handle_dropped_paths.dirs** (assignment, L2823–L2823)
  - Signature: `dirs`
- **MisoraApp._handle_dropped_paths.empty_files** (assignment, L2827–L2827)
  - Signature: `empty_files`
- **MisoraApp._handle_dropped_paths.misora_files** (assignment, L2840–L2840)
  - Signature: `misora_files`
- **MisoraApp._handle_dropped_paths.regular_files** (assignment, L2841–L2841)
  - Signature: `regular_files`
- **MisoraApp._handle_dropped_paths.files** (assignment, L2844–L2844)
  - Signature: `files`
- **MisoraApp._handle_dropped_paths.filter_bin** (assignment, L2847–L2847)
  - Signature: `filter_bin`
- **MisoraApp._handle_dropped_paths.to_open** (assignment, L2849–L2849)
  - Signature: `to_open`
- **MisoraApp._handle_dropped_paths.skipped** (assignment, L2850–L2850)
  - Signature: `skipped`
- **MisoraApp._handle_dropped_paths.to_open** (assignment, L2852–L2852)
  - Signature: `to_open`
- **MisoraApp._handle_dropped_paths.skipped** (assignment, L2853–L2853)
  - Signature: `skipped`
- **MisoraApp._handle_dropped_paths.opened** (assignment, L2862–L2862)
  - Signature: `opened`
- **MisoraApp._handle_dropped_paths.opened** (assignment, L2866–L2866)
  - Signature: `opened`
- **MisoraApp._handle_dropped_paths.msg** (assignment, L2869–L2869)
  - Signature: `msg`
- **MisoraApp._handle_dropped_paths.msg** (assignment, L2871–L2871)
  - Signature: `msg`
- **MisoraApp._handle_dropped_paths.extra_count** (assignment, L2879–L2879)
  - Signature: `extra_count`
- **MisoraApp._handle_dropped_paths.extra_names** (assignment, L2880–L2880)
  - Signature: `extra_names`
- **MisoraApp._handle_dropped_paths.extra_names** (assignment, L2882–L2882)
  - Signature: `extra_names`
- **MisoraApp._handle_dropped_paths.warn_msg** (assignment, L2883–L2883)
  - Signature: `warn_msg`
- **MisoraApp._process_opened_folder** (function, L2894–L2994)
  - Signature: `def _process_opened_folder(self, folder: Path, source_label: str = "Folder") -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_scope_widgets`, `MisoraApp.open_file`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_folder`
  - `self`/`cls` attributes referenced: `_check_batch_safety`, `_save_user_prefs`, `_sync_scope_widgets`, `folder_path_var`, `last_opened_dir`, `lbl_status`, `logger`, `open_file`, `scope_var`, `selected_search_folder`, `show_toast`
- **MisoraApp._process_opened_folder.folder** (assignment, L2896–L2896)
  - Signature: `folder`
- **MisoraApp._process_opened_folder.story_files** (assignment, L2898–L2902)
  - Signature: `story_files`
- **MisoraApp._process_opened_folder.ans** (assignment, L2922–L2922)
  - Signature: `ans`
- **MisoraApp._process_opened_folder.ans** (assignment, L2924–L2930)
  - Signature: `ans`
- **MisoraApp._process_opened_folder.ans** (assignment, L2955–L2962)
  - Signature: `ans`
- **MisoraApp._process_opened_folder.opened** (assignment, L2965–L2965)
  - Signature: `opened`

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
- Previous: `MisoraApp._dismiss_toast.dur` (L2461–L2461)
- Next: `MisoraApp._set_project_folder` (L2999–L3007)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 2444–2467
```text

    def _dismiss_toast(self) -> None:
        """Dismiss active toast and display next queued notification if any."""
        try:
            if hasattr(self, "_toast_after_id") and self._toast_after_id:
                try:
                    self.after_cancel(self._toast_after_id)
                except Exception:
                    pass
                self._toast_after_id = None

            if hasattr(self, "_toast_widget") and self._toast_widget and self._toast_widget.winfo_exists():
                self._toast_widget.place_forget()

            if hasattr(self, "_toast_queue") and self._toast_queue:
                msg, dur, acc, err = self._toast_queue.popleft()
                if len(self._toast_queue) > 2 and dur > 1200:
                    dur = 1200
                self._display_toast(msg, dur, acc, err)
            else:
                self._toast_active = False
        except Exception:
            self._toast_active = False

```
### After — source lines 2996–3019
```text
    # -------------------------------------------------------------------------
    # Environment & WCAG Contrast-Safe ttk Styling (#13, #4, #7)
    # -------------------------------------------------------------------------
    def _set_project_folder(self, folder: Union[str, Path]) -> None:
        """Central setter for project_folder; replaces XUAT search roots cleanly (Rule 1)."""
        p = Path(folder)
        self.project_folder = p
        self.bepinex_project_folder = p
        xuat_dir = self._resolve_xuat_text_root(p)
        self.xuat_search_roots = [xuat_dir] if (xuat_dir and xuat_dir.exists()) else []
        if getattr(self, "_ui_ready", False) and hasattr(self, "_refresh_xuat_index_async"):
            self._refresh_xuat_index_async()

    def _resolve_xuat_text_root(self, proj_dir: Optional[Path]) -> Optional[Path]:
        """Resolve XUAT text root strictly to Translation\\en\\Text (or Text)."""
        if not proj_dir:
            return None
        candidates = [
            proj_dir / "src" / "BepInEx" / "Translation" / "en" / "Text",
            proj_dir / "BepInEx" / "Translation" / "en" / "Text",
            proj_dir / "Translation" / "en" / "Text",
            proj_dir / "Text",
        ]
        for c in candidates:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
