# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `5` — original lines `1940:1` to `2467:3`
- Original byte range: `[ 90898, 115134 )`
- Exact source file: `misora_part_005_L1940-L2467.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6476` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._apply_theme_and_fonts_live`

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
### `MisoraApp._apply_theme_and_fonts_live` (function, L1940–L2303)
```text
    def _apply_theme_and_fonts_live(self, save: bool = True) -> None:
        """Re-apply current theme colors (with WCAG contrast) and font sizes across all active widgets."""
        THEME.update(self.theme)
        self._apply_styles()

        t = self.theme
        d_fam = self.dialogue_font_family
        d_sz = self.dialogue_font_size
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._apply_theme_and_fonts_live** (function, L1940–L2303)
  - Signature: `def _apply_theme_and_fonts_live(self, save: bool = True) -> None:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._apply_overflow_highlights`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live.walk`, `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._is_light_theme`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._render_continuous_view`, `MisoraApp._render_glossary_list`, `MisoraApp._save_user_prefs`, `MisoraApp._shift_hex`, `MisoraApp._update_bottom_tab_styles`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_views`
  - Called by: `MisoraApp.__init__`, `MisoraApp._adjust_dialogue_font_size`, `MisoraApp._apply_theme_preset`, `MisoraApp._commit_theme_hex`, `MisoraApp._on_custom_font_selected`, `MisoraApp._on_font_pref_changed`, `MisoraApp._pick_theme_color`, `MisoraApp._refresh_custom_fonts`, `MisoraApp._reset_customization_defaults`
  - `self`/`cls` attributes referenced: `_apply_console_theme`, `_apply_gutter_overflow_tag`, `_apply_mtl_all_script_theme_tags`, `_apply_overflow_highlights`, `_apply_styles`, `_auto_resize_dialogue_box`, `_configure_editor_rich_tags`, `_get_dialogue_font_tuple`, `_highlight_ngui_tags`, `_is_light_theme`, `_qe_seg_widgets`, `_redraw_pixel_rulers`, `_render_continuous_view`, `_render_glossary_list`, `_save_user_prefs`, `_shift_hex`, `_theme_hex_vars`, `_theme_swatch_buttons`, `_update_bottom_tab_styles`, `_update_char_overflow_indicator`, `_update_views`, `configure`, `cont_canvas`, `current_doc`, `dialogue_font_family`, `dialogue_font_size`, `entry_box0_subtitle`, `entry_box0_title`, `gutter_clean`, `gutter_cont`, `lbl_qe_placeholder`, `lbl_qe_segs_badge`, `prefs`, `qe_body_wrap`, `ruler_clean`, `ruler_cont`, `theme`, `txt_all_script`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `txt_glossary`, `txt_opened_files`, `txt_quick_edit`, `txt_raw`, `txt_results`, `var_continuous_view`, `var_preview_compiled`, `winfo_children`
- **MisoraApp._apply_theme_and_fonts_live.t** (assignment, L1945–L1945)
  - Signature: `t`
- **MisoraApp._apply_theme_and_fonts_live.d_fam** (assignment, L1946–L1946)
  - Signature: `d_fam`
- **MisoraApp._apply_theme_and_fonts_live.d_sz** (assignment, L1947–L1947)
  - Signature: `d_sz`
- **MisoraApp._apply_theme_and_fonts_live.d_font_tuple** (assignment, L1948–L1948)
  - Signature: `d_font_tuple`
- **MisoraApp._apply_theme_and_fonts_live.r_sz** (assignment, L1949–L1949)
  - Signature: `r_sz`
- **MisoraApp._apply_theme_and_fonts_live.u_sz** (assignment, L1950–L1950)
  - Signature: `u_sz`
- **MisoraApp._apply_theme_and_fonts_live.accent_fg** (assignment, L1952–L1952)
  - Signature: `accent_fg`
- **MisoraApp._apply_theme_and_fonts_live.panel_fg** (assignment, L1953–L1953)
  - Signature: `panel_fg`
- **MisoraApp._apply_theme_and_fonts_live.editor_fg** (assignment, L1954–L1954)
  - Signature: `editor_fg`
- **MisoraApp._apply_theme_and_fonts_live.hl_fg** (assignment, L1955–L1955)
  - Signature: `hl_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk** (function, L1970–L2087)
  - Signature: `def walk(w: tk.Widget) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live.walk`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._apply_theme_and_fonts_live.walk`
  - `self`/`cls` attributes referenced: `_is_dark_color`, `_shift_hex`
- **MisoraApp._apply_theme_and_fonts_live.walk.role** (assignment, L1971–L1971)
  - Signature: `role`
- **MisoraApp._apply_theme_and_fonts_live.walk.dark_p** (assignment, L2007–L2007)
  - Signature: `dark_p`
- **MisoraApp._apply_theme_and_fonts_live.walk.r_btn_bg** (assignment, L2008–L2008)
  - Signature: `r_btn_bg`
- **MisoraApp._apply_theme_and_fonts_live.walk.r_btn_h** (assignment, L2009–L2009)
  - Signature: `r_btn_h`
- **MisoraApp._apply_theme_and_fonts_live.walk.r_btn_fg** (assignment, L2010–L2010)
  - Signature: `r_btn_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.dark_p** (assignment, L2018–L2018)
  - Signature: `dark_p`
