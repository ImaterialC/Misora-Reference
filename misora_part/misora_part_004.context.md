# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `4` — lines `1497:1` to `1939:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6911` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_root_destroy`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_root_destroy** (function, L1497–L1499)
  - Signature: `def _on_root_destroy(self, event: tk.Event) -> None:`
  - Calls: `MisoraApp._teardown_app_resources`
- **MisoraApp.destroy** (function, L1501–L1581)
  - Signature: `def destroy(self) -> None:`
  - Calls: `MisoraApp._clear_card_registry`, `MisoraApp._teardown_app_resources`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp._teardown_app_resources`
- **MisoraApp._cleanup_config_tmp_file** (function, L1586–L1613)
  - Signature: `def _cleanup_config_tmp_file(self, tmp_path: Path) -> bool:`
  - Calls: `getattr`, `os.chmod`, `self.logger.warning`, `tmp_path.exists`, `tmp_path.unlink`
  - Called by: `MisoraApp._load_user_prefs`, `MisoraApp._save_user_prefs`
- **MisoraApp._load_user_prefs** (function, L1615–L1766)
  - Signature: `def _load_user_prefs(self) -> Dict[str, Any]:`
  - Calls: `MisoraApp._cleanup_config_tmp_file`, `MisoraApp._load_user_prefs._load_path`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._load_user_prefs._load_path** (function, L1684–L1686)
  - Signature: `def _load_path(key: str) -> Optional[Path]:`
  - Calls: `Path`, `isinstance`, `raw.get`
  - Called by: `MisoraApp._load_user_prefs`
- **MisoraApp._save_user_prefs** (function, L1768–L1858)
  - Signature: `def _save_user_prefs(self, silent: bool = False) -> bool:`
  - Calls: `MisoraApp._cleanup_config_tmp_file`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._clear_recent_files`, `MisoraApp._on_app_exit`, `MisoraApp._on_debug_settings_changed`, `MisoraApp._on_mtl_drawer_engine_toggled`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._on_toggle_ngui_ribbon`, `MisoraApp._on_toggle_xuat_safety_backup`, `MisoraApp._process_opened_folder`, `MisoraApp._set_mtl_drawer_engine_enabled`, `MisoraApp.on_browse_project_folder` (+4 more)
- **MisoraApp._detect_active_preset_name** (function, L1860–L1865)
  - Signature: `def _detect_active_preset_name(self) -> str:`
  - Calls: `THEME_PRESETS.items`, `all`, `preset.items`, `self.theme.get`, `self.theme.get.lower`, `v.lower`
  - Called by: `MisoraApp._build_customize_tab`, `MisoraApp._commit_theme_hex`, `MisoraApp._pick_theme_color`
- **MisoraApp._is_dark_color** (function, L1867–L1870)
  - Signature: `@staticmethod def _is_dark_color(hex_color: str) -> bool:`
  - Calls: `wcag_relative_luminance`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._build_main_panels`, `MisoraApp._is_light_theme`
- **MisoraApp._is_light_theme** (function, L1872–L1874)
  - Signature: `def _is_light_theme(self) -> bool:`
  - Calls: `MisoraApp._is_dark_color`
  - Called by: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_as_box0_card`, `MisoraApp._build_main_panels`, `MisoraApp._configure_editor_rich_tags`, `MisoraApp._draw_single_pixel_ruler`, `MisoraApp._highlight_active_card_header`, `MisoraApp._update_char_overflow_indicator`
- **MisoraApp._shift_hex** (function, L1876–L1884)
  - Signature: `@staticmethod def _shift_hex(hex_color: str, delta: int) -> str:`
  - Calls: `HEX_COLOR_RE.match`, `int`, `max`, `min`
  - Called by: `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_main_panels`, `MisoraApp._commit_theme_hex`, `MisoraApp._pick_theme_color`
- **MisoraApp._tag_role** (function, L1886–L1889)
  - Signature: `def _tag_role(self, widget: tk.Widget, role: str) -> tk.Widget:`
  - Calls: `setattr`
  - Called by: `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._rebuild_mtl_drawer_cards`
- **MisoraApp.dialogue_font_family** (function, L1891–L1894)
  - Signature: `@property def dialogue_font_family(self) -> str:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
