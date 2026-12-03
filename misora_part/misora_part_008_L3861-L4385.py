    def _build_search_bar(self) -> None:
        t = self.theme
        self.search_frame = self._tag_role(
            tk.Frame(self, bg=t["bg_panel"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "panel_box"
        )
        self.search_frame.pack(fill="x", padx=8, pady=(6, 4))
        # Start collapsed — Ctrl+F will show it; build it packed then immediately hide
        self.search_frame.pack_forget()
        self._search_bar_visible = False

        self.search_grid = self._tag_role(tk.Frame(self.search_frame, bg=t["bg_panel"]), "panel")
        self.search_grid.pack(fill="x", padx=8, pady=4)

        self.search_grid.columnconfigure(0, weight=0)
        self.search_grid.columnconfigure(1, weight=1)
        self.search_grid.columnconfigure(2, weight=0, uniform="search_btn")
        self.search_grid.columnconfigure(3, weight=0, uniform="search_btn")
        self.search_grid.columnconfigure(4, weight=0)
        self.search_grid.rowconfigure(0, uniform="search_row", pad=2)
        self.search_grid.rowconfigure(1, uniform="search_row", pad=2)

        # Row 0: Find
        self.lbl_find = self._tag_role(
            tk.Label(self.search_grid, text="Find:", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"], width=7, anchor="w"),
            "label_accent"
        )
        self.lbl_find.grid(row=0, column=0, padx=(0, 6), pady=2, sticky="w")

        self.search_var = tk.StringVar(master=self)
        self.search_entry = self._tag_role(
            tk.Entry(
                self.search_grid,
                textvariable=self.search_var,
                font=("Consolas", 10),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                insertbackground=t["misora_pink"],
                bd=1,
                relief="solid",
                highlightthickness=1,
                highlightcolor=t["misora_pink"]
            ),
            "entry_editor"
        )
        self.search_entry.grid(row=0, column=1, padx=(0, 8), pady=2, sticky="ew")
        self.search_entry.bind("<Return>", lambda e: self.on_start_search())
        self.search_entry.bind("<Escape>", lambda e: self._hide_search_bar())

        self.ico_find = self.get_icon("search", (14, 14))
        self.ico_cancel = self.get_icon("cancel", (14, 14))
        self.btn_find = ttk.Button(self.search_grid, text=" Find in Files", image=self.ico_find, compound="left", style="SearchPink.TButton", command=self.on_start_search, width=14)
        self.btn_find.grid(row=0, column=2, padx=4, pady=2, sticky="nsew")

        self.btn_cancel = ttk.Button(self.search_grid, text=" Cancel", image=self.ico_cancel, compound="left", style="Search.TButton", command=self.on_cancel_search, state="disabled", width=14)
        self.btn_cancel.grid(row=0, column=3, padx=4, pady=2, sticky="nsew")

        self.ico_close = self.get_icon("close", (12, 12))
        self.btn_close_search = ttk.Button(self.search_grid, text="✕", image=self.ico_close, style="Small.TButton", command=self._hide_search_bar, width=3)
        self.btn_close_search.grid(row=0, column=4, padx=(4, 0), pady=2, sticky="e")
        create_tooltip(self.btn_close_search, "Close Search Bar (Esc)")

        # Row 1: Replace (hidden initially until on_show_replace)
        self.lbl_replace = self._tag_role(
            tk.Label(self.search_grid, text="Replace:", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["accent_blue"], width=7, anchor="w"),
            "label_voice"
        )

        self.replace_var = tk.StringVar(master=self)
        self.replace_entry = self._tag_role(
            tk.Entry(
                self.search_grid,
                textvariable=self.replace_var,
                font=("Consolas", 10),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                insertbackground=t["misora_pink"],
                bd=1,
                relief="solid",
                highlightthickness=1,
                highlightcolor=t["accent_blue"]
            ),
            "entry_editor"
        )
        self.replace_entry.bind("<Escape>", lambda e: self._hide_search_bar())
        self.replace_entry.bind("<Return>", lambda e: self.on_replace_next())

        self.ico_replace = self.get_icon("replace", (14, 14))
        self.ico_replace_all = self.get_icon("replace_all", (14, 14))
        self.btn_replace = ttk.Button(self.search_grid, text=" Replace", image=self.ico_replace, compound="left", style="Search.TButton", command=self.on_replace_next, width=14)
        self.btn_replace_all = ttk.Button(self.search_grid, text=" Replace All", image=self.ico_replace_all, compound="left", style="Search.TButton", command=self.on_replace_all, width=14)
        create_tooltip(self.btn_replace, "Replace Next — Replace the current match in editor (Ctrl+H)")
        create_tooltip(self.btn_replace_all, "Replace All — Replace all matching occurrences across active scope")

        self.replace_spacer = self._tag_role(tk.Frame(self.search_grid, bg=t["bg_panel"], width=28, height=1), "panel")
        self.row_replace = _ReplaceRowProxy(self)
        self._replace_row_visible = False
        self._hide_replace_row()

        row2 = self._tag_role(tk.Frame(self.search_frame, bg=t["bg_panel"]), "panel")
        row2.pack(fill="x", padx=8, pady=(0, 4))

        self.var_case = tk.BooleanVar(master=self, value=False)
        self.var_regex = tk.BooleanVar(master=self, value=False)
        self.var_ignore_ws = tk.BooleanVar(master=self, value=True)
        self.var_inc_bundles = tk.BooleanVar(master=self, value=True)
        self.var_inc_text = tk.BooleanVar(master=self, value=True)

        self.cb_case = ttk.Checkbutton(row2, text="Match Case", variable=self.var_case, style="Panel.TCheckbutton")
        self.cb_case.pack(side="left", padx=4)
        create_tooltip(self.cb_case, "Match Case — Distinguish uppercase and lowercase letters")

        self.cb_rx = ttk.Checkbutton(row2, text="Regex", variable=self.var_regex, style="Panel.TCheckbutton")
        self.cb_rx.pack(side="left", padx=4)
        create_tooltip(self.cb_rx, "Regex — Interpret Find query as a Python regular expression")

        self.cb_ws = ttk.Checkbutton(row2, text="Ignore Whitespace & {playername}", variable=self.var_ignore_ws, style="Panel.TCheckbutton")
        self.cb_ws.pack(side="left", padx=4)
        create_tooltip(self.cb_ws, "Ignore Whitespace & {playername} — Match text regardless of linebreaks or {0}/{playername}")

        self._tag_role(tk.Label(row2, text="|", bg=t["bg_panel"], fg=t["border"]), "label_sep").pack(side="left", padx=6)

        self._tag_role(tk.Label(row2, text="Scope:", bg=t["bg_panel"], fg=t["fg_muted"]), "label_muted").pack(side="left", padx=(0, 4))
        self.scope_var = tk.StringVar(master=self, value="project")

        self.rb_proj = ttk.Radiobutton(row2, text="Project", variable=self.scope_var, value="project", style="Panel.TRadiobutton", command=self._sync_scope_widgets)
        self.rb_proj.pack(side="left", padx=2)
        create_tooltip(self.rb_proj, "Project Scope — Search across the configured project folder")

        self.rb_folder = ttk.Radiobutton(row2, text="Folder", variable=self.scope_var, value="folder", style="Panel.TRadiobutton", command=self._sync_scope_widgets)
        self.rb_folder.pack(side="left", padx=2)
        create_tooltip(self.rb_folder, "Folder Scope — Search inside the chosen folder path")

        self.rb_cur = ttk.Radiobutton(row2, text="Current File(s)", variable=self.scope_var, value="current", style="Panel.TRadiobutton", command=self._sync_scope_widgets)
        self.rb_cur.pack(side="left", padx=2)
        create_tooltip(self.rb_cur, "Current File(s) Scope — Search only across opened workspace files")

        self._tag_role(tk.Label(row2, text="|", bg=t["bg_panel"], fg=t["border"]), "label_sep").pack(side="left", padx=6)
        self.cb_bdl = ttk.Checkbutton(row2, text=".unity3d", variable=self.var_inc_bundles, style="Panel.TCheckbutton")
        self.cb_bdl.pack(side="left", padx=2)
        create_tooltip(self.cb_bdl, "Include Bundles — Include .unity3d story bundles in search")
        self.cb_txt = ttk.Checkbutton(row2, text=".txt", variable=self.var_inc_text, style="Panel.TCheckbutton")
        self.cb_txt.pack(side="left", padx=2)
        create_tooltip(self.cb_txt, "Include Text — Include .txt scripts in search")

        self._tag_role(tk.Label(row2, text="|", bg=t["bg_panel"], fg=t["border"]), "label_sep").pack(side="left", padx=6)

        # Browse [...] button on LEFT of entry
        self.btn_browse_search_folder = ttk.Button(row2, text="...", style="Small.TButton", command=self.on_browse_scope_path, width=3)
        self.btn_browse_search_folder.pack(side="left", padx=(0, 2))
        create_tooltip(self.btn_browse_search_folder, "Browse Search Folder — Choose folder path for Folder search scope")

        # Directory path entry on RIGHT of [...], expands to fill remaining space
        self.folder_path_var = tk.StringVar(master=self, value="")
        self.folder_path_var.trace_add("write", lambda *args: self._on_folder_path_var_trace())
        self.folder_path_entry = self._tag_role(
            tk.Entry(
                row2,
                textvariable=self.folder_path_var,
                font=("Segoe UI", 9),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                bd=1,
                relief="solid",
            ),
            "entry_editor"
        )
        self.folder_path_entry.pack(side="left", fill="x", expand=True, padx=(0, 2))
        self.folder_path_entry.bind("<Return>", lambda e: self.on_start_search())
        self.folder_path_entry.bind("<FocusOut>", lambda e: self._save_user_prefs(silent=True))

        # Initialize scope widgets with project path
        self._sync_scope_widgets()

    def _show_replace_row(self) -> None:
        """Show Replace row in search bar 5-column grid (BUG-38)."""
        if hasattr(self, "lbl_replace"):
            self.lbl_replace.grid(row=1, column=0, padx=(0, 6), pady=2, sticky="w")
            self.replace_entry.grid(row=1, column=1, padx=(0, 8), pady=2, sticky="ew")
            self.btn_replace.grid(row=1, column=2, padx=4, pady=2, sticky="nsew")
            self.btn_replace_all.grid(row=1, column=3, padx=4, pady=2, sticky="nsew")
            if hasattr(self, "replace_spacer"):
                self.replace_spacer.grid(row=1, column=4, padx=(4, 0), pady=2, sticky="e")
        self._replace_row_visible = True

    def _hide_replace_row(self) -> None:
        """Hide Replace row in search bar 5-column grid (BUG-38)."""
        if hasattr(self, "lbl_replace"):
            self.lbl_replace.grid_remove()
            self.replace_entry.grid_remove()
            self.btn_replace.grid_remove()
            self.btn_replace_all.grid_remove()
            if hasattr(self, "replace_spacer"):
                self.replace_spacer.grid_remove()
        self._replace_row_visible = False

    # -------------------------------------------------------------------------
    # Main Workspace (#4 Distinct Nav Buttons, #5/#6 Clean Header, #7 Inline Ribbon)
    # -------------------------------------------------------------------------
    def _build_main_panels(self) -> None:
        t = self.theme
        d_fam = self.prefs["dialogue_font_family"]
        d_sz = int(self.prefs["dialogue_font_size"])
        r_sz = int(self.prefs["raw_font_size"])
        u_sz = int(self.prefs["ui_font_size"])

        self.h_paned = self._tag_role(
            tk.PanedWindow(
                self,
                orient=tk.HORIZONTAL,
                bg=t["border"],
                sashwidth=6,
                sashrelief="flat",
                opaqueresize=False
            ),
            "sash"
        )
        self.h_paned.pack(fill="both", expand=True, padx=8, pady=4)

        # LEFT PANEL: Upgraded Dual-Tab Dock (Search Results & Opened Files Cache #3B)
        self.left_frame = self._tag_role(tk.Frame(self.h_paned, bg=t["bg_panel"]), "panel")
        self.h_paned.add(self.left_frame, minsize=160, width=self._left_dock_width, stretch="never")

        # Dock Tab Switcher Bar
        self.dock_tab_bar = self._tag_role(tk.Frame(self.left_frame, bg=t["bg_panel"]), "panel")
        self.dock_tab_bar.pack(fill="x", padx=4, pady=(4, 2))

        self.btn_tab_search = tk.Button(
            self.dock_tab_bar,
            text="Search Results",
            font=("Segoe UI", max(8, u_sz - 1), "bold"),
            relief="flat",
            bd=1,
            cursor="hand2",
            command=lambda: self._switch_dock_tab("search"),
        )
        self.btn_tab_search.pack(side="left", padx=(2, 2))
        self.btn_tab_search.bind("<Double-Button-1>", lambda _e: self.on_show_find())
        create_tooltip(self.btn_tab_search, "Search Results — Switch to project/bundle search hits (double-click to Find)")

        self.btn_tab_files = tk.Button(
            self.dock_tab_bar,
            text="Opened Files",
            font=("Segoe UI", max(8, u_sz - 1), "bold"),
            relief="flat",
            bd=1,
            cursor="hand2",
            command=lambda: self._switch_dock_tab("files"),
        )
        self.btn_tab_files.pack(side="left", padx=(2, 2))
        self.btn_tab_files.bind("<Double-Button-1>", lambda e: self.on_open_file())

        self.btn_dock_pin = ttk.Button(
            self.dock_tab_bar,
            text="◀",
            style="Small.TButton",
            command=self._toggle_dock_collapse,
            width=2,
        )
        self.btn_dock_pin.pack(side="right", padx=(2, 2))
        self._dock_pin_tooltip = create_tooltip(self.btn_dock_pin, "Hide Left Panel")

        # --- TAB 1: Search Results ---
        self.tab_search_frame = self._tag_role(tk.Frame(self.left_frame, bg=t["bg_panel"]), "panel")

        left_header = self._tag_role(tk.Frame(self.tab_search_frame, bg=t["bg_panel"]), "panel")
        left_header.pack(fill="x", padx=6, pady=(4, 4))
        self.lbl_results_title = self._tag_role(
            tk.Label(
                left_header,
                text="Search Results (0 matches)",
                font=("Segoe UI", u_sz, "bold"),
                bg=t["bg_panel"],
                fg=t["misora_pink"],
                anchor="w"
            ),
            "label_accent"
        )
        self.lbl_results_title.pack(side="left", fill="x", expand=True)

        self.btn_clear_res = ttk.Button(left_header, text="Clear", style="Small.TButton", command=self.on_clear_search)
        self.btn_clear_res.pack(side="right")
        create_tooltip(self.btn_clear_res, "Clear Search Results")

        self.tree_container = self._tag_role(tk.Frame(self.tab_search_frame, bg=t["bg_editor"], bd=1, relief="solid"), "editor_box")
        self.tree_container.pack(fill="both", expand=True, padx=4, pady=(0, 6))
        self.tree_container.pack_propagate(False)

        res_scroll_y = tk.Scrollbar(self.tree_container, orient="vertical")
        res_scroll_y.pack(side="right", fill="y")
        res_scroll_x = tk.Scrollbar(self.tree_container, orient="horizontal")
        res_scroll_x.pack(side="bottom", fill="x")

        self.txt_results = tk.Text(
            self.tree_container,
            wrap="none",
            font=("Segoe UI", u_sz),
            bg=t["bg_editor"],
            fg=t["fg_text"],
            insertwidth=0,
            cursor="arrow",
            padx=6,
            pady=4,
            bd=0,
            relief="flat",
            exportselection=False,
            state="disabled",
            yscrollcommand=res_scroll_y.set,
            xscrollcommand=res_scroll_x.set,
        )
        self.txt_results.pack(side="left", fill="both", expand=True)
        res_scroll_y.config(command=self.txt_results.yview)
        res_scroll_x.config(command=self.txt_results.xview)

        self.txt_results.tag_configure(
            "file_header",
            font=("Segoe UI", u_sz, "bold"),
            foreground=t["misora_pink"],
            spacing1=4,
            spacing3=2,
        )
        self.txt_results.tag_configure(
            "box_badge",
            font=("Consolas", max(8, u_sz - 1), "bold"),
            foreground=t["accent_blue"],
        )
        self.txt_results.tag_configure(
            "speaker_tag",
            font=("Segoe UI", u_sz, "bold"),
            foreground=t["fg_text"],
        )
        self.txt_results.tag_configure(
            "selected_row",
            background=t["highlight_bg"],
        )
        self.txt_results.tag_configure(
            "match_hl",
            background=t["misora_pink"],
            foreground=best_contrast_fg(t["misora_pink"]),
            font=("Segoe UI", u_sz, "bold"),
        )
        self.txt_results.tag_raise("match_hl")

        self.txt_results.bind("<Button-1>", self._on_results_click)
        self.txt_results.bind("<Button-3>", self._on_results_right_click)
        self.txt_results.bind("<Up>", lambda e: self._on_results_step(-1))
        self.txt_results.bind("<Down>", lambda e: self._on_results_step(1))

        # --- TAB 2: Opened Files Cache ---
        self.tab_files_frame = self._tag_role(tk.Frame(self.left_frame, bg=t["bg_panel"]), "panel")

        files_header = self._tag_role(tk.Frame(self.tab_files_frame, bg=t["bg_panel"]), "panel")
        files_header.pack(fill="x", padx=6, pady=(4, 4))
        self.lbl_files_title = self._tag_role(
            tk.Label(
                files_header,
                text="Opened Files (0)",
                font=("Segoe UI", u_sz, "bold"),
                bg=t["bg_panel"],
                fg=t["misora_pink"],
                anchor="w"
            ),
            "label_accent"
        )
        self.lbl_files_title.pack(side="left", fill="x", expand=True)

        self.ico_folder = self.get_icon("folder", (13, 13))
        self.btn_open_more = ttk.Button(files_header, text=" Open...", image=self.ico_folder, compound="left", style="Small.TButton", command=self.on_open_file)
        self.btn_open_more.pack(side="right")
        create_tooltip(self.btn_open_more, "Open More Files — Add story files or bundles to workspace (Ctrl+O)")

        self.files_container = self._tag_role(tk.Frame(self.tab_files_frame, bg=t["bg_editor"], bd=1, relief="solid"), "editor_box")
        self.files_container.pack(fill="both", expand=True, padx=4, pady=(0, 6))
        self.files_container.pack_propagate(False)

        files_scroll_y = tk.Scrollbar(self.files_container, orient="vertical")
        files_scroll_y.pack(side="right", fill="y")
        files_scroll_x = tk.Scrollbar(self.files_container, orient="horizontal")
        files_scroll_x.pack(side="bottom", fill="x")

        self.txt_opened_files = tk.Text(
            self.files_container,
            wrap="none",
            font=("Segoe UI", u_sz),
            bg=t["bg_editor"],
            fg=t["fg_text"],
            insertwidth=0,
            cursor="arrow",
            padx=6,
            pady=4,
            bd=0,
            relief="flat",
            exportselection=False,
            state="disabled",
            yscrollcommand=files_scroll_y.set,
            xscrollcommand=files_scroll_x.set,
        )
        self.txt_opened_files.pack(side="left", fill="both", expand=True)
        files_scroll_y.config(command=self.txt_opened_files.yview)
        files_scroll_x.config(command=self.txt_opened_files.xview)

        self.txt_opened_files.tag_configure("file_active", font=("Segoe UI", u_sz, "bold"), foreground=t["misora_pink"], background=t["highlight_bg"])
        self.txt_opened_files.tag_configure("file_dirty", font=("Segoe UI", u_sz, "bold"), foreground=t["accent_yellow"])
        self.txt_opened_files.tag_configure("file_normal", font=("Segoe UI", u_sz), foreground=t["fg_text"])
        self.txt_opened_files.tag_configure("file_dim", font=("Segoe UI", max(8, u_sz - 1)), foreground=t["fg_muted"])
        self.txt_opened_files.tag_configure("file_close", font=("Consolas", max(8, u_sz - 1), "bold"), foreground=t["misora_pink"])

        self.txt_opened_files.bind("<Button-1>", self._on_opened_files_click)
        self.txt_opened_files.bind("<Button-3>", self._on_opened_files_right_click)

        # Show initial dock tab
        self._switch_dock_tab(self._left_dock_tab)

        # CENTER PANEL: Dual-View Editor (Vertical Splitter)
        right_frame = self._tag_role(tk.Frame(self.h_paned, bg=t["bg_panel"]), "panel")
        self.right_frame = right_frame
        self.h_paned.add(right_frame, minsize=420, stretch="always")

        self.btn_reopen_left = ttk.Button(
            right_frame,
            text="▶",
            style="Small.TButton",
            width=2,
            command=self._toggle_dock_collapse,
        )
        create_tooltip(self.btn_reopen_left, "Show Left Panel")

        self.v_paned = self._tag_role(
            tk.PanedWindow(
                right_frame,
                orient=tk.VERTICAL,
                bg=t["border"],
                sashwidth=6,
                sashrelief="flat",
                opaqueresize=True
            ),
            "sash"
        )
        self.v_paned.pack(side="left", fill="both", expand=True)

        # TOP VIEW: Game Display View (Page-by-Page OR Continuous Dialog Stream)
        top_view = self._tag_role(tk.Frame(self.v_paned, bg=t["bg_panel"]), "panel")
        self.top_view = top_view
        self.v_paned.add(top_view, minsize=140, height=400, stretch="always")

        gd_header = self._tag_role(tk.Frame(top_view, bg=t["bg_panel"]), "panel")
        gd_header.pack(fill="x", padx=6, pady=(4, 2))

        # Row 1 Left: Borderless Lock immediately before 'Dialogue' (U22)
        self.btn_lock_box = tk.Button(
            gd_header,
            text="🔓",
            font=("Segoe UI", max(8, u_sz - 1)),
            bg=t["bg_panel"],
            fg=best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff"),
            activebackground=t["highlight_bg"],
            bd=0,
            relief="flat",
            highlightthickness=0,
            cursor="hand2",
            command=self.on_toggle_lock_current_box,
            padx=2,
            pady=0,
        )
        self.btn_lock_box.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_lock_box, "Translation Lock (Ctrl+L) — Protect box from batch/paste/replace")

        self.lbl_gd_title = self._tag_role(
            tk.Label(
                gd_header,
                text="Dialogue",
                font=("Segoe UI", u_sz, "bold"),
                bg=t["bg_panel"],
                fg=t["misora_pink"]
            ),
            "label_accent"
        )
        self.lbl_gd_title.pack(side="left")

        self.var_dialogue_box_sel = tk.BooleanVar(master=self, value=False)
        self.cb_dialogue_select = self._tag_role(
            tk.Checkbutton(
                gd_header,
                text="Select Box",
                variable=self.var_dialogue_box_sel,
                command=self._on_dialogue_box_sel_toggle,
                font=("Segoe UI", max(8, u_sz - 2)),
                bg=t["bg_panel"],
                fg=t["fg_text"],
                activebackground=t["bg_panel"],
                selectcolor=t["bg_editor"],
                bd=0,
                cursor="hand2",
            ),
            "check_panel"
        )
        create_tooltip(self.cb_dialogue_select, "Select Active Box — Include or exclude the active box in multi-box actions")
        self.ico_box_select_all = self.get_icon("BoxSelectAll", (20, 20), dpi_aware=True)
        self.btn_select_all_boxes = ttk.Button(
            gd_header,
            text="All",
            image=self.ico_box_select_all if self.ico_box_select_all else "",
            compound="none" if self.ico_box_select_all else "left",
            style="Small.TButton",
            width=3 if self.ico_box_select_all else 4,
            command=self._on_select_all_boxes,
        )
        self.ico_box_select_none = self.get_icon("BoxSelectNone", (20, 20), dpi_aware=True)
        self.btn_deselect_all_boxes = ttk.Button(
            gd_header,
            text="None",
            image=self.ico_box_select_none if self.ico_box_select_none else "",
            compound="none" if self.ico_box_select_none else "left",
            style="Small.TButton",
            width=3 if self.ico_box_select_none else 5,
            command=self._on_deselect_all_boxes,
        )
        create_tooltip(self.btn_select_all_boxes, "Select All Boxes — Select all dialogue boxes (excludes Box 0)")
        create_tooltip(self.btn_deselect_all_boxes, "Deselect All Boxes — Clear multi-box selection")

        # Row 1 Right (packed right-to-left): [VIEW group] [MTL] [AI] [Prev] [Next] [Overflow] [Box: N / M]
        self.lbl_box_counter = self._tag_role(
            tk.Label(gd_header, text="Box: 0 / 0", font=("Segoe UI", u_sz), bg=t["bg_panel"], fg=t["fg_muted"]),
            "label_muted"
        )
