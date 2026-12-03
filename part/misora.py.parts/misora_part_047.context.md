# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `47` — lines `22522:1` to `23050:82`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `top_level`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6183` (heuristic only)

## Enclosing scope
- `XuatCleanupDialog`
- `XuatCleanupDialog._start_async_scan`

## Declarations overlapping this part
- **XuatCleanupDialog** (class, L22180–L23045)
  - Signature: `class XuatCleanupDialog`
- **XuatCleanupDialog._start_async_scan** (function, L22522–L22637)
  - Signature: `def _start_async_scan(self) -> None:`
  - Calls: `XuatCleanupDialog._set_controls_busy`
  - Called by: `XuatCleanupDialog.__init__`
- **XuatCleanupDialog._start_async_scan._mgr_post_prog** (function, L22564–L22567)
  - Signature: `def _mgr_post_prog(frac: float, msg: str) -> None:`
  - Called by: `XuatCleanupDialog._start_async_scan._on_prog`
- **XuatCleanupDialog._start_async_scan._on_prog** (function, L22569–L22576)
  - Signature: `def _on_prog(processed: int, total: int) -> None:`
  - Calls: `XuatCleanupDialog._format_scan_progress`, `XuatCleanupDialog._start_async_scan._mgr_post_prog`
- **XuatCleanupDialog._start_async_scan._worker** (function, L22578–L22629)
  - Signature: `def _worker() -> None:`
  - Calls: `build_xuat_index`, `cancel_ev.is_set`, `classify_cleanup_candidates`, `len`, `mgr_life_q.put`, `str`, `term_q.put`
- **XuatCleanupDialog._format_scan_progress** (function, L22639–L22654)
  - Signature: `@staticmethod def _format_scan_progress(processed: int, total: int) -> str:`
  - Calls: `min`
  - Called by: `XuatCleanupDialog._poll_scan_queue`, `XuatCleanupDialog._start_async_scan._on_prog`
- **XuatCleanupDialog._poll_scan_queue** (function, L22656–L22697)
  - Signature: `def _poll_scan_queue(self) -> None:`
  - Calls: `XuatCleanupDialog._apply_analysis_to_ui`, `XuatCleanupDialog._format_scan_progress`, `XuatCleanupDialog._set_controls_busy`
- **XuatCleanupDialog._apply_analysis_to_ui** (function, L22699–L22728)
  - Signature: `def _apply_analysis_to_ui(self) -> None:`
  - Calls: `XuatCleanupDialog._populate_candidates`, `XuatCleanupDialog._refresh_archive_warning`
  - Called by: `XuatCleanupDialog._poll_scan_queue`
- **XuatCleanupDialog._populate_candidates** (function, L22730–L22748)
  - Signature: `def _populate_candidates(self) -> None:`
  - Calls: `XuatCleanupDialog._insert_treeview_batch`, `XuatCleanupDialog._set_controls_busy`
  - Called by: `XuatCleanupDialog._apply_analysis_to_ui`
- **XuatCleanupDialog._insert_treeview_batch** (function, L22750–L22781)
  - Signature: `def _insert_treeview_batch(self, start_idx: int, expected_gen: int) -> None:`
  - Calls: `XuatCleanupDialog._set_controls_busy`
  - Called by: `XuatCleanupDialog._populate_candidates`
- **XuatCleanupDialog._toggle_tree_item** (function, L22783–L22791)
  - Signature: `def _toggle_tree_item(self, iid: str) -> None:`
  - Calls: `bool`, `list`, `self._item_to_cand.get`, `self.tree.exists`, `self.tree.item`
  - Called by: `XuatCleanupDialog._on_tree_click`, `XuatCleanupDialog._on_tree_space`
- **XuatCleanupDialog._on_tree_click** (function, L22793–L22801)
  - Signature: `def _on_tree_click(self, event: tk.Event) -> Optional[str]:`
  - Calls: `XuatCleanupDialog._toggle_tree_item`
- **XuatCleanupDialog._on_tree_space** (function, L22803–L22808)
  - Signature: `def _on_tree_space(self, _event: tk.Event) -> str:`
  - Calls: `XuatCleanupDialog._toggle_tree_item`
- **XuatCleanupDialog._bulk_select** (function, L22810–L22820)
  - Signature: `def _bulk_select(self, selected: bool) -> None:`
  - Calls: `list`, `self.tree.exists`, `self.tree.item`
- **XuatCleanupDialog._refresh_safety_banner** (function, L22822–L22834)
  - Signature: `def _refresh_safety_banner(self) -> None:`
  - Calls: `bool`, `hasattr`, `self.app.var_xuat_safety_backup.get`, `self.lbl_safety_warning.config`, `self.lbl_safety_warning.pack`, `self.lbl_safety_warning.pack_forget`, `self.lbl_safety_warning.winfo_manager`, `self.winfo_exists`
  - Called by: `MisoraApp._on_toggle_xuat_safety_backup`, `XuatCleanupDialog.__init__`
