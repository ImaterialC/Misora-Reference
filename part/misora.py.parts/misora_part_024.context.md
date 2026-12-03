# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `24` — original lines `16798:1` to `17548:3`
- Original byte range: `[ 802897, 840115 )`
- Exact source file: `misora_part_024_L16798-L17548.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10846` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._reset_editor_to_empty_state`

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
### `MisoraApp._reset_editor_to_empty_state` (function, L16798–L16835)
```text
    def _reset_editor_to_empty_state(self) -> None:
        """Reset active editor state cleanly when no open tab can be activated (MAP-014/039)."""
        self._current_project_path = None
        self.current_file_path = None
        self.current_doc = None
        self.current_unity_env = None
        self.current_text_obj = None
        self.is_bundle_file = False
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._reset_editor_to_empty_state** (function, L16798–L16835)
  - Signature: `def _reset_editor_to_empty_state(self) -> None:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._clear_card_registry`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._reset_speaker_pin`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`
  - Called by: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_build_window_title`, `_clear_card_registry`, `_clear_hidden_box0_widgets`, `_current_project_path`, `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_original_box_texts`, `_original_jp_by_uid`, `_plain_text_content`, `_reset_speaker_pin`, `_selected_boxes`, `_sync_edit_menu_states`, `_update_views`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_bundle_file`, `is_dirty`, `lbl_status`, `title`, `undo_journal`
