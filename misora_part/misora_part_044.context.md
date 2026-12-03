# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `44` — lines `21005:1` to `21535:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6392` (heuristic only)

## Enclosing scope
- `ImportFromXUATDialog`
- `ImportFromXUATDialog._on_group_select_all`

## Declarations overlapping this part
- **ImportFromXUATDialog** (class, L20627–L22017)
  - Signature: `class ImportFromXUATDialog`
- **ImportFromXUATDialog._on_group_select_all** (function, L21005–L21022)
  - Signature: `def _on_group_select_all(self, group_key: str) -> None:`
  - Calls: `ImportFromXUATDialog._get_group_rows`, `ImportFromXUATDialog._update_group_header_state`
- **ImportFromXUATDialog._update_group_header_state** (function, L21024–L21075)
  - Signature: `def _update_group_header_state(self, group_key: str) -> None:`
  - Calls: `ImportFromXUATDialog._get_group_rows`
  - Called by: `ImportFromXUATDialog._on_group_select_all`, `ImportFromXUATDialog._populate_rows`
- **ImportFromXUATDialog._create_paired_box_row** (function, L21077–L21341)
  - Signature: `def _create_paired_box_row( self, *, row_list: List[Dict[str, Any]], header_text: str, left_label: str, right_label: str, left_text: str, lookup: XuatLookupResult, cand_idx: int, lines: int, is_locked: bool, lock_badg...`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`, `ImportFromXUATDialog._bind_paired_box_events`, `_ReplaceRowProxy.pack`
  - Called by: `ImportFromXUATDialog._populate_rows`
- **ImportFromXUATDialog._create_paired_box_row._on_skip_changed** (function, L21308–L21310)
  - Signature: `def _on_skip_changed(*_args, gk: str = group_key) -> None:`
  - Calls: `self._update_group_header_state`
- **ImportFromXUATDialog._populate_rows** (function, L21343–L21534)
  - Signature: `def _populate_rows(self) -> None:`
  - Calls: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._create_paired_box_row`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._make_tristate_group_header`, `ImportFromXUATDialog._norm_file_str`, `ImportFromXUATDialog._on_rows_configure`, `ImportFromXUATDialog._set_filter`, `ImportFromXUATDialog._update_group_header_state`, `_ReplaceRowProxy.pack`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - Called by: `ImportFromXUATDialog.__init__`

## Nearby declarations
- Previous: `ImportFromXUATDialog._make_tristate_group_header` (L20971–L21003)
- Next: `ImportFromXUATDialog._bind_paired_box_events` (L21536–L21580)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 20981–21004
```text
            anchor="w",
        ).pack(side="left")

        none_ico = self._group_select_icons.get("none")
        btn_group_sel = ttk.Button(
            hdr,
            text="Select All",
            image=none_ico if none_ico else "",
            compound="none" if none_ico else "left",
            style="Small.TButton",
            width=3 if none_ico else 14,
            command=lambda gk=group_key: self._on_group_select_all(gk),
        )
        setattr(btn_group_sel, "_state_icons", dict(self._group_select_icons))
        btn_group_sel.pack(side="right", padx=(4, 2))
        create_tooltip(
            btn_group_sel,
            "No items selected — click to select all eligible rows in group (all filters)",
        )
        self._group_select_buttons[group_key] = btn_group_sel
        self._group_select_states[group_key] = "none"
        self._bind_mousewheel_recursive(hdr)
        return hdr

```

### After — source lines 21536–21559
```text
    def _bind_paired_box_events(self, txt: tk.Text, has_v: bool, has_h: bool) -> None:
        """Focus-gated inner vertical wheel & horizontal Shift+Wheel/drag; outer scroll otherwise."""
        def _on_press(event: tk.Event) -> None:
            self._focused_box_widget = txt
            try:
                txt.focus_set()
                if has_h:
                    txt.scan_mark(event.x, event.y)
            except Exception:
                pass

        def _on_drag(event: tk.Event) -> None:
            if self._focused_box_widget is txt and has_h:
                try:
                    txt.scan_dragto(event.x, event.y, gain=1)
                except Exception:
                    pass

        def _on_focus_out(_event: tk.Event) -> None:
            if self._focused_box_widget is txt:
                self._focused_box_widget = None

        def _on_wheel(event: tk.Event) -> str:
            if self._focused_box_widget is txt and has_v and getattr(event, "delta", 0):
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
