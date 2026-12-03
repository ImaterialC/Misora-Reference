# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `17` — original lines `7771:1` to `8274:3`
- Original byte range: `[ 355552, 377951 )`
- Exact source file: `misora_part_017_L7771-L8274.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6544` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._on_toggle_continuous_view`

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
### `MisoraApp._on_toggle_continuous_view` (function, L7771–L7826)
```text
    def _on_toggle_continuous_view(self) -> None:
        """Switch Game Display between Dialogue mode and Virtualized All Script mode (U-05 / S10)."""
        self._flush_quick_edit_session()
        self._as_highlighted_idx = None
        if self.var_continuous_view.get():
            char_offset = 0
            try:
                target_w = self.txt_box0_summary if self.is_box0_active else self.txt_dialogue
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_toggle_continuous_view** (function, L7771–L7826)
  - Signature: `def _on_toggle_continuous_view(self) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_bottom_tab`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`
  - Called by: `MisoraApp.__init__`, `MisoraApp._on_as_box0_double_click`, `MisoraApp._on_as_card_double_click`, `MisoraApp._toggle_continuous_shortcut`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`
  - `self`/`cls` attributes referenced: `_as_highlighted_idx`, `_flush_continuous_card_edits`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_set_mtl_drawer_mode`, `_switch_bottom_tab`, `_sync_preview_toggle_availability`, `_update_top_header_title`, `_update_views`, `continuous_wrap`, `current_box_idx`, `current_doc`, `gd_scroll_wrap`, `is_box0_active`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._on_toggle_continuous_view.char_offset** (assignment, L7776–L7776)
  - Signature: `char_offset`
- **MisoraApp._on_toggle_continuous_view.target_w** (assignment, L7778–L7778)
  - Signature: `target_w`
- **MisoraApp._on_toggle_continuous_view.diff** (assignment, L7779–L7779)
  - Signature: `diff`
- **MisoraApp._on_toggle_continuous_view.char_offset** (assignment, L7780–L7780)
  - Signature: `char_offset`
- **MisoraApp._on_toggle_continuous_view.char_offset** (assignment, L7782–L7782)
  - Signature: `char_offset`
- **MisoraApp._on_toggle_continuous_view.target_idx** (assignment, L7795–L7795)
  - Signature: `target_idx`
- **MisoraApp._on_toggle_continuous_view.char_offset** (assignment, L7803–L7803)
  - Signature: `char_offset`
- **MisoraApp._on_toggle_continuous_view.diff** (assignment, L7806–L7806)
  - Signature: `diff`
- **MisoraApp._on_toggle_continuous_view.char_offset** (assignment, L7807–L7807)
  - Signature: `char_offset`
- **MisoraApp._on_toggle_continuous_view.char_offset** (assignment, L7809–L7809)
  - Signature: `char_offset`
- **MisoraApp._on_toggle_continuous_view.target_w** (assignment, L7818–L7818)
  - Signature: `target_w`
- **MisoraApp._build_status_bar** (function, L7831–L7871)
  - Signature: `def _build_status_bar(self) -> None:`
  - Calls: `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_tag_role`, `btn_revert`, `btn_save`, `cb_sync_xuat`, `get_icon`, `ico_revert`, `ico_save`, `lbl_status`, `on_revert_box`, `on_save`, `progress_bar`, `status_progress_bar`, `theme`, `var_sync_xuat`
- **MisoraApp._build_status_bar.t** (assignment, L7832–L7832)
  - Signature: `t`
- **MisoraApp._build_status_bar.action_bar** (assignment, L7833–L7836)
  - Signature: `action_bar`
- **MisoraApp._get_active_text_widget** (function, L7873–L7902)
  - Signature: `def _get_active_text_widget(self) -> Optional[tk.Text]:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._on_misora_shortcut`, `MisoraApp.apply_ngui_wrapper`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_is_widget_packed`, `current_box_idx`, `focus_get`, `panel_box0_metadata`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `var_continuous_view`
- **MisoraApp._get_active_text_widget.box0_summary** (assignment, L7875–L7875)
  - Signature: `box0_summary`
- **MisoraApp._get_active_text_widget.box0_visible** (assignment, L7876–L7880)
  - Signature: `box0_visible`
- **MisoraApp._get_active_text_widget.focused** (assignment, L7881–L7881)
  - Signature: `focused`
- **MisoraApp._get_active_text_widget.focused** (assignment, L7884–L7884)
  - Signature: `focused`
- **MisoraApp._get_active_text_widget.card_txt** (assignment, L7889–L7889)
  - Signature: `card_txt`
- **MisoraApp._get_active_text_widget.card_txt** (assignment, L7893–L7893)
  - Signature: `card_txt`
