# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `46` — original lines `22023:1` to `22521:3`
- Original byte range: `[ 1046117, 1067472 )`
- Exact source file: `misora_part_046_L22023-L22521.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `top_level`; cut after: `class_member`
- Standalone syntax check: `valid_python_unit`
- Approx. tokens: `6678` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `XuatCleanupSettingsDialog`

## Enclosing declaration headers
### `XuatCleanupSettingsDialog` (class, L22023–L22177)
```text
class XuatCleanupSettingsDialog(tk.Toplevel):
    """Modal configuration dialog for Debug > Safety > XUAT Cleanup & Archive Settings..."""

    def __init__(self, parent: "MisoraApp") -> None:
        super().__init__(parent)
        self.app = parent
        self.title("XUAT Cleanup & Archive Settings")
        self.geometry("560x340")
```
- Constructor signature: `def __init__(self, parent: "MisoraApp") -> None:`
- Attributes seen in constructor: `_build_ui`, `_on_close`, `_refresh_warning`, `app`, `bind`, `configure`, `geometry`, `grab_set`, `minsize`, `protocol`, `title`, `transient`, `var_archive_dir`, `var_archive_ext`, `var_strategy`

## Symbols overlapping this part
- **XuatCleanupSettingsDialog** (class, L22023–L22177)
  - Signature: `class XuatCleanupSettingsDialog`
- **XuatCleanupSettingsDialog.__init__** (function, L22026–L22056)
  - Signature: `def __init__(self, parent: "MisoraApp") -> None:`
  - Calls: `XuatCleanupSettingsDialog._build_ui`, `XuatCleanupSettingsDialog._refresh_warning`
  - `self`/`cls` attributes referenced: `_build_ui`, `_on_close`, `_refresh_warning`, `app`, `bind`, `configure`, `geometry`, `grab_set`, `minsize`, `protocol`, `title`, `transient`, `var_archive_dir`, `var_archive_ext`, `var_strategy`
- **XuatCleanupSettingsDialog.__init__.t** (assignment, L22035–L22035)
  - Signature: `t`
- **XuatCleanupSettingsDialog._build_ui** (function, L22058–L22126)
  - Signature: `def _build_ui(self, t: dict) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `XuatCleanupSettingsDialog.__init__`
  - `self`/`cls` attributes referenced: `_browse_dir`, `_on_close`, `_on_save`, `_reset_default_dir`, `lbl_warning`, `var_archive_dir`, `var_archive_ext`, `var_strategy`
- **XuatCleanupSettingsDialog._build_ui.fg_panel** (assignment, L22059–L22059)
  - Signature: `fg_panel`
- **XuatCleanupSettingsDialog._build_ui.fg_editor** (assignment, L22060–L22060)
  - Signature: `fg_editor`
- **XuatCleanupSettingsDialog._build_ui.body** (assignment, L22062–L22062)
  - Signature: `body`
- **XuatCleanupSettingsDialog._build_ui.r_dir** (assignment, L22073–L22073)
  - Signature: `r_dir`
- **XuatCleanupSettingsDialog._build_ui.r_ext** (assignment, L22080–L22080)
  - Signature: `r_ext`
- **XuatCleanupSettingsDialog._build_ui.strat_box** (assignment, L22086–L22094)
  - Signature: `strat_box`
- **XuatCleanupSettingsDialog._build_ui.btn_bar** (assignment, L22123–L22123)
  - Signature: `btn_bar`
- **XuatCleanupSettingsDialog._browse_dir** (function, L22128–L22135)
  - Signature: `def _browse_dir(self) -> None:`
  - Calls: `filedialog.askdirectory`, `self.var_archive_dir.get`, `self.var_archive_dir.set`, `str`
  - `self`/`cls` attributes referenced: `var_archive_dir`
- **XuatCleanupSettingsDialog._browse_dir.chosen** (assignment, L22129–L22133)
  - Signature: `chosen`
- **XuatCleanupSettingsDialog._reset_default_dir** (function, L22137–L22139)
  - Signature: `def _reset_default_dir(self) -> None:`
  - Calls: `default_archive_dir`, `self.var_archive_dir.set`, `self.var_archive_ext.set`, `str`
  - `self`/`cls` attributes referenced: `var_archive_dir`, `var_archive_ext`
- **XuatCleanupSettingsDialog._refresh_warning** (function, L22141–L22152)
  - Signature: `def _refresh_warning(self) -> None:`
  - Calls: `join`, `list`, `self.app._get_xuat_index_roots`, `self.lbl_warning.config`, `self.var_archive_dir.get`, `self.var_archive_dir.get.strip`, `self.var_archive_ext.get`, `self.var_archive_ext.get.strip`, `self.var_strategy.get`, `self.winfo_exists`, `validate_archive_target`
  - Called by: `XuatCleanupSettingsDialog.__init__`
  - `self`/`cls` attributes referenced: `app`, `lbl_warning`, `var_archive_dir`, `var_archive_ext`, `var_strategy`, `winfo_exists`
