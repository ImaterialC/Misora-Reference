class _AllScriptBox0Card(tk.Frame):
    """Full-width, auto-wrapped Box 0 Story Metadata & Synopsis block for All Script (U-17, U-18)."""

    def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:
        super().__init__(master, bd=0, highlightthickness=1, takefocus=0)
        self.app = app
        self.bound_box_idx: int = -1
        self.win_id: Optional[int] = None

        self.hdr = tk.Frame(self, padx=8, pady=4)
        self.hdr.pack(fill="x")

        self.sel_slot = tk.Frame(self.hdr, width=30, height=20)
        self.sel_slot.pack_propagate(False)
        self.sel_slot.pack(side="left", padx=(0, 4))
        self.lbl_sel = tk.Label(
            self.sel_slot, text="    ", font=("Consolas", 9, "bold"), anchor="w", cursor="hand2"
        )
        self.lbl_sel.pack(fill="both", expand=True)

        self.lbl_lock_pad = tk.Label(self.hdr, text="   ", width=3, anchor="center")
        self.lbl_lock_pad.pack(side="left", padx=(0, 4))

        self.lbl_badge = tk.Label(
            self.hdr, text="◆ [BOX #000]", font=("Consolas", 9, "bold"), anchor="w"
        )
        self.lbl_badge.pack(side="left", padx=(0, 6))

        self.lbl_title_tag = tk.Label(
            self.hdr, text="[STORY METADATA & SYNOPSIS]", font=("Segoe UI", 9, "bold"), anchor="w"
        )
        self.lbl_title_tag.pack(side="left")

        self.lbl_meta = tk.Label(self, text="", anchor="w", justify="left", padx=12, pady=2)
        self.lbl_meta.pack(fill="x")

        self.txt_summary = tk.Text(
            self,
            width=1,
            height=3,
            wrap="word",
            undo=False,
            state="disabled",
            cursor="arrow",
            bd=1,
            relief="solid",
            highlightthickness=0,
            padx=10,
            pady=6,
            takefocus=1,
            exportselection=False,
        )
        self.txt_summary.pack(fill="both", expand=True, padx=12, pady=(2, 8))

        self.lbl_sel.bind("<Button-1>", lambda _e: self.app._on_as_box0_sel_click())
        for w in (self, self.hdr, self.sel_slot, self.lbl_lock_pad, self.lbl_badge, self.lbl_title_tag, self.lbl_meta, self.txt_summary):
            w.bind("<Button-1>", lambda _e: self.app._on_as_box0_click())
            w.bind("<Double-Button-1>", lambda _e: (self.app._on_as_box0_double_click(), "break")[1])
            w.bind("<MouseWheel>", self.app._on_as_mousewheel)
        self.lbl_sel.bind("<MouseWheel>", self.app._on_as_mousewheel)
        self.app._install_shortcuts_bindtag(self.txt_summary)





