# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `23` — original lines `16007:1` to `16797:3`
- Original byte range: `[ 759049, 802897 )`
- Exact source file: `misora_part_023_L16007-L16797.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `11370` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._restore_bundle_atomic`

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
### `MisoraApp._restore_bundle_atomic` (function, L16007–L16036)
```text
    @staticmethod
    def _restore_bundle_atomic(src_bak_path: Union[str, Path], dst_path: Path) -> None:
        """Atomically restore a binary bundle file from a backup snapshot (S9b)."""
        src_p = Path(src_bak_path)
        if not src_p.is_file():
            raise FileNotFoundError(f"Bundle backup file not found: {src_p}")
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = dst_path.with_name(f"{dst_path.name}.{os.getpid()}_{time.time_ns()}.tmp")
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._restore_bundle_atomic** (function, L16007–L16036)
  - Signature: `@staticmethod      def _restore_bundle_atomic(src_bak_path: Union[str, Path], dst_path: Path) -> None:`
  - Calls: `FileNotFoundError`, `Path`, `dst_path.parent.mkdir`, `dst_path.with_name`, `os.getpid`, `os.replace`, `range`, `shutil.copy2`, `src_p.is_file`, `time.sleep`, `time.time_ns`, `tmp_path.exists`, `tmp_path.unlink`
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._restore_bundle_atomic.src_p** (assignment, L16010–L16010)
  - Signature: `src_p`
- **MisoraApp._restore_bundle_atomic.tmp_path** (assignment, L16014–L16014)
  - Signature: `tmp_path`
- **MisoraApp._restore_bundle_atomic.retries** (assignment, L16016–L16016)
  - Signature: `retries`
- **MisoraApp._ensure_delta_target_active** (function, L16038–L16057)
  - Signature: `def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp.open_file`, `MisoraApp.set_status`
  - Called by: `MisoraApp._apply_delta`
  - `self`/`cls` attributes referenced: `_norm_meta_path_key`, `logger`, `open_file`, `set_status`
- **MisoraApp._ensure_delta_target_active.target_norm** (assignment, L16042–L16042)
  - Signature: `target_norm`
- **MisoraApp._ensure_delta_target_active.cur_path** (assignment, L16043–L16043)
  - Signature: `cur_path`
- **MisoraApp._ensure_delta_target_active.cur_norm** (assignment, L16044–L16044)
  - Signature: `cur_norm`
- **MisoraApp._ensure_delta_target_active.opened** (assignment, L16047–L16047)
  - Signature: `opened`
- **MisoraApp._ensure_delta_target_active.new_cur** (assignment, L16048–L16048)
  - Signature: `new_cur`
- **MisoraApp._ensure_delta_target_active.new_norm** (assignment, L16049–L16049)
  - Signature: `new_norm`
- **MisoraApp._ensure_delta_target_active.msg** (assignment, L16051–L16051)
  - Signature: `msg`
- **MisoraApp._sync_open_bundle_after_disk_restore** (function, L16059–L16141)
  - Signature: `def _sync_open_bundle_after_disk_restore(          self, open_k: Path, fp: Path, active_k: Optional[Path]      ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
  - `self`/`cls` attributes referenced: `_extract_or_compute_bundle_fingerprint`, `_locked_box_uids`, `_modified_box_uids`, `_modified_boxes`, `_norm_meta_path_key`, `_original_jp_by_uid`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_resync_box_indices_from_uids`, `_snapshot_and_remap_doc_metadata`, `current_box_idx`, `current_doc`, `current_text_obj`, `current_unity_env`, `is_box0_active`, `is_bundle_file`, `is_dirty`, `logger`, `open_documents`, `sync_manager`
- **MisoraApp._sync_open_bundle_after_disk_restore.entry** (assignment, L16063–L16063)
  - Signature: `entry`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_fp** (assignment, L16066–L16066)
  - Signature: `new_fp`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_doc** (assignment, L16067–L16067)
  - Signature: `old_doc`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_env** (assignment, L16068–L16068)
  - Signature: `old_env`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_jp_map** (assignment, L16069–L16069)
  - Signature: `old_jp_map`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_jp_uids** (assignment, L16070–L16070)
  - Signature: `old_jp_uids`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_locked** (assignment, L16071–L16071)
  - Signature: `old_locked`
- **MisoraApp._sync_open_bundle_after_disk_restore.old_boxes** (assignment, L16073–L16073)
  - Signature: `old_boxes`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_boxes** (assignment, L16074–L16074)
  - Signature: `new_boxes`
- **MisoraApp._sync_open_bundle_after_disk_restore.allow_mismatch** (assignment, L16075–L16075)
  - Signature: `allow_mismatch`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_locked_uids** (assignment, L16086–L16086)
  - Signature: `new_locked_uids`
- **MisoraApp._sync_open_bundle_after_disk_restore.new_jp_by_uid** (assignment, L16087–L16091)
  - Signature: `new_jp_by_uid`
- **MisoraApp._sync_open_bundle_after_disk_restore.is_active** (assignment, L16115–L16115)
  - Signature: `is_active`
- **MisoraApp._sync_open_bundle_after_disk_restore.is_active** (assignment, L16136–L16136)
  - Signature: `is_active`
- **MisoraApp._sync_open_text_after_disk_restore** (function, L16143–L16218)
  - Signature: `def _sync_open_text_after_disk_restore(          self, open_k: Path, fp: Path, text_to_set: str, active_k: Optional[Path]      ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.set_status`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_norm_meta_path_key`, `_original_jp_by_uid`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_resync_box_indices_from_uids`, `_snapshot_and_remap_doc_metadata`, `current_doc`, `is_dirty`, `logger`, `open_documents`, `set_status`, `sync_manager`
- **MisoraApp._sync_open_text_after_disk_restore.entry** (assignment, L16147–L16147)
  - Signature: `entry`
- **MisoraApp._sync_open_text_after_disk_restore.is_active** (assignment, L16148–L16148)
  - Signature: `is_active`
- **MisoraApp._sync_open_text_after_disk_restore.v2_doc** (assignment, L16151–L16151)
  - Signature: `v2_doc`
- **MisoraApp._sync_open_text_after_disk_restore.old_doc** (assignment, L16152–L16152)
  - Signature: `old_doc`
- **MisoraApp._sync_open_text_after_disk_restore.old_jp_map** (assignment, L16153–L16153)
  - Signature: `old_jp_map`
- **MisoraApp._sync_open_text_after_disk_restore.old_jp_uids** (assignment, L16154–L16154)
  - Signature: `old_jp_uids`
- **MisoraApp._sync_open_text_after_disk_restore.old_locked** (assignment, L16155–L16155)
  - Signature: `old_locked`
- **MisoraApp._sync_open_text_after_disk_restore.old_boxes** (assignment, L16157–L16157)
  - Signature: `old_boxes`
- **MisoraApp._sync_open_text_after_disk_restore.new_boxes** (assignment, L16158–L16158)
  - Signature: `new_boxes`
- **MisoraApp._sync_open_text_after_disk_restore.allow_mismatch** (assignment, L16159–L16159)
  - Signature: `allow_mismatch`
- **MisoraApp._sync_open_text_after_disk_restore.new_locked_uids** (assignment, L16170–L16170)
  - Signature: `new_locked_uids`
- **MisoraApp._sync_open_text_after_disk_restore.new_jp_by_uid** (assignment, L16171–L16175)
  - Signature: `new_jp_by_uid`
- **MisoraApp._sync_open_text_after_disk_restore.msg** (assignment, L16204–L16204)
  - Signature: `msg`
- **MisoraApp._apply_delta** (function, L16220–L16571)
  - Signature: `def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_active_text_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._restore_bundle_atomic`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp._update_views`, `MisoraApp.set_status`, `_get_box_uid`, `write_atomic_utf8`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_ensure_delta_target_active`, `_exit_raw_edit_mode`, `_find_open_doc_key`, `_get_active_text_widget`, `_locked_box_uids`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_original_jp_by_uid`, `_plain_text_content`, `_restore_bundle_atomic`, `_resync_box_indices_from_uids`, `_sync_clean_view_to_current_box`, `_sync_edit_menu_states`, `_sync_open_bundle_after_disk_restore`, `_sync_open_text_after_disk_restore`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `logger`, `open_documents`, `set_status`, `sync_manager`
- **MisoraApp._apply_delta.prev_caret** (assignment, L16222–L16222)
  - Signature: `prev_caret`
- **MisoraApp._apply_delta.target_w** (assignment, L16224–L16224)
  - Signature: `target_w`
- **MisoraApp._apply_delta.prev_caret** (assignment, L16226–L16226)
  - Signature: `prev_caret`
- **MisoraApp._apply_delta.target_sp** (assignment, L16231–L16231)
  - Signature: `target_sp`
- **MisoraApp._apply_delta.target_tx** (assignment, L16232–L16232)
  - Signature: `target_tx`
- **MisoraApp._apply_delta.target_segs** (assignment, L16233–L16233)
  - Signature: `target_segs`
- **MisoraApp._apply_delta.target_file** (assignment, L16234–L16234)
  - Signature: `target_file`
- **MisoraApp._apply_delta.target_idx** (assignment, L16239–L16239)
  - Signature: `target_idx`
- **MisoraApp._apply_delta.found_idx** (assignment, L16241–L16244)
  - Signature: `found_idx`
- **MisoraApp._apply_delta.target_idx** (assignment, L16246–L16246)
  - Signature: `target_idx`
- **MisoraApp._apply_delta.target_box** (assignment, L16251–L16251)
  - Signature: `target_box`
- **MisoraApp._apply_delta.msg** (assignment, L16253–L16256)
  - Signature: `msg`
- **MisoraApp._apply_delta.msg** (assignment, L16265–L16265)
  - Signature: `msg`
- **MisoraApp._apply_delta.target_title** (assignment, L16277–L16277)
  - Signature: `target_title`
- **MisoraApp._apply_delta.target_sub** (assignment, L16278–L16278)
  - Signature: `target_sub`
- **MisoraApp._apply_delta.target_summary** (assignment, L16279–L16279)
  - Signature: `target_summary`
- **MisoraApp._apply_delta.target_file** (assignment, L16280–L16280)
  - Signature: `target_file`
- **MisoraApp._apply_delta.target_file** (assignment, L16292–L16292)
  - Signature: `target_file`
- **MisoraApp._apply_delta.prev_box_uids** (assignment, L16298–L16298)
  - Signature: `prev_box_uids`
- **MisoraApp._apply_delta.prev_jp_uids** (assignment, L16299–L16299)
  - Signature: `prev_jp_uids`
- **MisoraApp._apply_delta.target_recs** (assignment, L16300–L16300)
  - Signature: `target_recs`
- **MisoraApp._apply_delta.target_removed** (assignment, L16301–L16301)
  - Signature: `target_removed`
- **MisoraApp._apply_delta.new_box_uids** (assignment, L16308–L16308)
  - Signature: `new_box_uids`
- **MisoraApp._apply_delta.outgoing_uids** (assignment, L16309–L16309)
  - Signature: `outgoing_uids`
- **MisoraApp._apply_delta.target_p** (assignment, L16316–L16316)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16318–L16318)
  - Signature: `open_k`
- **MisoraApp._apply_delta.target_box_idx** (assignment, L16324–L16324)
  - Signature: `target_box_idx`
- **MisoraApp._apply_delta.target_is_box0** (assignment, L16329–L16329)
  - Signature: `target_is_box0`
- **MisoraApp._apply_delta.target_snap** (assignment, L16335–L16335)
  - Signature: `target_snap`
- **MisoraApp._apply_delta.target_file** (assignment, L16336–L16336)
  - Signature: `target_file`
- **MisoraApp._apply_delta.old_uid** (assignment, L16341–L16341)
  - Signature: `old_uid`
- **MisoraApp._apply_delta.new_uid** (assignment, L16343–L16343)
  - Signature: `new_uid`
- **MisoraApp._apply_delta.target_p** (assignment, L16344–L16344)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16345–L16345)
  - Signature: `open_k`
