# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `20` — original lines `13783:1` to `14455:3`
- Original byte range: `[ 643287, 678531 )`
- Exact source file: `misora_part_020_L13783-L14455.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9034` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_save`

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
### `MisoraApp.on_save` (function, L13783–L13995)
```text
    def on_save(self) -> bool:
        """Repack and save the active file in-place, with optional XUAT dictionary sync.

        Returns True on successful primary save, False on failure or no active file (S2).
        Secondary XUAT failure logs a warning, retains _modified_boxes, and returns True.
        """
        if not self.current_file_path:
            messagebox.showinfo("Nothing to Save", "No active file is open.")
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_save** (function, L13783–L13995)
  - Signature: `def on_save(self) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._sync_continuous_box_from_widget`, `MisoraApp._sync_modified_boxes_to_xuat`, `_get_box_uid`, `make_collision_resistant_backup_path`, `write_atomic_utf8`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._save_document_entry`
  - `self`/`cls` attributes referenced: `_check_external_bundle_conflict_before_save`, `_clearable_xuat_sets`, `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_get_backup_dir`, `_handle_stale_disk_diverged_before_save`, `_modified_box_uids`, `_modified_boxes`, `_on_box0_metadata_edited`, `_original_jp_by_uid`, `_plain_text_content`, `_prompt_external_bundle_conflict`, `_record_saved_checkpoint`, `_refresh_entry_source_fingerprint`, `_sync_continuous_box_from_widget`, `_sync_modified_boxes_to_xuat`, `current_box_idx`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_bundle_file`, `is_dirty`, `lbl_status`, `logger`, `open_documents`, `speaker_var`, `sync_manager`, `txt_continuous`, `txt_dialogue`, `undo_journal`, `var_continuous_view`, `var_preview_compiled`, `var_sync_xuat`, `xuat_search_roots`
- **MisoraApp.on_save.cur_p** (assignment, L13794–L13794)
  - Signature: `cur_p`
- **MisoraApp.on_save.matched_k** (assignment, L13795–L13795)
  - Signature: `matched_k`
- **MisoraApp.on_save.active_entry** (assignment, L13796–L13796)
  - Signature: `active_entry`
- **MisoraApp.on_save.bypass_dec18** (assignment, L13803–L13803)
  - Signature: `bypass_dec18`
- **MisoraApp.on_save.expected_bundle_sha256** (assignment, L13804–L13804)
  - Signature: `expected_bundle_sha256`
- **MisoraApp.on_save.backup_dir** (assignment, L13813–L13813)
  - Signature: `backup_dir`
- **MisoraApp.on_save.bak_path** (assignment, L13817–L13817)
  - Signature: `bak_path`
- **MisoraApp.on_save.content** (assignment, L13820–L13820)
  - Signature: `content`
- **MisoraApp.on_save.content** (assignment, L13823–L13823)
  - Signature: `content`
- **MisoraApp.on_save.doc_entry** (assignment, L13824–L13824)
  - Signature: `doc_entry`
- **MisoraApp.on_save.enc** (assignment, L13825–L13825)
  - Signature: `enc`
- **MisoraApp.on_save.has_bom** (assignment, L13826–L13826)
  - Signature: `has_bom`
- **MisoraApp.on_save.nl** (assignment, L13827–L13827)
  - Signature: `nl`
- **MisoraApp.on_save.box** (assignment, L13847–L13847)
  - Signature: `box`
- **MisoraApp.on_save.new_sp** (assignment, L13848–L13848)
  - Signature: `new_sp`
- **MisoraApp.on_save.box** (assignment, L13854–L13854)
  - Signature: `box`
- **MisoraApp.on_save.new_sp** (assignment, L13855–L13855)
  - Signature: `new_sp`
- **MisoraApp.on_save.box** (assignment, L13860–L13860)
  - Signature: `box`
- **MisoraApp.on_save.new_sp** (assignment, L13861–L13861)
  - Signature: `new_sp`
- **MisoraApp.on_save.new_tx** (assignment, L13862–L13862)
  - Signature: `new_tx`
- **MisoraApp.on_save.box** (assignment, L13866–L13866)
  - Signature: `box`
- **MisoraApp.on_save.b_uid** (assignment, L13867–L13867)
  - Signature: `b_uid`
