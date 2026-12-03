# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `9` — lines `4386:1` to `5001:94`
- Parser: `python_ast`; source status: `valid`
- Boundary: `function_statement` → `function_statement`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `8214` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._build_main_panels`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._build_main_panels** (function, L4060–L5637)
  - Signature: `def _build_main_panels(self) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._install_shortcuts_bindtag`, `MisoraApp._is_dark_color`, `MisoraApp._is_light_theme`, `MisoraApp._shift_hex`, `MisoraApp._switch_bottom_tab`, `MisoraApp._switch_dock_tab`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`

## Nearby declarations
- Previous: `MisoraApp._hide_replace_row` (L4046–L4055)
- Next: `MisoraApp._build_main_panels._on_cont_canvas_configure` (L5301–L5310)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 4362–4385
```text
            image=self.ico_box_select_all if self.ico_box_select_all else "",
            compound="none" if self.ico_box_select_all else "left",
            style="Small.TButton",
            width=3 if self.ico_box_select_all else 4,
            command=self._on_select_all_boxes,
        )
        self.ico_box_select_none = self.get_icon("BoxSelectNone", (20, 20), dpi_aware=True)
        self.btn_deselect_all_boxes = ttk.Button(
            gd_header,
            text="None",
            image=self.ico_box_select_none if self.ico_box_select_none else "",
            compound="none" if self.ico_box_select_none else "left",
            style="Small.TButton",
            width=3 if self.ico_box_select_none else 5,
            command=self._on_deselect_all_boxes,
        )
        create_tooltip(self.btn_select_all_boxes, "Select All Boxes — Select all dialogue boxes (excludes Box 0)")
        create_tooltip(self.btn_deselect_all_boxes, "Deselect All Boxes — Clear multi-box selection")

        # Row 1 Right (packed right-to-left): [VIEW group] [MTL] [AI] [Prev] [Next] [Overflow] [Box: N / M]
        self.lbl_box_counter = self._tag_role(
            tk.Label(gd_header, text="Box: 0 / 0", font=("Segoe UI", u_sz), bg=t["bg_panel"], fg=t["fg_muted"]),
            "label_muted"
        )
```

### After — source lines 5002–5025
```text
        self._gd_canvas_win = self.gd_canvas.create_window((0, 0), window=self.gd_inner, anchor="nw")

        self.gd_inner.bind("<Configure>", self._sync_gd_scroll_bounds)
        self.gd_canvas.bind("<Configure>", self._sync_gd_scroll_bounds)
        self.gd_canvas.bind("<MouseWheel>", self._on_gd_mousewheel)
        self.gd_inner.bind("<MouseWheel>", self._on_gd_mousewheel)

        text_container = self._tag_role(tk.Frame(self.gd_inner, bg=t["bg_panel"]), "panel")
        text_container.pack(fill="both", expand=True, padx=6, pady=(2, 10))

        # Pixel-Calibrated Horizontal Ruler for Clean View (S17 / BUG-40, FEAT-09)
        self.ruler_clean = tk.Canvas(
            text_container,
            height=20,
            bg=gutter_bg,
            bd=0,
            highlightthickness=0,
            cursor="arrow",
        )
        self.ruler_clean.bind("<Configure>", lambda e: self._redraw_pixel_rulers())
        if self.show_column_ruler:
            self.ruler_clean.pack(side="top", fill="x", pady=(0, 2))

        self.clean_editor_row = tk.Frame(text_container, bg=t["bg_panel"])
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
