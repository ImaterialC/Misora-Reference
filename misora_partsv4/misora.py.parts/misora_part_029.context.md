# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `29` — original lines `13704:1` to `14208:3`
- Original byte range: `[ 640310, 667023 )`
- Exact source file: `misora_part_029_L13704-L14208.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6857` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._check_external_bundle_conflict_before_save`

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
### `MisoraApp._check_external_bundle_conflict_before_save` (function, L13704–L13763)
```text
    def _check_external_bundle_conflict_before_save(
        self,
        file_path: Path,
        entry: Optional[Dict[str, Any]],
        is_active: bool,
    ) -> Tuple[bool, Optional[str]]:
        """Run Layer 1 DEC-18 external modification preflight for .unity3d bundles.

```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._check_external_bundle_conflict_before_save** (function, L13704–L13763)
  - Signature: `def _check_external_bundle_conflict_before_save(          self,          file_path: Path,          entry: Optional[Dict[str, Any]],          is_active: bool,      ) -> Tuple[bool, Optional[str]]:`
  - Calls: `MisoraApp._prompt_external_bundle_conflict`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_prompt_external_bundle_conflict`, `logger`
- **MisoraApp._check_external_bundle_conflict_before_save.stored** (assignment, L13714–L13714)
  - Signature: `stored`
- **MisoraApp._check_external_bundle_conflict_before_save.st** (assignment, L13719–L13719)
  - Signature: `st`
- **MisoraApp._check_external_bundle_conflict_before_save.overwrite** (assignment, L13721–L13723)
  - Signature: `overwrite`
- **MisoraApp._check_external_bundle_conflict_before_save.live** (assignment, L13739–L13739)
  - Signature: `live`
- **MisoraApp._check_external_bundle_conflict_before_save.overwrite** (assignment, L13741–L13743)
  - Signature: `overwrite`
- **MisoraApp._check_external_bundle_conflict_before_save.overwrite** (assignment, L13760–L13762)
  - Signature: `overwrite`
- **MisoraApp._handle_stale_disk_diverged_before_save** (function, L13765–L13803)
  - Signature: `def _handle_stale_disk_diverged_before_save(          self,          file_path: Path,          entry: Optional[Dict[str, Any]],          is_active: bool,      ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp.open_file`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_find_open_doc_key`, `_reload_diverged_entry_from_disk`, `open_documents`, `open_file`
- **MisoraApp._handle_stale_disk_diverged_before_save.ans** (assignment, L13778–L13786)
  - Signature: `ans`
- **MisoraApp._handle_stale_disk_diverged_before_save.old_doc** (assignment, L13791–L13791)
  - Signature: `old_doc`
- **MisoraApp._handle_stale_disk_diverged_before_save.matched_k** (assignment, L13793–L13793)
  - Signature: `matched_k`
- **MisoraApp._handle_stale_disk_diverged_before_save.reloaded_entry** (assignment, L13795–L13795)
  - Signature: `reloaded_entry`
- **MisoraApp.on_save** (function, L13805–L14017)
  - Signature: `def on_save(self) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._sync_continuous_box_from_widget`, `MisoraApp._sync_modified_boxes_to_xuat`, `_get_box_uid`, `make_collision_resistant_backup_path`, `write_atomic_utf8`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._save_document_entry`
  - `self`/`cls` attributes referenced: `_check_external_bundle_conflict_before_save`, `_clearable_xuat_sets`, `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_get_backup_dir`, `_handle_stale_disk_diverged_before_save`, `_modified_box_uids`, `_modified_boxes`, `_on_box0_metadata_edited`, `_original_jp_by_uid`, `_plain_text_content`, `_prompt_external_bundle_conflict`, `_record_saved_checkpoint`, `_refresh_entry_source_fingerprint`, `_sync_continuous_box_from_widget`, `_sync_modified_boxes_to_xuat`, `current_box_idx`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_bundle_file`, `is_dirty`, `lbl_status`, `logger`, `open_documents`, `speaker_var`, `sync_manager`, `txt_continuous`, `txt_dialogue`, `undo_journal`, `var_continuous_view`, `var_preview_compiled`, `var_sync_xuat`, `xuat_search_roots`
- **MisoraApp.on_save.cur_p** (assignment, L13816–L13816)
  - Signature: `cur_p`
- **MisoraApp.on_save.matched_k** (assignment, L13817–L13817)
  - Signature: `matched_k`
- **MisoraApp.on_save.active_entry** (assignment, L13818–L13818)
  - Signature: `active_entry`
- **MisoraApp.on_save.bypass_dec18** (assignment, L13825–L13825)
  - Signature: `bypass_dec18`
- **MisoraApp.on_save.expected_bundle_sha256** (assignment, L13826–L13826)
  - Signature: `expected_bundle_sha256`
- **MisoraApp.on_save.backup_dir** (assignment, L13835–L13835)
  - Signature: `backup_dir`
- **MisoraApp.on_save.bak_path** (assignment, L13839–L13839)
  - Signature: `bak_path`
- **MisoraApp.on_save.content** (assignment, L13842–L13842)
  - Signature: `content`
- **MisoraApp.on_save.content** (assignment, L13845–L13845)
  - Signature: `content`
- **MisoraApp.on_save.doc_entry** (assignment, L13846–L13846)
  - Signature: `doc_entry`
- **MisoraApp.on_save.enc** (assignment, L13847–L13847)
  - Signature: `enc`
- **MisoraApp.on_save.has_bom** (assignment, L13848–L13848)
  - Signature: `has_bom`
- **MisoraApp.on_save.nl** (assignment, L13849–L13849)
  - Signature: `nl`
- **MisoraApp.on_save.box** (assignment, L13869–L13869)
  - Signature: `box`
- **MisoraApp.on_save.new_sp** (assignment, L13870–L13870)
  - Signature: `new_sp`
- **MisoraApp.on_save.box** (assignment, L13876–L13876)
  - Signature: `box`
- **MisoraApp.on_save.new_sp** (assignment, L13877–L13877)
  - Signature: `new_sp`
- **MisoraApp.on_save.box** (assignment, L13882–L13882)
  - Signature: `box`
- **MisoraApp.on_save.new_sp** (assignment, L13883–L13883)
  - Signature: `new_sp`
- **MisoraApp.on_save.new_tx** (assignment, L13884–L13884)
  - Signature: `new_tx`
- **MisoraApp.on_save.box** (assignment, L13888–L13888)
  - Signature: `box`
- **MisoraApp.on_save.b_uid** (assignment, L13889–L13889)
  - Signature: `b_uid`
- **MisoraApp.on_save.bak_path** (assignment, L13897–L13897)
  - Signature: `bak_path`
- **MisoraApp.on_save.written_size** (assignment, L13900–L13907)
  - Signature: `written_size`
- **MisoraApp.on_save.written_size** (assignment, L13915–L13922)
  - Signature: `written_size`
- **MisoraApp.on_save.bak_path** (assignment, L13936–L13936)
  - Signature: `bak_path`
- **MisoraApp.on_save.v2_text** (assignment, L13938–L13938)
  - Signature: `v2_text`
- **MisoraApp.on_save.doc_entry** (assignment, L13939–L13939)
  - Signature: `doc_entry`
- **MisoraApp.on_save.enc** (assignment, L13940–L13940)
  - Signature: `enc`
- **MisoraApp.on_save.has_bom** (assignment, L13941–L13941)
  - Signature: `has_bom`
- **MisoraApp.on_save.nl** (assignment, L13942–L13942)
  - Signature: `nl`
- **MisoraApp.on_save.boxes_to_sync** (assignment, L13963–L13963)
  - Signature: `boxes_to_sync`
- **MisoraApp.on_save.boxes_to_sync** (assignment, L13970–L13970)
  - Signature: `boxes_to_sync`
- **MisoraApp.on_save.boxes_to_sync** (assignment, L13972–L13972)
  - Signature: `boxes_to_sync`
- **MisoraApp.on_save.files_str** (assignment, L13980–L13980)
  - Signature: `files_str`
- **MisoraApp.on_save.ineligible_count** (assignment, L13987–L13987)
  - Signature: `ineligible_count`
- **MisoraApp.on_save.lbl** (assignment, L13988–L13988)
  - Signature: `lbl`
- **MisoraApp.on_save.cached_uids** (assignment, L13998–L13998)
  - Signature: `cached_uids`
- **MisoraApp._save_active_document_state** (function, L14019–L14057)
  - Signature: `def _save_active_document_state(self) -> None:`
  - Calls: `MisoraApp._norm_meta_path_key`, `_get_box_uid`
  - Called by: `MisoraApp.on_replace_all`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_modified_box_uids`, `_norm_meta_path_key`, `_original_jp_by_uid`, `_original_metadata_by_path`, `current_doc`, `current_file_path`, `open_documents`
- **MisoraApp._save_active_document_state.cur_p** (assignment, L14023–L14023)
  - Signature: `cur_p`
- **MisoraApp._save_active_document_state.b_uid** (assignment, L14035–L14035)
  - Signature: `b_uid`
- **MisoraApp._save_active_document_state.b_uid** (assignment, L14040–L14040)
  - Signature: `b_uid`
- **MisoraApp._save_active_document_state.entry** (assignment, L14044–L14044)
  - Signature: `entry`
- **MisoraApp._save_active_document_state.meta_key** (assignment, L14052–L14052)
  - Signature: `meta_key`
- **MisoraApp._find_open_doc_key** (function, L14059–L14074)
  - Signature: `def _find_open_doc_key(self, path: Union[str, Path]) -> Optional[Path]:`
  - Calls: `Path`, `Path.resolve`, `hasattr`, `isinstance`, `os.path.normcase`, `self.open_documents.keys`, `str`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_card_paste_caret`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._save_document_entry`, `MisoraApp.close_file`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_save`, `MisoraApp.open_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `open_documents`
- **MisoraApp._find_open_doc_key.target_norm** (assignment, L14064–L14064)
  - Signature: `target_norm`
- **MisoraApp._find_open_doc_key.target_norm** (assignment, L14066–L14066)
  - Signature: `target_norm`
- **MisoraApp._find_open_doc_key.k_norm** (assignment, L14069–L14069)
  - Signature: `k_norm`
- **MisoraApp._find_open_doc_key.k_norm** (assignment, L14071–L14071)
  - Signature: `k_norm`
- **MisoraApp._save_document_entry** (function, L14076–L14207)
  - Signature: `def _save_document_entry(self, path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._sync_modified_boxes_to_xuat`, `MisoraApp.on_save`, `_get_box_uid`, `make_collision_resistant_backup_path`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_check_external_bundle_conflict_before_save`, `_clearable_xuat_sets`, `_find_open_doc_key`, `_get_backup_dir`, `_handle_stale_disk_diverged_before_save`, `_prompt_external_bundle_conflict`, `_record_saved_checkpoint`, `_refresh_entry_source_fingerprint`, `_refresh_opened_files_list`, `_sync_modified_boxes_to_xuat`, `current_file_path`, `logger`, `on_save`, `open_documents`, `undo_journal`, `var_sync_xuat`, `xuat_search_roots`
- **MisoraApp._save_document_entry.cur_p** (assignment, L14078–L14078)
  - Signature: `cur_p`
- **MisoraApp._save_document_entry.matched_k** (assignment, L14082–L14082)
  - Signature: `matched_k`
- **MisoraApp._save_document_entry.entry** (assignment, L14087–L14087)
  - Signature: `entry`
- **MisoraApp._save_document_entry.bypass_dec18** (assignment, L14094–L14094)
  - Signature: `bypass_dec18`
- **MisoraApp._save_document_entry.expected_bundle_sha256** (assignment, L14095–L14095)
  - Signature: `expected_bundle_sha256`
- **MisoraApp._save_document_entry.backup_dir** (assignment, L14103–L14103)
  - Signature: `backup_dir`
- **MisoraApp._save_document_entry.modified_uids** (assignment, L14104–L14104)
  - Signature: `modified_uids`
- **MisoraApp._save_document_entry.env** (assignment, L14108–L14108)
  - Signature: `env`
- **MisoraApp._save_document_entry.obj** (assignment, L14109–L14109)
  - Signature: `obj`
- **MisoraApp._save_document_entry.doc** (assignment, L14110–L14110)
  - Signature: `doc`
- **MisoraApp._save_document_entry.bak_path** (assignment, L14116–L14116)
  - Signature: `bak_path`
- **MisoraApp._save_document_entry.written_size** (assignment, L14119–L14126)
  - Signature: `written_size`
- **MisoraApp._save_document_entry.written_size** (assignment, L14134–L14141)
  - Signature: `written_size`
- **MisoraApp._save_document_entry.doc** (assignment, L14148–L14148)
  - Signature: `doc`
- **MisoraApp._save_document_entry.bak_path** (assignment, L14150–L14150)
  - Signature: `bak_path`
- **MisoraApp._save_document_entry.v2_text** (assignment, L14152–L14152)
  - Signature: `v2_text`
- **MisoraApp._save_document_entry.enc** (assignment, L14153–L14153)
  - Signature: `enc`
- **MisoraApp._save_document_entry.has_bom** (assignment, L14154–L14154)
  - Signature: `has_bom`
- **MisoraApp._save_document_entry.nl** (assignment, L14155–L14155)
  - Signature: `nl`
- **MisoraApp._save_document_entry.bak_path** (assignment, L14163–L14163)
  - Signature: `bak_path`
- **MisoraApp._save_document_entry.content** (assignment, L14165–L14165)
  - Signature: `content`
- **MisoraApp._save_document_entry.enc** (assignment, L14166–L14166)
  - Signature: `enc`
- **MisoraApp._save_document_entry.has_bom** (assignment, L14167–L14167)
  - Signature: `has_bom`
- **MisoraApp._save_document_entry.nl** (assignment, L14168–L14168)
  - Signature: `nl`
- **MisoraApp._save_document_entry.doc** (assignment, L14176–L14176)
  - Signature: `doc`
- **MisoraApp._save_document_entry.orig_by_uid** (assignment, L14177–L14177)
  - Signature: `orig_by_uid`
- **MisoraApp._save_document_entry.boxes_to_sync** (assignment, L14179–L14179)
  - Signature: `boxes_to_sync`
- **MisoraApp._save_document_entry.found_uids** (assignment, L14180–L14180)
  - Signature: `found_uids`
- **MisoraApp._save_document_entry.orphan_uids** (assignment, L14181–L14181)
  - Signature: `orphan_uids`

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
- Previous: `MisoraApp._prompt_external_bundle_conflict.reloaded_entry` (L13696–L13696)
- Next: `MisoraApp.on_reload` (L14209–L14211)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 13680–13703
```text
                if is_active:
                    self.is_dirty = True
                err_msg = (
                    f"Cannot reload '{file_path.name}' because the file is missing on disk. "
                    "Unsaved edits in memory have been preserved."
                )
                if getattr(self, "logger", None):
                    self.logger.warning("File I/O", err_msg)
                messagebox.showerror("Reload Failed", err_msg, parent=self)
                return False
            if is_active:
                old_doc = entry.get("doc") if isinstance(entry, dict) else None
                reloaded = self.open_file(file_path, reload_from_disk=True)
                if reloaded:
                    matched_k = self._find_open_doc_key(file_path) if hasattr(self, "_find_open_doc_key") else None
                    if matched_k and matched_k in self.open_documents:
                        reloaded_entry = self.open_documents[matched_k]
                        if reloaded_entry is not entry or reloaded_entry.get("doc") is not old_doc:
                            reloaded_entry["stale_disk_diverged"] = False
            elif isinstance(entry, dict):
                self._reload_diverged_entry_from_disk(file_path, entry)
            return False
        return True

```
### After — source lines 14209–14232
```text
    def on_reload(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    # -------------------------------------------------------------------------
    # Search Engine, Background Worker & Substring Result Highlighting
    # -------------------------------------------------------------------------
    def on_start_search(self) -> None:
        if getattr(self, "_is_searching", False) and getattr(self, "_search_thread", None) and self._search_thread.is_alive():
            return

        query = self.search_var.get().strip()
        if not query:
            self._is_searching = False
            return

        if self.var_regex.get():
            try:
                flags = 0 if self.var_case.get() else re.IGNORECASE
                re.compile(query, flags)
            except re.error as e:
                self._is_searching = False
                messagebox.showerror("Search", f"Invalid regular expression:\n{e}")
                return
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
