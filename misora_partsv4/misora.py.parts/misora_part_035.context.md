# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `35` — original lines `16595:1` to `17093:3`
- Original byte range: `[ 792742, 816950 )`
- Exact source file: `misora_part_035_L16595-L17093.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6849` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._sync_edit_menu_states`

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
### `MisoraApp._sync_edit_menu_states` (function, L16595–L16608)
```text
    def _sync_edit_menu_states(self) -> None:
        """Dynamically update Undo/Redo labels and states in Edit menu."""
        if not hasattr(self, "edit_menu"):
            return
        try:
            cur_fp = str(self.current_file_path) if self.current_file_path else None
            can_u = self.undo_journal.can_undo(cur_fp)
            u_lbl = self.undo_journal.undo_label(cur_fp)
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._sync_edit_menu_states** (function, L16595–L16608)
  - Signature: `def _sync_edit_menu_states(self) -> None:`
  - Calls: `hasattr`, `self.edit_menu.entryconfigure`, `self.undo_journal.can_redo`, `self.undo_journal.can_undo`, `self.undo_journal.redo_label`, `self.undo_journal.undo_label`, `str`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._dirty_state_changed`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.on_redo`, `MisoraApp.on_undo`, `MisoraApp.open_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `current_file_path`, `edit_menu`, `undo_journal`
- **MisoraApp._sync_edit_menu_states.cur_fp** (assignment, L16600–L16600)
  - Signature: `cur_fp`
- **MisoraApp._sync_edit_menu_states.can_u** (assignment, L16601–L16601)
  - Signature: `can_u`
- **MisoraApp._sync_edit_menu_states.u_lbl** (assignment, L16602–L16602)
  - Signature: `u_lbl`
- **MisoraApp._sync_edit_menu_states.can_r** (assignment, L16604–L16604)
  - Signature: `can_r`
- **MisoraApp._sync_edit_menu_states.r_lbl** (assignment, L16605–L16605)
  - Signature: `r_lbl`
- **MisoraApp._switch_dock_tab** (function, L16613–L16630)
  - Signature: `def _switch_dock_tab(self, tab_name: str) -> None:`
  - Calls: `MisoraApp._refresh_opened_files_list`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp.on_start_search`
  - `self`/`cls` attributes referenced: `_left_dock_tab`, `_refresh_opened_files_list`, `btn_tab_files`, `btn_tab_search`, `tab_files_frame`, `tab_search_frame`, `theme`
- **MisoraApp._switch_dock_tab.t** (assignment, L16616–L16616)
  - Signature: `t`
- **MisoraApp._switch_dock_tab.active_fg** (assignment, L16617–L16617)
  - Signature: `active_fg`
- **MisoraApp._switch_dock_tab.normal_fg** (assignment, L16618–L16618)
  - Signature: `normal_fg`
- **MisoraApp._set_left_panel_visible** (function, L16632–L16670)
  - Signature: `def _set_left_panel_visible(self, visible: bool) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._on_toggle_left_panel`, `MisoraApp._toggle_dock_collapse`
  - `self`/`cls` attributes referenced: `_dock_collapsed`, `_is_widget_packed`, `_left_dock_width`, `btn_reopen_left`, `h_paned`, `left_frame`, `right_frame`, `v_paned`, `var_show_left_panel`
- **MisoraApp._set_left_panel_visible.panes** (assignment, L16638–L16638)
  - Signature: `panes`
- **MisoraApp._set_left_panel_visible.target_w** (assignment, L16645–L16645)
  - Signature: `target_w`
- **MisoraApp._set_left_panel_visible.current_w** (assignment, L16658–L16658)
  - Signature: `current_w`
- **MisoraApp._on_toggle_left_panel** (function, L16672–L16675)
  - Signature: `def _on_toggle_left_panel(self) -> None:`
  - Calls: `MisoraApp._set_left_panel_visible`
  - `self`/`cls` attributes referenced: `_set_left_panel_visible`, `var_show_left_panel`
- **MisoraApp._on_toggle_left_panel.show** (assignment, L16674–L16674)
  - Signature: `show`
