# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `2` — original lines `642:1` to `1303:3`
- Original byte range: `[ 25905, 57738 )`
- Exact source file: `misora_part_002_L642-L1303.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `top_level`; cut after: `class_member`
- Standalone syntax check: `valid_python_unit`
- Approx. tokens: `8795` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `_AllScriptBox0Card`

## Enclosing declaration headers
### `_AllScriptBox0Card` (class, L642–L702)
```text
class _AllScriptBox0Card(tk.Frame):
    """Full-width, auto-wrapped Box 0 Story Metadata & Synopsis block for All Script (U-17, U-18)."""

    def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:
        super().__init__(master, bd=0, highlightthickness=1, takefocus=0)
        self.app = app
        self.bound_box_idx: int = -1
        self.win_id: Optional[int] = None
```
- Constructor signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
- Attributes seen in constructor: `app`, `bound_box_idx`, `hdr`, `lbl_badge`, `lbl_lock_pad`, `lbl_meta`, `lbl_sel`, `lbl_title_tag`, `sel_slot`, `txt_summary`, `win_id`

## Symbols overlapping this part
- **_AllScriptBox0Card** (class, L642–L702)
  - Signature: `class _AllScriptBox0Card`
- **_AllScriptBox0Card.__init__** (function, L645–L702)
  - Signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
  - Calls: `self.app._install_shortcuts_bindtag`, `self.hdr.pack`, `self.lbl_badge.pack`, `self.lbl_lock_pad.pack`, `self.lbl_meta.pack`, `self.lbl_sel.bind`, `self.lbl_sel.pack`, `self.lbl_title_tag.pack`, `self.sel_slot.pack`, `self.sel_slot.pack_propagate`, `self.txt_summary.pack`, `super`, `super.__init__`, `tk.Frame`, `tk.Label`, `tk.Text`, `w.bind`
  - `self`/`cls` attributes referenced: `app`, `bound_box_idx`, `hdr`, `lbl_badge`, `lbl_lock_pad`, `lbl_meta`, `lbl_sel`, `lbl_title_tag`, `sel_slot`, `txt_summary`, `win_id`
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.__init__** (function, L711–L1120)
  - Signature: `def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):`
  - Calls: `MisoraApp.__init__._rpt`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`, `MisoraApp._build_menu`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._detect_environment`, `MisoraApp._init_drag_and_drop`, `MisoraApp._install_exception_hooks`, `MisoraApp._load_user_prefs`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_empty_state_visibility`, `MisoraApp.deiconify`, `MisoraApp.withdraw`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_about_dialog`, `_active_ngui_color`, `_active_ngui_grad_end`, `_all_script_block_ranges`, `_all_script_body_starts`, `_all_script_line_to_box`, `_all_script_lock_ranges`, `_all_script_render_images`, `_all_script_sel_ranges`, `_apply_styles`, `_apply_theme_and_fonts_live`, `_as_body_h`, `_as_body_w`, `_as_box0_card`, `_as_card_pool`, `_as_card_slot_h`, `_as_highlighted_idx`, `_as_pool_overscan`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_as_visible_cards`, `_bind_shortcuts`, `_bottom_tab`, `_box_clipboard`, `_box_clipboard_jp_keys`, `_build_main_panels`, `_build_menu`, `_build_search_bar`, `_build_side_drawer`, `_build_status_bar`, `_caller_withdrew`, `_card_widgets`, `_color_picker_win`, `_cont_header_spans`, `_cont_resize_job`, `_current_project_path`, `_datamine_confirm_skip`, `_default_status_text`, `_detect_environment`, `_dialogue_preview_images`, `_dnd_in_progress`, `_dock_collapsed`, `_drop_hwnd`, `_exit_in_progress`, `_file_group_lookup`, `_filtered_glossary_items`
- **MisoraApp.__init__.splash** (assignment, L723–L723)
  - Signature: `splash`
- **MisoraApp.__init__.splash** (assignment, L726–L726)
  - Signature: `splash`
