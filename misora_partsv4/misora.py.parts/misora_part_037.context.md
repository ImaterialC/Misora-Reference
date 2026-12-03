# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `37` — original lines `17564:1` to `18059:3`
- Original byte range: `[ 840800, 863439 )`
- Exact source file: `misora_part_037_L17564-L18059.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `7295` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_open_selected_search_folder`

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
### `MisoraApp.on_open_selected_search_folder` (function, L17564–L17569)
```text
    def on_open_selected_search_folder(self) -> None:
        """Open the currently selected search folder in Windows Explorer."""
        if getattr(self, "selected_search_folder", None) and Path(self.selected_search_folder).is_dir():
            subprocess.Popen(["explorer.exe", str(self.selected_search_folder)])
        else:
            messagebox.showinfo("Search Folder", "No search folder is currently set. Choose one using the [...] button in the search bar or drag & drop a folder.")

    def on_open_paths_dialog(self) -> None:
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_open_selected_search_folder** (function, L17564–L17569)
  - Signature: `def on_open_selected_search_folder(self) -> None:`
  - Calls: `Path`, `Path.is_dir`, `getattr`, `messagebox.showinfo`, `str`, `subprocess.Popen`
  - `self`/`cls` attributes referenced: `selected_search_folder`
- **MisoraApp.on_open_paths_dialog** (function, L17571–L17773)
  - Signature: `def on_open_paths_dialog(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp.on_open_paths_dialog.make_row`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_project_folder`
  - `self`/`cls` attributes referenced: `_get_project_display_path`, `_on_open_debug_log_file`, `backup_folder`, `datamine_exe`, `external_editor_path`, `notepadpp_path`, `project_folder`, `theme`
- **MisoraApp.on_open_paths_dialog.t** (assignment, L17573–L17573)
  - Signature: `t`
- **MisoraApp.on_open_paths_dialog.dlg** (assignment, L17574–L17574)
  - Signature: `dlg`
- **MisoraApp.on_open_paths_dialog.fg_panel** (assignment, L17582–L17582)
  - Signature: `fg_panel`
- **MisoraApp.on_open_paths_dialog.fg_editor** (assignment, L17583–L17583)
  - Signature: `fg_editor`
- **MisoraApp.on_open_paths_dialog.btn_bar** (assignment, L17586–L17586)
  - Signature: `btn_bar`
- **MisoraApp.on_open_paths_dialog.content** (assignment, L17590–L17590)
  - Signature: `content`
- **MisoraApp.on_open_paths_dialog.make_row** (function, L17593–L17606)
  - Signature: `def make_row(parent, label_text: str, browse_cmd=None, open_cmd=None, browse_text="Browse..."):`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_paths_dialog`
- **MisoraApp.on_open_paths_dialog.make_row.r** (assignment, L17594–L17594)
  - Signature: `r`
- **MisoraApp.on_open_paths_dialog.make_row.lbl** (assignment, L17596–L17596)
  - Signature: `lbl`
- **MisoraApp.on_open_paths_dialog.make_row.btn_b** (assignment, L17599–L17599)
  - Signature: `btn_b`
- **MisoraApp.on_open_paths_dialog.make_row.btn_o** (assignment, L17602–L17602)
  - Signature: `btn_o`
- **MisoraApp.on_open_paths_dialog.make_row.ent** (assignment, L17604–L17604)
  - Signature: `ent`
- **MisoraApp.on_open_paths_dialog._browse_bak** (function, L17609–L17614)
  - Signature: `def _browse_bak():`
  - Calls: `ent_backup.delete`, `ent_backup.insert`, `filedialog.askdirectory`, `var_use_default_bak.set`
- **MisoraApp.on_open_paths_dialog._browse_bak.d** (assignment, L17610–L17610)
  - Signature: `d`
- **MisoraApp.on_open_paths_dialog._open_bak_folder** (function, L17616–L17620)
  - Signature: `def _open_bak_folder():`
  - Calls: `Path`, `ent_backup.get`, `ent_backup.get.strip`, `p.mkdir`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_paths_dialog._open_bak_folder.b** (assignment, L17617–L17617)
  - Signature: `b`
- **MisoraApp.on_open_paths_dialog._open_bak_folder.p** (assignment, L17618–L17618)
  - Signature: `p`
- **MisoraApp.on_open_paths_dialog.cur_bak** (assignment, L17623–L17623)
  - Signature: `cur_bak`
- **MisoraApp.on_open_paths_dialog.var_use_default_bak** (assignment, L17625–L17625)
  - Signature: `var_use_default_bak`
- **MisoraApp.on_open_paths_dialog.cb_bak** (assignment, L17627–L17636)
  - Signature: `cb_bak`
- **MisoraApp.on_open_paths_dialog._browse_project** (function, L17640–L17645)
  - Signature: `def _browse_project():`
  - Calls: `ent_project.delete`, `ent_project.get`, `ent_project.get.strip`, `ent_project.insert`, `filedialog.askdirectory`, `self._get_project_display_path`
  - `self`/`cls` attributes referenced: `_get_project_display_path`
- **MisoraApp.on_open_paths_dialog._browse_project.init_d** (assignment, L17641–L17641)
  - Signature: `init_d`
- **MisoraApp.on_open_paths_dialog._browse_project.d** (assignment, L17642–L17642)
  - Signature: `d`
- **MisoraApp.on_open_paths_dialog._open_project_folder_ui** (function, L17647–L17652)
  - Signature: `def _open_project_folder_ui():`
  - Calls: `Path`, `Path.exists`, `ent_project.get`, `ent_project.get.strip`, `messagebox.showinfo`, `self._get_project_display_path`, `str`, `subprocess.Popen`
  - `self`/`cls` attributes referenced: `_get_project_display_path`
- **MisoraApp.on_open_paths_dialog._open_project_folder_ui.b** (assignment, L17648–L17648)
  - Signature: `b`
- **MisoraApp.on_open_paths_dialog.cur_proj** (assignment, L17655–L17655)
  - Signature: `cur_proj`
- **MisoraApp.on_open_paths_dialog.lbl_proj_hint** (assignment, L17658–L17664)
  - Signature: `lbl_proj_hint`
- **MisoraApp.on_open_paths_dialog._browse_datamine** (function, L17668–L17675)
  - Signature: `def _browse_datamine():`
  - Calls: `ent_datamine.delete`, `ent_datamine.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_datamine.f** (assignment, L17669–L17672)
  - Signature: `f`
- **MisoraApp.on_open_paths_dialog._browse_npp** (function, L17682–L17689)
  - Signature: `def _browse_npp():`
  - Calls: `ent_npp.delete`, `ent_npp.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_npp.f** (assignment, L17683–L17686)
  - Signature: `f`
- **MisoraApp.on_open_paths_dialog._browse_editor** (function, L17696–L17703)
  - Signature: `def _browse_editor():`
  - Calls: `ent_editor.delete`, `ent_editor.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_editor.f** (assignment, L17697–L17700)
  - Signature: `f`
- **MisoraApp.on_open_paths_dialog.r_cfg** (assignment, L17713–L17713)
  - Signature: `r_cfg`
- **MisoraApp.on_open_paths_dialog.r_log** (assignment, L17720–L17720)
  - Signature: `r_log`
- **MisoraApp.on_open_paths_dialog._safe_close** (function, L17727–L17730)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp.on_open_paths_dialog._save_and_close** (function, L17732–L17767)
  - Signature: `def _save_and_close():`
  - Calls: `Path`, `_safe_close`, `ent_backup.get`, `ent_backup.get.strip`, `ent_datamine.get`, `ent_datamine.get.strip`, `ent_editor.get`, `ent_editor.get.strip`, `ent_npp.get`, `ent_npp.get.strip`, `ent_project.get`, `ent_project.get.strip`, `messagebox.showinfo`, `self._save_user_prefs`, `self._set_project_folder`, `self.folder_path_var.set`, `self.lbl_status.config`, `self.scope_var.get`, `self.show_toast`, `str`, `var_use_default_bak.get`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `_set_project_folder`, `backup_folder`, `bepinex_project_folder`, `datamine_exe`, `external_editor_path`, `folder_path_var`, `lbl_status`, `notepadpp_path`, `project_folder`, `scope_var`, `show_toast`, `xuat_search_roots`
- **MisoraApp.on_open_paths_dialog._save_and_close.b_val** (assignment, L17736–L17736)
  - Signature: `b_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.proj_val** (assignment, L17739–L17739)
  - Signature: `proj_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.p** (assignment, L17741–L17741)
  - Signature: `p`
- **MisoraApp.on_open_paths_dialog._save_and_close.dm_val** (assignment, L17750–L17750)
  - Signature: `dm_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.npp_val** (assignment, L17753–L17753)
  - Signature: `npp_val`
- **MisoraApp.on_open_paths_dialog._save_and_close.ed_val** (assignment, L17756–L17756)
  - Signature: `ed_val`
- **MisoraApp._toggle_side_drawer_pin** (function, L17778–L17783)
  - Signature: `def _toggle_side_drawer_pin(self) -> None:`
  - Calls: `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_side_drawer_pinned`, `btn_drawer_pin`, `show_toast`
- **MisoraApp._toggle_side_drawer_pin.pin_icon** (assignment, L17780–L17780)
  - Signature: `pin_icon`
- **MisoraApp.on_open_mtl_settings** (function, L17788–L17790)
  - Signature: `def on_open_mtl_settings(self) -> None:`
  - Calls: `MTLSettingsDialog`
- **MisoraApp.on_open_ai_prompt_settings** (function, L17792–L17794)
  - Signature: `def on_open_ai_prompt_settings(self) -> None:`
  - Calls: `AIPromptSettingsDialog`
- **MisoraApp.on_open_translator_assistant** (function, L17796–L17798)
  - Signature: `def on_open_translator_assistant(self) -> None:`
  - Calls: `MisoraApp._toggle_side_drawer`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_toggle_side_drawer`
- **MisoraApp._MTL_DRAWER_ENGINE_ORDER** (assignment, L17803–L17809)
  - Signature: `_MTL_DRAWER_ENGINE_ORDER`
- **MisoraApp._MTL_DRAWER_PAID_ENGINES** (assignment, L17810–L17810)
  - Signature: `_MTL_DRAWER_PAID_ENGINES`
- **MisoraApp._MTL_DRAWER_CACHE_MAX** (assignment, L17811–L17811)
  - Signature: `_MTL_DRAWER_CACHE_MAX`
- **MisoraApp._MTL_GLOBE_URLS** (assignment, L17812–L17815)
  - Signature: `_MTL_GLOBE_URLS`
- **MisoraApp._build_mtl_tab** (function, L17817–L17907)
  - Signature: `def _build_mtl_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
  - `self`/`cls` attributes referenced: `_build_mtl_all_script_pane`, `_mtl_dialogue_ctx_bar`, `_mtl_dialogue_wrap`, `_mtl_drawer_canvas`, `_on_mtl_drawer_refresh_all`, `_rebuild_mtl_drawer_cards`, `_tag_role`, `btn_mtl_mode_all_script`, `btn_mtl_mode_dialogue`, `btn_mtl_refresh_all`, `get_icon`, `ico_refresh`, `lbl_mtl_box_info`, `lbl_mtl_source_preview`, `mtl_cards_body`, `theme`
- **MisoraApp._build_mtl_tab.t** (assignment, L17819–L17819)
  - Signature: `t`
- **MisoraApp._build_mtl_tab.hdr** (assignment, L17822–L17822)
  - Signature: `hdr`
- **MisoraApp._build_mtl_tab.ctx_bar** (assignment, L17856–L17856)
  - Signature: `ctx_bar`
- **MisoraApp._build_mtl_tab.wrap** (assignment, L17881–L17881)
  - Signature: `wrap`
- **MisoraApp._build_mtl_tab.vscroll** (assignment, L17889–L17889)
  - Signature: `vscroll`
- **MisoraApp._build_mtl_tab.win_id** (assignment, L17895–L17895)
  - Signature: `win_id`
- **MisoraApp._build_mtl_all_script_pane** (function, L17909–L18058)
  - Signature: `def _build_mtl_all_script_pane(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_apply_mtl_all_script_theme_tags`, `_on_mtl_all_engine_changed`, `_on_mtl_all_list_click`, `_on_mtl_all_script_apply_all`, `_on_mtl_all_script_apply_selected`, `_on_mtl_all_script_refresh_selected`, `_on_mtl_all_script_translate_all`, `_tag_role`, `btn_mtl_all_apply_all`, `btn_mtl_all_apply_sel`, `btn_mtl_all_refresh_sel`, `btn_mtl_all_translate`, `cmb_mtl_all_engine`, `lbl_mtl_all_scratch_hdr`, `mtl_all_script_frame`, `mtl_config`, `theme`, `txt_mtl_all_list`, `txt_mtl_all_scratchpad`, `var_mtl_all_engine`
- **MisoraApp._build_mtl_all_script_pane.t** (assignment, L17911–L17911)
  - Signature: `t`
- **MisoraApp._build_mtl_all_script_pane.editor_fg** (assignment, L17912–L17912)
  - Signature: `editor_fg`
- **MisoraApp._build_mtl_all_script_pane.pane** (assignment, L17914–L17914)
  - Signature: `pane`
- **MisoraApp._build_mtl_all_script_pane.top_bar** (assignment, L17918–L17918)
  - Signature: `top_bar`
- **MisoraApp._build_mtl_all_script_pane.default_eng** (assignment, L17926–L17926)
  - Signature: `default_eng`
- **MisoraApp._build_mtl_all_script_pane.default_eng** (assignment, L17928–L17928)
  - Signature: `default_eng`
- **MisoraApp._build_mtl_all_script_pane.act_bar** (assignment, L17942–L17942)
  - Signature: `act_bar`
- **MisoraApp._build_mtl_all_script_pane.act_bar2** (assignment, L17965–L17965)
  - Signature: `act_bar2`
- **MisoraApp._build_mtl_all_script_pane.list_wrap** (assignment, L17987–L17987)
  - Signature: `list_wrap`
- **MisoraApp._build_mtl_all_script_pane.list_scroll** (assignment, L18005–L18005)
  - Signature: `list_scroll`
- **MisoraApp._build_mtl_all_script_pane._local_all_undo** (function, L18037–L18042)
  - Signature: `def _local_all_undo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_undo`
  - `self`/`cls` attributes referenced: `txt_mtl_all_scratchpad`
- **MisoraApp._build_mtl_all_script_pane._local_all_redo** (function, L18044–L18049)
  - Signature: `def _local_all_redo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_redo`
  - `self`/`cls` attributes referenced: `txt_mtl_all_scratchpad`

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
- Previous: `MisoraApp.on_open_redirected_resources_folder.p` (L17557–L17557)
- Next: `MisoraApp._apply_mtl_all_script_theme_tags` (L18060–L18081)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 17540–17563
```text
            messagebox.showinfo("Text Translation Folder", "Text translation folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_redirected_resources_folder(self) -> None:
        """Open the RedirectedResources directory in Windows Explorer (supports BepInEx, MelonLoader, custom)."""
        p: Optional[Path] = None
        proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if proj:
            proj_path = Path(proj)
            candidates = [
                proj_path / "RedirectedResources",
                proj_path.parent / "RedirectedResources",
                proj_path / "Translation" / "en" / "RedirectedResources",
                proj_path / "UserData" / "RedirectedResources",
                proj_path / "Mods" / "RedirectedResources",
            ]
            for cand in candidates:
                if cand.is_dir():
                    p = cand
                    break
        if p and p.exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            messagebox.showinfo("Redirected Resources Folder", "RedirectedResources folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

```
### After — source lines 18060–18083
```text
    def _apply_mtl_all_script_theme_tags(self) -> None:
        """Configure the 5 static theme-aware status tags and block tags on All Script widgets."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.txt_mtl_all_list.configure(bg=t["bg_editor"], fg=editor_fg)
        self.txt_mtl_all_list.tag_configure("mtl_status_ready", foreground=t.get("accent_green", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_translating", foreground=t.get("accent_blue", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_error", foreground=t.get("accent_red", t["accent_yellow"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_locked", foreground=t["fg_muted"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_empty", foreground=t["fg_muted"], font=("Segoe UI", 9))

        self.txt_mtl_all_list.tag_configure("mtl_block_header", foreground=t["misora_pink"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_block_src", foreground=t["fg_muted"], font=("Segoe UI", 8))
        self.txt_mtl_all_list.tag_configure("mtl_block_tr", foreground=editor_fg, font=("Segoe UI", 9))
        self.txt_mtl_all_list.tag_configure("mtl_block_selected", background=t["highlight_bg"], foreground=hl_fg)

        if hasattr(self, "txt_mtl_all_scratchpad") and self.txt_mtl_all_scratchpad.winfo_exists():
            self.txt_mtl_all_scratchpad.configure(bg=t["bg_editor"], fg=editor_fg, insertbackground=t["misora_pink"])

    def _set_mtl_drawer_mode(self, mode: str) -> None:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
