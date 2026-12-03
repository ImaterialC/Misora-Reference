# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `8` — lines `3861:1` to `4385:12`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `function_statement`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `8249` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._build_search_bar`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._build_search_bar** (function, L3861–L4033)
  - Signature: `def _build_search_bar(self) -> None:`
  - Calls: `MisoraApp._hide_replace_row`, `MisoraApp._sync_scope_widgets`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._show_replace_row** (function, L4035–L4044)
  - Signature: `def _show_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid`, `self.btn_replace_all.grid`, `self.lbl_replace.grid`, `self.replace_entry.grid`, `self.replace_spacer.grid`
  - Called by: `MisoraApp.on_show_replace`
- **MisoraApp._hide_replace_row** (function, L4046–L4055)
  - Signature: `def _hide_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid_remove`, `self.btn_replace_all.grid_remove`, `self.lbl_replace.grid_remove`, `self.replace_entry.grid_remove`, `self.replace_spacer.grid_remove`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp.on_show_find`
- **MisoraApp._build_main_panels** (function, L4060–L5637)
  - Signature: `def _build_main_panels(self) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._install_shortcuts_bindtag`, `MisoraApp._is_dark_color`, `MisoraApp._is_light_theme`, `MisoraApp._shift_hex`, `MisoraApp._switch_bottom_tab`, `MisoraApp._switch_dock_tab`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`

## Nearby declarations
- Previous: `MisoraApp._build_menu` (L3441–L3856)
- Next: `MisoraApp._build_main_panels._on_cont_canvas_configure` (L5301–L5310)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 3837–3860
```text
            selectcolor=t["misora_pink"],
        )
        self.debug_safety_menu.add_command(
            label="XUAT Cleanup & Archive Settings...",
            command=self._on_xuat_cleanup_settings_dialog,
        )
        self.debug_menu.add_cascade(label="Safety", menu=self.debug_safety_menu)
        self._all_menus.append(self.debug_safety_menu)

        menubar.add_cascade(label="Debug", menu=self.debug_menu)
        self._all_menus.append(self.debug_menu)

        help_menu = tk.Menu(menubar, tearoff=0, bg=t["bg_panel"], fg=panel_fg, activebackground=t["misora_pink"], activeforeground=accent_fg)
        help_menu.add_command(label="Support the Creator...", command=self.on_support_me)
        help_menu.add_separator()
        help_menu.add_command(label="About Misora: Story Editor", command=self.on_about)
        menubar.add_cascade(label="Help", menu=help_menu)
        self._all_menus.append(help_menu)

        self.config(menu=menubar)

    # -------------------------------------------------------------------------
    # Search & Replace Bar (Collapsible Notepad++ Style)
    # -------------------------------------------------------------------------
```

### After — source lines 4386–4409
```text
        self.lbl_box_counter.pack(side="right", padx=(4, 0))

        self.lbl_char_overflow = tk.Label(
            gd_header,
            text=f"0/{DIALOGUE_MAX_DIGITS}d · 1/{DIALOGUE_MAX_LINES}L",
            font=("Segoe UI", max(8, u_sz - 1)),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
        )
        self.lbl_char_overflow.pack(side="right", padx=(4, 2))
        create_tooltip(
            self.lbl_char_overflow,
            f"Native {DIALOGUE_MAX_DIGITS}d x {DIALOGUE_MAX_LINES} dialogue rule: <= {DIALOGUE_MAX_DIGITS} digit-widths without linebreak AND < {DIALOGUE_MAX_LINES} linebreaks (<= {DIALOGUE_MAX_LINES} lines).\n"
            "Line widths measured in the active editor font against a fixed reference boundary calibrated to the in-game box (NGUI tags excluded)."
        )

        self.ico_next = self.get_icon("nav_next", (14, 14))
        self.btn_next = ttk.Button(gd_header, text="Next ", image=self.ico_next, compound="right", style="Nav.TButton", command=self.on_next_box)
        self.btn_next.pack(side="right", padx=(1, 0))
        create_tooltip(self.btn_next, "Next Dialogue Box (Alt+Right / Alt+Down)")

        self.ico_prev = self.get_icon("nav_prev", (14, 14))
        self.btn_prev = ttk.Button(gd_header, text=" Prev", image=self.ico_prev, compound="left", style="Nav.TButton", command=self.on_prev_box)
        self.btn_prev.pack(side="right", padx=(2, 1))
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
