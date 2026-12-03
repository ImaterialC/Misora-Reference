# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `22` — original lines `10285:1` to `10769:3`
- Original byte range: `[ 478054, 499744 )`
- Exact source file: `misora_part_022_L10285-L10769.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5778` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_box_cut`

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
### `MisoraApp.on_box_cut` (function, L10285–L10349)
```text
    def on_box_cut(self) -> None:
        """Cut selected box(es) or current box in one undo batch."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._flush_quick_edit_session()
        raw_targets = sorted(self._selected_boxes) if self._selected_boxes else [self.current_box_idx]
        raw_targets = [idx for idx in raw_targets if 0 <= idx < len(self.current_doc.boxes)]
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_box_cut** (function, L10285–L10349)
  - Signature: `def on_box_cut(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.on_box_copy`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_locked_box_uids`, `_mark_document_dirty`, `_modified_box_uids`, `_resync_box_indices_from_uids`, `_selected_boxes`, `_sync_modified_uids_from_indices`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `on_box_copy`, `open_documents`, `show_toast`, `sync_manager`, `undo_journal`
- **MisoraApp.on_box_cut.raw_targets** (assignment, L10291–L10291)
  - Signature: `raw_targets`
- **MisoraApp.on_box_cut.raw_targets** (assignment, L10292–L10292)
  - Signature: `raw_targets`
- **MisoraApp.on_box_cut.unlocked_targets** (assignment, L10296–L10296)
  - Signature: `unlocked_targets`
- **MisoraApp.on_box_cut.locked_count** (assignment, L10297–L10297)
  - Signature: `locked_count`
- **MisoraApp.on_box_cut.targets** (assignment, L10304–L10304)
  - Signature: `targets`
- **MisoraApp.on_box_cut.orig_jp_map** (assignment, L10307–L10307)
  - Signature: `orig_jp_map`
- **MisoraApp.on_box_cut.deleted_uids** (assignment, L10308–L10308)
  - Signature: `deleted_uids`
- **MisoraApp.on_box_cut.deleted_jp_keys** (assignment, L10309–L10312)
  - Signature: `deleted_jp_keys`
- **MisoraApp.on_box_cut.deleted_snapshots** (assignment, L10313–L10313)
  - Signature: `deleted_snapshots`
- **MisoraApp.on_box_cut.open_k** (assignment, L10325–L10325)
  - Signature: `open_k`
- **MisoraApp._clone_box_snapshot** (function, L10351–L10361)
  - Signature: `@staticmethod      def _clone_box_snapshot(snap: BoxSnapshot) -> BoxSnapshot:`
  - Calls: `BoxSnapshot`, `list`
  - Called by: `MisoraApp.on_box_paste`
- **MisoraApp._show_box_paste_mode_dialog** (function, L10363–L10521)
  - Signature: `def _show_box_paste_mode_dialog(          self,          block_count: int,          sp_desc: str,          selected_targets: List[int],          total_boxes: int,          is_box0: bool = False,      ) -> Optional[str]:`
  - Calls: `MisoraApp.get_icon`, `MisoraApp.is_box_locked`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_box_paste`
  - `self`/`cls` attributes referenced: `current_box_idx`, `get_icon`, `is_box_locked`, `theme`, `wait_window`, `winfo_height`, `winfo_rootx`, `winfo_rooty`, `winfo_width`
- **MisoraApp._show_box_paste_mode_dialog.t** (assignment, L10372–L10372)
  - Signature: `t`
- **MisoraApp._show_box_paste_mode_dialog.dlg** (assignment, L10373–L10373)
  - Signature: `dlg`
- **MisoraApp._show_box_paste_mode_dialog.choice** (assignment, L10379–L10379)
  - Signature: `choice`
- **MisoraApp._show_box_paste_mode_dialog._choose** (function, L10381–L10385)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp._show_box_paste_mode_dialog.frame** (assignment, L10387–L10387)
  - Signature: `frame`
- **MisoraApp._show_box_paste_mode_dialog.ins_desc** (assignment, L10399–L10399)
  - Signature: `ins_desc`
- **MisoraApp._show_box_paste_mode_dialog.ins_desc** (assignment, L10401–L10401)
  - Signature: `ins_desc`
- **MisoraApp._show_box_paste_mode_dialog.sel_count** (assignment, L10403–L10403)
  - Signature: `sel_count`
- **MisoraApp._show_box_paste_mode_dialog.has_box0_sel** (assignment, L10404–L10404)
  - Signature: `has_box0_sel`
- **MisoraApp._show_box_paste_mode_dialog.locked_targets** (assignment, L10405–L10405)
  - Signature: `locked_targets`
- **MisoraApp._show_box_paste_mode_dialog.can_replace** (assignment, L10406–L10412)
  - Signature: `can_replace`
- **MisoraApp._show_box_paste_mode_dialog.notes** (assignment, L10414–L10414)
  - Signature: `notes`
- **MisoraApp._show_box_paste_mode_dialog.locked_str** (assignment, L10422–L10422)
  - Signature: `locked_str`
- **MisoraApp._show_box_paste_mode_dialog.sel_str** (assignment, L10425–L10425)
  - Signature: `sel_str`
- **MisoraApp._show_box_paste_mode_dialog.sel_str** (assignment, L10427–L10427)
  - Signature: `sel_str`
- **MisoraApp._show_box_paste_mode_dialog.ico_ins** (assignment, L10439–L10439)
  - Signature: `ico_ins`
- **MisoraApp._show_box_paste_mode_dialog.ico_rep** (assignment, L10440–L10440)
  - Signature: `ico_rep`
- **MisoraApp._show_box_paste_mode_dialog.btn_ins_kw** (assignment, L10443–L10443)
  - Signature: `btn_ins_kw`
- **MisoraApp._show_box_paste_mode_dialog.btn_ins** (assignment, L10448–L10461)
  - Signature: `btn_ins`
- **MisoraApp._show_box_paste_mode_dialog.rep_label** (assignment, L10464–L10468)
  - Signature: `rep_label`
- **MisoraApp._show_box_paste_mode_dialog.btn_rep_kw** (assignment, L10469–L10469)
  - Signature: `btn_rep_kw`
- **MisoraApp._show_box_paste_mode_dialog.btn_rep** (assignment, L10474–L10488)
  - Signature: `btn_rep`
- **MisoraApp._show_box_paste_mode_dialog.btn_cancel** (assignment, L10491–L10503)
  - Signature: `btn_cancel`
- **MisoraApp._show_box_paste_mode_dialog.px** (assignment, L10510–L10510)
  - Signature: `px`
- **MisoraApp._show_box_paste_mode_dialog.py** (assignment, L10511–L10511)
  - Signature: `py`
- **MisoraApp.on_box_paste** (function, L10523–L10768)
  - Signature: `def on_box_paste(self, confirm: bool = True, mode: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._clone_box_snapshot`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.safe_clipboard_get`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._handle_editor_csif_paste`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_box_clipboard`, `_box_clipboard_jp_keys`, `_box_clipboard_text`, `_clone_box_snapshot`, `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_original_jp_by_uid`, `_resync_box_indices_from_uids`, `_show_box_paste_mode_dialog`, `_sync_modified_uids_from_indices`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `is_box_locked`, `lbl_status`, `logger`, `open_documents`, `safe_clipboard_get`, `set_status`, `show_toast`, `sync_manager`, `undo_journal`
- **MisoraApp.on_box_paste.clip_text** (assignment, L10530–L10530)
  - Signature: `clip_text`
- **MisoraApp.on_box_paste.snaps_to_apply** (assignment, L10536–L10536)
  - Signature: `snaps_to_apply`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10537–L10537)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.snaps_to_apply** (assignment, L10539–L10539)
  - Signature: `snaps_to_apply`
- **MisoraApp.on_box_paste.raw_clip_jp** (assignment, L10540–L10540)
  - Signature: `raw_clip_jp`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10542–L10542)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10544–L10544)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.result** (assignment, L10547–L10547)
  - Signature: `result`
- **MisoraApp.on_box_paste.parsed_blocks** (assignment, L10552–L10552)
  - Signature: `parsed_blocks`
- **MisoraApp.on_box_paste.snaps_to_apply** (assignment, L10554–L10562)
  - Signature: `snaps_to_apply`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10563–L10563)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.block_count** (assignment, L10569–L10569)
  - Signature: `block_count`
- **MisoraApp.on_box_paste.first_speakers** (assignment, L10570–L10570)
  - Signature: `first_speakers`
- **MisoraApp.on_box_paste.sp_desc** (assignment, L10571–L10571)
  - Signature: `sp_desc`
- **MisoraApp.on_box_paste.sp_desc** (assignment, L10573–L10573)
  - Signature: `sp_desc`
- **MisoraApp.on_box_paste.total_boxes** (assignment, L10575–L10575)
  - Signature: `total_boxes`
- **MisoraApp.on_box_paste.selected_targets** (assignment, L10576–L10576)
  - Signature: `selected_targets`
- **MisoraApp.on_box_paste.is_box0** (assignment, L10577–L10577)
  - Signature: `is_box0`
- **MisoraApp.on_box_paste.chosen** (assignment, L10581–L10587)
  - Signature: `chosen`
- **MisoraApp.on_box_paste.mode** (assignment, L10590–L10590)
  - Signature: `mode`
- **MisoraApp.on_box_paste.mode** (assignment, L10592–L10592)
  - Signature: `mode`
- **MisoraApp.on_box_paste.ins_idx** (assignment, L10597–L10597)
  - Signature: `ins_idx`
- **MisoraApp.on_box_paste.ins_idx** (assignment, L10599–L10599)
  - Signature: `ins_idx`
- **MisoraApp.on_box_paste.inserted_jp_keys** (assignment, L10604–L10604)
  - Signature: `inserted_jp_keys`
- **MisoraApp.on_box_paste.target_idx** (assignment, L10608–L10608)
  - Signature: `target_idx`
- **MisoraApp.on_box_paste.inserted_box** (assignment, L10609–L10609)
  - Signature: `inserted_box`
- **MisoraApp.on_box_paste.new_uid** (assignment, L10610–L10610)
  - Signature: `new_uid`
- **MisoraApp.on_box_paste.jp_val** (assignment, L10611–L10611)
  - Signature: `jp_val`
- **MisoraApp.on_box_paste.open_k** (assignment, L10634–L10634)
  - Signature: `open_k`
- **MisoraApp.on_box_paste.msg** (assignment, L10662–L10662)
  - Signature: `msg`
- **MisoraApp.on_box_paste.locked_list** (assignment, L10667–L10667)
  - Signature: `locked_list`
- **MisoraApp.on_box_paste.locked_str** (assignment, L10669–L10669)
  - Signature: `locked_str`
- **MisoraApp.on_box_paste.msg** (assignment, L10670–L10670)
  - Signature: `msg`
- **MisoraApp.on_box_paste.staged_ops** (assignment, L10676–L10676)
  - Signature: `staged_ops`
- **MisoraApp.on_box_paste.doc_rec_uids** (assignment, L10677–L10677)
  - Signature: `doc_rec_uids`
- **MisoraApp.on_box_paste.t_box** (assignment, L10684–L10684)
  - Signature: `t_box`
- **MisoraApp.on_box_paste.backup_records** (assignment, L10692–L10692)
  - Signature: `backup_records`
- **MisoraApp.on_box_paste.backup_removed** (assignment, L10693–L10693)
  - Signature: `backup_removed`
- **MisoraApp.on_box_paste.backup_mod_uids** (assignment, L10694–L10694)
  - Signature: `backup_mod_uids`
- **MisoraApp.on_box_paste.backup_jp_by_uid** (assignment, L10695–L10695)
  - Signature: `backup_jp_by_uid`
- **MisoraApp.on_box_paste.file_str** (assignment, L10696–L10696)
  - Signature: `file_str`
- **MisoraApp.on_box_paste.recorded_deltas** (assignment, L10697–L10697)
  - Signature: `recorded_deltas`
- **MisoraApp.on_box_paste.replaced_old_uids** (assignment, L10698–L10698)
  - Signature: `replaced_old_uids`
- **MisoraApp.on_box_paste.pending_jp_regs** (assignment, L10699–L10699)
  - Signature: `pending_jp_regs`
- **MisoraApp.on_box_paste.old_uid** (assignment, L10703–L10703)
  - Signature: `old_uid`
- **MisoraApp.on_box_paste.old_snap** (assignment, L10704–L10704)
  - Signature: `old_snap`
- **MisoraApp.on_box_paste.new_uid** (assignment, L10705–L10705)
  - Signature: `new_uid`
- **MisoraApp.on_box_paste.jp_val** (assignment, L10709–L10709)
  - Signature: `jp_val`
- **MisoraApp.on_box_paste.open_k** (assignment, L10747–L10747)
  - Signature: `open_k`
- **MisoraApp.on_box_paste.msg** (assignment, L10766–L10766)
  - Signature: `msg`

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
- Previous: `MisoraApp.on_box_copy.orig_jp_map` (L10276–L10276)
- Next: `MisoraApp._on_card_paste_caret` (L10770–L10913)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 10261–10284
```text
        include_meta = True if (-1 in sel_set) else "auto"

        csif_str = serialize(
            self.current_doc,
            scope="selection",
            box_indices=targets,
            include_metadata=include_meta
        )

        if self.safe_clipboard_set(csif_str) is False:
            self.show_toast("Failed to copy box(es) to clipboard", is_error=True)
            self.set_status("Failed to copy box(es) to clipboard (OS clipboard busy).", is_error=True)
            return

        self._box_clipboard = [BoxSnapshot.from_box(self.current_doc.boxes[idx]) for idx in targets]
        orig_jp_map = getattr(self, "_original_jp_by_uid", {}) or {}
        self._box_clipboard_jp_keys = [
            orig_jp_map.get(_get_box_uid(self.current_doc.boxes[idx]))
            for idx in targets
        ]
        self._box_clipboard_text = csif_str
        self.show_toast(f"📋📦 Copied {len(targets)} box(es) (CSIF)")
        self.lbl_status.config(text=f"Copied {len(targets)} box(es) in CSIF format to clipboard")

```
### After — source lines 10770–10793
```text
    def _on_card_paste_caret(self, box_idx: int, txt_widget: tk.Text) -> str:
        """Intercept paste on card editors to perform caret-aware paste or CSIF handling."""
        clip_text = self.safe_clipboard_get()
        if not clip_text:
            return ""

        if sniff_format(clip_text) == "csif":
            self._handle_editor_csif_paste(txt_widget, clip_text)
            return "break"

        if "\n\n\n" not in clip_text:
            return ""

        chunks = clip_text.split("\n\n\n")
        if len(chunks) <= 1:
            return ""

        try:
            sel_ranges = txt_widget.tag_ranges("sel")
            if sel_ranges:
                head = txt_widget.get("1.0", sel_ranges[0])
                tail = txt_widget.get(sel_ranges[1], "end-1c")
            else:
                ins = txt_widget.index("insert")
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
