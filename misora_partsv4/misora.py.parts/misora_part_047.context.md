# AI context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `47` — original lines `22522:1` to `23050:82`
- Original byte range: `[ 1067472, 1090850 )`
- Exact source file: `misora_part_047_L22522-L23050.py` (contains original source bytes only; no generated header)
- Parser: `python_ast`; source parse status: `valid`
- Cut before: `class_member`; cut after: `top_level`
- Standalone syntax check: `fragment_or_incomplete_unit`
- Approx. tokens: `6183` (heuristic only; not model-tokenizer exact)

## Enclosing scope breadcrumb
- `XuatCleanupDialog`
- `XuatCleanupDialog._start_async_scan`

## Enclosing declaration headers
### `XuatCleanupDialog` (class, L22180–L23045)
```text
class XuatCleanupDialog(tk.Toplevel):
    """Asynchronous XUAT Translation Archiving & cleanup review dialog (U01 / U-08 / U-10)."""

    _BATCH_SIZE: int = 80

    def __init__(
        self,
        parent: "MisoraApp",
```
- Constructor signature: `def __init__(          self,          parent: "MisoraApp",          xuat_index: Optional[XuatIndex],          doc: Any,          applied_records: Sequence[AppliedXuatRecord] = (),          source_fingerprints: Optional[Dict[Path, str]] = None,          mode: str = "post_import",          pro`
- Attributes seen in constructor: `_analysis`, `_batch_insert_job`, `_build_ui`, `_cand_items`, `_explicit_source_fps`, `_is_scanning`, `_item_to_cand`, `_on_close`, `_protected_actors`, `_refresh_archive_warning`, `_refresh_safety_banner`, `_scan_cancel_event`, `_scan_gen`, `_scan_latest_progress`, `_scan_poll_job`, `_scan_progress_lock`, `_scan_terminal_queue`, `_scan_thread`, `_start_async_scan`, `_xuat_roots`, `app`, `applied_records`, `bind`, `configure`, `doc`, `geometry`, `last_report`, `minsize`, `mode`, `protocol`, `title`, `transient`, `var_allow_unarchived`, `var_archive_dir`, `var_archive_ext`, `var_archive_strategy`, `var_duplicate_scope`, `var_include_applied`, `var_linebreak_policy`, `xuat_index`
### `XuatCleanupDialog._start_async_scan` (function, L22522–L22637)
```text
    def _start_async_scan(self) -> None:
        """Capture immutable snapshot on main thread and classify XUAT candidates in background worker."""
        if self._scan_cancel_event is not None:
            try:
                self._scan_cancel_event.set()
            except Exception:
                pass
        if self._batch_insert_job is not None:
```

## Symbols overlapping this part
- **XuatCleanupDialog** (class, L22180–L23045)
  - Signature: `class XuatCleanupDialog`
- **XuatCleanupDialog._start_async_scan** (function, L22522–L22637)
  - Signature: `def _start_async_scan(self) -> None:`
  - Calls: `XuatCleanupDialog._set_controls_busy`
  - Called by: `XuatCleanupDialog.__init__`
  - `self`/`cls` attributes referenced: `_batch_insert_job`, `_explicit_source_fps`, `_is_scanning`, `_poll_scan_queue`, `_protected_actors`, `_scan_cancel_event`, `_scan_gen`, `_scan_latest_progress`, `_scan_poll_job`, `_scan_prog_box`, `_scan_progress_lock`, `_scan_terminal_queue`, `_scan_thread`, `_set_controls_busy`, `_xuat_roots`, `after`, `after_cancel`, `app`, `applied_records`, `doc`, `var_duplicate_scope`, `winfo_exists`, `xuat_index`
- **XuatCleanupDialog._start_async_scan.gen** (assignment, L22537–L22537)
  - Signature: `gen`
- **XuatCleanupDialog._start_async_scan.cancel_ev** (assignment, L22538–L22538)
  - Signature: `cancel_ev`
- **XuatCleanupDialog._start_async_scan.doc_snap** (assignment, L22544–L22544)
  - Signature: `doc_snap`
- **XuatCleanupDialog._start_async_scan.applied_snap** (assignment, L22545–L22545)
  - Signature: `applied_snap`
- **XuatCleanupDialog._start_async_scan.dup_scope** (assignment, L22546–L22546)
  - Signature: `dup_scope`
