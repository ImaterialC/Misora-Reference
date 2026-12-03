# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `3` — lines `1002:1` to `1496:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `function_statement` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5395` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.__init__`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.__init__** (function, L733–L1142)
  - Signature: `def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):`
  - Calls: `MisoraApp.__init__._rpt`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`, `MisoraApp._build_menu`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._detect_environment`, `MisoraApp._init_drag_and_drop`, `MisoraApp._install_exception_hooks` (+5 more)
- **MisoraApp.__init__._deferred_restore** (function, L1083–L1140)
  - Signature: `def _deferred_restore() -> None:`
  - Calls: `MisoraApp.__init__._rpt`
- **MisoraApp._close_splash_safely** (function, L1144–L1151)
  - Signature: `def _close_splash_safely(self) -> None:`
  - Calls: `getattr`, `sp.close`
  - Called by: `MisoraApp._teardown_app_resources`
- **MisoraApp.withdraw** (function, L1153–L1157)
  - Signature: `def withdraw(self) -> None: # type: ignore[override]`
  - Calls: `MisoraApp.withdraw`
  - Called by: `MisoraApp.__init__`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp.withdraw`
- **MisoraApp.deiconify** (function, L1159–L1161)
  - Signature: `def deiconify(self) -> None: # type: ignore[override]`
  - Calls: `MisoraApp.deiconify`
  - Called by: `MisoraApp.__init__`, `MisoraApp._refresh_speaker_autocomplete`, `MisoraApp.deiconify`
- **MisoraApp._clamp_window_to_work_area** (function, L1163–L1191)
  - Signature: `def _clamp_window_to_work_area(self) -> None:`
  - Calls: `_parse_tk_geometry`, `getattr`, `hasattr`, `int`, `sanitize_window_geometry`, `self.geometry`, `self.logger.warning`, `self.state`, `self.update_idletasks`, `self.winfo_exists`, `self.winfo_screenheight`, `self.winfo_screenwidth`
- **MisoraApp.get_icon** (function, L1193–L1195)
  - Signature: `def get_icon(self, name: str, size: Tuple[int, int] = (20, 20), dpi_aware: bool = False) -> Optional[tk.PhotoImage]:`
  - Calls: `MisoraApp.get_icon`
  - Called by: `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_status_bar`, `MisoraApp._show_box_paste_mode_dialog`, `MisoraApp.get_icon`
- **MisoraApp.safe_clipboard_get** (function, L1197–L1207)
  - Signature: `def safe_clipboard_get(self) -> str:`
  - Calls: `range`, `self.clipboard_get`, `time.sleep`, `val.replace`, `val.replace.replace`
  - Called by: `MisoraApp._on_card_paste_caret`, `MisoraApp._on_misora_shortcut`, `MisoraApp.on_box_paste`, `MisoraApp.on_paste_cross_box`
- **MisoraApp.safe_clipboard_set** (function, L1209–L1226)
  - Signature: `def safe_clipboard_set(self, text: str) -> bool:`
  - Calls: `getattr`, `range`, `self.clipboard_append`, `self.clipboard_clear`, `self.logger.warning`, `self.update_idletasks`, `time.sleep`
  - Called by: `MisoraApp._on_mtl_globe_open`, `MisoraApp.on_box_copy`, `MisoraApp.on_copy_ai_prompt`, `MisoraApp.on_copy_script`
- **MisoraApp._install_exception_hooks** (function, L1231–L1246)
  - Signature: `def _install_exception_hooks(self) -> None:`
  - Calls: `weakref.ref`
  - Called by: `MisoraApp.__init__`
- **MisoraApp._install_exception_hooks._sys_excepthook** (function, L1235–L1243)
  - Signature: `def _sys_excepthook(exc_type, exc_value, exc_tb):`
  - Calls: `app.logger.exception`, `app_ref`, `hasattr`, `issubclass`, `sys.__excepthook__`
- **MisoraApp.report_callback_exception** (function, L1248–L1255)
  - Signature: `def report_callback_exception(self, exc, val, tb) -> None: # type: ignore[override]`
  - Calls: `MisoraApp.set_status`, `MisoraApp.show_toast`
- **MisoraApp._on_app_exit** (function, L1257–L1324)
  - Signature: `def _on_app_exit(self) -> None:`
  - Calls: `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._flush_active_widget`, `MisoraApp._save_document_entry`, `MisoraApp._save_user_prefs`, `MisoraApp.destroy`, `MisoraApp.set_status`
- **MisoraApp._teardown_app_resources** (function, L1339–L1495)
  - Signature: `def _teardown_app_resources(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._cleanup_drag_and_drop`, `MisoraApp._close_speaker_autocomplete`, `MisoraApp._close_splash_safely`, `MisoraApp.destroy`
  - Called by: `MisoraApp._on_root_destroy`, `MisoraApp.destroy`

## Nearby declarations
- Previous: `MisoraApp.__init__._rpt` (L755–L767)
- Next: `MisoraApp._on_root_destroy` (L1497–L1499)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 978–1001
```text
            enabled = True if cat == ALWAYS_ON_CATEGORY else bool(saved_cats.get(cat, True))
            self.var_log_categories[cat] = tk.BooleanVar(master=self, value=enabled)

        # Background search worker & highlighting state
        self.search_engine = ProjectSearchEngine()
        self.sync_manager = XUnitySyncManager()
        self.search_queue: queue.Queue = queue.Queue(maxsize=2048)
        self._search_cancel_event: threading.Event = threading.Event()
        self.search_cancel_flag: bool = False
        self._is_searching: bool = False
        self._search_poll_job: Optional[str] = None
        self.active_search_results: List[SearchResult] = []
        self.active_search_options: Optional[SearchOptions] = None
        self.search_file_groups: List[Dict[str, Any]] = []
        self._file_group_lookup: Dict[str, Dict[str, Any]] = {}
        self._result_line_map: Dict[int, Tuple[str, Any]] = {}
        self._result_idx_to_line: Dict[int, int] = {}
        self._selected_result_idx: Optional[int] = None

        # Background MTL worker queue and request sequencing (Rule 15 / BUG-27)
        self._mtl_queue: queue.Queue = queue.Queue()
        self._mtl_request_seq: int = 0
        self._mtl_pending: int = 0
        self._latest_applied_mtl_seq: Dict[Any, int] = {}
```

### After — source lines 1497–1520
```text
    def _on_root_destroy(self, event: tk.Event) -> None:
        if event.widget is self:
            self._teardown_app_resources()

    def destroy(self) -> None:
        self._teardown_app_resources()

        # S8b-2: Dispose all open document environments and prune icon cache
        try:
            for entry in list(getattr(self, "open_documents", {}).values()):
                if isinstance(entry, dict) and entry.get("env"):
                    dispose_unity_env(entry["env"])
            if getattr(self, "current_unity_env", None):
                dispose_unity_env(self.current_unity_env)
                self.current_unity_env = None
            prune_icon_cache(self)
            prune_preview_cache(self)
            if hasattr(self, "_all_script_render_images"):
                self._all_script_render_images.clear()
            if hasattr(self, "_dialogue_preview_images"):
                self._dialogue_preview_images.clear()
            if hasattr(self, "_clear_card_registry"):
                self._clear_card_registry()
            if hasattr(self, "_as_card_pool"):
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
