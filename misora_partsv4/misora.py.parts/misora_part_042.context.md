# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `42` — original lines `20001:1` to `20489:3`
- Original byte range: `[ 956536, 979318 )`
- Exact source file: `misora_part_042_L20001-L20489.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5628` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._get_or_build_xuat_index`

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
### `MisoraApp._get_or_build_xuat_index` (function, L20001–L20010)
```text
    def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:
        """Return unified XuatIndex (D11), building synchronously if not yet cached."""
        strict_roots = self._get_xuat_index_roots()
        if not force_rebuild and isinstance(getattr(self, "xuat_index", None), XuatIndex):
            if self.xuat_index.roots == strict_roots:
                return self.xuat_index
        idx = build_xuat_index(strict_roots)
        self.xuat_index = idx
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._get_or_build_xuat_index** (function, L20001–L20010)
  - Signature: `def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp.on_import_from_xuat`
  - `self`/`cls` attributes referenced: `_get_xuat_index_roots`, `xuat_entries`, `xuat_index`
- **MisoraApp._get_or_build_xuat_index.strict_roots** (assignment, L20003–L20003)
  - Signature: `strict_roots`
- **MisoraApp._get_or_build_xuat_index.idx** (assignment, L20007–L20007)
  - Signature: `idx`
- **MisoraApp.on_import_from_xuat** (function, L20012–L20035)
  - Signature: `def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._get_or_build_xuat_index`
  - `self`/`cls` attributes referenced: `_close_side_drawer`, `_get_or_build_xuat_index`, `_import_xuat_dialog`, `current_doc`
- **MisoraApp.on_import_from_xuat.idx** (assignment, L20022–L20022)
  - Signature: `idx`
- **MisoraApp.on_import_from_xuat.existing** (assignment, L20023–L20023)
  - Signature: `existing`
- **MisoraApp.on_import_from_xuat.dlg** (assignment, L20033–L20033)
  - Signature: `dlg`
- **MisoraApp._get_xuat_archive_dir** (function, L20037–L20042)
  - Signature: `def _get_xuat_archive_dir(self) -> Path:`
  - Calls: `Path`, `default_archive_dir`, `getattr`
- **MisoraApp._get_xuat_archive_dir.raw_dir** (assignment, L20039–L20039)
  - Signature: `raw_dir`
- **MisoraApp._on_toggle_xuat_safety_backup** (function, L20044–L20072)
  - Signature: `def _on_toggle_xuat_safety_backup(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `XuatCleanupDialog._refresh_safety_banner`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `lbl_status`, `logger`, `var_xuat_safety_backup`, `xuat_safety_backup_enabled`
- **MisoraApp._on_toggle_xuat_safety_backup.new_val** (assignment, L20046–L20046)
  - Signature: `new_val`
- **MisoraApp._on_toggle_xuat_safety_backup.ok** (assignment, L20048–L20056)
  - Signature: `ok`
- **MisoraApp._on_toggle_xuat_safety_backup.state_lbl** (assignment, L20063–L20063)
  - Signature: `state_lbl`
- **MisoraApp._on_toggle_xuat_safety_backup.cleanup_dlg** (assignment, L20066–L20066)
  - Signature: `cleanup_dlg`
- **MisoraApp._on_xuat_cleanup_settings_dialog** (function, L20074–L20087)
  - Signature: `def _on_xuat_cleanup_settings_dialog(self) -> Optional["XuatCleanupSettingsDialog"]:`
  - Calls: `XuatCleanupSettingsDialog`, `existing.focus_force`, `existing.lift`, `existing.winfo_exists`, `getattr`
  - `self`/`cls` attributes referenced: `_xuat_cleanup_settings_dialog`
- **MisoraApp._on_xuat_cleanup_settings_dialog.existing** (assignment, L20076–L20076)
  - Signature: `existing`
- **MisoraApp._on_xuat_cleanup_settings_dialog.dlg** (assignment, L20085–L20085)
  - Signature: `dlg`
- **MisoraApp._close_existing_xuat_cleanup_dialog** (function, L20089–L20133)
  - Signature: `def _close_existing_xuat_cleanup_dialog(self) -> bool:`
  - Calls: `bool`, `existing._on_close`, `existing.destroy`, `existing.winfo_exists`, `getattr`, `hasattr`, `self.logger.error`, `self.logger.warning`
  - Called by: `MisoraApp.on_clean_archive_xuat`
  - `self`/`cls` attributes referenced: `_xuat_cleanup_dialog`, `logger`
- **MisoraApp._close_existing_xuat_cleanup_dialog.existing** (assignment, L20091–L20091)
  - Signature: `existing`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20094–L20094)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20096–L20096)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20098–L20098)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20119–L20119)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20121–L20121)
  - Signature: `still_exists`
- **MisoraApp.on_clean_archive_xuat** (function, L20135–L20163)
  - Signature: `def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:`
  - Calls: `MisoraApp._close_existing_xuat_cleanup_dialog`, `MisoraApp._get_xuat_index_roots`
  - `self`/`cls` attributes referenced: `_close_existing_xuat_cleanup_dialog`, `_get_xuat_index_roots`, `_xuat_cleanup_dialog`, `current_doc`
- **MisoraApp.on_clean_archive_xuat.existing** (assignment, L20142–L20142)
  - Signature: `existing`
- **MisoraApp.on_clean_archive_xuat.fps** (assignment, L20152–L20152)
  - Signature: `fps`
- **MisoraApp.on_clean_archive_xuat.dlg** (assignment, L20153–L20161)
  - Signature: `dlg`
- **MisoraApp.on_export_script** (function, L20165–L20204)
  - Signature: `def on_export_script(self, file_path: Optional[Union[str, Path]] = None) -> Optional[Path]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `current_doc`, `current_file_path`, `lbl_status`, `logger`, `show_toast`
