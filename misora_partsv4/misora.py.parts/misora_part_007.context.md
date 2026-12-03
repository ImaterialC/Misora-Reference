# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `7` — original lines `2996:1` to `3459:3`
- Original byte range: `[ 140369, 159041 )`
- Exact source file: `misora_part_007_L2996-L3459.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `section_comment`; cut after: `section_comment`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5489` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`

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

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._set_project_folder** (function, L2999–L3007)
  - Signature: `def _set_project_folder(self, folder: Union[str, Path]) -> None:`
  - Calls: `MisoraApp._refresh_xuat_index_async`, `MisoraApp._resolve_xuat_text_root`
  - Called by: `MisoraApp._detect_environment`, `MisoraApp._on_folder_path_var_trace`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_start_search`
  - `self`/`cls` attributes referenced: `_refresh_xuat_index_async`, `_resolve_xuat_text_root`, `bepinex_project_folder`, `project_folder`, `xuat_search_roots`
- **MisoraApp._set_project_folder.p** (assignment, L3001–L3001)
  - Signature: `p`
- **MisoraApp._set_project_folder.xuat_dir** (assignment, L3004–L3004)
  - Signature: `xuat_dir`
- **MisoraApp._resolve_xuat_text_root** (function, L3009–L3022)
  - Signature: `def _resolve_xuat_text_root(self, proj_dir: Optional[Path]) -> Optional[Path]:`
  - Calls: `c.is_dir`, `proj_dir.is_dir`
  - Called by: `MisoraApp._set_project_folder`
- **MisoraApp._resolve_xuat_text_root.candidates** (assignment, L3013–L3018)
  - Signature: `candidates`
- **MisoraApp._resolve_project_search_roots** (function, L3024–L3059)
  - Signature: `def _resolve_project_search_roots(self, proj_dir: Optional[Path]) -> List[Path]:`
  - Calls: `Path`, `Path.exists`, `base.is_dir`, `p.is_dir`, `p.name.lower`, `r_dir.is_dir`, `roots.append`, `t_dir.is_dir`
  - Called by: `MisoraApp.on_start_search`
- **MisoraApp._resolve_project_search_roots.p** (assignment, L3032–L3032)
  - Signature: `p`
- **MisoraApp._resolve_project_search_roots.sub_bases** (assignment, L3035–L3039)
  - Signature: `sub_bases`
- **MisoraApp._resolve_project_search_roots.t_dir** (assignment, L3042–L3042)
  - Signature: `t_dir`
- **MisoraApp._resolve_project_search_roots.r_dir** (assignment, L3043–L3043)
  - Signature: `r_dir`
- **MisoraApp._resolve_project_search_roots.roots** (assignment, L3044–L3044)
  - Signature: `roots`
- **MisoraApp._detect_environment** (function, L3061–L3089)
  - Signature: `def _detect_environment(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_set_project_folder`, `notepadpp_path`, `project_folder`
- **MisoraApp._detect_environment.candidates** (assignment, L3063–L3066)
  - Signature: `candidates`
- **MisoraApp._detect_environment.active_proj** (assignment, L3067–L3067)
  - Signature: `active_proj`
- **MisoraApp._detect_environment.found_proj** (assignment, L3071–L3071)
  - Signature: `found_proj`
- **MisoraApp._detect_environment.found_proj** (assignment, L3074–L3074)
  - Signature: `found_proj`
- **MisoraApp._detect_environment.candidate** (assignment, L3086–L3086)
  - Signature: `candidate`
- **MisoraApp._get_backup_dir** (function, L3091–L3099)
  - Signature: `def _get_backup_dir(self) -> Path:`
  - Calls: `Path`, `default_bak.mkdir`, `p.mkdir`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_open_backups_folder`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
  - `self`/`cls` attributes referenced: `backup_folder`
- **MisoraApp._get_backup_dir.p** (assignment, L3094–L3094)
  - Signature: `p`
- **MisoraApp._get_backup_dir.default_bak** (assignment, L3097–L3097)
  - Signature: `default_bak`
- **MisoraApp._apply_styles** (function, L3101–L3458)
  - Signature: `def _apply_styles(self) -> None:`
  - Calls: `MisoraApp._apply_styles._configure_toggle_style`, `MisoraApp._is_dark_color`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp.__init__`, `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_is_dark_color`, `_shift_hex`, `prefs`, `theme`
