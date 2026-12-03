# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `23` — lines `10770:1` to `11224:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6425` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_card_paste_caret`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_card_paste_caret** (function, L10770–L10913)
  - Signature: `def _on_card_paste_caret(self, box_idx: int, txt_widget: tk.Text) -> str:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._mark_document_dirty`, `MisoraApp._render_continuous_view`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp.is_box_locked`, `MisoraApp.safe_clipboard_get`, `MisoraApp.show_toast` (+1 more)
  - Called by: `MisoraApp.on_text_paste`
- **MisoraApp._on_size_dropdown_clicked** (function, L10915–L10928)
  - Signature: `def _on_size_dropdown_clicked(self) -> None:`
  - Calls: `menu.add_command`, `menu.grab_release`, `menu.tk_popup`, `self.winfo_pointerx`, `self.winfo_pointery`, `tk.Menu`
- **MisoraApp.on_insert_font_size** (function, L10930–L10960)
  - Signature: `def on_insert_font_size(self, size_val: Optional[str]) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._get_card_text_widget`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
- **MisoraApp._get_as_viewport_size** (function, L10965–L10984)
  - Signature: `def _get_as_viewport_size(self) -> Tuple[int, int]:`
  - Calls: `hasattr`, `int`, `self.cont_canvas.winfo_exists`, `self.cont_canvas.winfo_height`, `self.cont_canvas.winfo_reqwidth`, `self.cont_canvas.winfo_width`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_mousewheel`, `MisoraApp._on_as_scrollbar`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._render_continuous_view`
- **MisoraApp._compute_as_card_metrics** (function, L10986–L11000)
  - Signature: `def _compute_as_card_metrics(self) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
- **MisoraApp._ensure_as_pool_capacity** (function, L11002–L11031)
  - Signature: `def _ensure_as_pool_capacity(self, viewport_h: int) -> None:`
  - Calls: `_AllScriptPoolCard`, `getattr`, `hasattr`, `int`, `len`, `math.ceil`, `max`, `reversed`, `self._as_card_pool.append`, `self._as_card_pool.remove`, `self.cont_canvas.create_window`, `self.cont_canvas.delete` (+2 more)
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
- **MisoraApp._recompute_as_pool_for_height** (function, L11033–L11037)
  - Signature: `def _recompute_as_pool_for_height(self, viewport_h: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._layout_as_visible_cards`
- **MisoraApp._on_as_viewport_resized** (function, L11039–L11061)
  - Signature: `def _on_as_viewport_resized(self, width: int, height: int) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._redraw_pixel_rulers`
- **MisoraApp._recompute_as_box0_height** (function, L11063–L11085)
  - Signature: `def _recompute_as_box0_height(self, card_w: int) -> int:`
  - Calls: `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._on_as_viewport_resized`, `MisoraApp._rebuild_as_slots`
- **MisoraApp._rebuild_as_slots** (function, L11087–L11109)
  - Signature: `def _rebuild_as_slots(self, card_w: int) -> None:`
  - Calls: `MisoraApp._bind_as_box0_card`, `MisoraApp._ensure_as_box0_card`, `MisoraApp._recompute_as_box0_height`
  - Called by: `MisoraApp._render_continuous_view`
- **MisoraApp._ensure_as_box0_card** (function, L11111–L11116)
  - Signature: `def _ensure_as_box0_card(self) -> _AllScriptBox0Card:`
  - Calls: `_AllScriptBox0Card`, `self._as_box0_card.winfo_exists`, `self.cont_canvas.create_window`
  - Called by: `MisoraApp._bind_as_box0_card`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`
- **MisoraApp._bind_as_box0_card** (function, L11118–L11165)
  - Signature: `def _bind_as_box0_card(self) -> None:`
  - Calls: `MisoraApp._ensure_as_box0_card`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`, `MisoraApp._sync_as_active_highlight`
- **MisoraApp._apply_as_card_visual_state** (function, L11167–L11194)
  - Signature: `def _apply_as_card_visual_state(self, card: _AllScriptPoolCard, is_active: bool) -> None:`
  - Calls: `best_contrast_fg`, `bool`, `card.body_wrap.configure`, `card.configure`, `card.hdr.configure`, `card.lbl_badge.configure`, `card.lbl_lock.configure`, `card.lbl_segs.configure`, `card.lbl_sel.configure`, `card.lbl_speaker.configure`, `card.lbl_voice.configure`, `card.sel_slot.configure` (+1 more)
  - Called by: `MisoraApp._layout_as_visible_cards`, `MisoraApp._patch_as_card_header`, `MisoraApp._sync_as_active_highlight`
- **MisoraApp._patch_as_card_header** (function, L11196–L11223)
  - Signature: `def _patch_as_card_header(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp.is_box_locked`
  - Called by: `MisoraApp._bind_as_pool_card`, `MisoraApp._on_as_card_sel_click`, `MisoraApp._patch_as_visible_card_body`, `MisoraApp._patch_as_visible_card_header`, `MisoraApp._refresh_as_visible_selection_slots`

## Nearby declarations
- Previous: `MisoraApp.on_box_paste` (L10523–L10768)
- Next: `MisoraApp._populate_as_card_body` (L11225–L11266)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 10746–10769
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

### After — source lines 11225–11248
```text
    def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:
        """Write read-only 54d x 3 dialogue body with zero red overflow markers."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[box_idx]
        t = self.theme
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        card.body_wrap.configure(width=self._as_body_w, height=self._as_body_h)
        txt = card.txt_body
        txt.config(
            state="normal",
            height=3,
            wrap="none",
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=editor_fg,
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
        )
        self._configure_editor_rich_tags(txt, d_fam, d_sz)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