- **MisoraApp._apply_theme_and_fonts_live.walk.r_btn_bg** (assignment, L2019–L2019)
  - Signature: `r_btn_bg`
- **MisoraApp._apply_theme_and_fonts_live.walk.r_btn_h** (assignment, L2020–L2020)
  - Signature: `r_btn_h`
- **MisoraApp._apply_theme_and_fonts_live.walk.grn** (assignment, L2021–L2021)
  - Signature: `grn`
- **MisoraApp._apply_theme_and_fonts_live.walk.panel_dis_fg** (assignment, L2029–L2029)
  - Signature: `panel_dis_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.panel_chk_fg** (assignment, L2030–L2030)
  - Signature: `panel_chk_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.panel_dis_fg** (assignment, L2041–L2041)
  - Signature: `panel_dis_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.panel_chk_fg** (assignment, L2042–L2042)
  - Signature: `panel_chk_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.accent_chk_fg** (assignment, L2043–L2043)
  - Signature: `accent_chk_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.editor_dis_fg** (assignment, L2054–L2054)
  - Signature: `editor_dis_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.editor_chk_fg** (assignment, L2055–L2055)
  - Signature: `editor_chk_fg`
- **MisoraApp._apply_theme_and_fonts_live.walk.ribbon_act_fg** (assignment, L2056–L2056)
  - Signature: `ribbon_act_fg`
- **MisoraApp._apply_theme_and_fonts_live.gutter_bg** (assignment, L2126–L2126)
  - Signature: `gutter_bg`
- **MisoraApp._apply_theme_and_fonts_live.gutter_fg** (assignment, L2127–L2127)
  - Signature: `gutter_fg`
- **MisoraApp._apply_theme_and_fonts_live.raw_bg** (assignment, L2267–L2267)
  - Signature: `raw_bg`
- **MisoraApp.set_status** (function, L2305–L2334)
  - Signature: `def set_status(          self,          message: str,          is_error: bool = False,          timeout_ms: Optional[int] = None,      ) -> None:`
  - Calls: `hasattr`, `self.after`, `self.after_cancel`, `self.lbl_status.config`, `self.lbl_status.winfo_exists`, `t.get`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._on_app_exit`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._open_fonts_folder`, `MisoraApp._refresh_custom_fonts`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_box_copy`, `MisoraApp.on_box_paste`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_redo`, `MisoraApp.on_replace_all`, `MisoraApp.on_replace_next`, `MisoraApp.on_undo`, `MisoraApp.report_callback_exception`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_reset_status`, `_status_after_id`, `after`, `after_cancel`, `lbl_status`, `theme`
- **MisoraApp.set_status.t** (assignment, L2323–L2323)
  - Signature: `t`
- **MisoraApp.set_status.error_fg** (assignment, L2325–L2325)
  - Signature: `error_fg`
- **MisoraApp.set_status.normal_fg** (assignment, L2328–L2328)
  - Signature: `normal_fg`
- **MisoraApp._reset_status** (function, L2336–L2347)
  - Signature: `def _reset_status(self) -> None:`
  - Calls: `hasattr`, `self.lbl_status.config`, `self.lbl_status.winfo_exists`, `t.get`
  - `self`/`cls` attributes referenced: `_default_status_text`, `_status_after_id`, `lbl_status`, `theme`
- **MisoraApp._reset_status.t** (assignment, L2341–L2341)
  - Signature: `t`
- **MisoraApp.show_toast** (function, L2349–L2386)
  - Signature: `def show_toast(          self,          message: str,          duration_ms: int = 2200,          is_accent: bool = True,          is_error: bool = False,          status_bar: bool = True,      ) -> None:`
  - Calls: `MisoraApp._display_toast`, `MisoraApp.set_status`
  - Called by: `MisoraApp._append_speaker_attribute`, `MisoraApp._clear_recent_files`, `MisoraApp._commit_speaker_edit`, `MisoraApp._copy_single_card_dialogue`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._handle_dropped_paths`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_clear_debug_log_file`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_globe_open`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._on_toggle_pin_speaker`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._poll_mtl_queue`, `MisoraApp._process_opened_folder`, `MisoraApp._refresh_custom_fonts`, `MisoraApp._reset_speaker_pin`, `MisoraApp._save_user_prefs`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._toggle_side_drawer_pin`
  - `self`/`cls` attributes referenced: `_dismiss_toast`, `_display_toast`, `_toast_active`, `_toast_after_id`, `_toast_queue`, `_toast_widget`, `after`, `after_cancel`, `set_status`
- **MisoraApp.show_toast.current_text** (assignment, L2365–L2365)
  - Signature: `current_text`
- **MisoraApp.show_toast.current_text** (assignment, L2367–L2367)
  - Signature: `current_text`
- **MisoraApp._display_toast** (function, L2388–L2443)
  - Signature: `def _display_toast(          self,          message: str,          duration_ms: int,          is_accent: bool,          is_error: bool,      ) -> None:`
  - Calls: `best_contrast_fg`, `hasattr`, `self._toast_widget.bind`, `self._toast_widget.configure`, `self._toast_widget.lift`, `self._toast_widget.place`, `self._toast_widget.winfo_exists`, `self.after`, `self.after_cancel`, `t.get`, `tk.Label`
  - Called by: `MisoraApp._dismiss_toast`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_dismiss_toast`, `_toast_active`, `_toast_after_id`, `_toast_widget`, `after`, `after_cancel`, `theme`
