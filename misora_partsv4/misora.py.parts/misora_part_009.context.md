# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `9` — original lines `3883:1` to `4361:3`
- Original byte range: `[ 179309, 202551 )`
- Exact source file: `misora_part_009_L3883-L4361.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `function_statement`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `7594` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._build_search_bar`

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
### `MisoraApp._build_search_bar` (function, L3883–L4055)
```text
    def _build_search_bar(self) -> None:
        t = self.theme
        self.search_frame = self._tag_role(
            tk.Frame(self, bg=t["bg_panel"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "panel_box"
        )
        self.search_frame.pack(fill="x", padx=8, pady=(6, 4))
        # Start collapsed — Ctrl+F will show it; build it packed then immediately hide
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._build_search_bar** (function, L3883–L4055)
  - Signature: `def _build_search_bar(self) -> None:`
  - Calls: `MisoraApp._hide_replace_row`, `MisoraApp._sync_scope_widgets`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_hide_replace_row`, `_hide_search_bar`, `_replace_row_visible`, `_search_bar_visible`, `_sync_scope_widgets`, `_tag_role`, `btn_browse_search_folder`, `btn_cancel`, `btn_close_search`, `btn_find`, `btn_replace`, `btn_replace_all`, `cb_bdl`, `cb_case`, `cb_rx`, `cb_txt`, `cb_ws`, `folder_path_entry`, `folder_path_var`, `get_icon`, `ico_cancel`, `ico_close`, `ico_find`, `ico_replace`, `ico_replace_all`, `lbl_find`, `lbl_replace`, `on_browse_scope_path`, `on_cancel_search`, `on_replace_all`, `on_replace_next`, `on_start_search`, `rb_cur`, `rb_folder`, `rb_proj`, `replace_entry`, `replace_spacer`, `replace_var`, `row_replace`, `scope_var`, `search_entry`, `search_frame`, `search_grid`, `search_var`, `theme`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`
- **MisoraApp._build_search_bar.t** (assignment, L3884–L3884)
  - Signature: `t`
- **MisoraApp._build_search_bar.row2** (assignment, L3982–L3982)
  - Signature: `row2`
- **MisoraApp._show_replace_row** (function, L4057–L4066)
  - Signature: `def _show_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid`, `self.btn_replace_all.grid`, `self.lbl_replace.grid`, `self.replace_entry.grid`, `self.replace_spacer.grid`
  - Called by: `MisoraApp.on_show_replace`
  - `self`/`cls` attributes referenced: `_replace_row_visible`, `btn_replace`, `btn_replace_all`, `lbl_replace`, `replace_entry`, `replace_spacer`
- **MisoraApp._hide_replace_row** (function, L4068–L4077)
  - Signature: `def _hide_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid_remove`, `self.btn_replace_all.grid_remove`, `self.lbl_replace.grid_remove`, `self.replace_entry.grid_remove`, `self.replace_spacer.grid_remove`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp.on_show_find`
  - `self`/`cls` attributes referenced: `_replace_row_visible`, `btn_replace`, `btn_replace_all`, `lbl_replace`, `replace_entry`, `replace_spacer`
