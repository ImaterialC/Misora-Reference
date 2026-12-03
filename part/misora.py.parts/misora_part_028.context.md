# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `28` — original lines `19855:1` to `20634:13`
- Original byte range: `[ 949330, 984061 )`
- Exact source file: `misora_part_028_L19855-L20634.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `file_end`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9354` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._get_xuat_index_roots`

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
### `MisoraApp._get_xuat_index_roots` (function, L19855–L19862)
```text
    def _get_xuat_index_roots(self) -> List[Path]:
        """Collect candidate roots for strict BepInEx\\Translation\\en\\Text XUAT indexing."""
        roots: List[Path] = []
        if getattr(self, "xuat_search_roots", None):
            roots.extend(self.xuat_search_roots)
        elif getattr(self, "project_folder", None):
            roots.append(self.project_folder)
        return resolve_xuat_text_roots(roots)
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._get_xuat_index_roots** (function, L19855–L19862)
  - Signature: `def _get_xuat_index_roots(self) -> List[Path]:`
  - Calls: `getattr`, `resolve_xuat_text_roots`, `roots.append`, `roots.extend`
  - Called by: `MisoraApp._get_or_build_xuat_index`, `MisoraApp._refresh_xuat_index_async`, `MisoraApp.on_clean_archive_xuat`
  - `self`/`cls` attributes referenced: `project_folder`, `xuat_search_roots`
- **MisoraApp._get_xuat_index_roots.roots** (assignment, L19857–L19857)
  - Signature: `roots`
- **MisoraApp._refresh_xuat_index_async** (function, L19864–L19921)
  - Signature: `def _refresh_xuat_index_async(          self,          on_ready: Optional[Callable[[Optional[XuatIndex], Optional[str]], None]] = None,          show_progress: bool = True,      ) -> int:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp._set_project_folder`
  - `self`/`cls` attributes referenced: `_get_xuat_index_roots`, `_poll_xuat_index_queue`, `_xuat_index_callbacks`, `_xuat_index_cancel`, `_xuat_index_poll_id`, `_xuat_index_queue`, `_xuat_index_seq`, `_xuat_index_thread`, `after`, `winfo_exists`, `xuat_entries`, `xuat_index`
- **MisoraApp._refresh_xuat_index_async.strict_roots** (assignment, L19875–L19875)
  - Signature: `strict_roots`
- **MisoraApp._refresh_xuat_index_async.seq** (assignment, L19888–L19888)
  - Signature: `seq`
- **MisoraApp._refresh_xuat_index_async.cancel_ev** (assignment, L19889–L19889)
  - Signature: `cancel_ev`
- **MisoraApp._refresh_xuat_index_async.mgr** (assignment, L19894–L19894)
  - Signature: `mgr`
- **MisoraApp._refresh_xuat_index_async.out_q** (assignment, L19899–L19899)
  - Signature: `out_q`
- **MisoraApp._refresh_xuat_index_async.progress_lock** (assignment, L19900–L19900)
  - Signature: `progress_lock`
- **MisoraApp._refresh_xuat_index_async.latest_progress** (assignment, L19901–L19901)
  - Signature: `latest_progress`
- **MisoraApp._refresh_xuat_index_async._on_idx_progress** (function, L19903–L19907)
  - Signature: `def _on_idx_progress(cnt: int, fname: str) -> None:`
  - Calls: `cancel_ev.is_set`
- **MisoraApp._refresh_xuat_index_async._worker** (function, L19909–L19914)
  - Signature: `def _worker() -> None:`
  - Calls: `build_xuat_index`, `out_q.put`, `str`
- **MisoraApp._refresh_xuat_index_async._worker.idx** (assignment, L19911–L19911)
  - Signature: `idx`
- **MisoraApp._refresh_xuat_index_async.t** (assignment, L19916–L19916)
  - Signature: `t`
- **MisoraApp._poll_xuat_index_queue** (function, L19923–L19977)
  - Signature: `def _poll_xuat_index_queue(self) -> None:`
  - Calls: `cb`, `getattr`, `len`, `list`, `mgr.complete`, `mgr.fail`, `self._xuat_index_queue.get_nowait`, `self.after`, `self.logger.warning`, `self.winfo_exists`, `str`
  - `self`/`cls` attributes referenced: `_poll_xuat_index_queue`, `_xuat_index_callbacks`, `_xuat_index_poll_id`, `_xuat_index_queue`, `_xuat_index_seq`, `after`, `logger`, `winfo_exists`, `xuat_entries`, `xuat_index`
- **MisoraApp._poll_xuat_index_queue.latest_applied** (assignment, L19928–L19928)
  - Signature: `latest_applied`
