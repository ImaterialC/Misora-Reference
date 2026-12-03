# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `48` — original lines `23051:1` to `23457:3`
- Original byte range: `[ 1090850, 1110548 )`
- Exact source file: `misora_part_048_L23051-L23457.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `top_level`; cut after: `top_level`
- Standalone syntax check: `valid_python_unit`
- Approx. tokens: `6743` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MTLSettingsDialog`

## Enclosing declaration headers
### `MTLSettingsDialog` (class, L23051–L23323)
```text
class MTLSettingsDialog(tk.Toplevel):
    """Configuration dialog for Machine Translation providers, API keys, endpoints and options."""
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Configure MTL Sources & Keys")
        self.geometry("640x600")
        self.minsize(580, 520)
```
- Constructor signature: `def __init__(self, parent: "MisoraApp"):`
- Attributes seen in constructor: `_cleanup_and_close`, `_closed`, `_on_save`, `_on_test_connection`, `_open_ai_prompt`, `_poll_job`, `_test_seq`, `app`, `bind`, `btn_tst`, `configure`, `ent_deepl_key`, `geometry`, `grab_set`, `lbl_tst_result`, `minsize`, `protocol`, `title`, `transient`, `var_deepl_key`, `var_deepl_pro`, `var_engine`, `var_llm_key`, `var_llm_model`, `var_llm_url`, `var_local_url`, `var_protect`, `var_show_key`, `var_src`, `var_tgt`, `var_timeout`, `var_xuat_cache`, `worker_queue`

## Symbols overlapping this part
- **MTLSettingsDialog** (class, L23051–L23323)
  - Signature: `class MTLSettingsDialog`
- **MTLSettingsDialog.__init__** (function, L23053–L23210)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `_cleanup_and_close`, `_closed`, `_on_save`, `_on_test_connection`, `_open_ai_prompt`, `_poll_job`, `_test_seq`, `app`, `bind`, `btn_tst`, `configure`, `ent_deepl_key`, `geometry`, `grab_set`, `lbl_tst_result`, `minsize`, `protocol`, `title`, `transient`, `var_deepl_key`, `var_deepl_pro`, `var_engine`, `var_llm_key`, `var_llm_model`, `var_llm_url`, `var_local_url`, `var_protect`, `var_show_key`, `var_src`, `var_tgt`, `var_timeout`, `var_xuat_cache`, `worker_queue`
- **MTLSettingsDialog.__init__.t** (assignment, L23062–L23062)
  - Signature: `t`
- **MTLSettingsDialog.__init__.fg_panel** (assignment, L23066–L23066)
  - Signature: `fg_panel`
- **MTLSettingsDialog.__init__.fg_editor** (assignment, L23067–L23067)
  - Signature: `fg_editor`
- **MTLSettingsDialog.__init__.content** (assignment, L23074–L23074)
  - Signature: `content`
- **MTLSettingsDialog.__init__.hdr** (assignment, L23077–L23077)
  - Signature: `hdr`
- **MTLSettingsDialog.__init__.r_eng** (assignment, L23088–L23088)
  - Signature: `r_eng`
- **MTLSettingsDialog.__init__.cb_engine** (assignment, L23092–L23092)
  - Signature: `cb_engine`
- **MTLSettingsDialog.__init__.r_lang** (assignment, L23096–L23096)
  - Signature: `r_lang`
- **MTLSettingsDialog.__init__.ent_src** (assignment, L23101–L23101)
  - Signature: `ent_src`
- **MTLSettingsDialog.__init__.ent_tgt** (assignment, L23105–L23105)
  - Signature: `ent_tgt`
- **MTLSettingsDialog.__init__.sec_deepl** (assignment, L23112–L23112)
  - Signature: `sec_deepl`
- **MTLSettingsDialog.__init__.r_dp1** (assignment, L23115–L23115)
  - Signature: `r_dp1`
- **MTLSettingsDialog.__init__._toggle_key** (function, L23122–L23123)
  - Signature: `def _toggle_key():`
  - Calls: `self.ent_deepl_key.config`, `self.var_show_key.get`
  - `self`/`cls` attributes referenced: `ent_deepl_key`, `var_show_key`
