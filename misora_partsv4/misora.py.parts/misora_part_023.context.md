# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `23` — original lines `10770:1` to `11224:3`
- Original byte range: `[ 499744, 522096 )`
- Exact source file: `misora_part_023_L10770-L11224.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6425` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_card_paste_caret`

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
### `MisoraApp._on_card_paste_caret` (function, L10770–L10913)
```text
    def _on_card_paste_caret(self, box_idx: int, txt_widget: tk.Text) -> str:
        """Intercept paste on card editors to perform caret-aware paste or CSIF handling."""
        clip_text = self.safe_clipboard_get()
        if not clip_text:
            return ""

        if sniff_format(clip_text) == "csif":
            self._handle_editor_csif_paste(txt_widget, clip_text)
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_card_paste_caret** (function, L10770–L10913)
  - Signature: `def _on_card_paste_caret(self, box_idx: int, txt_widget: tk.Text) -> str:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._mark_document_dirty`, `MisoraApp._render_continuous_view`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp.is_box_locked`, `MisoraApp.safe_clipboard_get`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp.on_text_paste`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_handle_editor_csif_paste`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_render_continuous_view`, `_resync_box_indices_from_uids`, `_sync_clean_view_to_current_box`, `_sync_modified_uids_from_indices`, `current_doc`, `current_file_path`, `is_box_locked`, `open_documents`, `safe_clipboard_get`, `show_toast`, `undo_journal`, `var_continuous_view`
- **MisoraApp._on_card_paste_caret.clip_text** (assignment, L10772–L10772)
  - Signature: `clip_text`
- **MisoraApp._on_card_paste_caret.chunks** (assignment, L10783–L10783)
  - Signature: `chunks`
- **MisoraApp._on_card_paste_caret.sel_ranges** (assignment, L10788–L10788)
  - Signature: `sel_ranges`
- **MisoraApp._on_card_paste_caret.head** (assignment, L10790–L10790)
  - Signature: `head`
- **MisoraApp._on_card_paste_caret.tail** (assignment, L10791–L10791)
  - Signature: `tail`
- **MisoraApp._on_card_paste_caret.ins** (assignment, L10793–L10793)
  - Signature: `ins`
- **MisoraApp._on_card_paste_caret.head** (assignment, L10794–L10794)
  - Signature: `head`
- **MisoraApp._on_card_paste_caret.tail** (assignment, L10795–L10795)
  - Signature: `tail`
- **MisoraApp._on_card_paste_caret.head** (assignment, L10797–L10797)
  - Signature: `head`
- **MisoraApp._on_card_paste_caret.tail** (assignment, L10798–L10798)
  - Signature: `tail`
- **MisoraApp._on_card_paste_caret.total_boxes** (assignment, L10804–L10804)
  - Signature: `total_boxes`
- **MisoraApp._on_card_paste_caret.targets_to_mutate** (assignment, L10805–L10805)
  - Signature: `targets_to_mutate`
- **MisoraApp._on_card_paste_caret.t_idx** (assignment, L10807–L10807)
  - Signature: `t_idx`
- **MisoraApp._on_card_paste_caret.mutated_count** (assignment, L10818–L10818)
  - Signature: `mutated_count`
- **MisoraApp._on_card_paste_caret.b0** (assignment, L10824–L10824)
  - Signature: `b0`
- **MisoraApp._on_card_paste_caret.first_text** (assignment, L10825–L10825)
  - Signature: `first_text`
- **MisoraApp._on_card_paste_caret.b0_uid** (assignment, L10842–L10842)
  - Signature: `b0_uid`
- **MisoraApp._on_card_paste_caret.mutated_count** (assignment, L10845–L10845)
  - Signature: `mutated_count`
- **MisoraApp._on_card_paste_caret.target_idx** (assignment, L10848–L10848)
  - Signature: `target_idx`
- **MisoraApp._on_card_paste_caret.is_last** (assignment, L10851–L10851)
  - Signature: `is_last`
- **MisoraApp._on_card_paste_caret.orig_b** (assignment, L10853–L10853)
  - Signature: `orig_b`
- **MisoraApp._on_card_paste_caret.orig_text** (assignment, L10854–L10854)
  - Signature: `orig_text`
