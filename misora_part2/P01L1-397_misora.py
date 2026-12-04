#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Misora: Story Editor
====================
A specialized GUI text editor for inspecting, searching, and in-place patching
of Princess Connect! Re:Dive Unity3D story bundles (.unity3d) and XUAT translation files.
"""
from __future__ import annotations

import collections
import colorsys
import concurrent.futures
import copy
import ctypes
import gc
import hashlib
import json
import math
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
import tkinter as tk
import webbrowser
import weakref
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from tkinter import colorchooser, filedialog, font as tkfont, messagebox, ttk
from typing import Any, Callable, Dict, Iterable, List, Optional, Set, Tuple, Union

try:
    from PIL import Image, ImageGrab, ImageTk
except ImportError:
    Image = None  # type: ignore
    ImageTk = None  # type: ignore
    ImageGrab = None  # type: ignore

if sys.platform == "win32":
    import winreg
    from ctypes import wintypes

# Ensure both Misora root and toolkit parent are in sys.path
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
if str(SCRIPT_DIR.parent) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR.parent))

try:
    from misora.assets.icon import THEME, apply_window_icon, get_icon, prune_icon_cache
    from misora.assets.preview_frames import (
        get_dialogue_capsule_image,
        get_dialogue_nameplate_image,
        get_dialogue_triangle_image,
        prune_preview_cache,
    )
    from misora.assets.splash import MisoraSplashScreen
    from misora.core import (
        ALWAYS_ON_CATEGORY, LOG_CATEGORIES, LOG_LEVELS, Box, BoxSnapshot, BundleIOError,
        ExternalBundleModifiedError, FileFingerprint, compute_file_fingerprint,
        BoxEditDelta, BoxSnapshotReplaceDelta, BoxStructuralDelta, BulkFileDelta, DocumentRecordsDelta, MetadataDelta, LogEntry, MasterUndoJournal, MisoraLogger,
        PlainTextDelta, ProjectSearchEngine, Record, SearchOptions, SearchResult,
        StoryDocument, UndoOperation, XUnitySyncManager, load_bundle_story,
        save_bundle_story, dispose_unity_env,
        MTLConfig, MTLEngine, TagMasker, translate_async, MTL_ENGINES, DEFAULT_LLM_PROMPT,
        serialize, parse, sniff_format, apply_to_document, sanitize_speaker,
        DialogueBlock, MetadataBlock, ParseResult,
        NGUI_TAG_RE, NGUI_TOKEN_RE, RUBY_RE, PLACEHOLDER_RE, normalize_gradient_syntax, strip_tags, get_rendered_length, measure_line_lengths,
        protect_secret, unprotect_secret, redact_secret,
        DecodedText, detect_encoding_and_decode, encode_with_metadata,
        read_text_file_strictly, write_atomic_encoded,
        WORKSPACE_SCHEMA_VERSION, MISORA_WORKSPACE_EXT, WorkspaceError,
        LockedKeyEntry, WorkspaceFileEntry, WorkspaceDiffEntry, WorkspaceSession,
        safe_relpath, resolve_workspace_file_path, match_active_file,
        compute_workspace_diff, save_workspace, load_workspace,
        XuatIndex, build_xuat_index, build_xuat_index_async, resolve_xuat_text_roots,
        analyze_story_matches, normalize_xuat_key,
        DEFAULT_ARCHIVE_EXT, VALID_ARCHIVE_STRATEGIES, VALID_LINEBREAK_POLICIES, VALID_DUPLICATE_SCOPES,
        StaleSourceError, ArchiveTargetError, AppliedXuatRecord, CleanupCandidate,
        CleanupAnalysis, ArchiveTargetValidation, EmptyFileInfo, CleanupReport,
        default_archive_dir, validate_archive_target, apply_duplicate_scope,
        classify_cleanup_candidates, execute_cleanup, delete_empty_xuat_files,
        FontManager, PRESET_GLOBAL, PRESET_JP, BUILTIN_FONT_PRESETS,
        game_to_xuat, WrapResult, wrap_text,
    )
    from misora.core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, PLAYER_PLACEHOLDER_RE, norm_search, unescape_arg as _ast_unescape_arg
    from misora.core.xuat_index import _is_excluded_xuat_file
    from misora.core.xunity_sync import BatchConflictItem, BatchSyncResult, BatchSyncTarget
except ImportError:
    from assets.icon import THEME, apply_window_icon, get_icon, prune_icon_cache
    from assets.preview_frames import (
        get_dialogue_capsule_image,
        get_dialogue_nameplate_image,
        get_dialogue_triangle_image,
        prune_preview_cache,
    )
    from assets.splash import MisoraSplashScreen
    from core import (
        ALWAYS_ON_CATEGORY, LOG_CATEGORIES, LOG_LEVELS, Box, BoxSnapshot, BundleIOError,
        ExternalBundleModifiedError, FileFingerprint, compute_file_fingerprint,
        BoxEditDelta, BoxSnapshotReplaceDelta, BoxStructuralDelta, BulkFileDelta, DocumentRecordsDelta, MetadataDelta, LogEntry, MasterUndoJournal, MisoraLogger,
        PlainTextDelta, ProjectSearchEngine, Record, SearchOptions, SearchResult,
        StoryDocument, UndoOperation, XUnitySyncManager, load_bundle_story,
        save_bundle_story, dispose_unity_env,
        MTLConfig, MTLEngine, TagMasker, translate_async, MTL_ENGINES, DEFAULT_LLM_PROMPT,
        serialize, parse, sniff_format, apply_to_document, sanitize_speaker,
        DialogueBlock, MetadataBlock, ParseResult,
        NGUI_TAG_RE, NGUI_TOKEN_RE, RUBY_RE, PLACEHOLDER_RE, normalize_gradient_syntax, strip_tags, get_rendered_length, measure_line_lengths,
        protect_secret, unprotect_secret, redact_secret,
        DecodedText, detect_encoding_and_decode, encode_with_metadata,
        read_text_file_strictly, write_atomic_encoded,
        WORKSPACE_SCHEMA_VERSION, MISORA_WORKSPACE_EXT, WorkspaceError,
        LockedKeyEntry, WorkspaceFileEntry, WorkspaceDiffEntry, WorkspaceSession,
        safe_relpath, resolve_workspace_file_path, match_active_file,
        compute_workspace_diff, save_workspace, load_workspace,
        XuatIndex, build_xuat_index, build_xuat_index_async, resolve_xuat_text_roots,
        analyze_story_matches, normalize_xuat_key,
        DEFAULT_ARCHIVE_EXT, VALID_ARCHIVE_STRATEGIES, VALID_LINEBREAK_POLICIES, VALID_DUPLICATE_SCOPES,
        StaleSourceError, ArchiveTargetError, AppliedXuatRecord, CleanupCandidate,
        CleanupAnalysis, ArchiveTargetValidation, EmptyFileInfo, CleanupReport,
        default_archive_dir, validate_archive_target, apply_duplicate_scope,
        classify_cleanup_candidates, execute_cleanup, delete_empty_xuat_files,
        FontManager, PRESET_GLOBAL, PRESET_JP, BUILTIN_FONT_PRESETS,
        game_to_xuat, WrapResult, wrap_text,
    )
    from core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, PLAYER_PLACEHOLDER_RE, norm_search, unescape_arg as _ast_unescape_arg
    from core.xuat_index import _is_excluded_xuat_file
    from core.xunity_sync import BatchConflictItem, BatchSyncResult, BatchSyncTarget

try:
    from misora.core.security import DPAPISecurityError
except ImportError:
    from core.security import DPAPISecurityError

_ORIG_TRANSLATE_ASYNC = translate_async

CONFIG_PATH = SCRIPT_DIR / "misora_config.json"
DEBUG_LOG_PATH = SCRIPT_DIR / "misora_debug.log"
HEX_COLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")

# Support the Creator Dialog configuration (U05 / Q-14)
SHOW_PAYPAL_BUTTON: bool = True
SUPPORT_URL_KOFI: str = "https://ko-fi.com/imaterial"
SUPPORT_URL_PATREON: str = "https://patreon.com/imaterial"
SUPPORT_URL_PAYPAL: str = "https://paypal.me/CorneliaCrimson"
SUPPORT_CAPTION_EN: str = (
    "Thank you for using Misora: Story Editor by Cornelia (PriconneRe:TL). "
    "Even the smallest support means a great deal and helps keep this open-source project "
    "and its AI-assisted translation work going."
)
# Backward-compatible alias (Q-14 switched SupportMeDialog copy to 100% English)
SUPPORT_CAPTION_ID: str = SUPPORT_CAPTION_EN


def _put_queue_cancellable(
    q: queue.Queue,
    item: Any,
    cancel_event: Optional[threading.Event] = None,
    legacy_flag_getter: Optional[Callable[[], bool]] = None,
) -> bool:
    """Put item into a bounded queue with cooperative cancellation on queue.Full (BUG-01)."""
    while True:
        cancelled = (cancel_event is not None and cancel_event.is_set()) or (
            legacy_flag_getter is not None and legacy_flag_getter()
        )
        try:
            q.put(item, timeout=0.05)
            return True
        except queue.Full:
            cancelled = (cancel_event is not None and cancel_event.is_set()) or (
                legacy_flag_getter is not None and legacy_flag_getter()
            )
            if cancelled:
                return False


def _get_app_version() -> str:
    """Retrieve application version string from root __init__.py as single source of truth (Rule 21)."""
    try:
        import __init__ as _root_init
        if hasattr(_root_init, "__version__"):
            return _root_init.__version__
    except Exception:
        pass
    try:
        init_file = SCRIPT_DIR / "__init__.py"
        if init_file.is_file():
            for line in init_file.read_text(encoding="utf-8").splitlines():
                if line.strip().startswith("__version__"):
                    parts = line.split("=")
                    if len(parts) == 2:
                        return parts[1].strip().strip('"\'')
    except Exception:
        pass
    return "0.0.0-unknown"

__version__ = _get_app_version()


def _get_work_area(x: int, y: int, fallback_widget: Optional[tk.Widget] = None) -> Tuple[int, int, int, int]:
    """Return (work_left, work_top, work_right, work_bottom) for the monitor containing (x, y).

    Uses Win32 MonitorFromPoint/GetMonitorInfoW on Windows with explicit ctypes
    prototypes (use_last_error=True) for taskbar-excluded multi-monitor bounds.
    Falls back to Tk primary screen dimensions (not per-monitor/taskbar-excluded)
    when non-Windows, Win32 DLL is unavailable, or Win32 API returns failure.
    ZERO changes to DPI awareness (Rule 23).
    """
    if sys.platform == "win32":
        from ctypes import wintypes as _wt

        class _RECT(ctypes.Structure):
            _fields_ = [
                ("left", _wt.LONG),
                ("top", _wt.LONG),
                ("right", _wt.LONG),
                ("bottom", _wt.LONG),
            ]

        class _MONITORINFO(ctypes.Structure):
            _fields_ = [
                ("cbSize", _wt.DWORD),
                ("rcMonitor", _RECT),
                ("rcWork", _RECT),
                ("dwFlags", _wt.DWORD),
            ]

        try:
            user32 = ctypes.WinDLL("user32", use_last_error=True)
        except OSError:
            user32 = None

        if user32 is not None:
            hmonitor_type = getattr(_wt, "HMONITOR", _wt.HANDLE)
            monitor_from_point = user32.MonitorFromPoint
            monitor_from_point.argtypes = [_wt.POINT, _wt.DWORD]
            monitor_from_point.restype = hmonitor_type

            get_monitor_info = user32.GetMonitorInfoW
            get_monitor_info.argtypes = [hmonitor_type, ctypes.POINTER(_MONITORINFO)]
            get_monitor_info.restype = _wt.BOOL

            pt = _wt.POINT(int(x), int(y))
            hmon = monitor_from_point(pt, 2)  # MONITOR_DEFAULTTONEAREST = 2
            if hmon:
                mi = _MONITORINFO()
                mi.cbSize = ctypes.sizeof(_MONITORINFO)
                if get_monitor_info(hmon, ctypes.byref(mi)):
                    r = mi.rcWork
                    return (int(r.left), int(r.top), int(r.right), int(r.bottom))
    try:
        if fallback_widget is not None:
            sw = int(fallback_widget.winfo_screenwidth() or 1920)
            sh = int(fallback_widget.winfo_screenheight() or 1080)
            return (0, 0, sw, sh)
    except (tk.TclError, ValueError, TypeError, AttributeError):
        pass
    return (0, 0, 1920, 1080)


class ToolTip:
    """Robust hover tooltip for Tkinter widgets with delayed display and safe lifecycle (Part C.5 / TOOLTIP-LIFECYCLE)."""

    def __init__(self, widget: tk.Widget, text: str, delay_ms: int = 350):
        self.widget = widget
        self.text = text
        self.delay_ms = delay_ms
        self.tip_window: Optional[tk.Toplevel] = None
        self._label: Optional[tk.Label] = None
        self._after_id: Optional[str] = None
        setattr(self.widget, "_tooltip", self)

        if hasattr(self.widget, "bind"):
            self.widget.bind("<Enter>", self.on_enter, add="+")
            self.widget.bind("<Leave>", self.on_leave, add="+")
            self.widget.bind("<Destroy>", self.on_destroy, add="+")

    def set_text(self, text: str) -> None:
        """Update tooltip text dynamically, syncing any visible tooltip label."""
        self.text = text
        if self._label is not None:
            try:
                if self._label.winfo_exists():
                    self._label.configure(text=text)
            except Exception:
                pass

    def on_enter(self, _event=None) -> None:
        self.cancel_timer()
        if not self.text or not self.widget_exists():
            return
        try:
            self._after_id = self.widget.after(self.delay_ms, self.show_tip)
        except Exception:
            pass

    def on_leave(self, _event=None) -> None:
        self.cancel_timer()
        self.hide_tip()

    def on_destroy(self, _event=None) -> None:
        self.cancel_timer()
        self.hide_tip()

    def cancel_timer(self) -> None:
        if self._after_id and self.widget_exists():
            try:
                self.widget.after_cancel(self._after_id)
            except Exception:
                pass
        self._after_id = None

    def widget_exists(self) -> bool:
        try:
            return bool(self.widget and self.widget.winfo_exists())
        except Exception:
            return False

    def show_tip(self) -> None:
        self._after_id = None
        if self.tip_window or not self.text or not self.widget_exists():
            return
        try:
            self.tip_window = tw = tk.Toplevel(self.widget)
            tw.wm_overrideredirect(True)
            tw.withdraw()
            label = tk.Label(
                tw,
                text=self.text,
                justify="left",
                background="#201a33",
                foreground="#ffffff",
                relief="solid",
                borderwidth=1,
                font=("Segoe UI", 8),
                padx=6,
                pady=3,
            )
            label.pack(ipadx=1)
            self._label = label

            tw.update_idletasks()
            tip_w = tw.winfo_reqwidth()
            tip_h = tw.winfo_reqheight()

            widget_x = self.widget.winfo_rootx()
            widget_y = self.widget.winfo_rooty()
            widget_h = self.widget.winfo_height()

            margin = 2
            work_left, work_top, work_right, work_bottom = _get_work_area(
                widget_x, widget_y, fallback_widget=self.widget
            )

            x = widget_x + 8
            y = widget_y + widget_h + 4

            if x + tip_w > work_right - margin:
                x = work_right - tip_w - margin
            if x < work_left + margin:
                x = work_left + margin
            if y + tip_h > work_bottom - margin:
                y = widget_y - tip_h - 4
            if y + tip_h > work_bottom - margin:
                y = work_bottom - tip_h - margin
            if y < work_top + margin:
                y = work_top + margin

            tw.wm_geometry(f"+{x}+{y}")
            tw.deiconify()
        except Exception:
            self.hide_tip()

    def hide_tip(self, _event=None) -> None:
        self._label = None
        if self.tip_window:
            try:
                if self.tip_window.winfo_exists():
                    self.tip_window.destroy()
            except Exception:
                pass
            self.tip_window = None


def create_tooltip(widget: tk.Widget, text: str, delay_ms: int = 350) -> ToolTip:
    """Convenience helper to attach a hover tooltip to a widget."""
    return ToolTip(widget, text, delay_ms=delay_ms)




