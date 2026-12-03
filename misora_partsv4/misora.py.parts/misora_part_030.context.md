# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `30` — original lines `14209:1` to `14671:3`
- Original byte range: `[ 667023, 689558 )`
- Exact source file: `misora_part_030_L14209-L14671.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5811` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_reload`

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
### `MisoraApp.on_reload` (function, L14209–L14211)
```text
    def on_reload(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    # -------------------------------------------------------------------------
    # Search Engine, Background Worker & Substring Result Highlighting
    # -------------------------------------------------------------------------
    def on_start_search(self) -> None:
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_reload** (function, L14209–L14211)
  - Signature: `def on_reload(self) -> None:`
  - Calls: `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `current_file_path`, `open_file`
- **MisoraApp.on_start_search** (function, L14216–L14360)
  - Signature: `def on_start_search(self) -> None:`
  - Calls: `MisoraApp._reset_search_results_state`, `MisoraApp._resolve_project_search_roots`, `MisoraApp._set_project_folder`, `MisoraApp._switch_dock_tab`
  - `self`/`cls` attributes referenced: `_is_searching`, `_process_search_queue`, `_progress_mgr`, `_reset_search_results_state`, `_resolve_project_search_roots`, `_run_background_search`, `_search_cancel_event`, `_search_poll_job`, `_search_seq`, `_search_thread`, `_set_project_folder`, `_switch_dock_tab`, `active_search_options`, `after`, `btn_cancel`, `btn_find`, `current_file_path`, `folder_path_var`, `lbl_results_title`, `logger`, `open_documents`, `scope_var`, `search_cancel_flag`, `search_var`, `selected_search_folder`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`, `winfo_exists`
- **MisoraApp.on_start_search.query** (assignment, L14220–L14220)
  - Signature: `query`
- **MisoraApp.on_start_search.flags** (assignment, L14227–L14227)
  - Signature: `flags`
- **MisoraApp.on_start_search.opts** (assignment, L14234–L14241)
  - Signature: `opts`
- **MisoraApp.on_start_search.scope** (assignment, L14244–L14244)
  - Signature: `scope`
- **MisoraApp.on_start_search.target_paths** (assignment, L14245–L14245)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.target_paths** (assignment, L14249–L14249)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.target_paths** (assignment, L14251–L14251)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.ent_val** (assignment, L14257–L14257)
  - Signature: `ent_val`
- **MisoraApp.on_start_search.target_paths** (assignment, L14261–L14261)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.fld** (assignment, L14263–L14263)
  - Signature: `fld`
- **MisoraApp.on_start_search.target_paths** (assignment, L14269–L14269)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.ent_val** (assignment, L14271–L14271)
  - Signature: `ent_val`
- **MisoraApp.on_start_search.active_proj** (assignment, L14274–L14274)
  - Signature: `active_proj`
- **MisoraApp.on_start_search.target_paths** (assignment, L14275–L14275)
  - Signature: `target_paths`
- **MisoraApp.on_start_search.cancel_event** (assignment, L14282–L14282)
  - Signature: `cancel_event`
- **MisoraApp.on_start_search.current_seq** (assignment, L14286–L14286)
  - Signature: `current_seq`
- **MisoraApp.on_start_search.mem_docs** (assignment, L14292–L14292)
  - Signature: `mem_docs`
- **MisoraApp.on_start_search.skip_paths** (assignment, L14293–L14293)
  - Signature: `skip_paths`
- **MisoraApp.on_start_search.initial_skipped** (assignment, L14294–L14294)
  - Signature: `initial_skipped`
- **MisoraApp.on_start_search.resolved_fp** (assignment, L14298–L14298)
  - Signature: `resolved_fp`
- **MisoraApp.on_start_search.orig_doc** (assignment, L14301–L14301)
  - Signature: `orig_doc`
- **MisoraApp.on_start_search.snap_records** (assignment, L14304–L14307)
  - Signature: `snap_records`
- **MisoraApp.on_start_search.txt_val** (assignment, L14316–L14316)
  - Signature: `txt_val`
- **MisoraApp.on_start_search.target_fn** (assignment, L14319–L14319)
  - Signature: `target_fn`
- **MisoraApp.on_start_search.eff** (assignment, L14322–L14322)
  - Signature: `eff`
- **MisoraApp.on_start_search.fn_to_check** (assignment, L14323–L14323)
  - Signature: `fn_to_check`
- **MisoraApp.on_start_search.sig** (assignment, L14324–L14324)
  - Signature: `sig`
- **MisoraApp.on_start_search.params** (assignment, L14325–L14325)
  - Signature: `params`
- **MisoraApp.on_start_search.has_varargs** (assignment, L14326–L14326)
  - Signature: `has_varargs`
- **MisoraApp.on_start_search.has_varkw** (assignment, L14327–L14327)
  - Signature: `has_varkw`
- **MisoraApp.on_start_search.t_args** (assignment, L14330–L14330)
  - Signature: `t_args`
- **MisoraApp.on_start_search.t_kwargs** (assignment, L14331–L14331)
  - Signature: `t_kwargs`
- **MisoraApp.on_start_search.t_args** (assignment, L14333–L14333)
  - Signature: `t_args`
- **MisoraApp.on_start_search.t_kwargs** (assignment, L14334–L14334)
  - Signature: `t_kwargs`
- **MisoraApp.on_start_search.t_args** (assignment, L14336–L14336)
  - Signature: `t_args`
- **MisoraApp.on_start_search.t_kwargs** (assignment, L14337–L14342)
  - Signature: `t_kwargs`
- **MisoraApp.on_start_search.avail_args** (assignment, L14344–L14344)
  - Signature: `avail_args`
- **MisoraApp.on_start_search.t_args** (assignment, L14345–L14345)
  - Signature: `t_args`
- **MisoraApp.on_start_search.t_kwargs** (assignment, L14346–L14346)
  - Signature: `t_kwargs`
- **MisoraApp.on_start_search.t_args** (assignment, L14348–L14348)
  - Signature: `t_args`
- **MisoraApp.on_start_search.t_kwargs** (assignment, L14349–L14349)
  - Signature: `t_kwargs`
- **MisoraApp.on_start_search.t** (assignment, L14351–L14356)
  - Signature: `t`
- **MisoraApp._reset_search_results_state** (function, L14362–L14372)
  - Signature: `def _reset_search_results_state(self) -> None:`
  - Calls: `self._file_group_lookup.clear`, `self._result_idx_to_line.clear`, `self._result_line_map.clear`, `self.active_search_results.clear`, `self.search_file_groups.clear`, `self.txt_results.config`, `self.txt_results.delete`
  - Called by: `MisoraApp.on_clear_search`, `MisoraApp.on_start_search`
  - `self`/`cls` attributes referenced: `_file_group_lookup`, `_result_idx_to_line`, `_result_line_map`, `_selected_result_idx`, `active_search_results`, `search_file_groups`, `txt_results`
- **MisoraApp.on_cancel_search** (function, L14374–L14384)
  - Signature: `def on_cancel_search(self) -> None:`
  - Calls: `getattr`, `hasattr`, `self._progress_mgr.cancel`, `self._search_cancel_event.set`, `self.btn_cancel.config`, `self.lbl_status.config`, `self.logger.info`
  - `self`/`cls` attributes referenced: `_is_searching`, `_progress_mgr`, `_search_cancel_event`, `btn_cancel`, `lbl_status`, `logger`, `search_cancel_flag`
- **MisoraApp._run_background_search** (function, L14386–L14476)
  - Signature: `def _run_background_search(          self,          paths: List[Path],          options: SearchOptions,          mem_docs: Optional[Dict[Path, Any]] = None,          search_seq: int = 1,          skip_paths: Optional[set] = None,          initial_skipped: Optional[List[Tuple[Path, str]]] =...`
  - Calls: `_put_queue_cancellable`
  - `self`/`cls` attributes referenced: `search_engine`, `search_queue`
- **MisoraApp._run_background_search.total_found** (assignment, L14397–L14397)
  - Signature: `total_found`
- **MisoraApp._run_background_search.skipped_entries** (assignment, L14398–L14398)
  - Signature: `skipped_entries`
- **MisoraApp._run_background_search._is_cancelled** (function, L14401–L14402)
  - Signature: `def _is_cancelled() -> bool:`
  - Calls: `bool`, `cancel_event.is_set`, `getattr`
- **MisoraApp._run_background_search._is_cancelled** (function, L14404–L14410)
  - Signature: `def _is_cancelled() -> bool:`
  - Calls: `bool`, `ev.is_set`, `getattr`
- **MisoraApp._run_background_search._is_cancelled.ev** (assignment, L14405–L14405)
  - Signature: `ev`
- **MisoraApp._run_background_search.on_prog** (function, L14412–L14424)
  - Signature: `def on_prog(cur, tot, filename):`
  - Calls: `_put_queue_cancellable`
  - `self`/`cls` attributes referenced: `_progress_mgr`, `search_queue`
- **MisoraApp._run_background_search.on_prog.frac** (assignment, L14416–L14416)
  - Signature: `frac`
- **MisoraApp._run_background_search.on_err** (function, L14426–L14427)
  - Signature: `def on_err(fp, reason):`
  - Calls: `Path`, `skipped_entries.append`, `str`
- **MisoraApp._run_background_search.resolved_target** (assignment, L14438–L14438)
  - Signature: `resolved_target`
- **MisoraApp._run_background_search.mem_doc** (assignment, L14441–L14441)
  - Signature: `mem_doc`
- **MisoraApp._run_background_search.mem_doc** (assignment, L14443–L14443)
  - Signature: `mem_doc`
- **MisoraApp._run_background_search.results** (assignment, L14444–L14450)
  - Signature: `results`
- **MisoraApp._run_background_search.results** (assignment, L14452–L14459)
  - Signature: `results`
- **MisoraApp._run_background_search.total_found** (assignment, L14460–L14460)
  - Signature: `total_found`
- **MisoraApp._process_search_queue** (function, L14478–L14588)
  - Signature: `def _process_search_queue(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`
  - `self`/`cls` attributes referenced: `_file_group_lookup`, `_highlight_continuous_matches`, `_highlight_dialogue_matches`, `_is_searching`, `_process_search_queue`, `_progress_mgr`, `_render_search_results`, `_search_poll_job`, `_search_seq`, `active_search_results`, `after`, `btn_cancel`, `btn_find`, `lbl_results_title`, `lbl_status`, `logger`, `progress_bar`, `search_file_groups`, `search_queue`, `var_continuous_view`, `var_preview_compiled`, `winfo_exists`
- **MisoraApp._process_search_queue.msg** (assignment, L14482–L14482)
  - Signature: `msg`
- **MisoraApp._process_search_queue.kind** (assignment, L14483–L14483)
  - Signature: `kind`
- **MisoraApp._process_search_queue.seq** (assignment, L14486–L14486)
  - Signature: `seq`
- **MisoraApp._process_search_queue.seq** (assignment, L14488–L14488)
  - Signature: `seq`
- **MisoraApp._process_search_queue.seq** (assignment, L14490–L14490)
  - Signature: `seq`
- **MisoraApp._process_search_queue.seq** (assignment, L14492–L14492)
  - Signature: `seq`
- **MisoraApp._process_search_queue.batch_results** (assignment, L14503–L14503)
  - Signature: `batch_results`
- **MisoraApp._process_search_queue.res_idx** (assignment, L14506–L14506)
  - Signature: `res_idx`
- **MisoraApp._process_search_queue.fkey** (assignment, L14508–L14508)
  - Signature: `fkey`
- **MisoraApp._process_search_queue.grp** (assignment, L14509–L14509)
  - Signature: `grp`
- **MisoraApp._process_search_queue.grp** (assignment, L14511–L14516)
  - Signature: `grp`
- **MisoraApp._process_search_queue.total** (assignment, L14524–L14524)
  - Signature: `total`
- **MisoraApp._process_search_queue.skipped** (assignment, L14525–L14525)
  - Signature: `skipped`
- **MisoraApp._process_search_queue.skip_count** (assignment, L14526–L14526)
  - Signature: `skip_count`
- **MisoraApp._process_search_queue.cancel_ev** (assignment, L14527–L14527)
  - Signature: `cancel_ev`
- **MisoraApp._process_search_queue.is_cancelled** (assignment, L14528–L14528)
  - Signature: `is_cancelled`
- **MisoraApp._process_search_queue.skip_info** (assignment, L14531–L14531)
  - Signature: `skip_info`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14533–L14533)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14537–L14537)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14540–L14540)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.skip_info** (assignment, L14542–L14542)
  - Signature: `skip_info`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14544–L14544)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.msg_seq** (assignment, L14549–L14549)
  - Signature: `msg_seq`
