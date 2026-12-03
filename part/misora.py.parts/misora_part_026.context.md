# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `26` — original lines `18299:1` to `19081:3`
- Original byte range: `[ 874677, 911219 )`
- Exact source file: `misora_part_026_L18299-L19081.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9736` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._refresh_mtl_drawer_box`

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
### `MisoraApp._refresh_mtl_drawer_box` (function, L18299–L18355)
```text
    def _refresh_mtl_drawer_box(self) -> None:
        """Sync MTL drawer box header, source preview, and cached scratchpads with active box."""
        if getattr(self, "_mtl_drawer_mode", "dialogue") == "all_script":
            if hasattr(self, "_refresh_mtl_all_script_view"):
                self._refresh_mtl_all_script_view()
            return
        if not hasattr(self, "lbl_mtl_box_info") or not self.lbl_mtl_box_info.winfo_exists():
            return
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._refresh_mtl_drawer_box** (function, L18299–L18355)
  - Signature: `def _refresh_mtl_drawer_box(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_side_drawer_tab`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_get_mtl_drawer_active_box`, `_mtl_drawer_active_context`, `_mtl_drawer_cache`, `_mtl_drawer_cards`, `_refresh_mtl_all_script_view`, `current_doc`, `current_file_path`, `lbl_mtl_box_info`, `lbl_mtl_source_preview`
- **MisoraApp._refresh_mtl_drawer_box.active** (assignment, L18307–L18307)
  - Signature: `active`
- **MisoraApp._refresh_mtl_drawer_box.w** (assignment, L18317–L18317)
  - Signature: `w`
- **MisoraApp._refresh_mtl_drawer_box.total** (assignment, L18326–L18326)
  - Signature: `total`
- **MisoraApp._refresh_mtl_drawer_box.speaker** (assignment, L18327–L18327)
  - Signature: `speaker`
- **MisoraApp._refresh_mtl_drawer_box.preview** (assignment, L18329–L18329)
  - Signature: `preview`
- **MisoraApp._refresh_mtl_drawer_box.preview** (assignment, L18331–L18331)
  - Signature: `preview`
- **MisoraApp._refresh_mtl_drawer_box.src_hash** (assignment, L18334–L18334)
  - Signature: `src_hash`
- **MisoraApp._refresh_mtl_drawer_box.new_ctx** (assignment, L18335–L18335)
  - Signature: `new_ctx`
- **MisoraApp._refresh_mtl_drawer_box.w** (assignment, L18341–L18341)
  - Signature: `w`
- **MisoraApp._refresh_mtl_drawer_box.lbl** (assignment, L18342–L18342)
  - Signature: `lbl`
- **MisoraApp._refresh_mtl_drawer_box.cache_key** (assignment, L18345–L18345)
  - Signature: `cache_key`
- **MisoraApp._mtl_drawer_cache_put** (function, L18357–L18362)
  - Signature: `def _mtl_drawer_cache_put(self, engine_name: str, src_hash: str, result: str) -> None:`
  - Calls: `len`, `self._mtl_drawer_cache.move_to_end`, `self._mtl_drawer_cache.popitem`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_CACHE_MAX`, `_mtl_drawer_cache`
- **MisoraApp._mtl_drawer_cache_put.key** (assignment, L18358–L18358)
  - Signature: `key`
- **MisoraApp._on_mtl_drawer_refresh_all** (function, L18364–L18402)
  - Signature: `def _on_mtl_drawer_refresh_all(self) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_MTL_DRAWER_PAID_ENGINES`, `_dispatch_mtl_drawer_engine`, `_get_mtl_drawer_active_box`, `_mtl_drawer_cache`, `_mtl_drawer_cards`, `_mtl_drawer_enabled_engines`, `show_toast`
- **MisoraApp._on_mtl_drawer_refresh_all.active** (assignment, L18366–L18366)
  - Signature: `active`
- **MisoraApp._on_mtl_drawer_refresh_all.orig_text** (assignment, L18371–L18371)
  - Signature: `orig_text`
- **MisoraApp._on_mtl_drawer_refresh_all.src_hash** (assignment, L18376–L18376)
  - Signature: `src_hash`
- **MisoraApp._on_mtl_drawer_refresh_all.enabled** (assignment, L18377–L18377)
  - Signature: `enabled`
