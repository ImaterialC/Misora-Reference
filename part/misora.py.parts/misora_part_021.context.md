# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `21` — original lines `14456:1` to `15232:3`
- Original byte range: `[ 678531, 715052 )`
- Exact source file: `misora_part_021_L14456-L15232.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `9772` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._process_search_queue`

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
### `MisoraApp._process_search_queue` (function, L14456–L14566)
```text
    def _process_search_queue(self) -> None:
        """Polls results from background worker thread and renders highlighted hits."""
        try:
            while True:
                msg = self.search_queue.get_nowait()
                kind = msg[0]

                # Drop stale search messages (BUG-22)
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._process_search_queue** (function, L14456–L14566)
  - Signature: `def _process_search_queue(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`
  - `self`/`cls` attributes referenced: `_file_group_lookup`, `_highlight_continuous_matches`, `_highlight_dialogue_matches`, `_is_searching`, `_process_search_queue`, `_progress_mgr`, `_render_search_results`, `_search_poll_job`, `_search_seq`, `active_search_results`, `after`, `btn_cancel`, `btn_find`, `lbl_results_title`, `lbl_status`, `logger`, `progress_bar`, `search_file_groups`, `search_queue`, `var_continuous_view`, `var_preview_compiled`, `winfo_exists`
- **MisoraApp._process_search_queue.msg** (assignment, L14460–L14460)
  - Signature: `msg`
- **MisoraApp._process_search_queue.kind** (assignment, L14461–L14461)
  - Signature: `kind`
- **MisoraApp._process_search_queue.seq** (assignment, L14464–L14464)
  - Signature: `seq`
- **MisoraApp._process_search_queue.seq** (assignment, L14466–L14466)
  - Signature: `seq`
- **MisoraApp._process_search_queue.seq** (assignment, L14468–L14468)
  - Signature: `seq`
- **MisoraApp._process_search_queue.seq** (assignment, L14470–L14470)
  - Signature: `seq`
- **MisoraApp._process_search_queue.batch_results** (assignment, L14481–L14481)
  - Signature: `batch_results`
- **MisoraApp._process_search_queue.res_idx** (assignment, L14484–L14484)
  - Signature: `res_idx`
- **MisoraApp._process_search_queue.fkey** (assignment, L14486–L14486)
  - Signature: `fkey`
- **MisoraApp._process_search_queue.grp** (assignment, L14487–L14487)
  - Signature: `grp`
- **MisoraApp._process_search_queue.grp** (assignment, L14489–L14494)
  - Signature: `grp`
- **MisoraApp._process_search_queue.total** (assignment, L14502–L14502)
  - Signature: `total`
- **MisoraApp._process_search_queue.skipped** (assignment, L14503–L14503)
  - Signature: `skipped`
- **MisoraApp._process_search_queue.skip_count** (assignment, L14504–L14504)
  - Signature: `skip_count`
- **MisoraApp._process_search_queue.cancel_ev** (assignment, L14505–L14505)
  - Signature: `cancel_ev`
- **MisoraApp._process_search_queue.is_cancelled** (assignment, L14506–L14506)
  - Signature: `is_cancelled`
- **MisoraApp._process_search_queue.skip_info** (assignment, L14509–L14509)
  - Signature: `skip_info`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14511–L14511)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14515–L14515)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14518–L14518)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.skip_info** (assignment, L14520–L14520)
  - Signature: `skip_info`
- **MisoraApp._process_search_queue.status_msg** (assignment, L14522–L14522)
  - Signature: `status_msg`
- **MisoraApp._process_search_queue.msg_seq** (assignment, L14527–L14527)
  - Signature: `msg_seq`
- **MisoraApp._process_search_queue.formatted_skipped** (assignment, L14536–L14541)
  - Signature: `formatted_skipped`
- **MisoraApp._process_search_queue.search_th** (assignment, L14557–L14557)
  - Signature: `search_th`
- **MisoraApp._process_search_queue.keep_polling** (assignment, L14558–L14562)
  - Signature: `keep_polling`
- **MisoraApp._render_search_results** (function, L14568–L14629)
  - Signature: `def _render_search_results(self) -> None:`
  - Calls: `len`, `max`, `self._result_idx_to_line.clear`, `self._result_line_map.clear`, `self.txt_results.config`, `self.txt_results.delete`, `self.txt_results.insert`, `self.txt_results.tag_add`, `self.txt_results.yview`, `self.txt_results.yview_moveto`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._process_search_queue`, `MisoraApp._select_result_index`
  - `self`/`cls` attributes referenced: `_result_idx_to_line`, `_result_line_map`, `_selected_result_idx`, `active_search_results`, `search_file_groups`, `txt_results`
- **MisoraApp._render_search_results.y_frac** (assignment, L14570–L14570)
  - Signature: `y_frac`
- **MisoraApp._render_search_results.line_no** (assignment, L14577–L14577)
  - Signature: `line_no`
- **MisoraApp._render_search_results.fp** (assignment, L14579–L14579)
  - Signature: `fp`
- **MisoraApp._render_search_results.indices** (assignment, L14580–L14580)
  - Signature: `indices`
- **MisoraApp._render_search_results.collapsed** (assignment, L14581–L14581)
  - Signature: `collapsed`
- **MisoraApp._render_search_results.arrow** (assignment, L14582–L14582)
  - Signature: `arrow`
- **MisoraApp._render_search_results.count_word** (assignment, L14583–L14583)
  - Signature: `count_word`
- **MisoraApp._render_search_results.header_text** (assignment, L14584–L14584)
  - Signature: `header_text`
- **MisoraApp._render_search_results.line_no** (assignment, L14588–L14588)
  - Signature: `line_no`
- **MisoraApp._render_search_results.r** (assignment, L14594–L14594)
  - Signature: `r`
- **MisoraApp._render_search_results.box_str** (assignment, L14595–L14595)
  - Signature: `box_str`
- **MisoraApp._render_search_results.prefix_indent** (assignment, L14596–L14596)
  - Signature: `prefix_indent`
- **MisoraApp._render_search_results.speaker_prefix** (assignment, L14597–L14597)
  - Signature: `speaker_prefix`
- **MisoraApp._render_search_results.snippet** (assignment, L14598–L14598)
  - Signature: `snippet`
- **MisoraApp._render_search_results.row_tags** (assignment, L14600–L14600)
  - Signature: `row_tags`
- **MisoraApp._render_search_results.snip_col_start** (assignment, L14609–L14609)
  - Signature: `snip_col_start`
- **MisoraApp._render_search_results.sp_offset** (assignment, L14613–L14613)
  - Signature: `sp_offset`
- **MisoraApp._render_search_results.hs** (assignment, L14614–L14614)
  - Signature: `hs`
- **MisoraApp._render_search_results.he** (assignment, L14615–L14615)
  - Signature: `he`
- **MisoraApp._render_search_results.hs** (assignment, L14619–L14619)
  - Signature: `hs`
- **MisoraApp._render_search_results.he** (assignment, L14620–L14620)
  - Signature: `he`
- **MisoraApp._render_search_results.line_no** (assignment, L14626–L14626)
  - Signature: `line_no`
- **MisoraApp._on_results_click** (function, L14631–L14648)
  - Signature: `def _on_results_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._render_search_results`, `MisoraApp._select_result_index`
  - `self`/`cls` attributes referenced: `_file_group_lookup`, `_render_search_results`, `_result_line_map`, `_select_result_index`, `txt_results`
- **MisoraApp._on_results_click.idx_str** (assignment, L14634–L14634)
  - Signature: `idx_str`
- **MisoraApp._on_results_click.line_no** (assignment, L14635–L14635)
  - Signature: `line_no`
- **MisoraApp._on_results_click.entry** (assignment, L14636–L14636)
  - Signature: `entry`
- **MisoraApp._on_results_click.grp** (assignment, L14642–L14642)
  - Signature: `grp`
- **MisoraApp._on_results_step** (function, L14650–L14661)
  - Signature: `def _on_results_step(self, delta: int) -> str:`
  - Calls: `MisoraApp._select_result_index`
  - `self`/`cls` attributes referenced: `_select_result_index`, `_selected_result_idx`, `active_search_results`
- **MisoraApp._on_results_step.next_idx** (assignment, L14656–L14656)
  - Signature: `next_idx`
- **MisoraApp._on_results_step.next_idx** (assignment, L14658–L14658)
  - Signature: `next_idx`
- **MisoraApp._select_result_index** (function, L14663–L14749)
  - Signature: `def _select_result_index(self, idx: int, jump: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`, `MisoraApp._update_views`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._on_results_step`
  - `self`/`cls` attributes referenced: `_file_group_lookup`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_highlight_dialogue_matches`, `_render_search_results`, `_result_idx_to_line`, `_selected_result_idx`, `_update_views`, `active_search_results`, `current_box_idx`, `current_doc`, `current_file_path`, `entry_box0_subtitle`, `entry_box0_title`, `entry_speaker`, `is_box0_active`, `open_file`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `txt_results`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._select_result_index.res** (assignment, L14669–L14669)
  - Signature: `res`
- **MisoraApp._select_result_index.grp** (assignment, L14671–L14671)
  - Signature: `grp`
- **MisoraApp._select_result_index.target_line** (assignment, L14678–L14678)
  - Signature: `target_line`
- **MisoraApp._select_result_index.target_widget** (assignment, L14743–L14743)
  - Signature: `target_widget`
- **MisoraApp._select_result_index.s_idx** (assignment, L14745–L14745)
  - Signature: `s_idx`
- **MisoraApp._select_result_index.e_idx** (assignment, L14746–L14746)
  - Signature: `e_idx`
- **MisoraApp.on_clear_search** (function, L14751–L14759)
  - Signature: `def on_clear_search(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._reset_search_results_state`
  - `self`/`cls` attributes referenced: `_highlight_continuous_matches`, `_is_searching`, `_reset_search_results_state`, `active_search_options`, `lbl_results_title`, `txt_continuous`, `txt_dialogue`
- **MisoraApp._sync_recent_files_menu** (function, L14764–L14783)
  - Signature: `def _sync_recent_files_menu(self) -> None:`
  - Calls: `getattr`, `hasattr`, `isinstance`, `p.exists`, `self.recent_menu.add_command`, `self.recent_menu.add_separator`, `self.recent_menu.delete`
  - `self`/`cls` attributes referenced: `_clear_recent_files`, `recent_menu`
- **MisoraApp._sync_recent_files_menu.recents** (assignment, L14769–L14769)
  - Signature: `recents`
- **MisoraApp._sync_recent_files_menu.valid_recents** (assignment, L14770–L14770)
  - Signature: `valid_recents`
- **MisoraApp._clear_recent_files** (function, L14785–L14788)
  - Signature: `def _clear_recent_files(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `recent_files`, `show_toast`
- **MisoraApp.on_open_file** (function, L14790–L14826)
  - Signature: `def on_open_file(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_save_user_prefs`, `last_opened_dir`, `logger`, `open_documents`, `open_file`
- **MisoraApp.on_open_file.init_dir** (assignment, L14791–L14791)
  - Signature: `init_dir`
- **MisoraApp.on_open_file.raw_files** (assignment, L14792–L14801)
  - Signature: `raw_files`
- **MisoraApp.on_open_file.files** (assignment, L14805–L14805)
  - Signature: `files`
- **MisoraApp.on_open_file.files** (assignment, L14807–L14807)
  - Signature: `files`
- **MisoraApp.on_open_file.opened_any** (assignment, L14811–L14811)
  - Signature: `opened_any`
- **MisoraApp.on_open_file.last_success** (assignment, L14812–L14812)
  - Signature: `last_success`
- **MisoraApp.on_open_file.p** (assignment, L14815–L14815)
  - Signature: `p`
- **MisoraApp.on_open_file.opened_any** (assignment, L14818–L14818)
  - Signature: `opened_any`
- **MisoraApp.on_open_file.last_success** (assignment, L14819–L14819)
  - Signature: `last_success`
- **MisoraApp.on_open_folder** (function, L14828–L14835)
  - Signature: `def on_open_folder(self) -> None:`
  - Calls: `MisoraApp._process_opened_folder`
  - Called by: `MisoraApp.on_browse_scope_path`
  - `self`/`cls` attributes referenced: `_process_opened_folder`, `last_opened_dir`, `selected_search_folder`
- **MisoraApp.on_open_folder.init_dir** (assignment, L14830–L14832)
  - Signature: `init_dir`
- **MisoraApp.on_open_folder.f** (assignment, L14833–L14833)
  - Signature: `f`
- **MisoraApp._get_project_display_path** (function, L14837–L14851)
  - Signature: `def _get_project_display_path(self) -> str:`
  - Calls: `Path`, `Path.exists`, `first_root.exists`, `getattr`, `str`
  - Called by: `MisoraApp._sync_scope_widgets`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_paths_dialog`
  - `self`/`cls` attributes referenced: `bepinex_project_folder`, `project_folder`, `xuat_search_roots`
- **MisoraApp._get_project_display_path.p** (assignment, L14839–L14839)
  - Signature: `p`
- **MisoraApp._get_project_display_path.first_root** (assignment, L14843–L14843)
  - Signature: `first_root`
- **MisoraApp._get_project_display_path.parent_dir** (assignment, L14848–L14848)
  - Signature: `parent_dir`
- **MisoraApp._on_folder_path_var_trace** (function, L14853–L14868)
  - Signature: `def _on_folder_path_var_trace(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
  - `self`/`cls` attributes referenced: `_set_project_folder`, `folder_path_var`, `selected_search_folder`
- **MisoraApp._on_folder_path_var_trace.scope_v** (assignment, L14857–L14857)
  - Signature: `scope_v`
- **MisoraApp._on_folder_path_var_trace.s** (assignment, L14860–L14860)
  - Signature: `s`
- **MisoraApp._on_folder_path_var_trace.val** (assignment, L14861–L14861)
  - Signature: `val`
- **MisoraApp._on_folder_path_var_trace.p** (assignment, L14864–L14864)
  - Signature: `p`
- **MisoraApp._sync_scope_widgets** (function, L14870–L14902)
  - Signature: `def _sync_scope_widgets(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp._process_opened_folder`, `MisoraApp.on_show_find`, `MisoraApp.on_show_replace`, `MisoraApp.open_project`
  - `self`/`cls` attributes referenced: `_get_project_display_path`, `_syncing_folder_path_var`, `btn_browse_search_folder`, `folder_path_entry`, `folder_path_var`, `scope_var`, `selected_search_folder`
- **MisoraApp._sync_scope_widgets.scope** (assignment, L14874–L14874)
  - Signature: `scope`
- **MisoraApp.on_browse_scope_path** (function, L14904–L14910)
  - Signature: `def on_browse_scope_path(self) -> None:`
  - Calls: `MisoraApp.on_browse_project_folder`, `MisoraApp.on_open_folder`
  - `self`/`cls` attributes referenced: `on_browse_project_folder`, `on_open_folder`, `scope_var`
- **MisoraApp.on_browse_scope_path.scope** (assignment, L14906–L14906)
  - Signature: `scope`
- **MisoraApp.on_browse_project_folder** (function, L14912–L14922)
  - Signature: `def on_browse_project_folder(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp._save_user_prefs`, `MisoraApp._set_project_folder`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_browse_scope_path`
  - `self`/`cls` attributes referenced: `_get_project_display_path`, `_save_user_prefs`, `_set_project_folder`, `folder_path_var`, `lbl_status`, `show_toast`
- **MisoraApp.on_browse_project_folder.init_dir** (assignment, L14914–L14914)
  - Signature: `init_dir`
- **MisoraApp.on_browse_project_folder.d** (assignment, L14915–L14915)
  - Signature: `d`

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
- Previous: `MisoraApp._run_background_search.total_found` (L14438–L14438)
- Next: `MisoraApp.on_replace_all` (L15233–L15864)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 14432–14455
```text
                            on_progress=on_prog,
                            should_cancel=_is_cancelled,
                            in_memory_docs=mem_docs,
                            on_error=on_err,
                            skip_paths=skip_paths,
                        )
                    total_found += len(results)
                    if not _put_queue_cancellable(
                        self.search_queue,
                        ("batch", results, search_seq),
                        cancel_event=cancel_event,
                        legacy_flag_getter=_is_cancelled if cancel_event is None else None,
                    ):
                        break
                except Exception as ex:
                    skipped_entries.append((Path(target), str(ex)))
        finally:
            _put_queue_cancellable(
                self.search_queue,
                ("finished", total_found, skipped_entries, search_seq),
                cancel_event=cancel_event,
                legacy_flag_getter=_is_cancelled if cancel_event is None else None,
            )

```
### After — source lines 15233–15256
```text
    def on_replace_all(self) -> None:
        """Replace all occurrences in current file or across project/folder (BUG-24)."""
        find_text = self.search_var.get()
        replace_text = self.replace_var.get()
        if not find_text:
            return

        match_case = bool(getattr(self, "var_case", None) and self.var_case.get())
        use_regex = bool(getattr(self, "var_regex", None) and self.var_regex.get())
        ignore_ws = bool(getattr(self, "var_ignore_ws", None) and self.var_ignore_ws.get()) if getattr(self, "var_ignore_ws", None) is not None else False

        try:
            opts = SearchOptions(
                query=find_text,
                match_case=match_case,
                use_regex=use_regex,
                ignore_whitespace=ignore_ws,
            )
            search_engine = getattr(self, "search_engine", None)
            compile_fn = search_engine._compile_matcher if search_engine else ProjectSearchEngine._compile_matcher
            matcher = compile_fn(opts)
        except Exception as e:
            self.set_status(f"Invalid search pattern: {e}", is_error=True)
            messagebox.showerror("Search Error", f"Invalid search pattern:\n{e}")
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