- **MisoraApp._poll_xuat_index_queue.latest_idx** (assignment, L19929–L19929)
  - Signature: `latest_idx`
- **MisoraApp._poll_xuat_index_queue.latest_err** (assignment, L19930–L19930)
  - Signature: `latest_err`
- **MisoraApp._poll_xuat_index_queue.mgr** (assignment, L19931–L19931)
  - Signature: `mgr`
- **MisoraApp._poll_xuat_index_queue.latest_idx** (assignment, L19941–L19941)
  - Signature: `latest_idx`
- **MisoraApp._poll_xuat_index_queue.latest_applied** (assignment, L19942–L19942)
  - Signature: `latest_applied`
- **MisoraApp._poll_xuat_index_queue.n_indexed** (assignment, L19944–L19944)
  - Signature: `n_indexed`
- **MisoraApp._poll_xuat_index_queue.n_scanned** (assignment, L19945–L19945)
  - Signature: `n_scanned`
- **MisoraApp._poll_xuat_index_queue.n_skipped** (assignment, L19946–L19946)
  - Signature: `n_skipped`
- **MisoraApp._poll_xuat_index_queue.n_entries** (assignment, L19947–L19947)
  - Signature: `n_entries`
- **MisoraApp._poll_xuat_index_queue.n_unique** (assignment, L19948–L19948)
  - Signature: `n_unique`
- **MisoraApp._poll_xuat_index_queue.n_dup** (assignment, L19949–L19949)
  - Signature: `n_dup`
- **MisoraApp._poll_xuat_index_queue.skip_part** (assignment, L19950–L19950)
  - Signature: `skip_part`
- **MisoraApp._poll_xuat_index_queue.latest_err** (assignment, L19961–L19961)
  - Signature: `latest_err`
- **MisoraApp._poll_xuat_index_queue.latest_applied** (assignment, L19962–L19962)
  - Signature: `latest_applied`
- **MisoraApp._poll_xuat_index_queue.pending_cbs** (assignment, L19969–L19969)
  - Signature: `pending_cbs`
- **MisoraApp._get_or_build_xuat_index** (function, L19979–L19988)
  - Signature: `def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp.on_import_from_xuat`
  - `self`/`cls` attributes referenced: `_get_xuat_index_roots`, `xuat_entries`, `xuat_index`
- **MisoraApp._get_or_build_xuat_index.strict_roots** (assignment, L19981–L19981)
  - Signature: `strict_roots`
- **MisoraApp._get_or_build_xuat_index.idx** (assignment, L19985–L19985)
  - Signature: `idx`
- **MisoraApp.on_import_from_xuat** (function, L19990–L20013)
  - Signature: `def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._get_or_build_xuat_index`
  - `self`/`cls` attributes referenced: `_close_side_drawer`, `_get_or_build_xuat_index`, `_import_xuat_dialog`, `current_doc`
- **MisoraApp.on_import_from_xuat.idx** (assignment, L20000–L20000)
  - Signature: `idx`
- **MisoraApp.on_import_from_xuat.existing** (assignment, L20001–L20001)
  - Signature: `existing`
- **MisoraApp.on_import_from_xuat.dlg** (assignment, L20011–L20011)
  - Signature: `dlg`
- **MisoraApp._get_xuat_archive_dir** (function, L20015–L20020)
  - Signature: `def _get_xuat_archive_dir(self) -> Path:`
  - Calls: `Path`, `default_archive_dir`, `getattr`
- **MisoraApp._get_xuat_archive_dir.raw_dir** (assignment, L20017–L20017)
  - Signature: `raw_dir`