- **XuatCleanupSettingsDialog._refresh_warning.res** (assignment, L22144–L22150)
  - Signature: `res`
- **XuatCleanupSettingsDialog._refresh_warning.msgs** (assignment, L22151–L22151)
  - Signature: `msgs`
- **XuatCleanupSettingsDialog._on_save** (function, L22154–L22167)
  - Signature: `def _on_save(self) -> None:`
  - Calls: `XuatCleanupSettingsDialog._on_close`
  - `self`/`cls` attributes referenced: `_on_close`, `app`, `var_archive_dir`, `var_archive_ext`, `var_strategy`
- **XuatCleanupSettingsDialog._on_save.raw_dir** (assignment, L22155–L22155)
  - Signature: `raw_dir`
- **XuatCleanupSettingsDialog._on_save.raw_ext** (assignment, L22156–L22156)
  - Signature: `raw_ext`
- **XuatCleanupSettingsDialog._on_save.raw_ext** (assignment, L22158–L22158)
  - Signature: `raw_ext`
- **XuatCleanupSettingsDialog._on_save.strat** (assignment, L22159–L22159)
  - Signature: `strat`
- **XuatCleanupSettingsDialog._on_save.strat** (assignment, L22161–L22161)
  - Signature: `strat`
- **XuatCleanupSettingsDialog._on_close** (function, L22169–L22177)
  - Signature: `def _on_close(self) -> None:`
  - Calls: `getattr`, `safe_grab_release`, `self.destroy`, `self.winfo_exists`
  - Called by: `XuatCleanupSettingsDialog._on_save`
  - `self`/`cls` attributes referenced: `app`, `destroy`, `var_archive_dir`, `var_archive_ext`, `var_strategy`, `winfo_exists`
- **XuatCleanupDialog** (class, L22180–L23045)
  - Signature: `class XuatCleanupDialog`
- **XuatCleanupDialog._BATCH_SIZE** (assignment, L22183–L22183)
  - Signature: `_BATCH_SIZE`
- **XuatCleanupDialog.__init__** (function, L22185–L22261)
  - Signature: `def __init__(          self,          parent: "MisoraApp",          xuat_index: Optional[XuatIndex],          doc: Any,          applied_records: Sequence[AppliedXuatRecord] = (),          source_fingerprints: Optional[Dict[Path, str]] = None,          mode: str = "post_import",          ...`
  - Calls: `XuatCleanupDialog._build_ui`, `XuatCleanupDialog._refresh_archive_warning`, `XuatCleanupDialog._refresh_safety_banner`, `XuatCleanupDialog._start_async_scan`
  - `self`/`cls` attributes referenced: `_analysis`, `_batch_insert_job`, `_build_ui`, `_cand_items`, `_explicit_source_fps`, `_is_scanning`, `_item_to_cand`, `_on_close`, `_protected_actors`, `_refresh_archive_warning`, `_refresh_safety_banner`, `_scan_cancel_event`, `_scan_gen`, `_scan_latest_progress`, `_scan_poll_job`, `_scan_progress_lock`, `_scan_terminal_queue`, `_scan_thread`, `_start_async_scan`, `_xuat_roots`, `app`, `applied_records`, `bind`, `configure`, `doc`, `geometry`, `last_report`, `minsize`, `mode`, `protocol`, `title`, `transient`, `var_allow_unarchived`, `var_archive_dir`, `var_archive_ext`, `var_archive_strategy`, `var_duplicate_scope`, `var_include_applied`, `var_linebreak_policy`, `xuat_index`
- **XuatCleanupDialog.__init__.t** (assignment, L22212–L22212)
  - Signature: `t`
- **XuatCleanupDialog._build_ui** (function, L22263–L22509)
  - Signature: `def _build_ui(self, t: dict) -> None:`
  - Calls: `_ReplaceRowProxy.grid`, `_ReplaceRowProxy.pack`
  - Called by: `XuatCleanupDialog.__init__`
  - `self`/`cls` attributes referenced: `_browse_archive_dir`, `_dup_scope_frame`, `_on_close`, `_on_duplicate_scope_changed`, `_on_execute_cleanup`, `_on_toggle_applied`, `_on_tree_click`, `_on_tree_space`, `applied_records`, `btn_close`, `btn_deselect_all`, `btn_execute`, `btn_select_all`, `cb_include_applied`, `lbl_archive_warning`, `lbl_counts`, `lbl_safety_warning`, `tree`, `var_allow_unarchived`, `var_archive_dir`, `var_archive_ext`, `var_archive_strategy`, `var_duplicate_scope`, `var_include_applied`, `var_linebreak_policy`
