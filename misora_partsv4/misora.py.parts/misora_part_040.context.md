# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `40` — original lines `19001:1` to `19471:3`
- Original byte range: `[ 907457, 930213 )`
- Exact source file: `misora_part_040_L19001-L19471.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5472` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_mtl_all_script_translate_all`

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
### `MisoraApp._on_mtl_all_script_translate_all` (function, L19001–L19192)
```text
    def _on_mtl_all_script_translate_all(self) -> None:
        """Batch-translate all unlocked, non-empty boxes using bounded workers + finite pending backpressure (BUG-02)."""
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document to translate.")
            return
        eng = self.var_mtl_all_engine.get()

```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_mtl_all_script_translate_all** (function, L19001–L19192)
  - Signature: `def _on_mtl_all_script_translate_all(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._is_mtl_empty_or_punct`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_PAID_ENGINES`, `_cancel_mtl_all_batch`, `_is_mtl_empty_or_punct`, `_mtl_all_batch_cancel`, `_mtl_all_batch_gen`, `_mtl_all_ctx_key`, `_mtl_all_executor`, `_mtl_all_req_seqs`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_batch_pending`, `_mtl_drawer_cache`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `_mtl_drawer_req_seq`, `_poll_mtl_drawer_queue`, `_refresh_mtl_all_script_view`, `after`, `current_file_path`, `is_box_locked`, `mtl_config`, `show_toast`, `var_mtl_all_engine`, `winfo_exists`
- **MisoraApp._on_mtl_all_script_translate_all.doc** (assignment, L19003–L19003)
  - Signature: `doc`
- **MisoraApp._on_mtl_all_script_translate_all.eng** (assignment, L19007–L19007)
  - Signature: `eng`
- **MisoraApp._on_mtl_all_script_translate_all.uncached_count** (assignment, L19010–L19010)
  - Signature: `uncached_count`
- **MisoraApp._on_mtl_all_script_translate_all.uncached_count** (assignment, L19015–L19015)
  - Signature: `uncached_count`
- **MisoraApp._on_mtl_all_script_translate_all.ok** (assignment, L19017–L19021)
  - Signature: `ok`
- **MisoraApp._on_mtl_all_script_translate_all.batch_cancel** (assignment, L19026–L19026)
  - Signature: `batch_cancel`
- **MisoraApp._on_mtl_all_script_translate_all.batch_gen** (assignment, L19028–L19028)
  - Signature: `batch_gen`
- **MisoraApp._on_mtl_all_script_translate_all.file_p_str** (assignment, L19030–L19030)
  - Signature: `file_p_str`
- **MisoraApp._on_mtl_all_script_translate_all.doc_id** (assignment, L19031–L19031)
  - Signature: `doc_id`
- **MisoraApp._on_mtl_all_script_translate_all.xuat_cache** (assignment, L19032–L19032)
  - Signature: `xuat_cache`
- **MisoraApp._on_mtl_all_script_translate_all.base_cfg** (assignment, L19033–L19033)
  - Signature: `base_cfg`
- **MisoraApp._on_mtl_all_script_translate_all.tasks** (assignment, L19037–L19037)
  - Signature: `tasks`
- **MisoraApp._on_mtl_all_script_translate_all.b_uid** (assignment, L19039–L19039)
  - Signature: `b_uid`
- **MisoraApp._on_mtl_all_script_translate_all.ctx** (assignment, L19040–L19040)
  - Signature: `ctx`
- **MisoraApp._on_mtl_all_script_translate_all.orig_text** (assignment, L19041–L19041)
  - Signature: `orig_text`
- **MisoraApp._on_mtl_all_script_translate_all.src_hash** (assignment, L19048–L19048)
  - Signature: `src_hash`
- **MisoraApp._on_mtl_all_script_translate_all.req_seq** (assignment, L19057–L19057)
  - Signature: `req_seq`
- **MisoraApp._on_mtl_all_script_translate_all.req_meta** (assignment, L19059–L19059)
  - Signature: `req_meta`
- **MisoraApp._on_mtl_all_script_translate_all.out_q** (assignment, L19064–L19064)
  - Signature: `out_q`
- **MisoraApp._on_mtl_all_script_translate_all.use_monkeypatched_async** (assignment, L19065–L19065)
  - Signature: `use_monkeypatched_async`
- **MisoraApp._on_mtl_all_script_translate_all.pending_sem** (assignment, L19066–L19066)
  - Signature: `pending_sem`
- **MisoraApp._on_mtl_all_script_translate_all.worker_local** (assignment, L19067–L19067)
  - Signature: `worker_local`
- **MisoraApp._on_mtl_all_script_translate_all._run_one** (function, L19069–L19099)
  - Signature: `def _run_one(orig_text: str, req_meta: Tuple[Any, ...]) -> None:`
  - Calls: `MTLEngine`, `batch_cancel.is_set`, `batch_cancel.wait`, `engine.translate`, `float`, `getattr`, `isinstance`, `out_q.put`, `pending_sem.release`, `str`, `t.is_alive`, `t.join`, `translate_async`
- **MisoraApp._on_mtl_all_script_translate_all._run_one.count** (assignment, L19073–L19073)
  - Signature: `count`
- **MisoraApp._on_mtl_all_script_translate_all._run_one.delay** (assignment, L19074–L19074)
  - Signature: `delay`
- **MisoraApp._on_mtl_all_script_translate_all._run_one.t** (assignment, L19080–L19086)
  - Signature: `t`
- **MisoraApp._on_mtl_all_script_translate_all._run_one.engine** (assignment, L19091–L19091)
  - Signature: `engine`
- **MisoraApp._on_mtl_all_script_translate_all._run_one.res** (assignment, L19092–L19092)
  - Signature: `res`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool** (class, L19101–L19159)
  - Signature: `class _DaemonMTLPool`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__** (function, L19104–L19117)
  - Signature: `def __init__(self, max_workers: int, cancel_ev: threading.Event):`
  - Calls: `queue.Queue`, `range`, `self._workers.append`, `t.start`, `threading.Event`, `threading.Thread`
  - `self`/`cls` attributes referenced: `_batch_cancel`, `_cancel_ev`, `_q`, `_shutdown_ev`, `_worker_loop`, `_workers`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__.t** (assignment, L19111–L19115)
  - Signature: `t`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool._worker_loop** (function, L19119–L19134)
  - Signature: `def _worker_loop(self) -> None:`
  - Calls: `fn`, `self._cancel_ev.is_set`, `self._q.empty`, `self._q.get`, `self._shutdown_ev.is_set`
  - `self`/`cls` attributes referenced: `_cancel_ev`, `_q`, `_shutdown_ev`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit** (function, L19136–L19145)
  - Signature: `def submit(self, fn: Any, *args: Any) -> None:`
  - Calls: `RuntimeError`, `self._cancel_ev.is_set`, `self._q.put`, `self._shutdown_ev.is_set`
  - Called by: `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
  - `self`/`cls` attributes referenced: `_cancel_ev`, `_q`, `_shutdown_ev`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown** (function, L19147–L19159)
  - Signature: `def shutdown(self, wait: bool = False, cancel_futures: bool = False) -> None:`
  - Calls: `self._cancel_ev.set`, `self._q.empty`, `self._q.get_nowait`, `self._shutdown_ev.set`, `t.is_alive`, `t.join`
  - Called by: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
  - `self`/`cls` attributes referenced: `_cancel_ev`, `_q`, `_shutdown_ev`, `_workers`
- **MisoraApp._on_mtl_all_script_translate_all.executor** (assignment, L19161–L19161)
  - Signature: `executor`
- **MisoraApp._on_mtl_all_script_translate_all._dispatch_loop** (function, L19164–L19186)
  - Signature: `def _dispatch_loop() -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`, `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit`
  - `self`/`cls` attributes referenced: `_mtl_all_executor`
- **MisoraApp._on_mtl_all_script_apply_all** (function, L19194–L19271)
  - Signature: `def _on_mtl_all_script_apply_all(self) -> int:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_find_box_index_by_uid`, `_flush_mtl_all_scratchpad`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_boxes`, `_mtl_all_ctx_key`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_drawer_cache`, `_update_views`, `current_file_path`, `is_box_locked`, `logger`, `show_toast`, `undo_journal`, `var_mtl_all_engine`
- **MisoraApp._on_mtl_all_script_apply_all.doc** (assignment, L19198–L19198)
  - Signature: `doc`
- **MisoraApp._on_mtl_all_script_apply_all.eng** (assignment, L19202–L19202)
  - Signature: `eng`
- **MisoraApp._on_mtl_all_script_apply_all.candidates** (assignment, L19204–L19204)
  - Signature: `candidates`
- **MisoraApp._on_mtl_all_script_apply_all.b_uid** (assignment, L19208–L19208)
  - Signature: `b_uid`
- **MisoraApp._on_mtl_all_script_apply_all.ctx** (assignment, L19209–L19209)
  - Signature: `ctx`
- **MisoraApp._on_mtl_all_script_apply_all.st** (assignment, L19210–L19210)
  - Signature: `st`
- **MisoraApp._on_mtl_all_script_apply_all.tr_text** (assignment, L19213–L19213)
  - Signature: `tr_text`
- **MisoraApp._on_mtl_all_script_apply_all.src_hash** (assignment, L19215–L19215)
  - Signature: `src_hash`
- **MisoraApp._on_mtl_all_script_apply_all.tr_text** (assignment, L19217–L19217)
  - Signature: `tr_text`
- **MisoraApp._on_mtl_all_script_apply_all.applied_count** (assignment, L19226–L19226)
  - Signature: `applied_count`
- **MisoraApp._on_mtl_all_script_apply_all.found** (assignment, L19230–L19230)
  - Signature: `found`
- **MisoraApp._on_mtl_all_script_apply_all.old_sp** (assignment, L19236–L19236)
  - Signature: `old_sp`
- **MisoraApp._on_mtl_all_script_apply_all.old_tx** (assignment, L19237–L19237)
  - Signature: `old_tx`
- **MisoraApp._on_mtl_all_script_apply_all.old_segs** (assignment, L19238–L19238)
  - Signature: `old_segs`
- **MisoraApp._on_mtl_all_script_apply_all.new_segs** (assignment, L19244–L19244)
  - Signature: `new_segs`
- **MisoraApp._on_mtl_all_script_apply_all.applied_count** (assignment, L19260–L19260)
  - Signature: `applied_count`
- **MisoraApp.on_translate_current_box** (function, L19273–L19319)
  - Signature: `def on_translate_current_box(self) -> None:`
  - Calls: `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_mtl_pending`, `_mtl_poll_job`, `_mtl_queue`, `_mtl_request_seq`, `_poll_mtl_queue`, `after`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `mtl_config`, `show_toast`, `winfo_exists`
- **MisoraApp.on_translate_current_box.b_idx** (assignment, L19278–L19278)
  - Signature: `b_idx`
- **MisoraApp.on_translate_current_box.box** (assignment, L19284–L19284)
  - Signature: `box`
- **MisoraApp.on_translate_current_box.orig_text** (assignment, L19285–L19285)
  - Signature: `orig_text`
- **MisoraApp.on_translate_current_box.engine_name** (assignment, L19290–L19290)
  - Signature: `engine_name`
- **MisoraApp.on_translate_current_box.b_uid** (assignment, L19294–L19294)
  - Signature: `b_uid`
- **MisoraApp.on_translate_current_box.doc_id** (assignment, L19295–L19295)
  - Signature: `doc_id`
- **MisoraApp.on_translate_current_box.file_path_str** (assignment, L19296–L19296)
  - Signature: `file_path_str`
- **MisoraApp.on_translate_current_box.src_hash** (assignment, L19297–L19297)
  - Signature: `src_hash`
- **MisoraApp.on_translate_current_box.req_seq** (assignment, L19299–L19299)
  - Signature: `req_seq`
- **MisoraApp.on_translate_current_box.req_meta** (assignment, L19300–L19300)
  - Signature: `req_meta`
- **MisoraApp.on_translate_current_box.mtl_q** (assignment, L19302–L19302)
  - Signature: `mtl_q`
- **MisoraApp.on_translate_current_box.on_success** (function, L19304–L19305)
  - Signature: `def on_success(result: str):`
  - Calls: `mtl_q.put`
- **MisoraApp.on_translate_current_box.on_error** (function, L19307–L19308)
  - Signature: `def on_error(err: str):`
  - Calls: `mtl_q.put`, `str`
- **MisoraApp._poll_mtl_queue** (function, L19321–L19428)
  - Signature: `def _poll_mtl_queue(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_flush_quick_edit_session`, `_latest_applied_mtl_seq`, `_mark_document_dirty`, `_modified_boxes`, `_mtl_pending`, `_mtl_poll_job`, `_mtl_queue`, `_poll_mtl_queue`, `_update_views`, `after`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `mtl_config`, `show_toast`, `undo_journal`, `winfo_exists`
- **MisoraApp._poll_mtl_queue.msg** (assignment, L19329–L19329)
  - Signature: `msg`
- **MisoraApp._poll_mtl_queue.kind** (assignment, L19331–L19331)
  - Signature: `kind`
- **MisoraApp._poll_mtl_queue.engine_name** (assignment, L19337–L19337)
  - Signature: `engine_name`
- **MisoraApp._poll_mtl_queue.found_idx** (assignment, L19349–L19349)
  - Signature: `found_idx`
- **MisoraApp._poll_mtl_queue.found_idx** (assignment, L19353–L19353)
  - Signature: `found_idx`
- **MisoraApp._poll_mtl_queue.target_box** (assignment, L19360–L19360)
  - Signature: `target_box`
- **MisoraApp._poll_mtl_queue.curr_hash** (assignment, L19361–L19361)
  - Signature: `curr_hash`
- **MisoraApp._poll_mtl_queue.latest_seq** (assignment, L19372–L19372)
  - Signature: `latest_seq`
- **MisoraApp._poll_mtl_queue.old_speaker** (assignment, L19380–L19380)
  - Signature: `old_speaker`
- **MisoraApp._poll_mtl_queue.old_text** (assignment, L19381–L19381)
  - Signature: `old_text`
- **MisoraApp._poll_mtl_queue.old_segs** (assignment, L19382–L19382)
  - Signature: `old_segs`
- **MisoraApp._poll_mtl_queue.new_box** (assignment, L19384–L19384)
  - Signature: `new_box`
- **MisoraApp._poll_mtl_queue.new_segs** (assignment, L19385–L19385)
  - Signature: `new_segs`
- **MisoraApp._poll_mtl_queue.engine_name** (assignment, L19413–L19413)
  - Signature: `engine_name`
- **MisoraApp.on_batch_translate** (function, L19430–L19435)
  - Signature: `def on_batch_translate(self) -> None:`
  - Calls: `BatchTranslateDialog`, `messagebox.showwarning`
  - `self`/`cls` attributes referenced: `current_doc`
- **MisoraApp.on_copy_ai_prompt** (function, L19437–L19470)
  - Signature: `def on_copy_ai_prompt(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `current_doc`, `lbl_status`, `mtl_config`, `safe_clipboard_set`, `set_status`, `show_toast`
- **MisoraApp.on_copy_ai_prompt.lines** (assignment, L19444–L19444)
  - Signature: `lines`
- **MisoraApp.on_copy_ai_prompt.hdr** (assignment, L19446–L19446)
  - Signature: `hdr`
- **MisoraApp.on_copy_ai_prompt.csif_body** (assignment, L19460–L19460)
  - Signature: `csif_body`
- **MisoraApp.on_copy_ai_prompt.full_prompt** (assignment, L19463–L19463)
  - Signature: `full_prompt`
- **MisoraApp.on_copy_ai_prompt.box_count** (assignment, L19468–L19468)
  - Signature: `box_count`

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
- Previous: `MisoraApp._on_mtl_all_script_apply_selected.new_segs` (L18979–L18979)
- Next: `MisoraApp._show_paste_preview_and_apply` (L19472–L19818)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 18977–19000
```text
            return False

        new_segs = [s.text for s in doc.boxes[b_idx].segs]
        self.undo_journal.record(
            BoxEditDelta(
                box_index=b_idx,
                old_speaker=old_sp,
                new_speaker=old_sp,
                old_text=old_tx,
                new_text=new_text,
                file_path=str(self.current_file_path) if self.current_file_path else "",
                box_uid=box_uid,
                source="mtl",
                old_seg_texts=old_segs,
                new_seg_texts=new_segs,
            )
        )
        self._modified_boxes.add(b_idx)
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()
        self.show_toast(f"✓ Applied translation to Box {b_idx + 1}")
        return True

```
### After — source lines 19472–19495
```text
    def _show_paste_preview_and_apply(
        self,
        script_text: str,
        source_label: str = "Script Paste",
        confirm: bool = True,
        auto_word_wrap: bool = False,
    ) -> bool:
        """Unified method to parse, preview, and atomically apply script content to the open document (Phase 4 / Phase 5)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return False

        if not script_text or not script_text.strip():
            messagebox.showwarning("Empty Script", "The provided script text contains no readable content.")
            return False

        result = parse(script_text)

        # Route @@! metadata-only payloads to Box 0 (AGENTS.md Rule 20 D4)
        if not result.blocks and not result.metadata.is_empty():
            self._commit_widget_edit()
            old_meta = self.current_doc.get_metadata()
            saved_records = copy.deepcopy(self.current_doc.records)
            saved_removed = set(self.current_doc.removed_records)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
