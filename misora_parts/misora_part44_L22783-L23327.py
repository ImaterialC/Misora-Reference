# misora.py PART 44/46 | ORIG L22783-L23327/24390 | SHA:0c6620dfbde8
# SYMS: L22783:XuatCleanupDialog._toggle_tree_item, L22793:XuatCleanupDialog._on_tree_click, L22803:XuatCleanupDialog._on_tree_space, L22810:XuatCleanupDialog._bulk_select, L22822:XuatCleanupDialog._refresh_safety_banner, L22836:XuatCleanupDialog._refresh_archive_warning, L22857:XuatCleanupDialog._browse_archive_dir, L22866:XuatCleanupDialog._on_toggle_applied, L22878:XuatCleanupDialog._on_duplicate_scope_changed, L22888:XuatCleanupDialog._on_execute_cleanup, L22994:XuatCleanupDialog._cancel_async_work, L23024:XuatCleanupDialog._on_close, L23051:class MTLSettingsDialog, L23053:MTLSettingsDialog.__init__, L23212:MTLSettingsDialog._cleanup_and_close, L23227:MTLSettingsDialog._on_cancel, L23230:MTLSettingsDialog._open_ai_prompt, L23233:MTLSettingsDialog._get_draft_config, L23254:MTLSettingsDialog._on_test_connection, L23275:MTLSettingsDialog._schedule_poll, L23285:MTLSettingsDialog._poll_worker_queue, L23305:MTLSettingsDialog._on_close, L23308:MTLSettingsDialog._on_save, L23326:class AIPromptSettingsDialog

    def _toggle_tree_item(self, iid: str) -> None:
        cand = self._item_to_cand.get(iid)
        if cand is None or not self.tree.exists(iid):
            return
        cand.selected = not bool(cand.selected)
        vals = list(self.tree.item(iid, "values"))
        if vals:
            vals[0] = "✓" if cand.selected else " "
            self.tree.item(iid, values=vals)

    def _on_tree_click(self, event: tk.Event) -> Optional[str]:
        if self._is_scanning or self._batch_insert_job is not None:
            return "break"
        iid = self.tree.identify_row(event.y)
        col = self.tree.identify_column(event.x)
        if iid and col == "#1":
            self._toggle_tree_item(iid)
            return "break"
        return None

    def _on_tree_space(self, _event: tk.Event) -> str:
        if self._is_scanning or self._batch_insert_job is not None:
            return "break"
        for iid in self.tree.selection():
            self._toggle_tree_item(iid)
        return "break"

    def _bulk_select(self, selected: bool) -> None:
        if self._is_scanning or self._batch_insert_job is not None:
            return
        mark = "✓" if selected else " "
        for iid, cand in self._cand_items:
            cand.selected = selected
            if self.tree.exists(iid):
                vals = list(self.tree.item(iid, "values"))
                if vals:
                    vals[0] = mark
                    self.tree.item(iid, values=vals)

    def _refresh_safety_banner(self) -> None:
        if not self.winfo_exists():
            return
        enabled = bool(self.app.var_xuat_safety_backup.get()) if hasattr(self.app, "var_xuat_safety_backup") else True
        if not enabled:
            self.lbl_safety_warning.config(
                text="⚠ WARNING: 'Auto-backup XUAT files before cleanup edits' is OFF in Debug > Safety. Modified or emptied files will NOT have a safety backup!"
            )
            if not self.lbl_safety_warning.winfo_manager():
                self.lbl_safety_warning.pack(fill="x", pady=(4, 2))
        else:
            if self.lbl_safety_warning.winfo_manager():
                self.lbl_safety_warning.pack_forget()

    def _refresh_archive_warning(self) -> None:
        if not self.winfo_exists():
            return
        src_paths = sorted({c.file_path for c in self._analysis.candidates})
        res = validate_archive_target(
            self.var_archive_dir.get().strip(),
            self.var_archive_ext.get().strip(),
            self.var_archive_strategy.get(),
            source_paths=src_paths,
            xuat_roots=self.app._get_xuat_index_roots(),
        )
        msgs = list(res.errors) + list(res.warnings)
        if msgs:
            self.lbl_archive_warning.config(text="\n".join(f"⚠ {m}" for m in msgs))
            if not self.lbl_archive_warning.winfo_manager():
                self.lbl_archive_warning.pack(fill="x", pady=(4, 0))
        else:
            self.lbl_archive_warning.config(text="")
            if self.lbl_archive_warning.winfo_manager():
                self.lbl_archive_warning.pack_forget()

    def _browse_archive_dir(self) -> None:
        chosen = filedialog.askdirectory(
            title="Select XUAT Archive Folder",
            initialdir=self.var_archive_dir.get() or str(SCRIPT_DIR),
            parent=self,
        )
        if chosen:
            self.var_archive_dir.set(chosen)

    def _on_toggle_applied(self) -> None:
        val = bool(self.var_include_applied.get())
        mark = "✓" if val else " "
        for iid, cand in self._cand_items:
            if cand.tier == "applied":
                cand.selected = val
                if self.tree.exists(iid):
                    vals = list(self.tree.item(iid, "values"))
                    if vals:
                        vals[0] = mark
                        self.tree.item(iid, values=vals)

    def _on_duplicate_scope_changed(self) -> None:
        scope = self.var_duplicate_scope.get()
        apply_duplicate_scope(self._analysis.candidates, scope)
        for iid, cand in self._cand_items:
            if cand.tier == "duplicate" and self.tree.exists(iid):
                vals = list(self.tree.item(iid, "values"))
                if vals:
                    vals[0] = "✓" if cand.selected else " "
                    self.tree.item(iid, values=vals)

    def _on_execute_cleanup(self) -> bool:
        if self._is_scanning or self._batch_insert_job is not None:
            self.app.show_toast("Please wait for XUAT scan and list population to finish.")
            return False

        selected = [c for c in self._analysis.candidates if c.selected]
        if not selected:
            self.app.show_toast("No XUAT entries selected for archiving.")
            return False

        allow_unarchived = bool(self.var_allow_unarchived.get())
        if allow_unarchived:
            confirm_unarchived = messagebox.askyesno(
                "Confirm Irreversible Unarchived Deletion",
                f"You opted out of mandatory XUAT archiving.\n\n"
                f"{len(selected)} entry/entries will be PERMANENTLY DELETED from XUAT source file(s) "
                "without writing an archive file.\n\n"
                "Proceed with irreversible unarchived deletion?",
                icon="warning",
                default=messagebox.NO,
                parent=self,
            )
            if not confirm_unarchived:
                return False

        safety_enabled = (
            bool(self.app.var_xuat_safety_backup.get())
            if hasattr(self.app, "var_xuat_safety_backup")
            else bool(getattr(self.app, "xuat_safety_backup_enabled", True))
        )
        story_name = self.app.current_file_path.name if getattr(self.app, "current_file_path", None) else ""
        arch_dir = Path(self.var_archive_dir.get().strip() or str(self.app._get_xuat_archive_dir()))
        arch_ext = self.var_archive_ext.get().strip() or DEFAULT_ARCHIVE_EXT

        try:
            report = execute_cleanup(
                candidates=self._analysis.candidates,
                source_fingerprints=self._analysis.source_fingerprints,
                archive_dir=arch_dir,
                archive_ext=arch_ext,
                archive_strategy=self.var_archive_strategy.get(),
                linebreak_policy=self.var_linebreak_policy.get(),
                safety_backup_enabled=safety_enabled,
                safety_backup_dir=self.app._get_backup_dir(),
                backup_path_fn=make_collision_resistant_backup_path,
                allow_unarchived_deletion=allow_unarchived,
                story_name=story_name,
                reason=self.mode,
                xuat_roots=self.app._get_xuat_index_roots(),
            )
        except StaleSourceError as exc:
            messagebox.showerror("Stale XUAT Source Files", str(exc), parent=self)
            return False
        except ArchiveTargetError as exc:
            messagebox.showerror("Invalid Archive Destination", str(exc), parent=self)
            return False
        except Exception as exc:
            self.app.logger.exception("XUAT Translation Archiving failed:", exc)
            messagebox.showerror("XUAT Translation Archiving Failed", str(exc), parent=self)
            return False

        self.last_report = report
        if report.errors:
            err_lines = "\n".join(f"- {p.name}: {msg}" for p, msg in report.errors)
            messagebox.showwarning(
                "Partial Archiving Completed with Errors",
                f"Modified: {len(report.modified_files)} | "
                f"Rolled back/Untouched: {len(report.rolled_back_files) + len(report.untouched_files)}\n\n"
                f"Errors:\n{err_lines}",
                parent=self,
            )

        if report.empty_files:
            detail_lines = []
            for ef in report.empty_files:
                if ef.safety_backup_path is not None:
                    bak_desc = f"Safety backup: {ef.safety_backup_path}"
                else:
                    bak_desc = "NOT protected by automatic safety backup"
                detail_lines.append(f"- {ef.file_path}\n  ({bak_desc})")
            empty_prompt = (
                "The following XUAT file(s) now contain no remaining translation entries "
                "(only comments/whitespace or empty):\n\n"
                + "\n".join(detail_lines)
                + "\n\nDelete these empty XUAT file(s)?"
            )
            if messagebox.askyesno(
                "Delete Meaningfully Empty XUAT Files?",
                empty_prompt,
                icon="warning",
                default=messagebox.NO,
                parent=self,
            ):
                delete_empty_xuat_files([ef.file_path for ef in report.empty_files])

        summary = (
            f"✓ XUAT Translation Archiving: archived & removed {report.removed_count} line(s) across "
            f"{len(report.modified_files)} file(s)"
        )
        self.app.show_toast(summary)
        self.app.lbl_status.config(text=summary)
        if getattr(self.app, "_ui_ready", False) and hasattr(self.app, "_refresh_xuat_index_async"):
            self.app._refresh_xuat_index_async()
        self._on_close()
        return True

    def _cancel_async_work(self) -> None:
        self._scan_gen += 1
        self._is_scanning = False
        if self._scan_cancel_event is not None:
            try:
                self._scan_cancel_event.set()
            except Exception:
                pass
        if self._scan_poll_job is not None:
            try:
                self.after_cancel(self._scan_poll_job)
            except Exception:
                pass
            self._scan_poll_job = None
        if self._batch_insert_job is not None:
            try:
                self.after_cancel(self._batch_insert_job)
            except Exception:
                pass
            self._batch_insert_job = None
        mgr = getattr(self.app, "_progress_mgr", None)
        if mgr is not None:
            mgr.cancel("archiving_scan", self._scan_gen - 1, "")
        t = getattr(self, "_scan_thread", None)
        if t is not None and t.is_alive():
            try:
                t.join(timeout=1.0)
            except Exception:
                pass

    def _on_close(self, interactive: bool = True) -> None:
        if getattr(self, "_closed", False):
            return
        self._cancel_async_work()
        self._item_to_cand.clear()
        self._cand_items.clear()
        self.var_duplicate_scope = None  # type: ignore[assignment]
        self.var_linebreak_policy = None  # type: ignore[assignment]
        self.var_archive_strategy = None  # type: ignore[assignment]
        self.var_archive_dir = None  # type: ignore[assignment]
        self.var_archive_ext = None  # type: ignore[assignment]
        self.var_allow_unarchived = None  # type: ignore[assignment]
        self.var_include_applied = None  # type: ignore[assignment]
        safe_grab_release(self)
        try:
            if self.winfo_exists():
                self.destroy()
        except tk.TclError:
            pass
        self._closed = True
        if getattr(self.app, "_xuat_cleanup_dialog", None) is self:
            self.app._xuat_cleanup_dialog = None


