# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `44` — original lines `21005:1` to `21535:3`
- Original byte range: `[ 1000684, 1023828 )`
- Exact source file: `misora_part_044_L21005-L21535.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6392` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `ImportFromXUATDialog`
- `ImportFromXUATDialog._on_group_select_all`

## Enclosing declaration headers
### `ImportFromXUATDialog` (class, L20627–L22017)
```text
class ImportFromXUATDialog(tk.Toplevel):
    """Separate floating resolver pairing Story metadata/actors/boxes (left) with XUAT matches (right).

    Both sides are strictly read-only (state='disabled') with uniform pixel-exact 54d widths:
      - Metadata (Title / Subtitle) & Unique Actors: 1 line x 54d
      - Ordinary Dialogue (Box 0 excluded): 3 lines x 54d
    """

```
- Constructor signature: `def __init__(self, parent: "MisoraApp", xuat_index: XuatIndex):`
- Attributes seen in constructor: `_active_filter`, `_actor_rows`, `_build_ui`, `_bulk_updating_group`, `_canvas_win_id`, `_filter_buttons`, `_focused_box_widget`, `_group_select_buttons`, `_group_select_icons`, `_group_select_states`, `_lbl_empty_state`, `_metadata_rows`, `_on_close`, `_populate_rows`, `_refresh_archive_optout_warning`, `_reload_in_progress`, `_rows`, `_target_box_uids`, `_target_doc_ref`, `_target_doc_revision`, `_target_file_path`, `_target_meta_snapshot`, `app`, `bind`, `configure`, `geometry`, `minsize`, `protocol`, `title`, `transient`, `var_archive_xuat`, `var_auto_word_wrap`, `xuat_index`
### `ImportFromXUATDialog._on_group_select_all` (function, L21005–L21022)
```text
    def _on_group_select_all(self, group_key: str) -> None:
        """Toggle all eligible unlocked/matched rows in a group in O(1) header update (Q-07)."""
        current_state = self._group_select_states.get(group_key, "none")
        rows = self._get_group_rows(group_key)
        # "partial" or "all" -> deselect all (var_skip=True); "none" -> select all (var_skip=False)
        target_skip = current_state != "none"

        self._bulk_updating_group = True
```

## Symbols overlapping this part
- **ImportFromXUATDialog** (class, L20627–L22017)
  - Signature: `class ImportFromXUATDialog`
- **ImportFromXUATDialog._on_group_select_all** (function, L21005–L21022)
  - Signature: `def _on_group_select_all(self, group_key: str) -> None:`
  - Calls: `ImportFromXUATDialog._get_group_rows`, `ImportFromXUATDialog._update_group_header_state`
  - `self`/`cls` attributes referenced: `_bulk_updating_group`, `_get_group_rows`, `_group_select_states`, `_update_group_header_state`
- **ImportFromXUATDialog._on_group_select_all.current_state** (assignment, L21007–L21007)
  - Signature: `current_state`
- **ImportFromXUATDialog._on_group_select_all.rows** (assignment, L21008–L21008)
  - Signature: `rows`
- **ImportFromXUATDialog._on_group_select_all.target_skip** (assignment, L21010–L21010)
  - Signature: `target_skip`
- **ImportFromXUATDialog._update_group_header_state** (function, L21024–L21075)
  - Signature: `def _update_group_header_state(self, group_key: str) -> None:`
  - Calls: `ImportFromXUATDialog._get_group_rows`
  - Called by: `ImportFromXUATDialog._on_group_select_all`, `ImportFromXUATDialog._populate_rows`
  - `self`/`cls` attributes referenced: `_get_group_rows`, `_group_select_buttons`, `_group_select_icons`, `_group_select_states`
- **ImportFromXUATDialog._update_group_header_state.rows** (assignment, L21026–L21026)
  - Signature: `rows`
- **ImportFromXUATDialog._update_group_header_state.eligible** (assignment, L21027–L21027)
  - Signature: `eligible`
