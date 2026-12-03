# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `7` — lines `2996:1` to `3459:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `section_comment` → `section_comment`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5489` (heuristic only)

## Enclosing scope
- `MisoraApp`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._set_project_folder** (function, L2999–L3007)
  - Signature: `def _set_project_folder(self, folder: Union[str, Path]) -> None:`
  - Calls: `MisoraApp._refresh_xuat_index_async`, `MisoraApp._resolve_xuat_text_root`
  - Called by: `MisoraApp._detect_environment`, `MisoraApp._on_folder_path_var_trace`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_start_search`
- **MisoraApp._resolve_xuat_text_root** (function, L3009–L3022)
  - Signature: `def _resolve_xuat_text_root(self, proj_dir: Optional[Path]) -> Optional[Path]:`
  - Calls: `c.is_dir`, `proj_dir.is_dir`
  - Called by: `MisoraApp._set_project_folder`
- **MisoraApp._resolve_project_search_roots** (function, L3024–L3059)
  - Signature: `def _resolve_project_search_roots(self, proj_dir: Optional[Path]) -> List[Path]:`
  - Calls: `Path`, `Path.exists`, `base.is_dir`, `p.is_dir`, `p.name.lower`, `r_dir.is_dir`, `roots.append`, `t_dir.is_dir`
  - Called by: `MisoraApp.on_start_search`
- **MisoraApp._detect_environment** (function, L3061–L3089)
  - Signature: `def _detect_environment(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._get_backup_dir** (function, L3091–L3099)
  - Signature: `def _get_backup_dir(self) -> Path:`
  - Calls: `Path`, `default_bak.mkdir`, `p.mkdir`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_open_backups_folder`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **MisoraApp._apply_styles** (function, L3101–L3458)
  - Signature: `def _apply_styles(self) -> None:`
  - Calls: `MisoraApp._apply_styles._configure_toggle_style`, `MisoraApp._is_dark_color`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp.__init__`, `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._apply_styles._configure_toggle_style** (function, L3155–L3201)
  - Signature: `def _configure_toggle_style( style_name: str, surface_bg: str, fg_norm: str, fg_act: str, font_spec: Tuple[Any, ...], ) -> None:`
  - Calls: `_wcag_muted_fg`, `style.configure`, `style.map`
  - Called by: `MisoraApp._apply_styles`

## Nearby declarations
- Previous: `MisoraApp._process_opened_folder` (L2894–L2994)
- Next: `MisoraApp._build_menu` (L3463–L3878)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 2972–2995
```text
                    # When all files are opened into tabs, switch scope to Current File(s)
                    self.scope_var.set("current")
                    self._sync_scope_widgets()
                    self._save_user_prefs(silent=True)
                    self.lbl_status.config(
                        text=f"Opened {opened} file(s) into tabs. Search scope set to Current File(s)."
                    )
                else:
                    self.lbl_status.config(text=f"{source_label} cancelled by user.")
            elif ans is False:
                # "No" = Set search scope to this folder only (open nothing)
                self.selected_search_folder = folder
                self.folder_path_var.set(str(folder))
                self.scope_var.set("folder")
                self._sync_scope_widgets()
                self._save_user_prefs(silent=True)
                self.lbl_status.config(
                    text=f"Search scope set to folder: '{folder.name}' ({len(story_files)} story file(s) found). No files opened."
                )
                self.show_toast(f"Search folder set to: {folder.name}")
            else:
                # "Cancel" = Abort: do nothing, touch nothing!
                self.lbl_status.config(text=f"{source_label} cancelled. No changes made.")

```

### After — source lines 3460–3483
```text
    # -------------------------------------------------------------------------
    # Menu Bar (Includes NGUI Glossary Top-Level Menu #6 & Debug Menu #14)
    # -------------------------------------------------------------------------
    def _build_menu(self) -> None:
        t = self.theme
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        accent_fg = best_contrast_fg(t["misora_pink"])

        self.var_continuous_view = tk.BooleanVar(master=self, value=False)
        self.var_preview_compiled = tk.BooleanVar(master=self, value=False)
        self.var_show_ngui_ribbon = tk.BooleanVar(master=self, value=getattr(self, "_saved_show_ngui_ribbon", False))
        self.var_show_left_panel = tk.BooleanVar(master=self, value=True)
        self._all_menus: List[tk.Menu] = []

        menubar = tk.Menu(
            self,
            bg=t["bg_panel"],
            fg=panel_fg,
            activebackground=t["misora_pink"],
            activeforeground=accent_fg,
        )
        self._all_menus.append(menubar)

        self.file_menu = file_menu = tk.Menu(menubar, tearoff=0, bg=t["bg_panel"], fg=panel_fg, activebackground=t["misora_pink"], activeforeground=accent_fg)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
