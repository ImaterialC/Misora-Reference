# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `34` — original lines `16081:1` to `16594:3`
- Original byte range: `[ 762603, 792742 )`
- Exact source file: `misora_part_034_L16081-L16594.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `7394` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._sync_open_bundle_after_disk_restore`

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
### `MisoraApp._sync_open_bundle_after_disk_restore` (function, L16081–L16163)
```text
    def _sync_open_bundle_after_disk_restore(
        self, open_k: Path, fp: Path, active_k: Optional[Path]
    ) -> Tuple[bool, bool]:
        """Reload open bundle entry after disk restore; set stale_disk_diverged on failure (MAP-012/013, DEC-21)."""
        entry = self.open_documents[open_k]
        try:
            b_doc, b_env, b_obj, _ = load_bundle_story(fp)
            new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, fp)
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._sync_open_bundle_after_disk_restore** (function, L16081–L16163)
  - Signature: `def _sync_open_bundle_after_disk_restore(          self, open_k: Path, fp: Path, active_k: Optional[Path]      ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
  - `self`/`cls` attributes referenced: `_extract_or_compute_bundle_fingerprint`, `_locked_box_uids`, `_modified_box_uids`, `_modified_boxes`, `_norm_meta_path_key`, `_original_jp_by_uid`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_resync_box_indices_from_uids`, `_snapshot_and_remap_doc_metadata`, `current_box_idx`, `current_doc`, `current_text_obj`, `current_unity_env`, `is_box0_active`, `is_bundle_file`, `is_dirty`, `logger`, `open_documents`, `sync_manager`
- **MisoraApp._sync_open_bundle_after_disk_restore.entry** (assignment, L16085–L16085)
  - Signature: `entry`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_fp** (assignment, L16088–L16088)
  - Signature: `new_fp`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_doc** (assignment, L16089–L16089)
  - Signature: `old_doc`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_env** (assignment, L16090–L16090)
  - Signature: `old_env`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_jp_map** (assignment, L16091–L16091)
  - Signature: `old_jp_map`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_jp_uids** (assignment, L16092–L16092)
  - Signature: `old_jp_uids`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_locked** (assignment, L16093–L16093)
  - Signature: `old_locked`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_boxes** (assignment, L16095–L16095)
  - Signature: `old_boxes`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_boxes** (assignment, L16096–L16096)
  - Signature: `new_boxes`
- **MisoraApp._sync_open_bundle_after_disk_restore.allow_mismatch** (assignment, L16097–L16097)
  - Signature: `allow_mismatch`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_locked_uids** (assignment, L16108–L16108)
  - Signature: `new_locked_uids`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_jp_by_uid** (assignment, L16109–L16113)
  - Signature: `new_jp_by_uid`
- **MisoraApp._sync_open_bundle_after_disk_restore.is_active** (assignment, L16137–L16137)
  - Signature: `is_active`
- **MisoraApp._sync_open_bundle_after_disk_restore.is_active** (assignment, L16158–L16158)
  - Signature: `is_active`
- **MisoraApp._sync_open_text_after_disk_restore** (function, L16165–L16240)
  - Signature: `def _sync_open_text_after_disk_restore(          self, open_k: Path, fp: Path, text_to_set: str, active_k: Optional[Path]      ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.set_status`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_norm_meta_path_key`, `_original_jp_by_uid`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_resync_box_indices_from_uids`, `_snapshot_and_remap_doc_metadata`, `current_doc`, `is_dirty`, `logger`, `open_documents`, `set_status`, `sync_manager`
- **MisoraApp._sync_open_text_after_disk_restore.entry** (assignment, L16169–L16169)
  - Signature: `entry`
- **MisoraApp._sync_open_text_after_disk_restore.is_active** (assignment, L16170–L16170)
  - Signature: `is_active`
- **MisoraApp._sync_open_text_after_disk_restore.v2_doc** (assignment, L16173–L16173)
  - Signature: `v2_doc`
- **MisoraApp._sync_open_text_after_disk_restore.old_doc** (assignment, L16174–L16174)
  - Signature: `old_doc`
- **MisoraApp._sync_open_text_after_disk_restore.old_jp_map** (assignment, L16175–L16175)
  - Signature: `old_jp_map`
- **MisoraApp._sync_open_text_after_disk_restore.old_jp_uids** (assignment, L16176–L16176)
  - Signature: `old_jp_uids`
- **MisoraApp._sync_open_text_after_disk_restore.old_locked** (assignment, L16177–L16177)
  - Signature: `old_locked`
- **MisoraApp._sync_open_text_after_disk_restore.old_boxes** (assignment, L16179–L16179)
  - Signature: `old_boxes`
- **MisoraApp._sync_open_text_after_disk_restore.new_boxes** (assignment, L16180–L16180)
  - Signature: `new_boxes`
- **MisoraApp._sync_open_text_after_disk_restore.allow_mismatch** (assignment, L16181–L16181)
  - Signature: `allow_mismatch`
- **MisoraApp._sync_open_text_after_disk_restore.new_locked_uids** (assignment, L16192–L16192)
  - Signature: `new_locked_uids`
- **MisoraApp._sync_open_text_after_disk_restore.new_jp_by_uid** (assignment, L16193–L16197)
  - Signature: `new_jp_by_uid`
- **MisoraApp._sync_open_text_after_disk_restore.msg** (assignment, L16226–L16226)
  - Signature: `msg`
- **MisoraApp._apply_delta** (function, L16242–L16593)
  - Signature: `def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_active_text_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._restore_bundle_atomic`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp._update_views`, `MisoraApp.set_status`, `_get_box_uid`, `write_atomic_utf8`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_ensure_delta_target_active`, `_exit_raw_edit_mode`, `_find_open_doc_key`, `_get_active_text_widget`, `_locked_box_uids`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_original_jp_by_uid`, `_plain_text_content`, `_restore_bundle_atomic`, `_resync_box_indices_from_uids`, `_sync_clean_view_to_current_box`, `_sync_edit_menu_states`, `_sync_open_bundle_after_disk_restore`, `_sync_open_text_after_disk_restore`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `logger`, `open_documents`, `set_status`, `sync_manager`
- **MisoraApp._apply_delta.prev_caret** (assignment, L16244–L16244)
  - Signature: `prev_caret`
- **MisoraApp._apply_delta.target_w** (assignment, L16246–L16246)
  - Signature: `target_w`
- **MisoraApp._apply_delta.prev_caret** (assignment, L16248–L16248)
  - Signature: `prev_caret`
- **MisoraApp._apply_delta.target_sp** (assignment, L16253–L16253)
  - Signature: `target_sp`
- **MisoraApp._apply_delta.target_tx** (assignment, L16254–L16254)
  - Signature: `target_tx`
- **MisoraApp._apply_delta.target_segs** (assignment, L16255–L16255)
  - Signature: `target_segs`
- **MisoraApp._apply_delta.target_file** (assignment, L16256–L16256)
  - Signature: `target_file`
- **MisoraApp._apply_delta.target_idx** (assignment, L16261–L16261)
  - Signature: `target_idx`
- **MisoraApp._apply_delta.found_idx** (assignment, L16263–L16266)
  - Signature: `found_idx`
- **MisoraApp._apply_delta.target_idx** (assignment, L16268–L16268)
  - Signature: `target_idx`
- **MisoraApp._apply_delta.target_box** (assignment, L16273–L16273)
  - Signature: `target_box`
- **MisoraApp._apply_delta.msg** (assignment, L16275–L16278)
  - Signature: `msg`
- **MisoraApp._apply_delta.msg** (assignment, L16287–L16287)
  - Signature: `msg`
- **MisoraApp._apply_delta.target_title** (assignment, L16299–L16299)
  - Signature: `target_title`
- **MisoraApp._apply_delta.target_sub** (assignment, L16300–L16300)
  - Signature: `target_sub`
- **MisoraApp._apply_delta.target_summary** (assignment, L16301–L16301)
  - Signature: `target_summary`
- **MisoraApp._apply_delta.target_file** (assignment, L16302–L16302)
  - Signature: `target_file`
- **MisoraApp._apply_delta.target_file** (assignment, L16314–L16314)
  - Signature: `target_file`
- **MisoraApp._apply_delta.prev_box_uids** (assignment, L16320–L16320)
  - Signature: `prev_box_uids`
- **MisoraApp._apply_delta.prev_jp_uids** (assignment, L16321–L16321)
  - Signature: `prev_jp_uids`
- **MisoraApp._apply_delta.target_recs** (assignment, L16322–L16322)
  - Signature: `target_recs`
- **MisoraApp._apply_delta.target_removed** (assignment, L16323–L16323)
  - Signature: `target_removed`
- **MisoraApp._apply_delta.new_box_uids** (assignment, L16330–L16330)
  - Signature: `new_box_uids`
- **MisoraApp._apply_delta.outgoing_uids** (assignment, L16331–L16331)
  - Signature: `outgoing_uids`
- **MisoraApp._apply_delta.target_p** (assignment, L16338–L16338)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16340–L16340)
  - Signature: `open_k`
- **MisoraApp._apply_delta.target_box_idx** (assignment, L16346–L16346)
  - Signature: `target_box_idx`
- **MisoraApp._apply_delta.target_is_box0** (assignment, L16351–L16351)
  - Signature: `target_is_box0`
- **MisoraApp._apply_delta.target_snap** (assignment, L16357–L16357)
  - Signature: `target_snap`
- **MisoraApp._apply_delta.target_file** (assignment, L16358–L16358)
  - Signature: `target_file`
- **MisoraApp._apply_delta.old_uid** (assignment, L16363–L16363)
  - Signature: `old_uid`
- **MisoraApp._apply_delta.new_uid** (assignment, L16365–L16365)
  - Signature: `new_uid`
- **MisoraApp._apply_delta.target_p** (assignment, L16366–L16366)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16367–L16367)
  - Signature: `open_k`
