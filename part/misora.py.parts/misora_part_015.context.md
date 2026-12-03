# AI context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `15` — original lines `10206:1` to `10939:3`
- Original byte range: `[ 474029, 507741 )`
- Exact source file: `misora_part_015_L10206-L10939.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `section_comment`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `8904` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp.on_box_copy`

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
### `MisoraApp.on_box_copy` (function, L10206–L10261)
```text
    def on_box_copy(self) -> None:
        """Copy selected box(es) or current box to box clipboard using CSIF format (Part C.1)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._commit_widget_edit()
        sel_set = set(getattr(self, "_selected_boxes", set()) or ())
        box0_active = bool(getattr(self, "is_box0_active", False))
```

## Symbols overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_box_copy** (function, L10206–L10261)
  - Signature: `def on_box_copy(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_cut`
  - `self`/`cls` attributes referenced: `_box_clipboard`, `_box_clipboard_jp_keys`, `_box_clipboard_text`, `_commit_widget_edit`, `current_box_idx`, `current_doc`, `lbl_status`, `safe_clipboard_set`, `set_status`, `show_toast`
- **MisoraApp.on_box_copy.sel_set** (assignment, L10212–L10212)
  - Signature: `sel_set`
- **MisoraApp.on_box_copy.box0_active** (assignment, L10213–L10213)
  - Signature: `box0_active`
- **MisoraApp.on_box_copy.copy_meta_only** (assignment, L10214–L10214)
  - Signature: `copy_meta_only`
- **MisoraApp.on_box_copy.targets** (assignment, L10216–L10216)
  - Signature: `targets`
- **MisoraApp.on_box_copy.targets** (assignment, L10218–L10218)
  - Signature: `targets`
- **MisoraApp.on_box_copy.targets** (assignment, L10220–L10220)
  - Signature: `targets`
- **MisoraApp.on_box_copy.targets** (assignment, L10221–L10221)
  - Signature: `targets`
- **MisoraApp.on_box_copy.meta_csif** (assignment, L10224–L10224)
  - Signature: `meta_csif`
- **MisoraApp.on_box_copy.include_meta** (assignment, L10239–L10239)
  - Signature: `include_meta`
- **MisoraApp.on_box_copy.csif_str** (assignment, L10241–L10246)
  - Signature: `csif_str`
- **MisoraApp.on_box_copy.orig_jp_map** (assignment, L10254–L10254)
  - Signature: `orig_jp_map`
- **MisoraApp.on_box_cut** (function, L10263–L10327)
  - Signature: `def on_box_cut(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.on_box_copy`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_locked_box_uids`, `_mark_document_dirty`, `_modified_box_uids`, `_resync_box_indices_from_uids`, `_selected_boxes`, `_sync_modified_uids_from_indices`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box_locked`, `on_box_copy`, `open_documents`, `show_toast`, `sync_manager`, `undo_journal`
- **MisoraApp.on_box_cut.raw_targets** (assignment, L10269–L10269)
  - Signature: `raw_targets`
- **MisoraApp.on_box_cut.raw_targets** (assignment, L10270–L10270)
  - Signature: `raw_targets`
- **MisoraApp.on_box_cut.unlocked_targets** (assignment, L10274–L10274)
  - Signature: `unlocked_targets`
- **MisoraApp.on_box_cut.locked_count** (assignment, L10275–L10275)
  - Signature: `locked_count`
- **MisoraApp.on_box_cut.targets** (assignment, L10282–L10282)
  - Signature: `targets`
- **MisoraApp.on_box_cut.orig_jp_map** (assignment, L10285–L10285)
  - Signature: `orig_jp_map`
- **MisoraApp.on_box_cut.deleted_uids** (assignment, L10286–L10286)
  - Signature: `deleted_uids`
- **MisoraApp.on_box_cut.deleted_jp_keys** (assignment, L10287–L10290)
  - Signature: `deleted_jp_keys`
- **MisoraApp.on_box_cut.deleted_snapshots** (assignment, L10291–L10291)
  - Signature: `deleted_snapshots`
- **MisoraApp.on_box_cut.open_k** (assignment, L10303–L10303)
  - Signature: `open_k`