- **MisoraApp._apply_styles.t** (assignment, L3103–L3103)
  - Signature: `t`
- **MisoraApp._apply_styles.u_sz** (assignment, L3104–L3104)
  - Signature: `u_sz`
- **MisoraApp._apply_styles.dark_panel** (assignment, L3105–L3105)
  - Signature: `dark_panel`
- **MisoraApp._apply_styles.fg_on_dark** (assignment, L3108–L3108)
  - Signature: `fg_on_dark`
- **MisoraApp._apply_styles.fg_on_panel** (assignment, L3109–L3109)
  - Signature: `fg_on_panel`
- **MisoraApp._apply_styles.fg_on_editor** (assignment, L3110–L3110)
  - Signature: `fg_on_editor`
- **MisoraApp._apply_styles.accent_bg** (assignment, L3112–L3112)
  - Signature: `accent_bg`
- **MisoraApp._apply_styles.accent_hover** (assignment, L3113–L3113)
  - Signature: `accent_hover`
- **MisoraApp._apply_styles.accent_press** (assignment, L3114–L3114)
  - Signature: `accent_press`
- **MisoraApp._apply_styles.fg_accent** (assignment, L3115–L3115)
  - Signature: `fg_accent`
- **MisoraApp._apply_styles.fg_accent_hover** (assignment, L3116–L3116)
  - Signature: `fg_accent_hover`
- **MisoraApp._apply_styles.fg_accent_press** (assignment, L3117–L3117)
  - Signature: `fg_accent_press`
- **MisoraApp._apply_styles.btn_bg** (assignment, L3119–L3119)
  - Signature: `btn_bg`
- **MisoraApp._apply_styles.btn_hover** (assignment, L3120–L3120)
  - Signature: `btn_hover`
- **MisoraApp._apply_styles.btn_press** (assignment, L3121–L3121)
  - Signature: `btn_press`
- **MisoraApp._apply_styles.fg_btn** (assignment, L3122–L3122)
  - Signature: `fg_btn`
- **MisoraApp._apply_styles.fg_btn_hover** (assignment, L3123–L3123)
  - Signature: `fg_btn_hover`
- **MisoraApp._apply_styles.fg_btn_press** (assignment, L3124–L3124)
  - Signature: `fg_btn_press`
- **MisoraApp._apply_styles.small_bg** (assignment, L3126–L3126)
  - Signature: `small_bg`
- **MisoraApp._apply_styles.fg_small** (assignment, L3127–L3127)
  - Signature: `fg_small`
- **MisoraApp._apply_styles.hl_bg** (assignment, L3129–L3129)
  - Signature: `hl_bg`
- **MisoraApp._apply_styles.fg_hl** (assignment, L3130–L3130)
  - Signature: `fg_hl`
- **MisoraApp._apply_styles.style** (assignment, L3132–L3132)
  - Signature: `style`
- **MisoraApp._apply_styles.ind_bg_unsel** (assignment, L3148–L3148)
  - Signature: `ind_bg_unsel`
- **MisoraApp._apply_styles.ind_fg_unsel** (assignment, L3149–L3149)
  - Signature: `ind_fg_unsel`
- **MisoraApp._apply_styles.ind_bg_sel** (assignment, L3150–L3150)
  - Signature: `ind_bg_sel`
- **MisoraApp._apply_styles.ind_fg_sel** (assignment, L3151–L3151)
  - Signature: `ind_fg_sel`
- **MisoraApp._apply_styles.ind_bg_dis** (assignment, L3152–L3152)
  - Signature: `ind_bg_dis`
- **MisoraApp._apply_styles.ind_fg_dis** (assignment, L3153–L3153)
  - Signature: `ind_fg_dis`
- **MisoraApp._apply_styles._configure_toggle_style** (function, L3155–L3201)
  - Signature: `def _configure_toggle_style(              style_name: str,              surface_bg: str,              fg_norm: str,              fg_act: str,              font_spec: Tuple[Any, ...],          ) -> None:`
  - Calls: `_wcag_muted_fg`, `style.configure`, `style.map`
  - Called by: `MisoraApp._apply_styles`
