# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `16` — original lines `10940:1` to `11668:3`
- Original byte range: `[ 507741, 543778 )`
- Exact source file: `misora_part_016_L10940-L11668.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `section_comment`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10481` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`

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

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._get_as_viewport_size** (function, L10943–L10962)
  - Signature: `def _get_as_viewport_size(self) -> Tuple[int, int]:`
  - Calls: `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.winfo_height`, `self.cont_canvas.winfo_reqwidth`, `self.cont_canvas.winfo_width`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_mousewheel`, `MisoraApp._on_as_scrollbar`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `cont_canvas`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10945–L10945)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vh** (assignment, L10946–L10946)
  - Signature: `vh`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10949–L10949)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vh** (assignment, L10950–L10950)
  - Signature: `vh`
- **MisoraApp._get_as_viewport_size.vw,vh** (assignment, L10952–L10952)
  - Signature: `vw, vh`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10955–L10955)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10957–L10957)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vw** (assignment, L10959–L10959)
  - Signature: `vw`
- **MisoraApp._get_as_viewport_size.vh** (assignment, L10961–L10961)
  - Signature: `vh`
- **MisoraApp._compute_as_card_metrics** (function, L10964–L10978)
  - Signature: `def _compute_as_card_metrics(self) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_as_body_h`, `_as_body_w`, `_as_card_slot_h`, `_get_54d_reference_safe_w`, `_get_dialogue_measure_font`
- **MisoraApp._compute_as_card_metrics.safe_w** (assignment, L10966–L10966)
  - Signature: `safe_w`
- **MisoraApp._compute_as_card_metrics.body_bd** (assignment, L10967–L10967)
  - Signature: `body_bd`
- **MisoraApp._compute_as_card_metrics.body_padx** (assignment, L10968–L10968)
  - Signature: `body_padx`
- **MisoraApp._compute_as_card_metrics.body_pady** (assignment, L10969–L10969)
  - Signature: `body_pady`
- **MisoraApp._compute_as_card_metrics.f** (assignment, L10972–L10972)
  - Signature: `f`
- **MisoraApp._compute_as_card_metrics.line_h** (assignment, L10973–L10973)
  - Signature: `line_h`
- **MisoraApp._compute_as_card_metrics.hdr_h** (assignment, L10975–L10975)
  - Signature: `hdr_h`
- **MisoraApp._compute_as_card_metrics.pad_bottom** (assignment, L10976–L10976)
  - Signature: `pad_bottom`
- **MisoraApp._compute_as_card_metrics.gap** (assignment, L10977–L10977)
  - Signature: `gap`
