# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `28` — lines `13185:1` to `13703:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6596` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._build_xuat_batch_targets`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._build_xuat_batch_targets** (function, L13185–L13258)
  - Signature: `def _build_xuat_batch_targets( self, doc: Any, boxes_or_indices: Iterable[Any], orig_jp_map: Dict[int, str], ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._sync_modified_boxes_to_xuat`
- **MisoraApp._clearable_xuat_sets** (function, L13260–L13280)
  - Signature: `@staticmethod def _clearable_xuat_sets(result: BatchSyncResult, meta: Dict[str, Any], extra_uids: Optional[Set[int]] = None) -> Tuple[Set[int], Set[int], Set[str]]:`
  - Calls: `clearable_indices.update`, `get`, `items`, `set`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._sync_modified_boxes_to_xuat** (function, L13282–L13370)
  - Signature: `def _sync_modified_boxes_to_xuat( self, doc: Any, boxes_or_indices: Iterable[Any], orig_jp_map: Dict[int, str], backup_dir: Optional[Path] = None, ) -> Tuple[BatchSyncResult, Dict[str, Any]]:`
  - Calls: `MisoraApp._build_xuat_batch_targets`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp._sync_modified_boxes_to_xuat._prompt_c1_batch** (function, L13307–L13330)
  - Signature: `def _prompt_c1_batch(conflicts: List[BatchConflictItem]) -> bool:`
  - Calls: `bool`, `join`, `len`, `messagebox.askyesno`, `preview_lines.append`
- **MisoraApp._box_structural_signature** (function, L13375–L13391)
  - Signature: `@staticmethod def _box_structural_signature( box: Any, text_override: Optional[str] = None, ) -> Tuple[str, str, int, str, Tuple[int, ...]]:`
  - Calls: `getattr`, `int`, `len`, `str`, `tuple`
  - Called by: `MisoraApp._build_doc_structural_signatures`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.on_replace_all`
- **MisoraApp._build_doc_structural_signatures** (function, L13393–L13406)
  - Signature: `@classmethod def _build_doc_structural_signatures( cls, doc: Any, text_overrides: Optional[Dict[int, str]] = None, ) -> List[Tuple[str, str, int, str, Tuple[int, ...]]]:`
  - Calls: `MisoraApp._box_structural_signature`
  - Called by: `MisoraApp._snapshot_and_remap_doc_metadata`
- **MisoraApp._snapshot_and_remap_doc_metadata** (function, L13408–L13516)
  - Signature: `def _snapshot_and_remap_doc_metadata( self, old_doc: Any, old_entry: Optional[Dict[str, Any]], new_doc: Any, expected_doc: Optional[Any] = None, allow_unlocked_mismatch: bool = False, ) -> Tuple[bool, Set[int], Dict[i...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._build_doc_structural_signatures`, `_get_box_uid`, `get_document_stable_locks`, `restore_stable_locks`
  - Called by: `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_replace_all`
- **MisoraApp._reload_diverged_entry_from_disk** (function, L13518–L13636)
  - Signature: `def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._refresh_opened_files_list`, `_get_box_uid`
  - Called by: `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._prompt_external_bundle_conflict`
- **MisoraApp._prompt_external_bundle_conflict** (function, L13638–L13702)
  - Signature: `def _prompt_external_bundle_conflict( self, file_path: Path, entry: Optional[Dict[str, Any]], is_active: bool, is_missing: bool = False, ) -> bool:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp.open_file`
  - Called by: `MisoraApp._check_external_bundle_conflict_before_save`, `MisoraApp._save_document_entry`, `MisoraApp.on_save`

## Nearby declarations
- Previous: `MisoraApp.on_insert_playername` (L13182–L13183)
- Next: `MisoraApp._check_external_bundle_conflict_before_save` (L13704–L13763)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 13161–13184
```text
            x0_cont = 33
            try:
                vis_cards = getattr(self, "_as_visible_cards", {})
                first_txt = next(
                    (c.txt_body for c in vis_cards.values() if c and c.winfo_exists() and c.txt_body.winfo_ismapped()),
                    None,
                )
                if first_txt is not None and self.ruler_cont.winfo_ismapped():
                    x0_cont = (
                        (first_txt.winfo_rootx() - self.ruler_cont.winfo_rootx())
                        + int(first_txt.cget("bd") or 1)
                        + int(first_txt.cget("padx") or 8)
                    )
            except Exception:
                pass
            self._draw_single_pixel_ruler(self.ruler_cont, max(0, x0_cont))

    def on_revert_box(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    def on_insert_playername(self) -> None:
        self.apply_ngui_wrapper("{playername}", "")

```

### After — source lines 13704–13727
```text
    def _check_external_bundle_conflict_before_save(
        self,
        file_path: Path,
        entry: Optional[Dict[str, Any]],
        is_active: bool,
    ) -> Tuple[bool, Optional[str]]:
        """Run Layer 1 DEC-18 external modification preflight for .unity3d bundles.

        Returns (proceed_with_save, expected_source_sha256).
        """
        stored = entry.get("source_fingerprint") if isinstance(entry, dict) else None
        if not isinstance(stored, FileFingerprint):
            return True, None

        try:
            st = file_path.stat()
        except FileNotFoundError:
            overwrite = self._prompt_external_bundle_conflict(
                file_path, entry, is_active=is_active, is_missing=True
            )
            return (True, None) if overwrite else (False, None)
        except OSError as exc:
            if getattr(self, "logger", None):
                self.logger.error("File I/O", f"Failed inspecting bundle '{file_path}': {exc}")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
