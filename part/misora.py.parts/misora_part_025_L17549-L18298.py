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

    def _build_mtl_all_script_pane(self, parent: tk.Frame) -> None:
        """Build the All Script MTL mode pane: 1 single-engine selector + exact 2 tk.Text widgets (FEAT-13, NO-03)."""
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        pane = self._tag_role(tk.Frame(parent, bg=t["bg_panel"]), "panel")
        self.mtl_all_script_frame = pane

        # Top single-engine selector
        top_bar = self._tag_role(tk.Frame(pane, bg=t["bg_panel"]), "panel")
        top_bar.pack(fill="x", padx=2, pady=(0, 4))

        self._tag_role(
            tk.Label(top_bar, text="Engine:", bg=t["bg_panel"], fg=t["fg_muted"], anchor="w"),
            "label_muted",
        ).pack(side="left", padx=(0, 4))

        default_eng = getattr(self.mtl_config, "active_engine", "Google") or "Google"
        if default_eng not in self._MTL_DRAWER_ENGINE_ORDER:
            default_eng = "Google"
        self.var_mtl_all_engine = tk.StringVar(master=self, value=default_eng)
        self.cmb_mtl_all_engine = ttk.Combobox(
            top_bar,
            textvariable=self.var_mtl_all_engine,
            values=list(self._MTL_DRAWER_ENGINE_ORDER),
            state="readonly",
            width=16,
        )
        self.cmb_mtl_all_engine.pack(side="left", fill="x", expand=True)
        self.cmb_mtl_all_engine.bind("<<ComboboxSelected>>", self._on_mtl_all_engine_changed)
        create_tooltip(self.cmb_mtl_all_engine, "Select single MTL engine for All Script batch mode")

        # Action bar: Refresh Selected, Apply Selected, Translate All, Apply All
        act_bar = self._tag_role(tk.Frame(pane, bg=t["bg_panel"]), "panel")
        act_bar.pack(fill="x", padx=2, pady=(0, 4))

        self.btn_mtl_all_refresh_sel = ttk.Button(
            act_bar,
            text="Refresh Selected" if getattr(self, "ico_refresh", None) else "↻ Refresh Selected",
            image=getattr(self, "ico_refresh", None),
            compound="left" if getattr(self, "ico_refresh", None) else "none",
            style="Small.TButton",
            command=self._on_mtl_all_script_refresh_selected,
        )
        self.btn_mtl_all_refresh_sel.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_mtl_all_refresh_sel, "Refresh selected box (bypass session cache)")

        self.btn_mtl_all_apply_sel = ttk.Button(
            act_bar,
            text="← Apply Selected",
            style="TButton",
            command=self._on_mtl_all_script_apply_selected,
        )
        self.btn_mtl_all_apply_sel.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_mtl_all_apply_sel, "Apply scratchpad to selected box (enforces lock)")

        act_bar2 = self._tag_role(tk.Frame(pane, bg=t["bg_panel"]), "panel")
        act_bar2.pack(fill="x", padx=2, pady=(0, 4))

        self.btn_mtl_all_translate = ttk.Button(
            act_bar2,
            text="Translate All",
            style="Pink.TButton",
            command=self._on_mtl_all_script_translate_all,
        )
        self.btn_mtl_all_translate.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_mtl_all_translate, "Batch-translate all unlocked boxes (uses session cache)")

        self.btn_mtl_all_apply_all = ttk.Button(
            act_bar2,
            text="Apply All",
            style="Pink.TButton",
            command=self._on_mtl_all_script_apply_all,
        )
        self.btn_mtl_all_apply_all.pack(side="left")
        create_tooltip(self.btn_mtl_all_apply_all, "Apply all ready translations to unlocked boxes in one Undo batch")

        # Widget 1: ONE read-only multi-line tk.Text list of clickable per-box tagged blocks
        list_wrap = self._tag_role(tk.Frame(pane, bg=t["bg_editor"], bd=1, relief="solid"), "editor_box")
        list_wrap.pack(fill="both", expand=True, padx=2, pady=(0, 4))

        self.txt_mtl_all_list = self._tag_role(
            tk.Text(
                list_wrap,
                wrap="word",
                state="disabled",
                font=("Segoe UI", 9),
                bg=t["bg_editor"],
                fg=editor_fg,
                bd=0,
                padx=6,
                pady=4,
                cursor="hand2",
            ),
            "entry_editor",
        )
        list_scroll = tk.Scrollbar(list_wrap, orient="vertical", command=self.txt_mtl_all_list.yview)
        list_scroll.pack(side="right", fill="y")
        self.txt_mtl_all_list.pack(side="left", fill="both", expand=True)
        self.txt_mtl_all_list.configure(yscrollcommand=list_scroll.set)
        self.txt_mtl_all_list.bind("<Button-1>", self._on_mtl_all_list_click)

        # Widget 2: ONE shared bottom editable tk.Text scratchpad synced to clicked box
        self.lbl_mtl_all_scratch_hdr = self._tag_role(
            tk.Label(pane, text="Scratchpad (No box selected)", bg=t["bg_panel"], fg=t["misora_pink"], anchor="w"),
            "label_accent",
        )
        self.lbl_mtl_all_scratch_hdr.pack(fill="x", padx=2, pady=(0, 2))

        self.txt_mtl_all_scratchpad = self._tag_role(
            tk.Text(
                pane,
                wrap="word",
                height=4,
                undo=True,
                font=("Segoe UI", 9),
                bg=t["bg_editor"],
                fg=editor_fg,
                insertbackground=t["misora_pink"],
                bd=1,
                relief="solid",
                padx=5,
                pady=4,
            ),
            "entry_editor",
        )
        self.txt_mtl_all_scratchpad.pack(fill="x", padx=2, pady=(0, 2))

        def _local_all_undo(_event=None):
            try:
                self.txt_mtl_all_scratchpad.edit_undo()
            except tk.TclError:
                pass
            return "break"

        def _local_all_redo(_event=None):
            try:
                self.txt_mtl_all_scratchpad.edit_redo()
            except tk.TclError:
                pass
            return "break"

        self.txt_mtl_all_scratchpad.bind("<Control-z>", _local_all_undo)
        self.txt_mtl_all_scratchpad.bind("<Control-Z>", _local_all_undo)
        self.txt_mtl_all_scratchpad.bind("<Control-y>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Y>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Shift-z>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Shift-Z>", _local_all_redo)

        self._apply_mtl_all_script_theme_tags()

    def _apply_mtl_all_script_theme_tags(self) -> None:
        """Configure the 5 static theme-aware status tags and block tags on All Script widgets."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.txt_mtl_all_list.configure(bg=t["bg_editor"], fg=editor_fg)
        self.txt_mtl_all_list.tag_configure("mtl_status_ready", foreground=t.get("accent_green", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_translating", foreground=t.get("accent_blue", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_error", foreground=t.get("accent_red", t["accent_yellow"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_locked", foreground=t["fg_muted"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_empty", foreground=t["fg_muted"], font=("Segoe UI", 9))

        self.txt_mtl_all_list.tag_configure("mtl_block_header", foreground=t["misora_pink"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_block_src", foreground=t["fg_muted"], font=("Segoe UI", 8))
        self.txt_mtl_all_list.tag_configure("mtl_block_tr", foreground=editor_fg, font=("Segoe UI", 9))
        self.txt_mtl_all_list.tag_configure("mtl_block_selected", background=t["highlight_bg"], foreground=hl_fg)

        if hasattr(self, "txt_mtl_all_scratchpad") and self.txt_mtl_all_scratchpad.winfo_exists():
            self.txt_mtl_all_scratchpad.configure(bg=t["bg_editor"], fg=editor_fg, insertbackground=t["misora_pink"])

    def _set_mtl_drawer_mode(self, mode: str) -> None:
        if mode == "all_script":
            self._mtl_drawer_mode = "all_script"
            if hasattr(self, "btn_mtl_mode_dialogue"):
                self.btn_mtl_mode_dialogue.configure(style="TButton")
            if hasattr(self, "btn_mtl_mode_all_script"):
                self.btn_mtl_mode_all_script.configure(style="Pink.TButton")
            if hasattr(self, "btn_mtl_refresh_all") and self._is_widget_packed(self.btn_mtl_refresh_all):
                self.btn_mtl_refresh_all.pack_forget()
            for w_name in ("_mtl_dialogue_ctx_bar", "_mtl_dialogue_wrap"):
                w = getattr(self, w_name, None)
                if w is not None and w.winfo_exists() and self._is_widget_packed(w):
                    w.pack_forget()
            body = getattr(self, "mtl_cards_body", None)
            if body is not None and body.winfo_exists():
                for child in list(body.winfo_children()):
                    child.destroy()
            if hasattr(self, "_mtl_drawer_cards") and isinstance(self._mtl_drawer_cards, dict):
                self._mtl_drawer_cards.clear()
            if hasattr(self, "mtl_all_script_frame") and self.mtl_all_script_frame.winfo_exists():
                if not self._is_widget_packed(self.mtl_all_script_frame):
                    self.mtl_all_script_frame.pack(fill="both", expand=True, padx=4, pady=(0, 6))
            self._refresh_mtl_drawer_box()
            return

        self._flush_mtl_all_scratchpad()
        if hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()
        self._mtl_drawer_mode = "dialogue"
        if hasattr(self, "btn_mtl_mode_dialogue"):
            self.btn_mtl_mode_dialogue.configure(style="Pink.TButton")
        if hasattr(self, "btn_mtl_mode_all_script"):
            self.btn_mtl_mode_all_script.configure(style="TButton")
        if hasattr(self, "mtl_all_script_frame") and self.mtl_all_script_frame.winfo_exists():
            if self._is_widget_packed(self.mtl_all_script_frame):
                self.mtl_all_script_frame.pack_forget()
        if hasattr(self, "btn_mtl_refresh_all") and not self._is_widget_packed(self.btn_mtl_refresh_all):
            self.btn_mtl_refresh_all.pack(side="right")
        if hasattr(self, "_mtl_dialogue_ctx_bar") and not self._is_widget_packed(self._mtl_dialogue_ctx_bar):
            self._mtl_dialogue_ctx_bar.pack(fill="x", padx=6, pady=(0, 4))
        if hasattr(self, "_mtl_dialogue_wrap") and not self._is_widget_packed(self._mtl_dialogue_wrap):
            self._mtl_dialogue_wrap.pack(fill="both", expand=True, padx=4, pady=(0, 6))
        self._rebuild_mtl_drawer_cards()

    def _set_mtl_drawer_engine_enabled(self, engine_name: str, enabled: bool) -> None:
        if engine_name not in self._MTL_DRAWER_ENGINE_ORDER:
            return
        self._mtl_drawer_enabled_engines[engine_name] = bool(enabled)
        if engine_name in self._mtl_drawer_engine_vars:
            self._mtl_drawer_engine_vars[engine_name].set(bool(enabled))
        self._rebuild_mtl_drawer_cards()
        self._save_user_prefs(silent=True)

    def _on_mtl_drawer_engine_toggled(self, engine_name: str) -> None:
        var = self._mtl_drawer_engine_vars.get(engine_name)
        if var is not None:
            self._mtl_drawer_enabled_engines[engine_name] = bool(var.get())
        self._rebuild_mtl_drawer_cards()
        self._save_user_prefs(silent=True)

    def _rebuild_mtl_drawer_cards(self) -> None:
        """Rebuild vertical card stack strictly for currently enabled engines."""
        body = getattr(self, "mtl_cards_body", None)
        if body is None or not body.winfo_exists():
            return
        for child in list(body.winfo_children()):
            child.destroy()
        self._mtl_drawer_cards.clear()

        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        enabled_engines = [e for e in self._MTL_DRAWER_ENGINE_ORDER if self._mtl_drawer_enabled_engines.get(e, False)]

        if not enabled_engines:
            self._tag_role(
                tk.Label(
                    body,
                    text="No engines enabled. Enable engines in Translator > Enabled Engines.",
                    bg=t["bg_panel"],
                    fg=t["fg_muted"],
                    wraplength=260,
                    justify="left",
                ),
                "label_muted",
            ).pack(fill="x", padx=8, pady=12)
            return

        for eng in enabled_engines:
            card = self._tag_role(
                tk.Frame(
                    body,
                    bg=t["bg_panel"],
                    bd=1,
                    relief="solid",
                    highlightbackground=t["border"],
                    highlightthickness=1,
                ),
                "panel_box",
            )
            card.pack(fill="x", padx=6, pady=4)

            card_hdr = self._tag_role(tk.Frame(card, bg=t["bg_panel"]), "panel")
            card_hdr.pack(fill="x", padx=6, pady=(4, 2))

            btn_apply = ttk.Button(
                card_hdr,
                text="←",
                style="Pink.TButton",
                width=3,
                command=lambda e=eng: self._on_mtl_drawer_apply_engine(e),
            )
            btn_apply.pack(side="left", padx=(0, 6))
            create_tooltip(btn_apply, f"Apply {eng} translation to active box (preserves whitespace)")

            lbl_engine = self._tag_role(
                tk.Label(card_hdr, text=eng, bg=t["bg_panel"], fg=t["misora_pink"], anchor="w"),
                "label_accent",
            )
            lbl_engine.pack(side="left")

            lbl_status = self._tag_role(
                tk.Label(card_hdr, text="Ready", bg=t["bg_panel"], fg=t["fg_muted"], anchor="w"),
                "label_muted",
            )
            lbl_status.pack(side="left", padx=(6, 4), fill="x", expand=True)

            ico_ref = getattr(self, "ico_refresh", None)
            btn_refresh = ttk.Button(
                card_hdr,
                text="↻",
                image=ico_ref,
                compound="none" if ico_ref else "left",
                style="Small.TButton",
                width=3,
                command=lambda e=eng: self._on_mtl_drawer_refresh_engine(e),
            )
            btn_refresh.pack(side="right", padx=(2, 0))
            create_tooltip(btn_refresh, f"Refresh {eng} (bypass session cache)")

            btn_globe = None
            if eng in self._MTL_GLOBE_URLS:
                btn_globe = ttk.Button(
                    card_hdr,
                    text="🌐",
                    style="Small.TButton",
                    width=3,
                    command=lambda e=eng: self._on_mtl_globe_open(e),
                )
                btn_globe.pack(side="right", padx=(2, 2))
                create_tooltip(btn_globe, f"Copy active box text & open {eng} web translator")

            scratch = self._tag_role(
                tk.Text(
                    card,
                    wrap="word",
                    height=3,
                    undo=True,
                    font=("Segoe UI", 9),
                    bg=t["bg_editor"],
                    fg=editor_fg,
                    insertbackground=t["misora_pink"],
                    bd=1,
                    relief="solid",
                    padx=5,
                    pady=4,
                ),
                "entry_editor",
            )
            scratch.pack(fill="x", padx=6, pady=(0, 6))

            # Isolate scratchpad from MisoraShortcuts and keep Ctrl+Z/Y strictly local
            def _local_undo(_event=None, w=scratch):
                try:
                    w.edit_undo()
                except tk.TclError:
                    pass
                return "break"

            def _local_redo(_event=None, w=scratch):
                try:
                    w.edit_redo()
                except tk.TclError:
                    pass
                return "break"

            scratch.bind("<Control-z>", _local_undo)
            scratch.bind("<Control-Z>", _local_undo)
            scratch.bind("<Control-y>", _local_redo)
            scratch.bind("<Control-Y>", _local_redo)
            scratch.bind("<Control-Shift-z>", _local_redo)
            scratch.bind("<Control-Shift-Z>", _local_redo)

            card_entry: Dict[str, Any] = {
                "frame": card,
                "lbl_engine": lbl_engine,
                "lbl_status": lbl_status,
                "btn_refresh": btn_refresh,
                "btn_apply": btn_apply,
                "scratchpad": scratch,
            }
            if btn_globe is not None:
                card_entry["btn_globe"] = btn_globe
            self._mtl_drawer_cards[eng] = card_entry

        self._mtl_drawer_active_context = None
        self._refresh_mtl_drawer_box()

    def _on_mtl_globe_open(self, engine_name: str) -> None:
        """Copy active dialogue box text to clipboard (omitted on Box 0) & open official web translator (Q-11)."""
        url = self._MTL_GLOBE_URLS.get(engine_name)
        if not url:
            return
        active = self._get_mtl_drawer_active_box()
        text = ""
        if active is not None:
            _, box = active
            text = box.clean_text or ""
        if text:
            if self.safe_clipboard_set(text) is False:
                self.show_toast(f"Clipboard busy — opened {engine_name}", is_error=True)
            else:
                self.show_toast(f"Copied active box text to clipboard — opened {engine_name}")
        else:
            self.show_toast(f"No active box text — opened {engine_name}")
        try:
            webbrowser.open(url, new=2)
        except Exception:
            self.show_toast(f"Failed to open {engine_name} web translator")

    def _get_mtl_drawer_active_box(self) -> Optional[Tuple[int, Box]]:
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes or getattr(self, "is_box0_active", False):
            return None
        b_idx = getattr(self, "current_box_idx", 0)
        if b_idx < 0 or b_idx >= len(doc.boxes):
            return None
        return b_idx, doc.boxes[b_idx]

