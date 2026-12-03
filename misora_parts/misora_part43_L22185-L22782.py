# misora.py PART 43/46 | ORIG L22185-L22782/24390 | SHA:0c6620dfbde8
# SYMS: L22185:XuatCleanupDialog.__init__, L22263:XuatCleanupDialog._build_ui, L22511:XuatCleanupDialog._set_controls_busy, L22522:XuatCleanupDialog._start_async_scan, L22639:XuatCleanupDialog._format_scan_progress, L22656:XuatCleanupDialog._poll_scan_queue, L22699:XuatCleanupDialog._apply_analysis_to_ui, L22730:XuatCleanupDialog._populate_candidates, L22750:XuatCleanupDialog._insert_treeview_batch

    def __init__(
        self,
        parent: "MisoraApp",
        xuat_index: Optional[XuatIndex],
        doc: Any,
        applied_records: Sequence[AppliedXuatRecord] = (),
        source_fingerprints: Optional[Dict[Path, str]] = None,
        mode: str = "post_import",
        protected_actors: Iterable[str] = (),
        xuat_roots: Optional[Sequence[Path]] = None,
    ) -> None:
        super().__init__(parent)
        self.app = parent
        self.xuat_index = xuat_index
        self.doc = doc
        self.applied_records = list(applied_records)
        self._explicit_source_fps = dict(source_fingerprints) if source_fingerprints else {}
        self.mode = mode
        self._protected_actors: Tuple[str, ...] = tuple(str(a) for a in (protected_actors or ()) if a)
        self._xuat_roots: List[Path] = list(xuat_roots) if xuat_roots is not None else list(self.app._get_xuat_index_roots())
        self.last_report: Optional[CleanupReport] = None

        self.title("XUAT Translation Archiving")
        self.geometry("920x660")
        self.minsize(760, 540)
        self.transient(parent)

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        self.var_duplicate_scope = tk.StringVar(master=self, value="selected_only")
        self.var_linebreak_policy = tk.StringVar(master=self, value="remove_line_break")
        self.var_archive_strategy = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_strategy", "combined") or "combined"),
        )
        self.var_archive_dir = tk.StringVar(master=self, value=str(self.app._get_xuat_archive_dir()))
        self.var_archive_ext = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_ext", DEFAULT_ARCHIVE_EXT) or DEFAULT_ARCHIVE_EXT),
        )
        self.var_allow_unarchived = tk.BooleanVar(master=self, value=False)
        self.var_include_applied = tk.BooleanVar(master=self, value=True)

        self._analysis: CleanupAnalysis = CleanupAnalysis(
            candidates=[],
            source_fingerprints=dict(self._explicit_source_fps),
            has_duplicates=False,
            counts_by_tier={"applied": 0, "duplicate": 0, "already_translated_unique": 0, "uncertain": 0},
        )
        self._item_to_cand: Dict[str, CleanupCandidate] = {}
        self._cand_items: List[Tuple[str, CleanupCandidate]] = []

        # Async scan & batched Treeview state
        self._is_scanning: bool = False
        self._scan_gen: int = 0
        self._scan_cancel_event: Optional[threading.Event] = None
        self._scan_thread: Optional[threading.Thread] = None
        self._scan_poll_job: Optional[str] = None
        self._batch_insert_job: Optional[str] = None
        self._scan_progress_lock = threading.Lock()
        self._scan_latest_progress: Optional[Tuple[int, int, int]] = None
        self._scan_terminal_queue: queue.Queue = queue.Queue()

        self._build_ui(t)
        self._refresh_safety_banner()
        self._refresh_archive_warning()

        self.var_archive_dir.trace_add("write", lambda *_a: self._refresh_archive_warning())
        self.var_archive_ext.trace_add("write", lambda *_a: self._refresh_archive_warning())
        self.var_archive_strategy.trace_add("write", lambda *_a: self._refresh_archive_warning())

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.bind("<Escape>", lambda _e=None: self._on_close())

        self._start_async_scan()

    def _build_ui(self, t: dict) -> None:
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_editor = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        top = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=10)
        top.pack(fill="x")

        tk.Label(
            top,
            text="XUAT Translation Archiving",
            font=("Segoe UI", 12, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(anchor="w")

        self.lbl_safety_warning = tk.Label(
            top,
            text="",
            font=("Segoe UI", 9, "bold"),
            bg="#4a1f28",
            fg="#ffd6de",
            padx=8,
            pady=4,
            anchor="w",
            justify="left",
        )

        self.lbl_counts = tk.Label(
            top,
            text="Scanning XUAT translations in background...",
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_panel,
            anchor="w",
        )
        self.lbl_counts.pack(fill="x", pady=(4, 4))

        self.cb_include_applied = tk.Checkbutton(
            top,
            text="Remove lines successfully applied during this import",
            variable=self.var_include_applied,
            command=self._on_toggle_applied,
            bg=t["bg_panel"],
            fg=fg_panel,
            selectcolor=t["bg_dark"],
            activebackground=t["bg_panel"],
            activeforeground=fg_panel,
        )
        if self.applied_records:
            self.cb_include_applied.pack(anchor="w", pady=(0, 4))
        create_tooltip(self.cb_include_applied, "Include Applied Lines — Include XUAT entries applied in this import batch")

        opts_grid = tk.Frame(top, bg=t["bg_panel"])
        opts_grid.pack(fill="x", pady=(2, 4))

        # Conditional Duplicate Scope (hidden when 0 duplicates exist)
        self._dup_scope_frame = tk.LabelFrame(
            opts_grid,
            text="Duplicate Key Scope",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=4,
        )
        ttk.Radiobutton(
            self._dup_scope_frame,
            text="Selected occurrence only",
            variable=self.var_duplicate_scope,
            value="selected_only",
            style="Panel.TRadiobutton",
            command=self._on_duplicate_scope_changed,
        ).pack(anchor="w")
        ttk.Radiobutton(
            self._dup_scope_frame,
            text="All duplicate occurrences (exact normalized key)",
            variable=self.var_duplicate_scope,
            value="all_duplicates",
            style="Panel.TRadiobutton",
            command=self._on_duplicate_scope_changed,
        ).pack(anchor="w")

        lb_frame = tk.LabelFrame(
            opts_grid,
            text="Linebreak Policy",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=4,
        )
        lb_frame.pack(side="left", fill="y")
        ttk.Radiobutton(
            lb_frame,
            text="Remove line break too",
            variable=self.var_linebreak_policy,
            value="remove_line_break",
            style="Panel.TRadiobutton",
        ).pack(anchor="w")
        ttk.Radiobutton(
            lb_frame,
            text="Keep blank line (preserve line numbers)",
            variable=self.var_linebreak_policy,
            value="keep_blank_line",
            style="Panel.TRadiobutton",
        ).pack(anchor="w")

        # Mandatory Archive Box
        arch_box = tk.LabelFrame(
            top,
            text="Mandatory Archive Settings",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=6,
        )
        arch_box.pack(fill="x", pady=(4, 0))

        strat_row = tk.Frame(arch_box, bg=t["bg_panel"])
        strat_row.pack(fill="x", pady=(0, 4))
        ttk.Radiobutton(
            strat_row,
            text="Combined (UTF-8/LF + encoding metadata)",
            variable=self.var_archive_strategy,
            value="combined",
            style="Panel.TRadiobutton",
        ).pack(side="left", padx=(0, 12))
        ttk.Radiobutton(
            strat_row,
            text="Per-source-file (raw encoding/BOM/EOL)",
            variable=self.var_archive_strategy,
            value="per_source_file",
            style="Panel.TRadiobutton",
        ).pack(side="left")

        path_row = tk.Frame(arch_box, bg=t["bg_panel"])
        path_row.pack(fill="x", pady=2)
        tk.Label(path_row, text="Dir:", font=("Segoe UI", 8), bg=t["bg_panel"], fg=fg_panel).pack(side="left")
        tk.Entry(
            path_row,
            textvariable=self.var_archive_dir,
            font=("Segoe UI", 8),
            bg=t["bg_editor"],
            fg=fg_editor,
            bd=1,
            relief="solid",
        ).pack(side="left", fill="x", expand=True, padx=4)
        ttk.Button(path_row, text="Browse...", style="Small.TButton", command=self._browse_archive_dir).pack(
            side="left", padx=(0, 6)
        )
        tk.Label(path_row, text="Ext:", font=("Segoe UI", 8), bg=t["bg_panel"], fg=fg_panel).pack(side="left")
        tk.Entry(
            path_row,
            textvariable=self.var_archive_ext,
            width=11,
            font=("Segoe UI", 8),
            bg=t["bg_editor"],
            fg=fg_editor,
            bd=1,
            relief="solid",
        ).pack(side="left", padx=(4, 0))

        self.lbl_archive_warning = tk.Label(
            arch_box,
            text="",
            font=("Segoe UI", 8, "bold"),
            bg=t["bg_panel"],
            fg="#e69f00",
            wraplength=840,
            justify="left",
            anchor="w",
        )

        tk.Checkbutton(
            arch_box,
            text="Advanced: Delete without archiving (Not Recommended — requires separate irreversible confirmation)",
            variable=self.var_allow_unarchived,
            bg=t["bg_panel"],
            fg=t["fg_muted"],
            selectcolor=t["bg_dark"],
            activebackground=t["bg_panel"],
            activeforeground=fg_panel,
        ).pack(anchor="w", pady=(4, 0))

        # Bulk Treeview selection bar
        bulk_bar = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=2)
        bulk_bar.pack(fill="x")
        self.btn_select_all = ttk.Button(
            bulk_bar, text="Select All", style="Small.TButton", command=lambda: self._bulk_select(True)
        )
        self.btn_select_all.pack(side="left", padx=(0, 4))
        create_tooltip(self.btn_select_all, "Select All Cleanup Rows — Mark every listed cleanup candidate for archiving")
        self.btn_deselect_all = ttk.Button(
            bulk_bar, text="Deselect All", style="Small.TButton", command=lambda: self._bulk_select(False)
        )
        self.btn_deselect_all.pack(side="left")
        create_tooltip(self.btn_deselect_all, "Deselect All Cleanup Rows — Clear checkmarks from all cleanup candidates")
        tk.Label(
            bulk_bar,
            text="Click [✓]/[ ] or press Space on a row to toggle selection",
            font=("Segoe UI", 8),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
        ).pack(side="right")

        # Lightweight batched ttk.Treeview candidate list (U-08 anti-freeze)
        list_wrap = tk.Frame(self, bg=t["bg_dark"], bd=1, relief="solid")
        list_wrap.pack(fill="both", expand=True, padx=14, pady=6)

        cols = ("check", "tier", "location", "preview", "reason")
        self.tree = ttk.Treeview(list_wrap, columns=cols, show="headings", selectmode="browse")
        self.tree.heading("check", text="✓")
        self.tree.heading("tier", text="Tier")
        self.tree.heading("location", text="File:Line")
        self.tree.heading("preview", text="Key = Value")
        self.tree.heading("reason", text="Classification Reason")

        self.tree.column("check", width=42, minwidth=38, anchor="center", stretch=False)
        self.tree.column("tier", width=120, minwidth=90, anchor="w", stretch=False)
        self.tree.column("location", width=155, minwidth=100, anchor="w", stretch=False)
        self.tree.column("preview", width=340, minwidth=180, anchor="w", stretch=True)
        self.tree.column("reason", width=210, minwidth=120, anchor="w", stretch=True)

        vsb = ttk.Scrollbar(list_wrap, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(list_wrap, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        list_wrap.grid_rowconfigure(0, weight=1)
        list_wrap.grid_columnconfigure(0, weight=1)

        self.tree.bind("<Button-1>", self._on_tree_click)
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
        dup_scope = self.var_duplicate_scope.get()
        protected_actors = self._protected_actors
        roots_snap = list(self._xuat_roots)
        idx_ref = self.xuat_index
        explicit_fps = dict(self._explicit_source_fps)

        mgr = getattr(self.app, "_progress_mgr", None)
        if mgr is not None:
            mgr.start("archiving_scan", gen, "Scanning XUAT entries for archiving...", cancel_event=cancel_ev)

        # Capture pure-Python locals ONLY — worker must NEVER hold references to Tk widgets/app!
        scan_prog_lock = self._scan_progress_lock
        scan_prog_box = [self._scan_latest_progress]
        term_q = self._scan_terminal_queue
        mgr_prog_lock = mgr._progress_lock if mgr is not None else None
        mgr_latest_prog = mgr._latest_progress if mgr is not None else None
        mgr_life_q = mgr._lifecycle_queue if mgr is not None else None

        def _mgr_post_prog(frac: float, msg: str) -> None:
            if mgr_prog_lock is not None and mgr_latest_prog is not None:
                with mgr_prog_lock:
                    mgr_latest_prog["archiving_scan"] = (gen, frac, msg)

        def _on_prog(processed: int, total: int) -> None:
            if cancel_ev.is_set():
                return
            with scan_prog_lock:
                self_prog = (gen, processed, total)
                scan_prog_box[0] = self_prog
            frac = (processed / total) if total > 0 else -1.0
            _mgr_post_prog(frac, XuatCleanupDialog._format_scan_progress(processed, total))

        def _worker() -> None:
            try:
                local_idx = idx_ref
                built_new_idx = False
                if local_idx is None:
                    local_idx = build_xuat_index(
                        roots_snap,
                        cancel_event=cancel_ev,
                        progress_cb=lambda cnt, fn: _mgr_post_prog(
                            -1.0, f"Indexing XUAT ({cnt} files): {fn}"
                        ) if not cancel_ev.is_set() else None,
                    )
                    built_new_idx = True
                if cancel_ev.is_set():
                    term_q.put(("scan_cancelled", gen, None))
                    if mgr_life_q is not None:
                        mgr_life_q.put(("cancel", "archiving_scan", gen, "XUAT scan cancelled."))
                    return

                analysis = classify_cleanup_candidates(
                    local_idx,
                    doc_snap,
                    applied_records=applied_snap,
                    duplicate_scope=dup_scope,
                    protected_actors=protected_actors,
                    cancel_event=cancel_ev,
                    progress_cb=_on_prog,
                )
                if explicit_fps:
                    analysis.source_fingerprints = explicit_fps
                if cancel_ev.is_set():
                    term_q.put(("scan_cancelled", gen, None))
                    if mgr_life_q is not None:
                        mgr_life_q.put(("cancel", "archiving_scan", gen, "XUAT scan cancelled."))
                    return

                term_q.put(("scan_done", gen, (local_idx, built_new_idx, analysis)))
                if mgr_life_q is not None:
                    mgr_life_q.put((
                        "complete",
                        "archiving_scan",
                        gen,
                        f"XUAT Translation Archiving ready ({len(analysis.candidates)} candidate(s)).",
                    ))
            except Exception as exc:
                term_q.put(("scan_error", gen, str(exc)))
                if mgr_life_q is not None:
                    mgr_life_q.put(("fail", "archiving_scan", gen, f"XUAT scan failed: {exc}"))
            finally:
                with scan_prog_lock:
                    if scan_prog_box[0] is not None:
                        pass  # latest progress consumed by main-thread poll

        self._scan_prog_box = scan_prog_box

        t = threading.Thread(target=_worker, daemon=True)
        self._scan_thread = t
        t.start()
        if self._scan_poll_job is None and self.winfo_exists():
            self._scan_poll_job = self.after(30, self._poll_scan_queue)

    @staticmethod
    def _format_scan_progress(processed: int, total: int) -> str:
        """Format 3-pass XUAT archiving scan progress safely using 1-based pass boundaries (Q-09)."""
        if total < 3 or total % 3 != 0:
            return f"Scanning XUAT entries... ({processed}/{total})"
        entries_per_pass = total // 3
        pass_labels = (
            "Pass 1/3 — Matching applied imports",
            "Pass 2/3 — Finding duplicate key occurrences",
            "Pass 3/3 — Identifying translated entries",
        )
        if processed <= 0:
            return f"{pass_labels[0]} (0/{entries_per_pass})..."
        pass_idx = min((processed - 1) // entries_per_pass, 2)
        within_pass = min(processed - (pass_idx * entries_per_pass), entries_per_pass)
        return f"{pass_labels[pass_idx]} ({within_pass}/{entries_per_pass})..."

    def _poll_scan_queue(self) -> None:
        self._scan_poll_job = None
        if not self.winfo_exists() or getattr(self.app, "_destroyed", False):
            return

        with self._scan_progress_lock:
            box = getattr(self, "_scan_prog_box", None)
            prog = box[0] if box else self._scan_latest_progress
        if prog is not None and prog[0] == self._scan_gen and self._is_scanning:
            _, proc, tot = prog
            if self.lbl_counts.winfo_exists():
                self.lbl_counts.config(text=self._format_scan_progress(proc, tot))

        terminal_handled = False
        while True:
            try:
                kind, gen, payload = self._scan_terminal_queue.get_nowait()
            except queue.Empty:
                break
            if gen != self._scan_gen:
                continue
            terminal_handled = True
            self._is_scanning = False
            if kind == "scan_done":
                local_idx, built_new_idx, analysis = payload
                self.xuat_index = local_idx
                if built_new_idx and local_idx is not None:
                    self.app.xuat_index = local_idx
                    self.app.xuat_entries = local_idx
                self._analysis = analysis
                self._apply_analysis_to_ui()
            elif kind == "scan_error":
                if self.lbl_counts.winfo_exists():
                    self.lbl_counts.config(text=f"XUAT scan failed: {payload}")
                self._set_controls_busy(False)
            elif kind == "scan_cancelled":
                if self.lbl_counts.winfo_exists():
                    self.lbl_counts.config(text="XUAT scan cancelled.")
                self._set_controls_busy(False)

        if not terminal_handled and self._is_scanning and self.winfo_exists():
            self._scan_poll_job = self.after(30, self._poll_scan_queue)

    def _apply_analysis_to_ui(self) -> None:
        if not self.winfo_exists():
            return
        counts = self._analysis.counts_by_tier
        self.lbl_counts.config(
            text=(
                f"Preview — Applied: {counts.get('applied', 0)}  |  "
                f"Duplicates: {counts.get('duplicate', 0)}  |  "
                f"Already Translated (Unique): {counts.get('already_translated_unique', 0)}  |  "
                f"Uncertain (Unchecked by Default): {counts.get('uncertain', 0)}"
            )
        )
        applied_n = counts.get("applied", 0)
        if applied_n > 0:
            self.cb_include_applied.config(text=f"Remove lines successfully applied during this import ({applied_n} entries)")
            if not self.cb_include_applied.winfo_manager():
                self.cb_include_applied.pack(anchor="w", pady=(0, 4), after=self.lbl_counts)
        else:
            if self.cb_include_applied.winfo_manager():
                self.cb_include_applied.pack_forget()

        if self._analysis.has_duplicates:
            if not self._dup_scope_frame.winfo_manager():
                self._dup_scope_frame.pack(side="left", fill="y", padx=(0, 8))
        else:
            if self._dup_scope_frame.winfo_manager():
                self._dup_scope_frame.pack_forget()

        self._refresh_archive_warning()
        self._populate_candidates()

    def _populate_candidates(self) -> None:
        if self._batch_insert_job is not None:
            try:
                self.after_cancel(self._batch_insert_job)
            except Exception:
                pass
            self._batch_insert_job = None

        for iid in self.tree.get_children():
            self.tree.delete(iid)
        self._item_to_cand.clear()
        self._cand_items.clear()

        if not self._analysis.candidates:
            self._set_controls_busy(False)
            return

        self._set_controls_busy(True)
        self._insert_treeview_batch(0, self._scan_gen)

    def _insert_treeview_batch(self, start_idx: int, expected_gen: int) -> None:
        self._batch_insert_job = None
        if not self.winfo_exists() or getattr(self.app, "_destroyed", False):
            return
        if expected_gen != self._scan_gen:
            return

        cands = self._analysis.candidates
        end_idx = min(len(cands), start_idx + self._BATCH_SIZE)
        tier_labels = {
            "applied": "Applied",
            "duplicate": "Duplicate",
            "already_translated_unique": "Translated (Unique)",
            "uncertain": "Uncertain",
        }
        for idx in range(start_idx, end_idx):
            cand = cands[idx]
            chk = "✓" if cand.selected else " "
            tier_txt = tier_labels.get(cand.tier, cand.tier)
            loc_txt = f"{cand.rel_path}:{cand.line_number}"
            prev_txt = f"{cand.raw_key}={cand.raw_value}"
            if len(prev_txt) > 120:
                prev_txt = prev_txt[:117] + "..."
            iid = self.tree.insert("", "end", values=(chk, tier_txt, loc_txt, prev_txt, cand.reason))
            self._item_to_cand[iid] = cand
            self._cand_items.append((iid, cand))

        if end_idx < len(cands):
            self._batch_insert_job = self.after(1, lambda: self._insert_treeview_batch(end_idx, expected_gen))
        else:
            self._batch_insert_job = None
            self._set_controls_busy(False)

