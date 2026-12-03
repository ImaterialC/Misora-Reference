# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `14` — lines `6338:1` to `6829:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `section_comment`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6229` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._apply_active_ribbon_color`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._apply_active_ribbon_color** (function, L6338–L6340)
  - Signature: `def _apply_active_ribbon_color(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
- **MisoraApp._apply_active_ribbon_gradient** (function, L6342–L6345)
  - Signature: `def _apply_active_ribbon_gradient(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
- **MisoraApp.on_open_color_picker** (function, L6347–L6360)
  - Signature: `def on_open_color_picker(self) -> None:`
  - Calls: `NguiColorPickerPopup`, `self._color_picker_win.focus_set`, `self._color_picker_win.lift`, `self._color_picker_win.winfo_exists`, `self.logger.info`
- **MisoraApp.apply_ngui_wrapper** (function, L6362–L6383)
  - Signature: `def apply_ngui_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_active_text_widget`, `MisoraApp._insert_text_wrapper`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._apply_active_ribbon_color`, `MisoraApp._apply_active_ribbon_gradient`, `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._shortcut_wrap`, `MisoraApp.on_insert_playername`
- **MisoraApp._sync_preview_toggle_availability** (function, L6385–L6400)
  - Signature: `def _sync_preview_toggle_availability(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.cb_compiled.config`, `self.cb_compiled.winfo_exists`, `self.var_continuous_view.get`, `self.var_preview_compiled.get`, `self.var_preview_compiled.set`, `self.view_menu.entryconfig`
  - Called by: `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._update_views`
- **MisoraApp._update_top_header_title** (function, L6402–L6412)
  - Signature: `def _update_top_header_title(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.lbl_gd_title.config`, `self.var_continuous_view.get`, `self.var_preview_compiled.get`
  - Called by: `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp.open_project`
- **MisoraApp._on_toggle_ngui_ribbon** (function, L6414–L6431)
  - Signature: `def _on_toggle_ngui_ribbon(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._save_user_prefs`
- **MisoraApp._on_dialogue_preview_configure** (function, L6433–L6442)
  - Signature: `def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:`
  - Calls: `hasattr`, `self.dialogue_preview_canvas.bbox`, `self.dialogue_preview_canvas.configure`, `self.dialogue_preview_canvas.winfo_exists`
- **MisoraApp._hide_dialogue_preview_and_restore_editor** (function, L6444–L6453)
  - Signature: `def _hide_dialogue_preview_and_restore_editor(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._update_views`
- **MisoraApp._render_dialogue_preview_frame** (function, L6455–L6591)
  - Signature: `def _render_dialogue_preview_frame(self, speaker: str, raw_text: str) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_measure_font`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_views`
- **MisoraApp._on_toggle_preview_compiled** (function, L6593–L6657)
  - Signature: `def _on_toggle_preview_compiled(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`
- **MisoraApp._get_or_create_compiled_style_tag** (function, L6659–L6693)
  - Signature: `def _get_or_create_compiled_style_tag( self, widget: tk.Text, bold: bool, italic: bool, underline: bool, strike: bool, sub_mode: int, fg_color: Optional[str], font_scale: float = 1.0, ) -> str:`
  - Calls: `fg_color.lower`, `getattr`, `int`, `max`, `round`, `self.prefs.get`, `widget.tag_configure`, `widget.tag_names`
- **MisoraApp._insert_compiled_ngui_text** (function, L6695–L6828)
  - Signature: `def _insert_compiled_ngui_text( self, widget: tk.Text, insert_pos: str, raw_text: str, base_tags: Tuple[str, ...] = (), ) -> None:`
  - Calls: `MisoraApp._insert_compiled_ngui_text.emit_styled_run`
  - Called by: `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._insert_compiled_ngui_text.emit_styled_run** (function, L6715–L6746)
  - Signature: `def emit_styled_run(chunk: str) -> None:`
  - Calls: `chunk.replace`, `enumerate`, `int`, `len`, `max`, `round`, `self._get_or_create_compiled_style_tag`, `widget.insert`
  - Called by: `MisoraApp._insert_compiled_ngui_text`

## Nearby declarations
- Previous: `MisoraApp._set_ribbon_colors` (L6327–L6336)
- Next: `MisoraApp._build_side_drawer` (L6833–L6895)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 6314–6337
```text
    # -------------------------------------------------------------------------
    def _shortcut_wrap(self, open_tag: str, close_tag: str) -> str:
        self.apply_ngui_wrapper(open_tag, close_tag)
        return "break"

    def _shortcut_undo(self) -> str:
        self.on_undo()
        return "break"

    def _shortcut_redo(self) -> str:
        self.on_redo()
        return "break"

    def _set_ribbon_colors(self, primary_hex: str, secondary_hex: str) -> None:
        if HEX_COLOR_RE.match(primary_hex):
            self._active_ngui_color = primary_hex.lower()
            if hasattr(self, "btn_ribbon_swatch"):
                self.btn_ribbon_swatch.configure(
                    bg=self._active_ngui_color,
                    activebackground=self._active_ngui_color,
                )
        if HEX_COLOR_RE.match(secondary_hex):
            self._active_ngui_grad_end = secondary_hex.lower()

```

### After — source lines 6830–6853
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
