# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `50` — original lines `23904:1` to `24390:13`
- Original byte range: `[ 1128996, 1151090 )`
- Exact source file: `misora_part_050_L23904-L24390.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `top_level`; cut after: `file_end`
- Standalone syntax check: `valid_python_unit`
- Approx. tokens: `5412` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `BatchTranslateDialog`

## Enclosing declaration headers
### `BatchTranslateDialog` (class, L23904–L24364)
```text
class BatchTranslateDialog(tk.Toplevel):
    """Dialog for automated batch translation of an entire story bundle."""
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Batch Translate Story")
        self.geometry("560x420")
        self.minsize(500, 380)
```
- Constructor signature: `def __init__(self, parent: "MisoraApp"):`
- Attributes seen in constructor: `_aborted_doc_mismatch`, `_applied_count`, `_batch_open`, `_cancelled`, `_close_requested`, `_is_running`, `_on_close`, `_poll_job`, `_start_batch`, `_target_doc`, `_target_doc_id`, `_target_file_path`, `_target_norm_path`, `app`, `bind`, `btn_close`, `btn_start`, `configure`, `geometry`, `grab_set`, `lbl_status`, `minsize`, `progress`, `protocol`, `title`, `transient`, `var_delay`, `var_engine`, `var_scope`, `worker_queue`

## Symbols overlapping this part
- **BatchTranslateDialog** (class, L23904–L24364)
  - Signature: `class BatchTranslateDialog`
- **BatchTranslateDialog.__init__** (function, L23906–L23982)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `_aborted_doc_mismatch`, `_applied_count`, `_batch_open`, `_cancelled`, `_close_requested`, `_is_running`, `_on_close`, `_poll_job`, `_start_batch`, `_target_doc`, `_target_doc_id`, `_target_file_path`, `_target_norm_path`, `app`, `bind`, `btn_close`, `btn_start`, `configure`, `geometry`, `grab_set`, `lbl_status`, `minsize`, `progress`, `protocol`, `title`, `transient`, `var_delay`, `var_engine`, `var_scope`, `worker_queue`
- **BatchTranslateDialog.__init__.t** (assignment, L23915–L23915)
  - Signature: `t`
- **BatchTranslateDialog.__init__.fg_panel** (assignment, L23919–L23919)
  - Signature: `fg_panel`
- **BatchTranslateDialog.__init__.content** (assignment, L23934–L23934)
  - Signature: `content`
- **BatchTranslateDialog.__init__.r_eng** (assignment, L23940–L23940)
  - Signature: `r_eng`
- **BatchTranslateDialog.__init__.cb_eng** (assignment, L23944–L23944)
  - Signature: `cb_eng`
- **BatchTranslateDialog.__init__.sec_scope** (assignment, L23948–L23948)
  - Signature: `sec_scope`
- **BatchTranslateDialog.__init__.r_del** (assignment, L23957–L23957)
  - Signature: `r_del`
- **BatchTranslateDialog.__init__.sp_del** (assignment, L23961–L23961)
  - Signature: `sp_del`
- **BatchTranslateDialog.__init__.btn_bar** (assignment, L23972–L23972)
  - Signature: `btn_bar`
- **BatchTranslateDialog._end_undo_batch** (function, L23984–L23991)
  - Signature: `def _end_undo_batch(self) -> None:`
  - Calls: `getattr`, `self.app.logger.warning`, `self.app.undo_journal.end_batch`
  - Called by: `BatchTranslateDialog._on_close`, `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog.destroy`
  - `self`/`cls` attributes referenced: `_batch_open`, `app`
- **BatchTranslateDialog._is_target_doc_active** (function, L23993–L24008)
  - Signature: `def _is_target_doc_active(          self,          msg_norm_path: Optional[str] = None,          msg_doc_id: Optional[int] = None,      ) -> bool:`
  - Calls: `MisoraApp._norm_meta_path_key`
  - Called by: `BatchTranslateDialog._poll_worker_queue`
  - `self`/`cls` attributes referenced: `_target_doc`, `_target_doc_id`, `_target_norm_path`, `app`
- **BatchTranslateDialog._is_target_doc_active.active_doc** (assignment, L23999–L23999)
  - Signature: `active_doc`
- **BatchTranslateDialog._is_target_doc_active.expected_doc_id** (assignment, L24002–L24002)
  - Signature: `expected_doc_id`
- **BatchTranslateDialog._is_target_doc_active.active_fp** (assignment, L24005–L24005)
  - Signature: `active_fp`
- **BatchTranslateDialog._is_target_doc_active.active_norm** (assignment, L24006–L24006)
  - Signature: `active_norm`
- **BatchTranslateDialog._is_target_doc_active.expected_norm** (assignment, L24007–L24007)
  - Signature: `expected_norm`
- **BatchTranslateDialog._schedule_poll** (function, L24010–L24018)
  - Signature: `def _schedule_poll(self):`
  - Calls: `self.after`, `self.after_cancel`, `self.winfo_exists`
  - Called by: `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog._start_batch`
  - `self`/`cls` attributes referenced: `_poll_job`, `_poll_worker_queue`, `after`, `after_cancel`, `winfo_exists`
- **BatchTranslateDialog._on_close** (function, L24020–L24040)
  - Signature: `def _on_close(self):`
  - Calls: `BatchTranslateDialog._end_undo_batch`, `BatchTranslateDialog.destroy`
  - `self`/`cls` attributes referenced: `_cancelled`, `_close_requested`, `_end_undo_batch`, `_is_running`, `_poll_job`, `after_cancel`, `destroy`, `winfo_exists`, `withdraw`
- **BatchTranslateDialog.destroy** (function, L24042–L24059)
  - Signature: `def destroy(self) -> None:`
  - Calls: `BatchTranslateDialog._end_undo_batch`
  - Called by: `BatchTranslateDialog._on_close`, `BatchTranslateDialog._poll_worker_queue`
  - `self`/`cls` attributes referenced: `_cancelled`, `_end_undo_batch`, `_is_running`, `_poll_job`, `after_cancel`
- **BatchTranslateDialog._start_batch** (function, L24061–L24174)
  - Signature: `def _start_batch(self):`
  - Calls: `BatchTranslateDialog._schedule_poll`, `MisoraApp._norm_meta_path_key`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_aborted_doc_mismatch`, `_applied_count`, `_batch_open`, `_cancelled`, `_close_requested`, `_is_running`, `_schedule_poll`, `_target_doc`, `_target_doc_id`, `_target_file_path`, `_target_norm_path`, `app`, `btn_start`, `lbl_status`, `progress`, `var_delay`, `var_engine`, `var_scope`, `worker_queue`
