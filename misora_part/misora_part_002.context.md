# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `2` — lines `642:1` to `1170:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `top_level` → `class_member`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `7198` (heuristic only)

## Enclosing scope
- `_AllScriptBox0Card`

## Declarations overlapping this part
- **_AllScriptBox0Card** (class, L642–L702)
  - Signature: `class _AllScriptBox0Card`
- **_AllScriptBox0Card.__init__** (function, L645–L702)
  - Signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
  - Calls: `self.app._install_shortcuts_bindtag`, `self.hdr.pack`, `self.lbl_badge.pack`, `self.lbl_lock_pad.pack`, `self.lbl_meta.pack`, `self.lbl_sel.bind`, `self.lbl_sel.pack`, `self.lbl_title_tag.pack`, `self.sel_slot.pack`, `self.sel_slot.pack_propagate`, `self.txt_summary.pack`, `super` (+5 more)
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.__init__** (function, L711–L1120)
  - Signature: `def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):`
  - Calls: `MisoraApp.__init__._rpt`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`, `MisoraApp._build_menu`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._detect_environment`, `MisoraApp._init_drag_and_drop`, `MisoraApp._install_exception_hooks` (+5 more)
- **MisoraApp.__init__._rpt** (function, L733–L745)
  - Signature: `def _rpt(val: float, msg: str = ""):`
  - Calls: `_progress_callback`, `getattr`, `sp.process_events`, `sp.set_progress`
  - Called by: `MisoraApp.__init__`, `MisoraApp.__init__._deferred_restore`
- **MisoraApp.__init__._deferred_restore** (function, L1061–L1118)
  - Signature: `def _deferred_restore() -> None:`
  - Calls: `MisoraApp.__init__._rpt`
- **MisoraApp._close_splash_safely** (function, L1122–L1129)
  - Signature: `def _close_splash_safely(self) -> None:`
  - Calls: `getattr`, `sp.close`
  - Called by: `MisoraApp._teardown_app_resources`
- **MisoraApp.withdraw** (function, L1131–L1135)
  - Signature: `def withdraw(self) -> None: # type: ignore[override]`
  - Calls: `MisoraApp.withdraw`
  - Called by: `MisoraApp.__init__`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp.withdraw`
- **MisoraApp.deiconify** (function, L1137–L1139)
  - Signature: `def deiconify(self) -> None: # type: ignore[override]`
  - Calls: `MisoraApp.deiconify`
  - Called by: `MisoraApp.__init__`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.deiconify`
- **MisoraApp._clamp_window_to_work_area** (function, L1141–L1169)
  - Signature: `def _clamp_window_to_work_area(self) -> None:`
  - Calls: `_parse_tk_geometry`, `getattr`, `hasattr`, `int`, `sanitize_window_geometry`, `self.geometry`, `self.logger.warning`, `self.state`, `self.update_idletasks`, `self.winfo_exists`, `self.winfo_screenheight`, `self.winfo_screenwidth`

## Nearby declarations
- Previous: `_AllScriptPoolCard.__init__` (L553–L639)
- Next: `MisoraApp.get_icon` (L1171–L1173)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 618–641
```text
            w.bind("<Button-1>", lambda _e, c=self: self.app._on_as_card_click(c))
            w.bind("<Double-Button-1>", lambda _e, c=self: self.app._on_as_card_double_click(c))
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)
        for w in (self.lbl_sel, self.lbl_lock):
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)

        self.txt_body.bind(
            "<Button-1>",
            lambda _e, c=self: (c.txt_body.focus_set(), self.app._on_as_card_click(c))[1],
        )
        self.txt_body.bind(
            "<Double-Button-1>",
            lambda _e, c=self: (self.app._on_as_card_double_click(c), "break")[1],
        )
        self.txt_body.bind("<Return>", lambda _e, c=self: (self.app._on_as_card_double_click(c), "break")[1])
        self.txt_body.bind("<MouseWheel>", self.app._on_as_mousewheel)
        self.txt_body.bind("<Shift-MouseWheel>", lambda e, c=self: self.app._on_as_card_shift_mousewheel(e, c))
        self.txt_body.bind("<Up>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "up"))
        self.txt_body.bind("<Down>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "down"))
        self.txt_body.bind("<Prior>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "prior"))
        self.txt_body.bind("<Next>", lambda _e, c=self: self.app._on_as_card_key_scroll(c, "next"))
        self.app._install_shortcuts_bindtag(self.txt_body)


```

### After — source lines 1171–1194
```text
    def get_icon(self, name: str, size: Tuple[int, int] = (20, 20), dpi_aware: bool = False) -> Optional[tk.PhotoImage]:
        """Retrieve an illustrated icon PhotoImage bound to this MisoraApp Tk instance."""
        return get_icon(name, size, master=self, dpi_aware=dpi_aware)

    def safe_clipboard_get(self) -> str:
        """Read text from clipboard with retry on TclError and CRLF/CR normalization (AGENTS.md Rule 14)."""
        for _ in range(5):
            try:
                val = self.clipboard_get()
                return val.replace("\r\n", "\n").replace("\r", "\n")
            except tk.TclError:
                time.sleep(0.05)
            except Exception:
                break
        return ""

    def safe_clipboard_set(self, text: str) -> bool:
        """Write text to clipboard with retry on TclError; return True on success, False on failure."""
        last_exc: Optional[BaseException] = None
        for _ in range(5):
            try:
                self.clipboard_clear()
                self.clipboard_append(text)
                self.update_idletasks()
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
