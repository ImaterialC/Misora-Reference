# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `41` — original lines `19472:1` to `20000:3`
- Original byte range: `[ 930213, 956536 )`
- Exact source file: `misora_part_041_L19472-L20000.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6625` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._show_paste_preview_and_apply`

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
### `MisoraApp._show_paste_preview_and_apply` (function, L19472–L19818)
```text
    def _show_paste_preview_and_apply(
        self,
        script_text: str,
        source_label: str = "Script Paste",
        confirm: bool = True,
        auto_word_wrap: bool = False,
    ) -> bool:
        """Unified method to parse, preview, and atomically apply script content to the open document (Phase 4 / Phase 5)."""
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._show_paste_preview_and_apply** (function, L19472–L19818)
  - Signature: `def _show_paste_preview_and_apply(          self,          script_text: str,          source_label: str = "Script Paste",          confirm: bool = True,          auto_word_wrap: bool = False,      ) -> bool:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp.on_import_script`, `MisoraApp.on_paste_cross_box`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_dirty_state_changed`, `_get_word_wrap_params`, `_mark_document_dirty`, `_measure_dialogue_metrics`, `_modified_box_uids`, `_modified_boxes`, `_resync_box_indices_from_uids`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `set_status`, `show_toast`, `undo_journal`, `wait_window`
- **MisoraApp._show_paste_preview_and_apply.result** (assignment, L19488–L19488)
  - Signature: `result`
- **MisoraApp._show_paste_preview_and_apply.old_meta** (assignment, L19493–L19493)
  - Signature: `old_meta`
- **MisoraApp._show_paste_preview_and_apply.saved_records** (assignment, L19494–L19494)
  - Signature: `saved_records`
- **MisoraApp._show_paste_preview_and_apply.saved_removed** (assignment, L19495–L19495)
  - Signature: `saved_removed`
- **MisoraApp._show_paste_preview_and_apply.batch_start_len** (assignment, L19498–L19498)
  - Signature: `batch_start_len`
- **MisoraApp._show_paste_preview_and_apply.post_meta** (assignment, L19505–L19505)
  - Signature: `post_meta`
- **MisoraApp._show_paste_preview_and_apply.total_boxes** (assignment, L19546–L19546)
  - Signature: `total_boxes`
- **MisoraApp._show_paste_preview_and_apply.targets** (assignment, L19548–L19548)
  - Signature: `targets`
- **MisoraApp._show_paste_preview_and_apply.count** (assignment, L19553–L19553)
  - Signature: `count`
- **MisoraApp._show_paste_preview_and_apply.start_idx** (assignment, L19554–L19554)
  - Signature: `start_idx`
- **MisoraApp._show_paste_preview_and_apply.start_idx** (assignment, L19556–L19556)
  - Signature: `start_idx`
- **MisoraApp._show_paste_preview_and_apply.start_idx** (assignment, L19558–L19558)
  - Signature: `start_idx`
- **MisoraApp._show_paste_preview_and_apply.count** (assignment, L19559–L19559)
  - Signature: `count`
- **MisoraApp._show_paste_preview_and_apply.targets** (assignment, L19563–L19563)
  - Signature: `targets`
- **MisoraApp._show_paste_preview_and_apply.apply_speakers** (assignment, L19565–L19569)
  - Signature: `apply_speakers`
- **MisoraApp._show_paste_preview_and_apply.apply_meta** (assignment, L19570–L19570)
  - Signature: `apply_meta`
- **MisoraApp._show_paste_preview_and_apply.wrap_enabled** (assignment, L19571–L19571)
  - Signature: `wrap_enabled`
- **MisoraApp._show_paste_preview_and_apply.preview_lines** (assignment, L19576–L19576)
  - Signature: `preview_lines`
- **MisoraApp._show_paste_preview_and_apply.target_box_num** (assignment, L19579–L19579)
  - Signature: `target_box_num`
- **MisoraApp._show_paste_preview_and_apply.snippet** (assignment, L19580–L19580)
  - Signature: `snippet`
- **MisoraApp._show_paste_preview_and_apply.target_desc** (assignment, L19585–L19585)
  - Signature: `target_desc`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19586–L19591)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19593–L19597)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19599–L19599)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19600–L19600)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.dlg** (assignment, L19604–L19604)
  - Signature: `dlg`
- **MisoraApp._show_paste_preview_and_apply.apply_speakers** (assignment, L19608–L19608)
  - Signature: `apply_speakers`
- **MisoraApp._show_paste_preview_and_apply.apply_meta** (assignment, L19609–L19609)
  - Signature: `apply_meta`
- **MisoraApp._show_paste_preview_and_apply.wrap_enabled** (assignment, L19610–L19610)
  - Signature: `wrap_enabled`
- **MisoraApp._show_paste_preview_and_apply.locked_set** (assignment, L19614–L19616)
  - Signature: `locked_set`
- **MisoraApp._show_paste_preview_and_apply.skipped_locked** (assignment, L19617–L19617)
  - Signature: `skipped_locked`
- **MisoraApp._show_paste_preview_and_apply.still_over_3** (assignment, L19618–L19618)
  - Signature: `still_over_3`
- **MisoraApp._show_paste_preview_and_apply.effective_result** (assignment, L19620–L19620)
  - Signature: `effective_result`
- **MisoraApp._show_paste_preview_and_apply.effective_targets** (assignment, L19621–L19621)
  - Signature: `effective_targets`
- **MisoraApp._show_paste_preview_and_apply.wrapped_blocks** (assignment, L19624–L19624)
  - Signature: `wrapped_blocks`
- **MisoraApp._show_paste_preview_and_apply.w_res** (assignment, L19626–L19626)
  - Signature: `w_res`
- **MisoraApp._show_paste_preview_and_apply.effective_result** (assignment, L19636–L19642)
  - Signature: `effective_result`
- **MisoraApp._show_paste_preview_and_apply.effective_targets** (assignment, L19644–L19646)
  - Signature: `effective_targets`
- **MisoraApp._show_paste_preview_and_apply.effective_targets** (assignment, L19648–L19648)
  - Signature: `effective_targets`
- **MisoraApp._show_paste_preview_and_apply.old_meta** (assignment, L19650–L19650)
  - Signature: `old_meta`
- **MisoraApp._show_paste_preview_and_apply.pre_box_count** (assignment, L19651–L19651)
  - Signature: `pre_box_count`
- **MisoraApp._show_paste_preview_and_apply.saved_records** (assignment, L19652–L19652)
  - Signature: `saved_records`
- **MisoraApp._show_paste_preview_and_apply.saved_removed** (assignment, L19653–L19653)
  - Signature: `saved_removed`
- **MisoraApp._show_paste_preview_and_apply.saved_locked_uids** (assignment, L19654–L19654)
  - Signature: `saved_locked_uids`
- **MisoraApp._show_paste_preview_and_apply.saved_jp_by_uid** (assignment, L19655–L19655)
  - Signature: `saved_jp_by_uid`
- **MisoraApp._show_paste_preview_and_apply.saved_box_idx** (assignment, L19656–L19656)
  - Signature: `saved_box_idx`
- **MisoraApp._show_paste_preview_and_apply.saved_is_box0** (assignment, L19657–L19657)
  - Signature: `saved_is_box0`
- **MisoraApp._show_paste_preview_and_apply.new_box_idx** (assignment, L19658–L19658)
  - Signature: `new_box_idx`
- **MisoraApp._show_paste_preview_and_apply.target_snapshots** (assignment, L19660–L19660)
  - Signature: `target_snapshots`
- **MisoraApp._show_paste_preview_and_apply.skipped_locked** (assignment, L19663–L19663)
  - Signature: `skipped_locked`
- **MisoraApp._show_paste_preview_and_apply.old_box** (assignment, L19665–L19665)
  - Signature: `old_box`
- **MisoraApp._show_paste_preview_and_apply.old_uid** (assignment, L19666–L19666)
  - Signature: `old_uid`
- **MisoraApp._show_paste_preview_and_apply.old_seg_texts** (assignment, L19667–L19667)
  - Signature: `old_seg_texts`
- **MisoraApp._show_paste_preview_and_apply.still_over_3** (assignment, L19669–L19669)
  - Signature: `still_over_3`
- **MisoraApp._show_paste_preview_and_apply.batch_start_len** (assignment, L19676–L19676)
  - Signature: `batch_start_len`
- **MisoraApp._show_paste_preview_and_apply.applied_count** (assignment, L19677–L19677)
  - Signature: `applied_count`
- **MisoraApp._show_paste_preview_and_apply.meta_applied** (assignment, L19678–L19678)
  - Signature: `meta_applied`
- **MisoraApp._show_paste_preview_and_apply.has_changes** (assignment, L19679–L19679)
  - Signature: `has_changes`
- **MisoraApp._show_paste_preview_and_apply.applied_count** (assignment, L19681–L19690)
  - Signature: `applied_count`
- **MisoraApp._show_paste_preview_and_apply.post_meta** (assignment, L19692–L19692)
  - Signature: `post_meta`
- **MisoraApp._show_paste_preview_and_apply.meta_applied** (assignment, L19693–L19693)
  - Signature: `meta_applied`
- **MisoraApp._show_paste_preview_and_apply.resolved_targets** (assignment, L19695–L19695)
  - Signature: `resolved_targets`
- **MisoraApp._show_paste_preview_and_apply.merged** (assignment, L19696–L19696)
  - Signature: `merged`
- **MisoraApp._show_paste_preview_and_apply.updated_idx** (assignment, L19698–L19698)
  - Signature: `updated_idx`
- **MisoraApp._show_paste_preview_and_apply.updated_box** (assignment, L19699–L19699)
  - Signature: `updated_box`
- **MisoraApp._show_paste_preview_and_apply.updated_idx** (assignment, L19703–L19703)
  - Signature: `updated_idx`
- **MisoraApp._show_paste_preview_and_apply.updated_box** (assignment, L19704–L19704)
  - Signature: `updated_box`
- **MisoraApp._show_paste_preview_and_apply.updated_idx** (assignment, L19707–L19707)
  - Signature: `updated_idx`
- **MisoraApp._show_paste_preview_and_apply.updated_box** (assignment, L19708–L19708)
  - Signature: `updated_box`
- **MisoraApp._show_paste_preview_and_apply.merged** (assignment, L19710–L19710)
  - Signature: `merged`
- **MisoraApp._show_paste_preview_and_apply.pending_deltas** (assignment, L19714–L19714)
  - Signature: `pending_deltas`
- **MisoraApp._show_paste_preview_and_apply.mutated_box_uids** (assignment, L19715–L19715)
  - Signature: `mutated_box_uids`
- **MisoraApp._show_paste_preview_and_apply.new_box_idx** (assignment, L19717–L19717)
  - Signature: `new_box_idx`
- **MisoraApp._show_paste_preview_and_apply.new_sp** (assignment, L19756–L19756)
  - Signature: `new_sp`
- **MisoraApp._show_paste_preview_and_apply.new_tx** (assignment, L19757–L19757)
  - Signature: `new_tx`
- **MisoraApp._show_paste_preview_and_apply.new_seg_texts** (assignment, L19758–L19758)
  - Signature: `new_seg_texts`
- **MisoraApp._show_paste_preview_and_apply.has_changes** (assignment, L19780–L19780)
  - Signature: `has_changes`
- **MisoraApp._show_paste_preview_and_apply.msg** (assignment, L19811–L19811)
  - Signature: `msg`
- **MisoraApp._show_paste_preview_and_apply.msg** (assignment, L19813–L19813)
  - Signature: `msg`
- **MisoraApp._show_paste_preview_and_apply.msg** (assignment, L19815–L19815)
  - Signature: `msg`
- **MisoraApp.on_paste_cross_box** (function, L19820–L19832)
  - Signature: `def on_paste_cross_box(self, confirm: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.safe_clipboard_get`
  - Called by: `MisoraApp._handle_editor_csif_paste`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_show_paste_preview_and_apply`, `current_doc`, `safe_clipboard_get`
- **MisoraApp.on_paste_cross_box.clip** (assignment, L19827–L19827)
  - Signature: `clip`
- **MisoraApp.on_import_script** (function, L19834–L19875)
  - Signature: `def on_import_script(self, file_path: Optional[Union[str, Path]] = None, confirm: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._show_paste_preview_and_apply`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_show_paste_preview_and_apply`, `current_doc`, `logger`
- **MisoraApp.on_import_script.file_types** (assignment, L19842–L19847)
  - Signature: `file_types`
- **MisoraApp.on_import_script.selected** (assignment, L19848–L19852)
  - Signature: `selected`
- **MisoraApp.on_import_script.target_file** (assignment, L19855–L19855)
  - Signature: `target_file`
- **MisoraApp.on_import_script.target_file** (assignment, L19857–L19857)
  - Signature: `target_file`
- **MisoraApp.on_import_script.decoded** (assignment, L19864–L19864)
  - Signature: `decoded`
- **MisoraApp.on_import_script.content** (assignment, L19865–L19865)
  - Signature: `content`
- **MisoraApp._get_xuat_index_roots** (function, L19877–L19884)
  - Signature: `def _get_xuat_index_roots(self) -> List[Path]:`
  - Calls: `getattr`, `resolve_xuat_text_roots`, `roots.append`, `roots.extend`
  - Called by: `MisoraApp._get_or_build_xuat_index`, `MisoraApp._refresh_xuat_index_async`, `MisoraApp.on_clean_archive_xuat`
  - `self`/`cls` attributes referenced: `project_folder`, `xuat_search_roots`
- **MisoraApp._get_xuat_index_roots.roots** (assignment, L19879–L19879)
  - Signature: `roots`
- **MisoraApp._refresh_xuat_index_async** (function, L19886–L19943)
  - Signature: `def _refresh_xuat_index_async(          self,          on_ready: Optional[Callable[[Optional[XuatIndex], Optional[str]], None]] = None,          show_progress: bool = True,      ) -> int:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp._set_project_folder`
  - `self`/`cls` attributes referenced: `_get_xuat_index_roots`, `_poll_xuat_index_queue`, `_xuat_index_callbacks`, `_xuat_index_cancel`, `_xuat_index_poll_id`, `_xuat_index_queue`, `_xuat_index_seq`, `_xuat_index_thread`, `after`, `winfo_exists`, `xuat_entries`, `xuat_index`
- **MisoraApp._refresh_xuat_index_async.strict_roots** (assignment, L19897–L19897)
  - Signature: `strict_roots`
- **MisoraApp._refresh_xuat_index_async.seq** (assignment, L19910–L19910)
  - Signature: `seq`
- **MisoraApp._refresh_xuat_index_async.cancel_ev** (assignment, L19911–L19911)
  - Signature: `cancel_ev`
- **MisoraApp._refresh_xuat_index_async.mgr** (assignment, L19916–L19916)
  - Signature: `mgr`
- **MisoraApp._refresh_xuat_index_async.out_q** (assignment, L19921–L19921)
  - Signature: `out_q`
- **MisoraApp._refresh_xuat_index_async.progress_lock** (assignment, L19922–L19922)
  - Signature: `progress_lock`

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
- Previous: `MisoraApp.on_copy_ai_prompt.box_count` (L19468–L19468)
- Next: `MisoraApp._get_or_build_xuat_index` (L20001–L20010)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 19448–19471
```text
                lines.append(hdr)
                lines.append("")
            lines.append("=" * 60)
            lines.append("TRANSLATION INSTRUCTIONS & RULES:")
            lines.append("1. Maintain character personalities, tone, and visual novel style.")
            lines.append("2. Strictly preserve all CSIF headers: @@Speaker and @@_ (narration).")
            lines.append("3. Strictly preserve NGUI tags: [b], [i], [u], [s], [sub], [sup], [c]...[/c], [rub:ruby]base[/rub], [-]")
            lines.append("4. Strictly preserve tokens: {playername}, {0}, and line breaks.")
            lines.append("5. Output ONLY the translated story blocks in CSIF format.")
            lines.append("=" * 60)
            lines.append("")

        csif_body = serialize(self.current_doc, scope="all", include_metadata="auto")
        lines.append(csif_body)

        full_prompt = "\n".join(lines)
        if self.safe_clipboard_set(full_prompt) is False:
            self.show_toast("Failed to copy AI prompt to clipboard", is_error=True)
            self.set_status("Failed to copy AI prompt to clipboard (OS clipboard busy).", is_error=True)
            return
        box_count = len(self.current_doc.boxes)
        self.show_toast(f"📋 Copied AI prompt for {box_count} boxes (CSIF)")
        self.lbl_status.config(text=f"Copied AI prompt ({box_count} boxes in CSIF) to clipboard")

```
### After — source lines 20001–20024
```text
    def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:
        """Return unified XuatIndex (D11), building synchronously if not yet cached."""
        strict_roots = self._get_xuat_index_roots()
        if not force_rebuild and isinstance(getattr(self, "xuat_index", None), XuatIndex):
            if self.xuat_index.roots == strict_roots:
                return self.xuat_index
        idx = build_xuat_index(strict_roots)
        self.xuat_index = idx
        self.xuat_entries = idx
        return idx

    def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:
        """Open separate floating Import from XUAT resolver; auto-closes MTL drawer (FEAT-14 / U-B34)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None

        # Auto-close docked MTL drawer when opening Import from XUAT
        if getattr(self, "_side_drawer_visible", False) and getattr(self, "_side_drawer_tab", "") == "mtl":
            self._close_side_drawer()

        idx = xuat_index if xuat_index is not None else self._get_or_build_xuat_index()
        existing = getattr(self, "_import_xuat_dialog", None)
        if existing is not None:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
