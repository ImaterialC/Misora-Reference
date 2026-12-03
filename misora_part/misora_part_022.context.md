# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `22` — lines `11806:1` to `12408:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7613` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._update_bottom_tab_styles`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._update_bottom_tab_styles** (function, L11806–L11833)
  - Signature: `def _update_bottom_tab_styles(self) -> None:`
  - Calls: `best_contrast_fg`, `getattr`, `hasattr`, `self.btn_tab_quick_edit.configure`, `self.btn_tab_raw_commands.configure`, `self.lbl_qe_placeholder.configure`, `self.lbl_qe_placeholder.winfo_exists`, `self.lbl_qe_segs_badge.configure`, `self.lbl_qe_segs_badge.winfo_exists`, `self.qe_body_wrap.configure`, `self.qe_body_wrap.winfo_exists`, `self.txt_quick_edit.configure` (+1 more)
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._switch_bottom_tab`
- **MisoraApp._switch_bottom_tab** (function, L11835–L11855)
  - Signature: `def _switch_bottom_tab(self, tab_name: str, flush: bool = True) -> None:`
  - Calls: `MisoraApp._exit_raw_edit_mode`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_packed`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_bottom_tab_styles`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._rebuild_quick_edit_widgets** (function, L11857–L11926)
  - Signature: `def _rebuild_quick_edit_widgets(self, box: Optional[Box], box_idx: Optional[int]) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `_ReplaceRowProxy.pack_forget`, `_get_box_uid`
  - Called by: `MisoraApp._refresh_quick_edit_pane`
- **MisoraApp._refresh_quick_edit_pane** (function, L11928–L11988)
  - Signature: `def _refresh_quick_edit_pane(self, force: bool = False) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._rebuild_quick_edit_widgets`, `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._switch_bottom_tab`, `MisoraApp._update_views`
- **MisoraApp._on_quick_edit_focus_out** (function, L11990–L12005)
  - Signature: `def _on_quick_edit_focus_out(self, _event: tk.Event) -> None:`
  - Calls: `self.after_idle`
- **MisoraApp._on_quick_edit_focus_out._deferred** (function, L11992–L12001)
  - Signature: `def _deferred() -> None:`
  - Calls: `getattr`, `self._flush_quick_edit_session`, `self.focus_get`
- **MisoraApp._on_quick_edit_changed** (function, L12007–L12101)
  - Signature: `def _on_quick_edit_changed(self) -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._dirty_state_changed`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._patch_as_visible_card_body`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`, `_get_box_uid`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`
- **MisoraApp._flush_quick_edit_session** (function, L12103–L12169)
  - Signature: `def _flush_quick_edit_session(self, sync_from_widget: bool = True) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._mark_document_dirty`, `MisoraApp._on_quick_edit_changed`, `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_active_widget`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_box0_double_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_as_card_double_click`, `MisoraApp._on_as_card_lock_click`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_paste_caret` (+27 more)
- **MisoraApp._commit_speaker_edit** (function, L12171–L12407)
  - Signature: `def _commit_speaker_edit(self, source: str = "keyboard") -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._patch_as_visible_card_header`, `MisoraApp._refresh_continuous_box_header`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._reset_speaker_pin`, `MisoraApp._resync_box_indices_from_uids` (+8 more)
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._assign_speaker_to_current_box`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_edited`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._on_speaker_virtual_edit`

## Nearby declarations
- Previous: `MisoraApp._highlight_continuous_matches` (L11795–L11801)
- Next: `MisoraApp._on_speaker_edited` (L12409–L12411)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 11782–11805
```text
            return

        try:
            matcher = self.search_engine._compile_matcher(self.active_search_options)
            matches = matcher(text)
            for s, e, _ in matches:
                if e > s:
                    self.txt_dialogue.tag_add("search_hit", f"1.0 + {s}c", f"1.0 + {e}c")
            if matches:
                self.txt_dialogue.see(f"1.0 + {matches[0][0]}c")
        except Exception:
            pass

    def _highlight_continuous_matches(self) -> None:
        """Refresh search highlights on visible pooled All Script cards."""
        if not self.current_doc:
            return
        for b_idx, card in list(self._as_visible_cards.items()):
            if card.winfo_exists() and card.bound_box_idx == b_idx:
                self._populate_as_card_body(card, b_idx)

    # -------------------------------------------------------------------------
    # Bottom Pane Tab Switcher & Segment-Aware Quick Edit (S10 U-03)
    # -------------------------------------------------------------------------
```

### After — source lines 12409–12432
```text
    def _on_speaker_edited(self) -> None:
        """Triggered when editing the pinned Speaker entry in either Page or Continuous mode."""
        self._commit_speaker_edit()

    def _refresh_continuous_box_header(self, box_idx: int) -> None:
        """Update a single box header in Continuous View in-place when its speaker changes."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        if not hasattr(self, "_card_widgets") or box_idx not in self._card_widgets:
            return
        box = self.current_doc.boxes[box_idx]
        card_info = self._card_widgets[box_idx]
        lbl_sp = card_info.get("lbl_sp")
        if lbl_sp:
            t = self.theme
            speaker_disp = box.speaker if box.speaker else "(Narration)"
            speaker_color = t["misora_pink"] if box.speaker else t["fg_muted"]
            lbl_sp.config(text=speaker_disp, fg=speaker_color)

    def _on_dialogue_key_up(self, _event: tk.Event) -> Optional[str]:
        """Navigate to previous box when pressing Up at top line of Clean Dialogue View."""
        if self.txt_dialogue.compare("insert linestart", "==", "1.0"):
            if self.current_box_idx > 0:
                self.on_prev_box()
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