- **MisoraApp._apply_styles._configure_toggle_style.fg_dis** (assignment, L3162–L3162)
  - Signature: `fg_dis`
- **MisoraApp._apply_styles.accent_panel_fg,_ensure_contrast_fg** (assignment, L3203–L3203)
  - Signature: `accent_panel_fg, _ensure_contrast_fg`
- **MisoraApp._apply_styles.accent_panel_hover** (assignment, L3204–L3204)
  - Signature: `accent_panel_hover`
- **MisoraApp._apply_styles.panel_hover_fg** (assignment, L3205–L3205)
  - Signature: `panel_hover_fg`
- **MisoraApp._apply_styles.dark_hover_fg** (assignment, L3206–L3206)
  - Signature: `dark_hover_fg`
- **MisoraApp._apply_styles.tree_bg** (assignment, L3423–L3423)
  - Signature: `tree_bg`
- **MisoraApp._apply_styles.tree_fg** (assignment, L3424–L3424)
  - Signature: `tree_fg`
- **MisoraApp._apply_styles.sel_bg** (assignment, L3425–L3425)
  - Signature: `sel_bg`
- **MisoraApp._apply_styles.sel_fg** (assignment, L3426–L3426)
  - Signature: `sel_fg`
- **MisoraApp._apply_styles.heading_bg** (assignment, L3427–L3427)
  - Signature: `heading_bg`
- **MisoraApp._apply_styles.heading_fg** (assignment, L3428–L3428)
  - Signature: `heading_fg`
- **MisoraApp._apply_styles.heading_hover** (assignment, L3429–L3429)
  - Signature: `heading_hover`
- **MisoraApp._apply_styles.heading_fg_hover** (assignment, L3430–L3430)
  - Signature: `heading_fg_hover`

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
- Previous: `MisoraApp._process_opened_folder.opened` (L2969–L2969)
- Next: `MisoraApp._build_menu` (L3463–L3878)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 2972–2995
```text
                    # When all files are opened into tabs, switch scope to Current File(s)
                    self.scope_var.set("current")
                    self._sync_scope_widgets()
                    self._save_user_prefs(silent=True)
                    self.lbl_status.config(
                        text=f"Opened {opened} file(s) into tabs. Search scope set to Current File(s)."
                    )
                else:
                    self.lbl_status.config(text=f"{source_label} cancelled by user.")
            elif ans is False:
                # "No" = Set search scope to this folder only (open nothing)
                self.selected_search_folder = folder
                self.folder_path_var.set(str(folder))
                self.scope_var.set("folder")
                self._sync_scope_widgets()
                self._save_user_prefs(silent=True)
                self.lbl_status.config(
                    text=f"Search scope set to folder: '{folder.name}' ({len(story_files)} story file(s) found). No files opened."
                )
                self.show_toast(f"Search folder set to: {folder.name}")
            else:
                # "Cancel" = Abort: do nothing, touch nothing!
                self.lbl_status.config(text=f"{source_label} cancelled. No changes made.")

```
### After — source lines 3460–3483
```text
    # -------------------------------------------------------------------------
    # Menu Bar (Includes NGUI Glossary Top-Level Menu #6 & Debug Menu #14)
    # -------------------------------------------------------------------------
    def _build_menu(self) -> None:
        t = self.theme
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        accent_fg = best_contrast_fg(t["misora_pink"])

        self.var_continuous_view = tk.BooleanVar(master=self, value=False)
        self.var_preview_compiled = tk.BooleanVar(master=self, value=False)
        self.var_show_ngui_ribbon = tk.BooleanVar(master=self, value=getattr(self, "_saved_show_ngui_ribbon", False))
        self.var_show_left_panel = tk.BooleanVar(master=self, value=True)
        self._all_menus: List[tk.Menu] = []

        menubar = tk.Menu(
            self,
            bg=t["bg_panel"],
            fg=panel_fg,
            activebackground=t["misora_pink"],
            activeforeground=accent_fg,
        )
        self._all_menus.append(menubar)

        self.file_menu = file_menu = tk.Menu(menubar, tearoff=0, bg=t["bg_panel"], fg=panel_fg, activebackground=t["misora_pink"], activeforeground=accent_fg)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
