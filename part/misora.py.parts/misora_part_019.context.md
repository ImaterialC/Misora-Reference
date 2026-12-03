# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `19` — original lines `13074:1` to `13782:3`
- Original byte range: `[ 610015, 643287 )`
- Exact source file: `misora_part_019_L13074-L13782.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `8950` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._draw_single_pixel_ruler`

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
### `MisoraApp._draw_single_pixel_ruler` (function, L13074–L13125)
```text
    def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:
        """Render tick marks and constant 54 digit-width overflow zone on a Canvas ruler (U19)."""
        if not canvas or not canvas.winfo_exists():
            return
        t = self.theme
        light = self._is_light_theme()
        gutter_bg = "#e8e8e8" if light else "#2d2d30"
        gutter_fg = "#707070" if light else "#858585"
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._draw_single_pixel_ruler** (function, L13074–L13125)
  - Signature: `def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._redraw_pixel_rulers`
  - `self`/`cls` attributes referenced: `_get_54d_reference_safe_w`, `_is_light_theme`, `theme`
- **MisoraApp._draw_single_pixel_ruler.t** (assignment, L13078–L13078)
  - Signature: `t`
- **MisoraApp._draw_single_pixel_ruler.light** (assignment, L13079–L13079)
  - Signature: `light`
- **MisoraApp._draw_single_pixel_ruler.gutter_bg** (assignment, L13080–L13080)
  - Signature: `gutter_bg`
- **MisoraApp._draw_single_pixel_ruler.gutter_fg** (assignment, L13081–L13081)
  - Signature: `gutter_fg`
- **MisoraApp._draw_single_pixel_ruler.red_zone_bg** (assignment, L13082–L13082)
  - Signature: `red_zone_bg`
- **MisoraApp._draw_single_pixel_ruler.red_fg** (assignment, L13083–L13083)
  - Signature: `red_fg`
- **MisoraApp._draw_single_pixel_ruler.marker_fg** (assignment, L13084–L13084)
  - Signature: `marker_fg`
- **MisoraApp._draw_single_pixel_ruler.safe_w** (assignment, L13089–L13089)
  - Signature: `safe_w`
- **MisoraApp._draw_single_pixel_ruler.digit_w** (assignment, L13090–L13090)
  - Signature: `digit_w`
- **MisoraApp._draw_single_pixel_ruler.ch** (assignment, L13091–L13091)
  - Signature: `ch`
- **MisoraApp._draw_single_pixel_ruler.cw** (assignment, L13092–L13092)
  - Signature: `cw`
- **MisoraApp._draw_single_pixel_ruler.ov_x** (assignment, L13095–L13095)
  - Signature: `ov_x`
- **MisoraApp._draw_single_pixel_ruler.col** (assignment, L13099–L13099)
  - Signature: `col`
- **MisoraApp._draw_single_pixel_ruler.tx** (assignment, L13101–L13101)
  - Signature: `tx`
- **MisoraApp._draw_single_pixel_ruler.is_major** (assignment, L13104–L13104)
  - Signature: `is_major`
- **MisoraApp._draw_single_pixel_ruler.tick_h** (assignment, L13105–L13105)
  - Signature: `tick_h`
- **MisoraApp._draw_single_pixel_ruler.tick_col** (assignment, L13106–L13106)
  - Signature: `tick_col`
- **MisoraApp._draw_single_pixel_ruler.col** (assignment, L13118–L13118)
  - Signature: `col`
- **MisoraApp._draw_single_pixel_ruler.col** (assignment, L13120–L13120)
  - Signature: `col`
- **MisoraApp._draw_single_pixel_ruler.col** (assignment, L13122–L13122)
  - Signature: `col`
- **MisoraApp._redraw_pixel_rulers** (function, L13127–L13154)
  - Signature: `def _redraw_pixel_rulers(self) -> None:`
  - Calls: `MisoraApp._draw_single_pixel_ruler`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._render_continuous_view`
  - `self`/`cls` attributes referenced: `_draw_single_pixel_ruler`, `gutter_clean`, `ruler_clean`, `ruler_cont`, `txt_dialogue`
- **MisoraApp._redraw_pixel_rulers.x0_clean** (assignment, L13130–L13130)
  - Signature: `x0_clean`
- **MisoraApp._redraw_pixel_rulers.x0_clean** (assignment, L13133–L13133)
  - Signature: `x0_clean`
- **MisoraApp._redraw_pixel_rulers.x0_cont** (assignment, L13139–L13139)
  - Signature: `x0_cont`
- **MisoraApp._redraw_pixel_rulers.vis_cards** (assignment, L13141–L13141)
  - Signature: `vis_cards`
