# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `11` — lines `5639:1` to `6218:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `section_comment` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7492` (heuristic only)

## Enclosing scope
- `MisoraApp`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._on_debug_settings_changed** (function, L5642–L5653)
  - Signature: `def _on_debug_settings_changed(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
- **MisoraApp._sync_debug_menu_states** (function, L5655–L5661)
  - Signature: `def _sync_debug_menu_states(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `self.debug_menu.entryconfig`
- **MisoraApp._on_open_debug_log_file** (function, L5663–L5673)
  - Signature: `def _on_open_debug_log_file(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `messagebox.showinfo`, `os.startfile`, `self.logger.error`, `str`, `subprocess.Popen`
- **MisoraApp._on_clear_debug_log_file** (function, L5675–L5678)
  - Signature: `def _on_clear_debug_log_file(self) -> None:`
  - Calls: `MisoraApp.show_toast`
- **MisoraApp._on_speaker_dropdown_clicked** (function, L5683–L5731)
  - Signature: `def _on_speaker_dropdown_clicked(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
- **MisoraApp._jump_to_speaker** (function, L5733–L5767)
  - Signature: `def _jump_to_speaker(self, speaker_name: str) -> Optional[int]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
- **MisoraApp._is_widget_in_speaker_popup** (function, L5769–L5784)
  - Signature: `def _is_widget_in_speaker_popup(self, widget: Optional[tk.Misc]) -> bool:`
  - Calls: `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_focus_out_deferred`
- **MisoraApp._is_speaker_popup_open** (function, L5786–L5793)
  - Signature: `def _is_speaker_popup_open(self) -> bool:`
  - Calls: `bool`, `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`, `MisoraApp._on_speaker_nav_up`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._get_speaker_autocomplete_candidates** (function, L5795–L5821)
  - Signature: `def _get_speaker_autocomplete_candidates(self, filter_text: str) -> List[Tuple[str, str]]:`
  - Calls: `items.append`, `label.lower`, `lbl_l.startswith`, `prefix_hits.append`, `seen_vals.add`, `self.current_doc.actors`, `set`, `sorted`, `strip`, `strip.lower`, `substr_hits.append`, `val.lower` (+1 more)
  - Called by: `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._open_speaker_autocomplete** (function, L5823–L5871)
  - Signature: `def _open_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.withdraw`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_focus_in`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`
- **MisoraApp._get_monitor_work_area** (function, L5873–L5883)
  - Signature: `def _get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]:`
  - Calls: `_get_work_area`, `int`, `self.winfo_screenheight`, `self.winfo_screenwidth`
  - Called by: `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._refresh_speaker_autocomplete** (function, L5885–L5921)
  - Signature: `def _refresh_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._get_monitor_work_area`, `MisoraApp._get_speaker_autocomplete_candidates`, `MisoraApp._is_speaker_popup_open`, `MisoraApp.deiconify`
  - Called by: `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._close_speaker_autocomplete** (function, L5923–L5942)
  - Signature: `def _close_speaker_autocomplete(self) -> None:`
  - Calls: `MisoraApp.destroy`, `MisoraApp.withdraw`
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._flush_active_widget`, `MisoraApp._jump_to_speaker`, `MisoraApp._on_speaker_dropdown_clicked`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_escape`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp._teardown_app_resources`, `MisoraApp.on_next_box`, `MisoraApp.on_prev_box`
- **MisoraApp._on_speaker_focus_in** (function, L5944–L5954)
  - Signature: `def _on_speaker_focus_in(self) -> None:`
  - Calls: `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._on_speaker_entry_clicked** (function, L5956–L5960)
  - Signature: `def _on_speaker_entry_clicked(self) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._on_speaker_key_release** (function, L5962–L5977)
  - Signature: `def _on_speaker_key_release(self, event: Optional[tk.Event]) -> None:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._on_speaker_nav_down** (function, L5979–L5991)
  - Signature: `def _on_speaker_nav_down(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`, `MisoraApp._open_speaker_autocomplete`
- **MisoraApp._on_speaker_nav_up** (function, L5993–L6005)
  - Signature: `def _on_speaker_nav_up(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._is_speaker_popup_open`
- **MisoraApp._on_speaker_enter** (function, L6007–L6020)
  - Signature: `def _on_speaker_enter(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`
- **MisoraApp._on_speaker_escape** (function, L6022–L6024)
  - Signature: `def _on_speaker_escape(self, _event: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
- **MisoraApp._on_speaker_listbox_click** (function, L6026–L6032)
  - Signature: `def _on_speaker_listbox_click(self, event: tk.Event) -> None:`
  - Calls: `MisoraApp._accept_speaker_autocomplete_selection`
- **MisoraApp._accept_speaker_autocomplete_selection** (function, L6034–L6053)
  - Signature: `def _accept_speaker_autocomplete_selection(self) -> Optional[str]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_listbox_click`
- **MisoraApp._restore_speaker_entry_focus** (function, L6055–L6073)
  - Signature: `def _restore_speaker_entry_focus(self) -> None:`
  - Calls: `getattr`, `hasattr`, `self.entry_speaker.cget`, `self.entry_speaker.focus_force`, `self.entry_speaker.icursor`, `self.entry_speaker.winfo_exists`, `str`
- **MisoraApp._on_speaker_focus_out** (function, L6075–L6084)
  - Signature: `def _on_speaker_focus_out(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `getattr`, `self.after`, `self.after_cancel`
- **MisoraApp._on_speaker_focus_out_deferred** (function, L6086–L6097)
  - Signature: `def _on_speaker_focus_out_deferred(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._is_widget_in_speaker_popup`
- **MisoraApp._on_speaker_virtual_edit** (function, L6099–L6103)
  - Signature: `def _on_speaker_virtual_edit(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._is_speaker_popup_open`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._assign_speaker_to_current_box** (function, L6105–L6109)
  - Signature: `def _assign_speaker_to_current_box(self, new_speaker: str) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
- **MisoraApp._append_speaker_attribute** (function, L6111–L6116)
  - Signature: `def _append_speaker_attribute(self, attr_suffix: str) -> None:`
  - Calls: `MisoraApp._on_speaker_edited`, `MisoraApp.show_toast`
- **MisoraApp._prompt_append_speaker_attribute** (function, L6118–L6154)
  - Signature: `def _prompt_append_speaker_attribute(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
- **MisoraApp._prompt_append_speaker_attribute._safe_close** (function, L6140–L6142)
  - Signature: `def _safe_close(_e: Optional[tk.Event] = None):`
  - Calls: `MisoraApp.destroy`
- **MisoraApp._prompt_append_speaker_attribute._commit** (function, L6144–L6148)
  - Signature: `def _commit():`
  - Calls: `_safe_close`, `self._append_speaker_attribute`, `var_attr.get`, `var_attr.get.strip`
- **MisoraApp._is_widget_packed** (function, L6159–L6164)
  - Signature: `@staticmethod def _is_widget_packed(w: tk.Widget) -> bool:`
  - Calls: `bool`, `w.pack_info`
  - Called by: `MisoraApp._commit_widget_edit`, `MisoraApp._get_active_text_widget`, `MisoraApp._hide_dialogue_preview_and_restore_editor`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_toggle_column_ruler`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._on_toggle_ngui_ribbon`, `MisoraApp._rebuild_quick_edit_widgets`, `MisoraApp._render_continuous_view`, `MisoraApp._set_left_panel_visible`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_bottom_tab` (+2 more)
- **MisoraApp._on_toggle_line_numbers** (function, L6166–L6217)
  - Signature: `def _on_toggle_line_numbers(self) -> None:`
  - Calls: `MisoraApp._is_widget_packed`, `MisoraApp._redraw_pixel_rulers`, `MisoraApp._save_user_prefs`, `MisoraApp._sync_gd_scroll_bounds`, `MisoraApp._update_gutter_clean`, `MisoraApp.show_toast`, `_ReplaceRowProxy.pack`, `_ReplaceRowProxy.pack_forget`

## Nearby declarations
- Previous: `MisoraApp._build_main_panels._on_cont_canvas_configure` (L5301–L5310)
- Next: `MisoraApp._on_toggle_column_ruler` (L6219–L6249)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 5615–5638
```text
        raw_scroll_y.pack(side="right", fill="y")
        raw_scroll_x = tk.Scrollbar(raw_container, orient="horizontal")
        raw_scroll_x.pack(side="bottom", fill="x")

        self.txt_raw = tk.Text(
            raw_container,
            wrap="none",
            state="disabled",
            font=("Consolas", r_sz),
            bg=self._shift_hex(t["bg_editor"], -6),
            fg=t["fg_muted"],
            insertbackground=t["misora_pink"],
            padx=8,
            pady=6,
            bd=1,
            relief="solid",
            yscrollcommand=raw_scroll_y.set,
            xscrollcommand=raw_scroll_x.set
        )
        self.txt_raw.pack(fill="both", expand=True)
        raw_scroll_y.config(command=self.txt_raw.yview)
        raw_scroll_x.config(command=self.txt_raw.xview)
        self._switch_bottom_tab("raw", flush=False)

```

### After — source lines 6219–6242
```text
    def _on_toggle_column_ruler(self) -> None:
        """Toggle column ruler visibility with safe layout anchoring."""
        visible = bool(self.var_show_column_ruler.get())
        self.show_column_ruler = visible
        if hasattr(self, "ruler_clean"):
            if visible:
                if hasattr(self, "clean_editor_row") and not self._is_widget_packed(self.ruler_clean):
                    try:
                        self.ruler_clean.pack(before=self.clean_editor_row, side="top", fill="x", pady=(0, 2))
                    except Exception:
                        self.ruler_clean.pack(side="top", fill="x", pady=(0, 2))
            else:
                if self._is_widget_packed(self.ruler_clean):
                    self.ruler_clean.pack_forget()
        if hasattr(self, "ruler_cont"):
            if visible:
                if hasattr(self, "cont_editor_row") and not self._is_widget_packed(self.ruler_cont):
                    try:
                        self.ruler_cont.pack(before=self.cont_editor_row, side="top", fill="x", padx=8, pady=(2, 2))
                    except Exception:
                        self.ruler_cont.pack(side="top", fill="x", padx=8, pady=(2, 2))
            else:
                if self._is_widget_packed(self.ruler_cont):
                    self.ruler_cont.pack_forget()
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