- **MTLSettingsDialog.__init__.r_dp2** (assignment, L23126–L23126)
  - Signature: `r_dp2`
- **MTLSettingsDialog.__init__.sec_local** (assignment, L23139–L23139)
  - Signature: `sec_local`
- **MTLSettingsDialog.__init__.r_loc** (assignment, L23142–L23142)
  - Signature: `r_loc`
- **MTLSettingsDialog.__init__.ent_loc** (assignment, L23146–L23146)
  - Signature: `ent_loc`
- **MTLSettingsDialog.__init__.sec_llm** (assignment, L23151–L23151)
  - Signature: `sec_llm`
- **MTLSettingsDialog.__init__.r_llm1** (assignment, L23154–L23154)
  - Signature: `r_llm1`
- **MTLSettingsDialog.__init__.ent_llm_url** (assignment, L23158–L23158)
  - Signature: `ent_llm_url`
- **MTLSettingsDialog.__init__.r_llm2** (assignment, L23161–L23161)
  - Signature: `r_llm2`
- **MTLSettingsDialog.__init__.ent_llm_model** (assignment, L23165–L23165)
  - Signature: `ent_llm_model`
- **MTLSettingsDialog.__init__.ent_llm_key** (assignment, L23170–L23170)
  - Signature: `ent_llm_key`
- **MTLSettingsDialog.__init__.sec_opt** (assignment, L23174–L23174)
  - Signature: `sec_opt`
- **MTLSettingsDialog.__init__.r_to** (assignment, L23183–L23183)
  - Signature: `r_to`
- **MTLSettingsDialog.__init__.sp_to** (assignment, L23187–L23187)
  - Signature: `sp_to`
- **MTLSettingsDialog.__init__.tst_box** (assignment, L23191–L23191)
  - Signature: `tst_box`
- **MTLSettingsDialog.__init__.btn_bar** (assignment, L23201–L23201)
  - Signature: `btn_bar`
- **MTLSettingsDialog._cleanup_and_close** (function, L23212–L23225)
  - Signature: `def _cleanup_and_close(self) -> None:`
  - Calls: `getattr`, `safe_grab_release`, `self.after_cancel`, `self.destroy`, `self.winfo_exists`
  - Called by: `MTLSettingsDialog._on_cancel`, `MTLSettingsDialog._on_close`, `MTLSettingsDialog._on_save`
  - `self`/`cls` attributes referenced: `_closed`, `_poll_job`, `after_cancel`, `destroy`, `winfo_exists`
- **MTLSettingsDialog._on_cancel** (function, L23227–L23228)
  - Signature: `def _on_cancel(self) -> None:`
  - Calls: `MTLSettingsDialog._cleanup_and_close`
  - `self`/`cls` attributes referenced: `_cleanup_and_close`
- **MTLSettingsDialog._open_ai_prompt** (function, L23230–L23231)
  - Signature: `def _open_ai_prompt(self):`
  - Calls: `self.app.on_open_ai_prompt_settings`
  - `self`/`cls` attributes referenced: `app`
- **MTLSettingsDialog._get_draft_config** (function, L23233–L23252)
  - Signature: `def _get_draft_config(self) -> MTLConfig:`
  - Calls: `MTLConfig`, `float`, `self.var_deepl_key.get`, `self.var_deepl_key.get.strip`, `self.var_deepl_pro.get`, `self.var_engine.get`, `self.var_llm_key.get`, `self.var_llm_key.get.strip`, `self.var_llm_model.get`, `self.var_llm_model.get.strip`, `self.var_llm_url.get`, `self.var_llm_url.get.strip`, `self.var_local_url.get`, `self.var_local_url.get.strip`, `self.var_protect.get`, `self.var_src.get`, `self.var_src.get.strip`, `self.var_tgt.get`, `self.var_tgt.get.strip`, `self.var_timeout.get`, `self.var_xuat_cache.get`
  - Called by: `MTLSettingsDialog._on_save`, `MTLSettingsDialog._on_test_connection`
  - `self`/`cls` attributes referenced: `app`, `var_deepl_key`, `var_deepl_pro`, `var_engine`, `var_llm_key`, `var_llm_model`, `var_llm_url`, `var_local_url`, `var_protect`, `var_src`, `var_tgt`, `var_timeout`, `var_xuat_cache`