- **BatchTranslateDialog._start_batch.doc** (assignment, L24062–L24062)
  - Signature: `doc`
- **BatchTranslateDialog._start_batch.jp_regex** (assignment, L24067–L24067)
  - Signature: `jp_regex`
- **BatchTranslateDialog._start_batch.scope** (assignment, L24068–L24068)
  - Signature: `scope`
- **BatchTranslateDialog._start_batch.targets** (assignment, L24069–L24069)
  - Signature: `targets`
- **BatchTranslateDialog._start_batch.skipped_locked** (assignment, L24070–L24070)
  - Signature: `skipped_locked`
- **BatchTranslateDialog._start_batch.skipped_locked** (assignment, L24076–L24076)
  - Signature: `skipped_locked`
- **BatchTranslateDialog._start_batch.msg** (assignment, L24085–L24085)
  - Signature: `msg`
- **BatchTranslateDialog._start_batch.msg** (assignment, L24087–L24087)
  - Signature: `msg`
- **BatchTranslateDialog._start_batch.cfg** (assignment, L24105–L24105)
  - Signature: `cfg`
- **BatchTranslateDialog._start_batch.delay** (assignment, L24107–L24107)
  - Signature: `delay`
- **BatchTranslateDialog._start_batch.engine** (assignment, L24108–L24108)
  - Signature: `engine`
- **BatchTranslateDialog._start_batch.xuat_cache** (assignment, L24109–L24109)
  - Signature: `xuat_cache`
