# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `37` — lines `17564:1` to `18059:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7295` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_open_selected_search_folder`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_open_selected_search_folder** (function, L17564–L17569)
  - Signature: `def on_open_selected_search_folder(self) -> None:`
  - Calls: `Path`, `Path.is_dir`, `getattr`, `messagebox.showinfo`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_paths_dialog** (function, L17571–L17773)
  - Signature: `def on_open_paths_dialog(self) -> None:`
  - Calls: `MisoraApp._get_project_display_path`, `MisoraApp.on_open_paths_dialog.make_row`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_project_folder`
- **MisoraApp.on_open_paths_dialog.make_row** (function, L17593–L17606)
  - Signature: `def make_row(parent, label_text: str, browse_cmd=None, open_cmd=None, browse_text="Browse..."):`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_open_paths_dialog`
- **MisoraApp.on_open_paths_dialog._browse_bak** (function, L17609–L17614)
  - Signature: `def _browse_bak():`
  - Calls: `ent_backup.delete`, `ent_backup.insert`, `filedialog.askdirectory`, `var_use_default_bak.set`
- **MisoraApp.on_open_paths_dialog._open_bak_folder** (function, L17616–L17620)
  - Signature: `def _open_bak_folder():`
  - Calls: `Path`, `ent_backup.get`, `ent_backup.get.strip`, `p.mkdir`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_paths_dialog._browse_project** (function, L17640–L17645)
  - Signature: `def _browse_project():`
  - Calls: `ent_project.delete`, `ent_project.get`, `ent_project.get.strip`, `ent_project.insert`, `filedialog.askdirectory`, `self._get_project_display_path`
- **MisoraApp.on_open_paths_dialog._open_project_folder_ui** (function, L17647–L17652)
  - Signature: `def _open_project_folder_ui():`
  - Calls: `Path`, `Path.exists`, `ent_project.get`, `ent_project.get.strip`, `messagebox.showinfo`, `self._get_project_display_path`, `str`, `subprocess.Popen`
- **MisoraApp.on_open_paths_dialog._browse_datamine** (function, L17668–L17675)
  - Signature: `def _browse_datamine():`
  - Calls: `ent_datamine.delete`, `ent_datamine.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_npp** (function, L17682–L17689)
  - Signature: `def _browse_npp():`
  - Calls: `ent_npp.delete`, `ent_npp.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._browse_editor** (function, L17696–L17703)
  - Signature: `def _browse_editor():`
  - Calls: `ent_editor.delete`, `ent_editor.insert`, `filedialog.askopenfilename`
- **MisoraApp.on_open_paths_dialog._safe_close** (function, L17727–L17730)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp.on_open_paths_dialog._save_and_close** (function, L17732–L17767)
  - Signature: `def _save_and_close():`
  - Calls: `Path`, `_safe_close`, `ent_backup.get`, `ent_backup.get.strip`, `ent_datamine.get`, `ent_datamine.get.strip`, `ent_editor.get`, `ent_editor.get.strip`, `ent_npp.get`, `ent_npp.get.strip`, `ent_project.get`, `ent_project.get.strip` (+9 more)
- **MisoraApp._toggle_side_drawer_pin** (function, L17778–L17783)
  - Signature: `def _toggle_side_drawer_pin(self) -> None:`
  - Calls: `MisoraApp.show_toast`
- **MisoraApp.on_open_mtl_settings** (function, L17788–L17790)
  - Signature: `def on_open_mtl_settings(self) -> None:`
  - Calls: `MTLSettingsDialog`
- **MisoraApp.on_open_ai_prompt_settings** (function, L17792–L17794)
  - Signature: `def on_open_ai_prompt_settings(self) -> None:`
  - Calls: `AIPromptSettingsDialog`
- **MisoraApp.on_open_translator_assistant** (function, L17796–L17798)
  - Signature: `def on_open_translator_assistant(self) -> None:`
  - Calls: `MisoraApp._toggle_side_drawer`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._build_mtl_tab** (function, L17817–L17907)
  - Signature: `def _build_mtl_tab(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_side_drawer`
- **MisoraApp._build_mtl_all_script_pane** (function, L17909–L18058)
  - Signature: `def _build_mtl_all_script_pane(self, parent: tk.Frame) -> None:`
  - Calls: `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`
- **MisoraApp._build_mtl_all_script_pane._local_all_undo** (function, L18037–L18042)
  - Signature: `def _local_all_undo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_undo`
- **MisoraApp._build_mtl_all_script_pane._local_all_redo** (function, L18044–L18049)
  - Signature: `def _local_all_redo(_event=None):`
  - Calls: `self.txt_mtl_all_scratchpad.edit_redo`

## Nearby declarations
- Previous: `MisoraApp.on_open_redirected_resources_folder` (L17542–L17562)
- Next: `MisoraApp._apply_mtl_all_script_theme_tags` (L18060–L18081)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 17540–17563
```text
            messagebox.showinfo("Text Translation Folder", "Text translation folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_redirected_resources_folder(self) -> None:
        """Open the RedirectedResources directory in Windows Explorer (supports BepInEx, MelonLoader, custom)."""
        p: Optional[Path] = None
        proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if proj:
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

```

### After — source lines 18060–18083
```text
    def _apply_mtl_all_script_theme_tags(self) -> None:
        """Configure the 5 static theme-aware status tags and block tags on All Script widgets."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.txt_mtl_all_list.configure(bg=t["bg_editor"], fg=editor_fg)
        self.txt_mtl_all_list.tag_configure("mtl_status_ready", foreground=t.get("accent_green", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_translating", foreground=t.get("accent_blue", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_error", foreground=t.get("accent_red", t["accent_yellow"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_locked", foreground=t["fg_muted"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_empty", foreground=t["fg_muted"], font=("Segoe UI", 9))

        self.txt_mtl_all_list.tag_configure("mtl_block_header", foreground=t["misora_pink"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_block_src", foreground=t["fg_muted"], font=("Segoe UI", 8))
        self.txt_mtl_all_list.tag_configure("mtl_block_tr", foreground=editor_fg, font=("Segoe UI", 9))
        self.txt_mtl_all_list.tag_configure("mtl_block_selected", background=t["highlight_bg"], foreground=hl_fg)

        if hasattr(self, "txt_mtl_all_scratchpad") and self.txt_mtl_all_scratchpad.winfo_exists():
            self.txt_mtl_all_scratchpad.configure(bg=t["bg_editor"], fg=editor_fg, insertbackground=t["misora_pink"])

    def _set_mtl_drawer_mode(self, mode: str) -> None:
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
