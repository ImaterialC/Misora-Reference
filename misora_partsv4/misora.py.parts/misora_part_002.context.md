# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `2` — original lines `506:1` to `1001:60`
- Original byte range: `[ 20375, 44010 )`
- Exact source file: `misora_part_002_L506-L1001.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `top_level`; cut after: `function_statement`
- Standalone syntax check: `valid_python_unit`
- Approx. tokens: `7225` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `_ReplaceRowProxy`

## Enclosing declaration headers
### `_ReplaceRowProxy` (class, L506–L532)
```text
class _ReplaceRowProxy:
    """Proxy object maintaining backwards compatibility for self.row_replace."""

    def __init__(self, app: Any) -> None:
        self.app = app

    def pack_forget(self) -> None:
        if hasattr(self.app, "_hide_replace_row"):
```
- Constructor signature: `def __init__(self, app: Any) -> None:`
- Attributes seen in constructor: `app`

## Symbols overlapping this part
- **_ReplaceRowProxy** (class, L506–L532)
  - Signature: `class _ReplaceRowProxy`
- **_ReplaceRowProxy.__init__** (function, L509–L510)
  - Signature: `def __init__(self, app: Any) -> None:`
  - `self`/`cls` attributes referenced: `app`
- **_ReplaceRowProxy.pack_forget** (function, L512–L514)
  - Signature: `def pack_forget(self) -> None:`
  - Calls: `hasattr`, `self.app._hide_replace_row`
  - Called by: `ImportFromXUATDialog._set_filter`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._rebuild_quick_edit_widgets`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_side_drawer_tab`
  - `self`/`cls` attributes referenced: `app`
- **_ReplaceRowProxy.grid_remove** (function, L516–L518)
  - Signature: `def grid_remove(self) -> None:`
  - Calls: `hasattr`, `self.app._hide_replace_row`
  - `self`/`cls` attributes referenced: `app`
- **_ReplaceRowProxy.pack** (function, L520–L522)
  - Signature: `def pack(self, *args: Any, **kwargs: Any) -> None:`
  - Calls: `hasattr`, `self.app._show_replace_row`
  - Called by: `AIPromptSettingsDialog.__init__`, `BatchTranslateDialog.__init__`, `ImportFromXUATDialog._build_section_header`, `ImportFromXUATDialog._build_ui`, `ImportFromXUATDialog._create_paired_box_row`, `ImportFromXUATDialog._make_tristate_group_header`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._set_filter`, `MTLSettingsDialog.__init__`, `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._on_dnd_settings_dialog`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._prompt_append_speaker_attribute`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._render_continuous_view`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp._show_csif_paste_chooser`, `MisoraApp.on_about`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_launch_datamine`, `MisoraApp.on_open_paths_dialog`, `MisoraApp.on_open_paths_dialog.make_row`
  - `self`/`cls` attributes referenced: `app`
- **_ReplaceRowProxy.grid** (function, L524–L526)
  - Signature: `def grid(self, *args: Any, **kwargs: Any) -> None:`
  - Calls: `hasattr`, `self.app._show_replace_row`
  - Called by: `XuatCleanupDialog._build_ui`
  - `self`/`cls` attributes referenced: `app`
- **_ReplaceRowProxy.winfo_viewable** (function, L528–L529)
  - Signature: `def winfo_viewable(self) -> bool:`
  - Calls: `bool`, `getattr`
  - `self`/`cls` attributes referenced: `app`
- **_ReplaceRowProxy.winfo_manager** (function, L531–L532)
  - Signature: `def winfo_manager(self) -> str:`
  - Calls: `getattr`
  - Called by: `ImportFromXUATDialog._set_filter`
  - `self`/`cls` attributes referenced: `app`
- **_AllScriptPoolCard** (class, L535–L624)
  - Signature: `class _AllScriptPoolCard`
