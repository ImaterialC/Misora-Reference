# misora.py PART 34/46 | ORIG L17393-L17908/24390 | SHA:0c6620dfbde8
# SYMS: L17393:MisoraApp.on_launch_datamine, L17463:MisoraApp.on_select_datamine_exe, L17479:MisoraApp.on_open_datamine_folder, L17488:MisoraApp.on_open_backups_folder, L17492:MisoraApp.on_open_project_folder, L17505:MisoraApp.on_open_bepinex_folder, L17509:MisoraApp.on_open_program_folder, L17512:MisoraApp.on_open_xuat_text_folder, L17542:MisoraApp.on_open_redirected_resources_folder, L17564:MisoraApp.on_open_selected_search_folder, L17571:MisoraApp.on_open_paths_dialog, L17778:MisoraApp._toggle_side_drawer_pin, L17788:MisoraApp.on_open_mtl_settings, L17792:MisoraApp.on_open_ai_prompt_settings, L17796:MisoraApp.on_open_translator_assistant, L17817:MisoraApp._build_mtl_tab

    def on_launch_datamine(self) -> None:
        """Launch the external Datamine executable or Python script with confirmation."""
        if not self.datamine_exe or not Path(self.datamine_exe).exists():
            ans = messagebox.askyesno("Datamine Tool Not Set", "No datamine executable has been configured yet.\nWould you like to select one now?")
            if ans:
                self.on_select_datamine_exe()
            return

        exe_path = Path(self.datamine_exe)
        if not self._datamine_confirm_skip:
            dlg = tk.Toplevel(self)
            dlg.title("Confirm Datamine Launch")
            dlg.geometry("440x180")
            dlg.transient(self)
            dlg.grab_set()
            dlg.resizable(False, False)
            t = self.theme
            dlg.configure(bg=t["bg_panel"])

            confirmed = [False]
            skip_var = tk.BooleanVar(master=dlg, value=False)

            msg = f"Launch external datamine tool?\n\nProgram: {exe_path.name}\nPath: {exe_path}"
            tk.Label(dlg, text=msg, bg=t["bg_panel"], fg=best_contrast_fg(t["bg_panel"]), justify="left", wraplength=400).pack(padx=16, pady=(16, 8), fill="x")

            cb = tk.Checkbutton(dlg, text="Don't ask again this session", variable=skip_var, bg=t["bg_panel"], fg=best_contrast_fg(t["bg_panel"]), selectcolor=t["bg_dark"])
            cb.pack(padx=16, pady=4, anchor="w")

            btn_frame = tk.Frame(dlg, bg=t["bg_panel"])
            btn_frame.pack(fill="x", padx=16, pady=(8, 12), side="bottom")

            def _cancel(_e: Optional[tk.Event] = None) -> None:
                safe_grab_release(dlg)
                if dlg.winfo_exists():
                    dlg.destroy()

            def _ok() -> None:
                confirmed[0] = True
                if skip_var.get():
                    self._datamine_confirm_skip = True
                safe_grab_release(dlg)
                if dlg.winfo_exists():
                    dlg.destroy()

            dlg.protocol("WM_DELETE_WINDOW", _cancel)
            dlg.bind("<Escape>", _cancel)

            btn_cancel = ttk.Button(btn_frame, text="Cancel", style="TButton", command=_cancel)
            btn_cancel.pack(side="right", padx=4)
            btn_ok = ttk.Button(btn_frame, text="Launch Tool", style="Pink.TButton", command=_ok)
            btn_ok.pack(side="right", padx=4)
            btn_cancel.focus_set()

            self.wait_window(dlg)
            if not confirmed[0]:
                return

        try:
            cwd = str(exe_path.parent)
            if exe_path.suffix.lower() == ".py":
                cmd = [sys.executable, str(exe_path)]
            else:
                cmd = [str(exe_path)]
            subprocess.Popen(cmd, cwd=cwd, shell=False)
            self.logger.info("External Tools", f"Launched datamine tool: {exe_path}")
            self.lbl_status.config(text=f"Launched datamine tool: {exe_path.name}")
        except Exception as exc:
            self.logger.exception("Failed to launch datamine tool:", exc)
            messagebox.showerror("Datamine Launch Failed", f"Could not launch {exe_path.name}:\n{exc}")

    def on_select_datamine_exe(self) -> None:
        f = filedialog.askopenfilename(
            title="Select Datamine Executable or Script",
            filetypes=[
                ("Executables & Scripts", "*.exe;*.py;*.bat;*.cmd"),
                ("Applications", "*.exe"),
                ("Python Scripts", "*.py"),
                ("All Files", "*.*")
            ]
        )
        if f:
            self.datamine_exe = Path(f)
            self._save_user_prefs(silent=True)
            self.lbl_status.config(text=f"Datamine tool set to: {self.datamine_exe.name}")
            self.logger.info("External Tools", f"Configured datamine executable: {self.datamine_exe}")

    def on_open_datamine_folder(self) -> None:
        if self.datamine_exe and Path(self.datamine_exe).exists():
            subprocess.Popen(["explorer.exe", str(Path(self.datamine_exe).parent)])
        else:
            messagebox.showinfo("Datamine Folder", "No datamine executable is currently configured.")

    # -------------------------------------------------------------------------
    # Folders & Files Configuration Dialog (#4B)
    # -------------------------------------------------------------------------
    def on_open_backups_folder(self) -> None:
        bak_dir = self._get_backup_dir()
        subprocess.Popen(["explorer.exe", str(bak_dir)])

    def on_open_project_folder(self) -> None:
        """Open the Project Root / Mod Translation directory in Windows Explorer."""
        p = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if not p or not Path(p).exists():
            if getattr(self, "xuat_search_roots", None) and self.xuat_search_roots:
                p = self.xuat_search_roots[0]
        if p and Path(p).exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            ans = messagebox.askyesno("Project Folder", "Project / Mod translation folder is not set. Configure it now?")
            if ans:
                self.on_open_paths_dialog()

    def on_open_bepinex_folder(self) -> None:
        """Backward-compatible alias for on_open_project_folder."""
        self.on_open_project_folder()

    def on_open_program_folder(self) -> None:
        subprocess.Popen(["explorer.exe", str(SCRIPT_DIR)])

    def on_open_xuat_text_folder(self) -> None:
        """Open the Text translation directory in Windows Explorer (supports XUAT, MelonLoader, BepInEx)."""
        p: Optional[Path] = None
        proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if proj:
            proj_path = Path(proj)
            candidates = [
                proj_path / "Text",
                proj_path if proj_path.name.lower() == "text" else None,
                proj_path / "Translation" / "en" / "Text",
                proj_path / "UserData" / "Text",
            ]
            for cand in candidates:
                if cand and cand.is_dir():
                    p = cand
                    break
        if not p and getattr(self, "xuat_search_roots", None):
            for r in self.xuat_search_roots:
                if r.is_dir():
                    if r.name.lower() == "text":
                        p = r
                        break
                    if (r / "Text").is_dir():
                        p = r / "Text"
                        break
        if p and p.exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            messagebox.showinfo("Text Translation Folder", "Text translation folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_redirected_resources_folder(self) -> None:
        """Open the RedirectedResources directory in Windows Explorer (supports BepInEx, MelonLoader, custom)."""
        p: Optional[Path] = None
        proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
        if proj:
            proj_path = Path(proj)
            candidates = [
                proj_path / "RedirectedResources",
                proj_path.parent / "RedirectedResources",
                proj_path / "Translation" / "en" / "RedirectedResources",
                proj_path / "UserData" / "RedirectedResources",
                proj_path / "Mods" / "RedirectedResources",
            ]
            for cand in candidates:
                if cand.is_dir():
                    p = cand
                    break
        if p and p.exists():
            subprocess.Popen(["explorer.exe", str(p)])
        else:
            messagebox.showinfo("Redirected Resources Folder", "RedirectedResources folder could not be found. Configure the Project / Mod Folder in 'Configure Paths & Backups...'.")

    def on_open_selected_search_folder(self) -> None:
        """Open the currently selected search folder in Windows Explorer."""
        if getattr(self, "selected_search_folder", None) and Path(self.selected_search_folder).is_dir():
            subprocess.Popen(["explorer.exe", str(self.selected_search_folder)])
        else:
            messagebox.showinfo("Search Folder", "No search folder is currently set. Choose one using the [...] button in the search bar or drag & drop a folder.")

    def on_open_paths_dialog(self) -> None:
        """Dialog to configure Backup Folder, Project/Mod Folder, Datamine Tool, External Editors, Config, and Debug Log."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Configure Paths, Backups & Folders")
        dlg.geometry("660x540")
        dlg.minsize(600, 480)
        dlg.transient(self)
        dlg.grab_set()
        dlg.configure(bg=t["bg_panel"])

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        # 1. Pack bottom button bar FIRST so it stays anchored and visible
        btn_bar = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=12)
        btn_bar.pack(side="bottom", fill="x")

        # 2. Main content frame
        content = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=12)
        content.pack(side="top", fill="both", expand=True)

        def make_row(parent, label_text: str, browse_cmd=None, open_cmd=None, browse_text="Browse..."):
            r = tk.Frame(parent, bg=t["bg_panel"])
            r.pack(fill="x", pady=4)
            lbl = tk.Label(r, text=label_text, font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"], width=24, anchor="w")
            lbl.pack(side="left")
            if browse_cmd:
                btn_b = ttk.Button(r, text=browse_text, style="Small.TButton", command=browse_cmd)
                btn_b.pack(side="right", padx=(4, 0))
            if open_cmd:
                btn_o = ttk.Button(r, text="Open", style="Small.TButton", command=open_cmd)
                btn_o.pack(side="right", padx=(4, 0))
            ent = tk.Entry(r, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid")
            ent.pack(side="left", fill="x", expand=True, padx=4)
            return r, ent

        # 1. Backup Folder
        def _browse_bak():
            d = filedialog.askdirectory(title="Select Backup Folder")
            if d:
                ent_backup.delete(0, tk.END)
                ent_backup.insert(0, d)
                var_use_default_bak.set(False)

        def _open_bak_folder():
            b = ent_backup.get().strip() or str(SCRIPT_DIR / "backups")
            p = Path(b)
            p.mkdir(parents=True, exist_ok=True)
            subprocess.Popen(["explorer.exe", str(p)])

        r1, ent_backup = make_row(content, "Backup Folder:", browse_cmd=_browse_bak, open_cmd=_open_bak_folder)
        cur_bak = str(self.backup_folder) if self.backup_folder else str(SCRIPT_DIR / "backups")
        ent_backup.insert(0, cur_bak)
        var_use_default_bak = tk.BooleanVar(master=dlg, value=(self.backup_folder is None))

        cb_bak = tk.Checkbutton(
            content,
            text="Use default backups folder (SCRIPT_DIR/backups)",
            variable=var_use_default_bak,
            bg=t["bg_panel"],
            fg=fg_panel,
            selectcolor=t["bg_dark"],
            activebackground=t["bg_panel"],
            activeforeground=fg_panel,
        )
        cb_bak.pack(anchor="w", padx=(170, 0), pady=(0, 6))

        # 2. Project / Mod Root Folder (BepInEx, MelonLoader, XUAT, custom)
        def _browse_project():
            init_d = ent_project.get().strip() or self._get_project_display_path()
            d = filedialog.askdirectory(initialdir=init_d, title="Select Project Root / Mod Folder (BepInEx, MelonLoader, etc.)")
            if d:
                ent_project.delete(0, tk.END)
                ent_project.insert(0, d)

        def _open_project_folder_ui():
            b = ent_project.get().strip() or self._get_project_display_path()
            if b and Path(b).exists():
                subprocess.Popen(["explorer.exe", str(b)])
            else:
                messagebox.showinfo("Project Folder", "Folder does not exist.")

        r2, ent_project = make_row(content, "Project / Mod Folder:", browse_cmd=_browse_project, open_cmd=_open_project_folder_ui)
        cur_proj = str(self.project_folder) if getattr(self, "project_folder", None) else self._get_project_display_path()
        ent_project.insert(0, cur_proj)

        lbl_proj_hint = tk.Label(
            content,
            text="Root directory for translation/mod project (BepInEx, MelonLoader, XUAT, etc.)",
            font=("Segoe UI", 8),
            bg=t["bg_panel"],
            fg=t["fg_muted"]
        )
        lbl_proj_hint.pack(anchor="w", padx=(170, 0), pady=(0, 6))

        # 3. Universal Datamine Tool
        def _browse_datamine():
            f = filedialog.askopenfilename(
                title="Select Datamine Tool",
                filetypes=[("Executables & Scripts", "*.exe;*.py;*.bat;*.cmd"), ("All Files", "*.*")]
            )
            if f:
                ent_datamine.delete(0, tk.END)
                ent_datamine.insert(0, f)

        r3, ent_datamine = make_row(content, "Datamine Tool:", browse_cmd=_browse_datamine)
        if self.datamine_exe:
            ent_datamine.insert(0, str(self.datamine_exe))

        # 4. Notepad++ Path
        def _browse_npp():
            f = filedialog.askopenfilename(
                title="Select Notepad++ Executable",
                filetypes=[("Executables", "*.exe"), ("All Files", "*.*")]
            )
            if f:
                ent_npp.delete(0, tk.END)
                ent_npp.insert(0, f)

        r4, ent_npp = make_row(content, "Notepad++ Executable:", browse_cmd=_browse_npp)
        if self.notepadpp_path:
            ent_npp.insert(0, str(self.notepadpp_path))

        # 5. External Text Editor
        def _browse_editor():
            f = filedialog.askopenfilename(
                title="Select External Text Editor",
                filetypes=[("Executables & Scripts", "*.exe;*.bat;*.cmd"), ("All Files", "*.*")]
            )
            if f:
                ent_editor.delete(0, tk.END)
                ent_editor.insert(0, f)

        r5, ent_editor = make_row(content, "External Text Editor:", browse_cmd=_browse_editor)
        if self.external_editor_path:
            ent_editor.insert(0, str(self.external_editor_path))

        # Separator & File references
        ttk.Separator(content, orient="horizontal").pack(fill="x", pady=10)

        # 6. Config File
        r_cfg = tk.Frame(content, bg=t["bg_panel"])
        r_cfg.pack(fill="x", pady=2)
        tk.Label(r_cfg, text="Config File:", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["fg_muted"], width=24, anchor="w").pack(side="left")
        ttk.Button(r_cfg, text="Reveal", style="Small.TButton", command=lambda: subprocess.Popen(["explorer.exe", f"/select,{CONFIG_PATH}"])).pack(side="right", padx=(4, 0))
        tk.Label(r_cfg, text=str(CONFIG_PATH), font=("Consolas", 8), bg=t["bg_panel"], fg=fg_panel, anchor="w").pack(side="left", fill="x", expand=True)

        # 7. Debug Log
        r_log = tk.Frame(content, bg=t["bg_panel"])
        r_log.pack(fill="x", pady=2)
        tk.Label(r_log, text="Debug Log:", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["fg_muted"], width=24, anchor="w").pack(side="left")
        ttk.Button(r_log, text="Open", style="Small.TButton", command=self._on_open_debug_log_file).pack(side="right", padx=(4, 0))
        tk.Label(r_log, text=str(DEBUG_LOG_PATH), font=("Consolas", 8), bg=t["bg_panel"], fg=fg_panel, anchor="w").pack(side="left", fill="x", expand=True)

        # Buttons at bottom
        def _safe_close(_e: Optional[tk.Event] = None) -> None:
            safe_grab_release(dlg)
            if dlg.winfo_exists():
                dlg.destroy()

        def _save_and_close():
            if var_use_default_bak.get():
                self.backup_folder = None
            else:
                b_val = ent_backup.get().strip()
                self.backup_folder = Path(b_val) if b_val else None

            proj_val = ent_project.get().strip()
            if proj_val:
                p = Path(proj_val)
                self._set_project_folder(p)
                if self.scope_var.get() == "project":
                    self.folder_path_var.set(str(self.project_folder))
            else:
                self.project_folder = None
                self.bepinex_project_folder = None
                self.xuat_search_roots = []

            dm_val = ent_datamine.get().strip()
            self.datamine_exe = Path(dm_val) if dm_val else None

            npp_val = ent_npp.get().strip()
            self.notepadpp_path = Path(npp_val) if npp_val else None

            ed_val = ent_editor.get().strip()
            self.external_editor_path = Path(ed_val) if ed_val else None

            self._save_user_prefs()
            self.lbl_status.config(text="Updated paths and backup configuration.")
            self.show_toast("Paths and backup settings saved successfully!")
            _safe_close()
            messagebox.showinfo(
                "Settings Saved",
                "Paths, backups, and preferences have been saved successfully.",
                parent=self,
            )

        dlg.protocol("WM_DELETE_WINDOW", _safe_close)
        dlg.bind("<Escape>", _safe_close)

        ttk.Button(btn_bar, text="Cancel", style="TButton", command=_safe_close).pack(side="right", padx=4)
        ttk.Button(btn_bar, text="Save & Apply", style="Pink.TButton", command=_save_and_close).pack(side="right", padx=4)

    # -------------------------------------------------------------------------
    # Side Drawer Pinning (#6)
    # -------------------------------------------------------------------------
    def _toggle_side_drawer_pin(self) -> None:
        self._side_drawer_pinned = not getattr(self, "_side_drawer_pinned", False)
        pin_icon = "📌" if self._side_drawer_pinned else "📍"
        if hasattr(self, "btn_drawer_pin"):
            self.btn_drawer_pin.config(text=pin_icon)
        self.show_toast(f"Side drawer {'pinned' if self._side_drawer_pinned else 'unpinned'}")

    # -------------------------------------------------------------------------
    # Translator Suite Callbacks & Handlers (#4A, #16, #17)
    # -------------------------------------------------------------------------
    def on_open_mtl_settings(self) -> None:
        """Open the Machine Translation sources & configuration dialog."""
        MTLSettingsDialog(self)

    def on_open_ai_prompt_settings(self) -> None:
        """Open the AI / LLM translation prompt header and exporter dialog."""
        AIPromptSettingsDialog(self)

    def on_open_translator_assistant(self) -> None:
        """Toggle the docked right-side MTL Drawer tab (FEAT-12)."""
        self._toggle_side_drawer("mtl")

    # -------------------------------------------------------------------------
    # Docked Right-Side MTL Drawer — Dialogue Multi-Engine Stack (FEAT-12)
    # -------------------------------------------------------------------------
    _MTL_DRAWER_ENGINE_ORDER: Tuple[str, ...] = (
        "XUAT Cache",
        "Google",
        "DeepL",
        "Local / Sugoi",
        "LLM / OpenAI",
    )
    _MTL_DRAWER_PAID_ENGINES: Tuple[str, ...] = ("DeepL", "LLM / OpenAI")
    _MTL_DRAWER_CACHE_MAX: int = 256
    _MTL_GLOBE_URLS: Dict[str, str] = {
        "Google": "https://translate.google.com/",
        "DeepL": "https://www.deepl.com/translator",
    }

    def _build_mtl_tab(self, parent: tk.Frame) -> None:
        """Build the docked MTL Drawer tab (Dialogue 1-box multi-engine stack)."""
        t = self.theme

        # Top controls: Mode selector + Refresh All
        hdr = self._tag_role(tk.Frame(parent, bg=t["bg_panel"]), "panel")
        hdr.pack(fill="x", padx=6, pady=(2, 4))

        self.btn_mtl_mode_dialogue = ttk.Button(
            hdr,
            text="Dialogue",
            style="Pink.TButton",
            command=lambda: self._set_mtl_drawer_mode("dialogue"),
        )
        self.btn_mtl_mode_dialogue.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_mtl_mode_dialogue, "Dialogue (1-Box) multi-engine stack")

        self.btn_mtl_mode_all_script = ttk.Button(
            hdr,
            text="All Script",
            style="TButton",
            command=lambda: self._set_mtl_drawer_mode("all_script"),
        )
        self.btn_mtl_mode_all_script.pack(side="left", padx=(0, 4))
        create_tooltip(self.btn_mtl_mode_all_script, "All Script batch MTL (2-widget list + scratchpad)")

        self.ico_refresh = self.get_icon("refresh", (14, 14))
        self.btn_mtl_refresh_all = ttk.Button(
            hdr,
            text="Refresh All" if self.ico_refresh else "↻ Refresh All",
            image=self.ico_refresh,
            compound="left" if self.ico_refresh else "none",
            style="Pink.TButton",
            command=self._on_mtl_drawer_refresh_all,
        )
        self.btn_mtl_refresh_all.pack(side="right")
        create_tooltip(self.btn_mtl_refresh_all, "Refresh all enabled engines for current box")

        # Active box context bar
        ctx_bar = self._tag_role(tk.Frame(parent, bg=t["bg_panel"]), "panel")
        ctx_bar.pack(fill="x", padx=6, pady=(0, 4))
        self._mtl_dialogue_ctx_bar = ctx_bar

        self.lbl_mtl_box_info = self._tag_role(
            tk.Label(ctx_bar, text="Box 0 / 0", bg=t["bg_panel"], fg=t["misora_pink"], anchor="w"),
            "label_accent",
        )
        self.lbl_mtl_box_info.pack(fill="x")

        self.lbl_mtl_source_preview = self._tag_role(
            tk.Label(
                ctx_bar,
                text="Open a story document to translate.",
                bg=t["bg_panel"],
                fg=t["fg_muted"],
                anchor="w",
                justify="left",
                wraplength=280,
            ),
            "label_muted",
        )
        self.lbl_mtl_source_preview.pack(fill="x", pady=(2, 0))

        # Scrollable vertical stack of enabled engine cards (engine toggles live in Translator > Enabled Engines)
        wrap = self._tag_role(tk.Frame(parent, bg=t["bg_editor"], bd=1, relief="solid"), "editor_box")
        wrap.pack(fill="both", expand=True, padx=4, pady=(0, 6))
        self._mtl_dialogue_wrap = wrap

        self._mtl_drawer_canvas = self._tag_role(
            tk.Canvas(wrap, bg=t["bg_panel"], highlightthickness=0, bd=0),
            "panel",
        )
        vscroll = tk.Scrollbar(wrap, orient="vertical", command=self._mtl_drawer_canvas.yview)
        vscroll.pack(side="right", fill="y")
        self._mtl_drawer_canvas.pack(side="left", fill="both", expand=True)
        self._mtl_drawer_canvas.configure(yscrollcommand=vscroll.set)

        self.mtl_cards_body = self._tag_role(tk.Frame(self._mtl_drawer_canvas, bg=t["bg_panel"]), "panel")
        win_id = self._mtl_drawer_canvas.create_window((0, 0), window=self.mtl_cards_body, anchor="nw")

        self.mtl_cards_body.bind(
            "<Configure>",
            lambda _e: self._mtl_drawer_canvas.configure(scrollregion=self._mtl_drawer_canvas.bbox("all")),
        )
        self._mtl_drawer_canvas.bind(
            "<Configure>",
            lambda e: self._mtl_drawer_canvas.itemconfigure(win_id, width=max(220, e.width)),
        )

        self._build_mtl_all_script_pane(parent)
        self._rebuild_mtl_drawer_cards()

