# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `21` — lines `9794:1` to `10284:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6483` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_deselect_all_boxes`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_deselect_all_boxes** (function, L9794–L9803)
  - Signature: `def _on_deselect_all_boxes(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
- **MisoraApp._update_dialogue_select_box_ui** (function, L9805–L9826)
  - Signature: `def _update_dialogue_select_box_ui(self) -> None:`
  - Calls: `getattr`, `hasattr`, `len`, `self.cb_dialogue_select.config`, `self.cb_dialogue_select.pack`, `self.cb_dialogue_select.pack_forget`, `self.cb_dialogue_select.winfo_exists`, `self.cb_dialogue_select.winfo_manager`, `self.lbl_gd_title.winfo_exists`, `self.lbl_gd_title.winfo_manager`, `self.var_continuous_view.get`, `self.var_dialogue_box_sel.set` (+1 more)
  - Called by: `MisoraApp._on_as_box0_sel_click`, `MisoraApp._on_as_card_sel_click`, `MisoraApp._on_deselect_all_boxes`, `MisoraApp._on_dialogue_box_sel_toggle`, `MisoraApp._on_select_all_boxes`, `MisoraApp._on_toggle_select_box_mode`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._update_views`
- **MisoraApp._on_dialogue_box_sel_toggle** (function, L9828–L9836)
  - Signature: `def _on_dialogue_box_sel_toggle(self) -> None:`
  - Calls: `MisoraApp._update_dialogue_select_box_ui`
- **MisoraApp._reset_speaker_pin** (function, L9838–L9848)
  - Signature: `def _reset_speaker_pin(self, notify: bool = False) -> None:`
  - Calls: `MisoraApp.show_toast`
  - Called by: `MisoraApp._commit_speaker_edit`, `MisoraApp._on_toggle_pin_speaker`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
- **MisoraApp._on_toggle_pin_speaker** (function, L9850–L9870)
  - Signature: `def _on_toggle_pin_speaker(self) -> None:`
  - Calls: `MisoraApp._reset_speaker_pin`, `MisoraApp.show_toast`
- **MisoraApp.on_select_whole_story** (function, L9872–L9891)
  - Signature: `def on_select_whole_story(self) -> None:`
  - Calls: `MisoraApp._refresh_as_visible_selection_slots`, `MisoraApp._update_select_all_boxes_ui`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_text_cut** (function, L9893–L9905)
  - Signature: `def on_text_cut(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._get_card_text_widget`
- **MisoraApp.on_text_copy** (function, L9907–L9915)
  - Signature: `def on_text_copy(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`
- **MisoraApp.on_text_paste** (function, L9917–L9928)
  - Signature: `def on_text_paste(self) -> None:`
  - Calls: `MisoraApp._get_card_text_widget`, `MisoraApp._on_card_paste_caret`
- **MisoraApp._push_undo** (function, L9930–L9932)
  - Signature: `def _push_undo(self, label: str = "Edit") -> None:`
- **MisoraApp._mark_document_dirty** (function, L9938–L9950)
  - Signature: `def _mark_document_dirty(self, file_path: Optional[Union[str, Path]]) -> None:`
  - Calls: `Path`, `Path.resolve`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_continuous_card_edits`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_box0_metadata_edited`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_card_text_edited`, `MisoraApp._on_dialogue_edited`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine` (+11 more)
- **MisoraApp._build_window_title** (function, L9952–L9978)
  - Signature: `def _build_window_title(self) -> str:`
  - Calls: `_XuatDocSnapshot.get_metadata`
  - Called by: `MisoraApp._dirty_state_changed`, `MisoraApp._reset_editor_to_empty_state`, `MisoraApp.open_file`
- **MisoraApp._dirty_state_changed** (function, L9980–L10002)
  - Signature: `def _dirty_state_changed(self) -> None:`
  - Calls: `MisoraApp._build_window_title`, `MisoraApp._refresh_opened_files_list`, `MisoraApp._sync_edit_menu_states`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_quick_edit_changed`, `MisoraApp._poll_mtl_queue`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap` (+12 more)
