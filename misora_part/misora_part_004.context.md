# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `4` — lines `1746:1` to `2282:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7884` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._save_user_prefs`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._save_user_prefs** (function, L1746–L1836)
  - Signature: `def _save_user_prefs(self, silent: bool = False) -> bool:`
  - Calls: `MisoraApp._cleanup_config_tmp_file`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._clear_recent_files`, `MisoraApp._on_app_exit`, `MisoraApp._on_debug_settings_changed`, `MisoraApp._on_mtl_drawer_engine_toggled`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._on_toggle_ngui_ribbon`, `MisoraApp._on_toggle_xuat_safety_backup`, `MisoraApp._process_opened_folder`, `MisoraApp._set_mtl_drawer_engine_enabled`, `MisoraApp.on_browse_project_folder` (+4 more)
- **MisoraApp._detect_active_preset_name** (function, L1838–L1843)
  - Signature: `def _detect_active_preset_name(self) -> str:`
  - Calls: `THEME_PRESETS.items`, `all`, `preset.items`, `self.theme.get`, `self.theme.get.lower`, `v.lower`
  - Called by: `MisoraApp._build_customize_tab`, `MisoraApp._commit_theme_hex`, `MisoraApp._pick_theme_color`
- **MisoraApp._is_dark_color** (function, L1845–L1848)
  - Signature: `@staticmethod def _is_dark_color(hex_color: str) -> bool:`
  - Calls: `wcag_relative_luminance`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._build_main_panels`, `MisoraApp._is_light_theme`
- **MisoraApp._is_light_theme** (function, L1850–L1852)
  - Signature: `def _is_light_theme(self) -> bool:`
  - Calls: `MisoraApp._is_dark_color`
  - Called by: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_as_box0_card`, `MisoraApp._build_main_panels`, `MisoraApp._configure_editor_rich_tags`, `MisoraApp._draw_single_pixel_ruler`, `MisoraApp._highlight_active_card_header`, `MisoraApp._update_char_overflow_indicator`
- **MisoraApp._shift_hex** (function, L1854–L1862)
  - Signature: `@staticmethod def _shift_hex(hex_color: str, delta: int) -> str:`
  - Calls: `HEX_COLOR_RE.match`, `int`, `max`, `min`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_main_panels`, `MisoraApp._commit_theme_hex`, `MisoraApp._pick_theme_color`
- **MisoraApp._tag_role** (function, L1864–L1867)
  - Signature: `def _tag_role(self, widget: tk.Widget, role: str) -> tk.Widget:`
  - Calls: `setattr`
  - Called by: `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._rebuild_mtl_drawer_cards`
- **MisoraApp.dialogue_font_family** (function, L1869–L1872)
  - Signature: `@property def dialogue_font_family(self) -> str:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
- **MisoraApp.dialogue_font_family** (function, L1874–L1879)
  - Signature: `@dialogue_font_family.setter def dialogue_font_family(self, value: str) -> None:`
  - Calls: `hasattr`, `self.var_font_family.set`, `str`, `str.strip`
- **MisoraApp.dialogue_font_size** (function, L1881–L1884)
  - Signature: `@property def dialogue_font_size(self) -> int:`
  - Calls: `int`, `self.prefs.get`
- **MisoraApp.dialogue_font_size** (function, L1886–L1891)
  - Signature: `@dialogue_font_size.setter def dialogue_font_size(self, value: int) -> None:`
  - Calls: `hasattr`, `int`, `max`, `min`, `self.var_dlg_font_sz.set`
- **MisoraApp._get_available_font_families** (function, L1893–L1897)
  - Signature: `def _get_available_font_families(self) -> Tuple[str, ...]:`
  - Calls: `tkfont.families`, `tuple`
  - Called by: `MisoraApp._get_ruler_measure_font`, `MisoraApp._resolve_active_dialogue_font_parts`
- **MisoraApp._resolve_active_dialogue_font_parts** (function, L1899–L1903)
  - Signature: `def _resolve_active_dialogue_font_parts(self) -> Tuple[str, Optional[str]]:`
  - Calls: `MisoraApp._get_available_font_families`
  - Called by: `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._get_dialogue_measure_font`, `MisoraApp.dialogue_font_family`
