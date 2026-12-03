# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `12` — lines `5354:1` to `5844:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `function_statement` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6328` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._build_main_panels`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._build_main_panels** (function, L4082–L5659)
  - Signature: `def _build_main_panels(self) -> None:`
  - Calls: `MisoraApp._configure_editor_rich_tags`, `MisoraApp._get_dialogue_font_tuple`, `MisoraApp._install_shortcuts_bindtag`, `MisoraApp._is_dark_color`, `MisoraApp._is_light_theme`, `MisoraApp._shift_hex`, `MisoraApp._switch_bottom_tab`, `MisoraApp._switch_dock_tab`, `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._on_debug_settings_changed** (function, L5664–L5675)
  - Signature: `def _on_debug_settings_changed(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
- **MisoraApp._sync_debug_menu_states** (function, L5677–L5683)
  - Signature: `def _sync_debug_menu_states(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `self.debug_menu.entryconfig`
- **MisoraApp._on_open_debug_log_file** (function, L5685–L5695)
  - Signature: `def _on_open_debug_log_file(self) -> None:`
  - Calls: `DEBUG_LOG_PATH.is_file`, `messagebox.showinfo`, `os.startfile`, `self.logger.error`, `str`, `subprocess.Popen`
- **MisoraApp._on_clear_debug_log_file** (function, L5697–L5700)
  - Signature: `def _on_clear_debug_log_file(self) -> None:`
  - Calls: `MisoraApp.show_toast`
- **MisoraApp._on_speaker_dropdown_clicked** (function, L5705–L5753)
  - Signature: `def _on_speaker_dropdown_clicked(self) -> None:`
  - Calls: `MisoraApp._close_speaker_autocomplete`
- **MisoraApp._jump_to_speaker** (function, L5755–L5789)
  - Signature: `def _jump_to_speaker(self, speaker_name: str) -> Optional[int]:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._focus_continuous_box`, `MisoraApp._update_views`, `MisoraApp.show_toast`
- **MisoraApp._is_widget_in_speaker_popup** (function, L5791–L5806)
  - Signature: `def _is_widget_in_speaker_popup(self, widget: Optional[tk.Misc]) -> bool:`
  - Calls: `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_focus_out_deferred`
- **MisoraApp._is_speaker_popup_open** (function, L5808–L5815)
  - Signature: `def _is_speaker_popup_open(self) -> bool:`
  - Calls: `bool`, `getattr`, `popup.winfo_exists`
  - Called by: `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_entry_clicked`, `MisoraApp._on_speaker_key_release`, `MisoraApp._on_speaker_nav_down`, `MisoraApp._on_speaker_nav_up`, `MisoraApp._on_speaker_virtual_edit`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._refresh_speaker_autocomplete`
- **MisoraApp._get_speaker_autocomplete_candidates** (function, L5817–L5843)
  - Signature: `def _get_speaker_autocomplete_candidates(self, filter_text: str) -> List[Tuple[str, str]]:`
  - Calls: `items.append`, `label.lower`, `lbl_l.startswith`, `prefix_hits.append`, `seen_vals.add`, `self.current_doc.actors`, `set`, `sorted`, `strip`, `strip.lower`, `substr_hits.append`, `val.lower` (+1 more)
  - Called by: `MisoraApp._refresh_speaker_autocomplete`

## Nearby declarations
- Previous: `MisoraApp._build_main_panels._on_cont_canvas_configure` (L5323–L5332)
- Next: `MisoraApp._open_speaker_autocomplete` (L5845–L5893)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 5330–5353
```text
                    except Exception:
                        pass
                self._cont_resize_job = self.after(15, lambda w=new_w, h=new_h: self._on_as_viewport_resized(w, h))
        self.cont_canvas.bind("<Configure>", _on_cont_canvas_configure)
        self.cont_canvas.bind("<MouseWheel>", self._on_as_mousewheel)
        self.cont_stream_frame.bind("<MouseWheel>", self._on_as_mousewheel)

        # Vertical Line Numbers Gutter for Continuous View (Plain text fallback)
        self.gutter_cont = tk.Text(
            self.cont_editor_row,
            width=4,
            font=("Consolas", max(8, d_sz - 1)),
            bg=gutter_bg,
            fg=gutter_fg,
            bd=0,
            relief="flat",
            wrap="none",
            takefocus=0,
            cursor="arrow",
            padx=2,
            pady=10,
            spacing1=3,
            spacing3=4,
        )
```

### After — source lines 5845–5868
```text
    def _open_speaker_autocomplete(self) -> None:
        """Open or refresh the lightweight Google-style speaker autocomplete popup beneath entry_speaker."""
        if getattr(self, "_destroyed", False):
            return
        if getattr(self, "is_box0_active", False) or not self.current_doc or not self.current_doc.boxes:
            return
        if not hasattr(self, "entry_speaker") or not self.entry_speaker.winfo_exists():
            return
        if str(self.entry_speaker.cget("state")) == "disabled":
            return

        if not self._is_speaker_popup_open():
            t = self.theme
            editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
            hl_fg = best_contrast_fg(t["highlight_bg"], t["misora_pink"], "#ffffff")

            popup = tk.Toplevel(self)
            popup.withdraw()
            popup.overrideredirect(True)
            popup.transient(self)
            popup.configure(bg=t["border"], bd=1, relief="solid")

            lb = tk.Listbox(
                popup,
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