- **MisoraApp._apply_delta.open_k** (assignment, L16347–L16347)
  - Signature: `open_k`
- **MisoraApp._apply_delta.jp_val** (assignment, L16349–L16349)
  - Signature: `jp_val`
- **MisoraApp._apply_delta.target_file** (assignment, L16374–L16374)
  - Signature: `target_file`
- **MisoraApp._apply_delta.is_insert** (assignment, L16379–L16379)
  - Signature: `is_insert`
- **MisoraApp._apply_delta.indices** (assignment, L16380–L16380)
  - Signature: `indices`
- **MisoraApp._apply_delta.delta_jp_keys** (assignment, L16381–L16381)
  - Signature: `delta_jp_keys`
- **MisoraApp._apply_delta.iter_pairs** (assignment, L16388–L16388)
  - Signature: `iter_pairs`
- **MisoraApp._apply_delta.iter_pairs** (assignment, L16391–L16391)
  - Signature: `iter_pairs`
- **MisoraApp._apply_delta.inserted_box** (assignment, L16394–L16394)
  - Signature: `inserted_box`
- **MisoraApp._apply_delta.new_uid** (assignment, L16395–L16395)
  - Signature: `new_uid`
- **MisoraApp._apply_delta.jp_val** (assignment, L16396–L16400)
  - Signature: `jp_val`