- **XuatCleanupDialog._refresh_archive_warning** (function, L22836–L22855)
  - Signature: `def _refresh_archive_warning(self) -> None:`
  - Calls: `join`, `list`, `self.app._get_xuat_index_roots`, `self.lbl_archive_warning.config`, `self.lbl_archive_warning.pack`, `self.lbl_archive_warning.pack_forget`, `self.lbl_archive_warning.winfo_manager`, `self.var_archive_dir.get`, `self.var_archive_dir.get.strip`, `self.var_archive_ext.get`, `self.var_archive_ext.get.strip`, `self.var_archive_strategy.get` (+3 more)
  - Called by: `XuatCleanupDialog.__init__`, `XuatCleanupDialog._apply_analysis_to_ui`
- **XuatCleanupDialog._browse_archive_dir** (function, L22857–L22864)
  - Signature: `def _browse_archive_dir(self) -> None:`
  - Calls: `filedialog.askdirectory`, `self.var_archive_dir.get`, `self.var_archive_dir.set`, `str`
- **XuatCleanupDialog._on_toggle_applied** (function, L22866–L22876)
  - Signature: `def _on_toggle_applied(self) -> None:`
  - Calls: `bool`, `list`, `self.tree.exists`, `self.tree.item`, `self.var_include_applied.get`
- **XuatCleanupDialog._on_duplicate_scope_changed** (function, L22878–L22886)
  - Signature: `def _on_duplicate_scope_changed(self) -> None:`
  - Calls: `apply_duplicate_scope`, `list`, `self.tree.exists`, `self.tree.item`, `self.var_duplicate_scope.get`
- **XuatCleanupDialog._on_execute_cleanup** (function, L22888–L22992)
  - Signature: `def _on_execute_cleanup(self) -> bool:`
  - Calls: `XuatCleanupDialog._on_close`
- **XuatCleanupDialog._cancel_async_work** (function, L22994–L23022)
  - Signature: `def _cancel_async_work(self) -> None:`
  - Calls: `getattr`, `mgr.cancel`, `self._scan_cancel_event.set`, `self.after_cancel`, `t.is_alive`, `t.join`
  - Called by: `XuatCleanupDialog._on_close`
- **XuatCleanupDialog._on_close** (function, L23024–L23045)
  - Signature: `def _on_close(self, interactive: bool = True) -> None:`
  - Calls: `XuatCleanupDialog._cancel_async_work`
  - Called by: `XuatCleanupDialog._on_execute_cleanup`

## Nearby declarations
- Previous: `XuatCleanupDialog._set_controls_busy` (L22511–L22520)
- Next: `MTLSettingsDialog` (L23051–L23323)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 22498–22521
```text
        self.tree.bind("<space>", self._on_tree_space)

        btn_bar = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=8)
        btn_bar.pack(fill="x", side="bottom")
        self.btn_close = ttk.Button(btn_bar, text="Close (Keep XUAT Untouched)", style="TButton", command=self._on_close)
        self.btn_close.pack(side="right", padx=(6, 0))
        create_tooltip(self.btn_close, "Close Cleanup — Leave XUAT .txt files unchanged (Esc)")
        self.btn_execute = ttk.Button(
            btn_bar, text="Archive & Clean Selected", style="Pink.TButton", command=self._on_execute_cleanup
        )
        self.btn_execute.pack(side="right")
        create_tooltip(self.btn_execute, "Archive & Clean Selected — Back up and remove checked XUAT dictionary entries")

    def _set_controls_busy(self, busy: bool) -> None:
        """Disable execution & bulk controls while scanning or inserting Treeview batches (Guardrail #3)."""
        if not self.winfo_exists():
            return
        state = "disabled" if busy else "normal"
        for btn in (self.btn_execute, self.btn_select_all, self.btn_deselect_all):
            if btn and btn.winfo_exists():
                btn.config(state=state)
        if self.cb_include_applied and self.cb_include_applied.winfo_exists():
            self.cb_include_applied.config(state=state)

```

### After — source lines 23051–23074
```text
class MTLSettingsDialog(tk.Toplevel):
    """Configuration dialog for Machine Translation providers, API keys, endpoints and options."""
    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.title("Configure MTL Sources & Keys")
        self.geometry("640x600")
        self.minsize(580, 520)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        self.worker_queue: queue.Queue = queue.Queue()
        self._test_seq: int = 0
        self._poll_job: Optional[str] = None
        self._closed: bool = False

        content = tk.Frame(self, bg=t["bg_panel"], padx=18, pady=12)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
