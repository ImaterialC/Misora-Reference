# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `28` — lines `15233:1` to `15946:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `8958` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_replace_all`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_replace_all** (function, L15233–L15864)
  - Signature: `def on_replace_all(self) -> None:`
  - Calls: `MisoraApp._apply_compiled_replacement`, `MisoraApp._box_structural_signature`, `MisoraApp._dirty_state_changed`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_backup_dir`, `MisoraApp._mark_document_dirty`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._replace_box_preserving_segments`, `MisoraApp._resync_box_indices_from_uids` (+9 more)
- **MisoraApp._restore_failed_undo_op** (function, L15869–L15885)
  - Signature: `def _restore_failed_undo_op(self, cur_fp: Optional[str], op: Any, was_undo: bool) -> None:`
  - Calls: `getattr`, `hasattr`, `journal._get_state`, `state.redo_stack.append`, `state.redo_stack.pop`, `state.undo_stack.append`, `state.undo_stack.pop`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
- **MisoraApp.on_undo** (function, L15887–L15945)
  - Signature: `def on_undo(self) -> None:`
  - Calls: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._dirty_state_changed`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._restore_failed_undo_op`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._shortcut_undo`

## Nearby declarations
- Previous: `MisoraApp.on_replace_next` (L15116–L15231)
- Next: `MisoraApp.on_redo` (L15947–L16005)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 15209–15232
```text
            matches = matcher(cur_tx)
            if matches:
                new_tx, _ = self._apply_compiled_replacement(
                    cur_tx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=1
                )
                self.undo_journal.record(
                    PlainTextDelta(
                        file_path=str(self.current_file_path),
                        old_content=cur_tx,
                        new_content=new_tx,
                    ),
                    label=f"Replace in {self.current_file_path.name}"
                )
                self._plain_text_content = new_tx
                matched_k = self._find_open_doc_key(self.current_file_path)
                if matched_k and matched_k in self.open_documents:
                    self.open_documents[matched_k]["plain_text"] = new_tx
                self._mark_document_dirty(self.current_file_path)
                self._dirty_state_changed()
                self._update_views()
                self.lbl_status.config(text=f"Replaced 1 occurrence in {self.current_file_path.name}")
            else:
                messagebox.showinfo("Replace", f"'{find_text}' not found in current file.")

```

### After — source lines 15947–15970
```text
    def on_redo(self) -> None:
        """Redo the most recent undone operation from MasterUndoJournal (Rule 13, Part B.6)."""
        self._flush_quick_edit_session()
        self._commit_widget_edit()
        cur_fp = str(self.current_file_path) if self.current_file_path else None

        # Inspect next redo op before popping to avoid corrupting undo/redo stack on cancellation (BUG-24)
        with self.undo_journal._lock:
            state = self.undo_journal._get_state(cur_fp)
            next_op = state.redo_stack[-1] if state.redo_stack else None

        if next_op and not self._confirm_closed_files_for_op(next_op, is_undo=False):
            self.lbl_status.config(text="Redo cancelled.")
            return

        op = self.undo_journal.pop_redo(cur_fp)
        if not op:
            self.lbl_status.config(text="Nothing to redo.")
            return
        applied_count = 0
        try:
            for delta in op.deltas:
                if self._apply_delta(delta, reverse=False, refresh_ui=False) is False:
                    if applied_count == 0:
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
