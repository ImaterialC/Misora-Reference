# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `34` — lines `16081:1` to `16594:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7394` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._sync_open_bundle_after_disk_restore`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._sync_open_bundle_after_disk_restore** (function, L16081–L16163)
  - Signature: `def _sync_open_bundle_after_disk_restore( self, open_k: Path, fp: Path, active_k: Optional[Path] ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._sync_open_text_after_disk_restore** (function, L16165–L16240)
  - Signature: `def _sync_open_text_after_disk_restore( self, open_k: Path, fp: Path, text_to_set: str, active_k: Optional[Path] ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.set_status`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._apply_delta** (function, L16242–L16593)
  - Signature: `def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_active_text_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._restore_bundle_atomic`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore` (+4 more)
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`

## Nearby declarations
- Previous: `MisoraApp._ensure_delta_target_active` (L16060–L16079)
- Next: `MisoraApp._sync_edit_menu_states` (L16595–L16608)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 16057–16080
```text
                        pass
                raise

    def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:
        """Ensure target_file is canonically active before applying a delta (MAP-014/032)."""
        if not target_file:
            return True
        target_norm = self._norm_meta_path_key(target_file)
        cur_path = getattr(self, "current_file_path", None)
        cur_norm = self._norm_meta_path_key(cur_path) if cur_path else ""
        if target_norm == cur_norm:
            return True
        opened = self.open_file(target_file)
        new_cur = getattr(self, "current_file_path", None)
        new_norm = self._norm_meta_path_key(new_cur) if new_cur else ""
        if opened is False or new_norm != target_norm:
            msg = f"Undo/Redo aborted: could not activate '{target_file.name}'"
            if getattr(self, "logger", None):
                self.logger.warning("Undo", f"{msg} (opened={opened!r}, active={new_cur!r})")
            if hasattr(self, "set_status"):
                self.set_status(msg, is_error=True)
            return False
        return True

```

### After — source lines 16595–16618
```text
    def _sync_edit_menu_states(self) -> None:
        """Dynamically update Undo/Redo labels and states in Edit menu."""
        if not hasattr(self, "edit_menu"):
            return
        try:
            cur_fp = str(self.current_file_path) if self.current_file_path else None
            can_u = self.undo_journal.can_undo(cur_fp)
            u_lbl = self.undo_journal.undo_label(cur_fp)
            self.edit_menu.entryconfigure(0, label=f"Undo {u_lbl}" if u_lbl else "Undo", state="normal" if can_u else "disabled")
            can_r = self.undo_journal.can_redo(cur_fp)
            r_lbl = self.undo_journal.redo_label(cur_fp)
            self.edit_menu.entryconfigure(1, label=f"Redo {r_lbl}" if r_lbl else "Redo", state="normal" if can_r else "disabled")
        except Exception:
            pass

    # -------------------------------------------------------------------------
    # Left Dock Tabs & Opened Files Cache Actions (#3B)
    # -------------------------------------------------------------------------
    def _switch_dock_tab(self, tab_name: str) -> None:
        """Switch left dock between Search Results and Opened Files."""
        self._left_dock_tab = tab_name
        t = self.theme
        active_fg = best_contrast_fg(t["misora_pink"])
        normal_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
