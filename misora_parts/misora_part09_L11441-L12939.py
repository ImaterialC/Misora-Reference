# misora.py PART 09/19 | ORIG L11441-L12939/26021 | SHA:0024fa1c3c60
# SYMS: L11441:MisoraApp.on_box_copy, L11474:MisoraApp.on_box_cut, L11540:MisoraApp._clone_box_snapshot, L11552:MisoraApp._show_box_paste_mode_dialog, L11712:MisoraApp.on_box_paste, L11959:MisoraApp._on_card_paste_caret, L12104:MisoraApp._on_size_dropdown_clicked, L12119:MisoraApp.on_insert_font_size, L12154:MisoraApp._get_as_viewport_size, L12175:MisoraApp._compute_as_card_metrics, L12191:MisoraApp._ensure_as_pool_capacity, L12222:MisoraApp._recompute_as_pool_for_height, L12228:MisoraApp._on_as_viewport_resized, L12252:MisoraApp._recompute_as_box0_height, L12276:MisoraApp._rebuild_as_slots, L12300:MisoraApp._ensure_as_box0_card, L12307:MisoraApp._bind_as_box0_card, L12356:MisoraApp._apply_as_card_visual_state, L12385:MisoraApp._patch_as_card_header, L12414:MisoraApp._populate_as_card_body, L12457:MisoraApp._bind_as_pool_card, L12478:MisoraApp._patch_as_visible_card_body, L12486:MisoraApp._patch_as_visible_card_header, L12493:MisoraApp._refresh_as_visible_selection_slots, L12503:MisoraApp._set_as_active_card, L12519:MisoraApp._update_as_scrollbar_thumb, L12530:MisoraApp._layout_as_visible_cards, L12638:MisoraApp._on_as_scrollbar, L12658:MisoraApp._on_as_mousewheel, L12674:MisoraApp._on_as_card_shift_mousewheel, L12682:MisoraApp._on_as_card_key_scroll, L12706:MisoraApp._on_as_card_sel_click, L12718:MisoraApp._on_as_card_lock_click, L12726:MisoraApp._on_as_box0_sel_click, L12737:MisoraApp._on_as_box0_click, L12750:MisoraApp._on_as_box0_double_click, L12758:MisoraApp._on_as_card_click, L12773:MisoraApp._on_as_card_double_click, L12783:MisoraApp._render_continuous_view, L12863:MisoraApp._focus_continuous_box, L12924:MisoraApp._find_continuous_box_at_index, L12930:MisoraApp._nearest_continuous_box_to_index, L12934:MisoraApp._on_continuous_cursor_moved, L12937:MisoraApp._on_continuous_key_guard

    def on_box_copy(self) -> None:
        """Copy selected box(es) or current box to box clipboard using CSIF format (Part C.1)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._commit_widget_edit()
        targets = sorted(self._selected_boxes) if self._selected_boxes else [self.current_box_idx]
        targets = [idx for idx in targets if 0 <= idx < len(self.current_doc.boxes)]
        if not targets:
            return

        include_meta = "auto"
        if getattr(self, "is_box0_active", False) or (-1 in getattr(self, "_selected_boxes", set())):
            include_meta = True

        csif_str = serialize(
            self.current_doc,
            scope="selection",
            box_indices=targets,
            include_metadata=include_meta
        )

        self._box_clipboard = [BoxSnapshot.from_box(self.current_doc.boxes[idx]) for idx in targets]
        orig_jp_map = getattr(self, "_original_jp_by_uid", {}) or {}
        self._box_clipboard_jp_keys = [
            orig_jp_map.get(_get_box_uid(self.current_doc.boxes[idx]))
            for idx in targets
        ]
        self._box_clipboard_text = csif_str
        self.safe_clipboard_set(csif_str)
        self.show_toast(f"📋📦 Copied {len(targets)} box(es) (CSIF)")
        self.lbl_status.config(text=f"Copied {len(targets)} box(es) in CSIF format to clipboard")

    def on_box_cut(self) -> None:
        """Cut selected box(es) or current box in one undo batch."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._flush_quick_edit_session()
        raw_targets = sorted(self._selected_boxes) if self._selected_boxes else [self.current_box_idx]
        raw_targets = [idx for idx in raw_targets if 0 <= idx < len(self.current_doc.boxes)]
        if not raw_targets:
            return

        unlocked_targets = [idx for idx in raw_targets if not self.is_box_locked(idx)]
        locked_count = len(raw_targets) - len(unlocked_targets)
        if locked_count > 0:
            self.show_toast(f"🔒 Skipped {locked_count} locked box(es).")
        if not unlocked_targets:
            return

        self._sync_modified_uids_from_indices()
        targets = unlocked_targets
        self._selected_boxes = set(targets)
        self.on_box_copy()
        orig_jp_map = getattr(self, "_original_jp_by_uid", None)
        deleted_uids = [_get_box_uid(self.current_doc.boxes[idx]) for idx in targets]
        deleted_jp_keys = [
            (orig_jp_map.get(uid) if isinstance(orig_jp_map, dict) else None)
            for uid in deleted_uids
        ]
        deleted_snapshots = self.current_doc.delete_boxes(targets)
        for duid in deleted_uids:
            if duid is not None:
                if isinstance(orig_jp_map, dict):
                    orig_jp_map.pop(duid, None)
                if hasattr(self, "_modified_box_uids"):
                    self._modified_box_uids.discard(duid)
                if hasattr(self, "_locked_box_uids"):
                    self._locked_box_uids.discard(duid)
        if hasattr(self, "sync_manager") and self.sync_manager is not None and hasattr(self.sync_manager, "unregister_jp_keys"):
            self.sync_manager.unregister_jp_keys(deleted_uids)
        if self.current_file_path and hasattr(self, "open_documents"):
            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
            if open_k and open_k in self.open_documents:
                if isinstance(orig_jp_map, dict):
                    self.open_documents[open_k]["original_jp_by_uid"] = dict(orig_jp_map)
                if hasattr(self, "_modified_box_uids"):
                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
        self.undo_journal.record(
            BoxStructuralDelta(
                op_type="delete",
                box_index=targets[0],
                snapshots=deleted_snapshots,
                indices=list(targets),
                file_path=str(self.current_file_path or ""),
                jp_keys=deleted_jp_keys,
            ),
            label="Cut Box(es)"
        )
        self._selected_boxes.clear()
        self._resync_box_indices_from_uids()
        if self.current_box_idx >= len(self.current_doc.boxes):
            self.current_box_idx = max(0, len(self.current_doc.boxes) - 1)
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()
        self.show_toast(f"✂📦 Cut {len(targets)} box(es)")

    @staticmethod
    def _clone_box_snapshot(snap: BoxSnapshot) -> BoxSnapshot:
        """Return an independent deep copy of a BoxSnapshot preserving all 6 fields."""
        return BoxSnapshot(
            speaker=snap.speaker,
            voice_cue=snap.voice_cue,
            kind=snap.kind,
            seg_texts=list(snap.seg_texts),
            raw_breaks=list(snap.raw_breaks) if snap.raw_breaks is not None else None,
            extra_args=[list(ea) for ea in snap.extra_args] if snap.extra_args is not None else None,
        )

    def _show_box_paste_mode_dialog(
        self,
        block_count: int,
        sp_desc: str,
        selected_targets: List[int],
        total_boxes: int,
        is_box0: bool = False,
    ) -> Optional[str]:
        """Modal 3-way Paste Box chooser: Insert after Box #N (or before #1 on Box 0), Replace selected, or Cancel."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("Paste Box(es)")
        dlg.transient(self)
        dlg.resizable(False, False)
        dlg.configure(bg=t["bg_panel"])

        choice: List[Optional[str]] = [None]

        def _choose(val: Optional[str]) -> None:
            choice[0] = val
            safe_grab_release(dlg)
            if dlg.winfo_exists():
                dlg.destroy()

        frame = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=14)
        frame.pack(fill="both", expand=True)

        tk.Label(
            frame,
            text=f"Paste {block_count} Box(es) from Clipboard",
            font=("Segoe UI", 11, "bold"),
            fg=t["misora_pink"],
            bg=t["bg_panel"],
        ).pack(anchor="w", pady=(0, 6))

        if is_box0 or total_boxes == 0:
            ins_desc = "before Box #1" if total_boxes > 0 else "at beginning"
        else:
            ins_desc = f"after Box #{self.current_box_idx + 1}"

        sel_count = len(selected_targets)
        has_box0_sel = any(i < 0 for i in selected_targets)
        locked_targets = [i for i in selected_targets if 0 <= i < total_boxes and self.is_box_locked(i)]
        can_replace = (
            total_boxes > 0
            and sel_count > 0
            and not has_box0_sel
            and sel_count == block_count
            and not locked_targets
        )

        notes = [f"Speakers: {sp_desc}"]
        if sel_count == 0:
            notes.append("Select target box(es) first to Replace")
        elif has_box0_sel:
            notes.append("Box 0 (metadata) cannot be replaced.")
        elif sel_count != block_count:
            notes.append(f"Selected {sel_count} boxes, but clipboard contains {block_count} boxes.")
        elif locked_targets:
            locked_str = ", ".join(f"#{i + 1}" for i in locked_targets)
            notes.append(f"Locked target(s) {locked_str} block Replace.")
        else:
            sel_str = ", ".join(f"#{i + 1}" for i in selected_targets[:5])
            if sel_count > 5:
                sel_str += f", ... (+{sel_count - 5})"
            notes.append(f"Replace targets: {sel_str}")

        tk.Label(
            frame,
            text="\n".join(notes),
            font=("Segoe UI", 9),
            fg=t["fg_text"],
            bg=t["bg_panel"],
            justify="left",
        ).pack(anchor="w", pady=(0, 12))

        ico_ins = self.get_icon("BoxInsert", (20, 20), dpi_aware=True)
        ico_rep = self.get_icon("BoxReplace", (20, 20), dpi_aware=True)
        setattr(dlg, "_paste_mode_icons", (ico_ins, ico_rep))

        btn_ins_kw: Dict[str, Any] = {}
        if ico_ins is not None:
            btn_ins_kw["image"] = ico_ins
            btn_ins_kw["compound"] = "left"

        btn_ins = tk.Button(
            frame,
            text=f"Insert {ins_desc}",
            font=("Segoe UI", 9, "bold"),
            bg=t["highlight_bg"],
            fg=best_contrast_fg(t["highlight_bg"]),
            relief="raised",
            bd=1,
            padx=10,
            pady=5,
            cursor="hand2",
            command=lambda: _choose("insert"),
            **btn_ins_kw,
        )
        btn_ins.pack(fill="x", pady=2)

        rep_label = (
            f"Replace {sel_count} Selected Box(es)"
            if sel_count > 0
            else "Replace (Select target box(es) first to Replace)"
        )
        btn_rep_kw: Dict[str, Any] = {}
        if ico_rep is not None:
            btn_rep_kw["image"] = ico_rep
            btn_rep_kw["compound"] = "left"

        btn_rep = tk.Button(
            frame,
            text=rep_label,
            font=("Segoe UI", 9),
            bg=t["bg_editor"],
            fg=t["fg_text"] if can_replace else t["fg_muted"],
            relief="raised",
            bd=1,
            padx=10,
            pady=5,
            cursor="hand2" if can_replace else "arrow",
            state="normal" if can_replace else "disabled",
            command=lambda: _choose("replace"),
            **btn_rep_kw,
        )
        btn_rep.pack(fill="x", pady=2)

        btn_cancel = tk.Button(
            frame,
            text="Cancel",
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
            relief="groove",
            bd=1,
            padx=10,
            pady=5,
            cursor="hand2",
            command=lambda: _choose(None),
        )
        btn_cancel.pack(fill="x", pady=(6, 0))

        dlg.bind("<Escape>", lambda e: _choose(None))
        dlg.protocol("WM_DELETE_WINDOW", lambda: _choose(None))
        dlg.update_idletasks()
        try:
            px = self.winfo_rootx() + max(0, (self.winfo_width() - dlg.winfo_width()) // 2)
            py = self.winfo_rooty() + max(0, (self.winfo_height() - dlg.winfo_height()) // 2)
            dlg.geometry(f"+{px}+{py}")
        except Exception:
            pass
        try:
            dlg.grab_set()
            dlg.focus_set()
            self.wait_window(dlg)
        except Exception:
            pass
        return choice[0]

    def on_box_paste(self, confirm: bool = True, mode: Optional[str] = None) -> None:
        """Paste box(es) from clipboard: Insert after cursor (or before Box #1 on Box 0) or Replace _selected_boxes (U-01)."""
        if not self.current_doc:
            self.show_toast("No story document loaded")
            return
        self._flush_quick_edit_session()

        clip_text = self.safe_clipboard_get()
        if getattr(self, "_box_clipboard_text", None) != clip_text:
            self._box_clipboard = None
            self._box_clipboard_text = None
            self._box_clipboard_jp_keys = None

        snaps_to_apply: List[BoxSnapshot] = []
        clip_jp_keys: List[Optional[str]] = []
        if getattr(self, "_box_clipboard", None):
            snaps_to_apply = [self._clone_box_snapshot(snap) for snap in self._box_clipboard]
            raw_clip_jp = getattr(self, "_box_clipboard_jp_keys", None)
            if isinstance(raw_clip_jp, list) and len(raw_clip_jp) == len(snaps_to_apply):
                clip_jp_keys = list(raw_clip_jp)
            else:
                clip_jp_keys = [None] * len(snaps_to_apply)
        elif clip_text.strip():
            try:
                result = parse(clip_text)
            except Exception as exc:
                self.show_toast(f"Invalid clipboard script: {exc}")
                self.set_status(f"Paste aborted: {exc}", is_error=True)
                return
            parsed_blocks = result.blocks
            if parsed_blocks:
                snaps_to_apply = [
                    BoxSnapshot(
                        speaker="" if b.is_narration else b.speaker,
                        voice_cue="",
                        kind="tag" if (b.is_narration or not b.speaker) else "print",
                        seg_texts=[b.text],
                    )
                    for b in parsed_blocks
                ]
                clip_jp_keys = [None] * len(snaps_to_apply)

        if not snaps_to_apply:
            self.show_toast("Box clipboard is empty")
            return

        block_count = len(snaps_to_apply)
        first_speakers = [(s.speaker if s.speaker else "(Narration)") for s in snaps_to_apply[:3]]
        sp_desc = ", ".join(first_speakers)
        if block_count > 3:
            sp_desc += f", ... (+{block_count - 3} more)"

        total_boxes = len(self.current_doc.boxes)
        selected_targets = sorted(getattr(self, "_selected_boxes", set()))
        is_box0 = bool(getattr(self, "is_box0_active", False))

        if mode is None:
            if confirm:
                chosen = self._show_box_paste_mode_dialog(
                    block_count=block_count,
                    sp_desc=sp_desc,
                    selected_targets=selected_targets,
                    total_boxes=total_boxes,
                    is_box0=is_box0,
                )
                if not chosen:
                    return
                mode = chosen
            else:
                mode = "insert"

        if mode == "insert":
            self._sync_modified_uids_from_indices()
            if is_box0 or not self.current_doc.boxes:
                ins_idx = 0
            else:
                ins_idx = self.current_box_idx + 1
            if not hasattr(self, "_original_jp_by_uid") or self._original_jp_by_uid is None:
                self._original_jp_by_uid = {}
            if not hasattr(self, "_modified_box_uids"):
                self._modified_box_uids = set()
            inserted_jp_keys: List[Optional[str]] = []
            self.undo_journal.begin_batch(f"Paste {block_count} Box(es)")
            try:
                for offset, snap in enumerate(snaps_to_apply):
                    target_idx = ins_idx + offset
                    inserted_box = self.current_doc.insert_box(target_idx, snap)
                    new_uid = _get_box_uid(inserted_box)
                    jp_val = clip_jp_keys[offset] if offset < len(clip_jp_keys) else None
                    inserted_jp_keys.append(jp_val)
                    if new_uid is not None:
                        self._modified_box_uids.add(new_uid)
                        if jp_val:
                            self._original_jp_by_uid[new_uid] = jp_val
                            if hasattr(self, "sync_manager") and self.sync_manager is not None:
                                self.sync_manager.register_jp_key(new_uid, jp_val)
                    self._modified_boxes.add(target_idx)

                self.undo_journal.record(
                    BoxStructuralDelta(
                        op_type="insert",
                        box_index=ins_idx,
                        snapshots=snaps_to_apply,
                        file_path=str(self.current_file_path or ""),
                        jp_keys=inserted_jp_keys,
                    )
                )
            finally:
                self.undo_journal.end_batch()

            if self.current_file_path and hasattr(self, "open_documents"):
                open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
                if open_k and open_k in self.open_documents:
                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
            self.is_box0_active = False
            self.current_box_idx = ins_idx + len(snaps_to_apply) - 1
            self._resync_box_indices_from_uids()
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()
            self.show_toast(f"📥📦 Inserted {len(snaps_to_apply)} box(es)")
            return

        if mode != "replace":
            return

        # Strict Replace Mode Contract (U-01):
        if not selected_targets:
            self.show_toast("No boxes selected to replace.")
            self.set_status("Paste Replace aborted: no boxes selected.", is_error=True)
            return

        if any(i < 0 or i >= total_boxes for i in selected_targets):
            self.show_toast("Box 0 (metadata) cannot be replaced.")
            self.set_status("Paste Replace aborted: Box 0 (metadata) cannot be replaced.", is_error=True)
            return

        if len(selected_targets) != block_count:
            msg = f"Selected {len(selected_targets)} boxes, but clipboard contains {block_count} boxes."
            self.show_toast(msg)
            self.set_status(f"Paste Replace aborted: {msg}", is_error=True)
            return

        locked_list = [i for i in selected_targets if self.is_box_locked(i)]
        if locked_list:
            locked_str = ", ".join(f"#{i + 1}" for i in locked_list)
            msg = f"Box(es) {locked_str} are locked. No boxes replaced."
            self.show_toast(f"🔒 {msg}")
            self.set_status(f"Paste Replace aborted: {msg}", is_error=True)
            return

        # Stage & validate all replacement targets BEFORE mutating any record
        staged_ops: List[Tuple[int, BoxSnapshot]] = []
        doc_rec_uids = {r.uid for r in self.current_doc.records}

        for t_idx, snap in zip(selected_targets, snaps_to_apply):
            if not isinstance(snap, BoxSnapshot) or snap.kind not in ("print", "tag") or not snap.seg_texts:
                self.set_status("Paste Replace aborted: invalid BoxSnapshot.", is_error=True)
                self.show_toast("Paste Replace aborted: invalid snapshot")
                return
            t_box = self.current_doc.boxes[t_idx]
            if any(seg.record.uid not in doc_rec_uids for seg in t_box.segs):
                self.set_status("Paste Replace aborted: unowned record in target box.", is_error=True)
                return
            staged_ops.append((t_idx, self._clone_box_snapshot(snap)))

        # Transactional rollback checkpoint in case replace_box raises mid-batch
        self._sync_modified_uids_from_indices()
        backup_records = copy.deepcopy(self.current_doc.records)
        backup_removed = set(self.current_doc.removed_records)
        backup_mod_uids = set(getattr(self, "_modified_box_uids", set()))
        backup_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))
        file_str = str(self.current_file_path or "")
        recorded_deltas: List[BoxSnapshotReplaceDelta] = []
        replaced_old_uids: List[int] = []
        pending_jp_regs: List[Tuple[int, str]] = []

        try:
            for t_idx, new_snap in staged_ops:
                old_uid = self.current_doc.boxes[t_idx].uid
                old_snap = self.current_doc.replace_box(t_idx, new_snap)
                new_uid = self.current_doc.boxes[t_idx].uid
                if old_uid is not None:
                    replaced_old_uids.append(old_uid)
                if old_uid in self._original_jp_by_uid:
                    jp_val = self._original_jp_by_uid.pop(old_uid)
                    self._original_jp_by_uid[new_uid] = jp_val
                    if new_uid is not None and jp_val:
                        pending_jp_regs.append((new_uid, jp_val))
                if not hasattr(self, "_modified_box_uids"):
                    self._modified_box_uids = set()
                self._modified_box_uids.discard(old_uid)
                if new_uid is not None:
                    self._modified_box_uids.add(new_uid)
                recorded_deltas.append(
                    BoxSnapshotReplaceDelta(
                        box_index=t_idx,
                        old_snapshot=old_snap,
                        new_snapshot=self._clone_box_snapshot(new_snap),
                        file_path=file_str,
                        box_uid=None,
                        source="box_replace",
                    )
                )
        except Exception as exc:
            self.current_doc.records = backup_records
            self.current_doc.removed_records = backup_removed
            self.current_doc._rebuild_boxes()
            self._modified_box_uids = backup_mod_uids
            self._original_jp_by_uid = backup_jp_by_uid
            self._resync_box_indices_from_uids()
            self.logger.exception("Box Replace paste failed; rolled back document:", exc)
            self.set_status(f"Replace paste failed (rolled back): {exc}", is_error=True)
            self.show_toast("Replace paste failed; document unchanged")
            return

        if hasattr(self, "sync_manager") and self.sync_manager is not None:
            if replaced_old_uids and hasattr(self.sync_manager, "unregister_jp_keys"):
                self.sync_manager.unregister_jp_keys(replaced_old_uids)
            for n_uid, jp_val in pending_jp_regs:
                self.sync_manager.register_jp_key(n_uid, jp_val)

        if self.current_file_path and hasattr(self, "open_documents"):
            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
            if open_k and open_k in self.open_documents:
                self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)

        self.undo_journal.begin_batch(f"Replace {len(recorded_deltas)} Box(es)")
        try:
            for delta in recorded_deltas:
                self.undo_journal.record(delta)
        finally:
            self.undo_journal.end_batch()

        self.is_box0_active = False
        self.current_box_idx = staged_ops[-1][0]
        self._resync_box_indices_from_uids()
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()

        msg = f"Replaced {len(recorded_deltas)} box(es)"
        self.show_toast(f"🔄📦 {msg}")
        self.lbl_status.config(text=msg)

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

    def _set_as_active_card(self, old_idx: Optional[int], new_idx: int) -> None:
        """Update active box highlight in-place on only the old and new visible cards (U-04)."""
        box0 = getattr(self, "_as_box0_card", None)
        if box0 is not None and box0.winfo_exists() and self.current_doc and self.current_doc.has_metadata():
            if old_idx == -1 or new_idx == -1:
                self._bind_as_box0_card()
        vis_cards = getattr(self, "_as_visible_cards", {})
        if old_idx is not None and old_idx >= 0 and old_idx != new_idx:
            old_card = vis_cards.get(old_idx)
            if old_card is not None and old_card.winfo_exists() and old_card.bound_box_idx == old_idx:
                self._apply_as_card_visual_state(old_card, False)
        if new_idx >= 0:
            new_card = vis_cards.get(new_idx)
            if new_card is not None and new_card.winfo_exists() and new_card.bound_box_idx == new_idx:
                self._apply_as_card_visual_state(new_card, True)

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
            new_visible[b_idx] = card
            self.cont_canvas.coords(card.win_id, pad_x, int(round(s_top - self._as_scroll_y)))
            self.cont_canvas.itemconfigure(card.win_id, state="normal", width=card_w, height=s_h)

        for card in free_cards:
            card.bound_box_idx = None
            card.bound_box_uid = None
            if card.win_id is not None:
                self.cont_canvas.itemconfigure(card.win_id, state="hidden")

        self._as_visible_cards = new_visible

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