- **MisoraApp._on_card_paste_caret.new_text** (assignment, L10855–L10855)
  - Signature: `new_text`
- **MisoraApp._on_card_paste_caret.ob_uid** (assignment, L10872–L10872)
  - Signature: `ob_uid`
- **MisoraApp._on_card_paste_caret.mutated_count** (assignment, L10875–L10875)
  - Signature: `mutated_count`
- **MisoraApp._on_card_paste_caret.new_text** (assignment, L10877–L10877)
  - Signature: `new_text`
- **MisoraApp._on_card_paste_caret.snap** (assignment, L10878–L10878)
  - Signature: `snap`
- **MisoraApp._on_card_paste_caret.inserted_box** (assignment, L10879–L10879)
  - Signature: `inserted_box`
- **MisoraApp._on_card_paste_caret.ins_uid** (assignment, L10880–L10880)
  - Signature: `ins_uid`
- **MisoraApp._on_card_paste_caret.mutated_count** (assignment, L10895–L10895)
  - Signature: `mutated_count`
- **MisoraApp._on_card_paste_caret.open_k** (assignment, L10901–L10901)
  - Signature: `open_k`
- **MisoraApp._on_size_dropdown_clicked** (function, L10915–L10928)
  - Signature: `def _on_size_dropdown_clicked(self) -> None:`
  - Calls: `menu.add_command`, `menu.grab_release`, `menu.tk_popup`, `self.winfo_pointerx`, `self.winfo_pointery`, `tk.Menu`
  - `self`/`cls` attributes referenced: `winfo_pointerx`, `winfo_pointery`
- **MisoraApp._on_size_dropdown_clicked.menu** (assignment, L10917–L10917)
  - Signature: `menu`
- **MisoraApp._on_size_dropdown_clicked.x** (assignment, L10924–L10924)
  - Signature: `x`
- **MisoraApp._on_size_dropdown_clicked.y** (assignment, L10925–L10925)
  - Signature: `y`
- **MisoraApp.on_insert_font_size** (function, L10930–L10960)
  - Signature: `def on_insert_font_size(self, size_val: Optional[str]) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_commit_widget_edit`, `_get_card_text_widget`, `_on_toggle_continuous_view`, `current_box_idx`, `current_doc`, `is_box_locked`, `show_toast`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp.on_insert_font_size.target** (assignment, L10940–L10940)
  - Signature: `target`
- **MisoraApp.on_insert_font_size.target** (assignment, L10942–L10942)
  - Signature: `target`
- **MisoraApp.on_insert_font_size.open_t** (assignment, L10945–L10945)
  - Signature: `open_t`
- **MisoraApp.on_insert_font_size.close_t** (assignment, L10946–L10946)
  - Signature: `close_t`
- **MisoraApp.on_insert_font_size.sel_first** (assignment, L10948–L10948)
  - Signature: `sel_first`
- **MisoraApp.on_insert_font_size.sel_last** (assignment, L10949–L10949)
  - Signature: `sel_last`
- **MisoraApp.on_insert_font_size.sel_txt** (assignment, L10950–L10950)
  - Signature: `sel_txt`
