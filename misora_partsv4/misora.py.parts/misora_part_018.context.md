# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `18` — original lines `8275:1` to `8756:3`
- Original byte range: `[ 377951, 401130 )`
- Exact source file: `misora_part_018_L8275-L8756.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6125` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._toggle_continuous_shortcut`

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
### `MisoraApp._toggle_continuous_shortcut` (function, L8275–L8277)
```text
    def _toggle_continuous_shortcut(self) -> None:
        self.var_continuous_view.set(not self.var_continuous_view.get())
        self._on_toggle_continuous_view()

    def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+H (Find & Replace bar) returning 'break' (HYG-07)."""
        self.on_show_replace()
        return "break"
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._toggle_continuous_shortcut** (function, L8275–L8277)
  - Signature: `def _toggle_continuous_shortcut(self) -> None:`
  - Calls: `MisoraApp._on_toggle_continuous_view`
  - `self`/`cls` attributes referenced: `_on_toggle_continuous_view`, `var_continuous_view`
- **MisoraApp._on_ctrl_h** (function, L8279–L8282)
  - Signature: `def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_replace`
  - `self`/`cls` attributes referenced: `on_show_replace`
- **MisoraApp._on_ctrl_f** (function, L8284–L8287)
  - Signature: `def _on_ctrl_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find`
  - `self`/`cls` attributes referenced: `on_show_find`
- **MisoraApp._on_ctrl_shift_f** (function, L8289–L8292)
  - Signature: `def _on_ctrl_shift_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find_in_files`
  - `self`/`cls` attributes referenced: `on_show_find_in_files`
- **MisoraApp._clear_hidden_box0_widgets** (function, L8297–L8348)
  - Signature: `def _clear_hidden_box0_widgets(self) -> None:`
  - Calls: `MisoraApp._update_box0_char_counter`
  - Called by: `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `_update_box0_char_counter`, `focus_get`, `focus_set`, `var_box0_subtitle`, `var_box0_title`, `var_continuous_view`
- **MisoraApp._clear_hidden_box0_widgets.txt_sum** (assignment, L8309–L8309)
  - Signature: `txt_sum`
- **MisoraApp._clear_hidden_box0_widgets.box0_widgets** (assignment, L8320–L8327)
  - Signature: `box0_widgets`
- **MisoraApp._clear_hidden_box0_widgets.focused** (assignment, L8330–L8330)
  - Signature: `focused`
- **MisoraApp._clear_hidden_box0_widgets.focused** (assignment, L8332–L8332)
  - Signature: `focused`
- **MisoraApp._clear_hidden_box0_widgets.target_w** (assignment, L8334–L8334)
  - Signature: `target_w`
- **MisoraApp._clear_hidden_box0_widgets.dlg_w** (assignment, L8336–L8336)
  - Signature: `dlg_w`
- **MisoraApp._clear_hidden_box0_widgets.target_w** (assignment, L8339–L8339)
  - Signature: `target_w`
- **MisoraApp._clear_hidden_box0_widgets.target_w** (assignment, L8341–L8341)
  - Signature: `target_w`
- **MisoraApp._flush_active_widget** (function, L8350–L8394)
  - Signature: `def _flush_active_widget(self) -> bool:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_in_speaker_popup`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.on_enter_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_commit_speaker_edit`, `_commit_widget_edit`, `_flush_quick_edit_session`, `_is_widget_in_speaker_popup`, `focus_get`, `logger`, `var_continuous_view`
- **MisoraApp._flush_active_widget.widget** (assignment, L8359–L8359)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.is_cont** (assignment, L8360–L8360)
  - Signature: `is_cont`
- **MisoraApp._flush_active_widget.cards** (assignment, L8361–L8361)
  - Signature: `cards`
- **MisoraApp._flush_active_widget.candidate** (assignment, L8365–L8365)
  - Signature: `candidate`
- **MisoraApp._flush_active_widget.widget** (assignment, L8367–L8367)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.candidate** (assignment, L8371–L8371)
  - Signature: `candidate`
- **MisoraApp._flush_active_widget.widget** (assignment, L8373–L8373)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.candidate** (assignment, L8375–L8375)
  - Signature: `candidate`
- **MisoraApp._flush_active_widget.widget** (assignment, L8377–L8377)
  - Signature: `widget`
- **MisoraApp._flush_active_widget.focused** (assignment, L8388–L8388)
  - Signature: `focused`
- **MisoraApp._norm_meta_path_key** (function, L8396–L8404)
  - Signature: `@staticmethod      def _norm_meta_path_key(fp: Optional[Union[str, Path]]) -> str:`
  - Calls: `Path`, `Path.resolve`, `os.path.abspath`, `os.path.normcase`, `os.path.normpath`, `str`
  - Called by: `BatchTranslateDialog._is_target_doc_active`, `BatchTranslateDialog._start_batch`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._prune_document_caches`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_active_document_state`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.close_file`, `MisoraApp.open_file`
- **MisoraApp._extract_or_compute_bundle_fingerprint** (function, L8406–L8423)
  - Signature: `def _extract_or_compute_bundle_fingerprint(          self, doc: Any, file_path: Path      ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp.on_replace_all`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._extract_or_compute_bundle_fingerprint.stamped** (assignment, L8410–L8410)
  - Signature: `stamped`
- **MisoraApp._extract_or_compute_bundle_fingerprint.p** (assignment, L8414–L8414)
  - Signature: `p`
- **MisoraApp._refresh_entry_source_fingerprint** (function, L8425–L8443)
  - Signature: `def _refresh_entry_source_fingerprint(          self, entry: Optional[Dict[str, Any]], file_path: Path      ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._refresh_entry_source_fingerprint.fp** (assignment, L8429–L8429)
  - Signature: `fp`
- **MisoraApp._refresh_entry_source_fingerprint.p** (assignment, L8431–L8431)
  - Signature: `p`
- **MisoraApp._refresh_entry_source_fingerprint.fp** (assignment, L8433–L8433)
  - Signature: `fp`
- **MisoraApp._refresh_entry_source_fingerprint.fp** (assignment, L8440–L8440)
  - Signature: `fp`
- **MisoraApp.open_file** (function, L8445–L8730)
  - Signature: `def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._reset_speaker_pin`, `MisoraApp._save_active_document_state`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - Called by: `MisoraApp._ensure_delta_target_active`, `MisoraApp._handle_dropped_paths`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_opened_files_click`, `MisoraApp._process_opened_folder`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._select_result_index`, `MisoraApp.close_file`, `MisoraApp.on_force_open_file`, `MisoraApp.on_open_file`, `MisoraApp.on_reload`, `MisoraApp.on_revert_box`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_build_window_title`, `_cancel_mtl_all_batch`, `_clear_hidden_box0_widgets`, `_dirty_state_changed`, `_exit_raw_edit_mode`, `_extract_or_compute_bundle_fingerprint`, `_find_open_doc_key`, `_flush_active_widget`, `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_norm_meta_path_key`, `_original_box_texts`, `_original_jp_by_uid`, `_original_metadata_by_path`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_reset_speaker_pin`, `_save_active_document_state`, `_selected_boxes`, `_sync_edit_menu_states`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_box0_active`, `is_bundle_file`, `is_dirty`, `last_opened_dir`, `lbl_status`, `logger`, `open_documents`, `recent_files`, `sync_manager`, `title`, `undo_journal`
- **MisoraApp.open_file.file_path** (assignment, L8447–L8447)
  - Signature: `file_path`
- **MisoraApp.open_file.staged** (assignment, L8453–L8453)
  - Signature: `staged`
- **MisoraApp.open_file.ext** (assignment, L8454–L8454)
  - Signature: `ext`
- **MisoraApp.open_file.cache_k** (assignment, L8458–L8462)
  - Signature: `cache_k`
- **MisoraApp.open_file.entry** (assignment, L8464–L8464)
  - Signature: `entry`
- **MisoraApp.open_file.staged** (assignment, L8465–L8475)
  - Signature: `staged`
- **MisoraApp.open_file.fp** (assignment, L8479–L8479)
  - Signature: `fp`
- **MisoraApp.open_file.staged** (assignment, L8480–L8504)
  - Signature: `staged`
- **MisoraApp.open_file.decoded** (assignment, L8511–L8511)
  - Signature: `decoded`
- **MisoraApp.open_file.content** (assignment, L8512–L8512)
  - Signature: `content`
- **MisoraApp.open_file.doc** (assignment, L8514–L8514)
  - Signature: `doc`
- **MisoraApp.open_file.staged** (assignment, L8515–L8536)
  - Signature: `staged`
- **MisoraApp.open_file.staged** (assignment, L8538–L8559)
  - Signature: `staged`
- **MisoraApp.open_file.doc** (assignment, L8575–L8575)
  - Signature: `doc`
- **MisoraApp.open_file.is_bundle** (assignment, L8576–L8576)
  - Signature: `is_bundle`
- **MisoraApp.open_file.plain_text** (assignment, L8577–L8577)
  - Signature: `plain_text`
- **MisoraApp.open_file.entry** (assignment, L8592–L8592)
  - Signature: `entry`
- **MisoraApp.open_file.raw_sel** (assignment, L8596–L8596)
  - Signature: `raw_sel`
- **MisoraApp.open_file.doc_len** (assignment, L8598–L8598)
  - Signature: `doc_len`
- **MisoraApp.open_file.has_meta** (assignment, L8599–L8599)
  - Signature: `has_meta`
- **MisoraApp.open_file.meta_key** (assignment, L8609–L8609)
  - Signature: `meta_key`
- **MisoraApp.open_file.orig_m** (assignment, L8611–L8611)
  - Signature: `orig_m`
- **MisoraApp.open_file.staged_cache** (assignment, L8626–L8626)
  - Signature: `staged_cache`
- **MisoraApp.open_file.prior_k** (assignment, L8639–L8643)
  - Signature: `prior_k`
- **MisoraApp.open_file.prior_entry** (assignment, L8645–L8645)
  - Signature: `prior_entry`
- **MisoraApp.open_file.prior_doc** (assignment, L8647–L8647)
  - Signature: `prior_doc`
- **MisoraApp.open_file.prior_jp_uids** (assignment, L8648–L8652)
  - Signature: `prior_jp_uids`
- **MisoraApp.open_file.b_uid** (assignment, L8668–L8668)
  - Signature: `b_uid`
- **MisoraApp.open_file.jp_txt** (assignment, L8670–L8670)
  - Signature: `jp_txt`
- **MisoraApp.open_file.b_uid** (assignment, L8675–L8675)
  - Signature: `b_uid`
- **MisoraApp.open_file.entry** (assignment, L8698–L8698)
  - Signature: `entry`
- **MisoraApp.open_file.meta_key** (assignment, L8703–L8703)
  - Signature: `meta_key`
- **MisoraApp.open_file.orig_m** (assignment, L8705–L8709)
  - Signature: `orig_m`
- **MisoraApp._update_empty_state_visibility** (function, L8732–L8755)
  - Signature: `def _update_empty_state_visibility(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.continuous_wrap.pack`, `self.continuous_wrap.pack_forget`, `self.continuous_wrap.winfo_manager`, `self.empty_state_frame.pack`, `self.empty_state_frame.pack_forget`, `self.empty_state_frame.winfo_manager`, `self.gd_scroll_wrap.pack`, `self.gd_scroll_wrap.pack_forget`, `self.gd_scroll_wrap.winfo_manager`, `self.var_continuous_view.get`
  - Called by: `MisoraApp.__init__`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `continuous_wrap`, `current_doc`, `current_file_path`, `empty_state_frame`, `gd_scroll_wrap`, `open_documents`, `var_continuous_view`
- **MisoraApp._update_empty_state_visibility.has_docs** (assignment, L8734–L8734)
  - Signature: `has_docs`
- **MisoraApp._update_empty_state_visibility.is_cont** (assignment, L8745–L8745)
  - Signature: `is_cont`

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
- Previous: `MisoraApp._bind_shortcuts` (L8214–L8273)
- Next: `MisoraApp._update_views` (L8757–L8953)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 8251–8274
```text
        self.bind("<Alt-Down>", lambda e: self.on_next_box())
        self.bind("<Control-t>", lambda e: self.on_open_translator_assistant())
        self.bind("<Control-Shift-T>", lambda e: self.on_copy_ai_prompt())
        self.bind("<Control-Shift-t>", lambda e: self.on_copy_ai_prompt())
        self.bind("<Control-Shift-C>", lambda e: self.on_copy_script())
        self.bind("<Control-Shift-c>", lambda e: self.on_copy_script())
        self.bind("<Control-Shift-V>", lambda e: self.on_paste_cross_box())
        self.bind("<Control-Shift-v>", lambda e: self.on_paste_cross_box())
        self.bind("<Control-Shift-I>", lambda e: self.on_import_script())
        self.bind("<Control-Shift-i>", lambda e: self.on_import_script())
        self.bind("<Control-Shift-E>", lambda e: self.on_export_script())
        self.bind("<Control-Shift-e>", lambda e: self.on_export_script())
        self.bind("<Control-l>", lambda e: self.on_toggle_lock_current_box())
        self.bind("<Control-L>", lambda e: self.on_toggle_lock_current_box())
        self.bind("<Control-Alt-x>", lambda e: self.on_box_cut())
        self.bind("<Control-Alt-X>", lambda e: self.on_box_cut())
        self.bind("<Control-Alt-c>", lambda e: self.on_box_copy())
        self.bind("<Control-Alt-C>", lambda e: self.on_box_copy())
        self.bind("<Control-Alt-v>", lambda e: self.on_box_paste())
        self.bind("<Control-Alt-V>", lambda e: self.on_box_paste())
        self.bind("<Control-Alt-a>", lambda e: self.on_select_whole_story())
        self.bind("<Control-Alt-A>", lambda e: self.on_select_whole_story())
        self.bind("<F8>", lambda e: self.on_translate_current_box())

```
### After — source lines 8757–8780
```text
    def _update_views(self) -> None:
        """Update Game Display View (Page or Continuous, Raw or Compiled Preview) and Raw AST View."""
        self._update_empty_state_visibility()
        self._sync_preview_toggle_availability()
        self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        if hasattr(self, "_sync_raw_edit_buttons"):
            self._sync_raw_edit_buttons()
        compiled = self.var_preview_compiled.get()

        if not self.current_doc:
            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
                self.panel_box0_metadata.pack_forget()
            self._clear_hidden_box0_widgets()
            self._hide_dialogue_preview_and_restore_editor()
            self._clear_card_registry()  # S4: prune stale card refs on plain-text / empty state
            self.speaker_var.set("")
            self.lbl_box_counter.config(text="Box: 0 / 0")
            self.lbl_voice_cue.config(text="")

            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            if compiled:
                self._insert_compiled_ngui_text(self.txt_dialogue, "1.0", self._plain_text_content)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
