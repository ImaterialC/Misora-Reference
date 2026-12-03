# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `5` — lines `1940:1` to `2467:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6476` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._apply_theme_and_fonts_live`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._apply_theme_and_fonts_live** (function, L1940–L2303)
  - Signature: `def _apply_theme_and_fonts_live(self, save: bool = True) -> None:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._apply_mtl_all_script_theme_tags`, `MisoraApp._apply_overflow_highlights`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live.walk`, `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._is_light_theme`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._render_continuous_view` (+6 more)
  - Called by: `MisoraApp.__init__`, `MisoraApp._adjust_dialogue_font_size`, `MisoraApp._apply_theme_preset`, `MisoraApp._commit_theme_hex`, `MisoraApp._on_custom_font_selected`, `MisoraApp._on_font_pref_changed`, `MisoraApp._pick_theme_color`, `MisoraApp._refresh_custom_fonts`, `MisoraApp._reset_customization_defaults`
- **MisoraApp._apply_theme_and_fonts_live.walk** (function, L1970–L2087)
  - Signature: `def walk(w: tk.Widget) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live.walk`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._apply_theme_and_fonts_live.walk`
- **MisoraApp.set_status** (function, L2305–L2334)
  - Signature: `def set_status( self, message: str, is_error: bool = False, timeout_ms: Optional[int] = None, ) -> None:`
  - Calls: `hasattr`, `self.after`, `self.after_cancel`, `self.lbl_status.config`, `self.lbl_status.winfo_exists`, `t.get`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._on_app_exit`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._open_fonts_folder`, `MisoraApp._refresh_custom_fonts`, `MisoraApp._show_paste_preview_and_apply` (+11 more)
- **MisoraApp._reset_status** (function, L2336–L2347)
  - Signature: `def _reset_status(self) -> None:`
  - Calls: `hasattr`, `self.lbl_status.config`, `self.lbl_status.winfo_exists`, `t.get`
- **MisoraApp.show_toast** (function, L2349–L2386)
  - Signature: `def show_toast( self, message: str, duration_ms: int = 2200, is_accent: bool = True, is_error: bool = False, status_bar: bool = True, ) -> None:`
  - Calls: `MisoraApp._display_toast`, `MisoraApp.set_status`
  - Called by: `MisoraApp._append_speaker_attribute`, `MisoraApp._clear_recent_files`, `MisoraApp._commit_speaker_edit`, `MisoraApp._copy_single_card_dialogue`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._handle_dropped_paths`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_clear_debug_log_file`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_mtl_all_script_apply_all` (+40 more)
- **MisoraApp._display_toast** (function, L2388–L2443)
  - Signature: `def _display_toast( self, message: str, duration_ms: int, is_accent: bool, is_error: bool, ) -> None:`
  - Calls: `best_contrast_fg`, `hasattr`, `self._toast_widget.bind`, `self._toast_widget.configure`, `self._toast_widget.lift`, `self._toast_widget.place`, `self._toast_widget.winfo_exists`, `self.after`, `self.after_cancel`, `t.get`, `tk.Label`
  - Called by: `MisoraApp._dismiss_toast`, `MisoraApp.show_toast`
- **MisoraApp._dismiss_toast** (function, L2445–L2466)
  - Signature: `def _dismiss_toast(self) -> None:`
  - Calls: `MisoraApp._display_toast`

## Nearby declarations
- Previous: `MisoraApp._get_dialogue_font_tuple` (L1927–L1938)
- Next: `MisoraApp._sweep_cstyle_tags` (L2468–L2474)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 1916–1939
```text
        try:
            return tuple(tkfont.families(root=self))
        except Exception:
            return ()

    def _resolve_active_dialogue_font_parts(self) -> Tuple[str, Optional[str]]:
        sel = self.prefs.get("dialogue_font_family", PRESET_GLOBAL)
        if hasattr(self, "font_manager"):
            return self.font_manager.resolve_font_parts(sel, available_families=self._get_available_font_families())
        return (str(sel or "Segoe UI"), None)

    def _get_dialogue_font_tuple(self, size: Optional[int] = None, *styles: str) -> Tuple[Any, ...]:
        fam, weight = self._resolve_active_dialogue_font_parts()
        sz = int(size if size is not None else self.dialogue_font_size)
        style_list: List[str] = []
        if weight and weight not in styles:
            style_list.append(weight)
        for st in styles:
            if st and st not in style_list:
                style_list.append(st)
        if style_list:
            return (fam, sz, *style_list)
        return (fam, sz)

```

### After — source lines 2468–2491
```text
    def _sweep_cstyle_tags(self, widget: Optional[tk.Text]) -> None:
        """Delete all cached compiled NGUI style tags (`cstyle_*`) from `widget` (GEM-E03)."""
        if not widget or not widget.winfo_exists():
            return
        for tag_name in list(widget.tag_names()):
            if tag_name.startswith("cstyle_"):
                widget.tag_delete(tag_name)

    def _configure_editor_rich_tags(self, widget: tk.Text, d_fam: str, d_sz: int) -> None:
        """Configure syntax highlight & compiled NGUI preview tags on a dialogue text widget."""
        t = self.theme
        hl_fg = best_contrast_fg(t["highlight_bg"], t["misora_pink"], "#ffffff")
        widget.tag_configure(
            "secret_whitespace",
            background="",
        )
        widget.tag_configure(
            "ngui_tag",
            foreground=t["accent_yellow"],
            font=("Consolas", max(8, d_sz - 1)),
        )
        widget.tag_configure(
            "compiled_ruby",
            foreground=hl_fg,
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
