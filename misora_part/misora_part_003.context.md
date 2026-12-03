# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `3` — lines `1171:1` to `1745:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7161` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.get_icon`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.get_icon** (function, L1171–L1173)
  - Signature: `def get_icon(self, name: str, size: Tuple[int, int] = (20, 20), dpi_aware: bool = False) -> Optional[tk.PhotoImage]:`
  - Calls: `MisoraApp.get_icon`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_status_bar`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp.get_icon`
- **MisoraApp.safe_clipboard_get** (function, L1175–L1185)
  - Signature: `def safe_clipboard_get(self) -> str:`
  - Calls: `range`, `self.clipboard_get`, `time.sleep`, `val.replace`, `val.replace.replace`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
- **MisoraApp.safe_clipboard_set** (function, L1187–L1204)
  - Signature: `def safe_clipboard_set(self, text: str) -> bool:`
  - Calls: `getattr`, `range`, `self.clipboard_append`, `self.clipboard_clear`, `self.logger.warning`, `self.update_idletasks`, `time.sleep`
  - Called by: `MisoraApp._on_mtl_globe_open`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`
- **MisoraApp._install_exception_hooks** (function, L1209–L1224)
  - Signature: `def _install_exception_hooks(self) -> None:`
  - Calls: `weakref.ref`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._install_exception_hooks._sys_excepthook** (function, L1213–L1221)
  - Signature: `def _sys_excepthook(exc_type, exc_value, exc_tb):`
  - Calls: `app.logger.exception`, `app_ref`, `hasattr`, `issubclass`, `sys.__excepthook__`
- **MisoraApp.report_callback_exception** (function, L1226–L1233)
  - Signature: `def report_callback_exception(self, exc, val, tb) -> None: # type: ignore[override]`
  - Calls: `MisoraApp.set_status`, `MisoraApp.show_toast`
- **MisoraApp._on_app_exit** (function, L1235–L1302)
  - Signature: `def _on_app_exit(self) -> None:`
  - Calls: `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._flush_active_widget`, `MisoraApp._save_document_entry`, `MisoraApp._save_user_prefs`, `MisoraApp.destroy`, `MisoraApp.set_status`
- **MisoraApp._teardown_app_resources** (function, L1317–L1473)
  - Signature: `def _teardown_app_resources(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._close_splash_safely`, `MisoraApp.destroy`
  - Called by: `MisoraApp._on_root_destroy`, `MisoraApp.destroy`
- **MisoraApp._on_root_destroy** (function, L1475–L1477)
  - Signature: `def _on_root_destroy(self, event: tk.Event) -> None:`
  - Calls: `MisoraApp._teardown_app_resources`
- **MisoraApp.destroy** (function, L1479–L1559)
  - Signature: `def destroy(self) -> None:`
  - Calls: `MisoraApp._clear_card_registry`, `MisoraApp._teardown_app_resources`, `MisoraApp.destroy`
  - Called by: `MisoraApp._clear_card_registry`, `MisoraApp._close_existing_xuat_cleanup_dialog`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._on_app_exit`, `MisoraApp._on_dnd_settings_dialog._safe_close`, `MisoraApp._on_dnd_settings_dialog._save`, `MisoraApp._prompt_append_speaker_attribute._safe_close`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._render_continuous_view`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._show_box_paste_mode_dialog._choose` (+8 more)
- **MisoraApp._cleanup_config_tmp_file** (function, L1564–L1591)
  - Signature: `def _cleanup_config_tmp_file(self, tmp_path: Path) -> bool:`
  - Calls: `getattr`, `os.chmod`, `self.logger.warning`, `tmp_path.exists`, `tmp_path.unlink`
  - Called by: `MisoraApp._load_user_prefs`, `MisoraApp._save_user_prefs`
- **MisoraApp._load_user_prefs** (function, L1593–L1744)
  - Signature: `def _load_user_prefs(self) -> Dict[str, Any]:`
  - Calls: `MisoraApp._cleanup_config_tmp_file`, `MisoraApp._load_user_prefs._load_path`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._load_user_prefs._load_path** (function, L1662–L1664)
  - Signature: `def _load_path(key: str) -> Optional[Path]:`
  - Calls: `Path`, `isinstance`, `raw.get`
  - Called by: `MisoraApp._load_user_prefs`

## Nearby declarations
- Previous: `MisoraApp._clamp_window_to_work_area` (L1141–L1169)
- Next: `MisoraApp._save_user_prefs` (L1746–L1836)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 1147–1170
```text
                or getattr(self, "_caller_withdrew", False)
            ):
                return
            if self.state() != "normal":
                return
            self.update_idletasks()
            cur_geom = self.geometry()
            parsed = _parse_tk_geometry(cur_geom)
            if parsed is None or parsed[0] <= 1 or parsed[1] <= 1:
                return
            sw = int(self.winfo_screenwidth() or 1920)
            sh = int(self.winfo_screenheight() or 1080)
            safe_geom = sanitize_window_geometry(
                cur_geom, sw, sh, work_area_fn=self._get_monitor_work_area
            )
            if safe_geom and safe_geom != cur_geom:
                self.geometry(safe_geom)
        except Exception as exc:
            try:
                if hasattr(self, "logger") and self.logger:
                    self.logger.warning("UI / Theme / Config", f"Post-reveal geometry clamp skipped: {exc}")
            except Exception:
                pass

```

### After — source lines 1746–1769
```text
    def _save_user_prefs(self, silent: bool = False) -> bool:
        """Atomically persist current font, theme, path & MTL preferences to misora_config.json."""
        tmp_path: Optional[Path] = None
        try:
            dbg_snapshot = self.logger.get_config_snapshot()
            self.prefs["debug"] = dbg_snapshot

            payload = {
                "config_version": 4,
                "dialogue_font_family": str(self.prefs["dialogue_font_family"]),
                "dialogue_font_size": int(self.prefs["dialogue_font_size"]),
                "raw_font_size": int(self.prefs["raw_font_size"]),
                "ui_font_size": int(self.prefs["ui_font_size"]),
                "theme": dict(self.theme),
                "debug": dbg_snapshot,
                # Path & dock state
                "backup_folder": str(self.backup_folder) if self.backup_folder else "",
                "project_folder": str(self.project_folder) if getattr(self, "project_folder", None) else (str(self.bepinex_project_folder) if getattr(self, "bepinex_project_folder", None) else ""),
                "bepinex_project_folder": str(self.bepinex_project_folder) if getattr(self, "bepinex_project_folder", None) else (str(self.project_folder) if getattr(self, "project_folder", None) else ""),
                "datamine_exe": str(self.datamine_exe) if self.datamine_exe else "",
                "external_editor_path": str(self.external_editor_path) if self.external_editor_path else "",
                "notepadpp_path": str(self.notepadpp_path) if self.notepadpp_path else "",
                "last_opened_dir": str(self.last_opened_dir) if getattr(self, "last_opened_dir", None) else "",
                "selected_search_folder": str(self.selected_search_folder) if getattr(self, "selected_search_folder", None) else "",
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
