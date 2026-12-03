# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `31` — lines `17083:1` to `17548:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7201` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.open_project`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.open_project** (function, L17083–L17219)
  - Signature: `def open_project(self, workspace_path: Union[str, Path]) -> bool:`
  - Calls: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._save_active_document_state`, `MisoraApp._save_document_entry`, `MisoraApp._sync_edit_menu_states`, `MisoraApp._sync_scope_widgets`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views` (+2 more)
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_project`
- **MisoraApp._on_results_right_click** (function, L17224–L17240)
  - Signature: `def _on_results_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
- **MisoraApp._on_opened_files_right_click** (function, L17242–L17249)
  - Signature: `def _on_opened_files_right_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._show_file_context_menu`
- **MisoraApp._show_file_context_menu** (function, L17251–L17303)
  - Signature: `def _show_file_context_menu(self, event: tk.Event, target_path: Path) -> None:`
  - Calls: `Path`, `Path.exists`, `best_contrast_fg`, `bool`, `doc_info.get`, `isinstance`, `menu.add_cascade`, `menu.add_command`, `menu.add_separator`, `menu.grab_release`, `menu.tk_popup`, `open_with.add_command` (+4 more)
  - Called by: `MisoraApp._on_opened_files_right_click`, `MisoraApp._on_results_right_click`
- **MisoraApp._open_containing_folder** (function, L17305–L17313)
  - Signature: `def _open_containing_folder(self, target_path: Path) -> None:`
  - Calls: `self.logger.error`, `str`, `subprocess.Popen`, `target_path.exists`
- **MisoraApp._launch_editor_on_file** (function, L17315–L17329)
  - Signature: `def _launch_editor_on_file(self, exe: str, target_path: Path) -> None:`
  - Calls: `messagebox.askokcancel`, `messagebox.showerror`, `self.logger.exception`, `self.logger.info`, `str`, `subprocess.Popen`
  - Called by: `MisoraApp._choose_app_and_open`
- **MisoraApp._choose_app_and_open** (function, L17331–L17335)
  - Signature: `def _choose_app_and_open(self, target_path: Path) -> None:`
  - Calls: `MisoraApp._launch_editor_on_file`
- **MisoraApp._copy_to_clipboard** (function, L17337–L17340)
  - Signature: `def _copy_to_clipboard(self, text: str) -> None:`
  - Calls: `self.clipboard_append`, `self.clipboard_clear`, `self.lbl_status.config`
- **MisoraApp._sync_external_editor_menu** (function, L17342–L17350)
  - Signature: `def _sync_external_editor_menu(self) -> None:`
  - Calls: `hasattr`, `self._ext_editor_menu.add_command`, `self._ext_editor_menu.add_separator`, `self._ext_editor_menu.delete`
  - Called by: `MisoraApp._build_menu`
- **MisoraApp.on_set_external_editor** (function, L17352–L17361)
  - Signature: `def on_set_external_editor(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
- **MisoraApp.on_clear_external_editor** (function, L17363–L17366)
  - Signature: `def on_clear_external_editor(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
- **MisoraApp.on_launch_datamine** (function, L17371–L17439)
  - Signature: `def on_launch_datamine(self) -> None:`
  - Calls: `MisoraApp.on_select_datamine_exe`, `_ReplaceRowProxy.pack`
- **MisoraApp.on_launch_datamine._cancel** (function, L17402–L17405)
  - Signature: `def _cancel(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp.on_launch_datamine._ok** (function, L17407–L17413)
  - Signature: `def _ok() -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp.on_select_datamine_exe** (function, L17441–L17455)
  - Signature: `def on_select_datamine_exe(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
  - Called by: `MisoraApp.on_launch_datamine`
- **MisoraApp.on_open_datamine_folder** (function, L17457–L17461)
  - Signature: `def on_open_datamine_folder(self) -> None:`
  - Calls: `Path`, `Path.exists`, `messagebox.showinfo`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_backups_folder** (function, L17466–L17468)
  - Signature: `def on_open_backups_folder(self) -> None:`
  - Calls: `MisoraApp._get_backup_dir`
- **MisoraApp.on_open_project_folder** (function, L17470–L17481)
  - Signature: `def on_open_project_folder(self) -> None:`
  - Calls: `MisoraApp.on_open_paths_dialog`
  - Called by: `MisoraApp.on_open_bepinex_folder`
- **MisoraApp.on_open_bepinex_folder** (function, L17483–L17485)
  - Signature: `def on_open_bepinex_folder(self) -> None:`
  - Calls: `MisoraApp.on_open_project_folder`
- **MisoraApp.on_open_program_folder** (function, L17487–L17488)
  - Signature: `def on_open_program_folder(self) -> None:`
  - Calls: `str`, `subprocess.Popen`
- **MisoraApp.on_open_xuat_text_folder** (function, L17490–L17518)
  - Signature: `def on_open_xuat_text_folder(self) -> None:`
  - Calls: `Path`, `cand.is_dir`, `getattr`, `is_dir`, `messagebox.showinfo`, `p.exists`, `proj_path.name.lower`, `r.is_dir`, `r.name.lower`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_redirected_resources_folder** (function, L17520–L17540)
  - Signature: `def on_open_redirected_resources_folder(self) -> None:`
  - Calls: `Path`, `cand.is_dir`, `getattr`, `messagebox.showinfo`, `p.exists`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_selected_search_folder** (function, L17542–L17547)
  - Signature: `def on_open_selected_search_folder(self) -> None:`
  - Calls: `Path`, `Path.is_dir`, `getattr`, `messagebox.showinfo`, `str`, `subprocess.Popen`

## Nearby declarations
- Previous: `MisoraApp.on_open_project` (L17072–L17081)
- Next: `MisoraApp.on_open_paths_dialog` (L17549–L17751)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 17059–17082
```text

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

```

### After — source lines 17549–17572
```text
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

        # 2. Main content frame
        content = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=12)
        content.pack(side="top", fill="both", expand=True)

        def make_row(parent, label_text: str, browse_cmd=None, open_cmd=None, browse_text="Browse..."):
            r = tk.Frame(parent, bg=t["bg_panel"])
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
