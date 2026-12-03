# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `19` — lines `10103:1` to `10747:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7943` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._sync_clean_view_to_current_box`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._sync_clean_view_to_current_box** (function, L10103–L10144)
  - Signature: `def _sync_clean_view_to_current_box(self) -> None:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._on_card_paste_caret`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_new`, `MisoraApp.on_redo`, `MisoraApp.on_undo`
- **MisoraApp._sync_modified_uids_from_indices** (function, L10146–L10156)
  - Signature: `def _sync_modified_uids_from_indices(self) -> None:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`
- **MisoraApp.on_box_new** (function, L10158–L10204)
  - Signature: `def on_box_new(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._render_continuous_view`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_box_copy** (function, L10206–L10261)
  - Signature: `def on_box_copy(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_cut`
- **MisoraApp.on_box_cut** (function, L10263–L10327)
  - Signature: `def on_box_cut(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.on_box_copy`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._clone_box_snapshot** (function, L10329–L10339)
  - Signature: `@staticmethod def _clone_box_snapshot(snap: BoxSnapshot) -> BoxSnapshot:`
  - Calls: `BoxSnapshot`, `list`
  - Called by: `MisoraApp.on_box_paste`
- **MisoraApp._show_box_paste_mode_dialog** (function, L10341–L10499)
  - Signature: `def _show_box_paste_mode_dialog( self, block_count: int, sp_desc: str, selected_targets: List[int], total_boxes: int, is_box0: bool = False, ) -> Optional[str]:`
  - Calls: `MisoraApp.get_icon`, `MisoraApp.is_box_locked`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.on_box_paste`
- **MisoraApp._show_box_paste_mode_dialog._choose** (function, L10359–L10363)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp.on_box_paste** (function, L10501–L10746)
  - Signature: `def on_box_paste(self, confirm: bool = True, mode: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._clone_box_snapshot`, `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.safe_clipboard_get`, `MisoraApp.set_status` (+2 more)
  - Called by: `MisoraApp._handle_editor_csif_paste`, `MisoraApp._on_misora_shortcut`

## Nearby declarations
- Previous: `MisoraApp._evaluate_checkpoints_for_op` (L10006–L10101)
- Next: `MisoraApp._on_card_paste_caret` (L10748–L10891)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 10079–10102
```text
                    else:
                        live_content = entry.get("plain_text", "")
                    live_fp = hashlib.sha256(live_content.encode("utf-8", errors="replace")).hexdigest()
                except Exception as exc:
                    if getattr(self, "logger", None):
                        self.logger.warning("Checkpoint", f"Failed computing live checkpoint for '{key}': {exc}")
                    continue

                is_clean = (live_fp == saved_fp)
                entry["dirty"] = not is_clean
                if self.current_file_path:
                    try:
                        if self._norm_meta_path_key(self.current_file_path) == self._norm_meta_path_key(p):
                            self.is_dirty = not is_clean
                    except Exception:
                        pass
            elif self.current_file_path:
                try:
                    if Path(self.current_file_path).resolve() == p and hasattr(self, "undo_journal"):
                        is_clean = self.undo_journal.is_clean(p)
                        self.is_dirty = not is_clean
                except Exception:
                    pass

```

### After — source lines 10748–10771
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