- **MisoraApp._toggle_dock_collapse** (function, L16677–L16680)
  - Signature: `def _toggle_dock_collapse(self) -> None:`
  - Calls: `MisoraApp._set_left_panel_visible`
  - `self`/`cls` attributes referenced: `_set_left_panel_visible`
- **MisoraApp._toggle_dock_collapse.is_collapsed** (assignment, L16679–L16679)
  - Signature: `is_collapsed`
- **MisoraApp._refresh_opened_files_list** (function, L16682–L16712)
  - Signature: `def _refresh_opened_files_list(self) -> None:`
  - Calls: `bool`, `enumerate`, `hasattr`, `info.get`, `len`, `self.lbl_files_title.config`, `self.open_documents.items`, `self.txt_opened_files.config`, `self.txt_opened_files.delete`, `self.txt_opened_files.insert`
  - Called by: `MisoraApp._dirty_state_changed`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_document_entry`, `MisoraApp._switch_dock_tab`, `MisoraApp.close_file`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_opened_files_line_map`, `current_file_path`, `lbl_files_title`, `open_documents`, `txt_opened_files`
- **MisoraApp._refresh_opened_files_list.count** (assignment, L16690–L16690)
  - Signature: `count`
- **MisoraApp._refresh_opened_files_list.line_no** (assignment, L16694–L16694)
  - Signature: `line_no`
- **MisoraApp._refresh_opened_files_list.is_active** (assignment, L16696–L16696)
  - Signature: `is_active`
- **MisoraApp._refresh_opened_files_list.is_dirty** (assignment, L16697–L16697)
  - Signature: `is_dirty`
- **MisoraApp._refresh_opened_files_list.prefix** (assignment, L16699–L16699)
  - Signature: `prefix`
- **MisoraApp._refresh_opened_files_list.dirty_mark** (assignment, L16700–L16700)
  - Signature: `dirty_mark`
- **MisoraApp._refresh_opened_files_list.tag_name** (assignment, L16701–L16701)
  - Signature: `tag_name`
- **MisoraApp._refresh_opened_files_list.boxes** (assignment, L16707–L16707)
  - Signature: `boxes`
- **MisoraApp._refresh_opened_files_list.detail** (assignment, L16708–L16708)
  - Signature: `detail`
- **MisoraApp._on_opened_files_click** (function, L16714–L16729)
  - Signature: `def _on_opened_files_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp.close_file`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `close_file`, `current_file_path`, `open_file`, `txt_opened_files`
- **MisoraApp._on_opened_files_click.idx_str** (assignment, L16716–L16716)
  - Signature: `idx_str`
- **MisoraApp._on_opened_files_click.line_no** (assignment, L16717–L16717)
  - Signature: `line_no`
- **MisoraApp._on_opened_files_click.col_no** (assignment, L16718–L16718)
  - Signature: `col_no`
- **MisoraApp._on_opened_files_click.fpath** (assignment, L16719–L16719)
  - Signature: `fpath`
- **MisoraApp._on_opened_files_click.line_text** (assignment, L16723–L16723)
  - Signature: `line_text`
- **MisoraApp._prune_document_caches** (function, L16731–L16818)
  - Signature: `def _prune_document_caches(          self,          file_path: Optional[Union[str, Path]],          doc: Optional[Any],          extra_uids: Optional[Iterable[Any]] = None,      ) -> None:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches._matches_ctx`, `_get_box_uid`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.close_file`, `MisoraApp.on_replace_all`, `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `_mtl_all_block_ranges`, `_mtl_all_last_ctx`, `_mtl_all_selected_uid`, `_mtl_drawer_active_context`, `_mtl_drawer_latest_seq`, `_norm_meta_path_key`, `_original_metadata_by_path`, `sync_manager`
- **MisoraApp._prune_document_caches.fp_str** (assignment, L16738–L16738)
  - Signature: `fp_str`
- **MisoraApp._prune_document_caches.doc_id** (assignment, L16739–L16739)
  - Signature: `doc_id`