- **MisoraApp._clone_box_snapshot** (function, L10329–L10339)
  - Signature: `@staticmethod      def _clone_box_snapshot(snap: BoxSnapshot) -> BoxSnapshot:`
  - Calls: `BoxSnapshot`, `list`
  - Called by: `MisoraApp.on_box_paste`
- **MisoraApp._show_box_paste_mode_dialog** (function, L10341–L10499)
  - Signature: `def _show_box_paste_mode_dialog(          self,          block_count: int,          sp_desc: str,          selected_targets: List[int],          total_boxes: int,          is_box0: bool = False,      ) -> Optional[str]:`
  - Calls: `MisoraApp.get_icon`, `MisoraApp.is_box_locked`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_box_paste`
  - `self`/`cls` attributes referenced: `current_box_idx`, `get_icon`, `is_box_locked`, `theme`, `wait_window`, `winfo_height`, `winfo_rootx`, `winfo_rooty`, `winfo_width`
- **MisoraApp._show_box_paste_mode_dialog.t** (assignment, L10350–L10350)
  - Signature: `t`
- **MisoraApp._show_box_paste_mode_dialog.dlg** (assignment, L10351–L10351)
  - Signature: `dlg`
- **MisoraApp._show_box_paste_mode_dialog.choice** (assignment, L10357–L10357)
  - Signature: `choice`
- **MisoraApp._show_box_paste_mode_dialog._choose** (function, L10359–L10363)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp._show_box_paste_mode_dialog.frame** (assignment, L10365–L10365)
  - Signature: `frame`
- **MisoraApp._show_box_paste_mode_dialog.ins_desc** (assignment, L10377–L10377)
  - Signature: `ins_desc`
- **MisoraApp._show_box_paste_mode_dialog.ins_desc** (assignment, L10379–L10379)
  - Signature: `ins_desc`
- **MisoraApp._show_box_paste_mode_dialog.sel_count** (assignment, L10381–L10381)
  - Signature: `sel_count`
- **MisoraApp._show_box_paste_mode_dialog.has_box0_sel** (assignment, L10382–L10382)
  - Signature: `has_box0_sel`
- **MisoraApp._show_box_paste_mode_dialog.locked_targets** (assignment, L10383–L10383)
  - Signature: `locked_targets`
- **MisoraApp._show_box_paste_mode_dialog.can_replace** (assignment, L10384–L10390)
  - Signature: `can_replace`
- **MisoraApp._show_box_paste_mode_dialog.notes** (assignment, L10392–L10392)
  - Signature: `notes`
- **MisoraApp._show_box_paste_mode_dialog.locked_str** (assignment, L10400–L10400)
  - Signature: `locked_str`
- **MisoraApp._show_box_paste_mode_dialog.sel_str** (assignment, L10403–L10403)
  - Signature: `sel_str`
- **MisoraApp._show_box_paste_mode_dialog.sel_str** (assignment, L10405–L10405)
  - Signature: `sel_str`
- **MisoraApp._show_box_paste_mode_dialog.ico_ins** (assignment, L10417–L10417)
  - Signature: `ico_ins`
- **MisoraApp._show_box_paste_mode_dialog.ico_rep** (assignment, L10418–L10418)
  - Signature: `ico_rep`
- **MisoraApp._show_box_paste_mode_dialog.btn_ins_kw** (assignment, L10421–L10421)
  - Signature: `btn_ins_kw`
- **MisoraApp._show_box_paste_mode_dialog.btn_ins** (assignment, L10426–L10439)
  - Signature: `btn_ins`
- **MisoraApp._show_box_paste_mode_dialog.rep_label** (assignment, L10442–L10446)
  - Signature: `rep_label`
- **MisoraApp._show_box_paste_mode_dialog.btn_rep_kw** (assignment, L10447–L10447)
  - Signature: `btn_rep_kw`
- **MisoraApp._show_box_paste_mode_dialog.btn_rep** (assignment, L10452–L10466)
  - Signature: `btn_rep`
- **MisoraApp._show_box_paste_mode_dialog.btn_cancel** (assignment, L10469–L10481)
  - Signature: `btn_cancel`
- **MisoraApp._show_box_paste_mode_dialog.px** (assignment, L10488–L10488)
  - Signature: `px`
- **MisoraApp._show_box_paste_mode_dialog.py** (assignment, L10489–L10489)
  - Signature: `py`
- **MisoraApp.on_box_paste** (function, L10501–L10746)
  - Signature: `def on_box_paste(self, confirm: bool = True, mode: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._clone_box_snapshot`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.safe_clipboard_get`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._handle_editor_csif_paste`, `MisoraApp._on_misora_shortcut`
  - `self`/`cls` attributes referenced: `_box_clipboard`, `_box_clipboard_jp_keys`, `_box_clipboard_text`, `_clone_box_snapshot`, `_dirty_state_changed`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_mark_document_dirty`, `_modified_box_uids`, `_modified_boxes`, `_original_jp_by_uid`, `_resync_box_indices_from_uids`, `_show_box_paste_mode_dialog`, `_sync_modified_uids_from_indices`, `_update_views`, `current_box_idx`, `current_doc`, `current_file_path`, `is_box0_active`, `is_box_locked`, `lbl_status`, `logger`, `open_documents`, `safe_clipboard_get`, `set_status`, `show_toast`, `sync_manager`, `undo_journal`
- **MisoraApp.on_box_paste.clip_text** (assignment, L10508–L10508)
  - Signature: `clip_text`
- **MisoraApp.on_box_paste.snaps_to_apply** (assignment, L10514–L10514)
  - Signature: `snaps_to_apply`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10515–L10515)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.snaps_to_apply** (assignment, L10517–L10517)
  - Signature: `snaps_to_apply`
