# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `3` — original lines `1002:1` to `1496:3`
- Original byte range: `[ 44010, 65810 )`
- Exact source file: `misora_part_003_L1002-L1496.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `function_statement`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5395` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.__init__`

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
### `MisoraApp.__init__` (function, L733–L1142)
```text
    def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):
        super().__init__()
        self._startup_init_complete: bool = False
        self._caller_withdrew: bool = False
        self._splash: Optional[MisoraSplashScreen] = None

        self.title("Misora: Story Editor")
        self.geometry("1280x820")
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.__init__** (function, L733–L1142)
  - Signature: `def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):`
  - Calls: `MisoraApp.__init__._rpt`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`, `MisoraApp._build_menu`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._detect_environment`, `MisoraApp._init_drag_and_drop`, `MisoraApp._install_exception_hooks`, `MisoraApp._load_user_prefs`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_empty_state_visibility`, `MisoraApp.deiconify`, `MisoraApp.withdraw`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_about_dialog`, `_active_ngui_color`, `_active_ngui_grad_end`, `_all_script_block_ranges`, `_all_script_body_starts`, `_all_script_line_to_box`, `_all_script_lock_ranges`, `_all_script_render_images`, `_all_script_sel_ranges`, `_apply_styles`, `_apply_theme_and_fonts_live`, `_as_body_h`, `_as_body_w`, `_as_box0_card`, `_as_card_pool`, `_as_card_slot_h`, `_as_highlighted_idx`, `_as_pool_overscan`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_as_visible_cards`, `_bind_shortcuts`, `_bottom_tab`, `_box_clipboard`, `_box_clipboard_jp_keys`, `_build_main_panels`, `_build_menu`, `_build_search_bar`, `_build_side_drawer`, `_build_status_bar`, `_caller_withdrew`, `_card_widgets`, `_color_picker_win`, `_cont_header_spans`, `_cont_resize_job`, `_current_project_path`, `_datamine_confirm_skip`, `_default_status_text`, `_detect_environment`, `_dialogue_preview_images`, `_dnd_in_progress`, `_dock_collapsed`, `_drop_hwnd`, `_exit_in_progress`, `_file_group_lookup`, `_filtered_glossary_items`
- **MisoraApp.__init__.sw** (assignment, L1042–L1042)
  - Signature: `sw`
- **MisoraApp.__init__.sh** (assignment, L1043–L1043)
  - Signature: `sh`
- **MisoraApp.__init__.safe_geom** (assignment, L1044–L1046)
  - Signature: `safe_geom`
- **MisoraApp.__init__.splash_owns_reveal** (assignment, L1074–L1074)
  - Signature: `splash_owns_reveal`
- **MisoraApp.__init__._deferred_restore** (function, L1083–L1140)
  - Signature: `def _deferred_restore() -> None:`
  - Calls: `MisoraApp.__init__._rpt`
  - `self`/`cls` attributes referenced: `_clamp_window_to_work_area`, `_close_splash_safely`, `_process_opened_folder`, `_refresh_xuat_index_async`, `_rpt_done`, `_saved_active_file`, `_saved_opened_files`, `deiconify`, `logger`, `open_file`, `winfo_exists`, `xuat_index`
- **MisoraApp.__init__._deferred_restore.init_p** (assignment, L1093–L1093)
  - Signature: `init_p`
- **MisoraApp.__init__._deferred_restore.restored_paths** (assignment, L1107–L1110)
  - Signature: `restored_paths`
- **MisoraApp.__init__._deferred_restore.total_fp** (assignment, L1111–L1111)
  - Signature: `total_fp`
- **MisoraApp.__init__._deferred_restore.act_exists** (assignment, L1122–L1122)
  - Signature: `act_exists`
- **MisoraApp._close_splash_safely** (function, L1144–L1151)
  - Signature: `def _close_splash_safely(self) -> None:`
  - Calls: `getattr`, `sp.close`
  - Called by: `MisoraApp._teardown_app_resources`
  - `self`/`cls` attributes referenced: `_splash`
- **MisoraApp._close_splash_safely.sp** (assignment, L1145–L1145)
  - Signature: `sp`
- **MisoraApp.withdraw** (function, L1153–L1157)
  - Signature: `def withdraw(self) -> None:  # type: ignore[override]`
  - Calls: `MisoraApp.withdraw`
  - Called by: `MisoraApp.__init__`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp.withdraw`
  - `self`/`cls` attributes referenced: `_caller_withdrew`
- **MisoraApp.deiconify** (function, L1159–L1161)
  - Signature: `def deiconify(self) -> None:  # type: ignore[override]`
  - Calls: `MisoraApp.deiconify`
  - Called by: `MisoraApp.__init__`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.deiconify`
  - `self`/`cls` attributes referenced: `_caller_withdrew`
- **MisoraApp._clamp_window_to_work_area** (function, L1163–L1191)
  - Signature: `def _clamp_window_to_work_area(self) -> None:`
  - Calls: `_parse_tk_geometry`, `getattr`, `hasattr`, `int`, `sanitize_window_geometry`, `self.geometry`, `self.logger.warning`, `self.state`, `self.update_idletasks`, `self.winfo_exists`, `self.winfo_screenheight`, `self.winfo_screenwidth`
  - `self`/`cls` attributes referenced: `_get_monitor_work_area`, `geometry`, `logger`, `state`, `update_idletasks`, `winfo_exists`, `winfo_screenheight`, `winfo_screenwidth`
- **MisoraApp._clamp_window_to_work_area.cur_geom** (assignment, L1175–L1175)
  - Signature: `cur_geom`
- **MisoraApp._clamp_window_to_work_area.parsed** (assignment, L1176–L1176)
  - Signature: `parsed`
- **MisoraApp._clamp_window_to_work_area.sw** (assignment, L1179–L1179)
  - Signature: `sw`
- **MisoraApp._clamp_window_to_work_area.sh** (assignment, L1180–L1180)
  - Signature: `sh`
- **MisoraApp._clamp_window_to_work_area.safe_geom** (assignment, L1181–L1183)
  - Signature: `safe_geom`
- **MisoraApp.get_icon** (function, L1193–L1195)
  - Signature: `def get_icon(self, name: str, size: Tuple[int, int] = (20, 20), dpi_aware: bool = False) -> Optional[tk.PhotoImage]:`
  - Calls: `MisoraApp.get_icon`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_status_bar`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp.get_icon`
- **MisoraApp.safe_clipboard_get** (function, L1197–L1207)
  - Signature: `def safe_clipboard_get(self) -> str:`
  - Calls: `range`, `self.clipboard_get`, `time.sleep`, `val.replace`, `val.replace.replace`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
  - `self`/`cls` attributes referenced: `clipboard_get`
- **MisoraApp.safe_clipboard_get.val** (assignment, L1201–L1201)
  - Signature: `val`
- **MisoraApp.safe_clipboard_set** (function, L1209–L1226)
  - Signature: `def safe_clipboard_set(self, text: str) -> bool:`
  - Calls: `getattr`, `range`, `self.clipboard_append`, `self.clipboard_clear`, `self.logger.warning`, `self.update_idletasks`, `time.sleep`
  - Called by: `MisoraApp._on_mtl_globe_open`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`
  - `self`/`cls` attributes referenced: `clipboard_append`, `clipboard_clear`, `logger`, `update_idletasks`