- **MisoraApp._prune_document_caches.meta_key** (assignment, L16740–L16740)
  - Signature: `meta_key`
- **MisoraApp._prune_document_caches.doc_uids** (assignment, L16744–L16744)
  - Signature: `doc_uids`
- **MisoraApp._prune_document_caches.u** (assignment, L16747–L16747)
  - Signature: `u`
- **MisoraApp._prune_document_caches.other_uids** (assignment, L16756–L16756)
  - Signature: `other_uids`
- **MisoraApp._prune_document_caches.other_doc** (assignment, L16762–L16762)
  - Signature: `other_doc`
- **MisoraApp._prune_document_caches.ou** (assignment, L16767–L16767)
  - Signature: `ou`
- **MisoraApp._prune_document_caches.other_jp** (assignment, L16770–L16770)
  - Signature: `other_jp`
- **MisoraApp._prune_document_caches.uids_to_prune** (assignment, L16773–L16773)
  - Signature: `uids_to_prune`
- **MisoraApp._prune_document_caches._matches_ctx** (function, L16775–L16782)
  - Signature: `def _matches_ctx(k: Any) -> bool:`
  - Calls: `isinstance`, `len`
  - Called by: `MisoraApp._prune_document_caches`
- **MisoraApp._prune_document_caches.mapping** (assignment, L16785–L16785)
  - Signature: `mapping`
- **MisoraApp._prune_document_caches.req_seqs** (assignment, L16790–L16790)
  - Signature: `req_seqs`
- **MisoraApp._prune_document_caches.latest_seq_map** (assignment, L16795–L16795)
  - Signature: `latest_seq_map`
- **MisoraApp._prune_document_caches.last_ctx** (assignment, L16800–L16800)
  - Signature: `last_ctx`
- **MisoraApp._prune_document_caches.is_active_match** (assignment, L16804–L16807)
  - Signature: `is_active_match`
- **MisoraApp._reset_editor_to_empty_state** (function, L16820–L16857)
  - Signature: `def _reset_editor_to_empty_state(self) -> None:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._clear_card_registry`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._reset_speaker_pin`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`
  - Called by: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_build_window_title`, `_clear_card_registry`, `_clear_hidden_box0_widgets`, `_current_project_path`, `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_original_box_texts`, `_original_jp_by_uid`, `_plain_text_content`, `_reset_speaker_pin`, `_selected_boxes`, `_sync_edit_menu_states`, `_update_views`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_bundle_file`, `is_dirty`, `lbl_status`, `title`, `undo_journal`
