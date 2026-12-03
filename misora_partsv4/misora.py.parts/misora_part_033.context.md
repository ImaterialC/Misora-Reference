# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `33` — original lines `15611:1` to `16080:3`
- Original byte range: `[ 736898, 762603 )`
- Exact source file: `misora_part_033_L15611-L16080.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `control_statement`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5771` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_replace_all`
- `MisoraApp.on_replace_all:else@L15283`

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
### `MisoraApp.on_replace_all` (function, L15255–L15886)
```text
    def on_replace_all(self) -> None:
        """Replace all occurrences in current file or across project/folder (BUG-24)."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        match_case = bool(getattr(self, "var_case", None) and self.var_case.get())
```
### `MisoraApp.on_replace_all:else@L15283` (control_block, L15441–L15886)
```text
            self._save_active_document_state()
            target_roots: List[Path] = []
            if scope == "folder":
                fp = self.folder_path_var.get().strip() or (str(self.selected_search_folder) if self.selected_search_folder else "")
                if fp and Path(fp).exists():
                    target_roots = [Path(fp)]
                else:
                    messagebox.showerror("Replace All", "Please select a valid folder for Folder scope.")
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_replace_all** (function, L15255–L15886)
  - Signature: `def on_replace_all(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._box_structural_signature`, `MisoraApp._dirty_state_changed`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._mark_document_dirty`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._replace_box_preserving_segments`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._save_active_document_state`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`, `make_collision_resistant_backup_path`, `write_atomic_utf8`
  - `self`/`cls` attributes referenced: `_apply_compiled_replacement`, `_box_structural_signature`, `_dirty_state_changed`, `_extract_or_compute_bundle_fingerprint`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_get_backup_dir`, `_locked_box_uids`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_original_jp_by_uid`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_replace_box_preserving_segments`, `_resync_box_indices_from_uids`, `_save_active_document_state`, `_snapshot_and_remap_doc_metadata`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `folder_path_var`, `is_box0_active`, `is_box_locked`, `is_dirty`, `lbl_status`, `logger`, `open_documents`, `replace_var`, `scope_var`, `search_var`, `selected_search_folder`, `set_status`, `show_toast`, `undo_journal`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`, `xuat_search_roots`
- **MisoraApp.on_replace_all.confirm_msg** (assignment, L15611–L15611)
  - Signature: `confirm_msg`
- **MisoraApp.on_replace_all.ans** (assignment, L15612–L15617)
  - Signature: `ans`
- **MisoraApp.on_replace_all.replaced_files_count** (assignment, L15621–L15621)
  - Signature: `replaced_files_count`
- **MisoraApp.on_replace_all.per_file_deltas** (assignment, L15622–L15622)
  - Signature: `per_file_deltas`
- **MisoraApp.on_replace_all.replace_errors** (assignment, L15623–L15623)
  - Signature: `replace_errors`
- **MisoraApp.on_replace_all.refresh_errors** (assignment, L15624–L15624)
  - Signature: `refresh_errors`
- **MisoraApp.on_replace_all.cross_segment_skipped_count** (assignment, L15625–L15625)
  - Signature: `cross_segment_skipped_count`
- **MisoraApp.on_replace_all.pre_replace_snapshots** (assignment, L15626–L15626)
  - Signature: `pre_replace_snapshots`
- **MisoraApp.on_replace_all.dirty_open_set** (assignment, L15627–L15627)
  - Signature: `dirty_open_set`
- **MisoraApp.on_replace_all.bundle_env** (assignment, L15632–L15632)
  - Signature: `bundle_env`
- **MisoraApp.on_replace_all.rep_fp** (assignment, L15635–L15635)
  - Signature: `rep_fp`
- **MisoraApp.on_replace_all.open_k** (assignment, L15636–L15636)
  - Signature: `open_k`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15637–L15637)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.entry** (assignment, L15639–L15639)
  - Signature: `entry`
- **MisoraApp.on_replace_all.old_doc** (assignment, L15640–L15640)
  - Signature: `old_doc`
- **MisoraApp.on_replace_all.old_locked_uids** (assignment, L15641–L15641)
  - Signature: `old_locked_uids`
- **MisoraApp.on_replace_all.old_jp_by_uid** (assignment, L15642–L15642)
  - Signature: `old_jp_by_uid`
- **MisoraApp.on_replace_all.old_modified_uids** (assignment, L15643–L15643)
  - Signature: `old_modified_uids`
- **MisoraApp.on_replace_all.was_dirty** (assignment, L15644–L15644)
  - Signature: `was_dirty`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15658–L15658)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15667–L15667)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.modified** (assignment, L15669–L15669)
  - Signature: `modified`
- **MisoraApp.on_replace_all.b_uid** (assignment, L15671–L15671)
  - Signature: `b_uid`
- **MisoraApp.on_replace_all.cross_segment_skipped_count** (assignment, L15683–L15683)
  - Signature: `cross_segment_skipped_count`
- **MisoraApp.on_replace_all.modified** (assignment, L15685–L15685)
  - Signature: `modified`
- **MisoraApp.on_replace_all.bak_dir** (assignment, L15688–L15688)
  - Signature: `bak_dir`
- **MisoraApp.on_replace_all.orig_bak_path** (assignment, L15689–L15689)
  - Signature: `orig_bak_path`
- **MisoraApp.on_replace_all.mod_bak_path** (assignment, L15701–L15701)
  - Signature: `mod_bak_path`
- **MisoraApp.on_replace_all.replaced_files_count** (assignment, L15708–L15708)
  - Signature: `replaced_files_count`
- **MisoraApp.on_replace_all.decoded** (assignment, L15713–L15713)
  - Signature: `decoded`
- **MisoraApp.on_replace_all.old_txt** (assignment, L15714–L15714)
  - Signature: `old_txt`
- **MisoraApp.on_replace_all.bak_dir** (assignment, L15719–L15719)
  - Signature: `bak_dir`
- **MisoraApp.on_replace_all.bak_path** (assignment, L15720–L15720)
  - Signature: `bak_path`
- **MisoraApp.on_replace_all.replaced_files_count** (assignment, L15733–L15733)
  - Signature: `replaced_files_count`
- **MisoraApp.on_replace_all.fpath_str** (assignment, L15741–L15741)
  - Signature: `fpath_str`
- **MisoraApp.on_replace_all.fp** (assignment, L15742–L15742)
  - Signature: `fp`
- **MisoraApp.on_replace_all.open_k** (assignment, L15743–L15743)
  - Signature: `open_k`
- **MisoraApp.on_replace_all.entry** (assignment, L15745–L15745)
  - Signature: `entry`
- **MisoraApp.on_replace_all.is_bdl** (assignment, L15746–L15746)
  - Signature: `is_bdl`
- **MisoraApp.on_replace_all.new_fp** (assignment, L15750–L15750)
  - Signature: `new_fp`
- **MisoraApp.on_replace_all.snap** (assignment, L15751–L15751)
  - Signature: `snap`
- **MisoraApp.on_replace_all.old_doc** (assignment, L15752–L15752)
  - Signature: `old_doc`
- **MisoraApp.on_replace_all.old_env** (assignment, L15753–L15753)
  - Signature: `old_env`
- **MisoraApp.on_replace_all.old_jp_map** (assignment, L15754–L15754)
  - Signature: `old_jp_map`
- **MisoraApp.on_replace_all.old_uids_set** (assignment, L15755–L15755)
  - Signature: `old_uids_set`
- **MisoraApp.on_replace_all.ou** (assignment, L15762–L15762)
  - Signature: `ou`
- **MisoraApp.on_replace_all.old_uids** (assignment, L15765–L15765)
  - Signature: `old_uids`
- **MisoraApp.on_replace_all.expected_doc** (assignment, L15767–L15767)
  - Signature: `expected_doc`
- **MisoraApp.on_replace_all.was_dirty** (assignment, L15768–L15768)
  - Signature: `was_dirty`
- **MisoraApp.on_replace_all.new_locked_uids** (assignment, L15782–L15782)
  - Signature: `new_locked_uids`
- **MisoraApp.on_replace_all.new_jp_by_uid** (assignment, L15783–L15787)
  - Signature: `new_jp_by_uid`
- **MisoraApp.on_replace_all.new_mod_uids** (assignment, L15788–L15788)
  - Signature: `new_mod_uids`
- **MisoraApp.on_replace_all.has_prune** (assignment, L15790–L15790)
  - Signature: `has_prune`
- **MisoraApp.on_replace_all.sync_mgr** (assignment, L15796–L15796)
  - Signature: `sync_mgr`
- **MisoraApp.on_replace_all.new_txt** (assignment, L15842–L15842)
  - Signature: `new_txt`
- **MisoraApp.on_replace_all.all_issues** (assignment, L15863–L15863)
  - Signature: `all_issues`
- **MisoraApp.on_replace_all.status_msg** (assignment, L15864–L15864)
  - Signature: `status_msg`
- **MisoraApp.on_replace_all.summary_msg** (assignment, L15865–L15865)
  - Signature: `summary_msg`
- **MisoraApp.on_replace_all.status_msg** (assignment, L15867–L15867)
  - Signature: `status_msg`
- **MisoraApp.on_replace_all.summary_msg** (assignment, L15868–L15871)
  - Signature: `summary_msg`
- **MisoraApp.on_replace_all.issue_lines** (assignment, L15873–L15873)
  - Signature: `issue_lines`
- **MisoraApp.on_replace_all.issue_lines** (assignment, L15875–L15875)
  - Signature: `issue_lines`
- **MisoraApp.on_replace_all.status_msg** (assignment, L15876–L15876)
  - Signature: `status_msg`
- **MisoraApp.on_replace_all.summary_msg** (assignment, L15877–L15877)
  - Signature: `summary_msg`
- **MisoraApp._restore_failed_undo_op** (function, L15891–L15907)
  - Signature: `def _restore_failed_undo_op(self, cur_fp: Optional[str], op: Any, was_undo: bool) -> None:`
  - Calls: `getattr`, `hasattr`, `journal._get_state`, `state.redo_stack.append`, `state.redo_stack.pop`, `state.undo_stack.append`, `state.undo_stack.pop`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
- **MisoraApp._restore_failed_undo_op.journal** (assignment, L15893–L15893)
  - Signature: `journal`
- **MisoraApp._restore_failed_undo_op.state** (assignment, L15897–L15897)
  - Signature: `state`
- **MisoraApp.on_undo** (function, L15909–L15967)
  - Signature: `def on_undo(self) -> None:`
  - Calls: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._dirty_state_changed`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._restore_failed_undo_op`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._shortcut_undo`
  - `self`/`cls` attributes referenced: `_apply_delta`, `_commit_widget_edit`, `_confirm_closed_files_for_op`, `_dirty_state_changed`, `_evaluate_checkpoints_for_op`, `_flush_quick_edit_session`, `_restore_failed_undo_op`, `_sync_clean_view_to_current_box`, `_sync_edit_menu_states`, `_update_views`, `current_file_path`, `lbl_status`, `logger`, `set_status`, `undo_journal`
- **MisoraApp.on_undo.cur_fp** (assignment, L15913–L15913)
  - Signature: `cur_fp`
- **MisoraApp.on_undo.state** (assignment, L15917–L15917)
  - Signature: `state`
- **MisoraApp.on_undo.next_op** (assignment, L15918–L15918)
  - Signature: `next_op`
- **MisoraApp.on_undo.op** (assignment, L15924–L15924)
  - Signature: `op`
- **MisoraApp.on_undo.applied_count** (assignment, L15928–L15928)
  - Signature: `applied_count`
- **MisoraApp.on_undo.msg** (assignment, L15938–L15938)
  - Signature: `msg`
- **MisoraApp.on_undo.applied_count** (assignment, L15946–L15946)
  - Signature: `applied_count`
- **MisoraApp.on_undo.msg** (assignment, L15953–L15953)
  - Signature: `msg`
- **MisoraApp.on_redo** (function, L15969–L16027)
  - Signature: `def on_redo(self) -> None:`
  - Calls: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._dirty_state_changed`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._restore_failed_undo_op`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._shortcut_redo`
  - `self`/`cls` attributes referenced: `_apply_delta`, `_commit_widget_edit`, `_confirm_closed_files_for_op`, `_dirty_state_changed`, `_evaluate_checkpoints_for_op`, `_flush_quick_edit_session`, `_restore_failed_undo_op`, `_sync_clean_view_to_current_box`, `_sync_edit_menu_states`, `_update_views`, `current_file_path`, `lbl_status`, `logger`, `set_status`, `undo_journal`
- **MisoraApp.on_redo.cur_fp** (assignment, L15973–L15973)
  - Signature: `cur_fp`
- **MisoraApp.on_redo.state** (assignment, L15977–L15977)
  - Signature: `state`
- **MisoraApp.on_redo.next_op** (assignment, L15978–L15978)
  - Signature: `next_op`
- **MisoraApp.on_redo.op** (assignment, L15984–L15984)
  - Signature: `op`
- **MisoraApp.on_redo.applied_count** (assignment, L15988–L15988)
  - Signature: `applied_count`
- **MisoraApp.on_redo.msg** (assignment, L15998–L15998)
  - Signature: `msg`
- **MisoraApp.on_redo.applied_count** (assignment, L16006–L16006)
  - Signature: `applied_count`
- **MisoraApp.on_redo.msg** (assignment, L16013–L16013)
  - Signature: `msg`
- **MisoraApp._restore_bundle_atomic** (function, L16029–L16058)
  - Signature: `@staticmethod      def _restore_bundle_atomic(src_bak_path: Union[str, Path], dst_path: Path) -> None:`
  - Calls: `FileNotFoundError`, `Path`, `dst_path.parent.mkdir`, `dst_path.with_name`, `os.getpid`, `os.replace`, `range`, `shutil.copy2`, `src_p.is_file`, `time.sleep`, `time.time_ns`, `tmp_path.exists`, `tmp_path.unlink`
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._restore_bundle_atomic.src_p** (assignment, L16032–L16032)
  - Signature: `src_p`
- **MisoraApp._restore_bundle_atomic.tmp_path** (assignment, L16036–L16036)
  - Signature: `tmp_path`
- **MisoraApp._restore_bundle_atomic.retries** (assignment, L16038–L16038)
  - Signature: `retries`
- **MisoraApp._ensure_delta_target_active** (function, L16060–L16079)
  - Signature: `def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp.open_file`, `MisoraApp.set_status`
  - Called by: `MisoraApp._apply_delta`
  - `self`/`cls` attributes referenced: `_norm_meta_path_key`, `logger`, `open_file`, `set_status`
- **MisoraApp._ensure_delta_target_active.target_norm** (assignment, L16064–L16064)
  - Signature: `target_norm`
- **MisoraApp._ensure_delta_target_active.cur_path** (assignment, L16065–L16065)
  - Signature: `cur_path`
- **MisoraApp._ensure_delta_target_active.cur_norm** (assignment, L16066–L16066)
  - Signature: `cur_norm`
- **MisoraApp._ensure_delta_target_active.opened** (assignment, L16069–L16069)
  - Signature: `opened`
- **MisoraApp._ensure_delta_target_active.new_cur** (assignment, L16070–L16070)
  - Signature: `new_cur`
- **MisoraApp._ensure_delta_target_active.new_norm** (assignment, L16071–L16071)
  - Signature: `new_norm`
- **MisoraApp._ensure_delta_target_active.msg** (assignment, L16073–L16073)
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
- Previous: `MisoraApp.on_replace_all.confirm_msg` (L15607–L15610)
- Next: `MisoraApp._sync_open_bundle_after_disk_restore` (L16081–L16163)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 15587–15610
```text
                    f"The following {len(dirty_open)} open document(s) have unsaved changes that would be overwritten by Replace All:\n\n"
                    f"{dirty_list}\n\n"
                    f"Proceed and overwrite these unsaved changes?",
                    default=messagebox.NO,
                    icon=messagebox.WARNING,
                )
                if not ans:
                    self.lbl_status.config(text="Replace All cancelled: open documents have unsaved changes.")
                    return

            confirm_msg = (
                f"Replace All across multiple files:\n\n"
                f"Search query: '{find_text}'\n"
                f"Replacement:  '{replace_text}'\n\n"
                f"Found ~{total_matches} match(es) across {len(matching_files)} file(s)."
            )
            if scan_errors:
                err_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in scan_errors[:5])
                if len(scan_errors) > 5:
                    err_lines += f"\n  ... and {len(scan_errors) - 5} more (see log)"
                confirm_msg += (
                    f"\n\nWarning: {len(scan_errors)} file(s) failed scan/verification and will be skipped:\n"
                    f"{err_lines}"
                )
```
### After — source lines 16081–16104
```text
    def _sync_open_bundle_after_disk_restore(
        self, open_k: Path, fp: Path, active_k: Optional[Path]
    ) -> Tuple[bool, bool]:
        """Reload open bundle entry after disk restore; set stale_disk_diverged on failure (MAP-012/013, DEC-21)."""
        entry = self.open_documents[open_k]
        try:
            b_doc, b_env, b_obj, _ = load_bundle_story(fp)
            new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, fp)
            old_doc = entry.get("doc")
            old_env = entry.get("env")
            old_jp_map = entry.get("original_jp_by_uid", {})
            old_jp_uids = old_jp_map.keys() if isinstance(old_jp_map, dict) else ()
            old_locked = set(entry.get("locked_box_uids", set()) or ())
            if old_doc is not None and hasattr(self, "_snapshot_and_remap_doc_metadata"):
                old_boxes = getattr(old_doc, "boxes", None) or []
                new_boxes = getattr(b_doc, "boxes", None) or []
                allow_mismatch = (not old_locked) and (len(old_boxes) != len(new_boxes))
                remap_ok, new_locked_uids, new_jp_by_uid, _, remap_err = self._snapshot_and_remap_doc_metadata(
                    old_doc,
                    entry,
                    b_doc,
                    expected_doc=b_doc,
                    allow_unlocked_mismatch=allow_mismatch,
                )
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
