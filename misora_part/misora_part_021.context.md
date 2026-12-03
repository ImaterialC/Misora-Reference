# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `21` — lines `11275:1` to `11805:82`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7285` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._patch_as_visible_card_header`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._patch_as_visible_card_header** (function, L11275–L11280)
  - Signature: `def _patch_as_visible_card_header(self, box_idx: int) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp.on_toggle_lock_current_box`
- **MisoraApp._refresh_as_visible_selection_slots** (function, L11282–L11290)
  - Signature: `def _refresh_as_visible_selection_slots(self) -> None:`
  - Calls: `MisoraApp._patch_as_card_header`
  - Called by: `MisoraApp._on_as_box0_sel_click`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp.on_select_whole_story`
- **MisoraApp._sync_as_active_highlight** (function, L11292–L11309)
  - Signature: `def _sync_as_active_highlight(self, force_box0: bool = False) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp._bind_as_box0_card`
  - Called by: `MisoraApp._set_as_active_card`, `MisoraApp.on_toggle_lock_current_box`
- **MisoraApp._set_as_active_card** (function, L11311–L11313)
  - Signature: `def _set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None:`
  - Calls: `MisoraApp._sync_as_active_highlight`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`
- **MisoraApp._update_as_scrollbar_thumb** (function, L11315–L11324)
  - Signature: `def _update_as_scrollbar_thumb(self, viewport_h: int) -> None:`
  - Calls: `hasattr`, `int`, `max`, `min`, `self.cont_scroll_y.set`, `self.cont_scroll_y.winfo_exists`
  - Called by: `MisoraApp._layout_as_visible_cards`
- **MisoraApp._layout_as_visible_cards** (function, L11326–L11441)
  - Signature: `def _layout_as_visible_cards( self, viewport_w_override: Optional[int] = None, viewport_h_override: Optional[int] = None, force_rebind: bool = False, ) -> None:`
  - Calls: `MisoraApp._apply_as_card_visual_state`, `MisoraApp._bind_as_box0_card`, `MisoraApp._bind_as_pool_card`, `MisoraApp._ensure_as_box0_card`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._update_as_scrollbar_thumb`, `_get_box_uid`
  - Called by: `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_mousewheel`, `MisoraApp._on_as_scrollbar`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._recompute_as_pool_for_height`, `MisoraApp._render_continuous_view`
- **MisoraApp._on_as_scrollbar** (function, L11443–L11461)
  - Signature: `def _on_as_scrollbar(self, *args: Any) -> None:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`
- **MisoraApp._on_as_mousewheel** (function, L11463–L11477)
  - Signature: `def _on_as_mousewheel(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_as_card_shift_mousewheel`
- **MisoraApp._on_as_card_shift_mousewheel** (function, L11479–L11485)
  - Signature: `def _on_as_card_shift_mousewheel(self, event: tk.Event, card: _AllScriptPoolCard) -> str:`
  - Calls: `abs`, `card.txt_body.winfo_exists`, `card.txt_body.yview_scroll`, `getattr`, `int`
  - Called by: `MisoraApp._on_as_mousewheel`
