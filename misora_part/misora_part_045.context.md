# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `45` — lines `21536:1` to `22022:82`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `top_level`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5876` (heuristic only)

## Enclosing scope
- `ImportFromXUATDialog`
- `ImportFromXUATDialog._bind_paired_box_events`

## Declarations overlapping this part
- **ImportFromXUATDialog** (class, L20627–L22017)
  - Signature: `class ImportFromXUATDialog`
- **ImportFromXUATDialog._bind_paired_box_events** (function, L21536–L21580)
  - Signature: `def _bind_paired_box_events(self, txt: tk.Text, has_v: bool, has_h: bool) -> None:`
  - Calls: `txt.bind`
  - Called by: `ImportFromXUATDialog._create_paired_box_row`
- **ImportFromXUATDialog._bind_paired_box_events._on_press** (function, L21538–L21545)
  - Signature: `def _on_press(event: tk.Event) -> None:`
  - Calls: `txt.focus_set`, `txt.scan_mark`
- **ImportFromXUATDialog._bind_paired_box_events._on_drag** (function, L21547–L21552)
  - Signature: `def _on_drag(event: tk.Event) -> None:`
  - Calls: `txt.scan_dragto`
- **ImportFromXUATDialog._bind_paired_box_events._on_focus_out** (function, L21554–L21556)
  - Signature: `def _on_focus_out(_event: tk.Event) -> None:`
- **ImportFromXUATDialog._bind_paired_box_events._on_wheel** (function, L21558–L21565)
  - Signature: `def _on_wheel(event: tk.Event) -> str:`
  - Calls: `getattr`, `int`, `self._on_outer_mousewheel`, `txt.yview_scroll`
- **ImportFromXUATDialog._bind_paired_box_events._on_shift_wheel** (function, L21567–L21574)
  - Signature: `def _on_shift_wheel(event: tk.Event) -> str:`
  - Calls: `getattr`, `int`, `self._on_outer_mousewheel`, `txt.xview_scroll`
- **ImportFromXUATDialog._step_candidate** (function, L21582–L21584)
  - Signature: `def _step_candidate(self, row_idx: int, delta: int) -> None:`
  - Calls: `ImportFromXUATDialog._step_section_candidate`
- **ImportFromXUATDialog._step_section_candidate** (function, L21586–L21602)
  - Signature: `def _step_section_candidate( self, row_list: List[Dict[str, Any]], row_idx: int, delta: int, apply_scope: bool = False, ) -> None:`
  - Calls: `ImportFromXUATDialog._apply_conflict_scope`, `ImportFromXUATDialog._select_section_candidate`
  - Called by: `ImportFromXUATDialog._step_candidate`
- **ImportFromXUATDialog._select_candidate** (function, L21604–L21605)
  - Signature: `def _select_candidate(self, row_idx: int, cand_idx: int) -> None:`
  - Calls: `ImportFromXUATDialog._select_section_candidate`
- **ImportFromXUATDialog._select_section_candidate** (function, L21607–L21635)
  - Signature: `def _select_section_candidate( self, row_list: List[Dict[str, Any]], row_idx: int, cand_idx: int, ) -> None:`
  - Calls: `config`, `int`, `len`, `row.get`, `self.app._measure_dialogue_metrics`, `txt_r.config`, `txt_r.delete`, `txt_r.insert`, `txt_r.winfo_exists`
  - Called by: `ImportFromXUATDialog._apply_conflict_scope`, `ImportFromXUATDialog._select_candidate`, `ImportFromXUATDialog._step_section_candidate`
- **ImportFromXUATDialog._apply_conflict_scope** (function, L21637–L21657)
  - Signature: `def _apply_conflict_scope(self, row_idx: int) -> None:`
  - Calls: `ImportFromXUATDialog._select_section_candidate`
  - Called by: `ImportFromXUATDialog._step_section_candidate`
- **ImportFromXUATDialog._set_filter** (function, L21659–L21687)
  - Signature: `def _set_filter(self, filter_key: str) -> None:`
  - Calls: `ImportFromXUATDialog._on_rows_configure`, `_ReplaceRowProxy.pack`, `_ReplaceRowProxy.pack_forget`, `_ReplaceRowProxy.winfo_manager`
  - Called by: `ImportFromXUATDialog._populate_rows`
- **ImportFromXUATDialog._format_box_list** (function, L21689–L21693)
  - Signature: `@staticmethod def _format_box_list(nums: List[int]) -> str:`
  - Calls: `join`
  - Called by: `ImportFromXUATDialog._on_apply_import`
- **ImportFromXUATDialog._on_apply_import** (function, L21695–L21988)
  - Signature: `def _on_apply_import(self) -> bool:`
  - Calls: `ImportFromXUATDialog._format_box_list`, `ImportFromXUATDialog._on_close`, `ImportFromXUATDialog._validate_document_identity`, `_XuatDocSnapshot.get_metadata`, `_get_box_uid`
- **ImportFromXUATDialog._on_close** (function, L21990–L22017)
  - Signature: `def _on_close(self) -> None:`
  - Calls: `getattr`, `row.pop`, `safe_grab_release`, `self._actor_rows.clear`, `self._filter_buttons.clear`, `self._group_select_buttons.clear`, `self._group_select_states.clear`, `self._metadata_rows.clear`, `self._rows.clear`, `self.destroy`, `self.winfo_exists`, `w.unbind` (+1 more)
  - Called by: `ImportFromXUATDialog._on_apply_import`

## Nearby declarations
- Previous: `ImportFromXUATDialog._populate_rows` (L21343–L21534)
- Next: `XuatCleanupSettingsDialog` (L22023–L22177)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 21512–21535
```text
                cand_idx=cand_idx,
                lines=3,
                is_locked=is_locked,
                lock_badge="🔒 Locked (Auto-Skip)" if is_locked else "",
                show_scope=True,
                norm_key=norm_k,
                group_key="dialogue",
                extra_data={"box_idx": idx, "box_uid": b_uid},
            )
        self._update_group_header_state("dialogue")

        # Filter zero-match placeholder label (bound explicitly to _on_outer_mousewheel)
        self._lbl_empty_state = tk.Label(
            self.rows_frame,
            text="No dialogue rows match the selected filter.",
            font=("Segoe UI", 9, "italic"),
            bg=t["bg_dark"],
            fg=t.get("fg_muted", "#aaaaaa"),
            pady=12,
        )
        self._lbl_empty_state.bind("<MouseWheel>", self._on_outer_mousewheel)

        self._set_filter(self._active_filter)

```

### After — source lines 22023–22046
```text
class XuatCleanupSettingsDialog(tk.Toplevel):
    """Modal configuration dialog for Debug > Safety > XUAT Cleanup & Archive Settings..."""

    def __init__(self, parent: "MisoraApp") -> None:
        super().__init__(parent)
        self.app = parent
        self.title("XUAT Cleanup & Archive Settings")
        self.geometry("560x340")
        self.minsize(500, 300)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        self.var_archive_dir = tk.StringVar(master=self, value=str(self.app._get_xuat_archive_dir()))
        self.var_archive_ext = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_ext", DEFAULT_ARCHIVE_EXT) or DEFAULT_ARCHIVE_EXT),
        )
        self.var_strategy = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_strategy", "combined") or "combined"),
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
