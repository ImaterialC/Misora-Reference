# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `43` — lines `20490:1` to `21004:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6689` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_about`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.on_about** (function, L20490–L20599)
  - Signature: `def on_about(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
- **MisoraApp.on_about._close_about** (function, L20555–L20563)
  - Signature: `def _close_about(_e: Optional[tk.Event] = None) -> None:`
  - Calls: `dlg.destroy`, `dlg.winfo_exists`, `safe_grab_release`
  - Called by: `MisoraApp.on_about._launch_support`
- **MisoraApp.on_about._launch_support** (function, L20565–L20567)
  - Signature: `def _launch_support() -> None:`
  - Calls: `MisoraApp.on_about._close_about`
- **MisoraApp.on_support_me** (function, L20601–L20612)
  - Signature: `def on_support_me(self) -> None:`
  - Calls: `SupportMeDialog`, `existing.focus_set`, `existing.lift`, `existing.winfo_exists`, `getattr`
- **ImportFromXUATDialog** (class, L20627–L22017)
  - Signature: `class ImportFromXUATDialog`
- **ImportFromXUATDialog.__init__** (function, L20635–L20682)
  - Signature: `def __init__(self, parent: "MisoraApp", xuat_index: XuatIndex):`
  - Calls: `ImportFromXUATDialog._build_ui`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._refresh_archive_optout_warning`
- **ImportFromXUATDialog._build_ui** (function, L20684–L20823)
  - Signature: `def _build_ui(self) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `ImportFromXUATDialog.__init__`
- **ImportFromXUATDialog._refresh_archive_optout_warning** (function, L20825–L20833)
  - Signature: `def _refresh_archive_optout_warning(self) -> None:`
  - Calls: `bool`, `self.lbl_archive_optout_warning.pack`, `self.lbl_archive_optout_warning.pack_forget`, `self.lbl_archive_optout_warning.winfo_manager`, `self.var_archive_xuat.get`, `self.winfo_exists`
  - Called by: `ImportFromXUATDialog.__init__`
- **ImportFromXUATDialog._on_rows_configure** (function, L20835–L20837)
  - Signature: `def _on_rows_configure(self, _event: Optional[tk.Event] = None) -> None:`
  - Calls: `self.list_canvas.bbox`, `self.list_canvas.configure`, `self.list_canvas.winfo_exists`
  - Called by: `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._set_filter`
- **ImportFromXUATDialog._on_canvas_configure** (function, L20839–L20841)
  - Signature: `def _on_canvas_configure(self, event: tk.Event) -> None:`
  - Calls: `self.list_canvas.itemconfig`, `self.list_canvas.winfo_exists`
- **ImportFromXUATDialog._on_outer_mousewheel** (function, L20843–L20846)
  - Signature: `def _on_outer_mousewheel(self, event: tk.Event) -> str:`
  - Calls: `getattr`, `int`, `self.list_canvas.winfo_exists`, `self.list_canvas.yview_scroll`
- **ImportFromXUATDialog._on_reload_index** (function, L20848–L20874)
  - Signature: `def _on_reload_index(self) -> None:`
  - Calls: `self.app._refresh_xuat_index_async`, `self.btn_apply.config`, `self.btn_apply.winfo_exists`, `self.btn_reload_xuat.config`, `self.btn_reload_xuat.winfo_exists`, `self.lbl_summary.config`, `self.lbl_summary.winfo_exists`
- **ImportFromXUATDialog._on_reload_index._on_done** (function, L20859–L20872)
  - Signature: `def _on_done(new_idx: Optional[XuatIndex], err: Optional[str]) -> None:`
  - Calls: `self._populate_rows`, `self.btn_apply.config`, `self.btn_apply.winfo_exists`, `self.btn_reload_xuat.config`, `self.btn_reload_xuat.winfo_exists`, `self.lbl_summary.config`, `self.winfo_exists`
- **ImportFromXUATDialog._get_immutable_jp_key** (function, L20876–L20886)
  - Signature: `def _get_immutable_jp_key(self, box_idx: int, box: Box) -> str:`
  - Calls: `_get_box_uid`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`
- **ImportFromXUATDialog._norm_file_str** (function, L20888–L20895)
  - Signature: `@staticmethod def _norm_file_str(fp: Optional[Union[str, Path]]) -> str:`
  - Calls: `Path`, `Path.resolve`, `os.path.normcase`, `os.path.normpath`, `str`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`
- **ImportFromXUATDialog._get_current_doc_revision** (function, L20897–L20902)
  - Signature: `def _get_current_doc_revision(self) -> int:`
  - Calls: `getattr`, `int`, `self.app.undo_journal._get_state`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._validate_document_identity`