- **MisoraApp._apply_delta.open_k** (assignment, L16369–L16369)
  - Signature: `open_k`
- **MisoraApp._apply_delta.jp_val** (assignment, L16371–L16371)
  - Signature: `jp_val`
- **MisoraApp._apply_delta.target_file** (assignment, L16396–L16396)
  - Signature: `target_file`
- **MisoraApp._apply_delta.is_insert** (assignment, L16401–L16401)
  - Signature: `is_insert`
- **MisoraApp._apply_delta.indices** (assignment, L16402–L16402)
  - Signature: `indices`
- **MisoraApp._apply_delta.delta_jp_keys** (assignment, L16403–L16403)
  - Signature: `delta_jp_keys`
- **MisoraApp._apply_delta.iter_pairs** (assignment, L16410–L16410)
  - Signature: `iter_pairs`
- **MisoraApp._apply_delta.iter_pairs** (assignment, L16413–L16413)
  - Signature: `iter_pairs`
- **MisoraApp._apply_delta.inserted_box** (assignment, L16416–L16416)
  - Signature: `inserted_box`
- **MisoraApp._apply_delta.new_uid** (assignment, L16417–L16417)
  - Signature: `new_uid`
- **MisoraApp._apply_delta.jp_val** (assignment, L16418–L16422)
  - Signature: `jp_val`
