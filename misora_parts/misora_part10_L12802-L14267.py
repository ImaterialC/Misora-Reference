# misora.py PART 10/19 | ORIG L12802-L14267/26392 | SHA:a00dc33fc7cd
# SYMS: L12802:MisoraApp._on_as_scrollbar, L12822:MisoraApp._on_as_mousewheel, L12838:MisoraApp._on_as_card_shift_mousewheel, L12846:MisoraApp._on_as_card_key_scroll, L12870:MisoraApp._on_as_card_sel_click, L12882:MisoraApp._on_as_card_lock_click, L12890:MisoraApp._on_as_box0_sel_click, L12901:MisoraApp._on_as_box0_click, L12914:MisoraApp._on_as_box0_double_click, L12922:MisoraApp._on_as_card_click, L12937:MisoraApp._on_as_card_double_click, L12947:MisoraApp._render_continuous_view, L13028:MisoraApp._focus_continuous_box, L13089:MisoraApp._find_continuous_box_at_index, L13095:MisoraApp._nearest_continuous_box_to_index, L13099:MisoraApp._on_continuous_cursor_moved, L13102:MisoraApp._on_continuous_key_guard, L13105:MisoraApp._on_continuous_copy, L13108:MisoraApp._on_continuous_paste_guard, L13111:MisoraApp._on_continuous_cut_guard, L13114:MisoraApp._on_continuous_key_release, L13117:MisoraApp._sync_continuous_box_from_widget, L13120:MisoraApp._highlight_dialogue_matches, L13154:MisoraApp._highlight_continuous_matches, L13165:MisoraApp._update_bottom_tab_styles, L13194:MisoraApp._switch_bottom_tab, L13216:MisoraApp._rebuild_quick_edit_widgets, L13287:MisoraApp._refresh_quick_edit_pane, L13349:MisoraApp._on_quick_edit_focus_out, L13366:MisoraApp._on_quick_edit_changed, L13462:MisoraApp._flush_quick_edit_session, L13530:MisoraApp._commit_speaker_edit, L13768:MisoraApp._on_speaker_edited, L13772:MisoraApp._refresh_continuous_box_header, L13787:MisoraApp._on_dialogue_key_up, L13797:MisoraApp._on_dialogue_key_down, L13807:MisoraApp._commit_widget_edit, L13915:MisoraApp._on_dialogue_edited, L14004:MisoraApp._update_box0_char_counter, L14014:MisoraApp._on_box0_metadata_edited, L14053:MisoraApp._navigate_pinned_speaker, L14091:MisoraApp.on_prev_box, L14116:MisoraApp.on_next_box, L14138:MisoraApp.is_box_locked, L14146:MisoraApp._on_toggle_card_lock, L14156:MisoraApp.on_toggle_lock_current_box, L14199:MisoraApp._resync_box_indices_from_uids, L14213:MisoraApp._get_dialogue_measure_font, L14235:MisoraApp._get_ruler_measure_font, L14262:MisoraApp._get_54d_reference_safe_w

    def _on_as_scrollbar(self, *args: Any) -> None:
        """Scrollbar command driving virtualized All Script scroll offset."""
        if not args:
            return
        _vw, vh = self._get_as_viewport_size()
        max_scroll = max(0.0, float(self._as_total_height - vh))
        op = args[0]
        if op == "moveto" and len(args) >= 2:
            frac = float(args[1])
            if frac >= 0.999 and max_scroll > 0:
                self._as_scroll_y = max_scroll
            else:
                self._as_scroll_y = max(0.0, min(max_scroll, frac * max(1, self._as_total_height)))
        elif op == "scroll" and len(args) >= 3:
            count = int(float(args[1]))
            what = args[2]
            step = (vh * 0.85) if what == "pages" else 48.0
            self._as_scroll_y = max(0.0, min(max_scroll, self._as_scroll_y + count * step))
        self._layout_as_visible_cards()

    def _on_as_mousewheel(self, event: tk.Event) -> str:
        """Outer All Script list mousewheel (routes Shift+Wheel over card body internally per Guardrail #1)."""
        if bool(getattr(event, "state", 0) & 0x0001):
            w = getattr(event, "widget", None)
            card = getattr(w, "_as_pool_card", None) if w is not None else None
            if card is not None:
                return self._on_as_card_shift_mousewheel(event, card)
        delta = getattr(event, "delta", 0)
        if delta:
            step = -int(delta / 120) if abs(delta) >= 120 else (-1 if delta > 0 else 1)
            _vw, vh = self._get_as_viewport_size()
            max_scroll = max(0.0, float(self._as_total_height - vh))
            self._as_scroll_y = max(0.0, min(max_scroll, self._as_scroll_y + step * 48.0))
            self._layout_as_visible_cards()
        return "break"

    def _on_as_card_shift_mousewheel(self, event: tk.Event, card: _AllScriptPoolCard) -> str:
        """Scroll a card's internal text vertically on Shift+MouseWheel without moving outer list."""
        delta = getattr(event, "delta", 0)
        if delta and card.txt_body.winfo_exists():
            step = -int(delta / 120) if abs(delta) >= 120 else (-1 if delta > 0 else 1)
            card.txt_body.yview_scroll(step, "units")
        return "break"

    def _on_as_card_key_scroll(self, card: _AllScriptPoolCard, direction: str) -> str:
        """Focused card body <Up>/<Down>/<Prior>/<Next> scrolls internally when >3 lines (Guardrail #1)."""
        if not card.txt_body.winfo_exists():
            return "break"
        try:
            line_cnt = int(card.txt_body.index("end-1c").split(".")[0])
        except Exception:
            line_cnt = 1
        if line_cnt > 3:
            if direction == "up":
                card.txt_body.yview_scroll(-1, "units")
            elif direction == "down":
                card.txt_body.yview_scroll(1, "units")
            elif direction == "prior":
                card.txt_body.yview_scroll(-3, "units")
            elif direction == "next":
                card.txt_body.yview_scroll(3, "units")
            return "break"
        if direction == "up":
            self.on_prev_box()
        elif direction == "down":
            self.on_next_box()
        return "break"

    def _on_as_card_sel_click(self, card: _AllScriptPoolCard) -> str:
        box_idx = card.bound_box_idx
        if box_idx is None or not self.var_select_box_mode.get():
            return "break"
        if box_idx in self._selected_boxes:
            self._selected_boxes.discard(box_idx)
        else:
            self._selected_boxes.add(box_idx)
        self._patch_as_card_header(card, box_idx)
        self._update_dialogue_select_box_ui()
        return "break"

    def _on_as_card_lock_click(self, card: _AllScriptPoolCard) -> str:
        box_idx = card.bound_box_idx
        if box_idx is None:
            return "break"
        self._flush_quick_edit_session()
        self._on_toggle_card_lock(box_idx)
        return "break"

    def _on_as_box0_sel_click(self) -> str:
        if not self.var_select_box_mode.get():
            return "break"
        if -1 in self._selected_boxes:
            self._selected_boxes.discard(-1)
        else:
            self._selected_boxes.add(-1)
        self._refresh_as_visible_selection_slots()
        self._update_dialogue_select_box_ui()
        return "break"

    def _on_as_box0_click(self) -> None:
        if not self.current_doc or not self.current_doc.has_metadata():
            return
        self._flush_quick_edit_session()
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        self.is_box0_active = True
        self._set_as_active_card(old_idx, -1)
        self._sync_header_controls_for_card(-1)
        self._update_raw_view()
        self._update_char_overflow_indicator("")
        self._refresh_quick_edit_pane()
        self._refresh_mtl_drawer_box()

    def _on_as_box0_double_click(self) -> None:
        if not self.current_doc or not self.current_doc.has_metadata():
            return
        self._flush_quick_edit_session()
        self.is_box0_active = True
        self.var_continuous_view.set(False)
        self._on_toggle_continuous_view()

    def _on_as_card_click(self, card: _AllScriptPoolCard) -> None:
        box_idx = card.bound_box_idx
        if box_idx is None or not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        self._flush_quick_edit_session()
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        self.is_box0_active = False
        self.current_box_idx = box_idx
        self._set_as_active_card(old_idx, box_idx)
        self._sync_header_controls_for_card(box_idx)
        self._update_raw_view()
        self._update_char_overflow_indicator(self.current_doc.boxes[box_idx].clean_text)
        self._refresh_quick_edit_pane()
        self._refresh_mtl_drawer_box()

    def _on_as_card_double_click(self, card: _AllScriptPoolCard) -> None:
        box_idx = card.bound_box_idx
        if box_idx is None or not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        self._flush_quick_edit_session()
        self.is_box0_active = False
        self.current_box_idx = box_idx
        self.var_continuous_view.set(False)
        self._on_toggle_continuous_view()

    def _render_continuous_view(self) -> None:
        """Render All Script via Virtualized Read-Only Card Pool or plain-text fallback (S10)."""
        self._suppress_continuous_events = True
        t = self.theme
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        try:
            self._as_highlighted_idx = None
            self._card_widgets.clear()
            self._all_script_block_ranges.clear()
            self._all_script_line_to_box.clear()
            self._all_script_sel_ranges.clear()
            self._all_script_lock_ranges.clear()
            self._all_script_body_starts.clear()
            self._all_script_render_images.clear()
            if not hasattr(self, "_all_script_body_ends"):
                self._all_script_body_ends: Dict[int, str] = {}
            self._all_script_body_ends.clear()

            # Plain text file fallback: editable txt_continuous
            if not self.is_bundle_file and not self.current_doc:
                if hasattr(self, "txt_all_script") and self._is_widget_packed(self.txt_all_script):
                    self.txt_all_script.pack_forget()
                if hasattr(self, "cont_canvas") and self._is_widget_packed(self.cont_canvas):
                    self.cont_canvas.pack_forget()
                if hasattr(self, "cont_scroll_y"):
                    self.cont_scroll_y.config(command=self._on_continuous_vscroll)
                    if not self._is_widget_packed(self.cont_scroll_y):
                        self.cont_scroll_y.pack(side="right", fill="y")
                if hasattr(self, "txt_continuous") and not self._is_widget_packed(self.txt_continuous):
                    self.txt_continuous.pack(side="left", fill="both", expand=True)
                self.txt_continuous.config(state="normal", fg=editor_fg)
                self.txt_continuous.delete("1.0", tk.END)
                self.txt_continuous.insert("1.0", self._plain_text_content)
                self._highlight_ngui_tags_for_widget(self.txt_continuous)
                return

            # Multi-Box Story Documents: Virtualized Read-Only Card Pool on cont_canvas
            if hasattr(self, "txt_continuous") and self._is_widget_packed(self.txt_continuous):
                self.txt_continuous.pack_forget()
            if hasattr(self, "gutter_cont") and self._is_widget_packed(self.gutter_cont):
                self.gutter_cont.pack_forget()
            if hasattr(self, "txt_all_script") and self._is_widget_packed(self.txt_all_script):
                self.txt_all_script.pack_forget()
            if hasattr(self, "cont_stream_frame"):
                for child in self.cont_stream_frame.winfo_children():
                    child.destroy()

            canvas = getattr(self, "cont_canvas", None)
            if canvas is None or not canvas.winfo_exists():
                return

            canvas.configure(bg=t["bg_panel"])
            if hasattr(self, "cont_scroll_y"):
                self.cont_scroll_y.config(command=self._on_as_scrollbar)
                if not self._is_widget_packed(self.cont_scroll_y):
                    self.cont_scroll_y.pack(side="right", fill="y")
            if not self._is_widget_packed(canvas):
                canvas.pack(side="left", fill="both", expand=True)

            if not self.current_doc or (not self.current_doc.boxes and not self.current_doc.has_metadata()):
                self._as_slots = []
                self._as_slot_offsets = []
                self._as_slot_heights = []
                self._as_total_height = 0
                self._as_scroll_y = 0.0
                self._layout_as_visible_cards()
                return

            self._compute_as_card_metrics()
            vw, vh = self._get_as_viewport_size()
            self._ensure_as_pool_capacity(vh)
            card_w = max(self._as_body_w + 28, vw - 24)
            self._rebuild_as_slots(card_w)
            self._layout_as_visible_cards(viewport_w_override=vw, viewport_h_override=vh, force_rebind=True)
            self._redraw_pixel_rulers()
        finally:
            self._suppress_continuous_events = False

    def _focus_continuous_box(
        self,
        box_idx: int,
        move_cursor: bool = True,
        char_offset: int = 0,
        explicit_span: Optional[Tuple[int, int]] = None
    ) -> None:
        """Scroll virtualized All Script to `box_idx`, highlight in-place, and sync metadata (Guardrail #3)."""
        if not self.current_doc:
            return

        total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        if box_idx == -1:
            self.is_box0_active = True
            target_idx = -1
        else:
            self.is_box0_active = False
            self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
            target_idx = self.current_box_idx

        # Scroll virtualized list to bring target slot into view
        as_slots = getattr(self, "_as_slots", ())
        as_offsets = getattr(self, "_as_slot_offsets", ())
        as_heights = getattr(self, "_as_slot_heights", ())
        slot_pos = next((si for si, sl in enumerate(as_slots) if sl.get("box_idx") == target_idx), None)
        if slot_pos is not None and slot_pos < len(as_offsets):
            s_top = as_offsets[slot_pos]
            s_h = as_heights[slot_pos]
            _vw, vh = self._get_as_viewport_size()
            total_h = getattr(self, "_as_total_height", 0)
            cur_y = float(getattr(self, "_as_scroll_y", 0.0))
            max_scroll = max(0.0, float(total_h - vh))
            if s_top < cur_y:
                self._as_scroll_y = max(0.0, float(s_top - 8))
            elif s_top + s_h > cur_y + vh:
                self._as_scroll_y = max(0.0, min(max_scroll, float(s_top + s_h - vh + 8)))
            self._layout_as_visible_cards()

        self._set_as_active_card(old_idx, target_idx)
        self._sync_header_controls_for_card(target_idx)
        self._update_raw_view()
        if target_idx >= 0 and 0 <= target_idx < total and hasattr(self, "_update_char_overflow_indicator"):
            self._update_char_overflow_indicator(self.current_doc.boxes[target_idx].clean_text)
        elif hasattr(self, "_update_char_overflow_indicator"):
            self._update_char_overflow_indicator("")
        if hasattr(self, "_refresh_quick_edit_pane"):
            self._refresh_quick_edit_pane()

        if explicit_span is not None and target_idx >= 0:
            card = getattr(self, "_as_visible_cards", {}).get(target_idx)
            if card is not None and card.txt_body.winfo_exists():
                s, e = explicit_span
                if e > s:
                    try:
                        card.txt_body.tag_remove("search_hit", "1.0", tk.END)
                        card.txt_body.tag_add("search_hit", f"1.0 + {s}c", f"1.0 + {e}c")
                        card.txt_body.see(f"1.0 + {s}c")
                    except Exception:
                        pass

    def _find_continuous_box_at_index(self, tk_index: str) -> Optional[int]:
        """Return active box index (compatibility shim)."""
        if getattr(self, "is_box0_active", False):
            return -1
        return self.current_box_idx

    def _nearest_continuous_box_to_index(self, tk_index: str) -> int:
        """Return active box index (compatibility shim)."""
        return self.current_box_idx

    def _on_continuous_cursor_moved(self, event: Optional[tk.Event] = None) -> None:
        pass

    def _on_continuous_key_guard(self, event: tk.Event) -> Optional[str]:
        return None

    def _on_continuous_copy(self, _event: Optional[tk.Event] = None) -> Optional[str]:
        return None

    def _on_continuous_paste_guard(self, _event: tk.Event) -> Optional[str]:
        return None

    def _on_continuous_cut_guard(self, _event: tk.Event) -> Optional[str]:
        return None

    def _on_continuous_key_release(self, _event: tk.Event) -> None:
        self._flush_continuous_card_edits()

    def _sync_continuous_box_from_widget(self) -> None:
        self._flush_continuous_card_edits()

    def _highlight_dialogue_matches(self, explicit_span: Optional[Tuple[int, int]] = None) -> None:
        """Highlight active search keyword spans inside the single-box dialogue editor."""
        if self.var_preview_compiled.get():
            return

        self.txt_dialogue.tag_remove("search_hit", "1.0", tk.END)

        if explicit_span is not None:
            s, e = explicit_span
            if e > s:
                start_idx = f"1.0 + {s}c"
                end_idx = f"1.0 + {e}c"
                self.txt_dialogue.tag_add("search_hit", start_idx, end_idx)
                self.txt_dialogue.see(start_idx)
                return

        if not self.active_search_options or not self.active_search_options.query.strip():
            return

        text = self.txt_dialogue.get("1.0", "end-1c")
        if not text:
            return

        try:
            matcher = self.search_engine._compile_matcher(self.active_search_options)
            matches = matcher(text)
            for s, e, _ in matches:
                if e > s:
                    self.txt_dialogue.tag_add("search_hit", f"1.0 + {s}c", f"1.0 + {e}c")
            if matches:
                self.txt_dialogue.see(f"1.0 + {matches[0][0]}c")
        except Exception:
            pass

    def _highlight_continuous_matches(self) -> None:
        """Refresh search highlights on visible pooled All Script cards."""
        if not self.current_doc:
            return
        for b_idx, card in list(self._as_visible_cards.items()):
            if card.winfo_exists() and card.bound_box_idx == b_idx:
                self._populate_as_card_body(card, b_idx)

    # -------------------------------------------------------------------------
    # Bottom Pane Tab Switcher & Segment-Aware Quick Edit (S10 U-03)
    # -------------------------------------------------------------------------
    def _update_bottom_tab_styles(self) -> None:
        if not hasattr(self, "btn_tab_quick_edit") or not hasattr(self, "btn_tab_raw_commands"):
            return
        t = self.theme
        active_fg = best_contrast_fg(t["misora_pink"])
        normal_fg = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        if getattr(self, "_bottom_tab", "raw") == "quick_edit":
            self.btn_tab_quick_edit.configure(bg=t["misora_pink"], fg=active_fg)
            self.btn_tab_raw_commands.configure(bg=t["bg_panel"], fg=normal_fg)
        else:
            self.btn_tab_raw_commands.configure(bg=t["misora_pink"], fg=active_fg)
            self.btn_tab_quick_edit.configure(bg=t["bg_panel"], fg=normal_fg)
        if hasattr(self, "qe_body_wrap") and self.qe_body_wrap.winfo_exists():
            self.qe_body_wrap.configure(bg=t["bg_panel"])
        if hasattr(self, "lbl_qe_placeholder") and self.lbl_qe_placeholder.winfo_exists():
            self.lbl_qe_placeholder.configure(bg=t["bg_panel"], fg=t["fg_muted"])
        if hasattr(self, "lbl_qe_segs_badge") and self.lbl_qe_segs_badge.winfo_exists():
            self.lbl_qe_segs_badge.configure(bg=t["bg_panel"], fg=t["fg_muted"])
        if hasattr(self, "txt_quick_edit") and self.txt_quick_edit.winfo_exists():
            qe_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
            qe_hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")
            self.txt_quick_edit.configure(
                bg=t["bg_editor"],
                fg=qe_fg,
                insertbackground=t["misora_pink"],
                selectbackground=t["highlight_bg"],
                selectforeground=qe_hl_fg,
            )

    def _switch_bottom_tab(self, tab_name: str, flush: bool = True) -> None:
        """Switch bottom pane between Quick Edit and Raw Commands (preserving Raw Commands label)."""
        prev_tab = getattr(self, "_bottom_tab", "raw")
        if flush and prev_tab == "quick_edit" and tab_name != "quick_edit":
            self._flush_quick_edit_session()
        if prev_tab == "raw" and tab_name != "raw" and getattr(self, "_raw_edit_mode", False):
            self._exit_raw_edit_mode(refresh=True)

        self._bottom_tab = "quick_edit" if tab_name == "quick_edit" else "raw"
        if self._bottom_tab == "quick_edit":
            if hasattr(self, "tab_raw_frame") and self._is_widget_packed(self.tab_raw_frame):
                self.tab_raw_frame.pack_forget()
            if hasattr(self, "tab_quick_edit_frame") and not self._is_widget_packed(self.tab_quick_edit_frame):
                self.tab_quick_edit_frame.pack(fill="both", expand=True)
            self._refresh_quick_edit_pane(force=True)
        else:
            if hasattr(self, "tab_quick_edit_frame") and self._is_widget_packed(self.tab_quick_edit_frame):
                self.tab_quick_edit_frame.pack_forget()
            if hasattr(self, "tab_raw_frame") and not self._is_widget_packed(self.tab_raw_frame):
                self.tab_raw_frame.pack(fill="both", expand=True)
        self._update_bottom_tab_styles()

    def _rebuild_quick_edit_widgets(self, box: Optional[Box], box_idx: Optional[int]) -> None:
        """Show/hide unified single-box Quick Edit surface with idempotent pack geometry (Q-22)."""
        if not hasattr(self, "txt_quick_edit") or not self.txt_quick_edit.winfo_exists():
            return

        if not self.current_doc:
            for w in (self.txt_quick_edit, self.qe_scroll_x, self.qe_scroll_y):
                if self._is_widget_packed(w):
                    w.pack_forget()
            self.lbl_qe_title.config(text="Quick Edit — No Story Document")
            self.lbl_qe_segs_badge.config(text="")
            self.lbl_qe_placeholder.config(text="Open a story bundle or v2 script to use Quick Edit.")
            if not self._is_widget_packed(self.lbl_qe_placeholder):
                self.lbl_qe_placeholder.pack(fill="both", expand=True)
            self._qe_seg_widgets = []
            self._qe_session = None
            self._qe_stale = False
            return

        if getattr(self, "is_box0_active", False) or box is None or box_idx is None:
            for w in (self.txt_quick_edit, self.qe_scroll_x, self.qe_scroll_y):
                if self._is_widget_packed(w):
                    w.pack_forget()
            if getattr(self, "is_box0_active", False):
                self.lbl_qe_title.config(text="Quick Edit — Box 0 (Story Metadata)")
                placeholder_msg = "Box 0 metadata is edited in Dialogue Box 0 Metadata mode."
            else:
                self.lbl_qe_title.config(text="Quick Edit — 0 Dialogue Boxes")
                placeholder_msg = "Select a dialogue box to edit."
            self.lbl_qe_segs_badge.config(text="")
            self.lbl_qe_placeholder.config(text=placeholder_msg)
            if not self._is_widget_packed(self.lbl_qe_placeholder):
                self.lbl_qe_placeholder.pack(fill="both", expand=True)
            self._qe_seg_widgets = []
            self._qe_session = None
            self._qe_stale = False
            return

        if self._is_widget_packed(self.lbl_qe_placeholder):
            self.lbl_qe_placeholder.pack_forget()
        if not self._is_widget_packed(self.txt_quick_edit):
            for w in (self.qe_scroll_y, self.qe_scroll_x, self.txt_quick_edit):
                if self._is_widget_packed(w):
                    w.pack_forget()
            self.qe_scroll_y.pack(side="right", fill="y")
            self.qe_scroll_x.pack(side="bottom", fill="x")
            self.txt_quick_edit.pack(side="left", fill="both", expand=True)
        self._qe_seg_widgets = [self.txt_quick_edit]

        sp_disp = box.speaker if box.speaker else "(Narration)"
        n_segs = len(box.segs)
        self.lbl_qe_title.config(text=f"Quick Edit — Box #{box_idx + 1}: {sp_disp}")
        self.lbl_qe_segs_badge.config(text=f"[{n_segs} segs]" if n_segs > 1 else "")

        self._suppress_qe_events = True
        try:
            self.txt_quick_edit.config(state="normal")
            self.txt_quick_edit.delete("1.0", tk.END)
            self.txt_quick_edit.insert("1.0", box.clean_text)
            self._qe_session = {
                "file_path": str(self.current_file_path or ""),
                "doc": self.current_doc,
                "box_uid": _get_box_uid(box),
                "box_index": box_idx,
                "old_snapshot": BoxSnapshot.from_box(box),
                "dirty": False,
            }
            self._qe_stale = False
        finally:
            self._suppress_qe_events = False

    def _refresh_quick_edit_pane(self, force: bool = False) -> None:
        """Populate Quick Edit when Quick Edit tab is active; skip redundant builds when Raw Commands is active."""
        if getattr(self, "_bottom_tab", "raw") != "quick_edit":
            self._qe_stale = True
            return
        if not self.current_doc or not self.current_doc.boxes or getattr(self, "is_box0_active", False):
            self._rebuild_quick_edit_widgets(None, None)
            return
        idx = max(0, min(self.current_box_idx, len(self.current_doc.boxes) - 1))
        box = self.current_doc.boxes[idx]
        b_uid = _get_box_uid(box)
        sess = getattr(self, "_qe_session", None)
        if (
            not force
            and not getattr(self, "_qe_stale", False)
            and sess is not None
            and sess.get("doc") is self.current_doc
            and sess.get("box_uid") == b_uid
            and hasattr(self, "txt_quick_edit")
            and self.txt_quick_edit.winfo_exists()
            and self._qe_seg_widgets == [self.txt_quick_edit]
        ):
            widget_text = self.txt_quick_edit.get("1.0", "end-1c")
            model_text = box.clean_text
            if widget_text != model_text:
                # External mutation (Dialogue Editor, MTL Apply, Replace, Undo/Redo, etc.):
                # Flush dirty session with sync_from_widget=False so stale widget text
                # never overwrites the external model mutation.
                if sess.get("dirty"):
                    self._flush_quick_edit_session(sync_from_widget=False)
                self._suppress_qe_events = True
                try:
                    self.txt_quick_edit.delete("1.0", tk.END)
                    self.txt_quick_edit.insert("1.0", model_text)
                    live_sess = getattr(self, "_qe_session", None)
                    snap = BoxSnapshot.from_box(box)
                    if (
                        live_sess is None
                        or live_sess.get("doc") is not self.current_doc
                        or live_sess.get("box_uid") != b_uid
                    ):
                        self._qe_session = {
                            "file_path": str(self.current_file_path or ""),
                            "doc": self.current_doc,
                            "box_uid": b_uid,
                            "box_index": idx,
                            "old_snapshot": snap,
                            "dirty": False,
                        }
                    else:
                        live_sess["old_snapshot"] = snap
                        live_sess["box_index"] = idx
                        live_sess["dirty"] = False
                finally:
                    self._suppress_qe_events = False
            sp_disp = box.speaker if box.speaker else "(Narration)"
            n_segs = len(box.segs)
            self.lbl_qe_title.config(text=f"Quick Edit — Box #{idx + 1}: {sp_disp}")
            self.lbl_qe_segs_badge.config(text=f"[{n_segs} segs]" if n_segs > 1 else "")
            return
        self._rebuild_quick_edit_widgets(box, idx)

    def _on_quick_edit_focus_out(self, _event: tk.Event) -> None:
        """Flush Quick Edit session when focus leaves Quick Edit for a non-QE widget."""
        def _deferred() -> None:
            if getattr(self, "_destroyed", False):
                return
            try:
                focused = self.focus_get()
            except Exception:
                focused = None
            if focused is not None and focused in getattr(self, "_qe_seg_widgets", ()):
                return
            self._flush_quick_edit_session()
        try:
            self.after_idle(_deferred)
        except Exception:
            pass

    def _on_quick_edit_changed(self) -> bool:
        """Live-update StoryDocument records & active view surface from unified Quick Edit without rebuilding All Script."""
        if getattr(self, "_suppress_qe_events", False):
            return False
        if not self.current_doc or not self.current_doc.boxes or getattr(self, "is_box0_active", False):
            return False
        if not hasattr(self, "txt_quick_edit") or not self.txt_quick_edit.winfo_exists() or not self._qe_seg_widgets:
            return False

        sess = getattr(self, "_qe_session", None)
        if not sess or sess.get("doc") is not self.current_doc:
            box_idx = max(0, min(self.current_box_idx, len(self.current_doc.boxes) - 1))
            box = self.current_doc.boxes[box_idx]
            box_uid = _get_box_uid(box)
            sess = {
                "file_path": str(self.current_file_path or ""),
                "doc": self.current_doc,
                "box_uid": box_uid,
                "box_index": box_idx,
                "old_snapshot": BoxSnapshot.from_box(box),
                "dirty": False,
            }
            self._qe_session = sess
        else:
            box_uid = sess.get("box_uid")
            box_idx = sess.get("box_index", self.current_box_idx)
            if box_uid is not None:
                found_idx = next(
                    (i for i, b in enumerate(self.current_doc.boxes) if _get_box_uid(b) == box_uid),
                    None,
                )
                if found_idx is not None:
                    box_idx = found_idx
            if not (0 <= box_idx < len(self.current_doc.boxes)):
                return False
            box = self.current_doc.boxes[box_idx]
            if sess.get("old_snapshot") is None:
                sess["old_snapshot"] = BoxSnapshot.from_box(box)

        new_tx = self.txt_quick_edit.get("1.0", "end-1c")
        if new_tx == box.clean_text:
            return False

        try:
            self.current_doc.inject_box(box_idx, None, new_tx)
        except Exception as exc:
            self.logger.exception(f"Quick Edit inject_box failed for box {box_idx}:", exc)
            self.set_status(f"Error updating box #{box_idx + 1}: {exc}", is_error=True)
            return False

        updated_box = self.current_doc.boxes[box_idx]
        was_session_dirty = bool(sess.get("dirty"))
        sess["dirty"] = True
        sess["box_index"] = box_idx
        self._modified_boxes.add(box_idx)
        if box_uid is not None and hasattr(self, "_modified_box_uids"):
            self._modified_box_uids.add(box_uid)

        n_segs = len(updated_box.segs)
        if hasattr(self, "lbl_qe_segs_badge") and self.lbl_qe_segs_badge.winfo_exists():
            self.lbl_qe_segs_badge.config(text=f"[{n_segs} segs]" if n_segs > 1 else "")

        # Guardrail #6: only trigger dirty UI sync on initial clean->dirty transition
        if not was_session_dirty or not self.is_dirty:
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()

        # View-Aware Live Sync (never calls _render_continuous_view)
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            self._patch_as_visible_card_body(box_idx)
        elif getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
            self._render_dialogue_preview_frame(updated_box.speaker, updated_box.clean_text)
        else:
            # Guardrail #5: suppress _on_dialogue_edited loop and reset edit_modified(False)
            if hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists():
                prev_sup = self._suppress_continuous_events
                self._suppress_continuous_events = True
                try:
                    self.txt_dialogue.config(state="normal")
                    self.txt_dialogue.delete("1.0", tk.END)
                    self.txt_dialogue.insert("1.0", updated_box.clean_text)
                    self.txt_dialogue.edit_modified(False)
                    self._highlight_ngui_tags()
                    self._highlight_dialogue_matches()
                    self._update_gutter_clean()
                    self._auto_resize_dialogue_box()
                finally:
                    self._suppress_continuous_events = prev_sup

        self._update_char_overflow_indicator(updated_box.clean_text)
        try:
            self._update_raw_view()
        except Exception:
            pass
        return True

    def _flush_quick_edit_session(self, sync_from_widget: bool = True) -> bool:
        """Commit any pending Quick Edit session as ONE BoxSnapshotReplaceDelta Undo transaction."""
        sess = getattr(self, "_qe_session", None)
        if not sess:
            return True
        if (
            sync_from_widget
            and getattr(self, "_bottom_tab", "raw") == "quick_edit"
            and self._qe_seg_widgets
            and hasattr(self, "txt_quick_edit")
            and self.txt_quick_edit.winfo_exists()
            and sess.get("doc") is self.current_doc
        ):
            self._on_quick_edit_changed()

        if not sess.get("dirty"):
            return True

        doc = sess.get("doc")
        if doc is None or doc is not self.current_doc:
            sess["dirty"] = False
            return True

        box_uid = sess.get("box_uid")
        box_idx = sess.get("box_index", 0)
        if box_uid is not None:
            found_idx = next(
                (i for i, b in enumerate(doc.boxes) if _get_box_uid(b) == box_uid),
                None,
            )
            if found_idx is not None:
                box_idx = found_idx
        if not (0 <= box_idx < len(doc.boxes)):
            sess["dirty"] = False
            return True

        updated_box = doc.boxes[box_idx]
        old_snap: BoxSnapshot = sess["old_snapshot"]
        new_snap = BoxSnapshot.from_box(updated_box)
        if new_snap != old_snap:
            self.undo_journal.record(
                BoxSnapshotReplaceDelta(
                    box_index=box_idx,
                    old_snapshot=old_snap,
                    new_snapshot=new_snap,
                    file_path=sess.get("file_path", ""),
                    box_uid=box_uid,
                    source="quick_edit",
                ),
                label=f"Edit box #{box_idx + 1}",
            )
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()

        if (
            sess.get("doc") is self.current_doc
            and self._qe_seg_widgets
            and hasattr(self, "txt_quick_edit")
            and self.txt_quick_edit.winfo_exists()
            and box_idx == getattr(self, "current_box_idx", -1)
        ):
            sess["old_snapshot"] = new_snap
            sess["box_index"] = box_idx
            sess["dirty"] = False
        else:
            self._qe_session = None
        return True

    def _commit_speaker_edit(self, source: str = "keyboard") -> bool:
        """Central edit commit path for speaker entry edits (Rule 11, F20, U-4).
        Returns True if a mutation occurred, False if no-op, locked, or aborted.
        """
        if getattr(self, "_suppress_continuous_events", False):
            return False
        if getattr(self, "is_box0_active", False):
            return False
        self._flush_quick_edit_session()
        if not self.current_doc or not self.current_doc.boxes:
            return False
        if not (0 <= self.current_box_idx < len(self.current_doc.boxes)):
            return False

        idx = self.current_box_idx
        box = self.current_doc.boxes[idx]
        old_sp = box.speaker
        new_sp = self.speaker_var.get()

        # Resolve current text cleanly from active view
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            if hasattr(self, "_card_widgets") and idx in self._card_widgets:
                cur_tx = self._card_widgets[idx]["txt"].get("1.0", "end-1c")
            else:
                cur_tx = box.clean_text
        else:
            if getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
                cur_tx = box.clean_text
            elif hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists():
                cur_tx = self.txt_dialogue.get("1.0", "end-1c")
            else:
                cur_tx = box.clean_text

        old_text = box.clean_text
        norm_new_sp = PLAYER_PLACEHOLDER_RE.sub("{0}", new_sp)
        norm_cur_tx = game_to_xuat(cur_tx)

        # No-op check FIRST (speaker-only normalized check; prevents FocusOut lock toasts & test_08 regressions)
        if norm_new_sp == old_sp:
            if new_sp != old_sp:
                self.speaker_var.set(old_sp)
            return False

        # Lock check SECOND (U-02 Lock-Before-Unpin: preserve Speaker Pin when blocked)
        if self.is_box_locked(idx):
            self.speaker_var.set(old_sp)
            self.show_toast(f"Box #{idx + 1} is locked; speaker rename blocked.")
            return False

        box_uid = _get_box_uid(box)
        pre_box_count = len(self.current_doc.boxes)
        orig_seg_count = len(box.segs)
        old_seg_texts = [game_to_xuat(s.text) for s in box.segs] if orig_seg_count > 1 else None
        saved_records = copy.deepcopy(self.current_doc.records)
        saved_removed = set(self.current_doc.removed_records)
        saved_locked_uids = set(getattr(self, "_locked_box_uids", set()))
        saved_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))
        seg_texts_arg = old_seg_texts if norm_cur_tx == old_text else None

        try:
            self.current_doc.inject_box(idx, new_sp, cur_tx, seg_texts=seg_texts_arg)
        except Exception as ex:
            self.current_doc.records = saved_records
            self.current_doc.removed_records = saved_removed
            self.current_doc._rebuild_boxes()
            self.speaker_var.set(old_sp)
            self.logger.error("AST", f"Failed to inject speaker rename: {ex}")
            return False

        updated_idx = None
        updated_box = None
        if box_uid is not None:
            for b_i, b_obj in enumerate(self.current_doc.boxes):
                if _get_box_uid(b_obj) == box_uid:
                    updated_idx = b_i
                    updated_box = b_obj
                    break
        if updated_box is None and len(self.current_doc.boxes) == pre_box_count and 0 <= idx < len(self.current_doc.boxes):
            updated_idx = idx
            updated_box = self.current_doc.boxes[idx]

        merged = (
            len(self.current_doc.boxes) != pre_box_count
            or updated_box is None
            or len(updated_box.segs) != orig_seg_count
        )

        resolved_idx = updated_idx
        resolved_box = updated_box
        if resolved_box is None and box_uid is not None:
            for b_i, b_obj in enumerate(self.current_doc.boxes):
                if any(getattr(s.record, "uid", None) == box_uid for s in b_obj.segs):
                    resolved_idx = b_i
                    resolved_box = b_obj
                    break
        if resolved_box is None and self.current_doc.boxes:
            resolved_idx = max(0, min(idx, len(self.current_doc.boxes) - 1))
            resolved_box = self.current_doc.boxes[resolved_idx]

        target_idx = resolved_idx if resolved_idx is not None else 0
        if merged:
            delta_obj: Any = DocumentRecordsDelta(
                file_path=str(self.current_file_path or ""),
                old_records=saved_records,
                new_records=copy.deepcopy(self.current_doc.records),
                old_removed_records=saved_removed,
                new_removed_records=set(self.current_doc.removed_records),
                old_box_idx=idx,
                new_box_idx=target_idx,
                old_is_box0=False,
                new_is_box0=False,
                old_locked_uids=saved_locked_uids,
                new_locked_uids=set(getattr(self, "_locked_box_uids", saved_locked_uids)),
                old_jp_by_uid=saved_jp_by_uid,
                new_jp_by_uid=dict(getattr(self, "_original_jp_by_uid", saved_jp_by_uid)),
            )
        else:
            new_speaker = resolved_box.speaker if resolved_box is not None else norm_new_sp
            new_text = resolved_box.clean_text if resolved_box is not None else norm_cur_tx
            new_seg_texts = (
                [game_to_xuat(s.text) for s in resolved_box.segs]
                if resolved_box is not None and len(resolved_box.segs) > 1
                else None
            )
            delta_obj = BoxEditDelta(
                box_index=target_idx,
                old_speaker=old_sp,
                new_speaker=new_speaker,
                old_text=old_text,
                new_text=new_text,
                file_path=str(self.current_file_path or ""),
                box_uid=box_uid,
                source=source,
                old_seg_texts=old_seg_texts,
                new_seg_texts=new_seg_texts,
            )

        try:
            self.undo_journal.record(delta_obj, label=f"Rename speaker #{idx + 1}")
        except Exception as ex:
            self.current_doc.records = saved_records
            self.current_doc.removed_records = saved_removed
            self.current_doc._rebuild_boxes()
            self.speaker_var.set(old_sp)
            self.logger.error("AST", f"Failed to record speaker rename undo delta: {ex}")
            return False

        # Release Speaker Pin ONLY after both inject_box() and undo_journal.record() succeed
        pin_released = False
        if getattr(self, "_is_speaker_pinned", False):
            self._reset_speaker_pin(notify=False)
            pin_released = True

        self.current_box_idx = target_idx
        self._modified_boxes.add(target_idx)
        target_uid = _get_box_uid(resolved_box) if resolved_box is not None else box_uid
        if target_uid is not None:
            if not hasattr(self, "_modified_box_uids"):
                self._modified_box_uids = set()
            self._modified_box_uids.add(target_uid)
        self._mark_document_dirty(self.current_file_path)

        updated_sp = resolved_box.speaker if resolved_box is not None else ""
        if self.speaker_var.get() != updated_sp:
            self.speaker_var.set(updated_sp)

        if merged:
            if hasattr(self, "_resync_box_indices_from_uids"):
                self._resync_box_indices_from_uids()
            prev_sup = getattr(self, "_suppress_continuous_events", False)
            self._suppress_continuous_events = True
            try:
                self._update_views()
            finally:
                self._suppress_continuous_events = prev_sup
        elif getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            if (
                resolved_box is not None
                and hasattr(self, "_card_widgets")
                and target_idx in self._card_widgets
                and cur_tx != resolved_box.clean_text
            ):
                card_txt = self._card_widgets[target_idx].get("txt")
                if card_txt and card_txt.winfo_exists():
                    prev_sup = getattr(self, "_suppress_continuous_events", False)
                    self._suppress_continuous_events = True
                    try:
                        card_txt.config(state="normal")
                        card_txt.delete("1.0", tk.END)
                        card_txt.insert("1.0", resolved_box.clean_text)
                        card_txt.edit_modified(False)
                    finally:
                        self._suppress_continuous_events = prev_sup
            self._patch_as_visible_card_header(target_idx)
            self._set_as_active_card(None, target_idx)
            self._refresh_quick_edit_pane()
        elif getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
            if resolved_box is not None:
                self._render_dialogue_preview_frame(updated_sp, resolved_box.clean_text)
        else:
            if (
                resolved_box is not None
                and hasattr(self, "txt_dialogue")
                and self.txt_dialogue.winfo_exists()
                and cur_tx != resolved_box.clean_text
            ):
                prev_sup = getattr(self, "_suppress_continuous_events", False)
                self._suppress_continuous_events = True
                try:
                    self.txt_dialogue.config(state="normal")
                    self.txt_dialogue.delete("1.0", tk.END)
                    self.txt_dialogue.insert("1.0", resolved_box.clean_text)
                    self.txt_dialogue.edit_modified(False)
                    self._highlight_ngui_tags()
                    self._highlight_dialogue_matches()
                    self._auto_resize_dialogue_box()
                    self._update_gutter_clean()
                    self._update_char_overflow_indicator(resolved_box.clean_text)
                finally:
                    self._suppress_continuous_events = prev_sup

        if not merged:
            if hasattr(self, "_refresh_continuous_box_header"):
                self._refresh_continuous_box_header(target_idx)
            elif hasattr(self, "_card_widgets") and target_idx in self._card_widgets:
                lbl_sp = self._card_widgets[target_idx].get("lbl_sp")
                if lbl_sp and lbl_sp.winfo_exists():
                    lbl_sp.config(text=updated_sp if updated_sp else "(Narration)")

        self._update_raw_view()
        self._dirty_state_changed()
        if pin_released:
            disp_sp = updated_sp or "(Narration)"
            self.show_toast(f"Speaker Pin released — speaker changed to {disp_sp}. Click 📌 to pin {disp_sp}.")
        else:
            self.show_toast(f"Renamed Box #{idx + 1} speaker to {updated_sp or '(Narration)'}")
        return True

    def _on_speaker_edited(self) -> None:
        """Triggered when editing the pinned Speaker entry in either Page or Continuous mode."""
        self._commit_speaker_edit()

    def _refresh_continuous_box_header(self, box_idx: int) -> None:
        """Update a single box header in Continuous View in-place when its speaker changes."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        if not hasattr(self, "_card_widgets") or box_idx not in self._card_widgets:
            return
        box = self.current_doc.boxes[box_idx]
        card_info = self._card_widgets[box_idx]
        lbl_sp = card_info.get("lbl_sp")
        if lbl_sp:
            t = self.theme
            speaker_disp = box.speaker if box.speaker else "(Narration)"
            speaker_color = t["misora_pink"] if box.speaker else t["fg_muted"]
            lbl_sp.config(text=speaker_disp, fg=speaker_color)

    def _on_dialogue_key_up(self, _event: tk.Event) -> Optional[str]:
        """Navigate to previous box when pressing Up at top line of Clean Dialogue View."""
        if self.txt_dialogue.compare("insert linestart", "==", "1.0"):
            if self.current_box_idx > 0:
                self.on_prev_box()
                self.txt_dialogue.mark_set("insert", "end-1c")
                self.txt_dialogue.see("insert")
                return "break"
        return None

    def _on_dialogue_key_down(self, _event: tk.Event) -> Optional[str]:
        """Navigate to next box when pressing Down at bottom line of Clean Dialogue View."""
        if self.txt_dialogue.compare("insert lineend", ">=", "end-1c"):
            if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
                self.on_next_box()
                self.txt_dialogue.mark_set("insert", "1.0")
                self.txt_dialogue.see("insert")
                return "break"
        return None

    def _commit_widget_edit(self, widget: Optional[tk.Widget] = None) -> None:
        """Central edit commit path for all widget edits, ribbon wrappers, cut/paste, and metadata (Rule 11)."""
        if getattr(self, "_suppress_continuous_events", False):
            return
        if getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
            return

        if widget is None:
            widget = self._get_active_text_widget()
        if widget is None:
            return

        # Quick Edit segment widgets (flush whole session if committed)
        if widget in getattr(self, "_qe_seg_widgets", ()):
            self._on_quick_edit_changed()
            self._flush_quick_edit_session()
            return

        # Read-only All Script widgets never mutate document directly
        if getattr(widget, "_as_pool_card", None) is not None or widget == getattr(self, "txt_all_script", None):
            return

        # 1. Continuous View Box 0 Metadata Card (-1)
        if (
            self.current_doc
            and self.current_doc.has_metadata()
            and -1 in getattr(self, "_card_widgets", {})
            and widget == self._card_widgets[-1].get("txt")
        ):
            new_sum = widget.get("1.0", "end-1c")
            meta = self.current_doc.get_metadata()
            old_sum = meta.get("summary", "")
            if old_sum != new_sum:
                self.undo_journal.record(
                    MetadataDelta(
                        file_path=str(self.current_file_path or ""),
                        old_title=meta.get("title", ""),
                        new_title=meta.get("title", ""),
                        old_subtitle=meta.get("subtitle", ""),
                        new_subtitle=meta.get("subtitle", ""),
                        old_summary=old_sum,
                        new_summary=new_sum,
                    ),
                    label="Edit Synopsis"
                )
                self.current_doc.set_metadata(summary=new_sum)
                self._mark_document_dirty(self.current_file_path)
                if hasattr(self, "txt_box0_summary") and self.txt_box0_summary.winfo_exists():
                    self.txt_box0_summary.delete("1.0", tk.END)
                    self.txt_box0_summary.insert("1.0", new_sum)
                self._update_raw_view()
                self._dirty_state_changed()
            return

        # 2. Page View Box 0 Metadata Widgets
        is_box0 = (
            getattr(self, "is_box0_active", False)
            or widget in (
                getattr(self, "txt_box0_summary", None),
                getattr(self, "entry_box0_title", None),
                getattr(self, "entry_box0_subtitle", None),
            )
        )
        if is_box0:
            if self._on_box0_metadata_edited():
                self._dirty_state_changed()
            self._update_box0_char_counter()
            return

        # 2. Speaker Entry
        if widget == getattr(self, "entry_speaker", None):
            self._commit_speaker_edit()
            return

        # 3. Page View Dialogue Editor (txt_dialogue)
        if widget == getattr(self, "txt_dialogue", None):
            if self._on_dialogue_edited():
                self._dirty_state_changed()
            return

        # 4. Continuous View Card text widgets
        if hasattr(self, "_card_widgets") and self._card_widgets:
            for b_idx, card_dict in list(self._card_widgets.items()):
                if card_dict.get("txt") == widget and b_idx >= 0:
                    gutter = card_dict.get("gutter")
                    if self._on_card_text_edited(b_idx, widget, gutter):
                        self._dirty_state_changed()
                    return

        # 5. Continuous View plain text fallback
        if widget == getattr(self, "txt_continuous", None):
            new_tx = widget.get("1.0", "end-1c")
            if new_tx != getattr(self, "_plain_text_content", ""):
                self.undo_journal.record(
                    PlainTextDelta(
                        file_path=str(self.current_file_path or ""),
                        old_content=self._plain_text_content,
                        new_content=new_tx,
                    ),
                    label=f"Edit {self.current_file_path.name if self.current_file_path else 'text'}"
                )
                self._plain_text_content = new_tx
                if self.current_file_path and self.current_file_path in self.open_documents:
                    self.open_documents[self.current_file_path]["plain_text"] = new_tx
                self._mark_document_dirty(self.current_file_path)
                self._dirty_state_changed()
            return

    def _on_dialogue_edited(self) -> bool:
        """Triggered on every keystroke in the single-box Game Display dialogue editor.

        Returns True if a real mutation occurred (content changed), False if no-op (S2).
        Only marks dirty and records undo when content actually changed.
        """
        if self.var_preview_compiled.get():
            return False

        if self.current_doc and self.current_doc.boxes:
            self._flush_quick_edit_session()
            idx = self.current_box_idx
            box = self.current_doc.boxes[idx]
            old_sp = box.speaker
            old_tx = box.clean_text
            new_tx = self.txt_dialogue.get("1.0", "end-1c")
            # S2: guard no-op — dirty/undo only on actual change
            if old_tx == new_tx:
                self._auto_resize_dialogue_box()
                self._highlight_ngui_tags()
                self._highlight_dialogue_matches()
                return False
            box_uid = box.segs[0].record.uid if box.segs else None
            old_segs = [s.text for s in box.segs] if len(box.segs) > 1 else None
            try:
                self.current_doc.inject_box(idx, None, new_tx)
            except Exception as e:
                self.logger.exception(f"Failed to inject box {idx}:", e)
                self.set_status(f"Error updating box #{idx + 1}: {e}", is_error=True)
                return False

            new_segs = None
            if old_segs is not None:
                refreshed_box = next((b for b in self.current_doc.boxes if b.segs and b.segs[0].record.uid == box_uid), None)
                if refreshed_box:
                    new_segs = [s.text for s in refreshed_box.segs]

            delta = BoxEditDelta(
                box_index=idx,
                old_speaker=old_sp,
                new_speaker=old_sp,
                old_text=old_tx,
                new_text=new_tx,
                file_path=str(self.current_file_path or ""),
                box_uid=box_uid,
                source=getattr(self, "_current_edit_source", "keyboard"),
                old_seg_texts=old_segs,
                new_seg_texts=new_segs,
            )
            self.undo_journal.record(delta, label=f"Edit box #{idx + 1}")
            self._modified_boxes.add(idx)
            self._mark_document_dirty(self.current_file_path)
            try:
                self._update_raw_view()
            except Exception:
                pass
            self._auto_resize_dialogue_box()
            self._highlight_ngui_tags()
            self._highlight_dialogue_matches()
            self._update_gutter_clean()
            self._update_char_overflow_indicator(new_tx)
            self._refresh_quick_edit_pane()
            return True
        else:
            old_content = self._plain_text_content
            new_content = self.txt_dialogue.get("1.0", "end-1c")
            # S2: guard no-op
            if old_content == new_content:
                self._auto_resize_dialogue_box()
                return False
            self.undo_journal.record(
                PlainTextDelta(
                    file_path=str(self.current_file_path or ""),
                    old_content=old_content,
                    new_content=new_content,
                ),
                label=f"Edit {self.current_file_path.name if self.current_file_path else 'text'}"
            )
            self._plain_text_content = new_content
            if self.current_file_path and self.current_file_path in self.open_documents:
                self.open_documents[self.current_file_path]["plain_text"] = new_content
            self._mark_document_dirty(self.current_file_path)
            self._auto_resize_dialogue_box()
            self._highlight_ngui_tags()
            self._highlight_dialogue_matches()
            self._update_gutter_clean()
            self._update_char_overflow_indicator(new_content)
            return True

    def _update_box0_char_counter(self) -> None:
        if not hasattr(self, "lbl_box0_summary_len") or not hasattr(self, "txt_box0_summary"):
            return
        txt = self.txt_box0_summary.get("1.0", "end-1c")
        chars = len(txt)
        lines = txt.count("\n") + (1 if txt else 0)
        self.lbl_box0_summary_len.config(
            text=f"Summary: {chars} chars | {lines} lines (In-game display: ~3-4 lines)"
        )

    def _on_box0_metadata_edited(self) -> bool:
        """Triggered on keystroke when editing Episode Title, Subtitle, or Synopsis in Box 0. Returns True if mutated (BUG-30)."""
        if not self.current_doc or not self.current_doc.has_metadata():
            return False
        self._flush_quick_edit_session()
        meta = self.current_doc.get_metadata()
        old_title = meta.get("title", "")
        old_subtitle = meta.get("subtitle", "")
        old_summary = meta.get("summary", "")

        new_title = self.var_box0_title.get()
        new_subtitle = self.var_box0_subtitle.get()
        new_summary = self.txt_box0_summary.get("1.0", "end-1c")

        if (old_title, old_subtitle, old_summary) != (new_title, new_subtitle, new_summary):
            self.undo_journal.record(
                MetadataDelta(
                    file_path=str(self.current_file_path or ""),
                    old_title=old_title,
                    new_title=new_title,
                    old_subtitle=old_subtitle,
                    new_subtitle=new_subtitle,
                    old_summary=old_summary,
                    new_summary=new_summary,
                ),
                label="Edit story metadata (Box 0)"
            )
            self.current_doc.set_metadata(title=new_title, subtitle=new_subtitle, summary=new_summary)
            self._mark_document_dirty(self.current_file_path)
            if hasattr(self, "_card_widgets") and -1 in self._card_widgets:
                c0_txt = self._card_widgets[-1].get("txt")
                if c0_txt and c0_txt.winfo_exists():
                    c0_txt.delete("1.0", tk.END)
                    c0_txt.insert("1.0", new_summary)
            self._update_box0_char_counter()
            self._update_raw_view()
            return True
        return False

    def _navigate_pinned_speaker(self, direction: str) -> None:
        """Navigate Prev/Next strictly within current StoryDocument matching _pinned_speaker_name (no wrap-around; U-02)."""
        self._flush_quick_edit_session()
        doc = self.current_doc
        if not doc or not doc.boxes:
            return
        target_sp = self._pinned_speaker_name
        matches = [i for i, b in enumerate(doc.boxes) if b.speaker == target_sp]
        disp = target_sp if target_sp else "(Narration)"
        total_m = len(matches)

        if direction == "next":
            start = 0 if getattr(self, "is_box0_active", False) else (self.current_box_idx + 1)
            nxt = next((i for i in matches if i >= start), None)
            if nxt is None:
                self.show_toast(f"Speaker {disp} — this is the last time speaking in this chapter")
                return
            self.is_box0_active = False
            self.current_box_idx = nxt
            k = matches.index(nxt) + 1
        else:
            if getattr(self, "is_box0_active", False):
                self.show_toast(f"Speaker {disp} — this is the first time speaking in this chapter")
                return
            prv = next((i for i in reversed(matches) if i < self.current_box_idx), None)
            if prv is None:
                self.show_toast(f"Speaker {disp} — this is the first time speaking in this chapter")
                return
            self.is_box0_active = False
            self.current_box_idx = prv
            k = matches.index(prv) + 1

        if self.var_continuous_view.get():
            self._focus_continuous_box(self.current_box_idx, move_cursor=True)
        else:
            self._update_views()
        self.show_toast(f"Speaker {disp} — Box #{self.current_box_idx + 1} ({k} of {total_m})")

    def on_prev_box(self) -> None:
        self._flush_quick_edit_session()
        self._close_speaker_autocomplete()
        if getattr(self, "_is_speaker_pinned", False) and self._pinned_speaker_name is not None:
            self._navigate_pinned_speaker("prev")
            return
        if self.is_box0_active:
            return

        if self.current_doc and self.current_box_idx == 0:
            if self.current_doc.has_metadata():
                self.is_box0_active = True
                if self.var_continuous_view.get():
                    self._focus_continuous_box(-1, move_cursor=True)
                else:
                    self._update_views()
            return

        if self.current_doc and self.current_box_idx > 0:
            self.current_box_idx -= 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
            else:
                self._update_views()

    def on_next_box(self) -> None:
        self._flush_quick_edit_session()
        self._close_speaker_autocomplete()
        if getattr(self, "_is_speaker_pinned", False) and self._pinned_speaker_name is not None:
            self._navigate_pinned_speaker("next")
            return
        if self.is_box0_active:
            self.is_box0_active = False
            self.current_box_idx = 0
            if self.var_continuous_view.get():
                self._focus_continuous_box(0, move_cursor=True)
            else:
                self._update_views()
            return

        if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
            self.current_box_idx += 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
            else:
                self._update_views()

    def is_box_locked(self, box_idx: int) -> bool:
        """Check if dialogue box at box_idx is locked against translation / batch mutations (Rule 20 D8 / S06)."""
        if self.current_doc and 0 <= box_idx < len(self.current_doc.boxes):
            b_uid = _get_box_uid(self.current_doc.boxes[box_idx])
            if b_uid is not None and b_uid in getattr(self, "_locked_box_uids", set()):
                return True
        return box_idx in getattr(self, "_locked_boxes", set())

    def _on_toggle_card_lock(self, box_idx: int) -> None:
        """Toggle Translation Lock on a specific dialogue box card."""
        if not self.current_doc or not self.current_doc.boxes:
            return
        if not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        self.current_box_idx = box_idx
        self.is_box0_active = False
        self.on_toggle_lock_current_box()

    def on_toggle_lock_current_box(self) -> None:
        """Toggle Translation Lock on active dialogue box (Ctrl+L / Rule 20 D8 / S06)."""
        if not self.current_doc or not self.current_doc.boxes:
            return
        if getattr(self, "is_box0_active", False):
            self.show_toast("Box 0 metadata cannot be locked.")
            return
        b_idx = self.current_box_idx
        if not (0 <= b_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[b_idx]
        b_uid = _get_box_uid(box)

        if not hasattr(self, "_locked_box_uids"):
            self._locked_box_uids = set()
        if not hasattr(self, "_locked_boxes"):
            self._locked_boxes = set()

        is_currently_locked = (b_uid is not None and b_uid in self._locked_box_uids) or (b_idx in self._locked_boxes)
        if is_currently_locked:
            if b_uid is not None:
                self._locked_box_uids.discard(b_uid)
            self._locked_boxes.discard(b_idx)
            self.show_toast(f"🔓 Box {b_idx + 1} unlocked")
        else:
            if b_uid is not None:
                self._locked_box_uids.add(b_uid)
            self._locked_boxes.add(b_idx)
            self.show_toast(f"🔒 Box {b_idx + 1} locked from batch/paste edits")

        if self.current_file_path:
            cur_p = Path(self.current_file_path).resolve()
            if cur_p in self.open_documents:
                self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            if hasattr(self, "_patch_as_visible_card_header"):
                self._patch_as_visible_card_header(b_idx)
            if hasattr(self, "_sync_as_active_highlight"):
                self._sync_as_active_highlight()
            self._update_raw_view()
        else:
            self._update_views()

    def _resync_box_indices_from_uids(self) -> None:
        """Re-sync positional indices (_locked_boxes, _modified_boxes, _original_box_texts) from authoritative UIDs (S06 / S07)."""
        if self.current_doc and self.current_doc.boxes:
            if hasattr(self, "_locked_box_uids"):
                self._locked_boxes = {i for i, b in enumerate(self.current_doc.boxes) if _get_box_uid(b) in self._locked_box_uids}
            if hasattr(self, "_modified_box_uids"):
                self._modified_boxes = {i for i, b in enumerate(self.current_doc.boxes) if _get_box_uid(b) in self._modified_box_uids}
            if hasattr(self, "_original_jp_by_uid"):
                self._original_box_texts = {i: self._original_jp_by_uid.get(_get_box_uid(b), "") for i, b in enumerate(self.current_doc.boxes)}
        else:
            self._locked_boxes = set()
            self._modified_boxes = set()
            self._original_box_texts = {}

    def _get_dialogue_measure_font(self) -> tkfont.Font:
        """Return a cached tkfont.Font matching the active dialogue editor font."""
        d_fam, d_weight = self._resolve_active_dialogue_font_parts()
        d_sz = self.dialogue_font_size
        weight = d_weight or "normal"
        cached = getattr(self, "_dialogue_measure_font", None)
        if cached is None:
            cached = tkfont.Font(root=self, family=d_fam, size=d_sz, weight=weight)
            self._dialogue_measure_font = cached
        else:
            try:
                if (
                    cached.cget("family") != d_fam
                    or int(cached.cget("size")) != d_sz
                    or cached.cget("weight") != weight
                ):
                    cached.configure(family=d_fam, size=d_sz, weight=weight)
            except Exception:
                cached = tkfont.Font(root=self, family=d_fam, size=d_sz, weight=weight)
                self._dialogue_measure_font = cached
        return cached

    def _get_ruler_measure_font(self) -> tkfont.Font:
        """Return a cached tkfont.Font locked to Nunito Bold for constant 54d ruler calibration (U19)."""
        if hasattr(self, "font_manager"):
            r_fam, r_weight = self.font_manager.resolve_font_parts(
                PRESET_GLOBAL, available_families=self._get_available_font_families()
            )
        else:
            r_fam, r_weight = ("Segoe UI", None)
        r_sz = self.dialogue_font_size
        weight = r_weight or "normal"
        cached = getattr(self, "_ruler_measure_font", None)
        if cached is None:
            cached = tkfont.Font(root=self, family=r_fam, size=r_sz, weight=weight)
            self._ruler_measure_font = cached
        else:
            try:
                if (
                    cached.cget("family") != r_fam
                    or int(cached.cget("size")) != r_sz
                    or cached.cget("weight") != weight
                ):
                    cached.configure(family=r_fam, size=r_sz, weight=weight)
            except Exception:
                cached = tkfont.Font(root=self, family=r_fam, size=r_sz, weight=weight)
                self._ruler_measure_font = cached
        return cached

    def _get_54d_reference_safe_w(self) -> int:
        """Return canonical 54 digit-width pixel boundary using Nunito Bold reference font (U-07)."""
        rf = self._get_ruler_measure_font()
        sample = "1234567890" * (DIALOGUE_MAX_DIGITS // 10) + "1234567890"[: (DIALOGUE_MAX_DIGITS % 10)]
        return max(1, int(rf.measure(sample)))

