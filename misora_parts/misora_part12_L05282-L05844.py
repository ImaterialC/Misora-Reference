# misora.py PART 12/46 | ORIG L5282-L5844/24390 | SHA:0c6620dfbde8
# SYMS: L5664:MisoraApp._on_debug_settings_changed, L5677:MisoraApp._sync_debug_menu_states, L5685:MisoraApp._on_open_debug_log_file, L5697:MisoraApp._on_clear_debug_log_file, L5705:MisoraApp._on_speaker_dropdown_clicked, L5755:MisoraApp._jump_to_speaker, L5791:MisoraApp._is_widget_in_speaker_popup, L5808:MisoraApp._is_speaker_popup_open, L5817:MisoraApp._get_speaker_autocomplete_candidates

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

    # -------------------------------------------------------------------------
    # Debug File Logging & Diagnostics (#14)
    # -------------------------------------------------------------------------
    def _on_debug_settings_changed(self) -> None:
        cats = {cat: (True if cat == ALWAYS_ON_CATEGORY else bool(var.get())) for cat, var in self.var_log_categories.items()}
        self.logger.configure(
            level_name=self.var_log_level.get(),
            log_to_file=bool(self.var_log_to_file.get()),
            categories=cats,
        )
        self._save_user_prefs(silent=True)
        self.logger.info(
            "UI / Theme / Config",
            f"Debug settings updated (level={self.var_log_level.get()}, log_to_file={self.var_log_to_file.get()})",
        )

    def _sync_debug_menu_states(self) -> None:
        exists_state = "normal" if DEBUG_LOG_PATH.is_file() else "disabled"
        try:
            self.debug_menu.entryconfig(self._idx_open_log, state=exists_state)
            self.debug_menu.entryconfig(self._idx_clear_log, state=exists_state)
        except Exception:
            pass

    def _on_open_debug_log_file(self) -> None:
        if not DEBUG_LOG_PATH.is_file():
            messagebox.showinfo("Debug Log", "Debug log file does not exist yet.")
            return
        try:
            if sys.platform == "win32":
                os.startfile(str(DEBUG_LOG_PATH))  # type: ignore[attr-defined]
            else:
                subprocess.Popen(["xdg-open", str(DEBUG_LOG_PATH)])
        except Exception as exc:
            self.logger.error("Errors & Exceptions", f"Failed to open log file: {exc}")

    def _on_clear_debug_log_file(self) -> None:
        if self.logger.clear_log_file():
            self.logger.info("UI / Theme / Config", f"Cleared debug log file: {DEBUG_LOG_PATH}")
            self.show_toast("✓ Cleared debug log file")

    # -------------------------------------------------------------------------
    # Speaker Cyclic Jump & Focus-Safe Autocomplete (U-3, U-4)
    # -------------------------------------------------------------------------
    def _on_speaker_dropdown_clicked(self) -> None:
        """Display popup menu listing speakers with counts to jump/cycle boxes without renaming (U-3)."""
        if getattr(self, "is_box0_active", False):
            return
        if not self.current_doc or not self.current_doc.boxes:
            return

        self._close_speaker_autocomplete()

        counts: Dict[str, int] = {}
        for box in self.current_doc.boxes:
            sp = box.speaker
            counts[sp] = counts.get(sp, 0) + 1

        t = self.theme
        panel_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        menu = tk.Menu(
            self,
            tearoff=0,
            bg=t["bg_panel"],
            fg=panel_fg,
            activebackground=t["misora_pink"],
            activeforeground=best_contrast_fg(t["misora_pink"]),
        )

        actors = [a for a in sorted(self.current_doc.actors()) if a]
        for act in actors:
            cnt = counts.get(act, 0)
            if cnt > 0:
                menu.add_command(
                    label=f"{act} ({cnt})",
                    command=lambda a=act: self._jump_to_speaker(a),
                )

        narr_cnt = counts.get("", 0)
        if narr_cnt > 0:
            if actors:
                menu.add_separator()
            menu.add_command(
                label=f"(Narration) ({narr_cnt})",
                command=lambda: self._jump_to_speaker(""),
            )

        try:
            x = self.btn_speaker_dropdown.winfo_rootx()
            y = self.btn_speaker_dropdown.winfo_rooty() + self.btn_speaker_dropdown.winfo_height()
            menu.tk_popup(x, y)
        finally:
            menu.grab_release()

    def _jump_to_speaker(self, speaker_name: str) -> Optional[int]:
        """Jump to the next occurrence of speaker_name (wrapping around) without mutating any speaker (U-3)."""
        if not self.current_doc or not self.current_doc.boxes:
            return None

        self._close_speaker_autocomplete()
        matching_indices = [
            i for i, b in enumerate(self.current_doc.boxes) if b.speaker == speaker_name
        ]
        disp = speaker_name if speaker_name else "(Narration)"
        if not matching_indices:
            self.show_toast(f"No boxes found for {disp}.")
            return None

        on_same_speaker = (
            not getattr(self, "is_box0_active", False)
            and 0 <= self.current_box_idx < len(self.current_doc.boxes)
            and self.current_doc.boxes[self.current_box_idx].speaker == speaker_name
        )
        if on_same_speaker:
            next_idx = next((idx for idx in matching_indices if idx > self.current_box_idx), matching_indices[0])
        else:
            next_idx = matching_indices[0]

        self.is_box0_active = False
        self.current_box_idx = next_idx
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            self._focus_continuous_box(next_idx, move_cursor=True)
        else:
            self._update_views()

        occ_pos = matching_indices.index(next_idx) + 1
        occ_total = len(matching_indices)
        self.show_toast(f"Jumped to Box #{next_idx + 1} — {disp} ({occ_pos}/{occ_total})")
        return next_idx

    def _is_widget_in_speaker_popup(self, widget: Optional[tk.Misc]) -> bool:
        """Return True if widget is the speaker autocomplete Toplevel or one of its descendants."""
        popup = getattr(self, "_speaker_popup", None)
        if popup is None or widget is None:
            return False
        try:
            if not popup.winfo_exists():
                return False
        except Exception:
            return False
        cur: Optional[tk.Misc] = widget
        while cur is not None:
            if cur == popup:
                return True
            cur = getattr(cur, "master", None)
        return False

    def _is_speaker_popup_open(self) -> bool:
        popup = getattr(self, "_speaker_popup", None)
        if popup is None:
            return False
        try:
            return bool(popup.winfo_exists())
        except Exception:
            return False

    def _get_speaker_autocomplete_candidates(self, filter_text: str) -> List[Tuple[str, str]]:
        """Build ordered (display_label, commit_value) pairs filtered by prefix then substring."""
        items: List[Tuple[str, str]] = []
        seen_vals: Set[str] = set()
        if self.current_doc:
            for act in sorted(self.current_doc.actors()):
                if act and act not in seen_vals:
                    seen_vals.add(act)
                    items.append((act, act))
        if "{playername}" not in seen_vals and "{0}" not in seen_vals:
            items.append(("{playername}", "{playername}"))
        items.append(("(Narration — Clear Speaker)", ""))

        q = (filter_text or "").strip().lower()
        if not q:
            return items

        prefix_hits: List[Tuple[str, str]] = []
        substr_hits: List[Tuple[str, str]] = []
        for label, val in items:
            lbl_l = label.lower()
            val_l = val.lower()
            if lbl_l.startswith(q) or (val_l and val_l.startswith(q)):
                prefix_hits.append((label, val))
            elif q in lbl_l or (val_l and q in val_l):
                substr_hits.append((label, val))
        return prefix_hits + substr_hits

