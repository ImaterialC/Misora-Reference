# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `5` — lines `2283:1` to `2871:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7209` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.set_status`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.set_status** (function, L2283–L2312)
  - Signature: `def set_status( self, message: str, is_error: bool = False, timeout_ms: Optional[int] = None, ) -> None:`
  - Calls: `hasattr`, `self.after`, `self.after_cancel`, `self.lbl_status.config`, `self.lbl_status.winfo_exists`, `t.get`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._on_app_exit`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._open_fonts_folder`, `MisoraApp._refresh_custom_fonts`, `MisoraApp._show_paste_preview_and_apply` (+11 more)
- **MisoraApp._reset_status** (function, L2314–L2325)
  - Signature: `def _reset_status(self) -> None:`
  - Calls: `hasattr`, `self.lbl_status.config`, `self.lbl_status.winfo_exists`, `t.get`
- **MisoraApp.show_toast** (function, L2327–L2364)
  - Signature: `def show_toast( self, message: str, duration_ms: int = 2200, is_accent: bool = True, is_error: bool = False, status_bar: bool = True, ) -> None:`
  - Calls: `MisoraApp._display_toast`, `MisoraApp.set_status`
  - Called by: `MisoraApp._append_speaker_attribute`, `MisoraApp._clear_recent_files`, `MisoraApp._commit_speaker_edit`, `MisoraApp._copy_single_card_dialogue`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._handle_dropped_paths`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_clear_debug_log_file`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_mtl_all_script_apply_all` (+40 more)
- **MisoraApp._display_toast** (function, L2366–L2421)
  - Signature: `def _display_toast( self, message: str, duration_ms: int, is_accent: bool, is_error: bool, ) -> None:`
  - Calls: `best_contrast_fg`, `hasattr`, `self._toast_widget.bind`, `self._toast_widget.configure`, `self._toast_widget.lift`, `self._toast_widget.place`, `self._toast_widget.winfo_exists`, `self.after`, `self.after_cancel`, `t.get`, `tk.Label`
  - Called by: `MisoraApp._dismiss_toast`, `MisoraApp.show_toast`
- **MisoraApp._dismiss_toast** (function, L2423–L2444)
  - Signature: `def _dismiss_toast(self) -> None:`
  - Calls: `MisoraApp._display_toast`
- **MisoraApp._sweep_cstyle_tags** (function, L2446–L2452)
  - Signature: `def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:`
  - Calls: `list`, `tag_name.startswith`, `widget.tag_delete`, `widget.tag_names`, `widget.winfo_exists`
  - Called by: `MisoraApp._configure_editor_rich_tags`
- **MisoraApp._configure_editor_rich_tags** (function, L2454–L2501)
  - Signature: `def _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None:`
  - Calls: `MisoraApp._is_light_theme`, `MisoraApp._sweep_cstyle_tags`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_main_panels`, `MisoraApp._populate_as_card_body`, `MisoraApp._render_dialogue_preview_frame`
- **MisoraApp._init_drag_and_drop** (function, L2506–L2616)
  - Signature: `def _init_drag_and_drop(self) -> None:`
  - Calls: `MisoraApp._init_drag_and_drop._make_wndproc`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._init_drag_and_drop._make_wndproc** (function, L2577–L2605)
  - Signature: `def _make_wndproc(orig_proc_addr: int):`
  - Calls: `WNDPROC`
  - Called by: `MisoraApp._init_drag_and_drop`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc** (function, L2578–L2603)
  - Signature: `def _wndproc(hwnd, msg, wparam, lparam):`
  - Calls: `Path`, `ctypes.create_unicode_buffer`, `dropped.append`, `range`, `self.after`, `self.logger.exception`, `shell32.DragFinish`, `shell32.DragQueryFileW`, `user32.CallWindowProcW`, `wintypes.HANDLE`