- **MisoraApp._process_search_queue.formatted_skipped** (assignment, L14558–L14563)
  - Signature: `formatted_skipped`
- **MisoraApp._process_search_queue.search_th** (assignment, L14579–L14579)
  - Signature: `search_th`
- **MisoraApp._process_search_queue.keep_polling** (assignment, L14580–L14584)
  - Signature: `keep_polling`
- **MisoraApp._render_search_results** (function, L14590–L14651)
  - Signature: `def _render_search_results(self) -> None:`
  - Calls: `len`, `max`, `self._result_idx_to_line.clear`, `self._result_line_map.clear`, `self.txt_results.config`, `self.txt_results.delete`, `self.txt_results.insert`, `self.txt_results.tag_add`, `self.txt_results.yview`, `self.txt_results.yview_moveto`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._process_search_queue`, `MisoraApp._select_result_index`
  - `self`/`cls` attributes referenced: `_result_idx_to_line`, `_result_line_map`, `_selected_result_idx`, `active_search_results`, `search_file_groups`, `txt_results`
- **MisoraApp._render_search_results.y_frac** (assignment, L14592–L14592)
  - Signature: `y_frac`
- **MisoraApp._render_search_results.line_no** (assignment, L14599–L14599)
  - Signature: `line_no`
- **MisoraApp._render_search_results.fp** (assignment, L14601–L14601)
  - Signature: `fp`
- **MisoraApp._render_search_results.indices** (assignment, L14602–L14602)
  - Signature: `indices`
- **MisoraApp._render_search_results.collapsed** (assignment, L14603–L14603)
  - Signature: `collapsed`
- **MisoraApp._render_search_results.arrow** (assignment, L14604–L14604)
  - Signature: `arrow`
- **MisoraApp._render_search_results.count_word** (assignment, L14605–L14605)
  - Signature: `count_word`
- **MisoraApp._render_search_results.header_text** (assignment, L14606–L14606)
  - Signature: `header_text`
- **MisoraApp._render_search_results.line_no** (assignment, L14610–L14610)
  - Signature: `line_no`
- **MisoraApp._render_search_results.r** (assignment, L14616–L14616)
  - Signature: `r`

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
- Previous: `MisoraApp._save_document_entry.orphan_uids` (L14181–L14181)
- Next: `MisoraApp._on_results_step` (L14672–L14683)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 14185–14208
```text
                        orig_jp_map=orig_by_uid,
                        backup_dir=backup_dir,
                    )
                    if orphan_uids:
                        self.logger.info(
                            "XUAT Sync",
                            f"Cleared {len(orphan_uids)} orphan modified box UID(s) for '{cur_p.name}' without active status mutation.",
                        )
                    clearable_uids, _clear_idx, _failed = self._clearable_xuat_sets(result, meta, extra_uids=orphan_uids)
                    entry["modified_box_uids"] = modified_uids - clearable_uids
                except Exception as e:
                    entry["modified_box_uids"] = modified_uids
                    self.logger.warning("XUAT Sync", f"Secondary XUAT sync failed for inactive doc: {e}")
            else:
                entry["modified_box_uids"] = set()

            self._refresh_opened_files_list()
            return True
        except Exception as exc:
            if restore_stale_on_fail and isinstance(entry, dict):
                entry["stale_disk_diverged"] = True
            self.logger.exception(f"Failed saving document entry '{cur_p}':", exc)
            return False

```
### After — source lines 14672–14695
```text
    def _on_results_step(self, delta: int) -> str:
        """Navigate up/down through visible search hits using keyboard arrow keys."""
        if not self.active_search_results:
            return "break"

        if self._selected_result_idx is None:
            next_idx = 0
        else:
            next_idx = max(0, min(len(self.active_search_results) - 1, self._selected_result_idx + delta))

        self._select_result_index(next_idx, jump=True)
        return "break"

    def _select_result_index(self, idx: int, jump: bool = True) -> None:
        """Highlight selected search row and jump to the matching file/box."""
        if not (0 <= idx < len(self.active_search_results)):
            return

        self._selected_result_idx = idx
        res = self.active_search_results[idx]

        grp = self._file_group_lookup.get(str(res.file_path))
        if grp and grp["collapsed"]:
            grp["collapsed"] = False
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
