# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `20` — original lines `9298:1` to `9793:3`
- Original byte range: `[ 429184, 453909 )`
- Exact source file: `misora_part_020_L9298-L9793.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6804` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_apply_raw_commands`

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
### `MisoraApp.on_apply_raw_commands` (function, L9298–L9401)
```text
    def on_apply_raw_commands(self) -> None:
        """Confirm, validate, and atomically commit whole-file Raw Commands v2 edits (FEAT-11)."""
        if not self.current_doc:
            return
        self._flush_quick_edit_session()
        confirmed = messagebox.askyesno(
            "Apply Raw Commands",
            "Applying Raw Commands will replace all workspace records for the current document.\n\n"
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_apply_raw_commands** (function, L9298–L9401)
  - Signature: `def on_apply_raw_commands(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._parse_and_validate_raw_v2`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `_get_box_uid`, `get_document_stable_locks`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_exit_raw_edit_mode`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_parse_and_validate_raw_v2`, `_remap_locks_and_jp_keys`, `_sync_clean_view_to_current_box`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `lbl_status`, `logger`, `sync_manager`, `txt_raw`, `undo_journal`
- **MisoraApp.on_apply_raw_commands.confirmed** (assignment, L9303–L9308)
  - Signature: `confirmed`
- **MisoraApp.on_apply_raw_commands.raw_text** (assignment, L9312–L9312)
  - Signature: `raw_text`
- **MisoraApp.on_apply_raw_commands.candidate** (assignment, L9314–L9314)
  - Signature: `candidate`
- **MisoraApp.on_apply_raw_commands.old_records** (assignment, L9328–L9328)
  - Signature: `old_records`
- **MisoraApp.on_apply_raw_commands.old_removed** (assignment, L9329–L9329)
  - Signature: `old_removed`
- **MisoraApp.on_apply_raw_commands.old_box_idx** (assignment, L9330–L9330)
  - Signature: `old_box_idx`
- **MisoraApp.on_apply_raw_commands.old_is_box0** (assignment, L9331–L9331)
  - Signature: `old_is_box0`
- **MisoraApp.on_apply_raw_commands.old_locked_uids** (assignment, L9332–L9332)
  - Signature: `old_locked_uids`
- **MisoraApp.on_apply_raw_commands.old_jp_by_uid** (assignment, L9333–L9333)
  - Signature: `old_jp_by_uid`
- **MisoraApp.on_apply_raw_commands.old_boxes_snap** (assignment, L9335–L9335)
  - Signature: `old_boxes_snap`
- **MisoraApp.on_apply_raw_commands.old_box_uids** (assignment, L9336–L9336)
  - Signature: `old_box_uids`
- **MisoraApp.on_apply_raw_commands.stable_locks** (assignment, L9337–L9337)
  - Signature: `stable_locks`
- **MisoraApp.on_apply_raw_commands.old_jp_by_ordinal** (assignment, L9338–L9341)
  - Signature: `old_jp_by_ordinal`
- **MisoraApp.on_apply_raw_commands.old_clean_by_ordinal** (assignment, L9342–L9342)
  - Signature: `old_clean_by_ordinal`
- **MisoraApp.on_apply_raw_commands.new_box_uids** (assignment, L9350–L9350)
  - Signature: `new_box_uids`
- **MisoraApp.on_apply_raw_commands.outgoing_uids** (assignment, L9351–L9351)
  - Signature: `outgoing_uids`
- **MisoraApp.on_apply_raw_commands.new_records** (assignment, L9370–L9370)
  - Signature: `new_records`
- **MisoraApp.on_apply_raw_commands.new_locked_uids** (assignment, L9371–L9371)
  - Signature: `new_locked_uids`
- **MisoraApp.on_apply_raw_commands.new_jp_by_uid** (assignment, L9372–L9372)
  - Signature: `new_jp_by_uid`
- **MisoraApp._flush_continuous_card_edits** (function, L9406–L9472)
  - Signature: `def _flush_continuous_card_edits(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_continuous_key_release`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._sync_continuous_box_from_widget`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_boxes`, `_plain_text_content`, `current_doc`, `current_file_path`, `logger`, `open_documents`, `set_status`, `txt_continuous`, `undo_journal`, `var_preview_compiled`
- **MisoraApp._flush_continuous_card_edits.new_tx** (assignment, L9411–L9411)
  - Signature: `new_tx`
- **MisoraApp._flush_continuous_card_edits.old_tx** (assignment, L9413–L9413)
  - Signature: `old_tx`
- **MisoraApp._flush_continuous_card_edits.txt_w** (assignment, L9436–L9436)
  - Signature: `txt_w`
- **MisoraApp._flush_continuous_card_edits.new_tx** (assignment, L9438–L9438)
  - Signature: `new_tx`
- **MisoraApp._flush_continuous_card_edits.box** (assignment, L9439–L9439)
  - Signature: `box`
- **MisoraApp._flush_continuous_card_edits.old_sp** (assignment, L9441–L9441)
  - Signature: `old_sp`
- **MisoraApp._flush_continuous_card_edits.old_tx** (assignment, L9442–L9442)
  - Signature: `old_tx`
- **MisoraApp._flush_continuous_card_edits.box_uid** (assignment, L9443–L9443)
  - Signature: `box_uid`
- **MisoraApp._flush_continuous_card_edits.old_segs** (assignment, L9444–L9444)
  - Signature: `old_segs`
- **MisoraApp._flush_continuous_card_edits.new_segs** (assignment, L9452–L9452)
  - Signature: `new_segs`
- **MisoraApp._flush_continuous_card_edits.refreshed_box** (assignment, L9454–L9454)
  - Signature: `refreshed_box`
- **MisoraApp._flush_continuous_card_edits.new_segs** (assignment, L9456–L9456)
  - Signature: `new_segs`
- **MisoraApp._flush_continuous_card_edits.delta** (assignment, L9458–L9469)
  - Signature: `delta`
- **MisoraApp._on_card_text_edited** (function, L9474–L9549)
  - Signature: `def _on_card_text_edited(self, box_idx: int, txt_w: tk.Text, gutter: Optional[tk.Text] = None) -> bool:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_ngui_tags_for_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
  - `self`/`cls` attributes referenced: `_apply_gutter_overflow_tag`, `_flush_quick_edit_session`, `_highlight_ngui_tags_for_widget`, `_mark_document_dirty`, `_modified_boxes`, `_refresh_quick_edit_pane`, `_update_raw_view`, `cont_canvas`, `current_doc`, `current_file_path`, `logger`, `set_status`, `undo_journal`, `var_preview_compiled`
- **MisoraApp._on_card_text_edited.new_tx** (assignment, L9482–L9482)
  - Signature: `new_tx`
- **MisoraApp._on_card_text_edited.box** (assignment, L9483–L9483)
  - Signature: `box`
- **MisoraApp._on_card_text_edited.mutated** (assignment, L9484–L9484)
  - Signature: `mutated`
- **MisoraApp._on_card_text_edited.old_sp** (assignment, L9486–L9486)
  - Signature: `old_sp`
- **MisoraApp._on_card_text_edited.old_tx** (assignment, L9487–L9487)
  - Signature: `old_tx`
- **MisoraApp._on_card_text_edited.box_uid** (assignment, L9488–L9488)
  - Signature: `box_uid`
- **MisoraApp._on_card_text_edited.old_segs** (assignment, L9489–L9489)
  - Signature: `old_segs`
- **MisoraApp._on_card_text_edited.new_segs** (assignment, L9497–L9497)
  - Signature: `new_segs`
- **MisoraApp._on_card_text_edited.refreshed_box** (assignment, L9499–L9499)
  - Signature: `refreshed_box`
- **MisoraApp._on_card_text_edited.new_segs** (assignment, L9501–L9501)
  - Signature: `new_segs`
- **MisoraApp._on_card_text_edited.delta** (assignment, L9503–L9514)
  - Signature: `delta`
- **MisoraApp._on_card_text_edited.mutated** (assignment, L9522–L9522)
  - Signature: `mutated`
- **MisoraApp._on_card_text_edited.line_count** (assignment, L9525–L9525)
  - Signature: `line_count`
- **MisoraApp._on_card_text_edited.eff_height** (assignment, L9526–L9526)
  - Signature: `eff_height`
- **MisoraApp._on_card_focus_in** (function, L9551–L9562)
  - Signature: `def _on_card_focus_in(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._highlight_active_card_header`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_raw_view`
  - `self`/`cls` attributes referenced: `_highlight_active_card_header`, `_sync_header_controls_for_card`, `_update_raw_view`, `current_box_idx`, `current_doc`, `is_box0_active`
- **MisoraApp._clear_card_registry** (function, L9564–L9608)
  - Signature: `def _clear_card_registry(self) -> None:`
  - Calls: `box0.txt_summary.config`, `box0.txt_summary.delete`, `box0.txt_summary.winfo_exists`, `card.destroy`, `card.txt_body.config`, `card.txt_body.delete`, `card.txt_body.winfo_exists`, `card.winfo_exists`, `card_info.get`, `getattr`, `hasattr`, `list`, `self._as_slot_heights.clear`, `self._as_slot_offsets.clear`, `self._as_slots.clear`, `self._as_visible_cards.clear`, `self._card_widgets.clear`, `self._card_widgets.items`, `self.cont_canvas.itemconfigure`, `self.cont_canvas.winfo_exists`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.destroy`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_as_visible_cards`, `_card_widgets`, `_qe_session`, `cont_canvas`
- **MisoraApp._clear_card_registry.card** (assignment, L9567–L9567)
  - Signature: `card`
- **MisoraApp._clear_card_registry.box0** (assignment, L9597–L9597)
  - Signature: `box0`
- **MisoraApp._highlight_active_card_header** (function, L9610–L9630)
  - Signature: `def _highlight_active_card_header(self, active_idx: int) -> None:`
  - Calls: `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._on_card_focus_in`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_is_light_theme`, `theme`
- **MisoraApp._highlight_active_card_header.t** (assignment, L9612–L9612)
  - Signature: `t`
- **MisoraApp._highlight_active_card_header.hdr** (assignment, L9616–L9616)
  - Signature: `hdr`
- **MisoraApp._highlight_active_card_header.is_active** (assignment, L9619–L9619)
  - Signature: `is_active`
- **MisoraApp._highlight_active_card_header.bg_col** (assignment, L9621–L9621)
  - Signature: `bg_col`
- **MisoraApp._highlight_active_card_header.bg_col** (assignment, L9623–L9623)
  - Signature: `bg_col`
- **MisoraApp._sync_header_controls_for_card** (function, L9632–L9667)
  - Signature: `def _sync_header_controls_for_card(self, box_idx: int) -> None:`
  - Calls: `hasattr`, `len`, `self.btn_next.config`, `self.btn_prev.config`, `self.btn_speaker_dropdown.config`, `self.current_doc.has_metadata`, `self.entry_speaker.config`, `self.lbl_box_counter.config`, `self.lbl_segs_badge.config`, `self.lbl_voice_cue.config`, `self.speaker_var.set`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_card_focus_in`
  - `self`/`cls` attributes referenced: `_speaker_ac_user_typed`, `btn_next`, `btn_prev`, `btn_speaker_dropdown`, `current_doc`, `entry_speaker`, `lbl_box_counter`, `lbl_segs_badge`, `lbl_voice_cue`, `speaker_var`
- **MisoraApp._sync_header_controls_for_card.total** (assignment, L9636–L9636)
  - Signature: `total`
- **MisoraApp._sync_header_controls_for_card.box** (assignment, L9651–L9651)
  - Signature: `box`
- **MisoraApp._sync_header_controls_for_card.can_prev** (assignment, L9664–L9664)
  - Signature: `can_prev`
- **MisoraApp._copy_single_card_dialogue** (function, L9669–L9675)
  - Signature: `def _copy_single_card_dialogue(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `clipboard_append`, `clipboard_clear`, `current_doc`, `show_toast`
- **MisoraApp._copy_single_card_dialogue.text** (assignment, L9672–L9672)
  - Signature: `text`
- **MisoraApp._card_shortcut_wrap** (function, L9677–L9687)
  - Signature: `def _card_shortcut_wrap(self, w: tk.Text, open_t: str, close_t: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`
- **MisoraApp._card_shortcut_wrap.sel_first** (assignment, L9680–L9680)
  - Signature: `sel_first`
- **MisoraApp._card_shortcut_wrap.sel_last** (assignment, L9681–L9681)
  - Signature: `sel_last`
- **MisoraApp._card_shortcut_wrap.txt** (assignment, L9682–L9682)
  - Signature: `txt`
- **MisoraApp._highlight_ngui_tags_for_widget** (function, L9689–L9701)
  - Signature: `def _highlight_ngui_tags_for_widget(self, w: tk.Text) -> None:`
  - Calls: `MisoraApp._apply_overflow_highlights`
  - Called by: `MisoraApp._on_card_text_edited`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_apply_overflow_highlights`, `var_preview_compiled`
- **MisoraApp._highlight_ngui_tags_for_widget.tx** (assignment, L9697–L9697)
  - Signature: `tx`
- **MisoraApp.on_copy_script** (function, L9703–L9717)
  - Signature: `def on_copy_script(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `current_doc`, `lbl_status`, `safe_clipboard_set`, `set_status`, `show_toast`
- **MisoraApp.on_copy_script.csif_text** (assignment, L9710–L9710)
  - Signature: `csif_text`
- **MisoraApp.on_copy_script.box_count** (assignment, L9715–L9715)
  - Signature: `box_count`
- **MisoraApp.on_copy_script_triple_enter** (assignment, L9719–L9719)
  - Signature: `on_copy_script_triple_enter`
- **MisoraApp._on_cont_mousewheel** (function, L9721–L9727)
  - Signature: `def _on_cont_mousewheel(self, event) -> str:`
  - Calls: `getattr`, `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.yview_scroll`
  - `self`/`cls` attributes referenced: `cont_canvas`
- **MisoraApp._on_cont_mousewheel.delta** (assignment, L9724–L9724)
  - Signature: `delta`
- **MisoraApp._resize_cont_canvas** (function, L9729–L9736)
  - Signature: `def _resize_cont_canvas(self, width: int) -> None:`
  - Calls: `hasattr`, `self.cont_canvas.itemconfig`, `self.cont_canvas.winfo_exists`
  - `self`/`cls` attributes referenced: `_cont_resize_job`, `cont_canvas`, `cont_canvas_window`
- **MisoraApp._on_toggle_select_box_mode** (function, L9738–L9753)
  - Signature: `def _on_toggle_select_box_mode(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._render_continuous_view`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_render_continuous_view`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `_update_select_all_boxes_ui`, `cb_dialogue_select`, `current_doc`, `show_toast`, `var_continuous_view`, `var_select_box_mode`
- **MisoraApp._on_toggle_select_box_mode.enabled** (assignment, L9740–L9740)
  - Signature: `enabled`
- **MisoraApp._update_select_all_boxes_ui** (function, L9755–L9779)
  - Signature: `def _update_select_all_boxes_ui(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._update_views`, `MisoraApp.on_select_whole_story`
  - `self`/`cls` attributes referenced: `_is_widget_packed`, `btn_deselect_all_boxes`, `btn_select_all_boxes`, `cb_dialogue_select`, `current_doc`, `lbl_gd_title`, `var_select_box_mode`
- **MisoraApp._update_select_all_boxes_ui.show** (assignment, L9761–L9761)
  - Signature: `show`
- **MisoraApp._update_select_all_boxes_ui.anchor** (assignment, L9763–L9767)
  - Signature: `anchor`
- **MisoraApp._update_select_all_boxes_ui.kw** (assignment, L9769–L9769)
  - Signature: `kw`
- **MisoraApp._on_select_all_boxes** (function, L9781–L9792)
  - Signature: `def _on_select_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_refresh_as_visible_selection_slots`, `_selected_boxes`, `_update_dialogue_select_box_ui`, `_update_select_all_boxes_ui`, `current_doc`, `show_toast`, `var_continuous_view`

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
- Previous: `MisoraApp._remap_locks_and_jp_keys.open_k` (L9287–L9291)
- Next: `MisoraApp._on_deselect_all_boxes` (L9794–L9803)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 9274–9297
```text
            for oi, ni in verified_old_to_new.items():
                o_uid = _get_box_uid(prev_boxes[oi])
                n_uid = _get_box_uid(new_boxes[ni])
                if o_uid is not None and n_uid is not None and o_uid in old_mod_uids:
                    new_mod_uids.add(n_uid)
        self._modified_box_uids = new_mod_uids

        if hasattr(self, "sync_manager") and self.sync_manager is not None:
            for b_uid, jp_txt in new_jp_by_uid.items():
                if jp_txt:
                    self.sync_manager.register_jp_key(b_uid, jp_txt)

        if self.current_file_path:
            open_k = (
                self._find_open_doc_key(self.current_file_path)
                if hasattr(self, "_find_open_doc_key")
                else Path(self.current_file_path).resolve()
            )
            if open_k and open_k in self.open_documents:
                self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
                self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
        self._resync_box_indices_from_uids()

```
### After — source lines 9794–9817
```text
    def _on_deselect_all_boxes(self) -> None:
        """Clear all box selections while keeping Translation Lock states untouched (Q-10)."""
        self._selected_boxes.clear()
        if self.var_continuous_view.get():
            if hasattr(self, "_refresh_as_visible_selection_slots"):
                self._refresh_as_visible_selection_slots()
        else:
            self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        self.show_toast("Deselected all boxes")

    def _update_dialogue_select_box_ui(self) -> None:
        """Update inline Select Box checkbox in Dialogue view header."""
        if not hasattr(self, "cb_dialogue_select") or not self.cb_dialogue_select.winfo_exists():
            return
        if not self.var_select_box_mode.get() or self.var_continuous_view.get() or not self.current_doc:
            self.cb_dialogue_select.pack_forget()
            return
        is_box0 = getattr(self, "is_box0_active", False)
        b_idx = -1 if is_box0 else self.current_box_idx
        b_num = 0 if is_box0 else (self.current_box_idx + 1)
        self.var_dialogue_box_sel.set(b_idx in self._selected_boxes)
        sel_count = len(self._selected_boxes)
        self.cb_dialogue_select.config(text=f"Select Box #{b_num} ({sel_count} selected)")
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
