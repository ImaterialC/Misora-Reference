    def _sync_clean_view_to_current_box(self) -> None:
        """
        Synchronize Page View dialogue and header controls to current_box_idx
        without tearing down the entire Continuous View canvas.
        """
        if not self.current_doc or not self.current_doc.boxes:
            return
        total = len(self.current_doc.boxes)
        self.current_box_idx = max(0, min(self.current_box_idx, total - 1))
        box = self.current_doc.boxes[self.current_box_idx]

        if hasattr(self, "speaker_var"):
            self.speaker_var.set(box.speaker)
        self._speaker_ac_user_typed = False
        if hasattr(self, "lbl_box_counter"):
            self.lbl_box_counter.config(text=f"Box: {self.current_box_idx + 1} / {total}")
        if hasattr(self, "lbl_voice_cue"):
            self.lbl_voice_cue.config(text=f"Voice Cue: {box.voice_cue}" if box.voice_cue else "")
        if hasattr(self, "lbl_segs_badge"):
            self.lbl_segs_badge.config(text=f"{len(box.segs)} segs" if len(box.segs) > 1 else "")
        self._update_dialogue_select_box_ui()

        if hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists() and not self.var_continuous_view.get():
            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            if self.var_preview_compiled.get():
                self._insert_compiled_ngui_text(self.txt_dialogue, "1.0", box.clean_text)
                self.txt_dialogue.config(state="disabled")
            else:
                self.txt_dialogue.insert("1.0", box.clean_text)
                self._highlight_ngui_tags()
                self._highlight_dialogue_matches()
            self._auto_resize_dialogue_box()
        self._update_char_overflow_indicator()

        if hasattr(self, "btn_prev"):
            can_prev = (self.current_box_idx > 0) or (self.current_doc and self.current_doc.has_metadata())
            self.btn_prev.config(state="normal" if can_prev else "disabled")
        if hasattr(self, "btn_next"):
            self.btn_next.config(state="normal" if self.current_box_idx < total - 1 else "disabled")

        self._update_raw_view()

    def _sync_modified_uids_from_indices(self) -> None:
        """Lift valid _modified_boxes indices into _modified_box_uids before structural AST mutations."""
        if not hasattr(self, "_modified_box_uids"):
            self._modified_box_uids = set()
        if not self.current_doc or not getattr(self.current_doc, "boxes", None):
            return
        for idx in getattr(self, "_modified_boxes", set()):
            if 0 <= idx < len(self.current_doc.boxes):
                b_uid = _get_box_uid(self.current_doc.boxes[idx])
                if b_uid is not None:
                    self._modified_box_uids.add(b_uid)

    def on_box_new(self) -> None:
        """Create and insert a new dialogue box after current box."""
        if not self.current_doc:
            self.show_toast("No story document loaded")
            return
        self._flush_quick_edit_session()
        self._sync_modified_uids_from_indices()

        if getattr(self, "_is_speaker_pinned", False) and self._pinned_speaker_name is not None:
            cur_sp = self._pinned_speaker_name
        else:
            cur_sp = ""
        ins_idx = self.current_box_idx + 1 if self.current_doc.boxes else 0
        new_snap = BoxSnapshot(
            speaker=cur_sp,
            voice_cue="",
            kind="print" if cur_sp else "tag",
            seg_texts=[""],
        )
        inserted_box = self.current_doc.insert_box(ins_idx, new_snap)
        new_uid = _get_box_uid(inserted_box)
        if not hasattr(self, "_modified_box_uids"):
            self._modified_box_uids = set()
        if new_uid is not None:
            self._modified_box_uids.add(new_uid)
        if self.current_file_path and hasattr(self, "open_documents"):
            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
            if open_k and open_k in self.open_documents:
                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
        self.undo_journal.record(
            BoxStructuralDelta(
                op_type="insert",
                box_index=ins_idx,
                snapshots=[new_snap],
                file_path=str(self.current_file_path or ""),
                jp_keys=[None],
            ),
            label="New Box"
        )
        self.current_box_idx = ins_idx
        self._mark_document_dirty(self.current_file_path)
        self._modified_boxes.add(ins_idx)
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            self._render_continuous_view()
        self._sync_clean_view_to_current_box()
        self._dirty_state_changed()
        self.show_toast(f"➕ Created new Box #{ins_idx + 1}")

    def on_box_copy(self) -> None:
        """Copy selected box(es) or current box to box clipboard using CSIF format (Part C.1)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        self._commit_widget_edit()
        sel_set = set(getattr(self, "_selected_boxes", set()) or ())
        box0_active = bool(getattr(self, "is_box0_active", False))
        copy_meta_only = (not sel_set) and box0_active
        if sel_set:
            targets = sorted(sel_set)
        elif box0_active:
            targets = []
        else:
            targets = [self.current_box_idx]
        targets = [idx for idx in targets if 0 <= idx < len(self.current_doc.boxes)]
        if not targets:
            if (copy_meta_only or -1 in sel_set) and self.current_doc.has_metadata():
                meta_csif = serialize(self.current_doc, scope="metadata", include_metadata=True)
                if meta_csif:
                    if self.safe_clipboard_set(meta_csif) is False:
                        self.show_toast("Failed to copy Box 0 metadata to clipboard", is_error=True)
                        self.set_status("Failed to copy Box 0 metadata (OS clipboard busy).", is_error=True)
                        return
                    self._box_clipboard = []
                    self._box_clipboard_jp_keys = None
                    self._box_clipboard_text = meta_csif
                    self.show_toast("📋📦 Copied Box 0 metadata (CSIF)")
                    self.lbl_status.config(text="Copied Box 0 metadata in CSIF format to clipboard")
                    return
            self.show_toast("No dialogue boxes selected to copy")
            return

        include_meta = True if (-1 in sel_set) else "auto"

        csif_str = serialize(
            self.current_doc,
            scope="selection",
            box_indices=targets,
            include_metadata=include_meta
        )

        if self.safe_clipboard_set(csif_str) is False:
            self.show_toast("Failed to copy box(es) to clipboard", is_error=True)
            self.set_status("Failed to copy box(es) to clipboard (OS clipboard busy).", is_error=True)
            return

        self._box_clipboard = [BoxSnapshot.from_box(self.current_doc.boxes[idx]) for idx in targets]
        orig_jp_map = getattr(self, "_original_jp_by_uid", {}) or {}
        self._box_clipboard_jp_keys = [
            orig_jp_map.get(_get_box_uid(self.current_doc.boxes[idx]))
            for idx in targets
        ]
        self._box_clipboard_text = csif_str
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