# =============================================================================
# Translator Suite Dialogs (#4A, #16, #17)
# =============================================================================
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
        content.pack(fill="both", expand=True)

        hdr = tk.Frame(content, bg=t["bg_panel"])
        hdr.pack(fill="x", pady=(0, 10))
        tk.Label(
            hdr,
            text="Machine Translation & External Providers",
            font=("Segoe UI", 12, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(side="left")

        # Active Engine Row
        r_eng = tk.Frame(content, bg=t["bg_panel"])
        r_eng.pack(fill="x", pady=4)
        tk.Label(r_eng, text="Active Engine:", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=fg_panel, width=18, anchor="w").pack(side="left")
        self.var_engine = tk.StringVar(master=self, value=self.app.mtl_config.active_engine)
        cb_engine = ttk.Combobox(r_eng, textvariable=self.var_engine, values=MTL_ENGINES, state="readonly", width=22)
        cb_engine.pack(side="left", padx=4)

        # Languages Row
        r_lang = tk.Frame(content, bg=t["bg_panel"])
        r_lang.pack(fill="x", pady=4)
        tk.Label(r_lang, text="Languages:", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=fg_panel, width=18, anchor="w").pack(side="left")
        tk.Label(r_lang, text="From:", bg=t["bg_panel"], fg=t["fg_muted"]).pack(side="left")
        self.var_src = tk.StringVar(master=self, value=self.app.mtl_config.src_lang)
        ent_src = tk.Entry(r_lang, textvariable=self.var_src, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid", width=6)
        ent_src.pack(side="left", padx=(2, 10))
        tk.Label(r_lang, text="To:", bg=t["bg_panel"], fg=t["fg_muted"]).pack(side="left")
        self.var_tgt = tk.StringVar(master=self, value=self.app.mtl_config.tgt_lang)
        ent_tgt = tk.Entry(r_lang, textvariable=self.var_tgt, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid", width=6)
        ent_tgt.pack(side="left", padx=2)
        tk.Label(r_lang, text="(e.g. ja -> en)", font=("Segoe UI", 8), bg=t["bg_panel"], fg=t["fg_muted"]).pack(side="left", padx=8)

        ttk.Separator(content, orient="horizontal").pack(fill="x", pady=8)

        # DeepL Section
        sec_deepl = tk.LabelFrame(content, text="DeepL API Settings", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"], padx=10, pady=8)
        sec_deepl.pack(fill="x", pady=4)

        r_dp1 = tk.Frame(sec_deepl, bg=t["bg_panel"])
        r_dp1.pack(fill="x", pady=2)
        tk.Label(r_dp1, text="Auth Key:", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=16, anchor="w").pack(side="left")
        self.var_deepl_key = tk.StringVar(master=self, value=self.app.mtl_config.deepl_api_key)
        self.ent_deepl_key = tk.Entry(r_dp1, textvariable=self.var_deepl_key, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid", show="*")
        self.ent_deepl_key.pack(side="left", fill="x", expand=True, padx=(0, 4))
        self.var_show_key = tk.BooleanVar(master=self, value=False)
        def _toggle_key():
            self.ent_deepl_key.config(show="" if self.var_show_key.get() else "*")
        tk.Checkbutton(r_dp1, text="Show", variable=self.var_show_key, command=_toggle_key, bg=t["bg_panel"], fg=fg_panel, selectcolor=t["bg_dark"]).pack(side="left")

        r_dp2 = tk.Frame(sec_deepl, bg=t["bg_panel"])
        r_dp2.pack(fill="x", pady=2)
        self.var_deepl_pro = tk.BooleanVar(master=self, value=self.app.mtl_config.deepl_use_pro)
        tk.Checkbutton(
            r_dp2,
            text="Use DeepL Pro subscription endpoint (api.deepl.com instead of api-free.deepl.com)",
            variable=self.var_deepl_pro,
            bg=t["bg_panel"],
            fg=fg_panel,
            selectcolor=t["bg_dark"],
        ).pack(side="left")

        # Local MT Section
        sec_local = tk.LabelFrame(content, text="Local MT / Sugoi / LibreTranslate", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"], padx=10, pady=8)
        sec_local.pack(fill="x", pady=4)

        r_loc = tk.Frame(sec_local, bg=t["bg_panel"])
        r_loc.pack(fill="x", pady=2)
        tk.Label(r_loc, text="Server URL:", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=16, anchor="w").pack(side="left")
        self.var_local_url = tk.StringVar(master=self, value=self.app.mtl_config.local_mtl_url)
        ent_loc = tk.Entry(r_loc, textvariable=self.var_local_url, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid")
        ent_loc.pack(side="left", fill="x", expand=True)
        tk.Label(sec_local, text="Default Sugoi Toolkit: http://127.0.0.1:14366  |  LibreTranslate: http://127.0.0.1:5000/translate", font=("Segoe UI", 8), bg=t["bg_panel"], fg=t["fg_muted"]).pack(anchor="w", pady=(2, 0))

        # LLM Section
        sec_llm = tk.LabelFrame(content, text="OpenAI / LLM Endpoint (Ollama, LM Studio, etc.)", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"], padx=10, pady=8)
        sec_llm.pack(fill="x", pady=4)

        r_llm1 = tk.Frame(sec_llm, bg=t["bg_panel"])
        r_llm1.pack(fill="x", pady=2)
        tk.Label(r_llm1, text="Base URL:", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=16, anchor="w").pack(side="left")
        self.var_llm_url = tk.StringVar(master=self, value=self.app.mtl_config.llm_base_url)
        ent_llm_url = tk.Entry(r_llm1, textvariable=self.var_llm_url, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid")
        ent_llm_url.pack(side="left", fill="x", expand=True)

        r_llm2 = tk.Frame(sec_llm, bg=t["bg_panel"])
        r_llm2.pack(fill="x", pady=2)
        tk.Label(r_llm2, text="Model Name:", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=16, anchor="w").pack(side="left")
        self.var_llm_model = tk.StringVar(master=self, value=self.app.mtl_config.llm_model)
        ent_llm_model = tk.Entry(r_llm2, textvariable=self.var_llm_model, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid", width=24)
        ent_llm_model.pack(side="left", padx=(0, 10))

        tk.Label(r_llm2, text="API Key (optional):", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel).pack(side="left")
        self.var_llm_key = tk.StringVar(master=self, value=self.app.mtl_config.llm_api_key)
        ent_llm_key = tk.Entry(r_llm2, textvariable=self.var_llm_key, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid", show="*")
        ent_llm_key.pack(side="left", fill="x", expand=True, padx=(4, 0))

        # Behavior & Cache Section
        sec_opt = tk.Frame(content, bg=t["bg_panel"])
        sec_opt.pack(fill="x", pady=6)

        self.var_protect = tk.BooleanVar(master=self, value=self.app.mtl_config.protect_tags)
        tk.Checkbutton(sec_opt, text="Shield NGUI tags, Ruby tags & {playername} during translation", variable=self.var_protect, bg=t["bg_panel"], fg=fg_panel, selectcolor=t["bg_dark"]).pack(anchor="w")

        self.var_xuat_cache = tk.BooleanVar(master=self, value=self.app.mtl_config.use_xuat_cache)
        tk.Checkbutton(sec_opt, text="Use loaded XUAT translation dictionary as instant offline lookup", variable=self.var_xuat_cache, bg=t["bg_panel"], fg=fg_panel, selectcolor=t["bg_dark"]).pack(anchor="w")

        r_to = tk.Frame(sec_opt, bg=t["bg_panel"])
        r_to.pack(fill="x", pady=2)
        tk.Label(r_to, text="Timeout (sec):", bg=t["bg_panel"], fg=fg_panel).pack(side="left")
        self.var_timeout = tk.DoubleVar(master=self, value=self.app.mtl_config.timeout_sec)
        sp_to = ttk.Spinbox(r_to, from_=3.0, to=60.0, increment=1.0, textvariable=self.var_timeout, width=6)
        sp_to.pack(side="left", padx=6)

        # Connection Test Box
        tst_box = tk.Frame(content, bg=t["bg_editor"], bd=1, relief="solid", padx=8, pady=6)
        tst_box.pack(fill="x", pady=6)

        self.lbl_tst_result = tk.Label(tst_box, text="Click 'Test Connection' to verify active engine.", font=("Segoe UI", 9), bg=t["bg_editor"], fg=t["fg_muted"], anchor="w")
        self.lbl_tst_result.pack(side="left", fill="x", expand=True)

        self.btn_tst = ttk.Button(tst_box, text="Test Connection", style="Small.TButton", command=self._on_test_connection)
        self.btn_tst.pack(side="right")

        # Bottom Buttons
        btn_bar = tk.Frame(self, bg=t["bg_panel"], padx=18, pady=12)
        btn_bar.pack(fill="x", side="bottom")

        self.protocol("WM_DELETE_WINDOW", self._cleanup_and_close)
        self.bind("<Escape>", lambda _e=None: self._cleanup_and_close())

        ttk.Button(btn_bar, text="Cancel", style="TButton", command=self._cleanup_and_close).pack(side="right", padx=4)
        ttk.Button(btn_bar, text="Save & Apply", style="Pink.TButton", command=self._on_save).pack(side="right", padx=4)

        ttk.Button(btn_bar, text="AI Prompt Settings...", style="Small.TButton", command=self._open_ai_prompt).pack(side="left")

    def _cleanup_and_close(self) -> None:
        """Idempotent cleanup: cancel poll, release grab, destroy (MAP-004)."""
        if getattr(self, "_closed", False):
            return
        self._closed = True
        if self._poll_job is not None:
            try:
                self.after_cancel(self._poll_job)
            except (tk.TclError, Exception):
                pass
            self._poll_job = None
        safe_grab_release(self)
        if self.winfo_exists():
            self.destroy()

    def _on_cancel(self) -> None:
        self._cleanup_and_close()

    def _open_ai_prompt(self):
        self.app.on_open_ai_prompt_settings()

    def _get_draft_config(self) -> MTLConfig:
        cfg = MTLConfig(
            active_engine=self.var_engine.get(),
            src_lang=self.var_src.get().strip() or "ja",
            tgt_lang=self.var_tgt.get().strip() or "en",
            deepl_api_key=self.var_deepl_key.get().strip(),
            deepl_use_pro=self.var_deepl_pro.get(),
            local_mtl_url=self.var_local_url.get().strip(),
            llm_base_url=self.var_llm_url.get().strip(),
            llm_api_key=self.var_llm_key.get().strip(),
            llm_model=self.var_llm_model.get().strip() or "qwen2.5:7b",
            llm_system_prompt=self.app.mtl_config.llm_system_prompt,
            protect_tags=self.var_protect.get(),
            use_xuat_cache=self.var_xuat_cache.get(),
            timeout_sec=float(self.var_timeout.get()),
            rate_limit_delay=self.app.mtl_config.rate_limit_delay,
            ai_prompt_include_header=self.app.mtl_config.ai_prompt_include_header,
            ai_prompt_include_speaker=self.app.mtl_config.ai_prompt_include_speaker,
        )
        return cfg

    def _on_test_connection(self):
        cfg = self._get_draft_config()
        self.lbl_tst_result.config(text=f"Testing {cfg.active_engine}...", fg=self.app.theme["fg_text"])
        self.btn_tst.config(state="disabled")

        self._test_seq += 1
        seq = self._test_seq
        q = self.worker_queue

        def worker():
            try:
                engine = MTLEngine(cfg)
                ok, msg = engine.test_connection(cfg)
                q.put(("test_result", seq, ok, msg))
            except Exception as exc:
                q.put(("test_result", seq, False, f"Error: {exc}"))

        t = threading.Thread(target=worker, daemon=True)
        t.start()
        self._schedule_poll()

    def _schedule_poll(self):
        if self._poll_job:
            try:
                self.after_cancel(self._poll_job)
            except Exception:
                pass
            self._poll_job = None
        if self.winfo_exists():
            self._poll_job = self.after(50, self._poll_worker_queue)

    def _poll_worker_queue(self):
        self._poll_job = None
        if not self.winfo_exists():
            return

        try:
            while True:
                msg = self.worker_queue.get_nowait()
                if msg[0] == "test_result":
                    _, seq, ok, text = msg
                    if seq == self._test_seq and self.winfo_exists():
                        self.btn_tst.config(state="normal")
                        col = self.app.theme.get("accent_green", "#2e7d32") if ok else self.app.theme.get("accent_yellow", "#f57c00")
                        self.lbl_tst_result.config(text=text, fg=col)
        except queue.Empty:
            pass

        if self.winfo_exists() and str(self.btn_tst.cget("state")) == "disabled":
            self._schedule_poll()

    def _on_close(self, interactive: bool = True):
        self._cleanup_and_close()

    def _on_save(self):
        prev_engine = getattr(self.app.mtl_config, "active_engine", None)
        self.app.mtl_config = self._get_draft_config()
        if prev_engine != self.app.mtl_config.active_engine and hasattr(self.app, "_cancel_mtl_all_batch"):
            self.app._cancel_mtl_all_batch()
        if self.app.mtl_config.use_xuat_cache and getattr(self.app, "xuat_index", None) is None:
            if hasattr(self.app, "_refresh_xuat_index_async"):
                self.app._refresh_xuat_index_async()
        self.app._save_user_prefs()
        self.app.show_toast(f"✓ Saved MTL preferences ({self.app.mtl_config.active_engine})")
        self._cleanup_and_close()
        messagebox.showinfo(
            "Settings Saved",
            f"Machine Translation settings ({self.app.mtl_config.active_engine}) have been saved.",
            parent=self.app,
        )


class AIPromptSettingsDialog(tk.Toplevel):
    """Configuration dialog for AI Prompt Header, Instructions, and Script Exporter."""