- **MisoraApp.close_file** (function, L16837–L16919)
  - Signature: `def close_file(self, file_path: Path) -> bool:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._save_document_entry`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_opened_files_click`, `MisoraApp.close_all_files`, `MisoraApp.close_all_unmodified`, `MisoraApp.close_others`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_cancel_mtl_all_batch`, `_find_open_doc_key`, `_flush_active_widget`, `_norm_meta_path_key`, `_prune_document_caches`, `_refresh_opened_files_list`, `_reset_editor_to_empty_state`, `_save_document_entry`, `_saved_state_checkpoints`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_dirty`, `logger`, `open_documents`, `open_file`, `undo_journal`
- **MisoraApp.close_file.file_path** (assignment, L16842–L16842)
  - Signature: `file_path`
- **MisoraApp.close_file.matched_k** (assignment, L16843–L16843)
  - Signature: `matched_k`
- **MisoraApp.close_file.doc_key** (assignment, L16844–L16844)
  - Signature: `doc_key`
- **MisoraApp.close_file.is_active** (assignment, L16845–L16848)
  - Signature: `is_active`
- **MisoraApp.close_file.info** (assignment, L16853–L16853)
  - Signature: `info`
- **MisoraApp.close_file.is_dirty** (assignment, L16854–L16854)
  - Signature: `is_dirty`
- **MisoraApp.close_file.ans** (assignment, L16857–L16861)
  - Signature: `ans`
- **MisoraApp.close_file.closed_env** (assignment, L16873–L16873)
  - Signature: `closed_env`
- **MisoraApp.close_file.closed_doc** (assignment, L16874–L16874)
  - Signature: `closed_doc`
- **MisoraApp.close_file.closed_jp_uids** (assignment, L16875–L16875)
  - Signature: `closed_jp_uids`
- **MisoraApp.close_file.entry_dict** (assignment, L16877–L16877)
  - Signature: `entry_dict`
- **MisoraApp.close_file.closed_env** (assignment, L16878–L16878)
  - Signature: `closed_env`
- **MisoraApp.close_file.closed_doc** (assignment, L16879–L16879)
  - Signature: `closed_doc`
- **MisoraApp.close_file.orig_jp** (assignment, L16880–L16880)
  - Signature: `orig_jp`
- **MisoraApp.close_file.closed_jp_uids** (assignment, L16882–L16882)
  - Signature: `closed_jp_uids`
- **MisoraApp.close_file.closed_doc** (assignment, L16889–L16889)
  - Signature: `closed_doc`
- **MisoraApp.close_file.closed_jp_uids** (assignment, L16891–L16891)
  - Signature: `closed_jp_uids`
- **MisoraApp.close_file.switched** (assignment, L16903–L16903)
  - Signature: `switched`
- **MisoraApp.close_file.switched** (assignment, L16906–L16906)
  - Signature: `switched`
- **MisoraApp.close_others** (function, L16921–L16927)
  - Signature: `def close_others(self, keep_path: Path) -> None:`
  - Calls: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `close_file`, `open_documents`
- **MisoraApp.close_others.keep_path** (assignment, L16923–L16923)
  - Signature: `keep_path`
- **MisoraApp.close_others.to_close** (assignment, L16924–L16924)
  - Signature: `to_close`
- **MisoraApp.close_all_unmodified** (function, L16929–L16938)
  - Signature: `def close_all_unmodified(self) -> None:`
  - Calls: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `close_file`, `current_file_path`, `is_dirty`, `open_documents`
- **MisoraApp.close_all_unmodified.to_close** (assignment, L16931–L16931)
  - Signature: `to_close`
- **MisoraApp.close_all_unmodified.is_dirty** (assignment, L16933–L16933)
  - Signature: `is_dirty`
- **MisoraApp.close_all_files** (function, L16940–L16944)
  - Signature: `def close_all_files(self) -> None:`
  - Calls: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `close_file`, `open_documents`
- **MisoraApp._close_all_documents_without_prompt** (function, L16946–L16988)
  - Signature: `def _close_all_documents_without_prompt(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._clear_card_registry`, `MisoraApp._prune_document_caches`
  - Called by: `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_clear_card_registry`, `_current_project_path`, `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_original_box_texts`, `_original_jp_by_uid`, `_original_metadata_by_path`, `_plain_text_content`, `_prune_document_caches`, `_saved_state_checkpoints`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_bundle_file`, `is_dirty`, `open_documents`, `undo_journal`
- **MisoraApp._close_all_documents_without_prompt.env** (assignment, L16951–L16951)
  - Signature: `env`
- **MisoraApp._close_all_documents_without_prompt.doc** (assignment, L16952–L16952)
  - Signature: `doc`
- **MisoraApp._close_all_documents_without_prompt.jp_uids** (assignment, L16953–L16953)
  - Signature: `jp_uids`
- **MisoraApp.on_save_project** (function, L16990–L17011)
  - Signature: `def on_save_project(self, save_as: bool = False) -> bool:`
  - Calls: `MisoraApp.save_project`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `last_opened_dir`, `open_documents`, `save_project`
- **MisoraApp.on_save_project.cur_ws** (assignment, L16995–L16995)
  - Signature: `cur_ws`
- **MisoraApp.on_save_project.init_dir** (assignment, L16998–L17000)
  - Signature: `init_dir`
- **MisoraApp.on_save_project.init_file** (assignment, L17001–L17001)
  - Signature: `init_file`
- **MisoraApp.on_save_project.target** (assignment, L17002–L17008)
  - Signature: `target`
- **MisoraApp.save_project** (function, L17013–L17070)
  - Signature: `def save_project(self, workspace_path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_active_widget`, `MisoraApp._save_active_document_state`, `MisoraApp.show_toast`, `get_document_stable_locks`
  - Called by: `MisoraApp.on_save_project`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_current_project_path`, `_exit_raw_edit_mode`, `_flush_active_widget`, `_save_active_document_state`, `current_file_path`, `lbl_status`, `logger`, `open_documents`, `scope_var`, `show_toast`, `var_continuous_view`
- **MisoraApp.save_project.ws_path** (assignment, L17022–L17022)
  - Signature: `ws_path`
- **MisoraApp.save_project.ws_dir** (assignment, L17023–L17023)
  - Signature: `ws_dir`
- **MisoraApp.save_project.file_entries** (assignment, L17025–L17025)
  - Signature: `file_entries`
- **MisoraApp.save_project.p** (assignment, L17027–L17027)
  - Signature: `p`
- **MisoraApp.save_project.rel** (assignment, L17028–L17028)
  - Signature: `rel`
- **MisoraApp.save_project.doc** (assignment, L17029–L17029)
  - Signature: `doc`
- **MisoraApp.save_project.locked_uids** (assignment, L17030–L17030)
  - Signature: `locked_uids`
- **MisoraApp.save_project.orig_jp_by_uid** (assignment, L17031–L17031)
  - Signature: `orig_jp_by_uid`
- **MisoraApp.save_project.stable_pairs** (assignment, L17032–L17032)
  - Signature: `stable_pairs`
- **MisoraApp.save_project.locked_keys** (assignment, L17033–L17033)
  - Signature: `locked_keys`
- **MisoraApp.save_project.active_file_str** (assignment, L17036–L17036)
  - Signature: `active_file_str`
- **MisoraApp.save_project.cur_p** (assignment, L17038–L17038)
  - Signature: `cur_p`
- **MisoraApp.save_project.rel_active** (assignment, L17039–L17039)
  - Signature: `rel_active`
- **MisoraApp.save_project.active_file_str** (assignment, L17040–L17040)
  - Signature: `active_file_str`
- **MisoraApp.save_project.view_mode** (assignment, L17042–L17042)
  - Signature: `view_mode`
- **MisoraApp.save_project.search_scope** (assignment, L17043–L17043)
  - Signature: `search_scope`
- **MisoraApp.save_project.session** (assignment, L17045–L17052)
  - Signature: `session`
- **MisoraApp.on_open_project** (function, L17072–L17081)
  - Signature: `def on_open_project(self) -> None:`
  - Calls: `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `last_opened_dir`, `open_project`
- **MisoraApp.on_open_project.init_dir** (assignment, L17074–L17074)
  - Signature: `init_dir`
- **MisoraApp.on_open_project.target** (assignment, L17075–L17079)
  - Signature: `target`
- **MisoraApp.open_project** (function, L17083–L17219)
  - Signature: `def open_project(self, workspace_path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._save_active_document_state`, `MisoraApp._save_document_entry`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_scope_widgets`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`, `MisoraApp.open_file`, `restore_stable_locks`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_project`
  - `self`/`cls` attributes referenced: `_close_all_documents_without_prompt`, `_current_project_path`, `_dirty_state_changed`, `_find_open_doc_key`, `_flush_active_widget`, `_locked_box_uids`, `_refresh_opened_files_list`, `_resync_box_indices_from_uids`, `_save_active_document_state`, `_save_document_entry`, `_sync_edit_menu_states`, `_sync_scope_widgets`, `_update_top_header_title`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `lbl_status`, `logger`, `open_documents`, `open_file`, `scope_var`, `var_continuous_view`
- **MisoraApp.open_project.ws_path** (assignment, L17085–L17085)
  - Signature: `ws_path`
- **MisoraApp.open_project.ws_dir** (assignment, L17086–L17086)
  - Signature: `ws_dir`
- **MisoraApp.open_project.session** (assignment, L17088–L17088)
  - Signature: `session`
- **MisoraApp.open_project.resolved_entries** (assignment, L17094–L17094)
  - Signature: `resolved_entries`
- **MisoraApp.open_project.missing_labels** (assignment, L17095–L17095)
  - Signature: `missing_labels`
- **MisoraApp.open_project.resolved** (assignment, L17097–L17097)
  - Signature: `resolved`
- **MisoraApp.open_project.target_paths** (assignment, L17102–L17102)
  - Signature: `target_paths`
- **MisoraApp.open_project.diff_entries** (assignment, L17109–L17114)
  - Signature: `diff_entries`
- **MisoraApp.open_project.dlg** (assignment, L17115–L17115)
  - Signature: `dlg`
- **MisoraApp.open_project.choice** (assignment, L17116–L17116)
  - Signature: `choice`
- **MisoraApp.open_project.info** (assignment, L17121–L17121)
  - Signature: `info`
- **MisoraApp.open_project.is_doc_dirty** (assignment, L17122–L17124)
  - Signature: `is_doc_dirty`
- **MisoraApp.open_project.unresolved_notices** (assignment, L17130–L17130)
  - Signature: `unresolved_notices`
- **MisoraApp.open_project.opened_entries** (assignment, L17131–L17131)
  - Signature: `opened_entries`
- **MisoraApp.open_project.doc_key** (assignment, L17142–L17142)
  - Signature: `doc_key`
- **MisoraApp.open_project.doc_entry** (assignment, L17145–L17145)
  - Signature: `doc_entry`
- **MisoraApp.open_project.doc** (assignment, L17146–L17146)
  - Signature: `doc`
- **MisoraApp.open_project.orig_map** (assignment, L17147–L17147)
  - Signature: `orig_map`
- **MisoraApp.open_project.stable_pairs** (assignment, L17148–L17148)
  - Signature: `stable_pairs`
- **MisoraApp.open_project.msg** (assignment, L17176–L17176)
  - Signature: `msg`
- **MisoraApp.open_project.target_active** (assignment, L17183–L17183)
  - Signature: `target_active`
- **MisoraApp.open_project.target_active** (assignment, L17185–L17185)
  - Signature: `target_active`
- **MisoraApp.open_project.active_key** (assignment, L17194–L17194)
  - Signature: `active_key`
- **MisoraApp.open_project.notices** (assignment, L17207–L17207)
  - Signature: `notices`
- **MisoraApp.open_project.full_notice** (assignment, L17213–L17213)
  - Signature: `full_notice`
- **MisoraApp._on_results_right_click** (function, L17224–L17240)
  - Signature: `def _on_results_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
  - `self`/`cls` attributes referenced: `_result_line_map`, `_show_file_context_menu`, `active_search_results`, `txt_results`
- **MisoraApp._on_results_right_click.idx_str** (assignment, L17226–L17226)
  - Signature: `idx_str`
- **MisoraApp._on_results_right_click.line_no** (assignment, L17227–L17227)
  - Signature: `line_no`
- **MisoraApp._on_results_right_click.entry** (assignment, L17228–L17228)
  - Signature: `entry`
- **MisoraApp._on_results_right_click.target_path** (assignment, L17229–L17229)
  - Signature: `target_path`
- **MisoraApp._on_results_right_click.target_path** (assignment, L17233–L17233)
  - Signature: `target_path`
- **MisoraApp._on_results_right_click.res_idx** (assignment, L17235–L17235)
  - Signature: `res_idx`
- **MisoraApp._on_results_right_click.target_path** (assignment, L17237–L17237)
  - Signature: `target_path`
- **MisoraApp._on_opened_files_right_click** (function, L17242–L17249)
  - Signature: `def _on_opened_files_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
  - `self`/`cls` attributes referenced: `_show_file_context_menu`, `txt_opened_files`
- **MisoraApp._on_opened_files_right_click.idx_str** (assignment, L17244–L17244)
  - Signature: `idx_str`
- **MisoraApp._on_opened_files_right_click.line_no** (assignment, L17245–L17245)
  - Signature: `line_no`
- **MisoraApp._on_opened_files_right_click.fpath** (assignment, L17246–L17246)
  - Signature: `fpath`
- **MisoraApp._show_file_context_menu** (function, L17251–L17303)
  - Signature: `def _show_file_context_menu(self, event: tk.Event, target_path: Path) -> None:`
  - Calls: `Path`, `Path.exists`, `best_contrast_fg`, `bool`, `doc_info.get`, `isinstance`, `menu.add_cascade`, `menu.add_command`, `menu.add_separator`, `menu.grab_release`, `menu.tk_popup`, `open_with.add_command`, `open_with.add_separator`, `self.open_documents.get`, `target_path.suffix.lower`, `tk.Menu`
  - Called by: `MisoraApp._on_opened_files_right_click`, `MisoraApp._on_results_right_click`
  - `self`/`cls` attributes referenced: `close_all_files`, `close_all_unmodified`, `current_file_path`, `external_editor_path`, `notepadpp_path`, `on_save`, `open_documents`, `theme`
- **MisoraApp._show_file_context_menu.t** (assignment, L17253–L17253)
  - Signature: `t`
- **MisoraApp._show_file_context_menu.panel_fg** (assignment, L17254–L17254)
  - Signature: `panel_fg`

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
- Previous: `MisoraApp._prune_document_caches.is_active_match` (L16782–L16785)
- Next: `MisoraApp.on_open_paths_dialog` (L17549–L17751)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 16774–16797
```text
        if isinstance(latest_seq_map, dict) and uids_to_prune:
            for u in uids_to_prune:
                latest_seq_map.pop(u, None)

        last_ctx = getattr(self, "_mtl_all_last_ctx", None)
        if last_ctx is not None and _matches_ctx(last_ctx):
            self._mtl_all_last_ctx = None

        is_active_match = (
            (fp_str and str(getattr(self, "current_file_path", "") or "") == fp_str)
            or (doc is not None and getattr(self, "current_doc", None) is doc)
        )
        if is_active_match:
            self._mtl_all_selected_uid = None
            self._mtl_all_block_ranges = []
            self._mtl_all_last_ctx = None
            self._mtl_drawer_active_context = None
            if hasattr(self, "_mtl_drawer_latest_seq") and isinstance(self._mtl_drawer_latest_seq, dict):
                self._mtl_drawer_latest_seq.clear()

        if hasattr(self, "sync_manager") and self.sync_manager is not None and uids_to_prune:
            if hasattr(self.sync_manager, "unregister_jp_keys"):
                self.sync_manager.unregister_jp_keys(uids_to_prune)

```
### After — source lines 17549–17572
```text
    def on_open_paths_dialog(self) -> None:
        """Dialog to configure Backup Folder, Project/Mod Folder, Datamine Tool, External Editors, Config, and Debug Log."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Configure Paths, Backups & Folders")
        dlg.geometry("660x540")
        dlg.minsize(600, 480)
        dlg.transient(self)
        dlg.grab_set()
        dlg.configure(bg=t["bg_panel"])

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        # 1. Pack bottom button bar FIRST so it stays anchored and visible
        btn_bar = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=12)
        btn_bar.pack(side="bottom", fill="x")

        # 2. Main content frame
        content = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=12)
        content.pack(side="top", fill="both", expand=True)

        def make_row(parent, label_text: str, browse_cmd=None, open_cmd=None, browse_text="Browse..."):
            r = tk.Frame(parent, bg=t["bg_panel"])
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
