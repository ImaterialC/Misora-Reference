# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `39` — original lines `18487:1` to `19000:3`
- Original byte range: `[ 883235, 907457 )`
- Exact source file: `misora_part_039_L18487-L19000.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6539` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._poll_mtl_drawer_queue`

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
### `MisoraApp._poll_mtl_drawer_queue` (function, L18487–L18588)
```text
    def _poll_mtl_drawer_queue(self) -> None:
        """Poll MTL drawer worker results on the Tk main thread (BUG-27, Rule 15)."""
        self._mtl_drawer_poll_id = None
        if not self.winfo_exists() or getattr(self, "_destroyed", False):
            return

        try:
            while True:
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._poll_mtl_drawer_queue** (function, L18487–L18588)
  - Signature: `def _poll_mtl_drawer_queue(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_drawer_cache_put`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_get_mtl_drawer_active_box`, `_load_mtl_all_scratchpad`, `_mtl_all_errors`, `_mtl_all_req_seqs`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_batch_pending`, `_mtl_drawer_cache_put`, `_mtl_drawer_cards`, `_mtl_drawer_latest_seq`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `_mtl_single_pending`, `_poll_mtl_drawer_queue`, `_refresh_mtl_all_script_view`, `after`, `current_doc`, `current_file_path`, `open_documents`, `var_mtl_all_engine`, `winfo_exists`
- **MisoraApp._poll_mtl_drawer_queue.msg** (assignment, L18495–L18495)
  - Signature: `msg`
- **MisoraApp._poll_mtl_drawer_queue._meta** (assignment, L18496–L18496)
  - Signature: `_meta`
- **MisoraApp._poll_mtl_drawer_queue._msg_mode** (assignment, L18497–L18497)
  - Signature: `_msg_mode`
- **MisoraApp._poll_mtl_drawer_queue.is_batch** (assignment, L18498–L18498)
  - Signature: `is_batch`
- **MisoraApp._poll_mtl_drawer_queue._msg_bgen** (assignment, L18500–L18500)
  - Signature: `_msg_bgen`
- **MisoraApp._poll_mtl_drawer_queue.mode_tag** (assignment, L18513–L18513)
  - Signature: `mode_tag`
- **MisoraApp._poll_mtl_drawer_queue.resolved_fp** (assignment, L18521–L18521)
  - Signature: `resolved_fp`
- **MisoraApp._poll_mtl_drawer_queue.batch_gen** (assignment, L18526–L18526)
  - Signature: `batch_gen`
- **MisoraApp._poll_mtl_drawer_queue.target_box** (assignment, L18529–L18529)
  - Signature: `target_box`
- **MisoraApp._poll_mtl_drawer_queue.target_box** (assignment, L18532–L18532)
  - Signature: `target_box`
- **MisoraApp._poll_mtl_drawer_queue.ctx_key** (assignment, L18541–L18541)
  - Signature: `ctx_key`
- **MisoraApp._poll_mtl_drawer_queue.active** (assignment, L18560–L18560)
  - Signature: `active`
- **MisoraApp._poll_mtl_drawer_queue.card** (assignment, L18571–L18571)
  - Signature: `card`
- **MisoraApp._on_mtl_drawer_apply_engine** (function, L18590–L18642)
  - Signature: `def _on_mtl_drawer_apply_engine(self, engine_name: str) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_flush_quick_edit_session`, `_get_mtl_drawer_active_box`, `_mark_document_dirty`, `_modified_boxes`, `_mtl_drawer_cards`, `_update_views`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `set_status`, `show_toast`, `undo_journal`
- **MisoraApp._on_mtl_drawer_apply_engine.active** (assignment, L18593–L18593)
  - Signature: `active`
- **MisoraApp._on_mtl_drawer_apply_engine.card** (assignment, L18605–L18605)
  - Signature: `card`
- **MisoraApp._on_mtl_drawer_apply_engine.new_text** (assignment, L18609–L18609)
  - Signature: `new_text`
- **MisoraApp._on_mtl_drawer_apply_engine.old_sp** (assignment, L18610–L18610)
  - Signature: `old_sp`
