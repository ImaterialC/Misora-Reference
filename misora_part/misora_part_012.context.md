# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `12` — lines `6219:1` to `6807:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `section_comment`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7568` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_toggle_column_ruler`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_toggle_column_ruler** (function, L6219–L6249)
  - Signature: `def _on_toggle_column_ruler(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp.show_toast`
- **MisoraApp._update_gutter_clean** (function, L6251–L6264)
  - Signature: `def _update_gutter_clean(self) -> None:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._update_views`
- **MisoraApp._sync_continuous_gutter_scroll** (function, L6266–L6272)
  - Signature: `def _sync_continuous_gutter_scroll(self, *args) -> None:`
  - Calls: `hasattr`, `self.gutter_cont.yview_moveto`
- **MisoraApp._on_continuous_vscroll** (function, L6274–L6281)
  - Signature: `def _on_continuous_vscroll(self, *args) -> None:`
  - Calls: `hasattr`, `self.gutter_cont.yview`, `self.txt_continuous.yview`
- **MisoraApp._highlight_secret_whitespace** (function, L6283–L6288)
  - Signature: `def _highlight_secret_whitespace(self, text_widget: tk.Text) -> None:`
  - Calls: `text_widget.tag_remove`
  - Called by: `MisoraApp._update_views`
- **MisoraApp._shortcut_wrap** (function, L6293–L6295)
  - Signature: `def _shortcut_wrap(self, open_tag: str, close_tag: str) -> str:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._shortcut_undo** (function, L6297–L6299)
  - Signature: `def _shortcut_undo(self) -> str:`
  - Calls: `MisoraApp.on_undo`
- **MisoraApp._shortcut_redo** (function, L6301–L6303)
  - Signature: `def _shortcut_redo(self) -> str:`
  - Calls: `MisoraApp.on_redo`
- **MisoraApp._set_ribbon_colors** (function, L6305–L6314)
  - Signature: `def _set_ribbon_colors(self, primary_hex: str, secondary_hex: str) -> None:`
  - Calls: `HEX_COLOR_RE.match`, `hasattr`, `primary_hex.lower`, `secondary_hex.lower`, `self.btn_ribbon_swatch.configure`
- **MisoraApp._apply_active_ribbon_color** (function, L6316–L6318)
  - Signature: `def _apply_active_ribbon_color(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
- **MisoraApp._apply_active_ribbon_gradient** (function, L6320–L6323)
  - Signature: `def _apply_active_ribbon_gradient(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
- **MisoraApp.on_open_color_picker** (function, L6325–L6338)
  - Signature: `def on_open_color_picker(self) -> None:`
  - Calls: `NguiColorPickerPopup`, `self._color_picker_win.focus_set`, `self._color_picker_win.lift`, `self._color_picker_win.winfo_exists`, `self.logger.info`
- **MisoraApp.apply_ngui_wrapper** (function, L6340–L6361)
  - Signature: `def apply_ngui_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_active_text_widget`, `MisoraApp._insert_text_wrapper`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._apply_active_ribbon_color`, `MisoraApp._apply_active_ribbon_gradient`, `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._shortcut_wrap`, `MisoraApp.on_insert_playername`
- **MisoraApp._sync_preview_toggle_availability** (function, L6363–L6378)
  - Signature: `def _sync_preview_toggle_availability(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.cb_compiled.config`, `self.cb_compiled.winfo_exists`, `self.var_continuous_view.get`, `self.var_preview_compiled.get`, `self.var_preview_compiled.set`, `self.view_menu.entryconfig`
  - Called by: `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._update_views`
- **MisoraApp._update_top_header_title** (function, L6380–L6390)
  - Signature: `def _update_top_header_title(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.lbl_gd_title.config`, `self.var_continuous_view.get`, `self.var_preview_compiled.get`
  - Called by: `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp.open_project`
- **MisoraApp._on_toggle_ngui_ribbon** (function, L6392–L6409)
  - Signature: `def _on_toggle_ngui_ribbon(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._save_user_prefs`
- **MisoraApp._on_dialogue_preview_configure** (function, L6411–L6420)
  - Signature: `def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:`
  - Calls: `hasattr`, `self.dialogue_preview_canvas.bbox`, `self.dialogue_preview_canvas.configure`, `self.dialogue_preview_canvas.winfo_exists`
- **MisoraApp._hide_dialogue_preview_and_restore_editor** (function, L6422–L6431)
  - Signature: `def _hide_dialogue_preview_and_restore_editor(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._update_views`
- **MisoraApp._render_dialogue_preview_frame** (function, L6433–L6569)
  - Signature: `def _render_dialogue_preview_frame(self, speaker: str, raw_text: str) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_measure_font`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_views`
- **MisoraApp._on_toggle_preview_compiled** (function, L6571–L6635)
  - Signature: `def _on_toggle_preview_compiled(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`
- **MisoraApp._get_or_create_compiled_style_tag** (function, L6637–L6671)
  - Signature: `def _get_or_create_compiled_style_tag( self, widget: tk.Text, bold: bool, italic: bool, underline: bool, strike: bool, sub_mode: int, fg_color: Optional[str], font_scale: float = 1.0, ) -> str:`
  - Calls: `fg_color.lower`, `getattr`, `int`, `max`, `round`, `self.prefs.get`, `widget.tag_configure`, `widget.tag_names`
- **MisoraApp._insert_compiled_ngui_text** (function, L6673–L6806)
  - Signature: `def _insert_compiled_ngui_text( self, widget: tk.Text, insert_pos: str, raw_text: str, base_tags: Tuple[str, ...] = (), ) -> None:`
  - Calls: `MisoraApp._insert_compiled_ngui_text.emit_styled_run`
  - Called by: `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run** (function, L6693–L6724)
  - Signature: `def emit_styled_run(chunk: str) -> None:`
  - Calls: `chunk.replace`, `enumerate`, `int`, `len`, `max`, `round`, `self._get_or_create_compiled_style_tag`, `widget.insert`
  - Called by: `MisoraApp._insert_compiled_ngui_text`

## Nearby declarations
- Previous: `MisoraApp._on_toggle_line_numbers` (L6166–L6217)
- Next: `MisoraApp._build_side_drawer` (L6811–L6873)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 6195–6218
```text
                                gutter.pack(side="left", fill="y", padx=(0, 2))
                    else:
                        if self._is_widget_packed(gutter):
                            gutter.pack_forget()

        # Plain text fallback gutter
        if hasattr(self, "gutter_cont") and hasattr(self, "txt_continuous"):
            if visible and self._is_widget_packed(self.txt_continuous) and not self._is_widget_packed(self.gutter_cont):
                try:
                    self.gutter_cont.pack(before=self.txt_continuous, side="left", fill="y", padx=(0, 2))
                except Exception:
                    self.gutter_cont.pack(side="left", fill="y", padx=(0, 2))
            elif not visible and self._is_widget_packed(self.gutter_cont):
                self.gutter_cont.pack_forget()

        if hasattr(self, "cont_canvas"):
            self.cont_canvas.configure(scrollregion=self.cont_canvas.bbox("all"))
        if hasattr(self, "gd_inner"):
            self.gd_inner.update_idletasks()
            self._sync_gd_scroll_bounds()
        self._redraw_pixel_rulers()
        self.show_toast(f"Line numbers {'enabled' if visible else 'hidden'}")
        self._save_user_prefs(silent=True)

```

### After — source lines 6808–6831
```text
    # -------------------------------------------------------------------------
    # Embedded Side Drawer: Customization & NGUI Glossary Help
    # -------------------------------------------------------------------------
    def _build_side_drawer(self) -> None:
        """Build dockable right-hand side panel for Display Customization & NGUI Glossary."""
        t = self.theme
        self.side_drawer = self._tag_role(tk.Frame(self.h_paned, bg=t["bg_panel"]), "panel")

        drawer_top = self._tag_role(tk.Frame(self.side_drawer, bg=t["bg_panel"]), "panel")
        drawer_top.pack(fill="x", padx=6, pady=(6, 4))

        self.btn_tab_customize = ttk.Button(
            drawer_top,
            text="Customize",
            style="Pink.TButton",
            command=lambda: self._switch_side_drawer_tab("customize"),
        )
        self.btn_tab_customize.pack(side="left", padx=(0, 4))

        self.btn_tab_glossary = ttk.Button(
            drawer_top,
            text="NGUI Glossary",
            style="TButton",
            command=lambda: self._switch_side_drawer_tab("glossary"),
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
