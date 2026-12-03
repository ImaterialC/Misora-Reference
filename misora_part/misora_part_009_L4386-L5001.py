        self.lbl_box_counter.pack(side="right", padx=(4, 0))

        self.lbl_char_overflow = tk.Label(
            gd_header,
            text=f"0/{DIALOGUE_MAX_DIGITS}d · 1/{DIALOGUE_MAX_LINES}L",
            font=("Segoe UI", max(8, u_sz - 1)),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
        )
        self.lbl_char_overflow.pack(side="right", padx=(4, 2))
        create_tooltip(
            self.lbl_char_overflow,
            f"Native {DIALOGUE_MAX_DIGITS}d x {DIALOGUE_MAX_LINES} dialogue rule: <= {DIALOGUE_MAX_DIGITS} digit-widths without linebreak AND < {DIALOGUE_MAX_LINES} linebreaks (<= {DIALOGUE_MAX_LINES} lines).\n"
            "Line widths measured in the active editor font against a fixed reference boundary calibrated to the in-game box (NGUI tags excluded)."
        )

        self.ico_next = self.get_icon("nav_next", (14, 14))
        self.btn_next = ttk.Button(gd_header, text="Next ", image=self.ico_next, compound="right", style="Nav.TButton", command=self.on_next_box)
        self.btn_next.pack(side="right", padx=(1, 0))
        create_tooltip(self.btn_next, "Next Dialogue Box (Alt+Right / Alt+Down)")

        self.ico_prev = self.get_icon("nav_prev", (14, 14))
        self.btn_prev = ttk.Button(gd_header, text=" Prev", image=self.ico_prev, compound="left", style="Nav.TButton", command=self.on_prev_box)
        self.btn_prev.pack(side="right", padx=(2, 1))
        create_tooltip(self.btn_prev, "Previous Dialogue Box (Alt+Left / Alt+Up)")

        self.ico_ai = self.get_icon("ai", (16, 16))
        self.btn_ai_prompt = ttk.Button(
            gd_header,
            text="AI Prompt",
            image=self.ico_ai,
            compound="none" if self.ico_ai else "left",
            style="Small.TButton",
            command=self.on_copy_ai_prompt,
        )
        self.btn_ai_prompt.pack(side="right", padx=(2, 2))
        create_tooltip(self.btn_ai_prompt, "Copy AI Translation Prompt (Ctrl+Shift+T)")

        self.ico_mtl = self.get_icon("language-translation-icon", (20, 20), dpi_aware=True)
        self.btn_translate = ttk.Button(
            gd_header,
            text="MTL",
            image=self.ico_mtl,
            compound="none" if self.ico_mtl else "left",
            style="Small.TButton",
            command=self.on_open_translator_assistant,
        )
        self.btn_translate.pack(side="right", padx=(2, 2))
        create_tooltip(self.btn_translate, "Toggle MTL Drawer (Ctrl+T)")

        # Unified VIEW Group (Select Box, All Script, Preview) in Row 1 left of MTL/AI (U11)
        self.view_group = self._tag_role(
            tk.Frame(gd_header, bg=t["bg_editor"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "ribbon"
        )
        self.view_group.pack(side="right", padx=(2, 3))

        self.ico_sel_box = self.get_icon("box", (14, 14))
        self.cb_sel_box = self._tag_role(
            tk.Checkbutton(
                self.view_group,
                text=" Select Box",
                image=self.ico_sel_box,
                compound="left" if self.ico_sel_box else "none",
                variable=self.var_select_box_mode,
                command=self._on_toggle_select_box_mode,
                font=("Segoe UI", max(8, u_sz - 2), "bold"),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                selectcolor=t["bg_panel"],
                activebackground=t["bg_editor"],
                activeforeground=t["misora_pink"],
                padx=1,
                pady=0,
                cursor="hand2",
            ),
            "check_ribbon"
        )
        self.cb_sel_box.pack(side="left", padx=1, pady=0)
        create_tooltip(self.cb_sel_box, "Toggle Multi-Box Selection Mode")

        self.ico_all_script = self.get_icon("BoxConversationList", (20, 20), dpi_aware=True)
        self.cb_cont = self._tag_role(
            tk.Checkbutton(
                self.view_group,
                text=" All Script",
                image=self.ico_all_script,
                compound="left" if self.ico_all_script else "none",
                variable=self.var_continuous_view,
                command=self._on_toggle_continuous_view,
                font=("Segoe UI", max(8, u_sz - 2), "bold"),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                selectcolor=t["bg_panel"],
                activebackground=t["bg_editor"],
                activeforeground=t["misora_pink"],
                padx=1,
                pady=0,
                cursor="hand2",
            ),
            "check_ribbon"
        )
        self.cb_cont.pack(side="left", padx=1, pady=0)
        create_tooltip(self.cb_cont, "Toggle All Script / Continuous Stream View")

        self.ico_preview = self.get_icon("preview", (14, 14))
        self.cb_compiled = self._tag_role(
            tk.Checkbutton(
                self.view_group,
                text=" Preview",
                image=self.ico_preview,
                compound="left" if self.ico_preview else "none",
                variable=self.var_preview_compiled,
                command=self._on_toggle_preview_compiled,
                font=("Segoe UI", max(8, u_sz - 2), "bold"),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                selectcolor=t["bg_panel"],
                activebackground=t["bg_editor"],
                activeforeground=t["misora_pink"],
                padx=1,
                pady=0,
                cursor="hand2",
            ),
            "check_ribbon"
        )
        self.cb_compiled.pack(side="left", padx=1, pady=0)
        create_tooltip(self.cb_compiled, "Toggle Compiled Attribute Preview (read-only)")

        # Row 2: Speaker Controls (Left) + Edit Group Toolbar (Right) (U09, U10, U12, 4.2)
        self.speaker_view_row = self._tag_role(tk.Frame(top_view, bg=t["bg_panel"]), "panel")
        self.speaker_view_row.pack(fill="x", padx=6, pady=(2, 4))

        self._tag_role(
            tk.Label(self.speaker_view_row, text="Speaker:", bg=t["bg_panel"], fg=t["fg_muted"]),
            "label_muted"
        ).pack(side="left", padx=(0, 4))

        self.speaker_var = tk.StringVar(master=self)
        self.entry_speaker = self._tag_role(
            tk.Entry(
                self.speaker_view_row,
                textvariable=self.speaker_var,
                font=(d_fam, max(9, d_sz - 1), "bold"),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                insertbackground=t["misora_pink"],
                selectbackground=t["highlight_bg"],
                selectforeground=t["misora_pink"],
                bd=1,
                relief="solid",
                width=13
            ),
            "entry_speaker"
        )
        self.entry_speaker.pack(side="left")
        self.entry_speaker.bind("<FocusIn>", lambda e: self._on_speaker_focus_in())
        self.entry_speaker.bind("<Button-1>", lambda e: self.after_idle(self._on_speaker_entry_clicked))
        self.entry_speaker.bind("<KeyRelease>", self._on_speaker_key_release)
        self.entry_speaker.bind("<Down>", self._on_speaker_nav_down)
        self.entry_speaker.bind("<Up>", self._on_speaker_nav_up)
        self.entry_speaker.bind("<Return>", self._on_speaker_enter)
        self.entry_speaker.bind("<KP_Enter>", self._on_speaker_enter)
        self.entry_speaker.bind("<Escape>", self._on_speaker_escape)
        self.entry_speaker.bind("<FocusOut>", self._on_speaker_focus_out)
        self.entry_speaker.bind("<<Cut>>", lambda e: self.after_idle(self._on_speaker_virtual_edit))
        self.entry_speaker.bind("<<Paste>>", lambda e: self.after_idle(self._on_speaker_virtual_edit))

        self.btn_speaker_dropdown = ttk.Button(
            self.speaker_view_row,
            text="▼",
            style="Small.TButton",
            width=2,
            command=self._on_speaker_dropdown_clicked,
        )
        self.btn_speaker_dropdown.pack(side="left", padx=(2, 2))
        create_tooltip(self.btn_speaker_dropdown, "Jump to Speaker Box (click again to cycle next)")

        self.ico_pin = self.get_icon("pin", (16, 16))
        self.btn_pin_speaker = tk.Button(
            self.speaker_view_row,
            text="📌",
            image=self.ico_pin,
            fg=t["fg_text"],
            bg=t["bg_panel"],
            activebackground=t["highlight_bg"],
            activeforeground=t["fg_text"],
            bd=0,
            relief="flat",
            cursor="hand2",
            command=self._on_toggle_pin_speaker,
        )
        self.btn_pin_speaker.pack(side="left", padx=(1, 4))
        create_tooltip(self.btn_pin_speaker, "Pin Speaker — Next/Prev jumps to same speaker; New Box prefills pinned speaker")

        dark_p = self._is_dark_color(t["bg_panel"])
        btn_bg = self._shift_hex(t["bg_panel"], 10 if dark_p else -8)
        btn_hover = self._shift_hex(t["bg_panel"], 22 if dark_p else -16)
        btn_fg = best_contrast_fg(btn_bg, t["fg_text"], "#ffffff")
        accent_bg = t["misora_pink"]
        accent_hover = t["misora_pink_hover"]
        fg_accent = best_contrast_fg(accent_bg)

        self.lbl_voice_cue = self._tag_role(
            tk.Label(self.speaker_view_row, text="", bg=t["bg_panel"], fg=t["accent_blue"], font=("Segoe UI", max(8, u_sz - 1))),
            "label_voice"
        )
        self.lbl_voice_cue.pack(side="left", padx=(2, 4))

        self.lbl_segs_badge = self._tag_role(
            tk.Label(self.speaker_view_row, text="", bg=t["bg_panel"], fg=t["misora_pink"], font=("Segoe UI", max(7, u_sz - 2), "bold")),
            "label_accent"
        )
        self.lbl_segs_badge.pack(side="left", padx=(2, 4))

        # Row 3: Collapsible NGUI Ribbon ONLY (default hidden via var_show_ngui_ribbon=False)
        self.ribbon_actions_row = self._tag_role(tk.Frame(top_view, bg=t["bg_panel"]), "panel")
        self.ribbon_actions_row.pack(fill="x", padx=6, pady=(0, 4))

        self.ribbon_frame = self._tag_role(
            tk.Frame(self.ribbon_actions_row, bg=t["bg_editor"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "ribbon"
        )
        self.ribbon_frame.pack(side="left", padx=(0, 4))

        self.btn_ribbon_swatch = tk.Button(
            self.ribbon_frame,
            width=2,
            bg=self._active_ngui_color,
            activebackground=self._active_ngui_color,
            relief="solid",
            bd=1,
            cursor="hand2",
            command=self.on_open_color_picker,
        )
        self.btn_ribbon_swatch.pack(side="left", padx=(2, 1), pady=1)
        create_tooltip(self.btn_ribbon_swatch, "Active NGUI Color (Click to open Color Picker)")

        self.ico_palette = self.get_icon("palette", (16, 16))
        btn_color = self._tag_role(
            tk.Button(
                self.ribbon_frame,
                text=" Color",
                image=self.ico_palette,
                compound="left",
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
                command=self._apply_active_ribbon_color,
            ),
            "ribbon_primary_btn",
        )
        btn_color.pack(side="left", padx=1, pady=1)
        create_tooltip(btn_color, "Apply hex color tag [RRGGBB]")

        btn_grad = self._tag_role(
            tk.Button(
                self.ribbon_frame,
                text="Grad",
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