- **XuatCleanupDialog._start_async_scan.protected_actors** (assignment, L22547–L22547)
  - Signature: `protected_actors`
- **XuatCleanupDialog._start_async_scan.roots_snap** (assignment, L22548–L22548)
  - Signature: `roots_snap`
- **XuatCleanupDialog._start_async_scan.idx_ref** (assignment, L22549–L22549)
  - Signature: `idx_ref`
- **XuatCleanupDialog._start_async_scan.explicit_fps** (assignment, L22550–L22550)
  - Signature: `explicit_fps`
- **XuatCleanupDialog._start_async_scan.mgr** (assignment, L22552–L22552)
  - Signature: `mgr`
- **XuatCleanupDialog._start_async_scan.scan_prog_lock** (assignment, L22557–L22557)
  - Signature: `scan_prog_lock`
- **XuatCleanupDialog._start_async_scan.scan_prog_box** (assignment, L22558–L22558)
  - Signature: `scan_prog_box`
- **XuatCleanupDialog._start_async_scan.term_q** (assignment, L22559–L22559)
  - Signature: `term_q`
- **XuatCleanupDialog._start_async_scan.mgr_prog_lock** (assignment, L22560–L22560)
  - Signature: `mgr_prog_lock`
- **XuatCleanupDialog._start_async_scan.mgr_latest_prog** (assignment, L22561–L22561)
  - Signature: `mgr_latest_prog`
- **XuatCleanupDialog._start_async_scan.mgr_life_q** (assignment, L22562–L22562)
  - Signature: `mgr_life_q`
- **XuatCleanupDialog._start_async_scan._mgr_post_prog** (function, L22564–L22567)
  - Signature: `def _mgr_post_prog(frac: float, msg: str) -> None:`
  - Called by: `XuatCleanupDialog._start_async_scan._on_prog`
- **XuatCleanupDialog._start_async_scan._on_prog** (function, L22569–L22576)
  - Signature: `def _on_prog(processed: int, total: int) -> None:`
  - Calls: `XuatCleanupDialog._format_scan_progress`, `XuatCleanupDialog._start_async_scan._mgr_post_prog`
- **XuatCleanupDialog._start_async_scan._on_prog.self_prog** (assignment, L22573–L22573)
  - Signature: `self_prog`
- **XuatCleanupDialog._start_async_scan._on_prog.frac** (assignment, L22575–L22575)
  - Signature: `frac`
- **XuatCleanupDialog._start_async_scan._worker** (function, L22578–L22629)
  - Signature: `def _worker() -> None:`
  - Calls: `build_xuat_index`, `cancel_ev.is_set`, `classify_cleanup_candidates`, `len`, `mgr_life_q.put`, `str`, `term_q.put`
- **XuatCleanupDialog._start_async_scan._worker.local_idx** (assignment, L22580–L22580)
  - Signature: `local_idx`
- **XuatCleanupDialog._start_async_scan._worker.built_new_idx** (assignment, L22581–L22581)
  - Signature: `built_new_idx`
- **XuatCleanupDialog._start_async_scan._worker.local_idx** (assignment, L22583–L22589)
  - Signature: `local_idx`
- **XuatCleanupDialog._start_async_scan._worker.built_new_idx** (assignment, L22590–L22590)
  - Signature: `built_new_idx`
- **XuatCleanupDialog._start_async_scan._worker.analysis** (assignment, L22597–L22605)
  - Signature: `analysis`
- **XuatCleanupDialog._start_async_scan.t** (assignment, L22633–L22633)
  - Signature: `t`
- **XuatCleanupDialog._format_scan_progress** (function, L22639–L22654)
  - Signature: `@staticmethod      def _format_scan_progress(processed: int, total: int) -> str:`
  - Calls: `min`
  - Called by: `XuatCleanupDialog._poll_scan_queue`, `XuatCleanupDialog._start_async_scan._on_prog`
- **XuatCleanupDialog._format_scan_progress.entries_per_pass** (assignment, L22644–L22644)
  - Signature: `entries_per_pass`
- **XuatCleanupDialog._format_scan_progress.pass_labels** (assignment, L22645–L22649)
  - Signature: `pass_labels`
- **XuatCleanupDialog._format_scan_progress.pass_idx** (assignment, L22652–L22652)
  - Signature: `pass_idx`
- **XuatCleanupDialog._format_scan_progress.within_pass** (assignment, L22653–L22653)
  - Signature: `within_pass`
