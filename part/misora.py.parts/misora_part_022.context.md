# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `22` — lines `10285:1` to `10769:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5778` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_box_cut`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_box_cut** (function, L10285–L10349)
  - Signature: `def on_box_cut(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.on_box_copy`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._clone_box_snapshot** (function, L10351–L10361)
  - Signature: `@staticmethod def _clone_box_snapshot(snap: BoxSnapshot) -> BoxSnapshot:`
  - Calls: `BoxSnapshot`, `list`
  - Called by: `MisoraApp.on_box_paste`
- **MisoraApp._show_box_paste_mode_dialog** (function, L10363–L10521)
  - Signature: `def _show_box_paste_mode_dialog( self, block_count: int, sp_desc: str, selected_targets: List[int], total_boxes: int, is_box0: bool = False, ) -> Optional[str]:`
  - Calls: `MisoraApp.get_icon`, `MisoraApp.is_box_locked`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_box_paste`
- **MisoraApp._show_box_paste_mode_dialog._choose** (function, L10381–L10385)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
- **MisoraApp.on_box_paste** (function, L10523–L10768)
  - Signature: `def on_box_paste(self, confirm: bool = True, mode: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._clone_box_snapshot`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.safe_clipboard_get`, `MisoraApp.set_status` (+2 more)
  - Called by: `MisoraApp._handle_editor_csif_paste`, `MisoraApp._on_misora_shortcut`

## Nearby declarations
- Previous: `MisoraApp.on_box_copy` (L10228–L10283)
- Next: `MisoraApp._on_card_paste_caret` (L10770–L10913)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 10261–10284
```text
        include_meta = True if (-1 in sel_set) else "auto"

        csif_str = serialize(
            self.current_doc,
            scope="selection",
            box_indices=targets,
            include_metadata=include_meta
        )

        if self.safe_clipboard_set(csif_str) is False:
            self.show_toast("Failed to copy box(es) to clipboard", is_error=True)
            self.set_status("Failed to copy box(es) to clipboard (OS clipboard busy).", is_error=True)
            return

        self._box_clipboard = [BoxSnapshot.from_box(self.current_doc.boxes[idx]) for idx in targets]
        orig_jp_map = getattr(self, "_original_jp_by_uid", {}) or {}
        self._box_clipboard_jp_keys = [
            orig_jp_map.get(_get_box_uid(self.current_doc.boxes[idx]))
            for idx in targets
        ]
        self._box_clipboard_text = csif_str
        self.show_toast(f"📋📦 Copied {len(targets)} box(es) (CSIF)")
        self.lbl_status.config(text=f"Copied {len(targets)} box(es) in CSIF format to clipboard")

```

### After — source lines 10770–10793
```text
    def _on_card_paste_caret(self, box_idx: int, txt_widget: tk.Text) -> str:
        """Intercept paste on card editors to perform caret-aware paste or CSIF handling."""
        clip_text = self.safe_clipboard_get()
        if not clip_text:
            return ""

        if sniff_format(clip_text) == "csif":
            self._handle_editor_csif_paste(txt_widget, clip_text)
            return "break"

        if "\n\n\n" not in clip_text:
            return ""

        chunks = clip_text.split("\n\n\n")
        if len(chunks) <= 1:
            return ""

        try:
            sel_ranges = txt_widget.tag_ranges("sel")
            if sel_ranges:
                head = txt_widget.get("1.0", sel_ranges[0])
                tail = txt_widget.get(sel_ranges[1], "end-1c")
            else:
                ins = txt_widget.index("insert")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
