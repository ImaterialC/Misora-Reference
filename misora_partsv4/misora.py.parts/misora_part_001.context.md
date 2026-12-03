# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `1` — original lines `1:1` to `505:3`
- Original byte range: `[ 0, 20375 )`
- Exact source file: `misora_part_001_L1-L505.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `file_start`; cut after: `top_level`
- Standalone syntax check: `valid_python_unit`
- Approx. tokens: `6286` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- Top-level / no known enclosing scope

## Enclosing declaration headers
- No enclosing declaration was identified.

## Symbols overlapping this part
- **Image** (assignment, L40–L40)
  - Signature: `Image`
- **ImageTk** (assignment, L41–L41)
  - Signature: `ImageTk`
- **ImageGrab** (assignment, L42–L42)
  - Signature: `ImageGrab`
- **SCRIPT_DIR** (assignment, L49–L49)
  - Signature: `SCRIPT_DIR`
- **_ORIG_TRANSLATE_ASYNC** (assignment, L182–L182)
  - Signature: `_ORIG_TRANSLATE_ASYNC`
- **CONFIG_PATH** (assignment, L184–L184)
  - Signature: `CONFIG_PATH`
- **DEBUG_LOG_PATH** (assignment, L185–L185)
  - Signature: `DEBUG_LOG_PATH`
- **SHOW_PAYPAL_BUTTON** (assignment, L188–L188)
  - Signature: `SHOW_PAYPAL_BUTTON`
- **_put_queue_cancellable** (function, L192–L211)
  - Signature: `def _put_queue_cancellable(      q: queue.Queue,      item: Any,      cancel_event: Optional[threading.Event] = None,      legacy_flag_getter: Optional[Callable[[], bool]] = None,  ) -> bool:`
  - Calls: `cancel_event.is_set`, `legacy_flag_getter`, `q.put`
  - Called by: `MisoraApp._run_background_search`, `MisoraApp._run_background_search.on_prog`
- **_put_queue_cancellable.cancelled** (assignment, L200–L202)
  - Signature: `cancelled`
- **_put_queue_cancellable.cancelled** (assignment, L207–L209)
  - Signature: `cancelled`
- **_get_app_version** (function, L214–L232)
  - Signature: `def _get_app_version() -> str:`
  - Calls: `hasattr`, `init_file.is_file`, `init_file.read_text`, `init_file.read_text.splitlines`, `len`, `line.split`, `line.strip`, `line.strip.startswith`, `strip`, `strip.strip`
- **_get_app_version.init_file** (assignment, L223–L223)
  - Signature: `init_file`
- **_get_app_version.parts** (assignment, L227–L227)
  - Signature: `parts`
- **__version__** (assignment, L234–L234)
  - Signature: `__version__`
- **DEFAULT_PREFS** (assignment, L238–L249)
  - Signature: `DEFAULT_PREFS`
- **NGUI_GLOSSARY_ITEMS** (assignment, L251–L397)
  - Signature: `NGUI_GLOSSARY_ITEMS`
- **write_atomic_utf8** (function, L399–L407)
  - Signature: `def write_atomic_utf8(      path: Union[str, Path],      content: str,      encoding: str = "utf-8",      has_bom: bool = False,      newline: Optional[str] = None,  ) -> None:`
  - Calls: `write_atomic_encoded`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **make_collision_resistant_backup_path** (function, L410–L438)
  - Signature: `def make_collision_resistant_backup_path(      source_path: Union[str, Path],      backup_dir: Union[str, Path],      tag: str = "bak",  ) -> Path:`
  - Calls: `Path`, `b_dir.mkdir`, `candidate.exists`, `datetime.now`, `datetime.now.strftime`, `hashlib.sha256`, `hashlib.sha256.hexdigest`, `norm_str.encode`, `os.path.normcase`, `src_p.resolve`, `str`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **make_collision_resistant_backup_path.src_p** (assignment, L421–L421)
  - Signature: `src_p`
- **make_collision_resistant_backup_path.b_dir** (assignment, L422–L422)
  - Signature: `b_dir`
- **make_collision_resistant_backup_path.norm_str** (assignment, L426–L426)
  - Signature: `norm_str`
- **make_collision_resistant_backup_path.norm_str** (assignment, L428–L428)
  - Signature: `norm_str`
- **make_collision_resistant_backup_path.path_hash** (assignment, L430–L430)
  - Signature: `path_hash`
- **make_collision_resistant_backup_path.ts** (assignment, L431–L431)
  - Signature: `ts`
- **make_collision_resistant_backup_path.candidate** (assignment, L433–L433)
  - Signature: `candidate`
- **make_collision_resistant_backup_path.counter** (assignment, L434–L434)
  - Signature: `counter`
- **make_collision_resistant_backup_path.candidate** (assignment, L436–L436)
  - Signature: `candidate`
- **make_collision_resistant_backup_path.counter** (assignment, L437–L437)
  - Signature: `counter`
- **_get_box_uid** (function, L441–L450)
  - Signature: `def _get_box_uid(box: Any) -> Optional[int]:`
  - Calls: `getattr`, `hasattr`
  - Called by: `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog._start_batch`, `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._on_apply_import`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`, `MisoraApp._apply_delta`, `MisoraApp._bind_as_pool_card`, `MisoraApp._build_xuat_batch_targets`, `MisoraApp._commit_speaker_edit`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._poll_mtl_queue`, `MisoraApp._prune_document_caches`, `MisoraApp._rebuild_quick_edit_widgets`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._reload_diverged_entry_from_disk`