- **MisoraApp.on_export_script.init_name** (assignment, L20172–L20172)
  - Signature: `init_name`
- **MisoraApp.on_export_script.file_types** (assignment, L20173–L20177)
  - Signature: `file_types`
- **MisoraApp.on_export_script.selected** (assignment, L20178–L20184)
  - Signature: `selected`
- **MisoraApp.on_export_script.target_path** (assignment, L20187–L20187)
  - Signature: `target_path`
- **MisoraApp.on_export_script.target_path** (assignment, L20189–L20189)
  - Signature: `target_path`
- **MisoraApp.on_export_script.csif_text** (assignment, L20193–L20193)
  - Signature: `csif_text`
- **MisoraApp.on_export_script.box_count** (assignment, L20201–L20201)
  - Signature: `box_count`
- **MisoraApp.on_apply_translation_clipboard** (assignment, L20207–L20207)
  - Signature: `on_apply_translation_clipboard`
- **MisoraApp._get_word_wrap_params** (function, L20209–L20213)
  - Signature: `def _get_word_wrap_params(self) -> Tuple[Callable[[str], int], int]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`
  - `self`/`cls` attributes referenced: `_get_54d_reference_safe_w`, `_get_dialogue_measure_font`
- **MisoraApp._get_word_wrap_params.f** (assignment, L20211–L20211)
  - Signature: `f`
- **MisoraApp._get_word_wrap_params.safe_w** (assignment, L20212–L20212)
  - Signature: `safe_w`
- **MisoraApp.apply_auto_word_wrap** (function, L20215–L20351)
  - Signature: `def apply_auto_word_wrap(          self,          scope: str = "all",          reflow_existing_breaks: bool = False,      ) -> Dict[str, int]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_dirty_state_changed`, `_flush_quick_edit_session`, `_get_word_wrap_params`, `_mark_document_dirty`, `_measure_dialogue_metrics`, `_modified_box_uids`, `_modified_boxes`, `_update_char_overflow_indicator`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `show_toast`, `undo_journal`
- **MisoraApp.apply_auto_word_wrap.stats** (assignment, L20221–L20221)
  - Signature: `stats`
- **MisoraApp.apply_auto_word_wrap.doc** (assignment, L20222–L20222)
  - Signature: `doc`
- **MisoraApp.apply_auto_word_wrap.total** (assignment, L20229–L20229)
  - Signature: `total`
