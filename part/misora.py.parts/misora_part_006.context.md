# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `6` — lines `2468:1` to `2995:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `section_comment`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7028` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._sweep_cstyle_tags`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._sweep_cstyle_tags** (function, L2468–L2474)
  - Signature: `def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:`
  - Calls: `list`, `tag_name.startswith`, `widget.tag_delete`, `widget.tag_names`, `widget.winfo_exists`
  - Called by: `MisoraApp._configure_editor_rich_tags`
- **MisoraApp._configure_editor_rich_tags** (function, L2476–L2523)
  - Signature: `def _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None:`
  - Calls: `MisoraApp._is_light_theme`, `MisoraApp._sweep_cstyle_tags`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_main_panels`, `MisoraApp._populate_as_card_body`, `MisoraApp._render_dialogue_preview_frame`
- **MisoraApp._init_drag_and_drop** (function, L2528–L2638)
  - Signature: `def _init_drag_and_drop(self) -> None:`
  - Calls: `MisoraApp._init_drag_and_drop._make_wndproc`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._init_drag_and_drop._make_wndproc** (function, L2599–L2627)
  - Signature: `def _make_wndproc(orig_proc_addr: int):`
  - Calls: `WNDPROC`
  - Called by: `MisoraApp._init_drag_and_drop`
- **MisoraApp._init_drag_and_drop._make_wndproc._wndproc** (function, L2600–L2625)
  - Signature: `def _wndproc(hwnd, msg, wparam, lparam):`
  - Calls: `Path`, `ctypes.create_unicode_buffer`, `dropped.append`, `range`, `self.after`, `self.logger.exception`, `shell32.DragFinish`, `shell32.DragQueryFileW`, `user32.CallWindowProcW`, `wintypes.HANDLE`
- **MisoraApp._cleanup_drag_and_drop** (function, L2640–L2661)
  - Signature: `def _cleanup_drag_and_drop(self) -> None:`
  - Calls: `ctypes.sizeof`, `list`, `self._wndprocs.clear`, `self._wndprocs.items`, `set_wnd_proc`, `user32.IsWindow`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp._teardown_app_resources`
- **MisoraApp.on_force_open_file** (function, L2663–L2671)
  - Signature: `def on_force_open_file(self) -> None:`
  - Calls: `MisoraApp.open_file`
- **MisoraApp._check_batch_safety** (function, L2673–L2712)
  - Signature: `def _check_batch_safety(self, files: List[Path]) -> bool:`
  - Calls: `f.stat`, `getattr`, `join`, `large_files.append`, `len`, `messagebox.askyesno`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp._process_opened_folder`
- **MisoraApp._on_dnd_settings_dialog** (function, L2714–L2802)
  - Signature: `def _on_dnd_settings_dialog(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
- **MisoraApp._on_dnd_settings_dialog._safe_close** (function, L2773–L2775)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None):`
  - Calls: `dlg.destroy`, `safe_grab_release`
- **MisoraApp._on_dnd_settings_dialog._save** (function, L2777–L2797)
  - Signature: `def _save():`
  - Calls: `bool`, `dlg.destroy`, `float`, `int`, `max`, `messagebox.showinfo`, `safe_grab_release`, `self._save_user_prefs`, `self.lbl_status.config`, `var_batch.get`, `var_batch.get.strip`, `var_filter.get` (+2 more)
- **MisoraApp._handle_dropped_paths** (function, L2804–L2892)
  - Signature: `def _handle_dropped_paths(self, paths: List[Path]) -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._process_opened_folder`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.show_toast`
- **MisoraApp._process_opened_folder** (function, L2894–L2994)
  - Signature: `def _process_opened_folder(self, folder: Path, source_label: str = "Folder") -> None:`
  - Calls: `MisoraApp._check_batch_safety`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_scope_widgets`, `MisoraApp.open_file`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._handle_dropped_paths`, `MisoraApp.on_open_folder`

## Nearby declarations
- Previous: `MisoraApp._dismiss_toast` (L2445–L2466)
- Next: `MisoraApp._set_project_folder` (L2999–L3007)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 2444–2467
```text

    def _dismiss_toast(self) -> None:
        """Dismiss active toast and display next queued notification if any."""
        try:
            if hasattr(self, "_toast_after_id") and self._toast_after_id:
                try:
                    self.after_cancel(self._toast_after_id)
                except Exception:
                    pass
                self._toast_after_id = None

            if hasattr(self, "_toast_widget") and self._toast_widget and self._toast_widget.winfo_exists():
                self._toast_widget.place_forget()

            if hasattr(self, "_toast_queue") and self._toast_queue:
                msg, dur, acc, err = self._toast_queue.popleft()
                if len(self._toast_queue) > 2 and dur > 1200:
                    dur = 1200
                self._display_toast(msg, dur, acc, err)
            else:
                self._toast_active = False
        except Exception:
            self._toast_active = False

```

### After — source lines 2996–3019
```text
    # -------------------------------------------------------------------------
    # Environment & WCAG Contrast-Safe ttk Styling (#13, #4, #7)
    # -------------------------------------------------------------------------
    def _set_project_folder(self, folder: Union[str, Path]) -> None:
        """Central setter for project_folder; replaces XUAT search roots cleanly (Rule 1)."""
        p = Path(folder)
        self.project_folder = p
        self.bepinex_project_folder = p
        xuat_dir = self._resolve_xuat_text_root(p)
        self.xuat_search_roots = [xuat_dir] if (xuat_dir and xuat_dir.exists()) else []
        if getattr(self, "_ui_ready", False) and hasattr(self, "_refresh_xuat_index_async"):
            self._refresh_xuat_index_async()

    def _resolve_xuat_text_root(self, proj_dir: Optional[Path]) -> Optional[Path]:
        """Resolve XUAT text root strictly to Translation\\en\\Text (or Text)."""
        if not proj_dir:
            return None
        candidates = [
            proj_dir / "src" / "BepInEx" / "Translation" / "en" / "Text",
            proj_dir / "BepInEx" / "Translation" / "en" / "Text",
            proj_dir / "Translation" / "en" / "Text",
            proj_dir / "Text",
        ]
        for c in candidates:
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