- **MisoraApp._apply_delta.delete_indices** (assignment, L16431–L16431)
  - Signature: `delete_indices`
- **MisoraApp._apply_delta.delete_indices** (assignment, L16433–L16433)
  - Signature: `delete_indices`
- **MisoraApp._apply_delta.deleted_uids** (assignment, L16434–L16438)
  - Signature: `deleted_uids`
- **MisoraApp._apply_delta.target_box** (assignment, L16449–L16449)
  - Signature: `target_box`
- **MisoraApp._apply_delta.target_p** (assignment, L16451–L16451)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16453–L16453)
  - Signature: `open_k`
- **MisoraApp._apply_delta.target_tx** (assignment, L16466–L16466)
  - Signature: `target_tx`
- **MisoraApp._apply_delta.target_file** (assignment, L16467–L16467)
  - Signature: `target_file`
- **MisoraApp._apply_delta.target_p** (assignment, L16471–L16471)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16473–L16473)
  - Signature: `open_k`
- **MisoraApp._apply_delta.applied_files** (assignment, L16480–L16480)
  - Signature: `applied_files`
- **MisoraApp._apply_delta.active_k** (assignment, L16481–L16481)
  - Signature: `active_k`
- **MisoraApp._apply_delta.active_updated** (assignment, L16482–L16482)
  - Signature: `active_updated`