- **MisoraApp._get_dialogue_font_tuple** (function, L1905–L1916)
  - Signature: `def _get_dialogue_font_tuple(self, size: Optional[int] = None, *styles: str) -> Tuple[Any, ...]:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - Called by: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_as_box0_card`, `MisoraApp._build_main_panels`, `MisoraApp._populate_as_card_body`
- **MisoraApp._apply_theme_and_fonts_live** (function, L1918–L2281)
  - Signature: `def _apply_theme_and_fonts_live(self, save: bool = True) -> None:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._apply_overflow_highlights`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live.walk`, `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._is_light_theme`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._render_continuous_view` (+6 more)
  - Called by: `MisoraApp.__init__`, `MisoraApp._adjust_dialogue_font_size`, `MisoraApp._apply_theme_preset`, `MisoraApp._commit_theme_hex`, `MisoraApp._on_custom_font_selected`, `MisoraApp._on_font_pref_changed`, `MisoraApp._pick_theme_color`, `MisoraApp._refresh_custom_fonts`, `MisoraApp._reset_customization_defaults`
- **MisoraApp._apply_theme_and_fonts_live.walk** (function, L1948–L2065)
  - Signature: `def walk(w: tk.Widget) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live.walk`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._apply_theme_and_fonts_live.walk`

## Nearby declarations
- Previous: `MisoraApp._load_user_prefs._load_path` (L1662–L1664)
- Next: `MisoraApp.set_status` (L2283–L2312)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 1722–1745
```text
                if isinstance(raw_xc, dict):
                    if isinstance(raw_xc.get("safety_backup_enabled"), bool):
                        self.xuat_safety_backup_enabled = raw_xc["safety_backup_enabled"]
                    arch_dir_str = raw_xc.get("archive_dir")
                    if isinstance(arch_dir_str, str) and arch_dir_str.strip():
                        self.xuat_archive_dir = Path(arch_dir_str.strip())
                    arch_ext_str = raw_xc.get("archive_ext")
                    if isinstance(arch_ext_str, str) and arch_ext_str.strip():
                        ext_clean = arch_ext_str.strip()
                        self.xuat_archive_ext = ext_clean if ext_clean.startswith(".") else "." + ext_clean
                    arch_strat = raw_xc.get("archive_strategy")
                    if isinstance(arch_strat, str) and arch_strat in VALID_ARCHIVE_STRATEGIES:
                        self.xuat_archive_strategy = arch_strat
            except Exception as exc:
                self.logger.warning("UI / Theme / Config", f"Failed to parse {CONFIG_PATH}: {exc}")
                try:
                    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
                    bak_path = CONFIG_PATH.parent / f"misora_config.bak_{ts}.json"
                    shutil.copy2(CONFIG_PATH, bak_path)
                    self.logger.info("UI / Theme / Config", f"Preserved corrupt config as {bak_path}")
                except Exception as bak_err:
                    self.logger.error("UI / Theme / Config", f"Failed to preserve corrupt config: {bak_err}")
        return prefs

```

### After — source lines 2283–2306
```text
    def set_status(
        self,
        message: str,
        is_error: bool = False,
        timeout_ms: Optional[int] = None,
    ) -> None:
        """Update the main status bar label text with contrast/error styling and optional timeout."""
        try:
            if hasattr(self, "_status_after_id") and self._status_after_id:
                try:
                    self.after_cancel(self._status_after_id)
                except Exception:
                    pass
                self._status_after_id = None

            if not hasattr(self, "lbl_status") or not self.lbl_status or not self.lbl_status.winfo_exists():
                return

            t = self.theme
            if is_error:
                error_fg = "#d94862" if t.get("fg_muted") != "#d94862" else "#ff7da7"
                self.lbl_status.config(text=message, fg=error_fg)
            else:
                normal_fg = t.get("fg_muted", "#9c8ec0")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
