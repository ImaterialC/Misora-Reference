# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `46` — lines `22023:1` to `22521:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `top_level` → `class_member`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `6678` (heuristic only)

## Enclosing scope
- `XuatCleanupSettingsDialog`

## Declarations overlapping this part
- **XuatCleanupSettingsDialog** (class, L22023–L22177)
  - Signature: `class XuatCleanupSettingsDialog`
- **XuatCleanupSettingsDialog.__init__** (function, L22026–L22056)
  - Signature: `def __init__(self, parent: "MisoraApp") -> None:`
  - Calls: `XuatCleanupSettingsDialog._build_ui`, `XuatCleanupSettingsDialog._refresh_warning`
- **XuatCleanupSettingsDialog._build_ui** (function, L22058–L22126)
  - Signature: `def _build_ui(self, t: dict) -> None:`
  - Calls: `_ReplaceRowProxy.pack`
  - Called by: `XuatCleanupSettingsDialog.__init__`
- **XuatCleanupSettingsDialog._browse_dir** (function, L22128–L22135)
  - Signature: `def _browse_dir(self) -> None:`
  - Calls: `filedialog.askdirectory`, `self.var_archive_dir.get`, `self.var_archive_dir.set`, `str`
- **XuatCleanupSettingsDialog._reset_default_dir** (function, L22137–L22139)
  - Signature: `def _reset_default_dir(self) -> None:`
  - Calls: `default_archive_dir`, `self.var_archive_dir.set`, `self.var_archive_ext.set`, `str`
- **XuatCleanupSettingsDialog._refresh_warning** (function, L22141–L22152)
  - Signature: `def _refresh_warning(self) -> None:`
  - Calls: `join`, `list`, `self.app._get_xuat_index_roots`, `self.lbl_warning.config`, `self.var_archive_dir.get`, `self.var_archive_dir.get.strip`, `self.var_archive_ext.get`, `self.var_archive_ext.get.strip`, `self.var_strategy.get`, `self.winfo_exists`, `validate_archive_target`
  - Called by: `XuatCleanupSettingsDialog.__init__`
- **XuatCleanupSettingsDialog._on_save** (function, L22154–L22167)
  - Signature: `def _on_save(self) -> None:`
  - Calls: `XuatCleanupSettingsDialog._on_close`
- **XuatCleanupSettingsDialog._on_close** (function, L22169–L22177)
  - Signature: `def _on_close(self) -> None:`
  - Calls: `getattr`, `safe_grab_release`, `self.destroy`, `self.winfo_exists`
  - Called by: `XuatCleanupSettingsDialog._on_save`
- **XuatCleanupDialog** (class, L22180–L23045)
  - Signature: `class XuatCleanupDialog`
- **XuatCleanupDialog.__init__** (function, L22185–L22261)
  - Signature: `def __init__( self, parent: "MisoraApp", xuat_index: Optional[XuatIndex], doc: Any, applied_records: Sequence[AppliedXuatRecord] = (), source_fingerprints: Optional[Dict[Path, str]] = None, mode: str = "post_import", ...`
  - Calls: `XuatCleanupDialog._build_ui`, `XuatCleanupDialog._refresh_archive_warning`, `XuatCleanupDialog._refresh_safety_banner`, `XuatCleanupDialog._start_async_scan`
- **XuatCleanupDialog._build_ui** (function, L22263–L22509)
  - Signature: `def _build_ui(self, t: dict) -> None:`
  - Calls: `_ReplaceRowProxy.grid`, `_ReplaceRowProxy.pack`
  - Called by: `XuatCleanupDialog.__init__`
- **XuatCleanupDialog._set_controls_busy** (function, L22511–L22520)
  - Signature: `def _set_controls_busy(self, busy: bool) -> None:`
  - Calls: `btn.config`, `btn.winfo_exists`, `self.cb_include_applied.config`, `self.cb_include_applied.winfo_exists`, `self.winfo_exists`
  - Called by: `XuatCleanupDialog._insert_treeview_batch`, `XuatCleanupDialog._poll_scan_queue`, `XuatCleanupDialog._populate_candidates`, `XuatCleanupDialog._start_async_scan`

## Nearby declarations
- Previous: `ImportFromXUATDialog._on_close` (L21990–L22017)
- Next: `XuatCleanupDialog._start_async_scan` (L22522–L22637)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 21999–22022
```text
        self._group_select_buttons.clear()
        self._group_select_states.clear()
        self._lbl_empty_state = None
        self._filter_buttons.clear()
        self._target_doc_ref = None
        self.var_archive_xuat = None  # type: ignore[assignment]
        self.var_auto_word_wrap = None  # type: ignore[assignment]
        try:
            for w in (self.list_canvas, self.rows_frame):
                if w and w.winfo_exists():
                    w.unbind("<MouseWheel>")
                    w.unbind("<Configure>")
        except Exception:
            pass
        if getattr(self.app, "_import_xuat_dialog", None) is self:
            self.app._import_xuat_dialog = None
        safe_grab_release(self)
        if self.winfo_exists():
            self.destroy()


# =============================================================================
# XUAT Cleanup & Archival Dialogs (S07 / U01)
# =============================================================================
```

### After — source lines 22522–22545
```text
    def _start_async_scan(self) -> None:
        """Capture immutable snapshot on main thread and classify XUAT candidates in background worker."""
        if self._scan_cancel_event is not None:
            try:
                self._scan_cancel_event.set()
            except Exception:
                pass
        if self._batch_insert_job is not None:
            try:
                self.after_cancel(self._batch_insert_job)
            except Exception:
                pass
            self._batch_insert_job = None

        self._scan_gen += 1
        gen = self._scan_gen
        cancel_ev = threading.Event()
        self._scan_cancel_event = cancel_ev
        self._is_scanning = True
        self._set_controls_busy(True)

        # Capture immutable snapshot on main thread (Rule 15 / Guardrail #1)
        doc_snap = _XuatDocSnapshot(self.doc)
        applied_snap = list(self.applied_records)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
