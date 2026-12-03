# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `36` — original lines `17094:1` to `17563:3`
- Original byte range: `[ 816950, 840800 )`
- Exact source file: `misora_part_036_L17094-L17563.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `7207` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_open_project`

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
### `MisoraApp.on_open_project` (function, L17094–L17103)
```text
    def on_open_project(self) -> None:
        """Prompt for a .misora file and open the workspace session."""
        init_dir = str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) and self.last_opened_dir.exists() else None
        target = filedialog.askopenfilename(
            initialdir=init_dir,
            title="Open Misora Project",
            filetypes=[("Misora Project", f"*{MISORA_WORKSPACE_EXT}"), ("All Files", "*.*")],
        )
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_open_project** (function, L17094–L17103)
  - Signature: `def on_open_project(self) -> None:`
  - Calls: `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `last_opened_dir`, `open_project`
- **MisoraApp.on_open_project.init_dir** (assignment, L17096–L17096)
  - Signature: `init_dir`
- **MisoraApp.on_open_project.target** (assignment, L17097–L17101)
  - Signature: `target`
- **MisoraApp.open_project** (function, L17105–L17241)
  - Signature: `def open_project(self, workspace_path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._save_active_document_state`, `MisoraApp._save_document_entry`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_scope_widgets`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`, `MisoraApp.open_file`, `restore_stable_locks`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_project`
  - `self`/`cls` attributes referenced: `_close_all_documents_without_prompt`, `_current_project_path`, `_dirty_state_changed`, `_find_open_doc_key`, `_flush_active_widget`, `_locked_box_uids`, `_refresh_opened_files_list`, `_resync_box_indices_from_uids`, `_save_active_document_state`, `_save_document_entry`, `_sync_edit_menu_states`, `_sync_scope_widgets`, `_update_top_header_title`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `lbl_status`, `logger`, `open_documents`, `open_file`, `scope_var`, `var_continuous_view`
- **MisoraApp.open_project.ws_path** (assignment, L17107–L17107)
  - Signature: `ws_path`
- **MisoraApp.open_project.ws_dir** (assignment, L17108–L17108)
  - Signature: `ws_dir`
- **MisoraApp.open_project.session** (assignment, L17110–L17110)
  - Signature: `session`
- **MisoraApp.open_project.resolved_entries** (assignment, L17116–L17116)
  - Signature: `resolved_entries`
- **MisoraApp.open_project.missing_labels** (assignment, L17117–L17117)
  - Signature: `missing_labels`
- **MisoraApp.open_project.resolved** (assignment, L17119–L17119)
  - Signature: `resolved`
- **MisoraApp.open_project.target_paths** (assignment, L17124–L17124)
  - Signature: `target_paths`
- **MisoraApp.open_project.diff_entries** (assignment, L17131–L17136)
  - Signature: `diff_entries`
- **MisoraApp.open_project.dlg** (assignment, L17137–L17137)
  - Signature: `dlg`
- **MisoraApp.open_project.choice** (assignment, L17138–L17138)
  - Signature: `choice`
- **MisoraApp.open_project.info** (assignment, L17143–L17143)
  - Signature: `info`
- **MisoraApp.open_project.is_doc_dirty** (assignment, L17144–L17146)
  - Signature: `is_doc_dirty`
- **MisoraApp.open_project.unresolved_notices** (assignment, L17152–L17152)
  - Signature: `unresolved_notices`
- **MisoraApp.open_project.opened_entries** (assignment, L17153–L17153)
  - Signature: `opened_entries`
- **MisoraApp.open_project.doc_key** (assignment, L17164–L17164)
  - Signature: `doc_key`
- **MisoraApp.open_project.doc_entry** (assignment, L17167–L17167)
  - Signature: `doc_entry`
- **MisoraApp.open_project.doc** (assignment, L17168–L17168)
  - Signature: `doc`
- **MisoraApp.open_project.orig_map** (assignment, L17169–L17169)
  - Signature: `orig_map`
- **MisoraApp.open_project.stable_pairs** (assignment, L17170–L17170)
  - Signature: `stable_pairs`
- **MisoraApp.open_project.msg** (assignment, L17198–L17198)
  - Signature: `msg`
- **MisoraApp.open_project.target_active** (assignment, L17205–L17205)
  - Signature: `target_active`
- **MisoraApp.open_project.target_active** (assignment, L17207–L17207)
  - Signature: `target_active`
- **MisoraApp.open_project.active_key** (assignment, L17216–L17216)
  - Signature: `active_key`
- **MisoraApp.open_project.notices** (assignment, L17229–L17229)
  - Signature: `notices`
- **MisoraApp.open_project.full_notice** (assignment, L17235–L17235)
  - Signature: `full_notice`
- **MisoraApp._on_results_right_click** (function, L17246–L17262)
  - Signature: `def _on_results_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
  - `self`/`cls` attributes referenced: `_result_line_map`, `_show_file_context_menu`, `active_search_results`, `txt_results`
