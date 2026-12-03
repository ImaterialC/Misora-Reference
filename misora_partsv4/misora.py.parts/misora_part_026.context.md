# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `26` — original lines `12193:1` to `12681:3`
- Original byte range: `[ 568764, 591736 )`
- Exact source file: `misora_part_026_L12193-L12681.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5869` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._commit_speaker_edit`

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
### `MisoraApp._commit_speaker_edit` (function, L12193–L12429)
```text
    def _commit_speaker_edit(self, source: str = "keyboard") -> bool:
        """Central edit commit path for speaker entry edits (Rule 11, F20, U-4).
        Returns True if a mutation occurred, False if no-op, locked, or aborted.
        """
        if getattr(self, "_suppress_continuous_events", False):
            return False
        if getattr(self, "is_box0_active", False):
            return False
```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._commit_speaker_edit** (function, L12193–L12429)
  - Signature: `def _commit_speaker_edit(self, source: str = "keyboard") -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._patch_as_visible_card_header`, `MisoraApp._refresh_continuous_box_header`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._reset_speaker_pin`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._set_as_active_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._assign_speaker_to_current_box`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_edited`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._on_speaker_virtual_edit`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_card_widgets`, `_dirty_state_changed`, `_flush_quick_edit_session`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_patch_as_visible_card_header`, `_refresh_continuous_box_header`, `_refresh_quick_edit_pane`, `_render_dialogue_preview_frame`, `_reset_speaker_pin`, `_resync_box_indices_from_uids`, `_set_as_active_card`, `_suppress_continuous_events`, `_update_char_overflow_indicator`, `_update_gutter_clean`, `_update_raw_view`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `logger`, `show_toast`, `speaker_var`, `txt_dialogue`, `undo_journal`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._commit_speaker_edit.idx** (assignment, L12207–L12207)
  - Signature: `idx`
- **MisoraApp._commit_speaker_edit.box** (assignment, L12208–L12208)
  - Signature: `box`
- **MisoraApp._commit_speaker_edit.old_sp** (assignment, L12209–L12209)
  - Signature: `old_sp`
- **MisoraApp._commit_speaker_edit.new_sp** (assignment, L12210–L12210)
  - Signature: `new_sp`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12215–L12215)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12217–L12217)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12220–L12220)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12222–L12222)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.cur_tx** (assignment, L12224–L12224)
  - Signature: `cur_tx`
- **MisoraApp._commit_speaker_edit.old_text** (assignment, L12226–L12226)
  - Signature: `old_text`
- **MisoraApp._commit_speaker_edit.norm_new_sp** (assignment, L12227–L12227)
  - Signature: `norm_new_sp`
- **MisoraApp._commit_speaker_edit.norm_cur_tx** (assignment, L12228–L12228)
  - Signature: `norm_cur_tx`
- **MisoraApp._commit_speaker_edit.box_uid** (assignment, L12242–L12242)
  - Signature: `box_uid`
- **MisoraApp._commit_speaker_edit.pre_box_count** (assignment, L12243–L12243)
  - Signature: `pre_box_count`
- **MisoraApp._commit_speaker_edit.orig_seg_count** (assignment, L12244–L12244)
  - Signature: `orig_seg_count`
- **MisoraApp._commit_speaker_edit.old_seg_texts** (assignment, L12245–L12245)
  - Signature: `old_seg_texts`
- **MisoraApp._commit_speaker_edit.saved_records** (assignment, L12246–L12246)
  - Signature: `saved_records`
- **MisoraApp._commit_speaker_edit.saved_removed** (assignment, L12247–L12247)
  - Signature: `saved_removed`
- **MisoraApp._commit_speaker_edit.saved_locked_uids** (assignment, L12248–L12248)
  - Signature: `saved_locked_uids`
- **MisoraApp._commit_speaker_edit.saved_jp_by_uid** (assignment, L12249–L12249)
  - Signature: `saved_jp_by_uid`
- **MisoraApp._commit_speaker_edit.seg_texts_arg** (assignment, L12250–L12250)
  - Signature: `seg_texts_arg`
- **MisoraApp._commit_speaker_edit.updated_idx** (assignment, L12262–L12262)
  - Signature: `updated_idx`
- **MisoraApp._commit_speaker_edit.updated_box** (assignment, L12263–L12263)
  - Signature: `updated_box`
- **MisoraApp._commit_speaker_edit.updated_idx** (assignment, L12267–L12267)
  - Signature: `updated_idx`
- **MisoraApp._commit_speaker_edit.updated_box** (assignment, L12268–L12268)
  - Signature: `updated_box`
- **MisoraApp._commit_speaker_edit.updated_idx** (assignment, L12271–L12271)
  - Signature: `updated_idx`
- **MisoraApp._commit_speaker_edit.updated_box** (assignment, L12272–L12272)
  - Signature: `updated_box`
- **MisoraApp._commit_speaker_edit.merged** (assignment, L12274–L12278)
  - Signature: `merged`
- **MisoraApp._commit_speaker_edit.resolved_idx** (assignment, L12280–L12280)
  - Signature: `resolved_idx`
- **MisoraApp._commit_speaker_edit.resolved_box** (assignment, L12281–L12281)
  - Signature: `resolved_box`
- **MisoraApp._commit_speaker_edit.resolved_idx** (assignment, L12285–L12285)
  - Signature: `resolved_idx`
- **MisoraApp._commit_speaker_edit.resolved_box** (assignment, L12286–L12286)
  - Signature: `resolved_box`
- **MisoraApp._commit_speaker_edit.resolved_idx** (assignment, L12289–L12289)
  - Signature: `resolved_idx`
- **MisoraApp._commit_speaker_edit.resolved_box** (assignment, L12290–L12290)
  - Signature: `resolved_box`
- **MisoraApp._commit_speaker_edit.target_idx** (assignment, L12292–L12292)
  - Signature: `target_idx`
- **MisoraApp._commit_speaker_edit.delta_obj** (assignment, L12294–L12308)
  - Signature: `delta_obj`
- **MisoraApp._commit_speaker_edit.new_speaker** (assignment, L12310–L12310)
  - Signature: `new_speaker`
- **MisoraApp._commit_speaker_edit.new_text** (assignment, L12311–L12311)
  - Signature: `new_text`
- **MisoraApp._commit_speaker_edit.new_seg_texts** (assignment, L12312–L12316)
  - Signature: `new_seg_texts`
- **MisoraApp._commit_speaker_edit.delta_obj** (assignment, L12317–L12328)
  - Signature: `delta_obj`
- **MisoraApp._commit_speaker_edit.pin_released** (assignment, L12341–L12341)
  - Signature: `pin_released`
- **MisoraApp._commit_speaker_edit.pin_released** (assignment, L12344–L12344)
  - Signature: `pin_released`
- **MisoraApp._commit_speaker_edit.target_uid** (assignment, L12348–L12348)
  - Signature: `target_uid`
- **MisoraApp._commit_speaker_edit.updated_sp** (assignment, L12355–L12355)
  - Signature: `updated_sp`
- **MisoraApp._commit_speaker_edit.prev_sup** (assignment, L12362–L12362)
  - Signature: `prev_sup`
- **MisoraApp._commit_speaker_edit.card_txt** (assignment, L12375–L12375)
  - Signature: `card_txt`
- **MisoraApp._commit_speaker_edit.prev_sup** (assignment, L12377–L12377)
  - Signature: `prev_sup`
- **MisoraApp._commit_speaker_edit.prev_sup** (assignment, L12399–L12399)
  - Signature: `prev_sup`
- **MisoraApp._commit_speaker_edit.lbl_sp** (assignment, L12418–L12418)
  - Signature: `lbl_sp`
- **MisoraApp._commit_speaker_edit.disp_sp** (assignment, L12425–L12425)
  - Signature: `disp_sp`
- **MisoraApp._on_speaker_edited** (function, L12431–L12433)
  - Signature: `def _on_speaker_edited(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._append_speaker_attribute`
  - `self`/`cls` attributes referenced: `_commit_speaker_edit`
- **MisoraApp._refresh_continuous_box_header** (function, L12435–L12448)
  - Signature: `def _refresh_continuous_box_header(self, box_idx: int) -> None:`
  - Calls: `card_info.get`, `hasattr`, `lbl_sp.config`, `len`
  - Called by: `MisoraApp._commit_speaker_edit`
  - `self`/`cls` attributes referenced: `_card_widgets`, `current_doc`, `theme`
- **MisoraApp._refresh_continuous_box_header.box** (assignment, L12441–L12441)
  - Signature: `box`
- **MisoraApp._refresh_continuous_box_header.card_info** (assignment, L12442–L12442)
  - Signature: `card_info`
- **MisoraApp._refresh_continuous_box_header.lbl_sp** (assignment, L12443–L12443)
  - Signature: `lbl_sp`
- **MisoraApp._refresh_continuous_box_header.t** (assignment, L12445–L12445)
  - Signature: `t`
- **MisoraApp._refresh_continuous_box_header.speaker_disp** (assignment, L12446–L12446)
  - Signature: `speaker_disp`
- **MisoraApp._refresh_continuous_box_header.speaker_color** (assignment, L12447–L12447)
  - Signature: `speaker_color`
- **MisoraApp._on_dialogue_key_up** (function, L12450–L12458)
  - Signature: `def _on_dialogue_key_up(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_prev_box`
  - `self`/`cls` attributes referenced: `current_box_idx`, `on_prev_box`, `txt_dialogue`
- **MisoraApp._on_dialogue_key_down** (function, L12460–L12468)
  - Signature: `def _on_dialogue_key_down(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_next_box`
  - `self`/`cls` attributes referenced: `current_box_idx`, `current_doc`, `on_next_box`, `txt_dialogue`
- **MisoraApp._commit_widget_edit** (function, L12470–L12581)
  - Signature: `def _commit_widget_edit(self, widget: Optional[tk.Widget] = None) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_active_text_widget`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._card_shortcut_wrap`, `MisoraApp._flush_active_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_open_auto_word_wrap`, `MisoraApp.on_redo`, `MisoraApp.on_text_cut`, `MisoraApp.on_undo`
  - `self`/`cls` attributes referenced: `_card_widgets`, `_commit_speaker_edit`, `_dirty_state_changed`, `_flush_quick_edit_session`, `_get_active_text_widget`, `_is_widget_packed`, `_mark_document_dirty`, `_on_box0_metadata_edited`, `_on_card_text_edited`, `_on_dialogue_edited`, `_on_quick_edit_changed`, `_plain_text_content`, `_update_box0_char_counter`, `_update_raw_view`, `current_doc`, `current_file_path`, `open_documents`, `panel_box0_metadata`, `txt_box0_summary`, `undo_journal`, `var_continuous_view`, `var_preview_compiled`
- **MisoraApp._commit_widget_edit.widget** (assignment, L12478–L12478)
  - Signature: `widget`
- **MisoraApp._commit_widget_edit.new_sum** (assignment, L12499–L12499)
  - Signature: `new_sum`
- **MisoraApp._commit_widget_edit.meta** (assignment, L12500–L12500)
  - Signature: `meta`
- **MisoraApp._commit_widget_edit.old_sum** (assignment, L12501–L12501)
  - Signature: `old_sum`
- **MisoraApp._commit_widget_edit.is_box0** (assignment, L12525–L12532)
  - Signature: `is_box0`
- **MisoraApp._commit_widget_edit.gutter** (assignment, L12559–L12559)
  - Signature: `gutter`
- **MisoraApp._commit_widget_edit.new_tx** (assignment, L12566–L12566)
  - Signature: `new_tx`
- **MisoraApp._on_dialogue_edited** (function, L12583–L12670)
  - Signature: `def _on_dialogue_edited(self) -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
  - `self`/`cls` attributes referenced: `_auto_resize_dialogue_box`, `_flush_quick_edit_session`, `_highlight_dialogue_matches`, `_highlight_ngui_tags`, `_mark_document_dirty`, `_modified_boxes`, `_plain_text_content`, `_refresh_quick_edit_pane`, `_update_char_overflow_indicator`, `_update_gutter_clean`, `_update_raw_view`, `current_box_idx`, `current_doc`, `current_file_path`, `logger`, `open_documents`, `set_status`, `txt_dialogue`, `undo_journal`, `var_preview_compiled`
- **MisoraApp._on_dialogue_edited.idx** (assignment, L12594–L12594)
  - Signature: `idx`
- **MisoraApp._on_dialogue_edited.box** (assignment, L12595–L12595)
  - Signature: `box`
- **MisoraApp._on_dialogue_edited.old_sp** (assignment, L12596–L12596)
  - Signature: `old_sp`
- **MisoraApp._on_dialogue_edited.old_tx** (assignment, L12597–L12597)
  - Signature: `old_tx`
- **MisoraApp._on_dialogue_edited.new_tx** (assignment, L12598–L12598)
  - Signature: `new_tx`
- **MisoraApp._on_dialogue_edited.box_uid** (assignment, L12605–L12605)
  - Signature: `box_uid`
- **MisoraApp._on_dialogue_edited.old_segs** (assignment, L12606–L12606)
  - Signature: `old_segs`
- **MisoraApp._on_dialogue_edited.new_segs** (assignment, L12614–L12614)
  - Signature: `new_segs`
- **MisoraApp._on_dialogue_edited.refreshed_box** (assignment, L12616–L12616)
  - Signature: `refreshed_box`
- **MisoraApp._on_dialogue_edited.new_segs** (assignment, L12618–L12618)
  - Signature: `new_segs`
- **MisoraApp._on_dialogue_edited.delta** (assignment, L12620–L12631)
  - Signature: `delta`
- **MisoraApp._on_dialogue_edited.old_content** (assignment, L12647–L12647)
  - Signature: `old_content`
- **MisoraApp._on_dialogue_edited.new_content** (assignment, L12648–L12648)
  - Signature: `new_content`
- **MisoraApp._update_box0_char_counter** (function, L12672–L12680)
  - Signature: `def _update_box0_char_counter(self) -> None:`
  - Calls: `hasattr`, `len`, `self.lbl_box0_summary_len.config`, `self.txt_box0_summary.get`, `txt.count`
  - Called by: `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._commit_widget_edit`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `lbl_box0_summary_len`, `txt_box0_summary`
- **MisoraApp._update_box0_char_counter.txt** (assignment, L12675–L12675)
  - Signature: `txt`
- **MisoraApp._update_box0_char_counter.chars** (assignment, L12676–L12676)
  - Signature: `chars`
- **MisoraApp._update_box0_char_counter.lines** (assignment, L12677–L12677)
  - Signature: `lines`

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
- Previous: `MisoraApp._flush_quick_edit_session.new_snap` (L12163–L12163)
- Next: `MisoraApp._on_box0_metadata_edited` (L12682–L12725)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 12169–12192
```text
                    new_snapshot=new_snap,
                    file_path=sess.get("file_path", ""),
                    box_uid=box_uid,
                    source="quick_edit",
                ),
                label=f"Edit box #{box_idx + 1}",
            )
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()

        if (
            sess.get("doc") is self.current_doc
            and self._qe_seg_widgets
            and hasattr(self, "txt_quick_edit")
            and self.txt_quick_edit.winfo_exists()
            and box_idx == getattr(self, "current_box_idx", -1)
        ):
            sess["old_snapshot"] = new_snap
            sess["box_index"] = box_idx
            sess["dirty"] = False
        else:
            self._qe_session = None
        return True

```
### After — source lines 12682–12705
```text
    def _on_box0_metadata_edited(self) -> bool:
        """Triggered on keystroke when editing Episode Title, Subtitle, or Synopsis in Box 0. Returns True if mutated (BUG-30)."""
        if not self.current_doc or not self.current_doc.has_metadata():
            return False
        if not getattr(self, "is_box0_active", False):
            return False
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            return False
        if hasattr(self, "panel_box0_metadata") and not self._is_widget_packed(self.panel_box0_metadata):
            return False
        self._flush_quick_edit_session()
        meta = self.current_doc.get_metadata()
        old_title = meta.get("title", "")
        old_subtitle = meta.get("subtitle", "")
        old_summary = meta.get("summary", "")

        new_title = self.var_box0_title.get()
        new_subtitle = self.var_box0_subtitle.get()
        new_summary = self.txt_box0_summary.get("1.0", "end-1c")

        if (old_title, old_subtitle, old_summary) != (new_title, new_subtitle, new_summary):
            self.undo_journal.record(
                MetadataDelta(
                    file_path=str(self.current_file_path or ""),
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
