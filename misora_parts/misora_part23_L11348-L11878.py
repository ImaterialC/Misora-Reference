# misora.py PART 23/46 | ORIG L11348-L11878/24390 | SHA:0c6620dfbde8
# SYMS: L11348:MisoraApp._layout_as_visible_cards, L11465:MisoraApp._on_as_scrollbar, L11485:MisoraApp._on_as_mousewheel, L11501:MisoraApp._on_as_card_shift_mousewheel, L11509:MisoraApp._on_as_card_key_scroll, L11533:MisoraApp._on_as_card_sel_click, L11545:MisoraApp._on_as_card_lock_click, L11553:MisoraApp._on_as_box0_sel_click, L11564:MisoraApp._on_as_box0_click, L11577:MisoraApp._on_as_box0_double_click, L11585:MisoraApp._on_as_card_click, L11600:MisoraApp._on_as_card_double_click, L11610:MisoraApp._render_continuous_view, L11691:MisoraApp._focus_continuous_box, L11752:MisoraApp._find_continuous_box_at_index, L11758:MisoraApp._nearest_continuous_box_to_index, L11762:MisoraApp._on_continuous_cursor_moved, L11765:MisoraApp._on_continuous_key_guard, L11768:MisoraApp._on_continuous_copy, L11771:MisoraApp._on_continuous_paste_guard, L11774:MisoraApp._on_continuous_cut_guard, L11777:MisoraApp._on_continuous_key_release, L11780:MisoraApp._sync_continuous_box_from_widget, L11783:MisoraApp._highlight_dialogue_matches, L11817:MisoraApp._highlight_continuous_matches, L11828:MisoraApp._update_bottom_tab_styles, L11857:MisoraApp._switch_bottom_tab

    def _layout_as_visible_cards(
        self,
        viewport_w_override: Optional[int] = None,
        viewport_h_override: Optional[int] = None,
        force_rebind: bool = False,
    ) -> None:
        """Recycle pool cards onto visible logical slots based on `_as_scroll_y`."""
        if not hasattr(self, "cont_canvas") or not self.cont_canvas.winfo_exists():
            return
        if not self.current_doc or not self._as_slots:
            self._as_visible_cards.clear()
            self._as_highlighted_idx = None
            for card in self._as_card_pool:
                card.bound_box_idx = None
                card.bound_box_uid = None
                if card.win_id is not None:
                    self.cont_canvas.itemconfigure(card.win_id, state="hidden")
            if self._as_box0_card is not None and self._as_box0_card.win_id is not None:
                self.cont_canvas.itemconfigure(self._as_box0_card.win_id, state="hidden")
            self._update_as_scrollbar_thumb(viewport_h_override or 520)
            return

        vw, vh = self._get_as_viewport_size()
        if viewport_w_override is not None and viewport_w_override > 1:
            vw = viewport_w_override
        if viewport_h_override is not None and viewport_h_override > 1:
            vh = viewport_h_override

        max_scroll = max(0.0, float(self._as_total_height - vh))
        self._as_scroll_y = max(0.0, min(self._as_scroll_y, max_scroll))
        self._update_as_scrollbar_thumb(vh)

        card_w = max(self._as_body_w + 28, vw - 24)
        pad_x = 12
        top_edge = self._as_scroll_y - 40
        bot_edge = self._as_scroll_y + vh + 40

        # Box 0 slot if present at slot 0
        dlg_start_slot = 0
        if self._as_slots[0].get("box_idx") == -1:
            dlg_start_slot = 1
            b0_top = self._as_slot_offsets[0]
            b0_h = self._as_slot_heights[0]
            box0 = self._ensure_as_box0_card()
            was_box0 = (self._as_highlighted_idx == -1)
            is_box0_now = bool(getattr(self, "is_box0_active", False))
            if force_rebind or (is_box0_now != was_box0) or self._as_highlighted_idx is None:
                self._bind_as_box0_card()
            if b0_top + b0_h >= top_edge and b0_top <= bot_edge:
                self.cont_canvas.coords(box0.win_id, pad_x, int(round(b0_top - self._as_scroll_y)))
                self.cont_canvas.itemconfigure(box0.win_id, state="normal", width=card_w, height=b0_h)
            else:
                self.cont_canvas.itemconfigure(box0.win_id, state="hidden")
        elif self._as_box0_card is not None and self._as_box0_card.win_id is not None:
            self.cont_canvas.itemconfigure(self._as_box0_card.win_id, state="hidden")

        # Determine visible dialogue slot range using binary search on offsets
        import bisect
        desired_slots: List[int] = []
        if dlg_start_slot < len(self._as_slots):
            dlg_offsets = self._as_slot_offsets[dlg_start_slot:]
            first_rel = max(0, bisect.bisect_right(dlg_offsets, top_edge) - 1)
            for rel_i in range(first_rel, len(dlg_offsets)):
                s_idx = dlg_start_slot + rel_i
                s_top = self._as_slot_offsets[s_idx]
                s_h = self._as_slot_heights[s_idx]
                if s_top > bot_edge:
                    break
                if s_top + s_h >= top_edge:
                    desired_slots.append(s_idx)

        # Cap to pool size (if viewport is huge, ensure pool covers desired_slots)
        if len(desired_slots) > len(self._as_card_pool):
            self._ensure_as_pool_capacity(vh + len(desired_slots) * 20)

        desired_by_box = {self._as_slots[s]["box_idx"]: s for s in desired_slots}
        reused_cards: Dict[int, _AllScriptPoolCard] = {}
        free_cards: List[_AllScriptPoolCard] = []

        for card in self._as_card_pool:
            b_idx = card.bound_box_idx
            if b_idx is not None and b_idx in desired_by_box:
                reused_cards[b_idx] = card
            else:
                card.bound_box_idx = None
                card.bound_box_uid = None
                free_cards.append(card)

        new_visible: Dict[int, _AllScriptPoolCard] = {}
        for s_idx in desired_slots:
            b_idx = self._as_slots[s_idx]["box_idx"]
            s_top = self._as_slot_offsets[s_idx]
            s_h = self._as_slot_heights[s_idx]
            card = reused_cards.get(b_idx)
            if card is None:
                if not free_cards:
                    continue
                card = free_cards.pop()
                self._bind_as_pool_card(card, b_idx)
            elif force_rebind or card.bound_box_uid != _get_box_uid(self.current_doc.boxes[b_idx]):
                self._bind_as_pool_card(card, b_idx)
            else:
                is_active = (not getattr(self, "is_box0_active", False)) and (b_idx == self.current_box_idx)
                self._apply_as_card_visual_state(card, is_active)
            new_visible[b_idx] = card
            self.cont_canvas.coords(card.win_id, pad_x, int(round(s_top - self._as_scroll_y)))
            self.cont_canvas.itemconfigure(card.win_id, state="normal", width=card_w, height=s_h)

        for card in free_cards:
            card.bound_box_idx = None
            card.bound_box_uid = None
            if card.win_id is not None:
                self.cont_canvas.itemconfigure(card.win_id, state="hidden")

        self._as_visible_cards = new_visible
        self._as_highlighted_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx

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

