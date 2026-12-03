# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `49` — original lines `23458:1` to `23903:3`
- Original byte range: `[ 1110548, 1128996 )`
- Exact source file: `misora_part_049_L23458-L23903.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `top_level`; cut after: `top_level`
- Standalone syntax check: `valid_python_unit`
- Approx. tokens: `5346` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `TranslatorAssistantDialog`

## Enclosing declaration headers
### `TranslatorAssistantDialog` (class, L23458–L23901)
```text
class TranslatorAssistantDialog(tk.Toplevel):
    """
    Dedicated floating Translation Assistant workspace.
    Displays original Japanese, active engine output, comparison cards, and 1-click apply.
    """
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
```
- Constructor signature: `def __init__(self, parent: "MisoraApp"):`
- Attributes seen in constructor: `_comp_widgets`, `_is_pinned_top`, `_on_apply`, `_on_apply_and_next`, `_on_close`, `_on_copy`, `_on_engine_change`, `_on_fetch_all`, `_on_next`, `_on_prev`, `_on_translate`, `_poll_job`, `_req_seq`, `_toggle_pin_top`, `app`, `bind`, `btn_pin`, `comp_frame`, `configure`, `geometry`, `lbl_box_info`, `lbl_speaker`, `lbl_status`, `minsize`, `protocol`, `refresh_box`, `title`, `transient`, `txt_orig`, `txt_trans`, `var_engine`, `worker_queue`

## Symbols overlapping this part
- **TranslatorAssistantDialog** (class, L23458–L23901)
  - Signature: `class TranslatorAssistantDialog`
- **TranslatorAssistantDialog.__init__** (function, L23463–L23592)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `TranslatorAssistantDialog.refresh_box`, `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `_comp_widgets`, `_is_pinned_top`, `_on_apply`, `_on_apply_and_next`, `_on_close`, `_on_copy`, `_on_engine_change`, `_on_fetch_all`, `_on_next`, `_on_prev`, `_on_translate`, `_poll_job`, `_req_seq`, `_toggle_pin_top`, `app`, `bind`, `btn_pin`, `comp_frame`, `configure`, `geometry`, `lbl_box_info`, `lbl_speaker`, `lbl_status`, `minsize`, `protocol`, `refresh_box`, `title`, `transient`, `txt_orig`, `txt_trans`, `var_engine`, `worker_queue`
- **TranslatorAssistantDialog.__init__.t** (assignment, L23471–L23471)
  - Signature: `t`
- **TranslatorAssistantDialog.__init__.fg_panel** (assignment, L23475–L23475)
  - Signature: `fg_panel`
- **TranslatorAssistantDialog.__init__.fg_editor** (assignment, L23476–L23476)
  - Signature: `fg_editor`
- **TranslatorAssistantDialog.__init__.top_bar** (assignment, L23484–L23484)
  - Signature: `top_bar`
- **TranslatorAssistantDialog.__init__.cb** (assignment, L23521–L23521)
  - Signature: `cb`
- **TranslatorAssistantDialog.__init__.orig_frame** (assignment, L23529–L23529)
  - Signature: `orig_frame`
- **TranslatorAssistantDialog.__init__.trans_frame** (assignment, L23547–L23547)
  - Signature: `trans_frame`
- **TranslatorAssistantDialog.__init__.btn_bar** (assignment, L23572–L23572)
  - Signature: `btn_bar`
- **TranslatorAssistantDialog._toggle_pin_top** (function, L23594–L23599)
  - Signature: `def _toggle_pin_top(self):`
  - Calls: `getattr`, `self.app.show_toast`, `self.btn_pin.configure`, `self.wm_attributes`
  - `self`/`cls` attributes referenced: `_is_pinned_top`, `app`, `btn_pin`, `wm_attributes`
- **TranslatorAssistantDialog._toggle_pin_top.status** (assignment, L23598–L23598)
  - Signature: `status`
- **TranslatorAssistantDialog._schedule_poll** (function, L23601–L23609)
  - Signature: `def _schedule_poll(self):`
  - Calls: `self.after`, `self.after_cancel`, `self.winfo_exists`
  - Called by: `TranslatorAssistantDialog._on_fetch_all`, `TranslatorAssistantDialog._on_translate`, `TranslatorAssistantDialog._poll_worker_queue`
  - `self`/`cls` attributes referenced: `_poll_job`, `_poll_worker_queue`, `after`, `after_cancel`, `winfo_exists`
