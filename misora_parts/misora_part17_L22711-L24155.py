# misora.py PART 17/19 | ORIG L22711-L24155/26021 | SHA:0024fa1c3c60
# SYMS: L22711:ImportFromXUATDialog._create_paired_box_row, L22977:ImportFromXUATDialog._populate_rows, L23170:ImportFromXUATDialog._bind_paired_box_events, L23216:ImportFromXUATDialog._step_candidate, L23220:ImportFromXUATDialog._step_section_candidate, L23238:ImportFromXUATDialog._select_candidate, L23241:ImportFromXUATDialog._select_section_candidate, L23271:ImportFromXUATDialog._apply_conflict_scope, L23293:ImportFromXUATDialog._set_filter, L23323:ImportFromXUATDialog._format_box_list, L23329:ImportFromXUATDialog._on_apply_import, L23624:ImportFromXUATDialog._on_close, L23657:class XuatCleanupSettingsDialog, L23660:XuatCleanupSettingsDialog.__init__, L23692:XuatCleanupSettingsDialog._build_ui, L23762:XuatCleanupSettingsDialog._browse_dir, L23771:XuatCleanupSettingsDialog._reset_default_dir, L23775:XuatCleanupSettingsDialog._refresh_warning, L23788:XuatCleanupSettingsDialog._on_save, L23803:XuatCleanupSettingsDialog._on_close, L23814:class XuatCleanupDialog, L23819:XuatCleanupDialog.__init__, L23897:XuatCleanupDialog._build_ui, L24145:XuatCleanupDialog._set_controls_busy

    def _create_paired_box_row(
        self,
        *,
        row_list: List[Dict[str, Any]],
        header_text: str,
        left_label: str,
        right_label: str,
        left_text: str,
        lookup: XuatLookupResult,
        cand_idx: int,
        lines: int,
        is_locked: bool,
        lock_badge: str = "",
        show_scope: bool = False,
        norm_key: str = "",
        wrap_mode: str = "none",
        group_key: Optional[str] = None,
        extra_data: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Shared builder for Metadata (1x54d / multi-line Synopsis), Unique Actor (1x54d), and Dialogue (3x54d) rows."""
        t = self.app.theme
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_editor = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        fg_muted = t["fg_muted"]
        is_synopsis = bool(extra_data and extra_data.get("field") == "summary")

        measure_font = self.app._get_dialogue_measure_font()
        safe_w = self.app._get_54d_reference_safe_w()
        line_h = max(14, int(measure_font.metrics("linespace")))
        box_px_w = safe_w + 10
        box_px_h = line_h * lines + 8

        row_bg = t["bg_dark"] if is_locked else t["bg_panel"]
        card = tk.Frame(
            self.rows_frame,
            bg=row_bg,
            bd=1,
            relief="solid",
            highlightbackground=t["border"],
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        card.pack(fill="x", padx=6, pady=4)

        hdr = tk.Frame(card, bg=row_bg)
        hdr.pack(fill="x", pady=(0, 4))

        tk.Label(
            hdr,
            text=header_text,
            font=("Segoe UI", 9, "bold"),
            bg=row_bg,
            fg=fg_muted if is_locked else t["misora_pink"],
        ).pack(side="left")

        if lock_badge:
            tk.Label(
                hdr,
                text=lock_badge,
                font=("Segoe UI", 8, "bold"),
                bg=row_bg,
                fg=fg_muted,
            ).pack(side="left", padx=(8, 4))

        var_skip = tk.BooleanVar(master=self, value=is_locked)
        cb_skip = tk.Checkbutton(
            hdr,
            text="Skip",
            variable=var_skip,
            state="disabled" if is_locked else "normal",
            bg=row_bg,
            fg=fg_muted if is_locked else fg_panel,
            disabledforeground=fg_muted,
            selectcolor=t["bg_dark"],
            activebackground=row_bg,
            activeforeground=fg_panel,
        )
        cb_skip.pack(side="right")
        create_tooltip(cb_skip, "Skip Row — Keep current story text instead of importing this row's XUAT value")

        prov_text = lookup.candidates[cand_idx].provenance if lookup.candidates else "No XUAT match"
        lbl_provenance = tk.Label(
            hdr,
            text=prov_text,
            font=("Consolas", 8),
            bg=row_bg,
            fg=fg_muted,
        )
        lbl_provenance.pack(side="right", padx=(6, 8))

        lbl_dup_counter = tk.Label(hdr, text="", font=("Segoe UI", 8, "bold"), bg=row_bg, fg=t["accent_blue"])
        var_scope = tk.StringVar(master=self, value="This Box")
        r_idx = len(row_list)
        scope_cmb: Optional[ttk.Combobox] = None
        btn_prev: Optional[ttk.Button] = None
        btn_next: Optional[ttk.Button] = None

        if len(lookup.candidates) > 1:
            if show_scope:
                scope_cmb = ttk.Combobox(
                    hdr,
                    textvariable=var_scope,
                    values=("This Box", "This Story", "Global"),
                    state="readonly",
                    width=10,
                )
                scope_cmb.pack(side="right", padx=(4, 4))
                scope_cmb.bind(
                    "<<ComboboxSelected>>",
                    lambda _e, idx_ref=r_idx: self._apply_conflict_scope(idx_ref),
                )
                create_tooltip(scope_cmb, "Duplicate Resolution Scope — Apply chosen candidate to This Box, This Story, or Global")
            btn_next = ttk.Button(
                hdr,
                text="▶",
                width=2,
                style="Small.TButton",
                command=lambda rl=row_list, idx_ref=r_idx, sc=show_scope: self._step_section_candidate(rl, idx_ref, 1, apply_scope=sc),
            )
            btn_next.pack(side="right", padx=(1, 2))
            create_tooltip(btn_next, "Next Candidate — Cycle to the next matching XUAT translation")
            lbl_dup_counter.config(text=f"{cand_idx + 1}/{len(lookup.candidates)}")
            lbl_dup_counter.pack(side="right", padx=2)
            btn_prev = ttk.Button(
                hdr,
                text="◀",
                width=2,
                style="Small.TButton",
                command=lambda rl=row_list, idx_ref=r_idx, sc=show_scope: self._step_section_candidate(rl, idx_ref, -1, apply_scope=sc),
            )
            btn_prev.pack(side="right", padx=(2, 1))
            create_tooltip(btn_prev, "Previous Candidate — Cycle to the previous matching XUAT translation")

        pair_frame = tk.Frame(card, bg=row_bg)
        pair_frame.pack(fill="x")

        left_col = tk.Frame(pair_frame, bg=row_bg)
        left_col.pack(side="left", padx=(0, 8))
        left_hdr = tk.Frame(left_col, bg=row_bg)
        left_hdr.pack(fill="x")
        tk.Label(left_hdr, text=left_label, font=("Segoe UI", 8), bg=row_bg, fg=fg_muted).pack(side="left")
        left_m = self.app._measure_dialogue_metrics(left_text)
        left_ov_badge = (
            ""
            if is_synopsis
            else (("▼" if (lines >= 3 and left_m["has_line_overflow"]) else "") + (
                "▶" if left_m["has_width_overflow"] else ""
            ))
        )
        lbl_left_overflow = tk.Label(
            left_hdr, text=left_ov_badge, font=("Segoe UI", 8, "bold"), bg=row_bg, fg=t["accent_yellow"]
        )
        lbl_left_overflow.pack(side="right")

        left_wrap = tk.Frame(left_col, width=box_px_w, height=box_px_h, bg=t["bg_editor"], bd=1, relief="solid")
        left_wrap.pack_propagate(False)
        left_wrap.pack()

        txt_left = tk.Text(
            left_wrap,
            font=measure_font,
            height=lines,
            width=50,
            wrap=wrap_mode,
            bg=t["bg_dark"] if is_locked else t["bg_editor"],
            fg=fg_muted if is_locked else fg_editor,
            bd=0,
            highlightthickness=0,
            padx=3,
            pady=2,
        )
        txt_left.insert("1.0", left_text)
        txt_left.config(state="disabled")
        txt_left.pack(fill="both", expand=True)

        right_col = tk.Frame(pair_frame, bg=row_bg)
        right_col.pack(side="left")
        right_hdr = tk.Frame(right_col, bg=row_bg)
        right_hdr.pack(fill="x")
        tk.Label(right_hdr, text=right_label, font=("Segoe UI", 8), bg=row_bg, fg=fg_muted).pack(side="left")

        right_text = lookup.candidates[cand_idx].value if lookup.candidates else ""
        right_m = self.app._measure_dialogue_metrics(right_text)
        right_ov_badge = (
            ""
            if is_synopsis
            else (("▼" if (lines >= 3 and right_m["has_line_overflow"]) else "") + (
                "▶" if right_m["has_width_overflow"] else ""
            ))
        )
        lbl_right_overflow = tk.Label(
            right_hdr, text=right_ov_badge, font=("Segoe UI", 8, "bold"), bg=row_bg, fg=t["accent_yellow"]
        )
        lbl_right_overflow.pack(side="right")

        right_wrap = tk.Frame(right_col, width=box_px_w, height=box_px_h, bg=t["bg_editor"], bd=1, relief="solid")
        right_wrap.pack_propagate(False)
        right_wrap.pack()

        txt_right = tk.Text(
            right_wrap,
            font=measure_font,
            height=lines,
            width=50,
            wrap=wrap_mode,
            bg=t["bg_dark"] if is_locked else t["bg_editor"],
            fg=fg_muted if is_locked else fg_editor,
            bd=0,
            highlightthickness=0,
            padx=3,
            pady=2,
        )
        txt_right.insert("1.0", right_text)
        txt_right.config(state="disabled")
        txt_right.pack(fill="both", expand=True)

        self._bind_paired_box_events(
            txt_left,
            is_synopsis or (lines >= 3 and left_m["has_line_overflow"]),
            False if is_synopsis else left_m["has_width_overflow"],
        )
        self._bind_paired_box_events(
            txt_right,
            is_synopsis or (lines >= 3 and right_m["has_line_overflow"]),
            False if is_synopsis else right_m["has_width_overflow"],
        )
        # Propagate MouseWheel across all non-Text descendants (tk.Text skipped intentionally)
        self._bind_mousewheel_recursive(card)

        if group_key:
            def _on_skip_changed(*_args, gk: str = group_key) -> None:
                if not self._bulk_updating_group:
                    self._update_group_header_state(gk)

            var_skip.trace_add("write", _on_skip_changed)

        row_dict: Dict[str, Any] = {
            "norm_key": norm_key,
            "group_key": group_key,
            "status": lookup.status,
            "candidates": lookup.candidates,
            "cand_idx": cand_idx,
            "is_locked": is_locked,
            "var_skip": var_skip,
            "cb_skip": cb_skip,
            "var_scope": var_scope,
            "scope_cmb": scope_cmb,
            "btn_prev": btn_prev,
            "btn_next": btn_next,
            "lines": lines,
            "frame": card,
            "left_wrap": left_wrap,
            "right_wrap": right_wrap,
            "txt_left": txt_left,
            "txt_right": txt_right,
            "lbl_left_overflow": lbl_left_overflow,
            "lbl_right_overflow": lbl_right_overflow,
            "lbl_provenance": lbl_provenance,
            "lbl_dup_counter": lbl_dup_counter,
        }
        if extra_data:
            row_dict.update(extra_data)
        row_list.append(row_dict)
        return row_dict

    def _populate_rows(self) -> None:
        for child in self.rows_frame.winfo_children():
            child.destroy()
        self._rows.clear()
        self._metadata_rows.clear()
        self._actor_rows.clear()
        self._group_select_buttons.clear()
        self._group_select_states.clear()
        self._lbl_empty_state = None
        self._focused_box_widget = None

        doc = self.app.current_doc
        t = self.app.theme
        if not doc or not doc.boxes:
            fg_muted = t.get("fg_muted", "#aaaaaa")
            lbl_empty = tk.Label(
                self.rows_frame,
                text="No dialogue boxes found in the active document.",
                font=("Segoe UI", 10),
                bg=t["bg_dark"],
                fg=fg_muted,
                pady=24,
            )
            lbl_empty.pack(fill="x", padx=12, pady=12)
            lbl_empty.bind("<MouseWheel>", self._on_outer_mousewheel)
            self._lbl_empty_state = lbl_empty
            self._on_rows_configure()
            return

        self._capture_doc_identity(doc)

        orig_map = getattr(self.app, "_original_jp_by_uid", {})
        stats = analyze_story_matches(doc, orig_map, self.xuat_index)
        self.lbl_summary.config(
            text=(
                f"Dialogue: {stats['dialogue_matched']}/{stats['dialogue_total']} matched "
                f"({stats['dialogue_duplicates']} duplicates, {stats['dialogue_missing']} missing)  |  "
                f"Speakers: {stats['speaker_matched']}/{stats['speaker_total']} matched "
                f"({stats['speaker_missing']} missing)  |  "
                f"Scanned: {getattr(self.xuat_index, 'files_scanned', len(self.xuat_index.files_indexed))}  |  "
                f"Indexed: {len(self.xuat_index.files_indexed)}"
                + (f"  |  Skipped: {len(self.xuat_index.skipped_files)}" if getattr(self.xuat_index, "skipped_files", None) else "")
                + f"  |  Entries: {getattr(self.xuat_index, 'entries_read', self.xuat_index.entry_count)} "
                f"(Unique: {getattr(self.xuat_index, 'unique_keys', len(self.xuat_index._norm_stripped_map))}, "
                f"Dup: {getattr(self.xuat_index, 'duplicate_entries', 0)})"
            )
        )

        chip_counts = {
            "all": stats["dialogue_total"],
            "duplicates": stats["dialogue_duplicates"],
            "missing": stats["dialogue_missing"],
            "matched": stats["dialogue_matched"],
        }
        chip_names = {"all": "All", "duplicates": "Duplicates", "missing": "Missing", "matched": "Matched"}
        for k, btn in self._filter_buttons.items():
            btn.config(text=f"{chip_names[k]} ({chip_counts[k]})")

        # Section 1: Metadata (Title & Subtitle 1x54d + Multi-line Synopsis using 4-tuple lookup; Q-08)
        meta = doc.get_metadata() if callable(getattr(doc, "get_metadata", None)) else {}
        orig_meta_map = getattr(self.app, "_original_metadata_by_path", {})
        norm_fp = self._norm_file_str(self.app.current_file_path)
        orig_meta = orig_meta_map.get(norm_fp, {})
        meta_fields: List[Tuple[str, str, str, str]] = []
        if meta.get("title"):
            meta_fields.append(("title", "Title (Box 0 Metadata)", meta["title"], meta["title"]))
        if meta.get("subtitle"):
            meta_fields.append(("subtitle", "Subtitle / Outline (Box 0 Metadata)", meta["subtitle"], meta["subtitle"]))
        current_summary = meta.get("summary", "") or ""
        original_jp_summary = orig_meta.get("summary", "") or ""
        synopsis_key = original_jp_summary or current_summary
        if synopsis_key:
            meta_fields.append(("summary", "Synopsis (Box 0 Metadata)", current_summary, synopsis_key))
        if meta_fields:
            self._make_tristate_group_header(
                "Story Metadata (Title, Subtitle: 1-line × 54d; Synopsis: multi-line)",
                "metadata",
                t,
            )
            for m_field, m_label, m_display, m_lookup_key in meta_fields:
                m_lookup = self.xuat_index.lookup_candidates(m_lookup_key)
                is_syn = (m_field == "summary")
                self._create_paired_box_row(
                    row_list=self._metadata_rows,
                    header_text=m_label,
                    left_label="Current Metadata",
                    right_label="XUAT Match",
                    left_text=m_display,
                    lookup=m_lookup,
                    cand_idx=0,
                    lines=5 if is_syn else 1,
                    is_locked=False,
                    norm_key=normalize_xuat_key(m_lookup_key, strip_ngui=True),
                    wrap_mode="word" if is_syn else "none",
                    group_key="metadata",
                    extra_data={"field": m_field, "orig_value": m_display},
                )
            self._update_group_header_state("metadata")

        # Section 2: Unique Actors / Speakers (1-line x 54d)
        speaker_boxes: Dict[str, List[int]] = {}
        for b_idx, box in enumerate(doc.boxes):
            if box.speaker:
                speaker_boxes.setdefault(box.speaker, []).append(b_idx)
        if speaker_boxes:
            self._make_tristate_group_header(
                "Unique Actors / Speakers (1-line × 54d — Locked boxes skipped automatically)",
                "actors",
                t,
            )
            for sp_name, b_indices in speaker_boxes.items():
                sp_lookup = self.xuat_index.lookup_candidates(sp_name)
                locked_indices = [i for i in b_indices if self.app.is_box_locked(i)]
                unlocked_indices = [i for i in b_indices if not self.app.is_box_locked(i)]
                all_locked = len(unlocked_indices) == 0
                lock_badge = ""
                if all_locked:
                    lock_badge = f"🔒 All {len(b_indices)} box(es) locked"
                elif locked_indices:
                    lock_badge = f"🔒 {len(locked_indices)}/{len(b_indices)} locked (will skip)"
                self._create_paired_box_row(
                    row_list=self._actor_rows,
                    header_text=f"Actor: {sp_name} ({len(b_indices)} box{'es' if len(b_indices) != 1 else ''})",
                    left_label="Story Speaker",
                    right_label="XUAT Actor Match",
                    left_text=sp_name,
                    lookup=sp_lookup,
                    cand_idx=0,
                    lines=1,
                    is_locked=all_locked,
                    lock_badge=lock_badge,
                    norm_key=normalize_xuat_key(sp_name, strip_ngui=True),
                    group_key="actors",
                    extra_data={
                        "orig_speaker": sp_name,
                        "box_indices": tuple(b_indices),
                        "unlocked_indices": tuple(unlocked_indices),
                        "locked_indices": tuple(locked_indices),
                    },
                )
            self._update_group_header_state("actors")

        # Section 3: Ordinary Dialogue (3-line x 54d; Box 0 excluded)
        self._make_tristate_group_header("Dialogue Boxes (3-line × 54d)", "dialogue", t)
        global_overrides = getattr(self.app, "_xuat_global_choice_overrides", {})

        for idx, box in enumerate(doc.boxes):
            b_uid = _get_box_uid(box)
            jp_key = self._get_immutable_jp_key(idx, box)
            norm_k = normalize_xuat_key(jp_key, strip_ngui=True)
            lookup = self.xuat_index.lookup_candidates(jp_key)
            is_locked = self.app.is_box_locked(idx)

            cand_idx = 0
            if lookup.candidates and norm_k in global_overrides:
                pref_val = global_overrides[norm_k]
                for ci, cand in enumerate(lookup.candidates):
                    if cand.value == pref_val:
                        cand_idx = ci
                        break

            spk_label = box.speaker if box.speaker else "(Narration)"
            self._create_paired_box_row(
                row_list=self._rows,
                header_text=f"Box #{idx + 1:03d} — {spk_label}",
                left_label="Story (JP / Current)",
                right_label="XUAT Match",
                left_text=jp_key,
                lookup=lookup,
                cand_idx=cand_idx,
                lines=3,
                is_locked=is_locked,
                lock_badge="🔒 Locked (Auto-Skip)" if is_locked else "",
                show_scope=True,
                norm_key=norm_k,
                group_key="dialogue",
                extra_data={"box_idx": idx, "box_uid": b_uid},
            )
        self._update_group_header_state("dialogue")

        # Filter zero-match placeholder label (bound explicitly to _on_outer_mousewheel)
        self._lbl_empty_state = tk.Label(
            self.rows_frame,
            text="No dialogue rows match the selected filter.",
            font=("Segoe UI", 9, "italic"),
            bg=t["bg_dark"],
            fg=t.get("fg_muted", "#aaaaaa"),
            pady=12,
        )
        self._lbl_empty_state.bind("<MouseWheel>", self._on_outer_mousewheel)

        self._set_filter(self._active_filter)

    def _bind_paired_box_events(self, txt: tk.Text, has_v: bool, has_h: bool) -> None:
        """Focus-gated inner vertical wheel & horizontal Shift+Wheel/drag; outer scroll otherwise."""
        def _on_press(event: tk.Event) -> None:
            self._focused_box_widget = txt
            try:
                txt.focus_set()
                if has_h:
                    txt.scan_mark(event.x, event.y)
            except Exception:
                pass

        def _on_drag(event: tk.Event) -> None:
            if self._focused_box_widget is txt and has_h:
                try:
                    txt.scan_dragto(event.x, event.y, gain=1)
                except Exception:
                    pass

        def _on_focus_out(_event: tk.Event) -> None:
            if self._focused_box_widget is txt:
                self._focused_box_widget = None

        def _on_wheel(event: tk.Event) -> str:
            if self._focused_box_widget is txt and has_v and getattr(event, "delta", 0):
                try:
                    txt.yview_scroll(int(-1 * (event.delta / 120)), "units")
                except Exception:
                    pass
                return "break"
            return self._on_outer_mousewheel(event)

        def _on_shift_wheel(event: tk.Event) -> str:
            if self._focused_box_widget is txt and has_h and getattr(event, "delta", 0):
                try:
                    txt.xview_scroll(int(-1 * (event.delta / 120)), "units")
                except Exception:
                    pass
                return "break"
            return self._on_outer_mousewheel(event)

        txt.bind("<ButtonPress-1>", _on_press)
        txt.bind("<B1-Motion>", _on_drag)
        txt.bind("<FocusOut>", _on_focus_out)
        txt.bind("<MouseWheel>", _on_wheel)
        txt.bind("<Shift-MouseWheel>", _on_shift_wheel)

    def _step_candidate(self, row_idx: int, delta: int) -> None:
        """Backward-compatible dialogue row candidate stepper."""
        self._step_section_candidate(self._rows, row_idx, delta, apply_scope=True)

    def _step_section_candidate(
        self,
        row_list: List[Dict[str, Any]],
        row_idx: int,
        delta: int,
        apply_scope: bool = False,
    ) -> None:
        if not (0 <= row_idx < len(row_list)):
            return
        row = row_list[row_idx]
        cands = row["candidates"]
        if len(cands) <= 1:
            return
        new_ci = (row["cand_idx"] + delta) % len(cands)
        self._select_section_candidate(row_list, row_idx, new_ci)
        if apply_scope and row_list is self._rows:
            self._apply_conflict_scope(row_idx)

    def _select_candidate(self, row_idx: int, cand_idx: int) -> None:
        self._select_section_candidate(self._rows, row_idx, cand_idx)

    def _select_section_candidate(
        self,
        row_list: List[Dict[str, Any]],
        row_idx: int,
        cand_idx: int,
    ) -> None:
        row = row_list[row_idx]
        cands = row["candidates"]
        if not (0 <= cand_idx < len(cands)):
            return
        row["cand_idx"] = cand_idx
        chosen = cands[cand_idx]
        txt_r = row["txt_right"]
        if txt_r.winfo_exists():
            txt_r.config(state="normal")
            txt_r.delete("1.0", tk.END)
            txt_r.insert("1.0", chosen.value)
            txt_r.config(state="disabled")
        rm = self.app._measure_dialogue_metrics(chosen.value)
        lines = int(row.get("lines", 3))
        if row.get("field") == "summary":
            ov_badge = ""
        else:
            ov_badge = ("▼" if (lines >= 3 and rm["has_line_overflow"]) else "") + (
                "▶" if rm["has_width_overflow"] else ""
            )
        row["lbl_right_overflow"].config(text=ov_badge)
        row["lbl_provenance"].config(text=chosen.provenance)
        row["lbl_dup_counter"].config(text=f"{cand_idx + 1}/{len(cands)}")

    def _apply_conflict_scope(self, row_idx: int) -> None:
        """Apply 3-tier duplicate conflict scope (This Box / This Story / Global in-memory opt-in)."""
        row = self._rows[row_idx]
        cands = row["candidates"]
        if not cands:
            return
        chosen = cands[row["cand_idx"]]
        scope = row["var_scope"].get()
        norm_k = row["norm_key"]
        if scope in ("This Story", "Global"):
            for other_idx, other in enumerate(self._rows):
                if other_idx == row_idx or other["norm_key"] != norm_k:
                    continue
                for ci, c in enumerate(other["candidates"]):
                    if c.value == chosen.value:
                        self._select_section_candidate(self._rows, other_idx, ci)
                        break
        if scope == "Global" and norm_k:
            if not hasattr(self.app, "_xuat_global_choice_overrides"):
                self.app._xuat_global_choice_overrides = {}
            self.app._xuat_global_choice_overrides[norm_k] = chosen.value

    def _set_filter(self, filter_key: str) -> None:
        self._active_filter = filter_key
        for k, btn in self._filter_buttons.items():
            btn.configure(style="Pink.TButton" if k == filter_key else "TButton")
        visible_count = 0
        for row in self._rows:
            st = row["status"]
            show = (
                filter_key == "all"
                or (filter_key == "duplicates" and st == "duplicate")
                or (filter_key == "missing" and st == "missing")
                or (filter_key == "matched" and st in ("matched", "duplicate"))
            )
            if show:
                visible_count += 1
                if not row["frame"].winfo_manager():
                    row["frame"].pack(fill="x", padx=6, pady=4)
            else:
                if row["frame"].winfo_manager():
                    row["frame"].pack_forget()
        lbl_emp = getattr(self, "_lbl_empty_state", None)
        if lbl_emp is not None and lbl_emp.winfo_exists():
            if self._rows and visible_count == 0:
                if not lbl_emp.winfo_manager():
                    lbl_emp.pack(fill="x", padx=12, pady=8)
            else:
                if lbl_emp.winfo_manager():
                    lbl_emp.pack_forget()
        self._on_rows_configure()

    @staticmethod
    def _format_box_list(nums: List[int]) -> str:
        if not nums:
            return "None"
        return ", ".join(f"Box #{n}" for n in nums)

    def _on_apply_import(self) -> bool:
        """Validate doc identity, confirm, apply metadata/actors/dialogue in ONE atomic Undo batch."""
        if not self._validate_document_identity():
            messagebox.showwarning(
                "Document Changed",
                "The active story changed since Import from XUAT opened.\n"
                "Please reopen Import from XUAT to refresh before applying.",
                parent=self,
            )
            self.app.show_toast("Import aborted: document changed since dialog opened.")
            return False

        doc = self.app.current_doc
        if not doc or not doc.boxes:
            return False

        # 1. Metadata plan (Title / Subtitle / Synopsis; Q-08)
        meta_plan: Dict[str, Tuple[str, str, Any]] = {}
        for mrow in self._metadata_rows:
            if mrow["var_skip"].get() or not mrow["candidates"]:
                continue
            chosen = mrow["candidates"][mrow["cand_idx"]]
            if chosen.value != mrow["orig_value"]:
                meta_plan[mrow["field"]] = (mrow["orig_value"], chosen.value, chosen)

        # 2. Unique Actor plan
        actor_plan: Dict[str, str] = {}
        actor_summary_parts: List[str] = []
        protected_actors: Set[str] = set()
        for arow in self._actor_rows:
            orig_sp = arow["orig_speaker"]
            protected_actors.add(orig_sp)
            if arow["var_skip"].get() or not arow["candidates"]:
                continue
            chosen = arow["candidates"][arow["cand_idx"]]
            if chosen.value and chosen.value != orig_sp:
                actor_plan[orig_sp] = chosen.value
                protected_actors.add(chosen.value)
                un_n = len(arow["unlocked_indices"])
                lk_n = len(arow["locked_indices"])
                if un_n > 0:
                    msg_part = f"{orig_sp} → {chosen.value} ({un_n} box" + ("es" if un_n != 1 else "")
                    if lk_n > 0:
                        msg_part += f", {lk_n} 🔒 skipped"
                    msg_part += ")"
                    actor_summary_parts.append(msg_part)

        # 3. Ordinary Dialogue plan
        to_import_nums: List[int] = []
        lock_skipped_nums: List[int] = []
        user_skipped_nums: List[int] = []
        missing_count = 0
        dialogue_plan: Dict[int, Tuple[Any, Any]] = {}

        for row in self._rows:
            b_idx = row["box_idx"]
            b_num = b_idx + 1
            if self.app.is_box_locked(b_idx) or row["is_locked"]:
                lock_skipped_nums.append(b_num)
                continue
            if row["var_skip"].get():
                user_skipped_nums.append(b_num)
                continue
            cands = row["candidates"]
            if not cands:
                missing_count += 1
                continue
            chosen_entry = cands[row["cand_idx"]]
            to_import_nums.append(b_num)
            dialogue_plan[b_idx] = (row["box_uid"], chosen_entry)

        meta_lbl = (
            ", ".join("Synopsis" if k == "summary" else k.capitalize() for k in meta_plan)
            if meta_plan
            else "None"
        )
        actor_lbl = "; ".join(actor_summary_parts) if actor_summary_parts else "None"
        prompt = (
            "Confirm XUAT Import Summary:\n\n"
            f"1. Metadata (Box 0): {meta_lbl}\n"
            f"2. Unique Actors: {actor_lbl}\n"
            f"3. Dialogue boxes to import ({len(to_import_nums)}): {self._format_box_list(to_import_nums)}\n"
            f"4. Skipped — Translation Lock (🔒) ({len(lock_skipped_nums)}): {self._format_box_list(lock_skipped_nums)}\n"
            f"5. Skipped — User Skip ({len(user_skipped_nums)}): {self._format_box_list(user_skipped_nums)}\n"
            f"6. Missing / Untranslated: {missing_count} box(es)\n\n"
            "Proceed with importing these translations?"
        )
        if not messagebox.askyesno("Confirm XUAT Import", prompt, parent=self):
            return False

        # Re-validate Document Identity right before mutation
        if not self._validate_document_identity():
            messagebox.showwarning(
                "Document Changed",
                "The active story changed while the confirmation prompt was open.\n"
                "Import aborted with zero changes.",
                parent=self,
            )
            return False

        if not meta_plan and not actor_plan and not dialogue_plan:
            self.app.show_toast("No eligible items to import.")
            return False

        self.app._commit_widget_edit()
        self.app._flush_quick_edit_session()

        auto_wrap = bool(self.var_auto_word_wrap.get()) if self.var_auto_word_wrap is not None else False
        measure_fn = None
        safe_w = 1
        if auto_wrap:
            measure_fn, safe_w = self.app._get_word_wrap_params()

        # Pre-transaction rollback snapshot (Guardrail #4 & Gap #2)
        pre_records = copy.deepcopy(doc.records)
        pre_removed = set(doc.removed_records)
        pre_mod_boxes = set(self.app._modified_boxes)
        pre_mod_uids = set(getattr(self.app, "_modified_box_uids", set()))
        pre_orig_jp = dict(getattr(self.app, "_original_jp_by_uid", {}))
        pre_is_dirty = bool(self.app.is_dirty)
        cur_p_key = Path(self.app.current_file_path).resolve() if self.app.current_file_path else None
        pre_entry_dirty = (
            bool(self.app.open_documents[cur_p_key].get("dirty", False))
            if (cur_p_key is not None and cur_p_key in getattr(self.app, "open_documents", {}))
            else pre_is_dirty
        )

        applied_count = 0
        still_over_3 = 0
        applied_records: List[AppliedXuatRecord] = []
        fp_str = str(self.app.current_file_path) if self.app.current_file_path else ""

        self.app.undo_journal.begin_batch("Import from XUAT")
        try:
            # A. Box 0 Metadata (Title, Subtitle, and Synopsis; Q-08)
            if meta_plan:
                meta_before = doc.get_metadata()
                new_title = meta_plan["title"][1] if "title" in meta_plan else None
                new_sub = meta_plan["subtitle"][1] if "subtitle" in meta_plan else None
                new_summary = meta_plan["summary"][1] if "summary" in meta_plan else None
                doc.set_metadata(title=new_title, subtitle=new_sub, summary=new_summary)
                self.app.undo_journal.record(
                    MetadataDelta(
                        file_path=fp_str,
                        old_title=meta_before.get("title", ""),
                        new_title=new_title if new_title is not None else meta_before.get("title", ""),
                        old_subtitle=meta_before.get("subtitle", ""),
                        new_subtitle=new_sub if new_sub is not None else meta_before.get("subtitle", ""),
                        old_summary=meta_before.get("summary", ""),
                        new_summary=new_summary if new_summary is not None else meta_before.get("summary", ""),
                    )
                )
                for _mf, (_old_v, _new_v, chosen_m) in meta_plan.items():
                    applied_records.append(
                        AppliedXuatRecord(
                            file_path=chosen_m.file_path,
                            line_number=chosen_m.line_number,
                            raw_key=chosen_m.raw_key,
                            value=chosen_m.value,
                            box_index=-1,
                        )
                    )
                applied_count += len(meta_plan)

            # B. Merged Unique Actor + Dialogue box updates (respecting locks & multi-seg AST)
            for b_idx in range(len(doc.boxes)):
                if self.app.is_box_locked(b_idx):
                    continue
                old_box = doc.boxes[b_idx]
                b_uid = _get_box_uid(old_box)
                old_sp = old_box.speaker
                old_tx = old_box.clean_text
                old_segs = [s.text for s in old_box.segs]

                new_sp = old_sp
                if old_box.kind == "print" and old_sp in actor_plan:
                    new_sp = actor_plan[old_sp]

                dlg_item = dialogue_plan.get(b_idx)
                chosen_dlg_entry = dlg_item[1] if dlg_item is not None else None
                if chosen_dlg_entry is not None:
                    raw_tx = chosen_dlg_entry.value
                    new_tx = (
                        wrap_text(raw_tx, measure_fn, safe_w, reflow_existing_breaks=False).wrapped_text
                        if (auto_wrap and measure_fn is not None)
                        else raw_tx
                    )
                    if auto_wrap and self.app._measure_dialogue_metrics(new_tx)["has_line_overflow"]:
                        still_over_3 += 1
                    if new_sp == old_sp and new_tx == old_tx:
                        continue
                    doc.inject_box(b_idx, new_sp, new_tx)
                    new_segs = [s.text for s in doc.boxes[b_idx].segs]
                    self.app.undo_journal.record(
                        BoxEditDelta(
                            box_index=b_idx,
                            old_speaker=old_sp,
                            new_speaker=new_sp,
                            old_text=old_tx,
                            new_text=new_tx,
                            file_path=fp_str,
                            box_uid=b_uid,
                            source="xuat_import",
                            old_seg_texts=old_segs,
                            new_seg_texts=new_segs,
                        )
                    )
                    applied_records.append(
                        AppliedXuatRecord(
                            file_path=chosen_dlg_entry.file_path,
                            line_number=chosen_dlg_entry.line_number,
                            raw_key=chosen_dlg_entry.raw_key,
                            value=chosen_dlg_entry.value,
                            box_index=b_idx,
                        )
                    )
                elif new_sp != old_sp:
                    # Speaker-only rename: pass seg_texts so multi-segment boxes are NEVER flattened!
                    doc.inject_box(b_idx, new_sp, old_tx, seg_texts=old_segs)
                    new_segs = [s.text for s in doc.boxes[b_idx].segs]
                    self.app.undo_journal.record(
                        BoxEditDelta(
                            box_index=b_idx,
                            old_speaker=old_sp,
                            new_speaker=new_sp,
                            old_text=old_tx,
                            new_text=old_tx,
                            file_path=fp_str,
                            box_uid=b_uid,
                            source="xuat_import",
                            old_seg_texts=old_segs,
                            new_seg_texts=new_segs,
                        )
                    )
                else:
                    continue

                self.app._modified_boxes.add(b_idx)
                if b_uid is not None and hasattr(self.app, "_modified_box_uids"):
                    self.app._modified_box_uids.add(b_uid)
                applied_count += 1
        except Exception as exc:
            # Atomic transaction rollback: restore AST, dirty state, and discard partial Undo batch
            doc.records = pre_records
            doc.removed_records = pre_removed
            doc._rebuild_boxes()
            self.app._modified_boxes = pre_mod_boxes
            if hasattr(self.app, "_modified_box_uids"):
                self.app._modified_box_uids = pre_mod_uids
            if hasattr(self.app, "_original_jp_by_uid"):
                self.app._original_jp_by_uid = pre_orig_jp
            self.app.is_dirty = pre_is_dirty
            if cur_p_key is not None and cur_p_key in getattr(self.app, "open_documents", {}):
                self.app.open_documents[cur_p_key]["dirty"] = pre_entry_dirty
            with self.app.undo_journal._lock:
                if self.app.undo_journal._batch is not None:
                    self.app.undo_journal._batch.deltas.clear()
            self.app.logger.exception("XUAT import rolled back due to error:", exc)
            messagebox.showerror("Import Failed (Rolled Back)", f"XUAT import failed and was rolled back:\n{exc}", parent=self)
            return False
        finally:
            self.app.undo_journal.end_batch()

        xuat_idx_snapshot = self.xuat_index
        source_fps = dict(getattr(xuat_idx_snapshot, "file_fingerprints", {}) or {})
        archive_checked = bool(self.var_archive_xuat.get()) if self.var_archive_xuat is not None else True

        if applied_count > 0:
            self.app._mark_document_dirty(self.app.current_file_path)
            self.app._dirty_state_changed()
            self.app._update_views()
            msg = f"✓ Imported XUAT translations ({applied_count} item(s))"
            if auto_wrap:
                msg += f" ({still_over_3} still >3 lines)"
            self.app.show_toast(msg)
        else:
            self.app.show_toast("No changes were applied from XUAT.")

        self._on_close()
        if archive_checked and applied_count > 0 and applied_records and xuat_idx_snapshot is not None:
            if not self.app._close_existing_xuat_cleanup_dialog():
                self.app.show_toast("Could not close existing XUAT Cleanup dialog.", is_error=True)
                return applied_count > 0
            cleanup_dlg = XuatCleanupDialog(
                self.app,
                xuat_index=xuat_idx_snapshot,
                doc=doc,
                applied_records=applied_records,
                source_fingerprints=source_fps,
                mode="post_import",
                protected_actors=sorted(protected_actors),
            )
            self.app._xuat_cleanup_dialog = cleanup_dlg
        return applied_count > 0

    def _on_close(self) -> None:
        self._focused_box_widget = None
        for row_list in (self._rows, self._metadata_rows, self._actor_rows):
            for row in row_list:
                row.pop("var_skip", None)
                row.pop("var_scope", None)
        self._rows.clear()
        self._metadata_rows.clear()
        self._actor_rows.clear()
        self._group_select_buttons.clear()
        self._group_select_states.clear()
        self._lbl_empty_state = None
        self._filter_buttons.clear()
        self._target_doc_ref = None
        self.var_archive_xuat = None  # type: ignore[assignment]
        self.var_auto_word_wrap = None  # type: ignore[assignment]
        try:
            for w in (self.list_canvas, self.rows_frame):
                if w and w.winfo_exists():
                    w.unbind("<MouseWheel>")
                    w.unbind("<Configure>")
        except Exception:
            pass
        if getattr(self.app, "_import_xuat_dialog", None) is self:
            self.app._import_xuat_dialog = None
        safe_grab_release(self)
        if self.winfo_exists():
            self.destroy()


# =============================================================================
# XUAT Cleanup & Archival Dialogs (S07 / U01)
# =============================================================================
class XuatCleanupSettingsDialog(tk.Toplevel):
    """Modal configuration dialog for Debug > Safety > XUAT Cleanup & Archive Settings..."""

    def __init__(self, parent: "MisoraApp") -> None:
        super().__init__(parent)
        self.app = parent
        self.title("XUAT Cleanup & Archive Settings")
        self.geometry("560x340")
        self.minsize(500, 300)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        self.var_archive_dir = tk.StringVar(master=self, value=str(self.app._get_xuat_archive_dir()))
        self.var_archive_ext = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_ext", DEFAULT_ARCHIVE_EXT) or DEFAULT_ARCHIVE_EXT),
        )
        self.var_strategy = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_strategy", "combined") or "combined"),
        )

        self._build_ui(t)
        self.var_archive_dir.trace_add("write", lambda *_a: self._refresh_warning())
        self.var_archive_ext.trace_add("write", lambda *_a: self._refresh_warning())
        self.var_strategy.trace_add("write", lambda *_a: self._refresh_warning())
        self._refresh_warning()

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.bind("<Escape>", lambda _e=None: self._on_close())

    def _build_ui(self, t: dict) -> None:
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_editor = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        body = tk.Frame(self, bg=t["bg_panel"], padx=16, pady=12)
        body.pack(fill="both", expand=True)

        tk.Label(
            body,
            text="XUAT Cleanup & Archive Settings",
            font=("Segoe UI", 11, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(anchor="w", pady=(0, 8))

        r_dir = tk.Frame(body, bg=t["bg_panel"])
        r_dir.pack(fill="x", pady=4)
        tk.Label(r_dir, text="Archive Folder:", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=16, anchor="w").pack(side="left")
        tk.Entry(r_dir, textvariable=self.var_archive_dir, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid").pack(side="left", fill="x", expand=True, padx=4)
        ttk.Button(r_dir, text="Browse...", style="Small.TButton", command=self._browse_dir).pack(side="left", padx=(2, 2))
        ttk.Button(r_dir, text="Default", style="Small.TButton", command=self._reset_default_dir).pack(side="left")

        r_ext = tk.Frame(body, bg=t["bg_panel"])
        r_ext.pack(fill="x", pady=4)
        tk.Label(r_ext, text="Archive Extension:", font=("Segoe UI", 9), bg=t["bg_panel"], fg=fg_panel, width=16, anchor="w").pack(side="left")
        tk.Entry(r_ext, textvariable=self.var_archive_ext, width=16, font=("Segoe UI", 9), bg=t["bg_editor"], fg=fg_editor, bd=1, relief="solid").pack(side="left", padx=4)
        tk.Label(r_ext, text="(Default: .xuat.old — avoid .txt)", font=("Segoe UI", 8), bg=t["bg_panel"], fg=t["fg_muted"]).pack(side="left", padx=4)

        strat_box = tk.LabelFrame(
            body,
            text="Default Archive Strategy",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=6,
        )
        strat_box.pack(fill="x", pady=(8, 6))
        ttk.Radiobutton(
            strat_box,
            text="Combined archive (xuat_removed_archive.xuat.old — canonical UTF-8/LF + original encoding metadata)",
            variable=self.var_strategy,
            value="combined",
            style="Panel.TRadiobutton",
        ).pack(anchor="w", pady=1)
        ttk.Radiobutton(
            strat_box,
            text="Per-source file (<source>.xuat.old — preserves original encoding, BOM & newline byte-for-byte)",
            variable=self.var_strategy,
            value="per_source_file",
            style="Panel.TRadiobutton",
        ).pack(anchor="w", pady=1)

        self.lbl_warning = tk.Label(
            body,
            text="",
            font=("Segoe UI", 8, "bold"),
            bg=t["bg_panel"],
            fg="#e69f00",
            wraplength=510,
            justify="left",
            anchor="w",
        )
        self.lbl_warning.pack(fill="x", pady=(6, 0))

        btn_bar = tk.Frame(self, bg=t["bg_panel"], padx=16, pady=10)
        btn_bar.pack(fill="x", side="bottom")
        ttk.Button(btn_bar, text="Cancel", style="TButton", command=self._on_close).pack(side="right", padx=(6, 0))
        ttk.Button(btn_bar, text="Save Settings", style="Pink.TButton", command=self._on_save).pack(side="right")

    def _browse_dir(self) -> None:
        chosen = filedialog.askdirectory(
            title="Select XUAT Archive Folder",
            initialdir=self.var_archive_dir.get() or str(SCRIPT_DIR),
            parent=self,
        )
        if chosen:
            self.var_archive_dir.set(chosen)

    def _reset_default_dir(self) -> None:
        self.var_archive_dir.set(str(default_archive_dir(SCRIPT_DIR)))
        self.var_archive_ext.set(DEFAULT_ARCHIVE_EXT)

    def _refresh_warning(self) -> None:
        if not self.winfo_exists():
            return
        res = validate_archive_target(
            self.var_archive_dir.get().strip(),
            self.var_archive_ext.get().strip(),
            self.var_strategy.get(),
            source_paths=(),
            xuat_roots=self.app._get_xuat_index_roots(),
        )
        msgs = list(res.errors) + list(res.warnings)
        self.lbl_warning.config(text="\n".join(f"⚠ {m}" for m in msgs))

    def _on_save(self) -> None:
        raw_dir = self.var_archive_dir.get().strip()
        raw_ext = self.var_archive_ext.get().strip() or DEFAULT_ARCHIVE_EXT
        if not raw_ext.startswith("."):
            raw_ext = "." + raw_ext
        strat = self.var_strategy.get()
        if strat not in VALID_ARCHIVE_STRATEGIES:
            strat = "combined"
        self.app.xuat_archive_dir = Path(raw_dir) if raw_dir else None
        self.app.xuat_archive_ext = raw_ext
        self.app.xuat_archive_strategy = strat
        self.app._save_user_prefs(silent=True)
        self.app.lbl_status.config(text="XUAT cleanup & archive settings saved.")
        self._on_close()

    def _on_close(self) -> None:
        self.var_archive_dir = None  # type: ignore[assignment]
        self.var_archive_ext = None  # type: ignore[assignment]
        self.var_strategy = None  # type: ignore[assignment]
        if getattr(self.app, "_xuat_cleanup_settings_dialog", None) is self:
            self.app._xuat_cleanup_settings_dialog = None
        safe_grab_release(self)
        if self.winfo_exists():
            self.destroy()


class XuatCleanupDialog(tk.Toplevel):
    """Asynchronous XUAT Translation Archiving & cleanup review dialog (U01 / U-08 / U-10)."""

    _BATCH_SIZE: int = 80

    def __init__(
        self,
        parent: "MisoraApp",
        xuat_index: Optional[XuatIndex],
        doc: Any,
        applied_records: Sequence[AppliedXuatRecord] = (),
        source_fingerprints: Optional[Dict[Path, str]] = None,
        mode: str = "post_import",
        protected_actors: Iterable[str] = (),
        xuat_roots: Optional[Sequence[Path]] = None,
    ) -> None:
        super().__init__(parent)
        self.app = parent
        self.xuat_index = xuat_index
        self.doc = doc
        self.applied_records = list(applied_records)
        self._explicit_source_fps = dict(source_fingerprints) if source_fingerprints else {}
        self.mode = mode
        self._protected_actors: Tuple[str, ...] = tuple(str(a) for a in (protected_actors or ()) if a)
        self._xuat_roots: List[Path] = list(xuat_roots) if xuat_roots is not None else list(self.app._get_xuat_index_roots())
        self.last_report: Optional[CleanupReport] = None

        self.title("XUAT Translation Archiving")
        self.geometry("920x660")
        self.minsize(760, 540)
        self.transient(parent)

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        self.var_duplicate_scope = tk.StringVar(master=self, value="selected_only")
        self.var_linebreak_policy = tk.StringVar(master=self, value="remove_line_break")
        self.var_archive_strategy = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_strategy", "combined") or "combined"),
        )
        self.var_archive_dir = tk.StringVar(master=self, value=str(self.app._get_xuat_archive_dir()))
        self.var_archive_ext = tk.StringVar(
            master=self,
            value=str(getattr(self.app, "xuat_archive_ext", DEFAULT_ARCHIVE_EXT) or DEFAULT_ARCHIVE_EXT),
        )
        self.var_allow_unarchived = tk.BooleanVar(master=self, value=False)
        self.var_include_applied = tk.BooleanVar(master=self, value=True)

        self._analysis: CleanupAnalysis = CleanupAnalysis(
            candidates=[],
            source_fingerprints=dict(self._explicit_source_fps),
            has_duplicates=False,
            counts_by_tier={"applied": 0, "duplicate": 0, "already_translated_unique": 0, "uncertain": 0},
        )
        self._item_to_cand: Dict[str, CleanupCandidate] = {}
        self._cand_items: List[Tuple[str, CleanupCandidate]] = []

        # Async scan & batched Treeview state
        self._is_scanning: bool = False
        self._scan_gen: int = 0
        self._scan_cancel_event: Optional[threading.Event] = None
        self._scan_thread: Optional[threading.Thread] = None
        self._scan_poll_job: Optional[str] = None
        self._batch_insert_job: Optional[str] = None
        self._scan_progress_lock = threading.Lock()
        self._scan_latest_progress: Optional[Tuple[int, int, int]] = None
        self._scan_terminal_queue: queue.Queue = queue.Queue()

        self._build_ui(t)
        self._refresh_safety_banner()
        self._refresh_archive_warning()

        self.var_archive_dir.trace_add("write", lambda *_a: self._refresh_archive_warning())
        self.var_archive_ext.trace_add("write", lambda *_a: self._refresh_archive_warning())
        self.var_archive_strategy.trace_add("write", lambda *_a: self._refresh_archive_warning())

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.bind("<Escape>", lambda _e=None: self._on_close())

        self._start_async_scan()

    def _build_ui(self, t: dict) -> None:
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_editor = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        top = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=10)
        top.pack(fill="x")

        tk.Label(
            top,
            text="XUAT Translation Archiving",
            font=("Segoe UI", 12, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(anchor="w")

        self.lbl_safety_warning = tk.Label(
            top,
            text="",
            font=("Segoe UI", 9, "bold"),
            bg="#4a1f28",
            fg="#ffd6de",
            padx=8,
            pady=4,
            anchor="w",
            justify="left",
        )

        self.lbl_counts = tk.Label(
            top,
            text="Scanning XUAT translations in background...",
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_panel,
            anchor="w",
        )
        self.lbl_counts.pack(fill="x", pady=(4, 4))

        self.cb_include_applied = tk.Checkbutton(
            top,
            text="Remove lines successfully applied during this import",
            variable=self.var_include_applied,
            command=self._on_toggle_applied,
            bg=t["bg_panel"],
            fg=fg_panel,
            selectcolor=t["bg_dark"],
            activebackground=t["bg_panel"],
            activeforeground=fg_panel,
        )
        if self.applied_records:
            self.cb_include_applied.pack(anchor="w", pady=(0, 4))
        create_tooltip(self.cb_include_applied, "Include Applied Lines — Include XUAT entries applied in this import batch")

        opts_grid = tk.Frame(top, bg=t["bg_panel"])
        opts_grid.pack(fill="x", pady=(2, 4))

        # Conditional Duplicate Scope (hidden when 0 duplicates exist)
        self._dup_scope_frame = tk.LabelFrame(
            opts_grid,
            text="Duplicate Key Scope",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=4,
        )
        ttk.Radiobutton(
            self._dup_scope_frame,
            text="Selected occurrence only",
            variable=self.var_duplicate_scope,
            value="selected_only",
            style="Panel.TRadiobutton",
            command=self._on_duplicate_scope_changed,
        ).pack(anchor="w")
        ttk.Radiobutton(
            self._dup_scope_frame,
            text="All duplicate occurrences (exact normalized key)",
            variable=self.var_duplicate_scope,
            value="all_duplicates",
            style="Panel.TRadiobutton",
            command=self._on_duplicate_scope_changed,
        ).pack(anchor="w")

        lb_frame = tk.LabelFrame(
            opts_grid,
            text="Linebreak Policy",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 8, "bold"),
            padx=8,
            pady=4,
        )
        lb_frame.pack(side="left", fill="y")
        ttk.Radiobutton(
            lb_frame,
            text="Remove line break too",
            variable=self.var_linebreak_policy,
            value="remove_line_break",
            style="Panel.TRadiobutton",
        ).pack(anchor="w")
        ttk.Radiobutton(
            lb_frame,
            text="Keep blank line (preserve line numbers)",
            variable=self.var_linebreak_policy,
            value="keep_blank_line",
            style="Panel.TRadiobutton",
        ).pack(anchor="w")

        # Mandatory Archive Box
        arch_box = tk.LabelFrame(
            top,
            text="Mandatory Archive Settings",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=6,
        )
        arch_box.pack(fill="x", pady=(4, 0))

        strat_row = tk.Frame(arch_box, bg=t["bg_panel"])
        strat_row.pack(fill="x", pady=(0, 4))
        ttk.Radiobutton(
            strat_row,
            text="Combined (UTF-8/LF + encoding metadata)",
            variable=self.var_archive_strategy,
            value="combined",
            style="Panel.TRadiobutton",
        ).pack(side="left", padx=(0, 12))
        ttk.Radiobutton(
            strat_row,
            text="Per-source-file (raw encoding/BOM/EOL)",
            variable=self.var_archive_strategy,
            value="per_source_file",
            style="Panel.TRadiobutton",
        ).pack(side="left")

        path_row = tk.Frame(arch_box, bg=t["bg_panel"])
        path_row.pack(fill="x", pady=2)
        tk.Label(path_row, text="Dir:", font=("Segoe UI", 8), bg=t["bg_panel"], fg=fg_panel).pack(side="left")
        tk.Entry(
            path_row,
            textvariable=self.var_archive_dir,
            font=("Segoe UI", 8),
            bg=t["bg_editor"],
            fg=fg_editor,
            bd=1,
            relief="solid",
        ).pack(side="left", fill="x", expand=True, padx=4)
        ttk.Button(path_row, text="Browse...", style="Small.TButton", command=self._browse_archive_dir).pack(
            side="left", padx=(0, 6)
        )
        tk.Label(path_row, text="Ext:", font=("Segoe UI", 8), bg=t["bg_panel"], fg=fg_panel).pack(side="left")
        tk.Entry(
            path_row,
            textvariable=self.var_archive_ext,
            width=11,
            font=("Segoe UI", 8),
            bg=t["bg_editor"],
            fg=fg_editor,
            bd=1,
            relief="solid",
        ).pack(side="left", padx=(4, 0))

        self.lbl_archive_warning = tk.Label(
            arch_box,
            text="",
            font=("Segoe UI", 8, "bold"),
            bg=t["bg_panel"],
            fg="#e69f00",
            wraplength=840,
            justify="left",
            anchor="w",
        )

        tk.Checkbutton(
            arch_box,
            text="Advanced: Delete without archiving (Not Recommended — requires separate irreversible confirmation)",
            variable=self.var_allow_unarchived,
            bg=t["bg_panel"],
            fg=t["fg_muted"],
            selectcolor=t["bg_dark"],
            activebackground=t["bg_panel"],
            activeforeground=fg_panel,
        ).pack(anchor="w", pady=(4, 0))

        # Bulk Treeview selection bar
        bulk_bar = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=2)
        bulk_bar.pack(fill="x")
        self.btn_select_all = ttk.Button(
            bulk_bar, text="Select All", style="Small.TButton", command=lambda: self._bulk_select(True)
        )
        self.btn_select_all.pack(side="left", padx=(0, 4))
        create_tooltip(self.btn_select_all, "Select All Cleanup Rows — Mark every listed cleanup candidate for archiving")
        self.btn_deselect_all = ttk.Button(
            bulk_bar, text="Deselect All", style="Small.TButton", command=lambda: self._bulk_select(False)
        )
        self.btn_deselect_all.pack(side="left")
        create_tooltip(self.btn_deselect_all, "Deselect All Cleanup Rows — Clear checkmarks from all cleanup candidates")
        tk.Label(
            bulk_bar,
            text="Click [✓]/[ ] or press Space on a row to toggle selection",
            font=("Segoe UI", 8),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
        ).pack(side="right")

        # Lightweight batched ttk.Treeview candidate list (U-08 anti-freeze)
        list_wrap = tk.Frame(self, bg=t["bg_dark"], bd=1, relief="solid")
        list_wrap.pack(fill="both", expand=True, padx=14, pady=6)

        cols = ("check", "tier", "location", "preview", "reason")
        self.tree = ttk.Treeview(list_wrap, columns=cols, show="headings", selectmode="browse")
        self.tree.heading("check", text="✓")
        self.tree.heading("tier", text="Tier")
        self.tree.heading("location", text="File:Line")
        self.tree.heading("preview", text="Key = Value")
        self.tree.heading("reason", text="Classification Reason")

        self.tree.column("check", width=42, minwidth=38, anchor="center", stretch=False)
        self.tree.column("tier", width=120, minwidth=90, anchor="w", stretch=False)
        self.tree.column("location", width=155, minwidth=100, anchor="w", stretch=False)
        self.tree.column("preview", width=340, minwidth=180, anchor="w", stretch=True)
        self.tree.column("reason", width=210, minwidth=120, anchor="w", stretch=True)

        vsb = ttk.Scrollbar(list_wrap, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(list_wrap, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        list_wrap.grid_rowconfigure(0, weight=1)
        list_wrap.grid_columnconfigure(0, weight=1)

        self.tree.bind("<Button-1>", self._on_tree_click)
        self.tree.bind("<space>", self._on_tree_space)

        btn_bar = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=8)
        btn_bar.pack(fill="x", side="bottom")
        self.btn_close = ttk.Button(btn_bar, text="Close (Keep XUAT Untouched)", style="TButton", command=self._on_close)
        self.btn_close.pack(side="right", padx=(6, 0))
        create_tooltip(self.btn_close, "Close Cleanup — Leave XUAT .txt files unchanged (Esc)")
        self.btn_execute = ttk.Button(
            btn_bar, text="Archive & Clean Selected", style="Pink.TButton", command=self._on_execute_cleanup
        )
        self.btn_execute.pack(side="right")
        create_tooltip(self.btn_execute, "Archive & Clean Selected — Back up and remove checked XUAT dictionary entries")

    def _set_controls_busy(self, busy: bool) -> None:
        """Disable execution & bulk controls while scanning or inserting Treeview batches (Guardrail #3)."""
        if not self.winfo_exists():
            return
        state = "disabled" if busy else "normal"
        for btn in (self.btn_execute, self.btn_select_all, self.btn_deselect_all):
            if btn and btn.winfo_exists():
                btn.config(state=state)
        if self.cb_include_applied and self.cb_include_applied.winfo_exists():
            self.cb_include_applied.config(state=state)