- **MTLSettingsDialog._get_draft_config.cfg** (assignment, L23234–L23251)
  - Signature: `cfg`
- **MTLSettingsDialog._on_test_connection** (function, L23254–L23273)
  - Signature: `def _on_test_connection(self):`
  - Calls: `MTLSettingsDialog._get_draft_config`, `MTLSettingsDialog._schedule_poll`
  - `self`/`cls` attributes referenced: `_get_draft_config`, `_schedule_poll`, `_test_seq`, `app`, `btn_tst`, `lbl_tst_result`, `worker_queue`
- **MTLSettingsDialog._on_test_connection.cfg** (assignment, L23255–L23255)
  - Signature: `cfg`
- **MTLSettingsDialog._on_test_connection.seq** (assignment, L23260–L23260)
  - Signature: `seq`
- **MTLSettingsDialog._on_test_connection.q** (assignment, L23261–L23261)
  - Signature: `q`
- **MTLSettingsDialog._on_test_connection.worker** (function, L23263–L23269)
  - Signature: `def worker():`
  - Calls: `MTLEngine`, `engine.test_connection`, `q.put`
- **MTLSettingsDialog._on_test_connection.worker.engine** (assignment, L23265–L23265)
  - Signature: `engine`
- **MTLSettingsDialog._on_test_connection.t** (assignment, L23271–L23271)
  - Signature: `t`
- **MTLSettingsDialog._schedule_poll** (function, L23275–L23283)
  - Signature: `def _schedule_poll(self):`
  - Calls: `self.after`, `self.after_cancel`, `self.winfo_exists`
  - Called by: `MTLSettingsDialog._on_test_connection`, `MTLSettingsDialog._poll_worker_queue`
  - `self`/`cls` attributes referenced: `_poll_job`, `_poll_worker_queue`, `after`, `after_cancel`, `winfo_exists`
- **MTLSettingsDialog._poll_worker_queue** (function, L23285–L23303)
  - Signature: `def _poll_worker_queue(self):`
  - Calls: `MTLSettingsDialog._schedule_poll`
  - `self`/`cls` attributes referenced: `_poll_job`, `_schedule_poll`, `_test_seq`, `app`, `btn_tst`, `lbl_tst_result`, `winfo_exists`, `worker_queue`
- **MTLSettingsDialog._poll_worker_queue.msg** (assignment, L23292–L23292)
  - Signature: `msg`
- **MTLSettingsDialog._poll_worker_queue.col** (assignment, L23297–L23297)
  - Signature: `col`
- **MTLSettingsDialog._on_close** (function, L23305–L23306)
  - Signature: `def _on_close(self, interactive: bool = True):`
  - Calls: `MTLSettingsDialog._cleanup_and_close`
  - `self`/`cls` attributes referenced: `_cleanup_and_close`
- **MTLSettingsDialog._on_save** (function, L23308–L23323)
  - Signature: `def _on_save(self):`
  - Calls: `MTLSettingsDialog._cleanup_and_close`, `MTLSettingsDialog._get_draft_config`
  - `self`/`cls` attributes referenced: `_cleanup_and_close`, `_get_draft_config`, `app`
- **MTLSettingsDialog._on_save.prev_engine** (assignment, L23309–L23309)
  - Signature: `prev_engine`
- **AIPromptSettingsDialog** (class, L23326–L23455)
  - Signature: `class AIPromptSettingsDialog`
- **AIPromptSettingsDialog.__init__** (function, L23328–L23426)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `_copy_prompt_now`, `_on_cancel`, `_reset_default`, `_save_and_close`, `app`, `bind`, `configure`, `geometry`, `grab_set`, `minsize`, `protocol`, `title`, `transient`, `txt_prompt`, `var_include_hdr`, `var_include_spk`
- **AIPromptSettingsDialog.__init__.t** (assignment, L23337–L23337)
  - Signature: `t`
- **AIPromptSettingsDialog.__init__.fg_panel** (assignment, L23341–L23341)
  - Signature: `fg_panel`
