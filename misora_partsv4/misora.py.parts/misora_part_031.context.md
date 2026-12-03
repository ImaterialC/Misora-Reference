# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `31` — original lines `14672:1` to `15137:3`
- Original byte range: `[ 689558, 710177 )`
- Exact source file: `misora_part_031_L14672-L15137.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5790` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_results_step`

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
### `MisoraApp._on_results_step` (function, L14672–L14683)
```text
    def _on_results_step(self, delta: int) -> str:
        """Navigate up/down through visible search hits using keyboard arrow keys."""
        if not self.active_search_results:
            return "break"

        if self._selected_result_idx is None:
            next_idx = 0
        else:
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_results_step** (function, L14672–L14683)
  - Signature: `def _on_results_step(self, delta: int) -> str:`
  - Calls: `MisoraApp._select_result_index`
  - `self`/`cls` attributes referenced: `_select_result_index`, `_selected_result_idx`, `active_search_results`
- **MisoraApp._on_results_step.next_idx** (assignment, L14678–L14678)
  - Signature: `next_idx`
- **MisoraApp._on_results_step.next_idx** (assignment, L14680–L14680)
  - Signature: `next_idx`
- **MisoraApp._select_result_index** (function, L14685–L14771)
  - Signature: `def _select_result_index(self, idx: int, jump: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`, `MisoraApp._update_views`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._on_results_step`
  - `self`/`cls` attributes referenced: `_file_group_lookup`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_highlight_dialogue_matches`, `_render_search_results`, `_result_idx_to_line`, `_selected_result_idx`, `_update_views`, `active_search_results`, `current_box_idx`, `current_doc`, `current_file_path`, `entry_box0_subtitle`, `entry_box0_title`, `entry_speaker`, `is_box0_active`, `open_file`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `txt_results`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._select_result_index.res** (assignment, L14691–L14691)
  - Signature: `res`
- **MisoraApp._select_result_index.grp** (assignment, L14693–L14693)
  - Signature: `grp`
- **MisoraApp._select_result_index.target_line** (assignment, L14700–L14700)
  - Signature: `target_line`
- **MisoraApp._select_result_index.target_widget** (assignment, L14765–L14765)
  - Signature: `target_widget`
- **MisoraApp._select_result_index.s_idx** (assignment, L14767–L14767)
  - Signature: `s_idx`
- **MisoraApp._select_result_index.e_idx** (assignment, L14768–L14768)
  - Signature: `e_idx`
- **MisoraApp.on_clear_search** (function, L14773–L14781)
  - Signature: `def on_clear_search(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._reset_search_results_state`
  - `self`/`cls` attributes referenced: `_highlight_continuous_matches`, `_is_searching`, `_reset_search_results_state`, `active_search_options`, `lbl_results_title`, `txt_continuous`, `txt_dialogue`
- **MisoraApp._sync_recent_files_menu** (function, L14786–L14805)
  - Signature: `def _sync_recent_files_menu(self) -> None:`
  - Calls: `getattr`, `hasattr`, `isinstance`, `p.exists`, `self.recent_menu.add_command`, `self.recent_menu.add_separator`, `self.recent_menu.delete`
  - `self`/`cls` attributes referenced: `_clear_recent_files`, `recent_menu`
- **MisoraApp._sync_recent_files_menu.recents** (assignment, L14791–L14791)
  - Signature: `recents`
- **MisoraApp._sync_recent_files_menu.valid_recents** (assignment, L14792–L14792)
  - Signature: `valid_recents`
