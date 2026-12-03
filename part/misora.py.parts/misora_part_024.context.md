# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `24` — lines `11225:1` to `11690:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6425` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._populate_as_card_body`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._populate_as_card_body** (function, L11225–L11266)
  - Signature: `def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`
  - Called by: `MisoraApp._bind_as_pool_card`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._patch_as_visible_card_body`
- **MisoraApp._bind_as_pool_card** (function, L11268–L11287)
  - Signature: `def _bind_as_pool_card(self, card: _AllScriptPoolCard, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._populate_as_card_body`, `_get_box_uid`
  - Called by: `MisoraApp._layout_as_visible_cards`
- **MisoraApp._patch_as_visible_card_body** (function, L11289–L11295)
  - Signature: `def _patch_as_visible_card_body(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._populate_as_card_body`
  - Called by: `MisoraApp._on_quick_edit_changed`
- **MisoraApp._patch_as_visible_card_header** (function, L11297–L11302)
  - Signature: `def _patch_as_visible_card_header(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp.on_toggle_lock_current_box`
- **MisoraApp._refresh_as_visible_selection_slots** (function, L11304–L11312)
  - Signature: `def _refresh_as_visible_selection_slots(self) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`
  - Called by: `MisoraApp._on_as_box0_sel_click`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp.on_select_whole_story`
- **MisoraApp._sync_as_active_highlight** (function, L11314–L11331)
  - Signature: `def _sync_as_active_highlight(self, force_box0: bool = False) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp._bind_as_box0_card`
  - Called by: `MisoraApp._set_as_active_card`, `MisoraApp.on_toggle_lock_current_box`
- **MisoraApp._set_as_active_card** (function, L11333–L11335)
  - Signature: `def _set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None:`
  - Calls: `MisoraApp._sync_as_active_highlight`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`
- **MisoraApp._update_as_scrollbar_thumb** (function, L11337–L11346)
  - Signature: `def _update_as_scrollbar_thumb(self, viewport_h: int) -> None:`
  - Calls: `hasattr`, `int`, `max`, `min`, `self.cont_scroll_y.set`, `self.cont_scroll_y.winfo_exists`
  - Called by: `MisoraApp._layout_as_visible_cards`
- **MisoraApp._layout_as_visible_cards** (function, L11348–L11463)
  - Signature: `def _layout_as_visible_cards( self, viewport_w_override: Optional[int] = None, viewport_h_override: Optional[int] = None, force_rebind: bool = False, ) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp._bind_as_box0_card`, `MisoraApp._bind_as_pool_card`, `MisoraApp._ensure_as_box0_card`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._update_as_scrollbar_thumb`, `_get_box_uid`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_mousewheel`, `MisoraApp._on_as_scrollbar`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
- **MisoraApp._on_as_scrollbar** (function, L11465–L11483)
  - Signature: `def _on_as_scrollbar(self, *args: Any) -> None:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`
- **MisoraApp._on_as_mousewheel** (function, L11485–L11499)
  - Signature: `def _on_as_mousewheel(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_card_shift_mousewheel`
- **MisoraApp._on_as_card_shift_mousewheel** (function, L11501–L11507)
  - Signature: `def _on_as_card_shift_mousewheel(self, event: tk.Event, card: _AllScriptPoolCard) -> str:`
  - Calls: `abs`, `card.txt_body.winfo_exists`, `card.txt_body.yview_scroll`, `getattr`, `int`
  - Called by: `MisoraApp._on_as_mousewheel`
- **MisoraApp._on_as_card_key_scroll** (function, L11509–L11531)
  - Signature: `def _on_as_card_key_scroll(self, card: _AllScriptPoolCard, direction: str) -> str:`
  - Calls: `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp._on_as_card_sel_click** (function, L11533–L11543)
  - Signature: `def _on_as_card_sel_click(self, card: _AllScriptPoolCard) -> str:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._update_dialogue_select_box_ui`
- **MisoraApp._on_as_card_lock_click** (function, L11545–L11551)
  - Signature: `def _on_as_card_lock_click(self, card: _AllScriptPoolCard) -> str:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_card_lock`
- **MisoraApp._on_as_box0_sel_click** (function, L11553–L11562)
  - Signature: `def _on_as_box0_sel_click(self) -> str:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`
- **MisoraApp._on_as_box0_click** (function, L11564–L11575)
  - Signature: `def _on_as_box0_click(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
- **MisoraApp._on_as_box0_double_click** (function, L11577–L11583)
  - Signature: `def _on_as_box0_double_click(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._on_as_card_click** (function, L11585–L11598)
  - Signature: `def _on_as_card_click(self, card: _AllScriptPoolCard) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
- **MisoraApp._on_as_card_double_click** (function, L11600–L11608)
  - Signature: `def _on_as_card_double_click(self, card: _AllScriptPoolCard) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._render_continuous_view** (function, L11610–L11689)
  - Signature: `def _render_continuous_view(self) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._highlight_ngui_tags_for_widget`, `MisoraApp._is_widget_packed`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`, `MisoraApp._redraw_pixel_rulers`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._update_views`, `MisoraApp.on_box_new`

## Nearby declarations
- Previous: `MisoraApp._patch_as_card_header` (L11196–L11223)
- Next: `MisoraApp._focus_continuous_box` (L11691–L11750)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 11201–11224
```text
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        sel_mode = bool(self.var_select_box_mode.get())
        sel_tok = ("[x] " if box_idx in self._selected_boxes else "[ ] ") if sel_mode else "    "
        is_locked = self.is_box_locked(box_idx)
        lk_tok = "🔒" if is_locked else "🔓"

        card.lbl_sel.config(text=sel_tok)
        card.lbl_lock.config(text=lk_tok)
        card.lbl_speaker.config(
            text=box.speaker if box.speaker else "(Narration)",
            font=(d_fam, max(9, d_sz - 1), "bold") if box.speaker else (d_fam, max(8, d_sz - 2), "italic"),
        )
        card.lbl_voice.config(
            text=f"♪ {box.voice_cue}" if box.voice_cue else "",
            font=("Segoe UI", max(7, d_sz - 3)),
        )
        card.lbl_segs.config(
            text=f"[{len(box.segs)} segs]" if len(box.segs) > 1 else "",
            font=("Segoe UI", max(7, d_sz - 3), "bold"),
        )
        is_active = (not getattr(self, "is_box0_active", False)) and (self.current_box_idx == box_idx)
        self._apply_as_card_visual_state(card, is_active)

```

### After — source lines 11691–11714
```text
    def _focus_continuous_box(
        self,
        box_idx: int,
        move_cursor: bool = True,
        char_offset: int = 0,
        explicit_span: Optional[Tuple[int, int]] = None
    ) -> None:
        """Scroll virtualized All Script to `box_idx`, highlight in-place, and sync metadata (Guardrail #3)."""
        if not self.current_doc:
            return

        total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        if box_idx == -1:
            self.is_box0_active = True
            target_idx = -1
        else:
            self.is_box0_active = False
            self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
            target_idx = self.current_box_idx

        # Scroll virtualized list to bring target slot into view
        as_slots = getattr(self, "_as_slots", ())
        as_offsets = getattr(self, "_as_slot_offsets", ())
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
