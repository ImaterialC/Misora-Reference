# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `45` — original lines `21536:1` to `22022:82`
- Original byte range: `[ 1023828, 1046117 )`
- Exact source file: `misora_part_045_L21536-L22022.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `top_level`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `5876` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `ImportFromXUATDialog`
- `ImportFromXUATDialog._bind_paired_box_events`

## Enclosing declaration headers
### `ImportFromXUATDialog` (class, L20627–L22017)
```text
class ImportFromXUATDialog(tk.Toplevel):
    """Separate floating resolver pairing Story metadata/actors/boxes (left) with XUAT matches (right).

    Both sides are strictly read-only (state='disabled') with uniform pixel-exact 54d widths:
      - Metadata (Title / Subtitle) & Unique Actors: 1 line x 54d
      - Ordinary Dialogue (Box 0 excluded): 3 lines x 54d
    """

```
- Constructor signature: `def __init__(self, parent: "MisoraApp", xuat_index: XuatIndex):`
- Attributes seen in constructor: `_active_filter`, `_actor_rows`, `_build_ui`, `_bulk_updating_group`, `_canvas_win_id`, `_filter_buttons`, `_focused_box_widget`, `_group_select_buttons`, `_group_select_icons`, `_group_select_states`, `_lbl_empty_state`, `_metadata_rows`, `_on_close`, `_populate_rows`, `_refresh_archive_optout_warning`, `_reload_in_progress`, `_rows`, `_target_box_uids`, `_target_doc_ref`, `_target_doc_revision`, `_target_file_path`, `_target_meta_snapshot`, `app`, `bind`, `configure`, `geometry`, `minsize`, `protocol`, `title`, `transient`, `var_archive_xuat`, `var_auto_word_wrap`, `xuat_index`
### `ImportFromXUATDialog._bind_paired_box_events` (function, L21536–L21580)
```text
    def _bind_paired_box_events(self, txt: tk.Text, has_v: bool, has_h: bool) -> None:
        """Focus-gated inner vertical wheel & horizontal Shift+Wheel/drag; outer scroll otherwise."""
        def _on_press(event: tk.Event) -> None:
            self._focused_box_widget = txt
            try:
                txt.focus_set()
                if has_h:
                    txt.scan_mark(event.x, event.y)
