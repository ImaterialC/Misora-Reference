# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `10` — original lines `6411:1` to `7173:3`
- Original byte range: `[ 293403, 328067 )`
- Exact source file: `misora_part_010_L6411-L7173.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10234` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_dialogue_preview_configure`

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
### `MisoraApp._on_dialogue_preview_configure` (function, L6411–L6420)
```text
    def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:
        """Keep Dialogue Preview scrollregion synced on resize without accumulating canvas items."""
        if not hasattr(self, "dialogue_preview_canvas") or not self.dialogue_preview_canvas.winfo_exists():
            return
        try:
            bbox = self.dialogue_preview_canvas.bbox("all")
            if bbox:
                self.dialogue_preview_canvas.configure(scrollregion=bbox)
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_dialogue_preview_configure** (function, L6411–L6420)
  - Signature: `def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:`
  - Calls: `hasattr`, `self.dialogue_preview_canvas.bbox`, `self.dialogue_preview_canvas.configure`, `self.dialogue_preview_canvas.winfo_exists`
  - `self`/`cls` attributes referenced: `dialogue_preview_canvas`
- **MisoraApp._on_dialogue_preview_configure.bbox** (assignment, L6416–L6416)
  - Signature: `bbox`
- **MisoraApp._hide_dialogue_preview_and_restore_editor** (function, L6422–L6431)
  - Signature: `def _hide_dialogue_preview_and_restore_editor(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_is_widget_packed`, `clean_editor_row`, `dialogue_preview_canvas`, `ruler_clean`, `show_column_ruler`
