# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `27` — original lines `19082:1` to `19854:3`
- Original byte range: `[ 911219, 949330 )`
- Exact source file: `misora_part_027_L19082-L19854.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9379` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_mtl_all_script_translate_all`
- `MisoraApp._on_mtl_all_script_translate_all:if@L19040`
- `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool`
- `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__`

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
### `MisoraApp._on_mtl_all_script_translate_all` (function, L18979–L19170)
```text
    def _on_mtl_all_script_translate_all(self) -> None:
        """Batch-translate all unlocked, non-empty boxes using bounded workers + finite pending backpressure (BUG-02)."""
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document to translate.")
            return
        eng = self.var_mtl_all_engine.get()

```
### `MisoraApp._on_mtl_all_script_translate_all:if@L19040` (control_block, L19041–L19168)
```text
            self._mtl_batch_pending[batch_gen] = self._mtl_batch_pending.get(batch_gen, 0) + len(tasks)
            out_q = self._mtl_drawer_queue
            use_monkeypatched_async = translate_async is not _ORIG_TRANSLATE_ASYNC
            pending_sem = threading.Semaphore(8)  # Finite pending-work bound (never 100s of queued Futures)
            worker_local = threading.local()

            def _run_one(orig_text: str, req_meta: Tuple[Any, ...]) -> None:
                try:
```
### `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool` (class, L19079–L19137)
```text
            class _DaemonMTLPool:
                """Lightweight daemon-thread worker pool replacing ThreadPoolExecutor (MAP-004)."""

                def __init__(self, max_workers: int, cancel_ev: threading.Event):
                    self._q: queue.Queue = queue.Queue(maxsize=max_workers * 4)
                    self._batch_cancel = cancel_ev
                    self._shutdown_ev = threading.Event()
                    self._cancel_ev = threading.Event()