- **MisoraApp.safe_clipboard_set.last_exc** (assignment, L1211–L1211)
  - Signature: `last_exc`
- **MisoraApp.safe_clipboard_set.last_exc** (assignment, L1219–L1219)
  - Signature: `last_exc`
- **MisoraApp.safe_clipboard_set.last_exc** (assignment, L1222–L1222)
  - Signature: `last_exc`
- **MisoraApp._install_exception_hooks** (function, L1231–L1246)
  - Signature: `def _install_exception_hooks(self) -> None:`
  - Calls: `weakref.ref`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_installed_excepthook`, `_prev_excepthook`
- **MisoraApp._install_exception_hooks.app_ref** (assignment, L1233–L1233)
  - Signature: `app_ref`
- **MisoraApp._install_exception_hooks._sys_excepthook** (function, L1235–L1243)
  - Signature: `def _sys_excepthook(exc_type, exc_value, exc_tb):`
  - Calls: `app.logger.exception`, `app_ref`, `hasattr`, `issubclass`, `sys.__excepthook__`
- **MisoraApp._install_exception_hooks._sys_excepthook.app** (assignment, L1239–L1239)
  - Signature: `app`
- **MisoraApp.report_callback_exception** (function, L1248–L1255)
  - Signature: `def report_callback_exception(self, exc, val, tb) -> None:  # type: ignore[override]`
  - Calls: `MisoraApp.set_status`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `logger`, `set_status`, `show_toast`
- **MisoraApp.report_callback_exception.err_msg** (assignment, L1251–L1251)
  - Signature: `err_msg`
- **MisoraApp._on_app_exit** (function, L1257–L1324)
  - Signature: `def _on_app_exit(self) -> None:`
  - Calls: `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._flush_active_widget`, `MisoraApp._save_document_entry`, `MisoraApp._save_user_prefs`, `MisoraApp.destroy`, `MisoraApp.set_status`
  - `self`/`cls` attributes referenced: `_cleanup_drag_and_drop`, `_exit_in_progress`, `_flush_active_widget`, `_save_document_entry`, `_save_user_prefs`, `after_cancel`, `current_file_path`, `destroy`, `is_dirty`, `lbl_status`, `logger`, `open_documents`, `set_status`, `tk`, `winfo_exists`