- **MisoraApp.apply_auto_word_wrap.targets** (assignment, L20234–L20234)
  - Signature: `targets`
- **MisoraApp.apply_auto_word_wrap.targets** (assignment, L20236–L20236)
  - Signature: `targets`
- **MisoraApp.apply_auto_word_wrap.targets** (assignment, L20238–L20238)
  - Signature: `targets`
- **MisoraApp.apply_auto_word_wrap.wrapped_count** (assignment, L20246–L20246)
  - Signature: `wrapped_count`
- **MisoraApp.apply_auto_word_wrap.skipped_locked** (assignment, L20247–L20247)
  - Signature: `skipped_locked`
- **MisoraApp.apply_auto_word_wrap.still_over_3** (assignment, L20248–L20248)
  - Signature: `still_over_3`
- **MisoraApp.apply_auto_word_wrap.skipped_locked** (assignment, L20256–L20256)
  - Signature: `skipped_locked`
- **MisoraApp.apply_auto_word_wrap.box** (assignment, L20259–L20259)
  - Signature: `box`
- **MisoraApp.apply_auto_word_wrap.b_uid** (assignment, L20260–L20260)
  - Signature: `b_uid`
- **MisoraApp.apply_auto_word_wrap.old_sp** (assignment, L20261–L20261)
  - Signature: `old_sp`
- **MisoraApp.apply_auto_word_wrap.old_tx** (assignment, L20262–L20262)
  - Signature: `old_tx`
- **MisoraApp.apply_auto_word_wrap.old_segs** (assignment, L20265–L20265)
  - Signature: `old_segs`
- **MisoraApp.apply_auto_word_wrap.new_segs** (assignment, L20266–L20276)
  - Signature: `new_segs`
- **MisoraApp.apply_auto_word_wrap.joined_tx** (assignment, L20278–L20278)
  - Signature: `joined_tx`
- **MisoraApp.apply_auto_word_wrap.refreshed_box** (assignment, L20280–L20280)
  - Signature: `refreshed_box`
- **MisoraApp.apply_auto_word_wrap.committed_tx** (assignment, L20281–L20281)
  - Signature: `committed_tx`
- **MisoraApp.apply_auto_word_wrap.committed_new_segs** (assignment, L20282–L20282)
  - Signature: `committed_new_segs`
- **MisoraApp.apply_auto_word_wrap.wrapped_count** (assignment, L20300–L20300)
  - Signature: `wrapped_count`
- **MisoraApp.apply_auto_word_wrap.res** (assignment, L20302–L20307)
  - Signature: `res`
- **MisoraApp.apply_auto_word_wrap.refreshed_box** (assignment, L20310–L20310)
  - Signature: `refreshed_box`
- **MisoraApp.apply_auto_word_wrap.committed_tx** (assignment, L20311–L20311)
  - Signature: `committed_tx`
- **MisoraApp.apply_auto_word_wrap.wrapped_count** (assignment, L20329–L20329)
  - Signature: `wrapped_count`
- **MisoraApp.apply_auto_word_wrap.still_over_3** (assignment, L20332–L20332)
  - Signature: `still_over_3`
- **MisoraApp.apply_auto_word_wrap.summary** (assignment, L20342–L20342)
  - Signature: `summary`
- **MisoraApp.on_open_auto_word_wrap** (function, L20353–L20361)
  - Signature: `def on_open_auto_word_wrap(self) -> Optional["AutoWordWrapDialog"]:`
  - Calls: `MisoraApp._commit_widget_edit`
  - `self`/`cls` attributes referenced: `_auto_word_wrap_dialog`, `_commit_widget_edit`, `current_doc`
- **MisoraApp.on_open_auto_word_wrap.dlg** (assignment, L20359–L20359)
  - Signature: `dlg`
- **MisoraApp.on_clear_dialogue_skeleton** (function, L20363–L20423)
  - Signature: `def on_clear_dialogue_skeleton(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_boxes`, `_update_views`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `show_toast`, `undo_journal`
- **MisoraApp.on_clear_dialogue_skeleton.total** (assignment, L20368–L20368)
  - Signature: `total`