- **MisoraApp.__init__.splash** (assignment, L730–L730)
  - Signature: `splash`
- **MisoraApp.__init__._rpt** (function, L733–L745)
  - Signature: `def _rpt(val: float, msg: str = ""):`
  - Calls: `_progress_callback`, `getattr`, `sp.process_events`, `sp.set_progress`
  - Called by: `MisoraApp.__init__`, `MisoraApp.__init__._deferred_restore`
- **MisoraApp.__init__._rpt.sp** (assignment, L734–L734)
  - Signature: `sp`
- **MisoraApp.__init__.dbg_cfg** (assignment, L784–L784)
  - Signature: `dbg_cfg`
- **MisoraApp.__init__.enabled** (assignment, L916–L916)
  - Signature: `enabled`
- **MisoraApp.__init__.saved_cats** (assignment, L954–L954)
  - Signature: `saved_cats`
- **MisoraApp.__init__.enabled** (assignment, L956–L956)
  - Signature: `enabled`
- **MisoraApp.__init__.sw** (assignment, L1020–L1020)
  - Signature: `sw`
- **MisoraApp.__init__.sh** (assignment, L1021–L1021)
  - Signature: `sh`
- **MisoraApp.__init__.safe_geom** (assignment, L1022–L1024)
  - Signature: `safe_geom`
- **MisoraApp.__init__.splash_owns_reveal** (assignment, L1052–L1052)
  - Signature: `splash_owns_reveal`
- **MisoraApp.__init__._deferred_restore** (function, L1061–L1118)
  - Signature: `def _deferred_restore() -> None:`
  - Calls: `MisoraApp.__init__._rpt`
  - `self`/`cls` attributes referenced: `_clamp_window_to_work_area`, `_close_splash_safely`, `_process_opened_folder`, `_refresh_xuat_index_async`, `_rpt_done`, `_saved_active_file`, `_saved_opened_files`, `deiconify`, `logger`, `open_file`, `winfo_exists`, `xuat_index`
- **MisoraApp.__init__._deferred_restore.init_p** (assignment, L1071–L1071)
  - Signature: `init_p`
- **MisoraApp.__init__._deferred_restore.restored_paths** (assignment, L1085–L1088)
  - Signature: `restored_paths`
- **MisoraApp.__init__._deferred_restore.total_fp** (assignment, L1089–L1089)
  - Signature: `total_fp`
- **MisoraApp.__init__._deferred_restore.act_exists** (assignment, L1100–L1100)
  - Signature: `act_exists`
- **MisoraApp._close_splash_safely** (function, L1122–L1129)
  - Signature: `def _close_splash_safely(self) -> None:`
  - Calls: `getattr`, `sp.close`
  - Called by: `MisoraApp._teardown_app_resources`
  - `self`/`cls` attributes referenced: `_splash`
- **MisoraApp._close_splash_safely.sp** (assignment, L1123–L1123)
  - Signature: `sp`