- **BatchTranslateDialog._start_batch.target_doc** (assignment, L24112–L24112)
  - Signature: `target_doc`
- **BatchTranslateDialog._start_batch.doc_obj_id** (assignment, L24113–L24113)
  - Signature: `doc_obj_id`
- **BatchTranslateDialog._start_batch.target_file_path** (assignment, L24114–L24114)
  - Signature: `target_file_path`
- **BatchTranslateDialog._start_batch.target_norm_path** (assignment, L24115–L24115)
  - Signature: `target_norm_path`
- **BatchTranslateDialog._start_batch.target_inputs** (assignment, L24123–L24132)
  - Signature: `target_inputs`
- **BatchTranslateDialog._start_batch.worker** (function, L24141–L24171)
  - Signature: `def worker():`
  - Calls: `engine.translate`, `enumerate`, `len`, `raw_text.strip`, `self.worker_queue.put`, `str`, `time.sleep`
  - `self`/`cls` attributes referenced: `_cancelled`, `worker_queue`
- **BatchTranslateDialog._start_batch.worker.translated_count** (assignment, L24142–L24142)
  - Signature: `translated_count`
- **BatchTranslateDialog._start_batch.worker.raw_clean** (assignment, L24147–L24147)
  - Signature: `raw_clean`
- **BatchTranslateDialog._start_batch.worker.res** (assignment, L24151–L24151)
  - Signature: `res`
- **BatchTranslateDialog._start_batch.worker.translated_count** (assignment, L24152–L24152)
  - Signature: `translated_count`