- **MisoraApp.on_clear_dialogue_skeleton.ans** (assignment, L20369–L20374)
  - Signature: `ans`
- **MisoraApp.on_clear_dialogue_skeleton.cleared_count** (assignment, L20378–L20378)
  - Signature: `cleared_count`
- **MisoraApp.on_clear_dialogue_skeleton.preserved_count** (assignment, L20379–L20379)
  - Signature: `preserved_count`
- **MisoraApp.on_clear_dialogue_skeleton.preserved_count** (assignment, L20385–L20385)
  - Signature: `preserved_count`
- **MisoraApp.on_clear_dialogue_skeleton.old_sp** (assignment, L20388–L20388)
  - Signature: `old_sp`
- **MisoraApp.on_clear_dialogue_skeleton.old_tx** (assignment, L20389–L20389)
  - Signature: `old_tx`
- **MisoraApp.on_clear_dialogue_skeleton.box_uid** (assignment, L20390–L20390)
  - Signature: `box_uid`
- **MisoraApp.on_clear_dialogue_skeleton.cleared_count** (assignment, L20410–L20410)
  - Signature: `cleared_count`
- **MisoraApp.on_clear_dialogue_skeleton.msg** (assignment, L20419–L20419)
  - Signature: `msg`
- **MisoraApp.on_clear_dialogue_skeleton.msg** (assignment, L20421–L20421)
  - Signature: `msg`
- **MisoraApp.on_register_unity3d_association** (function, L20425–L20488)
  - Signature: `def on_register_unity3d_association(self) -> None:`
  - Calls: `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `logger`, `show_toast`
- **MisoraApp.on_register_unity3d_association.bat_path** (assignment, L20427–L20427)
  - Signature: `bat_path`
- **MisoraApp.on_register_unity3d_association.cmd_str** (assignment, L20432–L20432)
  - Signature: `cmd_str`
- **MisoraApp.on_register_unity3d_association.already_registered** (assignment, L20434–L20434)
  - Signature: `already_registered`
- **MisoraApp.on_register_unity3d_association.already_registered** (assignment, L20439–L20439)
  - Signature: `already_registered`
- **MisoraApp.on_register_unity3d_association.ans** (assignment, L20444–L20447)
  - Signature: `ans`
- **MisoraApp.on_register_unity3d_association.ans** (assignment, L20462–L20465)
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
- Previous: `MisoraApp._poll_xuat_index_queue.pending_cbs` (L19991–L19991)
- Next: `MisoraApp.on_about` (L20490–L20599)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 19977–20000
```text
                                f"XUAT index reloaded (Scanned: {n_scanned}, Indexed: {n_indexed}"
                                f"{skip_part} | Entries: {n_entries}, Unique: {n_unique}, Dup: {n_dup})."
                            ),
                        )
                elif kind == "xuat_index_error":
                    self.logger.warning("XUAT Index", f"Background XUAT index failed: {payload}")
                    latest_err = str(payload)
                    latest_applied = True
                    if mgr is not None:
                        mgr.fail("reload_xuat", seq, f"XUAT index reload failed: {payload}")
        except queue.Empty:
            pass

        if latest_applied:
            pending_cbs = list(getattr(self, "_xuat_index_callbacks", ()))
            self._xuat_index_callbacks = []
            for _cb_seq, cb in pending_cbs:
                try:
                    cb(latest_idx, latest_err)
                except Exception:
                    pass
        elif self.winfo_exists() and not getattr(self, "_destroyed", False):
            self._xuat_index_poll_id = self.after(50, self._poll_xuat_index_queue)

```
### After — source lines 20490–20513
```text
    def on_about(self) -> None:
        """Show modal About dialog with Support Me launcher (U05, Rule 3)."""
        existing = getattr(self, "_about_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_set()
                    return
            except Exception:
                pass

        t = self.theme
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_muted = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], fg_panel)

        dlg = tk.Toplevel(self)
        self._about_dialog = dlg
        dlg.title("About Misora: Story Editor")
        dlg.resizable(False, False)
        dlg.transient(self)
        dlg.configure(bg=t["bg_panel"])
        apply_window_icon(dlg)

```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
