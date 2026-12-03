# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `14` — lines `7303:1` to `7808:82`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6973` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._pick_theme_color`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._pick_theme_color** (function, L7303–L7318)
  - Signature: `def _pick_theme_color(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
- **MisoraApp._commit_theme_hex** (function, L7320–L7340)
  - Signature: `def _commit_theme_hex(self, key: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._detect_active_preset_name`, `MisoraApp._shift_hex`
  - Called by: `MisoraApp._apply_theme_preset`
- **MisoraApp._apply_theme_preset** (function, L7342–L7363)
  - Signature: `def _apply_theme_preset(self, preset_name: str) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_theme_hex`
- **MisoraApp._reset_customization_defaults** (function, L7365–L7387)
  - Signature: `def _reset_customization_defaults(self) -> None:`
  - Calls: `MisoraApp._apply_theme_and_fonts_live`
- **MisoraApp._filter_glossary** (function, L7389–L7402)
  - Signature: `def _filter_glossary(self) -> None:`
  - Calls: `MisoraApp._render_glossary_list`
- **MisoraApp._render_glossary_list** (function, L7404–L7426)
  - Signature: `def _render_glossary_list(self) -> None:`
  - Calls: `enumerate`, `range`, `self._glossary_line_map.clear`, `self.txt_glossary.config`, `self.txt_glossary.delete`, `self.txt_glossary.insert`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_glossary_tab`, `MisoraApp._filter_glossary`, `MisoraApp._on_glossary_click`
- **MisoraApp._on_glossary_click** (function, L7428–L7435)
  - Signature: `def _on_glossary_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._render_glossary_list`
  - Called by: `MisoraApp._on_glossary_double_click`
- **MisoraApp._on_glossary_double_click** (function, L7437–L7440)
  - Signature: `def _on_glossary_double_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_glossary_click`
- **MisoraApp._insert_selected_glossary_tag** (function, L7442–L7455)
  - Signature: `def _insert_selected_glossary_tag(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_insert_ruby`
  - Called by: `MisoraApp._on_glossary_double_click`
- **MisoraApp._insert_text_wrapper** (function, L7457–L7519)
  - Signature: `def _insert_text_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._focus_continuous_box`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._sync_continuous_box_from_widget`
  - Called by: `MisoraApp.apply_ngui_wrapper`
- **MisoraApp.on_insert_ruby** (function, L7521–L7661)
  - Signature: `def on_insert_ruby(self) -> None:`
  - Calls: `MisoraApp._find_continuous_box_at_index`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._insert_selected_glossary_tag`, `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_insert_ruby._update_preview** (function, L7628–L7629)
  - Signature: `def _update_preview(*_args: Any) -> None:`
  - Calls: `lbl_preview.config`, `var_base.get`, `var_ruby.get`
- **MisoraApp.on_insert_ruby._safe_close** (function, L7634–L7637)
  - Signature: `def _safe_close(_event: Optional[tk.Event] = None) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp.on_insert_ruby._commit** (function, L7639–L7651)
  - Signature: `def _commit(_event: Optional[tk.Event] = None) -> None:`
  - Calls: `_safe_close`, `self._commit_widget_edit`, `self._get_active_text_widget`, `self._insert_text_wrapper`, `var_base.get`, `var_ruby.get`, `var_ruby.get.strip`
- **MisoraApp._highlight_ngui_tags** (function, L7665–L7696)
  - Signature: `def _highlight_ngui_tags(self) -> None:`
  - Calls: `MisoraApp._apply_overflow_highlights`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._sync_gd_scroll_bounds** (function, L7698–L7709)
  - Signature: `def _sync_gd_scroll_bounds(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `max`, `self.gd_canvas.configure`, `self.gd_canvas.itemconfigure`, `self.gd_canvas.winfo_height`, `self.gd_canvas.winfo_width`, `self.gd_canvas.yview_moveto`, `self.gd_inner.winfo_reqheight`
  - Called by: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._update_views`
- **MisoraApp._on_gd_scrollbar** (function, L7711–L7716)
  - Signature: `def _on_gd_scrollbar(self, *args: Any) -> None:`
  - Calls: `self.gd_canvas.yview`, `self.gd_canvas.yview_moveto`
- **MisoraApp._on_gd_mousewheel** (function, L7718–L7738)
  - Signature: `def _on_gd_mousewheel(self, event: tk.Event) -> Optional[str]:`
  - Calls: `self.gd_canvas.winfo_height`, `self.gd_canvas.yview`, `self.gd_canvas.yview_moveto`, `self.gd_canvas.yview_scroll`, `self.gd_inner.winfo_reqheight`
- **MisoraApp._auto_resize_dialogue_box** (function, L7740–L7747)
  - Signature: `def _auto_resize_dialogue_box(self) -> None:`
  - Calls: `MisoraApp._sync_gd_scroll_bounds`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._on_toggle_continuous_view** (function, L7749–L7804)
  - Signature: `def _on_toggle_continuous_view(self) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_bottom_tab`, `MisoraApp._sync_preview_toggle_availability`, `MisoraApp._update_top_header_title`, `MisoraApp._update_views`
  - Called by: `MisoraApp.__init__`, `MisoraApp._on_as_box0_double_click`, `MisoraApp._on_as_card_double_click`, `MisoraApp._toggle_continuous_shortcut`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`

## Nearby declarations
- Previous: `MisoraApp._adjust_dialogue_font_size` (L7295–L7301)
- Next: `MisoraApp._build_status_bar` (L7809–L7849)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 7279–7302
```text
        else:
            self.show_toast(f"Loaded {len(fams)} custom font(s).")
        self._apply_theme_and_fonts_live(save=False)

    def _open_fonts_folder(self) -> None:
        """Create assets/fonts/ if missing and open it in the file explorer."""
        fonts_dir = SCRIPT_DIR / "assets" / "fonts"
        try:
            fonts_dir.mkdir(parents=True, exist_ok=True)
            if sys.platform == "win32":
                os.startfile(str(fonts_dir))
            else:
                self.set_status(f"Fonts folder: {fonts_dir}")
        except Exception as exc:
            self.set_status(f"Could not open fonts folder: {exc}", is_error=True)

    def _adjust_dialogue_font_size(self, delta: int) -> None:
        cur = int(self.prefs["dialogue_font_size"])
        new_sz = max(8, min(28, cur + delta))
        self.prefs["dialogue_font_size"] = new_sz
        if hasattr(self, "var_dlg_font_sz"):
            self.var_dlg_font_sz.set(new_sz)
        self._apply_theme_and_fonts_live(save=True)

```

### After — source lines 7809–7832
```text
    def _build_status_bar(self) -> None:
        t = self.theme
        action_bar = self._tag_role(
            tk.Frame(self, bg=t["bg_panel"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "panel_box"
        )
        action_bar.pack(fill="x", padx=8, pady=(0, 6))

        self.ico_save = self.get_icon("save", (15, 15))
        self.btn_save = ttk.Button(action_bar, text=" Save File / Patch Bundle (Ctrl+Shift+S)", image=self.ico_save, compound="left", style="Pink.TButton", command=self.on_save)
        self.btn_save.pack(side="right", padx=4)
        create_tooltip(
            self.btn_save,
            "Save active story file / patch bundle & sync XUAT (Ctrl+Shift+S). Use Ctrl+S to save the .misora project.",
        )

        self.ico_revert = self.get_icon("revert", (15, 15))
        self.btn_revert = ttk.Button(action_bar, text=" Revert Box", image=self.ico_revert, compound="left", style="TButton", command=self.on_revert_box)
        self.btn_revert.pack(side="right", padx=4)
        create_tooltip(self.btn_revert, "Revert Box — Discard unsaved edits on the active dialogue box")

        self.var_sync_xuat = tk.BooleanVar(master=self, value=True)
        self.cb_sync_xuat = ttk.Checkbutton(
            action_bar,
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