- **_AllScriptPoolCard.__init__** (function, L538–L624)
  - Signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
  - Calls: `self.app._install_shortcuts_bindtag`, `self.body_wrap.pack`, `self.body_wrap.pack_propagate`, `self.hdr.pack`, `self.lbl_badge.pack`, `self.lbl_lock.bind`, `self.lbl_lock.pack`, `self.lbl_segs.pack`, `self.lbl_sel.bind`, `self.lbl_sel.pack`, `self.lbl_speaker.pack`, `self.lbl_voice.pack`, `self.sel_slot.pack`, `self.sel_slot.pack_propagate`, `self.txt_body.bind`, `self.txt_body.pack`, `super`, `super.__init__`, `tk.Frame`, `tk.Label`, `tk.Text`, `w.bind`
  - `self`/`cls` attributes referenced: `app`, `body_wrap`, `bound_box_idx`, `bound_box_uid`, `hdr`, `lbl_badge`, `lbl_lock`, `lbl_segs`, `lbl_sel`, `lbl_speaker`, `lbl_voice`, `sel_slot`, `txt_body`, `win_id`
- **_AllScriptBox0Card** (class, L627–L687)
  - Signature: `class _AllScriptBox0Card`
- **_AllScriptBox0Card.__init__** (function, L630–L687)
  - Signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
  - Calls: `self.app._install_shortcuts_bindtag`, `self.hdr.pack`, `self.lbl_badge.pack`, `self.lbl_lock_pad.pack`, `self.lbl_meta.pack`, `self.lbl_sel.bind`, `self.lbl_sel.pack`, `self.lbl_title_tag.pack`, `self.sel_slot.pack`, `self.sel_slot.pack_propagate`, `self.txt_summary.pack`, `super`, `super.__init__`, `tk.Frame`, `tk.Label`, `tk.Text`, `w.bind`
  - `self`/`cls` attributes referenced: `app`, `bound_box_idx`, `hdr`, `lbl_badge`, `lbl_lock_pad`, `lbl_meta`, `lbl_sel`, `lbl_title_tag`, `sel_slot`, `txt_summary`, `win_id`
- **_XuatBoxSnapshot** (class, L690–L695)
  - Signature: `class _XuatBoxSnapshot`
- **_XuatBoxSnapshot.speaker** (assignment, L693–L693)
  - Signature: `speaker`
- **_XuatBoxSnapshot.clean_text** (assignment, L694–L694)
  - Signature: `clean_text`
- **_XuatBoxSnapshot.text** (assignment, L695–L695)
  - Signature: `text`
- **_XuatDocSnapshot** (class, L698–L727)
  - Signature: `class _XuatDocSnapshot`
- **_XuatDocSnapshot.__init__** (function, L701–L724)
  - Signature: `def __init__(self, doc: Any) -> None:`
  - Calls: `_XuatDocSnapshot.get_metadata`
  - `self`/`cls` attributes referenced: `_meta`, `boxes`
- **_XuatDocSnapshot.__init__.boxes_snap** (assignment, L702–L702)
  - Signature: `boxes_snap`
- **_XuatDocSnapshot.__init__.raw_meta** (assignment, L713–L713)
  - Signature: `raw_meta`
- **_XuatDocSnapshot.__init__.m** (assignment, L716–L716)
  - Signature: `m`
- **_XuatDocSnapshot.__init__.raw_meta** (assignment, L717–L721)
  - Signature: `raw_meta`
- **_XuatDocSnapshot.__init__.raw_meta** (assignment, L723–L723)
  - Signature: `raw_meta`
- **_XuatDocSnapshot.get_metadata** (function, L726–L727)
  - Signature: `def get_metadata(self) -> Dict[str, str]:`
  - Calls: `dict`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._on_apply_import`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`, `MisoraApp._build_window_title`, `MisoraApp.open_file`, `_XuatDocSnapshot.__init__`
  - `self`/`cls` attributes referenced: `_meta`
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.__init__** (function, L733–L1142)
  - Signature: `def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):`
  - Calls: `MisoraApp.__init__._rpt`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`, `MisoraApp._build_menu`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._detect_environment`, `MisoraApp._init_drag_and_drop`, `MisoraApp._install_exception_hooks`, `MisoraApp._load_user_prefs`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_empty_state_visibility`, `MisoraApp.deiconify`, `MisoraApp.withdraw`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_about_dialog`, `_active_ngui_color`, `_active_ngui_grad_end`, `_all_script_block_ranges`, `_all_script_body_starts`, `_all_script_line_to_box`, `_all_script_lock_ranges`, `_all_script_render_images`, `_all_script_sel_ranges`, `_apply_styles`, `_apply_theme_and_fonts_live`, `_as_body_h`, `_as_body_w`, `_as_box0_card`, `_as_card_pool`, `_as_card_slot_h`, `_as_highlighted_idx`, `_as_pool_overscan`, `_as_scroll_y`, `_as_slot_heights`, `_as_slot_offsets`, `_as_slots`, `_as_total_height`, `_as_visible_cards`, `_bind_shortcuts`, `_bottom_tab`, `_box_clipboard`, `_box_clipboard_jp_keys`, `_build_main_panels`, `_build_menu`, `_build_search_bar`, `_build_side_drawer`, `_build_status_bar`, `_caller_withdrew`, `_card_widgets`, `_color_picker_win`, `_cont_header_spans`, `_cont_resize_job`, `_current_project_path`, `_datamine_confirm_skip`, `_default_status_text`, `_detect_environment`, `_dialogue_preview_images`, `_dnd_in_progress`, `_dock_collapsed`, `_drop_hwnd`, `_exit_in_progress`, `_file_group_lookup`, `_filtered_glossary_items`
