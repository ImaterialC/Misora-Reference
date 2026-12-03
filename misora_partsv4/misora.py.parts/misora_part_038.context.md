# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `38` — original lines `18060:1` to `18486:3`
- Original byte range: `[ 863439, 883235 )`
- Exact source file: `misora_part_038_L18060-L18486.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `class_member`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5503` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `MisoraApp`
- `MisoraApp._apply_mtl_all_script_theme_tags`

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
### `MisoraApp._apply_mtl_all_script_theme_tags` (function, L18060–L18081)
```text
    def _apply_mtl_all_script_theme_tags(self) -> None:
        """Configure the 5 static theme-aware status tags and block tags on All Script widgets."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

```

## Symbols overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._apply_mtl_all_script_theme_tags** (function, L18060–L18081)
  - Signature: `def _apply_mtl_all_script_theme_tags(self) -> None:`
  - Calls: `best_contrast_fg`, `hasattr`, `self.txt_mtl_all_list.configure`, `self.txt_mtl_all_list.tag_configure`, `self.txt_mtl_all_list.winfo_exists`, `self.txt_mtl_all_scratchpad.configure`, `self.txt_mtl_all_scratchpad.winfo_exists`, `t.get`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_mtl_all_script_pane`
  - `self`/`cls` attributes referenced: `theme`, `txt_mtl_all_list`, `txt_mtl_all_scratchpad`
- **MisoraApp._apply_mtl_all_script_theme_tags.t** (assignment, L18064–L18064)
  - Signature: `t`
- **MisoraApp._apply_mtl_all_script_theme_tags.editor_fg** (assignment, L18065–L18065)
  - Signature: `editor_fg`
- **MisoraApp._apply_mtl_all_script_theme_tags.hl_fg** (assignment, L18066–L18066)
  - Signature: `hl_fg`
- **MisoraApp._set_mtl_drawer_mode** (function, L18083–L18125)
  - Signature: `def _set_mtl_drawer_mode(self, mode: str) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._is_widget_packed`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._refresh_mtl_drawer_box`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._on_toggle_continuous_view`
  - `self`/`cls` attributes referenced: `_cancel_mtl_all_batch`, `_flush_mtl_all_scratchpad`, `_is_widget_packed`, `_mtl_dialogue_ctx_bar`, `_mtl_dialogue_wrap`, `_mtl_drawer_cards`, `_mtl_drawer_mode`, `_rebuild_mtl_drawer_cards`, `_refresh_mtl_drawer_box`, `btn_mtl_mode_all_script`, `btn_mtl_mode_dialogue`, `btn_mtl_refresh_all`, `mtl_all_script_frame`
- **MisoraApp._set_mtl_drawer_mode.w** (assignment, L18093–L18093)
  - Signature: `w`
- **MisoraApp._set_mtl_drawer_mode.body** (assignment, L18096–L18096)
  - Signature: `body`
- **MisoraApp._set_mtl_drawer_engine_enabled** (function, L18127–L18134)
  - Signature: `def _set_mtl_drawer_engine_enabled(self, engine_name: str, enabled: bool) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_mtl_drawer_enabled_engines`, `_mtl_drawer_engine_vars`, `_rebuild_mtl_drawer_cards`, `_save_user_prefs`
- **MisoraApp._on_mtl_drawer_engine_toggled** (function, L18136–L18141)
  - Signature: `def _on_mtl_drawer_engine_toggled(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
  - `self`/`cls` attributes referenced: `_mtl_drawer_enabled_engines`, `_mtl_drawer_engine_vars`, `_rebuild_mtl_drawer_cards`, `_save_user_prefs`
- **MisoraApp._on_mtl_drawer_engine_toggled.var** (assignment, L18137–L18137)
  - Signature: `var`
- **MisoraApp._rebuild_mtl_drawer_cards** (function, L18143–L18288)
  - Signature: `def _rebuild_mtl_drawer_cards(self) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`, `MisoraApp._on_mtl_drawer_engine_toggled`, `MisoraApp._set_mtl_drawer_engine_enabled`, `MisoraApp._set_mtl_drawer_mode`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_MTL_GLOBE_URLS`, `_mtl_drawer_active_context`, `_mtl_drawer_cards`, `_mtl_drawer_enabled_engines`, `_refresh_mtl_drawer_box`, `_tag_role`, `theme`
- **MisoraApp._rebuild_mtl_drawer_cards.body** (assignment, L18145–L18145)
  - Signature: `body`
- **MisoraApp._rebuild_mtl_drawer_cards.t** (assignment, L18152–L18152)
  - Signature: `t`
- **MisoraApp._rebuild_mtl_drawer_cards.editor_fg** (assignment, L18153–L18153)
  - Signature: `editor_fg`
- **MisoraApp._rebuild_mtl_drawer_cards.enabled_engines** (assignment, L18154–L18154)
  - Signature: `enabled_engines`
- **MisoraApp._rebuild_mtl_drawer_cards.card** (assignment, L18171–L18181)
  - Signature: `card`
- **MisoraApp._rebuild_mtl_drawer_cards.card_hdr** (assignment, L18184–L18184)
  - Signature: `card_hdr`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_apply** (assignment, L18187–L18193)
  - Signature: `btn_apply`
- **MisoraApp._rebuild_mtl_drawer_cards.lbl_engine** (assignment, L18197–L18200)
  - Signature: `lbl_engine`
- **MisoraApp._rebuild_mtl_drawer_cards.lbl_status** (assignment, L18203–L18206)
  - Signature: `lbl_status`
- **MisoraApp._rebuild_mtl_drawer_cards.ico_ref** (assignment, L18209–L18209)
  - Signature: `ico_ref`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_refresh** (assignment, L18210–L18218)
  - Signature: `btn_refresh`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_globe** (assignment, L18222–L18222)
  - Signature: `btn_globe`
- **MisoraApp._rebuild_mtl_drawer_cards.btn_globe** (assignment, L18224–L18230)
  - Signature: `btn_globe`
- **MisoraApp._rebuild_mtl_drawer_cards.scratch** (assignment, L18234–L18250)
  - Signature: `scratch`
- **MisoraApp._rebuild_mtl_drawer_cards._local_undo** (function, L18254–L18259)
  - Signature: `def _local_undo(_event=None, w=scratch):`
  - Calls: `w.edit_undo`
- **MisoraApp._rebuild_mtl_drawer_cards._local_redo** (function, L18261–L18266)
  - Signature: `def _local_redo(_event=None, w=scratch):`
  - Calls: `w.edit_redo`
- **MisoraApp._rebuild_mtl_drawer_cards.card_entry** (assignment, L18275–L18282)
  - Signature: `card_entry`
- **MisoraApp._on_mtl_globe_open** (function, L18290–L18310)
  - Signature: `def _on_mtl_globe_open(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.safe_clipboard_set`, `MisoraApp.show_toast`
  - `self`/`cls` attributes referenced: `_MTL_GLOBE_URLS`, `_get_mtl_drawer_active_box`, `safe_clipboard_set`, `show_toast`
- **MisoraApp._on_mtl_globe_open.url** (assignment, L18292–L18292)
  - Signature: `url`
- **MisoraApp._on_mtl_globe_open.active** (assignment, L18295–L18295)
  - Signature: `active`
- **MisoraApp._on_mtl_globe_open.text** (assignment, L18296–L18296)
  - Signature: `text`
- **MisoraApp._on_mtl_globe_open.text** (assignment, L18299–L18299)
  - Signature: `text`
- **MisoraApp._get_mtl_drawer_active_box** (function, L18312–L18319)
  - Signature: `def _get_mtl_drawer_active_box(self) -> Optional[Tuple[int, Box]]:`
  - Calls: `getattr`, `len`
  - Called by: `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_globe_open`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_drawer_box`
- **MisoraApp._get_mtl_drawer_active_box.doc** (assignment, L18313–L18313)
  - Signature: `doc`
- **MisoraApp._get_mtl_drawer_active_box.b_idx** (assignment, L18316–L18316)
  - Signature: `b_idx`
- **MisoraApp._refresh_mtl_drawer_box** (function, L18321–L18377)
  - Signature: `def _refresh_mtl_drawer_box(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_side_drawer_tab`, `MisoraApp._update_views`
  - `self`/`cls` attributes referenced: `_get_mtl_drawer_active_box`, `_mtl_drawer_active_context`, `_mtl_drawer_cache`, `_mtl_drawer_cards`, `_refresh_mtl_all_script_view`, `current_doc`, `current_file_path`, `lbl_mtl_box_info`, `lbl_mtl_source_preview`
- **MisoraApp._refresh_mtl_drawer_box.active** (assignment, L18329–L18329)
  - Signature: `active`
- **MisoraApp._refresh_mtl_drawer_box.w** (assignment, L18339–L18339)
  - Signature: `w`
- **MisoraApp._refresh_mtl_drawer_box.total** (assignment, L18348–L18348)
  - Signature: `total`
- **MisoraApp._refresh_mtl_drawer_box.speaker** (assignment, L18349–L18349)
  - Signature: `speaker`
- **MisoraApp._refresh_mtl_drawer_box.preview** (assignment, L18351–L18351)
  - Signature: `preview`
- **MisoraApp._refresh_mtl_drawer_box.preview** (assignment, L18353–L18353)
  - Signature: `preview`
- **MisoraApp._refresh_mtl_drawer_box.src_hash** (assignment, L18356–L18356)
  - Signature: `src_hash`
- **MisoraApp._refresh_mtl_drawer_box.new_ctx** (assignment, L18357–L18357)
  - Signature: `new_ctx`
- **MisoraApp._refresh_mtl_drawer_box.w** (assignment, L18363–L18363)
  - Signature: `w`
- **MisoraApp._refresh_mtl_drawer_box.lbl** (assignment, L18364–L18364)
  - Signature: `lbl`
- **MisoraApp._refresh_mtl_drawer_box.cache_key** (assignment, L18367–L18367)
  - Signature: `cache_key`
- **MisoraApp._mtl_drawer_cache_put** (function, L18379–L18384)
  - Signature: `def _mtl_drawer_cache_put(self, engine_name: str, src_hash: str, result: str) -> None:`
  - Calls: `len`, `self._mtl_drawer_cache.move_to_end`, `self._mtl_drawer_cache.popitem`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_CACHE_MAX`, `_mtl_drawer_cache`
- **MisoraApp._mtl_drawer_cache_put.key** (assignment, L18380–L18380)
  - Signature: `key`
- **MisoraApp._on_mtl_drawer_refresh_all** (function, L18386–L18424)
  - Signature: `def _on_mtl_drawer_refresh_all(self) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_hash_mtl_source`
  - `self`/`cls` attributes referenced: `_MTL_DRAWER_ENGINE_ORDER`, `_MTL_DRAWER_PAID_ENGINES`, `_dispatch_mtl_drawer_engine`, `_get_mtl_drawer_active_box`, `_mtl_drawer_cache`, `_mtl_drawer_cards`, `_mtl_drawer_enabled_engines`, `show_toast`
- **MisoraApp._on_mtl_drawer_refresh_all.active** (assignment, L18388–L18388)
  - Signature: `active`
- **MisoraApp._on_mtl_drawer_refresh_all.orig_text** (assignment, L18393–L18393)
  - Signature: `orig_text`
- **MisoraApp._on_mtl_drawer_refresh_all.src_hash** (assignment, L18398–L18398)
  - Signature: `src_hash`
- **MisoraApp._on_mtl_drawer_refresh_all.enabled** (assignment, L18399–L18399)
  - Signature: `enabled`
- **MisoraApp._on_mtl_drawer_refresh_all.paid_uncached** (assignment, L18404–L18407)
  - Signature: `paid_uncached`
- **MisoraApp._on_mtl_drawer_refresh_all.allow_paid** (assignment, L18408–L18408)
  - Signature: `allow_paid`
- **MisoraApp._on_mtl_drawer_refresh_all.allow_paid** (assignment, L18410–L18416)
  - Signature: `allow_paid`
- **MisoraApp._on_mtl_drawer_refresh_all.card** (assignment, L18420–L18420)
  - Signature: `card`
- **MisoraApp._on_mtl_drawer_refresh_engine** (function, L18426–L18428)
  - Signature: `def _on_mtl_drawer_refresh_engine(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`
  - `self`/`cls` attributes referenced: `_dispatch_mtl_drawer_engine`
- **MisoraApp._dispatch_mtl_drawer_engine** (function, L18430–L18485)
  - Signature: `def _dispatch_mtl_drawer_engine(self, engine_name: str, bypass_cache: bool = False) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_drawer_refresh_engine`
  - `self`/`cls` attributes referenced: `_get_mtl_drawer_active_box`, `_mtl_drawer_cache`, `_mtl_drawer_cards`, `_mtl_drawer_latest_seq`, `_mtl_drawer_poll_id`, `_mtl_drawer_queue`, `_mtl_drawer_req_seq`, `_mtl_single_pending`, `_poll_mtl_drawer_queue`, `after`, `current_doc`, `current_file_path`, `mtl_config`, `show_toast`, `winfo_exists`
- **MisoraApp._dispatch_mtl_drawer_engine.active** (assignment, L18431–L18431)
  - Signature: `active`
- **MisoraApp._dispatch_mtl_drawer_engine.orig_text** (assignment, L18436–L18436)
  - Signature: `orig_text`
- **MisoraApp._dispatch_mtl_drawer_engine.src_hash** (assignment, L18441–L18441)
  - Signature: `src_hash`
- **MisoraApp._dispatch_mtl_drawer_engine.card** (assignment, L18442–L18442)
  - Signature: `card`
- **MisoraApp._dispatch_mtl_drawer_engine.cached_val** (assignment, L18446–L18446)
  - Signature: `cached_val`
- **MisoraApp._dispatch_mtl_drawer_engine.req_seq** (assignment, L18460–L18460)
  - Signature: `req_seq`
- **MisoraApp._dispatch_mtl_drawer_engine.cfg** (assignment, L18463–L18463)
  - Signature: `cfg`
- **MisoraApp._dispatch_mtl_drawer_engine.req_meta** (assignment, L18467–L18474)
  - Signature: `req_meta`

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
- Previous: `MisoraApp._build_mtl_all_script_pane._local_all_redo` (L18044–L18049)
- Next: `MisoraApp._poll_mtl_drawer_queue` (L18487–L18588)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 18036–18059
```text

        def _local_all_undo(_event=None):
            try:
                self.txt_mtl_all_scratchpad.edit_undo()
            except tk.TclError:
                pass
            return "break"

        def _local_all_redo(_event=None):
            try:
                self.txt_mtl_all_scratchpad.edit_redo()
            except tk.TclError:
                pass
            return "break"

        self.txt_mtl_all_scratchpad.bind("<Control-z>", _local_all_undo)
        self.txt_mtl_all_scratchpad.bind("<Control-Z>", _local_all_undo)
        self.txt_mtl_all_scratchpad.bind("<Control-y>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Y>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Shift-z>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Shift-Z>", _local_all_redo)

        self._apply_mtl_all_script_theme_tags()

```
### After — source lines 18487–18510
```text
    def _poll_mtl_drawer_queue(self) -> None:
        """Poll MTL drawer worker results on the Tk main thread (BUG-27, Rule 15)."""
        self._mtl_drawer_poll_id = None
        if not self.winfo_exists() or getattr(self, "_destroyed", False):
            return

        try:
            while True:
                msg = self._mtl_drawer_queue.get_nowait()
                _meta = msg[1] if isinstance(msg, tuple) and len(msg) >= 2 and isinstance(msg[1], tuple) else None
                _msg_mode = _meta[6] if _meta is not None and len(_meta) >= 7 else "dialogue"
                is_batch = (_msg_mode == "all_script" and _meta is not None and len(_meta) >= 8)
                if is_batch:
                    _msg_bgen = _meta[7]
                    if _msg_bgen in self._mtl_batch_pending:
                        self._mtl_batch_pending[_msg_bgen] -= 1
                        if self._mtl_batch_pending[_msg_bgen] <= 0:
                            self._mtl_batch_pending.pop(_msg_bgen, None)
                else:
                    self._mtl_single_pending = max(0, self._mtl_single_pending - 1)
                if not isinstance(msg, tuple) or len(msg) < 3:
                    continue
                kind, req_meta, payload = msg[0], msg[1], msg[2]
                if not isinstance(req_meta, tuple) or len(req_meta) < 6:
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
