# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `16` — lines `8423:1` to `8970:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7623` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.open_file`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.open_file** (function, L8423–L8708)
  - Signature: `def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._dirty_state_changed`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._extract_or_compute_bundle_fingerprint`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_active_widget`, `MisoraApp._norm_meta_path_key`, `MisoraApp._prune_document_caches`, `MisoraApp._record_saved_checkpoint`, `MisoraApp._reset_speaker_pin` (+4 more)
  - Called by: `MisoraApp._ensure_delta_target_active`, `MisoraApp._handle_dropped_paths`, `MisoraApp._handle_stale_disk_diverged_before_save`, `MisoraApp._on_opened_files_click`, `MisoraApp._process_opened_folder`, `MisoraApp._prompt_external_bundle_conflict`, `MisoraApp._select_result_index`, `MisoraApp.close_file`, `MisoraApp.on_force_open_file`, `MisoraApp.on_open_file`, `MisoraApp.on_reload`, `MisoraApp.on_revert_box` (+1 more)
- **MisoraApp._update_empty_state_visibility** (function, L8710–L8733)
  - Signature: `def _update_empty_state_visibility(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.continuous_wrap.pack`, `self.continuous_wrap.pack_forget`, `self.continuous_wrap.winfo_manager`, `self.empty_state_frame.pack`, `self.empty_state_frame.pack_forget`, `self.empty_state_frame.winfo_manager`, `self.gd_scroll_wrap.pack`, `self.gd_scroll_wrap.pack_forget`, `self.gd_scroll_wrap.winfo_manager` (+1 more)
  - Called by: `MisoraApp.__init__`, `MisoraApp._update_views`
- **MisoraApp._update_views** (function, L8735–L8931)
  - Signature: `def _update_views(self) -> None:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._clear_card_registry`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._focus_continuous_box`, `MisoraApp._hide_dialogue_preview_and_restore_editor`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._highlight_secret_whitespace`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._is_widget_packed`, `MisoraApp._refresh_mtl_drawer_box` (+13 more)
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._poll_mtl_queue`, `MisoraApp._reset_editor_to_empty_state` (+18 more)
- **MisoraApp._update_raw_view** (function, L8933–L8969)
  - Signature: `def _update_raw_view(self) -> None:`
  - Calls: `active_rec_indices.add`, `enumerate`, `getattr`, `join`, `len`, `raw_lines.append`, `self.txt_raw.config`, `self.txt_raw.delete`, `self.txt_raw.insert`, `self.txt_raw.see`, `set`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_focus_in`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box` (+2 more)

## Nearby declarations
- Previous: `MisoraApp._refresh_entry_source_fingerprint` (L8403–L8421)
- Next: `MisoraApp._sync_raw_edit_buttons` (L8971–L8993)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 8399–8422
```text
                    f"Could not compute bundle fingerprint for '{file_path}': {exc}",
                )
        return None

    def _refresh_entry_source_fingerprint(
        self, entry: Optional[Dict[str, Any]], file_path: Path
    ) -> Optional[FileFingerprint]:
        """Refresh entry['source_fingerprint'] after bundle write/reload without failing save."""
        fp: Optional[FileFingerprint] = None
        try:
            p = Path(file_path)
            if p.is_file():
                fp = compute_file_fingerprint(p)
        except Exception as exc:
            if getattr(self, "logger", None):
                self.logger.warning(
                    "File I/O",
                    f"Could not refresh bundle fingerprint for '{file_path}': {exc}",
                )
            fp = None
        if isinstance(entry, dict):
            entry["source_fingerprint"] = fp
        return fp

```

### After — source lines 8971–8994
```text
    def _sync_raw_edit_buttons(self) -> None:
        """Sync visibility and enabled state of Raw Commands edit/apply/cancel buttons."""
        in_edit = bool(getattr(self, "_raw_edit_mode", False))
        has_doc = self.current_doc is not None
        if hasattr(self, "btn_edit_raw") and self.btn_edit_raw.winfo_exists():
            if in_edit:
                self.btn_edit_raw.pack_forget()
            else:
                self.btn_edit_raw.config(state="normal" if has_doc else "disabled")
                if not self.btn_edit_raw.winfo_manager():
                    self.btn_edit_raw.pack(side="right", padx=(4, 0))
        if hasattr(self, "btn_apply_raw") and self.btn_apply_raw.winfo_exists():
            if in_edit:
                if not self.btn_apply_raw.winfo_manager():
                    self.btn_apply_raw.pack(side="right", padx=(4, 0))
            else:
                self.btn_apply_raw.pack_forget()
        if hasattr(self, "btn_cancel_raw") and self.btn_cancel_raw.winfo_exists():
            if in_edit:
                if not self.btn_cancel_raw.winfo_manager():
                    self.btn_cancel_raw.pack(side="right", padx=(4, 0))
            else:
                self.btn_cancel_raw.pack_forget()

```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