- **MisoraApp._on_mtl_drawer_refresh_all.paid_uncached** (assignment, L18382–L18385)
  - Signature: `paid_uncached`
- **MisoraApp._on_mtl_drawer_refresh_all.allow_paid** (assignment, L18386–L18386)
  - Signature: `allow_paid`
- **MisoraApp._on_mtl_drawer_refresh_all.allow_paid** (assignment, L18388–L18394)
  - Signature: `allow_paid`
- **MisoraApp._on_mtl_drawer_refresh_all.card** (assignment, L18398–L18398)
  - Signature: `card`
- **MisoraApp._on_mtl_drawer_refresh_engine** (function, L18404–L18406)
  - Signature: `def _on_mtl_drawer_refresh_engine(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`
  - `self`/`cls` attributes referenced: `_dispatch_mtl_drawer_engine`
- **MisoraApp._dispatch_mtl_drawer_engine** (function, L18408–L18463)
  - Signature: `def _dispatch_mtl_drawer_engine(self, engine_name: str, bypass_cache: bool = False) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_drawer_refresh_engine`
  - `self`/`cls` attributes referenced: `_get_mtl_drawer_active_box`, `_mtl_drawer_cache`, `_mtl_drawer_cards`, `_mtl_drawer_latest_seq`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `_mtl_drawer_req_seq`, `_mtl_single_pending`, `_poll_mtl_drawer_queue`, `after`, `current_doc`, `current_file_path`, `mtl_config`, `show_toast`, `winfo_exists`
- **MisoraApp._dispatch_mtl_drawer_engine.active** (assignment, L18409–L18409)
  - Signature: `active`
- **MisoraApp._dispatch_mtl_drawer_engine.orig_text** (assignment, L18414–L18414)
  - Signature: `orig_text`
- **MisoraApp._dispatch_mtl_drawer_engine.src_hash** (assignment, L18419–L18419)
  - Signature: `src_hash`
- **MisoraApp._dispatch_mtl_drawer_engine.card** (assignment, L18420–L18420)
  - Signature: `card`
- **MisoraApp._dispatch_mtl_drawer_engine.cached_val** (assignment, L18424–L18424)
  - Signature: `cached_val`
- **MisoraApp._dispatch_mtl_drawer_engine.req_seq** (assignment, L18438–L18438)
  - Signature: `req_seq`
- **MisoraApp._dispatch_mtl_drawer_engine.cfg** (assignment, L18441–L18441)
  - Signature: `cfg`
- **MisoraApp._dispatch_mtl_drawer_engine.req_meta** (assignment, L18445–L18452)
  - Signature: `req_meta`