- **MisoraApp.close_file** (function, L16859–L16941)
  - Signature: `def close_file(self, file_path: Path) -> bool:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._save_document_entry`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_opened_files_click`, `MisoraApp.close_all_files`, `MisoraApp.close_all_unmodified`, `MisoraApp.close_others`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_cancel_mtl_all_batch`, `_find_open_doc_key`, `_flush_active_widget`, `_norm_meta_path_key`, `_prune_document_caches`, `_refresh_opened_files_list`, `_reset_editor_to_empty_state`, `_save_document_entry`, `_saved_state_checkpoints`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_dirty`, `logger`, `open_documents`, `open_file`, `undo_journal`
- **MisoraApp.close_file.file_path** (assignment, L16864–L16864)
  - Signature: `file_path`
- **MisoraApp.close_file.matched_k** (assignment, L16865–L16865)
  - Signature: `matched_k`
- **MisoraApp.close_file.doc_key** (assignment, L16866–L16866)
  - Signature: `doc_key`
- **MisoraApp.close_file.is_active** (assignment, L16867–L16870)
  - Signature: `is_active`
- **MisoraApp.close_file.info** (assignment, L16875–L16875)
  - Signature: `info`
- **MisoraApp.close_file.is_dirty** (assignment, L16876–L16876)
  - Signature: `is_dirty`
- **MisoraApp.close_file.ans** (assignment, L16879–L16883)
  - Signature: `ans`
- **MisoraApp.close_file.closed_env** (assignment, L16895–L16895)
  - Signature: `closed_env`
- **MisoraApp.close_file.closed_doc** (assignment, L16896–L16896)
  - Signature: `closed_doc`
- **MisoraApp.close_file.closed_jp_uids** (assignment, L16897–L16897)
  - Signature: `closed_jp_uids`
- **MisoraApp.close_file.entry_dict** (assignment, L16899–L16899)
  - Signature: `entry_dict`
- **MisoraApp.close_file.closed_env** (assignment, L16900–L16900)
  - Signature: `closed_env`
- **MisoraApp.close_file.closed_doc** (assignment, L16901–L16901)
  - Signature: `closed_doc`
- **MisoraApp.close_file.orig_jp** (assignment, L16902–L16902)
  - Signature: `orig_jp`
- **MisoraApp.close_file.closed_jp_uids** (assignment, L16904–L16904)
  - Signature: `closed_jp_uids`
- **MisoraApp.close_file.closed_doc** (assignment, L16911–L16911)
  - Signature: `closed_doc`
- **MisoraApp.close_file.closed_jp_uids** (assignment, L16913–L16913)
  - Signature: `closed_jp_uids`
- **MisoraApp.close_file.switched** (assignment, L16925–L16925)
  - Signature: `switched`
- **MisoraApp.close_file.switched** (assignment, L16928–L16928)
  - Signature: `switched`
- **MisoraApp.close_others** (function, L16943–L16949)
  - Signature: `def close_others(self, keep_path: Path) -> None:`
  - Calls: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `close_file`, `open_documents`
- **MisoraApp.close_others.keep_path** (assignment, L16945–L16945)
  - Signature: `keep_path`
- **MisoraApp.close_others.to_close** (assignment, L16946–L16946)
  - Signature: `to_close`
- **MisoraApp.close_all_unmodified** (function, L16951–L16960)
  - Signature: `def close_all_unmodified(self) -> None:`
  - Calls: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `close_file`, `current_file_path`, `is_dirty`, `open_documents`
- **MisoraApp.close_all_unmodified.to_close** (assignment, L16953–L16953)
  - Signature: `to_close`
- **MisoraApp.close_all_unmodified.is_dirty** (assignment, L16955–L16955)
  - Signature: `is_dirty`
- **MisoraApp.close_all_files** (function, L16962–L16966)
  - Signature: `def close_all_files(self) -> None:`
  - Calls: `MisoraApp.close_file`
  - `self`/`cls` attributes referenced: `close_file`, `open_documents`
- **MisoraApp._close_all_documents_without_prompt** (function, L16968–L17010)
  - Signature: `def _close_all_documents_without_prompt(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._clear_card_registry`, `MisoraApp._prune_document_caches`
  - Called by: `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_clear_card_registry`, `_current_project_path`, `_locked_box_uids`, `_locked_boxes`, `_modified_box_uids`, `_modified_boxes`, `_original_box_texts`, `_original_jp_by_uid`, `_original_metadata_by_path`, `_plain_text_content`, `_prune_document_caches`, `_saved_state_checkpoints`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `is_bundle_file`, `is_dirty`, `open_documents`, `undo_journal`
- **MisoraApp._close_all_documents_without_prompt.env** (assignment, L16973–L16973)
  - Signature: `env`
- **MisoraApp._close_all_documents_without_prompt.doc** (assignment, L16974–L16974)
  - Signature: `doc`
- **MisoraApp._close_all_documents_without_prompt.jp_uids** (assignment, L16975–L16975)
  - Signature: `jp_uids`
- **MisoraApp.on_save_project** (function, L17012–L17033)
  - Signature: `def on_save_project(self, save_as: bool = False) -> bool:`
  - Calls: `MisoraApp.save_project`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `last_opened_dir`, `open_documents`, `save_project`
- **MisoraApp.on_save_project.cur_ws** (assignment, L17017–L17017)
  - Signature: `cur_ws`
- **MisoraApp.on_save_project.init_dir** (assignment, L17020–L17022)
  - Signature: `init_dir`
- **MisoraApp.on_save_project.init_file** (assignment, L17023–L17023)
  - Signature: `init_file`
- **MisoraApp.on_save_project.target** (assignment, L17024–L17030)
  - Signature: `target`
- **MisoraApp.save_project** (function, L17035–L17092)
  - Signature: `def save_project(self, workspace_path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_active_widget`, `MisoraApp._save_active_document_state`, `MisoraApp.show_toast`, `get_document_stable_locks`
  - Called by: `MisoraApp.on_save_project`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_current_project_path`, `_exit_raw_edit_mode`, `_flush_active_widget`, `_save_active_document_state`, `current_file_path`, `lbl_status`, `logger`, `open_documents`, `scope_var`, `show_toast`, `var_continuous_view`
- **MisoraApp.save_project.ws_path** (assignment, L17044–L17044)
  - Signature: `ws_path`
- **MisoraApp.save_project.ws_dir** (assignment, L17045–L17045)
  - Signature: `ws_dir`
- **MisoraApp.save_project.file_entries** (assignment, L17047–L17047)
  - Signature: `file_entries`
- **MisoraApp.save_project.p** (assignment, L17049–L17049)
  - Signature: `p`
- **MisoraApp.save_project.rel** (assignment, L17050–L17050)
  - Signature: `rel`
- **MisoraApp.save_project.doc** (assignment, L17051–L17051)
  - Signature: `doc`
- **MisoraApp.save_project.locked_uids** (assignment, L17052–L17052)
  - Signature: `locked_uids`
- **MisoraApp.save_project.orig_jp_by_uid** (assignment, L17053–L17053)
  - Signature: `orig_jp_by_uid`
- **MisoraApp.save_project.stable_pairs** (assignment, L17054–L17054)
  - Signature: `stable_pairs`
- **MisoraApp.save_project.locked_keys** (assignment, L17055–L17055)
  - Signature: `locked_keys`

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
- Previous: `MisoraApp._apply_delta.target_w` (L16588–L16588)
- Next: `MisoraApp.on_open_project` (L17094–L17103)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 16571–16594
```text
                        self.set_status("Undo/Redo rollback incomplete — see error details.", is_error=True)
                    messagebox.showerror("Undo/Redo Error", err_text)
                else:
                    messagebox.showerror(
                        "Undo/Redo Error",
                        f"Failed applying bulk file changes:\n{ex}\n\nOperation was safely rolled back."
                    )
                raise

            if active_updated and refresh_ui:
                self._update_views()
                self._dirty_state_changed()
                if hasattr(self, "_sync_edit_menu_states"):
                    self._sync_edit_menu_states()

        if prev_caret:
            try:
                target_w = self._get_active_text_widget()
                if target_w and target_w.winfo_exists():
                    target_w.mark_set(tk.INSERT, prev_caret)
            except Exception:
                pass
        return True

```
### After — source lines 17094–17117
```text
    def on_open_project(self) -> None:
        """Prompt for a .misora file and open the workspace session."""
        init_dir = str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) and self.last_opened_dir.exists() else None
        target = filedialog.askopenfilename(
            initialdir=init_dir,
            title="Open Misora Project",
            filetypes=[("Misora Project", f"*{MISORA_WORKSPACE_EXT}"), ("All Files", "*.*")],
        )
        if target:
            self.open_project(Path(target))

    def open_project(self, workspace_path: Union[str, Path]) -> bool:
        """Open a .misora v1 workspace session with U-B18 diff dialog and stable lock matching."""
        ws_path = Path(workspace_path).resolve()
        ws_dir = ws_path.parent
        try:
            session = load_workspace(ws_path)
        except (WorkspaceError, UnicodeDecodeError, OSError) as exc:
            self.logger.error("Workspace", f"Failed to load '{ws_path}': {exc}")
            messagebox.showerror("Open Project Error", f"Could not open project '{ws_path.name}':\n{exc}", parent=self)
            return False

        resolved_entries: List[Tuple[WorkspaceFileEntry, Optional[Path]]] = []
        missing_labels: List[str] = []
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
