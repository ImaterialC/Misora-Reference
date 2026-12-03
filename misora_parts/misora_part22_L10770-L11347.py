# misora.py PART 22/46 | ORIG L10770-L11347/24390 | SHA:0c6620dfbde8
# SYMS: L10770:MisoraApp._on_card_paste_caret, L10915:MisoraApp._on_size_dropdown_clicked, L10930:MisoraApp.on_insert_font_size, L10965:MisoraApp._get_as_viewport_size, L10986:MisoraApp._compute_as_card_metrics, L11002:MisoraApp._ensure_as_pool_capacity, L11033:MisoraApp._recompute_as_pool_for_height, L11039:MisoraApp._on_as_viewport_resized, L11063:MisoraApp._recompute_as_box0_height, L11087:MisoraApp._rebuild_as_slots, L11111:MisoraApp._ensure_as_box0_card, L11118:MisoraApp._bind_as_box0_card, L11167:MisoraApp._apply_as_card_visual_state, L11196:MisoraApp._patch_as_card_header, L11225:MisoraApp._populate_as_card_body, L11268:MisoraApp._bind_as_pool_card, L11289:MisoraApp._patch_as_visible_card_body, L11297:MisoraApp._patch_as_visible_card_header, L11304:MisoraApp._refresh_as_visible_selection_slots, L11314:MisoraApp._sync_as_active_highlight, L11333:MisoraApp._set_as_active_card, L11337:MisoraApp._update_as_scrollbar_thumb

    def _on_card_paste_caret(self, box_idx: int, txt_widget: tk.Text) -> str:
        """Intercept paste on card editors to perform caret-aware paste or CSIF handling."""
        clip_text = self.safe_clipboard_get()
        if not clip_text:
            return ""

        if sniff_format(clip_text) == "csif":
            self._handle_editor_csif_paste(txt_widget, clip_text)
            return "break"

        if "\n\n\n" not in clip_text:
            return ""

        chunks = clip_text.split("\n\n\n")
        if len(chunks) <= 1:
            return ""

        try:
            sel_ranges = txt_widget.tag_ranges("sel")
            if sel_ranges:
                head = txt_widget.get("1.0", sel_ranges[0])
                tail = txt_widget.get(sel_ranges[1], "end-1c")
            else:
                ins = txt_widget.index("insert")
                head = txt_widget.get("1.0", ins)
                tail = txt_widget.get(ins, "end-1c")
        except Exception:
            head = txt_widget.get("1.0", "end-1c")
            tail = ""

        if not self.current_doc or not self.current_doc.boxes:
            return "break"

        # Check if all target boxes are locked (Technical Guard 2 / BUG-10)
        total_boxes = len(self.current_doc.boxes)
        targets_to_mutate = []
        for offset in range(len(chunks)):
            t_idx = box_idx + offset
            if t_idx < total_boxes:
                if not self.is_box_locked(t_idx):
                    targets_to_mutate.append(t_idx)
            else:
                targets_to_mutate.append(t_idx)

        if not targets_to_mutate:
            self.show_toast("🔒 All target boxes are locked against edits.")
            return "break"

        mutated_count = 0
        self._flush_quick_edit_session()
        self._sync_modified_uids_from_indices()
        self.undo_journal.begin_batch("Multi-box Delimiter Paste")
        try:
            if not self.is_box_locked(box_idx):
                b0 = self.current_doc.boxes[box_idx]
                first_text = head + chunks[0]
                self.current_doc.inject_box(box_idx, None, first_text)
                self.undo_journal.record(
                    BoxEditDelta(
                        box_index=box_idx,
                        old_speaker=b0.speaker,
                        new_speaker=b0.speaker,
                        old_text=b0.clean_text,
                        new_text=first_text,
                        file_path=str(self.current_file_path or ""),
                        box_uid=b0.uid,
                        source="paste_caret",
                    )
                )
                self._modified_boxes.add(box_idx)
                if not hasattr(self, "_modified_box_uids"):
                    self._modified_box_uids = set()
                b0_uid = _get_box_uid(self.current_doc.boxes[box_idx])
                if b0_uid is not None:
                    self._modified_box_uids.add(b0_uid)
                mutated_count += 1

            for offset, chunk in enumerate(chunks[1:], start=1):
                target_idx = box_idx + offset
                if target_idx < len(self.current_doc.boxes) and self.is_box_locked(target_idx):
                    continue
                is_last = (offset == len(chunks) - 1)
                if target_idx < len(self.current_doc.boxes):
                    orig_b = self.current_doc.boxes[target_idx]
                    orig_text = orig_b.clean_text
                    new_text = (chunk + tail + orig_text) if is_last else (chunk + orig_text)
                    self.current_doc.inject_box(target_idx, None, new_text)
                    self.undo_journal.record(
                        BoxEditDelta(
                            box_index=target_idx,
                            old_speaker=orig_b.speaker,
                            new_speaker=orig_b.speaker,
                            old_text=orig_text,
                            new_text=new_text,
                            file_path=str(self.current_file_path or ""),
                            box_uid=orig_b.uid,
                            source="paste_caret",
                        )
                    )
                    self._modified_boxes.add(target_idx)
                    if not hasattr(self, "_modified_box_uids"):
                        self._modified_box_uids = set()
                    ob_uid = _get_box_uid(self.current_doc.boxes[target_idx])
                    if ob_uid is not None:
                        self._modified_box_uids.add(ob_uid)
                    mutated_count += 1
                else:
                    new_text = (chunk + tail) if is_last else chunk
                    snap = BoxSnapshot(speaker="", voice_cue="", kind="tag", seg_texts=[new_text])
                    inserted_box = self.current_doc.insert_box(target_idx, snap)
                    ins_uid = _get_box_uid(inserted_box)
                    if not hasattr(self, "_modified_box_uids"):
                        self._modified_box_uids = set()
                    if ins_uid is not None:
                        self._modified_box_uids.add(ins_uid)
                    self.undo_journal.record(
                        BoxStructuralDelta(
                            op_type="insert",
                            box_index=target_idx,
                            snapshots=[snap],
                            file_path=str(self.current_file_path or ""),
                            jp_keys=[None],
                        )
                    )
                    self._modified_boxes.add(target_idx)
                    mutated_count += 1
        finally:
            self.undo_journal.end_batch()

        if mutated_count > 0:
            if self.current_file_path and hasattr(self, "open_documents") and hasattr(self, "_modified_box_uids"):
                open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
            self._resync_box_indices_from_uids()
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
                self._render_continuous_view()
            self._sync_clean_view_to_current_box()
            self.show_toast(f"Pasted across {mutated_count} box(es)")
        else:
            self.show_toast("🔒 Target box(es) were locked; no edits applied.")
        return "break"

    def _on_size_dropdown_clicked(self) -> None:
        """Show dropdown menu for selecting font size scaling tags."""
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label="Small (80%)", command=lambda: self.on_insert_font_size("80%"))
        menu.add_command(label="Normal (100% / Reset)", command=lambda: self.on_insert_font_size(None))
        menu.add_command(label="Large (130%)", command=lambda: self.on_insert_font_size("130%"))
        menu.add_command(label="Extra Large / Roar (160%)", command=lambda: self.on_insert_font_size("160%"))
        menu.add_command(label="Huge (200%)", command=lambda: self.on_insert_font_size("200%"))
        try:
            x = self.winfo_pointerx()
            y = self.winfo_pointery()
            menu.tk_popup(x, y)
        finally:
            menu.grab_release()

    def on_insert_font_size(self, size_val: Optional[str]) -> None:
        """Insert font size tags (<size=...>...</size>) around selection or at caret."""
        if not getattr(self, "is_box0_active", False) and self.current_doc and self.is_box_locked(self.current_box_idx):
            self.show_toast(f"Box #{self.current_box_idx + 1} is locked.")
            return

        if self.var_continuous_view.get() and self.current_doc:
            self.var_continuous_view.set(False)
            self._on_toggle_continuous_view()

        target = self.txt_dialogue
        if self.var_continuous_view.get() and hasattr(self, "_card_widgets") and self.current_box_idx in self._card_widgets:
            target = self._get_card_text_widget(self.current_box_idx)

        if size_val:
            open_t = f"<size={size_val}>"
            close_t = "</size>"
            try:
                sel_first = target.index("sel.first")
                sel_last = target.index("sel.last")
                sel_txt = target.get(sel_first, sel_last)
                target.delete(sel_first, sel_last)
                target.insert(sel_first, f"{open_t}{sel_txt}{close_t}")
            except tk.TclError:
                target.insert(tk.INSERT, f"{open_t}{close_t}")
                target.mark_set(tk.INSERT, f"{tk.INSERT} - {len(close_t)}c")
        else:
            target.insert(tk.INSERT, "</size>")

        target.focus_set()
        self._commit_widget_edit(target)

    # -------------------------------------------------------------------------
    # S10 Virtualized All Script Card Pool (U-15, U-17, U-20, U-04) & Quick Edit (U-03)
    # -------------------------------------------------------------------------
    def _get_as_viewport_size(self) -> Tuple[int, int]:
        """Return current All Script canvas viewport (width, height) in pixels."""
        vw = 0
        vh = 0
        if hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
            try:
                vw = int(self.cont_canvas.winfo_width() or 0)
                vh = int(self.cont_canvas.winfo_height() or 0)
            except Exception:
                vw = vh = 0
        if vw <= 1:
            try:
                vw = int(self.cont_canvas.winfo_reqwidth() or 0)
            except Exception:
                vw = 0
        if vw <= 1:
            vw = 760
        if vh <= 1:
            vh = 520
        return vw, vh

    def _compute_as_card_metrics(self) -> None:
        """Compute constant 54d body width and active-font 3-line body height (S10 Guardrail #2)."""
        safe_w = self._get_54d_reference_safe_w()
        body_bd = 1
        body_padx = 8
        body_pady = 4
        # Pixel container width locked to canonical Nunito Bold 54d reference (identical across Global/JP presets)
        self._as_body_w = safe_w + (body_padx * 2) + (body_bd * 2) + 2
        f = self._get_dialogue_measure_font()
        line_h = max(16, int(f.metrics("linespace") or 18))
        self._as_body_h = (line_h * 3) + (body_pady * 2) + (body_bd * 2) + 4
        hdr_h = 30
        pad_bottom = 8
        gap = 8
        self._as_card_slot_h = hdr_h + self._as_body_h + pad_bottom + gap

    def _ensure_as_pool_capacity(self, viewport_h: int) -> None:
        """Size pooled card count dynamically from ceil(viewport_h / slot_h) + overscan."""
        if not hasattr(self, "cont_canvas") or not self.cont_canvas.winfo_exists():
            return
        slot_h = max(1, int(getattr(self, "_as_card_slot_h", 120) or 120))
        overscan = int(getattr(self, "_as_pool_overscan", 3) or 3)
        needed = max(4, math.ceil(max(1, viewport_h) / slot_h) + overscan)

        while len(self._as_card_pool) < needed:
            card = _AllScriptPoolCard(self.cont_canvas, self)
            card.win_id = self.cont_canvas.create_window(-2000, -2000, window=card, anchor="nw", state="hidden")
            self._as_card_pool.append(card)

        if len(self._as_card_pool) > needed + 6:
            keep = needed + 2
            while len(self._as_card_pool) > keep:
                victim = None
                for c in reversed(self._as_card_pool):
                    if c.bound_box_idx is None:
                        victim = c
                        break
                if victim is None:
                    break
                self._as_card_pool.remove(victim)
                try:
                    if victim.win_id is not None:
                        self.cont_canvas.delete(victim.win_id)
                    victim.destroy()
                except Exception:
                    pass

    def _recompute_as_pool_for_height(self, viewport_h: int) -> None:
        """Recompute pool capacity for `viewport_h` and re-layout visible cards."""
        self._compute_as_card_metrics()
        self._ensure_as_pool_capacity(max(120, int(viewport_h)))
        self._layout_as_visible_cards(viewport_h_override=max(120, int(viewport_h)))

    def _on_as_viewport_resized(self, width: int, height: int) -> None:
        """Handle All Script canvas resize without rebuilding document slots unnecessarily."""
        self._cont_resize_job = None
        if not getattr(self, "var_continuous_view", None) or not self.var_continuous_view.get():
            return
        if not self.current_doc or not self.current_doc.boxes:
            return
        if height > 1:
            self._compute_as_card_metrics()
            self._ensure_as_pool_capacity(height)
            # Recompute Box 0 height if metadata exists so long synopses never clip/overlap Box 1
            if self._as_slots and self._as_slots[0].get("box_idx") == -1:
                vw, _ = self._get_as_viewport_size()
                card_w = max(self._as_body_w + 28, vw - 24)
                box0_h = self._recompute_as_box0_height(card_w)
                self._as_slot_heights[0] = box0_h
                y_off = 8
                for i, h in enumerate(self._as_slot_heights):
                    self._as_slot_offsets[i] = y_off
                    y_off += h + 8
                self._as_total_height = max(0, y_off)
            self._layout_as_visible_cards(viewport_w_override=width if width > 1 else None, viewport_h_override=height)
            self._redraw_pixel_rulers()

    def _recompute_as_box0_height(self, card_w: int) -> int:
        """Measure Box 0 full-width wrapped metadata/synopsis block height dynamically (U-17, U-18)."""
        if not self.current_doc or not self.current_doc.has_metadata():
            return 0
        meta = self.current_doc.get_metadata()
        summary = meta.get("summary", "") or ""
        f = self._get_dialogue_measure_font()
        line_h = max(16, int(f.metrics("linespace") or 18))
        avail_w = max(160, card_w - 52)
        est_lines = 0
        for raw_ln in (summary.split("\n") if summary else [""]):
            px = int(f.measure(raw_ln)) if raw_ln else 0
            est_lines += max(1, math.ceil(max(1, px) / avail_w))
        box0 = getattr(self, "_as_box0_card", None)
        if box0 is not None and box0.winfo_exists() and box0.txt_summary.winfo_exists():
            try:
                disp = box0.txt_summary.count("1.0", "end-1c", "displaylines")
                if disp and disp[0] and box0.txt_summary.winfo_width() > 40:
                    est_lines = max(est_lines, int(disp[0]))
            except Exception:
                pass
        est_lines = max(2, est_lines)
        return 74 + (est_lines * line_h) + 22

    def _rebuild_as_slots(self, card_w: int) -> None:
        """Build logical offsets and heights for Box 0 + N dialogue cards."""
        self._as_slots = []
        self._as_slot_offsets = []
        self._as_slot_heights = []
        y = 8
        if self.current_doc and self.current_doc.has_metadata():
            self._ensure_as_box0_card()
            self._bind_as_box0_card()
            b0_h = self._recompute_as_box0_height(card_w)
            self._as_slots.append({"box_idx": -1})
            self._as_slot_offsets.append(y)
            self._as_slot_heights.append(b0_h)
            y += b0_h + 8

        card_h = max(60, int(self._as_card_slot_h) - 8)
        if self.current_doc and self.current_doc.boxes:
            for i in range(len(self.current_doc.boxes)):
                self._as_slots.append({"box_idx": i})
                self._as_slot_offsets.append(y)
                self._as_slot_heights.append(card_h)
                y += card_h + 8
        self._as_total_height = max(0, y)

    def _ensure_as_box0_card(self) -> _AllScriptBox0Card:
        if self._as_box0_card is None or not self._as_box0_card.winfo_exists():
            box0 = _AllScriptBox0Card(self.cont_canvas, self)
            box0.win_id = self.cont_canvas.create_window(-2000, -2000, window=box0, anchor="nw", state="hidden")
            self._as_box0_card = box0
        return self._as_box0_card

    def _bind_as_box0_card(self) -> None:
        if not self.current_doc or not self.current_doc.has_metadata():
            return
        box0 = self._ensure_as_box0_card()
        t = self.theme
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        is_active = bool(getattr(self, "is_box0_active", False))
        sel_mode = bool(self.var_select_box_mode.get())
        sel_tok = ("[x] " if -1 in self._selected_boxes else "[ ] ") if sel_mode else "    "
        hdr_bg = t["highlight_bg"] if is_active else ("#dfd1f5" if self._is_light_theme() else "#2d1d29")
        card_bg = t["bg_panel"]
        border_col = t["misora_pink"] if is_active else t["border"]
        border_w = 2 if is_active else 1

        box0.configure(bg=card_bg, highlightbackground=border_col, highlightcolor=border_col, highlightthickness=border_w)
        box0.hdr.configure(bg=hdr_bg)
        box0.sel_slot.configure(bg=hdr_bg)
        box0.lbl_sel.configure(text=sel_tok, bg=hdr_bg, fg=t["misora_pink"])
        box0.lbl_lock_pad.configure(bg=hdr_bg)
        box0.lbl_badge.configure(
            text="▶ [BOX #000]" if is_active else "◆ [BOX #000]",
            bg=hdr_bg,
            fg=t["misora_pink"],
        )
        box0.lbl_title_tag.configure(bg=hdr_bg, fg=best_contrast_fg(hdr_bg, t["fg_text"], "#ffffff"))

        meta = self.current_doc.get_metadata()
        box0.lbl_meta.configure(
            text=f"Title: {meta.get('title', '')}   |   Subtitle: {meta.get('subtitle', '')}",
            bg=card_bg,
            fg=t["fg_muted"],
            font=("Segoe UI", max(8, d_sz - 2), "bold"),
        )
        box0.txt_summary.configure(
            state="normal",
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=editor_fg,
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
        )
        box0.txt_summary.delete("1.0", tk.END)
        box0.txt_summary.insert("1.0", meta.get("summary", ""))
        box0.txt_summary.tag_remove("line_overflow", "1.0", tk.END)
        box0.txt_summary.tag_remove("gutter_overflow", "1.0", tk.END)
        box0.txt_summary.config(state="disabled")

    def _apply_as_card_visual_state(self, card: _AllScriptPoolCard, is_active: bool) -> None:
        """Apply distinct active highlight vs inactive card styling in-place (U-04)."""
        t = self.theme
        hdr_bg = t["highlight_bg"] if is_active else t["bg_panel"]
        card_bg = t["highlight_bg"] if is_active else t["bg_panel"]
        border_col = t["misora_pink"] if is_active else t["border"]
        border_w = 2 if is_active else 1
        hdr_fg = best_contrast_fg(hdr_bg, t["fg_text"], "#ffffff")

        card.configure(bg=card_bg, highlightbackground=border_col, highlightcolor=border_col, highlightthickness=border_w)
        card.hdr.configure(bg=hdr_bg)
        card.sel_slot.configure(bg=hdr_bg)
        card.lbl_sel.configure(bg=hdr_bg, fg=t["misora_pink"])
        card.lbl_lock.configure(bg=hdr_bg, fg=t["accent_yellow"])
        b_idx = card.bound_box_idx
        box_num = (b_idx + 1) if b_idx is not None else 0
        card.lbl_badge.configure(
            text=f"{'▶' if is_active else '◆'} [BOX #{box_num:03d}]",
            bg=hdr_bg,
            fg=t["misora_pink"],
        )
        is_spoken = False
        if b_idx is not None and self.current_doc and 0 <= b_idx < len(self.current_doc.boxes):
            is_spoken = bool(self.current_doc.boxes[b_idx].speaker)
        card.lbl_speaker.configure(bg=hdr_bg, fg=hdr_fg if is_spoken else t["fg_muted"])
        card.lbl_voice.configure(bg=hdr_bg, fg=t["accent_blue"])
        card.lbl_segs.configure(bg=hdr_bg, fg=t["misora_pink"])
        card.body_wrap.configure(bg=card_bg)

    def _patch_as_card_header(self, card: _AllScriptPoolCard, box_idx: int) -> None:
        """Update header badges (select, lock, speaker, voice, segs) of a bound card in-place."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[box_idx]
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        sel_mode = bool(self.var_select_box_mode.get())
        sel_tok = ("[x] " if box_idx in self._selected_boxes else "[ ] ") if sel_mode else "    "
        is_locked = self.is_box_locked(box_idx)
        lk_tok = "🔒" if is_locked else "🔓"

        card.lbl_sel.config(text=sel_tok)
        card.lbl_lock.config(text=lk_tok)
        card.lbl_speaker.config(
            text=box.speaker if box.speaker else "(Narration)",
            font=(d_fam, max(9, d_sz - 1), "bold") if box.speaker else (d_fam, max(8, d_sz - 2), "italic"),
        )
        card.lbl_voice.config(
            text=f"♪ {box.voice_cue}" if box.voice_cue else "",
            font=("Segoe UI", max(7, d_sz - 3)),
        )
        card.lbl_segs.config(
            text=f"[{len(box.segs)} segs]" if len(box.segs) > 1 else "",
            font=("Segoe UI", max(7, d_sz - 3), "bold"),
        )
        is_active = (not getattr(self, "is_box0_active", False)) and (self.current_box_idx == box_idx)
        self._apply_as_card_visual_state(card, is_active)

    def _populate_as_card_body(self, card: _AllScriptPoolCard, box_idx: int) -> None:
        """Write read-only 54d x 3 dialogue body with zero red overflow markers."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[box_idx]
        t = self.theme
        d_fam = getattr(self, "dialogue_font_family", self.prefs.get("dialogue_font_family", "Consolas"))
        d_sz = int(getattr(self, "dialogue_font_size", self.prefs.get("dialogue_font_size", 11)))
        d_font_tuple = self._get_dialogue_font_tuple(d_sz)
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        card.body_wrap.configure(width=self._as_body_w, height=self._as_body_h)
        txt = card.txt_body
        txt.config(
            state="normal",
            height=3,
            wrap="none",
            font=d_font_tuple,
            bg=t["bg_editor"],
            fg=editor_fg,
            selectbackground=t["highlight_bg"],
            selectforeground=t["misora_pink"],
        )
        self._configure_editor_rich_tags(txt, d_fam, d_sz)
        txt.delete("1.0", tk.END)
        body_text = box.clean_text
        txt.insert("1.0", body_text)
        txt.tag_remove("line_overflow", "1.0", tk.END)
        txt.tag_remove("gutter_overflow", "1.0", tk.END)
        for m in NGUI_TAG_RE.finditer(body_text):
            txt.tag_add("ngui_tag", f"1.0 + {m.start()}c", f"1.0 + {m.end()}c")

        # Highlight active search hits if present
        if self.active_search_options and self.active_search_options.query.strip():
            try:
                matcher = self.search_engine._compile_matcher(self.active_search_options)
                for s, e, _ in matcher(body_text):
                    if e > s:
                        txt.tag_add("search_hit", f"1.0 + {s}c", f"1.0 + {e}c")
            except Exception:
                pass
        txt.config(state="disabled")

    def _bind_as_pool_card(self, card: _AllScriptPoolCard, box_idx: int) -> None:
        """Atomically rebind pooled card to `box_idx`, updating identity and resetting internal scroll."""
        if not self.current_doc or not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[box_idx]
        new_uid = _get_box_uid(box)
        prev_idx = card.bound_box_idx
        prev_uid = card.bound_box_uid

        card.bound_box_idx = box_idx
        card.bound_box_uid = new_uid
        self._patch_as_card_header(card, box_idx)
        self._populate_as_card_body(card, box_idx)

        if prev_idx != box_idx or prev_uid != new_uid:
            try:
                card.txt_body.yview_moveto(0.0)
                card.txt_body.xview_moveto(0.0)
            except Exception:
                pass

    def _patch_as_visible_card_body(self, box_idx: int) -> None:
        """Live-sync ONLY the active visible card in-place during Quick Edit typing."""
        card = self._as_visible_cards.get(box_idx)
        if card is None or not card.winfo_exists() or card.bound_box_idx != box_idx:
            return
        self._populate_as_card_body(card, box_idx)
        self._patch_as_card_header(card, box_idx)

    def _patch_as_visible_card_header(self, box_idx: int) -> None:
        """Live-sync ONLY the header of a visible pooled card in-place."""
        card = self._as_visible_cards.get(box_idx)
        if card is None or not card.winfo_exists() or card.bound_box_idx != box_idx:
            return
        self._patch_as_card_header(card, box_idx)

    def _refresh_as_visible_selection_slots(self) -> None:
        """Update Select Box slots on all visible pooled cards and Box 0 in-place."""
        if self._as_box0_card is not None and self._as_box0_card.winfo_exists() and self.current_doc and self.current_doc.has_metadata():
            sel_mode = bool(self.var_select_box_mode.get())
            sel_tok = ("[x] " if -1 in self._selected_boxes else "[ ] ") if sel_mode else "    "
            self._as_box0_card.lbl_sel.config(text=sel_tok)
        for b_idx, card in list(self._as_visible_cards.items()):
            if card.winfo_exists() and card.bound_box_idx == b_idx:
                self._patch_as_card_header(card, b_idx)

    def _sync_as_active_highlight(self, force_box0: bool = False) -> None:
        """Enforce the single-active-card visual invariant across all visible All Script cards (MAP-040/041)."""
        is_box0 = bool(getattr(self, "is_box0_active", False))
        cur_idx = getattr(self, "current_box_idx", 0)
        target_idx: int = -1 if is_box0 else cur_idx

        box0 = getattr(self, "_as_box0_card", None)
        if box0 is not None and box0.winfo_exists() and self.current_doc and self.current_doc.has_metadata():
            if force_box0 or is_box0 or self._as_highlighted_idx in (None, -1):
                self._bind_as_box0_card()

        vis_cards = getattr(self, "_as_visible_cards", {})
        for b_idx, card in list(vis_cards.items()):
            if card is not None and card.winfo_exists() and card.bound_box_idx == b_idx:
                is_active = (not is_box0) and (b_idx == cur_idx)
                self._apply_as_card_visual_state(card, is_active)

        self._as_highlighted_idx = target_idx

    def _set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None:
        """Update active box highlight in-place across visible cards via single data-driven sweep (MAP-040)."""
        self._sync_as_active_highlight(force_box0=(old_idx == -1 or new_idx == -1))

    def _update_as_scrollbar_thumb(self, viewport_h: int) -> None:
        if not hasattr(self, "cont_scroll_y") or not self.cont_scroll_y.winfo_exists():
            return
        total = max(1, int(self._as_total_height))
        if total <= viewport_h:
            self.cont_scroll_y.set(0.0, 1.0)
        else:
            first = max(0.0, min(1.0, self._as_scroll_y / total))
            last = max(first, min(1.0, (self._as_scroll_y + viewport_h) / total))
            self.cont_scroll_y.set(first, last)