- **BatchTranslateDialog._poll_worker_queue** (function, L24176–L24364)
  - Signature: `def _poll_worker_queue(self):`
  - Calls: `BatchTranslateDialog._end_undo_batch`, `BatchTranslateDialog._is_target_doc_active`, `BatchTranslateDialog._schedule_poll`, `BatchTranslateDialog.destroy`, `_get_box_uid`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_aborted_doc_mismatch`, `_applied_count`, `_cancelled`, `_close_requested`, `_end_undo_batch`, `_is_running`, `_is_target_doc_active`, `_poll_job`, `_schedule_poll`, `_target_doc_id`, `_target_file_path`, `_target_norm_path`, `app`, `btn_start`, `destroy`, `lbl_status`, `progress`, `winfo_exists`, `worker_queue`
- **BatchTranslateDialog._poll_worker_queue.done_received** (assignment, L24180–L24180)
  - Signature: `done_received`
- **BatchTranslateDialog._poll_worker_queue.final_count** (assignment, L24181–L24181)
  - Signature: `final_count`
- **BatchTranslateDialog._poll_worker_queue.final_skipped** (assignment, L24182–L24182)
  - Signature: `final_skipped`
- **BatchTranslateDialog._poll_worker_queue.logger** (assignment, L24183–L24183)
  - Signature: `logger`
- **BatchTranslateDialog._poll_worker_queue.msg** (assignment, L24186–L24186)
  - Signature: `msg`
- **BatchTranslateDialog._poll_worker_queue.kind** (assignment, L24187–L24187)
  - Signature: `kind`
- **BatchTranslateDialog._poll_worker_queue.msg_norm_path** (assignment, L24193–L24193)
  - Signature: `msg_norm_path`
- **BatchTranslateDialog._poll_worker_queue.msg_doc_id** (assignment, L24194–L24194)
  - Signature: `msg_doc_id`
- **BatchTranslateDialog._poll_worker_queue.box_uid** (assignment, L24195–L24195)
  - Signature: `box_uid`
- **BatchTranslateDialog._poll_worker_queue.pre_src_hash** (assignment, L24196–L24196)
  - Signature: `pre_src_hash`
- **BatchTranslateDialog._poll_worker_queue.doc** (assignment, L24211–L24211)
  - Signature: `doc`
- **BatchTranslateDialog._poll_worker_queue.resolved_idx** (assignment, L24212–L24212)
  - Signature: `resolved_idx`
- **BatchTranslateDialog._poll_worker_queue.resolved_idx** (assignment, L24214–L24217)
  - Signature: `resolved_idx`
- **BatchTranslateDialog._poll_worker_queue.resolved_idx** (assignment, L24219–L24219)
  - Signature: `resolved_idx`
- **BatchTranslateDialog._poll_worker_queue.disp_idx** (assignment, L24223–L24223)
  - Signature: `disp_idx`
- **BatchTranslateDialog._poll_worker_queue.target_box** (assignment, L24239–L24239)
  - Signature: `target_box`
- **BatchTranslateDialog._poll_worker_queue.live_spk** (assignment, L24249–L24249)
  - Signature: `live_spk`
- **BatchTranslateDialog._poll_worker_queue.live_old_tx** (assignment, L24250–L24250)
  - Signature: `live_old_tx`
- **BatchTranslateDialog._poll_worker_queue.old_seg_texts** (assignment, L24251–L24255)
  - Signature: `old_seg_texts`
- **BatchTranslateDialog._poll_worker_queue.post_idx** (assignment, L24260–L24260)
  - Signature: `post_idx`
- **BatchTranslateDialog._poll_worker_queue.found_post** (assignment, L24262–L24265)
  - Signature: `found_post`
- **BatchTranslateDialog._poll_worker_queue.post_idx** (assignment, L24267–L24267)
  - Signature: `post_idx`
- **BatchTranslateDialog._poll_worker_queue.updated_box** (assignment, L24268–L24268)
  - Signature: `updated_box`
- **BatchTranslateDialog._poll_worker_queue.new_seg_texts** (assignment, L24269–L24273)
  - Signature: `new_seg_texts`
- **BatchTranslateDialog._poll_worker_queue.applied_uid** (assignment, L24274–L24274)
  - Signature: `applied_uid`
- **BatchTranslateDialog._poll_worker_queue.open_k** (assignment, L24309–L24313)
  - Signature: `open_k`
- **BatchTranslateDialog._poll_worker_queue.done_received** (assignment, L24328–L24328)
  - Signature: `done_received`
- **BatchTranslateDialog._poll_worker_queue.stat_txt** (assignment, L24356–L24356)
  - Signature: `stat_txt`
- **BatchTranslateDialog._poll_worker_queue.toast_txt** (assignment, L24357–L24357)
  - Signature: `toast_txt`
- **BatchTranslateDialog._poll_worker_queue.stat_txt** (assignment, L24359–L24359)
  - Signature: `stat_txt`
- **BatchTranslateDialog._poll_worker_queue.toast_txt** (assignment, L24360–L24360)
  - Signature: `toast_txt`
- **main** (function, L24367–L24386)
  - Signature: `def main():`
  - Calls: `MisoraApp`, `app.mainloop`, `arg.startswith`, `init_process_dpi_awareness`
- **main.initial_file** (assignment, L24377–L24377)
  - Signature: `initial_file`
- **main.show_splash** (assignment, L24378–L24378)
  - Signature: `show_splash`
- **main.show_splash** (assignment, L24381–L24381)
  - Signature: `show_splash`
- **main.initial_file** (assignment, L24383–L24383)
  - Signature: `initial_file`
- **main.app** (assignment, L24385–L24385)
  - Signature: `app`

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
- Previous: `TranslatorAssistantDialog._on_copy.t` (L23897–L23897)
- Next: none

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 23880–23903
```text
                file_path=str(self.app.current_file_path) if self.app.current_file_path else "",
                box_uid=box_uid,
                source="mtl",
            )
        )
        self.app._modified_boxes.add(b_idx)
        self.app._mark_document_dirty(self.app.current_file_path)
        self.app._dirty_state_changed()
        self.app._update_views()
        self.app.show_toast(f"✓ Applied translation to Box {b_idx + 1}")
        return True

    def _on_apply_and_next(self):
        if self._on_apply():
            self._on_next()

    def _on_copy(self):
        t = self.txt_trans.get("1.0", tk.END).strip()
        if t:
            self.clipboard_clear()
            self.clipboard_append(t)
            self.app.show_toast("📋 Copied translation to clipboard")


```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