- **MisoraApp._display_toast.t** (assignment, L2411–L2411)
  - Signature: `t`
- **MisoraApp._display_toast.bg_col** (assignment, L2413–L2413)
  - Signature: `bg_col`
- **MisoraApp._display_toast.fg_col** (assignment, L2414–L2414)
  - Signature: `fg_col`
- **MisoraApp._display_toast.bg_col** (assignment, L2416–L2416)
  - Signature: `bg_col`
- **MisoraApp._display_toast.fg_col** (assignment, L2417–L2417)
  - Signature: `fg_col`
- **MisoraApp._display_toast.bg_col** (assignment, L2419–L2419)
  - Signature: `bg_col`
- **MisoraApp._display_toast.fg_col** (assignment, L2420–L2420)
  - Signature: `fg_col`
- **MisoraApp._display_toast.border_col** (assignment, L2422–L2422)
  - Signature: `border_col`
- **MisoraApp._dismiss_toast** (function, L2445–L2466)
  - Signature: `def _dismiss_toast(self) -> None:`
  - Calls: `MisoraApp._display_toast`
  - `self`/`cls` attributes referenced: `_display_toast`, `_toast_active`, `_toast_after_id`, `_toast_queue`, `_toast_widget`, `after_cancel`
- **MisoraApp._dismiss_toast.dur** (assignment, L2461–L2461)
  - Signature: `dur`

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
- Previous: `MisoraApp._get_dialogue_font_tuple.style_list` (L1930–L1930)
- Next: `MisoraApp._sweep_cstyle_tags` (L2468–L2474)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 1916–1939
```text
        try:
            return tuple(tkfont.families(root=self))
        except Exception:
            return ()

    def _resolve_active_dialogue_font_parts(self) -> Tuple[str, Optional[str]]:
        sel = self.prefs.get("dialogue_font_family", PRESET_GLOBAL)
        if hasattr(self, "font_manager"):
            return self.font_manager.resolve_font_parts(sel, available_families=self._get_available_font_families())
        return (str(sel or "Segoe UI"), None)

    def _get_dialogue_font_tuple(self, size: Optional[int] = None, *styles: str) -> Tuple[Any, ...]:
        fam, weight = self._resolve_active_dialogue_font_parts()
        sz = int(size if size is not None else self.dialogue_font_size)
        style_list: List[str] = []
        if weight and weight not in styles:
            style_list.append(weight)
        for st in styles:
            if st and st not in style_list:
                style_list.append(st)
        if style_list:
            return (fam, sz, *style_list)
        return (fam, sz)

```
### After — source lines 2468–2491
```text
    def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:
        """Delete all cached compiled NGUI style tags (`cstyle_*`) from `widget` (GEM-E03)."""
        if not widget or not widget.winfo_exists():
            return
        for tag_name in list(widget.tag_names()):
            if tag_name.startswith("cstyle_"):
                widget.tag_delete(tag_name)

    def _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None:
        """Configure syntax highlight & compiled NGUI preview tags on a dialogue text widget."""
        t = self.theme
        hl_fg = best_contrast_fg(t["highlight_bg"], t["misora_pink"], "#ffffff")
        widget.tag_configure(
            "secret_whitespace",
            background="",
        )
        widget.tag_configure(
            "ngui_tag",
            foreground=t["accent_yellow"],
            font=("Consolas", max(8, d_sz - 1)),
        )
        widget.tag_configure(
            "compiled_ruby",
            foreground=hl_fg,
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
