# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `27` — lines `12682:1` to `13184:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6590` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_box0_metadata_edited`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_box0_metadata_edited** (function, L12682–L12725)
  - Signature: `def _on_box0_metadata_edited(self) -> bool:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._insert_text_wrapper`, `MisoraApp.on_save`
- **MisoraApp._navigate_pinned_speaker** (function, L12727–L12763)
  - Signature: `def _navigate_pinned_speaker(self, direction: str) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
  - Called by: `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp.on_prev_box** (function, L12765–L12788)
  - Signature: `def on_prev_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_up`
- **MisoraApp.on_next_box** (function, L12790–L12810)
  - Signature: `def on_next_box(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._focus_continuous_box`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._update_views`
  - Called by: `MisoraApp._on_as_card_key_scroll`, `MisoraApp._on_dialogue_key_down`
- **MisoraApp.is_box_locked** (function, L12812–L12818)
  - Signature: `def is_box_locked(self, box_idx: int) -> bool:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._patch_as_card_header`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._show_box_paste_mode_dialog` (+11 more)
- **MisoraApp._on_toggle_card_lock** (function, L12820–L12828)
  - Signature: `def _on_toggle_card_lock(self, box_idx: int) -> None:`
  - Calls: `MisoraApp.on_toggle_lock_current_box`
  - Called by: `MisoraApp._on_as_card_lock_click`
- **MisoraApp.on_toggle_lock_current_box** (function, L12830–L12871)
  - Signature: `def on_toggle_lock_current_box(self) -> None:`
  - Calls: `MisoraApp._patch_as_visible_card_header`, `MisoraApp._sync_as_active_highlight`, `MisoraApp._update_raw_view`, `MisoraApp._update_views`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp._on_toggle_card_lock`
- **MisoraApp._resync_box_indices_from_uids** (function, L12873–L12885)
  - Signature: `def _resync_box_indices_from_uids(self) -> None:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._on_card_paste_caret`, `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_paste`, `MisoraApp.on_replace_all`, `MisoraApp.open_project`
- **MisoraApp._get_dialogue_measure_font** (function, L12887–L12907)
  - Signature: `def _get_dialogue_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._resolve_active_dialogue_font_parts`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._recompute_as_box0_height`, `MisoraApp._render_dialogue_preview_frame`
- **MisoraApp._get_ruler_measure_font** (function, L12909–L12934)
  - Signature: `def _get_ruler_measure_font(self) -> tkfont.Font:`
  - Calls: `MisoraApp._get_available_font_families`
  - Called by: `MisoraApp._get_54d_reference_safe_w`
- **MisoraApp._get_54d_reference_safe_w** (function, L12936–L12940)
  - Signature: `def _get_54d_reference_safe_w(self) -> int:`
  - Calls: `MisoraApp._get_ruler_measure_font`
  - Called by: `MisoraApp._compute_as_card_metrics`, `MisoraApp._draw_single_pixel_ruler`, `MisoraApp._get_word_wrap_params`, `MisoraApp._measure_dialogue_metrics`
- **MisoraApp._measure_dialogue_metrics** (function, L12942–L13009)
  - Signature: `def _measure_dialogue_metrics(self, text: str) -> Dict[str, Any]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._apply_overflow_highlights`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp.apply_auto_word_wrap`
- **MisoraApp._update_char_overflow_indicator** (function, L13011–L13036)
  - Signature: `def _update_char_overflow_indicator(self, text: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._is_light_theme`, `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`, `MisoraApp.apply_auto_word_wrap`
- **MisoraApp._apply_overflow_highlights** (function, L13038–L13069)
  - Signature: `def _apply_overflow_highlights(self, widget: Optional[tk.Text]) -> None:`
  - Calls: `MisoraApp._measure_dialogue_metrics`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._highlight_ngui_tags_for_widget`
- **MisoraApp._apply_gutter_overflow_tag** (function, L13071–L13094)
  - Signature: `def _apply_gutter_overflow_tag(self, gutter_widget: Optional[tk.Text]) -> None:`
  - Calls: `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_card_text_edited`, `MisoraApp._update_gutter_clean`
- **MisoraApp._draw_single_pixel_ruler** (function, L13096–L13147)
  - Signature: `def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._is_light_theme`
  - Called by: `MisoraApp._redraw_pixel_rulers`
- **MisoraApp._redraw_pixel_rulers** (function, L13149–L13176)
  - Signature: `def _redraw_pixel_rulers(self) -> None:`
  - Calls: `MisoraApp._draw_single_pixel_ruler`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._on_as_viewport_resized`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._render_continuous_view`
- **MisoraApp.on_revert_box** (function, L13178–L13180)
  - Signature: `def on_revert_box(self) -> None:`
  - Calls: `MisoraApp.open_file`
- **MisoraApp.on_insert_playername** (function, L13182–L13183)
  - Signature: `def on_insert_playername(self) -> None:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - Called by: `MisoraApp._on_misora_shortcut`

## Nearby declarations
- Previous: `MisoraApp._update_box0_char_counter` (L12672–L12680)
- Next: `MisoraApp._build_xuat_batch_targets` (L13185–L13258)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 12658–12681
```text
                ),
                label=f"Edit {self.current_file_path.name if self.current_file_path else 'text'}"
            )
            self._plain_text_content = new_content
            if self.current_file_path and self.current_file_path in self.open_documents:
                self.open_documents[self.current_file_path]["plain_text"] = new_content
            self._mark_document_dirty(self.current_file_path)
            self._auto_resize_dialogue_box()
            self._highlight_ngui_tags()
            self._highlight_dialogue_matches()
            self._update_gutter_clean()
            self._update_char_overflow_indicator(new_content)
            return True

    def _update_box0_char_counter(self) -> None:
        if not hasattr(self, "lbl_box0_summary_len") or not hasattr(self, "txt_box0_summary"):
            return
        txt = self.txt_box0_summary.get("1.0", "end-1c")
        chars = len(txt)
        lines = txt.count("\n") + (1 if txt else 0)
        self.lbl_box0_summary_len.config(
            text=f"Summary: {chars} chars | {lines} lines (In-game display: ~3-4 lines)"
        )

```

### After — source lines 13185–13208
```text
    def _build_xuat_batch_targets(
        self,
        doc: Any,
        boxes_or_indices: Iterable[Any],
        orig_jp_map: Dict[int, str],
    ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:
        """Resolve modified boxes/indices to deterministic BatchSyncTargets and caller metadata."""
        targets: List[BatchSyncTarget] = []
        meta: Dict[str, Any] = {
            "uid_to_indices": {},
            "index_to_uid": {},
            "token_to_indices": {},
            "token_to_uid": {},
            "ineligible_indices": set(),
            "ineligible_uids": set(),
            "ineligible_box_count": 0,
        }
        ineligible_tokens: Set[str] = set()
        boxes = getattr(doc, "boxes", None) if doc else None
        for seq, item in enumerate(boxes_or_indices):
            if isinstance(item, int):
                b_idx = item
                if not boxes or not (0 <= b_idx < len(boxes)):
                    meta["ineligible_indices"].add(b_idx)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
