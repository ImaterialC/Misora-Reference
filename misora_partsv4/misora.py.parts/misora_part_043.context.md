# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `43` — original lines `20490:1` to `21004:3`
- Original byte range: `[ 979318, 1000684 )`
- Exact source file: `misora_part_043_L20490-L21004.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6689` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_about`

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
### `MisoraApp.on_about` (function, L20490–L20599)
```text
    def on_about(self) -> None:
        """Show modal About dialog with Support Me launcher (U05, Rule 3)."""
        existing = getattr(self, "_about_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_set()
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_about** (function, L20490–L20599)
  - Signature: `def on_about(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `_about_dialog`, `theme`, `winfo_height`, `winfo_rootx`, `winfo_rooty`, `winfo_width`
- **MisoraApp.on_about.existing** (assignment, L20492–L20492)
  - Signature: `existing`
- **MisoraApp.on_about.t** (assignment, L20502–L20502)
  - Signature: `t`
- **MisoraApp.on_about.fg_panel** (assignment, L20503–L20503)
  - Signature: `fg_panel`
- **MisoraApp.on_about.fg_muted** (assignment, L20504–L20504)
  - Signature: `fg_muted`
- **MisoraApp.on_about.dlg** (assignment, L20506–L20506)
  - Signature: `dlg`
- **MisoraApp.on_about.body** (assignment, L20514–L20514)
  - Signature: `body`
- **MisoraApp.on_about._close_about** (function, L20555–L20563)
  - Signature: `def _close_about(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
  - Called by: `MisoraApp.on_about._launch_support`
  - `self`/`cls` attributes referenced: `_about_dialog`
- **MisoraApp.on_about._launch_support** (function, L20565–L20567)
  - Signature: `def _launch_support() -> None:`
  - Calls: `MisoraApp.on_about._close_about`
  - `self`/`cls` attributes referenced: `on_support_me`
- **MisoraApp.on_about.btn_row** (assignment, L20569–L20569)
  - Signature: `btn_row`
- **MisoraApp.on_about.px** (assignment, L20591–L20591)
  - Signature: `px`
- **MisoraApp.on_about.py** (assignment, L20592–L20592)
  - Signature: `py`
- **MisoraApp.on_support_me** (function, L20601–L20612)
  - Signature: `def on_support_me(self) -> None:`
  - Calls: `SupportMeDialog`, `existing.focus_set`, `existing.lift`, `existing.winfo_exists`, `getattr`
  - `self`/`cls` attributes referenced: `_support_me_dialog`
- **MisoraApp.on_support_me.existing** (assignment, L20603–L20603)
  - Signature: `existing`
- **ImportFromXUATDialog** (class, L20627–L22017)
  - Signature: `class ImportFromXUATDialog`
- **ImportFromXUATDialog.__init__** (function, L20635–L20682)
  - Signature: `def __init__(self, parent: "MisoraApp", xuat_index: XuatIndex):`
  - Calls: `ImportFromXUATDialog._build_ui`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._refresh_archive_optout_warning`
  - `self`/`cls` attributes referenced: `_active_filter`, `_actor_rows`, `_build_ui`, `_bulk_updating_group`, `_canvas_win_id`, `_filter_buttons`, `_focused_box_widget`, `_group_select_buttons`, `_group_select_icons`, `_group_select_states`, `_lbl_empty_state`, `_metadata_rows`, `_on_close`, `_populate_rows`, `_refresh_archive_optout_warning`, `_reload_in_progress`, `_rows`, `_target_box_uids`, `_target_doc_ref`, `_target_doc_revision`, `_target_file_path`, `_target_meta_snapshot`, `app`, `bind`, `configure`, `geometry`, `minsize`, `protocol`, `title`, `transient`, `var_archive_xuat`, `var_auto_word_wrap`, `xuat_index`
- **ImportFromXUATDialog.__init__.t** (assignment, L20669–L20669)
  - Signature: `t`
- **ImportFromXUATDialog._build_ui** (function, L20684–L20823)
  - Signature: `def _build_ui(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `ImportFromXUATDialog.__init__`
  - `self`/`cls` attributes referenced: `_canvas_win_id`, `_filter_buttons`, `_on_apply_import`, `_on_canvas_configure`, `_on_close`, `_on_outer_mousewheel`, `_on_reload_index`, `_on_rows_configure`, `app`, `btn_apply`, `btn_cancel`, `btn_reload_xuat`, `cb_archive_xuat`, `cb_auto_word_wrap`, `lbl_archive_optout_warning`, `lbl_summary`, `list_canvas`, `outer_vsb`, `rows_frame`, `var_archive_xuat`, `var_auto_word_wrap`
- **ImportFromXUATDialog._build_ui.t** (assignment, L20685–L20685)
  - Signature: `t`
- **ImportFromXUATDialog._build_ui.fg_panel** (assignment, L20686–L20686)
  - Signature: `fg_panel`
- **ImportFromXUATDialog._build_ui.top** (assignment, L20688–L20688)
  - Signature: `top`
- **ImportFromXUATDialog._build_ui.title_row** (assignment, L20691–L20691)
  - Signature: `title_row`
- **ImportFromXUATDialog._build_ui.ctrl_row** (assignment, L20721–L20721)
  - Signature: `ctrl_row`
- **ImportFromXUATDialog._build_ui.filter_tips** (assignment, L20724–L20729)
  - Signature: `filter_tips`
- **ImportFromXUATDialog._build_ui.btn** (assignment, L20736–L20741)
  - Signature: `btn`
- **ImportFromXUATDialog._build_ui.opts_row** (assignment, L20759–L20759)
  - Signature: `opts_row`
- **ImportFromXUATDialog._build_ui.list_wrap** (assignment, L20794–L20794)
  - Signature: `list_wrap`
- **ImportFromXUATDialog._build_ui.btn_bar** (assignment, L20813–L20813)
  - Signature: `btn_bar`
- **ImportFromXUATDialog._refresh_archive_optout_warning** (function, L20825–L20833)
  - Signature: `def _refresh_archive_optout_warning(self) -> None:`
  - Calls: `bool`, `self.lbl_archive_optout_warning.pack`, `self.lbl_archive_optout_warning.pack_forget`, `self.lbl_archive_optout_warning.winfo_manager`, `self.var_archive_xuat.get`, `self.winfo_exists`
  - Called by: `ImportFromXUATDialog.__init__`
  - `self`/`cls` attributes referenced: `lbl_archive_optout_warning`, `var_archive_xuat`, `winfo_exists`
- **ImportFromXUATDialog._on_rows_configure** (function, L20835–L20837)
  - Signature: `def _on_rows_configure(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `self.list_canvas.bbox`, `self.list_canvas.configure`, `self.list_canvas.winfo_exists`
  - Called by: `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._set_filter`
  - `self`/`cls` attributes referenced: `list_canvas`
- **ImportFromXUATDialog._on_canvas_configure** (function, L20839–L20841)
  - Signature: `def _on_canvas_configure(self, event: tk.Event) -> None:`
  - Calls: `self.list_canvas.itemconfig`, `self.list_canvas.winfo_exists`
  - `self`/`cls` attributes referenced: `_canvas_win_id`, `list_canvas`
- **ImportFromXUATDialog._on_outer_mousewheel** (function, L20843–L20846)
  - Signature: `def _on_outer_mousewheel(self, event: tk.Event) -> str:`
  - Calls: `getattr`, `int`, `self.list_canvas.winfo_exists`, `self.list_canvas.yview_scroll`
  - `self`/`cls` attributes referenced: `list_canvas`
- **ImportFromXUATDialog._on_reload_index** (function, L20848–L20874)
  - Signature: `def _on_reload_index(self) -> None:`
  - Calls: `self.app._refresh_xuat_index_async`, `self.btn_apply.config`, `self.btn_apply.winfo_exists`, `self.btn_reload_xuat.config`, `self.btn_reload_xuat.winfo_exists`, `self.lbl_summary.config`, `self.lbl_summary.winfo_exists`
  - `self`/`cls` attributes referenced: `_reload_in_progress`, `app`, `btn_apply`, `btn_reload_xuat`, `lbl_summary`
- **ImportFromXUATDialog._on_reload_index._on_done** (function, L20859–L20872)
  - Signature: `def _on_done(new_idx: Optional[XuatIndex], err: Optional[str]) -> None:`
  - Calls: `self._populate_rows`, `self.btn_apply.config`, `self.btn_apply.winfo_exists`, `self.btn_reload_xuat.config`, `self.btn_reload_xuat.winfo_exists`, `self.lbl_summary.config`, `self.winfo_exists`
  - `self`/`cls` attributes referenced: `_populate_rows`, `_reload_in_progress`, `btn_apply`, `btn_reload_xuat`, `lbl_summary`, `winfo_exists`, `xuat_index`
- **ImportFromXUATDialog._get_immutable_jp_key** (function, L20876–L20886)
  - Signature: `def _get_immutable_jp_key(self, box_idx: int, box: Box) -> str:`
  - Calls: `_get_box_uid`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`
  - `self`/`cls` attributes referenced: `app`
- **ImportFromXUATDialog._get_immutable_jp_key.b_uid** (assignment, L20878–L20878)
  - Signature: `b_uid`
- **ImportFromXUATDialog._get_immutable_jp_key.orig_map** (assignment, L20879–L20879)
  - Signature: `orig_map`
- **ImportFromXUATDialog._get_immutable_jp_key.jp** (assignment, L20883–L20883)
  - Signature: `jp`
- **ImportFromXUATDialog._norm_file_str** (function, L20888–L20895)
  - Signature: `@staticmethod      def _norm_file_str(fp: Optional[Union[str, Path]]) -> str:`
  - Calls: `Path`, `Path.resolve`, `os.path.normcase`, `os.path.normpath`, `str`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`
- **ImportFromXUATDialog._get_current_doc_revision** (function, L20897–L20902)
  - Signature: `def _get_current_doc_revision(self) -> int:`
  - Calls: `getattr`, `int`, `self.app.undo_journal._get_state`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._validate_document_identity`
  - `self`/`cls` attributes referenced: `app`
- **ImportFromXUATDialog._get_current_doc_revision.state** (assignment, L20899–L20899)
  - Signature: `state`
- **ImportFromXUATDialog._capture_doc_identity** (function, L20904–L20915)
  - Signature: `def _capture_doc_identity(self, doc: Any) -> None:`
  - Calls: `ImportFromXUATDialog._get_current_doc_revision`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._norm_file_str`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - Called by: `ImportFromXUATDialog._populate_rows`
  - `self`/`cls` attributes referenced: `_get_current_doc_revision`, `_get_immutable_jp_key`, `_norm_file_str`, `_target_box_uids`, `_target_doc_ref`, `_target_doc_revision`, `_target_file_path`, `_target_meta_snapshot`, `app`
- **ImportFromXUATDialog._validate_document_identity** (function, L20917–L20934)
  - Signature: `def _validate_document_identity(self) -> bool:`
  - Calls: `ImportFromXUATDialog._get_current_doc_revision`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._norm_file_str`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - Called by: `ImportFromXUATDialog._on_apply_import`
  - `self`/`cls` attributes referenced: `_get_current_doc_revision`, `_get_immutable_jp_key`, `_norm_file_str`, `_target_box_uids`, `_target_doc_ref`, `_target_doc_revision`, `_target_file_path`, `_target_meta_snapshot`, `app`
- **ImportFromXUATDialog._validate_document_identity.doc** (assignment, L20918–L20918)
  - Signature: `doc`
- **ImportFromXUATDialog._validate_document_identity.cur_boxes** (assignment, L20925–L20928)
  - Signature: `cur_boxes`
- **ImportFromXUATDialog._validate_document_identity.cur_meta** (assignment, L20931–L20931)
  - Signature: `cur_meta`
- **ImportFromXUATDialog._bind_mousewheel_recursive** (function, L20936–L20946)
  - Signature: `def _bind_mousewheel_recursive(self, widget: tk.Misc) -> None:`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`
  - Called by: `ImportFromXUATDialog._bind_mousewheel_recursive`, `ImportFromXUATDialog._build_section_header`, `ImportFromXUATDialog._create_paired_box_row`, `ImportFromXUATDialog._make_tristate_group_header`
  - `self`/`cls` attributes referenced: `_bind_mousewheel_recursive`, `_on_outer_mousewheel`
- **ImportFromXUATDialog._build_section_header** (function, L20948–L20960)
  - Signature: `def _build_section_header(self, title: str, t: dict) -> tk.Frame:`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`, `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `_bind_mousewheel_recursive`, `rows_frame`
- **ImportFromXUATDialog._build_section_header.hdr** (assignment, L20949–L20949)
  - Signature: `hdr`
- **ImportFromXUATDialog._get_group_rows** (function, L20962–L20969)
  - Signature: `def _get_group_rows(self, group_key: str) -> List[Dict[str, Any]]:`
  - Called by: `ImportFromXUATDialog._on_group_select_all`, `ImportFromXUATDialog._update_group_header_state`
  - `self`/`cls` attributes referenced: `_actor_rows`, `_metadata_rows`, `_rows`
- **ImportFromXUATDialog._make_tristate_group_header** (function, L20971–L21003)
  - Signature: `def _make_tristate_group_header(self, title: str, group_key: str, t: dict) -> tk.Frame:`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`, `_ReplaceRowProxy.pack`
  - Called by: `ImportFromXUATDialog._populate_rows`
  - `self`/`cls` attributes referenced: `_bind_mousewheel_recursive`, `_group_select_buttons`, `_group_select_icons`, `_group_select_states`, `rows_frame`
- **ImportFromXUATDialog._make_tristate_group_header.hdr** (assignment, L20973–L20973)
  - Signature: `hdr`
- **ImportFromXUATDialog._make_tristate_group_header.none_ico** (assignment, L20984–L20984)
  - Signature: `none_ico`
- **ImportFromXUATDialog._make_tristate_group_header.btn_group_sel** (assignment, L20985–L20993)
  - Signature: `btn_group_sel`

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
- Previous: `MisoraApp.on_register_unity3d_association.ans` (L20462–L20465)
- Next: `ImportFromXUATDialog._on_group_select_all` (L21005–L21022)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 20466–20489
```text
            if not ans:
                return

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d") as k1:
                winreg.SetValueEx(k1, "", 0, winreg.REG_SZ, "Misora.Unity3dBundle")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle") as k2:
                winreg.SetValueEx(k2, "", 0, winreg.REG_SZ, "Unity3D Story Bundle (Misora)")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open\command") as k3:
                winreg.SetValueEx(k3, "", 0, winreg.REG_SZ, cmd_str)

            try:
                ctypes.windll.shell32.SHChangeNotify(0x08000000, 0, 0, 0)
            except Exception:
                pass

            self.logger.info("Config", "Registered .unity3d file association for HKCU")
            self.show_toast("✓ Registered .unity3d file association")
            messagebox.showinfo("Success", ".unity3d story bundles are now associated with Misora!")
        except Exception as exc:
            self.logger.exception("Failed to register .unity3d association:", exc)
            messagebox.showerror("Registration Failed", f"Could not write registry keys:\n{exc}")

```
### After — source lines 21005–21028
```text
    def _on_group_select_all(self, group_key: str) -> None:
        """Toggle all eligible unlocked/matched rows in a group in O(1) header update (Q-07)."""
        current_state = self._group_select_states.get(group_key, "none")
        rows = self._get_group_rows(group_key)
        # "partial" or "all" -> deselect all (var_skip=True); "none" -> select all (var_skip=False)
        target_skip = current_state != "none"

        self._bulk_updating_group = True
        try:
            for row_dict in rows:
                if row_dict.get("is_locked", False):
                    continue
                if not row_dict.get("candidates"):
                    continue
                row_dict["var_skip"].set(target_skip)
        finally:
            self._bulk_updating_group = False
        self._update_group_header_state(group_key)

    def _update_group_header_state(self, group_key: str) -> None:
        """Recompute tri-state indicator ('none' / 'partial' / 'all') for a group header (Q-07 / Q-15)."""
        rows = self._get_group_rows(group_key)
        eligible = [r for r in rows if not r.get("is_locked", False) and r.get("candidates")]
        btn = self._group_select_buttons.get(group_key)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