- **MisoraApp._poll_mtl_drawer_queue** (function, L18465–L18566)
  - Signature: `def _poll_mtl_drawer_queue(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_drawer_cache_put`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_get_mtl_drawer_active_box`, `_load_mtl_all_scratchpad`, `_mtl_all_errors`, `_mtl_all_req_seqs`, `_mtl_all_results`, `_mtl_all_statuses`, `_mtl_batch_pending`, `_mtl_drawer_cache_put`, `_mtl_drawer_cards`, `_mtl_drawer_latest_seq`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `_mtl_single_pending`, `_poll_mtl_drawer_queue`, `_refresh_mtl_all_script_view`, `after`, `current_doc`, `current_file_path`, `open_documents`, `var_mtl_all_engine`, `winfo_exists`
- **MisoraApp._poll_mtl_drawer_queue.msg** (assignment, L18473–L18473)
  - Signature: `msg`
- **MisoraApp._poll_mtl_drawer_queue._meta** (assignment, L18474–L18474)
  - Signature: `_meta`
- **MisoraApp._poll_mtl_drawer_queue._msg_mode** (assignment, L18475–L18475)
  - Signature: `_msg_mode`
- **MisoraApp._poll_mtl_drawer_queue.is_batch** (assignment, L18476–L18476)
  - Signature: `is_batch`
- **MisoraApp._poll_mtl_drawer_queue._msg_bgen** (assignment, L18478–L18478)
  - Signature: `_msg_bgen`
- **MisoraApp._poll_mtl_drawer_queue.mode_tag** (assignment, L18491–L18491)
  - Signature: `mode_tag`
- **MisoraApp._poll_mtl_drawer_queue.resolved_fp** (assignment, L18499–L18499)
  - Signature: `resolved_fp`
- **MisoraApp._poll_mtl_drawer_queue.batch_gen** (assignment, L18504–L18504)
  - Signature: `batch_gen`
- **MisoraApp._poll_mtl_drawer_queue.target_box** (assignment, L18507–L18507)
  - Signature: `target_box`
- **MisoraApp._poll_mtl_drawer_queue.target_box** (assignment, L18510–L18510)
  - Signature: `target_box`
- **MisoraApp._poll_mtl_drawer_queue.ctx_key** (assignment, L18519–L18519)
  - Signature: `ctx_key`
- **MisoraApp._poll_mtl_drawer_queue.active** (assignment, L18538–L18538)
  - Signature: `active`
- **MisoraApp._poll_mtl_drawer_queue.card** (assignment, L18549–L18549)
  - Signature: `card`
- **MisoraApp._on_mtl_drawer_apply_engine** (function, L18568–L18620)
  - Signature: `def _on_mtl_drawer_apply_engine(self, engine_name: str) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_flush_quick_edit_session`, `_get_mtl_drawer_active_box`, `_mark_document_dirty`, `_modified_boxes`, `_mtl_drawer_cards`, `_update_views`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `logger`, `set_status`, `show_toast`, `undo_journal`
- **MisoraApp._on_mtl_drawer_apply_engine.active** (assignment, L18571–L18571)
  - Signature: `active`
- **MisoraApp._on_mtl_drawer_apply_engine.card** (assignment, L18583–L18583)
  - Signature: `card`
- **MisoraApp._on_mtl_drawer_apply_engine.new_text** (assignment, L18587–L18587)
  - Signature: `new_text`
- **MisoraApp._on_mtl_drawer_apply_engine.old_sp** (assignment, L18588–L18588)
  - Signature: `old_sp`
- **MisoraApp._on_mtl_drawer_apply_engine.old_tx** (assignment, L18589–L18589)
  - Signature: `old_tx`
- **MisoraApp._on_mtl_drawer_apply_engine.box_uid** (assignment, L18590–L18590)
  - Signature: `box_uid`
- **MisoraApp._on_mtl_drawer_apply_engine.old_segs** (assignment, L18591–L18591)
  - Signature: `old_segs`
- **MisoraApp._on_mtl_drawer_apply_engine.new_segs** (assignment, L18600–L18600)
  - Signature: `new_segs`
- **MisoraApp._is_mtl_empty_or_punct** (function, L18625–L18633)
  - Signature: `@staticmethod      def _is_mtl_empty_or_punct(text: str) -> bool:`
  - Calls: `ch.isalnum`, `text.strip`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_mtl_all_script_translate_all`
- **MisoraApp._mtl_all_ctx_key** (function, L18635–L18637)
  - Signature: `def _mtl_all_ctx_key(self, box_uid: Any, engine_name: Optional[str] = None) -> Tuple[str, int, Any, str]:`
  - Calls: `hasattr`, `id`, `self.var_mtl_all_engine.get`, `str`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `current_doc`, `current_file_path`, `var_mtl_all_engine`
- **MisoraApp._mtl_all_ctx_key.eng** (assignment, L18636–L18636)
  - Signature: `eng`
- **MisoraApp._find_box_index_by_uid** (function, L18639–L18646)
  - Signature: `def _find_box_index_by_uid(self, box_uid: Any) -> Optional[Tuple[int, Box]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`
- **MisoraApp._find_box_index_by_uid.doc** (assignment, L18640–L18640)
  - Signature: `doc`