- **XuatCleanupDialog._poll_scan_queue** (function, L22656–L22697)
  - Signature: `def _poll_scan_queue(self) -> None:`
  - Calls: `XuatCleanupDialog._apply_analysis_to_ui`, `XuatCleanupDialog._format_scan_progress`, `XuatCleanupDialog._set_controls_busy`
  - `self`/`cls` attributes referenced: `_analysis`, `_apply_analysis_to_ui`, `_format_scan_progress`, `_is_scanning`, `_poll_scan_queue`, `_scan_gen`, `_scan_latest_progress`, `_scan_poll_job`, `_scan_progress_lock`, `_scan_terminal_queue`, `_set_controls_busy`, `after`, `app`, `lbl_counts`, `winfo_exists`, `xuat_index`
- **XuatCleanupDialog._poll_scan_queue.box** (assignment, L22662–L22662)
  - Signature: `box`
- **XuatCleanupDialog._poll_scan_queue.prog** (assignment, L22663–L22663)
  - Signature: `prog`
- **XuatCleanupDialog._poll_scan_queue.terminal_handled** (assignment, L22669–L22669)
  - Signature: `terminal_handled`
- **XuatCleanupDialog._poll_scan_queue.terminal_handled** (assignment, L22677–L22677)
  - Signature: `terminal_handled`
- **XuatCleanupDialog._apply_analysis_to_ui** (function, L22699–L22728)
  - Signature: `def _apply_analysis_to_ui(self) -> None:`
  - Calls: `XuatCleanupDialog._populate_candidates`, `XuatCleanupDialog._refresh_archive_warning`
  - Called by: `XuatCleanupDialog._poll_scan_queue`
  - `self`/`cls` attributes referenced: `_analysis`, `_dup_scope_frame`, `_populate_candidates`, `_refresh_archive_warning`, `cb_include_applied`, `lbl_counts`, `winfo_exists`
- **XuatCleanupDialog._apply_analysis_to_ui.counts** (assignment, L22702–L22702)
  - Signature: `counts`
- **XuatCleanupDialog._apply_analysis_to_ui.applied_n** (assignment, L22711–L22711)
  - Signature: `applied_n`
- **XuatCleanupDialog._populate_candidates** (function, L22730–L22748)
  - Signature: `def _populate_candidates(self) -> None:`
  - Calls: `XuatCleanupDialog._insert_treeview_batch`, `XuatCleanupDialog._set_controls_busy`
  - Called by: `XuatCleanupDialog._apply_analysis_to_ui`
  - `self`/`cls` attributes referenced: `_analysis`, `_batch_insert_job`, `_cand_items`, `_insert_treeview_batch`, `_item_to_cand`, `_scan_gen`, `_set_controls_busy`, `after_cancel`, `tree`
- **XuatCleanupDialog._insert_treeview_batch** (function, L22750–L22781)
  - Signature: `def _insert_treeview_batch(self, start_idx: int, expected_gen: int) -> None:`
  - Calls: `XuatCleanupDialog._set_controls_busy`
  - Called by: `XuatCleanupDialog._populate_candidates`
  - `self`/`cls` attributes referenced: `_BATCH_SIZE`, `_analysis`, `_batch_insert_job`, `_cand_items`, `_item_to_cand`, `_scan_gen`, `_set_controls_busy`, `after`, `app`, `tree`, `winfo_exists`
- **XuatCleanupDialog._insert_treeview_batch.cands** (assignment, L22757–L22757)
  - Signature: `cands`
- **XuatCleanupDialog._insert_treeview_batch.end_idx** (assignment, L22758–L22758)
  - Signature: `end_idx`
- **XuatCleanupDialog._insert_treeview_batch.tier_labels** (assignment, L22759–L22764)
  - Signature: `tier_labels`
- **XuatCleanupDialog._insert_treeview_batch.cand** (assignment, L22766–L22766)
  - Signature: `cand`
- **XuatCleanupDialog._insert_treeview_batch.chk** (assignment, L22767–L22767)
  - Signature: `chk`
- **XuatCleanupDialog._insert_treeview_batch.tier_txt** (assignment, L22768–L22768)
  - Signature: `tier_txt`
- **XuatCleanupDialog._insert_treeview_batch.loc_txt** (assignment, L22769–L22769)
  - Signature: `loc_txt`
