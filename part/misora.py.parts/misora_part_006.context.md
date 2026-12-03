# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `6` — original lines `3438:1` to `4059:82`
- Original byte range: `[ 157853, 189592 )`
- Exact source file: `misora_part_006_L3438-L4059.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `section_comment`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `10136` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`

## Enclosing declaration headers
### `MisoraApp` (class, L708–L20590)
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

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._build_menu** (function, L3441–L3856)
  - Signature: `def _build_menu(self) -> None:`
  - Calls: `MisoraApp._sync_external_editor_menu`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_all_menus`, `_ext_editor_menu`, `_idx_clear_log`, `_idx_open_log`, `_idx_view_preview`, `_mtl_drawer_engine_vars`, `_on_app_exit`, `_on_clear_debug_log_file`, `_on_debug_settings_changed`, `_on_dnd_settings_dialog`, `_on_open_debug_log_file`, `_on_toggle_column_ruler`, `_on_toggle_continuous_view`, `_on_toggle_left_panel`, `_on_toggle_line_numbers`, `_on_toggle_ngui_ribbon`, `_on_toggle_preview_compiled`, `_on_toggle_xuat_safety_backup`, `_on_xuat_cleanup_settings_dialog`, `_reset_customization_defaults`, `_sync_debug_menu_states`, `_sync_edit_menu_states`, `_sync_external_editor_menu`, `_sync_recent_files_menu`, `config`, `debug_menu`, `debug_safety_menu`, `edit_menu`, `file_menu`, `mtl_engines_menu`, `on_about`, `on_apply_translation_clipboard`, `on_batch_translate`, `on_clean_archive_xuat`, `on_clear_dialogue_skeleton`, `on_clear_search`, `on_copy_ai_prompt`, `on_copy_script_triple_enter`, `on_export_script`, `on_force_open_file`, `on_import_from_xuat`, `on_import_script`, `on_insert_playername`, `on_insert_ruby`, `on_launch_datamine`, `on_next_box`, `on_open_ai_prompt_settings`, `on_open_auto_word_wrap`, `on_open_backups_folder`
- **MisoraApp._build_menu.t** (assignment, L3442–L3442)
  - Signature: `t`
- **MisoraApp._build_menu.panel_fg** (assignment, L3443–L3443)
  - Signature: `panel_fg`
- **MisoraApp._build_menu.accent_fg** (assignment, L3444–L3444)
  - Signature: `accent_fg`
- **MisoraApp._build_menu.menubar** (assignment, L3452–L3458)
  - Signature: `menubar`
- **MisoraApp._build_menu.file_menu** (assignment, L3461–L3461)
  - Signature: `file_menu`
- **MisoraApp._build_menu.view_menu** (assignment, L3520–L3520)
  - Signature: `view_menu`
- **MisoraApp._build_menu.tools_menu** (assignment, L3568–L3575)
  - Signature: `tools_menu`
- **MisoraApp._build_menu.search_menu** (assignment, L3588–L3588)
  - Signature: `search_menu`
- **MisoraApp._build_menu.cust_menu** (assignment, L3597–L3597)
  - Signature: `cust_menu`
- **MisoraApp._build_menu.preset_sub** (assignment, L3602–L3602)
  - Signature: `preset_sub`
- **MisoraApp._build_menu.folders_menu** (assignment, L3617–L3624)
  - Signature: `folders_menu`
- **MisoraApp._build_menu.translator_menu** (assignment, L3663–L3670)
  - Signature: `translator_menu`
- **MisoraApp._build_menu.datamine_menu** (assignment, L3730–L3737)
  - Signature: `datamine_menu`
- **MisoraApp._build_menu.cat_sub** (assignment, L3766–L3766)
  - Signature: `cat_sub`
- **MisoraApp._build_menu.lvl_sub** (assignment, L3785–L3785)
  - Signature: `lvl_sub`
- **MisoraApp._build_menu.help_menu** (assignment, L3849–L3849)
  - Signature: `help_menu`
- **MisoraApp._build_search_bar** (function, L3861–L4033)
  - Signature: `def _build_search_bar(self) -> None:`
  - Calls: `MisoraApp._hide_replace_row`, `MisoraApp._sync_scope_widgets`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_hide_replace_row`, `_hide_search_bar`, `_replace_row_visible`, `_search_bar_visible`, `_sync_scope_widgets`, `_tag_role`, `btn_browse_search_folder`, `btn_cancel`, `btn_close_search`, `btn_find`, `btn_replace`, `btn_replace_all`, `cb_bdl`, `cb_case`, `cb_rx`, `cb_txt`, `cb_ws`, `folder_path_entry`, `folder_path_var`, `get_icon`, `ico_cancel`, `ico_close`, `ico_find`, `ico_replace`, `ico_replace_all`, `lbl_find`, `lbl_replace`, `on_browse_scope_path`, `on_cancel_search`, `on_replace_all`, `on_replace_next`, `on_start_search`, `rb_cur`, `rb_folder`, `rb_proj`, `replace_entry`, `replace_spacer`, `replace_var`, `row_replace`, `scope_var`, `search_entry`, `search_frame`, `search_grid`, `search_var`, `theme`, `var_case`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_regex`
- **MisoraApp._build_search_bar.t** (assignment, L3862–L3862)
  - Signature: `t`
- **MisoraApp._build_search_bar.row2** (assignment, L3960–L3960)
  - Signature: `row2`
- **MisoraApp._show_replace_row** (function, L4035–L4044)
  - Signature: `def _show_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid`, `self.btn_replace_all.grid`, `self.lbl_replace.grid`, `self.replace_entry.grid`, `self.replace_spacer.grid`
  - Called by: `MisoraApp.on_show_replace`
  - `self`/`cls` attributes referenced: `_replace_row_visible`, `btn_replace`, `btn_replace_all`, `lbl_replace`, `replace_entry`, `replace_spacer`
- **MisoraApp._hide_replace_row** (function, L4046–L4055)
  - Signature: `def _hide_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid_remove`, `self.btn_replace_all.grid_remove`, `self.lbl_replace.grid_remove`, `self.replace_entry.grid_remove`, `self.replace_spacer.grid_remove`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp.on_show_find`
  - `self`/`cls` attributes referenced: `_replace_row_visible`, `btn_replace`, `btn_replace_all`, `lbl_replace`, `replace_entry`, `replace_spacer`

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
- Previous: `MisoraApp._apply_styles.heading_fg_hover` (L3408–L3408)
- Next: `MisoraApp._build_main_panels` (L4060–L5637)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 3414–3437
```text
            foreground=tree_fg,
            font=("Segoe UI", u_sz),
            rowheight=max(20, u_sz * 2),
        )
        style.map(
            "Treeview",
            background=[("selected", sel_bg)],
            foreground=[("selected", sel_fg)],
        )

        style.configure(
            "Treeview.Heading",
            background=heading_bg,
            foreground=heading_fg,
            font=("Segoe UI", u_sz, "bold"),
            relief="raised",
            borderwidth=1,
        )
        style.map(
            "Treeview.Heading",
            background=[("active", heading_hover)],
            foreground=[("active", heading_fg_hover)],
        )

```
### After — source lines 4060–4083
```text
    def _build_main_panels(self) -> None:
        t = self.theme
        d_fam = self.prefs["dialogue_font_family"]
        d_sz = int(self.prefs["dialogue_font_size"])
        r_sz = int(self.prefs["raw_font_size"])
        u_sz = int(self.prefs["ui_font_size"])

        self.h_paned = self._tag_role(
            tk.PanedWindow(
                self,
                orient=tk.HORIZONTAL,
                bg=t["border"],
                sashwidth=6,
                sashrelief="flat",
                opaqueresize=False
            ),
            "sash"
        )
        self.h_paned.pack(fill="both", expand=True, padx=8, pady=4)

        # LEFT PANEL: Upgraded Dual-Tab Dock (Search Results & Opened Files Cache #3B)
        self.left_frame = self._tag_role(tk.Frame(self.h_paned, bg=t["bg_panel"]), "panel")
        self.h_paned.add(self.left_frame, minsize=160, width=self._left_dock_width, stretch="never")

```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