- **MisoraApp._on_mtl_drawer_apply_engine.old_tx** (assignment, L18611–L18611)
  - Signature: `old_tx`
- **MisoraApp._on_mtl_drawer_apply_engine.box_uid** (assignment, L18612–L18612)
  - Signature: `box_uid`
- **MisoraApp._on_mtl_drawer_apply_engine.old_segs** (assignment, L18613–L18613)
  - Signature: `old_segs`
- **MisoraApp._on_mtl_drawer_apply_engine.new_segs** (assignment, L18622–L18622)
  - Signature: `new_segs`
- **MisoraApp._is_mtl_empty_or_punct** (function, L18647–L18655)
  - Signature: `@staticmethod      def _is_mtl_empty_or_punct(text: str) -> bool:`
  - Calls: `ch.isalnum`, `text.strip`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_mtl_all_script_translate_all`
- **MisoraApp._mtl_all_ctx_key** (function, L18657–L18659)
  - Signature: `def _mtl_all_ctx_key(self, box_uid: Any, engine_name: Optional[str] = None) -> Tuple[str, int, Any, str]:`
  - Calls: `hasattr`, `id`, `self.var_mtl_all_engine.get`, `str`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `current_doc`, `current_file_path`, `var_mtl_all_engine`
- **MisoraApp._mtl_all_ctx_key.eng** (assignment, L18658–L18658)
  - Signature: `eng`
- **MisoraApp._find_box_index_by_uid** (function, L18661–L18668)
  - Signature: `def _find_box_index_by_uid(self, box_uid: Any) -> Optional[Tuple[int, Box]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`
- **MisoraApp._find_box_index_by_uid.doc** (assignment, L18662–L18662)
  - Signature: `doc`
- **MisoraApp._flush_mtl_all_scratchpad** (function, L18670–L18685)
  - Signature: `def _flush_mtl_all_scratchpad(self) -> None:`
  - Calls: `getattr`, `hasattr`, `id`, `self._mtl_all_statuses.get`, `self.txt_mtl_all_scratchpad.get`, `self.txt_mtl_all_scratchpad.winfo_exists`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._set_mtl_drawer_mode`
  - `self`/`cls` attributes referenced: `_mtl_all_results`, `_mtl_all_statuses`, `current_doc`, `txt_mtl_all_scratchpad`
- **MisoraApp._flush_mtl_all_scratchpad.last_ctx** (assignment, L18674–L18674)
  - Signature: `last_ctx`
- **MisoraApp._flush_mtl_all_scratchpad.text** (assignment, L18680–L18680)
  - Signature: `text`
- **MisoraApp._load_mtl_all_scratchpad** (function, L18687–L18728)
  - Signature: `def _load_mtl_all_scratchpad(self, force_text: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._find_box_index_by_uid`, `MisoraApp._mtl_all_ctx_key`, `_hash_mtl_source`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `_find_box_index_by_uid`, `_mtl_all_ctx_key`, `_mtl_all_last_ctx`, `_mtl_all_results`, `_mtl_drawer_cache`, `lbl_mtl_all_scratch_hdr`, `txt_mtl_all_scratchpad`, `var_mtl_all_engine`
- **MisoraApp._load_mtl_all_scratchpad.doc** (assignment, L18691–L18691)
  - Signature: `doc`
- **MisoraApp._load_mtl_all_scratchpad.b_uid** (assignment, L18692–L18692)
  - Signature: `b_uid`
- **MisoraApp._load_mtl_all_scratchpad.eng** (assignment, L18693–L18693)
  - Signature: `eng`
- **MisoraApp._load_mtl_all_scratchpad.found** (assignment, L18703–L18703)
  - Signature: `found`
- **MisoraApp._load_mtl_all_scratchpad.ctx** (assignment, L18711–L18711)
  - Signature: `ctx`
- **MisoraApp._load_mtl_all_scratchpad.sp** (assignment, L18714–L18714)
  - Signature: `sp`
- **MisoraApp._load_mtl_all_scratchpad.val** (assignment, L18718–L18718)
  - Signature: `val`
- **MisoraApp._load_mtl_all_scratchpad.val** (assignment, L18720–L18720)
  - Signature: `val`
- **MisoraApp._load_mtl_all_scratchpad.src_hash** (assignment, L18722–L18722)
  - Signature: `src_hash`
- **MisoraApp._load_mtl_all_scratchpad.val** (assignment, L18723–L18723)
  - Signature: `val`
- **MisoraApp._cancel_mtl_all_batch** (function, L18730–L18767)
  - Signature: `def _cancel_mtl_all_batch(self) -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._teardown_app_resources`, `MisoraApp.close_file`, `MisoraApp.open_file`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_mtl_all_batch_gen`, `_mtl_all_executor`, `_mtl_batch_pending`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `after_cancel`
- **MisoraApp._cancel_mtl_all_batch.old_gen** (assignment, L18737–L18737)
  - Signature: `old_gen`
- **MisoraApp._cancel_mtl_all_batch.cancel_ev** (assignment, L18741–L18741)
  - Signature: `cancel_ev`
- **MisoraApp._cancel_mtl_all_batch.executor** (assignment, L18747–L18747)
  - Signature: `executor`
- **MisoraApp._on_mtl_all_engine_changed** (function, L18769–L18772)
  - Signature: `def _on_mtl_all_engine_changed(self, _event=None) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_flush_mtl_all_scratchpad`, `_refresh_mtl_all_script_view`
- **MisoraApp._on_mtl_all_list_click** (function, L18774–L18794)
  - Signature: `def _on_mtl_all_list_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `_flush_mtl_all_scratchpad`, `_mtl_all_selected_uid`, `_refresh_mtl_all_script_view`, `txt_mtl_all_list`
- **MisoraApp._on_mtl_all_list_click.idx_str** (assignment, L18779–L18779)
  - Signature: `idx_str`
- **MisoraApp._on_mtl_all_list_click.clicked_line** (assignment, L18780–L18780)
  - Signature: `clicked_line`
- **MisoraApp._on_mtl_all_list_click.target_uid** (assignment, L18784–L18784)
  - Signature: `target_uid`
- **MisoraApp._on_mtl_all_list_click.target_uid** (assignment, L18787–L18787)
  - Signature: `target_uid`
- **MisoraApp._refresh_mtl_all_script_view** (function, L18796–L18879)
  - Signature: `def _refresh_mtl_all_script_view(self, preserve_scroll: bool = False) -> None:`
  - Calls: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp.is_box_locked`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_drawer_box`
  - `self`/`cls` attributes referenced: `_load_mtl_all_scratchpad`, `_mtl_all_block_ranges`, `_mtl_all_ctx_key`, `_mtl_all_errors`, `_mtl_all_results`, `_mtl_all_selected_uid`, `_mtl_all_statuses`, `_mtl_drawer_cache`, `is_box_locked`, `txt_mtl_all_list`, `var_mtl_all_engine`
- **MisoraApp._refresh_mtl_all_script_view.y_frac** (assignment, L18801–L18801)
  - Signature: `y_frac`
- **MisoraApp._refresh_mtl_all_script_view.y_frac** (assignment, L18804–L18804)
  - Signature: `y_frac`
- **MisoraApp._refresh_mtl_all_script_view.y_frac** (assignment, L18806–L18806)
  - Signature: `y_frac`
- **MisoraApp._refresh_mtl_all_script_view.doc** (assignment, L18808–L18808)
  - Signature: `doc`
- **MisoraApp._refresh_mtl_all_script_view.eng** (assignment, L18809–L18809)
  - Signature: `eng`
- **MisoraApp._refresh_mtl_all_script_view.msg** (assignment, L18816–L18816)
  - Signature: `msg`
- **MisoraApp._refresh_mtl_all_script_view.valid_uids** (assignment, L18822–L18822)
  - Signature: `valid_uids`
- **MisoraApp._refresh_mtl_all_script_view.active_idx** (assignment, L18824–L18824)
  - Signature: `active_idx`
- **MisoraApp._refresh_mtl_all_script_view.status_meta** (assignment, L18827–L18833)
  - Signature: `status_meta`
- **MisoraApp._refresh_mtl_all_script_view.b_uid** (assignment, L18836–L18836)
  - Signature: `b_uid`
- **MisoraApp._refresh_mtl_all_script_view.ctx** (assignment, L18837–L18837)
  - Signature: `ctx`
- **MisoraApp._refresh_mtl_all_script_view.src_text** (assignment, L18838–L18838)
  - Signature: `src_text`
- **MisoraApp._refresh_mtl_all_script_view.src_hash** (assignment, L18839–L18839)
  - Signature: `src_hash`
- **MisoraApp._refresh_mtl_all_script_view.st_key** (assignment, L18842–L18842)
  - Signature: `st_key`
- **MisoraApp._refresh_mtl_all_script_view.st_key** (assignment, L18844–L18844)
  - Signature: `st_key`
- **MisoraApp._refresh_mtl_all_script_view.st_key** (assignment, L18846–L18846)
  - Signature: `st_key`
- **MisoraApp._refresh_mtl_all_script_view.st_key** (assignment, L18848–L18848)
  - Signature: `st_key`
- **MisoraApp._refresh_mtl_all_script_view.start_line** (assignment, L18851–L18851)
  - Signature: `start_line`
- **MisoraApp._refresh_mtl_all_script_view.speaker** (assignment, L18853–L18853)
  - Signature: `speaker`
- **MisoraApp._refresh_mtl_all_script_view.hdr_tags** (assignment, L18855–L18855)
  - Signature: `hdr_tags`
- **MisoraApp._refresh_mtl_all_script_view.tr_val** (assignment, L18861–L18861)
  - Signature: `tr_val`
- **MisoraApp._refresh_mtl_all_script_view.tr_val** (assignment, L18863–L18863)
  - Signature: `tr_val`
- **MisoraApp._refresh_mtl_all_script_view.err_msg** (assignment, L18867–L18867)
  - Signature: `err_msg`
- **MisoraApp._refresh_mtl_all_script_view.end_line** (assignment, L18870–L18870)
  - Signature: `end_line`
- **MisoraApp._dispatch_mtl_all_box** (function, L18881–L18929)
  - Signature: `def _dispatch_mtl_all_box(self, box_idx: int, box: Box, eng: str, bypass_cache: bool = False) -> bool:`
  - Calls: `MisoraApp._is_mtl_empty_or_punct`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp.is_box_locked`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_all_script_refresh_selected`
  - `self`/`cls` attributes referenced: `_is_mtl_empty_or_punct`, `_mtl_all_ctx_key`, `_mtl_all_req_seqs`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_drawer_cache`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `_mtl_drawer_req_seq`, `_mtl_single_pending`, `_poll_mtl_drawer_queue`, `after`, `current_doc`, `current_file_path`, `is_box_locked`, `mtl_config`, `winfo_exists`
- **MisoraApp._dispatch_mtl_all_box.b_uid** (assignment, L18883–L18883)
  - Signature: `b_uid`
- **MisoraApp._dispatch_mtl_all_box.ctx** (assignment, L18884–L18884)
  - Signature: `ctx`
- **MisoraApp._dispatch_mtl_all_box.orig_text** (assignment, L18885–L18885)
  - Signature: `orig_text`
- **MisoraApp._dispatch_mtl_all_box.src_hash** (assignment, L18894–L18894)
  - Signature: `src_hash`
- **MisoraApp._dispatch_mtl_all_box.req_seq** (assignment, L18903–L18903)
  - Signature: `req_seq`
- **MisoraApp._dispatch_mtl_all_box.cfg** (assignment, L18906–L18906)
  - Signature: `cfg`
- **MisoraApp._dispatch_mtl_all_box.req_meta** (assignment, L18910–L18918)
  - Signature: `req_meta`
- **MisoraApp._on_mtl_all_script_refresh_selected** (function, L18931–L18947)
  - Signature: `def _on_mtl_all_script_refresh_selected(self) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_dispatch_mtl_all_box`, `_find_box_index_by_uid`, `_refresh_mtl_all_script_view`, `is_box_locked`, `show_toast`, `var_mtl_all_engine`
- **MisoraApp._on_mtl_all_script_refresh_selected.doc** (assignment, L18933–L18933)
  - Signature: `doc`
- **MisoraApp._on_mtl_all_script_refresh_selected.found** (assignment, L18937–L18937)
  - Signature: `found`
- **MisoraApp._on_mtl_all_script_refresh_selected.eng** (assignment, L18945–L18945)
  - Signature: `eng`
- **MisoraApp._on_mtl_all_script_apply_selected** (function, L18949–L18999)
  - Signature: `def _on_mtl_all_script_apply_selected(self) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_find_box_index_by_uid`, `_flush_mtl_all_scratchpad`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_boxes`, `_update_views`, `current_file_path`, `is_box_locked`, `logger`, `set_status`, `show_toast`, `txt_mtl_all_scratchpad`, `undo_journal`
- **MisoraApp._on_mtl_all_script_apply_selected.doc** (assignment, L18953–L18953)
  - Signature: `doc`
- **MisoraApp._on_mtl_all_script_apply_selected.found** (assignment, L18957–L18957)
  - Signature: `found`
- **MisoraApp._on_mtl_all_script_apply_selected.new_text** (assignment, L18966–L18966)
  - Signature: `new_text`
- **MisoraApp._on_mtl_all_script_apply_selected.old_sp** (assignment, L18967–L18967)
  - Signature: `old_sp`
- **MisoraApp._on_mtl_all_script_apply_selected.old_tx** (assignment, L18968–L18968)
  - Signature: `old_tx`
- **MisoraApp._on_mtl_all_script_apply_selected.box_uid** (assignment, L18969–L18969)
  - Signature: `box_uid`
- **MisoraApp._on_mtl_all_script_apply_selected.old_segs** (assignment, L18970–L18970)
  - Signature: `old_segs`
- **MisoraApp._on_mtl_all_script_apply_selected.new_segs** (assignment, L18979–L18979)
  - Signature: `new_segs`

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
- Previous: `MisoraApp._dispatch_mtl_drawer_engine.req_meta` (L18467–L18474)
- Next: `MisoraApp._on_mtl_all_script_translate_all` (L19001–L19192)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 18463–18486
```text
        cfg = MTLConfig.from_dict(self.mtl_config.to_dict())
        cfg.active_engine = engine_name
        cfg.protect_tags = True

        req_meta = (
            str(self.current_file_path or ""),
            id(self.current_doc),
            _get_box_uid(box),
            src_hash,
            req_seq,
            engine_name,
        )

        self._mtl_single_pending += 1
        translate_async(
            orig_text,
            cfg,
            out_queue=self._mtl_drawer_queue,
            metadata=req_meta,
            xuat_cache=getattr(self, "xuat_entries", None),
        )
        if self._mtl_drawer_poll_id is None and self.winfo_exists():
            self._mtl_drawer_poll_id = self.after(50, self._poll_mtl_drawer_queue)

```
### After — source lines 19001–19024
```text
    def _on_mtl_all_script_translate_all(self) -> None:
        """Batch-translate all unlocked, non-empty boxes using bounded workers + finite pending backpressure (BUG-02)."""
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document to translate.")
            return
        eng = self.var_mtl_all_engine.get()

        if eng in self._MTL_DRAWER_PAID_ENGINES:
            uncached_count = 0
            for idx, box in enumerate(doc.boxes):
                if self.is_box_locked(idx) or self._is_mtl_empty_or_punct(box.clean_text):
                    continue
                if (eng, _hash_mtl_source(box.clean_text)) not in self._mtl_drawer_cache:
                    uncached_count += 1
            if uncached_count > 0:
                ok = messagebox.askyesno(
                    "Confirm Paid API Batch Call",
                    f"Translate All will call paid API '{eng}' for {uncached_count} uncached box(es).\n\nContinue?",
                    parent=self,
                )
                if not ok:
                    return

```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
