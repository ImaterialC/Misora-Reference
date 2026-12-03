# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `12` — original lines `5354:1` to `5844:3`
- Original byte range: `[ 246662, 267366 )`
- Exact source file: `misora_part_012_L5354-L5844.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `function_statement`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6328` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._build_main_panels`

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
### `MisoraApp._build_main_panels` (function, L4082–L5659)
```text
    def _build_main_panels(self) -> None:
        t = self.theme
        d_fam = self.prefs["dialogue_font_family"]
        d_sz = int(self.prefs["dialogue_font_size"])
        r_sz = int(self.prefs["raw_font_size"])
        u_sz = int(self.prefs["ui_font_size"])

        self.h_paned = self._tag_role(
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._build_main_panels** (function, L4082–L5659)
  - Signature: `def _build_main_panels(self) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._install_shortcuts_bindtag`, `MisoraApp._is_dark_color`, `MisoraApp._is_light_theme`, `MisoraApp._shift_hex`, `MisoraApp._switch_bottom_tab`, `MisoraApp._switch_dock_tab`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_active_ngui_color`, `_apply_active_ribbon_color`, `_apply_active_ribbon_gradient`, `_configure_editor_rich_tags`, `_dialogue_preview_win`, `_dock_pin_tooltip`, `_gd_canvas_win`, `_get_dialogue_font_tuple`, `_install_shortcuts_bindtag`, `_is_dark_color`, `_is_light_theme`, `_left_dock_tab`, `_left_dock_width`, `_on_as_mousewheel`, `_on_as_scrollbar`, `_on_continuous_copy`, `_on_continuous_cursor_moved`, `_on_continuous_cut_guard`, `_on_continuous_key_guard`, `_on_continuous_key_release`, `_on_continuous_paste_guard`, `_on_deselect_all_boxes`, `_on_dialogue_box_sel_toggle`, `_on_dialogue_key_down`, `_on_dialogue_key_up`, `_on_dialogue_preview_configure`, `_on_gd_mousewheel`, `_on_gd_scrollbar`, `_on_opened_files_click`, `_on_opened_files_right_click`, `_on_quick_edit_focus_out`, `_on_results_click`, `_on_results_right_click`, `_on_select_all_boxes`, `_on_size_dropdown_clicked`, `_on_speaker_dropdown_clicked`, `_on_speaker_enter`, `_on_speaker_escape`, `_on_speaker_focus_out`, `_on_speaker_key_release`, `_on_speaker_nav_down`, `_on_speaker_nav_up`, `_on_toggle_continuous_view`, `_on_toggle_pin_speaker`, `_on_toggle_preview_compiled`, `_on_toggle_select_box_mode`, `_preview_saved_editor_state`, `_qe_seg_widgets`, `_raw_edit_mode`, `_shift_hex`
- **MisoraApp._build_main_panels.bottom_view** (assignment, L5466–L5466)
  - Signature: `bottom_view`
- **MisoraApp._build_main_panels.qe_header** (assignment, L5503–L5503)
  - Signature: `qe_header`
- **MisoraApp._build_main_panels.qe_editor_fg** (assignment, L5524–L5524)
  - Signature: `qe_editor_fg`
- **MisoraApp._build_main_panels.qe_hl_fg** (assignment, L5525–L5525)
  - Signature: `qe_hl_fg`
- **MisoraApp._build_main_panels.raw_header** (assignment, L5574–L5574)
  - Signature: `raw_header`
- **MisoraApp._build_main_panels.raw_container** (assignment, L5633–L5633)
  - Signature: `raw_container`
- **MisoraApp._build_main_panels.raw_scroll_y** (assignment, L5636–L5636)
  - Signature: `raw_scroll_y`
- **MisoraApp._build_main_panels.raw_scroll_x** (assignment, L5638–L5638)
  - Signature: `raw_scroll_x`
- **MisoraApp._on_debug_settings_changed** (function, L5664–L5675)
  - Signature: `def _on_debug_settings_changed(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `logger`, `var_log_categories`, `var_log_level`, `var_log_to_file`
- **MisoraApp._on_debug_settings_changed.cats** (assignment, L5665–L5665)
  - Signature: `cats`
- **MisoraApp._sync_debug_menu_states** (function, L5677–L5683)
  - Signature: `def _sync_debug_menu_states(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `self.debug_menu.entryconfig`
  - `self`/`cls` attributes referenced: `_idx_clear_log`, `_idx_open_log`, `debug_menu`
- **MisoraApp._sync_debug_menu_states.exists_state** (assignment, L5678–L5678)
  - Signature: `exists_state`
- **MisoraApp._on_open_debug_log_file** (function, L5685–L5695)
  - Signature: `def _on_open_debug_log_file(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `messagebox.showinfo`, `os.startfile`, `self.logger.error`, `str`, `subprocess.Popen`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._on_clear_debug_log_file** (function, L5697–L5700)
  - Signature: `def _on_clear_debug_log_file(self) -> None:`
  - Calls: `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `logger`, `show_toast`
- **MisoraApp._on_speaker_dropdown_clicked** (function, L5705–L5753)
  - Signature: `def _on_speaker_dropdown_clicked(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `btn_speaker_dropdown`, `current_doc`, `theme`
- **MisoraApp._on_speaker_dropdown_clicked.counts** (assignment, L5714–L5714)
  - Signature: `counts`
- **MisoraApp._on_speaker_dropdown_clicked.sp** (assignment, L5716–L5716)
  - Signature: `sp`
- **MisoraApp._on_speaker_dropdown_clicked.t** (assignment, L5719–L5719)
  - Signature: `t`
- **MisoraApp._on_speaker_dropdown_clicked.panel_fg** (assignment, L5720–L5720)
  - Signature: `panel_fg`
- **MisoraApp._on_speaker_dropdown_clicked.menu** (assignment, L5721–L5728)
  - Signature: `menu`
- **MisoraApp._on_speaker_dropdown_clicked.actors** (assignment, L5730–L5730)
  - Signature: `actors`
- **MisoraApp._on_speaker_dropdown_clicked.cnt** (assignment, L5732–L5732)
  - Signature: `cnt`
- **MisoraApp._on_speaker_dropdown_clicked.narr_cnt** (assignment, L5739–L5739)
  - Signature: `narr_cnt`
- **MisoraApp._on_speaker_dropdown_clicked.x** (assignment, L5749–L5749)
  - Signature: `x`
- **MisoraApp._on_speaker_dropdown_clicked.y** (assignment, L5750–L5750)
  - Signature: `y`
- **MisoraApp._jump_to_speaker** (function, L5755–L5789)
  - Signature: `def _jump_to_speaker(self, speaker_name: str) -> Optional[int]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_close_speaker_autocomplete`, `_focus_continuous_box`, `_update_views`, `current_box_idx`, `current_doc`, `is_box0_active`, `show_toast`, `var_continuous_view`
- **MisoraApp._jump_to_speaker.matching_indices** (assignment, L5761–L5763)
  - Signature: `matching_indices`
- **MisoraApp._jump_to_speaker.disp** (assignment, L5764–L5764)
  - Signature: `disp`
- **MisoraApp._jump_to_speaker.on_same_speaker** (assignment, L5769–L5773)
  - Signature: `on_same_speaker`
- **MisoraApp._jump_to_speaker.next_idx** (assignment, L5775–L5775)
  - Signature: `next_idx`
- **MisoraApp._jump_to_speaker.next_idx** (assignment, L5777–L5777)
  - Signature: `next_idx`
- **MisoraApp._jump_to_speaker.occ_pos** (assignment, L5786–L5786)
  - Signature: `occ_pos`
- **MisoraApp._jump_to_speaker.occ_total** (assignment, L5787–L5787)
  - Signature: `occ_total`
- **MisoraApp._is_widget_in_speaker_popup** (function, L5791–L5806)
  - Signature: `def _is_widget_in_speaker_popup(self, widget: Optional[tk.Misc]) -> bool:`
  - Calls: `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_focus_out_deferred`
- **MisoraApp._is_widget_in_speaker_popup.popup** (assignment, L5793–L5793)
  - Signature: `popup`
- **MisoraApp._is_widget_in_speaker_popup.cur** (assignment, L5801–L5801)
  - Signature: `cur`
- **MisoraApp._is_widget_in_speaker_popup.cur** (assignment, L5805–L5805)
  - Signature: `cur`
- **MisoraApp._is_speaker_popup_open** (function, L5808–L5815)
  - Signature: `def _is_speaker_popup_open(self) -> bool:`
  - Calls: `bool`, `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`, `MisoraApp._on_speaker_nav_up`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._is_speaker_popup_open.popup** (assignment, L5809–L5809)
  - Signature: `popup`
- **MisoraApp._get_speaker_autocomplete_candidates** (function, L5817–L5843)
  - Signature: `def _get_speaker_autocomplete_candidates(self, filter_text: str) -> List[Tuple[str, str]]:`
  - Calls: `items.append`, `label.lower`, `lbl_l.startswith`, `prefix_hits.append`, `seen_vals.add`, `self.current_doc.actors`, `set`, `sorted`, `strip`, `strip.lower`, `substr_hits.append`, `val.lower`, `val_l.startswith`
  - Called by: `MisoraApp._refresh_speaker_autocomplete`
  - `self`/`cls` attributes referenced: `current_doc`
- **MisoraApp._get_speaker_autocomplete_candidates.items** (assignment, L5819–L5819)
  - Signature: `items`
- **MisoraApp._get_speaker_autocomplete_candidates.seen_vals** (assignment, L5820–L5820)
  - Signature: `seen_vals`
- **MisoraApp._get_speaker_autocomplete_candidates.q** (assignment, L5830–L5830)
  - Signature: `q`
- **MisoraApp._get_speaker_autocomplete_candidates.prefix_hits** (assignment, L5834–L5834)
  - Signature: `prefix_hits`
- **MisoraApp._get_speaker_autocomplete_candidates.substr_hits** (assignment, L5835–L5835)
  - Signature: `substr_hits`
- **MisoraApp._get_speaker_autocomplete_candidates.lbl_l** (assignment, L5837–L5837)
  - Signature: `lbl_l`
- **MisoraApp._get_speaker_autocomplete_candidates.val_l** (assignment, L5838–L5838)
  - Signature: `val_l`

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
- Previous: `MisoraApp._build_main_panels._on_cont_canvas_configure.new_h` (L5326–L5326)
- Next: `MisoraApp._open_speaker_autocomplete` (L5845–L5893)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 5330–5353
```text
                    except Exception:
                        pass
                self._cont_resize_job = self.after(15, lambda w=new_w, h=new_h: self._on_as_viewport_resized(w, h))
        self.cont_canvas.bind("<Configure>", _on_cont_canvas_configure)
        self.cont_canvas.bind("<MouseWheel>", self._on_as_mousewheel)
        self.cont_stream_frame.bind("<MouseWheel>", self._on_as_mousewheel)

        # Vertical Line Numbers Gutter for Continuous View (Plain text fallback)
        self.gutter_cont = tk.Text(
            self.cont_editor_row,
            width=4,
            font=("Consolas", max(8, d_sz - 1)),
            bg=gutter_bg,
            fg=gutter_fg,
            bd=0,
            relief="flat",
            wrap="none",
            takefocus=0,
            cursor="arrow",
            padx=2,
            pady=10,
            spacing1=3,
            spacing3=4,
        )
```
### After — source lines 5845–5868
```text
    def _open_speaker_autocomplete(self) -> None:
        """Open or refresh the lightweight Google-style speaker autocomplete popup beneath entry_speaker."""
        if getattr(self, "_destroyed", False):
            return
        if getattr(self, "is_box0_active", False) or not self.current_doc or not self.current_doc.boxes:
            return
        if not hasattr(self, "entry_speaker") or not self.entry_speaker.winfo_exists():
            return
        if str(self.entry_speaker.cget("state")) == "disabled":
            return

        if not self._is_speaker_popup_open():
            t = self.theme
            editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
            hl_fg = best_contrast_fg(t["highlight_bg"], t["misora_pink"], "#ffffff")

            popup = tk.Toplevel(self)
            popup.withdraw()
            popup.overrideredirect(True)
            popup.transient(self)
            popup.configure(bg=t["border"], bd=1, relief="solid")

            lb = tk.Listbox(
                popup,
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