- **MisoraApp._on_toggle_xuat_safety_backup** (function, L20022–L20050)
  - Signature: `def _on_toggle_xuat_safety_backup(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `lbl_status`, `logger`, `var_xuat_safety_backup`, `xuat_safety_backup_enabled`
- **MisoraApp._on_toggle_xuat_safety_backup.new_val** (assignment, L20024–L20024)
  - Signature: `new_val`
- **MisoraApp._on_toggle_xuat_safety_backup.ok** (assignment, L20026–L20034)
  - Signature: `ok`
- **MisoraApp._on_toggle_xuat_safety_backup.state_lbl** (assignment, L20041–L20041)
  - Signature: `state_lbl`
- **MisoraApp._on_toggle_xuat_safety_backup.cleanup_dlg** (assignment, L20044–L20044)
  - Signature: `cleanup_dlg`
- **MisoraApp._on_xuat_cleanup_settings_dialog** (function, L20052–L20065)
  - Signature: `def _on_xuat_cleanup_settings_dialog(self) -> Optional["XuatCleanupSettingsDialog"]:`
  - Calls: `XuatCleanupSettingsDialog`, `existing.focus_force`, `existing.lift`, `existing.winfo_exists`, `getattr`
  - `self`/`cls` attributes referenced: `_xuat_cleanup_settings_dialog`
- **MisoraApp._on_xuat_cleanup_settings_dialog.existing** (assignment, L20054–L20054)
  - Signature: `existing`
- **MisoraApp._on_xuat_cleanup_settings_dialog.dlg** (assignment, L20063–L20063)
  - Signature: `dlg`
- **MisoraApp._close_existing_xuat_cleanup_dialog** (function, L20067–L20111)
  - Signature: `def _close_existing_xuat_cleanup_dialog(self) -> bool:`
  - Calls: `MisoraApp.destroy`
  - Called by: `MisoraApp.on_clean_archive_xuat`
  - `self`/`cls` attributes referenced: `_xuat_cleanup_dialog`, `logger`
- **MisoraApp._close_existing_xuat_cleanup_dialog.existing** (assignment, L20069–L20069)
  - Signature: `existing`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20072–L20072)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20074–L20074)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20076–L20076)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20097–L20097)
  - Signature: `still_exists`
- **MisoraApp._close_existing_xuat_cleanup_dialog.still_exists** (assignment, L20099–L20099)
  - Signature: `still_exists`
- **MisoraApp.on_clean_archive_xuat** (function, L20113–L20141)
  - Signature: `def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:`
  - Calls: `MisoraApp._close_existing_xuat_cleanup_dialog`, `MisoraApp._get_xuat_index_roots`
  - `self`/`cls` attributes referenced: `_close_existing_xuat_cleanup_dialog`, `_get_xuat_index_roots`, `_xuat_cleanup_dialog`, `current_doc`
- **MisoraApp.on_clean_archive_xuat.existing** (assignment, L20120–L20120)
  - Signature: `existing`
- **MisoraApp.on_clean_archive_xuat.fps** (assignment, L20130–L20130)
  - Signature: `fps`
- **MisoraApp.on_clean_archive_xuat.dlg** (assignment, L20131–L20139)
  - Signature: `dlg`
- **MisoraApp.on_export_script** (function, L20143–L20182)
  - Signature: `def on_export_script(self, file_path: Optional[Union[str, Path]] = None) -> Optional[Path]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `current_doc`, `current_file_path`, `lbl_status`, `logger`, `show_toast`
- **MisoraApp.on_export_script.init_name** (assignment, L20150–L20150)
  - Signature: `init_name`
- **MisoraApp.on_export_script.file_types** (assignment, L20151–L20155)
  - Signature: `file_types`
- **MisoraApp.on_export_script.selected** (assignment, L20156–L20162)
  - Signature: `selected`
- **MisoraApp.on_export_script.target_path** (assignment, L20165–L20165)
  - Signature: `target_path`
- **MisoraApp.on_export_script.target_path** (assignment, L20167–L20167)
  - Signature: `target_path`
- **MisoraApp.on_export_script.csif_text** (assignment, L20171–L20171)
  - Signature: `csif_text`
- **MisoraApp.on_export_script.box_count** (assignment, L20179–L20179)
  - Signature: `box_count`
- **MisoraApp.on_apply_translation_clipboard** (assignment, L20185–L20185)
  - Signature: `on_apply_translation_clipboard`
- **MisoraApp._get_word_wrap_params** (function, L20187–L20191)
  - Signature: `def _get_word_wrap_params(self) -> Tuple[Callable[[str], int], int]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`
  - `self`/`cls` attributes referenced: `_get_54d_reference_safe_w`, `_get_dialogue_measure_font`
- **MisoraApp._get_word_wrap_params.f** (assignment, L20189–L20189)
  - Signature: `f`
- **MisoraApp._get_word_wrap_params.safe_w** (assignment, L20190–L20190)
  - Signature: `safe_w`
- **MisoraApp.apply_auto_word_wrap** (function, L20193–L20329)
  - Signature: `def apply_auto_word_wrap(          self,          scope: str = "all",          reflow_existing_breaks: bool = False,      ) -> Dict[str, int]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`
  - `self`/`cls` attributes referenced: `_commit_widget_edit`, `_dirty_state_changed`, `_flush_quick_edit_session`, `_get_word_wrap_params`, `_mark_document_dirty`, `_measure_dialogue_metrics`, `_modified_box_uids`, `_modified_boxes`, `_update_char_overflow_indicator`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `lbl_status`, `show_toast`, `undo_journal`