- **TranslatorAssistantDialog._poll_worker_queue** (function, L23611–L23680)
  - Signature: `def _poll_worker_queue(self):`
  - Calls: `TranslatorAssistantDialog._schedule_poll`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_comp_widgets`, `_poll_job`, `_req_seq`, `_schedule_poll`, `app`, `lbl_status`, `txt_trans`, `winfo_exists`, `worker_queue`
- **TranslatorAssistantDialog._poll_worker_queue.msg** (assignment, L23618–L23618)
  - Signature: `msg`
- **TranslatorAssistantDialog._poll_worker_queue.kind** (assignment, L23619–L23619)
  - Signature: `kind`
- **TranslatorAssistantDialog._poll_worker_queue.b_idx** (assignment, L23630–L23630)
  - Signature: `b_idx`
- **TranslatorAssistantDialog._poll_worker_queue.curr_box** (assignment, L23632–L23632)
  - Signature: `curr_box`
- **TranslatorAssistantDialog._poll_worker_queue.b_idx** (assignment, L23660–L23660)
  - Signature: `b_idx`
- **TranslatorAssistantDialog._poll_worker_queue.curr_box** (assignment, L23662–L23662)
  - Signature: `curr_box`
- **TranslatorAssistantDialog._poll_worker_queue.fg_panel** (assignment, L23671–L23671)
  - Signature: `fg_panel`
- **TranslatorAssistantDialog._on_close** (function, L23682–L23692)
  - Signature: `def _on_close(self):`
  - Calls: `safe_grab_release`, `self.after_cancel`, `self.destroy`, `self.winfo_exists`
  - `self`/`cls` attributes referenced: `_poll_job`, `after_cancel`, `app`, `destroy`, `winfo_exists`
- **TranslatorAssistantDialog._on_engine_change** (function, L23694–L23696)
  - Signature: `def _on_engine_change(self, _event=None):`
  - Calls: `self.lbl_status.config`, `self.var_engine.get`
  - `self`/`cls` attributes referenced: `app`, `lbl_status`, `var_engine`
- **TranslatorAssistantDialog.refresh_box** (function, L23698–L23724)
  - Signature: `def refresh_box(self):`
  - Calls: `len`, `max`, `min`, `self.lbl_box_info.config`, `self.lbl_speaker.config`, `self.lbl_status.config`, `self.txt_orig.config`, `self.txt_orig.delete`, `self.txt_orig.insert`, `self.txt_trans.delete`, `self.txt_trans.insert`, `self.winfo_exists`
  - Called by: `TranslatorAssistantDialog.__init__`, `TranslatorAssistantDialog._on_next`, `TranslatorAssistantDialog._on_prev`
  - `self`/`cls` attributes referenced: `app`, `lbl_box_info`, `lbl_speaker`, `lbl_status`, `txt_orig`, `txt_trans`, `winfo_exists`
- **TranslatorAssistantDialog.refresh_box.doc** (assignment, L23701–L23701)
  - Signature: `doc`
- **TranslatorAssistantDialog.refresh_box.b_idx** (assignment, L23710–L23710)
  - Signature: `b_idx`
- **TranslatorAssistantDialog.refresh_box.b_idx** (assignment, L23711–L23711)
  - Signature: `b_idx`
- **TranslatorAssistantDialog.refresh_box.box** (assignment, L23712–L23712)
  - Signature: `box`
- **TranslatorAssistantDialog._on_prev** (function, L23726–L23728)
  - Signature: `def _on_prev(self):`
  - Calls: `TranslatorAssistantDialog.refresh_box`
  - `self`/`cls` attributes referenced: `app`, `refresh_box`
- **TranslatorAssistantDialog._on_next** (function, L23730–L23732)
  - Signature: `def _on_next(self):`
  - Calls: `TranslatorAssistantDialog.refresh_box`
  - Called by: `TranslatorAssistantDialog._on_apply_and_next`
  - `self`/`cls` attributes referenced: `app`, `refresh_box`
- **TranslatorAssistantDialog._on_translate** (function, L23734–L23775)
  - Signature: `def _on_translate(self):`
  - Calls: `TranslatorAssistantDialog._schedule_poll`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_req_seq`, `_schedule_poll`, `app`, `lbl_status`, `var_engine`, `worker_queue`
- **TranslatorAssistantDialog._on_translate.doc** (assignment, L23735–L23735)
  - Signature: `doc`
- **TranslatorAssistantDialog._on_translate.b_idx** (assignment, L23738–L23738)
  - Signature: `b_idx`
- **TranslatorAssistantDialog._on_translate.box** (assignment, L23741–L23741)
  - Signature: `box`
- **TranslatorAssistantDialog._on_translate.text_to_tr** (assignment, L23742–L23742)
  - Signature: `text_to_tr`
- **TranslatorAssistantDialog._on_translate.eng** (assignment, L23746–L23746)
  - Signature: `eng`
- **TranslatorAssistantDialog._on_translate.b_uid** (assignment, L23749–L23749)
  - Signature: `b_uid`