- **MisoraApp._on_as_card_key_scroll** (function, L11487–L11509)
  - Signature: `def _on_as_card_key_scroll(self, card: _AllScriptPoolCard, direction: str) -> str:`
  - Calls: `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp._on_as_card_sel_click** (function, L11511–L11521)
  - Signature: `def _on_as_card_sel_click(self, card: _AllScriptPoolCard) -> str:`
  - Calls: `MisoraApp._patch_as_card_header`, `MisoraApp._update_dialogue_select_box_ui`
- **MisoraApp._on_as_card_lock_click** (function, L11523–L11529)
  - Signature: `def _on_as_card_lock_click(self, card: _AllScriptPoolCard) -> str:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_card_lock`
- **MisoraApp._on_as_box0_sel_click** (function, L11531–L11540)
  - Signature: `def _on_as_box0_sel_click(self) -> str:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`
- **MisoraApp._on_as_box0_click** (function, L11542–L11553)
  - Signature: `def _on_as_box0_click(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
- **MisoraApp._on_as_box0_double_click** (function, L11555–L11561)
  - Signature: `def _on_as_box0_double_click(self) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._on_as_card_click** (function, L11563–L11576)
  - Signature: `def _on_as_card_click(self, card: _AllScriptPoolCard) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
- **MisoraApp._on_as_card_double_click** (function, L11578–L11586)
  - Signature: `def _on_as_card_double_click(self, card: _AllScriptPoolCard) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._render_continuous_view** (function, L11588–L11667)
  - Signature: `def _render_continuous_view(self) -> None:`
  - Calls: `MisoraApp._compute_as_card_metrics`, `MisoraApp._ensure_as_pool_capacity`, `MisoraApp._get_as_viewport_size`, `MisoraApp._highlight_ngui_tags_for_widget`, `MisoraApp._is_widget_packed`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._rebuild_as_slots`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp.destroy`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._update_views`, `MisoraApp.on_box_new`
- **MisoraApp._focus_continuous_box** (function, L11669–L11728)
  - Signature: `def _focus_continuous_box( self, box_idx: int, move_cursor: bool = True, char_offset: int = 0, explicit_span: Optional[Tuple[int, int]] = None ) -> None:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._select_result_index`, `MisoraApp._update_views`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp._find_continuous_box_at_index** (function, L11730–L11734)
  - Signature: `def _find_continuous_box_at_index(self, tk_index: str) -> Optional[int]:`
  - Calls: `getattr`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_insert_ruby`
- **MisoraApp._nearest_continuous_box_to_index** (function, L11736–L11738)
  - Signature: `def _nearest_continuous_box_to_index(self, tk_index: str) -> int:`
- **MisoraApp._on_continuous_cursor_moved** (function, L11740–L11741)
  - Signature: `def _on_continuous_cursor_moved(self, event: Optional[tk.Event] = None) -> None:`
- **MisoraApp._on_continuous_key_guard** (function, L11743–L11744)
  - Signature: `def _on_continuous_key_guard(self, event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_copy** (function, L11746–L11747)
  - Signature: `def _on_continuous_copy(self, _event: Optional[tk.Event] = None) -> Optional[str]:`
- **MisoraApp._on_continuous_paste_guard** (function, L11749–L11750)
  - Signature: `def _on_continuous_paste_guard(self, _event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_cut_guard** (function, L11752–L11753)
  - Signature: `def _on_continuous_cut_guard(self, _event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_key_release** (function, L11755–L11756)
  - Signature: `def _on_continuous_key_release(self, _event: tk.Event) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`
- **MisoraApp._sync_continuous_box_from_widget** (function, L11758–L11759)
  - Signature: `def _sync_continuous_box_from_widget(self) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_save`
- **MisoraApp._highlight_dialogue_matches** (function, L11761–L11793)
  - Signature: `def _highlight_dialogue_matches(self, explicit_span: Optional[Tuple[int, int]] = None) -> None:`
  - Calls: `matcher`, `self.active_search_options.query.strip`, `self.search_engine._compile_matcher`, `self.txt_dialogue.get`, `self.txt_dialogue.see`, `self.txt_dialogue.tag_add`, `self.txt_dialogue.tag_remove`, `self.var_preview_compiled.get`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._process_search_queue`, `MisoraApp._select_result_index`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._highlight_continuous_matches** (function, L11795–L11801)
  - Signature: `def _highlight_continuous_matches(self) -> None:`
  - Calls: `MisoraApp._populate_as_card_body`
  - Called by: `MisoraApp._process_search_queue`, `MisoraApp._update_views`, `MisoraApp.on_clear_search`

## Nearby declarations
- Previous: `MisoraApp._patch_as_visible_card_body` (L11267–L11273)
- Next: `MisoraApp._update_bottom_tab_styles` (L11806–L11833)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 11251–11274
```text
        new_uid = _get_box_uid(box)
        prev_idx = card.bound_box_idx
        prev_uid = card.bound_box_uid

        card.bound_box_idx = box_idx
        card.bound_box_uid = new_uid
        self._patch_as_card_header(card, box_idx)
        self._populate_as_card_body(card, box_idx)

        if prev_idx != box_idx or prev_uid != new_uid:
            try:
                card.txt_body.yview_moveto(0.0)
                card.txt_body.xview_moveto(0.0)
            except Exception:
                pass

    def _patch_as_visible_card_body(self, box_idx: int) -> None:
        """Live-sync ONLY the active visible card in-place during Quick Edit typing."""
        card = self._as_visible_cards.get(box_idx)
        if card is None or not card.winfo_exists() or card.bound_box_idx != box_idx:
            return
        self._populate_as_card_body(card, box_idx)
        self._patch_as_card_header(card, box_idx)

```

### After — source lines 11806–11829
```text
    def _update_bottom_tab_styles(self) -> None:
        if not hasattr(self, "btn_tab_quick_edit") or not hasattr(self, "btn_tab_raw_commands"):
            return
        t = self.theme
        active_fg = best_contrast_fg(t["misora_pink"])
        normal_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        if getattr(self, "_bottom_tab", "raw") == "quick_edit":
            self.btn_tab_quick_edit.configure(bg=t["misora_pink"], fg=active_fg)
            self.btn_tab_raw_commands.configure(bg=t["bg_panel"], fg=normal_fg)
        else:
            self.btn_tab_raw_commands.configure(bg=t["misora_pink"], fg=active_fg)
            self.btn_tab_quick_edit.configure(bg=t["bg_panel"], fg=normal_fg)
        if hasattr(self, "qe_body_wrap") and self.qe_body_wrap.winfo_exists():
            self.qe_body_wrap.configure(bg=t["bg_panel"])
        if hasattr(self, "lbl_qe_placeholder") and self.lbl_qe_placeholder.winfo_exists():
            self.lbl_qe_placeholder.configure(bg=t["bg_panel"], fg=t["fg_muted"])
        if hasattr(self, "lbl_qe_segs_badge") and self.lbl_qe_segs_badge.winfo_exists():
            self.lbl_qe_segs_badge.configure(bg=t["bg_panel"], fg=t["fg_muted"])
        if hasattr(self, "txt_quick_edit") and self.txt_quick_edit.winfo_exists():
            qe_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
            qe_hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")
            self.txt_quick_edit.configure(
                bg=t["bg_editor"],
                fg=qe_fg,
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
