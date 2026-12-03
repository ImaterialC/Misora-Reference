# misora.py PART 11/46 | ORIG L4682-L5281/24390 | SHA:0c6620dfbde8
# SYMS: (top-level)

                pady=0,
                cursor="hand2",
                command=self._apply_active_ribbon_gradient,
            ),
            "ribbon_primary_btn",
        )
        btn_grad.pack(side="left", padx=1, pady=1)
        create_tooltip(btn_grad, "Apply vertical gradient tag [top-bottom]")

        self.ico_eyedropper = self.get_icon("eyedropper", (16, 16))
        self.btn_eyedropper = self._tag_role(
            tk.Button(
                self.ribbon_frame,
                text="🎨",
                image=self.ico_eyedropper,
                fg=btn_fg,
                bg=btn_bg,
                activebackground=btn_hover,
                activeforeground=btn_fg,
                bd=1,
                relief="raised",
                cursor="hand2",
                command=self.on_open_color_picker,
            ),
            "ribbon_btn",
        )
        self.btn_eyedropper.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_eyedropper, "Open NGUI Color & Gradient Picker")

        self._tag_role(tk.Label(self.ribbon_frame, text="|", bg=t["bg_editor"], fg=t["border"]), "label_ribbon_sep").pack(side="left", padx=1)

        # NGUI Formatting Buttons
        self.btn_ruby = self._tag_role(
            tk.Button(
                self.ribbon_frame,
                text="Ruby",
                font=("Segoe UI", 8, "bold"),
                bg=accent_bg,
                fg=fg_accent,
                activebackground=accent_hover,
                activeforeground=fg_accent,
                bd=1,
                relief="raised",
                padx=3,
                pady=0,
                cursor="hand2",
                command=self.on_insert_ruby,
            ),
            "ribbon_primary_btn",
        )
        self.btn_ruby.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_ruby, "Wrap Selection with Ruby / Furigana ([rub:...]...[/rub]) (Ctrl+R)")

        # Standalone [-] compatibility button parented OUTSIDE ribbon_frame and unmapped (Safeguard 1)
        self.btn_dash = self._tag_role(
            tk.Button(
                self,
                text="[-]",
                font=("Segoe UI", 8, "bold"),
                bg=btn_bg,
                fg=btn_fg,
                activebackground=btn_hover,
                activeforeground=btn_fg,
                bd=1,
                relief="raised",
                padx=2,
                pady=0,
                cursor="hand2",
                command=lambda: self.apply_ngui_wrapper("[-]", ""),
            ),
            "ribbon_btn",
        )
        create_tooltip(self.btn_dash, "Reset Color to Default ([-])")

        mini_style_buttons = [
            ("B", "[b]", "[/b]", "Bold Text ([b]...[/b]) (Ctrl+B)"),
            ("I", "[i]", "[/i]", "Italic Text ([i]...[/i]) (Ctrl+I)"),
            ("U", "[u]", "[/u]", "Underline Text ([u]...[/u]) (Ctrl+U)"),
            ("S", "[s]", "[/s]", "Strikethrough Text ([s]...[/s])"),
            ("Sub", "[sub]", "[/sub]", "Subscript Text ([sub]...[/sub])"),
            ("Sup", "[sup]", "[/sup]", "Superscript Text ([sup]...[/sup])"),
        ]
        self.btn_format_buttons = {}
        for lbl, o_tag, c_tag, tip_txt in mini_style_buttons:
            w_val = 2 if len(lbl) <= 2 else 3
            f_sz = 8 if len(lbl) <= 2 else 7
            b_mini = self._tag_role(
                tk.Button(
                    self.ribbon_frame,
                    text=lbl,
                    font=("Segoe UI", f_sz, "bold"),
                    bg=btn_bg,
                    fg=btn_fg,
                    activebackground=btn_hover,
                    activeforeground=btn_fg,
                    bd=1,
                    relief="raised",
                    width=w_val,
                    padx=0,
                    pady=0,
                    cursor="hand2",
                    command=lambda ot=o_tag, ct=c_tag: self.apply_ngui_wrapper(ot, ct),
                ),
                "ribbon_btn",
            )
            b_mini.pack(side="left", padx=1, pady=1)
            create_tooltip(b_mini, tip_txt)
            self.btn_format_buttons[lbl] = b_mini

        self.btn_size = self._tag_role(
            tk.Button(
                self.ribbon_frame,
                text="Size",
                font=("Segoe UI", 8, "bold"),
                bg=btn_bg,
                fg=btn_fg,
                activebackground=btn_hover,
                activeforeground=btn_fg,
                bd=1,
                relief="raised",
                padx=2,
                pady=0,
                cursor="hand2",
                command=self._on_size_dropdown_clicked,
            ),
            "ribbon_btn"
        )
        self.btn_size.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_size, "Change Font Size (<size=...>)")

        # Edit Group Toolbar (docked on right side of Row 2 speaker_view_row: Text | Box | Player | Undo/Redo)
        self.actions_bar = self._tag_role(
            tk.Frame(self.speaker_view_row, bg=t["bg_editor"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "actions_toolbar"
        )
        self.actions_bar.pack(side="right", padx=(4, 0))

        # Text Actions Group (Select Whole Story, Cut, Copy, Paste)
        self.ico_sel_story = self.get_icon("select_story", (16, 16))
        self.btn_sel_story = self._tag_role(
            tk.Button(self.actions_bar, text="🗎", image=self.ico_sel_story, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_select_whole_story),
            "ribbon_btn"
        )
        self.btn_sel_story.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_sel_story, "Select Whole Story Dialogue (Ctrl+Alt+A)")

        self.ico_cut = self.get_icon("cut", (16, 16))
        self.btn_cut = self._tag_role(
            tk.Button(self.actions_bar, text="✂", image=self.ico_cut, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_text_cut),
            "ribbon_btn"
        )
        self.btn_cut.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_cut, "Cut Text (Ctrl+X)")

        self.ico_copy = self.get_icon("copy", (16, 16))
        self.btn_copy = self._tag_role(
            tk.Button(self.actions_bar, text="📋", image=self.ico_copy, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_text_copy),
            "ribbon_btn"
        )
        self.btn_copy.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_copy, "Copy Text (Ctrl+C)")

        self.ico_paste = self.get_icon("paste", (16, 16))
        self.btn_paste = self._tag_role(
            tk.Button(self.actions_bar, text="📥", image=self.ico_paste, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_text_paste),
            "ribbon_btn"
        )
        self.btn_paste.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_paste, "Paste Text / Multi-Box Delimiter Split (Ctrl+V)")

        self._tag_role(tk.Label(self.actions_bar, text="|", bg=t["bg_editor"], fg=t["border"]), "label_ribbon_sep").pack(side="left", padx=1)

        # Box Actions Group (New Box, Cut Box, Copy Box, Paste Box)
        self.ico_plus = self.get_icon("BoxD", (20, 20), dpi_aware=True)
        self.btn_box_new = self._tag_role(
            tk.Button(self.actions_bar, text="➕", image=self.ico_plus, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_box_new),
            "ribbon_btn"
        )
        self.btn_box_new.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_box_new, "New Dialogue Box (Ctrl+N)")

        self.ico_box_cut = self.get_icon("BoxCut", (20, 20), dpi_aware=True)
        self.btn_box_cut = self._tag_role(
            tk.Button(self.actions_bar, text="✂📦", image=self.ico_box_cut, fg=btn_fg, bg=btn_bg, activebackground=btn_hover, activeforeground=btn_fg, bd=1, relief="raised", cursor="hand2", command=self.on_box_cut),
            "ribbon_btn"
        )
        self.btn_box_cut.pack(side="left", padx=1, pady=1)
        create_tooltip(self.btn_box_cut, "Cut Selected Box(es) (Ctrl+Alt+X)")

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