- **TranslatorAssistantDialog._on_translate.doc_id** (assignment, L23750–L23750)
  - Signature: `doc_id`
- **TranslatorAssistantDialog._on_translate.file_p** (assignment, L23751–L23751)
  - Signature: `file_p`
- **TranslatorAssistantDialog._on_translate.src_hash** (assignment, L23752–L23752)
  - Signature: `src_hash`
- **TranslatorAssistantDialog._on_translate.req_seq** (assignment, L23754–L23754)
  - Signature: `req_seq`
- **TranslatorAssistantDialog._on_translate.meta** (assignment, L23755–L23755)
  - Signature: `meta`
- **TranslatorAssistantDialog._on_translate.q** (assignment, L23757–L23757)
  - Signature: `q`
- **TranslatorAssistantDialog._on_translate.on_success** (function, L23759–L23760)
  - Signature: `def on_success(res: str):`
  - Calls: `q.put`
- **TranslatorAssistantDialog._on_translate.on_error** (function, L23762–L23763)
  - Signature: `def on_error(err: str):`
  - Calls: `q.put`, `str`
- **TranslatorAssistantDialog._on_translate.cfg** (assignment, L23765–L23765)
  - Signature: `cfg`
- **TranslatorAssistantDialog._on_fetch_all** (function, L23777–L23842)
  - Signature: `def _on_fetch_all(self):`
  - Calls: `TranslatorAssistantDialog._on_fetch_all.make_worker`, `TranslatorAssistantDialog._schedule_poll`, `_ReplaceRowProxy.pack`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_comp_widgets`, `_req_seq`, `_schedule_poll`, `app`, `comp_frame`, `lbl_status`, `worker_queue`
- **TranslatorAssistantDialog._on_fetch_all.doc** (assignment, L23778–L23778)
  - Signature: `doc`
- **TranslatorAssistantDialog._on_fetch_all.b_idx** (assignment, L23781–L23781)
  - Signature: `b_idx`
- **TranslatorAssistantDialog._on_fetch_all.box** (assignment, L23784–L23784)
  - Signature: `box`
- **TranslatorAssistantDialog._on_fetch_all.text_to_tr** (assignment, L23785–L23785)
  - Signature: `text_to_tr`
- **TranslatorAssistantDialog._on_fetch_all.t** (assignment, L23798–L23798)
  - Signature: `t`
- **TranslatorAssistantDialog._on_fetch_all.b_uid** (assignment, L23799–L23799)
  - Signature: `b_uid`
- **TranslatorAssistantDialog._on_fetch_all.doc_id** (assignment, L23800–L23800)
  - Signature: `doc_id`
- **TranslatorAssistantDialog._on_fetch_all.file_p** (assignment, L23801–L23801)
  - Signature: `file_p`
- **TranslatorAssistantDialog._on_fetch_all.src_hash** (assignment, L23802–L23802)
  - Signature: `src_hash`
- **TranslatorAssistantDialog._on_fetch_all.req_seq** (assignment, L23804–L23804)
  - Signature: `req_seq`
- **TranslatorAssistantDialog._on_fetch_all.q** (assignment, L23807–L23807)
  - Signature: `q`
- **TranslatorAssistantDialog._on_fetch_all.engines_to_query** (assignment, L23809–L23809)
  - Signature: `engines_to_query`
- **TranslatorAssistantDialog._on_fetch_all.row** (assignment, L23811–L23811)
  - Signature: `row`
- **TranslatorAssistantDialog._on_fetch_all.lbl_name** (assignment, L23814–L23814)
  - Signature: `lbl_name`
- **TranslatorAssistantDialog._on_fetch_all.lbl_val** (assignment, L23817–L23817)
  - Signature: `lbl_val`
- **TranslatorAssistantDialog._on_fetch_all.btn_use** (assignment, L23820–L23820)
  - Signature: `btn_use`
- **TranslatorAssistantDialog._on_fetch_all.meta** (assignment, L23826–L23826)
  - Signature: `meta`
- **TranslatorAssistantDialog._on_fetch_all.make_worker** (function, L23828–L23839)
  - Signature: `def make_worker(engine_name=eng, request_meta=meta):`
  - Calls: `threading.Thread`, `threading.Thread.start`
  - Called by: `TranslatorAssistantDialog._on_fetch_all`
- **TranslatorAssistantDialog._on_fetch_all.make_worker.worker** (function, L23829–L23837)
  - Signature: `def worker():`
  - Calls: `MTLConfig.from_dict`, `MTLEngine`, `engine.translate`, `getattr`, `q.put`, `self.app.mtl_config.to_dict`, `str`
  - `self`/`cls` attributes referenced: `app`
- **TranslatorAssistantDialog._on_fetch_all.make_worker.worker.cfg** (assignment, L23830–L23830)
  - Signature: `cfg`
- **TranslatorAssistantDialog._on_fetch_all.make_worker.worker.engine** (assignment, L23832–L23832)
  - Signature: `engine`
- **TranslatorAssistantDialog._on_fetch_all.make_worker.worker.res** (assignment, L23834–L23834)
  - Signature: `res`
- **TranslatorAssistantDialog._use_comp_text** (function, L23844–L23846)
  - Signature: `def _use_comp_text(self, text: str):`
  - Calls: `self.txt_trans.delete`, `self.txt_trans.insert`
  - `self`/`cls` attributes referenced: `txt_trans`
- **TranslatorAssistantDialog._on_apply** (function, L23848–L23890)
  - Signature: `def _on_apply(self) -> bool:`
  - Calls: `BoxEditDelta`, `doc.inject_box`, `len`, `self.app._dirty_state_changed`, `self.app._flush_quick_edit_session`, `self.app._mark_document_dirty`, `self.app._modified_boxes.add`, `self.app._update_views`, `self.app.is_box_locked`, `self.app.logger.exception`, `self.app.set_status`, `self.app.show_toast`, `self.app.undo_journal.record`, `self.txt_trans.get`, `str`
  - Called by: `TranslatorAssistantDialog._on_apply_and_next`
  - `self`/`cls` attributes referenced: `app`, `txt_trans`
- **TranslatorAssistantDialog._on_apply.doc** (assignment, L23849–L23849)
  - Signature: `doc`
- **TranslatorAssistantDialog._on_apply.b_idx** (assignment, L23852–L23852)
  - Signature: `b_idx`
- **TranslatorAssistantDialog._on_apply.new_text** (assignment, L23859–L23859)
  - Signature: `new_text`
- **TranslatorAssistantDialog._on_apply.old_box** (assignment, L23860–L23860)
  - Signature: `old_box`
- **TranslatorAssistantDialog._on_apply.old_sp** (assignment, L23861–L23861)
  - Signature: `old_sp`
- **TranslatorAssistantDialog._on_apply.old_tx** (assignment, L23862–L23862)
  - Signature: `old_tx`
- **TranslatorAssistantDialog._on_apply.box_uid** (assignment, L23863–L23863)
  - Signature: `box_uid`
- **TranslatorAssistantDialog._on_apply_and_next** (function, L23892–L23894)
  - Signature: `def _on_apply_and_next(self):`
  - Calls: `TranslatorAssistantDialog._on_apply`, `TranslatorAssistantDialog._on_next`
  - `self`/`cls` attributes referenced: `_on_apply`, `_on_next`
- **TranslatorAssistantDialog._on_copy** (function, L23896–L23901)
  - Signature: `def _on_copy(self):`
  - Calls: `self.app.show_toast`, `self.clipboard_append`, `self.clipboard_clear`, `self.txt_trans.get`, `self.txt_trans.get.strip`
  - `self`/`cls` attributes referenced: `app`, `clipboard_append`, `clipboard_clear`, `txt_trans`
- **TranslatorAssistantDialog._on_copy.t** (assignment, L23897–L23897)
  - Signature: `t`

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
- Previous: `AIPromptSettingsDialog._save_and_close` (L23446–L23455)
- Next: `BatchTranslateDialog` (L23904–L24364)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 23434–23457
```text
        self.txt_prompt.insert("1.0", DEFAULT_LLM_PROMPT)

    def _copy_prompt_now(self):
        self._apply_settings_to_app()
        self.app.on_copy_ai_prompt()

    def _apply_settings_to_app(self):
        self.app.mtl_config.llm_system_prompt = self.txt_prompt.get("1.0", tk.END).strip()
        self.app.mtl_config.ai_prompt_include_header = self.var_include_hdr.get()
        self.app.mtl_config.ai_prompt_include_speaker = self.var_include_spk.get()
        self.app._save_user_prefs(silent=True)

    def _save_and_close(self):
        self._apply_settings_to_app()
        self.app.show_toast("✓ Saved AI prompt configuration")
        safe_grab_release(self)
        self.destroy()
        messagebox.showinfo(
            "Settings Saved",
            "AI translation prompt header & settings have been saved.",
            parent=self.app,
        )


```
### After — source lines 23904–23927
```text
class BatchTranslateDialog(tk.Toplevel):
    """Dialog for automated batch translation of an entire story bundle."""
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Batch Translate Story")
        self.geometry("560x420")
        self.minsize(500, 380)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])

        self._cancelled = False
        self._is_running = False
        self._batch_open: bool = False
        self._close_requested: bool = False
        self._poll_job: Optional[str] = None
        self._target_doc: Optional[Any] = None
        self._target_doc_id: Optional[int] = None
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
