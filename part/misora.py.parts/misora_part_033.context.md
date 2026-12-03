# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `33` — lines `15611:1` to `16080:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `control_statement` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5771` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_replace_all`
- `MisoraApp.on_replace_all:else@L15283`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_replace_all** (function, L15255–L15886)
  - Signature: `def on_replace_all(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._box_structural_signature`, `MisoraApp._dirty_state_changed`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._mark_document_dirty`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._replace_box_preserving_segments`, `MisoraApp._resync_box_indices_from_uids` (+9 more)
- **MisoraApp._restore_failed_undo_op** (function, L15891–L15907)
  - Signature: `def _restore_failed_undo_op(self, cur_fp: Optional[str], op: Any, was_undo: bool) -> None:`
  - Calls: `getattr`, `hasattr`, `journal._get_state`, `state.redo_stack.append`, `state.redo_stack.pop`, `state.undo_stack.append`, `state.undo_stack.pop`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
- **MisoraApp.on_undo** (function, L15909–L15967)
  - Signature: `def on_undo(self) -> None:`
  - Calls: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._dirty_state_changed`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._restore_failed_undo_op`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._shortcut_undo`
- **MisoraApp.on_redo** (function, L15969–L16027)
  - Signature: `def on_redo(self) -> None:`
  - Calls: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._dirty_state_changed`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._restore_failed_undo_op`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._shortcut_redo`
- **MisoraApp._restore_bundle_atomic** (function, L16029–L16058)
  - Signature: `@staticmethod def _restore_bundle_atomic(src_bak_path: Union[str, Path], dst_path: Path) -> None:`
  - Calls: `FileNotFoundError`, `Path`, `dst_path.parent.mkdir`, `dst_path.with_name`, `os.getpid`, `os.replace`, `range`, `shutil.copy2`, `src_p.is_file`, `time.sleep`, `time.time_ns`, `tmp_path.exists` (+1 more)
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._ensure_delta_target_active** (function, L16060–L16079)
  - Signature: `def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp.open_file`, `MisoraApp.set_status`
  - Called by: `MisoraApp._apply_delta`

## Nearby declarations
- Previous: `MisoraApp.on_replace_next` (L15138–L15253)
- Next: `MisoraApp._sync_open_bundle_after_disk_restore` (L16081–L16163)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 15587–15610
```text
                    f"The following {len(dirty_open)} open document(s) have unsaved changes that would be overwritten by Replace All:\n\n"
                    f"{dirty_list}\n\n"
                    f"Proceed and overwrite these unsaved changes?",
                    default=messagebox.NO,
                    icon=messagebox.WARNING,
                )
                if not ans:
                    self.lbl_status.config(text="Replace All cancelled: open documents have unsaved changes.")
                    return

            confirm_msg = (
                f"Replace All across multiple files:\n\n"
                f"Search query: '{find_text}'\n"
                f"Replacement:  '{replace_text}'\n\n"
                f"Found ~{total_matches} match(es) across {len(matching_files)} file(s)."
            )
            if scan_errors:
                err_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in scan_errors[:5])
                if len(scan_errors) > 5:
                    err_lines += f"\n  ... and {len(scan_errors) - 5} more (see log)"
                confirm_msg += (
                    f"\n\nWarning: {len(scan_errors)} file(s) failed scan/verification and will be skipped:\n"
                    f"{err_lines}"
                )
```

### After — source lines 16081–16104
```text
    def _sync_open_bundle_after_disk_restore(
        self, open_k: Path, fp: Path, active_k: Optional[Path]
    ) -> Tuple[bool, bool]:
        """Reload open bundle entry after disk restore; set stale_disk_diverged on failure (MAP-012/013, DEC-21)."""
        entry = self.open_documents[open_k]
        try:
            b_doc, b_env, b_obj, _ = load_bundle_story(fp)
            new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, fp)
            old_doc = entry.get("doc")
            old_env = entry.get("env")
            old_jp_map = entry.get("original_jp_by_uid", {})
            old_jp_uids = old_jp_map.keys() if isinstance(old_jp_map, dict) else ()
            old_locked = set(entry.get("locked_box_uids", set()) or ())
            if old_doc is not None and hasattr(self, "_snapshot_and_remap_doc_metadata"):
                old_boxes = getattr(old_doc, "boxes", None) or []
                new_boxes = getattr(b_doc, "boxes", None) or []
                allow_mismatch = (not old_locked) and (len(old_boxes) != len(new_boxes))
                remap_ok, new_locked_uids, new_jp_by_uid, _, remap_err = self._snapshot_and_remap_doc_metadata(
                    old_doc,
                    entry,
                    b_doc,
                    expected_doc=b_doc,
                    allow_unlocked_mismatch=allow_mismatch,
                )
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