```
- Constructor signature: `def __init__(self, max_workers: int, cancel_ev: threading.Event):`
- Attributes seen in constructor: `_batch_cancel`, `_cancel_ev`, `_q`, `_shutdown_ev`, `_worker_loop`, `_workers`
### `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__` (function, L19082–L19095)
```text
                def __init__(self, max_workers: int, cancel_ev: threading.Event):
                    self._q: queue.Queue = queue.Queue(maxsize=max_workers * 4)
                    self._batch_cancel = cancel_ev
                    self._shutdown_ev = threading.Event()
                    self._cancel_ev = threading.Event()
                    self._workers: List[threading.Thread] = []
                    for i in range(max_workers):
                        t = threading.Thread(
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_mtl_all_script_translate_all** (function, L18979–L19170)
  - Signature: `def _on_mtl_all_script_translate_all(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._is_mtl_empty_or_punct`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_PAID_ENGINES`, `_cancel_mtl_all_batch`, `_is_mtl_empty_or_punct`, `_mtl_all_batch_cancel`, `_mtl_all_batch_gen`, `_mtl_all_ctx_key`, `_mtl_all_executor`, `_mtl_all_req_seqs`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_batch_pending`, `_mtl_drawer_cache`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `_mtl_drawer_req_seq`, `_poll_mtl_drawer_queue`, `_refresh_mtl_all_script_view`, `after`, `current_file_path`, `is_box_locked`, `mtl_config`, `show_toast`, `var_mtl_all_engine`, `winfo_exists`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool** (class, L19079–L19137)
  - Signature: `class _DaemonMTLPool`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__** (function, L19082–L19095)
  - Signature: `def __init__(self, max_workers: int, cancel_ev: threading.Event):`
  - Calls: `queue.Queue`, `range`, `self._workers.append`, `t.start`, `threading.Event`, `threading.Thread`
  - `self`/`cls` attributes referenced: `_batch_cancel`, `_cancel_ev`, `_q`, `_shutdown_ev`, `_worker_loop`, `_workers`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__.t** (assignment, L19089–L19093)
  - Signature: `t`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool._worker_loop** (function, L19097–L19112)
  - Signature: `def _worker_loop(self) -> None:`
  - Calls: `fn`, `self._cancel_ev.is_set`, `self._q.empty`, `self._q.get`, `self._shutdown_ev.is_set`
  - `self`/`cls` attributes referenced: `_cancel_ev`, `_q`, `_shutdown_ev`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit** (function, L19114–L19123)
  - Signature: `def submit(self, fn: Any, *args: Any) -> None:`
  - Calls: `RuntimeError`, `self._cancel_ev.is_set`, `self._q.put`, `self._shutdown_ev.is_set`
  - Called by: `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
  - `self`/`cls` attributes referenced: `_cancel_ev`, `_q`, `_shutdown_ev`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown** (function, L19125–L19137)
  - Signature: `def shutdown(self, wait: bool = False, cancel_futures: bool = False) -> None:`
  - Calls: `self._cancel_ev.set`, `self._q.empty`, `self._q.get_nowait`, `self._shutdown_ev.set`, `t.is_alive`, `t.join`
  - Called by: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
  - `self`/`cls` attributes referenced: `_cancel_ev`, `_q`, `_shutdown_ev`, `_workers`
- **MisoraApp._on_mtl_all_script_translate_all.executor** (assignment, L19139–L19139)
  - Signature: `executor`
- **MisoraApp._on_mtl_all_script_translate_all._dispatch_loop** (function, L19142–L19164)
  - Signature: `def _dispatch_loop() -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`, `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit`
  - `self`/`cls` attributes referenced: `_mtl_all_executor`
- **MisoraApp._on_mtl_all_script_apply_all** (function, L19172–L19249)
  - Signature: `def _on_mtl_all_script_apply_all(self) -> int:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_find_box_index_by_uid`, `_flush_mtl_all_scratchpad`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_boxes`, `_mtl_all_ctx_key`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_drawer_cache`, `_update_views`, `current_file_path`, `is_box_locked`, `logger`, `show_toast`, `undo_journal`, `var_mtl_all_engine`
- **MisoraApp._on_mtl_all_script_apply_all.doc** (assignment, L19176–L19176)
  - Signature: `doc`
- **MisoraApp._on_mtl_all_script_apply_all.eng** (assignment, L19180–L19180)
  - Signature: `eng`
- **MisoraApp._on_mtl_all_script_apply_all.candidates** (assignment, L19182–L19182)
  - Signature: `candidates`
- **MisoraApp._on_mtl_all_script_apply_all.b_uid** (assignment, L19186–L19186)
  - Signature: `b_uid`
- **MisoraApp._on_mtl_all_script_apply_all.ctx** (assignment, L19187–L19187)
  - Signature: `ctx`
- **MisoraApp._on_mtl_all_script_apply_all.st** (assignment, L19188–L19188)
  - Signature: `st`
- **MisoraApp._on_mtl_all_script_apply_all.tr_text** (assignment, L19191–L19191)
  - Signature: `tr_text`
- **MisoraApp._on_mtl_all_script_apply_all.src_hash** (assignment, L19193–L19193)
  - Signature: `src_hash`
- **MisoraApp._on_mtl_all_script_apply_all.tr_text** (assignment, L19195–L19195)
  - Signature: `tr_text`
- **MisoraApp._on_mtl_all_script_apply_all.applied_count** (assignment, L19204–L19204)
  - Signature: `applied_count`
- **MisoraApp._on_mtl_all_script_apply_all.found** (assignment, L19208–L19208)
  - Signature: `found`
- **MisoraApp._on_mtl_all_script_apply_all.old_sp** (assignment, L19214–L19214)
  - Signature: `old_sp`
- **MisoraApp._on_mtl_all_script_apply_all.old_tx** (assignment, L19215–L19215)
  - Signature: `old_tx`
- **MisoraApp._on_mtl_all_script_apply_all.old_segs** (assignment, L19216–L19216)
  - Signature: `old_segs`
- **MisoraApp._on_mtl_all_script_apply_all.new_segs** (assignment, L19222–L19222)
  - Signature: `new_segs`
- **MisoraApp._on_mtl_all_script_apply_all.applied_count** (assignment, L19238–L19238)
  - Signature: `applied_count`
- **MisoraApp.on_translate_current_box** (function, L19251–L19297)
  - Signature: `def on_translate_current_box(self) -> None:`
  - Calls: `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_mtl_pending`, `_mtl_poll_job`, `_mtl_queue`, `_mtl_request_seq`, `_poll_mtl_queue`, `after`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `mtl_config`, `show_toast`, `winfo_exists`
- **MisoraApp.on_translate_current_box.b_idx** (assignment, L19256–L19256)
  - Signature: `b_idx`
- **MisoraApp.on_translate_current_box.box** (assignment, L19262–L19262)
  - Signature: `box`
- **MisoraApp.on_translate_current_box.orig_text** (assignment, L19263–L19263)
  - Signature: `orig_text`
- **MisoraApp.on_translate_current_box.engine_name** (assignment, L19268–L19268)
  - Signature: `engine_name`
- **MisoraApp.on_translate_current_box.b_uid** (assignment, L19272–L19272)
  - Signature: `b_uid`
- **MisoraApp.on_translate_current_box.doc_id** (assignment, L19273–L19273)
  - Signature: `doc_id`
- **MisoraApp.on_translate_current_box.file_path_str** (assignment, L19274–L19274)
  - Signature: `file_path_str`
- **MisoraApp.on_translate_current_box.src_hash** (assignment, L19275–L19275)
  - Signature: `src_hash`
- **MisoraApp.on_translate_current_box.req_seq** (assignment, L19277–L19277)
  - Signature: `req_seq`
- **MisoraApp.on_translate_current_box.req_meta** (assignment, L19278–L19278)
  - Signature: `req_meta`
- **MisoraApp.on_translate_current_box.mtl_q** (assignment, L19280–L19280)
  - Signature: `mtl_q`
- **MisoraApp.on_translate_current_box.on_success** (function, L19282–L19283)
  - Signature: `def on_success(result: str):`
  - Calls: `mtl_q.put`
- **MisoraApp.on_translate_current_box.on_error** (function, L19285–L19286)
  - Signature: `def on_error(err: str):`
  - Calls: `mtl_q.put`, `str`
- **MisoraApp._poll_mtl_queue** (function, L19299–L19406)
  - Signature: `def _poll_mtl_queue(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_flush_quick_edit_session`, `_latest_applied_mtl_seq`, `_mark_document_dirty`, `_modified_boxes`, `_mtl_pending`, `_mtl_poll_job`, `_mtl_queue`, `_poll_mtl_queue`, `_update_views`, `after`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `mtl_config`, `show_toast`, `undo_journal`, `winfo_exists`
- **MisoraApp._poll_mtl_queue.msg** (assignment, L19307–L19307)
  - Signature: `msg`
- **MisoraApp._poll_mtl_queue.kind** (assignment, L19309–L19309)
  - Signature: `kind`
- **MisoraApp._poll_mtl_queue.engine_name** (assignment, L19315–L19315)
  - Signature: `engine_name`
- **MisoraApp._poll_mtl_queue.found_idx** (assignment, L19327–L19327)
  - Signature: `found_idx`
- **MisoraApp._poll_mtl_queue.found_idx** (assignment, L19331–L19331)
  - Signature: `found_idx`
- **MisoraApp._poll_mtl_queue.target_box** (assignment, L19338–L19338)
  - Signature: `target_box`
- **MisoraApp._poll_mtl_queue.curr_hash** (assignment, L19339–L19339)
  - Signature: `curr_hash`
- **MisoraApp._poll_mtl_queue.latest_seq** (assignment, L19350–L19350)
  - Signature: `latest_seq`
- **MisoraApp._poll_mtl_queue.old_speaker** (assignment, L19358–L19358)
  - Signature: `old_speaker`
- **MisoraApp._poll_mtl_queue.old_text** (assignment, L19359–L19359)
  - Signature: `old_text`
- **MisoraApp._poll_mtl_queue.old_segs** (assignment, L19360–L19360)
  - Signature: `old_segs`
- **MisoraApp._poll_mtl_queue.new_box** (assignment, L19362–L19362)
  - Signature: `new_box`
- **MisoraApp._poll_mtl_queue.new_segs** (assignment, L19363–L19363)
  - Signature: `new_segs`
- **MisoraApp._poll_mtl_queue.engine_name** (assignment, L19391–L19391)
  - Signature: `engine_name`
- **MisoraApp.on_batch_translate** (function, L19408–L19413)
  - Signature: `def on_batch_translate(self) -> None:`
  - Calls: `BatchTranslateDialog`, `messagebox.showwarning`
  - `self`/`cls` attributes referenced: `current_doc`
- **MisoraApp.on_copy_ai_prompt** (function, L19415–L19448)
  - Signature: `def on_copy_ai_prompt(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `current_doc`, `lbl_status`, `mtl_config`, `safe_clipboard_set`, `set_status`, `show_toast`
- **MisoraApp.on_copy_ai_prompt.lines** (assignment, L19422–L19422)
  - Signature: `lines`
- **MisoraApp.on_copy_ai_prompt.hdr** (assignment, L19424–L19424)
  - Signature: `hdr`
- **MisoraApp.on_copy_ai_prompt.csif_body** (assignment, L19438–L19438)
  - Signature: `csif_body`
- **MisoraApp.on_copy_ai_prompt.full_prompt** (assignment, L19441–L19441)
  - Signature: `full_prompt`
- **MisoraApp.on_copy_ai_prompt.box_count** (assignment, L19446–L19446)
  - Signature: `box_count`
- **MisoraApp._show_paste_preview_and_apply** (function, L19450–L19796)
  - Signature: `def _show_paste_preview_and_apply(          self,          script_text: str,          source_label: str = "Script Paste",          confirm: bool = True,          auto_word_wrap: bool = False,      ) -> bool:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp.on_import_script`, `MisoraApp.on_paste_cross_box`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_dirty_state_changed`, `_get_word_wrap_params`, `_mark_document_dirty`, `_measure_dialogue_metrics`, `_modified_box_uids`, `_modified_boxes`, `_resync_box_indices_from_uids`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `set_status`, `show_toast`, `undo_journal`, `wait_window`
- **MisoraApp._show_paste_preview_and_apply.result** (assignment, L19466–L19466)
  - Signature: `result`
- **MisoraApp._show_paste_preview_and_apply.old_meta** (assignment, L19471–L19471)
  - Signature: `old_meta`
- **MisoraApp._show_paste_preview_and_apply.saved_records** (assignment, L19472–L19472)
  - Signature: `saved_records`
- **MisoraApp._show_paste_preview_and_apply.saved_removed** (assignment, L19473–L19473)
  - Signature: `saved_removed`
- **MisoraApp._show_paste_preview_and_apply.batch_start_len** (assignment, L19476–L19476)
  - Signature: `batch_start_len`
- **MisoraApp._show_paste_preview_and_apply.post_meta** (assignment, L19483–L19483)
  - Signature: `post_meta`
- **MisoraApp._show_paste_preview_and_apply.total_boxes** (assignment, L19524–L19524)
  - Signature: `total_boxes`
- **MisoraApp._show_paste_preview_and_apply.targets** (assignment, L19526–L19526)
  - Signature: `targets`
- **MisoraApp._show_paste_preview_and_apply.count** (assignment, L19531–L19531)
  - Signature: `count`
- **MisoraApp._show_paste_preview_and_apply.start_idx** (assignment, L19532–L19532)
  - Signature: `start_idx`
- **MisoraApp._show_paste_preview_and_apply.start_idx** (assignment, L19534–L19534)
  - Signature: `start_idx`
- **MisoraApp._show_paste_preview_and_apply.start_idx** (assignment, L19536–L19536)
  - Signature: `start_idx`
- **MisoraApp._show_paste_preview_and_apply.count** (assignment, L19537–L19537)
  - Signature: `count`
- **MisoraApp._show_paste_preview_and_apply.targets** (assignment, L19541–L19541)
  - Signature: `targets`
- **MisoraApp._show_paste_preview_and_apply.apply_speakers** (assignment, L19543–L19547)
  - Signature: `apply_speakers`
- **MisoraApp._show_paste_preview_and_apply.apply_meta** (assignment, L19548–L19548)
  - Signature: `apply_meta`
- **MisoraApp._show_paste_preview_and_apply.wrap_enabled** (assignment, L19549–L19549)
  - Signature: `wrap_enabled`
- **MisoraApp._show_paste_preview_and_apply.preview_lines** (assignment, L19554–L19554)
  - Signature: `preview_lines`
- **MisoraApp._show_paste_preview_and_apply.target_box_num** (assignment, L19557–L19557)
  - Signature: `target_box_num`
- **MisoraApp._show_paste_preview_and_apply.snippet** (assignment, L19558–L19558)
  - Signature: `snippet`
- **MisoraApp._show_paste_preview_and_apply.target_desc** (assignment, L19563–L19563)
  - Signature: `target_desc`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19564–L19569)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19571–L19575)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19577–L19577)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.prompt** (assignment, L19578–L19578)
  - Signature: `prompt`
- **MisoraApp._show_paste_preview_and_apply.dlg** (assignment, L19582–L19582)
  - Signature: `dlg`
- **MisoraApp._show_paste_preview_and_apply.apply_speakers** (assignment, L19586–L19586)
  - Signature: `apply_speakers`
- **MisoraApp._show_paste_preview_and_apply.apply_meta** (assignment, L19587–L19587)
  - Signature: `apply_meta`
- **MisoraApp._show_paste_preview_and_apply.wrap_enabled** (assignment, L19588–L19588)
  - Signature: `wrap_enabled`
- **MisoraApp._show_paste_preview_and_apply.locked_set** (assignment, L19592–L19594)
  - Signature: `locked_set`
- **MisoraApp._show_paste_preview_and_apply.skipped_locked** (assignment, L19595–L19595)
  - Signature: `skipped_locked`
- **MisoraApp._show_paste_preview_and_apply.still_over_3** (assignment, L19596–L19596)
  - Signature: `still_over_3`
- **MisoraApp._show_paste_preview_and_apply.effective_result** (assignment, L19598–L19598)
  - Signature: `effective_result`
- **MisoraApp._show_paste_preview_and_apply.effective_targets** (assignment, L19599–L19599)
  - Signature: `effective_targets`
- **MisoraApp._show_paste_preview_and_apply.wrapped_blocks** (assignment, L19602–L19602)
  - Signature: `wrapped_blocks`
- **MisoraApp._show_paste_preview_and_apply.w_res** (assignment, L19604–L19604)
  - Signature: `w_res`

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
- Previous: `MisoraApp._on_mtl_all_script_translate_all._run_one.res` (L19070–L19070)
- Next: `MisoraApp._get_xuat_index_roots` (L19855–L19862)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 19058–19081
```text
                        t = translate_async(
                            orig_text,
                            base_cfg,
                            out_queue=out_q,
                            metadata=req_meta,
                            xuat_cache=xuat_cache,
                        )
                        if isinstance(t, threading.Thread) and t.is_alive():
                            t.join()
                    else:
                        try:
                            engine = MTLEngine(base_cfg)
                            res = engine.translate(orig_text, config=base_cfg, xuat_cache=xuat_cache)
                            if not batch_cancel.is_set():
                                out_q.put(("success", req_meta, res))
                        except Exception as exc:
                            if not batch_cancel.is_set():
                                out_q.put(("error", req_meta, str(exc)))
                finally:
                    pending_sem.release()

            class _DaemonMTLPool:
                """Lightweight daemon-thread worker pool replacing ThreadPoolExecutor (MAP-004)."""

```
### After — source lines 19855–19878
```text
    def _get_xuat_index_roots(self) -> List[Path]:
        """Collect candidate roots for strict BepInEx\\Translation\\en\\Text XUAT indexing."""
        roots: List[Path] = []
        if getattr(self, "xuat_search_roots", None):
            roots.extend(self.xuat_search_roots)
        elif getattr(self, "project_folder", None):
            roots.append(self.project_folder)
        return resolve_xuat_text_roots(roots)

    def _refresh_xuat_index_async(
        self,
        on_ready: Optional[Callable[[Optional[XuatIndex], Optional[str]], None]] = None,
        show_progress: bool = True,
    ) -> int:
        """Start background XUAT dictionary indexing and report via unified progress controller (Rule 15 / U-13)."""
        if getattr(self, "_xuat_index_cancel", None) is not None:
            try:
                self._xuat_index_cancel.set()
            except Exception:
                pass
        strict_roots = self._get_xuat_index_roots()
        if not strict_roots:
            self.xuat_index = None
            self.xuat_entries = None
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
