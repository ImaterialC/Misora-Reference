# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `18` — lines `8275:1` to `8756:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6125` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._toggle_continuous_shortcut`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._toggle_continuous_shortcut** (function, L8275–L8277)
  - Signature: `def _toggle_continuous_shortcut(self) -> None:`
  - Calls: `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._on_ctrl_h** (function, L8279–L8282)
  - Signature: `def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_replace`
- **MisoraApp._on_ctrl_f** (function, L8284–L8287)
  - Signature: `def _on_ctrl_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find`
- **MisoraApp._on_ctrl_shift_f** (function, L8289–L8292)
  - Signature: `def _on_ctrl_shift_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find_in_files`
- **MisoraApp._clear_hidden_box0_widgets** (function, L8297–L8348)
  - Signature: `def _clear_hidden_box0_widgets(self) -> None:`
  - Calls: `MisoraApp._update_box0_char_counter`
  - Called by: `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.open_file`
- **MisoraApp._flush_active_widget** (function, L8350–L8394)
  - Signature: `def _flush_active_widget(self) -> bool:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_in_speaker_popup`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.on_enter_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
- **MisoraApp._norm_meta_path_key** (function, L8396–L8404)
  - Signature: `@staticmethod def _norm_meta_path_key(fp: Optional[Union[str, Path]]) -> str:`
  - Calls: `Path`, `Path.resolve`, `os.path.abspath`, `os.path.normcase`, `os.path.normpath`, `str`
  - Called by: `BatchTranslateDialog._is_target_doc_active`, `BatchTranslateDialog._start_batch`, `MisoraApp._ensure_delta_target_active`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._prune_document_caches`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_active_document_state`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.close_file`, `MisoraApp.open_file`
- **MisoraApp._extract_or_compute_bundle_fingerprint** (function, L8406–L8423)
  - Signature: `def _extract_or_compute_bundle_fingerprint( self, doc: Any, file_path: Path ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp.on_replace_all`, `MisoraApp.open_file`
- **MisoraApp._refresh_entry_source_fingerprint** (function, L8425–L8443)
  - Signature: `def _refresh_entry_source_fingerprint( self, entry: Optional[Dict[str, Any]], file_path: Path ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`
- **MisoraApp.open_file** (function, L8445–L8730)
  - Signature: `def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._reset_speaker_pin` (+5 more)
  - Called by: `MisoraApp._ensure_delta_target_active`, `MisoraApp._handle_dropped_paths`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_opened_files_click`, `MisoraApp._process_opened_folder`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._select_result_index`, `MisoraApp.close_file`, `MisoraApp.on_force_open_file`, `MisoraApp.on_open_file`, `MisoraApp.on_reload`, `MisoraApp.on_revert_box` (+1 more)
- **MisoraApp._update_empty_state_visibility** (function, L8732–L8755)
  - Signature: `def _update_empty_state_visibility(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.continuous_wrap.pack`, `self.continuous_wrap.pack_forget`, `self.continuous_wrap.winfo_manager`, `self.empty_state_frame.pack`, `self.empty_state_frame.pack_forget`, `self.empty_state_frame.winfo_manager`, `self.gd_scroll_wrap.pack`, `self.gd_scroll_wrap.pack_forget`, `self.gd_scroll_wrap.winfo_manager` (+1 more)
  - Called by: `MisoraApp.__init__`, `MisoraApp._update_views`

## Nearby declarations
- Previous: `MisoraApp._bind_shortcuts` (L8214–L8273)
- Next: `MisoraApp._update_views` (L8757–L8953)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 8251–8274
```text
        self.bind("<Alt-Down>", lambda e: self.on_next_box())
        self.bind("<Control-t>", lambda e: self.on_open_translator_assistant())
        self.bind("<Control-Shift-T>", lambda e: self.on_copy_ai_prompt())
        self.bind("<Control-Shift-t>", lambda e: self.on_copy_ai_prompt())
        self.bind("<Control-Shift-C>", lambda e: self.on_copy_script())
        self.bind("<Control-Shift-c>", lambda e: self.on_copy_script())
        self.bind("<Control-Shift-V>", lambda e: self.on_paste_cross_box())
        self.bind("<Control-Shift-v>", lambda e: self.on_paste_cross_box())
        self.bind("<Control-Shift-I>", lambda e: self.on_import_script())
        self.bind("<Control-Shift-i>", lambda e: self.on_import_script())
        self.bind("<Control-Shift-E>", lambda e: self.on_export_script())
        self.bind("<Control-Shift-e>", lambda e: self.on_export_script())
        self.bind("<Control-l>", lambda e: self.on_toggle_lock_current_box())
        self.bind("<Control-L>", lambda e: self.on_toggle_lock_current_box())
        self.bind("<Control-Alt-x>", lambda e: self.on_box_cut())
        self.bind("<Control-Alt-X>", lambda e: self.on_box_cut())
        self.bind("<Control-Alt-c>", lambda e: self.on_box_copy())
        self.bind("<Control-Alt-C>", lambda e: self.on_box_copy())
        self.bind("<Control-Alt-v>", lambda e: self.on_box_paste())
        self.bind("<Control-Alt-V>", lambda e: self.on_box_paste())
        self.bind("<Control-Alt-a>", lambda e: self.on_select_whole_story())
        self.bind("<Control-Alt-A>", lambda e: self.on_select_whole_story())
        self.bind("<F8>", lambda e: self.on_translate_current_box())

```

### After — source lines 8757–8780
```text
    def _update_views(self) -> None:
        """Update Game Display View (Page or Continuous, Raw or Compiled Preview) and Raw AST View."""
        self._update_empty_state_visibility()
        self._sync_preview_toggle_availability()
        self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        if hasattr(self, "_sync_raw_edit_buttons"):
            self._sync_raw_edit_buttons()
        compiled = self.var_preview_compiled.get()

        if not self.current_doc:
            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
                self.panel_box0_metadata.pack_forget()
            self._clear_hidden_box0_widgets()
            self._hide_dialogue_preview_and_restore_editor()
            self._clear_card_registry()  # S4: prune stale card refs on plain-text / empty state
            self.speaker_var.set("")
            self.lbl_box_counter.config(text="Box: 0 / 0")
            self.lbl_voice_cue.config(text="")

            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            if compiled:
                self._insert_compiled_ngui_text(self.txt_dialogue, "1.0", self._plain_text_content)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