- **MisoraApp.__init__.splash** (assignment, L745–L745)
  - Signature: `splash`
- **MisoraApp.__init__.splash** (assignment, L748–L748)
  - Signature: `splash`
- **MisoraApp.__init__.splash** (assignment, L752–L752)
  - Signature: `splash`
- **MisoraApp.__init__._rpt** (function, L755–L767)
  - Signature: `def _rpt(val: float, msg: str = ""):`
  - Calls: `_progress_callback`, `getattr`, `sp.process_events`, `sp.set_progress`
  - Called by: `MisoraApp.__init__`, `MisoraApp.__init__._deferred_restore`
- **MisoraApp.__init__._rpt.sp** (assignment, L756–L756)
  - Signature: `sp`
- **MisoraApp.__init__.dbg_cfg** (assignment, L806–L806)
  - Signature: `dbg_cfg`
- **MisoraApp.__init__.enabled** (assignment, L938–L938)
  - Signature: `enabled`
- **MisoraApp.__init__.saved_cats** (assignment, L976–L976)
  - Signature: `saved_cats`
- **MisoraApp.__init__.enabled** (assignment, L978–L978)
  - Signature: `enabled`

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
- Previous: `restore_stable_locks.actual_hash` (L497–L497)
- Next: `MisoraApp.__init__.sw` (L1042–L1042)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 482–505
```text
    stable_locks: Iterable[Tuple[int, str]],
    original_jp_by_uid: Optional[Dict[int, str]] = None,
) -> Tuple[Set[int], List[Tuple[int, str]]]:
    """Restore stable lock keys against doc.boxes, returning (matched_uids, unresolved_locks) (S06 / BUG-12)."""
    matched_uids: Set[int] = set()
    unresolved: List[Tuple[int, str]] = []
    if not doc or not getattr(doc, "boxes", None):
        return matched_uids, list(stable_locks)

    orig_map = original_jp_by_uid or {}
    for ordinal, expected_hash in stable_locks:
        if 0 <= ordinal < len(doc.boxes):
            box = doc.boxes[ordinal]
            b_uid = _get_box_uid(box)
            jp_text = orig_map.get(b_uid, box.clean_text)
            actual_hash = hashlib.sha256(jp_text.encode("utf-8")).hexdigest()
            if actual_hash == expected_hash:
                if b_uid is not None:
                    matched_uids.add(b_uid)
                continue
        unresolved.append((ordinal, expected_hash))
    return matched_uids, unresolved


```
### After — source lines 1002–1025
```text
        self._mtl_poll_job: Optional[str] = None
        self._hash_mtl_source = _hash_mtl_source
        self._get_box_uid = _get_box_uid

        # Auto-detect project paths
        self._detect_environment()

        try:
            _rpt(0.55, "Building UI layout…")
            # Build UI
            self._apply_styles()
            self._build_menu()
            self._build_search_bar()

            _rpt(0.70, "Initializing editor panels…")
            self._build_main_panels()
            self._build_side_drawer()
            self._build_status_bar()
            self._bind_shortcuts()

            _rpt(0.85, "Applying theme and fonts…")
            # Sync initial widget fonts & colors with saved preferences
            self._apply_theme_and_fonts_live(save=False)
            self._update_empty_state_visibility()
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
