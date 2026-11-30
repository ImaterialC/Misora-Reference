# misora.py PART 06/18 | ORIG L6920-L8401/24804 | SHA:dcc7cb5b91ed
# SYMS: L6920:MisoraApp._on_debug_settings_changed, L6933:MisoraApp._sync_debug_menu_states, L6941:MisoraApp._on_open_debug_log_file, L6953:MisoraApp._on_clear_debug_log_file, L6961:MisoraApp._on_speaker_dropdown_clicked, L7011:MisoraApp._jump_to_speaker, L7047:MisoraApp._is_widget_in_speaker_popup, L7064:MisoraApp._is_speaker_popup_open, L7073:MisoraApp._get_speaker_autocomplete_candidates, L7101:MisoraApp._open_speaker_autocomplete, L7151:MisoraApp._get_monitor_work_area, L7188:MisoraApp._refresh_speaker_autocomplete, L7226:MisoraApp._close_speaker_autocomplete, L7247:MisoraApp._on_speaker_focus_in, L7259:MisoraApp._on_speaker_entry_clicked, L7265:MisoraApp._on_speaker_key_release, L7282:MisoraApp._on_speaker_nav_down, L7296:MisoraApp._on_speaker_nav_up, L7310:MisoraApp._on_speaker_enter, L7325:MisoraApp._on_speaker_escape, L7329:MisoraApp._on_speaker_listbox_click, L7337:MisoraApp._accept_speaker_autocomplete_selection, L7358:MisoraApp._restore_speaker_entry_focus, L7378:MisoraApp._on_speaker_focus_out, L7389:MisoraApp._on_speaker_focus_out_deferred, L7402:MisoraApp._on_speaker_virtual_edit, L7408:MisoraApp._assign_speaker_to_current_box, L7414:MisoraApp._append_speaker_attribute, L7421:MisoraApp._prompt_append_speaker_attribute, L7462:MisoraApp._is_widget_packed, L7469:MisoraApp._on_toggle_line_numbers, L7522:MisoraApp._on_toggle_column_ruler, L7554:MisoraApp._update_gutter_clean, L7569:MisoraApp._sync_continuous_gutter_scroll, L7577:MisoraApp._on_continuous_vscroll, L7586:MisoraApp._highlight_secret_whitespace, L7596:MisoraApp._shortcut_wrap, L7600:MisoraApp._shortcut_undo, L7604:MisoraApp._shortcut_redo, L7608:MisoraApp._set_ribbon_colors, L7619:MisoraApp._apply_active_ribbon_color, L7623:MisoraApp._apply_active_ribbon_gradient, L7628:MisoraApp.on_open_color_picker, L7643:MisoraApp.apply_ngui_wrapper, L7666:MisoraApp._sync_preview_toggle_availability, L7683:MisoraApp._update_top_header_title, L7695:MisoraApp._on_toggle_ngui_ribbon, L7714:MisoraApp._on_dialogue_preview_configure, L7725:MisoraApp._hide_dialogue_preview_and_restore_editor, L7736:MisoraApp._render_dialogue_preview_frame, L7874:MisoraApp._on_toggle_preview_compiled, L7940:MisoraApp._get_or_create_compiled_style_tag, L7976:MisoraApp._insert_compiled_ngui_text, L8114:MisoraApp._build_side_drawer, L8178:MisoraApp._build_customize_tab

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

    def _open_speaker_autocomplete(self) -> None:
        """Open or refresh the lightweight Google-style speaker autocomplete popup beneath entry_speaker."""
        if getattr(self, "_destroyed", False):
            return
        if getattr(self, "is_box0_active", False) or not self.current_doc or not self.current_doc.boxes:
            return
        if not hasattr(self, "entry_speaker") or not self.entry_speaker.winfo_exists():
            return
        if str(self.entry_speaker.cget("state")) == "disabled":
            return

        if not self._is_speaker_popup_open():
            t = self.theme
            editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
            hl_fg = best_contrast_fg(t["highlight_bg"], t["misora_pink"], "#ffffff")

            popup = tk.Toplevel(self)
            popup.withdraw()
            popup.overrideredirect(True)
            popup.transient(self)
            popup.configure(bg=t["border"], bd=1, relief="solid")

            lb = tk.Listbox(
                popup,
                exportselection=False,
                activestyle="none",
                bd=0,
                highlightthickness=0,
                bg=t["bg_editor"],
                fg=editor_fg,
                selectbackground=t["highlight_bg"],
                selectforeground=hl_fg,
                font=("Segoe UI", 9),
                cursor="hand2",
            )
            lb.pack(fill="both", expand=True, padx=1, pady=1)
            lb.bind("<ButtonRelease-1>", lambda e: self._on_speaker_listbox_click(e))
            lb.bind("<Return>", lambda e: self._accept_speaker_autocomplete_selection())
            lb.bind("<KP_Enter>", lambda e: self._accept_speaker_autocomplete_selection())
            lb.bind("<Escape>", self._on_speaker_escape)
            lb.bind("<FocusOut>", self._on_speaker_focus_out)

            self._speaker_popup = popup
            self._speaker_listbox = lb
            self._speaker_popup_navigated = False
            self._speaker_ac_user_typed = False
            self._speaker_ac_initial_text = self.speaker_var.get()

        self._refresh_speaker_autocomplete()

    def _get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]:
        """Return (work_left, work_top, work_right, work_bottom) for the monitor containing (x, y)."""
        if sys.platform == "win32" and hasattr(ctypes, "windll"):
            try:
                class _RECT(ctypes.Structure):
                    _fields_ = [
                        ("left", ctypes.c_long),
                        ("top", ctypes.c_long),
                        ("right", ctypes.c_long),
                        ("bottom", ctypes.c_long),
                    ]

                class _MONITORINFO(ctypes.Structure):
                    _fields_ = [
                        ("cbSize", ctypes.c_ulong),
                        ("rcMonitor", _RECT),
                        ("rcWork", _RECT),
                        ("dwFlags", ctypes.c_ulong),
                    ]

                pt = wintypes.POINT(int(x), int(y))
                hmon = ctypes.windll.user32.MonitorFromPoint(pt, 2)  # MONITOR_DEFAULTTONEAREST = 2
                if hmon:
                    mi = _MONITORINFO()
                    mi.cbSize = ctypes.sizeof(_MONITORINFO)
                    if ctypes.windll.user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
                        r = mi.rcWork
                        return (int(r.left), int(r.top), int(r.right), int(r.bottom))
            except Exception:
                pass
        try:
            sw = int(self.winfo_screenwidth() or 1920)
            sh = int(self.winfo_screenheight() or 1080)
        except Exception:
            sw, sh = 1920, 1080
        return (0, 0, sw, sh)

    def _refresh_speaker_autocomplete(self) -> None:
        """Populate and position the speaker autocomplete listbox for current filter text."""
        if not self._is_speaker_popup_open():
            return
        popup = self._speaker_popup
        lb = self._speaker_listbox
        if popup is None or lb is None or not lb.winfo_exists():
            return

        cur_txt = self.speaker_var.get() if getattr(self, "_speaker_ac_user_typed", False) else ""
        candidates = self._get_speaker_autocomplete_candidates(cur_txt)
        if not candidates:
            self._close_speaker_autocomplete()
            return

        self._speaker_popup_items = candidates
        lb.delete(0, tk.END)
        for label, _val in candidates:
            lb.insert(tk.END, label)
        lb.config(height=min(8, max(1, len(candidates))))
        self._speaker_popup_navigated = False

        try:
            self.entry_speaker.update_idletasks()
            raw_x = int(self.entry_speaker.winfo_rootx())
            raw_y = int(self.entry_speaker.winfo_rooty() + self.entry_speaker.winfo_height() + 1)
            w = max(220, int(self.entry_speaker.winfo_width()))
            row_h = 20
            h = min(8, len(candidates)) * row_h + 6
            work_left, work_top, work_right, work_bottom = self._get_monitor_work_area(raw_x, raw_y)
            x = max(work_left, min(raw_x, work_right - w))
            y = max(work_top, min(raw_y, work_bottom - h))
            popup.geometry(f"{w}x{h}+{x}+{y}")
            popup.deiconify()
            popup.lift()
        except Exception:
            pass

    def _close_speaker_autocomplete(self) -> None:
        """Destroy speaker autocomplete popup safely if open."""
        if getattr(self, "_speaker_focus_out_after_id", None):
            try:
                self.after_cancel(self._speaker_focus_out_after_id)
            except Exception:
                pass
            self._speaker_focus_out_after_id = None
        popup = getattr(self, "_speaker_popup", None)
        self._speaker_popup = None
        self._speaker_listbox = None
        self._speaker_popup_items = []
        self._speaker_popup_navigated = False
        if popup is not None:
            try:
                if popup.winfo_exists():
                    popup.withdraw()       # Release overrideredirect from Win32 focus chain
                    popup.destroy()
            except Exception:
                pass

    def _on_speaker_focus_in(self) -> None:
        if getattr(self, "_suppress_speaker_popup", False):
            self._suppress_speaker_popup = False
            return
        if getattr(self, "_speaker_focus_out_after_id", None):
            try:
                self.after_cancel(self._speaker_focus_out_after_id)
            except Exception:
                pass
            self._speaker_focus_out_after_id = None
        self._open_speaker_autocomplete()

    def _on_speaker_entry_clicked(self) -> None:
        if getattr(self, "_destroyed", False):
            return
        if not self._is_speaker_popup_open():
            self._open_speaker_autocomplete()

    def _on_speaker_key_release(self, event: Optional[tk.Event]) -> None:
        """Filter autocomplete live without committing to AST on KeyRelease (U-3, U-4)."""
        keysym = getattr(event, "keysym", "") if event is not None else ""
        if keysym in (
            "Up", "Down", "Left", "Right", "Home", "End",
            "Return", "KP_Enter", "Escape", "Tab",
            "Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R",
        ):
            return
        if not getattr(self, "_speaker_ac_user_typed", False):
            if self.speaker_var.get() != getattr(self, "_speaker_ac_initial_text", ""):
                self._speaker_ac_user_typed = True
        if not self._is_speaker_popup_open():
            self._open_speaker_autocomplete()
        else:
            self._refresh_speaker_autocomplete()

    def _on_speaker_nav_down(self, _event: Optional[tk.Event] = None) -> str:
        if not self._is_speaker_popup_open():
            self._open_speaker_autocomplete()
        lb = getattr(self, "_speaker_listbox", None)
        if lb is not None and lb.winfo_exists() and lb.size() > 0:
            sel = lb.curselection()
            idx = (sel[0] + 1) % lb.size() if sel else 0
            lb.selection_clear(0, tk.END)
            lb.selection_set(idx)
            lb.activate(idx)
            lb.see(idx)
            self._speaker_popup_navigated = True
        return "break"

    def _on_speaker_nav_up(self, _event: Optional[tk.Event] = None) -> str:
        if not self._is_speaker_popup_open():
            return "break"
        lb = getattr(self, "_speaker_listbox", None)
        if lb is not None and lb.winfo_exists() and lb.size() > 0:
            sel = lb.curselection()
            idx = (sel[0] - 1) % lb.size() if sel else lb.size() - 1
            lb.selection_clear(0, tk.END)
            lb.selection_set(idx)
            lb.activate(idx)
            lb.see(idx)
            self._speaker_popup_navigated = True
        return "break"

    def _on_speaker_enter(self, _event: Optional[tk.Event] = None) -> str:
        lb = getattr(self, "_speaker_listbox", None)
        if (
            self._is_speaker_popup_open()
            and getattr(self, "_speaker_popup_navigated", False)
            and lb is not None
            and lb.winfo_exists()
            and lb.curselection()
        ):
            self._accept_speaker_autocomplete_selection()
        else:
            self._close_speaker_autocomplete()
            self._commit_speaker_edit(source="keyboard")
        return "break"

    def _on_speaker_escape(self, _event: Optional[tk.Event] = None) -> str:
        self._close_speaker_autocomplete()
        return "break"

    def _on_speaker_listbox_click(self, event: tk.Event) -> None:
        lb = getattr(self, "_speaker_listbox", None)
        if lb is not None and lb.winfo_exists() and lb.size() > 0:
            idx = lb.nearest(event.y)
            lb.selection_clear(0, tk.END)
            lb.selection_set(idx)
        self._accept_speaker_autocomplete_selection()

    def _accept_speaker_autocomplete_selection(self) -> Optional[str]:
        lb = getattr(self, "_speaker_listbox", None)
        items = getattr(self, "_speaker_popup_items", [])
        chosen_val: Optional[str] = None
        if lb is not None and lb.winfo_exists() and items:
            sel = lb.curselection()
            idx = sel[0] if sel else 0
            if 0 <= idx < len(items):
                chosen_val = items[idx][1]
        self._close_speaker_autocomplete()
        if chosen_val is not None:
            self.speaker_var.set(chosen_val)
            self._commit_speaker_edit(source="autocomplete")
            # Deferred focus restoration: on Windows, destroying an overrideredirect(True)
            # Toplevel mid-click breaks Win32 focus/capture; immediate focus_set() fails.
            # Set suppress flag NOW (before the deferred callback) to prevent _on_speaker_focus_in
            # from reopening the popup when focus returns to entry_speaker.
            self._suppress_speaker_popup = True
            self.after_idle(self._restore_speaker_entry_focus)
        return "break"

    def _restore_speaker_entry_focus(self) -> None:
        """Deferred focus restoration for entry_speaker after autocomplete selection.

        Called via after_idle() so the Win32 window manager has processed the
        overrideredirect Toplevel destruction before we attempt to reclaim focus.
        Uses focus_force() (not focus_set()) for reliable OS-level focus acquisition
        on Windows after an overrideredirect popup was destroyed mid-click.
        """
        if getattr(self, "_destroyed", False):
            return
        if not hasattr(self, "entry_speaker") or not self.entry_speaker.winfo_exists():
            return
        if str(self.entry_speaker.cget("state")) == "disabled":
            return
        try:
            self.entry_speaker.focus_force()
            self.entry_speaker.icursor("end")
        except Exception:
            pass

    def _on_speaker_focus_out(self, _event: Optional[tk.Event] = None) -> None:
        """Defer FocusOut briefly so focus moving into our own autocomplete popup does not commit prematurely."""
        if getattr(self, "_destroyed", False):
            return
        if getattr(self, "_speaker_focus_out_after_id", None):
            try:
                self.after_cancel(self._speaker_focus_out_after_id)
            except Exception:
                pass
        self._speaker_focus_out_after_id = self.after(20, self._on_speaker_focus_out_deferred)

    def _on_speaker_focus_out_deferred(self) -> None:
        self._speaker_focus_out_after_id = None
        if getattr(self, "_destroyed", False):
            return
        try:
            focused = self.focus_get()
        except Exception:
            focused = None
        if focused == getattr(self, "entry_speaker", None) or self._is_widget_in_speaker_popup(focused):
            return
        self._close_speaker_autocomplete()
        self._commit_speaker_edit(source="focus_out")

    def _on_speaker_virtual_edit(self) -> None:
        """Commit virtual Cut/Paste edits on entry_speaker (Rule 11) and refresh popup if open."""
        self._commit_speaker_edit(source="virtual")
        if self._is_speaker_popup_open():
            self._refresh_speaker_autocomplete()

    def _assign_speaker_to_current_box(self, new_speaker: str) -> None:
        if getattr(self, "is_box0_active", False):
            return
        self.speaker_var.set(new_speaker)
        self._commit_speaker_edit(source="menu")

    def _append_speaker_attribute(self, attr_suffix: str) -> None:
        cur = self.speaker_var.get().strip()
        new_val = f"{cur}{attr_suffix}" if cur else attr_suffix
        self.speaker_var.set(new_val)
        self._on_speaker_edited()
        self.show_toast(f"Updated speaker: {new_val}")

    def _prompt_append_speaker_attribute(self) -> None:
        """Modal prompt to append a custom attribute/variant to current speaker."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Append Speaker Attribute")
        dlg.geometry("380x150")
        dlg.resizable(False, False)
        dlg.transient(self)
        dlg.grab_set()
        dlg.configure(bg=t["bg_panel"])
        apply_window_icon(dlg)

        tk.Label(dlg, text="Enter Attribute (e.g. （サマー） or (Summer)):", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=best_contrast_fg(t["bg_panel"])).pack(padx=14, pady=(14, 6), anchor="w")
        var_attr = tk.StringVar(master=dlg, value="（サマー）")
        ent = tk.Entry(dlg, textvariable=var_attr, font=("Segoe UI", 10), bg=t["bg_editor"], fg=best_contrast_fg(t["bg_editor"]))
        ent.pack(fill="x", padx=14, pady=4)
        ent.focus_set()
        ent.select_range(0, tk.END)

        btn_row = tk.Frame(dlg, bg=t["bg_panel"])
        btn_row.pack(fill="x", padx=14, pady=10)

        def _safe_close(_e: Optional[tk.Event] = None):
            safe_grab_release(dlg)
            dlg.destroy()

        def _commit():
            val = var_attr.get().strip()
            if val:
                self._append_speaker_attribute(val)
            _safe_close()

        dlg.protocol("WM_DELETE_WINDOW", _safe_close)
        dlg.bind("<Escape>", _safe_close)
        ent.bind("<Return>", lambda e: _commit())
        ttk.Button(btn_row, text="Append", style="Pink.TButton", command=_commit).pack(side="right", padx=(4, 0))
        ttk.Button(btn_row, text="Cancel", style="TButton", command=_safe_close).pack(side="right")

    # -------------------------------------------------------------------------
    # Line Numbers Gutter & Column Ruler Synchronization (#12)
    # -------------------------------------------------------------------------
    @staticmethod
    def _is_widget_packed(w: tk.Widget) -> bool:
        try:
            return bool(w.pack_info())
        except Exception:
            return False

    def _on_toggle_line_numbers(self) -> None:
        """Toggle line number gutter visibility with safe layout anchoring."""
        visible = bool(self.var_show_line_numbers.get())
        self.show_line_numbers = visible

        # Clean View gutter
        if hasattr(self, "gutter_clean"):
            if visible:
                if hasattr(self, "txt_dialogue") and not self._is_widget_packed(self.gutter_clean):
                    try:
                        self.gutter_clean.pack(before=self.txt_dialogue, side="left", fill="y", padx=(0, 2))
                    except Exception:
                        self.gutter_clean.pack(side="left", fill="y", padx=(0, 2))
                self._update_gutter_clean()
            else:
                if self._is_widget_packed(self.gutter_clean):
                    self.gutter_clean.pack_forget()

        # Continuous View card gutters
        if hasattr(self, "_card_widgets"):
            for idx, cdata in self._card_widgets.items():
                gutter = cdata.get("gutter")
                txt = cdata.get("txt")
                if gutter and txt:
                    if visible:
                        if not self._is_widget_packed(gutter):
                            try:
                                gutter.pack(before=txt, side="left", fill="y", padx=(0, 2))
                            except Exception:
                                gutter.pack(side="left", fill="y", padx=(0, 2))
                    else:
                        if self._is_widget_packed(gutter):
                            gutter.pack_forget()

        # Plain text fallback gutter
        if hasattr(self, "gutter_cont") and hasattr(self, "txt_continuous"):
            if visible and self._is_widget_packed(self.txt_continuous) and not self._is_widget_packed(self.gutter_cont):
                try:
                    self.gutter_cont.pack(before=self.txt_continuous, side="left", fill="y", padx=(0, 2))
                except Exception:
                    self.gutter_cont.pack(side="left", fill="y", padx=(0, 2))
            elif not visible and self._is_widget_packed(self.gutter_cont):
                self.gutter_cont.pack_forget()

        if hasattr(self, "cont_canvas"):
            self.cont_canvas.configure(scrollregion=self.cont_canvas.bbox("all"))
        if hasattr(self, "gd_inner"):
            self.gd_inner.update_idletasks()
            self._sync_gd_scroll_bounds()
        self._redraw_pixel_rulers()
        self.show_toast(f"Line numbers {'enabled' if visible else 'hidden'}")
        self._save_user_prefs(silent=True)

    def _on_toggle_column_ruler(self) -> None:
        """Toggle column ruler visibility with safe layout anchoring."""
        visible = bool(self.var_show_column_ruler.get())
        self.show_column_ruler = visible
        if hasattr(self, "ruler_clean"):
            if visible:
                if hasattr(self, "clean_editor_row") and not self._is_widget_packed(self.ruler_clean):
                    try:
                        self.ruler_clean.pack(before=self.clean_editor_row, side="top", fill="x", pady=(0, 2))
                    except Exception:
                        self.ruler_clean.pack(side="top", fill="x", pady=(0, 2))
            else:
                if self._is_widget_packed(self.ruler_clean):
                    self.ruler_clean.pack_forget()
        if hasattr(self, "ruler_cont"):
            if visible:
                if hasattr(self, "cont_editor_row") and not self._is_widget_packed(self.ruler_cont):
                    try:
                        self.ruler_cont.pack(before=self.cont_editor_row, side="top", fill="x", padx=8, pady=(2, 2))
                    except Exception:
                        self.ruler_cont.pack(side="top", fill="x", padx=8, pady=(2, 2))
            else:
                if self._is_widget_packed(self.ruler_cont):
                    self.ruler_cont.pack_forget()
        if hasattr(self, "gd_inner"):
            self.gd_inner.update_idletasks()
            self._sync_gd_scroll_bounds()
        if visible:
            self._redraw_pixel_rulers()
        self.show_toast(f"Column ruler {'enabled' if visible else 'hidden'}")
        self._save_user_prefs(silent=True)

    def _update_gutter_clean(self) -> None:
        """Update line numbers in clean dialogue view gutter."""
        if not hasattr(self, "gutter_clean"):
            return
        try:
            total_lines = int(self.txt_dialogue.index("end-1c").split(".")[0])
            numbers = "\n".join(f"{i:>2} " for i in range(1, max(1, total_lines) + 1))
            self.gutter_clean.config(state="normal")
            self.gutter_clean.delete("1.0", tk.END)
            self.gutter_clean.insert("1.0", numbers)
            self._apply_gutter_overflow_tag(self.gutter_clean)
            self.gutter_clean.config(state="disabled")
        except Exception:
            pass

    def _sync_continuous_gutter_scroll(self, *args) -> None:
        """Keep line number gutter perfectly scrolled in lockstep with continuous text."""
        if hasattr(self, "gutter_cont") and self.show_line_numbers:
            try:
                self.gutter_cont.yview_moveto(args[0])
            except Exception:
                pass

    def _on_continuous_vscroll(self, *args) -> None:
        """Handle vertical scrollbar motion for both text and gutter."""
        try:
            self.txt_continuous.yview(*args)
            if hasattr(self, "gutter_cont") and self.show_line_numbers:
                self.gutter_cont.yview(*args)
        except Exception:
            pass

    def _highlight_secret_whitespace(self, text_widget: tk.Text) -> None:
        """Clear any residual whitespace highlighting to prevent visual artifacts."""
        try:
            text_widget.tag_remove("secret_whitespace", "1.0", tk.END)
        except Exception:
            pass

    # -------------------------------------------------------------------------
    # NGUI Attributes Ribbon Actions & Compiled Preview Compiler
    # -------------------------------------------------------------------------
    def _shortcut_wrap(self, open_tag: str, close_tag: str) -> str:
        self.apply_ngui_wrapper(open_tag, close_tag)
        return "break"

    def _shortcut_undo(self) -> str:
        self.on_undo()
        return "break"

    def _shortcut_redo(self) -> str:
        self.on_redo()
        return "break"

    def _set_ribbon_colors(self, primary_hex: str, secondary_hex: str) -> None:
        if HEX_COLOR_RE.match(primary_hex):
            self._active_ngui_color = primary_hex.lower()
            if hasattr(self, "btn_ribbon_swatch"):
                self.btn_ribbon_swatch.configure(
                    bg=self._active_ngui_color,
                    activebackground=self._active_ngui_color,
                )
        if HEX_COLOR_RE.match(secondary_hex):
            self._active_ngui_grad_end = secondary_hex.lower()

    def _apply_active_ribbon_color(self) -> None:
        code = self._active_ngui_color[1:].upper()
        self.apply_ngui_wrapper(f"[{code}]", "[-]")

    def _apply_active_ribbon_gradient(self) -> None:
        c0 = self._active_ngui_color[1:].upper()
        c1 = self._active_ngui_grad_end[1:].upper()
        self.apply_ngui_wrapper(f"[{c0}-{c1}]", "[-]")

    def on_open_color_picker(self) -> None:
        self.logger.info(
            "UI / Theme / Config",
            f"Opening NGUI Color & Gradient Picker (primary={self._active_ngui_color}, secondary={self._active_ngui_grad_end})",
        )
        if self._color_picker_win is not None and self._color_picker_win.winfo_exists():
            self._color_picker_win.lift()
            self._color_picker_win.focus_set()
            return
        self._color_picker_win = NguiColorPickerPopup(
            self,
            primary_hex=self._active_ngui_color,
            secondary_hex=self._active_ngui_grad_end,
        )

    def apply_ngui_wrapper(self, open_tag: str, close_tag: str, default_inner: str = "") -> None:
        """Ensure Raw Edit mode is active, then wrap selection or insert NGUI tags at caret."""
        if not getattr(self, "is_box0_active", False) and self.current_doc and self.is_box_locked(self.current_box_idx):
            self.show_toast(f"Box #{self.current_box_idx + 1} is locked.")
            return

        if self.var_preview_compiled.get():
            self.var_preview_compiled.set(False)
            self._update_views()
        if self.var_continuous_view.get() and self.current_doc:
            self.var_continuous_view.set(False)
            self._on_toggle_continuous_view()
        if self.var_continuous_view.get() and self.current_doc:
            self.var_continuous_view.set(False)
            self._on_toggle_continuous_view()
        cur_target = self._get_active_text_widget()
        if cur_target not in getattr(self, "_qe_seg_widgets", ()):
            self._flush_quick_edit_session()
        self._insert_text_wrapper(open_tag, close_tag, default_inner=default_inner)
        target = self._get_active_text_widget()
        if target:
            self._commit_widget_edit(target)

    def _sync_preview_toggle_availability(self) -> None:
        """Disable Preview toggle in All Script mode (U-05); keep enabled in Dialogue mode."""
        is_cont = bool(getattr(self, "var_continuous_view", None) and self.var_continuous_view.get())
        if is_cont and getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
            self.var_preview_compiled.set(False)
        target_state = "disabled" if is_cont else "normal"
        if hasattr(self, "cb_compiled") and self.cb_compiled.winfo_exists():
            try:
                self.cb_compiled.config(state=target_state)
            except Exception:
                pass
        if hasattr(self, "view_menu") and getattr(self, "_idx_view_preview", None) is not None:
            try:
                self.view_menu.entryconfig(self._idx_view_preview, state=target_state)
            except Exception:
                pass

    def _update_top_header_title(self) -> None:
        """Update top view header title according to active view and preview modes (U-05)."""
        if not hasattr(self, "lbl_gd_title"):
            return
        is_cont = bool(getattr(self, "var_continuous_view", None) and self.var_continuous_view.get())
        is_prev = bool(getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get())
        if is_cont:
            title = "All Script"
        else:
            title = "Dialogue Preview" if is_prev else "Dialogue"
        self.lbl_gd_title.config(text=title)

    def _on_toggle_ngui_ribbon(self) -> None:
        """Toggle visibility of the NGUI formatting ribbon docked in ribbon_actions_row (FEAT-04, U12)."""
        if not hasattr(self, "ribbon_frame"):
            return
        if self.var_show_ngui_ribbon.get():
            if hasattr(self, "ribbon_actions_row") and self.ribbon_actions_row.winfo_exists():
                if not self._is_widget_packed(self.ribbon_actions_row):
                    if hasattr(self, "speaker_view_row") and self._is_widget_packed(self.speaker_view_row):
                        self.ribbon_actions_row.pack(fill="x", padx=6, pady=(0, 4), after=self.speaker_view_row)
                    else:
                        self.ribbon_actions_row.pack(fill="x", padx=6, pady=(0, 4))
            if not self._is_widget_packed(self.ribbon_frame):
                self.ribbon_frame.pack(side="left", padx=(0, 4))
        else:
            self.ribbon_frame.pack_forget()
            if hasattr(self, "ribbon_actions_row") and self.ribbon_actions_row.winfo_exists():
                self.ribbon_actions_row.pack_forget()
        self._save_user_prefs(silent=True)

    def _on_dialogue_preview_configure(self, event: Optional[tk.Event] = None) -> None:
        """Keep Dialogue Preview scrollregion synced on resize without accumulating canvas items."""
        if not hasattr(self, "dialogue_preview_canvas") or not self.dialogue_preview_canvas.winfo_exists():
            return
        try:
            bbox = self.dialogue_preview_canvas.bbox("all")
            if bbox:
                self.dialogue_preview_canvas.configure(scrollregion=bbox)
        except Exception:
            pass

    def _hide_dialogue_preview_and_restore_editor(self) -> None:
        """Hide Dialogue Preview canvas and restore ruler_clean above clean_editor_row in exact pack order."""
        if hasattr(self, "dialogue_preview_canvas") and self._is_widget_packed(self.dialogue_preview_canvas):
            self.dialogue_preview_canvas.pack_forget()
        if hasattr(self, "clean_editor_row") and not self._is_widget_packed(self.clean_editor_row):
            if self.show_column_ruler and hasattr(self, "ruler_clean"):
                if self._is_widget_packed(self.ruler_clean):
                    self.ruler_clean.pack_forget()
                self.ruler_clean.pack(side="top", fill="x", pady=(0, 2))
            self.clean_editor_row.pack(fill="both", expand=True)

    def _render_dialogue_preview_frame(self, speaker: str, raw_text: str) -> None:
        """Render clean-room Pillow Priconne-style dialogue frame on single Canvas + embedded read-only Text."""
        if not hasattr(self, "dialogue_preview_canvas") or not self.dialogue_preview_canvas.winfo_exists():
            return

        canvas = self.dialogue_preview_canvas
        txt_w = self.txt_dialogue_preview
        t = self.theme
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))

        canvas.configure(bg=t["bg_panel"])
        canvas.delete("preview_frame")
        canvas.delete("preview_nameplate")
        if hasattr(self, "_dialogue_preview_images"):
            self._dialogue_preview_images.clear()
        else:
            self._dialogue_preview_images = []

        metrics = self._measure_dialogue_metrics(raw_text)
        f = self._get_dialogue_measure_font()
        safe_w = metrics["safe_w"]
        line_h = max(16, int(f.metrics("linespace") or 18) + 4)
        safe_h = line_h * 3

        pad_x = 18
        pad_y = 12
        arrow_safe_zone = 28
        frame_x = 12
        frame_y = 26
        frame_w = safe_w + pad_x * 2 + arrow_safe_zone
        frame_h = safe_h + pad_y * 2

        cream_bg = "#F8F6F0"
        outer_gold = "#C8A86B"
        inner_rim = "#FFFFFF"
        plate_bg = "#C24270"
        plate_fg = best_contrast_fg(plate_bg, "#FFFFFF", "#1A1A1A")
        text_fg = best_contrast_fg(cream_bg, "#333333", "#1A1A1A")
        arrow_fg = "#FF6B9E"

        # Clean-room Pillow rounded capsule (zero AtlasAdv sprites; NO-02)
        cap_img = get_dialogue_capsule_image(
            frame_w, frame_h,
            fill_hex=cream_bg, border_hex=outer_gold, inner_rim_hex=inner_rim,
            radius=16, master=canvas,
        )
        if cap_img is not None:
            self._dialogue_preview_images.append(cap_img)
            canvas.create_image(frame_x, frame_y, image=cap_img, anchor="nw", tags=("preview_frame", "preview_capsule"))
        else:
            canvas.create_rectangle(
                frame_x, frame_y, frame_x + frame_w, frame_y + frame_h,
                fill=cream_bg, outline=outer_gold, width=2, tags=("preview_frame", "preview_capsule"),
            )

        # Subtle safe-area bottom guide inside capsule (ensures >=3 preview_frame items even for narration)
        canvas.create_line(
            frame_x + pad_x, frame_y + frame_h - 4,
            frame_x + frame_w - pad_x, frame_y + frame_h - 4,
            fill="#EAE4D7", width=1, tags="preview_frame",
        )

        # Name plate ONLY when speaker is non-empty (narration has NO nameplate)
        sp_clean = (speaker or "").strip()
        if sp_clean:
            plate_w = max(96, int(f.measure(sp_clean)) + 28)
            plate_h = 24
            plate_x1 = frame_x + 16
            plate_y1 = frame_y - 14
            plate_img = get_dialogue_nameplate_image(
                plate_w, plate_h, fill_hex=plate_bg, border_hex=outer_gold, radius=10, master=canvas,
            )
            if plate_img is not None:
                self._dialogue_preview_images.append(plate_img)
                canvas.create_image(
                    plate_x1, plate_y1, image=plate_img, anchor="nw",
                    tags=("preview_frame", "preview_nameplate"),
                )
            else:
                canvas.create_rectangle(
                    plate_x1, plate_y1, plate_x1 + plate_w, plate_y1 + plate_h,
                    fill=plate_bg, outline=outer_gold, width=1,
                    tags=("preview_frame", "preview_nameplate"),
                )
            canvas.create_text(
                plate_x1 + plate_w // 2, plate_y1 + plate_h // 2,
                text=sp_clean, fill=plate_fg, font=(d_fam, max(8, d_sz - 1), "bold"),
                tags=("preview_frame", "preview_nameplate"),
            )

        # Anti-aliased pink downward triangle with white outline at bottom-right safe corner
        tri_img = get_dialogue_triangle_image(size=16, fill_hex=arrow_fg, outline_hex="#FFFFFF", master=canvas)
        if tri_img is not None:
            self._dialogue_preview_images.append(tri_img)
            canvas.create_image(
                frame_x + frame_w - 18, frame_y + frame_h - 14,
                image=tri_img, anchor="center", tags=("preview_frame", "preview_arrow"),
            )
        else:
            canvas.create_text(
                frame_x + frame_w - 16, frame_y + frame_h - 12,
                text="▼", fill=arrow_fg, font=(d_fam, max(8, d_sz - 2), "bold"),
                tags=("preview_frame", "preview_arrow"),
            )

        # Keep embedded Text strictly inside inner safe zone so it never overlaps ▼ or right/bottom gold border (U-19)
        max_px = max(safe_w, max((ln["pixel_width"] for ln in metrics["lines"]), default=0))
        line_cnt = max(3, metrics["line_count"])
        max_inner_w = max(40, frame_w - pad_x - arrow_safe_zone - 6)
        win_w = min(max_px + 24, max_inner_w)
        max_inner_h = max(24, frame_h - pad_y * 2 - 2)
        txt_x = frame_x + pad_x
        txt_y = frame_y + pad_y

        txt_w.config(state="normal")
        txt_w.configure(
            wrap="none",
            height=min(line_cnt, max(3, max_inner_h // max(1, line_h))),
            font=(d_fam, d_sz),
            bg=cream_bg,
            fg=text_fg,
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
        )
        txt_w.delete("1.0", tk.END)
        self._configure_editor_rich_tags(txt_w, d_fam, d_sz)
        self._insert_compiled_ngui_text(txt_w, "1.0", raw_text)
        txt_w.config(state="disabled")

        canvas.coords(self._dialogue_preview_win, txt_x, txt_y)
        canvas.itemconfigure(self._dialogue_preview_win, width=win_w, height=max_inner_h)
        canvas.tag_raise(self._dialogue_preview_win)

        total_w = frame_x + frame_w + 16
        total_h = frame_y + frame_h + 16
        canvas.configure(width=total_w, height=total_h, scrollregion=(0, 0, total_w, total_h))

    def _on_toggle_preview_compiled(self) -> None:
        """Toggle between editable raw NGUI tags and compiled Dialogue Preview (U-05: disabled in All Script)."""
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            if getattr(self, "var_preview_compiled", None):
                self.var_preview_compiled.set(False)
            self._sync_preview_toggle_availability()
            self._update_top_header_title()
            self.lbl_status.config(text="All Script presents one clean read-only view (Preview is for Dialogue mode).")
            return
        self._flush_quick_edit_session()
        if self.var_preview_compiled.get():
            if hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists():
                try:
                    caret = self.txt_dialogue.index("insert")
                except tk.TclError:
                    caret = "1.0"
                try:
                    sel_range = (
                        self.txt_dialogue.index("sel.first"),
                        self.txt_dialogue.index("sel.last"),
                    )
                except tk.TclError:
                    sel_range = None
                try:
                    y_top = float(self.txt_dialogue.yview()[0])
                except Exception:
                    y_top = 0.0
                self._preview_saved_editor_state = (
                    self.current_file_path,
                    self.current_box_idx,
                    getattr(self, "is_box0_active", False),
                    caret,
                    sel_range,
                    y_top,
                )
            self.lbl_status.config(
                text="Compiled Attribute Preview ON (read-only) — uncheck 'Compiled' to edit raw tags."
            )
        else:
            self.lbl_status.config(
                text="Raw NGUI Tag Edit Mode active."
            )
        self._update_top_header_title()
        self._update_views()

        if not self.var_preview_compiled.get():
            saved = getattr(self, "_preview_saved_editor_state", None)
            self._preview_saved_editor_state = None
            if (
                saved
                and hasattr(self, "txt_dialogue")
                and self.txt_dialogue.winfo_exists()
                and saved[0] == self.current_file_path
                and saved[1] == self.current_box_idx
                and saved[2] == getattr(self, "is_box0_active", False)
            ):
                _, _, _, caret, sel_range, y_top = saved
                try:
                    self.txt_dialogue.mark_set("insert", caret)
                    if sel_range:
                        self.txt_dialogue.tag_remove("sel", "1.0", tk.END)
                        self.txt_dialogue.tag_add("sel", sel_range[0], sel_range[1])
                    self.txt_dialogue.yview_moveto(y_top)
                except tk.TclError:
                    pass

    def _get_or_create_compiled_style_tag(
        self,
        widget: tk.Text,
        bold: bool,
        italic: bool,
        underline: bool,
        strike: bool,
        sub_mode: int,
        fg_color: Optional[str],
        font_scale: float = 1.0,
    ) -> str:
        """Return a cached Tkinter tag name configured with the requested compiled NGUI style."""
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        eff_sz = max(7, d_sz - 2) if sub_mode != 0 else d_sz
        if font_scale != 1.0:
            eff_sz = max(7, int(round(eff_sz * font_scale)))
        eff_offset = -3 if sub_mode < 0 else (4 if sub_mode > 0 else 0)
        color_key = fg_color.lower() if fg_color else "default"
        tag_name = f"cstyle_{int(bold)}_{int(italic)}_{int(underline)}_{int(strike)}_{sub_mode}_{color_key}_{d_fam}_{eff_sz}"

        if tag_name not in widget.tag_names():
            weight = "bold" if bold else "normal"
            slant = "italic" if italic else "roman"
            font_tuple = (d_fam, eff_sz, weight, slant)
            cfg: Dict[str, Any] = {
                "font": font_tuple,
                "underline": underline,
                "overstrike": strike,
                "offset": eff_offset,
            }
            if fg_color:
                cfg["foreground"] = fg_color
            widget.tag_configure(tag_name, **cfg)
        return tag_name

    def _insert_compiled_ngui_text(
        self,
        widget: tk.Text,
        insert_pos: str,
        raw_text: str,
        base_tags: Tuple[str, ...] = (),
    ) -> None:
        """Parse NGUI/Priconne markup in `raw_text` and insert compiled rich text into `widget`."""
        mark_name = f"_compile_ins_{id(widget)}"
        widget.mark_set(mark_name, insert_pos)
        widget.mark_gravity(mark_name, tk.RIGHT)

        bold = False
        italic = False
        underline = False
        strike = False
        sub_mode = 0
        font_scale = 1.0
        color_stack: List[Tuple[str, Optional[str]]] = []

        def emit_styled_run(chunk: str) -> None:
            if not chunk:
                return
            chunk = chunk.replace("\\n", "\n")
            if not color_stack:
                st = self._get_or_create_compiled_style_tag(
                    widget, bold, italic, underline, strike, sub_mode, None, font_scale
                )
                widget.insert(mark_name, chunk, base_tags + (st,))
                return

            top_hex, bot_hex = color_stack[-1]
            if not bot_hex or len(chunk) <= 1:
                st = self._get_or_create_compiled_style_tag(
                    widget, bold, italic, underline, strike, sub_mode, top_hex, font_scale
                )
                widget.insert(mark_name, chunk, base_tags + (st,))
                return

            r1, g1, b1 = int(top_hex[1:3], 16), int(top_hex[3:5], 16), int(top_hex[5:7], 16)
            r2, g2, b2 = int(bot_hex[1:3], 16), int(bot_hex[3:5], 16), int(bot_hex[5:7], 16)
            denom = max(1, len(chunk) - 1)
            for idx, ch in enumerate(chunk):
                ratio = idx / denom
                ri = int(round(r1 + (r2 - r1) * ratio))
                gi = int(round(g1 + (g2 - g1) * ratio))
                bi = int(round(b1 + (b2 - b1) * ratio))
                step_hex = f"#{ri:02x}{gi:02x}{bi:02x}"
                st = self._get_or_create_compiled_style_tag(
                    widget, bold, italic, underline, strike, sub_mode, step_hex, font_scale
                )
                widget.insert(mark_name, ch, base_tags + (st,))

        last_idx = 0
        try:
            for m in NGUI_TOKEN_RE.finditer(raw_text):
                if m.start() > last_idx:
                    emit_styled_run(raw_text[last_idx:m.start()])

                tok = m.group(0)
                tok_low = tok.lower()

                if m.group(2) is not None:
                    ruby_txt = m.group(2).replace("\\n", "\n")
                    base_txt = m.group(3)
                    emit_styled_run(base_txt)
                    if ruby_txt:
                        widget.insert(mark_name, ruby_txt, base_tags + ("compiled_ruby",))
                elif tok_low == "[b]":
                    bold = True
                elif tok_low == "[/b]":
                    bold = False
                elif tok_low == "[i]":
                    italic = True
                elif tok_low == "[/i]":
                    italic = False
                elif tok_low == "[u]":
                    underline = True
                elif tok_low == "[/u]":
                    underline = False
                elif tok_low == "[s]":
                    strike = True
                elif tok_low == "[/s]":
                    strike = False
                elif tok_low == "[sub]":
                    sub_mode = -1
                elif tok_low == "[/sub]":
                    sub_mode = 0
                elif tok_low == "[sup]":
                    sub_mode = 1
                elif tok_low == "[/sup]":
                    sub_mode = 0
                elif tok_low.startswith("<size=") or tok_low.startswith("[size="):
                    try:
                        val = tok[6:-1].strip()
                        if val.endswith("%"):
                            font_scale = max(0.5, min(3.0, float(val[:-1]) / 100.0))
                        else:
                            base_d_sz = int(self.prefs.get("dialogue_font_size", 12))
                            font_scale = max(0.5, min(3.0, float(val) / base_d_sz))
                    except Exception:
                        font_scale = 1.0
                elif tok_low in ("</size>", "[/size]"):
                    font_scale = 1.0
                elif tok_low == "[/]":
                    bold = False
                    italic = False
                    underline = False
                    strike = False
                    sub_mode = 0
                    font_scale = 1.0
                elif tok_low in ("[c]", "[/c]", "[/url]") or tok_low.startswith("[url="):
                    pass
                elif tok == "[-]":
                    if color_stack:
                        color_stack.pop()
                elif m.group(4) is not None:
                    c1 = "#" + m.group(4).lower()[:6]
                    c2 = ("#" + m.group(5).lower()[:6]) if m.group(5) else None
                    color_stack.append((c1, c2))
                elif tok in ("{playername}", "{0}"):
                    widget.insert(mark_name, "{playername}", base_tags + ("compiled_player",))
                else:
                    emit_styled_run(tok)

                last_idx = m.end()

            if last_idx < len(raw_text):
                emit_styled_run(raw_text[last_idx:])
        finally:
            try:
                widget.mark_unset(mark_name)
            except Exception:
                pass

    # -------------------------------------------------------------------------
    # Embedded Side Drawer: Customization & NGUI Glossary Help
    # -------------------------------------------------------------------------
    def _build_side_drawer(self) -> None:
        """Build dockable right-hand side panel for Display Customization & NGUI Glossary."""
        t = self.theme
        self.side_drawer = self._tag_role(tk.Frame(self.h_paned, bg=t["bg_panel"]), "panel")

        drawer_top = self._tag_role(tk.Frame(self.side_drawer, bg=t["bg_panel"]), "panel")
        drawer_top.pack(fill="x", padx=6, pady=(6, 4))

        self.btn_tab_customize = ttk.Button(
            drawer_top,
            text="Customize",
            style="Pink.TButton",
            command=lambda: self._switch_side_drawer_tab("customize"),
        )
        self.btn_tab_customize.pack(side="left", padx=(0, 4))

        self.btn_tab_glossary = ttk.Button(
            drawer_top,
            text="NGUI Glossary",
            style="TButton",
            command=lambda: self._switch_side_drawer_tab("glossary"),
        )
        self.btn_tab_glossary.pack(side="left")

        self.btn_tab_mtl = ttk.Button(
            drawer_top,
            text="MTL",
            style="TButton",
            command=lambda: self._switch_side_drawer_tab("mtl"),
        )
        self.btn_tab_mtl.pack(side="left", padx=(4, 0))
        create_tooltip(self.btn_tab_mtl, "Machine Translation Drawer (Ctrl+T)")

        self.btn_close_drawer = ttk.Button(
            drawer_top,
            text="✕",
            style="Small.TButton",
            command=self._close_side_drawer,
            width=2,
        )
        self.btn_close_drawer.pack(side="right", padx=(2, 0))
        create_tooltip(self.btn_close_drawer, "Close Side Panel")

        self.btn_drawer_pin = ttk.Button(
            drawer_top,
            text="📌",
            style="Small.TButton",
            command=self._toggle_side_drawer_pin,
            width=3,
        )
        self.btn_drawer_pin.pack(side="right", padx=(2, 2))
        create_tooltip(self.btn_drawer_pin, "Pin / Unpin Side Panel")

        self.tab_customize_frame = self._tag_role(tk.Frame(self.side_drawer, bg=t["bg_panel"]), "panel")
        self._build_customize_tab(self.tab_customize_frame)

        self.tab_glossary_frame = self._tag_role(tk.Frame(self.side_drawer, bg=t["bg_panel"]), "panel")
        self._build_glossary_tab(self.tab_glossary_frame)

        self.tab_mtl_frame = self._tag_role(tk.Frame(self.side_drawer, bg=t["bg_panel"]), "panel")
        self._build_mtl_tab(self.tab_mtl_frame)

        self._switch_side_drawer_tab("customize")

    def _build_customize_tab(self, parent: tk.Frame) -> None:
        """Populate font size controls, theme presets, and custom color pickers."""
        t = self.theme
        wrap = self._tag_role(tk.Frame(parent, bg=t["bg_editor"], bd=1, relief="solid"), "editor_box")
        wrap.pack(fill="both", expand=True, padx=4, pady=(0, 6))

        canvas = self._tag_role(tk.Canvas(wrap, bg=t["bg_panel"], highlightthickness=0, bd=0), "panel")
        vscroll = tk.Scrollbar(wrap, orient="vertical", command=canvas.yview)
        vscroll.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        canvas.configure(yscrollcommand=vscroll.set)

        body = self._tag_role(tk.Frame(canvas, bg=t["bg_panel"]), "panel")
        win_id = canvas.create_window((0, 0), window=body, anchor="nw")

        body.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.bind("<Configure>", lambda e: canvas.itemconfigure(win_id, width=max(220, e.width)))

        self._tag_role(
            tk.Label(body, text="FONT & DISPLAY PREFERENCES", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"]),
            "label_accent"
        ).pack(anchor="w", padx=8, pady=(8, 6))

        fam_row = self._tag_role(tk.Frame(body, bg=t["bg_panel"]), "panel")
        fam_row.pack(fill="x", padx=8, pady=3)
        self._tag_role(tk.Label(fam_row, text="Dialogue Font:", bg=t["bg_panel"], fg=t["fg_text"]), "label_panel").pack(side="left")

        cur_font_pref = self.prefs.get("dialogue_font_family", PRESET_GLOBAL)
        preset_init = cur_font_pref if cur_font_pref in BUILTIN_FONT_PRESETS else PRESET_GLOBAL
        self.var_font_family = tk.StringVar(master=self, value=preset_init)
        self.cb_font = ttk.Combobox(
            fam_row,
            textvariable=self.var_font_family,
            values=list(BUILTIN_FONT_PRESETS),
            state="readonly",
            width=30,
        )
        self.cb_font.pack(side="right")
        self.cb_font.bind("<<ComboboxSelected>>", lambda _e: self._on_font_pref_changed())
        create_tooltip(
            self.cb_font,
            "Global server font: Nunito Bold | Japanese server font: nintendoP_Humming-E_002pr\n"
            "(Editor-display-only; never modifies game files.)"
        )

        self._tag_role(
            tk.Label(
                body,
                text="Global server font: Nunito Bold | Japanese server font: nintendoP_Humming-E_002pr",
                bg=t["bg_panel"],
                fg=t["fg_muted"],
                font=("Segoe UI", 8),
                wraplength=280,
                justify="left",
            ),
            "label_muted",
        ).pack(anchor="w", padx=8, pady=(0, 4))

        # Custom Fonts (Advanced) subsection
        self._tag_role(
            tk.Label(body, text="CUSTOM FONTS (ADVANCED)", font=("Segoe UI", 8, "bold"), bg=t["bg_panel"], fg=t["misora_pink"]),
            "label_accent",
        ).pack(anchor="w", padx=8, pady=(6, 2))

        custom_row = self._tag_role(tk.Frame(body, bg=t["bg_panel"]), "panel")
        custom_row.pack(fill="x", padx=8, pady=2)
        self._tag_role(tk.Label(custom_row, text="Custom Font:", bg=t["bg_panel"], fg=t["fg_text"]), "label_panel").pack(side="left")
        custom_vals = list(self.font_manager.custom_families) if hasattr(self, "font_manager") else []
        custom_init = cur_font_pref if cur_font_pref in custom_vals else ""
        self.var_custom_font = tk.StringVar(master=self, value=custom_init)
        self.cb_custom_font = ttk.Combobox(
            custom_row,
            textvariable=self.var_custom_font,
            values=custom_vals,
            state="readonly",
            width=22,
        )
        self.cb_custom_font.pack(side="right")
        self.cb_custom_font.bind("<<ComboboxSelected>>", lambda _e: self._on_custom_font_selected())
        create_tooltip(self.cb_custom_font, "Custom Font — Choose a custom .ttf/.otf family loaded from the fonts directory")

        custom_btn_row = self._tag_role(tk.Frame(body, bg=t["bg_panel"]), "panel")
        custom_btn_row.pack(fill="x", padx=8, pady=(2, 6))
        self.btn_refresh_fonts = ttk.Button(
            custom_btn_row,
            text="Refresh Fonts",
            style="Small.TButton",
            command=self._refresh_custom_fonts,
        )
        self.btn_refresh_fonts.pack(side="left", padx=(0, 4))
        create_tooltip(self.btn_refresh_fonts, "Refresh Fonts — Rescan custom fonts folder and update dropdown list")
        self.btn_open_fonts_folder = ttk.Button(
            custom_btn_row,
            text="Open Fonts Folder",
            style="Small.TButton",
            command=self._open_fonts_folder,
        )
        self.btn_open_fonts_folder.pack(side="left")
        create_tooltip(self.btn_open_fonts_folder, "Open Fonts Folder — Open the local custom fonts directory in Explorer")

        self.var_dlg_font_sz = tk.IntVar(master=self, value=int(self.prefs["dialogue_font_size"]))
        self.var_raw_font_sz = tk.IntVar(master=self, value=int(self.prefs["raw_font_size"]))
        self.var_ui_font_sz = tk.IntVar(master=self, value=int(self.prefs["ui_font_size"]))

        font_rows = [
            ("Dialogue Size (pt):", self.var_dlg_font_sz, 8, 28),
            ("Raw Script Size (pt):", self.var_raw_font_sz, 7, 22),
            ("UI & Search Size (pt):", self.var_ui_font_sz, 8, 16),
        ]
        for label_txt, int_var, min_v, max_v in font_rows:
            r = self._tag_role(tk.Frame(body, bg=t["bg_panel"]), "panel")
            r.pack(fill="x", padx=8, pady=3)
            self._tag_role(tk.Label(r, text=label_txt, bg=t["bg_panel"], fg=t["fg_text"]), "label_panel").pack(side="left")
            sb = tk.Spinbox(
                r,
                from_=min_v,
                to=max_v,
                textvariable=int_var,
                width=6,
                font=("Consolas", 9),
                bg=t["bg_editor"],
                fg=t["fg_text"],
                buttonbackground=t["bg_panel"],
                relief="solid",
                bd=1,
                command=self._on_font_pref_changed,
            )
            sb.pack(side="right")
            sb.bind("<Return>", lambda _e: self._on_font_pref_changed())
            sb.bind("<FocusOut>", lambda _e: self._on_font_pref_changed())

        self._tag_role(
            tk.Label(body, text="THEME PRESETS", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"]),
            "label_accent"
        ).pack(anchor="w", padx=8, pady=(12, 4))

        preset_row = self._tag_role(tk.Frame(body, bg=t["bg_panel"]), "panel")
        preset_row.pack(fill="x", padx=8, pady=3)
        self.var_preset = tk.StringVar(master=self, value=self._detect_active_preset_name())
        self.cb_preset = ttk.Combobox(
            preset_row,
            textvariable=self.var_preset,
            values=list(THEME_PRESETS.keys()) + ["Custom"],
            state="readonly",
            width=22,
        )
        self.cb_preset.pack(side="left", fill="x", expand=True, padx=(0, 4))
        self.cb_preset.bind("<<ComboboxSelected>>", lambda _e: self._apply_theme_preset(self.var_preset.get()))
        create_tooltip(self.cb_preset, "Theme Preset — Choose a built-in Misora color palette")
        self.btn_apply_preset = ttk.Button(
            preset_row,
            text="Apply",
            style="Small.TButton",
            command=lambda: self._apply_theme_preset(self.var_preset.get()),
        )
        self.btn_apply_preset.pack(side="right")
        create_tooltip(self.btn_apply_preset, "Apply Preset — Apply the selected theme preset to all surfaces")

        self._tag_role(
            tk.Label(body, text="CUSTOM WINDOW COLORS", font=("Segoe UI", 9, "bold"), bg=t["bg_panel"], fg=t["misora_pink"]),
            "label_accent"
        ).pack(anchor="w", padx=8, pady=(12, 4))

        color_specs = [
            ("bg_dark", "Window Background"),
            ("bg_panel", "Panel Surface"),
            ("bg_editor", "Editor Surface"),
            ("misora_pink", "Primary Accent"),
            ("fg_text", "Primary Text"),
            ("fg_muted", "Secondary Text"),
            ("highlight_bg", "Selection / Hit BG"),
            ("border", "Divider / Border"),
        ]

        for key, label_txt in color_specs:
            row = self._tag_role(tk.Frame(body, bg=t["bg_panel"]), "panel")
            row.pack(fill="x", padx=8, pady=3)

            self._tag_role(tk.Label(row, text=label_txt, bg=t["bg_panel"], fg=t["fg_text"]), "label_panel").pack(side="left")

            swatch = tk.Button(
                row,
                width=3,
                bg=t[key],
                activebackground=t[key],
                relief="solid",
                bd=1,
                cursor="hand2",
                command=lambda k=key: self._pick_theme_color(k),
            )
            swatch.pack(side="right", padx=(4, 0))
            self._theme_swatch_buttons[key] = swatch

            hvar = tk.StringVar(master=self, value=t[key])
            self._theme_hex_vars[key] = hvar
            hex_ent = self._tag_role(
                tk.Entry(
                    row,
                    textvariable=hvar,
                    width=9,
                    font=("Consolas", 9),
                    bg=t["bg_editor"],
                    fg=t["fg_text"],
                    insertbackground=t["misora_pink"],
                    bd=1,
                    relief="solid",
                ),
                "entry_editor"
            )
            hex_ent.pack(side="right")
            hex_ent.bind("<Return>", lambda _e, k=key: self._commit_theme_hex(k))
            hex_ent.bind("<FocusOut>", lambda _e, k=key: self._commit_theme_hex(k))

        btn_row = self._tag_role(tk.Frame(body, bg=t["bg_panel"]), "panel")
        btn_row.pack(fill="x", padx=8, pady=(12, 10))
        self.btn_reset_custom = ttk.Button(
            btn_row,
            text="Reset All to Defaults",
            style="TButton",
            command=self._reset_customization_defaults,
        )
        self.btn_reset_custom.pack(fill="x")
        create_tooltip(self.btn_reset_custom, "Reset All to Defaults — Restore default fonts, sizes, and theme colors")