- **XuatCleanupDialog._build_ui.fg_panel** (assignment, L22264–L22264)
  - Signature: `fg_panel`
- **XuatCleanupDialog._build_ui.fg_editor** (assignment, L22265–L22265)
  - Signature: `fg_editor`
- **XuatCleanupDialog._build_ui.top** (assignment, L22267–L22267)
  - Signature: `top`
- **XuatCleanupDialog._build_ui.opts_grid** (assignment, L22315–L22315)
  - Signature: `opts_grid`
- **XuatCleanupDialog._build_ui.lb_frame** (assignment, L22345–L22353)
  - Signature: `lb_frame`
- **XuatCleanupDialog._build_ui.arch_box** (assignment, L22371–L22379)
  - Signature: `arch_box`
- **XuatCleanupDialog._build_ui.strat_row** (assignment, L22382–L22382)
  - Signature: `strat_row`
- **XuatCleanupDialog._build_ui.path_row** (assignment, L22399–L22399)
  - Signature: `path_row`
- **XuatCleanupDialog._build_ui.bulk_bar** (assignment, L22449–L22449)
  - Signature: `bulk_bar`
- **XuatCleanupDialog._build_ui.list_wrap** (assignment, L22470–L22470)
  - Signature: `list_wrap`
- **XuatCleanupDialog._build_ui.cols** (assignment, L22473–L22473)
  - Signature: `cols`
- **XuatCleanupDialog._build_ui.vsb** (assignment, L22487–L22487)
  - Signature: `vsb`
- **XuatCleanupDialog._build_ui.hsb** (assignment, L22488–L22488)
  - Signature: `hsb`
- **XuatCleanupDialog._build_ui.btn_bar** (assignment, L22500–L22500)
  - Signature: `btn_bar`
- **XuatCleanupDialog._set_controls_busy** (function, L22511–L22520)
  - Signature: `def _set_controls_busy(self, busy: bool) -> None:`
  - Calls: `btn.config`, `btn.winfo_exists`, `self.cb_include_applied.config`, `self.cb_include_applied.winfo_exists`, `self.winfo_exists`
  - Called by: `XuatCleanupDialog._insert_treeview_batch`, `XuatCleanupDialog._poll_scan_queue`, `XuatCleanupDialog._populate_candidates`, `XuatCleanupDialog._start_async_scan`
  - `self`/`cls` attributes referenced: `btn_deselect_all`, `btn_execute`, `btn_select_all`, `cb_include_applied`, `winfo_exists`
- **XuatCleanupDialog._set_controls_busy.state** (assignment, L22515–L22515)
  - Signature: `state`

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
- Previous: `ImportFromXUATDialog._on_close` (L21990–L22017)
- Next: `XuatCleanupDialog._start_async_scan` (L22522–L22637)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 21999–22022
```text
        self._group_select_buttons.clear()
        self._group_select_states.clear()
        self._lbl_empty_state = None
        self._filter_buttons.clear()
        self._target_doc_ref = None
        self.var_archive_xuat = None  # type: ignore[assignment]
        self.var_auto_word_wrap = None  # type: ignore[assignment]
        try:
            for w in (self.list_canvas, self.rows_frame):
                if w and w.winfo_exists():
                    w.unbind("<MouseWheel>")
                    w.unbind("<Configure>")
        except Exception:
            pass
        if getattr(self.app, "_import_xuat_dialog", None) is self:
            self.app._import_xuat_dialog = None
        safe_grab_release(self)
        if self.winfo_exists():
            self.destroy()


# =============================================================================
# XUAT Cleanup & Archival Dialogs (S07 / U01)
# =============================================================================
```
### After — source lines 22522–22545
```text
    def _start_async_scan(self) -> None:
        """Capture immutable snapshot on main thread and classify XUAT candidates in background worker."""
        if self._scan_cancel_event is not None:
            try:
                self._scan_cancel_event.set()
            except Exception:
                pass
        if self._batch_insert_job is not None:
            try:
                self.after_cancel(self._batch_insert_job)
            except Exception:
                pass
            self._batch_insert_job = None

        self._scan_gen += 1
        gen = self._scan_gen
        cancel_ev = threading.Event()
        self._scan_cancel_event = cancel_ev
        self._is_scanning = True
        self._set_controls_busy(True)

        # Capture immutable snapshot on main thread (Rule 15 / Guardrail #1)
        doc_snap = _XuatDocSnapshot(self.doc)
        applied_snap = list(self.applied_records)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