- **MisoraApp._on_app_exit.completed_destroy** (assignment, L1266–L1266)
  - Signature: `completed_destroy`
- **MisoraApp._on_app_exit.dirty_paths** (assignment, L1273–L1276)
  - Signature: `dirty_paths`
- **MisoraApp._on_app_exit.cur_p** (assignment, L1278–L1278)
  - Signature: `cur_p`
- **MisoraApp._on_app_exit.ans** (assignment, L1283–L1287)
  - Signature: `ans`
- **MisoraApp._on_app_exit.completed_destroy** (assignment, L1320–L1320)
  - Signature: `completed_destroy`
- **MisoraApp._TK_VAR_ATTRS** (assignment, L1326–L1337)
  - Signature: `_TK_VAR_ATTRS`
- **MisoraApp._teardown_app_resources** (function, L1339–L1495)
  - Signature: `def _teardown_app_resources(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._close_splash_safely`, `MisoraApp.destroy`
  - Called by: `MisoraApp._on_root_destroy`, `MisoraApp.destroy`
  - `self`/`cls` attributes referenced: `_TK_VAR_ATTRS`, `__dict__`, `_cancel_mtl_all_batch`, `_cleanup_drag_and_drop`, `_close_speaker_autocomplete`, `_close_splash_safely`, `_destroyed`, `_progress_mgr`, `_search_cancel_event`, `_teardown_done`, `_toast_active`, `_toast_queue`, `_toast_widget`, `_xuat_index_cancel`, `_xuat_index_thread`, `after_cancel`, `search_cancel_flag`, `tk`, `winfo_children`
- **MisoraApp._teardown_app_resources.prev** (assignment, L1353–L1353)
  - Signature: `prev`
- **MisoraApp._teardown_app_resources.installed** (assignment, L1354–L1354)
  - Signature: `installed`
- **MisoraApp._teardown_app_resources.job_id** (assignment, L1393–L1393)
  - Signature: `job_id`
- **MisoraApp._teardown_app_resources._tk_or_img_types** (assignment, L1440–L1444)
  - Signature: `_tk_or_img_types`
- **MisoraApp._teardown_app_resources.sig** (assignment, L1450–L1450)
  - Signature: `sig`
- **MisoraApp._teardown_app_resources.c** (assignment, L1488–L1488)
  - Signature: `c`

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
- Previous: `MisoraApp.__init__.enabled` (L978–L978)
- Next: `MisoraApp._on_root_destroy` (L1497–L1499)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 978–1001
```text
            enabled = True if cat == ALWAYS_ON_CATEGORY else bool(saved_cats.get(cat, True))
            self.var_log_categories[cat] = tk.BooleanVar(master=self, value=enabled)

        # Background search worker & highlighting state
        self.search_engine = ProjectSearchEngine()
        self.sync_manager = XUnitySyncManager()
        self.search_queue: queue.Queue = queue.Queue(maxsize=2048)
        self._search_cancel_event: threading.Event = threading.Event()
        self.search_cancel_flag: bool = False
        self._is_searching: bool = False
        self._search_poll_job: Optional[str] = None
        self.active_search_results: List[SearchResult] = []
        self.active_search_options: Optional[SearchOptions] = None
        self.search_file_groups: List[Dict[str, Any]] = []
        self._file_group_lookup: Dict[str, Dict[str, Any]] = {}
        self._result_line_map: Dict[int, Tuple[str, Any]] = {}
        self._result_idx_to_line: Dict[int, int] = {}
        self._selected_result_idx: Optional[int] = None

        # Background MTL worker queue and request sequencing (Rule 15 / BUG-27)
        self._mtl_queue: queue.Queue = queue.Queue()
        self._mtl_request_seq: int = 0
        self._mtl_pending: int = 0
        self._latest_applied_mtl_seq: Dict[Any, int] = {}
```
### After — source lines 1497–1520
```text
    def _on_root_destroy(self, event: tk.Event) -> None:
        if event.widget is self:
            self._teardown_app_resources()

    def destroy(self) -> None:
        self._teardown_app_resources()

        # S8b-2: Dispose all open document environments and prune icon cache
        try:
            for entry in list(getattr(self, "open_documents", {}).values()):
                if isinstance(entry, dict) and entry.get("env"):
                    dispose_unity_env(entry["env"])
            if getattr(self, "current_unity_env", None):
                dispose_unity_env(self.current_unity_env)
                self.current_unity_env = None
            prune_icon_cache(self)
            prune_preview_cache(self)
            if hasattr(self, "_all_script_render_images"):
                self._all_script_render_images.clear()
            if hasattr(self, "_dialogue_preview_images"):
                self._dialogue_preview_images.clear()
            if hasattr(self, "_clear_card_registry"):
                self._clear_card_registry()
            if hasattr(self, "_as_card_pool"):
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
