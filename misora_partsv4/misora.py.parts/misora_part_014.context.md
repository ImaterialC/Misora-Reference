# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `14` — original lines `6338:1` to `6829:3`
- Original byte range: `[ 289638, 312484 )`
- Exact source file: `misora_part_014_L6338-L6829.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `section_comment`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6229` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._apply_active_ribbon_color`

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
### `MisoraApp._apply_active_ribbon_color` (function, L6338–L6340)
```text
    def _apply_active_ribbon_color(self) -> None:
        code = self._active_ngui_color[1:].upper()
        self.apply_ngui_wrapper(f"[{code}]", "[-]")

    def _apply_active_ribbon_gradient(self) -> None:
        c0 = self._active_ngui_color[1:].upper()
        c1 = self._active_ngui_grad_end[1:].upper()
        self.apply_ngui_wrapper(f"[{c0}-{c1}]", "[-]")
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._apply_active_ribbon_color** (function, L6338–L6340)
  - Signature: `def _apply_active_ribbon_color(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - `self`/`cls` attributes referenced: `_active_ngui_color`, `apply_ngui_wrapper`
- **MisoraApp._apply_active_ribbon_color.code** (assignment, L6339–L6339)
  - Signature: `code`
- **MisoraApp._apply_active_ribbon_gradient** (function, L6342–L6345)
  - Signature: `def _apply_active_ribbon_gradient(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - `self`/`cls` attributes referenced: `_active_ngui_color`, `_active_ngui_grad_end`, `apply_ngui_wrapper`
- **MisoraApp._apply_active_ribbon_gradient.c0** (assignment, L6343–L6343)
  - Signature: `c0`
- **MisoraApp._apply_active_ribbon_gradient.c1** (assignment, L6344–L6344)
  - Signature: `c1`
- **MisoraApp.on_open_color_picker** (function, L6347–L6360)
  - Signature: `def on_open_color_picker(self) -> None:`
  - Calls: `NguiColorPickerPopup`, `self._color_picker_win.focus_set`, `self._color_picker_win.lift`, `self._color_picker_win.winfo_exists`, `self.logger.info`
  - `self`/`cls` attributes referenced: `_active_ngui_color`, `_active_ngui_grad_end`, `_color_picker_win`, `logger`
- **MisoraApp.apply_ngui_wrapper** (function, L6362–L6383)
  - Signature: `def apply_ngui_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_active_text_widget`, `MisoraApp._insert_text_wrapper`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._apply_active_ribbon_color`, `MisoraApp._apply_active_ribbon_gradient`, `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._shortcut_wrap`, `MisoraApp.on_insert_playername`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_flush_quick_edit_session`, `_get_active_text_widget`, `_insert_text_wrapper`, `_on_toggle_continuous_view`, `_update_views`, `current_box_idx`, `current_doc`, `is_box_locked`, `show_toast`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp.apply_ngui_wrapper.cur_target** (assignment, L6377–L6377)
  - Signature: `cur_target`
- **MisoraApp.apply_ngui_wrapper.target** (assignment, L6381–L6381)
  - Signature: `target`
- **MisoraApp._sync_preview_toggle_availability** (function, L6385–L6400)
  - Signature: `def _sync_preview_toggle_availability(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.cb_compiled.config`, `self.cb_compiled.winfo_exists`, `self.var_continuous_view.get`, `self.var_preview_compiled.get`, `self.var_preview_compiled.set`, `self.view_menu.entryconfig`
  - Called by: `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_idx_view_preview`, `cb_compiled`, `var_continuous_view`, `var_preview_compiled`, `view_menu`
- **MisoraApp._sync_preview_toggle_availability.is_cont** (assignment, L6387–L6387)
  - Signature: `is_cont`
- **MisoraApp._sync_preview_toggle_availability.target_state** (assignment, L6390–L6390)
  - Signature: `target_state`
- **MisoraApp._update_top_header_title** (function, L6402–L6412)
  - Signature: `def _update_top_header_title(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.lbl_gd_title.config`, `self.var_continuous_view.get`, `self.var_preview_compiled.get`
  - Called by: `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `lbl_gd_title`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._update_top_header_title.is_cont** (assignment, L6406–L6406)
  - Signature: `is_cont`
- **MisoraApp._update_top_header_title.is_prev** (assignment, L6407–L6407)
  - Signature: `is_prev`
- **MisoraApp._update_top_header_title.title** (assignment, L6409–L6409)
  - Signature: `title`
- **MisoraApp._update_top_header_title.title** (assignment, L6411–L6411)
  - Signature: `title`
- **MisoraApp._on_toggle_ngui_ribbon** (function, L6414–L6431)
  - Signature: `def _on_toggle_ngui_ribbon(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_is_widget_packed`, `_save_user_prefs`, `ribbon_actions_row`, `ribbon_frame`, `speaker_view_row`, `var_show_ngui_ribbon`
- **MisoraApp._on_dialogue_preview_configure** (function, L6433–L6442)
  - Signature: `def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:`
  - Calls: `hasattr`, `self.dialogue_preview_canvas.bbox`, `self.dialogue_preview_canvas.configure`, `self.dialogue_preview_canvas.winfo_exists`
  - `self`/`cls` attributes referenced: `dialogue_preview_canvas`
- **MisoraApp._on_dialogue_preview_configure.bbox** (assignment, L6438–L6438)
  - Signature: `bbox`
- **MisoraApp._hide_dialogue_preview_and_restore_editor** (function, L6444–L6453)
  - Signature: `def _hide_dialogue_preview_and_restore_editor(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_is_widget_packed`, `clean_editor_row`, `dialogue_preview_canvas`, `ruler_clean`, `show_column_ruler`
- **MisoraApp._render_dialogue_preview_frame** (function, L6455–L6591)
  - Signature: `def _render_dialogue_preview_frame(self, speaker: str, raw_text: str) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_measure_font`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_configure_editor_rich_tags`, `_dialogue_preview_images`, `_dialogue_preview_win`, `_get_dialogue_measure_font`, `_insert_compiled_ngui_text`, `_measure_dialogue_metrics`, `dialogue_preview_canvas`, `prefs`, `theme`, `txt_dialogue_preview`
- **MisoraApp._render_dialogue_preview_frame.canvas** (assignment, L6460–L6460)
  - Signature: `canvas`
- **MisoraApp._render_dialogue_preview_frame.txt_w** (assignment, L6461–L6461)
  - Signature: `txt_w`
- **MisoraApp._render_dialogue_preview_frame.t** (assignment, L6462–L6462)
  - Signature: `t`
- **MisoraApp._render_dialogue_preview_frame.d_fam** (assignment, L6463–L6463)
  - Signature: `d_fam`
- **MisoraApp._render_dialogue_preview_frame.d_sz** (assignment, L6464–L6464)
  - Signature: `d_sz`
- **MisoraApp._render_dialogue_preview_frame.metrics** (assignment, L6474–L6474)
  - Signature: `metrics`
- **MisoraApp._render_dialogue_preview_frame.f** (assignment, L6475–L6475)
  - Signature: `f`
- **MisoraApp._render_dialogue_preview_frame.safe_w** (assignment, L6476–L6476)
  - Signature: `safe_w`
- **MisoraApp._render_dialogue_preview_frame.line_h** (assignment, L6477–L6477)
  - Signature: `line_h`
- **MisoraApp._render_dialogue_preview_frame.safe_h** (assignment, L6478–L6478)
  - Signature: `safe_h`
- **MisoraApp._render_dialogue_preview_frame.pad_x** (assignment, L6480–L6480)
  - Signature: `pad_x`
- **MisoraApp._render_dialogue_preview_frame.pad_y** (assignment, L6481–L6481)
  - Signature: `pad_y`
- **MisoraApp._render_dialogue_preview_frame.arrow_safe_zone** (assignment, L6482–L6482)
  - Signature: `arrow_safe_zone`
- **MisoraApp._render_dialogue_preview_frame.frame_x** (assignment, L6483–L6483)
  - Signature: `frame_x`
- **MisoraApp._render_dialogue_preview_frame.frame_y** (assignment, L6484–L6484)
  - Signature: `frame_y`
- **MisoraApp._render_dialogue_preview_frame.frame_w** (assignment, L6485–L6485)
  - Signature: `frame_w`
- **MisoraApp._render_dialogue_preview_frame.frame_h** (assignment, L6486–L6486)
  - Signature: `frame_h`
- **MisoraApp._render_dialogue_preview_frame.cream_bg** (assignment, L6488–L6488)
  - Signature: `cream_bg`
- **MisoraApp._render_dialogue_preview_frame.outer_gold** (assignment, L6489–L6489)
  - Signature: `outer_gold`
- **MisoraApp._render_dialogue_preview_frame.inner_rim** (assignment, L6490–L6490)
  - Signature: `inner_rim`
- **MisoraApp._render_dialogue_preview_frame.plate_bg** (assignment, L6491–L6491)
  - Signature: `plate_bg`
- **MisoraApp._render_dialogue_preview_frame.plate_fg** (assignment, L6492–L6492)
  - Signature: `plate_fg`
- **MisoraApp._render_dialogue_preview_frame.text_fg** (assignment, L6493–L6493)
  - Signature: `text_fg`
- **MisoraApp._render_dialogue_preview_frame.arrow_fg** (assignment, L6494–L6494)
  - Signature: `arrow_fg`
- **MisoraApp._render_dialogue_preview_frame.cap_img** (assignment, L6497–L6501)
  - Signature: `cap_img`
- **MisoraApp._render_dialogue_preview_frame.sp_clean** (assignment, L6519–L6519)
  - Signature: `sp_clean`
- **MisoraApp._render_dialogue_preview_frame.plate_w** (assignment, L6521–L6521)
  - Signature: `plate_w`
- **MisoraApp._render_dialogue_preview_frame.plate_h** (assignment, L6522–L6522)
  - Signature: `plate_h`
- **MisoraApp._render_dialogue_preview_frame.plate_x1** (assignment, L6523–L6523)
  - Signature: `plate_x1`
- **MisoraApp._render_dialogue_preview_frame.plate_y1** (assignment, L6524–L6524)
  - Signature: `plate_y1`
- **MisoraApp._render_dialogue_preview_frame.plate_img** (assignment, L6525–L6527)
  - Signature: `plate_img`
- **MisoraApp._render_dialogue_preview_frame.tri_img** (assignment, L6547–L6547)
  - Signature: `tri_img`
- **MisoraApp._render_dialogue_preview_frame.max_px** (assignment, L6562–L6562)
  - Signature: `max_px`
- **MisoraApp._render_dialogue_preview_frame.line_cnt** (assignment, L6563–L6563)
  - Signature: `line_cnt`
- **MisoraApp._render_dialogue_preview_frame.max_inner_w** (assignment, L6564–L6564)
  - Signature: `max_inner_w`
- **MisoraApp._render_dialogue_preview_frame.win_w** (assignment, L6565–L6565)
  - Signature: `win_w`
- **MisoraApp._render_dialogue_preview_frame.max_inner_h** (assignment, L6566–L6566)
  - Signature: `max_inner_h`
- **MisoraApp._render_dialogue_preview_frame.txt_x** (assignment, L6567–L6567)
  - Signature: `txt_x`
- **MisoraApp._render_dialogue_preview_frame.txt_y** (assignment, L6568–L6568)
  - Signature: `txt_y`
- **MisoraApp._render_dialogue_preview_frame.total_w** (assignment, L6589–L6589)
  - Signature: `total_w`
- **MisoraApp._render_dialogue_preview_frame.total_h** (assignment, L6590–L6590)
  - Signature: `total_h`
- **MisoraApp._on_toggle_preview_compiled** (function, L6593–L6657)
  - Signature: `def _on_toggle_preview_compiled(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_preview_saved_editor_state`, `_sync_preview_toggle_availability`, `_update_top_header_title`, `_update_views`, `current_box_idx`, `current_file_path`, `lbl_status`, `txt_dialogue`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._on_toggle_preview_compiled.caret** (assignment, L6606–L6606)
  - Signature: `caret`
- **MisoraApp._on_toggle_preview_compiled.caret** (assignment, L6608–L6608)
  - Signature: `caret`
- **MisoraApp._on_toggle_preview_compiled.sel_range** (assignment, L6610–L6613)
  - Signature: `sel_range`
- **MisoraApp._on_toggle_preview_compiled.sel_range** (assignment, L6615–L6615)
  - Signature: `sel_range`
- **MisoraApp._on_toggle_preview_compiled.y_top** (assignment, L6617–L6617)
  - Signature: `y_top`
- **MisoraApp._on_toggle_preview_compiled.y_top** (assignment, L6619–L6619)
  - Signature: `y_top`
- **MisoraApp._on_toggle_preview_compiled.saved** (assignment, L6639–L6639)
  - Signature: `saved`
- **MisoraApp._get_or_create_compiled_style_tag** (function, L6659–L6693)
  - Signature: `def _get_or_create_compiled_style_tag(          self,          widget: tk.Text,          bold: bool,          italic: bool,          underline: bool,          strike: bool,          sub_mode: int,          fg_color: Optional[str],          font_scale: float = 1.0,      ) -> str:`
  - Calls: `fg_color.lower`, `getattr`, `int`, `max`, `round`, `self.prefs.get`, `widget.tag_configure`, `widget.tag_names`
  - `self`/`cls` attributes referenced: `prefs`
- **MisoraApp._get_or_create_compiled_style_tag.d_fam** (assignment, L6671–L6671)
  - Signature: `d_fam`
- **MisoraApp._get_or_create_compiled_style_tag.d_sz** (assignment, L6672–L6672)
  - Signature: `d_sz`
- **MisoraApp._get_or_create_compiled_style_tag.eff_sz** (assignment, L6673–L6673)
  - Signature: `eff_sz`
- **MisoraApp._get_or_create_compiled_style_tag.eff_sz** (assignment, L6675–L6675)
  - Signature: `eff_sz`
- **MisoraApp._get_or_create_compiled_style_tag.eff_offset** (assignment, L6676–L6676)
  - Signature: `eff_offset`
- **MisoraApp._get_or_create_compiled_style_tag.color_key** (assignment, L6677–L6677)
  - Signature: `color_key`
- **MisoraApp._get_or_create_compiled_style_tag.tag_name** (assignment, L6678–L6678)
  - Signature: `tag_name`
- **MisoraApp._get_or_create_compiled_style_tag.weight** (assignment, L6681–L6681)
  - Signature: `weight`
- **MisoraApp._get_or_create_compiled_style_tag.slant** (assignment, L6682–L6682)
  - Signature: `slant`
- **MisoraApp._get_or_create_compiled_style_tag.font_tuple** (assignment, L6683–L6683)
  - Signature: `font_tuple`
- **MisoraApp._get_or_create_compiled_style_tag.cfg** (assignment, L6684–L6689)
  - Signature: `cfg`
- **MisoraApp._insert_compiled_ngui_text** (function, L6695–L6828)
  - Signature: `def _insert_compiled_ngui_text(          self,          widget: tk.Text,          insert_pos: str,          raw_text: str,          base_tags: Tuple[str, ...] = (),      ) -> None:`
  - Calls: `MisoraApp._insert_compiled_ngui_text.emit_styled_run`
  - Called by: `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `prefs`
- **MisoraApp._insert_compiled_ngui_text.mark_name** (assignment, L6703–L6703)
  - Signature: `mark_name`
- **MisoraApp._insert_compiled_ngui_text.bold** (assignment, L6707–L6707)
  - Signature: `bold`
- **MisoraApp._insert_compiled_ngui_text.italic** (assignment, L6708–L6708)
  - Signature: `italic`
- **MisoraApp._insert_compiled_ngui_text.underline** (assignment, L6709–L6709)
  - Signature: `underline`
- **MisoraApp._insert_compiled_ngui_text.strike** (assignment, L6710–L6710)
  - Signature: `strike`
- **MisoraApp._insert_compiled_ngui_text.sub_mode** (assignment, L6711–L6711)
  - Signature: `sub_mode`
- **MisoraApp._insert_compiled_ngui_text.font_scale** (assignment, L6712–L6712)
  - Signature: `font_scale`
- **MisoraApp._insert_compiled_ngui_text.color_stack** (assignment, L6713–L6713)
  - Signature: `color_stack`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run** (function, L6715–L6746)
  - Signature: `def emit_styled_run(chunk: str) -> None:`
  - Calls: `chunk.replace`, `enumerate`, `int`, `len`, `max`, `round`, `self._get_or_create_compiled_style_tag`, `widget.insert`
  - Called by: `MisoraApp._insert_compiled_ngui_text`
  - `self`/`cls` attributes referenced: `_get_or_create_compiled_style_tag`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.chunk** (assignment, L6718–L6718)
  - Signature: `chunk`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.st** (assignment, L6720–L6722)
  - Signature: `st`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.st** (assignment, L6728–L6730)
  - Signature: `st`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.denom** (assignment, L6736–L6736)
  - Signature: `denom`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.ratio** (assignment, L6738–L6738)
  - Signature: `ratio`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.ri** (assignment, L6739–L6739)
  - Signature: `ri`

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
- Previous: `MisoraApp._set_ribbon_colors` (L6327–L6336)
- Next: `MisoraApp._build_side_drawer` (L6833–L6895)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 6314–6337
```text
    # -------------------------------------------------------------------------
    def _shortcut_wrap(self, open_tag: str, close_tag: str) -> str:
        self.apply_ngui_wrapper(open_tag, close_tag)
        return "break"

    def _shortcut_undo(self) -> str:
        self.on_undo()
        return "break"

    def _shortcut_redo(self) -> str:
        self.on_redo()
        return "break"

    def _set_ribbon_colors(self, primary_hex: str, secondary_hex: str) -> None:
        if HEX_COLOR_RE.match(primary_hex):
            self._active_ngui_color = primary_hex.lower()
            if hasattr(self, "btn_ribbon_swatch"):
                self.btn_ribbon_swatch.configure(
                    bg=self._active_ngui_color,
                    activebackground=self._active_ngui_color,
                )
        if HEX_COLOR_RE.match(secondary_hex):
            self._active_ngui_grad_end = secondary_hex.lower()

```
### After — source lines 6830–6853
```text
    # -------------------------------------------------------------------------
    # Embedded Side Drawer: Customization & NGUI Glossary Help
    # -------------------------------------------------------------------------
    def _build_side_drawer(self) -> None:
        """Build dockable right-hand side panel for Display Customization & NGUI Glossary."""
        t = self.theme
        self.side_drawer = self._tag_role(tk.Frame(self.h_paned, bg=t["bg_panel"]), "panel")

        drawer_top = self._tag_role(tk.Frame(self.side_drawer, bg=t["bg_panel"]), "panel")
        drawer_top.pack(fill="x", padx=6, pady=(6, 4))

        self.btn_tab_customize = ttk.Button(
            drawer_top,
            text="Customize",
            style="Pink.TButton",
            command=lambda: self._switch_side_drawer_tab("customize"),
        )
        self.btn_tab_customize.pack(side="left", padx=(0, 4))

        self.btn_tab_glossary = ttk.Button(
            drawer_top,
            text="NGUI Glossary",
            style="TButton",
            command=lambda: self._switch_side_drawer_tab("glossary"),
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