- **MisoraApp._apply_delta.delete_indices** (assignment, L16409–L16409)
  - Signature: `delete_indices`
- **MisoraApp._apply_delta.delete_indices** (assignment, L16411–L16411)
  - Signature: `delete_indices`
- **MisoraApp._apply_delta.deleted_uids** (assignment, L16412–L16416)
  - Signature: `deleted_uids`
- **MisoraApp._apply_delta.target_box** (assignment, L16427–L16427)
  - Signature: `target_box`
- **MisoraApp._apply_delta.target_p** (assignment, L16429–L16429)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16431–L16431)
  - Signature: `open_k`
- **MisoraApp._apply_delta.target_tx** (assignment, L16444–L16444)
  - Signature: `target_tx`
- **MisoraApp._apply_delta.target_file** (assignment, L16445–L16445)
  - Signature: `target_file`
- **MisoraApp._apply_delta.target_p** (assignment, L16449–L16449)
  - Signature: `target_p`
- **MisoraApp._apply_delta.open_k** (assignment, L16451–L16451)
  - Signature: `open_k`
- **MisoraApp._apply_delta.applied_files** (assignment, L16458–L16458)
  - Signature: `applied_files`
- **MisoraApp._apply_delta.active_k** (assignment, L16459–L16459)
  - Signature: `active_k`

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
- Previous: `MisoraApp.on_redo.msg` (L15991–L15991)
- Next: `MisoraApp._reset_editor_to_empty_state` (L16798–L16835)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 15983–16006
```text
                    return
                applied_count += 1
        except Exception as exc:
            self._restore_failed_undo_op(cur_fp, op, was_undo=False)
            self._update_views()
            self._sync_clean_view_to_current_box()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            msg = f"Redo failed ({op.label}): {exc}"
            if hasattr(self, "set_status"):
                self.set_status(msg, is_error=True)
            elif getattr(self, "lbl_status", None) is not None:
                self.lbl_status.config(text=msg)
            if getattr(self, "logger", None):
                self.logger.error("Edit", msg)
            return
        self._update_views()
        self._sync_clean_view_to_current_box()
        self._evaluate_checkpoints_for_op(op)
        self._dirty_state_changed()
        self._sync_edit_menu_states()
        self.lbl_status.config(text=f"Redid: {op.label}")
        self.logger.info("Edit", f"Redid operation: {op.label}")

```
### After — source lines 16798–16821
```text
    def _reset_editor_to_empty_state(self) -> None:
        """Reset active editor state cleanly when no open tab can be activated (MAP-014/039)."""
        self._current_project_path = None
        self.current_file_path = None
        self.current_doc = None
        self.current_unity_env = None
        self.current_text_obj = None
        self.is_bundle_file = False
        self.is_dirty = False
        self._plain_text_content = ""
        self._locked_boxes = set()
        self._locked_box_uids = set()
        self._modified_boxes = set()
        self._modified_box_uids = set()
        self._original_box_texts = {}
        self._original_jp_by_uid = {}
        if hasattr(self, "_selected_boxes") and isinstance(self._selected_boxes, set):
            self._selected_boxes.clear()
        if hasattr(self, "_clear_hidden_box0_widgets"):
            self._clear_hidden_box0_widgets()
        if hasattr(self, "_reset_speaker_pin"):
            self._reset_speaker_pin(notify=False)
        self._as_highlighted_idx = None
        if hasattr(self, "_clear_card_registry"):
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
