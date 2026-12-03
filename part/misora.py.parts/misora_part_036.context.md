# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `36` — lines `17094:1` to `17563:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7207` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_open_project`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_open_project** (function, L17094–L17103)
  - Signature: `def on_open_project(self) -> None:`
  - Calls: `MisoraApp.open_project`
- **MisoraApp.open_project** (function, L17105–L17241)
  - Signature: `def open_project(self, workspace_path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._save_active_document_state`, `MisoraApp._save_document_entry`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_scope_widgets`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views` (+2 more)
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_project`
- **MisoraApp._on_results_right_click** (function, L17246–L17262)
  - Signature: `def _on_results_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
- **MisoraApp._on_opened_files_right_click** (function, L17264–L17271)
  - Signature: `def _on_opened_files_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
- **MisoraApp._show_file_context_menu** (function, L17273–L17325)
  - Signature: `def _show_file_context_menu(self, event: tk.Event, target_path: Path) -> None:`
  - Calls: `Path`, `Path.exists`, `best_contrast_fg`, `bool`, `doc_info.get`, `isinstance`, `menu.add_cascade`, `menu.add_command`, `menu.add_separator`, `menu.grab_release`, `menu.tk_popup`, `open_with.add_command` (+4 more)
  - Called by: `MisoraApp._on_opened_files_right_click`, `MisoraApp._on_results_right_click`
- **MisoraApp._open_containing_folder** (function, L17327–L17335)
  - Signature: `def _open_containing_folder(self, target_path: Path) -> None:`
  - Calls: `self.logger.error`, `str`, `subprocess.Popen`, `target_path.exists`
- **MisoraApp._launch_editor_on_file** (function, L17337–L17351)
  - Signature: `def _launch_editor_on_file(self, exe: str, target_path: Path) -> None:`
  - Calls: `messagebox.askokcancel`, `messagebox.showerror`, `self.logger.exception`, `self.logger.info`, `str`, `subprocess.Popen`
  - Called by: `MisoraApp._choose_app_and_open`
- **MisoraApp._choose_app_and_open** (function, L17353–L17357)
  - Signature: `def _choose_app_and_open(self, target_path: Path) -> None:`
  - Calls: `MisoraApp._launch_editor_on_file`
- **MisoraApp._copy_to_clipboard** (function, L17359–L17362)
  - Signature: `def _copy_to_clipboard(self, text: str) -> None:`
  - Calls: `self.clipboard_append`, `self.clipboard_clear`, `self.lbl_status.config`
- **MisoraApp._sync_external_editor_menu** (function, L17364–L17372)
  - Signature: `def _sync_external_editor_menu(self) -> None:`
  - Calls: `hasattr`, `self._ext_editor_menu.add_command`, `self._ext_editor_menu.add_separator`, `self._ext_editor_menu.delete`
  - Called by: `MisoraApp._build_menu`
- **MisoraApp.on_set_external_editor** (function, L17374–L17383)
  - Signature: `def on_set_external_editor(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
- **MisoraApp.on_clear_external_editor** (function, L17385–L17388)
  - Signature: `def on_clear_external_editor(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
- **MisoraApp.on_launch_datamine** (function, L17393–L17461)
  - Signature: `def on_launch_datamine(self) -> None:`
  - Calls: `MisoraApp.on_select_datamine_exe`, `_ReplaceRowProxy.pack`
- **MisoraApp.on_launch_datamine._cancel** (function, L17424–L17427)
  - Signature: `def _cancel(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp.on_launch_datamine._ok** (function, L17429–L17435)
  - Signature: `def _ok() -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`, `skip_var.get`
- **MisoraApp.on_select_datamine_exe** (function, L17463–L17477)
  - Signature: `def on_select_datamine_exe(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - Called by: `MisoraApp.on_launch_datamine`
- **MisoraApp.on_open_datamine_folder** (function, L17479–L17483)
  - Signature: `def on_open_datamine_folder(self) -> None:`
  - Calls: `Path`, `Path.exists`, `messagebox.showinfo`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_backups_folder** (function, L17488–L17490)
  - Signature: `def on_open_backups_folder(self) -> None:`
  - Calls: `MisoraApp._get_backup_dir`
- **MisoraApp.on_open_project_folder** (function, L17492–L17503)
  - Signature: `def on_open_project_folder(self) -> None:`
  - Calls: `MisoraApp.on_open_paths_dialog`
  - Called by: `MisoraApp.on_open_bepinex_folder`
- **MisoraApp.on_open_bepinex_folder** (function, L17505–L17507)
  - Signature: `def on_open_bepinex_folder(self) -> None:`
  - Calls: `MisoraApp.on_open_project_folder`
- **MisoraApp.on_open_program_folder** (function, L17509–L17510)
  - Signature: `def on_open_program_folder(self) -> None:`
  - Calls: `str`, `subprocess.Popen`
- **MisoraApp.on_open_xuat_text_folder** (function, L17512–L17540)
  - Signature: `def on_open_xuat_text_folder(self) -> None:`
  - Calls: `Path`, `cand.is_dir`, `getattr`, `is_dir`, `messagebox.showinfo`, `p.exists`, `proj_path.name.lower`, `r.is_dir`, `r.name.lower`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_redirected_resources_folder** (function, L17542–L17562)
  - Signature: `def on_open_redirected_resources_folder(self) -> None:`
  - Calls: `Path`, `cand.is_dir`, `getattr`, `messagebox.showinfo`, `p.exists`, `str`, `subprocess.Popen`

## Nearby declarations
- Previous: `MisoraApp.save_project` (L17035–L17092)
- Next: `MisoraApp.on_open_selected_search_folder` (L17564–L17569)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 17070–17093
```text
            active_box_idx=int(getattr(self, "current_box_idx", 0)),
            is_box0_active=bool(getattr(self, "is_box0_active", False)),
            view_mode=view_mode,
            search_scope=search_scope,
        )
        try:
            save_workspace(ws_path, session)
        except Exception as exc:
            self.logger.exception(f"Failed to save project '{ws_path.name}':", exc)
            messagebox.showerror("Save Project Error", f"Could not save project '{ws_path.name}':\n{exc}", parent=self)
            return False

        self._current_project_path = ws_path
        self.lbl_status.config(
            text=(
                f"Saved project '{ws_path.name}' ({len(file_entries)} file(s)) — "
                "story edits are not yet written to bundle/XUAT (Ctrl+Shift+S to save file)."
            )
        )
        self.show_toast(
            "Project (.misora) saved — story edits are not yet written to bundle/XUAT (use Ctrl+Shift+S to save file)."
        )
        return True

```

### After — source lines 17564–17587
```text
    def on_open_selected_search_folder(self) -> None:
        """Open the currently selected search folder in Windows Explorer."""
        if getattr(self, "selected_search_folder", None) and Path(self.selected_search_folder).is_dir():
            subprocess.Popen(["explorer.exe", str(self.selected_search_folder)])
        else:
            messagebox.showinfo("Search Folder", "No search folder is currently set. Choose one using the [...] button in the search bar or drag & drop a folder.")

    def on_open_paths_dialog(self) -> None:
        """Dialog to configure Backup Folder, Project/Mod Folder, Datamine Tool, External Editors, Config, and Debug Log."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Configure Paths, Backups & Folders")
        dlg.geometry("660x540")
        dlg.minsize(600, 480)
        dlg.transient(self)
        dlg.grab_set()
        dlg.configure(bg=t["bg_panel"])

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        # 1. Pack bottom button bar FIRST so it stays anchored and visible
        btn_bar = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=12)
        btn_bar.pack(side="bottom", fill="x")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
