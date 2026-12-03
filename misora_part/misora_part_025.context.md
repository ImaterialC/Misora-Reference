# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `25` — lines `11691:1` to `12192:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6603` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._focus_continuous_box`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._focus_continuous_box** (function, L11691–L11750)
  - Signature: `def _focus_continuous_box( self, box_idx: int, move_cursor: bool = True, char_offset: int = 0, explicit_span: Optional[Tuple[int, int]] = None ) -> None:`
  - Calls: `MisoraApp._get_as_viewport_size`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._set_as_active_card`, `MisoraApp._sync_header_controls_for_card`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._select_result_index`, `MisoraApp._update_views`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp._find_continuous_box_at_index** (function, L11752–L11756)
  - Signature: `def _find_continuous_box_at_index(self, tk_index: str) -> Optional[int]:`
  - Calls: `getattr`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_insert_ruby`
- **MisoraApp._nearest_continuous_box_to_index** (function, L11758–L11760)
  - Signature: `def _nearest_continuous_box_to_index(self, tk_index: str) -> int:`
- **MisoraApp._on_continuous_cursor_moved** (function, L11762–L11763)
  - Signature: `def _on_continuous_cursor_moved(self, event: Optional[tk.Event] = None) -> None:`
- **MisoraApp._on_continuous_key_guard** (function, L11765–L11766)
  - Signature: `def _on_continuous_key_guard(self, event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_copy** (function, L11768–L11769)
  - Signature: `def _on_continuous_copy(self, _event: Optional[tk.Event] = None) -> Optional[str]:`
- **MisoraApp._on_continuous_paste_guard** (function, L11771–L11772)
  - Signature: `def _on_continuous_paste_guard(self, _event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_cut_guard** (function, L11774–L11775)
  - Signature: `def _on_continuous_cut_guard(self, _event: tk.Event) -> Optional[str]:`
- **MisoraApp._on_continuous_key_release** (function, L11777–L11778)
  - Signature: `def _on_continuous_key_release(self, _event: tk.Event) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`
- **MisoraApp._sync_continuous_box_from_widget** (function, L11780–L11781)
  - Signature: `def _sync_continuous_box_from_widget(self) -> None:`
  - Calls: `MisoraApp._flush_continuous_card_edits`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_save`
- **MisoraApp._highlight_dialogue_matches** (function, L11783–L11815)
  - Signature: `def _highlight_dialogue_matches(self, explicit_span: Optional[Tuple[int, int]] = None) -> None:`
  - Calls: `matcher`, `self.active_search_options.query.strip`, `self.search_engine._compile_matcher`, `self.txt_dialogue.get`, `self.txt_dialogue.see`, `self.txt_dialogue.tag_add`, `self.txt_dialogue.tag_remove`, `self.var_preview_compiled.get`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._process_search_queue`, `MisoraApp._select_result_index`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._highlight_continuous_matches** (function, L11817–L11823)
  - Signature: `def _highlight_continuous_matches(self) -> None:`
  - Calls: `MisoraApp._populate_as_card_body`
  - Called by: `MisoraApp._process_search_queue`, `MisoraApp._update_views`, `MisoraApp.on_clear_search`
- **MisoraApp._update_bottom_tab_styles** (function, L11828–L11855)
  - Signature: `def _update_bottom_tab_styles(self) -> None:`
  - Calls: `best_contrast_fg`, `getattr`, `hasattr`, `self.btn_tab_quick_edit.configure`, `self.btn_tab_raw_commands.configure`, `self.lbl_qe_placeholder.configure`, `self.lbl_qe_placeholder.winfo_exists`, `self.lbl_qe_segs_badge.configure`, `self.lbl_qe_segs_badge.winfo_exists`, `self.qe_body_wrap.configure`, `self.qe_body_wrap.winfo_exists`, `self.txt_quick_edit.configure` (+1 more)
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._switch_bottom_tab`
- **MisoraApp._switch_bottom_tab** (function, L11857–L11877)
  - Signature: `def _switch_bottom_tab(self, tab_name: str, flush: bool = True) -> None:`
  - Calls: `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_packed`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_bottom_tab_styles`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._rebuild_quick_edit_widgets** (function, L11879–L11948)
  - Signature: `def _rebuild_quick_edit_widgets(self, box: Optional[Box], box_idx: Optional[int]) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `_ReplaceRowProxy.pack_forget`, `_get_box_uid`
  - Called by: `MisoraApp._refresh_quick_edit_pane`
- **MisoraApp._refresh_quick_edit_pane** (function, L11950–L12010)
  - Signature: `def _refresh_quick_edit_pane(self, force: bool = False) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._rebuild_quick_edit_widgets`, `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._switch_bottom_tab`, `MisoraApp._update_views`
- **MisoraApp._on_quick_edit_focus_out** (function, L12012–L12027)
  - Signature: `def _on_quick_edit_focus_out(self, _event: tk.Event) -> None:`
  - Calls: `self.after_idle`
- **MisoraApp._on_quick_edit_focus_out._deferred** (function, L12014–L12023)
  - Signature: `def _deferred() -> None:`
  - Calls: `getattr`, `self._flush_quick_edit_session`, `self.focus_get`
- **MisoraApp._on_quick_edit_changed** (function, L12029–L12123)
  - Signature: `def _on_quick_edit_changed(self) -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._dirty_state_changed`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._patch_as_visible_card_body`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`, `_get_box_uid`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`
- **MisoraApp._flush_quick_edit_session** (function, L12125–L12191)
  - Signature: `def _flush_quick_edit_session(self, sync_from_widget: bool = True) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._mark_document_dirty`, `MisoraApp._on_quick_edit_changed`, `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_active_widget`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_box0_double_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_as_card_double_click`, `MisoraApp._on_as_card_lock_click`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_paste_caret` (+27 more)

## Nearby declarations
- Previous: `MisoraApp._render_continuous_view` (L11610–L11689)
- Next: `MisoraApp._commit_speaker_edit` (L12193–L12429)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 11667–11690
```text
                if not self._is_widget_packed(self.cont_scroll_y):
                    self.cont_scroll_y.pack(side="right", fill="y")
            if not self._is_widget_packed(canvas):
                canvas.pack(side="left", fill="both", expand=True)

            if not self.current_doc or (not self.current_doc.boxes and not self.current_doc.has_metadata()):
                self._as_slots = []
                self._as_slot_offsets = []
                self._as_slot_heights = []
                self._as_total_height = 0
                self._as_scroll_y = 0.0
                self._layout_as_visible_cards()
                return

            self._compute_as_card_metrics()
            vw, vh = self._get_as_viewport_size()
            self._ensure_as_pool_capacity(vh)
            card_w = max(self._as_body_w + 28, vw - 24)
            self._rebuild_as_slots(card_w)
            self._layout_as_visible_cards(viewport_w_override=vw, viewport_h_override=vh, force_rebind=True)
            self._redraw_pixel_rulers()
        finally:
            self._suppress_continuous_events = False

```

### After — source lines 12193–12216
```text
    def _commit_speaker_edit(self, source: str = "keyboard") -> bool:
        """Central edit commit path for speaker entry edits (Rule 11, F20, U-4).
        Returns True if a mutation occurred, False if no-op, locked, or aborted.
        """
        if getattr(self, "_suppress_continuous_events", False):
            return False
        if getattr(self, "is_box0_active", False):
            return False
        self._flush_quick_edit_session()
        if not self.current_doc or not self.current_doc.boxes:
            return False
        if not (0 <= self.current_box_idx < len(self.current_doc.boxes)):
            return False

        idx = self.current_box_idx
        box = self.current_doc.boxes[idx]
        old_sp = box.speaker
        new_sp = self.speaker_var.get()

        # Resolve current text cleanly from active view
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            if hasattr(self, "_card_widgets") and idx in self._card_widgets:
                cur_tx = self._card_widgets[idx]["txt"].get("1.0", "end-1c")
            else:
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
