# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `20` — lines `10748:1` to `11274:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7404` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_card_paste_caret`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_card_paste_caret** (function, L10748–L10891)
  - Signature: `def _on_card_paste_caret(self, box_idx: int, txt_widget: tk.Text) -> str:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._mark_document_dirty`, `MisoraApp._render_continuous_view`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp.is_box_locked`, `MisoraApp.safe_clipboard_get`, `MisoraApp.show_toast` (+1 more)
  - Called by: `MisoraApp.on_text_paste`
- **MisoraApp._on_size_dropdown_clicked** (function, L10893–L10906)
  - Signature: `def _on_size_dropdown_clicked(self) -> None:`
  - Calls: `menu.add_command`, `menu.grab_release`, `menu.tk_popup`, `self.winfo_pointerx`, `self.winfo_pointery`, `tk.Menu`
- **MisoraApp.on_insert_font_size** (function, L10908–L10938)
  - Signature: `def on_insert_font_size(self, size_val: Optional[str]) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
- **MisoraApp._get_as_viewport_size** (function, L10943–L10962)
  - Signature: `def _get_as_viewport_size(self) -> Tuple[int, int]:`
  - Calls: `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.winfo_height`, `self.cont_canvas.winfo_reqwidth`, `self.cont_canvas.winfo_width`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_mousewheel`, `MisoraApp._on_as_scrollbar`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._render_continuous_view`
- **MisoraApp._compute_as_card_metrics** (function, L10964–L10978)
  - Signature: `def _compute_as_card_metrics(self) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
- **MisoraApp._ensure_as_pool_capacity** (function, L10980–L11009)
  - Signature: `def _ensure_as_pool_capacity(self, viewport_h: int) -> None:`
  - Calls: `MisoraApp.destroy`
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
- **MisoraApp._recompute_as_pool_for_height** (function, L11011–L11015)
  - Signature: `def _recompute_as_pool_for_height(self, viewport_h: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._layout_as_visible_cards`
- **MisoraApp._on_as_viewport_resized** (function, L11017–L11039)
  - Signature: `def _on_as_viewport_resized(self, width: int, height: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._redraw_pixel_rulers`
- **MisoraApp._recompute_as_box0_height** (function, L11041–L11063)
  - Signature: `def _recompute_as_box0_height(self, card_w: int) -> int:`
  - Calls: `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._rebuild_as_slots`
- **MisoraApp._rebuild_as_slots** (function, L11065–L11087)
  - Signature: `def _rebuild_as_slots(self, card_w: int) -> None:`
  - Calls: `MisoraApp._bind_as_box0_card`, `MisoraApp._ensure_as_box0_card`, `MisoraApp._recompute_as_box0_height`
  - Called by: `MisoraApp._render_continuous_view`
- **MisoraApp._ensure_as_box0_card** (function, L11089–L11094)
  - Signature: `def _ensure_as_box0_card(self) -> _AllScriptBox0Card:`
  - Calls: `_AllScriptBox0Card`, `self._as_box0_card.winfo_exists`, `self.cont_canvas.create_window`
  - Called by: `MisoraApp._bind_as_box0_card`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`
- **MisoraApp._bind_as_box0_card** (function, L11096–L11143)
  - Signature: `def _bind_as_box0_card(self) -> None:`
  - Calls: `MisoraApp._ensure_as_box0_card`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`, `MisoraApp._sync_as_active_highlight`
- **MisoraApp._apply_as_card_visual_state** (function, L11145–L11172)
  - Signature: `def _apply_as_card_visual_state(self, card: _AllScriptPoolCard, is_active: bool) -> None:`
  - Calls: `best_contrast_fg`, `bool`, `card.body_wrap.configure`, `card.configure`, `card.hdr.configure`, `card.lbl_badge.configure`, `card.lbl_lock.configure`, `card.lbl_segs.configure`, `card.lbl_sel.configure`, `card.lbl_speaker.configure`, `card.lbl_voice.configure`, `card.sel_slot.configure` (+1 more)
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._patch_as_card_header`, `MisoraApp._sync_as_active_highlight`
- **MisoraApp._patch_as_card_header** (function, L11174–L11201)
  - Signature: `def _patch_as_card_header(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp.is_box_locked`
  - Called by: `MisoraApp._bind_as_pool_card`, `MisoraApp._on_as_card_sel_click`, `MisoraApp._patch_as_visible_card_body`, `MisoraApp._patch_as_visible_card_header`, `MisoraApp._refresh_as_visible_selection_slots`
- **MisoraApp._populate_as_card_body** (function, L11203–L11244)
  - Signature: `def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`
  - Called by: `MisoraApp._bind_as_pool_card`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._patch_as_visible_card_body`
- **MisoraApp._bind_as_pool_card** (function, L11246–L11265)
  - Signature: `def _bind_as_pool_card(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._populate_as_card_body`, `_get_box_uid`
  - Called by: `MisoraApp._layout_as_visible_cards`
- **MisoraApp._patch_as_visible_card_body** (function, L11267–L11273)
  - Signature: `def _patch_as_visible_card_body(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._populate_as_card_body`
  - Called by: `MisoraApp._on_quick_edit_changed`

## Nearby declarations
- Previous: `MisoraApp.on_box_paste` (L10501–L10746)
- Next: `MisoraApp._patch_as_visible_card_header` (L11275–L11280)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 10724–10747
```text
        if self.current_file_path and hasattr(self, "open_documents"):
            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
            if open_k and open_k in self.open_documents:
                self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)

        self.undo_journal.begin_batch(f"Replace {len(recorded_deltas)} Box(es)")
        try:
            for delta in recorded_deltas:
                self.undo_journal.record(delta)
        finally:
            self.undo_journal.end_batch()

        self.is_box0_active = False
        self.current_box_idx = staged_ops[-1][0]
        self._resync_box_indices_from_uids()
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()

        msg = f"Replaced {len(recorded_deltas)} box(es)"
        self.show_toast(f"🔄📦 {msg}")
        self.lbl_status.config(text=msg)

```

### After — source lines 11275–11298
```text
    def _patch_as_visible_card_header(self, box_idx: int) -> None:
        """Live-sync ONLY the header of a visible pooled card in-place."""
        card = self._as_visible_cards.get(box_idx)
        if card is None or not card.winfo_exists() or card.bound_box_idx != box_idx:
            return
        self._patch_as_card_header(card, box_idx)

    def _refresh_as_visible_selection_slots(self) -> None:
        """Update Select Box slots on all visible pooled cards and Box 0 in-place."""
        if self._as_box0_card is not None and self._as_box0_card.winfo_exists() and self.current_doc and self.current_doc.has_metadata():
            sel_mode = bool(self.var_select_box_mode.get())
            sel_tok = ("[x] " if -1 in self._selected_boxes else "[ ] ") if sel_mode else "    "
            self._as_box0_card.lbl_sel.config(text=sel_tok)
        for b_idx, card in list(self._as_visible_cards.items()):
            if card.winfo_exists() and card.bound_box_idx == b_idx:
                self._patch_as_card_header(card, b_idx)

    def _sync_as_active_highlight(self, force_box0: bool = False) -> None:
        """Enforce the single-active-card visual invariant across all visible All Script cards (MAP-040/041)."""
        is_box0 = bool(getattr(self, "is_box0_active", False))
        cur_idx = getattr(self, "current_box_idx", 0)
        target_idx: int = -1 if is_box0 else cur_idx

        box0 = getattr(self, "_as_box0_card", None)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