- **MisoraApp.on_save.bak_path** (assignment, L13875–L13875)
  - Signature: `bak_path`
- **MisoraApp.on_save.written_size** (assignment, L13878–L13885)
  - Signature: `written_size`
- **MisoraApp.on_save.written_size** (assignment, L13893–L13900)
  - Signature: `written_size`
- **MisoraApp.on_save.bak_path** (assignment, L13914–L13914)
  - Signature: `bak_path`
- **MisoraApp.on_save.v2_text** (assignment, L13916–L13916)
  - Signature: `v2_text`
- **MisoraApp.on_save.doc_entry** (assignment, L13917–L13917)
  - Signature: `doc_entry`
- **MisoraApp.on_save.enc** (assignment, L13918–L13918)
  - Signature: `enc`
- **MisoraApp.on_save.has_bom** (assignment, L13919–L13919)
  - Signature: `has_bom`
- **MisoraApp.on_save.nl** (assignment, L13920–L13920)
  - Signature: `nl`
- **MisoraApp.on_save.boxes_to_sync** (assignment, L13941–L13941)
  - Signature: `boxes_to_sync`
- **MisoraApp.on_save.boxes_to_sync** (assignment, L13948–L13948)
  - Signature: `boxes_to_sync`
- **MisoraApp.on_save.boxes_to_sync** (assignment, L13950–L13950)
  - Signature: `boxes_to_sync`
- **MisoraApp.on_save.files_str** (assignment, L13958–L13958)
  - Signature: `files_str`
- **MisoraApp.on_save.ineligible_count** (assignment, L13965–L13965)
  - Signature: `ineligible_count`
- **MisoraApp.on_save.lbl** (assignment, L13966–L13966)
  - Signature: `lbl`
- **MisoraApp.on_save.cached_uids** (assignment, L13976–L13976)
  - Signature: `cached_uids`