- **MisoraApp._apply_delta.is_bundle** (assignment, L16485–L16485)
  - Signature: `is_bundle`
- **MisoraApp._apply_delta.fpath_str** (assignment, L16486–L16486)
  - Signature: `fpath_str`
- **MisoraApp._apply_delta.fp** (assignment, L16487–L16487)
  - Signature: `fp`
- **MisoraApp._apply_delta.orig_bak_str** (assignment, L16489–L16489)
  - Signature: `orig_bak_str`
- **MisoraApp._apply_delta.mod_bak_str** (assignment, L16490–L16490)
  - Signature: `mod_bak_str`
- **MisoraApp._apply_delta.src_bak** (assignment, L16491–L16491)
  - Signature: `src_bak`
- **MisoraApp._apply_delta.prev_bak** (assignment, L16492–L16492)
  - Signature: `prev_bak`
- **MisoraApp._apply_delta.open_k** (assignment, L16496–L16496)
  - Signature: `open_k`
- **MisoraApp._apply_delta.active_updated** (assignment, L16500–L16500)
  - Signature: `active_updated`
- **MisoraApp._apply_delta.old_tx** (assignment, L16502–L16502)
  - Signature: `old_tx`
- **MisoraApp._apply_delta.new_tx** (assignment, L16503–L16503)
  - Signature: `new_tx`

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
- Previous: `MisoraApp._ensure_delta_target_active.msg` (L16073–L16073)
- Next: `MisoraApp._sync_edit_menu_states` (L16595–L16608)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 16057–16080
```text
                        pass
                raise

    def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:
        """Ensure target_file is canonically active before applying a delta (MAP-014/032)."""
        if not target_file:
            return True
        target_norm = self._norm_meta_path_key(target_file)
        cur_path = getattr(self, "current_file_path", None)
        cur_norm = self._norm_meta_path_key(cur_path) if cur_path else ""
        if target_norm == cur_norm:
            return True
        opened = self.open_file(target_file)
        new_cur = getattr(self, "current_file_path", None)
        new_norm = self._norm_meta_path_key(new_cur) if new_cur else ""
        if opened is False or new_norm != target_norm:
            msg = f"Undo/Redo aborted: could not activate '{target_file.name}'"
            if getattr(self, "logger", None):
                self.logger.warning("Undo", f"{msg} (opened={opened!r}, active={new_cur!r})")
            if hasattr(self, "set_status"):
                self.set_status(msg, is_error=True)
            return False
        return True

```
### After — source lines 16595–16618
```text
    def _sync_edit_menu_states(self) -> None:
        """Dynamically update Undo/Redo labels and states in Edit menu."""
        if not hasattr(self, "edit_menu"):
            return
        try:
            cur_fp = str(self.current_file_path) if self.current_file_path else None
            can_u = self.undo_journal.can_undo(cur_fp)
            u_lbl = self.undo_journal.undo_label(cur_fp)
            self.edit_menu.entryconfigure(0, label=f"Undo {u_lbl}" if u_lbl else "Undo", state="normal" if can_u else "disabled")
            can_r = self.undo_journal.can_redo(cur_fp)
            r_lbl = self.undo_journal.redo_label(cur_fp)
            self.edit_menu.entryconfigure(1, label=f"Redo {r_lbl}" if r_lbl else "Redo", state="normal" if can_r else "disabled")
        except Exception:
            pass

    # -------------------------------------------------------------------------
    # Left Dock Tabs & Opened Files Cache Actions (#3B)
    # -------------------------------------------------------------------------
    def _switch_dock_tab(self, tab_name: str) -> None:
        """Switch left dock between Search Results and Opened Files."""
        self._left_dock_tab = tab_name
        t = self.theme
        active_fg = best_contrast_fg(t["misora_pink"])
        normal_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