- **MisoraApp._render_dialogue_preview_frame** (function, L6433–L6569)
  - Signature: `def _render_dialogue_preview_frame(self, speaker: str, raw_text: str) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_measure_font`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_configure_editor_rich_tags`, `_dialogue_preview_images`, `_dialogue_preview_win`, `_get_dialogue_measure_font`, `_insert_compiled_ngui_text`, `_measure_dialogue_metrics`, `dialogue_preview_canvas`, `prefs`, `theme`, `txt_dialogue_preview`
- **MisoraApp._render_dialogue_preview_frame.canvas** (assignment, L6438–L6438)
  - Signature: `canvas`
- **MisoraApp._render_dialogue_preview_frame.txt_w** (assignment, L6439–L6439)
  - Signature: `txt_w`
- **MisoraApp._render_dialogue_preview_frame.t** (assignment, L6440–L6440)
  - Signature: `t`
- **MisoraApp._render_dialogue_preview_frame.d_fam** (assignment, L6441–L6441)
  - Signature: `d_fam`
- **MisoraApp._render_dialogue_preview_frame.d_sz** (assignment, L6442–L6442)
  - Signature: `d_sz`
- **MisoraApp._render_dialogue_preview_frame.metrics** (assignment, L6452–L6452)
  - Signature: `metrics`
- **MisoraApp._render_dialogue_preview_frame.f** (assignment, L6453–L6453)
  - Signature: `f`
- **MisoraApp._render_dialogue_preview_frame.safe_w** (assignment, L6454–L6454)
  - Signature: `safe_w`
- **MisoraApp._render_dialogue_preview_frame.line_h** (assignment, L6455–L6455)
  - Signature: `line_h`
- **MisoraApp._render_dialogue_preview_frame.safe_h** (assignment, L6456–L6456)
  - Signature: `safe_h`
- **MisoraApp._render_dialogue_preview_frame.pad_x** (assignment, L6458–L6458)
  - Signature: `pad_x`
- **MisoraApp._render_dialogue_preview_frame.pad_y** (assignment, L6459–L6459)
  - Signature: `pad_y`
- **MisoraApp._render_dialogue_preview_frame.arrow_safe_zone** (assignment, L6460–L6460)
  - Signature: `arrow_safe_zone`
- **MisoraApp._render_dialogue_preview_frame.frame_x** (assignment, L6461–L6461)
  - Signature: `frame_x`
- **MisoraApp._render_dialogue_preview_frame.frame_y** (assignment, L6462–L6462)
  - Signature: `frame_y`
- **MisoraApp._render_dialogue_preview_frame.frame_w** (assignment, L6463–L6463)
  - Signature: `frame_w`
- **MisoraApp._render_dialogue_preview_frame.frame_h** (assignment, L6464–L6464)
  - Signature: `frame_h`
- **MisoraApp._render_dialogue_preview_frame.cream_bg** (assignment, L6466–L6466)
  - Signature: `cream_bg`
- **MisoraApp._render_dialogue_preview_frame.outer_gold** (assignment, L6467–L6467)
  - Signature: `outer_gold`
- **MisoraApp._render_dialogue_preview_frame.inner_rim** (assignment, L6468–L6468)
  - Signature: `inner_rim`
- **MisoraApp._render_dialogue_preview_frame.plate_bg** (assignment, L6469–L6469)
  - Signature: `plate_bg`
- **MisoraApp._render_dialogue_preview_frame.plate_fg** (assignment, L6470–L6470)
  - Signature: `plate_fg`
- **MisoraApp._render_dialogue_preview_frame.text_fg** (assignment, L6471–L6471)
  - Signature: `text_fg`
- **MisoraApp._render_dialogue_preview_frame.arrow_fg** (assignment, L6472–L6472)
  - Signature: `arrow_fg`
- **MisoraApp._render_dialogue_preview_frame.cap_img** (assignment, L6475–L6479)
  - Signature: `cap_img`
- **MisoraApp._render_dialogue_preview_frame.sp_clean** (assignment, L6497–L6497)
  - Signature: `sp_clean`
- **MisoraApp._render_dialogue_preview_frame.plate_w** (assignment, L6499–L6499)
  - Signature: `plate_w`
- **MisoraApp._render_dialogue_preview_frame.plate_h** (assignment, L6500–L6500)
  - Signature: `plate_h`
- **MisoraApp._render_dialogue_preview_frame.plate_x1** (assignment, L6501–L6501)
  - Signature: `plate_x1`
- **MisoraApp._render_dialogue_preview_frame.plate_y1** (assignment, L6502–L6502)
  - Signature: `plate_y1`
- **MisoraApp._render_dialogue_preview_frame.plate_img** (assignment, L6503–L6505)
  - Signature: `plate_img`
- **MisoraApp._render_dialogue_preview_frame.tri_img** (assignment, L6525–L6525)
  - Signature: `tri_img`
- **MisoraApp._render_dialogue_preview_frame.max_px** (assignment, L6540–L6540)
  - Signature: `max_px`
- **MisoraApp._render_dialogue_preview_frame.line_cnt** (assignment, L6541–L6541)
  - Signature: `line_cnt`
- **MisoraApp._render_dialogue_preview_frame.max_inner_w** (assignment, L6542–L6542)
  - Signature: `max_inner_w`
- **MisoraApp._render_dialogue_preview_frame.win_w** (assignment, L6543–L6543)
  - Signature: `win_w`
- **MisoraApp._render_dialogue_preview_frame.max_inner_h** (assignment, L6544–L6544)
  - Signature: `max_inner_h`
- **MisoraApp._render_dialogue_preview_frame.txt_x** (assignment, L6545–L6545)
  - Signature: `txt_x`
- **MisoraApp._render_dialogue_preview_frame.txt_y** (assignment, L6546–L6546)
  - Signature: `txt_y`
- **MisoraApp._render_dialogue_preview_frame.total_w** (assignment, L6567–L6567)
  - Signature: `total_w`
- **MisoraApp._render_dialogue_preview_frame.total_h** (assignment, L6568–L6568)
  - Signature: `total_h`
- **MisoraApp._on_toggle_preview_compiled** (function, L6571–L6635)
  - Signature: `def _on_toggle_preview_compiled(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_flush_quick_edit_session`, `_preview_saved_editor_state`, `_sync_preview_toggle_availability`, `_update_top_header_title`, `_update_views`, `current_box_idx`, `current_file_path`, `lbl_status`, `txt_dialogue`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._on_toggle_preview_compiled.caret** (assignment, L6584–L6584)
  - Signature: `caret`
- **MisoraApp._on_toggle_preview_compiled.caret** (assignment, L6586–L6586)
  - Signature: `caret`
- **MisoraApp._on_toggle_preview_compiled.sel_range** (assignment, L6588–L6591)
  - Signature: `sel_range`
- **MisoraApp._on_toggle_preview_compiled.sel_range** (assignment, L6593–L6593)
  - Signature: `sel_range`
- **MisoraApp._on_toggle_preview_compiled.y_top** (assignment, L6595–L6595)
  - Signature: `y_top`
- **MisoraApp._on_toggle_preview_compiled.y_top** (assignment, L6597–L6597)
  - Signature: `y_top`
- **MisoraApp._on_toggle_preview_compiled.saved** (assignment, L6617–L6617)
  - Signature: `saved`
- **MisoraApp._get_or_create_compiled_style_tag** (function, L6637–L6671)
  - Signature: `def _get_or_create_compiled_style_tag(          self,          widget: tk.Text,          bold: bool,          italic: bool,          underline: bool,          strike: bool,          sub_mode: int,          fg_color: Optional[str],          font_scale: float = 1.0,      ) -> str:`
  - Calls: `fg_color.lower`, `getattr`, `int`, `max`, `round`, `self.prefs.get`, `widget.tag_configure`, `widget.tag_names`
  - `self`/`cls` attributes referenced: `prefs`
- **MisoraApp._get_or_create_compiled_style_tag.d_fam** (assignment, L6649–L6649)
  - Signature: `d_fam`
- **MisoraApp._get_or_create_compiled_style_tag.d_sz** (assignment, L6650–L6650)
  - Signature: `d_sz`
- **MisoraApp._get_or_create_compiled_style_tag.eff_sz** (assignment, L6651–L6651)
  - Signature: `eff_sz`
- **MisoraApp._get_or_create_compiled_style_tag.eff_sz** (assignment, L6653–L6653)
  - Signature: `eff_sz`
- **MisoraApp._get_or_create_compiled_style_tag.eff_offset** (assignment, L6654–L6654)
  - Signature: `eff_offset`
- **MisoraApp._get_or_create_compiled_style_tag.color_key** (assignment, L6655–L6655)
  - Signature: `color_key`
- **MisoraApp._get_or_create_compiled_style_tag.tag_name** (assignment, L6656–L6656)
  - Signature: `tag_name`
- **MisoraApp._get_or_create_compiled_style_tag.weight** (assignment, L6659–L6659)
  - Signature: `weight`
- **MisoraApp._get_or_create_compiled_style_tag.slant** (assignment, L6660–L6660)
  - Signature: `slant`
- **MisoraApp._get_or_create_compiled_style_tag.font_tuple** (assignment, L6661–L6661)
  - Signature: `font_tuple`
- **MisoraApp._get_or_create_compiled_style_tag.cfg** (assignment, L6662–L6667)
  - Signature: `cfg`
- **MisoraApp._insert_compiled_ngui_text** (function, L6673–L6806)
  - Signature: `def _insert_compiled_ngui_text(          self,          widget: tk.Text,          insert_pos: str,          raw_text: str,          base_tags: Tuple[str, ...] = (),      ) -> None:`
  - Calls: `MisoraApp._insert_compiled_ngui_text.emit_styled_run`
  - Called by: `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `prefs`
- **MisoraApp._insert_compiled_ngui_text.mark_name** (assignment, L6681–L6681)
  - Signature: `mark_name`
- **MisoraApp._insert_compiled_ngui_text.bold** (assignment, L6685–L6685)
  - Signature: `bold`
- **MisoraApp._insert_compiled_ngui_text.italic** (assignment, L6686–L6686)
  - Signature: `italic`
- **MisoraApp._insert_compiled_ngui_text.underline** (assignment, L6687–L6687)
  - Signature: `underline`
- **MisoraApp._insert_compiled_ngui_text.strike** (assignment, L6688–L6688)
  - Signature: `strike`
- **MisoraApp._insert_compiled_ngui_text.sub_mode** (assignment, L6689–L6689)
  - Signature: `sub_mode`
- **MisoraApp._insert_compiled_ngui_text.font_scale** (assignment, L6690–L6690)
  - Signature: `font_scale`
- **MisoraApp._insert_compiled_ngui_text.color_stack** (assignment, L6691–L6691)
  - Signature: `color_stack`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run** (function, L6693–L6724)
  - Signature: `def emit_styled_run(chunk: str) -> None:`
  - Calls: `chunk.replace`, `enumerate`, `int`, `len`, `max`, `round`, `self._get_or_create_compiled_style_tag`, `widget.insert`
  - Called by: `MisoraApp._insert_compiled_ngui_text`
  - `self`/`cls` attributes referenced: `_get_or_create_compiled_style_tag`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.chunk** (assignment, L6696–L6696)
  - Signature: `chunk`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.st** (assignment, L6698–L6700)
  - Signature: `st`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.st** (assignment, L6706–L6708)
  - Signature: `st`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.denom** (assignment, L6714–L6714)
  - Signature: `denom`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.ratio** (assignment, L6716–L6716)
  - Signature: `ratio`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.ri** (assignment, L6717–L6717)
  - Signature: `ri`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.gi** (assignment, L6718–L6718)
  - Signature: `gi`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.bi** (assignment, L6719–L6719)
  - Signature: `bi`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.step_hex** (assignment, L6720–L6720)
  - Signature: `step_hex`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run.st** (assignment, L6721–L6723)
  - Signature: `st`
- **MisoraApp._insert_compiled_ngui_text.last_idx** (assignment, L6726–L6726)
  - Signature: `last_idx`
- **MisoraApp._insert_compiled_ngui_text.tok** (assignment, L6732–L6732)
  - Signature: `tok`
- **MisoraApp._insert_compiled_ngui_text.tok_low** (assignment, L6733–L6733)
  - Signature: `tok_low`
- **MisoraApp._insert_compiled_ngui_text.ruby_txt** (assignment, L6736–L6736)
  - Signature: `ruby_txt`
- **MisoraApp._insert_compiled_ngui_text.base_txt** (assignment, L6737–L6737)
  - Signature: `base_txt`
- **MisoraApp._insert_compiled_ngui_text.bold** (assignment, L6742–L6742)
  - Signature: `bold`
- **MisoraApp._insert_compiled_ngui_text.bold** (assignment, L6744–L6744)
  - Signature: `bold`
- **MisoraApp._insert_compiled_ngui_text.italic** (assignment, L6746–L6746)
  - Signature: `italic`
- **MisoraApp._insert_compiled_ngui_text.italic** (assignment, L6748–L6748)
  - Signature: `italic`
- **MisoraApp._insert_compiled_ngui_text.underline** (assignment, L6750–L6750)
  - Signature: `underline`
- **MisoraApp._insert_compiled_ngui_text.underline** (assignment, L6752–L6752)
  - Signature: `underline`
- **MisoraApp._insert_compiled_ngui_text.strike** (assignment, L6754–L6754)
  - Signature: `strike`
- **MisoraApp._insert_compiled_ngui_text.strike** (assignment, L6756–L6756)
  - Signature: `strike`
- **MisoraApp._insert_compiled_ngui_text.sub_mode** (assignment, L6758–L6758)
  - Signature: `sub_mode`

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
- Previous: `MisoraApp._on_toggle_ngui_ribbon` (L6392–L6409)
- Next: `MisoraApp._open_side_drawer` (L7174–L7184)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 6387–6410
```text
            title = "All Script"
        else:
            title = "Dialogue Preview" if is_prev else "Dialogue"
        self.lbl_gd_title.config(text=title)

    def _on_toggle_ngui_ribbon(self) -> None:
        """Toggle visibility of the NGUI formatting ribbon docked in ribbon_actions_row (FEAT-04, U12)."""
        if not hasattr(self, "ribbon_frame"):
            return
        if self.var_show_ngui_ribbon.get():
            if hasattr(self, "ribbon_actions_row") and self.ribbon_actions_row.winfo_exists():
                if not self._is_widget_packed(self.ribbon_actions_row):
                    if hasattr(self, "speaker_view_row") and self._is_widget_packed(self.speaker_view_row):
                        self.ribbon_actions_row.pack(fill="x", padx=6, pady=(0, 4), after=self.speaker_view_row)
                    else:
                        self.ribbon_actions_row.pack(fill="x", padx=6, pady=(0, 4))
            if not self._is_widget_packed(self.ribbon_frame):
                self.ribbon_frame.pack(side="left", padx=(0, 4))
        else:
            self.ribbon_frame.pack_forget()
            if hasattr(self, "ribbon_actions_row") and self.ribbon_actions_row.winfo_exists():
                self.ribbon_actions_row.pack_forget()
        self._save_user_prefs(silent=True)

```
### After — source lines 7174–7197
```text
    def _open_side_drawer(self, tab: str = "customize") -> None:
        if not hasattr(self, "h_paned") or not self.h_paned.winfo_exists():
            return
        if not hasattr(self, "side_drawer") or not self.side_drawer.winfo_exists():
            return
        panes = [str(p) for p in self.h_paned.panes()]
        if not self._side_drawer_visible:
            if str(self.side_drawer) not in panes:
                self.h_paned.add(self.side_drawer, minsize=260, width=330, stretch="never")
            self._side_drawer_visible = True
        self._switch_side_drawer_tab(tab)

    def _close_side_drawer(self) -> None:
        if not hasattr(self, "h_paned") or not self.h_paned.winfo_exists():
            self._side_drawer_visible = False
            return
        if self._side_drawer_visible:
            if hasattr(self, "side_drawer") and self.side_drawer.winfo_exists():
                panes = [str(p) for p in self.h_paned.panes()]
                if str(self.side_drawer) in panes:
                    self.h_paned.forget(self.side_drawer)
            self._side_drawer_visible = False

    def _toggle_side_drawer(self, tab: str) -> None:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
