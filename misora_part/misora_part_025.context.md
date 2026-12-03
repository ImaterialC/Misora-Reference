# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `25` — lines `13496:1` to `14053:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7392` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._reload_diverged_entry_from_disk`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._reload_diverged_entry_from_disk** (function, L13496–L13614)
  - Signature: `def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_opened_files_list`, `_get_box_uid`
  - Called by: `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`
- **MisoraApp._prompt_external_bundle_conflict** (function, L13616–L13680)
  - Signature: `def _prompt_external_bundle_conflict( self, file_path: Path, entry: Optional[Dict[str, Any]], is_active: bool, is_missing: bool = False, ) -> bool:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp.open_file`
  - Called by: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._check_external_bundle_conflict_before_save** (function, L13682–L13741)
  - Signature: `def _check_external_bundle_conflict_before_save( self, file_path: Path, entry: Optional[Dict[str, Any]], is_active: bool, ) -> Tuple[bool, Optional[str]]:`
  - Calls: `MisoraApp._prompt_external_bundle_conflict`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._handle_stale_disk_diverged_before_save** (function, L13743–L13781)
  - Signature: `def _handle_stale_disk_diverged_before_save( self, file_path: Path, entry: Optional[Dict[str, Any]], is_active: bool, ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp.open_file`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp.on_save** (function, L13783–L13995)
  - Signature: `def on_save(self) -> bool:`
  - Calls: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._clearable_xuat_sets`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_entry_source_fingerprint`, `MisoraApp._sync_continuous_box_from_widget` (+4 more)
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._save_document_entry`
- **MisoraApp._save_active_document_state** (function, L13997–L14035)
  - Signature: `def _save_active_document_state(self) -> None:`
  - Calls: `MisoraApp._norm_meta_path_key`, `_get_box_uid`
  - Called by: `MisoraApp.on_replace_all`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
- **MisoraApp._find_open_doc_key** (function, L14037–L14052)
  - Signature: `def _find_open_doc_key(self, path: Union[str, Path]) -> Optional[Path]:`
  - Calls: `Path`, `Path.resolve`, `hasattr`, `isinstance`, `os.path.normcase`, `self.open_documents.keys`, `str`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_card_paste_caret`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._save_document_entry`, `MisoraApp.close_file`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste` (+5 more)

## Nearby declarations
- Previous: `MisoraApp._snapshot_and_remap_doc_metadata` (L13386–L13494)
- Next: `MisoraApp._save_document_entry` (L14054–L14185)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 13472–13495
```text
        new_modified_uids: Set[int] = set()

        for i, new_box in enumerate(new_boxes):
            new_uid = _get_box_uid(new_box)
            if new_uid is None:
                continue
            old_box = old_boxes[i]
            old_uid = _get_box_uid(old_box)
            if old_uid is not None and old_uid in old_locked_uids:
                new_locked_uids.add(new_uid)
            if old_uid is not None and old_uid in old_modified_uids:
                new_modified_uids.add(new_uid)
            if old_uid is not None and old_uid in old_jp_by_uid:
                new_jp_by_uid[new_uid] = old_jp_by_uid[old_uid]
            else:
                new_jp_by_uid[new_uid] = new_box.clean_text

        if stable_locks:
            verified_uids, unresolved = restore_stable_locks(new_doc, stable_locks, new_jp_by_uid)
            if unresolved or verified_uids != new_locked_uids:
                return False, set(), {}, set(), "stable lock verification failed"

        return True, new_locked_uids, new_jp_by_uid, new_modified_uids, ""

```

### After — source lines 14054–14077
```text
    def _save_document_entry(self, path: Union[str, Path]) -> bool:
        """Save an open document entry to disk without switching active UI context (S06 / BUG-12)."""
        cur_p = Path(path).resolve()
        if cur_p == (Path(self.current_file_path).resolve() if self.current_file_path else None):
            return self.on_save()

        matched_k = self._find_open_doc_key(cur_p)
        if matched_k is None or matched_k not in self.open_documents:
            self.logger.warning("File I/O", f"Cannot save non-open document: {cur_p}")
            return False

        entry = self.open_documents[matched_k]
        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
            cur_p, entry, is_active=False
        )
        if not proceed_save:
            return False

        bypass_dec18 = bool(restore_stale_on_fail)
        expected_bundle_sha256: Optional[str] = None
        if entry.get("is_bundle", False) and not bypass_dec18:
            proceed_dec18, expected_bundle_sha256 = self._check_external_bundle_conflict_before_save(
                cur_p, entry, is_active=False
            )
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