- **MisoraApp._on_results_right_click.idx_str** (assignment, L17248–L17248)
  - Signature: `idx_str`
- **MisoraApp._on_results_right_click.line_no** (assignment, L17249–L17249)
  - Signature: `line_no`
- **MisoraApp._on_results_right_click.entry** (assignment, L17250–L17250)
  - Signature: `entry`
- **MisoraApp._on_results_right_click.target_path** (assignment, L17251–L17251)
  - Signature: `target_path`
- **MisoraApp._on_results_right_click.target_path** (assignment, L17255–L17255)
  - Signature: `target_path`
- **MisoraApp._on_results_right_click.res_idx** (assignment, L17257–L17257)
  - Signature: `res_idx`
- **MisoraApp._on_results_right_click.target_path** (assignment, L17259–L17259)
  - Signature: `target_path`
- **MisoraApp._on_opened_files_right_click** (function, L17264–L17271)
  - Signature: `def _on_opened_files_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
  - `self`/`cls` attributes referenced: `_show_file_context_menu`, `txt_opened_files`
- **MisoraApp._on_opened_files_right_click.idx_str** (assignment, L17266–L17266)
  - Signature: `idx_str`
- **MisoraApp._on_opened_files_right_click.line_no** (assignment, L17267–L17267)
  - Signature: `line_no`
- **MisoraApp._on_opened_files_right_click.fpath** (assignment, L17268–L17268)
  - Signature: `fpath`
- **MisoraApp._show_file_context_menu** (function, L17273–L17325)
  - Signature: `def _show_file_context_menu(self, event: tk.Event, target_path: Path) -> None:`
  - Calls: `Path`, `Path.exists`, `best_contrast_fg`, `bool`, `doc_info.get`, `isinstance`, `menu.add_cascade`, `menu.add_command`, `menu.add_separator`, `menu.grab_release`, `menu.tk_popup`, `open_with.add_command`, `open_with.add_separator`, `self.open_documents.get`, `target_path.suffix.lower`, `tk.Menu`
  - Called by: `MisoraApp._on_opened_files_right_click`, `MisoraApp._on_results_right_click`
  - `self`/`cls` attributes referenced: `close_all_files`, `close_all_unmodified`, `current_file_path`, `external_editor_path`, `notepadpp_path`, `on_save`, `open_documents`, `theme`
- **MisoraApp._show_file_context_menu.t** (assignment, L17275–L17275)
  - Signature: `t`
- **MisoraApp._show_file_context_menu.panel_fg** (assignment, L17276–L17276)
  - Signature: `panel_fg`
- **MisoraApp._show_file_context_menu.accent_fg** (assignment, L17277–L17277)
  - Signature: `accent_fg`
- **MisoraApp._show_file_context_menu.menu** (assignment, L17279–L17279)
  - Signature: `menu`
- **MisoraApp._show_file_context_menu.doc_info** (assignment, L17288–L17288)
  - Signature: `doc_info`
- **MisoraApp._show_file_context_menu.is_bundle_target** (assignment, L17289–L17292)
  - Signature: `is_bundle_target`
- **MisoraApp._show_file_context_menu.save_label** (assignment, L17293–L17297)
  - Signature: `save_label`
- **MisoraApp._show_file_context_menu.save_cmd** (assignment, L17298–L17302)
  - Signature: `save_cmd`
- **MisoraApp._show_file_context_menu.open_with** (assignment, L17308–L17308)
  - Signature: `open_with`
- **MisoraApp._open_containing_folder** (function, L17327–L17335)
  - Signature: `def _open_containing_folder(self, target_path: Path) -> None:`
  - Calls: `self.logger.error`, `str`, `subprocess.Popen`, `target_path.exists`
  - `self`/`cls` attributes referenced: `logger`
- **MisoraApp._launch_editor_on_file** (function, L17337–L17351)
  - Signature: `def _launch_editor_on_file(self, exe: str, target_path: Path) -> None:`
  - Calls: `messagebox.askokcancel`, `messagebox.showerror`, `self.logger.exception`, `self.logger.info`, `str`, `subprocess.Popen`
  - Called by: `MisoraApp._choose_app_and_open`
  - `self`/`cls` attributes referenced: `current_file_path`, `is_dirty`, `logger`
- **MisoraApp._launch_editor_on_file.warn** (assignment, L17340–L17343)
  - Signature: `warn`
- **MisoraApp._choose_app_and_open** (function, L17353–L17357)
  - Signature: `def _choose_app_and_open(self, target_path: Path) -> None:`
  - Calls: `MisoraApp._launch_editor_on_file`
  - `self`/`cls` attributes referenced: `_launch_editor_on_file`
- **MisoraApp._choose_app_and_open.app** (assignment, L17355–L17355)
  - Signature: `app`
- **MisoraApp._copy_to_clipboard** (function, L17359–L17362)
  - Signature: `def _copy_to_clipboard(self, text: str) -> None:`
  - Calls: `self.clipboard_append`, `self.clipboard_clear`, `self.lbl_status.config`
  - `self`/`cls` attributes referenced: `clipboard_append`, `clipboard_clear`, `lbl_status`
- **MisoraApp._sync_external_editor_menu** (function, L17364–L17372)
  - Signature: `def _sync_external_editor_menu(self) -> None:`
  - Calls: `hasattr`, `self._ext_editor_menu.add_command`, `self._ext_editor_menu.add_separator`, `self._ext_editor_menu.delete`
  - Called by: `MisoraApp._build_menu`
  - `self`/`cls` attributes referenced: `_ext_editor_menu`, `external_editor_path`, `on_clear_external_editor`, `on_set_external_editor`
- **MisoraApp._sync_external_editor_menu.cur_desc** (assignment, L17371–L17371)
  - Signature: `cur_desc`
- **MisoraApp.on_set_external_editor** (function, L17374–L17383)
  - Signature: `def on_set_external_editor(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `external_editor_path`, `lbl_status`, `logger`
- **MisoraApp.on_set_external_editor.f** (assignment, L17375–L17378)
  - Signature: `f`
- **MisoraApp.on_clear_external_editor** (function, L17385–L17388)
  - Signature: `def on_clear_external_editor(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `external_editor_path`, `lbl_status`
- **MisoraApp.on_launch_datamine** (function, L17393–L17461)
  - Signature: `def on_launch_datamine(self) -> None:`
  - Calls: `MisoraApp.on_select_datamine_exe`, `_ReplaceRowProxy.pack`
  - `self`/`cls` attributes referenced: `_datamine_confirm_skip`, `datamine_exe`, `lbl_status`, `logger`, `on_select_datamine_exe`, `theme`, `wait_window`
- **MisoraApp.on_launch_datamine.ans** (assignment, L17396–L17396)
  - Signature: `ans`
- **MisoraApp.on_launch_datamine.exe_path** (assignment, L17401–L17401)
  - Signature: `exe_path`
- **MisoraApp.on_launch_datamine.dlg** (assignment, L17403–L17403)
  - Signature: `dlg`
- **MisoraApp.on_launch_datamine.t** (assignment, L17409–L17409)
  - Signature: `t`
- **MisoraApp.on_launch_datamine.confirmed** (assignment, L17412–L17412)
  - Signature: `confirmed`
- **MisoraApp.on_launch_datamine.skip_var** (assignment, L17413–L17413)
  - Signature: `skip_var`
- **MisoraApp.on_launch_datamine.msg** (assignment, L17415–L17415)
  - Signature: `msg`
- **MisoraApp.on_launch_datamine.cb** (assignment, L17418–L17418)
  - Signature: `cb`
- **MisoraApp.on_launch_datamine.btn_frame** (assignment, L17421–L17421)
  - Signature: `btn_frame`
- **MisoraApp.on_launch_datamine._cancel** (function, L17424–L17427)
  - Signature: `def _cancel(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp.on_launch_datamine._ok** (function, L17429–L17435)
  - Signature: `def _ok() -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`, `skip_var.get`
  - `self`/`cls` attributes referenced: `_datamine_confirm_skip`
- **MisoraApp.on_launch_datamine.btn_cancel** (assignment, L17440–L17440)
  - Signature: `btn_cancel`
- **MisoraApp.on_launch_datamine.btn_ok** (assignment, L17442–L17442)
  - Signature: `btn_ok`
- **MisoraApp.on_launch_datamine.cwd** (assignment, L17451–L17451)
  - Signature: `cwd`
- **MisoraApp.on_launch_datamine.cmd** (assignment, L17453–L17453)
  - Signature: `cmd`
- **MisoraApp.on_launch_datamine.cmd** (assignment, L17455–L17455)
  - Signature: `cmd`
- **MisoraApp.on_select_datamine_exe** (function, L17463–L17477)
  - Signature: `def on_select_datamine_exe(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - Called by: `MisoraApp.on_launch_datamine`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `datamine_exe`, `lbl_status`, `logger`
- **MisoraApp.on_select_datamine_exe.f** (assignment, L17464–L17472)
  - Signature: `f`
- **MisoraApp.on_open_datamine_folder** (function, L17479–L17483)
  - Signature: `def on_open_datamine_folder(self) -> None:`
  - Calls: `Path`, `Path.exists`, `messagebox.showinfo`, `str`, `subprocess.Popen`
  - `self`/`cls` attributes referenced: `datamine_exe`
- **MisoraApp.on_open_backups_folder** (function, L17488–L17490)
  - Signature: `def on_open_backups_folder(self) -> None:`
  - Calls: `MisoraApp._get_backup_dir`
  - `self`/`cls` attributes referenced: `_get_backup_dir`
- **MisoraApp.on_open_backups_folder.bak_dir** (assignment, L17489–L17489)
  - Signature: `bak_dir`
- **MisoraApp.on_open_project_folder** (function, L17492–L17503)
  - Signature: `def on_open_project_folder(self) -> None:`
  - Calls: `MisoraApp.on_open_paths_dialog`
  - Called by: `MisoraApp.on_open_bepinex_folder`
  - `self`/`cls` attributes referenced: `on_open_paths_dialog`, `xuat_search_roots`
- **MisoraApp.on_open_project_folder.p** (assignment, L17494–L17494)
  - Signature: `p`
- **MisoraApp.on_open_project_folder.p** (assignment, L17497–L17497)
  - Signature: `p`
- **MisoraApp.on_open_project_folder.ans** (assignment, L17501–L17501)
  - Signature: `ans`
- **MisoraApp.on_open_bepinex_folder** (function, L17505–L17507)
  - Signature: `def on_open_bepinex_folder(self) -> None:`
  - Calls: `MisoraApp.on_open_project_folder`
  - `self`/`cls` attributes referenced: `on_open_project_folder`
- **MisoraApp.on_open_program_folder** (function, L17509–L17510)
  - Signature: `def on_open_program_folder(self) -> None:`
  - Calls: `str`, `subprocess.Popen`
- **MisoraApp.on_open_xuat_text_folder** (function, L17512–L17540)
  - Signature: `def on_open_xuat_text_folder(self) -> None:`
  - Calls: `Path`, `cand.is_dir`, `getattr`, `is_dir`, `messagebox.showinfo`, `p.exists`, `proj_path.name.lower`, `r.is_dir`, `r.name.lower`, `str`, `subprocess.Popen`
  - `self`/`cls` attributes referenced: `xuat_search_roots`
- **MisoraApp.on_open_xuat_text_folder.p** (assignment, L17514–L17514)
  - Signature: `p`
- **MisoraApp.on_open_xuat_text_folder.proj** (assignment, L17515–L17515)
  - Signature: `proj`
- **MisoraApp.on_open_xuat_text_folder.proj_path** (assignment, L17517–L17517)
  - Signature: `proj_path`
- **MisoraApp.on_open_xuat_text_folder.candidates** (assignment, L17518–L17523)
  - Signature: `candidates`
- **MisoraApp.on_open_xuat_text_folder.p** (assignment, L17526–L17526)
  - Signature: `p`
- **MisoraApp.on_open_xuat_text_folder.p** (assignment, L17532–L17532)
  - Signature: `p`
- **MisoraApp.on_open_xuat_text_folder.p** (assignment, L17535–L17535)
  - Signature: `p`
- **MisoraApp.on_open_redirected_resources_folder** (function, L17542–L17562)
  - Signature: `def on_open_redirected_resources_folder(self) -> None:`
  - Calls: `Path`, `cand.is_dir`, `getattr`, `messagebox.showinfo`, `p.exists`, `str`, `subprocess.Popen`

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
- Previous: `MisoraApp.save_project.session` (L17067–L17074)
- Next: `MisoraApp.on_open_selected_search_folder` (L17564–L17569)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 17070–17093
```text
            active_box_idx=int(getattr(self, "current_box_idx", 0)),
            is_box0_active=bool(getattr(self, "is_box0_active", False)),
            view_mode=view_mode,
            search_scope=search_scope,
        )
        try:
            save_workspace(ws_path, session)
        except Exception as exc:
            self.logger.exception(f"Failed to save project '{ws_path.name}':", exc)
            messagebox.showerror("Save Project Error", f"Could not save project '{ws_path.name}':\n{exc}", parent=self)
            return False

        self._current_project_path = ws_path
        self.lbl_status.config(
            text=(
                f"Saved project '{ws_path.name}' ({len(file_entries)} file(s)) — "
                "story edits are not yet written to bundle/XUAT (Ctrl+Shift+S to save file)."
            )
        )
        self.show_toast(
            "Project (.misora) saved — story edits are not yet written to bundle/XUAT (use Ctrl+Shift+S to save file)."
        )
        return True

```
### After — source lines 17564–17587
```text
    def on_open_selected_search_folder(self) -> None:
        """Open the currently selected search folder in Windows Explorer."""
        if getattr(self, "selected_search_folder", None) and Path(self.selected_search_folder).is_dir():
            subprocess.Popen(["explorer.exe", str(self.selected_search_folder)])
        else:
            messagebox.showinfo("Search Folder", "No search folder is currently set. Choose one using the [...] button in the search bar or drag & drop a folder.")

    def on_open_paths_dialog(self) -> None:
        """Dialog to configure Backup Folder, Project/Mod Folder, Datamine Tool, External Editors, Config, and Debug Log."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Configure Paths, Backups & Folders")
        dlg.geometry("660x540")
        dlg.minsize(600, 480)
        dlg.transient(self)
        dlg.grab_set()
        dlg.configure(bg=t["bg_panel"])

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        # 1. Pack bottom button bar FIRST so it stays anchored and visible
        btn_bar = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=12)
        btn_bar.pack(side="bottom", fill="x")
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