- **MisoraApp._flush_mtl_all_scratchpad** (function, L18648–L18663)
  - Signature: `def _flush_mtl_all_scratchpad(self) -> None:`
  - Calls: `getattr`, `hasattr`, `id`, `self._mtl_all_statuses.get`, `self.txt_mtl_all_scratchpad.get`, `self.txt_mtl_all_scratchpad.winfo_exists`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._set_mtl_drawer_mode`
  - `self`/`cls` attributes referenced: `_mtl_all_results`, `_mtl_all_statuses`, `current_doc`, `txt_mtl_all_scratchpad`
- **MisoraApp._flush_mtl_all_scratchpad.last_ctx** (assignment, L18652–L18652)
  - Signature: `last_ctx`
- **MisoraApp._flush_mtl_all_scratchpad.text** (assignment, L18658–L18658)
  - Signature: `text`
- **MisoraApp._load_mtl_all_scratchpad** (function, L18665–L18706)
  - Signature: `def _load_mtl_all_scratchpad(self, force_text: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._find_box_index_by_uid`, `MisoraApp._mtl_all_ctx_key`, `_hash_mtl_source`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `_find_box_index_by_uid`, `_mtl_all_ctx_key`, `_mtl_all_last_ctx`, `_mtl_all_results`, `_mtl_drawer_cache`, `lbl_mtl_all_scratch_hdr`, `txt_mtl_all_scratchpad`, `var_mtl_all_engine`
- **MisoraApp._load_mtl_all_scratchpad.doc** (assignment, L18669–L18669)
  - Signature: `doc`
- **MisoraApp._load_mtl_all_scratchpad.b_uid** (assignment, L18670–L18670)
  - Signature: `b_uid`
- **MisoraApp._load_mtl_all_scratchpad.eng** (assignment, L18671–L18671)
  - Signature: `eng`
- **MisoraApp._load_mtl_all_scratchpad.found** (assignment, L18681–L18681)
  - Signature: `found`
- **MisoraApp._load_mtl_all_scratchpad.ctx** (assignment, L18689–L18689)
  - Signature: `ctx`
- **MisoraApp._load_mtl_all_scratchpad.sp** (assignment, L18692–L18692)
  - Signature: `sp`
- **MisoraApp._load_mtl_all_scratchpad.val** (assignment, L18696–L18696)
  - Signature: `val`
- **MisoraApp._load_mtl_all_scratchpad.val** (assignment, L18698–L18698)
  - Signature: `val`
- **MisoraApp._load_mtl_all_scratchpad.src_hash** (assignment, L18700–L18700)
  - Signature: `src_hash`
- **MisoraApp._load_mtl_all_scratchpad.val** (assignment, L18701–L18701)
  - Signature: `val`
- **MisoraApp._cancel_mtl_all_batch** (function, L18708–L18745)
  - Signature: `def _cancel_mtl_all_batch(self) -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._teardown_app_resources`, `MisoraApp.close_file`, `MisoraApp.open_file`, `MisoraApp.save_project`
  - `self`/`cls` attributes referenced: `_mtl_all_batch_gen`, `_mtl_all_executor`, `_mtl_batch_pending`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `after_cancel`
- **MisoraApp._cancel_mtl_all_batch.old_gen** (assignment, L18715–L18715)
  - Signature: `old_gen`
- **MisoraApp._cancel_mtl_all_batch.cancel_ev** (assignment, L18719–L18719)
  - Signature: `cancel_ev`
- **MisoraApp._cancel_mtl_all_batch.executor** (assignment, L18725–L18725)
  - Signature: `executor`
- **MisoraApp._on_mtl_all_engine_changed** (function, L18747–L18750)
  - Signature: `def _on_mtl_all_engine_changed(self, _event=None) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_flush_mtl_all_scratchpad`, `_refresh_mtl_all_script_view`
- **MisoraApp._on_mtl_all_list_click** (function, L18752–L18772)
  - Signature: `def _on_mtl_all_list_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
  - `self`/`cls` attributes referenced: `_flush_mtl_all_scratchpad`, `_mtl_all_selected_uid`, `_refresh_mtl_all_script_view`, `txt_mtl_all_list`
- **MisoraApp._on_mtl_all_list_click.idx_str** (assignment, L18757–L18757)
  - Signature: `idx_str`
- **MisoraApp._on_mtl_all_list_click.clicked_line** (assignment, L18758–L18758)
  - Signature: `clicked_line`
- **MisoraApp._on_mtl_all_list_click.target_uid** (assignment, L18762–L18762)
  - Signature: `target_uid`
- **MisoraApp._on_mtl_all_list_click.target_uid** (assignment, L18765–L18765)
  - Signature: `target_uid`
- **MisoraApp._refresh_mtl_all_script_view** (function, L18774–L18857)
  - Signature: `def _refresh_mtl_all_script_view(self, preserve_scroll: bool = False) -> None:`
  - Calls: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp.is_box_locked`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_drawer_box`
  - `self`/`cls` attributes referenced: `_load_mtl_all_scratchpad`, `_mtl_all_block_ranges`, `_mtl_all_ctx_key`, `_mtl_all_errors`, `_mtl_all_results`, `_mtl_all_selected_uid`, `_mtl_all_statuses`, `_mtl_drawer_cache`, `is_box_locked`, `txt_mtl_all_list`, `var_mtl_all_engine`
- **MisoraApp._refresh_mtl_all_script_view.y_frac** (assignment, L18779–L18779)
  - Signature: `y_frac`
- **MisoraApp._refresh_mtl_all_script_view.y_frac** (assignment, L18782–L18782)
  - Signature: `y_frac`
- **MisoraApp._refresh_mtl_all_script_view.y_frac** (assignment, L18784–L18784)
  - Signature: `y_frac`
- **MisoraApp._refresh_mtl_all_script_view.doc** (assignment, L18786–L18786)
  - Signature: `doc`
- **MisoraApp._refresh_mtl_all_script_view.eng** (assignment, L18787–L18787)
  - Signature: `eng`
- **MisoraApp._refresh_mtl_all_script_view.msg** (assignment, L18794–L18794)
  - Signature: `msg`
- **MisoraApp._refresh_mtl_all_script_view.valid_uids** (assignment, L18800–L18800)
  - Signature: `valid_uids`
- **MisoraApp._refresh_mtl_all_script_view.active_idx** (assignment, L18802–L18802)
  - Signature: `active_idx`
- **MisoraApp._refresh_mtl_all_script_view.status_meta** (assignment, L18805–L18811)
  - Signature: `status_meta`
- **MisoraApp._refresh_mtl_all_script_view.b_uid** (assignment, L18814–L18814)
  - Signature: `b_uid`
- **MisoraApp._refresh_mtl_all_script_view.ctx** (assignment, L18815–L18815)
  - Signature: `ctx`
- **MisoraApp._refresh_mtl_all_script_view.src_text** (assignment, L18816–L18816)
  - Signature: `src_text`
- **MisoraApp._refresh_mtl_all_script_view.src_hash** (assignment, L18817–L18817)
  - Signature: `src_hash`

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
- Previous: `MisoraApp._get_mtl_drawer_active_box.b_idx` (L18294–L18294)
- Next: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__` (L19082–L19095)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 18275–18298
```text
        if active is not None:
            _, box = active
            text = box.clean_text or ""
        if text:
            if self.safe_clipboard_set(text) is False:
                self.show_toast(f"Clipboard busy — opened {engine_name}", is_error=True)
            else:
                self.show_toast(f"Copied active box text to clipboard — opened {engine_name}")
        else:
            self.show_toast(f"No active box text — opened {engine_name}")
        try:
            webbrowser.open(url, new=2)
        except Exception:
            self.show_toast(f"Failed to open {engine_name} web translator")

    def _get_mtl_drawer_active_box(self) -> Optional[Tuple[int, Box]]:
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes or getattr(self, "is_box0_active", False):
            return None
        b_idx = getattr(self, "current_box_idx", 0)
        if b_idx < 0 or b_idx >= len(doc.boxes):
            return None
        return b_idx, doc.boxes[b_idx]

```
### After — source lines 19082–19105
```text
                def __init__(self, max_workers: int, cancel_ev: threading.Event):
                    self._q: queue.Queue = queue.Queue(maxsize=max_workers * 4)
                    self._batch_cancel = cancel_ev
                    self._shutdown_ev = threading.Event()
                    self._cancel_ev = threading.Event()
                    self._workers: List[threading.Thread] = []
                    for i in range(max_workers):
                        t = threading.Thread(
                            target=self._worker_loop,
                            name=f"MisoraMTLAll-{i}",
                            daemon=True,
                        )
                        t.start()
                        self._workers.append(t)

                def _worker_loop(self) -> None:
                    while not self._cancel_ev.is_set():
                        if self._shutdown_ev.is_set() and self._q.empty():
                            break
                        try:
                            fn, args = self._q.get(timeout=0.05)
                        except queue.Empty:
                            if self._shutdown_ev.is_set():
                                break
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
