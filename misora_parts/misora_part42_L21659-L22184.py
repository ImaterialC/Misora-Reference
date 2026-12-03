# misora.py PART 42/46 | ORIG L21659-L22184/24390 | SHA:0c6620dfbde8
# SYMS: L21659:ImportFromXUATDialog._set_filter, L21689:ImportFromXUATDialog._format_box_list, L21695:ImportFromXUATDialog._on_apply_import, L21990:ImportFromXUATDialog._on_close, L22023:class XuatCleanupSettingsDialog, L22026:XuatCleanupSettingsDialog.__init__, L22058:XuatCleanupSettingsDialog._build_ui, L22128:XuatCleanupSettingsDialog._browse_dir, L22137:XuatCleanupSettingsDialog._reset_default_dir, L22141:XuatCleanupSettingsDialog._refresh_warning, L22154:XuatCleanupSettingsDialog._on_save, L22169:XuatCleanupSettingsDialog._on_close, L22180:class XuatCleanupDialog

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