- **MisoraApp._get_as_viewport_size** (function, L10965–L10984)
  - Signature: `def _get_as_viewport_size(self) -> Tuple[int, int]:`
  - Calls: `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.winfo_height`, `self.cont_canvas.winfo_reqwidth`, `self.cont_canvas.winfo_width`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_mousewheel`, `MisoraApp._on_as_scrollbar`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `cont_canvas`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10967–L10967)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vh** (assignment, L10968–L10968)
  - Signature: `vh`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10971–L10971)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vh** (assignment, L10972–L10972)
  - Signature: `vh`
- **MisoraApp._get_as_viewport_size.vw,vh** (assignment, L10974–L10974)
  - Signature: `vw, vh`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10977–L10977)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10979–L10979)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10981–L10981)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vh** (assignment, L10983–L10983)
  - Signature: `vh`
- **MisoraApp._compute_as_card_metrics** (function, L10986–L11000)
  - Signature: `def _compute_as_card_metrics(self) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_as_body_h`, `_as_body_w`, `_as_card_slot_h`, `_get_54d_reference_safe_w`, `_get_dialogue_measure_font`
- **MisoraApp._compute_as_card_metrics.safe_w** (assignment, L10988–L10988)
  - Signature: `safe_w`
- **MisoraApp._compute_as_card_metrics.body_bd** (assignment, L10989–L10989)
  - Signature: `body_bd`
- **MisoraApp._compute_as_card_metrics.body_padx** (assignment, L10990–L10990)
  - Signature: `body_padx`
- **MisoraApp._compute_as_card_metrics.body_pady** (assignment, L10991–L10991)
  - Signature: `body_pady`
- **MisoraApp._compute_as_card_metrics.f** (assignment, L10994–L10994)
  - Signature: `f`
- **MisoraApp._compute_as_card_metrics.line_h** (assignment, L10995–L10995)
  - Signature: `line_h`
- **MisoraApp._compute_as_card_metrics.hdr_h** (assignment, L10997–L10997)
  - Signature: `hdr_h`
- **MisoraApp._compute_as_card_metrics.pad_bottom** (assignment, L10998–L10998)
  - Signature: `pad_bottom`
- **MisoraApp._compute_as_card_metrics.gap** (assignment, L10999–L10999)
  - Signature: `gap`
- **MisoraApp._ensure_as_pool_capacity** (function, L11002–L11031)
  - Signature: `def _ensure_as_pool_capacity(self, viewport_h: int) -> None:`
  - Calls: `_AllScriptPoolCard`, `getattr`, `hasattr`, `int`, `len`, `math.ceil`, `max`, `reversed`, `self._as_card_pool.append`, `self._as_card_pool.remove`, `self.cont_canvas.create_window`, `self.cont_canvas.delete`, `self.cont_canvas.winfo_exists`, `victim.destroy`
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_as_card_pool`, `cont_canvas`
- **MisoraApp._ensure_as_pool_capacity.slot_h** (assignment, L11006–L11006)
  - Signature: `slot_h`
- **MisoraApp._ensure_as_pool_capacity.overscan** (assignment, L11007–L11007)
  - Signature: `overscan`
- **MisoraApp._ensure_as_pool_capacity.needed** (assignment, L11008–L11008)
  - Signature: `needed`
- **MisoraApp._ensure_as_pool_capacity.card** (assignment, L11011–L11011)
  - Signature: `card`
- **MisoraApp._ensure_as_pool_capacity.keep** (assignment, L11016–L11016)
  - Signature: `keep`
- **MisoraApp._ensure_as_pool_capacity.victim** (assignment, L11018–L11018)
  - Signature: `victim`
- **MisoraApp._ensure_as_pool_capacity.victim** (assignment, L11021–L11021)
  - Signature: `victim`
- **MisoraApp._recompute_as_pool_for_height** (function, L11033–L11037)
  - Signature: `def _recompute_as_pool_for_height(self, viewport_h: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._layout_as_visible_cards`
  - `self`/`cls` attributes referenced: `_compute_as_card_metrics`, `_ensure_as_pool_capacity`, `_layout_as_visible_cards`
