        self.ico_box_copy = self.get_icon("BoxCopy", (20, 20), dpi_aware=True)
        self.btn_box_copy = self._tag_role(
            tk.Button(self.actions_bar, text="📋📦", image=self.ico_box_copy, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_box_copy),
            "ribbon_btn"
        )
        self.btn_box_copy.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_box_copy, "Copy Selected Box(es) (Ctrl+Alt+C)")

        self.ico_box_paste = self.get_icon("BoxPaste", (20, 20), dpi_aware=True)
        self.btn_box_paste = self._tag_role(
            tk.Button(self.actions_bar, text="📥📦", image=self.ico_box_paste, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_box_paste),
            "ribbon_btn"
        )
        self.btn_box_paste.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_box_paste, "Paste Box(es) (Ctrl+Alt+V)")

        self._tag_role(tk.Label(self.actions_bar, text="|", bg=t["bg_editor"], fg=t["border"]), "label_ribbon_sep").pack(side="left", padx=1)

        # Player Button inside Edit Group right after Box Actions (U10, U12)
        self.ico_player = self.get_icon("player", (16, 16))
        self.btn_player = self._tag_role(
            tk.Button(
                self.actions_bar,
                text="👤",
                image=self.ico_player,
                compound="none" if self.ico_player else "left",
                font=("Segoe UI", max(8, u_sz - 1)),
                bg=btn_bg,
                fg=btn_fg,
                activebackground=btn_hover,
                activeforeground=btn_fg,
                bd=1,
                relief="raised",
                padx=2,
                pady=0,
                cursor="hand2",
                command=self.on_insert_playername,
            ),
            "ribbon_btn",
        )
        self.btn_player.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_player, "Insert Player Name tag ({0} / {playername}) (Ctrl+P)")

        self._tag_role(tk.Label(self.actions_bar, text="|", bg=t["bg_editor"], fg=t["border"]), "label_ribbon_sep").pack(side="left", padx=1)

        # History: Undo & Redo at far right of Edit Group (U09, 4.2)
        self.ico_undo = self.get_icon("undo", (16, 16))
        self.btn_ribbon_undo = self._tag_role(
            tk.Button(
                self.actions_bar,
                text="↶",
                image=self.ico_undo,
                fg=btn_fg,
                bg=btn_bg,
                activebackground=btn_hover,
                activeforeground=btn_fg,
                bd=1,
                relief="raised",
                cursor="hand2",
                command=self.on_undo,
            ),
            "ribbon_undo_btn",
        )
        self.btn_ribbon_undo.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_ribbon_undo, "Undo (Ctrl+Z)")

        self.ico_redo = self.get_icon("redo", (16, 16))
        self.btn_ribbon_redo = self._tag_role(
            tk.Button(
                self.actions_bar,
                text="↷",
                image=self.ico_redo,
                fg=btn_fg,
                bg=btn_bg,
                activebackground=btn_hover,
                activeforeground=btn_fg,
                bd=1,
                relief="raised",
                cursor="hand2",
                command=self.on_redo,
            ),
            "ribbon_redo_btn",
        )
        self.btn_ribbon_redo.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_ribbon_redo, "Redo (Ctrl+Y)")

        # Respect initial ribbon visibility toggle without triggering premature preferences save
        if hasattr(self, "var_show_ngui_ribbon") and not self.var_show_ngui_ribbon.get():
            self.ribbon_frame.pack_forget()
            self.ribbon_actions_row.pack_forget()

        gutter_bg = "#e8e8e8" if self._is_light_theme() else "#2d2d30"
        gutter_fg = "#707070" if self._is_light_theme() else "#858585"

        # Empty State Frame (shown when 0 documents are open; auto-hidden when >=1 document opens)
        self.empty_state_frame = self._tag_role(tk.Frame(top_view, bg=t["bg_panel"]), "panel")
        empty_center = self._tag_role(tk.Frame(self.empty_state_frame, bg=t["bg_panel"]), "panel")
        empty_center.place(relx=0.5, rely=0.5, anchor="center")

        self.btn_empty_open = self._tag_role(
            tk.Button(
                empty_center,
                text="📂 Open Files",
                font=("Segoe UI", max(11, u_sz + 2), "bold"),
                bg=t["misora_pink"],
                fg=best_contrast_fg(t["misora_pink"]),
                activebackground=t["misora_pink_hover"],
                activeforeground=best_contrast_fg(t["misora_pink"]),
                relief="raised",
                bd=2,
                padx=18,
                pady=8,
                cursor="hand2",
                command=self.on_open_file,
            ),
            "ribbon_primary_btn"
        )
        self.btn_empty_open.pack(pady=(0, 8))
        create_tooltip(self.btn_empty_open, "Open Files — Open story files, bundles, or folders (Ctrl+O)")

        self.lbl_empty_dnd_hint = self._tag_role(
            tk.Label(
                empty_center,
                text="or drag & drop .unity3d / .misora workspace / .txt scripts here",
                font=("Segoe UI", max(9, u_sz - 1)),
                fg=t["fg_muted"],
                bg=t["bg_panel"],
            ),
            "label_muted"
        )
        self.lbl_empty_dnd_hint.pack()

        # VIEW 1: Bounded Scrollable Page-by-Page Viewport
        self.gd_scroll_wrap = self._tag_role(tk.Frame(top_view, bg=t["bg_panel"]), "panel")
        self.gd_scroll_wrap.pack(fill="both", expand=True, padx=4, pady=(0, 4))

        gd_vscroll = tk.Scrollbar(self.gd_scroll_wrap, orient="vertical")
        gd_vscroll.pack(side="right", fill="y")

        self.gd_canvas = self._tag_role(
            tk.Canvas(
                self.gd_scroll_wrap,
                bg=t["bg_panel"],
                highlightthickness=0,
                bd=0,
                yscrollcommand=gd_vscroll.set,
            ),
            "panel"
        )
        self.gd_canvas.pack(side="left", fill="both", expand=True)
        gd_vscroll.config(command=self._on_gd_scrollbar)

        self.gd_inner = self._tag_role(tk.Frame(self.gd_canvas, bg=t["bg_panel"]), "panel")
        self._gd_canvas_win = self.gd_canvas.create_window((0, 0), window=self.gd_inner, anchor="nw")

        self.gd_inner.bind("<Configure>", self._sync_gd_scroll_bounds)
        self.gd_canvas.bind("<Configure>", self._sync_gd_scroll_bounds)
        self.gd_canvas.bind("<MouseWheel>", self._on_gd_mousewheel)
        self.gd_inner.bind("<MouseWheel>", self._on_gd_mousewheel)

        text_container = self._tag_role(tk.Frame(self.gd_inner, bg=t["bg_panel"]), "panel")
        text_container.pack(fill="both", expand=True, padx=6, pady=(2, 10))

        # Pixel-Calibrated Horizontal Ruler for Clean View (S17 / BUG-40, FEAT-09)
        self.ruler_clean = tk.Canvas(
            text_container,
            height=20,
            bg=gutter_bg,
            bd=0,
            highlightthickness=0,
            cursor="arrow",
        )
        self.ruler_clean.bind("<Configure>", lambda e: self._redraw_pixel_rulers())
        if self.show_column_ruler:
            self.ruler_clean.pack(side="top", fill="x", pady=(0, 2))

        self.clean_editor_row = tk.Frame(text_container, bg=t["bg_panel"])
        self.clean_editor_row.pack(fill="both", expand=True)

        # Horizontal Scrollbar for wrap="none" Dialogue Editor (packed bottom before side="left" children; Q-03)
        self.clean_scroll_x = tk.Scrollbar(self.clean_editor_row, orient="horizontal")
        self.clean_scroll_x.pack(side="bottom", fill="x")

        # Vertical Line Numbers Gutter for Clean View (#12)
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        self.gutter_clean = tk.Text(
            self.clean_editor_row,
            width=3,
            font=d_font_tuple,
            bg=gutter_bg,
            fg=gutter_fg,
            bd=0,
            relief="flat",
            wrap="none",
            takefocus=0,
            cursor="arrow",
            padx=2,
            pady=8,
            spacing1=3,
            spacing3=3,
        )
        self.gutter_clean.config(state="disabled")
        if self.show_line_numbers:
            self.gutter_clean.pack(side="left", fill="y", padx=(0, 2))

        self.txt_dialogue = tk.Text(
            self.clean_editor_row,
            wrap="none",
            height=7,
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=t["fg_text"],
            insertbackground=t["misora_pink"],
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
            padx=10,
            pady=8,
            spacing1=3,
            spacing3=3,
            bd=1,
            relief="solid",
            highlightthickness=0,
            undo=False,
            xscrollcommand=self.clean_scroll_x.set,
        )
        self.txt_dialogue.pack(side="left", fill="both", expand=True)
        self.clean_scroll_x.config(command=self.txt_dialogue.xview)
        self._configure_editor_rich_tags(self.txt_dialogue, d_fam, d_sz)
        self.txt_dialogue.bind("<KeyRelease>", lambda e: self._commit_widget_edit(self.txt_dialogue))
        self.txt_dialogue.bind("<<Cut>>", lambda e: self.after_idle(lambda: self._commit_widget_edit(self.txt_dialogue)))
        self.txt_dialogue.bind("<<Paste>>", lambda e: self.after_idle(lambda: self._commit_widget_edit(self.txt_dialogue)))
        self.txt_dialogue.bind("<MouseWheel>", self._on_gd_mousewheel)
        self.txt_dialogue.bind("<Up>", self._on_dialogue_key_up)
        self.txt_dialogue.bind("<Down>", self._on_dialogue_key_down)
        self.txt_dialogue.bind("<Control-z>", lambda e: self._shortcut_undo())
        self.txt_dialogue.bind("<Control-y>", lambda e: self._shortcut_redo())
        self.txt_dialogue.bind("<Control-Shift-Z>", lambda e: self._shortcut_redo())
        self.txt_dialogue.bind("<Control-Shift-z>", lambda e: self._shortcut_redo())
        self.txt_dialogue.bind("<Control-b>", lambda e: self._shortcut_wrap("[b]", "[/b]"))
        self.txt_dialogue.bind("<Control-i>", lambda e: self._shortcut_wrap("[i]", "[/i]"))
        self.txt_dialogue.bind("<Control-u>", lambda e: self._shortcut_wrap("[u]", "[/u]"))
        self.txt_dialogue.bind("<Control-Shift-V>", lambda e: (self.on_paste_cross_box(), "break")[1])
        self.txt_dialogue.bind("<Control-Shift-v>", lambda e: (self.on_paste_cross_box(), "break")[1])

        # Code-Drawn Game-Style Dialogue Preview (S18 / FEAT-10, NO-02, NO-12)
        self.dialogue_preview_canvas = self._tag_role(
            tk.Canvas(text_container, bg=t["bg_panel"], highlightthickness=0, bd=0),
            "panel",
        )
        self.txt_dialogue_preview = tk.Text(
            self.dialogue_preview_canvas,
            wrap="none",
            height=3,
            font=(d_fam, d_sz),
            bg="#fffcf4",
            fg=best_contrast_fg("#fffcf4", "#2b2118", "#1a1a1a"),
            insertbackground=t["misora_pink"],
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
            bd=0,
            highlightthickness=0,
            padx=0,
            pady=0,
            spacing1=2,
            spacing3=2,
            undo=False,
            state="disabled",
        )
        self._dialogue_preview_win = self.dialogue_preview_canvas.create_window(
            0, 0, window=self.txt_dialogue_preview, anchor="nw"
        )
        self.dialogue_preview_canvas.bind("<MouseWheel>", self._on_gd_mousewheel)
        self.txt_dialogue_preview.bind("<MouseWheel>", self._on_gd_mousewheel)
        self.dialogue_preview_canvas.bind("<Configure>", self._on_dialogue_preview_configure)
        self._preview_saved_editor_state = None

        # Dedicated Box 0 Story Metadata Panel (Option 1)
        self.panel_box0_metadata = self._tag_role(tk.Frame(text_container, bg=t["bg_panel"]), "panel")

        box0_hdr = self._tag_role(tk.Frame(self.panel_box0_metadata, bg=t["bg_panel"]), "panel")
        box0_hdr.pack(fill="x", padx=4, pady=(2, 6))
        self._tag_role(
            tk.Label(
                box0_hdr,
                text="Story Metadata & Cutscene Info (Box 0)",
                font=("Segoe UI", u_sz, "bold"),
                bg=t["bg_panel"],
                fg=t["misora_pink"],
            ),
            "label_accent"
        ).pack(side="left")
        self._tag_role(
            tk.Label(
                box0_hdr,
                text="— Episode title, chapter subtitle, and synopsis summary displayed in cutscene menus",
                font=("Segoe UI", max(8, u_sz - 1), "italic"),
                bg=t["bg_panel"],
                fg=t["fg_muted"],
            ),
            "label_muted"
        ).pack(side="left", padx=6)

        row_title = self._tag_role(tk.Frame(self.panel_box0_metadata, bg=t["bg_panel"]), "panel")
        row_title.pack(fill="x", padx=4, pady=3)
        self._tag_role(
            tk.Label(
                row_title,
                text="Episode Title:",
                width=16,
                anchor="w",
                font=("Segoe UI", u_sz, "bold"),
                bg=t["bg_panel"],
                fg=t["fg_text"],
            ),
            "label_panel"
        ).pack(side="left")
        self.entry_box0_title = self._tag_role(
            tk.Entry(
                row_title,
                textvariable=self.var_box0_title,
                font=(d_fam, d_sz),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                insertbackground=t["misora_pink"],
                relief="solid",
                bd=1,
                highlightthickness=0,
            ),
            "entry_editor"
        )
        self.entry_box0_title.pack(side="left", fill="x", expand=True)
        self.entry_box0_title.bind(
            "<KeyRelease>",
            lambda e: self._on_box0_metadata_edited() if getattr(self, "is_box0_active", False) else False,
        )

        row_sub = self._tag_role(tk.Frame(self.panel_box0_metadata, bg=t["bg_panel"]), "panel")
        row_sub.pack(fill="x", padx=4, pady=3)
        self._tag_role(
            tk.Label(
                row_sub,
                text="Chapter Subtitle:",
                width=16,
                anchor="w",
                font=("Segoe UI", u_sz, "bold"),
                bg=t["bg_panel"],
                fg=t["fg_text"],
            ),
            "label_panel"
        ).pack(side="left")
        self.entry_box0_subtitle = self._tag_role(
            tk.Entry(
                row_sub,
                textvariable=self.var_box0_subtitle,
                font=(d_fam, d_sz),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                insertbackground=t["misora_pink"],
                relief="solid",
                bd=1,
                highlightthickness=0,
            ),
            "entry_editor"
        )
        self.entry_box0_subtitle.pack(side="left", fill="x", expand=True)
        self.entry_box0_subtitle.bind(
            "<KeyRelease>",
            lambda e: self._on_box0_metadata_edited() if getattr(self, "is_box0_active", False) else False,
        )

        row_sum_hdr = self._tag_role(tk.Frame(self.panel_box0_metadata, bg=t["bg_panel"]), "panel")
        row_sum_hdr.pack(fill="x", padx=4, pady=(6, 2))
        self._tag_role(
            tk.Label(
                row_sum_hdr,
                text="Synopsis / Summary:",
                font=("Segoe UI", u_sz, "bold"),
                bg=t["bg_panel"],
                fg=t["fg_text"],
            ),
            "label_panel"
        ).pack(side="left")
        self.lbl_box0_summary_len = self._tag_role(
            tk.Label(
                row_sum_hdr,
                text="Characters: 0",
                font=("Segoe UI", max(8, u_sz - 1)),
                bg=t["bg_panel"],
                fg=t["fg_muted"],
            ),
            "label_muted"
        )
        self.lbl_box0_summary_len.pack(side="right")

        self.txt_box0_summary = tk.Text(
            self.panel_box0_metadata,
            wrap="word",
            height=6,
            font=(d_fam, d_sz),
            bg=t["bg_editor"],
            fg=t["fg_text"],
            insertbackground=t["misora_pink"],
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
            padx=10,
            pady=8,
            spacing1=3,
            spacing3=3,
            bd=1,
            relief="solid",
            highlightthickness=0,
            undo=False,
        )
        self.txt_box0_summary.pack(fill="both", expand=True, padx=4, pady=(0, 4))
        self._configure_editor_rich_tags(self.txt_box0_summary, d_fam, d_sz)
        self.txt_box0_summary.bind(
            "<KeyRelease>",
            lambda e: self._on_box0_metadata_edited() if getattr(self, "is_box0_active", False) else False,
        )
        self.txt_box0_summary.bind("<Control-z>", lambda e: self._shortcut_undo())
        self.txt_box0_summary.bind("<Control-y>", lambda e: self._shortcut_redo())
        self.txt_box0_summary.bind("<Control-Shift-Z>", lambda e: self._shortcut_redo())
        self.txt_box0_summary.bind("<Control-Shift-z>", lambda e: self._shortcut_redo())
        self.txt_box0_summary.bind("<Control-b>", lambda e: self._shortcut_wrap("[b]", "[/b]"))
        self.txt_box0_summary.bind("<Control-i>", lambda e: self._shortcut_wrap("[i]", "[/i]"))
        self.txt_box0_summary.bind("<Control-u>", lambda e: self._shortcut_wrap("[u]", "[/u]"))

        # VIEW 2: Continuous Script Dialog Stream
        self.continuous_wrap = self._tag_role(tk.Frame(top_view, bg=t["bg_panel"]), "panel")

        # Pixel-Calibrated Horizontal Ruler for All Script View (S17 / BUG-40, FEAT-09)
        self.ruler_cont = tk.Canvas(
            self.continuous_wrap,
            height=20,
            bg=gutter_bg,
            bd=0,
            highlightthickness=0,
            cursor="arrow",
        )
        self.ruler_cont.bind("<Configure>", lambda e: self._redraw_pixel_rulers())
        if self.show_column_ruler:
            self.ruler_cont.pack(side="top", fill="x", padx=8, pady=(2, 2))

        self.cont_editor_row = tk.Frame(self.continuous_wrap, bg=t["bg_panel"])
        self.cont_editor_row.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        # Virtualized All Script Canvas & Scrollbar for Multi-Box Story Documents (S10)
        self.cont_canvas = tk.Canvas(self.cont_editor_row, bg=t["bg_panel"], highlightthickness=0, bd=0)
        self.cont_scroll_y = tk.Scrollbar(self.cont_editor_row, orient="vertical", command=self._on_as_scrollbar)
        self.cont_stream_frame = tk.Frame(self.cont_canvas, bg=t["bg_panel"])
        self.cont_canvas_window = None

        def _on_cont_canvas_configure(event):
            if hasattr(self, "cont_canvas"):
                new_w = int(getattr(event, "width", 0) or 0)
                new_h = int(getattr(event, "height", 0) or 0)
                if getattr(self, "_cont_resize_job", None) is not None:
                    try:
                        self.after_cancel(self._cont_resize_job)
                    except Exception:
                        pass
                self._cont_resize_job = self.after(15, lambda w=new_w, h=new_h: self._on_as_viewport_resized(w, h))
        self.cont_canvas.bind("<Configure>", _on_cont_canvas_configure)
        self.cont_canvas.bind("<MouseWheel>", self._on_as_mousewheel)
        self.cont_stream_frame.bind("<MouseWheel>", self._on_as_mousewheel)

        # Vertical Line Numbers Gutter for Continuous View (Plain text fallback)
        self.gutter_cont = tk.Text(
            self.cont_editor_row,
            width=4,
            font=("Consolas", max(8, d_sz - 1)),
            bg=gutter_bg,
            fg=gutter_fg,
            bd=0,
            relief="flat",
            wrap="none",
            takefocus=0,
            cursor="arrow",
            padx=2,
            pady=10,
            spacing1=3,
            spacing3=4,
        )
        self.gutter_cont.config(state="disabled")

        self.txt_continuous = tk.Text(
            self.cont_editor_row,
            wrap="word",
            undo=False,
            font=(d_fam, d_sz),
            bg=t["bg_editor"],
            fg=t["fg_text"],
            insertbackground=t["misora_pink"],
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
            padx=14,
            pady=10,
            spacing1=3,
            spacing3=4,
            bd=1,
            relief="solid",
            yscrollcommand=lambda *args: (self.cont_scroll_y.set(*args), self._sync_continuous_gutter_scroll(*args)),
        )

        # Technique A: Single read-only Text widget for multi-box All Script view (U08 / U-7)
        self.txt_all_script = tk.Text(
            self.cont_editor_row,
            wrap="word",
            undo=False,
            state="disabled",
            cursor="arrow",
            font=(d_fam, d_sz),
            bg=t["bg_panel"],
            fg=t["fg_text"],
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
            padx=12,
            pady=8,
            spacing1=2,
            spacing3=2,
            bd=1,
            relief="solid",
            highlightthickness=0,
            yscrollcommand=self.cont_scroll_y.set,
        )
        self._install_shortcuts_bindtag(self.txt_all_script)
        self.txt_all_script.bind("<Up>", lambda e: (self.on_prev_box(), "break")[1])
        self.txt_all_script.bind("<Down>", lambda e: (self.on_next_box(), "break")[1])
        self.txt_all_script.bind("<Control-a>", lambda e: (self.on_select_whole_story(), "break")[1])
        self.txt_all_script.bind("<Control-A>", lambda e: (self.on_select_whole_story(), "break")[1])
        self._configure_editor_rich_tags(self.txt_all_script, d_fam, d_sz)

        self.txt_continuous.tag_configure(
            "cont_divider",
            foreground=t["border"],
            font=("Consolas", max(7, d_sz - 3)),
            spacing1=4,
            spacing3=2,
        )
        self.txt_continuous.tag_configure(
            "cont_badge",
            foreground=t["misora_pink"],
            font=("Consolas", max(8, d_sz - 2), "bold"),
            spacing1=2,
            spacing3=4,
        )
        self.txt_continuous.tag_configure(
            "cont_speaker",
            foreground=t["fg_text"],
            font=(d_fam, max(9, d_sz - 1), "bold"),
            spacing1=2,
            spacing3=4,
        )
        self.txt_continuous.tag_configure(
            "cont_narrator",
            foreground=t["fg_muted"],
            font=(d_fam, max(8, d_sz - 2), "italic"),
            spacing1=2,
            spacing3=4,
        )
        self.txt_continuous.tag_configure(
            "cont_voice",
            foreground=t["accent_blue"],
            font=("Segoe UI", max(8, d_sz - 3)),
            spacing1=2,
            spacing3=4,
        )
        self.txt_continuous.tag_configure(
            "cont_active_header",
            background=t["highlight_bg"],
        )
        self.txt_continuous.tag_configure(
            "cont_body",
            foreground=t["fg_text"],
            font=(d_fam, d_sz),
            lmargin1=14,
            lmargin2=14,
            rmargin=10,
        )
        self._configure_editor_rich_tags(self.txt_continuous, d_fam, d_sz)

        self.txt_continuous.bind("<ButtonRelease-1>", self._on_continuous_cursor_moved)
        self.txt_continuous.bind("<Key>", self._on_continuous_key_guard)
        self.txt_continuous.bind("<KeyRelease>", self._on_continuous_key_release)
        self.txt_continuous.bind("<<Copy>>", self._on_continuous_copy)
        self.txt_continuous.bind("<Control-c>", self._on_continuous_copy)
        self.txt_continuous.bind("<<Paste>>", self._on_continuous_paste_guard)
        self.txt_continuous.bind("<<Cut>>", self._on_continuous_cut_guard)
        self.txt_continuous.bind("<Control-b>", lambda e: self._shortcut_wrap("[b]", "[/b]"))
        self.txt_continuous.bind("<Control-i>", lambda e: self._shortcut_wrap("[i]", "[/i]"))
        self.txt_continuous.bind("<Control-u>", lambda e: self._shortcut_wrap("[u]", "[/u]"))
        self.txt_continuous.bind("<Control-Shift-V>", lambda e: (self.on_paste_cross_box(), "break")[1])
        self.txt_continuous.bind("<Control-Shift-v>", lambda e: (self.on_paste_cross_box(), "break")[1])

        # BOTTOM VIEW: Tabbed Quick Edit & Raw Commands (S10 U-03 + S19)
        bottom_view = self._tag_role(tk.Frame(self.v_paned, bg=t["bg_panel"]), "panel")
        self.bottom_view = bottom_view
        self.v_paned.add(bottom_view, minsize=80, height=200, stretch="never")

        self.bottom_tab_bar = self._tag_role(tk.Frame(bottom_view, bg=t["bg_panel"]), "panel")
        self.bottom_tab_bar.pack(fill="x", padx=8, pady=(4, 0))

        self.btn_tab_quick_edit = tk.Button(
            self.bottom_tab_bar,
            text="Quick Edit",
            font=("Segoe UI", max(8, u_sz - 1), "bold"),
            relief="flat",
            bd=0,
            padx=10,
            pady=3,
            cursor="hand2",
            command=lambda: self._switch_bottom_tab("quick_edit"),
        )
        self.btn_tab_quick_edit.pack(side="left", padx=(0, 4))
        create_tooltip(self.btn_tab_quick_edit, "Quick Edit — Edit active segment text without changing raw command layout")

        self.btn_tab_raw_commands = tk.Button(
            self.bottom_tab_bar,
            text="Raw Commands",
            font=("Segoe UI", max(8, u_sz - 1), "bold"),
            relief="flat",
            bd=0,
            padx=10,
            pady=3,
            cursor="hand2",
            command=lambda: self._switch_bottom_tab("raw"),
        )
        self.btn_tab_raw_commands.pack(side="left", padx=(0, 4))
        create_tooltip(self.btn_tab_raw_commands, "Raw Commands — Inspect or edit low-level binary/v2 command arguments")

        # Quick Edit Tab Body (Q-22 unified single-box surface parity with Dialogue Editor; zero ruler / red overflow)
        self.tab_quick_edit_frame = self._tag_role(tk.Frame(bottom_view, bg=t["bg_panel"]), "panel")
        qe_header = self._tag_role(tk.Frame(self.tab_quick_edit_frame, bg=t["bg_panel"]), "panel")
        qe_header.pack(fill="x", padx=8, pady=(4, 2))
        self.lbl_qe_title = self._tag_role(
            tk.Label(qe_header, text="Quick Edit", font=("Segoe UI", u_sz, "bold"), bg=t["bg_panel"], fg=t["fg_muted"]),
            "label_muted",
        )
        self.lbl_qe_title.pack(side="left")

        self.lbl_qe_segs_badge = tk.Label(
            qe_header,
            text="",
            font=("Segoe UI", max(8, u_sz - 1), "bold"),
            fg=t["fg_muted"],
            bg=t["bg_panel"],
            anchor="e",
        )
        self.lbl_qe_segs_badge.pack(side="right", padx=(0, 6))

        self.qe_body_wrap = self._tag_role(tk.Frame(self.tab_quick_edit_frame, bg=t["bg_panel"]), "panel")
        self.qe_body_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        qe_editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        qe_hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")
        self.qe_scroll_y = tk.Scrollbar(self.qe_body_wrap, orient="vertical")
        self.qe_scroll_x = tk.Scrollbar(self.qe_body_wrap, orient="horizontal")
        self.txt_quick_edit = tk.Text(
            self.qe_body_wrap,
            wrap="none",
            undo=False,
            exportselection=True,
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=qe_editor_fg,
            insertbackground=t["misora_pink"],
            selectbackground=t["highlight_bg"],
            selectforeground=qe_hl_fg,
            bd=1,
            relief="solid",
            highlightthickness=0,
            padx=8,
            pady=4,
            state="normal",
            xscrollcommand=self.qe_scroll_x.set,
            yscrollcommand=self.qe_scroll_y.set,
        )
        self.qe_scroll_y.config(command=self.txt_quick_edit.yview)
        self.qe_scroll_x.config(command=self.txt_quick_edit.xview)

        self.lbl_qe_placeholder = tk.Label(
            self.qe_body_wrap,
            text="Select a dialogue box to edit",
            font=("Segoe UI", u_sz),
            fg=t["fg_muted"],
            bg=t["bg_panel"],
            anchor="center",
        )
        self.lbl_qe_placeholder.pack(fill="both", expand=True)

        self._install_shortcuts_bindtag(self.txt_quick_edit)
        self.txt_quick_edit.bind("<KeyRelease>", lambda _e: self._on_quick_edit_changed())
        self.txt_quick_edit.bind("<<Paste>>", lambda _e: self.after_idle(self._on_quick_edit_changed))
        self.txt_quick_edit.bind("<<Cut>>", lambda _e: self.after_idle(self._on_quick_edit_changed))
        self.txt_quick_edit.bind("<FocusOut>", self._on_quick_edit_focus_out)
        self.txt_quick_edit.bind("<Control-z>", lambda e: self._shortcut_undo())
        self.txt_quick_edit.bind("<Control-y>", lambda e: self._shortcut_redo())
        self.txt_quick_edit.bind("<Control-Shift-Z>", lambda e: self._shortcut_redo())
        self.txt_quick_edit.bind("<Control-Shift-z>", lambda e: self._shortcut_redo())
        self._qe_seg_widgets: List[tk.Text] = []

        # Raw Commands Tab Body (preserves lbl_raw_title == "Raw Commands" & S19 Edit Raw v2)
        self.tab_raw_frame = self._tag_role(tk.Frame(bottom_view, bg=t["bg_panel"]), "panel")
        raw_header = self._tag_role(tk.Frame(self.tab_raw_frame, bg=t["bg_panel"]), "panel")
        raw_header.pack(fill="x", padx=8, pady=4)
        self._raw_edit_mode: bool = False
        self.lbl_raw_title = self._tag_role(
            tk.Label(raw_header, text="Raw Commands", font=("Segoe UI", u_sz, "bold"), bg=t["bg_panel"], fg=t["fg_muted"]),
            "label_muted"
        )
        self.lbl_raw_title.pack(side="left")

        self.btn_edit_raw = self._tag_role(
            tk.Button(
                raw_header,
                text="Edit Raw (v2)",
                font=("Segoe UI", max(8, u_sz - 1)),
                relief="flat",
                bd=0,
                padx=8,
                pady=2,
                cursor="hand2",
                command=self.on_enter_raw_edit_mode,
                state="disabled",
            ),
            "ribbon_btn",
        )
        self.btn_edit_raw.pack(side="right", padx=(4, 0))
        create_tooltip(self.btn_edit_raw, "Edit whole file as lossless v2 Raw Commands (S19)")

        self.btn_cancel_raw = self._tag_role(
            tk.Button(
                raw_header,
                text="Revert / Cancel",
                font=("Segoe UI", max(8, u_sz - 1)),
                relief="flat",
                bd=0,
                padx=8,
                pady=2,
                cursor="hand2",
                command=self.on_cancel_raw_edit_mode,
            ),
            "ribbon_btn",
        )
        create_tooltip(self.btn_cancel_raw, "Discard Raw Commands edits and return to read-only view")

        self.btn_apply_raw = self._tag_role(
            tk.Button(
                raw_header,
                text="Apply Raw",
                font=("Segoe UI", max(8, u_sz - 1), "bold"),
                relief="flat",
                bd=0,
                padx=8,
                pady=2,
                cursor="hand2",
                command=self.on_apply_raw_commands,
            ),
            "ribbon_primary_btn",
        )
        create_tooltip(self.btn_apply_raw, "Validate and apply Raw Commands v2 edits to workspace")

        raw_container = self._tag_role(tk.Frame(self.tab_raw_frame, bg=t["bg_panel"]), "panel")
        raw_container.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        raw_scroll_y = tk.Scrollbar(raw_container)
        raw_scroll_y.pack(side="right", fill="y")
        raw_scroll_x = tk.Scrollbar(raw_container, orient="horizontal")
        raw_scroll_x.pack(side="bottom", fill="x")

        self.txt_raw = tk.Text(
            raw_container,
            wrap="none",
            state="disabled",
            font=("Consolas", r_sz),
            bg=self._shift_hex(t["bg_editor"], -6),
            fg=t["fg_muted"],
            insertbackground=t["misora_pink"],
            padx=8,
            pady=6,
            bd=1,
            relief="solid",
            yscrollcommand=raw_scroll_y.set,
            xscrollcommand=raw_scroll_x.set
        )
        self.txt_raw.pack(fill="both", expand=True)
        raw_scroll_y.config(command=self.txt_raw.yview)
        raw_scroll_x.config(command=self.txt_raw.xview)
        self._switch_bottom_tab("raw", flush=False)