- **XuatCleanupDialog._insert_treeview_batch.prev_txt** (assignment, L22770–L22770)
  - Signature: `prev_txt`
- **XuatCleanupDialog._insert_treeview_batch.prev_txt** (assignment, L22772–L22772)
  - Signature: `prev_txt`
- **XuatCleanupDialog._insert_treeview_batch.iid** (assignment, L22773–L22773)
  - Signature: `iid`
- **XuatCleanupDialog._toggle_tree_item** (function, L22783–L22791)
  - Signature: `def _toggle_tree_item(self, iid: str) -> None:`
  - Calls: `bool`, `list`, `self._item_to_cand.get`, `self.tree.exists`, `self.tree.item`
  - Called by: `XuatCleanupDialog._on_tree_click`, `XuatCleanupDialog._on_tree_space`
  - `self`/`cls` attributes referenced: `_item_to_cand`, `tree`
- **XuatCleanupDialog._toggle_tree_item.cand** (assignment, L22784–L22784)
  - Signature: `cand`
- **XuatCleanupDialog._toggle_tree_item.vals** (assignment, L22788–L22788)
  - Signature: `vals`
- **XuatCleanupDialog._on_tree_click** (function, L22793–L22801)
  - Signature: `def _on_tree_click(self, event: tk.Event) -> Optional[str]:`
  - Calls: `XuatCleanupDialog._toggle_tree_item`
  - `self`/`cls` attributes referenced: `_batch_insert_job`, `_is_scanning`, `_toggle_tree_item`, `tree`
- **XuatCleanupDialog._on_tree_click.iid** (assignment, L22796–L22796)
  - Signature: `iid`
- **XuatCleanupDialog._on_tree_click.col** (assignment, L22797–L22797)
  - Signature: `col`
- **XuatCleanupDialog._on_tree_space** (function, L22803–L22808)
  - Signature: `def _on_tree_space(self, _event: tk.Event) -> str:`
  - Calls: `XuatCleanupDialog._toggle_tree_item`
  - `self`/`cls` attributes referenced: `_batch_insert_job`, `_is_scanning`, `_toggle_tree_item`, `tree`
- **XuatCleanupDialog._bulk_select** (function, L22810–L22820)
  - Signature: `def _bulk_select(self, selected: bool) -> None:`
  - Calls: `list`, `self.tree.exists`, `self.tree.item`
  - `self`/`cls` attributes referenced: `_batch_insert_job`, `_cand_items`, `_is_scanning`, `tree`
- **XuatCleanupDialog._bulk_select.mark** (assignment, L22813–L22813)
  - Signature: `mark`
- **XuatCleanupDialog._bulk_select.vals** (assignment, L22817–L22817)
  - Signature: `vals`
- **XuatCleanupDialog._refresh_safety_banner** (function, L22822–L22834)
  - Signature: `def _refresh_safety_banner(self) -> None:`
  - Calls: `bool`, `hasattr`, `self.app.var_xuat_safety_backup.get`, `self.lbl_safety_warning.config`, `self.lbl_safety_warning.pack`, `self.lbl_safety_warning.pack_forget`, `self.lbl_safety_warning.winfo_manager`, `self.winfo_exists`
  - Called by: `MisoraApp._on_toggle_xuat_safety_backup`, `XuatCleanupDialog.__init__`
  - `self`/`cls` attributes referenced: `app`, `lbl_safety_warning`, `winfo_exists`
- **XuatCleanupDialog._refresh_safety_banner.enabled** (assignment, L22825–L22825)
  - Signature: `enabled`
- **XuatCleanupDialog._refresh_archive_warning** (function, L22836–L22855)
  - Signature: `def _refresh_archive_warning(self) -> None:`
  - Calls: `join`, `list`, `self.app._get_xuat_index_roots`, `self.lbl_archive_warning.config`, `self.lbl_archive_warning.pack`, `self.lbl_archive_warning.pack_forget`, `self.lbl_archive_warning.winfo_manager`, `self.var_archive_dir.get`, `self.var_archive_dir.get.strip`, `self.var_archive_ext.get`, `self.var_archive_ext.get.strip`, `self.var_archive_strategy.get`, `self.winfo_exists`, `sorted`, `validate_archive_target`
  - Called by: `XuatCleanupDialog.__init__`, `XuatCleanupDialog._apply_analysis_to_ui`
  - `self`/`cls` attributes referenced: `_analysis`, `app`, `lbl_archive_warning`, `var_archive_dir`, `var_archive_ext`, `var_archive_strategy`, `winfo_exists`