- **ImportFromXUATDialog._update_group_header_state.btn** (assignment, L21028–L21028)
  - Signature: `btn`
- **ImportFromXUATDialog._update_group_header_state.ico** (assignment, L21032–L21032)
  - Signature: `ico`
- **ImportFromXUATDialog._update_group_header_state.tip** (assignment, L21040–L21040)
  - Signature: `tip`
- **ImportFromXUATDialog._update_group_header_state.selected** (assignment, L21044–L21044)
  - Signature: `selected`
- **ImportFromXUATDialog._update_group_header_state.ico** (assignment, L21065–L21065)
  - Signature: `ico`
- **ImportFromXUATDialog._update_group_header_state.tip** (assignment, L21073–L21073)
  - Signature: `tip`
- **ImportFromXUATDialog._create_paired_box_row** (function, L21077–L21341)
  - Signature: `def _create_paired_box_row(          self,          *,          row_list: List[Dict[str, Any]],          header_text: str,          left_label: str,          right_label: str,          left_text: str,          lookup: XuatLookupResult,          cand_idx: int,          lines: int,      ...`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`, `ImportFromXUATDialog._bind_paired_box_events`, `_ReplaceRowProxy.pack`
  - Called by: `ImportFromXUATDialog._populate_rows`
  - `self`/`cls` attributes referenced: `_bind_mousewheel_recursive`, `_bind_paired_box_events`, `app`, `rows_frame`
- **ImportFromXUATDialog._create_paired_box_row.t** (assignment, L21097–L21097)
  - Signature: `t`
- **ImportFromXUATDialog._create_paired_box_row.fg_panel** (assignment, L21098–L21098)
  - Signature: `fg_panel`
- **ImportFromXUATDialog._create_paired_box_row.fg_editor** (assignment, L21099–L21099)
  - Signature: `fg_editor`
- **ImportFromXUATDialog._create_paired_box_row.fg_muted** (assignment, L21100–L21100)
  - Signature: `fg_muted`
- **ImportFromXUATDialog._create_paired_box_row.is_synopsis** (assignment, L21101–L21101)
  - Signature: `is_synopsis`
- **ImportFromXUATDialog._create_paired_box_row.measure_font** (assignment, L21103–L21103)
  - Signature: `measure_font`
- **ImportFromXUATDialog._create_paired_box_row.safe_w** (assignment, L21104–L21104)
  - Signature: `safe_w`
- **ImportFromXUATDialog._create_paired_box_row.line_h** (assignment, L21105–L21105)
  - Signature: `line_h`
- **ImportFromXUATDialog._create_paired_box_row.box_px_w** (assignment, L21106–L21106)
  - Signature: `box_px_w`
- **ImportFromXUATDialog._create_paired_box_row.box_px_h** (assignment, L21107–L21107)
  - Signature: `box_px_h`
- **ImportFromXUATDialog._create_paired_box_row.row_bg** (assignment, L21109–L21109)
  - Signature: `row_bg`
- **ImportFromXUATDialog._create_paired_box_row.card** (assignment, L21110–L21119)
  - Signature: `card`
- **ImportFromXUATDialog._create_paired_box_row.hdr** (assignment, L21122–L21122)
  - Signature: `hdr`
- **ImportFromXUATDialog._create_paired_box_row.var_skip** (assignment, L21142–L21142)
  - Signature: `var_skip`
- **ImportFromXUATDialog._create_paired_box_row.cb_skip** (assignment, L21143–L21154)
  - Signature: `cb_skip`
- **ImportFromXUATDialog._create_paired_box_row.prov_text** (assignment, L21158–L21158)
  - Signature: `prov_text`
- **ImportFromXUATDialog._create_paired_box_row.lbl_provenance** (assignment, L21159–L21165)
  - Signature: `lbl_provenance`
- **ImportFromXUATDialog._create_paired_box_row.lbl_dup_counter** (assignment, L21168–L21168)
  - Signature: `lbl_dup_counter`
- **ImportFromXUATDialog._create_paired_box_row.var_scope** (assignment, L21169–L21169)
  - Signature: `var_scope`
- **ImportFromXUATDialog._create_paired_box_row.r_idx** (assignment, L21170–L21170)
  - Signature: `r_idx`
- **ImportFromXUATDialog._create_paired_box_row.scope_cmb** (assignment, L21171–L21171)
  - Signature: `scope_cmb`
- **ImportFromXUATDialog._create_paired_box_row.btn_prev** (assignment, L21172–L21172)
  - Signature: `btn_prev`
- **ImportFromXUATDialog._create_paired_box_row.btn_next** (assignment, L21173–L21173)
  - Signature: `btn_next`
- **ImportFromXUATDialog._create_paired_box_row.scope_cmb** (assignment, L21177–L21183)
  - Signature: `scope_cmb`
- **ImportFromXUATDialog._create_paired_box_row.btn_next** (assignment, L21190–L21196)
  - Signature: `btn_next`
- **ImportFromXUATDialog._create_paired_box_row.btn_prev** (assignment, L21201–L21207)
  - Signature: `btn_prev`
- **ImportFromXUATDialog._create_paired_box_row.pair_frame** (assignment, L21211–L21211)
  - Signature: `pair_frame`
- **ImportFromXUATDialog._create_paired_box_row.left_col** (assignment, L21214–L21214)
  - Signature: `left_col`
- **ImportFromXUATDialog._create_paired_box_row.left_hdr** (assignment, L21216–L21216)
  - Signature: `left_hdr`
- **ImportFromXUATDialog._create_paired_box_row.left_m** (assignment, L21219–L21219)
  - Signature: `left_m`
- **ImportFromXUATDialog._create_paired_box_row.left_ov_badge** (assignment, L21220–L21226)
  - Signature: `left_ov_badge`
- **ImportFromXUATDialog._create_paired_box_row.lbl_left_overflow** (assignment, L21227–L21229)
  - Signature: `lbl_left_overflow`
- **ImportFromXUATDialog._create_paired_box_row.left_wrap** (assignment, L21232–L21232)
  - Signature: `left_wrap`
- **ImportFromXUATDialog._create_paired_box_row.txt_left** (assignment, L21236–L21248)
  - Signature: `txt_left`
- **ImportFromXUATDialog._create_paired_box_row.right_col** (assignment, L21253–L21253)
  - Signature: `right_col`
- **ImportFromXUATDialog._create_paired_box_row.right_hdr** (assignment, L21255–L21255)
  - Signature: `right_hdr`
- **ImportFromXUATDialog._create_paired_box_row.right_text** (assignment, L21259–L21259)
  - Signature: `right_text`
- **ImportFromXUATDialog._create_paired_box_row.right_m** (assignment, L21260–L21260)
  - Signature: `right_m`
- **ImportFromXUATDialog._create_paired_box_row.right_ov_badge** (assignment, L21261–L21267)
  - Signature: `right_ov_badge`
- **ImportFromXUATDialog._create_paired_box_row.lbl_right_overflow** (assignment, L21268–L21270)
  - Signature: `lbl_right_overflow`
- **ImportFromXUATDialog._create_paired_box_row.right_wrap** (assignment, L21273–L21273)
  - Signature: `right_wrap`
- **ImportFromXUATDialog._create_paired_box_row.txt_right** (assignment, L21277–L21289)
  - Signature: `txt_right`
- **ImportFromXUATDialog._create_paired_box_row._on_skip_changed** (function, L21308–L21310)
  - Signature: `def _on_skip_changed(*_args, gk: str = group_key) -> None:`
  - Calls: `self._update_group_header_state`
  - `self`/`cls` attributes referenced: `_bulk_updating_group`, `_update_group_header_state`
- **ImportFromXUATDialog._create_paired_box_row.row_dict** (assignment, L21314–L21337)
  - Signature: `row_dict`
- **ImportFromXUATDialog._populate_rows** (function, L21343–L21534)
  - Signature: `def _populate_rows(self) -> None:`
  - Calls: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._create_paired_box_row`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._make_tristate_group_header`, `ImportFromXUATDialog._norm_file_str`, `ImportFromXUATDialog._on_rows_configure`, `ImportFromXUATDialog._set_filter`, `ImportFromXUATDialog._update_group_header_state`, `_ReplaceRowProxy.pack`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - Called by: `ImportFromXUATDialog.__init__`
  - `self`/`cls` attributes referenced: `_active_filter`, `_actor_rows`, `_capture_doc_identity`, `_create_paired_box_row`, `_filter_buttons`, `_focused_box_widget`, `_get_immutable_jp_key`, `_group_select_buttons`, `_group_select_states`, `_lbl_empty_state`, `_make_tristate_group_header`, `_metadata_rows`, `_norm_file_str`, `_on_outer_mousewheel`, `_on_rows_configure`, `_rows`, `_set_filter`, `_update_group_header_state`, `app`, `lbl_summary`, `rows_frame`, `xuat_index`
- **ImportFromXUATDialog._populate_rows.doc** (assignment, L21354–L21354)
  - Signature: `doc`
- **ImportFromXUATDialog._populate_rows.t** (assignment, L21355–L21355)
  - Signature: `t`
- **ImportFromXUATDialog._populate_rows.fg_muted** (assignment, L21357–L21357)
  - Signature: `fg_muted`
- **ImportFromXUATDialog._populate_rows.lbl_empty** (assignment, L21358–L21365)
  - Signature: `lbl_empty`
- **ImportFromXUATDialog._populate_rows.orig_map** (assignment, L21374–L21374)
  - Signature: `orig_map`
- **ImportFromXUATDialog._populate_rows.stats** (assignment, L21375–L21375)
  - Signature: `stats`
- **ImportFromXUATDialog._populate_rows.chip_counts** (assignment, L21391–L21396)
  - Signature: `chip_counts`
- **ImportFromXUATDialog._populate_rows.chip_names** (assignment, L21397–L21397)
  - Signature: `chip_names`
- **ImportFromXUATDialog._populate_rows.meta** (assignment, L21402–L21402)
  - Signature: `meta`
- **ImportFromXUATDialog._populate_rows.orig_meta_map** (assignment, L21403–L21403)
  - Signature: `orig_meta_map`
- **ImportFromXUATDialog._populate_rows.norm_fp** (assignment, L21404–L21404)
  - Signature: `norm_fp`
- **ImportFromXUATDialog._populate_rows.orig_meta** (assignment, L21405–L21405)
  - Signature: `orig_meta`
- **ImportFromXUATDialog._populate_rows.meta_fields** (assignment, L21406–L21406)
  - Signature: `meta_fields`
- **ImportFromXUATDialog._populate_rows.current_summary** (assignment, L21411–L21411)
  - Signature: `current_summary`
- **ImportFromXUATDialog._populate_rows.original_jp_summary** (assignment, L21412–L21412)
  - Signature: `original_jp_summary`
- **ImportFromXUATDialog._populate_rows.synopsis_key** (assignment, L21413–L21413)
  - Signature: `synopsis_key`
- **ImportFromXUATDialog._populate_rows.m_lookup** (assignment, L21423–L21423)
  - Signature: `m_lookup`
- **ImportFromXUATDialog._populate_rows.is_syn** (assignment, L21424–L21424)
  - Signature: `is_syn`
- **ImportFromXUATDialog._populate_rows.speaker_boxes** (assignment, L21443–L21443)
  - Signature: `speaker_boxes`
- **ImportFromXUATDialog._populate_rows.sp_lookup** (assignment, L21454–L21454)
  - Signature: `sp_lookup`
- **ImportFromXUATDialog._populate_rows.locked_indices** (assignment, L21455–L21455)
  - Signature: `locked_indices`
- **ImportFromXUATDialog._populate_rows.unlocked_indices** (assignment, L21456–L21456)
  - Signature: `unlocked_indices`
- **ImportFromXUATDialog._populate_rows.all_locked** (assignment, L21457–L21457)
  - Signature: `all_locked`
- **ImportFromXUATDialog._populate_rows.lock_badge** (assignment, L21458–L21458)
  - Signature: `lock_badge`
- **ImportFromXUATDialog._populate_rows.lock_badge** (assignment, L21460–L21460)
  - Signature: `lock_badge`
- **ImportFromXUATDialog._populate_rows.lock_badge** (assignment, L21462–L21462)
  - Signature: `lock_badge`
- **ImportFromXUATDialog._populate_rows.global_overrides** (assignment, L21487–L21487)
  - Signature: `global_overrides`
- **ImportFromXUATDialog._populate_rows.b_uid** (assignment, L21490–L21490)
  - Signature: `b_uid`
- **ImportFromXUATDialog._populate_rows.jp_key** (assignment, L21491–L21491)
  - Signature: `jp_key`
- **ImportFromXUATDialog._populate_rows.norm_k** (assignment, L21492–L21492)
  - Signature: `norm_k`
- **ImportFromXUATDialog._populate_rows.lookup** (assignment, L21493–L21493)
  - Signature: `lookup`
- **ImportFromXUATDialog._populate_rows.is_locked** (assignment, L21494–L21494)
  - Signature: `is_locked`
- **ImportFromXUATDialog._populate_rows.cand_idx** (assignment, L21496–L21496)
  - Signature: `cand_idx`
- **ImportFromXUATDialog._populate_rows.pref_val** (assignment, L21498–L21498)
  - Signature: `pref_val`
- **ImportFromXUATDialog._populate_rows.cand_idx** (assignment, L21501–L21501)
  - Signature: `cand_idx`
- **ImportFromXUATDialog._populate_rows.spk_label** (assignment, L21504–L21504)
  - Signature: `spk_label`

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
- Previous: `ImportFromXUATDialog._make_tristate_group_header.btn_group_sel` (L20985–L20993)
- Next: `ImportFromXUATDialog._bind_paired_box_events` (L21536–L21580)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 20981–21004
```text
            anchor="w",
        ).pack(side="left")

        none_ico = self._group_select_icons.get("none")
        btn_group_sel = ttk.Button(
            hdr,
            text="Select All",
            image=none_ico if none_ico else "",
            compound="none" if none_ico else "left",
            style="Small.TButton",
            width=3 if none_ico else 14,
            command=lambda gk=group_key: self._on_group_select_all(gk),
        )
        setattr(btn_group_sel, "_state_icons", dict(self._group_select_icons))
        btn_group_sel.pack(side="right", padx=(4, 2))
        create_tooltip(
            btn_group_sel,
            "No items selected — click to select all eligible rows in group (all filters)",
        )
        self._group_select_buttons[group_key] = btn_group_sel
        self._group_select_states[group_key] = "none"
        self._bind_mousewheel_recursive(hdr)
        return hdr

```
### After — source lines 21536–21559
```text
    def _bind_paired_box_events(self, txt: tk.Text, has_v: bool, has_h: bool) -> None:
        """Focus-gated inner vertical wheel & horizontal Shift+Wheel/drag; outer scroll otherwise."""
        def _on_press(event: tk.Event) -> None:
            self._focused_box_widget = txt
            try:
                txt.focus_set()
                if has_h:
                    txt.scan_mark(event.x, event.y)
            except Exception:
                pass

        def _on_drag(event: tk.Event) -> None:
            if self._focused_box_widget is txt and has_h:
                try:
                    txt.scan_dragto(event.x, event.y, gain=1)
                except Exception:
                    pass

        def _on_focus_out(_event: tk.Event) -> None:
            if self._focused_box_widget is txt:
                self._focused_box_widget = None

        def _on_wheel(event: tk.Event) -> str:
            if self._focused_box_widget is txt and has_v and getattr(event, "delta", 0):
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
