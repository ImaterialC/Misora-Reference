# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `9` — lines `3883:1` to `4361:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `function_statement`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7594` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._build_search_bar`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._build_search_bar** (function, L3883–L4055)
  - Signature: `def _build_search_bar(self) -> None:`
  - Calls: `MisoraApp._hide_replace_row`, `MisoraApp._sync_scope_widgets`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._show_replace_row** (function, L4057–L4066)
  - Signature: `def _show_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid`, `self.btn_replace_all.grid`, `self.lbl_replace.grid`, `self.replace_entry.grid`, `self.replace_spacer.grid`
  - Called by: `MisoraApp.on_show_replace`
- **MisoraApp._hide_replace_row** (function, L4068–L4077)
  - Signature: `def _hide_replace_row(self) -> None:`
  - Calls: `hasattr`, `self.btn_replace.grid_remove`, `self.btn_replace_all.grid_remove`, `self.lbl_replace.grid_remove`, `self.replace_entry.grid_remove`, `self.replace_spacer.grid_remove`
  - Called by: `MisoraApp._build_search_bar`, `MisoraApp.on_show_find`
- **MisoraApp._build_main_panels** (function, L4082–L5659)
  - Signature: `def _build_main_panels(self) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._install_shortcuts_bindtag`, `MisoraApp._is_dark_color`, `MisoraApp._is_light_theme`, `MisoraApp._shift_hex`, `MisoraApp._switch_bottom_tab`, `MisoraApp._switch_dock_tab`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`

## Nearby declarations
- Previous: `MisoraApp._build_menu` (L3463–L3878)
- Next: `MisoraApp._build_main_panels._on_cont_canvas_configure` (L5323–L5332)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 3859–3882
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

### After — source lines 4362–4385
```text
        self.var_dialogue_box_sel = tk.BooleanVar(master=self, value=False)
        self.cb_dialogue_select = self._tag_role(
            tk.Checkbutton(
                gd_header,
                text="Select Box",
                variable=self.var_dialogue_box_sel,
                command=self._on_dialogue_box_sel_toggle,
                font=("Segoe UI", max(8, u_sz - 2)),
                bg=t["bg_panel"],
                fg=t["fg_text"],
                activebackground=t["bg_panel"],
                selectcolor=t["bg_editor"],
                bd=0,
                cursor="hand2",
            ),
            "check_panel"
        )
        create_tooltip(self.cb_dialogue_select, "Select Active Box — Include or exclude the active box in multi-box actions")
        self.ico_box_select_all = self.get_icon("BoxSelectAll", (20, 20), dpi_aware=True)
        self.btn_select_all_boxes = ttk.Button(
            gd_header,
            text="All",
            image=self.ico_box_select_all if self.ico_box_select_all else "",
            compound="none" if self.ico_box_select_all else "left",
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