- **MisoraApp._clear_recent_files** (function, L14807–L14810)
  - Signature: `def _clear_recent_files(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `recent_files`, `show_toast`
- **MisoraApp.on_open_file** (function, L14812–L14848)
  - Signature: `def on_open_file(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `last_opened_dir`, `logger`, `open_documents`, `open_file`
- **MisoraApp.on_open_file.init_dir** (assignment, L14813–L14813)
  - Signature: `init_dir`
- **MisoraApp.on_open_file.raw_files** (assignment, L14814–L14823)
  - Signature: `raw_files`
- **MisoraApp.on_open_file.files** (assignment, L14827–L14827)
  - Signature: `files`
- **MisoraApp.on_open_file.files** (assignment, L14829–L14829)
  - Signature: `files`
- **MisoraApp.on_open_file.opened_any** (assignment, L14833–L14833)
  - Signature: `opened_any`
- **MisoraApp.on_open_file.last_success** (assignment, L14834–L14834)
  - Signature: `last_success`
- **MisoraApp.on_open_file.p** (assignment, L14837–L14837)
  - Signature: `p`
- **MisoraApp.on_open_file.opened_any** (assignment, L14840–L14840)
  - Signature: `opened_any`
- **MisoraApp.on_open_file.last_success** (assignment, L14841–L14841)
  - Signature: `last_success`
- **MisoraApp.on_open_folder** (function, L14850–L14857)
  - Signature: `def on_open_folder(self) -> None:`
  - Calls: `MisoraApp._process_opened_folder`
  - Called by: `MisoraApp.on_browse_scope_path`
  - `self`/`cls` attributes referenced: `_process_opened_folder`, `last_opened_dir`, `selected_search_folder`
- **MisoraApp.on_open_folder.init_dir** (assignment, L14852–L14854)
  - Signature: `init_dir`
- **MisoraApp.on_open_folder.f** (assignment, L14855–L14855)
  - Signature: `f`
- **MisoraApp._get_project_display_path** (function, L14859–L14873)
  - Signature: `def _get_project_display_path(self) -> str:`
  - Calls: `Path`, `Path.exists`, `first_root.exists`, `getattr`, `str`
  - Called by: `MisoraApp._sync_scope_widgets`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_paths_dialog`
  - `self`/`cls` attributes referenced: `bepinex_project_folder`, `project_folder`, `xuat_search_roots`
- **MisoraApp._get_project_display_path.p** (assignment, L14861–L14861)
  - Signature: `p`
- **MisoraApp._get_project_display_path.first_root** (assignment, L14865–L14865)
  - Signature: `first_root`
- **MisoraApp._get_project_display_path.parent_dir** (assignment, L14870–L14870)
  - Signature: `parent_dir`
- **MisoraApp._on_folder_path_var_trace** (function, L14875–L14890)
  - Signature: `def _on_folder_path_var_trace(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
  - `self`/`cls` attributes referenced: `_set_project_folder`, `folder_path_var`, `selected_search_folder`
- **MisoraApp._on_folder_path_var_trace.scope_v** (assignment, L14879–L14879)
  - Signature: `scope_v`
- **MisoraApp._on_folder_path_var_trace.s** (assignment, L14882–L14882)
  - Signature: `s`
- **MisoraApp._on_folder_path_var_trace.val** (assignment, L14883–L14883)
  - Signature: `val`
- **MisoraApp._on_folder_path_var_trace.p** (assignment, L14886–L14886)
  - Signature: `p`
- **MisoraApp._sync_scope_widgets** (function, L14892–L14924)
  - Signature: `def _sync_scope_widgets(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp._process_opened_folder`, `MisoraApp.on_show_find`, `MisoraApp.on_show_replace`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_get_project_display_path`, `_syncing_folder_path_var`, `btn_browse_search_folder`, `folder_path_entry`, `folder_path_var`, `scope_var`, `selected_search_folder`
- **MisoraApp._sync_scope_widgets.scope** (assignment, L14896–L14896)
  - Signature: `scope`
- **MisoraApp.on_browse_scope_path** (function, L14926–L14932)
  - Signature: `def on_browse_scope_path(self) -> None:`
  - Calls: `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_folder`
  - `self`/`cls` attributes referenced: `on_browse_project_folder`, `on_open_folder`, `scope_var`
- **MisoraApp.on_browse_scope_path.scope** (assignment, L14928–L14928)
  - Signature: `scope`
- **MisoraApp.on_browse_project_folder** (function, L14934–L14944)
  - Signature: `def on_browse_project_folder(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp._save_user_prefs`, `MisoraApp._set_project_folder`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_browse_scope_path`
  - `self`/`cls` attributes referenced: `_get_project_display_path`, `_save_user_prefs`, `_set_project_folder`, `folder_path_var`, `lbl_status`, `show_toast`
- **MisoraApp.on_browse_project_folder.init_dir** (assignment, L14936–L14936)
  - Signature: `init_dir`
- **MisoraApp.on_browse_project_folder.d** (assignment, L14937–L14937)
  - Signature: `d`
- **MisoraApp.on_browse_project_folder.p** (assignment, L14939–L14939)
  - Signature: `p`
- **MisoraApp.on_show_find** (function, L14949–L14958)
  - Signature: `def on_show_find(self) -> None:`
  - Calls: `MisoraApp._hide_replace_row`, `MisoraApp._sync_scope_widgets`
  - Called by: `MisoraApp._on_ctrl_f`, `MisoraApp._on_misora_shortcut`, `MisoraApp.on_show_find_in_files`
  - `self`/`cls` attributes referenced: `_hide_replace_row`, `_search_bar_visible`, `_sync_scope_widgets`, `h_paned`, `search_entry`, `search_frame`
- **MisoraApp.on_show_find_in_files** (function, L14960–L14962)
  - Signature: `def on_show_find_in_files(self) -> None:`
  - Calls: `MisoraApp.on_show_find`
  - Called by: `MisoraApp._on_ctrl_shift_f`
  - `self`/`cls` attributes referenced: `on_show_find`, `scope_var`
- **MisoraApp.on_show_replace** (function, L14964–L14972)
  - Signature: `def on_show_replace(self) -> None:`
  - Calls: `MisoraApp._show_replace_row`, `MisoraApp._sync_scope_widgets`
  - Called by: `MisoraApp._on_ctrl_h`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_search_bar_visible`, `_show_replace_row`, `_sync_scope_widgets`, `h_paned`, `search_entry`, `search_frame`
- **MisoraApp._hide_search_bar** (function, L14974–L14979)
  - Signature: `def _hide_search_bar(self) -> None:`
  - Calls: `hasattr`, `self.search_frame.pack_forget`, `self.var_continuous_view.get`, `target.focus_set`
  - `self`/`cls` attributes referenced: `_search_bar_visible`, `search_frame`, `txt_continuous`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp._hide_search_bar.target** (assignment, L14978–L14978)
  - Signature: `target`
- **MisoraApp._apply_compiled_replacement** (function, L14981–L15026)
  - Signature: `def _apply_compiled_replacement(          self,          text: str,          matcher: Callable[[str], List[Any]],          replacement: str,          is_regex: bool = False,          ignore_ws: bool = False,          count: int = 0,          regex_pattern: Optional[re.Pattern] = None,   ...`
  - Calls: `getattr`, `getattr.get`, `hasattr`, `isinstance`, `len`, `matcher`, `re.compile`, `reversed`, `rx.subn`, `self.var_case.get`
  - Called by: `MisoraApp._replace_box_preserving_segments`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`
  - `self`/`cls` attributes referenced: `var_case`
- **MisoraApp._apply_compiled_replacement.rx** (assignment, L15001–L15001)
  - Signature: `rx`
- **MisoraApp._apply_compiled_replacement.rx** (assignment, L15006–L15006)
  - Signature: `rx`
- **MisoraApp._apply_compiled_replacement.q** (assignment, L15009–L15009)
  - Signature: `q`
- **MisoraApp._apply_compiled_replacement.flags** (assignment, L15010–L15010)
  - Signature: `flags`
- **MisoraApp._apply_compiled_replacement.rx** (assignment, L15011–L15011)
  - Signature: `rx`
- **MisoraApp._apply_compiled_replacement.matches** (assignment, L15015–L15015)
  - Signature: `matches`
- **MisoraApp._apply_compiled_replacement.matches** (assignment, L15020–L15020)
  - Signature: `matches`
- **MisoraApp._apply_compiled_replacement.res** (assignment, L15022–L15022)
  - Signature: `res`
- **MisoraApp._apply_compiled_replacement.res** (assignment, L15025–L15025)
  - Signature: `res`
- **MisoraApp._replace_box_preserving_segments** (function, L15028–L15096)
  - Signature: `def _replace_box_preserving_segments(          self,          doc: Any,          box_index: int,          matcher: Callable[[str], List[Any]],          replace_text: str,          is_regex: bool = False,          ignore_ws: bool = False,          regex_pattern: Optional[re.Pattern] = None...`
  - Calls: `MisoraApp._apply_compiled_replacement`
  - Called by: `MisoraApp.on_replace_all`
  - `self`/`cls` attributes referenced: `_apply_compiled_replacement`
- **MisoraApp._replace_box_preserving_segments.box** (assignment, L15046–L15046)
  - Signature: `box`
- **MisoraApp._replace_box_preserving_segments.flat_matches** (assignment, L15047–L15047)
  - Signature: `flat_matches`
- **MisoraApp._replace_box_preserving_segments.segs** (assignment, L15051–L15051)
  - Signature: `segs`
- **MisoraApp._replace_box_preserving_segments.new_seg_texts** (assignment, L15067–L15067)
  - Signature: `new_seg_texts`
- **MisoraApp._replace_box_preserving_segments.orig_seg_cleans** (assignment, L15068–L15068)
  - Signature: `orig_seg_cleans`
- **MisoraApp._replace_box_preserving_segments.total_seg_hits** (assignment, L15069–L15069)
  - Signature: `total_seg_hits`
- **MisoraApp._replace_box_preserving_segments.seg_clean** (assignment, L15071–L15071)
  - Signature: `seg_clean`
- **MisoraApp._replace_box_preserving_segments.total_seg_hits** (assignment, L15084–L15084)
  - Signature: `total_seg_hits`
- **MisoraApp._replace_box_preserving_segments.new_flat_text** (assignment, L15094–L15094)
  - Signature: `new_flat_text`
- **MisoraApp._confirm_closed_files_for_op** (function, L15098–L15136)
  - Signature: `def _confirm_closed_files_for_op(self, op: Any, is_undo: bool = True) -> bool:`
  - Calls: `MisoraApp._find_open_doc_key`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `_find_open_doc_key`
- **MisoraApp._confirm_closed_files_for_op.closed_paths** (assignment, L15103–L15103)
  - Signature: `closed_paths`
- **MisoraApp._confirm_closed_files_for_op.all_paths** (assignment, L15104–L15104)
  - Signature: `all_paths`
- **MisoraApp._confirm_closed_files_for_op.fp** (assignment, L15108–L15108)
  - Signature: `fp`
- **MisoraApp._confirm_closed_files_for_op.action** (assignment, L15116–L15116)
  - Signature: `action`
- **MisoraApp._confirm_closed_files_for_op.file_lines** (assignment, L15117–L15117)
  - Signature: `file_lines`
- **MisoraApp._confirm_closed_files_for_op.status** (assignment, L15119–L15119)
  - Signature: `status`
- **MisoraApp._confirm_closed_files_for_op.msg** (assignment, L15122–L15129)
  - Signature: `msg`
- **MisoraApp._confirm_closed_files_for_op.ans** (assignment, L15130–L15135)
  - Signature: `ans`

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
- Previous: `MisoraApp._on_results_click.grp` (L14664–L14664)
- Next: `MisoraApp.on_replace_next` (L15138–L15253)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 14648–14671
```text
                line_no += 1

        self.txt_results.config(state="disabled")
        self.txt_results.yview_moveto(y_frac)

    def _on_results_click(self, event: tk.Event) -> str:
        """Handle clicking a file header (collapse/expand) or a match row (jump & highlight)."""
        self.txt_results.focus_set()
        idx_str = self.txt_results.index(f"@{event.x},{event.y}")
        line_no = int(idx_str.split(".")[0])
        entry = self._result_line_map.get(line_no)
        if not entry:
            return "break"

        kind, payload = entry
        if kind == "header":
            grp = self._file_group_lookup.get(payload)
            if grp is not None:
                grp["collapsed"] = not grp["collapsed"]
                self._render_search_results()
        elif kind == "item":
            self._select_result_index(int(payload), jump=True)
        return "break"

```
### After — source lines 15138–15161
```text
    def on_replace_next(self) -> None:
        """Find and replace the next occurrence in the active file."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        if not self.current_file_path:
            messagebox.showinfo("Replace", "No active file open to replace in.")
            return

        match_case = bool(getattr(self, "var_case", None) and self.var_case.get())
        use_regex = bool(getattr(self, "var_regex", None) and self.var_regex.get())
        ignore_ws = bool(getattr(self, "var_ignore_ws", None) and self.var_ignore_ws.get()) if getattr(self, "var_ignore_ws", None) is not None else False

        try:
            opts = SearchOptions(
                query=find_text,
                match_case=match_case,
                use_regex=use_regex,
                ignore_whitespace=ignore_ws,
            )
            search_engine = getattr(self, "search_engine", None)
            compile_fn = search_engine._compile_matcher if search_engine else ProjectSearchEngine._compile_matcher
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
