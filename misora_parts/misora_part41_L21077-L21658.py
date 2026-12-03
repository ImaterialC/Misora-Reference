# misora.py PART 41/46 | ORIG L21077-L21658/24390 | SHA:0c6620dfbde8
# SYMS: L21077:ImportFromXUATDialog._create_paired_box_row, L21343:ImportFromXUATDialog._populate_rows, L21536:ImportFromXUATDialog._bind_paired_box_events, L21582:ImportFromXUATDialog._step_candidate, L21586:ImportFromXUATDialog._step_section_candidate, L21604:ImportFromXUATDialog._select_candidate, L21607:ImportFromXUATDialog._select_section_candidate, L21637:ImportFromXUATDialog._apply_conflict_scope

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