- **MisoraApp.apply_auto_word_wrap.stats** (assignment, L20199–L20199)
  - Signature: `stats`
- **MisoraApp.apply_auto_word_wrap.doc** (assignment, L20200–L20200)
  - Signature: `doc`
- **MisoraApp.apply_auto_word_wrap.total** (assignment, L20207–L20207)
  - Signature: `total`
- **MisoraApp.apply_auto_word_wrap.targets** (assignment, L20212–L20212)
  - Signature: `targets`
- **MisoraApp.apply_auto_word_wrap.targets** (assignment, L20214–L20214)
  - Signature: `targets`
- **MisoraApp.apply_auto_word_wrap.targets** (assignment, L20216–L20216)
  - Signature: `targets`
- **MisoraApp.apply_auto_word_wrap.wrapped_count** (assignment, L20224–L20224)
  - Signature: `wrapped_count`
- **MisoraApp.apply_auto_word_wrap.skipped_locked** (assignment, L20225–L20225)
  - Signature: `skipped_locked`
- **MisoraApp.apply_auto_word_wrap.still_over_3** (assignment, L20226–L20226)
  - Signature: `still_over_3`
- **MisoraApp.apply_auto_word_wrap.skipped_locked** (assignment, L20234–L20234)
  - Signature: `skipped_locked`
- **MisoraApp.apply_auto_word_wrap.box** (assignment, L20237–L20237)
  - Signature: `box`
- **MisoraApp.apply_auto_word_wrap.b_uid** (assignment, L20238–L20238)
  - Signature: `b_uid`
- **MisoraApp.apply_auto_word_wrap.old_sp** (assignment, L20239–L20239)
  - Signature: `old_sp`
- **MisoraApp.apply_auto_word_wrap.old_tx** (assignment, L20240–L20240)
  - Signature: `old_tx`
- **MisoraApp.apply_auto_word_wrap.old_segs** (assignment, L20243–L20243)
  - Signature: `old_segs`
- **MisoraApp.apply_auto_word_wrap.new_segs** (assignment, L20244–L20254)
  - Signature: `new_segs`
- **MisoraApp.apply_auto_word_wrap.joined_tx** (assignment, L20256–L20256)
  - Signature: `joined_tx`
- **MisoraApp.apply_auto_word_wrap.refreshed_box** (assignment, L20258–L20258)
  - Signature: `refreshed_box`
- **MisoraApp.apply_auto_word_wrap.committed_tx** (assignment, L20259–L20259)
  - Signature: `committed_tx`
- **MisoraApp.apply_auto_word_wrap.committed_new_segs** (assignment, L20260–L20260)
  - Signature: `committed_new_segs`
- **MisoraApp.apply_auto_word_wrap.wrapped_count** (assignment, L20278–L20278)
  - Signature: `wrapped_count`
- **MisoraApp.apply_auto_word_wrap.res** (assignment, L20280–L20285)
  - Signature: `res`
- **MisoraApp.apply_auto_word_wrap.refreshed_box** (assignment, L20288–L20288)
  - Signature: `refreshed_box`
- **MisoraApp.apply_auto_word_wrap.committed_tx** (assignment, L20289–L20289)
  - Signature: `committed_tx`
- **MisoraApp.apply_auto_word_wrap.wrapped_count** (assignment, L20307–L20307)
  - Signature: `wrapped_count`
- **MisoraApp.apply_auto_word_wrap.still_over_3** (assignment, L20310–L20310)
  - Signature: `still_over_3`
- **MisoraApp.apply_auto_word_wrap.summary** (assignment, L20320–L20320)
  - Signature: `summary`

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
- Previous: `MisoraApp.on_import_script.content` (L19843–L19843)
- Next: none

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 19831–19854
```text
            if not selected:
                return
            target_file = Path(selected)
        else:
            target_file = Path(file_path)

        if not target_file.is_file():
            messagebox.showerror("File Not Found", f"Cannot find import file:\n{target_file}", parent=self)
            return

        try:
            decoded = read_text_file_strictly(target_file)
            content = decoded.text
        except UnicodeDecodeError as exc:
            self.logger.exception("Failed to decode import file:", exc)
            messagebox.showerror("Import Failed", f"Could not decode script file:\n{exc}", parent=self)
            return
        except Exception as exc:
            self.logger.exception("Failed to read import file:", exc)
            messagebox.showerror("Import Failed", f"Could not read script file:\n{exc}", parent=self)
            return

        self._show_paste_preview_and_apply(content, source_label=f"Import ({target_file.name})", confirm=confirm)

```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