- **MisoraApp._on_as_viewport_resized** (function, L11039–L11061)
  - Signature: `def _on_as_viewport_resized(self, width: int, height: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._redraw_pixel_rulers`
  - `self`/`cls` attributes referenced: `_as_body_w`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_compute_as_card_metrics`, `_cont_resize_job`, `_ensure_as_pool_capacity`, `_get_as_viewport_size`, `_layout_as_visible_cards`, `_recompute_as_box0_height`, `_redraw_pixel_rulers`, `current_doc`, `var_continuous_view`
- **MisoraApp._on_as_viewport_resized.card_w** (assignment, L11052–L11052)
  - Signature: `card_w`
- **MisoraApp._on_as_viewport_resized.box0_h** (assignment, L11053–L11053)
  - Signature: `box0_h`
- **MisoraApp._on_as_viewport_resized.y_off** (assignment, L11055–L11055)
  - Signature: `y_off`
- **MisoraApp._on_as_viewport_resized.y_off** (assignment, L11058–L11058)
  - Signature: `y_off`
- **MisoraApp._recompute_as_box0_height** (function, L11063–L11085)
  - Signature: `def _recompute_as_box0_height(self, card_w: int) -> int:`
  - Calls: `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._rebuild_as_slots`
  - `self`/`cls` attributes referenced: `_get_dialogue_measure_font`, `current_doc`
- **MisoraApp._recompute_as_box0_height.meta** (assignment, L11067–L11067)
  - Signature: `meta`
- **MisoraApp._recompute_as_box0_height.summary** (assignment, L11068–L11068)
  - Signature: `summary`
- **MisoraApp._recompute_as_box0_height.f** (assignment, L11069–L11069)
  - Signature: `f`
- **MisoraApp._recompute_as_box0_height.line_h** (assignment, L11070–L11070)
  - Signature: `line_h`
- **MisoraApp._recompute_as_box0_height.avail_w** (assignment, L11071–L11071)
  - Signature: `avail_w`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11072–L11072)
  - Signature: `est_lines`
- **MisoraApp._recompute_as_box0_height.px** (assignment, L11074–L11074)
  - Signature: `px`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11075–L11075)
  - Signature: `est_lines`
- **MisoraApp._recompute_as_box0_height.box0** (assignment, L11076–L11076)
  - Signature: `box0`
- **MisoraApp._recompute_as_box0_height.disp** (assignment, L11079–L11079)
  - Signature: `disp`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11081–L11081)
  - Signature: `est_lines`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11084–L11084)
  - Signature: `est_lines`
- **MisoraApp._rebuild_as_slots** (function, L11087–L11109)
  - Signature: `def _rebuild_as_slots(self, card_w: int) -> None:`
  - Calls: `MisoraApp._bind_as_box0_card`, `MisoraApp._ensure_as_box0_card`, `MisoraApp._recompute_as_box0_height`
  - Called by: `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_as_card_slot_h`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_bind_as_box0_card`, `_ensure_as_box0_card`, `_recompute_as_box0_height`, `current_doc`
- **MisoraApp._rebuild_as_slots.y** (assignment, L11092–L11092)
  - Signature: `y`
- **MisoraApp._rebuild_as_slots.b0_h** (assignment, L11096–L11096)
  - Signature: `b0_h`
- **MisoraApp._rebuild_as_slots.y** (assignment, L11100–L11100)
  - Signature: `y`
- **MisoraApp._rebuild_as_slots.card_h** (assignment, L11102–L11102)
  - Signature: `card_h`
- **MisoraApp._rebuild_as_slots.y** (assignment, L11108–L11108)
  - Signature: `y`
- **MisoraApp._ensure_as_box0_card** (function, L11111–L11116)
  - Signature: `def _ensure_as_box0_card(self) -> _AllScriptBox0Card:`
  - Calls: `_AllScriptBox0Card`, `self._as_box0_card.winfo_exists`, `self.cont_canvas.create_window`
  - Called by: `MisoraApp._bind_as_box0_card`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`
  - `self`/`cls` attributes referenced: `_as_box0_card`, `cont_canvas`
- **MisoraApp._ensure_as_box0_card.box0** (assignment, L11113–L11113)
  - Signature: `box0`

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
- Previous: `MisoraApp.on_box_paste.msg` (L10766–L10766)
- Next: `MisoraApp._populate_as_card_body` (L11225–L11266)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 10746–10769
```text
        if self.current_file_path and hasattr(self, "open_documents"):
            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
            if open_k and open_k in self.open_documents:
                self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)

        self.undo_journal.begin_batch(f"Replace {len(recorded_deltas)} Box(es)")
        try:
            for delta in recorded_deltas:
                self.undo_journal.record(delta)
        finally:
            self.undo_journal.end_batch()

        self.is_box0_active = False
        self.current_box_idx = staged_ops[-1][0]
        self._resync_box_indices_from_uids()
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()

        msg = f"Replaced {len(recorded_deltas)} box(es)"
        self.show_toast(f"🔄📦 {msg}")
        self.lbl_status.config(text=msg)

```
### After — source lines 11225–11248
```text
    def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:
        """Write read-only 54d x 3 dialogue body with zero red overflow markers."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[box_idx]
        t = self.theme
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        card.body_wrap.configure(width=self._as_body_w, height=self._as_body_h)
        txt = card.txt_body
        txt.config(
            state="normal",
            height=3,
            wrap="none",
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=editor_fg,
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
        )
        self._configure_editor_rich_tags(txt, d_fam, d_sz)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