- **MisoraApp._cleanup_drag_and_drop** (function, L2618–L2639)
  - Signature: `def _cleanup_drag_and_drop(self) -> None:`
  - Calls: `ctypes.sizeof`, `list`, `self._wndprocs.clear`, `self._wndprocs.items`, `set_wnd_proc`, `user32.IsWindow`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp._teardown_app_resources`
- **MisoraApp.on_force_open_file** (function, L2641–L2649)
  - Signature: `def on_force_open_file(self) -> None:`
  - Calls: `MisoraApp.open_file`
- **MisoraApp._check_batch_safety** (function, L2651–L2690)
  - Signature: `def _check_batch_safety(self, files: List[Path]) -> bool:`
  - Calls: `f.stat`, `getattr`, `join`, `large_files.append`, `len`, `messagebox.askyesno`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp._process_opened_folder`
- **MisoraApp._on_dnd_settings_dialog** (function, L2692–L2780)
  - Signature: `def _on_dnd_settings_dialog(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
- **MisoraApp._on_dnd_settings_dialog._safe_close** (function, L2751–L2753)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None):`
  - Calls: `MisoraApp.destroy`
- **MisoraApp._on_dnd_settings_dialog._save** (function, L2755–L2775)
  - Signature: `def _save():`
  - Calls: `MisoraApp.destroy`
- **MisoraApp._handle_dropped_paths** (function, L2782–L2870)
  - Signature: `def _handle_dropped_paths(self, paths: List[Path]) -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._process_opened_folder`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.show_toast`

## Nearby declarations
- Previous: `MisoraApp._apply_theme_and_fonts_live.walk` (L1948–L2065)
- Next: `MisoraApp._process_opened_folder` (L2872–L2972)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 2259–2282
```text
            self.txt_glossary.tag_configure("gl_title", font=("Segoe UI", u_sz, "bold"), foreground=editor_fg)
            self.txt_glossary.tag_configure("gl_syntax", font=("Consolas", max(8, u_sz - 1)), foreground=t["accent_blue"])
            self.txt_glossary.tag_configure("gl_desc", font=("Segoe UI", max(8, u_sz - 1)), foreground=t["fg_muted"])
            self.txt_glossary.tag_configure("gl_selected", background=t["highlight_bg"], foreground=hl_fg)
            self._render_glossary_list()

        if hasattr(self, "_apply_mtl_all_script_theme_tags"):
            self._apply_mtl_all_script_theme_tags()

        for key, btn in self._theme_swatch_buttons.items():
            if key in t:
                btn.configure(bg=t[key], activebackground=t[key])
            if key in self._theme_hex_vars and self._theme_hex_vars[key].get().lower() != t[key].lower():
                self._theme_hex_vars[key].set(t[key])

        if self.var_preview_compiled.get():
            self._update_views()
        else:
            self._highlight_ngui_tags()
            self._auto_resize_dialogue_box()

        if save:
            self._save_user_prefs()

```

### After — source lines 2872–2895
```text
    def _process_opened_folder(self, folder: Path, source_label: str = "Folder") -> None:
        """Handle opening a folder with consistent multi-file prompt, batch safety, and scope assignment."""
        folder = Path(folder).resolve()
        try:
            story_files = (
                sorted(folder.glob("*.unity3d")) +
                sorted(folder.glob("*.asset")) +
                sorted(folder.glob("*.txt"))
            )
        except (OSError, PermissionError) as scan_err:
            self.logger.error(source_label, f"Error scanning folder '{folder}': {scan_err}")
            messagebox.showerror("Folder Access Error", f"Could not access folder '{folder.name}':\n{scan_err}", parent=self)
            return

        if not story_files:
            if source_label == "Drag & Drop":
                self.lbl_status.config(
                    text=f"Dropped folder '{folder.name}' contains no story files (.unity3d/.asset/.txt). Scope unchanged."
                )
                self.show_toast(f"No story files in: {folder.name}")
                messagebox.showwarning(
                    "No Story Files Found",
                    f"Folder '{folder.name}' contains no Princess Connect story files (.unity3d, .asset, .txt).\n\n"
                    f"Search and project scopes were left completely unchanged.",
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