- **XuatCleanupDialog._refresh_archive_warning.src_paths** (assignment, L22839–L22839)
  - Signature: `src_paths`
- **XuatCleanupDialog._refresh_archive_warning.res** (assignment, L22840–L22846)
  - Signature: `res`
- **XuatCleanupDialog._refresh_archive_warning.msgs** (assignment, L22847–L22847)
  - Signature: `msgs`
- **XuatCleanupDialog._browse_archive_dir** (function, L22857–L22864)
  - Signature: `def _browse_archive_dir(self) -> None:`
  - Calls: `filedialog.askdirectory`, `self.var_archive_dir.get`, `self.var_archive_dir.set`, `str`
  - `self`/`cls` attributes referenced: `var_archive_dir`
- **XuatCleanupDialog._browse_archive_dir.chosen** (assignment, L22858–L22862)
  - Signature: `chosen`
- **XuatCleanupDialog._on_toggle_applied** (function, L22866–L22876)
  - Signature: `def _on_toggle_applied(self) -> None:`
  - Calls: `bool`, `list`, `self.tree.exists`, `self.tree.item`, `self.var_include_applied.get`
  - `self`/`cls` attributes referenced: `_cand_items`, `tree`, `var_include_applied`
- **XuatCleanupDialog._on_toggle_applied.val** (assignment, L22867–L22867)
  - Signature: `val`
- **XuatCleanupDialog._on_toggle_applied.mark** (assignment, L22868–L22868)
  - Signature: `mark`
- **XuatCleanupDialog._on_toggle_applied.vals** (assignment, L22873–L22873)
  - Signature: `vals`
- **XuatCleanupDialog._on_duplicate_scope_changed** (function, L22878–L22886)
  - Signature: `def _on_duplicate_scope_changed(self) -> None:`
  - Calls: `apply_duplicate_scope`, `list`, `self.tree.exists`, `self.tree.item`, `self.var_duplicate_scope.get`
  - `self`/`cls` attributes referenced: `_analysis`, `_cand_items`, `tree`, `var_duplicate_scope`
- **XuatCleanupDialog._on_duplicate_scope_changed.scope** (assignment, L22879–L22879)
  - Signature: `scope`
- **XuatCleanupDialog._on_duplicate_scope_changed.vals** (assignment, L22883–L22883)
  - Signature: `vals`
- **XuatCleanupDialog._on_execute_cleanup** (function, L22888–L22992)
  - Signature: `def _on_execute_cleanup(self) -> bool:`
  - Calls: `XuatCleanupDialog._on_close`
  - `self`/`cls` attributes referenced: `_analysis`, `_batch_insert_job`, `_is_scanning`, `_on_close`, `app`, `last_report`, `mode`, `var_allow_unarchived`, `var_archive_dir`, `var_archive_ext`, `var_archive_strategy`, `var_linebreak_policy`
- **XuatCleanupDialog._on_execute_cleanup.selected** (assignment, L22893–L22893)
  - Signature: `selected`
- **XuatCleanupDialog._on_execute_cleanup.allow_unarchived** (assignment, L22898–L22898)
  - Signature: `allow_unarchived`
- **XuatCleanupDialog._on_execute_cleanup.confirm_unarchived** (assignment, L22900–L22909)
  - Signature: `confirm_unarchived`
- **XuatCleanupDialog._on_execute_cleanup.safety_enabled** (assignment, L22913–L22917)
  - Signature: `safety_enabled`
- **XuatCleanupDialog._on_execute_cleanup.story_name** (assignment, L22918–L22918)
  - Signature: `story_name`
- **XuatCleanupDialog._on_execute_cleanup.arch_dir** (assignment, L22919–L22919)
  - Signature: `arch_dir`
- **XuatCleanupDialog._on_execute_cleanup.arch_ext** (assignment, L22920–L22920)
  - Signature: `arch_ext`
- **XuatCleanupDialog._on_execute_cleanup.report** (assignment, L22923–L22937)
  - Signature: `report`
- **XuatCleanupDialog._on_execute_cleanup.err_lines** (assignment, L22951–L22951)
  - Signature: `err_lines`
- **XuatCleanupDialog._on_execute_cleanup.detail_lines** (assignment, L22961–L22961)
  - Signature: `detail_lines`