- **MisoraApp.on_box_paste.raw_clip_jp** (assignment, L10518–L10518)
  - Signature: `raw_clip_jp`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10520–L10520)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10522–L10522)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.result** (assignment, L10525–L10525)
  - Signature: `result`
- **MisoraApp.on_box_paste.parsed_blocks** (assignment, L10530–L10530)
  - Signature: `parsed_blocks`
- **MisoraApp.on_box_paste.snaps_to_apply** (assignment, L10532–L10540)
  - Signature: `snaps_to_apply`
- **MisoraApp.on_box_paste.clip_jp_keys** (assignment, L10541–L10541)
  - Signature: `clip_jp_keys`
- **MisoraApp.on_box_paste.block_count** (assignment, L10547–L10547)
  - Signature: `block_count`
- **MisoraApp.on_box_paste.first_speakers** (assignment, L10548–L10548)
  - Signature: `first_speakers`
- **MisoraApp.on_box_paste.sp_desc** (assignment, L10549–L10549)
  - Signature: `sp_desc`
- **MisoraApp.on_box_paste.sp_desc** (assignment, L10551–L10551)
  - Signature: `sp_desc`
- **MisoraApp.on_box_paste.total_boxes** (assignment, L10553–L10553)
  - Signature: `total_boxes`
- **MisoraApp.on_box_paste.selected_targets** (assignment, L10554–L10554)
  - Signature: `selected_targets`
- **MisoraApp.on_box_paste.is_box0** (assignment, L10555–L10555)
  - Signature: `is_box0`
- **MisoraApp.on_box_paste.chosen** (assignment, L10559–L10565)
  - Signature: `chosen`
- **MisoraApp.on_box_paste.mode** (assignment, L10568–L10568)
  - Signature: `mode`
- **MisoraApp.on_box_paste.mode** (assignment, L10570–L10570)
  - Signature: `mode`
- **MisoraApp.on_box_paste.ins_idx** (assignment, L10575–L10575)
  - Signature: `ins_idx`
- **MisoraApp.on_box_paste.ins_idx** (assignment, L10577–L10577)
  - Signature: `ins_idx`
- **MisoraApp.on_box_paste.inserted_jp_keys** (assignment, L10582–L10582)
  - Signature: `inserted_jp_keys`
- **MisoraApp.on_box_paste.target_idx** (assignment, L10586–L10586)
  - Signature: `target_idx`
- **MisoraApp.on_box_paste.inserted_box** (assignment, L10587–L10587)
  - Signature: `inserted_box`
- **MisoraApp.on_box_paste.new_uid** (assignment, L10588–L10588)
  - Signature: `new_uid`
- **MisoraApp.on_box_paste.jp_val** (assignment, L10589–L10589)
  - Signature: `jp_val`
- **MisoraApp.on_box_paste.open_k** (assignment, L10612–L10612)
  - Signature: `open_k`