- **MisoraApp._redraw_pixel_rulers.first_txt** (assignment, L13142–L13145)
  - Signature: `first_txt`
- **MisoraApp._redraw_pixel_rulers.x0_cont** (assignment, L13147–L13151)
  - Signature: `x0_cont`
- **MisoraApp.on_revert_box** (function, L13156–L13158)
  - Signature: `def on_revert_box(self) -> None:`
  - Calls: `MisoraApp.open_file`
  - `self`/`cls` attributes referenced: `current_file_path`, `open_file`
- **MisoraApp.on_insert_playername** (function, L13160–L13161)
  - Signature: `def on_insert_playername(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `apply_ngui_wrapper`
- **MisoraApp._build_xuat_batch_targets** (function, L13163–L13236)
  - Signature: `def _build_xuat_batch_targets(          self,          doc: Any,          boxes_or_indices: Iterable[Any],          orig_jp_map: Dict[int, str],      ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._sync_modified_boxes_to_xuat`
  - `self`/`cls` attributes referenced: `_original_box_texts`, `sync_manager`
- **MisoraApp._build_xuat_batch_targets.targets** (assignment, L13170–L13170)
  - Signature: `targets`
- **MisoraApp._build_xuat_batch_targets.meta** (assignment, L13171–L13179)
  - Signature: `meta`
- **MisoraApp._build_xuat_batch_targets.ineligible_tokens** (assignment, L13180–L13180)
  - Signature: `ineligible_tokens`
- **MisoraApp._build_xuat_batch_targets.boxes** (assignment, L13181–L13181)
  - Signature: `boxes`
- **MisoraApp._build_xuat_batch_targets.b_idx** (assignment, L13184–L13184)
  - Signature: `b_idx`
- **MisoraApp._build_xuat_batch_targets.box_obj** (assignment, L13189–L13189)
  - Signature: `box_obj`
- **MisoraApp._build_xuat_batch_targets.box_obj** (assignment, L13191–L13191)
  - Signature: `box_obj`
- **MisoraApp._build_xuat_batch_targets.b_idx** (assignment, L13194–L13194)
  - Signature: `b_idx`
- **MisoraApp._build_xuat_batch_targets.b_uid** (assignment, L13196–L13196)
  - Signature: `b_uid`
- **MisoraApp._build_xuat_batch_targets.orig_key** (assignment, L13202–L13202)
  - Signature: `orig_key`
- **MisoraApp._build_xuat_batch_targets.orig_key** (assignment, L13205–L13205)
  - Signature: `orig_key`
- **MisoraApp._build_xuat_batch_targets.orig_key** (assignment, L13207–L13207)
  - Signature: `orig_key`
- **MisoraApp._build_xuat_batch_targets.token** (assignment, L13217–L13217)
  - Signature: `token`
- **MisoraApp._build_xuat_batch_targets.norm_exact** (assignment, L13222–L13222)
  - Signature: `norm_exact`
- **MisoraApp._build_xuat_batch_targets.norm_stripped** (assignment, L13223–L13223)
  - Signature: `norm_stripped`
- **MisoraApp._clearable_xuat_sets** (function, L13238–L13258)
  - Signature: `@staticmethod      def _clearable_xuat_sets(result: BatchSyncResult, meta: Dict[str, Any], extra_uids: Optional[Set[int]] = None) -> Tuple[Set[int], Set[int], Set[str]]:`
  - Calls: `clearable_indices.update`, `get`, `items`, `set`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._clearable_xuat_sets.clearable_tokens** (assignment, L13241–L13241)
  - Signature: `clearable_tokens`
- **MisoraApp._clearable_xuat_sets.failed_tokens** (assignment, L13242–L13246)
  - Signature: `failed_tokens`
- **MisoraApp._clearable_xuat_sets.clearable_uids** (assignment, L13247–L13250)
  - Signature: `clearable_uids`
- **MisoraApp._clearable_xuat_sets.clearable_indices** (assignment, L13252–L13252)
  - Signature: `clearable_indices`
- **MisoraApp._sync_modified_boxes_to_xuat** (function, L13260–L13348)
  - Signature: `def _sync_modified_boxes_to_xuat(          self,          doc: Any,          boxes_or_indices: Iterable[Any],          orig_jp_map: Dict[int, str],          backup_dir: Optional[Path] = None,      ) -> Tuple[BatchSyncResult, Dict[str, Any]]:`
  - Calls: `MisoraApp._build_xuat_batch_targets`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `_build_xuat_batch_targets`, `logger`, `sync_manager`, `var_sync_xuat`, `xuat_search_roots`
- **MisoraApp._sync_modified_boxes_to_xuat.ineligible_count** (assignment, L13273–L13273)
  - Signature: `ineligible_count`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch** (function, L13285–L13308)
  - Signature: `def _prompt_c1_batch(conflicts: List[BatchConflictItem]) -> bool:`
  - Calls: `bool`, `join`, `len`, `messagebox.askyesno`, `preview_lines.append`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.c** (assignment, L13287–L13287)
  - Signature: `c`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.files_str** (assignment, L13288–L13288)
  - Signature: `files_str`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.prompt_msg** (assignment, L13289–L13295)
  - Signature: `prompt_msg`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.preview_lines** (assignment, L13297–L13300)
  - Signature: `preview_lines`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch.prompt_msg** (assignment, L13303–L13307)
  - Signature: `prompt_msg`
- **MisoraApp._sync_modified_boxes_to_xuat.result** (assignment, L13310–L13319)
  - Signature: `result`
- **MisoraApp._sync_modified_boxes_to_xuat.ineligible_suffix** (assignment, L13342–L13342)
  - Signature: `ineligible_suffix`
- **MisoraApp._box_structural_signature** (function, L13353–L13369)
  - Signature: `@staticmethod      def _box_structural_signature(          box: Any,          text_override: Optional[str] = None,      ) -> Tuple[str, str, int, str, Tuple[int, ...]]:`
  - Calls: `getattr`, `int`, `len`, `str`, `tuple`
  - Called by: `MisoraApp._build_doc_structural_signatures`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.on_replace_all`
- **MisoraApp._box_structural_signature.kind** (assignment, L13359–L13359)
  - Signature: `kind`
- **MisoraApp._box_structural_signature.speaker** (assignment, L13360–L13360)
  - Signature: `speaker`
- **MisoraApp._box_structural_signature.segs** (assignment, L13361–L13361)
  - Signature: `segs`
- **MisoraApp._box_structural_signature.seg_count** (assignment, L13362–L13362)
  - Signature: `seg_count`
- **MisoraApp._box_structural_signature.text_val** (assignment, L13363–L13363)
  - Signature: `text_val`
- **MisoraApp._box_structural_signature.cmd_ids** (assignment, L13364–L13368)
  - Signature: `cmd_ids`
- **MisoraApp._build_doc_structural_signatures** (function, L13371–L13384)
  - Signature: `@classmethod      def _build_doc_structural_signatures(          cls,          doc: Any,          text_overrides: Optional[Dict[int, str]] = None,      ) -> List[Tuple[str, str, int, str, Tuple[int, ...]]]:`
  - Calls: `MisoraApp._box_structural_signature`
  - Called by: `MisoraApp._snapshot_and_remap_doc_metadata`
  - `self`/`cls` attributes referenced: `_box_structural_signature`
- **MisoraApp._build_doc_structural_signatures.overrides** (assignment, L13380–L13380)
  - Signature: `overrides`
- **MisoraApp._snapshot_and_remap_doc_metadata** (function, L13386–L13494)
  - Signature: `def _snapshot_and_remap_doc_metadata(          self,          old_doc: Any,          old_entry: Optional[Dict[str, Any]],          new_doc: Any,          expected_doc: Optional[Any] = None,          allow_unlocked_mismatch: bool = False,      ) -> Tuple[bool, Set[int], Dict[int, str], Set[...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._build_doc_structural_signatures`, `_get_box_uid`, `get_document_stable_locks`, `restore_stable_locks`
  - Called by: `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_replace_all`
  - `self`/`cls` attributes referenced: `_box_structural_signature`, `_build_doc_structural_signatures`
- **MisoraApp._snapshot_and_remap_doc_metadata.entry** (assignment, L13402–L13402)
  - Signature: `entry`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_locked_uids** (assignment, L13403–L13403)
  - Signature: `old_locked_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_jp_by_uid** (assignment, L13404–L13404)
  - Signature: `old_jp_by_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_modified_uids** (assignment, L13405–L13405)
  - Signature: `old_modified_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_boxes** (assignment, L13407–L13407)
  - Signature: `new_boxes`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp** (assignment, L13409–L13413)
  - Signature: `new_jp`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_boxes** (assignment, L13416–L13416)
  - Signature: `old_boxes`
- **MisoraApp._snapshot_and_remap_doc_metadata.ref_doc** (assignment, L13417–L13417)
  - Signature: `ref_doc`
- **MisoraApp._snapshot_and_remap_doc_metadata.ref_boxes** (assignment, L13418–L13418)
  - Signature: `ref_boxes`
- **MisoraApp._snapshot_and_remap_doc_metadata.stable_locks** (assignment, L13420–L13420)
  - Signature: `stable_locks`
- **MisoraApp._snapshot_and_remap_doc_metadata.ref_sigs** (assignment, L13429–L13429)
  - Signature: `ref_sigs`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_sigs** (assignment, L13430–L13430)
  - Signature: `new_sigs`
- **MisoraApp._snapshot_and_remap_doc_metadata.reason** (assignment, L13435–L13435)
  - Signature: `reason`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_sigs** (assignment, L13437–L13437)
  - Signature: `old_sigs`
- **MisoraApp._snapshot_and_remap_doc_metadata.locked_ambiguous** (assignment, L13438–L13442)
  - Signature: `locked_ambiguous`
- **MisoraApp._snapshot_and_remap_doc_metadata.reason** (assignment, L13443–L13447)
  - Signature: `reason`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp** (assignment, L13449–L13453)
  - Signature: `new_jp`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp** (assignment, L13457–L13461)
  - Signature: `new_jp`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_uid** (assignment, L13465–L13465)
  - Signature: `old_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_locked_uids** (assignment, L13470–L13470)
  - Signature: `new_locked_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_jp_by_uid** (assignment, L13471–L13471)
  - Signature: `new_jp_by_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_modified_uids** (assignment, L13472–L13472)
  - Signature: `new_modified_uids`
- **MisoraApp._snapshot_and_remap_doc_metadata.new_uid** (assignment, L13475–L13475)
  - Signature: `new_uid`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_box** (assignment, L13478–L13478)
  - Signature: `old_box`
- **MisoraApp._snapshot_and_remap_doc_metadata.old_uid** (assignment, L13479–L13479)
  - Signature: `old_uid`
- **MisoraApp._reload_diverged_entry_from_disk** (function, L13496–L13614)
  - Signature: `def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_opened_files_list`, `_get_box_uid`
  - Called by: `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`
  - `self`/`cls` attributes referenced: `_extract_or_compute_bundle_fingerprint`, `_norm_meta_path_key`, `_original_metadata_by_path`, `_prune_document_caches`, `_record_saved_checkpoint`, `_refresh_opened_files_list`, `logger`
- **MisoraApp._reload_diverged_entry_from_disk.new_env** (assignment, L13498–L13498)
  - Signature: `new_env`
- **MisoraApp._reload_diverged_entry_from_disk.old_doc** (assignment, L13500–L13500)
  - Signature: `old_doc`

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
- Previous: `MisoraApp._apply_gutter_overflow_tag.total_lines` (L13068–L13068)
- Next: `MisoraApp.on_save` (L13783–L13995)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 13050–13073
```text
        """Color vertical line-number gutter red from line 4+ (3 or more linebreaks)."""
        if not gutter_widget or not gutter_widget.winfo_exists():
            return
        if getattr(self, "is_box0_active", False) and gutter_widget == getattr(self, "gutter_clean", None):
            try:
                gutter_widget.tag_remove("gutter_overflow", "1.0", tk.END)
            except Exception:
                pass
            return
        try:
            ov_fg = "#ff5c7c" if not self._is_light_theme() else "#c9184a"
            d_sz = self.dialogue_font_size
            gutter_widget.tag_configure(
                "gutter_overflow",
                foreground=ov_fg,
                font=self._get_dialogue_font_tuple(d_sz, "bold"),
            )
            gutter_widget.tag_remove("gutter_overflow", "1.0", tk.END)
            total_lines = int(gutter_widget.index("end-1c").split(".")[0])
            if total_lines >= 4:
                gutter_widget.tag_add("gutter_overflow", "4.0", tk.END)
        except Exception:
            pass

```
### After — source lines 13783–13806
```text
    def on_save(self) -> bool:
        """Repack and save the active file in-place, with optional XUAT dictionary sync.

        Returns True on successful primary save, False on failure or no active file (S2).
        Secondary XUAT failure logs a warning, retains _modified_boxes, and returns True.
        """
        if not self.current_file_path:
            messagebox.showinfo("Nothing to Save", "No active file is open.")
            return False

        self._flush_quick_edit_session()
        cur_p = Path(self.current_file_path).resolve()
        matched_k = self._find_open_doc_key(cur_p)
        active_entry = self.open_documents.get(matched_k) if matched_k else None
        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
            cur_p, active_entry, is_active=True
        )
        if not proceed_save:
            return False

        bypass_dec18 = bool(restore_stale_on_fail)
        expected_bundle_sha256: Optional[str] = None
        if self.is_bundle_file and not bypass_dec18:
            proceed_dec18, expected_bundle_sha256 = self._check_external_bundle_conflict_before_save(
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
