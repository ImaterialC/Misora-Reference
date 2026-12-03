# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `32` — lines `15138:1` to `15610:20`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `control_statement`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5993` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_replace_next`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_replace_next** (function, L15138–L15253)
  - Signature: `def on_replace_next(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`
- **MisoraApp.on_replace_all** (function, L15255–L15886)
  - Signature: `def on_replace_all(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._box_structural_signature`, `MisoraApp._dirty_state_changed`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._mark_document_dirty`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._replace_box_preserving_segments`, `MisoraApp._resync_box_indices_from_uids` (+9 more)

## Nearby declarations
- Previous: `MisoraApp._confirm_closed_files_for_op` (L15098–L15136)
- Next: `MisoraApp._restore_failed_undo_op` (L15891–L15907)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 15114–15137
```text
            return True

        action = "Undo" if is_undo else "Redo"
        file_lines = []
        for p in all_paths:
            status = " (closed - will touch disk)" if p in closed_paths else " (open tab)"
            file_lines.append(f"  • {p.name}{status}")

        msg = (
            f"{action} across multiple files:\n\n"
            f"Operation: {getattr(op, 'label', 'Bulk Operation')}\n\n"
            f"The following {len(all_paths)} file(s) will be modified on disk,\n"
            f"including {len(closed_paths)} file(s) not currently open:\n\n"
            + "\n".join(file_lines)
            + f"\n\nProceed with {action} across these files?"
        )
        ans = messagebox.askyesno(
            f"Confirm Multi-File {action}",
            msg,
            default=messagebox.NO,
            icon=messagebox.WARNING,
        )
        return bool(ans)

```

### After — source lines 15611–15634
```text
            confirm_msg += "\n\nProceed with replacement?"
            ans = messagebox.askyesno(
                "Confirm Multi-File Replace All",
                confirm_msg,
                default=messagebox.NO,
                icon=messagebox.WARNING
            )
            if not ans:
                return

            replaced_files_count = 0
            per_file_deltas: List[Any] = []
            replace_errors: List[Tuple[str, str]] = []
            refresh_errors: List[Tuple[str, str]] = []
            cross_segment_skipped_count = 0
            pre_replace_snapshots: Dict[Path, Dict[str, Any]] = {}
            dirty_open_set = set(dirty_open)

            for fpath in matching_files:
                try:
                    if fpath.suffix.lower() in (".unity3d", ".asset"):
                        bundle_env = None
                        try:
                            doc, bundle_env, obj, _ = load_bundle_story(fpath)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