- **MisoraApp._ensure_as_pool_capacity** (function, L10980–L11009)
  - Signature: `def _ensure_as_pool_capacity(self, viewport_h: int) -> None:`
  - Calls: `MisoraApp.destroy`
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_as_card_pool`, `cont_canvas`
- **MisoraApp._ensure_as_pool_capacity.slot_h** (assignment, L10984–L10984)
  - Signature: `slot_h`
- **MisoraApp._ensure_as_pool_capacity.overscan** (assignment, L10985–L10985)
  - Signature: `overscan`
- **MisoraApp._ensure_as_pool_capacity.needed** (assignment, L10986–L10986)
  - Signature: `needed`
- **MisoraApp._ensure_as_pool_capacity.card** (assignment, L10989–L10989)
  - Signature: `card`
- **MisoraApp._ensure_as_pool_capacity.keep** (assignment, L10994–L10994)
  - Signature: `keep`
- **MisoraApp._ensure_as_pool_capacity.victim** (assignment, L10996–L10996)
  - Signature: `victim`
- **MisoraApp._ensure_as_pool_capacity.victim** (assignment, L10999–L10999)
  - Signature: `victim`
- **MisoraApp._recompute_as_pool_for_height** (function, L11011–L11015)
  - Signature: `def _recompute_as_pool_for_height(self, viewport_h: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._layout_as_visible_cards`
  - `self`/`cls` attributes referenced: `_compute_as_card_metrics`, `_ensure_as_pool_capacity`, `_layout_as_visible_cards`
- **MisoraApp._on_as_viewport_resized** (function, L11017–L11039)
  - Signature: `def _on_as_viewport_resized(self, width: int, height: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._redraw_pixel_rulers`
  - `self`/`cls` attributes referenced: `_as_body_w`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_compute_as_card_metrics`, `_cont_resize_job`, `_ensure_as_pool_capacity`, `_get_as_viewport_size`, `_layout_as_visible_cards`, `_recompute_as_box0_height`, `_redraw_pixel_rulers`, `current_doc`, `var_continuous_view`
- **MisoraApp._on_as_viewport_resized.card_w** (assignment, L11030–L11030)
  - Signature: `card_w`
- **MisoraApp._on_as_viewport_resized.box0_h** (assignment, L11031–L11031)
  - Signature: `box0_h`
- **MisoraApp._on_as_viewport_resized.y_off** (assignment, L11033–L11033)
  - Signature: `y_off`
- **MisoraApp._on_as_viewport_resized.y_off** (assignment, L11036–L11036)
  - Signature: `y_off`
- **MisoraApp._recompute_as_box0_height** (function, L11041–L11063)
  - Signature: `def _recompute_as_box0_height(self, card_w: int) -> int:`
  - Calls: `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._rebuild_as_slots`
  - `self`/`cls` attributes referenced: `_get_dialogue_measure_font`, `current_doc`
- **MisoraApp._recompute_as_box0_height.meta** (assignment, L11045–L11045)
  - Signature: `meta`
- **MisoraApp._recompute_as_box0_height.summary** (assignment, L11046–L11046)
  - Signature: `summary`
- **MisoraApp._recompute_as_box0_height.f** (assignment, L11047–L11047)
  - Signature: `f`
- **MisoraApp._recompute_as_box0_height.line_h** (assignment, L11048–L11048)
  - Signature: `line_h`
- **MisoraApp._recompute_as_box0_height.avail_w** (assignment, L11049–L11049)
  - Signature: `avail_w`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11050–L11050)
  - Signature: `est_lines`
- **MisoraApp._recompute_as_box0_height.px** (assignment, L11052–L11052)
  - Signature: `px`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11053–L11053)
  - Signature: `est_lines`
- **MisoraApp._recompute_as_box0_height.box0** (assignment, L11054–L11054)
  - Signature: `box0`
- **MisoraApp._recompute_as_box0_height.disp** (assignment, L11057–L11057)
  - Signature: `disp`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11059–L11059)
  - Signature: `est_lines`
- **MisoraApp._recompute_as_box0_height.est_lines** (assignment, L11062–L11062)
  - Signature: `est_lines`
- **MisoraApp._rebuild_as_slots** (function, L11065–L11087)
  - Signature: `def _rebuild_as_slots(self, card_w: int) -> None:`
  - Calls: `MisoraApp._bind_as_box0_card`, `MisoraApp._ensure_as_box0_card`, `MisoraApp._recompute_as_box0_height`
  - Called by: `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_as_card_slot_h`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_bind_as_box0_card`, `_ensure_as_box0_card`, `_recompute_as_box0_height`, `current_doc`
- **MisoraApp._rebuild_as_slots.y** (assignment, L11070–L11070)
  - Signature: `y`
- **MisoraApp._rebuild_as_slots.b0_h** (assignment, L11074–L11074)
  - Signature: `b0_h`
- **MisoraApp._rebuild_as_slots.y** (assignment, L11078–L11078)
  - Signature: `y`
- **MisoraApp._rebuild_as_slots.card_h** (assignment, L11080–L11080)
  - Signature: `card_h`
- **MisoraApp._rebuild_as_slots.y** (assignment, L11086–L11086)
  - Signature: `y`
- **MisoraApp._ensure_as_box0_card** (function, L11089–L11094)
  - Signature: `def _ensure_as_box0_card(self) -> _AllScriptBox0Card:`
  - Calls: `_AllScriptBox0Card`, `self._as_box0_card.winfo_exists`, `self.cont_canvas.create_window`
  - Called by: `MisoraApp._bind_as_box0_card`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`
  - `self`/`cls` attributes referenced: `_as_box0_card`, `cont_canvas`
- **MisoraApp._ensure_as_box0_card.box0** (assignment, L11091–L11091)
  - Signature: `box0`