```

## Symbols overlapping this part
- **ImportFromXUATDialog** (class, L20627–L22017)
  - Signature: `class ImportFromXUATDialog`
- **ImportFromXUATDialog._bind_paired_box_events** (function, L21536–L21580)
  - Signature: `def _bind_paired_box_events(self, txt: tk.Text, has_v: bool, has_h: bool) -> None:`
  - Calls: `txt.bind`
  - Called by: `ImportFromXUATDialog._create_paired_box_row`
- **ImportFromXUATDialog._bind_paired_box_events._on_press** (function, L21538–L21545)
  - Signature: `def _on_press(event: tk.Event) -> None:`
  - Calls: `txt.focus_set`, `txt.scan_mark`
  - `self`/`cls` attributes referenced: `_focused_box_widget`
- **ImportFromXUATDialog._bind_paired_box_events._on_drag** (function, L21547–L21552)
  - Signature: `def _on_drag(event: tk.Event) -> None:`
  - Calls: `txt.scan_dragto`
  - `self`/`cls` attributes referenced: `_focused_box_widget`
- **ImportFromXUATDialog._bind_paired_box_events._on_focus_out** (function, L21554–L21556)
  - Signature: `def _on_focus_out(_event: tk.Event) -> None:`
  - `self`/`cls` attributes referenced: `_focused_box_widget`
- **ImportFromXUATDialog._bind_paired_box_events._on_wheel** (function, L21558–L21565)
  - Signature: `def _on_wheel(event: tk.Event) -> str:`
  - Calls: `getattr`, `int`, `self._on_outer_mousewheel`, `txt.yview_scroll`
  - `self`/`cls` attributes referenced: `_focused_box_widget`, `_on_outer_mousewheel`
- **ImportFromXUATDialog._bind_paired_box_events._on_shift_wheel** (function, L21567–L21574)
  - Signature: `def _on_shift_wheel(event: tk.Event) -> str:`
  - Calls: `getattr`, `int`, `self._on_outer_mousewheel`, `txt.xview_scroll`
  - `self`/`cls` attributes referenced: `_focused_box_widget`, `_on_outer_mousewheel`
- **ImportFromXUATDialog._step_candidate** (function, L21582–L21584)
  - Signature: `def _step_candidate(self, row_idx: int, delta: int) -> None:`
  - Calls: `ImportFromXUATDialog._step_section_candidate`
  - `self`/`cls` attributes referenced: `_rows`, `_step_section_candidate`
- **ImportFromXUATDialog._step_section_candidate** (function, L21586–L21602)
  - Signature: `def _step_section_candidate(          self,          row_list: List[Dict[str, Any]],          row_idx: int,          delta: int,          apply_scope: bool = False,      ) -> None:`
  - Calls: `ImportFromXUATDialog._apply_conflict_scope`, `ImportFromXUATDialog._select_section_candidate`
  - Called by: `ImportFromXUATDialog._step_candidate`
  - `self`/`cls` attributes referenced: `_apply_conflict_scope`, `_rows`, `_select_section_candidate`
- **ImportFromXUATDialog._step_section_candidate.row** (assignment, L21595–L21595)
  - Signature: `row`
- **ImportFromXUATDialog._step_section_candidate.cands** (assignment, L21596–L21596)
  - Signature: `cands`
- **ImportFromXUATDialog._step_section_candidate.new_ci** (assignment, L21599–L21599)
  - Signature: `new_ci`
- **ImportFromXUATDialog._select_candidate** (function, L21604–L21605)
  - Signature: `def _select_candidate(self, row_idx: int, cand_idx: int) -> None:`
  - Calls: `ImportFromXUATDialog._select_section_candidate`
  - `self`/`cls` attributes referenced: `_rows`, `_select_section_candidate`
- **ImportFromXUATDialog._select_section_candidate** (function, L21607–L21635)
  - Signature: `def _select_section_candidate(          self,          row_list: List[Dict[str, Any]],          row_idx: int,          cand_idx: int,      ) -> None:`
  - Calls: `config`, `int`, `len`, `row.get`, `self.app._measure_dialogue_metrics`, `txt_r.config`, `txt_r.delete`, `txt_r.insert`, `txt_r.winfo_exists`
  - Called by: `ImportFromXUATDialog._apply_conflict_scope`, `ImportFromXUATDialog._select_candidate`, `ImportFromXUATDialog._step_section_candidate`
  - `self`/`cls` attributes referenced: `app`
- **ImportFromXUATDialog._select_section_candidate.row** (assignment, L21613–L21613)
  - Signature: `row`
- **ImportFromXUATDialog._select_section_candidate.cands** (assignment, L21614–L21614)
  - Signature: `cands`
- **ImportFromXUATDialog._select_section_candidate.chosen** (assignment, L21618–L21618)
  - Signature: `chosen`
- **ImportFromXUATDialog._select_section_candidate.txt_r** (assignment, L21619–L21619)
  - Signature: `txt_r`
- **ImportFromXUATDialog._select_section_candidate.rm** (assignment, L21625–L21625)
  - Signature: `rm`
- **ImportFromXUATDialog._select_section_candidate.lines** (assignment, L21626–L21626)
  - Signature: `lines`
- **ImportFromXUATDialog._select_section_candidate.ov_badge** (assignment, L21628–L21628)
  - Signature: `ov_badge`
- **ImportFromXUATDialog._select_section_candidate.ov_badge** (assignment, L21630–L21632)
  - Signature: `ov_badge`
- **ImportFromXUATDialog._apply_conflict_scope** (function, L21637–L21657)
  - Signature: `def _apply_conflict_scope(self, row_idx: int) -> None:`
  - Calls: `ImportFromXUATDialog._select_section_candidate`
  - Called by: `ImportFromXUATDialog._step_section_candidate`
  - `self`/`cls` attributes referenced: `_rows`, `_select_section_candidate`, `app`
- **ImportFromXUATDialog._apply_conflict_scope.row** (assignment, L21639–L21639)
  - Signature: `row`
- **ImportFromXUATDialog._apply_conflict_scope.cands** (assignment, L21640–L21640)
  - Signature: `cands`
- **ImportFromXUATDialog._apply_conflict_scope.chosen** (assignment, L21643–L21643)
  - Signature: `chosen`
- **ImportFromXUATDialog._apply_conflict_scope.scope** (assignment, L21644–L21644)
  - Signature: `scope`
- **ImportFromXUATDialog._apply_conflict_scope.norm_k** (assignment, L21645–L21645)
  - Signature: `norm_k`
- **ImportFromXUATDialog._set_filter** (function, L21659–L21687)
  - Signature: `def _set_filter(self, filter_key: str) -> None:`
  - Calls: `ImportFromXUATDialog._on_rows_configure`, `_ReplaceRowProxy.pack`, `_ReplaceRowProxy.pack_forget`, `_ReplaceRowProxy.winfo_manager`
  - Called by: `ImportFromXUATDialog._populate_rows`
  - `self`/`cls` attributes referenced: `_active_filter`, `_filter_buttons`, `_on_rows_configure`, `_rows`
- **ImportFromXUATDialog._set_filter.visible_count** (assignment, L21663–L21663)
  - Signature: `visible_count`
- **ImportFromXUATDialog._set_filter.st** (assignment, L21665–L21665)
  - Signature: `st`
- **ImportFromXUATDialog._set_filter.show** (assignment, L21666–L21671)
  - Signature: `show`
- **ImportFromXUATDialog._set_filter.visible_count** (assignment, L21673–L21673)
  - Signature: `visible_count`
- **ImportFromXUATDialog._set_filter.lbl_emp** (assignment, L21679–L21679)
  - Signature: `lbl_emp`
- **ImportFromXUATDialog._format_box_list** (function, L21689–L21693)
  - Signature: `@staticmethod      def _format_box_list(nums: List[int]) -> str:`
  - Calls: `join`
  - Called by: `ImportFromXUATDialog._on_apply_import`
- **ImportFromXUATDialog._on_apply_import** (function, L21695–L21988)
  - Signature: `def _on_apply_import(self) -> bool:`
  - Calls: `ImportFromXUATDialog._format_box_list`, `ImportFromXUATDialog._on_close`, `ImportFromXUATDialog._validate_document_identity`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - `self`/`cls` attributes referenced: `_actor_rows`, `_format_box_list`, `_metadata_rows`, `_on_close`, `_rows`, `_validate_document_identity`, `app`, `var_archive_xuat`, `var_auto_word_wrap`, `xuat_index`
- **ImportFromXUATDialog._on_apply_import.doc** (assignment, L21707–L21707)
  - Signature: `doc`
- **ImportFromXUATDialog._on_apply_import.meta_plan** (assignment, L21712–L21712)
  - Signature: `meta_plan`
- **ImportFromXUATDialog._on_apply_import.chosen** (assignment, L21716–L21716)
  - Signature: `chosen`
- **ImportFromXUATDialog._on_apply_import.actor_plan** (assignment, L21721–L21721)
  - Signature: `actor_plan`
- **ImportFromXUATDialog._on_apply_import.actor_summary_parts** (assignment, L21722–L21722)
  - Signature: `actor_summary_parts`
- **ImportFromXUATDialog._on_apply_import.protected_actors** (assignment, L21723–L21723)
  - Signature: `protected_actors`
- **ImportFromXUATDialog._on_apply_import.orig_sp** (assignment, L21725–L21725)
  - Signature: `orig_sp`
- **ImportFromXUATDialog._on_apply_import.chosen** (assignment, L21729–L21729)
  - Signature: `chosen`
- **ImportFromXUATDialog._on_apply_import.un_n** (assignment, L21733–L21733)
  - Signature: `un_n`
- **ImportFromXUATDialog._on_apply_import.lk_n** (assignment, L21734–L21734)
  - Signature: `lk_n`
- **ImportFromXUATDialog._on_apply_import.msg_part** (assignment, L21736–L21736)
  - Signature: `msg_part`
- **ImportFromXUATDialog._on_apply_import.msg_part** (assignment, L21738–L21738)
  - Signature: `msg_part`
- **ImportFromXUATDialog._on_apply_import.msg_part** (assignment, L21739–L21739)
  - Signature: `msg_part`
- **ImportFromXUATDialog._on_apply_import.to_import_nums** (assignment, L21743–L21743)
  - Signature: `to_import_nums`
- **ImportFromXUATDialog._on_apply_import.lock_skipped_nums** (assignment, L21744–L21744)
  - Signature: `lock_skipped_nums`
- **ImportFromXUATDialog._on_apply_import.user_skipped_nums** (assignment, L21745–L21745)
  - Signature: `user_skipped_nums`
- **ImportFromXUATDialog._on_apply_import.missing_count** (assignment, L21746–L21746)
  - Signature: `missing_count`
- **ImportFromXUATDialog._on_apply_import.dialogue_plan** (assignment, L21747–L21747)
  - Signature: `dialogue_plan`
- **ImportFromXUATDialog._on_apply_import.b_idx** (assignment, L21750–L21750)
  - Signature: `b_idx`
- **ImportFromXUATDialog._on_apply_import.b_num** (assignment, L21751–L21751)
  - Signature: `b_num`
- **ImportFromXUATDialog._on_apply_import.cands** (assignment, L21758–L21758)
  - Signature: `cands`
- **ImportFromXUATDialog._on_apply_import.missing_count** (assignment, L21760–L21760)
  - Signature: `missing_count`
- **ImportFromXUATDialog._on_apply_import.chosen_entry** (assignment, L21762–L21762)
  - Signature: `chosen_entry`
- **ImportFromXUATDialog._on_apply_import.meta_lbl** (assignment, L21766–L21770)
  - Signature: `meta_lbl`
- **ImportFromXUATDialog._on_apply_import.actor_lbl** (assignment, L21771–L21771)
  - Signature: `actor_lbl`
- **ImportFromXUATDialog._on_apply_import.prompt** (assignment, L21772–L21781)
  - Signature: `prompt`
- **ImportFromXUATDialog._on_apply_import.auto_wrap** (assignment, L21802–L21802)
  - Signature: `auto_wrap`
- **ImportFromXUATDialog._on_apply_import.measure_fn** (assignment, L21803–L21803)
  - Signature: `measure_fn`
- **ImportFromXUATDialog._on_apply_import.safe_w** (assignment, L21804–L21804)
  - Signature: `safe_w`
- **ImportFromXUATDialog._on_apply_import.pre_records** (assignment, L21809–L21809)
  - Signature: `pre_records`
- **ImportFromXUATDialog._on_apply_import.pre_removed** (assignment, L21810–L21810)
  - Signature: `pre_removed`
- **ImportFromXUATDialog._on_apply_import.pre_mod_boxes** (assignment, L21811–L21811)
  - Signature: `pre_mod_boxes`
- **ImportFromXUATDialog._on_apply_import.pre_mod_uids** (assignment, L21812–L21812)
  - Signature: `pre_mod_uids`
- **ImportFromXUATDialog._on_apply_import.pre_orig_jp** (assignment, L21813–L21813)
  - Signature: `pre_orig_jp`
- **ImportFromXUATDialog._on_apply_import.pre_is_dirty** (assignment, L21814–L21814)
  - Signature: `pre_is_dirty`
- **ImportFromXUATDialog._on_apply_import.cur_p_key** (assignment, L21815–L21815)
  - Signature: `cur_p_key`
- **ImportFromXUATDialog._on_apply_import.pre_entry_dirty** (assignment, L21816–L21820)
  - Signature: `pre_entry_dirty`
- **ImportFromXUATDialog._on_apply_import.applied_count** (assignment, L21822–L21822)
  - Signature: `applied_count`
- **ImportFromXUATDialog._on_apply_import.still_over_3** (assignment, L21823–L21823)
  - Signature: `still_over_3`
- **ImportFromXUATDialog._on_apply_import.applied_records** (assignment, L21824–L21824)
  - Signature: `applied_records`
- **ImportFromXUATDialog._on_apply_import.fp_str** (assignment, L21825–L21825)
  - Signature: `fp_str`
- **ImportFromXUATDialog._on_apply_import.meta_before** (assignment, L21831–L21831)
  - Signature: `meta_before`
- **ImportFromXUATDialog._on_apply_import.new_title** (assignment, L21832–L21832)
  - Signature: `new_title`
- **ImportFromXUATDialog._on_apply_import.new_sub** (assignment, L21833–L21833)
  - Signature: `new_sub`
- **ImportFromXUATDialog._on_apply_import.new_summary** (assignment, L21834–L21834)
  - Signature: `new_summary`
- **ImportFromXUATDialog._on_apply_import.applied_count** (assignment, L21857–L21857)
  - Signature: `applied_count`
- **ImportFromXUATDialog._on_apply_import.old_box** (assignment, L21863–L21863)
  - Signature: `old_box`
- **ImportFromXUATDialog._on_apply_import.b_uid** (assignment, L21864–L21864)
  - Signature: `b_uid`
- **ImportFromXUATDialog._on_apply_import.old_sp** (assignment, L21865–L21865)
  - Signature: `old_sp`
- **ImportFromXUATDialog._on_apply_import.old_tx** (assignment, L21866–L21866)
  - Signature: `old_tx`
- **ImportFromXUATDialog._on_apply_import.old_segs** (assignment, L21867–L21867)
  - Signature: `old_segs`
- **ImportFromXUATDialog._on_apply_import.new_sp** (assignment, L21869–L21869)
  - Signature: `new_sp`
- **ImportFromXUATDialog._on_apply_import.new_sp** (assignment, L21871–L21871)
  - Signature: `new_sp`
- **ImportFromXUATDialog._on_apply_import.dlg_item** (assignment, L21873–L21873)
  - Signature: `dlg_item`
- **ImportFromXUATDialog._on_apply_import.chosen_dlg_entry** (assignment, L21874–L21874)
  - Signature: `chosen_dlg_entry`
- **ImportFromXUATDialog._on_apply_import.raw_tx** (assignment, L21876–L21876)
  - Signature: `raw_tx`
- **ImportFromXUATDialog._on_apply_import.new_tx** (assignment, L21877–L21881)
  - Signature: `new_tx`
- **ImportFromXUATDialog._on_apply_import.still_over_3** (assignment, L21883–L21883)
  - Signature: `still_over_3`
- **ImportFromXUATDialog._on_apply_import.new_segs** (assignment, L21887–L21887)
  - Signature: `new_segs`
- **ImportFromXUATDialog._on_apply_import.new_segs** (assignment, L21914–L21914)
  - Signature: `new_segs`
- **ImportFromXUATDialog._on_apply_import.applied_count** (assignment, L21935–L21935)
  - Signature: `applied_count`
- **ImportFromXUATDialog._on_apply_import.xuat_idx_snapshot** (assignment, L21958–L21958)
  - Signature: `xuat_idx_snapshot`
- **ImportFromXUATDialog._on_apply_import.source_fps** (assignment, L21959–L21959)
  - Signature: `source_fps`
- **ImportFromXUATDialog._on_apply_import.archive_checked** (assignment, L21960–L21960)
  - Signature: `archive_checked`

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
- Previous: `ImportFromXUATDialog._populate_rows.spk_label` (L21504–L21504)
- Next: `XuatCleanupSettingsDialog` (L22023–L22177)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 21512–21535
```text
                cand_idx=cand_idx,
                lines=3,
                is_locked=is_locked,
                lock_badge="🔒 Locked (Auto-Skip)" if is_locked else "",
                show_scope=True,
                norm_key=norm_k,
                group_key="dialogue",
                extra_data={"box_idx": idx, "box_uid": b_uid},
            )
        self._update_group_header_state("dialogue")

        # Filter zero-match placeholder label (bound explicitly to _on_outer_mousewheel)
        self._lbl_empty_state = tk.Label(
            self.rows_frame,
            text="No dialogue rows match the selected filter.",
            font=("Segoe UI", 9, "italic"),
            bg=t["bg_dark"],
            fg=t.get("fg_muted", "#aaaaaa"),
            pady=12,
        )
        self._lbl_empty_state.bind("<MouseWheel>", self._on_outer_mousewheel)

        self._set_filter(self._active_filter)

```
### After — source lines 22023–22046
```text
class XuatCleanupSettingsDialog(tk.Toplevel):
    """Modal configuration dialog for Debug > Safety > XUAT Cleanup & Archive Settings..."""

    def __init__(self, parent: "MisoraApp") -> None:
        super().__init__(parent)
        self.app = parent
        self.title("XUAT Cleanup & Archive Settings")
        self.geometry("560x340")
        self.minsize(500, 300)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        self.var_archive_dir = tk.StringVar(master=self, value=str(self.app._get_xuat_archive_dir()))
        self.var_archive_ext = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_ext", DEFAULT_ARCHIVE_EXT) or DEFAULT_ARCHIVE_EXT),
        )
        self.var_strategy = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_strategy", "combined") or "combined"),
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
