# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `6` — lines `2872:1` to `3437:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `section_comment`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6875` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._process_opened_folder`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._process_opened_folder** (function, L2872–L2972)
  - Signature: `def _process_opened_folder(self, folder: Path, source_label: str = "Folder") -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_scope_widgets`, `MisoraApp.open_file`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_folder`
- **MisoraApp._set_project_folder** (function, L2977–L2985)
  - Signature: `def _set_project_folder(self, folder: Union[str, Path]) -> None:`
  - Calls: `MisoraApp._refresh_xuat_index_async`, `MisoraApp._resolve_xuat_text_root`
  - Called by: `MisoraApp._detect_environment`, `MisoraApp._on_folder_path_var_trace`, `MisoraApp.on_browse_project_folder`, `MisoraApp.on_start_search`
- **MisoraApp._resolve_xuat_text_root** (function, L2987–L3000)
  - Signature: `def _resolve_xuat_text_root(self, proj_dir: Optional[Path]) -> Optional[Path]:`
  - Calls: `c.is_dir`, `proj_dir.is_dir`
  - Called by: `MisoraApp._set_project_folder`
- **MisoraApp._resolve_project_search_roots** (function, L3002–L3037)
  - Signature: `def _resolve_project_search_roots(self, proj_dir: Optional[Path]) -> List[Path]:`
  - Calls: `Path`, `Path.exists`, `base.is_dir`, `p.is_dir`, `p.name.lower`, `r_dir.is_dir`, `roots.append`, `t_dir.is_dir`
  - Called by: `MisoraApp.on_start_search`
- **MisoraApp._detect_environment** (function, L3039–L3067)
  - Signature: `def _detect_environment(self) -> None:`
  - Calls: `MisoraApp._set_project_folder`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._get_backup_dir** (function, L3069–L3077)
  - Signature: `def _get_backup_dir(self) -> Path:`
  - Calls: `Path`, `default_bak.mkdir`, `p.mkdir`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_open_backups_folder`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **MisoraApp._apply_styles** (function, L3079–L3436)
  - Signature: `def _apply_styles(self) -> None:`
  - Calls: `MisoraApp._apply_styles._configure_toggle_style`, `MisoraApp._is_dark_color`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp.__init__`, `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._apply_styles._configure_toggle_style** (function, L3133–L3179)
  - Signature: `def _configure_toggle_style( style_name: str, surface_bg: str, fg_norm: str, fg_act: str, font_spec: Tuple[Any, ...], ) -> None:`
  - Calls: `_wcag_muted_fg`, `style.configure`, `style.map`
  - Called by: `MisoraApp._apply_styles`

## Nearby declarations
- Previous: `MisoraApp._handle_dropped_paths` (L2782–L2870)
- Next: `MisoraApp._build_menu` (L3441–L3856)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 2848–2871
```text
                        if skipped:
                            msg += f" ({len(skipped)} binary file(s) skipped)"
                        self.lbl_status.config(text=msg)
                    else:
                        self.lbl_status.config(text="File drop cancelled by user.")

            # 2. Process dropped folder(s)
            if dirs:
                if len(dirs) > 1:
                    extra_count = len(dirs) - 1
                    extra_names = ", ".join(f"'{d.name}'" for d in dirs[1:4])
                    if extra_count > 3:
                        extra_names += f" and {extra_count - 3} more"
                    warn_msg = f"Multiple folders dropped ({len(dirs)}). Opened first folder '{dirs[0].name}'; remaining {extra_count} folder(s) ignored."
                    self.lbl_status.config(text=warn_msg)
                    self.show_toast(f"⚠ Only 1 folder opened. {extra_count} ignored: {extra_names}")
                    self.logger.warning("Drag & Drop", warn_msg)
                self._process_opened_folder(dirs[0], source_label="Drag & Drop")
        except Exception as exc:
            self.logger.exception("Error while handling dropped path(s):", exc)
            messagebox.showerror("Drag & Drop Error", f"Failed to open dropped item:\n{exc}")
        finally:
            self._dnd_in_progress = False

```

### After — source lines 3438–3461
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
