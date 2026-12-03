# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `26` — lines `14054:1` to `14630:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7272` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._save_document_entry`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._save_document_entry** (function, L14054–L14185)
  - Signature: `def _save_document_entry(self, path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._sync_modified_boxes_to_xuat`, `MisoraApp.on_save`, `_get_box_uid` (+1 more)
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.open_project`
- **MisoraApp.on_reload** (function, L14187–L14189)
  - Signature: `def on_reload(self) -> None:`
  - Calls: `MisoraApp.open_file`
- **MisoraApp.on_start_search** (function, L14194–L14338)
  - Signature: `def on_start_search(self) -> None:`
  - Calls: `MisoraApp._reset_search_results_state`, `MisoraApp._resolve_project_search_roots`, `MisoraApp._set_project_folder`, `MisoraApp._switch_dock_tab`
- **MisoraApp._reset_search_results_state** (function, L14340–L14350)
  - Signature: `def _reset_search_results_state(self) -> None:`
  - Calls: `self._file_group_lookup.clear`, `self._result_idx_to_line.clear`, `self._result_line_map.clear`, `self.active_search_results.clear`, `self.search_file_groups.clear`, `self.txt_results.config`, `self.txt_results.delete`
  - Called by: `MisoraApp.on_clear_search`, `MisoraApp.on_start_search`
- **MisoraApp.on_cancel_search** (function, L14352–L14362)
  - Signature: `def on_cancel_search(self) -> None:`
  - Calls: `getattr`, `hasattr`, `self._progress_mgr.cancel`, `self._search_cancel_event.set`, `self.btn_cancel.config`, `self.lbl_status.config`, `self.logger.info`
- **MisoraApp._run_background_search** (function, L14364–L14454)
  - Signature: `def _run_background_search( self, paths: List[Path], options: SearchOptions, mem_docs: Optional[Dict[Path, Any]] = None, search_seq: int = 1, skip_paths: Optional[set] = None, initial_skipped: Optional[List[Tuple[Path...`
  - Calls: `_put_queue_cancellable`
- **MisoraApp._run_background_search._is_cancelled** (function, L14379–L14380)
  - Signature: `def _is_cancelled() -> bool:`
  - Calls: `bool`, `cancel_event.is_set`, `getattr`
- **MisoraApp._run_background_search._is_cancelled** (function, L14382–L14388)
  - Signature: `def _is_cancelled() -> bool:`
  - Calls: `bool`, `ev.is_set`, `getattr`
- **MisoraApp._run_background_search.on_prog** (function, L14390–L14402)
  - Signature: `def on_prog(cur, tot, filename):`
  - Calls: `_put_queue_cancellable`
- **MisoraApp._run_background_search.on_err** (function, L14404–L14405)
  - Signature: `def on_err(fp, reason):`
  - Calls: `Path`, `skipped_entries.append`, `str`
- **MisoraApp._process_search_queue** (function, L14456–L14566)
  - Signature: `def _process_search_queue(self) -> None:`
  - Calls: `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._render_search_results`
- **MisoraApp._render_search_results** (function, L14568–L14629)
  - Signature: `def _render_search_results(self) -> None:`
  - Calls: `len`, `max`, `self._result_idx_to_line.clear`, `self._result_line_map.clear`, `self.txt_results.config`, `self.txt_results.delete`, `self.txt_results.insert`, `self.txt_results.tag_add`, `self.txt_results.yview`, `self.txt_results.yview_moveto`
  - Called by: `MisoraApp._on_results_click`, `MisoraApp._process_search_queue`, `MisoraApp._select_result_index`

## Nearby declarations
- Previous: `MisoraApp._find_open_doc_key` (L14037–L14052)
- Next: `MisoraApp._on_results_click` (L14631–L14648)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 14030–14053
```text
        meta_key = self._norm_meta_path_key(cur_p)
        if meta_key and "original_metadata" not in entry and meta_key in getattr(self, "_original_metadata_by_path", {}):
            entry["original_metadata"] = dict(self._original_metadata_by_path[meta_key])
        if not self.current_doc:
            entry["plain_text"] = getattr(self, "_plain_text_content", "")
        entry["dirty"] = getattr(self, "is_dirty", False)

    def _find_open_doc_key(self, path: Union[str, Path]) -> Optional[Path]:
        """Find matching canonical Path key in open_documents normalized for Windows path casing (BUG-24)."""
        if not path or not hasattr(self, "open_documents") or not self.open_documents:
            return None
        try:
            target_norm = os.path.normcase(str(Path(path).resolve()))
        except Exception:
            target_norm = os.path.normcase(str(path))
        for k in self.open_documents.keys():
            try:
                k_norm = os.path.normcase(str(Path(k).resolve()))
            except Exception:
                k_norm = os.path.normcase(str(k))
            if k_norm == target_norm:
                return k if isinstance(k, Path) else Path(k)
        return None

```

### After — source lines 14631–14654
```text
    def _on_results_click(self, event: tk.Event) -> str:
        """Handle clicking a file header (collapse/expand) or a match row (jump & highlight)."""
        self.txt_results.focus_set()
        idx_str = self.txt_results.index(f"@{event.x},{event.y}")
        line_no = int(idx_str.split(".")[0])
        entry = self._result_line_map.get(line_no)
        if not entry:
            return "break"

        kind, payload = entry
        if kind == "header":
            grp = self._file_group_lookup.get(payload)
            if grp is not None:
                grp["collapsed"] = not grp["collapsed"]
                self._render_search_results()
        elif kind == "item":
            self._select_result_index(int(payload), jump=True)
        return "break"

    def _on_results_step(self, delta: int) -> str:
        """Navigate up/down through visible search hits using keyboard arrow keys."""
        if not self.active_search_results:
            return "break"

```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