- **MisoraApp._get_card_text_widget** (function, L7904–L7918)
  - Signature: `def _get_card_text_widget(self, box_idx: int) -> "tk.Text":`
  - Calls: `get`, `hasattr`, `w.winfo_exists`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_text_copy`, `MisoraApp.on_text_cut`, `MisoraApp.on_text_paste`
  - `self`/`cls` attributes referenced: `_card_widgets`, `txt_dialogue`
- **MisoraApp._get_card_text_widget.w** (assignment, L7911–L7911)
  - Signature: `w`
- **MisoraApp._install_shortcuts_bindtag** (function, L7920–L7927)
  - Signature: `def _install_shortcuts_bindtag(self, widget: tk.Widget) -> None:`
  - Calls: `list`, `tuple`, `widget.bindtags`
  - Called by: `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`
- **MisoraApp._install_shortcuts_bindtag.current_tags** (assignment, L7923–L7923)
  - Signature: `current_tags`
- **MisoraApp._on_misora_shortcut** (function, L7929–L8053)
  - Signature: `def _on_misora_shortcut(self, event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp._get_active_text_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._shortcut_wrap`, `MisoraApp.on_box_copy`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_import_script`, `MisoraApp.on_insert_playername`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_open_file`, `MisoraApp.on_open_translator_assistant`, `MisoraApp.on_paste_cross_box`, `MisoraApp.on_redo`, `MisoraApp.on_save`, `MisoraApp.on_save_project`, `MisoraApp.on_select_whole_story`, `MisoraApp.on_show_find`, `MisoraApp.on_show_replace`, `MisoraApp.on_toggle_lock_current_box`, `MisoraApp.on_undo`, `MisoraApp.safe_clipboard_get`
  - `self`/`cls` attributes referenced: `_get_active_text_widget`, `_handle_editor_csif_paste`, `_shortcut_wrap`, `grab_current`, `on_box_copy`, `on_box_cut`, `on_box_new`, `on_box_paste`, `on_copy_ai_prompt`, `on_copy_script`, `on_export_script`, `on_import_script`, `on_insert_playername`, `on_insert_ruby`, `on_open_file`, `on_open_translator_assistant`, `on_paste_cross_box`, `on_redo`, `on_save`, `on_save_project`, `on_select_whole_story`, `on_show_find`, `on_show_replace`, `on_toggle_lock_current_box`, `on_undo`, `safe_clipboard_get`
- **MisoraApp._on_misora_shortcut.current_grab** (assignment, L7932–L7932)
  - Signature: `current_grab`
- **MisoraApp._on_misora_shortcut.keysym** (assignment, L7937–L7937)
  - Signature: `keysym`
- **MisoraApp._on_misora_shortcut.key_lower** (assignment, L7941–L7941)
  - Signature: `key_lower`
- **MisoraApp._on_misora_shortcut.state** (assignment, L7942–L7942)
  - Signature: `state`
- **MisoraApp._on_misora_shortcut.is_shift** (assignment, L7950–L7950)
  - Signature: `is_shift`
- **MisoraApp._on_misora_shortcut.is_ctrl** (assignment, L7951–L7951)
  - Signature: `is_ctrl`
- **MisoraApp._on_misora_shortcut.is_alt** (assignment, L7952–L7952)
  - Signature: `is_alt`
- **MisoraApp._on_misora_shortcut.clip_text** (assignment, L7978–L7978)
  - Signature: `clip_text`
- **MisoraApp._on_misora_shortcut.w** (assignment, L7980–L7980)
  - Signature: `w`
- **MisoraApp._show_csif_paste_chooser** (function, L8055–L8194)
  - Signature: `def _show_csif_paste_chooser(self, clip_text: str) -> Optional[str]:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._handle_editor_csif_paste`
  - `self`/`cls` attributes referenced: `theme`, `wait_window`, `winfo_height`, `winfo_rootx`, `winfo_rooty`, `winfo_width`
- **MisoraApp._show_csif_paste_chooser.t** (assignment, L8057–L8057)
  - Signature: `t`
- **MisoraApp._show_csif_paste_chooser.dlg** (assignment, L8058–L8058)
  - Signature: `dlg`
- **MisoraApp._show_csif_paste_chooser.choice** (assignment, L8064–L8064)
  - Signature: `choice`
- **MisoraApp._show_csif_paste_chooser._choose** (function, L8066–L8072)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `dlg.destroy`, `dlg.grab_release`
- **MisoraApp._show_csif_paste_chooser.parsed** (assignment, L8074–L8074)
  - Signature: `parsed`
- **MisoraApp._show_csif_paste_chooser.block_count** (assignment, L8075–L8075)
  - Signature: `block_count`
- **MisoraApp._show_csif_paste_chooser.first_sp** (assignment, L8076–L8078)
  - Signature: `first_sp`
- **MisoraApp._show_csif_paste_chooser.first_sp** (assignment, L8080–L8080)
  - Signature: `first_sp`
- **MisoraApp._show_csif_paste_chooser.frame** (assignment, L8082–L8082)
  - Signature: `frame`
- **MisoraApp._show_csif_paste_chooser.lbl_hdr** (assignment, L8085–L8091)
  - Signature: `lbl_hdr`
- **MisoraApp._show_csif_paste_chooser.info_txt** (assignment, L8094–L8098)
  - Signature: `info_txt`
- **MisoraApp._show_csif_paste_chooser.lbl_info** (assignment, L8099–L8106)
  - Signature: `lbl_info`
- **MisoraApp._show_csif_paste_chooser.btn_box** (assignment, L8109–L8109)
  - Signature: `btn_box`
- **MisoraApp._show_csif_paste_chooser.btn_ins** (assignment, L8112–L8124)
  - Signature: `btn_ins`
- **MisoraApp._show_csif_paste_chooser.btn_rep** (assignment, L8127–L8139)
  - Signature: `btn_rep`
- **MisoraApp._show_csif_paste_chooser.btn_txt** (assignment, L8142–L8154)
  - Signature: `btn_txt`
- **MisoraApp._show_csif_paste_chooser.btn_cancel** (assignment, L8157–L8169)
  - Signature: `btn_cancel`
- **MisoraApp._show_csif_paste_chooser.pw** (assignment, L8177–L8177)
  - Signature: `pw`
- **MisoraApp._show_csif_paste_chooser.ph** (assignment, L8178–L8178)
  - Signature: `ph`
- **MisoraApp._show_csif_paste_chooser.px** (assignment, L8179–L8179)
  - Signature: `px`
- **MisoraApp._show_csif_paste_chooser.py** (assignment, L8180–L8180)
  - Signature: `py`
- **MisoraApp._show_csif_paste_chooser.dw** (assignment, L8181–L8181)
  - Signature: `dw`
- **MisoraApp._show_csif_paste_chooser.dh** (assignment, L8182–L8182)
  - Signature: `dh`
- **MisoraApp._handle_editor_csif_paste** (function, L8196–L8212)
  - Signature: `def _handle_editor_csif_paste(self, widget: tk.Widget, clip_text: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._show_csif_paste_chooser`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_show_csif_paste_chooser`, `on_box_paste`, `on_paste_cross_box`
- **MisoraApp._handle_editor_csif_paste.res** (assignment, L8198–L8198)
  - Signature: `res`
- **MisoraApp._handle_editor_csif_paste.sel** (assignment, L8206–L8206)
  - Signature: `sel`
- **MisoraApp._bind_shortcuts** (function, L8214–L8273)
  - Signature: `def _bind_shortcuts(self) -> None:`
  - Calls: `MisoraApp._install_shortcuts_bindtag`
  - Called by: `MisoraApp.__init__`
  - `self`/`cls` attributes referenced: `_install_shortcuts_bindtag`, `_on_ctrl_f`, `_on_ctrl_h`, `_on_ctrl_shift_f`, `_on_misora_shortcut`, `bind`, `bind_all`, `bind_class`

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
- Previous: `MisoraApp._auto_resize_dialogue_box.target_lines` (L7766–L7766)
- Next: `MisoraApp._toggle_continuous_shortcut` (L8275–L8277)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 7747–7770
```text

        delta = -1 if event.delta > 0 else 1
        top, bottom = self.gd_canvas.yview()
        if delta < 0 and top <= 0.0:
            self.gd_canvas.yview_moveto(0.0)
            return "break"
        if delta > 0 and bottom >= 1.0:
            return "break"

        self.gd_canvas.yview_scroll(delta * 2, "units")
        new_top, _ = self.gd_canvas.yview()
        if new_top < 0.0:
            self.gd_canvas.yview_moveto(0.0)
        return "break"

    def _auto_resize_dialogue_box(self) -> None:
        """Adjust dialogue editor line height to logical lines (horizontal scroll handles wide wrap='none' lines)."""
        content = self.txt_dialogue.get("1.0", "end-1c")
        lines = content.split("\n")
        target_lines = max(7, min(32, len(lines) + 1))
        self.txt_dialogue.configure(height=target_lines)
        self.gd_inner.update_idletasks()
        self._sync_gd_scroll_bounds()

```
### After — source lines 8275–8298
```text
    def _toggle_continuous_shortcut(self) -> None:
        self.var_continuous_view.set(not self.var_continuous_view.get())
        self._on_toggle_continuous_view()

    def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+H (Find & Replace bar) returning 'break' (HYG-07)."""
        self.on_show_replace()
        return "break"

    def _on_ctrl_f(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+F (Find bar) returning 'break'."""
        self.on_show_find()
        return "break"

    def _on_ctrl_shift_f(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+Shift+F (Find in files) returning 'break'."""
        self.on_show_find_in_files()
        return "break"

    # -------------------------------------------------------------------------
    # Document Loading & Box Display (Page Mode + Continuous Stream Mode)
    # -------------------------------------------------------------------------
    def _clear_hidden_box0_widgets(self) -> None:
        """Clear stale Box 0 widgets and move focus off them when Box 0 is hidden/inactive (T-15)."""
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
