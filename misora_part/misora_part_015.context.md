# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `15` — lines `7809:1` to `8422:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7585` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._build_status_bar`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._build_status_bar** (function, L7809–L7849)
  - Signature: `def _build_status_bar(self) -> None:`
  - Calls: `MisoraApp._tag_role`, `MisoraApp.get_icon`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._get_active_text_widget** (function, L7851–L7880)
  - Signature: `def _get_active_text_widget(self) -> Optional[tk.Text]:`
  - Calls: `MisoraApp._is_widget_packed`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._commit_widget_edit`, `MisoraApp._on_misora_shortcut`, `MisoraApp.apply_ngui_wrapper`
- **MisoraApp._get_card_text_widget** (function, L7882–L7896)
  - Signature: `def _get_card_text_widget(self, box_idx: int) -> "tk.Text":`
  - Calls: `get`, `hasattr`, `w.winfo_exists`
  - Called by: `MisoraApp._insert_text_wrapper`, `MisoraApp.on_insert_font_size`, `MisoraApp.on_insert_ruby`, `MisoraApp.on_text_copy`, `MisoraApp.on_text_cut`, `MisoraApp.on_text_paste`
- **MisoraApp._install_shortcuts_bindtag** (function, L7898–L7905)
  - Signature: `def _install_shortcuts_bindtag(self, widget: tk.Widget) -> None:`
  - Calls: `list`, `tuple`, `widget.bindtags`
  - Called by: `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`
- **MisoraApp._on_misora_shortcut** (function, L7907–L8031)
  - Signature: `def _on_misora_shortcut(self, event: tk.Event) -> Optional[str]:`
  - Calls: `MisoraApp._get_active_text_widget`, `MisoraApp._handle_editor_csif_paste`, `MisoraApp._shortcut_wrap`, `MisoraApp.on_box_copy`, `MisoraApp.on_box_cut`, `MisoraApp.on_box_new`, `MisoraApp.on_box_paste`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`, `MisoraApp.on_export_script`, `MisoraApp.on_import_script`, `MisoraApp.on_insert_playername` (+13 more)
- **MisoraApp._show_csif_paste_chooser** (function, L8033–L8172)
  - Signature: `def _show_csif_paste_chooser(self, clip_text: str) -> Optional[str]:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._handle_editor_csif_paste`
- **MisoraApp._show_csif_paste_chooser._choose** (function, L8044–L8050)
  - Signature: `def _choose(val: Optional[str]) -> None:`
  - Calls: `MisoraApp.destroy`
- **MisoraApp._handle_editor_csif_paste** (function, L8174–L8190)
  - Signature: `def _handle_editor_csif_paste(self, widget: tk.Widget, clip_text: str) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._show_csif_paste_chooser`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`
- **MisoraApp._bind_shortcuts** (function, L8192–L8251)
  - Signature: `def _bind_shortcuts(self) -> None:`
  - Calls: `MisoraApp._install_shortcuts_bindtag`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._toggle_continuous_shortcut** (function, L8253–L8255)
  - Signature: `def _toggle_continuous_shortcut(self) -> None:`
  - Calls: `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._on_ctrl_h** (function, L8257–L8260)
  - Signature: `def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_replace`
- **MisoraApp._on_ctrl_f** (function, L8262–L8265)
  - Signature: `def _on_ctrl_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find`
- **MisoraApp._on_ctrl_shift_f** (function, L8267–L8270)
  - Signature: `def _on_ctrl_shift_f(self, _e: Optional[tk.Event] = None) -> str:`
  - Calls: `MisoraApp.on_show_find_in_files`
- **MisoraApp._clear_hidden_box0_widgets** (function, L8275–L8326)
  - Signature: `def _clear_hidden_box0_widgets(self) -> None:`
  - Calls: `MisoraApp._update_box0_char_counter`
  - Called by: `MisoraApp._reset_editor_to_empty_state`, `MisoraApp._update_views`, `MisoraApp.open_file`
