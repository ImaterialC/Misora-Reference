# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `17` — lines `7771:1` to `8274:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6544` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_toggle_continuous_view`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_toggle_continuous_view** (function, L7771–L7826)
  - Signature: `def _on_toggle_continuous_view(self) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_bottom_tab`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`
  - Called by: `MisoraApp.__init__`, `MisoraApp._on_as_box0_double_click`, `MisoraApp._on_as_card_double_click`, `MisoraApp._toggle_continuous_shortcut`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`
- **MisoraApp._build_status_bar** (function, L7831–L7871)
  - Signature: `def _build_status_bar(self) -> None:`
  - Calls: `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._get_active_text_widget** (function, L7873–L7902)
  - Signature: `def _get_active_text_widget(self) -> Optional[tk.Text]:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._on_misora_shortcut`, `MisoraApp.apply_ngui_wrapper`
- **MisoraApp._get_card_text_widget** (function, L7904–L7918)
  - Signature: `def _get_card_text_widget(self, box_idx: int) -> "tk.Text":`
  - Calls: `get`, `hasattr`, `w.winfo_exists`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_text_copy`, `MisoraApp.on_text_cut`, `MisoraApp.on_text_paste`
- **MisoraApp._install_shortcuts_bindtag** (function, L7920–L7927)
  - Signature: `def _install_shortcuts_bindtag(self, widget: tk.Widget) -> None:`
  - Calls: `list`, `tuple`, `widget.bindtags`
  - Called by: `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`
- **MisoraApp._on_misora_shortcut** (function, L7929–L8053)
  - Signature: `def _on_misora_shortcut(self, event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp._get_active_text_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._shortcut_wrap`, `MisoraApp.on_box_copy`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_import_script`, `MisoraApp.on_insert_playername` (+13 more)
- **MisoraApp._show_csif_paste_chooser** (function, L8055–L8194)
  - Signature: `def _show_csif_paste_chooser(self, clip_text: str) -> Optional[str]:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._handle_editor_csif_paste`
- **MisoraApp._show_csif_paste_chooser._choose** (function, L8066–L8072)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `dlg.destroy`, `dlg.grab_release`
- **MisoraApp._handle_editor_csif_paste** (function, L8196–L8212)
  - Signature: `def _handle_editor_csif_paste(self, widget: tk.Widget, clip_text: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._show_csif_paste_chooser`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`
- **MisoraApp._bind_shortcuts** (function, L8214–L8273)
  - Signature: `def _bind_shortcuts(self) -> None:`
  - Calls: `MisoraApp._install_shortcuts_bindtag`
  - Called by: `MisoraApp.__init__`

## Nearby declarations
- Previous: `MisoraApp._auto_resize_dialogue_box` (L7762–L7769)
- Next: `MisoraApp._toggle_continuous_shortcut` (L8275–L8277)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 7747–7770
```text

        delta = -1 if event.delta > 0 else 1
        top, bottom = self.gd_canvas.yview()
        if delta < 0 and top <= 0.0:
            self.gd_canvas.yview_moveto(0.0)
            return "break"
        if delta > 0 and bottom >= 1.0:
            return "break"

        self.gd_canvas.yview_scroll(delta * 2, "units")
        new_top, _ = self.gd_canvas.yview()
        if new_top < 0.0:
            self.gd_canvas.yview_moveto(0.0)
        return "break"

    def _auto_resize_dialogue_box(self) -> None:
        """Adjust dialogue editor line height to logical lines (horizontal scroll handles wide wrap='none' lines)."""
        content = self.txt_dialogue.get("1.0", "end-1c")
        lines = content.split("\n")
        target_lines = max(7, min(32, len(lines) + 1))
        self.txt_dialogue.configure(height=target_lines)
        self.gd_inner.update_idletasks()
        self._sync_gd_scroll_bounds()

```

### After — source lines 8275–8298
```text
    def _toggle_continuous_shortcut(self) -> None:
        self.var_continuous_view.set(not self.var_continuous_view.get())
        self._on_toggle_continuous_view()

    def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+H (Find & Replace bar) returning 'break' (HYG-07)."""
        self.on_show_replace()
        return "break"

    def _on_ctrl_f(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+F (Find bar) returning 'break'."""
        self.on_show_find()
        return "break"

    def _on_ctrl_shift_f(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+Shift+F (Find in files) returning 'break'."""
        self.on_show_find_in_files()
        return "break"

    # -------------------------------------------------------------------------
    # Document Loading & Box Display (Page Mode + Continuous Stream Mode)
    # -------------------------------------------------------------------------
    def _clear_hidden_box0_widgets(self) -> None:
        """Clear stale Box 0 widgets and move focus off them when Box 0 is hidden/inactive (T-15)."""
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