class MisoraApp(tk.Tk):
    """Main Application Window for Misora: Story Editor."""

    def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):
        super().__init__()
        self._startup_init_complete: bool = False
        self._caller_withdrew: bool = False
        self._splash: Optional[MisoraSplashScreen] = None

        self.title("Misora: Story Editor")
        self.geometry("1280x820")
        self.minsize(720, 620)
        # Use super().withdraw() internally so initial splash hiding never flips _caller_withdrew (Q-05)
        super().withdraw()

        splash: Optional[MisoraSplashScreen] = None
        if show_splash and _progress_callback is None:
            try:
                splash = MisoraSplashScreen(parent=self)
                self._splash = splash
                splash.process_events()
            except Exception:
                splash = None
                self._splash = None

        def _rpt(val: float, msg: str = ""):
            sp = getattr(self, "_splash", None)
            if sp is not None:
                try:
                    sp.set_progress(val, msg)
                    sp.process_events()
                except Exception:
                    pass
            elif _progress_callback:
                try:
                    _progress_callback(val, msg)
                except Exception:
                    pass

        _rpt(0.10, "Loading core modules…")
        # Central Logger initialized early so startup & config load are recorded
        self.logger = MisoraLogger(DEBUG_LOG_PATH)
        self._install_exception_hooks()

        # Path config & persistent workspace states (initialized before _load_user_prefs)
        self.backup_folder: Optional[Path] = None
        self.project_folder: Optional[Path] = None
        self.bepinex_project_folder: Optional[Path] = None  # Backward-compatible alias
        self.datamine_exe: Optional[Path] = None
        self.external_editor_path: Optional[Path] = None
        self.notepadpp_path: Optional[Path] = None
        self._datamine_confirm_skip: bool = False
        self._left_dock_tab: str = "search"
        self._left_dock_width: int = 340
        self._dock_collapsed: bool = False
        self.show_line_numbers: bool = True
        self.show_column_ruler: bool = False
        self.mtl_config: MTLConfig = MTLConfig()
        self._translator_dialog: Optional[Any] = None
        self._side_drawer_pinned: bool = False
        self.dnd_batch_threshold: int = 10
        self.dnd_size_threshold_mb: float = 25.0
        self.dnd_filter_binary: bool = True
        self.xuat_safety_backup_enabled: bool = True
        self.xuat_archive_dir: Optional[Path] = None
        self.xuat_archive_ext: str = DEFAULT_ARCHIVE_EXT
        self.xuat_archive_strategy: str = "combined"

        _rpt(0.25, "Loading saved preferences…")
        self.font_manager = FontManager(SCRIPT_DIR / "assets" / "fonts", logger=self.logger)
        self._font_migration_notice: Optional[str] = None
        # Load persistent user preferences (fonts, theme colors, paths, mtl settings)
        self.prefs: Dict[str, Any] = self._load_user_prefs()
        self.theme: Dict[str, str] = dict(self.prefs["theme"])
        THEME.update(self.theme)

        dbg_cfg = self.prefs.get("debug", {})
        self.logger.configure(
            level_name=dbg_cfg.get("level", "Info"),
            log_to_file=bool(dbg_cfg.get("log_to_file", False)),
            categories=dbg_cfg.get("categories"),
            log_file_path=DEBUG_LOG_PATH,
        )

        self.configure(bg=self.theme["bg_dark"])
        apply_window_icon(self)

        # State Variables
        self.current_file_path: Optional[Path] = None
        self._current_project_path: Optional[Path] = None
        self.current_doc: Optional[StoryDocument] = None
        self.current_unity_env: Any = None
        self.current_text_obj: Any = None
        self.current_box_idx: int = 0
        self.is_box0_active: bool = False
        self.var_box0_title: tk.StringVar = tk.StringVar(master=self, value="")
        self.var_box0_subtitle: tk.StringVar = tk.StringVar(master=self, value="")
        self.is_bundle_file: bool = False
        self.is_dirty: bool = False
        self._plain_text_content: str = ""
        self.xuat_search_roots: List[Path] = []
        self.xuat_index: Optional[XuatIndex] = None
        self.xuat_entries: Optional[XuatIndex] = None
        self._xuat_index_queue: queue.Queue = queue.Queue()
        self._xuat_index_poll_id: Optional[str] = None
        self._xuat_index_seq: int = 0
        self._xuat_index_cancel: Optional[threading.Event] = None
        self._xuat_index_thread: Optional[threading.Thread] = None
        self._xuat_index_callbacks: List[Tuple[int, Callable[[Optional[XuatIndex], Optional[str]], None]]] = []
        self._xuat_global_choice_overrides: Dict[str, str] = {}
        self._import_xuat_dialog: Optional[Any] = None
        self._xuat_cleanup_dialog: Optional[Any] = None
        self._xuat_cleanup_settings_dialog: Optional[Any] = None
        self._progress_mgr: _ProgressTaskManager = _ProgressTaskManager(self)
        self._ui_ready: bool = False
        self._exit_in_progress: bool = False
        self.selected_search_folder: Optional[Path] = None

        # Steps 3-4: Undo journal & opened-files cache
        self.undo_journal: MasterUndoJournal = MasterUndoJournal()
        self.open_documents: Dict[Path, Any] = {}   # path -> open doc info dict

        # Active NGUI Ribbon color state
        self._active_ngui_color: str = "#7b42bc"
        self._active_ngui_grad_end: str = "#ff7da7"
        self._color_picker_win: Optional[NguiColorPickerPopup] = None

        # Multi-box edit tracking for Continuous View & XUAT sync
        self._original_box_texts: Dict[int, str] = {}
        self._modified_boxes: Set[int] = set()
        # S2: Per-document saved-state checkpoint map (SHA-256 fingerprints keyed by resolved str(path))
        self._saved_state_checkpoints: Dict[str, str] = {}
        self._cont_header_spans: Dict[int, Tuple[str, str]] = {}
        self._suppress_continuous_events: bool = False
        self._card_widgets: Dict[int, Dict[str, Any]] = {}
        self._all_script_block_ranges: Dict[int, Tuple[int, int]] = {}
        self._all_script_line_to_box: Dict[int, int] = {}
        self._all_script_sel_ranges: Dict[int, Tuple[str, str]] = {}
        self._all_script_lock_ranges: Dict[int, Tuple[str, str]] = {}
        self._all_script_body_starts: Dict[int, str] = {}
        self._all_script_render_images: List[Any] = []
        # S10 Virtualized All Script Card Pool & Quick Edit state
        self._as_card_pool: List[_AllScriptPoolCard] = []
        self._as_visible_cards: Dict[int, _AllScriptPoolCard] = {}
        self._as_box0_card: Optional[_AllScriptBox0Card] = None
        self._as_slots: List[Dict[str, Any]] = []
        self._as_slot_offsets: List[int] = []
        self._as_slot_heights: List[int] = []
        self._as_total_height: int = 0
        self._as_scroll_y: float = 0.0
        self._as_card_slot_h: int = 120
        self._as_body_w: int = 480
        self._as_body_h: int = 68
        self._as_pool_overscan: int = 3
        self._as_highlighted_idx: Optional[int] = None
        self._bottom_tab: str = "raw"
        self._qe_session: Optional[Dict[str, Any]] = None
        self._qe_seg_widgets: List[tk.Text] = []
        self._qe_stale: bool = False
        self._suppress_qe_events: bool = False
        self._idx_view_preview: Optional[int] = None
        self._dialogue_preview_images: List[Any] = []
        self.var_select_box_mode: tk.BooleanVar = tk.BooleanVar(master=self, value=False)
        self._selected_boxes: Set[int] = set()
        self._locked_boxes: Set[int] = set()
        self._locked_box_uids: Set[int] = set()
        self._modified_box_uids: Set[int] = set()
        self._original_jp_by_uid: Dict[int, str] = {}
        self._original_metadata_by_path: Dict[str, Dict[str, str]] = {}
        self._box_clipboard: List[Any] = []
        self._box_clipboard_jp_keys: Optional[List[Optional[str]]] = None
        self._is_speaker_pinned: bool = False
        self._pinned_speaker_name: Optional[str] = None
        self._icon_cache: dict = {}
        self._cont_resize_job: Optional[str] = None

        # S8b-1: Toast & Status Notification Manager state
        self._toast_queue: collections.deque = collections.deque()
        self._toast_active: bool = False
        self._toast_after_id: Optional[str] = None
        self._status_after_id: Optional[str] = None
        self._default_status_text: str = "Ready. Drag & Drop or open a .unity3d bundle or folder to begin."
        self._toast_widget: Optional[tk.Label] = None

        # Side Drawer (Customization, NGUI Glossary, & MTL) state
        self._side_drawer_visible: bool = False
        self._side_drawer_tab: str = "customize"
        self._theme_swatch_buttons: Dict[str, tk.Button] = {}
        self._theme_hex_vars: Dict[str, tk.StringVar] = {}
        self._glossary_line_map: Dict[int, int] = {}
        self._selected_glossary_idx: int = 0
        self._filtered_glossary_items: List[Dict[str, str]] = list(NGUI_GLOSSARY_ITEMS)
        self._mtl_drawer_queue: queue.Queue = queue.Queue()
        self._mtl_drawer_poll_id: Optional[str] = None
        self._mtl_single_pending: int = 0
        self._mtl_batch_pending: Dict[int, int] = {}
        self._mtl_drawer_req_seq: int = 0
        self._mtl_drawer_latest_seq: Dict[str, int] = {}
        self._mtl_drawer_cache: "collections.OrderedDict[Tuple[str, str], str]" = collections.OrderedDict()
        self._mtl_drawer_mode: str = "dialogue"
        self._mtl_drawer_cards: Dict[str, Dict[str, Any]] = {}
        if not hasattr(self, "_mtl_drawer_enabled_engines") or not isinstance(self._mtl_drawer_enabled_engines, dict):
            self._mtl_drawer_enabled_engines: Dict[str, bool] = {
                eng: (eng in ("XUAT Cache", "Google"))
                for eng in self._MTL_DRAWER_ENGINE_ORDER
            }
        self._mtl_drawer_engine_vars: Dict[str, tk.BooleanVar] = {}
        for eng in self._MTL_DRAWER_ENGINE_ORDER:
            enabled = bool(self._mtl_drawer_enabled_engines.get(eng, eng in ("XUAT Cache", "Google")))
            self._mtl_drawer_enabled_engines[eng] = enabled
            self._mtl_drawer_engine_vars[eng] = tk.BooleanVar(master=self, value=enabled)
        self._mtl_drawer_active_context: Optional[Tuple[str, int, Any, str]] = None
        self._mtl_all_req_seqs: Dict[Tuple[Any, str], int] = {}
        self._mtl_all_results: Dict[Tuple[str, int, Any, str], str] = {}
        self._mtl_all_statuses: Dict[Tuple[str, int, Any, str], str] = {}
        self._mtl_all_errors: Dict[Tuple[str, int, Any, str], str] = {}
        self._mtl_all_selected_uid: Any = None
        self._mtl_all_block_ranges: List[Tuple[int, int, Any]] = []
        self._mtl_all_last_ctx: Optional[Tuple[str, int, Any, str]] = None
        self._mtl_all_batch_cancel: Optional[threading.Event] = None
        self._mtl_all_batch_gen: int = 0
        self._mtl_all_executor: Optional[concurrent.futures.ThreadPoolExecutor] = None

        # Native Win32 Drag & Drop references (kept alive to prevent GC)
        self._wndprocs: Dict[int, Tuple[Any, Any]] = {}
        self._drop_hwnd: Any = None
        self._dnd_in_progress: bool = False

        # Debug logging & safety state
        self.var_log_to_file = tk.BooleanVar(master=self, value=bool(dbg_cfg.get("log_to_file", False)))
        self.var_xuat_safety_backup = tk.BooleanVar(master=self, value=bool(self.xuat_safety_backup_enabled))

        # Speaker autocomplete popup state (U-3 / U-4)
        self._speaker_popup: Optional[tk.Toplevel] = None
        self._speaker_listbox: Optional[tk.Listbox] = None
        self._speaker_popup_items: List[Tuple[str, str]] = []
        self._speaker_focus_out_after_id: Optional[str] = None
        self._suppress_speaker_popup: bool = False
        self._speaker_popup_navigated: bool = False
        self._speaker_ac_user_typed: bool = False
        self._speaker_ac_initial_text: str = ""
        self._about_dialog: Optional[tk.Toplevel] = None
        self._support_me_dialog: Optional[tk.Toplevel] = None
        self.var_log_level = tk.StringVar(master=self, value=str(dbg_cfg.get("level", "Info")))
        self.var_console_autoscroll = tk.BooleanVar(master=self, value=True)
        self.var_log_categories: Dict[str, tk.BooleanVar] = {}
        saved_cats = dbg_cfg.get("categories", {}) if isinstance(dbg_cfg.get("categories"), dict) else {}
        for cat in LOG_CATEGORIES:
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
        self._mtl_poll_job: Optional[str] = None
        self._hash_mtl_source = _hash_mtl_source
        self._get_box_uid = _get_box_uid

        # Auto-detect project paths
        self._detect_environment()

        try:
            _rpt(0.55, "Building UI layout…")
            # Build UI
            self._apply_styles()
            self._build_menu()
            self._build_search_bar()

            _rpt(0.70, "Initializing editor panels…")
            self._build_main_panels()
            self._build_side_drawer()
            self._build_status_bar()
            self._bind_shortcuts()

            _rpt(0.85, "Applying theme and fonts…")
            # Sync initial widget fonts & colors with saved preferences
            self._apply_theme_and_fonts_live(save=False)
            self._update_empty_state_visibility()

            # Flush config on exit and unhook Win32 WNDPROC cleanly
            self.protocol("WM_DELETE_WINDOW", self._on_app_exit)
            self.bind("<Destroy>", self._on_root_destroy)

            _rpt(0.88, "Enabling drag & drop…")
            # Enable native OS Drag & Drop safely on the outer frame HWND
            self._init_drag_and_drop()

            # Background polling starts on-demand when work is dispatched (BONUS-03)
            self._search_poll_job = None
            self._mtl_poll_job = None

            # Restore saved window geometry and view toggles (Bug #2 / S9c / MAP-042)
            if hasattr(self, "_saved_geometry") and self._saved_geometry:
                try:
                    sw = int(self.winfo_screenwidth() or 1920)
                    sh = int(self.winfo_screenheight() or 1080)
                    safe_geom = sanitize_window_geometry(
                        self._saved_geometry, sw, sh, work_area_fn=self._get_monitor_work_area
                    )
                    if safe_geom:
                        self.geometry(safe_geom)
                except tk.TclError as exc:
                    self.logger.warning("UI / Theme / Config", f"Failed to apply saved window geometry: {exc}")
                except Exception as exc:
                    self.logger.warning("UI / Theme / Config", f"Unexpected error restoring saved window geometry: {exc}")
            if hasattr(self, "_saved_continuous_view") and hasattr(self, "var_continuous_view"):
                if self._saved_continuous_view:
                    self.var_continuous_view.set(True)
                    self._on_toggle_continuous_view()
                else:
                    self.var_continuous_view.set(False)
            if hasattr(self, "_saved_sync_xuat") and hasattr(self, "var_sync_xuat"):
                self.var_sync_xuat.set(self._saved_sync_xuat)

            self.logger.info("UI / Theme / Config", f"Misora initialized. Config path: {CONFIG_PATH}")
        except Exception:
            if self._splash is not None:
                try:
                    self._splash.close()
                except Exception:
                    pass
                self._splash = None
            raise

        self._startup_init_complete = True
        self._ui_ready = True
        splash_owns_reveal = self._splash is not None
        if not splash_owns_reveal:
            _rpt(1.00, "Ready!")
            self._rpt_done = True
            self.deiconify()
        else:
            self._rpt_done = False

        # Defer session file restoration to idle loop so startup stays non-blocking while splash remains open (Q-05 / BUG-35)
        def _deferred_restore() -> None:
            if not self.winfo_exists() or getattr(self, "_destroyed", False):
                self._close_splash_safely()
                return
            try:
                if splash_owns_reveal:
                    _rpt(0.95, "Restoring session files…")
                if restore_session and getattr(self, "xuat_search_roots", None) and self.xuat_index is None:
                    self._refresh_xuat_index_async(show_progress=False)
                if initial_path and os.path.exists(initial_path):
                    init_p = Path(initial_path)
                    if init_p.is_dir():
                        try:
                            self._process_opened_folder(init_p, source_label="Initial Path")
                        except Exception as exc:
                            self.logger.error("File I/O", f"Failed opening initial folder '{initial_path}': {exc}")
                    else:
                        try:
                            self.open_file(init_p)
                        except Exception as exc:
                            self.logger.error("File I/O", f"Failed opening initial file '{initial_path}': {exc}")
                    if splash_owns_reveal:
                        _rpt(0.98, "Loading initial workspace…")
                elif restore_session and hasattr(self, "_saved_opened_files") and self._saved_opened_files:
                    restored_paths = [
                        fp for fp in self._saved_opened_files
                        if (isinstance(fp, (str, Path)) and Path(fp).exists())
                    ]
                    total_fp = max(1, len(restored_paths))
                    for idx_fp, fp in enumerate(restored_paths, start=1):
                        if not self.winfo_exists() or getattr(self, "_destroyed", False):
                            return
                        try:
                            self.open_file(fp)
                        except Exception as exc:
                            self.logger.error("File I/O", f"Failed restoring session file '{fp}': {exc}")
                        if splash_owns_reveal:
                            _rpt(0.95 + (0.04 * (idx_fp / total_fp)), f"Restoring file {idx_fp}/{total_fp}…")
                    if hasattr(self, "_saved_active_file") and self._saved_active_file:
                        act_exists = Path(self._saved_active_file).exists() if isinstance(self._saved_active_file, (str, Path)) else False
                        if act_exists:
                            try:
                                self.open_file(self._saved_active_file)
                            except Exception as exc:
                                self.logger.error("File I/O", f"Failed activating session file '{self._saved_active_file}': {exc}")
                if splash_owns_reveal:
                    _rpt(1.00, "Ready!")
                    self._rpt_done = True
            finally:
                self._close_splash_safely()
                if (
                    splash_owns_reveal
                    and self.winfo_exists()
                    and not getattr(self, "_destroyed", False)
                    and not getattr(self, "_caller_withdrew", False)
                ):
                    self.deiconify()
                self._clamp_window_to_work_area()

        self.after_idle(_deferred_restore)

    def _close_splash_safely(self) -> None:
        sp = getattr(self, "_splash", None)
        if sp is not None:
            self._splash = None
            try:
                sp.close()
            except Exception:
                pass

    def withdraw(self) -> None:  # type: ignore[override]
        """Track external withdraw() calls after __init__ so _deferred_restore never overrides them."""
        if getattr(self, "_startup_init_complete", False):
            self._caller_withdrew = True
        super().withdraw()

    def deiconify(self) -> None:  # type: ignore[override]
        self._caller_withdrew = False
        super().deiconify()

    def _clamp_window_to_work_area(self) -> None:
        """Clamp a revealed normal main window strictly inside its monitor work area (MAP-042)."""
        try:
            if (
                not self.winfo_exists()
                or getattr(self, "_destroyed", False)
                or getattr(self, "_caller_withdrew", False)
            ):
                return
            if self.state() != "normal":
                return
            self.update_idletasks()
            cur_geom = self.geometry()
            parsed = _parse_tk_geometry(cur_geom)
            if parsed is None or parsed[0] <= 1 or parsed[1] <= 1:
                return
            sw = int(self.winfo_screenwidth() or 1920)
            sh = int(self.winfo_screenheight() or 1080)
            safe_geom = sanitize_window_geometry(
                cur_geom, sw, sh, work_area_fn=self._get_monitor_work_area
            )
            if safe_geom and safe_geom != cur_geom:
                self.geometry(safe_geom)
        except Exception as exc:
            try:
                if hasattr(self, "logger") and self.logger:
                    self.logger.warning("UI / Theme / Config", f"Post-reveal geometry clamp skipped: {exc}")
            except Exception:
                pass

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
                return True
            except tk.TclError as exc:
                last_exc = exc
                time.sleep(0.05)
            except Exception as exc:
                last_exc = exc
                break
        if getattr(self, "logger", None):
            self.logger.warning("Clipboard", f"safe_clipboard_set failed after retries: {last_exc}")
        return False

    # -------------------------------------------------------------------------
    # Global Exception Hooks & Exit Lifecycle
    # -------------------------------------------------------------------------
    def _install_exception_hooks(self) -> None:
        self._prev_excepthook = sys.excepthook
        app_ref = weakref.ref(self)

        def _sys_excepthook(exc_type, exc_value, exc_tb):
            if issubclass(exc_type, KeyboardInterrupt):
                sys.__excepthook__(exc_type, exc_value, exc_tb)
                return
            app = app_ref()
            if app is not None and hasattr(app, "logger") and app.logger:
                app.logger.exception("Unhandled Python exception:", exc_value)
            else:
                sys.__excepthook__(exc_type, exc_value, exc_tb)

        sys.excepthook = _sys_excepthook
        self._installed_excepthook = _sys_excepthook

    def report_callback_exception(self, exc, val, tb) -> None:  # type: ignore[override]
        self.logger.exception("Unhandled Tkinter callback exception:", val)
        try:
            err_msg = f"Error: {val}"
            self.set_status(err_msg, is_error=True)
            self.show_toast(err_msg, duration_ms=4000, is_accent=False, is_error=True, status_bar=False)
        except Exception:
            pass

    def _on_app_exit(self) -> None:
        """Save configuration cleanly on window close and exit (S3).

        Prompts Save/Discard/Cancel per dirty document.
        Aborts exit if Cancel is chosen or if any save fails.
        """
        if getattr(self, "_exit_in_progress", False):
            return
        self._exit_in_progress = True
        completed_destroy = False
        try:
            if not self._flush_active_widget():
                if getattr(self, "logger", None):
                    self.logger.warning("UI / Theme / Config", "Exit aborted: failed to flush active editor widget.")
                return

            dirty_paths = [
                p for p, d in list(self.open_documents.items())
                if (p == self.current_file_path and self.is_dirty) or d.get("dirty")
            ]
            if self.current_file_path and self.is_dirty:
                cur_p = Path(self.current_file_path).resolve()
                if cur_p not in [p.resolve() for p in dirty_paths]:
                    dirty_paths.append(cur_p)

            for p in dirty_paths:
                ans = messagebox.askyesnocancel(
                    "Unsaved Changes",
                    f"'{p.name}' has unsaved changes.\nSave before exiting?",
                    parent=self,
                )
                if ans is None:
                    return
                if ans:
                    if not self._save_document_entry(p):
                        return

            # Sweep pending after jobs first (BUG-32)
            try:
                for job_id in self.tk.call("after", "info"):
                    try:
                        self.after_cancel(job_id)
                    except Exception:
                        pass
            except Exception:
                pass

            self.logger.info("UI / Theme / Config", "Saving configuration on exit...")
            if not self._save_user_prefs(silent=True):
                if getattr(self, "logger", None):
                    self.logger.warning(
                        "UI / Theme / Config",
                        f"Preferences could not be saved on exit ('{CONFIG_PATH}'); continuing exit.",
                    )
                try:
                    if hasattr(self, "winfo_exists") and self.winfo_exists():
                        if hasattr(self, "set_status"):
                            self.set_status("Warning: Failed to save preferences on exit.", is_error=True)
                        elif hasattr(self, "lbl_status") and self.lbl_status is not None and self.lbl_status.winfo_exists():
                            self.lbl_status.config(text="Warning: Failed to save preferences on exit.")
                except tk.TclError:
                    pass
            self._cleanup_drag_and_drop()
            completed_destroy = True
            self.destroy()
        finally:
            if not completed_destroy:
                self._exit_in_progress = False