- **MisoraApp.on_box_paste.msg** (assignment, L10640–L10640)
  - Signature: `msg`
- **MisoraApp.on_box_paste.locked_list** (assignment, L10645–L10645)
  - Signature: `locked_list`
- **MisoraApp.on_box_paste.locked_str** (assignment, L10647–L10647)
  - Signature: `locked_str`
- **MisoraApp.on_box_paste.msg** (assignment, L10648–L10648)
  - Signature: `msg`
- **MisoraApp.on_box_paste.staged_ops** (assignment, L10654–L10654)
  - Signature: `staged_ops`
- **MisoraApp.on_box_paste.doc_rec_uids** (assignment, L10655–L10655)
  - Signature: `doc_rec_uids`
- **MisoraApp.on_box_paste.t_box** (assignment, L10662–L10662)
  - Signature: `t_box`
- **MisoraApp.on_box_paste.backup_records** (assignment, L10670–L10670)
  - Signature: `backup_records`
- **MisoraApp.on_box_paste.backup_removed** (assignment, L10671–L10671)
  - Signature: `backup_removed`
- **MisoraApp.on_box_paste.backup_mod_uids** (assignment, L10672–L10672)
  - Signature: `backup_mod_uids`
- **MisoraApp.on_box_paste.backup_jp_by_uid** (assignment, L10673–L10673)
  - Signature: `backup_jp_by_uid`
- **MisoraApp.on_box_paste.file_str** (assignment, L10674–L10674)
  - Signature: `file_str`
- **MisoraApp.on_box_paste.recorded_deltas** (assignment, L10675–L10675)
  - Signature: `recorded_deltas`
- **MisoraApp.on_box_paste.replaced_old_uids** (assignment, L10676–L10676)
  - Signature: `replaced_old_uids`
- **MisoraApp.on_box_paste.pending_jp_regs** (assignment, L10677–L10677)
  - Signature: `pending_jp_regs`
- **MisoraApp.on_box_paste.old_uid** (assignment, L10681–L10681)
  - Signature: `old_uid`
- **MisoraApp.on_box_paste.old_snap** (assignment, L10682–L10682)
  - Signature: `old_snap`
- **MisoraApp.on_box_paste.new_uid** (assignment, L10683–L10683)
  - Signature: `new_uid`
- **MisoraApp.on_box_paste.jp_val** (assignment, L10687–L10687)
  - Signature: `jp_val`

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
- Previous: `MisoraApp.on_box_new.open_k` (L10184–L10184)
- Next: `MisoraApp._get_as_viewport_size` (L10943–L10962)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 10182–10205
```text
            self._modified_box_uids.add(new_uid)
        if self.current_file_path and hasattr(self, "open_documents"):
            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
            if open_k and open_k in self.open_documents:
                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
        self.undo_journal.record(
            BoxStructuralDelta(
                op_type="insert",
                box_index=ins_idx,
                snapshots=[new_snap],
                file_path=str(self.current_file_path or ""),
                jp_keys=[None],
            ),
            label="New Box"
        )
        self.current_box_idx = ins_idx
        self._mark_document_dirty(self.current_file_path)
        self._modified_boxes.add(ins_idx)
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            self._render_continuous_view()
        self._sync_clean_view_to_current_box()
        self._dirty_state_changed()
        self.show_toast(f"➕ Created new Box #{ins_idx + 1}")

```
### After — source lines 10940–10963
```text
    # -------------------------------------------------------------------------
    # S10 Virtualized All Script Card Pool (U-15, U-17, U-20, U-04) & Quick Edit (U-03)
    # -------------------------------------------------------------------------
    def _get_as_viewport_size(self) -> Tuple[int, int]:
        """Return current All Script canvas viewport (width, height) in pixels."""
        vw = 0
        vh = 0
        if hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
            try:
                vw = int(self.cont_canvas.winfo_width() or 0)
                vh = int(self.cont_canvas.winfo_height() or 0)
            except Exception:
                vw = vh = 0
        if vw <= 1:
            try:
                vw = int(self.cont_canvas.winfo_reqwidth() or 0)
            except Exception:
                vw = 0
        if vw <= 1:
            vw = 760
        if vh <= 1:
            vh = 520
        return vw, vh

```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
