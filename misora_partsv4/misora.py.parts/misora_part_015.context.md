# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `15` — original lines `6830:1` to `7304:3`
- Original byte range: `[ 312484, 333988 )`
- Exact source file: `misora_part_015_L6830-L7304.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `section_comment`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6767` (heuristic only; not model-tokenizer exact)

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
- **MisoraApp._build_side_drawer** (function, L6833–L6895)
  - Signature: `def _build_side_drawer(self) -> None:`
  - Calls: `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_mtl_tab`, `MisoraApp._switch_side_drawer_tab`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_build_customize_tab`, `_build_glossary_tab`, `_build_mtl_tab`, `_close_side_drawer`, `_switch_side_drawer_tab`, `_tag_role`, `_toggle_side_drawer_pin`, `btn_close_drawer`, `btn_drawer_pin`, `btn_tab_customize`, `btn_tab_glossary`, `btn_tab_mtl`, `h_paned`, `side_drawer`, `tab_customize_frame`, `tab_glossary_frame`, `tab_mtl_frame`, `theme`
- **MisoraApp._build_side_drawer.t** (assignment, L6835–L6835)
  - Signature: `t`
- **MisoraApp._build_side_drawer.drawer_top** (assignment, L6838–L6838)
  - Signature: `drawer_top`
- **MisoraApp._build_customize_tab** (function, L6897–L7119)
  - Signature: `def _build_customize_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._detect_active_preset_name`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
  - `self`/`cls` attributes referenced: `_detect_active_preset_name`, `_on_font_pref_changed`, `_open_fonts_folder`, `_refresh_custom_fonts`, `_reset_customization_defaults`, `_tag_role`, `_theme_hex_vars`, `_theme_swatch_buttons`, `btn_apply_preset`, `btn_open_fonts_folder`, `btn_refresh_fonts`, `btn_reset_custom`, `cb_custom_font`, `cb_font`, `cb_preset`, `font_manager`, `prefs`, `theme`, `var_custom_font`, `var_dlg_font_sz`, `var_font_family`, `var_preset`, `var_raw_font_sz`, `var_ui_font_sz`
- **MisoraApp._build_customize_tab.t** (assignment, L6899–L6899)
  - Signature: `t`
- **MisoraApp._build_customize_tab.wrap** (assignment, L6900–L6900)
  - Signature: `wrap`
- **MisoraApp._build_customize_tab.canvas** (assignment, L6903–L6903)
  - Signature: `canvas`
- **MisoraApp._build_customize_tab.vscroll** (assignment, L6904–L6904)
  - Signature: `vscroll`
- **MisoraApp._build_customize_tab.body** (assignment, L6909–L6909)
  - Signature: `body`
- **MisoraApp._build_customize_tab.win_id** (assignment, L6910–L6910)
  - Signature: `win_id`
- **MisoraApp._build_customize_tab.fam_row** (assignment, L6920–L6920)
  - Signature: `fam_row`
- **MisoraApp._build_customize_tab.cur_font_pref** (assignment, L6924–L6924)
  - Signature: `cur_font_pref`
- **MisoraApp._build_customize_tab.preset_init** (assignment, L6925–L6925)
  - Signature: `preset_init`
- **MisoraApp._build_customize_tab.custom_row** (assignment, L6961–L6961)
  - Signature: `custom_row`
- **MisoraApp._build_customize_tab.custom_vals** (assignment, L6964–L6964)
  - Signature: `custom_vals`
- **MisoraApp._build_customize_tab.custom_init** (assignment, L6965–L6965)
  - Signature: `custom_init`
- **MisoraApp._build_customize_tab.custom_btn_row** (assignment, L6978–L6978)
  - Signature: `custom_btn_row`
- **MisoraApp._build_customize_tab.font_rows** (assignment, L7001–L7005)
  - Signature: `font_rows`
- **MisoraApp._build_customize_tab.r** (assignment, L7007–L7007)
  - Signature: `r`
- **MisoraApp._build_customize_tab.sb** (assignment, L7010–L7023)
  - Signature: `sb`
- **MisoraApp._build_customize_tab.preset_row** (assignment, L7033–L7033)
  - Signature: `preset_row`
- **MisoraApp._build_customize_tab.color_specs** (assignment, L7060–L7069)
  - Signature: `color_specs`
- **MisoraApp._build_customize_tab.row** (assignment, L7072–L7072)
  - Signature: `row`
- **MisoraApp._build_customize_tab.swatch** (assignment, L7077–L7086)
  - Signature: `swatch`
- **MisoraApp._build_customize_tab.hvar** (assignment, L7090–L7090)
  - Signature: `hvar`
- **MisoraApp._build_customize_tab.hex_ent** (assignment, L7092–L7105)
  - Signature: `hex_ent`
- **MisoraApp._build_customize_tab.btn_row** (assignment, L7110–L7110)
  - Signature: `btn_row`
- **MisoraApp._build_glossary_tab** (function, L7121–L7194)
  - Signature: `def _build_glossary_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._render_glossary_list`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
  - `self`/`cls` attributes referenced: `_insert_selected_glossary_tag`, `_on_glossary_click`, `_on_glossary_double_click`, `_render_glossary_list`, `_tag_role`, `btn_insert_glossary`, `ent_glossary_filter`, `prefs`, `theme`, `txt_glossary`, `var_glossary_filter`
- **MisoraApp._build_glossary_tab.t** (assignment, L7123–L7123)
  - Signature: `t`
- **MisoraApp._build_glossary_tab.u_sz** (assignment, L7124–L7124)
  - Signature: `u_sz`
- **MisoraApp._build_glossary_tab.filter_row** (assignment, L7126–L7126)
  - Signature: `filter_row`
- **MisoraApp._build_glossary_tab.list_wrap** (assignment, L7148–L7148)
  - Signature: `list_wrap`
- **MisoraApp._build_glossary_tab.g_scroll** (assignment, L7151–L7151)
  - Signature: `g_scroll`
- **MisoraApp._build_glossary_tab.ins_bar** (assignment, L7182–L7182)
  - Signature: `ins_bar`
- **MisoraApp._open_side_drawer** (function, L7196–L7206)
  - Signature: `def _open_side_drawer(self, tab: str = "customize") -> None:`
  - Calls: `MisoraApp._switch_side_drawer_tab`
  - Called by: `MisoraApp._toggle_side_drawer`
  - `self`/`cls` attributes referenced: `_side_drawer_visible`, `_switch_side_drawer_tab`, `h_paned`, `side_drawer`
- **MisoraApp._open_side_drawer.panes** (assignment, L7201–L7201)
  - Signature: `panes`
- **MisoraApp._close_side_drawer** (function, L7208–L7217)
  - Signature: `def _close_side_drawer(self) -> None:`
  - Calls: `hasattr`, `self.h_paned.forget`, `self.h_paned.panes`, `self.h_paned.winfo_exists`, `self.side_drawer.winfo_exists`, `str`
  - Called by: `MisoraApp._toggle_side_drawer`, `MisoraApp.on_import_from_xuat`
  - `self`/`cls` attributes referenced: `_side_drawer_visible`, `h_paned`, `side_drawer`
- **MisoraApp._close_side_drawer.panes** (assignment, L7214–L7214)
  - Signature: `panes`
- **MisoraApp._toggle_side_drawer** (function, L7219–L7223)
  - Signature: `def _toggle_side_drawer(self, tab: str) -> None:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._open_side_drawer`
  - Called by: `MisoraApp.on_open_translator_assistant`
  - `self`/`cls` attributes referenced: `_close_side_drawer`, `_open_side_drawer`, `_side_drawer_tab`, `_side_drawer_visible`
- **MisoraApp._switch_side_drawer_tab** (function, L7225–L7251)
  - Signature: `def _switch_side_drawer_tab(self, tab: str) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._build_side_drawer`, `MisoraApp._open_side_drawer`
  - `self`/`cls` attributes referenced: `_refresh_mtl_drawer_box`, `_side_drawer_tab`, `btn_tab_customize`, `btn_tab_glossary`, `btn_tab_mtl`, `tab_customize_frame`, `tab_glossary_frame`, `tab_mtl_frame`
- **MisoraApp._on_font_pref_changed** (function, L7253–L7280)
  - Signature: `def _on_font_pref_changed(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `prefs`, `var_custom_font`, `var_dlg_font_sz`, `var_font_family`, `var_raw_font_sz`, `var_ui_font_sz`
- **MisoraApp._on_font_pref_changed.fam** (assignment, L7255–L7255)
  - Signature: `fam`
- **MisoraApp._on_font_pref_changed.d_sz** (assignment, L7259–L7259)
  - Signature: `d_sz`
- **MisoraApp._on_font_pref_changed.d_sz** (assignment, L7261–L7261)
  - Signature: `d_sz`
- **MisoraApp._on_font_pref_changed.r_sz** (assignment, L7265–L7265)
  - Signature: `r_sz`
- **MisoraApp._on_font_pref_changed.r_sz** (assignment, L7267–L7267)
  - Signature: `r_sz`
- **MisoraApp._on_font_pref_changed.u_sz** (assignment, L7271–L7271)
  - Signature: `u_sz`
- **MisoraApp._on_font_pref_changed.u_sz** (assignment, L7273–L7273)
  - Signature: `u_sz`
- **MisoraApp._on_custom_font_selected** (function, L7282–L7290)
  - Signature: `def _on_custom_font_selected(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `prefs`, `var_custom_font`
- **MisoraApp._on_custom_font_selected.fam** (assignment, L7286–L7286)
  - Signature: `fam`
- **MisoraApp._refresh_custom_fonts** (function, L7292–L7303)
  - Signature: `def _refresh_custom_fonts(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_apply_theme_and_fonts_live`, `cb_custom_font`, `font_manager`, `set_status`, `show_toast`
- **MisoraApp._refresh_custom_fonts.fams** (assignment, L7296–L7296)
  - Signature: `fams`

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
- Previous: `MisoraApp._insert_compiled_ngui_text.last_idx` (L6820–L6820)
- Next: `MisoraApp._open_fonts_folder` (L7305–L7315)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 6806–6829
```text
                elif tok_low in ("[c]", "[/c]", "[/url]") or tok_low.startswith("[url="):
                    pass
                elif tok == "[-]":
                    if color_stack:
                        color_stack.pop()
                elif m.group(4) is not None:
                    c1 = "#" + m.group(4).lower()[:6]
                    c2 = ("#" + m.group(5).lower()[:6]) if m.group(5) else None
                    color_stack.append((c1, c2))
                elif tok in ("{playername}", "{0}"):
                    widget.insert(mark_name, "{playername}", base_tags + ("compiled_player",))
                else:
                    emit_styled_run(tok)

                last_idx = m.end()

            if last_idx < len(raw_text):
                emit_styled_run(raw_text[last_idx:])
        finally:
            try:
                widget.mark_unset(mark_name)
            except Exception:
                pass

```
### After — source lines 7305–7328
```text
    def _open_fonts_folder(self) -> None:
        """Create assets/fonts/ if missing and open it in the file explorer."""
        fonts_dir = SCRIPT_DIR / "assets" / "fonts"
        try:
            fonts_dir.mkdir(parents=True, exist_ok=True)
            if sys.platform == "win32":
                os.startfile(str(fonts_dir))
            else:
                self.set_status(f"Fonts folder: {fonts_dir}")
        except Exception as exc:
            self.set_status(f"Could not open fonts folder: {exc}", is_error=True)

    def _adjust_dialogue_font_size(self, delta: int) -> None:
        cur = int(self.prefs["dialogue_font_size"])
        new_sz = max(8, min(28, cur + delta))
        self.prefs["dialogue_font_size"] = new_sz
        if hasattr(self, "var_dlg_font_sz"):
            self.var_dlg_font_sz.set(new_sz)
        self._apply_theme_and_fonts_live(save=True)

    def _pick_theme_color(self, key: str) -> None:
        cur = self.theme.get(key, "#ffffff")
        chosen = colorchooser.askcolor(color=cur, title=f"Select Color ({key})", parent=self)
        if chosen and chosen[1]:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
