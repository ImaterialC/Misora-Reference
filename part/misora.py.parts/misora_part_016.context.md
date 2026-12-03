# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `16` — lines `7305:1` to `7770:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6362` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._open_fonts_folder`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._open_fonts_folder** (function, L7305–L7315)
  - Signature: `def _open_fonts_folder(self) -> None:`
  - Calls: `MisoraApp.set_status`
- **MisoraApp._adjust_dialogue_font_size** (function, L7317–L7323)
  - Signature: `def _adjust_dialogue_font_size(self, delta: int) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._pick_theme_color** (function, L7325–L7340)
  - Signature: `def _pick_theme_color(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
- **MisoraApp._commit_theme_hex** (function, L7342–L7362)
  - Signature: `def _commit_theme_hex(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp._apply_theme_preset`
- **MisoraApp._apply_theme_preset** (function, L7364–L7385)
  - Signature: `def _apply_theme_preset(self, preset_name: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_theme_hex`
- **MisoraApp._reset_customization_defaults** (function, L7387–L7409)
  - Signature: `def _reset_customization_defaults(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._filter_glossary** (function, L7411–L7424)
  - Signature: `def _filter_glossary(self) -> None:`
  - Calls: `MisoraApp._render_glossary_list`
- **MisoraApp._render_glossary_list** (function, L7426–L7448)
  - Signature: `def _render_glossary_list(self) -> None:`
  - Calls: `enumerate`, `range`, `self._glossary_line_map.clear`, `self.txt_glossary.config`, `self.txt_glossary.delete`, `self.txt_glossary.insert`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_glossary_tab`, `MisoraApp._filter_glossary`, `MisoraApp._on_glossary_click`
- **MisoraApp._on_glossary_click** (function, L7450–L7457)
  - Signature: `def _on_glossary_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._render_glossary_list`
  - Called by: `MisoraApp._on_glossary_double_click`
- **MisoraApp._on_glossary_double_click** (function, L7459–L7462)
  - Signature: `def _on_glossary_double_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_glossary_click`
- **MisoraApp._insert_selected_glossary_tag** (function, L7464–L7477)
  - Signature: `def _insert_selected_glossary_tag(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_insert_ruby`
  - Called by: `MisoraApp._on_glossary_double_click`
- **MisoraApp._insert_text_wrapper** (function, L7479–L7541)
  - Signature: `def _insert_text_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._focus_continuous_box`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._sync_continuous_box_from_widget`
  - Called by: `MisoraApp.apply_ngui_wrapper`
- **MisoraApp.on_insert_ruby** (function, L7543–L7683)
  - Signature: `def on_insert_ruby(self) -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_insert_ruby._update_preview** (function, L7650–L7651)
  - Signature: `def _update_preview(*_args: Any) -> None:`
  - Calls: `lbl_preview.config`, `var_base.get`, `var_ruby.get`
- **MisoraApp.on_insert_ruby._safe_close** (function, L7656–L7659)
  - Signature: `def _safe_close(_event: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp.on_insert_ruby._commit** (function, L7661–L7673)
  - Signature: `def _commit(_event: Optional[tk.Event] = None) -> None:`
  - Calls: `_safe_close`, `self._commit_widget_edit`, `self._get_active_text_widget`, `self._insert_text_wrapper`, `var_base.get`, `var_ruby.get`, `var_ruby.get.strip`
- **MisoraApp._highlight_ngui_tags** (function, L7687–L7718)
  - Signature: `def _highlight_ngui_tags(self) -> None:`
  - Calls: `MisoraApp._apply_overflow_highlights`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._sync_gd_scroll_bounds** (function, L7720–L7731)
  - Signature: `def _sync_gd_scroll_bounds(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `max`, `self.gd_canvas.configure`, `self.gd_canvas.itemconfigure`, `self.gd_canvas.winfo_height`, `self.gd_canvas.winfo_width`, `self.gd_canvas.yview_moveto`, `self.gd_inner.winfo_reqheight`
  - Called by: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._update_views`
- **MisoraApp._on_gd_scrollbar** (function, L7733–L7738)
  - Signature: `def _on_gd_scrollbar(self, *args: Any) -> None:`
  - Calls: `self.gd_canvas.yview`, `self.gd_canvas.yview_moveto`
- **MisoraApp._on_gd_mousewheel** (function, L7740–L7760)
  - Signature: `def _on_gd_mousewheel(self, event: tk.Event) -> Optional[str]:`
  - Calls: `self.gd_canvas.winfo_height`, `self.gd_canvas.yview`, `self.gd_canvas.yview_moveto`, `self.gd_canvas.yview_scroll`, `self.gd_inner.winfo_reqheight`
- **MisoraApp._auto_resize_dialogue_box** (function, L7762–L7769)
  - Signature: `def _auto_resize_dialogue_box(self) -> None:`
  - Calls: `MisoraApp._sync_gd_scroll_bounds`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`

## Nearby declarations
- Previous: `MisoraApp._refresh_custom_fonts` (L7292–L7303)
- Next: `MisoraApp._on_toggle_continuous_view` (L7771–L7826)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 7281–7304
```text

    def _on_custom_font_selected(self) -> None:
        """Select a user-managed custom font from assets/fonts or custom_fonts.txt."""
        if not hasattr(self, "var_custom_font"):
            return
        fam = self.var_custom_font.get().strip()
        if not fam:
            return
        self.prefs["dialogue_font_family"] = fam
        self._apply_theme_and_fonts_live(save=True)

    def _refresh_custom_fonts(self) -> None:
        """Rescan assets/fonts/ for .ttf/.otf and custom_fonts.txt without Admin rights."""
        if not hasattr(self, "font_manager"):
            return
        fams = self.font_manager.refresh()
        if hasattr(self, "cb_custom_font"):
            self.cb_custom_font.configure(values=fams)
        if self.font_manager.load_errors:
            self.set_status(self.font_manager.load_errors[0], is_error=True)
        else:
            self.show_toast(f"Loaded {len(fams)} custom font(s).")
        self._apply_theme_and_fonts_live(save=False)

```

### After — source lines 7771–7794
```text
    def _on_toggle_continuous_view(self) -> None:
        """Switch Game Display between Dialogue mode and Virtualized All Script mode (U-05 / S10)."""
        self._flush_quick_edit_session()
        self._as_highlighted_idx = None
        if self.var_continuous_view.get():
            char_offset = 0
            try:
                target_w = self.txt_box0_summary if self.is_box0_active else self.txt_dialogue
                diff = target_w.count("1.0", "insert", "chars")
                char_offset = max(0, diff[0] if diff else 0)
            except Exception:
                char_offset = 0

            # U-05: Entering All Script removes/disables All Script Preview
            if getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
                self.var_preview_compiled.set(False)
            self._sync_preview_toggle_availability()

            self.gd_scroll_wrap.pack_forget()
            self.continuous_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))
            self._update_top_header_title()
            self._update_views()
            if hasattr(self, "_switch_bottom_tab"):
                self._switch_bottom_tab("quick_edit", flush=False)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
