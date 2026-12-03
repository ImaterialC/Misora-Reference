# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `7` — lines `3438:1` to `3860:82`
- Parser: `python_ast`; source status: `valid`
- Boundary: `section_comment` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6178` (heuristic only)

## Enclosing scope
- `MisoraApp`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._build_menu** (function, L3441–L3856)
  - Signature: `def _build_menu(self) -> None:`
  - Calls: `MisoraApp._sync_external_editor_menu`
  - Called by: `MisoraApp.__init__`

## Nearby declarations
- Previous: `MisoraApp._apply_styles._configure_toggle_style` (L3133–L3179)
- Next: `MisoraApp._build_search_bar` (L3861–L4033)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 3414–3437
```text
            foreground=tree_fg,
            font=("Segoe UI", u_sz),
            rowheight=max(20, u_sz * 2),
        )
        style.map(
            "Treeview",
            background=[("selected", sel_bg)],
            foreground=[("selected", sel_fg)],
        )

        style.configure(
            "Treeview.Heading",
            background=heading_bg,
            foreground=heading_fg,
            font=("Segoe UI", u_sz, "bold"),
            relief="raised",
            borderwidth=1,
        )
        style.map(
            "Treeview.Heading",
            background=[("active", heading_hover)],
            foreground=[("active", heading_fg_hover)],
        )

```

### After — source lines 3861–3884
```text
    def _build_search_bar(self) -> None:
        t = self.theme
        self.search_frame = self._tag_role(
            tk.Frame(self, bg=t["bg_panel"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "panel_box"
        )
        self.search_frame.pack(fill="x", padx=8, pady=(6, 4))
        # Start collapsed — Ctrl+F will show it; build it packed then immediately hide
        self.search_frame.pack_forget()
        self._search_bar_visible = False

        self.search_grid = self._tag_role(tk.Frame(self.search_frame, bg=t["bg_panel"]), "panel")
        self.search_grid.pack(fill="x", padx=8, pady=4)

        self.search_grid.columnconfigure(0, weight=0)
        self.search_grid.columnconfigure(1, weight=1)
        self.search_grid.columnconfigure(2, weight=0, uniform="search_btn")
        self.search_grid.columnconfigure(3, weight=0, uniform="search_btn")
        self.search_grid.columnconfigure(4, weight=0)
        self.search_grid.rowconfigure(0, uniform="search_row", pad=2)
        self.search_grid.rowconfigure(1, uniform="search_row", pad=2)

        # Row 0: Find
        self.lbl_find = self._tag_role(
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