- **MisoraApp.withdraw** (function, L1131–L1135)
  - Signature: `def withdraw(self) -> None:  # type: ignore[override]`
  - Calls: `MisoraApp.withdraw`
  - Called by: `MisoraApp.__init__`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp.withdraw`
  - `self`/`cls` attributes referenced: `_caller_withdrew`
- **MisoraApp.deiconify** (function, L1137–L1139)
  - Signature: `def deiconify(self) -> None:  # type: ignore[override]`
  - Calls: `MisoraApp.deiconify`
  - Called by: `MisoraApp.__init__`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.deiconify`
  - `self`/`cls` attributes referenced: `_caller_withdrew`
- **MisoraApp._clamp_window_to_work_area** (function, L1141–L1169)
  - Signature: `def _clamp_window_to_work_area(self) -> None:`
  - Calls: `_parse_tk_geometry`, `getattr`, `hasattr`, `int`, `sanitize_window_geometry`, `self.geometry`, `self.logger.warning`, `self.state`, `self.update_idletasks`, `self.winfo_exists`, `self.winfo_screenheight`, `self.winfo_screenwidth`
  - `self`/`cls` attributes referenced: `_get_monitor_work_area`, `geometry`, `logger`, `state`, `update_idletasks`, `winfo_exists`, `winfo_screenheight`, `winfo_screenwidth`
- **MisoraApp._clamp_window_to_work_area.cur_geom** (assignment, L1153–L1153)
  - Signature: `cur_geom`
- **MisoraApp._clamp_window_to_work_area.parsed** (assignment, L1154–L1154)
  - Signature: `parsed`
- **MisoraApp._clamp_window_to_work_area.sw** (assignment, L1157–L1157)
  - Signature: `sw`
- **MisoraApp._clamp_window_to_work_area.sh** (assignment, L1158–L1158)
  - Signature: `sh`
- **MisoraApp._clamp_window_to_work_area.safe_geom** (assignment, L1159–L1161)
  - Signature: `safe_geom`
- **MisoraApp.get_icon** (function, L1171–L1173)
  - Signature: `def get_icon(self, name: str, size: Tuple[int, int] = (20, 20), dpi_aware: bool = False) -> Optional[tk.PhotoImage]:`
  - Calls: `MisoraApp.get_icon`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_status_bar`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp.get_icon`
- **MisoraApp.safe_clipboard_get** (function, L1175–L1185)
  - Signature: `def safe_clipboard_get(self) -> str:`
  - Calls: `range`, `self.clipboard_get`, `time.sleep`, `val.replace`, `val.replace.replace`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
  - `self`/`cls` attributes referenced: `clipboard_get`
- **MisoraApp.safe_clipboard_get.val** (assignment, L1179–L1179)
  - Signature: `val`
- **MisoraApp.safe_clipboard_set** (function, L1187–L1204)
  - Signature: `def safe_clipboard_set(self, text: str) -> bool:`
  - Calls: `getattr`, `range`, `self.clipboard_append`, `self.clipboard_clear`, `self.logger.warning`, `self.update_idletasks`, `time.sleep`
  - Called by: `MisoraApp._on_mtl_globe_open`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`
  - `self`/`cls` attributes referenced: `clipboard_append`, `clipboard_clear`, `logger`, `update_idletasks`
- **MisoraApp.safe_clipboard_set.last_exc** (assignment, L1189–L1189)
  - Signature: `last_exc`
- **MisoraApp.safe_clipboard_set.last_exc** (assignment, L1197–L1197)
  - Signature: `last_exc`
- **MisoraApp.safe_clipboard_set.last_exc** (assignment, L1200–L1200)
  - Signature: `last_exc`
- **MisoraApp._install_exception_hooks** (function, L1209–L1224)
  - Signature: `def _install_exception_hooks(self) -> None:`
  - Calls: `weakref.ref`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_installed_excepthook`, `_prev_excepthook`
- **MisoraApp._install_exception_hooks.app_ref** (assignment, L1211–L1211)
  - Signature: `app_ref`
- **MisoraApp._install_exception_hooks._sys_excepthook** (function, L1213–L1221)
  - Signature: `def _sys_excepthook(exc_type, exc_value, exc_tb):`
  - Calls: `app.logger.exception`, `app_ref`, `hasattr`, `issubclass`, `sys.__excepthook__`
- **MisoraApp._install_exception_hooks._sys_excepthook.app** (assignment, L1217–L1217)
  - Signature: `app`
- **MisoraApp.report_callback_exception** (function, L1226–L1233)
  - Signature: `def report_callback_exception(self, exc, val, tb) -> None:  # type: ignore[override]`
  - Calls: `MisoraApp.set_status`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `logger`, `set_status`, `show_toast`
- **MisoraApp.report_callback_exception.err_msg** (assignment, L1229–L1229)
  - Signature: `err_msg`
