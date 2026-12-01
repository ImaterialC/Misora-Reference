# misora.py PART 10/19 | ORIG L12940-L14418/26021 | SHA:0024fa1c3c60
# SYMS: L12940:MisoraApp._on_continuous_copy, L12943:MisoraApp._on_continuous_paste_guard, L12946:MisoraApp._on_continuous_cut_guard, L12949:MisoraApp._on_continuous_key_release, L12952:MisoraApp._sync_continuous_box_from_widget, L12955:MisoraApp._highlight_dialogue_matches, L12989:MisoraApp._highlight_continuous_matches, L13000:MisoraApp._update_bottom_tab_styles, L13029:MisoraApp._switch_bottom_tab, L13051:MisoraApp._rebuild_quick_edit_widgets, L13122:MisoraApp._refresh_quick_edit_pane, L13184:MisoraApp._on_quick_edit_focus_out, L13201:MisoraApp._on_quick_edit_changed, L13297:MisoraApp._flush_quick_edit_session, L13365:MisoraApp._commit_speaker_edit, L13603:MisoraApp._on_speaker_edited, L13607:MisoraApp._refresh_continuous_box_header, L13622:MisoraApp._on_dialogue_key_up, L13632:MisoraApp._on_dialogue_key_down, L13642:MisoraApp._commit_widget_edit, L13750:MisoraApp._on_dialogue_edited, L13839:MisoraApp._update_box0_char_counter, L13849:MisoraApp._on_box0_metadata_edited, L13888:MisoraApp._navigate_pinned_speaker, L13926:MisoraApp.on_prev_box, L13951:MisoraApp.on_next_box, L13973:MisoraApp.is_box_locked, L13981:MisoraApp._on_toggle_card_lock, L13991:MisoraApp.on_toggle_lock_current_box, L14032:MisoraApp._resync_box_indices_from_uids, L14046:MisoraApp._get_dialogue_measure_font, L14068:MisoraApp._get_ruler_measure_font, L14095:MisoraApp._get_54d_reference_safe_w, L14101:MisoraApp._measure_dialogue_metrics, L14170:MisoraApp._update_char_overflow_indicator, L14197:MisoraApp._apply_overflow_highlights, L14230:MisoraApp._apply_gutter_overflow_tag, L14255:MisoraApp._draw_single_pixel_ruler, L14308:MisoraApp._redraw_pixel_rulers, L14337:MisoraApp.on_revert_box, L14341:MisoraApp.on_insert_playername, L14344:MisoraApp._build_xuat_batch_targets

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

    def _measure_dialogue_metrics(self, text: str) -> Dict[str, Any]:
        """Shared pixel-calibrated dialogue measurement helper (S17 / S02 / S09 U-07).

        Uses constant Nunito Bold ruler font for `safe_w` (54 digit-widths)
        and active editor font for rendered line widths, with O(1) fast-path
        for non-overflowing lines and O(log L) binary search when overflowing.
        """
        f = self._get_dialogue_measure_font()
        safe_w = self._get_54d_reference_safe_w()
        digit_w = safe_w / float(DIALOGUE_MAX_DIGITS)
        placeholder_sample = "PlayerName"

        raw_lines = text.split("\n") if text else [""]
        line_metrics: List[Dict[str, Any]] = []

        for line_no, raw_line in enumerate(raw_lines, start=1):
            units: List[Tuple[int, str]] = []
            pos = 0
            for m in NGUI_TOKEN_RE.finditer(raw_line):
                if m.start() > pos:
                    for j in range(pos, m.start()):
                        units.append((j, raw_line[j]))
                tok = m.group(0)
                ruby_m = RUBY_RE.fullmatch(tok)
                if ruby_m:
                    base_start = m.start(3)
                    base_end = m.end(3)
                    if base_start >= 0 and base_end >= base_start:
                        for j in range(base_start, base_end):
                            units.append((j, raw_line[j]))
                elif PLACEHOLDER_RE.fullmatch(tok):
                    units.append((m.start(), placeholder_sample))
                pos = m.end()
            if pos < len(raw_line):
                for j in range(pos, len(raw_line)):
                    units.append((j, raw_line[j]))

            full_rendered = "".join(piece for _, piece in units)
            pixel_width = int(f.measure(full_rendered)) if full_rendered else 0
            overflow_raw_start: Optional[int] = None

            if pixel_width > safe_w and units:
                lo, hi = 1, len(units)
                while lo < hi:
                    mid = (lo + hi) // 2
                    w_mid = int(f.measure("".join(piece for _, piece in units[:mid])))
                    if w_mid > safe_w:
                        hi = mid
                    else:
                        lo = mid + 1
                overflow_raw_start = units[lo - 1][0]

            line_metrics.append({
                "line_no": line_no,
                "pixel_width": pixel_width,
                "overflow_raw_start": overflow_raw_start,
                "raw_len": len(raw_line),
            })

        line_count = len(raw_lines)
        return {
            "safe_w": safe_w,
            "digit_w": digit_w,
            "line_count": line_count,
            "has_line_overflow": line_count >= 4,
            "has_width_overflow": any(l["overflow_raw_start"] is not None for l in line_metrics),
            "lines": line_metrics,
        }

    def _update_char_overflow_indicator(self, text: Optional[str] = None) -> None:
        """Update pixel-calibrated 54d x 3L indicator in dialogue header (U06, DEF-04)."""
        lbl = getattr(self, "lbl_char_overflow", None)
        if not lbl or not lbl.winfo_exists():
            return
        t = self.theme
        if getattr(self, "is_box0_active", False):
            lbl.config(text="Metadata (unmeasured)", fg=t["fg_muted"])
            return
        if text is None:
            if hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists():
                text = self.txt_dialogue.get("1.0", "end-1c")
            else:
                text = ""
        metrics = self._measure_dialogue_metrics(text)
        digit_w = max(1e-6, float(metrics["digit_w"]))
        max_px = max((l["pixel_width"] for l in metrics["lines"]), default=0)
        d_equiv = int(round(max_px / digit_w))
        line_count = metrics["line_count"]
        is_ov = bool(metrics["has_width_overflow"] or metrics["has_line_overflow"])
        ov_fg = "#c9184a" if self._is_light_theme() else "#ff5c7c"
        d_prefix = ">" if (metrics["has_width_overflow"] and d_equiv <= DIALOGUE_MAX_DIGITS) else ""
        lbl.config(
            text=f"{d_prefix}{d_equiv}/{DIALOGUE_MAX_DIGITS}d · {line_count}/{DIALOGUE_MAX_LINES}L",
            fg=ov_fg if is_ov else t["fg_muted"],
        )

    def _apply_overflow_highlights(self, widget: Optional[tk.Text]) -> None:
        """Apply inline horizontal (>54d) and full-line vertical (>= 4 lines) overflow highlights (Box 0 & Preview immune)."""
        if not widget or not widget.winfo_exists():
            return
        if widget is getattr(self, "txt_dialogue_preview", None):
            try:
                widget.tag_remove("line_overflow", "1.0", tk.END)
            except Exception:
                pass
            return
        if getattr(self, "is_box0_active", False) and widget in (
            getattr(self, "txt_dialogue", None),
            getattr(self, "txt_dialogue_preview", None),
        ):
            try:
                widget.tag_remove("line_overflow", "1.0", tk.END)
            except Exception:
                pass
            return
        try:
            widget.tag_remove("line_overflow", "1.0", tk.END)
            text = widget.get("1.0", "end-1c")
            metrics = self._measure_dialogue_metrics(text)
            for info in metrics["lines"]:
                ln = info["line_no"]
                ov_start = info["overflow_raw_start"]
                if ln >= 4:
                    widget.tag_add("line_overflow", f"{ln}.0", f"{ln}.end")
                elif ov_start is not None:
                    widget.tag_add("line_overflow", f"{ln}.{ov_start}", f"{ln}.end")
        except Exception:
            pass

    def _apply_gutter_overflow_tag(self, gutter_widget: Optional[tk.Text]) -> None:
        """Color vertical line-number gutter red from line 4+ (3 or more linebreaks)."""
        if not gutter_widget or not gutter_widget.winfo_exists():
            return
        if getattr(self, "is_box0_active", False) and gutter_widget == getattr(self, "gutter_clean", None):
            try:
                gutter_widget.tag_remove("gutter_overflow", "1.0", tk.END)
            except Exception:
                pass
            return
        try:
            ov_fg = "#ff5c7c" if not self._is_light_theme() else "#c9184a"
            d_sz = self.dialogue_font_size
            gutter_widget.tag_configure(
                "gutter_overflow",
                foreground=ov_fg,
                font=self._get_dialogue_font_tuple(d_sz, "bold"),
            )
            gutter_widget.tag_remove("gutter_overflow", "1.0", tk.END)
            total_lines = int(gutter_widget.index("end-1c").split(".")[0])
            if total_lines >= 4:
                gutter_widget.tag_add("gutter_overflow", "4.0", tk.END)
        except Exception:
            pass

    def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:
        """Render tick marks and constant 54 digit-width overflow zone on a Canvas ruler (U19)."""
        if not canvas or not canvas.winfo_exists():
            return
        t = self.theme
        light = self._is_light_theme()
        gutter_bg = "#e8e8e8" if light else "#2d2d30"
        gutter_fg = "#707070" if light else "#858585"
        red_zone_bg = "#ffd6dc" if light else "#4a1c24"
        red_fg = "#c9184a" if light else "#ff5c7c"
        marker_fg = t["misora_pink"]

        canvas.configure(bg=gutter_bg)
        canvas.delete("all")

        safe_w = self._get_54d_reference_safe_w()
        digit_w = safe_w / float(DIALOGUE_MAX_DIGITS)
        ch = max(20, int(canvas.winfo_height() or 20))
        cw = max(int(canvas.winfo_width() or 0), int(x0 + safe_w + 180))

        # Red overflow zone past 54 digit-widths
        ov_x = x0 + safe_w
        canvas.create_rectangle(ov_x, 0, cw, ch, fill=red_zone_bg, outline="")
        canvas.create_line(x0, ch - 1, cw, ch - 1, fill=gutter_fg)

        col = 0
        while True:
            tx = x0 + int(round(col * digit_w))
            if tx > cw - 8:
                break
            is_major = (col % 10 == 0) or (col == DIALOGUE_MAX_DIGITS)
            tick_h = 8 if is_major else 4
            tick_col = red_fg if col > DIALOGUE_MAX_DIGITS else (marker_fg if col == DIALOGUE_MAX_DIGITS else gutter_fg)
            canvas.create_line(tx, ch - tick_h - 1, tx, ch - 1, fill=tick_col, width=2 if col == DIALOGUE_MAX_DIGITS else 1)
            if is_major:
                if col == DIALOGUE_MAX_DIGITS:
                    canvas.create_text(
                        ov_x - 3, 2, text=f"{DIALOGUE_MAX_DIGITS}d", anchor="ne", fill=tick_col, font=("Segoe UI", 7, "bold")
                    )
                elif col != 50:
                    canvas.create_text(
                        tx + 2, 2, text=str(col), anchor="nw", fill=tick_col, font=("Segoe UI", 7, "normal")
                    )
            if col == 50:
                col = DIALOGUE_MAX_DIGITS
            elif col == DIALOGUE_MAX_DIGITS:
                col = 55
            else:
                col += 5

        canvas.create_line(ov_x, 0, ov_x, ch, fill=marker_fg, width=2)
        canvas.create_text(ov_x + 5, 2, text=f">{DIALOGUE_MAX_DIGITS}d", anchor="nw", fill=red_fg, font=("Segoe UI", 7, "bold"))

    def _redraw_pixel_rulers(self) -> None:
        """Redraw both Clean and All Script Canvas rulers aligned to editor text origins."""
        if hasattr(self, "ruler_clean") and self.ruler_clean.winfo_exists():
            x0_clean = (self.gutter_clean.winfo_reqwidth() + 2 if getattr(self, "show_line_numbers", True) and hasattr(self, "gutter_clean") else 0) + 11
            try:
                if self.txt_dialogue.winfo_ismapped() and self.ruler_clean.winfo_ismapped():
                    x0_clean = (self.txt_dialogue.winfo_rootx() - self.ruler_clean.winfo_rootx()) + int(self.txt_dialogue.cget("bd") or 1) + int(self.txt_dialogue.cget("padx") or 10)
            except Exception:
                pass
            self._draw_single_pixel_ruler(self.ruler_clean, max(0, x0_clean))

        if hasattr(self, "ruler_cont") and self.ruler_cont.winfo_exists():
            x0_cont = 33
            try:
                vis_cards = getattr(self, "_as_visible_cards", {})
                first_txt = next(
                    (c.txt_body for c in vis_cards.values() if c and c.winfo_exists() and c.txt_body.winfo_ismapped()),
                    None,
                )
                if first_txt is not None and self.ruler_cont.winfo_ismapped():
                    x0_cont = (
                        (first_txt.winfo_rootx() - self.ruler_cont.winfo_rootx())
                        + int(first_txt.cget("bd") or 1)
                        + int(first_txt.cget("padx") or 8)
                    )
            except Exception:
                pass
            self._draw_single_pixel_ruler(self.ruler_cont, max(0, x0_cont))

    def on_revert_box(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    def on_insert_playername(self) -> None:
        self.apply_ngui_wrapper("{playername}", "")

    def _build_xuat_batch_targets(
        self,
        doc: Any,
        boxes_or_indices: Iterable[Any],
        orig_jp_map: Dict[int, str],
    ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:
        """Resolve modified boxes/indices to deterministic BatchSyncTargets and caller metadata."""
        targets: List[BatchSyncTarget] = []
        meta: Dict[str, Any] = {
            "uid_to_indices": {},
            "index_to_uid": {},
            "token_to_indices": {},
            "token_to_uid": {},
            "ineligible_indices": set(),
            "ineligible_uids": set(),
            "ineligible_box_count": 0,
        }
        ineligible_tokens: Set[str] = set()
        boxes = getattr(doc, "boxes", None) if doc else None
        for seq, item in enumerate(boxes_or_indices):
            if isinstance(item, int):
                b_idx = item
                if not boxes or not (0 <= b_idx < len(boxes)):
                    meta["ineligible_indices"].add(b_idx)
                    ineligible_tokens.add(f"idx:{b_idx}")
                    continue
                box_obj = boxes[b_idx]
            else:
                box_obj = item
                if box_obj is None:
                    continue
                b_idx = getattr(box_obj, "index", -1)

            b_uid = _get_box_uid(box_obj)
            if b_idx >= 0:
                meta["index_to_uid"][b_idx] = b_uid
                if b_uid is not None:
                    meta["uid_to_indices"].setdefault(b_uid, set()).add(b_idx)

            orig_key = ""
            if b_uid is not None:
                # Prefer document's orig_jp_map before global sync_manager cache; no positional fallback
                orig_key = orig_jp_map.get(b_uid, "") or self.sync_manager.get_jp_key(b_uid, "")
            elif boxes and hasattr(self, "_original_box_texts") and 0 <= b_idx < len(boxes):
                orig_key = self._original_box_texts.get(b_idx, "")

            if not orig_key:
                if b_idx >= 0:
                    meta["ineligible_indices"].add(b_idx)
                if b_uid is not None:
                    meta["ineligible_uids"].add(b_uid)
                ineligible_tokens.add(f"uid:{b_uid}" if b_uid is not None else (f"idx:{b_idx}" if b_idx >= 0 else f"pos:{seq}"))
                continue

            token = f"uid:{b_uid}" if b_uid is not None else (f"idx:{b_idx}" if b_idx >= 0 else f"pos:{seq}")
            meta["token_to_uid"][token] = b_uid
            if b_idx >= 0:
                meta["token_to_indices"].setdefault(token, set()).add(b_idx)

            norm_exact = normalize_xuat_key(orig_key, strip_ngui=False)
            norm_stripped = normalize_xuat_key(orig_key, strip_ngui=True)
            targets.append(
                BatchSyncTarget(
                    target_token=token,
                    box_uid=b_uid,
                    jp_key=orig_key,
                    norm_key=norm_exact,
                    new_english=box_obj.clean_text,
                    box_index=b_idx,
                    norm_key_stripped=norm_stripped,
                )
            )
        meta["ineligible_box_count"] = len(ineligible_tokens)
        return targets, meta

