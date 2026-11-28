# misora.py PART 16/17 | ORIG L21356-L22838/24004 | SHA:cae07e6eef41
# SYMS: L21356:ImportFromXUATDialog._bind_paired_box_events, L21402:ImportFromXUATDialog._step_candidate, L21406:ImportFromXUATDialog._step_section_candidate, L21424:ImportFromXUATDialog._select_candidate, L21427:ImportFromXUATDialog._select_section_candidate, L21457:ImportFromXUATDialog._apply_conflict_scope, L21479:ImportFromXUATDialog._set_filter, L21509:ImportFromXUATDialog._format_box_list, L21515:ImportFromXUATDialog._on_apply_import, L21815:ImportFromXUATDialog._on_close, L21844:class XuatCleanupSettingsDialog, L21847:XuatCleanupSettingsDialog.__init__, L21879:XuatCleanupSettingsDialog._build_ui, L21949:XuatCleanupSettingsDialog._browse_dir, L21958:XuatCleanupSettingsDialog._reset_default_dir, L21962:XuatCleanupSettingsDialog._refresh_warning, L21975:XuatCleanupSettingsDialog._on_save, L21990:XuatCleanupSettingsDialog._on_close, L22001:class XuatCleanupDialog, L22006:XuatCleanupDialog.__init__, L22084:XuatCleanupDialog._build_ui, L22332:XuatCleanupDialog._set_controls_busy, L22343:XuatCleanupDialog._start_async_scan, L22460:XuatCleanupDialog._format_scan_progress, L22477:XuatCleanupDialog._poll_scan_queue, L22520:XuatCleanupDialog._apply_analysis_to_ui, L22551:XuatCleanupDialog._populate_candidates, L22571:XuatCleanupDialog._insert_treeview_batch, L22604:XuatCleanupDialog._toggle_tree_item, L22614:XuatCleanupDialog._on_tree_click, L22624:XuatCleanupDialog._on_tree_space, L22631:XuatCleanupDialog._bulk_select, L22643:XuatCleanupDialog._refresh_safety_banner, L22657:XuatCleanupDialog._refresh_archive_warning, L22678:XuatCleanupDialog._browse_archive_dir, L22687:XuatCleanupDialog._on_toggle_applied, L22699:XuatCleanupDialog._on_duplicate_scope_changed, L22709:XuatCleanupDialog._on_execute_cleanup, L22815:XuatCleanupDialog._cancel_async_work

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
            existing_cleanup = getattr(self.app, "_xuat_cleanup_dialog", None)
            if existing_cleanup is not None:
                try:
                    if existing_cleanup.winfo_exists():
                        existing_cleanup._on_close()
                except Exception:
                    pass
                self.app._xuat_cleanup_dialog = None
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

    def _start_async_scan(self) -> None:
        """Capture immutable snapshot on main thread and classify XUAT candidates in background worker."""
        if self._scan_cancel_event is not None:
            try:
                self._scan_cancel_event.set()
            except Exception:
                pass
        if self._batch_insert_job is not None:
            try:
                self.after_cancel(self._batch_insert_job)
            except Exception:
                pass
            self._batch_insert_job = None

        self._scan_gen += 1
        gen = self._scan_gen
        cancel_ev = threading.Event()
        self._scan_cancel_event = cancel_ev
        self._is_scanning = True
        self._set_controls_busy(True)

        # Capture immutable snapshot on main thread (Rule 15 / Guardrail #1)
        doc_snap = _XuatDocSnapshot(self.doc)
        applied_snap = list(self.applied_records)
        dup_scope = self.var_duplicate_scope.get()
        protected_actors = self._protected_actors
        roots_snap = list(self._xuat_roots)
        idx_ref = self.xuat_index
        explicit_fps = dict(self._explicit_source_fps)

        mgr = getattr(self.app, "_progress_mgr", None)
        if mgr is not None:
            mgr.start("archiving_scan", gen, "Scanning XUAT entries for archiving...", cancel_event=cancel_ev)

        # Capture pure-Python locals ONLY — worker must NEVER hold references to Tk widgets/app!
        scan_prog_lock = self._scan_progress_lock
        scan_prog_box = [self._scan_latest_progress]
        term_q = self._scan_terminal_queue
        mgr_prog_lock = mgr._progress_lock if mgr is not None else None
        mgr_latest_prog = mgr._latest_progress if mgr is not None else None
        mgr_life_q = mgr._lifecycle_queue if mgr is not None else None

        def _mgr_post_prog(frac: float, msg: str) -> None:
            if mgr_prog_lock is not None and mgr_latest_prog is not None:
                with mgr_prog_lock:
                    mgr_latest_prog["archiving_scan"] = (gen, frac, msg)

        def _on_prog(processed: int, total: int) -> None:
            if cancel_ev.is_set():
                return
            with scan_prog_lock:
                self_prog = (gen, processed, total)
                scan_prog_box[0] = self_prog
            frac = (processed / total) if total > 0 else -1.0
            _mgr_post_prog(frac, self._format_scan_progress(processed, total))

        def _worker() -> None:
            try:
                local_idx = idx_ref
                built_new_idx = False
                if local_idx is None:
                    local_idx = build_xuat_index(
                        roots_snap,
                        cancel_event=cancel_ev,
                        progress_cb=lambda cnt, fn: _mgr_post_prog(
                            -1.0, f"Indexing XUAT ({cnt} files): {fn}"
                        ) if not cancel_ev.is_set() else None,
                    )
                    built_new_idx = True
                if cancel_ev.is_set():
                    term_q.put(("scan_cancelled", gen, None))
                    if mgr_life_q is not None:
                        mgr_life_q.put(("cancel", "archiving_scan", gen, "XUAT scan cancelled."))
                    return

                analysis = classify_cleanup_candidates(
                    local_idx,
                    doc_snap,
                    applied_records=applied_snap,
                    duplicate_scope=dup_scope,
                    protected_actors=protected_actors,
                    cancel_event=cancel_ev,
                    progress_cb=_on_prog,
                )
                if explicit_fps:
                    analysis.source_fingerprints = explicit_fps
                if cancel_ev.is_set():
                    term_q.put(("scan_cancelled", gen, None))
                    if mgr_life_q is not None:
                        mgr_life_q.put(("cancel", "archiving_scan", gen, "XUAT scan cancelled."))
                    return

                term_q.put(("scan_done", gen, (local_idx, built_new_idx, analysis)))
                if mgr_life_q is not None:
                    mgr_life_q.put((
                        "complete",
                        "archiving_scan",
                        gen,
                        f"XUAT Translation Archiving ready ({len(analysis.candidates)} candidate(s)).",
                    ))
            except Exception as exc:
                term_q.put(("scan_error", gen, str(exc)))
                if mgr_life_q is not None:
                    mgr_life_q.put(("fail", "archiving_scan", gen, f"XUAT scan failed: {exc}"))
            finally:
                with scan_prog_lock:
                    if scan_prog_box[0] is not None:
                        pass  # latest progress consumed by main-thread poll

        self._scan_prog_box = scan_prog_box

        t = threading.Thread(target=_worker, daemon=True)
        self._scan_thread = t
        t.start()
        if self._scan_poll_job is None and self.winfo_exists():
            self._scan_poll_job = self.after(30, self._poll_scan_queue)

    @staticmethod
    def _format_scan_progress(processed: int, total: int) -> str:
        """Format 3-pass XUAT archiving scan progress safely using 1-based pass boundaries (Q-09)."""
        if total < 3 or total % 3 != 0:
            return f"Scanning XUAT entries... ({processed}/{total})"
        entries_per_pass = total // 3
        pass_labels = (
            "Pass 1/3 — Matching applied imports",
            "Pass 2/3 — Finding duplicate key occurrences",
            "Pass 3/3 — Identifying translated entries",
        )
        if processed <= 0:
            return f"{pass_labels[0]} (0/{entries_per_pass})..."
        pass_idx = min((processed - 1) // entries_per_pass, 2)
        within_pass = min(processed - (pass_idx * entries_per_pass), entries_per_pass)
        return f"{pass_labels[pass_idx]} ({within_pass}/{entries_per_pass})..."

    def _poll_scan_queue(self) -> None:
        self._scan_poll_job = None
        if not self.winfo_exists() or getattr(self.app, "_destroyed", False):
            return

        with self._scan_progress_lock:
            box = getattr(self, "_scan_prog_box", None)
            prog = box[0] if box else self._scan_latest_progress
        if prog is not None and prog[0] == self._scan_gen and self._is_scanning:
            _, proc, tot = prog
            if self.lbl_counts.winfo_exists():
                self.lbl_counts.config(text=self._format_scan_progress(proc, tot))

        terminal_handled = False
        while True:
            try:
                kind, gen, payload = self._scan_terminal_queue.get_nowait()
            except queue.Empty:
                break
            if gen != self._scan_gen:
                continue
            terminal_handled = True
            self._is_scanning = False
            if kind == "scan_done":
                local_idx, built_new_idx, analysis = payload
                self.xuat_index = local_idx
                if built_new_idx and local_idx is not None:
                    self.app.xuat_index = local_idx
                    self.app.xuat_entries = local_idx
                self._analysis = analysis
                self._apply_analysis_to_ui()
            elif kind == "scan_error":
                if self.lbl_counts.winfo_exists():
                    self.lbl_counts.config(text=f"XUAT scan failed: {payload}")
                self._set_controls_busy(False)
            elif kind == "scan_cancelled":
                if self.lbl_counts.winfo_exists():
                    self.lbl_counts.config(text="XUAT scan cancelled.")
                self._set_controls_busy(False)

        if not terminal_handled and self._is_scanning and self.winfo_exists():
            self._scan_poll_job = self.after(30, self._poll_scan_queue)

    def _apply_analysis_to_ui(self) -> None:
        if not self.winfo_exists():
            return
        counts = self._analysis.counts_by_tier
        self.lbl_counts.config(
            text=(
                f"Preview — Applied: {counts.get('applied', 0)}  |  "
                f"Duplicates: {counts.get('duplicate', 0)}  |  "
                f"Already Translated (Unique): {counts.get('already_translated_unique', 0)}  |  "
                f"Uncertain (Unchecked by Default): {counts.get('uncertain', 0)}"
            )
        )
        applied_n = counts.get("applied", 0)
        if applied_n > 0:
            self.cb_include_applied.config(text=f"Remove lines successfully applied during this import ({applied_n} entries)")
            if not self.cb_include_applied.winfo_manager():
                self.cb_include_applied.pack(anchor="w", pady=(0, 4), after=self.lbl_counts)
        else:
            if self.cb_include_applied.winfo_manager():
                self.cb_include_applied.pack_forget()

        if self._analysis.has_duplicates:
            if not self._dup_scope_frame.winfo_manager():
                self._dup_scope_frame.pack(side="left", fill="y", padx=(0, 8))
        else:
            if self._dup_scope_frame.winfo_manager():
                self._dup_scope_frame.pack_forget()

        self._refresh_archive_warning()
        self._populate_candidates()

    def _populate_candidates(self) -> None:
        if self._batch_insert_job is not None:
            try:
                self.after_cancel(self._batch_insert_job)
            except Exception:
                pass
            self._batch_insert_job = None

        for iid in self.tree.get_children():
            self.tree.delete(iid)
        self._item_to_cand.clear()
        self._cand_items.clear()

        if not self._analysis.candidates:
            self._set_controls_busy(False)
            return

        self._set_controls_busy(True)
        self._insert_treeview_batch(0, self._scan_gen)

    def _insert_treeview_batch(self, start_idx: int, expected_gen: int) -> None:
        self._batch_insert_job = None
        if not self.winfo_exists() or getattr(self.app, "_destroyed", False):
            return
        if expected_gen != self._scan_gen:
            return

        cands = self._analysis.candidates
        end_idx = min(len(cands), start_idx + self._BATCH_SIZE)
        tier_labels = {
            "applied": "Applied",
            "duplicate": "Duplicate",
            "already_translated_unique": "Translated (Unique)",
            "uncertain": "Uncertain",
        }
        for idx in range(start_idx, end_idx):
            cand = cands[idx]
            chk = "✓" if cand.selected else " "
            tier_txt = tier_labels.get(cand.tier, cand.tier)
            loc_txt = f"{cand.rel_path}:{cand.line_number}"
            prev_txt = f"{cand.raw_key}={cand.raw_value}"
            if len(prev_txt) > 120:
                prev_txt = prev_txt[:117] + "..."
            iid = self.tree.insert("", "end", values=(chk, tier_txt, loc_txt, prev_txt, cand.reason))
            self._item_to_cand[iid] = cand
            self._cand_items.append((iid, cand))

        if end_idx < len(cands):
            self._batch_insert_job = self.after(1, lambda: self._insert_treeview_batch(end_idx, expected_gen))
        else:
            self._batch_insert_job = None
            self._set_controls_busy(False)

    def _toggle_tree_item(self, iid: str) -> None:
        cand = self._item_to_cand.get(iid)
        if cand is None or not self.tree.exists(iid):
            return
        cand.selected = not bool(cand.selected)
        vals = list(self.tree.item(iid, "values"))
        if vals:
            vals[0] = "✓" if cand.selected else " "
            self.tree.item(iid, values=vals)

    def _on_tree_click(self, event: tk.Event) -> Optional[str]:
        if self._is_scanning or self._batch_insert_job is not None:
            return "break"
        iid = self.tree.identify_row(event.y)
        col = self.tree.identify_column(event.x)
        if iid and col == "#1":
            self._toggle_tree_item(iid)
            return "break"
        return None

    def _on_tree_space(self, _event: tk.Event) -> str:
        if self._is_scanning or self._batch_insert_job is not None:
            return "break"
        for iid in self.tree.selection():
            self._toggle_tree_item(iid)
        return "break"

    def _bulk_select(self, selected: bool) -> None:
        if self._is_scanning or self._batch_insert_job is not None:
            return
        mark = "✓" if selected else " "
        for iid, cand in self._cand_items:
            cand.selected = selected
            if self.tree.exists(iid):
                vals = list(self.tree.item(iid, "values"))
                if vals:
                    vals[0] = mark
                    self.tree.item(iid, values=vals)

    def _refresh_safety_banner(self) -> None:
        if not self.winfo_exists():
            return
        enabled = bool(self.app.var_xuat_safety_backup.get()) if hasattr(self.app, "var_xuat_safety_backup") else True
        if not enabled:
            self.lbl_safety_warning.config(
                text="⚠ WARNING: 'Auto-backup XUAT files before cleanup edits' is OFF in Debug > Safety. Modified or emptied files will NOT have a safety backup!"
            )
            if not self.lbl_safety_warning.winfo_manager():
                self.lbl_safety_warning.pack(fill="x", pady=(4, 2))
        else:
            if self.lbl_safety_warning.winfo_manager():
                self.lbl_safety_warning.pack_forget()

    def _refresh_archive_warning(self) -> None:
        if not self.winfo_exists():
            return
        src_paths = sorted({c.file_path for c in self._analysis.candidates})
        res = validate_archive_target(
            self.var_archive_dir.get().strip(),
            self.var_archive_ext.get().strip(),
            self.var_archive_strategy.get(),
            source_paths=src_paths,
            xuat_roots=self.app._get_xuat_index_roots(),
        )
        msgs = list(res.errors) + list(res.warnings)
        if msgs:
            self.lbl_archive_warning.config(text="\n".join(f"⚠ {m}" for m in msgs))
            if not self.lbl_archive_warning.winfo_manager():
                self.lbl_archive_warning.pack(fill="x", pady=(4, 0))
        else:
            self.lbl_archive_warning.config(text="")
            if self.lbl_archive_warning.winfo_manager():
                self.lbl_archive_warning.pack_forget()

    def _browse_archive_dir(self) -> None:
        chosen = filedialog.askdirectory(
            title="Select XUAT Archive Folder",
            initialdir=self.var_archive_dir.get() or str(SCRIPT_DIR),
            parent=self,
        )
        if chosen:
            self.var_archive_dir.set(chosen)

    def _on_toggle_applied(self) -> None:
        val = bool(self.var_include_applied.get())
        mark = "✓" if val else " "
        for iid, cand in self._cand_items:
            if cand.tier == "applied":
                cand.selected = val
                if self.tree.exists(iid):
                    vals = list(self.tree.item(iid, "values"))
                    if vals:
                        vals[0] = mark
                        self.tree.item(iid, values=vals)

    def _on_duplicate_scope_changed(self) -> None:
        scope = self.var_duplicate_scope.get()
        apply_duplicate_scope(self._analysis.candidates, scope)
        for iid, cand in self._cand_items:
            if cand.tier == "duplicate" and self.tree.exists(iid):
                vals = list(self.tree.item(iid, "values"))
                if vals:
                    vals[0] = "✓" if cand.selected else " "
                    self.tree.item(iid, values=vals)

    def _on_execute_cleanup(self) -> bool:
        if self._is_scanning or self._batch_insert_job is not None:
            self.app.show_toast("Please wait for XUAT scan and list population to finish.")
            return False

        selected = [c for c in self._analysis.candidates if c.selected]
        if not selected:
            self.app.show_toast("No XUAT entries selected for archiving.")
            return False

        allow_unarchived = bool(self.var_allow_unarchived.get())
        if allow_unarchived:
            confirm_unarchived = messagebox.askyesno(
                "Confirm Irreversible Unarchived Deletion",
                f"You opted out of mandatory XUAT archiving.\n\n"
                f"{len(selected)} entry/entries will be PERMANENTLY DELETED from XUAT source file(s) "
                "without writing an archive file.\n\n"
                "Proceed with irreversible unarchived deletion?",
                icon="warning",
                default=messagebox.NO,
                parent=self,
            )
            if not confirm_unarchived:
                return False

        safety_enabled = (
            bool(self.app.var_xuat_safety_backup.get())
            if hasattr(self.app, "var_xuat_safety_backup")
            else bool(getattr(self.app, "xuat_safety_backup_enabled", True))
        )
        story_name = self.app.current_file_path.name if getattr(self.app, "current_file_path", None) else ""
        arch_dir = Path(self.var_archive_dir.get().strip() or str(self.app._get_xuat_archive_dir()))
        arch_ext = self.var_archive_ext.get().strip() or DEFAULT_ARCHIVE_EXT

        try:
            report = execute_cleanup(
                candidates=self._analysis.candidates,
                source_fingerprints=self._analysis.source_fingerprints,
                archive_dir=arch_dir,
                archive_ext=arch_ext,
                archive_strategy=self.var_archive_strategy.get(),
                linebreak_policy=self.var_linebreak_policy.get(),
                safety_backup_enabled=safety_enabled,
                safety_backup_dir=self.app._get_backup_dir(),
                backup_path_fn=make_collision_resistant_backup_path,
                allow_unarchived_deletion=allow_unarchived,
                story_name=story_name,
                reason=self.mode,
                xuat_roots=self.app._get_xuat_index_roots(),
            )
        except StaleSourceError as exc:
            messagebox.showerror("Stale XUAT Source Files", str(exc), parent=self)
            return False
        except ArchiveTargetError as exc:
            messagebox.showerror("Invalid Archive Destination", str(exc), parent=self)
            return False
        except Exception as exc:
            self.app.logger.exception("XUAT Translation Archiving failed:", exc)
            messagebox.showerror("XUAT Translation Archiving Failed", str(exc), parent=self)
            return False

        self.last_report = report
        if report.errors:
            err_lines = "\n".join(f"- {p.name}: {msg}" for p, msg in report.errors)
            messagebox.showwarning(
                "Partial Archiving Completed with Errors",
                f"Modified: {len(report.modified_files)} | "
                f"Rolled back/Untouched: {len(report.rolled_back_files) + len(report.untouched_files)}\n\n"
                f"Errors:\n{err_lines}",
                parent=self,
            )

        if report.empty_files:
            detail_lines = []
            for ef in report.empty_files:
                if ef.safety_backup_path is not None:
                    bak_desc = f"Safety backup: {ef.safety_backup_path}"
                else:
                    bak_desc = "NOT protected by automatic safety backup"
                detail_lines.append(f"- {ef.file_path}\n  ({bak_desc})")
            empty_prompt = (
                "The following XUAT file(s) now contain no remaining translation entries "
                "(only comments/whitespace or empty):\n\n"
                + "\n".join(detail_lines)
                + "\n\nDelete these empty XUAT file(s)?"
            )
            if messagebox.askyesno(
                "Delete Meaningfully Empty XUAT Files?",
                empty_prompt,
                icon="warning",
                default=messagebox.NO,
                parent=self,
            ):
                delete_empty_xuat_files([ef.file_path for ef in report.empty_files])

        summary = (
            f"✓ XUAT Translation Archiving: archived & removed {report.removed_count} line(s) across "
            f"{len(report.modified_files)} file(s)"
        )
        self.app.show_toast(summary)
        self.app.lbl_status.config(text=summary)
        if getattr(self.app, "_ui_ready", False) and hasattr(self.app, "_refresh_xuat_index_async"):
            self.app._refresh_xuat_index_async()
        self._on_close()
        return True

    def _cancel_async_work(self) -> None:
        self._scan_gen += 1
        self._is_scanning = False
        if self._scan_cancel_event is not None:
            try:
                self._scan_cancel_event.set()
            except Exception:
                pass
        if self._scan_poll_job is not None:
            try:
                self.after_cancel(self._scan_poll_job)
            except Exception:
                pass
            self._scan_poll_job = None
        if self._batch_insert_job is not None:
            try:
                self.after_cancel(self._batch_insert_job)
            except Exception:
                pass
            self._batch_insert_job = None
        mgr = getattr(self.app, "_progress_mgr", None)
        if mgr is not None:
            mgr.cancel("archiving_scan", self._scan_gen - 1, "")