- **MisoraApp._on_app_exit** (function, L1235–L1302)
  - Signature: `def _on_app_exit(self) -> None:`
  - Calls: `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._flush_active_widget`, `MisoraApp._save_document_entry`, `MisoraApp._save_user_prefs`, `MisoraApp.destroy`, `MisoraApp.set_status`
  - `self`/`cls` attributes referenced: `_cleanup_drag_and_drop`, `_exit_in_progress`, `_flush_active_widget`, `_save_document_entry`, `_save_user_prefs`, `after_cancel`, `current_file_path`, `destroy`, `is_dirty`, `lbl_status`, `logger`, `open_documents`, `set_status`, `tk`, `winfo_exists`
- **MisoraApp._on_app_exit.completed_destroy** (assignment, L1244–L1244)
  - Signature: `completed_destroy`
- **MisoraApp._on_app_exit.dirty_paths** (assignment, L1251–L1254)
  - Signature: `dirty_paths`
- **MisoraApp._on_app_exit.cur_p** (assignment, L1256–L1256)
  - Signature: `cur_p`
- **MisoraApp._on_app_exit.ans** (assignment, L1261–L1265)
  - Signature: `ans`
- **MisoraApp._on_app_exit.completed_destroy** (assignment, L1298–L1298)
  - Signature: `completed_destroy`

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
- Previous: `_AllScriptPoolCard.__init__` (L553–L639)
- Next: `MisoraApp._TK_VAR_ATTRS` (L1304–L1315)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 618–641
```text
            w.bind("<Button-1>", lambda _e, c=self: self.app._on_as_card_click(c))
            w.bind("<Double-Button-1>", lambda _e, c=self: self.app._on_as_card_double_click(c))
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)
        for w in (self.lbl_sel, self.lbl_lock):
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)

        self.txt_body.bind(
            "<Button-1>",
            lambda _e, c=self: (c.txt_body.focus_set(), self.app._on_as_card_click(c))[1],
        )
        self.txt_body.bind(
            "<Double-Button-1>",
            lambda _e, c=self: (self.app._on_as_card_double_click(c), "break")[1],
        )
        self.txt_body.bind("<Return>", lambda _e, c=self: (self.app._on_as_card_double_click(c), "break")[1])
        self.txt_body.bind("<MouseWheel>", self.app._on_as_mousewheel)
        self.txt_body.bind("<Shift-MouseWheel>", lambda e, c=self: self.app._on_as_card_shift_mousewheel(e, c))
        self.txt_body.bind("<Up>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "up"))
        self.txt_body.bind("<Down>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "down"))
        self.txt_body.bind("<Prior>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "prior"))
        self.txt_body.bind("<Next>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "next"))
        self.app._install_shortcuts_bindtag(self.txt_body)


```
### After — source lines 1304–1327
```text
    _TK_VAR_ATTRS = (
        "var_log_to_file", "var_xuat_safety_backup", "var_log_level",
        "var_console_autoscroll", "var_continuous_view", "var_preview_compiled",
        "var_show_ngui_ribbon", "var_show_left_panel", "var_show_line_numbers",
        "var_show_column_ruler", "var_case", "var_regex", "var_ignore_ws",
        "var_inc_bundles", "var_inc_text", "folder_path_var",
        "var_dialogue_box_sel", "var_font_family", "var_custom_font",
        "var_dlg_font_sz", "var_raw_font_sz", "var_ui_font_sz", "var_preset",
        "var_glossary_filter", "var_sync_xuat", "var_mtl_all_engine",
        "var_box0_title", "var_box0_subtitle", "var_select_box_mode",
        "search_var", "replace_var", "scope_var", "speaker_var",
    )

    def _teardown_app_resources(self) -> None:
        """Idempotent teardown of Tk resources, workers, child dialogs, and hooks (MAP-007/008/009)."""
        if getattr(self, "_teardown_done", False):
            return
        self._teardown_done = True
        self._destroyed = True

        if hasattr(self, "_close_splash_safely"):
            try:
                self._close_splash_safely()
            except Exception:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