- **MisoraApp._bind_as_box0_card** (function, L11096–L11143)
  - Signature: `def _bind_as_box0_card(self) -> None:`
  - Calls: `MisoraApp._ensure_as_box0_card`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`, `MisoraApp._sync_as_active_highlight`
  - `self`/`cls` attributes referenced: `_ensure_as_box0_card`, `_get_dialogue_font_tuple`, `_is_light_theme`, `_selected_boxes`, `current_doc`, `prefs`, `theme`, `var_select_box_mode`
- **MisoraApp._bind_as_box0_card.box0** (assignment, L11099–L11099)
  - Signature: `box0`
- **MisoraApp._bind_as_box0_card.t** (assignment, L11100–L11100)
  - Signature: `t`
- **MisoraApp._bind_as_box0_card.d_sz** (assignment, L11101–L11101)
  - Signature: `d_sz`
- **MisoraApp._bind_as_box0_card.d_font_tuple** (assignment, L11102–L11102)
  - Signature: `d_font_tuple`
- **MisoraApp._bind_as_box0_card.editor_fg** (assignment, L11103–L11103)
  - Signature: `editor_fg`
- **MisoraApp._bind_as_box0_card.is_active** (assignment, L11104–L11104)
  - Signature: `is_active`
- **MisoraApp._bind_as_box0_card.sel_mode** (assignment, L11105–L11105)
  - Signature: `sel_mode`
- **MisoraApp._bind_as_box0_card.sel_tok** (assignment, L11106–L11106)
  - Signature: `sel_tok`
- **MisoraApp._bind_as_box0_card.hdr_bg** (assignment, L11107–L11107)
  - Signature: `hdr_bg`
- **MisoraApp._bind_as_box0_card.card_bg** (assignment, L11108–L11108)
  - Signature: `card_bg`
- **MisoraApp._bind_as_box0_card.border_col** (assignment, L11109–L11109)
  - Signature: `border_col`
- **MisoraApp._bind_as_box0_card.border_w** (assignment, L11110–L11110)
  - Signature: `border_w`
- **MisoraApp._bind_as_box0_card.meta** (assignment, L11124–L11124)
  - Signature: `meta`
- **MisoraApp._apply_as_card_visual_state** (function, L11145–L11172)
  - Signature: `def _apply_as_card_visual_state(self, card: _AllScriptPoolCard, is_active: bool) -> None:`
  - Calls: `best_contrast_fg`, `bool`, `card.body_wrap.configure`, `card.configure`, `card.hdr.configure`, `card.lbl_badge.configure`, `card.lbl_lock.configure`, `card.lbl_segs.configure`, `card.lbl_sel.configure`, `card.lbl_speaker.configure`, `card.lbl_voice.configure`, `card.sel_slot.configure`, `len`
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._patch_as_card_header`, `MisoraApp._sync_as_active_highlight`
  - `self`/`cls` attributes referenced: `current_doc`, `theme`
- **MisoraApp._apply_as_card_visual_state.t** (assignment, L11147–L11147)
  - Signature: `t`
- **MisoraApp._apply_as_card_visual_state.hdr_bg** (assignment, L11148–L11148)
  - Signature: `hdr_bg`
- **MisoraApp._apply_as_card_visual_state.card_bg** (assignment, L11149–L11149)
  - Signature: `card_bg`
- **MisoraApp._apply_as_card_visual_state.border_col** (assignment, L11150–L11150)
  - Signature: `border_col`
- **MisoraApp._apply_as_card_visual_state.border_w** (assignment, L11151–L11151)
  - Signature: `border_w`
- **MisoraApp._apply_as_card_visual_state.hdr_fg** (assignment, L11152–L11152)
  - Signature: `hdr_fg`
- **MisoraApp._apply_as_card_visual_state.b_idx** (assignment, L11159–L11159)
  - Signature: `b_idx`
- **MisoraApp._apply_as_card_visual_state.box_num** (assignment, L11160–L11160)
  - Signature: `box_num`
- **MisoraApp._apply_as_card_visual_state.is_spoken** (assignment, L11166–L11166)
  - Signature: `is_spoken`
- **MisoraApp._apply_as_card_visual_state.is_spoken** (assignment, L11168–L11168)
  - Signature: `is_spoken`
- **MisoraApp._patch_as_card_header** (function, L11174–L11201)
  - Signature: `def _patch_as_card_header(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp.is_box_locked`
  - Called by: `MisoraApp._bind_as_pool_card`, `MisoraApp._on_as_card_sel_click`, `MisoraApp._patch_as_visible_card_body`, `MisoraApp._patch_as_visible_card_header`, `MisoraApp._refresh_as_visible_selection_slots`
  - `self`/`cls` attributes referenced: `_apply_as_card_visual_state`, `_selected_boxes`, `current_box_idx`, `current_doc`, `is_box_locked`, `prefs`, `var_select_box_mode`