- **ImportFromXUATDialog._capture_doc_identity** (function, L20904–L20915)
  - Signature: `def _capture_doc_identity(self, doc: Any) -> None:`
  - Calls: `ImportFromXUATDialog._get_current_doc_revision`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._norm_file_str`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - Called by: `ImportFromXUATDialog._populate_rows`
- **ImportFromXUATDialog._validate_document_identity** (function, L20917–L20934)
  - Signature: `def _validate_document_identity(self) -> bool:`
  - Calls: `ImportFromXUATDialog._get_current_doc_revision`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._norm_file_str`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
  - Called by: `ImportFromXUATDialog._on_apply_import`
- **ImportFromXUATDialog._bind_mousewheel_recursive** (function, L20936–L20946)
  - Signature: `def _bind_mousewheel_recursive(self, widget: tk.Misc) -> None:`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`
  - Called by: `ImportFromXUATDialog._bind_mousewheel_recursive`, `ImportFromXUATDialog._build_section_header`, `ImportFromXUATDialog._create_paired_box_row`, `ImportFromXUATDialog._make_tristate_group_header`
- **ImportFromXUATDialog._build_section_header** (function, L20948–L20960)
  - Signature: `def _build_section_header(self, title: str, t: dict) -> tk.Frame:`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`, `_ReplaceRowProxy.pack`
- **ImportFromXUATDialog._get_group_rows** (function, L20962–L20969)
  - Signature: `def _get_group_rows(self, group_key: str) -> List[Dict[str, Any]]:`
  - Called by: `ImportFromXUATDialog._on_group_select_all`, `ImportFromXUATDialog._update_group_header_state`
- **ImportFromXUATDialog._make_tristate_group_header** (function, L20971–L21003)
  - Signature: `def _make_tristate_group_header(self, title: str, group_key: str, t: dict) -> tk.Frame:`
  - Calls: `ImportFromXUATDialog._bind_mousewheel_recursive`, `_ReplaceRowProxy.pack`
  - Called by: `ImportFromXUATDialog._populate_rows`

## Nearby declarations
- Previous: `MisoraApp.on_register_unity3d_association` (L20425–L20488)
- Next: `ImportFromXUATDialog._on_group_select_all` (L21005–L21022)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 20466–20489
```text
            if not ans:
                return

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d") as k1:
                winreg.SetValueEx(k1, "", 0, winreg.REG_SZ, "Misora.Unity3dBundle")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle") as k2:
                winreg.SetValueEx(k2, "", 0, winreg.REG_SZ, "Unity3D Story Bundle (Misora)")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open\command") as k3:
                winreg.SetValueEx(k3, "", 0, winreg.REG_SZ, cmd_str)

            try:
                ctypes.windll.shell32.SHChangeNotify(0x08000000, 0, 0, 0)
            except Exception:
                pass

            self.logger.info("Config", "Registered .unity3d file association for HKCU")
            self.show_toast("✓ Registered .unity3d file association")
            messagebox.showinfo("Success", ".unity3d story bundles are now associated with Misora!")
        except Exception as exc:
            self.logger.exception("Failed to register .unity3d association:", exc)
            messagebox.showerror("Registration Failed", f"Could not write registry keys:\n{exc}")

```

### After — source lines 21005–21028
```text
    def _on_group_select_all(self, group_key: str) -> None:
        """Toggle all eligible unlocked/matched rows in a group in O(1) header update (Q-07)."""
        current_state = self._group_select_states.get(group_key, "none")
        rows = self._get_group_rows(group_key)
        # "partial" or "all" -> deselect all (var_skip=True); "none" -> select all (var_skip=False)
        target_skip = current_state != "none"

        self._bulk_updating_group = True
        try:
            for row_dict in rows:
                if row_dict.get("is_locked", False):
                    continue
                if not row_dict.get("candidates"):
                    continue
                row_dict["var_skip"].set(target_skip)
        finally:
            self._bulk_updating_group = False
        self._update_group_header_state(group_key)

    def _update_group_header_state(self, group_key: str) -> None:
        """Recompute tri-state indicator ('none' / 'partial' / 'all') for a group header (Q-07 / Q-15)."""
        rows = self._get_group_rows(group_key)
        eligible = [r for r in rows if not r.get("is_locked", False) and r.get("candidates")]
        btn = self._group_select_buttons.get(group_key)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