- **MisoraApp._record_saved_checkpoint** (function, L10004–L10026)
  - Signature: `def _record_saved_checkpoint(self, file_path: Optional[Union[str, Path]], doc: Optional[Any], plain_text: str = "") -> None:`
  - Calls: `Path`, `Path.resolve`, `content.encode`, `doc.to_v2_text`, `getattr`, `hashlib.sha256`, `hashlib.sha256.hexdigest`, `self._saved_state_checkpoints.pop`, `self.logger.warning`, `str`
  - Called by: `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_document_entry`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`, `MisoraApp.open_file`
- **MisoraApp._evaluate_checkpoints_for_op** (function, L10028–L10123)
  - Signature: `def _evaluate_checkpoints_for_op(self, op: Any) -> None:`
  - Calls: `MisoraApp._find_open_doc_key`, `MisoraApp._norm_meta_path_key`
  - Called by: `MisoraApp.on_redo`, `MisoraApp.on_undo`
- **MisoraApp._sync_clean_view_to_current_box** (function, L10125–L10166)
  - Signature: `def _sync_clean_view_to_current_box(self) -> None:`
  - Calls: `MisoraApp._auto_resize_dialogue_box`, `MisoraApp._highlight_dialogue_matches`, `MisoraApp._highlight_ngui_tags`, `MisoraApp._insert_compiled_ngui_text`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_dialogue_select_box_ui`, `MisoraApp._update_raw_view`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._on_card_paste_caret`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.on_box_new`, `MisoraApp.on_redo`, `MisoraApp.on_undo`
- **MisoraApp._sync_modified_uids_from_indices** (function, L10168–L10178)
  - Signature: `def _sync_modified_uids_from_indices(self) -> None:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`
- **MisoraApp.on_box_new** (function, L10180–L10226)
  - Signature: `def on_box_new(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_open_doc_key`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._render_continuous_view`, `MisoraApp._sync_clean_view_to_current_box`, `MisoraApp._sync_modified_uids_from_indices`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_box_copy** (function, L10228–L10283)
  - Signature: `def on_box_copy(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_cut`

## Nearby declarations
- Previous: `MisoraApp._on_select_all_boxes` (L9781–L9792)
- Next: `MisoraApp.on_box_cut` (L10285–L10349)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 9770–9793
```text
                if anchor is not None:
                    kw["after"] = anchor
                self.btn_select_all_boxes.pack(**kw)
            if not self._is_widget_packed(self.btn_deselect_all_boxes):
                self.btn_deselect_all_boxes.pack(side="left", padx=(2, 0), after=self.btn_select_all_boxes)
        else:
            if self._is_widget_packed(self.btn_select_all_boxes):
                self.btn_select_all_boxes.pack_forget()
            if self._is_widget_packed(self.btn_deselect_all_boxes):
                self.btn_deselect_all_boxes.pack_forget()

    def _on_select_all_boxes(self) -> None:
        """Select all dialogue boxes (0..N-1), strictly excluding Box 0 (-1) and preserving locks (Q-10)."""
        if not self.current_doc or not self.current_doc.boxes:
            return
        self._selected_boxes = set(range(len(self.current_doc.boxes)))
        if self.var_continuous_view.get():
            if hasattr(self, "_refresh_as_visible_selection_slots"):
                self._refresh_as_visible_selection_slots()
        else:
            self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        self.show_toast(f"Selected all {len(self.current_doc.boxes)} dialogue boxes")

```

### After — source lines 10285–10308
```text
    def on_box_cut(self) -> None:
        """Cut selected box(es) or current box in one undo batch."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._flush_quick_edit_session()
        raw_targets = sorted(self._selected_boxes) if self._selected_boxes else [self.current_box_idx]
        raw_targets = [idx for idx in raw_targets if 0 <= idx < len(self.current_doc.boxes)]
        if not raw_targets:
            return

        unlocked_targets = [idx for idx in raw_targets if not self.is_box_locked(idx)]
        locked_count = len(raw_targets) - len(unlocked_targets)
        if locked_count > 0:
            self.show_toast(f"🔒 Skipped {locked_count} locked box(es).")
        if not unlocked_targets:
            return

        self._sync_modified_uids_from_indices()
        targets = unlocked_targets
        self._selected_boxes = set(targets)
        self.on_box_copy()
        orig_jp_map = getattr(self, "_original_jp_by_uid", None)
        deleted_uids = [_get_box_uid(self.current_doc.boxes[idx]) for idx in targets]
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