- **MisoraApp._patch_as_card_header.box** (assignment, L11178–L11178)
  - Signature: `box`
- **MisoraApp._patch_as_card_header.d_fam** (assignment, L11179–L11179)
  - Signature: `d_fam`
- **MisoraApp._patch_as_card_header.d_sz** (assignment, L11180–L11180)
  - Signature: `d_sz`
- **MisoraApp._patch_as_card_header.sel_mode** (assignment, L11181–L11181)
  - Signature: `sel_mode`
- **MisoraApp._patch_as_card_header.sel_tok** (assignment, L11182–L11182)
  - Signature: `sel_tok`
- **MisoraApp._patch_as_card_header.is_locked** (assignment, L11183–L11183)
  - Signature: `is_locked`
- **MisoraApp._patch_as_card_header.lk_tok** (assignment, L11184–L11184)
  - Signature: `lk_tok`
- **MisoraApp._patch_as_card_header.is_active** (assignment, L11200–L11200)
  - Signature: `is_active`
- **MisoraApp._populate_as_card_body** (function, L11203–L11244)
  - Signature: `def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`
  - Called by: `MisoraApp._bind_as_pool_card`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._patch_as_visible_card_body`
  - `self`/`cls` attributes referenced: `_as_body_h`, `_as_body_w`, `_configure_editor_rich_tags`, `_get_dialogue_font_tuple`, `active_search_options`, `current_doc`, `prefs`, `search_engine`, `theme`
- **MisoraApp._populate_as_card_body.box** (assignment, L11207–L11207)
  - Signature: `box`
- **MisoraApp._populate_as_card_body.t** (assignment, L11208–L11208)
  - Signature: `t`
- **MisoraApp._populate_as_card_body.d_fam** (assignment, L11209–L11209)
  - Signature: `d_fam`
- **MisoraApp._populate_as_card_body.d_sz** (assignment, L11210–L11210)
  - Signature: `d_sz`
- **MisoraApp._populate_as_card_body.d_font_tuple** (assignment, L11211–L11211)
  - Signature: `d_font_tuple`
- **MisoraApp._populate_as_card_body.editor_fg** (assignment, L11212–L11212)
  - Signature: `editor_fg`
- **MisoraApp._populate_as_card_body.txt** (assignment, L11215–L11215)
  - Signature: `txt`
- **MisoraApp._populate_as_card_body.body_text** (assignment, L11228–L11228)
  - Signature: `body_text`
- **MisoraApp._populate_as_card_body.matcher** (assignment, L11238–L11238)
  - Signature: `matcher`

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
- Previous: `MisoraApp.on_insert_font_size.sel_txt` (L10928–L10928)
- Next: `MisoraApp._focus_continuous_box` (L11669–L11728)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 10916–10939
```text
            self._on_toggle_continuous_view()

        target = self.txt_dialogue
        if self.var_continuous_view.get() and hasattr(self, "_card_widgets") and self.current_box_idx in self._card_widgets:
            target = self._get_card_text_widget(self.current_box_idx)

        if size_val:
            open_t = f"<size={size_val}>"
            close_t = "</size>"
            try:
                sel_first = target.index("sel.first")
                sel_last = target.index("sel.last")
                sel_txt = target.get(sel_first, sel_last)
                target.delete(sel_first, sel_last)
                target.insert(sel_first, f"{open_t}{sel_txt}{close_t}")
            except tk.TclError:
                target.insert(tk.INSERT, f"{open_t}{close_t}")
                target.mark_set(tk.INSERT, f"{tk.INSERT} - {len(close_t)}c")
        else:
            target.insert(tk.INSERT, "</size>")

        target.focus_set()
        self._commit_widget_edit(target)

```
### After — source lines 11669–11692
```text
    def _focus_continuous_box(
        self,
        box_idx: int,
        move_cursor: bool = True,
        char_offset: int = 0,
        explicit_span: Optional[Tuple[int, int]] = None
    ) -> None:
        """Scroll virtualized All Script to `box_idx`, highlight in-place, and sync metadata (Guardrail #3)."""
        if not self.current_doc:
            return

        total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        if box_idx == -1:
            self.is_box0_active = True
            target_idx = -1
        else:
            self.is_box0_active = False
            self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
            target_idx = self.current_box_idx

        # Scroll virtualized list to bring target slot into view
        as_slots = getattr(self, "_as_slots", ())
        as_offsets = getattr(self, "_as_slot_offsets", ())
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
