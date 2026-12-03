# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `32` — original lines `15138:1` to `15610:20`
- Original byte range: `[ 710177, 736898 )`
- Exact source file: `misora_part_032_L15138-L15610.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `control_statement`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5993` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_replace_next`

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
### `MisoraApp.on_replace_next` (function, L15138–L15253)
```text
    def on_replace_next(self) -> None:
        """Find and replace the next occurrence in the active file."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        if not self.current_file_path:
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_replace_next** (function, L15138–L15253)
  - Signature: `def on_replace_next(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_apply_compiled_replacement`, `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_boxes`, `_plain_text_content`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `open_documents`, `replace_var`, `search_var`, `set_status`, `show_toast`, `undo_journal`, `var_case`, `var_ignore_ws`, `var_regex`
- **MisoraApp.on_replace_next.find_text** (assignment, L15140–L15140)
  - Signature: `find_text`
- **MisoraApp.on_replace_next.replace_text** (assignment, L15141–L15141)
  - Signature: `replace_text`
- **MisoraApp.on_replace_next.match_case** (assignment, L15149–L15149)
  - Signature: `match_case`
- **MisoraApp.on_replace_next.use_regex** (assignment, L15150–L15150)
  - Signature: `use_regex`
- **MisoraApp.on_replace_next.ignore_ws** (assignment, L15151–L15151)
  - Signature: `ignore_ws`
- **MisoraApp.on_replace_next.opts** (assignment, L15154–L15159)
  - Signature: `opts`
- **MisoraApp.on_replace_next.search_engine** (assignment, L15160–L15160)
  - Signature: `search_engine`
- **MisoraApp.on_replace_next.compile_fn** (assignment, L15161–L15161)
  - Signature: `compile_fn`
- **MisoraApp.on_replace_next.matcher** (assignment, L15162–L15162)
  - Signature: `matcher`
- **MisoraApp.on_replace_next.box** (assignment, L15170–L15170)
  - Signature: `box`
- **MisoraApp.on_replace_next.matches** (assignment, L15171–L15171)
  - Signature: `matches`
- **MisoraApp.on_replace_next.old_sp** (assignment, L15176–L15176)
  - Signature: `old_sp`
- **MisoraApp.on_replace_next.old_tx** (assignment, L15177–L15177)
  - Signature: `old_tx`
- **MisoraApp.on_replace_next.box_uid** (assignment, L15178–L15178)
  - Signature: `box_uid`
- **MisoraApp.on_replace_next.old_segs** (assignment, L15179–L15179)
  - Signature: `old_segs`
- **MisoraApp.on_replace_next.new_segs** (assignment, L15190–L15190)
  - Signature: `new_segs`
- **MisoraApp.on_replace_next.refreshed_box** (assignment, L15192–L15192)
  - Signature: `refreshed_box`
- **MisoraApp.on_replace_next.new_segs** (assignment, L15194–L15194)
  - Signature: `new_segs`
- **MisoraApp.on_replace_next.total** (assignment, L15218–L15218)
  - Signature: `total`
- **MisoraApp.on_replace_next.next_idx** (assignment, L15220–L15220)
  - Signature: `next_idx`
- **MisoraApp.on_replace_next.cur_tx** (assignment, L15230–L15230)
  - Signature: `cur_tx`
- **MisoraApp.on_replace_next.matches** (assignment, L15231–L15231)
  - Signature: `matches`
- **MisoraApp.on_replace_next.matched_k** (assignment, L15245–L15245)
  - Signature: `matched_k`
- **MisoraApp.on_replace_all** (function, L15255–L15886)
  - Signature: `def on_replace_all(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._box_structural_signature`, `MisoraApp._dirty_state_changed`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._mark_document_dirty`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._replace_box_preserving_segments`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._save_active_document_state`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`, `make_collision_resistant_backup_path`, `write_atomic_utf8`
  - `self`/`cls` attributes referenced: `_apply_compiled_replacement`, `_box_structural_signature`, `_dirty_state_changed`, `_extract_or_compute_bundle_fingerprint`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_get_backup_dir`, `_locked_box_uids`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_original_jp_by_uid`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_replace_box_preserving_segments`, `_resync_box_indices_from_uids`, `_save_active_document_state`, `_snapshot_and_remap_doc_metadata`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `folder_path_var`, `is_box0_active`, `is_box_locked`, `is_dirty`, `lbl_status`, `logger`, `open_documents`, `replace_var`, `scope_var`, `search_var`, `selected_search_folder`, `set_status`, `show_toast`, `undo_journal`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`, `xuat_search_roots`
- **MisoraApp.on_replace_all.find_text** (assignment, L15257–L15257)
  - Signature: `find_text`
- **MisoraApp.on_replace_all.replace_text** (assignment, L15258–L15258)
  - Signature: `replace_text`
- **MisoraApp.on_replace_all.match_case** (assignment, L15262–L15262)
  - Signature: `match_case`
- **MisoraApp.on_replace_all.use_regex** (assignment, L15263–L15263)
  - Signature: `use_regex`
- **MisoraApp.on_replace_all.ignore_ws** (assignment, L15264–L15264)
  - Signature: `ignore_ws`
- **MisoraApp.on_replace_all.opts** (assignment, L15267–L15272)
  - Signature: `opts`
- **MisoraApp.on_replace_all.search_engine** (assignment, L15273–L15273)
  - Signature: `search_engine`
- **MisoraApp.on_replace_all.compile_fn** (assignment, L15274–L15274)
  - Signature: `compile_fn`
- **MisoraApp.on_replace_all.matcher** (assignment, L15275–L15275)
  - Signature: `matcher`
- **MisoraApp.on_replace_all.scope** (assignment, L15282–L15282)
  - Signature: `scope`
- **MisoraApp.on_replace_all.count** (assignment, L15288–L15288)
  - Signature: `count`
- **MisoraApp.on_replace_all.skipped_locked** (assignment, L15289–L15289)
  - Signature: `skipped_locked`
- **MisoraApp.on_replace_all.cross_segment_skipped_count** (assignment, L15290–L15290)
  - Signature: `cross_segment_skipped_count`
- **MisoraApp.on_replace_all.unchanged_matches** (assignment, L15291–L15291)
  - Signature: `unchanged_matches`
- **MisoraApp.on_replace_all.replace_exc** (assignment, L15292–L15292)
  - Signature: `replace_exc`
- **MisoraApp.on_replace_all.box** (assignment, L15299–L15299)
  - Signature: `box`
- **MisoraApp.on_replace_all.flat_matches** (assignment, L15300–L15300)
  - Signature: `flat_matches`
- **MisoraApp.on_replace_all.skipped_locked** (assignment, L15304–L15304)
  - Signature: `skipped_locked`
- **MisoraApp.on_replace_all.old_sp** (assignment, L15306–L15306)
  - Signature: `old_sp`
- **MisoraApp.on_replace_all.old_tx** (assignment, L15307–L15307)
  - Signature: `old_tx`
- **MisoraApp.on_replace_all.box_uid** (assignment, L15308–L15308)
  - Signature: `box_uid`
- **MisoraApp.on_replace_all.old_seg_texts** (assignment, L15309–L15309)
  - Signature: `old_seg_texts`
- **MisoraApp.on_replace_all.cross_segment_skipped_count** (assignment, L15319–L15319)
  - Signature: `cross_segment_skipped_count`
- **MisoraApp.on_replace_all.unchanged_matches** (assignment, L15322–L15322)
  - Signature: `unchanged_matches`
- **MisoraApp.on_replace_all.updated_box** (assignment, L15324–L15327)
  - Signature: `updated_box`
- **MisoraApp.on_replace_all.new_tx** (assignment, L15328–L15328)
  - Signature: `new_tx`
- **MisoraApp.on_replace_all.new_seg_texts** (assignment, L15329–L15329)
  - Signature: `new_seg_texts`
- **MisoraApp.on_replace_all.unchanged_matches** (assignment, L15331–L15331)
  - Signature: `unchanged_matches`
- **MisoraApp.on_replace_all.rollback_idx** (assignment, L15350–L15353)
  - Signature: `rollback_idx`
- **MisoraApp.on_replace_all.count** (assignment, L15359–L15359)
  - Signature: `count`
- **MisoraApp.on_replace_all.replace_exc** (assignment, L15366–L15366)
  - Signature: `replace_exc`
- **MisoraApp.on_replace_all.err_msg** (assignment, L15374–L15374)
  - Signature: `err_msg`
- **MisoraApp.on_replace_all.msg** (assignment, L15381–L15381)
  - Signature: `msg`
- **MisoraApp.on_replace_all.msg** (assignment, L15383–L15383)
  - Signature: `msg`
- **MisoraApp.on_replace_all.msg** (assignment, L15385–L15385)
  - Signature: `msg`
- **MisoraApp.on_replace_all.cur_tx** (assignment, L15414–L15414)
  - Signature: `cur_tx`
- **MisoraApp.on_replace_all.matches** (assignment, L15415–L15415)
  - Signature: `matches`
- **MisoraApp.on_replace_all.occurrences** (assignment, L15417–L15417)
  - Signature: `occurrences`
- **MisoraApp.on_replace_all.matched_k** (assignment, L15430–L15430)
  - Signature: `matched_k`
- **MisoraApp.on_replace_all.target_roots** (assignment, L15442–L15442)
  - Signature: `target_roots`
- **MisoraApp.on_replace_all.fp** (assignment, L15444–L15444)
  - Signature: `fp`
- **MisoraApp.on_replace_all.target_roots** (assignment, L15446–L15446)
  - Signature: `target_roots`
- **MisoraApp.on_replace_all.target_roots** (assignment, L15451–L15451)
  - Signature: `target_roots`
- **MisoraApp.on_replace_all.active_proj** (assignment, L15452–L15452)
  - Signature: `active_proj`
- **MisoraApp.on_replace_all.text_dir** (assignment, L15454–L15454)
  - Signature: `text_dir`
- **MisoraApp.on_replace_all.root** (assignment, L15455–L15455)
  - Signature: `root`
- **MisoraApp.on_replace_all.inc_bdl** (assignment, L15459–L15459)
  - Signature: `inc_bdl`
- **MisoraApp.on_replace_all.inc_txt** (assignment, L15460–L15460)
  - Signature: `inc_txt`
- **MisoraApp.on_replace_all.seen_paths** (assignment, L15462–L15462)
  - Signature: `seen_paths`
- **MisoraApp.on_replace_all.candidate_files** (assignment, L15463–L15463)
  - Signature: `candidate_files`
- **MisoraApp.on_replace_all.root_p** (assignment, L15465–L15465)
  - Signature: `root_p`
- **MisoraApp.on_replace_all.norm_fp** (assignment, L15467–L15467)
  - Signature: `norm_fp`
- **MisoraApp.on_replace_all.fp** (assignment, L15475–L15475)
  - Signature: `fp`
- **MisoraApp.on_replace_all.norm_fp** (assignment, L15476–L15476)
  - Signature: `norm_fp`
- **MisoraApp.on_replace_all.fp** (assignment, L15482–L15482)
  - Signature: `fp`
- **MisoraApp.on_replace_all.norm_fp** (assignment, L15483–L15483)
  - Signature: `norm_fp`
- **MisoraApp.on_replace_all.active_k** (assignment, L15488–L15488)
  - Signature: `active_k`
- **MisoraApp.on_replace_all.matching_files** (assignment, L15489–L15489)
  - Signature: `matching_files`
- **MisoraApp.on_replace_all.total_matches** (assignment, L15490–L15490)
  - Signature: `total_matches`
- **MisoraApp.on_replace_all.scan_errors** (assignment, L15491–L15491)
  - Signature: `scan_errors`
- **MisoraApp.on_replace_all.bundle_env** (assignment, L15496–L15496)
  - Signature: `bundle_env`
- **MisoraApp.on_replace_all.open_k** (assignment, L15499–L15499)
  - Signature: `open_k`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15500–L15500)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.entry** (assignment, L15502–L15502)
  - Signature: `entry`
- **MisoraApp.on_replace_all.old_doc** (assignment, L15503–L15503)
  - Signature: `old_doc`
- **MisoraApp.on_replace_all.old_locked_uids** (assignment, L15504–L15504)
  - Signature: `old_locked_uids`
- **MisoraApp.on_replace_all.is_entry_dirty** (assignment, L15505–L15507)
  - Signature: `is_entry_dirty`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15521–L15521)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.old_boxes** (assignment, L15523–L15523)
  - Signature: `old_boxes`
- **MisoraApp.on_replace_all.disk_boxes** (assignment, L15524–L15524)
  - Signature: `disk_boxes`
- **MisoraApp.on_replace_all.ouid** (assignment, L15527–L15527)
  - Signature: `ouid`
- **MisoraApp.on_replace_all.duid** (assignment, L15532–L15532)
  - Signature: `duid`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15536–L15536)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.c** (assignment, L15538–L15538)
  - Signature: `c`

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
- Previous: `MisoraApp._confirm_closed_files_for_op.ans` (L15130–L15135)
- Next: `MisoraApp.on_replace_all.confirm_msg` (L15611–L15611)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 15114–15137
```text
            return True

        action = "Undo" if is_undo else "Redo"
        file_lines = []
        for p in all_paths:
            status = " (closed - will touch disk)" if p in closed_paths else " (open tab)"
            file_lines.append(f"  • {p.name}{status}")

        msg = (
            f"{action} across multiple files:\n\n"
            f"Operation: {getattr(op, 'label', 'Bulk Operation')}\n\n"
            f"The following {len(all_paths)} file(s) will be modified on disk,\n"
            f"including {len(closed_paths)} file(s) not currently open:\n\n"
            + "\n".join(file_lines)
            + f"\n\nProceed with {action} across these files?"
        )
        ans = messagebox.askyesno(
            f"Confirm Multi-File {action}",
            msg,
            default=messagebox.NO,
            icon=messagebox.WARNING,
        )
        return bool(ans)

```
### After — source lines 15611–15634
```text
            confirm_msg += "\n\nProceed with replacement?"
            ans = messagebox.askyesno(
                "Confirm Multi-File Replace All",
                confirm_msg,
                default=messagebox.NO,
                icon=messagebox.WARNING
            )
            if not ans:
                return

            replaced_files_count = 0
            per_file_deltas: List[Any] = []
            replace_errors: List[Tuple[str, str]] = []
            refresh_errors: List[Tuple[str, str]] = []
            cross_segment_skipped_count = 0
            pre_replace_snapshots: Dict[Path, Dict[str, Any]] = {}
            dirty_open_set = set(dirty_open)

            for fpath in matching_files:
                try:
                    if fpath.suffix.lower() in (".unity3d", ".asset"):
                        bundle_env = None
                        try:
                            doc, bundle_env, obj, _ = load_bundle_story(fpath)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