- **_get_box_uid.uid** (assignment, L445–L445)
  - Signature: `uid`
- **_hash_mtl_source** (function, L453–L455)
  - Signature: `def _hash_mtl_source(text: str) -> str:`
  - Calls: `hashlib.sha256`, `hashlib.sha256.hexdigest`, `strip`, `strip.encode`
  - Called by: `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog._start_batch`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp.on_translate_current_box`, `TranslatorAssistantDialog._on_fetch_all`, `TranslatorAssistantDialog._on_translate`, `TranslatorAssistantDialog._poll_worker_queue`
- **compute_stable_lock_key** (function, L458–L460)
  - Signature: `def compute_stable_lock_key(box_ordinal: int, original_jp_text: str) -> Tuple[int, str]:`
  - Calls: `hashlib.sha256`, `hashlib.sha256.hexdigest`, `original_jp_text.encode`
  - Called by: `get_document_stable_locks`
- **get_document_stable_locks** (function, L463–L477)
  - Signature: `def get_document_stable_locks(      doc: Any,      locked_uids: Set[int],      original_jp_by_uid: Dict[int, str],  ) -> List[Tuple[int, str]]:`
  - Calls: `_get_box_uid`, `compute_stable_lock_key`
  - Called by: `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.save_project`
- **get_document_stable_locks.stable_locks** (assignment, L471–L471)
  - Signature: `stable_locks`
- **get_document_stable_locks.b_uid** (assignment, L473–L473)
  - Signature: `b_uid`
- **get_document_stable_locks.jp_text** (assignment, L475–L475)
  - Signature: `jp_text`
- **restore_stable_locks** (function, L480–L503)
  - Signature: `def restore_stable_locks(      doc: Any,      stable_locks: Iterable[Tuple[int, str]],      original_jp_by_uid: Optional[Dict[int, str]] = None,  ) -> Tuple[Set[int], List[Tuple[int, str]]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.open_project`
- **restore_stable_locks.matched_uids** (assignment, L486–L486)
  - Signature: `matched_uids`
- **restore_stable_locks.unresolved** (assignment, L487–L487)
  - Signature: `unresolved`
- **restore_stable_locks.orig_map** (assignment, L491–L491)
  - Signature: `orig_map`
- **restore_stable_locks.box** (assignment, L494–L494)
  - Signature: `box`
- **restore_stable_locks.b_uid** (assignment, L495–L495)
  - Signature: `b_uid`
- **restore_stable_locks.jp_text** (assignment, L496–L496)
  - Signature: `jp_text`
- **restore_stable_locks.actual_hash** (assignment, L497–L497)
  - Signature: `actual_hash`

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
- Previous: none
- Next: `_ReplaceRowProxy` (L506–L532)

## Read-only neighboring source excerpt (up to 24 lines)
### After — source lines 506–529
```text
class _ReplaceRowProxy:
    """Proxy object maintaining backwards compatibility for self.row_replace."""

    def __init__(self, app: Any) -> None:
        self.app = app

    def pack_forget(self) -> None:
        if hasattr(self.app, "_hide_replace_row"):
            self.app._hide_replace_row()

    def grid_remove(self) -> None:
        if hasattr(self.app, "_hide_replace_row"):
            self.app._hide_replace_row()

    def pack(self, *args: Any, **kwargs: Any) -> None:
        if hasattr(self.app, "_show_replace_row"):
            self.app._show_replace_row()

    def grid(self, *args: Any, **kwargs: Any) -> None:
        if hasattr(self.app, "_show_replace_row"):
            self.app._show_replace_row()

    def winfo_viewable(self) -> bool:
        return bool(getattr(self.app, "_replace_row_visible", False))
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
