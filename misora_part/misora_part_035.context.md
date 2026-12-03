# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `35` — lines `16595:1` to `17093:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6849` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._sync_edit_menu_states`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._sync_edit_menu_states** (function, L16595–L16608)
  - Signature: `def _sync_edit_menu_states(self) -> None:`
  - Calls: `hasattr`, `self.edit_menu.entryconfigure`, `self.undo_journal.can_redo`, `self.undo_journal.can_undo`, `self.undo_journal.redo_label`, `self.undo_journal.undo_label`, `str`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._dirty_state_changed`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.on_redo`, `MisoraApp.on_undo`, `MisoraApp.open_file`, `MisoraApp.open_project`
- **MisoraApp._switch_dock_tab** (function, L16613–L16630)
  - Signature: `def _switch_dock_tab(self, tab_name: str) -> None:`
  - Calls: `MisoraApp._refresh_opened_files_list`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp.on_start_search`
- **MisoraApp._set_left_panel_visible** (function, L16632–L16670)
  - Signature: `def _set_left_panel_visible(self, visible: bool) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._on_toggle_left_panel`, `MisoraApp._toggle_dock_collapse`
- **MisoraApp._on_toggle_left_panel** (function, L16672–L16675)
  - Signature: `def _on_toggle_left_panel(self) -> None:`
  - Calls: `MisoraApp._set_left_panel_visible`
- **MisoraApp._toggle_dock_collapse** (function, L16677–L16680)
  - Signature: `def _toggle_dock_collapse(self) -> None:`
  - Calls: `MisoraApp._set_left_panel_visible`
- **MisoraApp._refresh_opened_files_list** (function, L16682–L16712)
  - Signature: `def _refresh_opened_files_list(self) -> None:`
  - Calls: `bool`, `enumerate`, `hasattr`, `info.get`, `len`, `self.lbl_files_title.config`, `self.open_documents.items`, `self.txt_opened_files.config`, `self.txt_opened_files.delete`, `self.txt_opened_files.insert`
  - Called by: `MisoraApp._dirty_state_changed`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_document_entry`, `MisoraApp._switch_dock_tab`, `MisoraApp.close_file`, `MisoraApp.open_project`
- **MisoraApp._on_opened_files_click** (function, L16714–L16729)
  - Signature: `def _on_opened_files_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp.close_file`, `MisoraApp.open_file`
- **MisoraApp._prune_document_caches** (function, L16731–L16818)
  - Signature: `def _prune_document_caches( self, file_path: Optional[Union[str, Path]], doc: Optional[Any], extra_uids: Optional[Iterable[Any]] = None, ) -> None:`
  - Calls: `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches._matches_ctx`, `_get_box_uid`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.close_file`, `MisoraApp.on_replace_all`, `MisoraApp.open_file`
- **MisoraApp._prune_document_caches._matches_ctx** (function, L16775–L16782)
  - Signature: `def _matches_ctx(k: Any) -> bool:`
  - Calls: `isinstance`, `len`
  - Called by: `MisoraApp._prune_document_caches`
- **MisoraApp._reset_editor_to_empty_state** (function, L16820–L16857)
  - Signature: `def _reset_editor_to_empty_state(self) -> None:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._clear_card_registry`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._reset_speaker_pin`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._update_views`
  - Called by: `MisoraApp.close_file`
- **MisoraApp.close_file** (function, L16859–L16941)
  - Signature: `def close_file(self, file_path: Path) -> bool:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._save_document_entry`, `MisoraApp.open_file`
  - Called by: `MisoraApp._on_opened_files_click`, `MisoraApp.close_all_files`, `MisoraApp.close_all_unmodified`, `MisoraApp.close_others`
- **MisoraApp.close_others** (function, L16943–L16949)
  - Signature: `def close_others(self, keep_path: Path) -> None:`
  - Calls: `MisoraApp.close_file`
- **MisoraApp.close_all_unmodified** (function, L16951–L16960)
  - Signature: `def close_all_unmodified(self) -> None:`
  - Calls: `MisoraApp.close_file`
- **MisoraApp.close_all_files** (function, L16962–L16966)
  - Signature: `def close_all_files(self) -> None:`
  - Calls: `MisoraApp.close_file`
- **MisoraApp._close_all_documents_without_prompt** (function, L16968–L17010)
  - Signature: `def _close_all_documents_without_prompt(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._clear_card_registry`, `MisoraApp._prune_document_caches`
  - Called by: `MisoraApp.open_project`
- **MisoraApp.on_save_project** (function, L17012–L17033)
  - Signature: `def on_save_project(self, save_as: bool = False) -> bool:`
  - Calls: `MisoraApp.save_project`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp.save_project** (function, L17035–L17092)
  - Signature: `def save_project(self, workspace_path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_active_widget`, `MisoraApp._save_active_document_state`, `MisoraApp.show_toast`, `get_document_stable_locks`
  - Called by: `MisoraApp.on_save_project`

## Nearby declarations
- Previous: `MisoraApp._apply_delta` (L16242–L16593)
- Next: `MisoraApp.on_open_project` (L17094–L17103)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 16571–16594
```text
                        self.set_status("Undo/Redo rollback incomplete — see error details.", is_error=True)
                    messagebox.showerror("Undo/Redo Error", err_text)
                else:
                    messagebox.showerror(
                        "Undo/Redo Error",
                        f"Failed applying bulk file changes:\n{ex}\n\nOperation was safely rolled back."
                    )
                raise

            if active_updated and refresh_ui:
                self._update_views()
                self._dirty_state_changed()
                if hasattr(self, "_sync_edit_menu_states"):
                    self._sync_edit_menu_states()

        if prev_caret:
            try:
                target_w = self._get_active_text_widget()
                if target_w and target_w.winfo_exists():
                    target_w.mark_set(tk.INSERT, prev_caret)
            except Exception:
                pass
        return True

```

### After — source lines 17094–17117
```text
    def on_open_project(self) -> None:
        """Prompt for a .misora file and open the workspace session."""
        init_dir = str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) and self.last_opened_dir.exists() else None
        target = filedialog.askopenfilename(
            initialdir=init_dir,
            title="Open Misora Project",
            filetypes=[("Misora Project", f"*{MISORA_WORKSPACE_EXT}"), ("All Files", "*.*")],
        )
        if target:
            self.open_project(Path(target))

    def open_project(self, workspace_path: Union[str, Path]) -> bool:
        """Open a .misora v1 workspace session with U-B18 diff dialog and stable lock matching."""
        ws_path = Path(workspace_path).resolve()
        ws_dir = ws_path.parent
        try:
            session = load_workspace(ws_path)
        except (WorkspaceError, UnicodeDecodeError, OSError) as exc:
            self.logger.error("Workspace", f"Failed to load '{ws_path}': {exc}")
            messagebox.showerror("Open Project Error", f"Could not open project '{ws_path.name}':\n{exc}", parent=self)
            return False

        resolved_entries: List[Tuple[WorkspaceFileEntry, Optional[Path]]] = []
        missing_labels: List[str] = []
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
