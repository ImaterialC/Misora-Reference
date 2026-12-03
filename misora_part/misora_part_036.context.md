# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `36` — lines `19990:1` to `20634:13`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `file_end`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7688` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_import_from_xuat`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_import_from_xuat** (function, L19990–L20013)
  - Signature: `def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._get_or_build_xuat_index`
- **MisoraApp._get_xuat_archive_dir** (function, L20015–L20020)
  - Signature: `def _get_xuat_archive_dir(self) -> Path:`
  - Calls: `Path`, `default_archive_dir`, `getattr`
- **MisoraApp._on_toggle_xuat_safety_backup** (function, L20022–L20050)
  - Signature: `def _on_toggle_xuat_safety_backup(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`
- **MisoraApp._on_xuat_cleanup_settings_dialog** (function, L20052–L20065)
  - Signature: `def _on_xuat_cleanup_settings_dialog(self) -> Optional["XuatCleanupSettingsDialog"]:`
  - Calls: `XuatCleanupSettingsDialog`, `existing.focus_force`, `existing.lift`, `existing.winfo_exists`, `getattr`
- **MisoraApp._close_existing_xuat_cleanup_dialog** (function, L20067–L20111)
  - Signature: `def _close_existing_xuat_cleanup_dialog(self) -> bool:`
  - Calls: `MisoraApp.destroy`
  - Called by: `MisoraApp.on_clean_archive_xuat`
- **MisoraApp.on_clean_archive_xuat** (function, L20113–L20141)
  - Signature: `def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:`
  - Calls: `MisoraApp._close_existing_xuat_cleanup_dialog`, `MisoraApp._get_xuat_index_roots`
- **MisoraApp.on_export_script** (function, L20143–L20182)
  - Signature: `def on_export_script(self, file_path: Optional[Union[str, Path]] = None) -> Optional[Path]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._get_word_wrap_params** (function, L20187–L20191)
  - Signature: `def _get_word_wrap_params(self) -> Tuple[Callable[[str], int], int]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`
- **MisoraApp.apply_auto_word_wrap** (function, L20193–L20329)
  - Signature: `def apply_auto_word_wrap( self, scope: str = "all", reflow_existing_breaks: bool = False, ) -> Dict[str, int]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`
- **MisoraApp.on_open_auto_word_wrap** (function, L20331–L20339)
  - Signature: `def on_open_auto_word_wrap(self) -> Optional["AutoWordWrapDialog"]:`
  - Calls: `MisoraApp._commit_widget_edit`
- **MisoraApp.on_clear_dialogue_skeleton** (function, L20341–L20401)
  - Signature: `def on_clear_dialogue_skeleton(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
- **MisoraApp.on_register_unity3d_association** (function, L20403–L20466)
  - Signature: `def on_register_unity3d_association(self) -> None:`
  - Calls: `MisoraApp.show_toast`
- **MisoraApp.on_about** (function, L20468–L20577)
  - Signature: `def on_about(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
- **MisoraApp.on_about._close_about** (function, L20533–L20541)
  - Signature: `def _close_about(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `MisoraApp.destroy`
  - Called by: `MisoraApp.on_about._launch_support`
- **MisoraApp.on_about._launch_support** (function, L20543–L20545)
  - Signature: `def _launch_support() -> None:`
  - Calls: `MisoraApp.on_about._close_about`
- **MisoraApp.on_support_me** (function, L20579–L20590)
  - Signature: `def on_support_me(self) -> None:`
  - Calls: `SupportMeDialog`, `existing.focus_set`, `existing.lift`, `existing.winfo_exists`, `getattr`
- **main** (function, L20611–L20630)
  - Signature: `def main():`
  - Calls: `MisoraApp`, `app.mainloop`, `arg.startswith`, `init_process_dpi_awareness`

## Nearby declarations
- Previous: `MisoraApp._get_or_build_xuat_index` (L19979–L19988)
- Next: none

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 19966–19989
```text
            pass

        if latest_applied:
            pending_cbs = list(getattr(self, "_xuat_index_callbacks", ()))
            self._xuat_index_callbacks = []
            for _cb_seq, cb in pending_cbs:
                try:
                    cb(latest_idx, latest_err)
                except Exception:
                    pass
        elif self.winfo_exists() and not getattr(self, "_destroyed", False):
            self._xuat_index_poll_id = self.after(50, self._poll_xuat_index_queue)

    def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:
        """Return unified XuatIndex (D11), building synchronously if not yet cached."""
        strict_roots = self._get_xuat_index_roots()
        if not force_rebuild and isinstance(getattr(self, "xuat_index", None), XuatIndex):
            if self.xuat_index.roots == strict_roots:
                return self.xuat_index
        idx = build_xuat_index(strict_roots)
        self.xuat_index = idx
        self.xuat_entries = idx
        return idx

```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
