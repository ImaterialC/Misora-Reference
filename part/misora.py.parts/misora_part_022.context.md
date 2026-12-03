# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `22` — original lines `15233:1` to `16006:3`
- Original byte range: `[ 715052, 759049 )`
- Exact source file: `misora_part_022_L15233-L16006.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9703` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_replace_all`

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
### `MisoraApp.on_replace_all` (function, L15233–L15864)
```text
    def on_replace_all(self) -> None:
        """Replace all occurrences in current file or across project/folder (BUG-24)."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        match_case = bool(getattr(self, "var_case", None) and self.var_case.get())
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_replace_all** (function, L15233–L15864)
  - Signature: `def on_replace_all(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._box_structural_signature`, `MisoraApp._dirty_state_changed`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._mark_document_dirty`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._replace_box_preserving_segments`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._save_active_document_state`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`, `make_collision_resistant_backup_path`, `write_atomic_utf8`
  - `self`/`cls` attributes referenced: `_apply_compiled_replacement`, `_box_structural_signature`, `_dirty_state_changed`, `_extract_or_compute_bundle_fingerprint`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_get_backup_dir`, `_locked_box_uids`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_original_jp_by_uid`, `_plain_text_content`, `_prune_document_caches`, `_record_saved_checkpoint`, `_replace_box_preserving_segments`, `_resync_box_indices_from_uids`, `_save_active_document_state`, `_snapshot_and_remap_doc_metadata`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `current_text_obj`, `current_unity_env`, `folder_path_var`, `is_box0_active`, `is_box_locked`, `is_dirty`, `lbl_status`, `logger`, `open_documents`, `replace_var`, `scope_var`, `search_var`, `selected_search_folder`, `set_status`, `show_toast`, `undo_journal`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`, `xuat_search_roots`
- **MisoraApp.on_replace_all.find_text** (assignment, L15235–L15235)
  - Signature: `find_text`
- **MisoraApp.on_replace_all.replace_text** (assignment, L15236–L15236)
  - Signature: `replace_text`
- **MisoraApp.on_replace_all.match_case** (assignment, L15240–L15240)
  - Signature: `match_case`
- **MisoraApp.on_replace_all.use_regex** (assignment, L15241–L15241)
  - Signature: `use_regex`
- **MisoraApp.on_replace_all.ignore_ws** (assignment, L15242–L15242)
  - Signature: `ignore_ws`
- **MisoraApp.on_replace_all.opts** (assignment, L15245–L15250)
  - Signature: `opts`
- **MisoraApp.on_replace_all.search_engine** (assignment, L15251–L15251)
  - Signature: `search_engine`
- **MisoraApp.on_replace_all.compile_fn** (assignment, L15252–L15252)
  - Signature: `compile_fn`
- **MisoraApp.on_replace_all.matcher** (assignment, L15253–L15253)
  - Signature: `matcher`
- **MisoraApp.on_replace_all.scope** (assignment, L15260–L15260)
  - Signature: `scope`
- **MisoraApp.on_replace_all.count** (assignment, L15266–L15266)
  - Signature: `count`
- **MisoraApp.on_replace_all.skipped_locked** (assignment, L15267–L15267)
  - Signature: `skipped_locked`
- **MisoraApp.on_replace_all.cross_segment_skipped_count** (assignment, L15268–L15268)
  - Signature: `cross_segment_skipped_count`
- **MisoraApp.on_replace_all.unchanged_matches** (assignment, L15269–L15269)
  - Signature: `unchanged_matches`
- **MisoraApp.on_replace_all.replace_exc** (assignment, L15270–L15270)
  - Signature: `replace_exc`
- **MisoraApp.on_replace_all.box** (assignment, L15277–L15277)
  - Signature: `box`
- **MisoraApp.on_replace_all.flat_matches** (assignment, L15278–L15278)
  - Signature: `flat_matches`
- **MisoraApp.on_replace_all.skipped_locked** (assignment, L15282–L15282)
  - Signature: `skipped_locked`
- **MisoraApp.on_replace_all.old_sp** (assignment, L15284–L15284)
  - Signature: `old_sp`
- **MisoraApp.on_replace_all.old_tx** (assignment, L15285–L15285)
  - Signature: `old_tx`
- **MisoraApp.on_replace_all.box_uid** (assignment, L15286–L15286)
  - Signature: `box_uid`
- **MisoraApp.on_replace_all.old_seg_texts** (assignment, L15287–L15287)
  - Signature: `old_seg_texts`
- **MisoraApp.on_replace_all.cross_segment_skipped_count** (assignment, L15297–L15297)
  - Signature: `cross_segment_skipped_count`
- **MisoraApp.on_replace_all.unchanged_matches** (assignment, L15300–L15300)
  - Signature: `unchanged_matches`
- **MisoraApp.on_replace_all.updated_box** (assignment, L15302–L15305)
  - Signature: `updated_box`
- **MisoraApp.on_replace_all.new_tx** (assignment, L15306–L15306)
  - Signature: `new_tx`
- **MisoraApp.on_replace_all.new_seg_texts** (assignment, L15307–L15307)
  - Signature: `new_seg_texts`
- **MisoraApp.on_replace_all.unchanged_matches** (assignment, L15309–L15309)
  - Signature: `unchanged_matches`
- **MisoraApp.on_replace_all.rollback_idx** (assignment, L15328–L15331)
  - Signature: `rollback_idx`
- **MisoraApp.on_replace_all.count** (assignment, L15337–L15337)
  - Signature: `count`
- **MisoraApp.on_replace_all.replace_exc** (assignment, L15344–L15344)
  - Signature: `replace_exc`
- **MisoraApp.on_replace_all.err_msg** (assignment, L15352–L15352)
  - Signature: `err_msg`
- **MisoraApp.on_replace_all.msg** (assignment, L15359–L15359)
  - Signature: `msg`
- **MisoraApp.on_replace_all.msg** (assignment, L15361–L15361)
  - Signature: `msg`
- **MisoraApp.on_replace_all.msg** (assignment, L15363–L15363)
  - Signature: `msg`
- **MisoraApp.on_replace_all.cur_tx** (assignment, L15392–L15392)
  - Signature: `cur_tx`
- **MisoraApp.on_replace_all.matches** (assignment, L15393–L15393)
  - Signature: `matches`
- **MisoraApp.on_replace_all.occurrences** (assignment, L15395–L15395)
  - Signature: `occurrences`
- **MisoraApp.on_replace_all.matched_k** (assignment, L15408–L15408)
  - Signature: `matched_k`
- **MisoraApp.on_replace_all.target_roots** (assignment, L15420–L15420)
  - Signature: `target_roots`
- **MisoraApp.on_replace_all.fp** (assignment, L15422–L15422)
  - Signature: `fp`
- **MisoraApp.on_replace_all.target_roots** (assignment, L15424–L15424)
  - Signature: `target_roots`
- **MisoraApp.on_replace_all.target_roots** (assignment, L15429–L15429)
  - Signature: `target_roots`
- **MisoraApp.on_replace_all.active_proj** (assignment, L15430–L15430)
  - Signature: `active_proj`
- **MisoraApp.on_replace_all.text_dir** (assignment, L15432–L15432)
  - Signature: `text_dir`
- **MisoraApp.on_replace_all.root** (assignment, L15433–L15433)
  - Signature: `root`
- **MisoraApp.on_replace_all.inc_bdl** (assignment, L15437–L15437)
  - Signature: `inc_bdl`
- **MisoraApp.on_replace_all.inc_txt** (assignment, L15438–L15438)
  - Signature: `inc_txt`
- **MisoraApp.on_replace_all.seen_paths** (assignment, L15440–L15440)
  - Signature: `seen_paths`
- **MisoraApp.on_replace_all.candidate_files** (assignment, L15441–L15441)
  - Signature: `candidate_files`
- **MisoraApp.on_replace_all.root_p** (assignment, L15443–L15443)
  - Signature: `root_p`
- **MisoraApp.on_replace_all.norm_fp** (assignment, L15445–L15445)
  - Signature: `norm_fp`
- **MisoraApp.on_replace_all.fp** (assignment, L15453–L15453)
  - Signature: `fp`
- **MisoraApp.on_replace_all.norm_fp** (assignment, L15454–L15454)
  - Signature: `norm_fp`
- **MisoraApp.on_replace_all.fp** (assignment, L15460–L15460)
  - Signature: `fp`
- **MisoraApp.on_replace_all.norm_fp** (assignment, L15461–L15461)
  - Signature: `norm_fp`
- **MisoraApp.on_replace_all.active_k** (assignment, L15466–L15466)
  - Signature: `active_k`
- **MisoraApp.on_replace_all.matching_files** (assignment, L15467–L15467)
  - Signature: `matching_files`
- **MisoraApp.on_replace_all.total_matches** (assignment, L15468–L15468)
  - Signature: `total_matches`
- **MisoraApp.on_replace_all.scan_errors** (assignment, L15469–L15469)
  - Signature: `scan_errors`
- **MisoraApp.on_replace_all.bundle_env** (assignment, L15474–L15474)
  - Signature: `bundle_env`
- **MisoraApp.on_replace_all.open_k** (assignment, L15477–L15477)
  - Signature: `open_k`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15478–L15478)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.entry** (assignment, L15480–L15480)
  - Signature: `entry`
- **MisoraApp.on_replace_all.old_doc** (assignment, L15481–L15481)
  - Signature: `old_doc`
- **MisoraApp.on_replace_all.old_locked_uids** (assignment, L15482–L15482)
  - Signature: `old_locked_uids`
- **MisoraApp.on_replace_all.is_entry_dirty** (assignment, L15483–L15485)
  - Signature: `is_entry_dirty`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15499–L15499)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.old_boxes** (assignment, L15501–L15501)
  - Signature: `old_boxes`
- **MisoraApp.on_replace_all.disk_boxes** (assignment, L15502–L15502)
  - Signature: `disk_boxes`
- **MisoraApp.on_replace_all.ouid** (assignment, L15505–L15505)
  - Signature: `ouid`
- **MisoraApp.on_replace_all.duid** (assignment, L15510–L15510)
  - Signature: `duid`
- **MisoraApp.on_replace_all.locked_uids** (assignment, L15514–L15514)
  - Signature: `locked_uids`
- **MisoraApp.on_replace_all.c** (assignment, L15516–L15516)
  - Signature: `c`
- **MisoraApp.on_replace_all.b_uid** (assignment, L15518–L15518)
  - Signature: `b_uid`
- **MisoraApp.on_replace_all.c** (assignment, L15521–L15521)
  - Signature: `c`
- **MisoraApp.on_replace_all.total_matches** (assignment, L15524–L15524)
  - Signature: `total_matches`
- **MisoraApp.on_replace_all.decoded** (assignment, L15529–L15529)
  - Signature: `decoded`
- **MisoraApp.on_replace_all.c** (assignment, L15530–L15530)
  - Signature: `c`
- **MisoraApp.on_replace_all.total_matches** (assignment, L15533–L15533)
  - Signature: `total_matches`
- **MisoraApp.on_replace_all.no_match_msg** (assignment, L15540–L15540)
  - Signature: `no_match_msg`
- **MisoraApp.on_replace_all.err_lines** (assignment, L15542–L15542)
  - Signature: `err_lines`
- **MisoraApp.on_replace_all.err_lines** (assignment, L15544–L15544)
  - Signature: `err_lines`
- **MisoraApp.on_replace_all.no_match_msg** (assignment, L15545–L15545)
  - Signature: `no_match_msg`
- **MisoraApp.on_replace_all.dirty_open** (assignment, L15553–L15553)
  - Signature: `dirty_open`
- **MisoraApp.on_replace_all.open_k** (assignment, L15555–L15555)
  - Signature: `open_k`
- **MisoraApp.on_replace_all.is_active_dirty** (assignment, L15557–L15557)
  - Signature: `is_active_dirty`
- **MisoraApp.on_replace_all.dirty_list** (assignment, L15562–L15562)
  - Signature: `dirty_list`
- **MisoraApp.on_replace_all.ans** (assignment, L15563–L15570)
  - Signature: `ans`
- **MisoraApp.on_replace_all.confirm_msg** (assignment, L15575–L15580)
  - Signature: `confirm_msg`
- **MisoraApp.on_replace_all.err_lines** (assignment, L15582–L15582)
  - Signature: `err_lines`
- **MisoraApp.on_replace_all.err_lines** (assignment, L15584–L15584)
  - Signature: `err_lines`
- **MisoraApp.on_replace_all.confirm_msg** (assignment, L15585–L15588)
  - Signature: `confirm_msg`
- **MisoraApp.on_replace_all.confirm_msg** (assignment, L15589–L15589)
  - Signature: `confirm_msg`
- **MisoraApp.on_replace_all.ans** (assignment, L15590–L15595)
  - Signature: `ans`
- **MisoraApp.on_replace_all.replaced_files_count** (assignment, L15599–L15599)
  - Signature: `replaced_files_count`
- **MisoraApp.on_replace_all.per_file_deltas** (assignment, L15600–L15600)
  - Signature: `per_file_deltas`
- **MisoraApp.on_replace_all.replace_errors** (assignment, L15601–L15601)
  - Signature: `replace_errors`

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
- Previous: `MisoraApp.on_replace_next.matched_k` (L15223–L15223)
- Next: `MisoraApp._restore_bundle_atomic` (L16007–L16036)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 15209–15232
```text
            matches = matcher(cur_tx)
            if matches:
                new_tx, _ = self._apply_compiled_replacement(
                    cur_tx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=1
                )
                self.undo_journal.record(
                    PlainTextDelta(
                        file_path=str(self.current_file_path),
                        old_content=cur_tx,
                        new_content=new_tx,
                    ),
                    label=f"Replace in {self.current_file_path.name}"
                )
                self._plain_text_content = new_tx
                matched_k = self._find_open_doc_key(self.current_file_path)
                if matched_k and matched_k in self.open_documents:
                    self.open_documents[matched_k]["plain_text"] = new_tx
                self._mark_document_dirty(self.current_file_path)
                self._dirty_state_changed()
                self._update_views()
                self.lbl_status.config(text=f"Replaced 1 occurrence in {self.current_file_path.name}")
            else:
                messagebox.showinfo("Replace", f"'{find_text}' not found in current file.")

```
### After — source lines 16007–16030
```text
    @staticmethod
    def _restore_bundle_atomic(src_bak_path: Union[str, Path], dst_path: Path) -> None:
        """Atomically restore a binary bundle file from a backup snapshot (S9b)."""
        src_p = Path(src_bak_path)
        if not src_p.is_file():
            raise FileNotFoundError(f"Bundle backup file not found: {src_p}")
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = dst_path.with_name(f"{dst_path.name}.{os.getpid()}_{time.time_ns()}.tmp")
        shutil.copy2(src_p, tmp_path)
        retries = 5
        for attempt in range(retries):
            try:
                os.replace(tmp_path, dst_path)
                break
            except PermissionError:
                if attempt == retries - 1:
                    if tmp_path.exists():
                        try:
                            tmp_path.unlink()
                        except Exception:
                            pass
                    raise
                time.sleep(0.05 * (attempt + 1))
            except Exception:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
