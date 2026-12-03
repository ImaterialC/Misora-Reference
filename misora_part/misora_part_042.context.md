# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `42` — lines `20001:1` to `20489:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5628` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._get_or_build_xuat_index`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._get_or_build_xuat_index** (function, L20001–L20010)
  - Signature: `def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp.on_import_from_xuat`
- **MisoraApp.on_import_from_xuat** (function, L20012–L20035)
  - Signature: `def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:`
  - Calls: `MisoraApp._close_side_drawer`, `MisoraApp._get_or_build_xuat_index`
- **MisoraApp._get_xuat_archive_dir** (function, L20037–L20042)
  - Signature: `def _get_xuat_archive_dir(self) -> Path:`
  - Calls: `Path`, `default_archive_dir`, `getattr`
- **MisoraApp._on_toggle_xuat_safety_backup** (function, L20044–L20072)
  - Signature: `def _on_toggle_xuat_safety_backup(self) -> None:`
  - Calls: `MisoraApp._save_user_prefs`, `XuatCleanupDialog._refresh_safety_banner`
- **MisoraApp._on_xuat_cleanup_settings_dialog** (function, L20074–L20087)
  - Signature: `def _on_xuat_cleanup_settings_dialog(self) -> Optional["XuatCleanupSettingsDialog"]:`
  - Calls: `XuatCleanupSettingsDialog`, `existing.focus_force`, `existing.lift`, `existing.winfo_exists`, `getattr`
- **MisoraApp._close_existing_xuat_cleanup_dialog** (function, L20089–L20133)
  - Signature: `def _close_existing_xuat_cleanup_dialog(self) -> bool:`
  - Calls: `bool`, `existing._on_close`, `existing.destroy`, `existing.winfo_exists`, `getattr`, `hasattr`, `self.logger.error`, `self.logger.warning`
  - Called by: `MisoraApp.on_clean_archive_xuat`
- **MisoraApp.on_clean_archive_xuat** (function, L20135–L20163)
  - Signature: `def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:`
  - Calls: `MisoraApp._close_existing_xuat_cleanup_dialog`, `MisoraApp._get_xuat_index_roots`
- **MisoraApp.on_export_script** (function, L20165–L20204)
  - Signature: `def on_export_script(self, file_path: Optional[Union[str, Path]] = None) -> Optional[Path]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._get_word_wrap_params** (function, L20209–L20213)
  - Signature: `def _get_word_wrap_params(self) -> Tuple[Callable[[str], int], int]:`
  - Calls: `MisoraApp._get_54d_reference_safe_w`, `MisoraApp._get_dialogue_measure_font`
  - Called by: `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.apply_auto_word_wrap`
- **MisoraApp.apply_auto_word_wrap** (function, L20215–L20351)
  - Signature: `def apply_auto_word_wrap( self, scope: str = "all", reflow_existing_breaks: bool = False, ) -> Dict[str, int]:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._update_char_overflow_indicator`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`
- **MisoraApp.on_open_auto_word_wrap** (function, L20353–L20361)
  - Signature: `def on_open_auto_word_wrap(self) -> Optional["AutoWordWrapDialog"]:`
  - Calls: `MisoraApp._commit_widget_edit`
- **MisoraApp.on_clear_dialogue_skeleton** (function, L20363–L20423)
  - Signature: `def on_clear_dialogue_skeleton(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
- **MisoraApp.on_register_unity3d_association** (function, L20425–L20488)
  - Signature: `def on_register_unity3d_association(self) -> None:`
  - Calls: `MisoraApp.show_toast`

## Nearby declarations
- Previous: `MisoraApp._poll_xuat_index_queue` (L19945–L19999)
- Next: `MisoraApp.on_about` (L20490–L20599)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 19977–20000
```text
                                f"XUAT index reloaded (Scanned: {n_scanned}, Indexed: {n_indexed}"
                                f"{skip_part} | Entries: {n_entries}, Unique: {n_unique}, Dup: {n_dup})."
                            ),
                        )
                elif kind == "xuat_index_error":
                    self.logger.warning("XUAT Index", f"Background XUAT index failed: {payload}")
                    latest_err = str(payload)
                    latest_applied = True
                    if mgr is not None:
                        mgr.fail("reload_xuat", seq, f"XUAT index reload failed: {payload}")
        except queue.Empty:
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

```

### After — source lines 20490–20513
```text
    def on_about(self) -> None:
        """Show modal About dialog with Support Me launcher (U05, Rule 3)."""
        existing = getattr(self, "_about_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_set()
                    return
            except Exception:
                pass

        t = self.theme
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_muted = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], fg_panel)

        dlg = tk.Toplevel(self)
        self._about_dialog = dlg
        dlg.title("About Misora: Story Editor")
        dlg.resizable(False, False)
        dlg.transient(self)
        dlg.configure(bg=t["bg_panel"])
        apply_window_icon(dlg)

```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
