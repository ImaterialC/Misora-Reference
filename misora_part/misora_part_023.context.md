# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `23` — lines `12409:1` to `12988:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7172` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_speaker_edited`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_speaker_edited** (function, L12409–L12411)
  - Signature: `def _on_speaker_edited(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._append_speaker_attribute`
- **MisoraApp._refresh_continuous_box_header** (function, L12413–L12426)
  - Signature: `def _refresh_continuous_box_header(self, box_idx: int) -> None:`
  - Calls: `card_info.get`, `hasattr`, `lbl_sp.config`, `len`
  - Called by: `MisoraApp._commit_speaker_edit`
- **MisoraApp._on_dialogue_key_up** (function, L12428–L12436)
  - Signature: `def _on_dialogue_key_up(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_prev_box`
- **MisoraApp._on_dialogue_key_down** (function, L12438–L12446)
  - Signature: `def _on_dialogue_key_down(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_next_box`
- **MisoraApp._commit_widget_edit** (function, L12448–L12559)
  - Signature: `def _commit_widget_edit(self, widget: Optional[tk.Widget] = None) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_active_text_widget`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._card_shortcut_wrap`, `MisoraApp._flush_active_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_open_auto_word_wrap` (+3 more)
- **MisoraApp._on_dialogue_edited** (function, L12561–L12648)
  - Signature: `def _on_dialogue_edited(self) -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
- **MisoraApp._update_box0_char_counter** (function, L12650–L12658)
  - Signature: `def _update_box0_char_counter(self) -> None:`
  - Calls: `hasattr`, `len`, `self.lbl_box0_summary_len.config`, `self.txt_box0_summary.get`, `txt.count`
  - Called by: `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._commit_widget_edit`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._update_views`
- **MisoraApp._on_box0_metadata_edited** (function, L12660–L12703)
  - Signature: `def _on_box0_metadata_edited(self) -> bool:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._insert_text_wrapper`, `MisoraApp.on_save`
- **MisoraApp._navigate_pinned_speaker** (function, L12705–L12741)
  - Signature: `def _navigate_pinned_speaker(self, direction: str) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp.on_prev_box** (function, L12743–L12766)
  - Signature: `def on_prev_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_up`
- **MisoraApp.on_next_box** (function, L12768–L12788)
  - Signature: `def on_next_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_down`
- **MisoraApp.is_box_locked** (function, L12790–L12796)
  - Signature: `def is_box_locked(self, box_idx: int) -> bool:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._patch_as_card_header`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._show_box_paste_mode_dialog` (+11 more)
- **MisoraApp._on_toggle_card_lock** (function, L12798–L12806)
  - Signature: `def _on_toggle_card_lock(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.on_toggle_lock_current_box`
  - Called by: `MisoraApp._on_as_card_lock_click`
- **MisoraApp.on_toggle_lock_current_box** (function, L12808–L12849)
  - Signature: `def on_toggle_lock_current_box(self) -> None:`
  - Calls: `MisoraApp._patch_as_visible_card_header`, `MisoraApp._sync_as_active_highlight`, `MisoraApp._update_raw_view`, `MisoraApp._update_views`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._on_toggle_card_lock`
- **MisoraApp._resync_box_indices_from_uids** (function, L12851–L12863)
  - Signature: `def _resync_box_indices_from_uids(self) -> None:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_card_paste_caret`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_replace_all`, `MisoraApp.open_project`
- **MisoraApp._get_dialogue_measure_font** (function, L12865–L12885)
  - Signature: `def _get_dialogue_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._render_dialogue_preview_frame`
- **MisoraApp._get_ruler_measure_font** (function, L12887–L12912)
  - Signature: `def _get_ruler_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._get_available_font_families`
  - Called by: `MisoraApp._get_54d_reference_safe_w`
- **MisoraApp._get_54d_reference_safe_w** (function, L12914–L12918)
  - Signature: `def _get_54d_reference_safe_w(self) -> int:`
  - Calls: `MisoraApp._get_ruler_measure_font`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._draw_single_pixel_ruler`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`
- **MisoraApp._measure_dialogue_metrics** (function, L12920–L12987)
  - Signature: `def _measure_dialogue_metrics(self, text: str) -> Dict[str, Any]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._apply_overflow_highlights`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp.apply_auto_word_wrap`

## Nearby declarations
- Previous: `MisoraApp._commit_speaker_edit` (L12171–L12407)
- Next: `MisoraApp._update_char_overflow_indicator` (L12989–L13014)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 12385–12408
```text
                    self._highlight_dialogue_matches()
                    self._auto_resize_dialogue_box()
                    self._update_gutter_clean()
                    self._update_char_overflow_indicator(resolved_box.clean_text)
                finally:
                    self._suppress_continuous_events = prev_sup

        if not merged:
            if hasattr(self, "_refresh_continuous_box_header"):
                self._refresh_continuous_box_header(target_idx)
            elif hasattr(self, "_card_widgets") and target_idx in self._card_widgets:
                lbl_sp = self._card_widgets[target_idx].get("lbl_sp")
                if lbl_sp and lbl_sp.winfo_exists():
                    lbl_sp.config(text=updated_sp if updated_sp else "(Narration)")

        self._update_raw_view()
        self._dirty_state_changed()
        if pin_released:
            disp_sp = updated_sp or "(Narration)"
            self.show_toast(f"Speaker Pin released — speaker changed to {disp_sp}. Click 📌 to pin {disp_sp}.")
        else:
            self.show_toast(f"Renamed Box #{idx + 1} speaker to {updated_sp or '(Narration)'}")
        return True

```

### After — source lines 12989–13012
```text
    def _update_char_overflow_indicator(self, text: Optional[str] = None) -> None:
        """Update pixel-calibrated 54d x 3L indicator in dialogue header (U06, DEF-04)."""
        lbl = getattr(self, "lbl_char_overflow", None)
        if not lbl or not lbl.winfo_exists():
            return
        t = self.theme
        if getattr(self, "is_box0_active", False):
            lbl.config(text="Metadata (unmeasured)", fg=t["fg_muted"])
            return
        if text is None:
            if hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists():
                text = self.txt_dialogue.get("1.0", "end-1c")
            else:
                text = ""
        metrics = self._measure_dialogue_metrics(text)
        digit_w = max(1e-6, float(metrics["digit_w"]))
        max_px = max((l["pixel_width"] for l in metrics["lines"]), default=0)
        d_equiv = int(round(max_px / digit_w))
        line_count = metrics["line_count"]
        is_ov = bool(metrics["has_width_overflow"] or metrics["has_line_overflow"])
        ov_fg = "#c9184a" if self._is_light_theme() else "#ff5c7c"
        d_prefix = ">" if (metrics["has_width_overflow"] and d_equiv <= DIALOGUE_MAX_DIGITS) else ""
        lbl.config(
            text=f"{d_prefix}{d_equiv}/{DIALOGUE_MAX_DIGITS}d · {line_count}/{DIALOGUE_MAX_LINES}L",
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
