# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `19` — lines `8757:1` to `9297:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7377` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._update_views`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._update_views** (function, L8757–L8953)
  - Signature: `def _update_views(self) -> None:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._clear_card_registry`, `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._focus_continuous_box`, `MisoraApp._hide_dialogue_preview_and_restore_editor`, `MisoraApp._highlight_continuous_matches`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._highlight_secret_whitespace`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._is_widget_packed`, `MisoraApp._refresh_mtl_drawer_box` (+13 more)
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._commit_speaker_edit`, `MisoraApp._jump_to_speaker`, `MisoraApp._navigate_pinned_speaker`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_toggle_continuous_view`, `MisoraApp._on_toggle_preview_compiled`, `MisoraApp._poll_mtl_queue`, `MisoraApp._reset_editor_to_empty_state` (+18 more)
- **MisoraApp._update_raw_view** (function, L8955–L8991)
  - Signature: `def _update_raw_view(self) -> None:`
  - Calls: `active_rec_indices.add`, `enumerate`, `getattr`, `join`, `len`, `raw_lines.append`, `self.txt_raw.config`, `self.txt_raw.delete`, `self.txt_raw.insert`, `self.txt_raw.see`, `set`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._exit_raw_edit_mode`, `MisoraApp._focus_continuous_box`, `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_focus_in`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._sync_clean_view_to_current_box` (+2 more)
- **MisoraApp._sync_raw_edit_buttons** (function, L8993–L9015)
  - Signature: `def _sync_raw_edit_buttons(self) -> None:`
  - Calls: `bool`, `getattr`, `hasattr`, `self.btn_apply_raw.pack`, `self.btn_apply_raw.pack_forget`, `self.btn_apply_raw.winfo_exists`, `self.btn_apply_raw.winfo_manager`, `self.btn_cancel_raw.pack`, `self.btn_cancel_raw.pack_forget`, `self.btn_cancel_raw.winfo_exists`, `self.btn_cancel_raw.winfo_manager`, `self.btn_edit_raw.config` (+4 more)
  - Called by: `MisoraApp._exit_raw_edit_mode`, `MisoraApp._update_views`, `MisoraApp.on_enter_raw_edit_mode`
- **MisoraApp._exit_raw_edit_mode** (function, L9017–L9025)
  - Signature: `def _exit_raw_edit_mode(self, refresh: bool = True) -> None:`
  - Calls: `MisoraApp._sync_raw_edit_buttons`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._switch_bottom_tab`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_cancel_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.save_project`
- **MisoraApp.on_enter_raw_edit_mode** (function, L9027–L9041)
  - Signature: `def on_enter_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._flush_active_widget`, `MisoraApp._sync_raw_edit_buttons`, `MisoraApp.show_toast`
- **MisoraApp.on_cancel_raw_edit_mode** (function, L9043–L9047)
  - Signature: `def on_cancel_raw_edit_mode(self) -> None:`
  - Calls: `MisoraApp._exit_raw_edit_mode`
- **MisoraApp._parse_and_validate_raw_v2** (function, L9049–L9127)
  - Signature: `@staticmethod def _parse_and_validate_raw_v2(v2_text: str) -> StoryDocument:`
  - Calls: `StoryDocument.from_binary`, `StoryDocument.from_v2_text`, `ValueError`, `_ast_unescape_arg`, `candidate.to_binary`, `cid_str.isdigit`, `enumerate`, `header.split`, `header.startswith`, `int`, `isinstance`, `l.rstrip` (+9 more)
  - Called by: `MisoraApp.on_apply_raw_commands`
- **MisoraApp._remap_locks_and_jp_keys** (function, L9129–L9296)
  - Signature: `def _remap_locks_and_jp_keys( self, stable_locks: List[Tuple[int, str]], old_jp_by_ordinal: Dict[int, Optional[str]], old_clean_by_ordinal: Dict[int, str], old_boxes: Optional[List[Any]] = None, old_locked_uids: Optio...`
  - Calls: `MisoraApp._box_structural_signature`, `MisoraApp._find_open_doc_key`, `MisoraApp._remap_locks_and_jp_keys._box_shell`, `MisoraApp._resync_box_indices_from_uids`, `_get_box_uid`, `restore_stable_locks`
  - Called by: `MisoraApp.on_apply_raw_commands`
- **MisoraApp._remap_locks_and_jp_keys._box_shell** (function, L9219–L9221)
  - Signature: `def _box_shell(b: Any) -> Tuple[str, str, int, Tuple[int, ...]]:`
  - Calls: `self._box_structural_signature`
  - Called by: `MisoraApp._remap_locks_and_jp_keys`

## Nearby declarations
- Previous: `MisoraApp._update_empty_state_visibility` (L8732–L8755)
- Next: `MisoraApp.on_apply_raw_commands` (L9298–L9401)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 8733–8756
```text
        """Show centered empty-state frame when 0 documents are open; pack only active view when >=1."""
        has_docs = bool(self.open_documents) or bool(self.current_doc) or bool(self.current_file_path)
        if not has_docs:
            if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() == "pack":
                self.gd_scroll_wrap.pack_forget()
            if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() == "pack":
                self.continuous_wrap.pack_forget()
            if hasattr(self, "empty_state_frame") and self.empty_state_frame.winfo_manager() != "pack":
                self.empty_state_frame.pack(fill="both", expand=True, padx=4, pady=(0, 4))
        else:
            if hasattr(self, "empty_state_frame") and self.empty_state_frame.winfo_manager() == "pack":
                self.empty_state_frame.pack_forget()
            is_cont = bool(getattr(self, "var_continuous_view", None) and self.var_continuous_view.get())
            if is_cont:
                if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() == "pack":
                    self.gd_scroll_wrap.pack_forget()
                if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() != "pack":
                    self.continuous_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))
            else:
                if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() == "pack":
                    self.continuous_wrap.pack_forget()
                if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() != "pack":
                    self.gd_scroll_wrap.pack(fill="both", expand=True, padx=4, pady=(0, 4))

```

### After — source lines 9298–9321
```text
    def on_apply_raw_commands(self) -> None:
        """Confirm, validate, and atomically commit whole-file Raw Commands v2 edits (FEAT-11)."""
        if not self.current_doc:
            return
        self._flush_quick_edit_session()
        confirmed = messagebox.askyesno(
            "Apply Raw Commands",
            "Applying Raw Commands will replace all workspace records for the current document.\n\n"
            "Do you want to validate and apply these changes?",
            parent=self,
        )
        if not confirmed:
            return

        raw_text = self.txt_raw.get("1.0", "end-1c")
        try:
            candidate = self._parse_and_validate_raw_v2(raw_text)
        except Exception as exc:
            self._exit_raw_edit_mode(refresh=True)
            messagebox.showerror(
                "Raw Commands Validation Error",
                f"Failed to parse or validate Raw Commands v2 script:\n\n{exc}\n\n"
                "No changes were applied; Raw Commands has been reverted.",
                parent=self,
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