- **AIPromptSettingsDialog.__init__.fg_editor** (assignment, L23342–L23342)
  - Signature: `fg_editor`
- **AIPromptSettingsDialog.__init__.content** (assignment, L23344–L23344)
  - Signature: `content`
- **AIPromptSettingsDialog.__init__.opts_frame** (assignment, L23368–L23368)
  - Signature: `opts_frame`
- **AIPromptSettingsDialog.__init__.txt_frame** (assignment, L23394–L23394)
  - Signature: `txt_frame`
- **AIPromptSettingsDialog.__init__.sb** (assignment, L23408–L23408)
  - Signature: `sb`
- **AIPromptSettingsDialog.__init__.btn_bar** (assignment, L23416–L23416)
  - Signature: `btn_bar`
- **AIPromptSettingsDialog._on_cancel** (function, L23428–L23430)
  - Signature: `def _on_cancel(self) -> None:`
  - Calls: `safe_grab_release`, `self.destroy`
  - `self`/`cls` attributes referenced: `destroy`
- **AIPromptSettingsDialog._reset_default** (function, L23432–L23434)
  - Signature: `def _reset_default(self):`
  - Calls: `self.txt_prompt.delete`, `self.txt_prompt.insert`
  - `self`/`cls` attributes referenced: `txt_prompt`
- **AIPromptSettingsDialog._copy_prompt_now** (function, L23436–L23438)
  - Signature: `def _copy_prompt_now(self):`
  - Calls: `AIPromptSettingsDialog._apply_settings_to_app`
  - `self`/`cls` attributes referenced: `_apply_settings_to_app`, `app`
- **AIPromptSettingsDialog._apply_settings_to_app** (function, L23440–L23444)
  - Signature: `def _apply_settings_to_app(self):`
  - Calls: `self.app._save_user_prefs`, `self.txt_prompt.get`, `self.txt_prompt.get.strip`, `self.var_include_hdr.get`, `self.var_include_spk.get`
  - Called by: `AIPromptSettingsDialog._copy_prompt_now`, `AIPromptSettingsDialog._save_and_close`
  - `self`/`cls` attributes referenced: `app`, `txt_prompt`, `var_include_hdr`, `var_include_spk`
- **AIPromptSettingsDialog._save_and_close** (function, L23446–L23455)
  - Signature: `def _save_and_close(self):`
  - Calls: `AIPromptSettingsDialog._apply_settings_to_app`
  - `self`/`cls` attributes referenced: `_apply_settings_to_app`, `app`, `destroy`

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
- Previous: `XuatCleanupDialog._on_close` (L23024–L23045)
- Next: `TranslatorAssistantDialog` (L23458–L23901)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 23027–23050
```text
        self._cancel_async_work()
        self._item_to_cand.clear()
        self._cand_items.clear()
        self.var_duplicate_scope = None  # type: ignore[assignment]
        self.var_linebreak_policy = None  # type: ignore[assignment]
        self.var_archive_strategy = None  # type: ignore[assignment]
        self.var_archive_dir = None  # type: ignore[assignment]
        self.var_archive_ext = None  # type: ignore[assignment]
        self.var_allow_unarchived = None  # type: ignore[assignment]
        self.var_include_applied = None  # type: ignore[assignment]
        safe_grab_release(self)
        try:
            if self.winfo_exists():
                self.destroy()
        except tk.TclError:
            pass
        self._closed = True
        if getattr(self.app, "_xuat_cleanup_dialog", None) is self:
            self.app._xuat_cleanup_dialog = None


# =============================================================================
# Translator Suite Dialogs (#4A, #16, #17)
# =============================================================================
```
### After — source lines 23458–23481
```text
class TranslatorAssistantDialog(tk.Toplevel):
    """
    Dedicated floating Translation Assistant workspace.
    Displays original Japanese, active engine output, comparison cards, and 1-click apply.
    """
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Misora - Translator Assistant")
        self.geometry("620x580")
        self.minsize(540, 480)
        self.transient(parent)

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        self.worker_queue: queue.Queue = queue.Queue()
        self._req_seq: int = 0
        self._poll_job: Optional[str] = None
        self._comp_widgets: Dict[str, Tuple[tk.Label, ttk.Button]] = {}
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
