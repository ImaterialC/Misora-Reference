# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `13` — lines `5845:1` to `6337:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6463` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._open_speaker_autocomplete`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._open_speaker_autocomplete** (function, L5845–L5893)
  - Signature: `def _open_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.withdraw`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_focus_in`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`
- **MisoraApp._get_monitor_work_area** (function, L5895–L5905)
  - Signature: `def _get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]:`
  - Calls: `_get_work_area`, `int`, `self.winfo_screenheight`, `self.winfo_screenwidth`
  - Called by: `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._refresh_speaker_autocomplete** (function, L5907–L5943)
  - Signature: `def _refresh_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._get_monitor_work_area`, `MisoraApp._get_speaker_autocomplete_candidates`, `MisoraApp._is_speaker_popup_open`, `MisoraApp.deiconify`
  - Called by: `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._close_speaker_autocomplete** (function, L5945–L5964)
  - Signature: `def _close_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp.withdraw`
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._flush_active_widget`, `MisoraApp._jump_to_speaker`, `MisoraApp._on_speaker_dropdown_clicked`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_escape`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp._teardown_app_resources`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp._on_speaker_focus_in** (function, L5966–L5976)
  - Signature: `def _on_speaker_focus_in(self) -> None:`
  - Calls: `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._on_speaker_entry_clicked** (function, L5978–L5982)
  - Signature: `def _on_speaker_entry_clicked(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._on_speaker_key_release** (function, L5984–L5999)
  - Signature: `def _on_speaker_key_release(self, event: Optional[tk.Event]) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._on_speaker_nav_down** (function, L6001–L6013)
  - Signature: `def _on_speaker_nav_down(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._on_speaker_nav_up** (function, L6015–L6027)
  - Signature: `def _on_speaker_nav_up(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`
- **MisoraApp._on_speaker_enter** (function, L6029–L6042)
  - Signature: `def _on_speaker_enter(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`
- **MisoraApp._on_speaker_escape** (function, L6044–L6046)
  - Signature: `def _on_speaker_escape(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
- **MisoraApp._on_speaker_listbox_click** (function, L6048–L6054)
  - Signature: `def _on_speaker_listbox_click(self, event: tk.Event) -> None:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`
- **MisoraApp._accept_speaker_autocomplete_selection** (function, L6056–L6075)
  - Signature: `def _accept_speaker_autocomplete_selection(self) -> Optional[str]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_listbox_click`
- **MisoraApp._restore_speaker_entry_focus** (function, L6077–L6095)
  - Signature: `def _restore_speaker_entry_focus(self) -> None:`
  - Calls: `getattr`, `hasattr`, `self.entry_speaker.cget`, `self.entry_speaker.focus_force`, `self.entry_speaker.icursor`, `self.entry_speaker.winfo_exists`, `str`
- **MisoraApp._on_speaker_focus_out** (function, L6097–L6106)
  - Signature: `def _on_speaker_focus_out(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `getattr`, `self.after`, `self.after_cancel`
- **MisoraApp._on_speaker_focus_out_deferred** (function, L6108–L6119)
  - Signature: `def _on_speaker_focus_out_deferred(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_widget_in_speaker_popup`
- **MisoraApp._on_speaker_virtual_edit** (function, L6121–L6125)
  - Signature: `def _on_speaker_virtual_edit(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._assign_speaker_to_current_box** (function, L6127–L6131)
  - Signature: `def _assign_speaker_to_current_box(self, new_speaker: str) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
- **MisoraApp._append_speaker_attribute** (function, L6133–L6138)
  - Signature: `def _append_speaker_attribute(self, attr_suffix: str) -> None:`
  - Calls: `MisoraApp._on_speaker_edited`, `MisoraApp.show_toast`
- **MisoraApp._prompt_append_speaker_attribute** (function, L6140–L6176)
  - Signature: `def _prompt_append_speaker_attribute(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
- **MisoraApp._prompt_append_speaker_attribute._safe_close** (function, L6162–L6164)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None):`
  - Calls: `dlg.destroy`, `safe_grab_release`
- **MisoraApp._prompt_append_speaker_attribute._commit** (function, L6166–L6170)
  - Signature: `def _commit():`
  - Calls: `_safe_close`, `self._append_speaker_attribute`, `var_attr.get`, `var_attr.get.strip`
- **MisoraApp._is_widget_packed** (function, L6181–L6186)
  - Signature: `@staticmethod def _is_widget_packed(w: tk.Widget) -> bool:`
  - Calls: `bool`, `w.pack_info`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._get_active_text_widget`, `MisoraApp._hide_dialogue_preview_and_restore_editor`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._on_toggle_ngui_ribbon`, `MisoraApp._rebuild_quick_edit_widgets`, `MisoraApp._render_continuous_view`, `MisoraApp._set_left_panel_visible`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_bottom_tab` (+2 more)
- **MisoraApp._on_toggle_line_numbers** (function, L6188–L6239)
  - Signature: `def _on_toggle_line_numbers(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp._update_gutter_clean`, `MisoraApp.show_toast`, `_ReplaceRowProxy.pack`, `_ReplaceRowProxy.pack_forget`
- **MisoraApp._on_toggle_column_ruler** (function, L6241–L6271)
  - Signature: `def _on_toggle_column_ruler(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp.show_toast`
- **MisoraApp._update_gutter_clean** (function, L6273–L6286)
  - Signature: `def _update_gutter_clean(self) -> None:`
  - Calls: `MisoraApp._apply_gutter_overflow_tag`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._update_views`
- **MisoraApp._sync_continuous_gutter_scroll** (function, L6288–L6294)
  - Signature: `def _sync_continuous_gutter_scroll(self, *args) -> None:`
  - Calls: `hasattr`, `self.gutter_cont.yview_moveto`
- **MisoraApp._on_continuous_vscroll** (function, L6296–L6303)
  - Signature: `def _on_continuous_vscroll(self, *args) -> None:`
  - Calls: `hasattr`, `self.gutter_cont.yview`, `self.txt_continuous.yview`
- **MisoraApp._highlight_secret_whitespace** (function, L6305–L6310)
  - Signature: `def _highlight_secret_whitespace(self, text_widget: tk.Text) -> None:`
  - Calls: `text_widget.tag_remove`
  - Called by: `MisoraApp._update_views`
- **MisoraApp._shortcut_wrap** (function, L6315–L6317)
  - Signature: `def _shortcut_wrap(self, open_tag: str, close_tag: str) -> str:`
  - Calls: `MisoraApp.apply_ngui_wrapper`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._shortcut_undo** (function, L6319–L6321)
  - Signature: `def _shortcut_undo(self) -> str:`
  - Calls: `MisoraApp.on_undo`
- **MisoraApp._shortcut_redo** (function, L6323–L6325)
  - Signature: `def _shortcut_redo(self) -> str:`
  - Calls: `MisoraApp.on_redo`
- **MisoraApp._set_ribbon_colors** (function, L6327–L6336)
  - Signature: `def _set_ribbon_colors(self, primary_hex: str, secondary_hex: str) -> None:`
  - Calls: `HEX_COLOR_RE.match`, `hasattr`, `primary_hex.lower`, `secondary_hex.lower`, `self.btn_ribbon_swatch.configure`

## Nearby declarations
- Previous: `MisoraApp._get_speaker_autocomplete_candidates` (L5817–L5843)
- Next: `MisoraApp._apply_active_ribbon_color` (L6338–L6340)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 5821–5844
```text
        if self.current_doc:
            for act in sorted(self.current_doc.actors()):
                if act and act not in seen_vals:
                    seen_vals.add(act)
                    items.append((act, act))
        if "{playername}" not in seen_vals and "{0}" not in seen_vals:
            items.append(("{playername}", "{playername}"))
        items.append(("(Narration — Clear Speaker)", ""))

        q = (filter_text or "").strip().lower()
        if not q:
            return items

        prefix_hits: List[Tuple[str, str]] = []
        substr_hits: List[Tuple[str, str]] = []
        for label, val in items:
            lbl_l = label.lower()
            val_l = val.lower()
            if lbl_l.startswith(q) or (val_l and val_l.startswith(q)):
                prefix_hits.append((label, val))
            elif q in lbl_l or (val_l and q in val_l):
                substr_hits.append((label, val))
        return prefix_hits + substr_hits

```

### After — source lines 6338–6361
```text
    def _apply_active_ribbon_color(self) -> None:
        code = self._active_ngui_color[1:].upper()
        self.apply_ngui_wrapper(f"[{code}]", "[-]")

    def _apply_active_ribbon_gradient(self) -> None:
        c0 = self._active_ngui_color[1:].upper()
        c1 = self._active_ngui_grad_end[1:].upper()
        self.apply_ngui_wrapper(f"[{c0}-{c1}]", "[-]")

    def on_open_color_picker(self) -> None:
        self.logger.info(
            "UI / Theme / Config",
            f"Opening NGUI Color & Gradient Picker (primary={self._active_ngui_color}, secondary={self._active_ngui_grad_end})",
        )
        if self._color_picker_win is not None and self._color_picker_win.winfo_exists():
            self._color_picker_win.lift()
            self._color_picker_win.focus_set()
            return
        self._color_picker_win = NguiColorPickerPopup(
            self,
            primary_hex=self._active_ngui_color,
            secondary_hex=self._active_ngui_grad_end,
        )

```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