- **XuatCleanupDialog._on_execute_cleanup.bak_desc** (assignment, L22964–L22964)
  - Signature: `bak_desc`
- **XuatCleanupDialog._on_execute_cleanup.bak_desc** (assignment, L22966–L22966)
  - Signature: `bak_desc`
- **XuatCleanupDialog._on_execute_cleanup.empty_prompt** (assignment, L22968–L22973)
  - Signature: `empty_prompt`
- **XuatCleanupDialog._on_execute_cleanup.summary** (assignment, L22983–L22986)
  - Signature: `summary`
- **XuatCleanupDialog._cancel_async_work** (function, L22994–L23022)
  - Signature: `def _cancel_async_work(self) -> None:`
  - Calls: `getattr`, `mgr.cancel`, `self._scan_cancel_event.set`, `self.after_cancel`, `t.is_alive`, `t.join`
  - Called by: `XuatCleanupDialog._on_close`
  - `self`/`cls` attributes referenced: `_batch_insert_job`, `_is_scanning`, `_scan_cancel_event`, `_scan_gen`, `_scan_poll_job`, `after_cancel`, `app`
- **XuatCleanupDialog._cancel_async_work.mgr** (assignment, L23014–L23014)
  - Signature: `mgr`
- **XuatCleanupDialog._cancel_async_work.t** (assignment, L23017–L23017)
  - Signature: `t`
- **XuatCleanupDialog._on_close** (function, L23024–L23045)
  - Signature: `def _on_close(self, interactive: bool = True) -> None:`
  - Calls: `XuatCleanupDialog._cancel_async_work`
  - Called by: `XuatCleanupDialog._on_execute_cleanup`
  - `self`/`cls` attributes referenced: `_cancel_async_work`, `_cand_items`, `_closed`, `_item_to_cand`, `app`, `destroy`, `var_allow_unarchived`, `var_archive_dir`, `var_archive_ext`, `var_archive_strategy`, `var_duplicate_scope`, `var_include_applied`, `var_linebreak_policy`, `winfo_exists`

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
- Previous: `XuatCleanupDialog._set_controls_busy.state` (L22515–L22515)
- Next: `MTLSettingsDialog` (L23051–L23323)

## Read-only neighboring source excerpt (up to 24 lines)
### Before — source lines 22498–22521
```text
        self.tree.bind("<space>", self._on_tree_space)

        btn_bar = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=8)
        btn_bar.pack(fill="x", side="bottom")
        self.btn_close = ttk.Button(btn_bar, text="Close (Keep XUAT Untouched)", style="TButton", command=self._on_close)
        self.btn_close.pack(side="right", padx=(6, 0))
        create_tooltip(self.btn_close, "Close Cleanup — Leave XUAT .txt files unchanged (Esc)")
        self.btn_execute = ttk.Button(
            btn_bar, text="Archive & Clean Selected", style="Pink.TButton", command=self._on_execute_cleanup
        )
        self.btn_execute.pack(side="right")
        create_tooltip(self.btn_execute, "Archive & Clean Selected — Back up and remove checked XUAT dictionary entries")

    def _set_controls_busy(self, busy: bool) -> None:
        """Disable execution & bulk controls while scanning or inserting Treeview batches (Guardrail #3)."""
        if not self.winfo_exists():
            return
        state = "disabled" if busy else "normal"
        for btn in (self.btn_execute, self.btn_select_all, self.btn_deselect_all):
            if btn and btn.winfo_exists():
                btn.config(state=state)
        if self.cb_include_applied and self.cb_include_applied.winfo_exists():
            self.cb_include_applied.config(state=state)

```
### After — source lines 23051–23074
```text
class MTLSettingsDialog(tk.Toplevel):
    """Configuration dialog for Machine Translation providers, API keys, endpoints and options."""
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Configure MTL Sources & Keys")
        self.geometry("640x600")
        self.minsize(580, 520)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        self.worker_queue: queue.Queue = queue.Queue()
        self._test_seq: int = 0
        self._poll_job: Optional[str] = None
        self._closed: bool = False

        content = tk.Frame(self, bg=t["bg_panel"], padx=18, pady=12)
```

## Editing rule
Treat the source part as the only editable copy. Context excerpts are read-only hints. Use the manifest and `join` command to reconstruct; do not paste context excerpts into the source part.
