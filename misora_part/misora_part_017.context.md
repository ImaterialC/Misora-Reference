# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `17` — lines `8971:1` to `9541:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7376` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._sync_raw_edit_buttons`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._sync_raw_edit_buttons** (function, L8971–L8993)
  - Signature: `def _sync_raw_edit_buttons(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.btn_apply_raw.pack`, `self.btn_apply_raw.pack_forget`, `self.btn_apply_raw.winfo_exists`, `self.btn_apply_raw.winfo_manager`, `self.btn_cancel_raw.pack`, `self.btn_cancel_raw.pack_forget`, `self.btn_cancel_raw.winfo_exists`, `self.btn_cancel_raw.winfo_manager`, `self.btn_edit_raw.config` (+4 more)
  - Called by: `MisoraApp._exit_raw_edit_mode`, `MisoraApp._update_views`, `MisoraApp.on_enter_raw_edit_mode`
- **MisoraApp._exit_raw_edit_mode** (function, L8995–L9003)
  - Signature: `def _exit_raw_edit_mode(self, refresh: bool = True) -> None:`
  - Calls: `MisoraApp._sync_raw_edit_buttons`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._switch_bottom_tab`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_cancel_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.save_project`
- **MisoraApp.on_enter_raw_edit_mode** (function, L9005–L9019)
  - Signature: `def on_enter_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._flush_active_widget`, `MisoraApp._sync_raw_edit_buttons`, `MisoraApp.show_toast`
- **MisoraApp.on_cancel_raw_edit_mode** (function, L9021–L9025)
  - Signature: `def on_cancel_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._exit_raw_edit_mode`
- **MisoraApp._parse_and_validate_raw_v2** (function, L9027–L9105)
  - Signature: `@staticmethod def _parse_and_validate_raw_v2(v2_text: str) -> StoryDocument:`
  - Calls: `StoryDocument.from_binary`, `StoryDocument.from_v2_text`, `ValueError`, `_ast_unescape_arg`, `candidate.to_binary`, `cid_str.isdigit`, `enumerate`, `header.split`, `header.startswith`, `int`, `isinstance`, `l.rstrip` (+9 more)
  - Called by: `MisoraApp.on_apply_raw_commands`
- **MisoraApp._remap_locks_and_jp_keys** (function, L9107–L9274)
  - Signature: `def _remap_locks_and_jp_keys( self, stable_locks: List[Tuple[int, str]], old_jp_by_ordinal: Dict[int, Optional[str]], old_clean_by_ordinal: Dict[int, str], old_boxes: Optional[List[Any]] = None, old_locked_uids: Optio...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._find_open_doc_key`, `MisoraApp._remap_locks_and_jp_keys._box_shell`, `MisoraApp._resync_box_indices_from_uids`, `_get_box_uid`, `restore_stable_locks`
  - Called by: `MisoraApp.on_apply_raw_commands`
- **MisoraApp._remap_locks_and_jp_keys._box_shell** (function, L9197–L9199)
  - Signature: `def _box_shell(b: Any) -> Tuple[str, str, int, Tuple[int, ...]]:`
  - Calls: `self._box_structural_signature`
  - Called by: `MisoraApp._remap_locks_and_jp_keys`
- **MisoraApp.on_apply_raw_commands** (function, L9276–L9379)
  - Signature: `def on_apply_raw_commands(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._parse_and_validate_raw_v2`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `_get_box_uid`, `get_document_stable_locks`
- **MisoraApp._flush_continuous_card_edits** (function, L9384–L9450)
  - Signature: `def _flush_continuous_card_edits(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp.set_status`
  - Called by: `MisoraApp._on_continuous_key_release`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._sync_continuous_box_from_widget`
- **MisoraApp._on_card_text_edited** (function, L9452–L9527)
  - Signature: `def _on_card_text_edited(self, box_idx: int, txt_w: tk.Text, gutter: Optional[tk.Text] = None) -> bool:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_ngui_tags_for_widget`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
- **MisoraApp._on_card_focus_in** (function, L9529–L9540)
  - Signature: `def _on_card_focus_in(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._highlight_active_card_header`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_raw_view`

## Nearby declarations
- Previous: `MisoraApp._update_raw_view` (L8933–L8969)
- Next: `MisoraApp._clear_card_registry` (L9542–L9586)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 8947–8970
```text
                       (r.cmd_id == 32 and len(r.args) > 0 and r.args[0]) or \
                       (r.cmd_id == 1 and len(r.args) > 0 and r.args[0]):
                        active_rec_indices.add(idx)
            elif self.current_doc and self.current_doc.boxes and 0 <= self.current_box_idx < len(self.current_doc.boxes):
                active_box = self.current_doc.boxes[self.current_box_idx]
                active_uids = {s.record.uid for s in active_box.segs}
                active_rec_indices = {i for i, r in enumerate(self.current_doc.records) if r.uid in active_uids}

            raw_lines = []
            first_active_line = None
            for i, r in enumerate(self.current_doc.records):
                args_str = "  ".join(f"'{a}'" for a in r.args)
                is_active = i in active_rec_indices
                if is_active and first_active_line is None:
                    first_active_line = i + 1
                marker = " >> " if is_active else "    "
                raw_lines.append(f"{marker}[{i:03d}] {r.cmd_name:<14} {args_str}")

            self.txt_raw.insert("1.0", "\n".join(raw_lines))
            if first_active_line is not None:
                self.txt_raw.see(f"{first_active_line}.0")
        finally:
            self.txt_raw.config(state="disabled")

```

### After — source lines 9542–9565
```text
    def _clear_card_registry(self) -> None:
        """Destroy/prune stale card refs and reset virtualized pool bindings (S4 / S10)."""
        for _b_idx, card_info in list(self._card_widgets.items()):
            card = card_info.get("card")
            try:
                if card is not None and card.winfo_exists():
                    card.destroy()
            except Exception:
                pass
        self._card_widgets.clear()
        if hasattr(self, "_as_visible_cards"):
            self._as_visible_cards.clear()
        self._as_highlighted_idx = None
        if hasattr(self, "_as_slots"):
            self._as_slots.clear()
        if hasattr(self, "_as_slot_offsets"):
            self._as_slot_offsets.clear()
        if hasattr(self, "_as_slot_heights"):
            self._as_slot_heights.clear()
        self._as_total_height = 0
        self._as_scroll_y = 0.0
        for card in getattr(self, "_as_card_pool", []):
            card.bound_box_idx = None
            card.bound_box_uid = None
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