- **MisoraApp._build_main_panels** (function, L4082–L5659)
  - Signature: `def _build_main_panels(self) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._install_shortcuts_bindtag`, `MisoraApp._is_dark_color`, `MisoraApp._is_light_theme`, `MisoraApp._shift_hex`, `MisoraApp._switch_bottom_tab`, `MisoraApp._switch_dock_tab`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_active_ngui_color`, `_apply_active_ribbon_color`, `_apply_active_ribbon_gradient`, `_configure_editor_rich_tags`, `_dialogue_preview_win`, `_dock_pin_tooltip`, `_gd_canvas_win`, `_get_dialogue_font_tuple`, `_install_shortcuts_bindtag`, `_is_dark_color`, `_is_light_theme`, `_left_dock_tab`, `_left_dock_width`, `_on_as_mousewheel`, `_on_as_scrollbar`, `_on_continuous_copy`, `_on_continuous_cursor_moved`, `_on_continuous_cut_guard`, `_on_continuous_key_guard`, `_on_continuous_key_release`, `_on_continuous_paste_guard`, `_on_deselect_all_boxes`, `_on_dialogue_box_sel_toggle`, `_on_dialogue_key_down`, `_on_dialogue_key_up`, `_on_dialogue_preview_configure`, `_on_gd_mousewheel`, `_on_gd_scrollbar`, `_on_opened_files_click`, `_on_opened_files_right_click`, `_on_quick_edit_focus_out`, `_on_results_click`, `_on_results_right_click`, `_on_select_all_boxes`, `_on_size_dropdown_clicked`, `_on_speaker_dropdown_clicked`, `_on_speaker_enter`, `_on_speaker_escape`, `_on_speaker_focus_out`, `_on_speaker_key_release`, `_on_speaker_nav_down`, `_on_speaker_nav_up`, `_on_toggle_continuous_view`, `_on_toggle_pin_speaker`, `_on_toggle_preview_compiled`, `_on_toggle_select_box_mode`, `_preview_saved_editor_state`, `_qe_seg_widgets`, `_raw_edit_mode`, `_shift_hex`
- **MisoraApp._build_main_panels.t** (assignment, L4083–L4083)
  - Signature: `t`
- **MisoraApp._build_main_panels.d_fam** (assignment, L4084–L4084)
  - Signature: `d_fam`
- **MisoraApp._build_main_panels.d_sz** (assignment, L4085–L4085)
  - Signature: `d_sz`
- **MisoraApp._build_main_panels.r_sz** (assignment, L4086–L4086)
  - Signature: `r_sz`
- **MisoraApp._build_main_panels.u_sz** (assignment, L4087–L4087)
  - Signature: `u_sz`
- **MisoraApp._build_main_panels.left_header** (assignment, L4148–L4148)
  - Signature: `left_header`
- **MisoraApp._build_main_panels.res_scroll_y** (assignment, L4171–L4171)
  - Signature: `res_scroll_y`
- **MisoraApp._build_main_panels.res_scroll_x** (assignment, L4173–L4173)
  - Signature: `res_scroll_x`
- **MisoraApp._build_main_panels.files_header** (assignment, L4234–L4234)
  - Signature: `files_header`
- **MisoraApp._build_main_panels.files_scroll_y** (assignment, L4258–L4258)
  - Signature: `files_scroll_y`
- **MisoraApp._build_main_panels.files_scroll_x** (assignment, L4260–L4260)
  - Signature: `files_scroll_x`
- **MisoraApp._build_main_panels.right_frame** (assignment, L4297–L4297)
  - Signature: `right_frame`
- **MisoraApp._build_main_panels.top_view** (assignment, L4324–L4324)
  - Signature: `top_view`
- **MisoraApp._build_main_panels.gd_header** (assignment, L4328–L4328)
  - Signature: `gd_header`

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
- Previous: `MisoraApp._build_menu.help_menu` (L3871–L3871)
- Next: `MisoraApp._build_main_panels.dark_p` (L4603–L4603)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 3859–3882
```text
            selectcolor=t["misora_pink"],
        )
        self.debug_safety_menu.add_command(
            label="XUAT Cleanup & Archive Settings...",
            command=self._on_xuat_cleanup_settings_dialog,
        )
        self.debug_menu.add_cascade(label="Safety", menu=self.debug_safety_menu)
        self._all_menus.append(self.debug_safety_menu)

        menubar.add_cascade(label="Debug", menu=self.debug_menu)
        self._all_menus.append(self.debug_menu)

        help_menu = tk.Menu(menubar, tearoff=0, bg=t["bg_panel"], fg=panel_fg, activebackground=t["misora_pink"], activeforeground=accent_fg)
        help_menu.add_command(label="Support the Creator...", command=self.on_support_me)
        help_menu.add_separator()
        help_menu.add_command(label="About Misora: Story Editor", command=self.on_about)
        menubar.add_cascade(label="Help", menu=help_menu)
        self._all_menus.append(help_menu)

        self.config(menu=menubar)

    # -------------------------------------------------------------------------
    # Search & Replace Bar (Collapsible Notepad++ Style)
    # -------------------------------------------------------------------------
```
### After — source lines 4362–4385
```text
        self.var_dialogue_box_sel = tk.BooleanVar(master=self, value=False)
        self.cb_dialogue_select = self._tag_role(
            tk.Checkbutton(
                gd_header,
                text="Select Box",
                variable=self.var_dialogue_box_sel,
                command=self._on_dialogue_box_sel_toggle,
                font=("Segoe UI", max(8, u_sz - 2)),
                bg=t["bg_panel"],
                fg=t["fg_text"],
                activebackground=t["bg_panel"],
                selectcolor=t["bg_editor"],
                bd=0,
                cursor="hand2",
            ),
            "check_panel"
        )
        create_tooltip(self.cb_dialogue_select, "Select Active Box — Include or exclude the active box in multi-box actions")
        self.ico_box_select_all = self.get_icon("BoxSelectAll", (20, 20), dpi_aware=True)
        self.btn_select_all_boxes = ttk.Button(
            gd_header,
            text="All",
            image=self.ico_box_select_all if self.ico_box_select_all else "",
            compound="none" if self.ico_box_select_all else "left",
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
