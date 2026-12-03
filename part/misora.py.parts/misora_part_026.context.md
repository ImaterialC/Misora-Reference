# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `26` — lines `12193:1` to `12681:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5869` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._commit_speaker_edit`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._commit_speaker_edit** (function, L12193–L12429)
  - Signature: `def _commit_speaker_edit(self, source: str = "keyboard") -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._patch_as_visible_card_header`, `MisoraApp._refresh_continuous_box_header`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._render_dialogue_preview_frame`, `MisoraApp._reset_speaker_pin`, `MisoraApp._resync_box_indices_from_uids` (+8 more)
  - Called by: `MisoraApp._accept_speaker_autocomplete_selection`, `MisoraApp._assign_speaker_to_current_box`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_active_widget`, `MisoraApp._on_speaker_edited`, `MisoraApp._on_speaker_enter`, `MisoraApp._on_speaker_focus_out_deferred`, `MisoraApp._on_speaker_virtual_edit`
- **MisoraApp._on_speaker_edited** (function, L12431–L12433)
  - Signature: `def _on_speaker_edited(self) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`
  - Called by: `MisoraApp._append_speaker_attribute`
- **MisoraApp._refresh_continuous_box_header** (function, L12435–L12448)
  - Signature: `def _refresh_continuous_box_header(self, box_idx: int) -> None:`
  - Calls: `card_info.get`, `hasattr`, `lbl_sp.config`, `len`
  - Called by: `MisoraApp._commit_speaker_edit`
- **MisoraApp._on_dialogue_key_up** (function, L12450–L12458)
  - Signature: `def _on_dialogue_key_up(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_prev_box`
- **MisoraApp._on_dialogue_key_down** (function, L12460–L12468)
  - Signature: `def _on_dialogue_key_down(self, _event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp.on_next_box`
- **MisoraApp._commit_widget_edit** (function, L12470–L12581)
  - Signature: `def _commit_widget_edit(self, widget: Optional[tk.Widget] = None) -> None:`
  - Calls: `MisoraApp._commit_speaker_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_active_text_widget`, `MisoraApp._is_widget_packed`, `MisoraApp._mark_document_dirty`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._update_box0_char_counter`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._card_shortcut_wrap`, `MisoraApp._flush_active_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`, `MisoraApp.apply_ngui_wrapper`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_open_auto_word_wrap` (+3 more)
- **MisoraApp._on_dialogue_edited** (function, L12583–L12670)
  - Signature: `def _on_dialogue_edited(self) -> bool:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._mark_document_dirty`, `MisoraApp._refresh_quick_edit_pane`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_gutter_clean`, `MisoraApp._update_raw_view`, `MisoraApp.set_status`
  - Called by: `MisoraApp._commit_widget_edit`
- **MisoraApp._update_box0_char_counter** (function, L12672–L12680)
  - Signature: `def _update_box0_char_counter(self) -> None:`
  - Calls: `hasattr`, `len`, `self.lbl_box0_summary_len.config`, `self.txt_box0_summary.get`, `txt.count`
  - Called by: `MisoraApp._clear_hidden_box0_widgets`, `MisoraApp._commit_widget_edit`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._update_views`

## Nearby declarations
- Previous: `MisoraApp._flush_quick_edit_session` (L12125–L12191)
- Next: `MisoraApp._on_box0_metadata_edited` (L12682–L12725)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 12169–12192
```text
                    new_snapshot=new_snap,
                    file_path=sess.get("file_path", ""),
                    box_uid=box_uid,
                    source="quick_edit",
                ),
                label=f"Edit box #{box_idx + 1}",
            )
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()

        if (
            sess.get("doc") is self.current_doc
            and self._qe_seg_widgets
            and hasattr(self, "txt_quick_edit")
            and self.txt_quick_edit.winfo_exists()
            and box_idx == getattr(self, "current_box_idx", -1)
        ):
            sess["old_snapshot"] = new_snap
            sess["box_index"] = box_idx
            sess["dirty"] = False
        else:
            self._qe_session = None
        return True

```

### After — source lines 12682–12705
```text
    def _on_box0_metadata_edited(self) -> bool:
        """Triggered on keystroke when editing Episode Title, Subtitle, or Synopsis in Box 0. Returns True if mutated (BUG-30)."""
        if not self.current_doc or not self.current_doc.has_metadata():
            return False
        if not getattr(self, "is_box0_active", False):
            return False
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            return False
        if hasattr(self, "panel_box0_metadata") and not self._is_widget_packed(self.panel_box0_metadata):
            return False
        self._flush_quick_edit_session()
        meta = self.current_doc.get_metadata()
        old_title = meta.get("title", "")
        old_subtitle = meta.get("subtitle", "")
        old_summary = meta.get("summary", "")

        new_title = self.var_box0_title.get()
        new_subtitle = self.var_box0_subtitle.get()
        new_summary = self.txt_box0_summary.get("1.0", "end-1c")

        if (old_title, old_subtitle, old_summary) != (new_title, new_subtitle, new_summary):
            self.undo_journal.record(
                MetadataDelta(
                    file_path=str(self.current_file_path or ""),
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
