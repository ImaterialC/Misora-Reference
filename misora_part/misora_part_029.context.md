# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `29` — lines `15947:1` to `16572:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `8747` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_redo`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_redo** (function, L15947–L16005)
  - Signature: `def on_redo(self) -> None:`
  - Calls: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._confirm_closed_files_for_op`, `MisoraApp._dirty_state_changed`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._restore_failed_undo_op`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._shortcut_redo`
- **MisoraApp._restore_bundle_atomic** (function, L16007–L16036)
  - Signature: `@staticmethod def _restore_bundle_atomic(src_bak_path: Union[str, Path], dst_path: Path) -> None:`
  - Calls: `FileNotFoundError`, `Path`, `dst_path.parent.mkdir`, `dst_path.with_name`, `os.getpid`, `os.replace`, `range`, `shutil.copy2`, `src_p.is_file`, `time.sleep`, `time.time_ns`, `tmp_path.exists` (+1 more)
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._ensure_delta_target_active** (function, L16038–L16057)
  - Signature: `def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp.open_file`, `MisoraApp.set_status`
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._sync_open_bundle_after_disk_restore** (function, L16059–L16141)
  - Signature: `def _sync_open_bundle_after_disk_restore( self, open_k: Path, fp: Path, active_k: Optional[Path] ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._sync_open_text_after_disk_restore** (function, L16143–L16218)
  - Signature: `def _sync_open_text_after_disk_restore( self, open_k: Path, fp: Path, text_to_set: str, active_k: Optional[Path] ) -> Tuple[bool, bool]:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.set_status`, `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`
- **MisoraApp._apply_delta** (function, L16220–L16571)
  - Signature: `def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._find_open_doc_key`, `MisoraApp._get_active_text_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._restore_bundle_atomic`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore` (+4 more)
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`

## Nearby declarations
- Previous: `MisoraApp.on_undo` (L15887–L15945)
- Next: `MisoraApp._sync_edit_menu_states` (L16573–L16586)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 15923–15946
```text
                    return
                applied_count += 1
        except Exception as exc:
            self._restore_failed_undo_op(cur_fp, op, was_undo=True)
            self._update_views()
            self._sync_clean_view_to_current_box()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            msg = f"Undo failed ({op.label}): {exc}"
            if hasattr(self, "set_status"):
                self.set_status(msg, is_error=True)
            elif getattr(self, "lbl_status", None) is not None:
                self.lbl_status.config(text=msg)
            if getattr(self, "logger", None):
                self.logger.error("Edit", msg)
            return
        self._update_views()
        self._sync_clean_view_to_current_box()
        self._evaluate_checkpoints_for_op(op)
        self._dirty_state_changed()
        self._sync_edit_menu_states()
        self.lbl_status.config(text=f"Undid: {op.label}")
        self.logger.info("Edit", f"Undid operation: {op.label}")

```

### After — source lines 16573–16596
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
