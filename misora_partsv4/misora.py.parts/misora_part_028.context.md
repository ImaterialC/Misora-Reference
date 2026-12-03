# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `28` — original lines `13185:1` to `13703:3`
- Original byte range: `[ 615593, 640310 )`
- Exact source file: `misora_part_028_L13185-L13703.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6596` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._build_xuat_batch_targets`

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
### `MisoraApp._build_xuat_batch_targets` (function, L13185–L13258)
```text
    def _build_xuat_batch_targets(
        self,
        doc: Any,
        boxes_or_indices: Iterable[Any],
        orig_jp_map: Dict[int, str],
    ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:
        """Resolve modified boxes/indices to deterministic BatchSyncTargets and caller metadata."""
        targets: List[BatchSyncTarget] = []
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._build_xuat_batch_targets** (function, L13185–L13258)
  - Signature: `def _build_xuat_batch_targets(          self,          doc: Any,          boxes_or_indices: Iterable[Any],          orig_jp_map: Dict[int, str],      ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._sync_modified_boxes_to_xuat`
  - `self`/`cls` attributes referenced: `_original_box_texts`, `sync_manager`
- **MisoraApp._build_xuat_batch_targets.targets** (assignment, L13192–L13192)
  - Signature: `targets`
- **MisoraApp._build_xuat_batch_targets.meta** (assignment, L13193–L13201)
  - Signature: `meta`
- **MisoraApp._build_xuat_batch_targets.ineligible_tokens** (assignment, L13202–L13202)
  - Signature: `ineligible_tokens`
- **MisoraApp._build_xuat_batch_targets.boxes** (assignment, L13203–L13203)
  - Signature: `boxes`
- **MisoraApp._build_xuat_batch_targets.b_idx** (assignment, L13206–L13206)
  - Signature: `b_idx`
- **MisoraApp._build_xuat_batch_targets.box_obj** (assignment, L13211–L13211)
  - Signature: `box_obj`
- **MisoraApp._build_xuat_batch_targets.box_obj** (assignment, L13213–L13213)
  - Signature: `box_obj`
- **MisoraApp._build_xuat_batch_targets.b_idx** (assignment, L13216–L13216)
  - Signature: `b_idx`
- **MisoraApp._build_xuat_batch_targets.b_uid** (assignment, L13218–L13218)
  - Signature: `b_uid`
- **MisoraApp._build_xuat_batch_targets.orig_key** (assignment, L13224–L13224)
  - Signature: `orig_key`
- **MisoraApp._build_xuat_batch_targets.orig_key** (assignment, L13227–L13227)
  - Signature: `orig_key`
- **MisoraApp._build_xuat_batch_targets.orig_key** (assignment, L13229–L13229)
  - Signature: `orig_key`
- **MisoraApp._build_xuat_batch_targets.token** (assignment, L13239–L13239)
  - Signature: `token`
- **MisoraApp._build_xuat_batch_targets.norm_exact** (assignment, L13244–L13244)
  - Signature: `norm_exact`
- **MisoraApp._build_xuat_batch_targets.norm_stripped** (assignment, L13245–L13245)
  - Signature: `norm_stripped`
- **MisoraApp._clearable_xuat_sets** (function, L13260–L13280)
  - Signature: `@staticmethod      def _clearable_xuat_sets(result: BatchSyncResult, meta: Dict[str, Any], extra_uids: Optional[Set[int]] = None) -> Tuple[Set[int], Set[int], Set[str]]:`
  - Calls: `clearable_indices.update`, `get`, `items`, `set`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._clearable_xuat_sets.clearable_tokens** (assignment, L13263–L13263)
  - Signature: `clearable_tokens`
- **MisoraApp._clearable_xuat_sets.failed_tokens** (assignment, L13264–L13268)
  - Signature: `failed_tokens`
- **MisoraApp._clearable_xuat_sets.clearable_uids** (assignment, L13269–L13272)
  - Signature: `clearable_uids`
- **MisoraApp._clearable_xuat_sets.clearable_indices** (assignment, L13274–L13274)
  - Signature: `clearable_indices`
- **MisoraApp._sync_modified_boxes_to_xuat** (function, L13282–L13370)
  - Signature: `def _sync_modified_boxes_to_xuat(          self,          doc: Any,          boxes_or_indices: Iterable[Any],          orig_jp_map: Dict[int, str],          backup_dir: Optional[Path] = None,      ) -> Tuple[BatchSyncResult, Dict[str, Any]]:`
  - Calls: `MisoraApp._build_xuat_batch_targets`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_build_xuat_batch_targets`, `logger`, `sync_manager`, `var_sync_xuat`, `xuat_search_roots`
- **MisoraApp._sync_modified_boxes_to_xuat.ineligible_count** (assignment, L13295–L13295)
  - Signature: `ineligible_count`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch** (function, L13307–L13330)
  - Signature: `def _prompt_c1_batch(conflicts: List[BatchConflictItem]) -> bool:`
  - Calls: `bool`, `join`, `len`, `messagebox.askyesno`, `preview_lines.append`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.c** (assignment, L13309–L13309)
  - Signature: `c`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.files_str** (assignment, L13310–L13310)
  - Signature: `files_str`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.prompt_msg** (assignment, L13311–L13317)
  - Signature: `prompt_msg`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.preview_lines** (assignment, L13319–L13322)
  - Signature: `preview_lines`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.prompt_msg** (assignment, L13325–L13329)
  - Signature: `prompt_msg`
- **MisoraApp._sync_modified_boxes_to_xuat.result** (assignment, L13332–L13341)
  - Signature: `result`
- **MisoraApp._sync_modified_boxes_to_xuat.ineligible_suffix** (assignment, L13364–L13364)
  - Signature: `ineligible_suffix`
- **MisoraApp._box_structural_signature** (function, L13375–L13391)
  - Signature: `@staticmethod      def _box_structural_signature(          box: Any,          text_override: Optional[str] = None,      ) -> Tuple[str, str, int, str, Tuple[int, ...]]:`
  - Calls: `getattr`, `int`, `len`, `str`, `tuple`
  - Called by: `MisoraApp._build_doc_structural_signatures`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.on_replace_all`
- **MisoraApp._box_structural_signature.kind** (assignment, L13381–L13381)
  - Signature: `kind`
- **MisoraApp._box_structural_signature.speaker** (assignment, L13382–L13382)
  - Signature: `speaker`
- **MisoraApp._box_structural_signature.segs** (assignment, L13383–L13383)
  - Signature: `segs`
- **MisoraApp._box_structural_signature.seg_count** (assignment, L13384–L13384)
  - Signature: `seg_count`
- **MisoraApp._box_structural_signature.text_val** (assignment, L13385–L13385)
  - Signature: `text_val`
- **MisoraApp._box_structural_signature.cmd_ids** (assignment, L13386–L13390)
  - Signature: `cmd_ids`
- **MisoraApp._build_doc_structural_signatures** (function, L13393–L13406)
  - Signature: `@classmethod      def _build_doc_structural_signatures(          cls,          doc: Any,          text_overrides: Optional[Dict[int, str]] = None,      ) -> List[Tuple[str, str, int, str, Tuple[int, ...]]]:`
  - Calls: `MisoraApp._box_structural_signature`
  - Called by: `MisoraApp._snapshot_and_remap_doc_metadata`
  - `self`/`cls` attributes referenced: `_box_structural_signature`
- **MisoraApp._build_doc_structural_signatures.overrides** (assignment, L13402–L13402)
  - Signature: `overrides`
- **MisoraApp._snapshot_and_remap_doc_metadata** (function, L13408–L13516)
  - Signature: `def _snapshot_and_remap_doc_metadata(          self,          old_doc: Any,          old_entry: Optional[Dict[str, Any]],          new_doc: Any,          expected_doc: Optional[Any] = None,          allow_unlocked_mismatch: bool = False,      ) -> Tuple[bool, Set[int], Dict[int, str], Set[...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._build_doc_structural_signatures`, `_get_box_uid`, `get_document_stable_locks`, `restore_stable_locks`
  - Called by: `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_replace_all`
  - `self`/`cls` attributes referenced: `_box_structural_signature`, `_build_doc_structural_signatures`
- **MisoraApp._snapshot_and_remap_doc_metadata.entry** (assignment, L13424–L13424)
  - Signature: `entry`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_locked_uids** (assignment, L13425–L13425)
  - Signature: `old_locked_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_jp_by_uid** (assignment, L13426–L13426)
  - Signature: `old_jp_by_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_modified_uids** (assignment, L13427–L13427)
  - Signature: `old_modified_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_boxes** (assignment, L13429–L13429)
  - Signature: `new_boxes`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp** (assignment, L13431–L13435)
  - Signature: `new_jp`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_boxes** (assignment, L13438–L13438)
  - Signature: `old_boxes`
- **MisoraApp._snapshot_and_remap_doc_metadata.ref_doc** (assignment, L13439–L13439)
  - Signature: `ref_doc`
- **MisoraApp._snapshot_and_remap_doc_metadata.ref_boxes** (assignment, L13440–L13440)
  - Signature: `ref_boxes`
- **MisoraApp._snapshot_and_remap_doc_metadata.stable_locks** (assignment, L13442–L13442)
  - Signature: `stable_locks`
- **MisoraApp._snapshot_and_remap_doc_metadata.ref_sigs** (assignment, L13451–L13451)
  - Signature: `ref_sigs`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_sigs** (assignment, L13452–L13452)
  - Signature: `new_sigs`
- **MisoraApp._snapshot_and_remap_doc_metadata.reason** (assignment, L13457–L13457)
  - Signature: `reason`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_sigs** (assignment, L13459–L13459)
  - Signature: `old_sigs`
- **MisoraApp._snapshot_and_remap_doc_metadata.locked_ambiguous** (assignment, L13460–L13464)
  - Signature: `locked_ambiguous`
- **MisoraApp._snapshot_and_remap_doc_metadata.reason** (assignment, L13465–L13469)
  - Signature: `reason`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp** (assignment, L13471–L13475)
  - Signature: `new_jp`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp** (assignment, L13479–L13483)
  - Signature: `new_jp`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_uid** (assignment, L13487–L13487)
  - Signature: `old_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_locked_uids** (assignment, L13492–L13492)
  - Signature: `new_locked_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp_by_uid** (assignment, L13493–L13493)
  - Signature: `new_jp_by_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_modified_uids** (assignment, L13494–L13494)
  - Signature: `new_modified_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_uid** (assignment, L13497–L13497)
  - Signature: `new_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_box** (assignment, L13500–L13500)
  - Signature: `old_box`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_uid** (assignment, L13501–L13501)
  - Signature: `old_uid`
- **MisoraApp._reload_diverged_entry_from_disk** (function, L13518–L13636)
  - Signature: `def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_opened_files_list`, `_get_box_uid`
  - Called by: `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`
  - `self`/`cls` attributes referenced: `_extract_or_compute_bundle_fingerprint`, `_norm_meta_path_key`, `_original_metadata_by_path`, `_prune_document_caches`, `_record_saved_checkpoint`, `_refresh_opened_files_list`, `logger`
- **MisoraApp._reload_diverged_entry_from_disk.new_env** (assignment, L13520–L13520)
  - Signature: `new_env`
- **MisoraApp._reload_diverged_entry_from_disk.old_doc** (assignment, L13522–L13522)
  - Signature: `old_doc`
- **MisoraApp._reload_diverged_entry_from_disk.old_env** (assignment, L13523–L13523)
  - Signature: `old_env`
- **MisoraApp._reload_diverged_entry_from_disk.old_jp** (assignment, L13524–L13524)
  - Signature: `old_jp`
- **MisoraApp._reload_diverged_entry_from_disk.old_uids** (assignment, L13525–L13525)
  - Signature: `old_uids`
- **MisoraApp._reload_diverged_entry_from_disk.sync_mgr** (assignment, L13526–L13526)
  - Signature: `sync_mgr`
- **MisoraApp._reload_diverged_entry_from_disk.new_fp** (assignment, L13530–L13530)
  - Signature: `new_fp`
- **MisoraApp._reload_diverged_entry_from_disk.new_jp** (assignment, L13531–L13535)
  - Signature: `new_jp`
- **MisoraApp._reload_diverged_entry_from_disk.meta_key** (assignment, L13549–L13549)
  - Signature: `meta_key`
- **MisoraApp._reload_diverged_entry_from_disk.decoded** (assignment, L13571–L13571)
  - Signature: `decoded`
- **MisoraApp._reload_diverged_entry_from_disk.v2_doc** (assignment, L13572–L13572)
  - Signature: `v2_doc`
- **MisoraApp._reload_diverged_entry_from_disk.new_jp** (assignment, L13574–L13578)
  - Signature: `new_jp`
- **MisoraApp._reload_diverged_entry_from_disk.new_jp** (assignment, L13586–L13586)
  - Signature: `new_jp`
- **MisoraApp._reload_diverged_entry_from_disk.meta_key** (assignment, L13595–L13595)
  - Signature: `meta_key`
- **MisoraApp._prompt_external_bundle_conflict** (function, L13638–L13702)
  - Signature: `def _prompt_external_bundle_conflict(          self,          file_path: Path,          entry: Optional[Dict[str, Any]],          is_active: bool,          is_missing: bool = False,      ) -> bool:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp.open_file`
  - Called by: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._save_document_entry`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_find_open_doc_key`, `_reload_diverged_entry_from_disk`, `is_dirty`, `logger`, `open_documents`, `open_file`
- **MisoraApp._prompt_external_bundle_conflict.title** (assignment, L13651–L13651)
  - Signature: `title`
- **MisoraApp._prompt_external_bundle_conflict.prompt_msg** (assignment, L13652–L13657)
  - Signature: `prompt_msg`
- **MisoraApp._prompt_external_bundle_conflict.title** (assignment, L13659–L13659)
  - Signature: `title`
- **MisoraApp._prompt_external_bundle_conflict.prompt_msg** (assignment, L13660–L13665)
  - Signature: `prompt_msg`
- **MisoraApp._prompt_external_bundle_conflict.ans** (assignment, L13666–L13672)
  - Signature: `ans`
- **MisoraApp._prompt_external_bundle_conflict.err_msg** (assignment, L13682–L13685)
  - Signature: `err_msg`
- **MisoraApp._prompt_external_bundle_conflict.old_doc** (assignment, L13691–L13691)
  - Signature: `old_doc`
- **MisoraApp._prompt_external_bundle_conflict.reloaded** (assignment, L13692–L13692)
  - Signature: `reloaded`
- **MisoraApp._prompt_external_bundle_conflict.matched_k** (assignment, L13694–L13694)
  - Signature: `matched_k`
- **MisoraApp._prompt_external_bundle_conflict.reloaded_entry** (assignment, L13696–L13696)
  - Signature: `reloaded_entry`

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
- Previous: `MisoraApp.on_insert_playername` (L13182–L13183)
- Next: `MisoraApp._check_external_bundle_conflict_before_save` (L13704–L13763)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 13161–13184
```text
            x0_cont = 33
            try:
                vis_cards = getattr(self, "_as_visible_cards", {})
                first_txt = next(
                    (c.txt_body for c in vis_cards.values() if c and c.winfo_exists() and c.txt_body.winfo_ismapped()),
                    None,
                )
                if first_txt is not None and self.ruler_cont.winfo_ismapped():
                    x0_cont = (
                        (first_txt.winfo_rootx() - self.ruler_cont.winfo_rootx())
                        + int(first_txt.cget("bd") or 1)
                        + int(first_txt.cget("padx") or 8)
                    )
            except Exception:
                pass
            self._draw_single_pixel_ruler(self.ruler_cont, max(0, x0_cont))

    def on_revert_box(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    def on_insert_playername(self) -> None:
        self.apply_ngui_wrapper("{playername}", "")

```
### After — source lines 13704–13727
```text
    def _check_external_bundle_conflict_before_save(
        self,
        file_path: Path,
        entry: Optional[Dict[str, Any]],
        is_active: bool,
    ) -> Tuple[bool, Optional[str]]:
        """Run Layer 1 DEC-18 external modification preflight for .unity3d bundles.

        Returns (proceed_with_save, expected_source_sha256).
        """
        stored = entry.get("source_fingerprint") if isinstance(entry, dict) else None
        if not isinstance(stored, FileFingerprint):
            return True, None

        try:
            st = file_path.stat()
        except FileNotFoundError:
            overwrite = self._prompt_external_bundle_conflict(
                file_path, entry, is_active=is_active, is_missing=True
            )
            return (True, None) if overwrite else (False, None)
        except OSError as exc:
            if getattr(self, "logger", None):
                self.logger.error("File I/O", f"Failed inspecting bundle '{file_path}': {exc}")
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
