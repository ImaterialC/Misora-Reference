# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `29` — lines `13704:1` to `14208:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6857` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._check_external_bundle_conflict_before_save`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._check_external_bundle_conflict_before_save** (function, L13704–L13763)
  - Signature: `def _check_external_bundle_conflict_before_save( self, file_path: Path, entry: Optional[Dict[str, Any]], is_active: bool, ) -> Tuple[bool, Optional[str]]:`
  - Calls: `MisoraApp._prompt_external_bundle_conflict`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._handle_stale_disk_diverged_before_save** (function, L13765–L13803)
  - Signature: `def _handle_stale_disk_diverged_before_save( self, file_path: Path, entry: Optional[Dict[str, Any]], is_active: bool, ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp.open_file`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp.on_save** (function, L13805–L14017)
  - Signature: `def on_save(self) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._sync_continuous_box_from_widget` (+4 more)
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._save_document_entry`
- **MisoraApp._save_active_document_state** (function, L14019–L14057)
  - Signature: `def _save_active_document_state(self) -> None:`
  - Calls: `MisoraApp._norm_meta_path_key`, `_get_box_uid`
  - Called by: `MisoraApp.on_replace_all`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
- **MisoraApp._find_open_doc_key** (function, L14059–L14074)
  - Signature: `def _find_open_doc_key(self, path: Union[str, Path]) -> Optional[Path]:`
  - Calls: `Path`, `Path.resolve`, `hasattr`, `isinstance`, `os.path.normcase`, `self.open_documents.keys`, `str`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_card_paste_caret`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._save_document_entry`, `MisoraApp.close_file`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste` (+5 more)
- **MisoraApp._save_document_entry** (function, L14076–L14207)
  - Signature: `def _save_document_entry(self, path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._sync_modified_boxes_to_xuat`, `MisoraApp.on_save`, `_get_box_uid` (+1 more)
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.open_project`

## Nearby declarations
- Previous: `MisoraApp._prompt_external_bundle_conflict` (L13638–L13702)
- Next: `MisoraApp.on_reload` (L14209–L14211)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 13680–13703
```text
                if is_active:
                    self.is_dirty = True
                err_msg = (
                    f"Cannot reload '{file_path.name}' because the file is missing on disk. "
                    "Unsaved edits in memory have been preserved."
                )
                if getattr(self, "logger", None):
                    self.logger.warning("File I/O", err_msg)
                messagebox.showerror("Reload Failed", err_msg, parent=self)
                return False
            if is_active:
                old_doc = entry.get("doc") if isinstance(entry, dict) else None
                reloaded = self.open_file(file_path, reload_from_disk=True)
                if reloaded:
                    matched_k = self._find_open_doc_key(file_path) if hasattr(self, "_find_open_doc_key") else None
                    if matched_k and matched_k in self.open_documents:
                        reloaded_entry = self.open_documents[matched_k]
                        if reloaded_entry is not entry or reloaded_entry.get("doc") is not old_doc:
                            reloaded_entry["stale_disk_diverged"] = False
            elif isinstance(entry, dict):
                self._reload_diverged_entry_from_disk(file_path, entry)
            return False
        return True

```

### After — source lines 14209–14232
```text
    def on_reload(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    # -------------------------------------------------------------------------
    # Search Engine, Background Worker & Substring Result Highlighting
    # -------------------------------------------------------------------------
    def on_start_search(self) -> None:
        if getattr(self, "_is_searching", False) and getattr(self, "_search_thread", None) and self._search_thread.is_alive():
            return

        query = self.search_var.get().strip()
        if not query:
            self._is_searching = False
            return

        if self.var_regex.get():
            try:
                flags = 0 if self.var_case.get() else re.IGNORECASE
                re.compile(query, flags)
            except re.error as e:
                self._is_searching = False
                messagebox.showerror("Search", f"Invalid regular expression:\n{e}")
                return
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