- **MisoraApp._save_active_document_state** (function, L13997–L14035)
  - Signature: `def _save_active_document_state(self) -> None:`
  - Calls: `MisoraApp._norm_meta_path_key`, `_get_box_uid`
  - Called by: `MisoraApp.on_replace_all`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_locked_box_uids`, `_modified_box_uids`, `_norm_meta_path_key`, `_original_jp_by_uid`, `_original_metadata_by_path`, `current_doc`, `current_file_path`, `open_documents`
- **MisoraApp._save_active_document_state.cur_p** (assignment, L14001–L14001)
  - Signature: `cur_p`
- **MisoraApp._save_active_document_state.b_uid** (assignment, L14013–L14013)
  - Signature: `b_uid`
- **MisoraApp._save_active_document_state.b_uid** (assignment, L14018–L14018)
  - Signature: `b_uid`
- **MisoraApp._save_active_document_state.entry** (assignment, L14022–L14022)
  - Signature: `entry`
- **MisoraApp._save_active_document_state.meta_key** (assignment, L14030–L14030)
  - Signature: `meta_key`
- **MisoraApp._find_open_doc_key** (function, L14037–L14052)
  - Signature: `def _find_open_doc_key(self, path: Union[str, Path]) -> Optional[Path]:`
  - Calls: `Path`, `Path.resolve`, `hasattr`, `isinstance`, `os.path.normcase`, `self.open_documents.keys`, `str`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_card_paste_caret`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._save_document_entry`, `MisoraApp.close_file`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_save`, `MisoraApp.open_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `open_documents`
- **MisoraApp._find_open_doc_key.target_norm** (assignment, L14042–L14042)
  - Signature: `target_norm`
- **MisoraApp._find_open_doc_key.target_norm** (assignment, L14044–L14044)
  - Signature: `target_norm`
- **MisoraApp._find_open_doc_key.k_norm** (assignment, L14047–L14047)
  - Signature: `k_norm`
- **MisoraApp._find_open_doc_key.k_norm** (assignment, L14049–L14049)
  - Signature: `k_norm`
- **MisoraApp._save_document_entry** (function, L14054–L14185)
  - Signature: `def _save_document_entry(self, path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._sync_modified_boxes_to_xuat`, `MisoraApp.on_save`, `_get_box_uid`, `make_collision_resistant_backup_path`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_check_external_bundle_conflict_before_save`, `_clearable_xuat_sets`, `_find_open_doc_key`, `_get_backup_dir`, `_handle_stale_disk_diverged_before_save`, `_prompt_external_bundle_conflict`, `_record_saved_checkpoint`, `_refresh_entry_source_fingerprint`, `_refresh_opened_files_list`, `_sync_modified_boxes_to_xuat`, `current_file_path`, `logger`, `on_save`, `open_documents`, `undo_journal`, `var_sync_xuat`, `xuat_search_roots`
- **MisoraApp._save_document_entry.cur_p** (assignment, L14056–L14056)
  - Signature: `cur_p`
- **MisoraApp._save_document_entry.matched_k** (assignment, L14060–L14060)
  - Signature: `matched_k`
- **MisoraApp._save_document_entry.entry** (assignment, L14065–L14065)
  - Signature: `entry`
- **MisoraApp._save_document_entry.bypass_dec18** (assignment, L14072–L14072)
  - Signature: `bypass_dec18`
- **MisoraApp._save_document_entry.expected_bundle_sha256** (assignment, L14073–L14073)
  - Signature: `expected_bundle_sha256`
- **MisoraApp._save_document_entry.backup_dir** (assignment, L14081–L14081)
  - Signature: `backup_dir`
- **MisoraApp._save_document_entry.modified_uids** (assignment, L14082–L14082)
  - Signature: `modified_uids`
- **MisoraApp._save_document_entry.env** (assignment, L14086–L14086)
  - Signature: `env`
- **MisoraApp._save_document_entry.obj** (assignment, L14087–L14087)
  - Signature: `obj`
- **MisoraApp._save_document_entry.doc** (assignment, L14088–L14088)
  - Signature: `doc`
- **MisoraApp._save_document_entry.bak_path** (assignment, L14094–L14094)
  - Signature: `bak_path`
- **MisoraApp._save_document_entry.written_size** (assignment, L14097–L14104)
  - Signature: `written_size`
- **MisoraApp._save_document_entry.written_size** (assignment, L14112–L14119)
  - Signature: `written_size`
- **MisoraApp._save_document_entry.doc** (assignment, L14126–L14126)
  - Signature: `doc`
- **MisoraApp._save_document_entry.bak_path** (assignment, L14128–L14128)
  - Signature: `bak_path`
- **MisoraApp._save_document_entry.v2_text** (assignment, L14130–L14130)
  - Signature: `v2_text`
- **MisoraApp._save_document_entry.enc** (assignment, L14131–L14131)
  - Signature: `enc`
- **MisoraApp._save_document_entry.has_bom** (assignment, L14132–L14132)
  - Signature: `has_bom`
- **MisoraApp._save_document_entry.nl** (assignment, L14133–L14133)
  - Signature: `nl`
- **MisoraApp._save_document_entry.bak_path** (assignment, L14141–L14141)
  - Signature: `bak_path`
- **MisoraApp._save_document_entry.content** (assignment, L14143–L14143)
  - Signature: `content`
- **MisoraApp._save_document_entry.enc** (assignment, L14144–L14144)
  - Signature: `enc`
- **MisoraApp._save_document_entry.has_bom** (assignment, L14145–L14145)
  - Signature: `has_bom`
- **MisoraApp._save_document_entry.nl** (assignment, L14146–L14146)
  - Signature: `nl`
- **MisoraApp._save_document_entry.doc** (assignment, L14154–L14154)
  - Signature: `doc`
- **MisoraApp._save_document_entry.orig_by_uid** (assignment, L14155–L14155)
  - Signature: `orig_by_uid`
- **MisoraApp._save_document_entry.boxes_to_sync** (assignment, L14157–L14157)
  - Signature: `boxes_to_sync`
- **MisoraApp._save_document_entry.found_uids** (assignment, L14158–L14158)
  - Signature: `found_uids`
- **MisoraApp._save_document_entry.orphan_uids** (assignment, L14159–L14159)
  - Signature: `orphan_uids`
- **MisoraApp.on_reload** (function, L14187–L14189)
  - Signature: `def on_reload(self) -> None:`
  - Calls: `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `current_file_path`, `open_file`
- **MisoraApp.on_start_search** (function, L14194–L14338)
  - Signature: `def on_start_search(self) -> None:`
  - Calls: `MisoraApp._reset_search_results_state`, `MisoraApp._resolve_project_search_roots`, `MisoraApp._set_project_folder`, `MisoraApp._switch_dock_tab`
  - `self`/`cls` attributes referenced: `_is_searching`, `_process_search_queue`, `_progress_mgr`, `_reset_search_results_state`, `_resolve_project_search_roots`, `_run_background_search`, `_search_cancel_event`, `_search_poll_job`, `_search_seq`, `_search_thread`, `_set_project_folder`, `_switch_dock_tab`, `active_search_options`, `after`, `btn_cancel`, `btn_find`, `current_file_path`, `folder_path_var`, `lbl_results_title`, `logger`, `open_documents`, `scope_var`, `search_cancel_flag`, `search_var`, `selected_search_folder`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`, `winfo_exists`
- **MisoraApp.on_start_search.query** (assignment, L14198–L14198)
  - Signature: `query`
- **MisoraApp.on_start_search.flags** (assignment, L14205–L14205)
  - Signature: `flags`
- **MisoraApp.on_start_search.opts** (assignment, L14212–L14219)
  - Signature: `opts`
- **MisoraApp.on_start_search.scope** (assignment, L14222–L14222)
  - Signature: `scope`
- **MisoraApp.on_start_search.target_paths** (assignment, L14223–L14223)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.target_paths** (assignment, L14227–L14227)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.target_paths** (assignment, L14229–L14229)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.ent_val** (assignment, L14235–L14235)
  - Signature: `ent_val`
- **MisoraApp.on_start_search.target_paths** (assignment, L14239–L14239)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.fld** (assignment, L14241–L14241)
  - Signature: `fld`
- **MisoraApp.on_start_search.target_paths** (assignment, L14247–L14247)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.ent_val** (assignment, L14249–L14249)
  - Signature: `ent_val`
- **MisoraApp.on_start_search.active_proj** (assignment, L14252–L14252)
  - Signature: `active_proj`
- **MisoraApp.on_start_search.target_paths** (assignment, L14253–L14253)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.cancel_event** (assignment, L14260–L14260)
  - Signature: `cancel_event`
- **MisoraApp.on_start_search.current_seq** (assignment, L14264–L14264)
  - Signature: `current_seq`
- **MisoraApp.on_start_search.mem_docs** (assignment, L14270–L14270)
  - Signature: `mem_docs`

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
- Previous: `MisoraApp._handle_stale_disk_diverged_before_save.reloaded_entry` (L13773–L13773)
- Next: `MisoraApp._process_search_queue` (L14456–L14566)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 13759–13782
```text
            "Yes: Reload from Disk (discard stale in-memory state)\n"
            "No: Overwrite Disk with Stale Memory\n"
            "Cancel: Abort Save",
            default=messagebox.CANCEL,
            icon=messagebox.WARNING,
        )
        if ans is None:
            return False, False
        if ans:
            if is_active:
                old_doc = entry.get("doc")
                self.open_file(file_path, reload_from_disk=True)
                matched_k = self._find_open_doc_key(file_path)
                if matched_k and matched_k in self.open_documents:
                    reloaded_entry = self.open_documents[matched_k]
                    if reloaded_entry is not entry or reloaded_entry.get("doc") is not old_doc:
                        reloaded_entry["stale_disk_diverged"] = False
            else:
                self._reload_diverged_entry_from_disk(file_path, entry)
            return False, False

        entry["stale_disk_diverged"] = False
        return True, True

```
### After — source lines 14456–14479
```text
    def _process_search_queue(self) -> None:
        """Polls results from background worker thread and renders highlighted hits."""
        try:
            while True:
                msg = self.search_queue.get_nowait()
                kind = msg[0]

                # Drop stale search messages (BUG-22)
                seq = None
                if kind == "batch" and len(msg) >= 3:
                    seq = msg[2]
                elif kind == "progress" and len(msg) >= 5:
                    seq = msg[4]
                elif kind == "finished" and len(msg) >= 4:
                    seq = msg[3]

                if seq is not None and hasattr(self, "_search_seq") and seq != self._search_seq:
                    continue

                if kind == "progress":
                    _, cur, tot, fname, *_ = msg
                    if tot > 0 and hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
                        self._progress_mgr.update("search", seq or getattr(self, "_search_seq", 0), cur / tot, f"Searching ({cur}/{tot}): {fname}")

```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