- **MisoraApp.dialogue_font_family** (function, L1896–L1901)
  - Signature: `@dialogue_font_family.setter def dialogue_font_family(self, value: str) -> None:`
  - Calls: `hasattr`, `self.var_font_family.set`, `str`, `str.strip`
- **MisoraApp.dialogue_font_size** (function, L1903–L1906)
  - Signature: `@property def dialogue_font_size(self) -> int:`
  - Calls: `int`, `self.prefs.get`
- **MisoraApp.dialogue_font_size** (function, L1908–L1913)
  - Signature: `@dialogue_font_size.setter def dialogue_font_size(self, value: int) -> None:`
  - Calls: `hasattr`, `int`, `max`, `min`, `self.var_dlg_font_sz.set`
- **MisoraApp._get_available_font_families** (function, L1915–L1919)
  - Signature: `def _get_available_font_families(self) -> Tuple[str, ...]:`
  - Calls: `tkfont.families`, `tuple`
  - Called by: `MisoraApp._get_ruler_measure_font`, `MisoraApp._resolve_active_dialogue_font_parts`
- **MisoraApp._resolve_active_dialogue_font_parts** (function, L1921–L1925)
  - Signature: `def _resolve_active_dialogue_font_parts(self) -> Tuple[str, Optional[str]]:`
  - Calls: `MisoraApp._get_available_font_families`
  - Called by: `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._get_dialogue_measure_font`, `MisoraApp.dialogue_font_family`
- **MisoraApp._get_dialogue_font_tuple** (function, L1927–L1938)
  - Signature: `def _get_dialogue_font_tuple(self, size: Optional[int] = None, *styles: str) -> Tuple[Any, ...]:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - Called by: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_as_box0_card`, `MisoraApp._build_main_panels`, `MisoraApp._populate_as_card_body`

## Nearby declarations
- Previous: `MisoraApp._teardown_app_resources` (L1339–L1495)
- Next: `MisoraApp._apply_theme_and_fonts_live` (L1940–L2303)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 1473–1496
```text
            "_xuat_cleanup_settings_dialog",
            "_import_xuat_dialog",
            "_about_dialog",
            "_translator_dialog",
            "_color_picker_win",
            "_support_me_dialog",
        ):
            if hasattr(self, dlg_attr):
                setattr(self, dlg_attr, None)

        # Detach Tk Variable, Tk Image, and PIL ImageTk.PhotoImage references on self before super().destroy() (MAP-007)
        for attr in self._TK_VAR_ATTRS:
            if hasattr(self, attr):
                setattr(self, attr, None)
        for container in ("var_log_categories", "_theme_hex_vars", "_mtl_drawer_engine_vars"):
            c = getattr(self, container, None)
            if isinstance(c, dict):
                c.clear()
        for attr, val in list(self.__dict__.items()):
            if isinstance(val, _tk_or_img_types):
                setattr(self, attr, None)

        self._cleanup_drag_and_drop()

```

### After — source lines 1940–1963
```text
    def _apply_theme_and_fonts_live(self, save: bool = True) -> None:
        """Re-apply current theme colors (with WCAG contrast) and font sizes across all active widgets."""
        THEME.update(self.theme)
        self._apply_styles()

        t = self.theme
        d_fam = self.dialogue_font_family
        d_sz = self.dialogue_font_size
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        r_sz = int(self.prefs["raw_font_size"])
        u_sz = int(self.prefs["ui_font_size"])

        accent_fg = best_contrast_fg(t["misora_pink"])
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.configure(bg=t["bg_dark"])

        for menu_obj in getattr(self, "_all_menus", []):
            try:
                menu_obj.configure(
                    bg=t["bg_panel"],
                    fg=panel_fg,
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
