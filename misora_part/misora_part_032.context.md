# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `32` — lines `17549:1` to `18060:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7828` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_open_paths_dialog`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_open_paths_dialog** (function, L17549–L17751)
  - Signature: `def on_open_paths_dialog(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp.on_open_paths_dialog.make_row`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_project_folder`
- **MisoraApp.on_open_paths_dialog.make_row** (function, L17571–L17584)
  - Signature: `def make_row(parent, label_text: str, browse_cmd=None, open_cmd=None, browse_text="Browse..."):`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_paths_dialog`
- **MisoraApp.on_open_paths_dialog._browse_bak** (function, L17587–L17592)
  - Signature: `def _browse_bak():`
  - Calls: `ent_backup.delete`, `ent_backup.insert`, `filedialog.askdirectory`, `var_use_default_bak.set`
- **MisoraApp.on_open_paths_dialog._open_bak_folder** (function, L17594–L17598)
  - Signature: `def _open_bak_folder():`
  - Calls: `Path`, `ent_backup.get`, `ent_backup.get.strip`, `p.mkdir`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_paths_dialog._browse_project** (function, L17618–L17623)
  - Signature: `def _browse_project():`
  - Calls: `ent_project.delete`, `ent_project.get`, `ent_project.get.strip`, `ent_project.insert`, `filedialog.askdirectory`, `self._get_project_display_path`
- **MisoraApp.on_open_paths_dialog._open_project_folder_ui** (function, L17625–L17630)
  - Signature: `def _open_project_folder_ui():`
  - Calls: `Path`, `Path.exists`, `ent_project.get`, `ent_project.get.strip`, `messagebox.showinfo`, `self._get_project_display_path`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_paths_dialog._browse_datamine** (function, L17646–L17653)
  - Signature: `def _browse_datamine():`
  - Calls: `ent_datamine.delete`, `ent_datamine.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_npp** (function, L17660–L17667)
  - Signature: `def _browse_npp():`
  - Calls: `ent_npp.delete`, `ent_npp.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_editor** (function, L17674–L17681)
  - Signature: `def _browse_editor():`
  - Calls: `ent_editor.delete`, `ent_editor.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._safe_close** (function, L17705–L17708)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp.on_open_paths_dialog._save_and_close** (function, L17710–L17745)
  - Signature: `def _save_and_close():`
  - Calls: `Path`, `_safe_close`, `ent_backup.get`, `ent_backup.get.strip`, `ent_datamine.get`, `ent_datamine.get.strip`, `ent_editor.get`, `ent_editor.get.strip`, `ent_npp.get`, `ent_npp.get.strip`, `ent_project.get`, `ent_project.get.strip` (+9 more)
- **MisoraApp._toggle_side_drawer_pin** (function, L17756–L17761)
  - Signature: `def _toggle_side_drawer_pin(self) -> None:`
  - Calls: `MisoraApp.show_toast`
- **MisoraApp.on_open_mtl_settings** (function, L17766–L17768)
  - Signature: `def on_open_mtl_settings(self) -> None:`
  - Calls: `MTLSettingsDialog`
- **MisoraApp.on_open_ai_prompt_settings** (function, L17770–L17772)
  - Signature: `def on_open_ai_prompt_settings(self) -> None:`
  - Calls: `AIPromptSettingsDialog`
- **MisoraApp.on_open_translator_assistant** (function, L17774–L17776)
  - Signature: `def on_open_translator_assistant(self) -> None:`
  - Calls: `MisoraApp._toggle_side_drawer`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._build_mtl_tab** (function, L17795–L17885)
  - Signature: `def _build_mtl_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
- **MisoraApp._build_mtl_all_script_pane** (function, L17887–L18036)
  - Signature: `def _build_mtl_all_script_pane(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`
- **MisoraApp._build_mtl_all_script_pane._local_all_undo** (function, L18015–L18020)
  - Signature: `def _local_all_undo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_undo`
- **MisoraApp._build_mtl_all_script_pane._local_all_redo** (function, L18022–L18027)
  - Signature: `def _local_all_redo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_redo`
- **MisoraApp._apply_mtl_all_script_theme_tags** (function, L18038–L18059)
  - Signature: `def _apply_mtl_all_script_theme_tags(self) -> None:`
  - Calls: `best_contrast_fg`, `hasattr`, `self.txt_mtl_all_list.configure`, `self.txt_mtl_all_list.tag_configure`, `self.txt_mtl_all_list.winfo_exists`, `self.txt_mtl_all_scratchpad.configure`, `self.txt_mtl_all_scratchpad.winfo_exists`, `t.get`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_mtl_all_script_pane`

## Nearby declarations
- Previous: `MisoraApp.on_open_selected_search_folder` (L17542–L17547)
- Next: `MisoraApp._set_mtl_drawer_mode` (L18061–L18103)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 17525–17548
```text
            proj_path = Path(proj)
            candidates = [
                proj_path / "RedirectedResources",
                proj_path.parent / "RedirectedResources",
                proj_path / "Translation" / "en" / "RedirectedResources",
                proj_path / "UserData" / "RedirectedResources",
                proj_path / "Mods" / "RedirectedResources",
            ]
            for cand in candidates:
                if cand.is_dir():
                    p = cand
                    break
        if p and p.exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            messagebox.showinfo("Redirected Resources Folder", "RedirectedResources folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_selected_search_folder(self) -> None:
        """Open the currently selected search folder in Windows Explorer."""
        if getattr(self, "selected_search_folder", None) and Path(self.selected_search_folder).is_dir():
            subprocess.Popen(["explorer.exe", str(self.selected_search_folder)])
        else:
            messagebox.showinfo("Search Folder", "No search folder is currently set. Choose one using the [...] button in the search bar or drag & drop a folder.")

```

### After — source lines 18061–18084
```text
    def _set_mtl_drawer_mode(self, mode: str) -> None:
        if mode == "all_script":
            self._mtl_drawer_mode = "all_script"
            if hasattr(self, "btn_mtl_mode_dialogue"):
                self.btn_mtl_mode_dialogue.configure(style="TButton")
            if hasattr(self, "btn_mtl_mode_all_script"):
                self.btn_mtl_mode_all_script.configure(style="Pink.TButton")
            if hasattr(self, "btn_mtl_refresh_all") and self._is_widget_packed(self.btn_mtl_refresh_all):
                self.btn_mtl_refresh_all.pack_forget()
            for w_name in ("_mtl_dialogue_ctx_bar", "_mtl_dialogue_wrap"):
                w = getattr(self, w_name, None)
                if w is not None and w.winfo_exists() and self._is_widget_packed(w):
                    w.pack_forget()
            body = getattr(self, "mtl_cards_body", None)
            if body is not None and body.winfo_exists():
                for child in list(body.winfo_children()):
                    child.destroy()
            if hasattr(self, "_mtl_drawer_cards") and isinstance(self._mtl_drawer_cards, dict):
                self._mtl_drawer_cards.clear()
            if hasattr(self, "mtl_all_script_frame") and self.mtl_all_script_frame.winfo_exists():
                if not self._is_widget_packed(self.mtl_all_script_frame):
                    self.mtl_all_script_frame.pack(fill="both", expand=True, padx=4, pady=(0, 6))
            self._refresh_mtl_drawer_box()
            return
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
