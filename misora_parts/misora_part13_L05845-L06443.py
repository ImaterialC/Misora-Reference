# misora.py PART 13/46 | ORIG L5845-L6443/24390 | SHA:0c6620dfbde8
# SYMS: L5845:MisoraApp._open_speaker_autocomplete, L5895:MisoraApp._get_monitor_work_area, L5907:MisoraApp._refresh_speaker_autocomplete, L5945:MisoraApp._close_speaker_autocomplete, L5966:MisoraApp._on_speaker_focus_in, L5978:MisoraApp._on_speaker_entry_clicked, L5984:MisoraApp._on_speaker_key_release, L6001:MisoraApp._on_speaker_nav_down, L6015:MisoraApp._on_speaker_nav_up, L6029:MisoraApp._on_speaker_enter, L6044:MisoraApp._on_speaker_escape, L6048:MisoraApp._on_speaker_listbox_click, L6056:MisoraApp._accept_speaker_autocomplete_selection, L6077:MisoraApp._restore_speaker_entry_focus, L6097:MisoraApp._on_speaker_focus_out, L6108:MisoraApp._on_speaker_focus_out_deferred, L6121:MisoraApp._on_speaker_virtual_edit, L6127:MisoraApp._assign_speaker_to_current_box, L6133:MisoraApp._append_speaker_attribute, L6140:MisoraApp._prompt_append_speaker_attribute, L6181:MisoraApp._is_widget_packed, L6188:MisoraApp._on_toggle_line_numbers, L6241:MisoraApp._on_toggle_column_ruler, L6273:MisoraApp._update_gutter_clean, L6288:MisoraApp._sync_continuous_gutter_scroll, L6296:MisoraApp._on_continuous_vscroll, L6305:MisoraApp._highlight_secret_whitespace, L6315:MisoraApp._shortcut_wrap, L6319:MisoraApp._shortcut_undo, L6323:MisoraApp._shortcut_redo, L6327:MisoraApp._set_ribbon_colors, L6338:MisoraApp._apply_active_ribbon_color, L6342:MisoraApp._apply_active_ribbon_gradient, L6347:MisoraApp.on_open_color_picker, L6362:MisoraApp.apply_ngui_wrapper, L6385:MisoraApp._sync_preview_toggle_availability, L6402:MisoraApp._update_top_header_title, L6414:MisoraApp._on_toggle_ngui_ribbon, L6433:MisoraApp._on_dialogue_preview_configure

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
        """Return (work_left, work_top, work_right, work_bottom) for the monitor containing (x, y) (MAP-044)."""
        try:
            return _get_work_area(int(x), int(y), fallback_widget=self)
        except Exception:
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