- **MisoraApp._flush_active_widget** (function, L8328–L8372)
  - Signature: `def _flush_active_widget(self) -> bool:`
  - Calls: `MisoraApp._close_speaker_autocomplete`, `MisoraApp._commit_speaker_edit`, `MisoraApp._commit_widget_edit`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._is_widget_in_speaker_popup`
  - Called by: `MisoraApp._on_app_exit`, `MisoraApp.close_file`, `MisoraApp.on_enter_raw_edit_mode`, `MisoraApp.open_file`, `MisoraApp.open_project`, `MisoraApp.save_project`
- **MisoraApp._norm_meta_path_key** (function, L8374–L8382)
  - Signature: `@staticmethod def _norm_meta_path_key(fp: Optional[Union[str, Path]]) -> str:`
  - Calls: `Path`, `Path.resolve`, `os.path.abspath`, `os.path.normcase`, `os.path.normpath`, `str`
  - Called by: `MisoraApp._ensure_delta_target_active`, `MisoraApp._evaluate_checkpoints_for_op`, `MisoraApp._prune_document_caches`, `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._save_active_document_state`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp._sync_open_text_after_disk_restore`, `MisoraApp.close_file`, `MisoraApp.open_file`
- **MisoraApp._extract_or_compute_bundle_fingerprint** (function, L8384–L8401)
  - Signature: `def _extract_or_compute_bundle_fingerprint( self, doc: Any, file_path: Path ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._reload_diverged_entry_from_disk`, `MisoraApp._sync_open_bundle_after_disk_restore`, `MisoraApp.on_replace_all`, `MisoraApp.open_file`
- **MisoraApp._refresh_entry_source_fingerprint** (function, L8403–L8421)
  - Signature: `def _refresh_entry_source_fingerprint( self, entry: Optional[Dict[str, Any]], file_path: Path ) -> Optional[FileFingerprint]:`
  - Calls: `Path`, `compute_file_fingerprint`, `getattr`, `isinstance`, `p.is_file`, `self.logger.warning`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_save`

## Nearby declarations
- Previous: `MisoraApp._on_toggle_continuous_view` (L7749–L7804)
- Next: `MisoraApp.open_file` (L8423–L8708)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 7785–7808
```text
                    char_offset = max(0, diff[0] if diff else 0)
                except Exception:
                    char_offset = 0

            self._sync_preview_toggle_availability()
            self.continuous_wrap.pack_forget()
            self.gd_scroll_wrap.pack(fill="both", expand=True, padx=4, pady=(0, 4))
            self._update_top_header_title()
            self._update_views()

            try:
                target_w = self.txt_box0_summary if self.is_box0_active else self.txt_dialogue
                target_w.mark_set("insert", f"1.0 + {max(0, char_offset)}c")
                target_w.see("insert")
                target_w.focus_set()
            except Exception:
                pass

        if hasattr(self, "_set_mtl_drawer_mode"):
            self._set_mtl_drawer_mode("all_script" if self.var_continuous_view.get() else "dialogue")

    # -------------------------------------------------------------------------
    # Status & Action Bar
    # -------------------------------------------------------------------------
```

### After — source lines 8423–8446
```text
    def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:
        """Open and display a .unity3d bundle or plain-text script file."""
        file_path = Path(file_path).resolve()
        if not file_path.is_file():
            self.logger.error("File I/O", f"Cannot find file: {file_path}")
            messagebox.showerror("File Error", f"Cannot find file: {file_path}")
            return False

        staged = None
        ext = file_path.suffix.lower()

        # Cache-hit switches do not need a disk load, but still flush the old
        # editor context after staging/target resolution succeeds.
        cache_k = (
            self._find_open_doc_key(file_path)
            if hasattr(self, "_find_open_doc_key")
            else (file_path if file_path in self.open_documents else None)
        )
        if not reload_from_disk and cache_k is not None and cache_k in self.open_documents:
            entry = self.open_documents[cache_k]
            staged = {
                "kind": "cache",
                "entry": entry,
                "doc": entry.get("doc"),
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
