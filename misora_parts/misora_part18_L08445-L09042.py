# misora.py PART 18/46 | ORIG L8445-L9042/24390 | SHA:0c6620dfbde8
# SYMS: L8445:MisoraApp.open_file, L8732:MisoraApp._update_empty_state_visibility, L8757:MisoraApp._update_views, L8955:MisoraApp._update_raw_view, L8993:MisoraApp._sync_raw_edit_buttons, L9017:MisoraApp._exit_raw_edit_mode, L9027:MisoraApp.on_enter_raw_edit_mode

    def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:
        """Open and display a .unity3d bundle or plain-text script file."""
        file_path = Path(file_path).resolve()
        if not file_path.is_file():
            self.logger.error("File I/O", f"Cannot find file: {file_path}")
            messagebox.showerror("File Error", f"Cannot find file: {file_path}")
            return False

        staged = None
        ext = file_path.suffix.lower()

        # Cache-hit switches do not need a disk load, but still flush the old
        # editor context after staging/target resolution succeeds.
        cache_k = (
            self._find_open_doc_key(file_path)
            if hasattr(self, "_find_open_doc_key")
            else (file_path if file_path in self.open_documents else None)
        )
        if not reload_from_disk and cache_k is not None and cache_k in self.open_documents:
            entry = self.open_documents[cache_k]
            staged = {
                "kind": "cache",
                "entry": entry,
                "doc": entry.get("doc"),
                "env": entry.get("env"),
                "obj": entry.get("obj"),
                "is_bundle": entry.get("is_bundle", False),
                "dirty": entry.get("dirty", False),
                "plain_text": entry.get("plain_text", ""),
                "status": f"Switched to {file_path.name}",
            }
        elif ext in (".unity3d", ".asset"):
            try:
                doc, env, obj, asset_name = load_bundle_story(file_path)
                fp = self._extract_or_compute_bundle_fingerprint(doc, file_path)
                staged = {
                    "kind": "bundle",
                    "doc": doc,
                    "env": env,
                    "obj": obj,
                    "asset_name": asset_name,
                    "is_bundle": True,
                    "dirty": False,
                    "plain_text": "",
                    "status": (
                        f"Loaded Bundle: {file_path.name} ({asset_name}) | "
                        f"Size: {file_path.stat().st_size / 1024:.1f} KB | "
                        f"{len(doc.boxes)} dialogue boxes"
                    ),
                    "cache": {
                        "doc": doc,
                        "env": env,
                        "obj": obj,
                        "is_bundle": True,
                        "dirty": False,
                        "plain_text": "",
                        "boxes_count": len(doc.boxes),
                        "source_fingerprint": fp,
                    },
                }
            except Exception as e:
                self.logger.exception(f"Failed to open bundle '{file_path.name}':", e)
                messagebox.showerror("Bundle Load Error", f"Failed to open '{file_path.name}':\n{e}")
                return False
        else:
            try:
                decoded = read_text_file_strictly(file_path)
                content = decoded.text
                if content.startswith("#!priconne-story"):
                    doc = StoryDocument.from_v2_text(content)
                    staged = {
                        "kind": "v2",
                        "doc": doc,
                        "env": None,
                        "obj": None,
                        "is_bundle": False,
                        "dirty": False,
                        "plain_text": "",
                        "status": f"Loaded Script: {file_path.name} | {len(doc.boxes)} dialogue boxes",
                        "cache": {
                            "doc": doc,
                            "env": None,
                            "obj": None,
                            "is_bundle": False,
                            "dirty": False,
                            "plain_text": "",
                            "boxes_count": len(doc.boxes),
                            "encoding": decoded.encoding,
                            "has_bom": decoded.has_bom,
                            "newline": decoded.newline,
                        },
                    }
                else:
                    staged = {
                        "kind": "text",
                        "doc": None,
                        "env": None,
                        "obj": None,
                        "is_bundle": False,
                        "dirty": False,
                        "plain_text": content,
                        "status": f"Opened Text File: {file_path.name}",
                        "cache": {
                            "doc": None,
                            "env": None,
                            "obj": None,
                            "is_bundle": False,
                            "dirty": False,
                            "plain_text": content,
                            "boxes_count": 0,
                            "encoding": decoded.encoding,
                            "has_bom": decoded.has_bom,
                            "newline": decoded.newline,
                        },
                    }
            except Exception as e:
                self.logger.exception(f"Failed to read '{file_path.name}':", e)
                messagebox.showerror("File Load Error", f"Failed to read '{file_path.name}':\n{e}")
                return False

        # Flush the previous context only after the target is ready. Resolve
        # the actual editor widget explicitly; focus must not decide this switch.
        if not self._flush_active_widget():
            return False

        self._save_active_document_state()
        self._exit_raw_edit_mode(refresh=False)
        if hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()

        doc = staged["doc"]
        is_bundle = staged["is_bundle"]
        plain_text = staged["plain_text"]

        self.current_file_path = file_path
        if hasattr(self, "_reset_speaker_pin"):
            self._reset_speaker_pin(notify=False)
        if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
            self.undo_journal.set_active_file(str(file_path))
        self.current_doc = doc
        self.current_unity_env = staged["env"]
        self.current_text_obj = staged["obj"]
        self.is_bundle_file = is_bundle
        self._plain_text_content = plain_text
        self._as_highlighted_idx = None

        if staged["kind"] == "cache":
            entry = staged["entry"]
            self.is_dirty = bool(entry.get("dirty", False))
            self.current_box_idx = int(entry.get("current_box_idx", 0))
            self.is_box0_active = bool(entry.get("is_box0_active", False))
            raw_sel = entry.get("selected_boxes", set())
            if isinstance(raw_sel, (set, list, tuple)):
                doc_len = len(doc.boxes) if (doc is not None and getattr(doc, "boxes", None)) else 0
                has_meta = bool(doc is not None and callable(getattr(doc, "has_metadata", None)) and doc.has_metadata())
                self._selected_boxes = {
                    int(i) for i in raw_sel
                    if isinstance(i, int) and ((i == -1 and has_meta) or (0 <= i < doc_len))
                }
            else:
                self._selected_boxes = set()
            self._locked_box_uids = set(entry.get("locked_box_uids", set()))
            self._modified_box_uids = set(entry.get("modified_box_uids", set()))
            self._original_jp_by_uid = dict(entry.get("original_jp_by_uid", {}))
            meta_key = self._norm_meta_path_key(file_path)
            if meta_key and meta_key not in self._original_metadata_by_path:
                orig_m = entry.get("original_metadata")
                if isinstance(orig_m, dict):
                    self._original_metadata_by_path[meta_key] = dict(orig_m)
        else:
            self.current_box_idx = 0
            self.is_box0_active = False
            self._selected_boxes = set()
            self.is_dirty = staged["dirty"]
            self._locked_box_uids = set()
            self._modified_box_uids = set()
            self._original_jp_by_uid = (
                {_get_box_uid(b): b.clean_text for b in doc.boxes if _get_box_uid(b) is not None}
                if doc is not None and doc.boxes
                else {}
            )
            staged_cache = staged.get("cache")
            if staged_cache is not None:
                staged_cache["current_box_idx"] = 0
                staged_cache["is_box0_active"] = False
                staged_cache["selected_boxes"] = set()
                staged_cache["locked_box_uids"] = set()
                staged_cache["modified_box_uids"] = set()
                staged_cache["original_jp_by_uid"] = dict(self._original_jp_by_uid)
        if not self.is_box0_active and hasattr(self, "_clear_hidden_box0_widgets"):
            self._clear_hidden_box0_widgets()

        if staged["kind"] != "cache":
            # Dispose prior UnityPy environment and prune prior caches BEFORE registering new JP keys (MAP-028 / MAP-029)
            prior_k = (
                self._find_open_doc_key(file_path)
                if hasattr(self, "_find_open_doc_key")
                else (file_path if file_path in self.open_documents else None)
            )
            if reload_from_disk and prior_k is not None and prior_k in self.open_documents:
                prior_entry = self.open_documents.pop(prior_k)
                if isinstance(prior_entry, dict):
                    prior_doc = prior_entry.get("doc")
                    prior_jp_uids = (
                        list(prior_entry.get("original_jp_by_uid", {}).keys())
                        if isinstance(prior_entry.get("original_jp_by_uid"), dict)
                        else ()
                    )
                    if hasattr(self, "_prune_document_caches"):
                        self._prune_document_caches(prior_k, prior_doc, extra_uids=prior_jp_uids)
                    if prior_entry.get("env"):
                        dispose_unity_env(prior_entry["env"])
                    prior_entry.clear()

        if doc is not None and doc.boxes:
            self.current_box_idx = max(0, min(self.current_box_idx, len(doc.boxes) - 1))
            self._locked_boxes = {i for i, b in enumerate(doc.boxes) if _get_box_uid(b) in self._locked_box_uids}
            self._modified_boxes = {i for i, b in enumerate(doc.boxes) if _get_box_uid(b) in self._modified_box_uids}
            self._original_box_texts = {i: self._original_jp_by_uid.get(_get_box_uid(b), "") for i, b in enumerate(doc.boxes)}
            if staged["kind"] == "cache":
                # Never backfill missing UIDs from b.clean_text on cache-hit tab switch (MAP-029)
                if hasattr(self, "sync_manager") and self.sync_manager is not None:
                    for b in doc.boxes:
                        b_uid = _get_box_uid(b)
                        if b_uid is not None and b_uid in self._original_jp_by_uid:
                            jp_txt = self._original_jp_by_uid[b_uid]
                            if jp_txt:
                                self.sync_manager.register_jp_key(b_uid, jp_txt)
            else:
                for b in doc.boxes:
                    b_uid = _get_box_uid(b)
                    if b_uid is not None:
                        if b_uid not in self._original_jp_by_uid:
                            self._original_jp_by_uid[b_uid] = b.clean_text
                        if hasattr(self, "sync_manager") and self.sync_manager is not None:
                            self.sync_manager.register_jp_key(b_uid, self._original_jp_by_uid[b_uid])
        else:
            self.current_box_idx = 0
            self._locked_boxes = set()
            self._modified_boxes = set()
            self._original_box_texts = {}

        if hasattr(self, "recent_files"):
            if file_path in self.recent_files:
                self.recent_files.remove(file_path)
        else:
            self.recent_files = []
        self.recent_files.insert(0, file_path)
        self.recent_files = self.recent_files[:15]
        self.last_opened_dir = file_path.parent
        self.title(self._build_window_title())

        if staged["kind"] == "cache":
            entry = staged["entry"]
            self.is_dirty = bool(entry.get("dirty", False))
        else:
            self.open_documents[file_path] = staged["cache"]
            # Q-08: Record immutable original Box 0 metadata snapshot after cache pruning
            meta_key = self._norm_meta_path_key(file_path)
            if meta_key and isinstance(staged.get("cache"), dict):
                orig_m = (
                    dict(doc.get_metadata() or {})
                    if doc is not None and callable(getattr(doc, "get_metadata", None))
                    else {}
                )
                staged["cache"]["original_metadata"] = dict(orig_m)
                self._original_metadata_by_path[meta_key] = dict(orig_m)
            # Record a fresh saved-state checkpoint for newly loaded documents
            self._record_saved_checkpoint(file_path, staged.get("doc"), staged.get("plain_text", ""))

        if refresh_ui:
            self._update_views()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            self.lbl_status.config(text=staged["status"])

        if staged["kind"] == "bundle":
            self.logger.info(
                "File I/O",
                f"Opened bundle '{file_path}' (asset={staged['asset_name']}, boxes={len(doc.boxes)})",
            )
        elif staged["kind"] == "v2":
            self.logger.info("File I/O", f"Opened v2 script '{file_path}' (boxes={len(doc.boxes)})")
        elif staged["kind"] == "text":
            self.logger.info("File I/O", f"Opened plain text file '{file_path}' ({len(plain_text)} chars)")
        return True

    def _update_empty_state_visibility(self) -> None:
        """Show centered empty-state frame when 0 documents are open; pack only active view when >=1."""
        has_docs = bool(self.open_documents) or bool(self.current_doc) or bool(self.current_file_path)
        if not has_docs:
            if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() == "pack":
                self.gd_scroll_wrap.pack_forget()
            if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() == "pack":
                self.continuous_wrap.pack_forget()
            if hasattr(self, "empty_state_frame") and self.empty_state_frame.winfo_manager() != "pack":
                self.empty_state_frame.pack(fill="both", expand=True, padx=4, pady=(0, 4))
        else:
            if hasattr(self, "empty_state_frame") and self.empty_state_frame.winfo_manager() == "pack":
                self.empty_state_frame.pack_forget()
            is_cont = bool(getattr(self, "var_continuous_view", None) and self.var_continuous_view.get())
            if is_cont:
                if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() == "pack":
                    self.gd_scroll_wrap.pack_forget()
                if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() != "pack":
                    self.continuous_wrap.pack(fill="both", expand=True, padx=8, pady=(0, 6))
            else:
                if hasattr(self, "continuous_wrap") and self.continuous_wrap.winfo_manager() == "pack":
                    self.continuous_wrap.pack_forget()
                if hasattr(self, "gd_scroll_wrap") and self.gd_scroll_wrap.winfo_manager() != "pack":
                    self.gd_scroll_wrap.pack(fill="both", expand=True, padx=4, pady=(0, 4))

    def _update_views(self) -> None:
        """Update Game Display View (Page or Continuous, Raw or Compiled Preview) and Raw AST View."""
        self._update_empty_state_visibility()
        self._sync_preview_toggle_availability()
        self._update_dialogue_select_box_ui()
        self._update_select_all_boxes_ui()
        if hasattr(self, "_sync_raw_edit_buttons"):
            self._sync_raw_edit_buttons()
        compiled = self.var_preview_compiled.get()

        if not self.current_doc:
            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
                self.panel_box0_metadata.pack_forget()
            self._clear_hidden_box0_widgets()
            self._hide_dialogue_preview_and_restore_editor()
            self._clear_card_registry()  # S4: prune stale card refs on plain-text / empty state
            self.speaker_var.set("")
            self.lbl_box_counter.config(text="Box: 0 / 0")
            self.lbl_voice_cue.config(text="")

            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            if compiled:
                self._insert_compiled_ngui_text(self.txt_dialogue, "1.0", self._plain_text_content)
                self.txt_dialogue.config(state="disabled")
            else:
                self.txt_dialogue.insert("1.0", self._plain_text_content)
                self._highlight_ngui_tags()
                self._highlight_dialogue_matches()
            self._auto_resize_dialogue_box()

            self.txt_continuous.config(state="normal")
            self.txt_continuous.delete("1.0", tk.END)
            if compiled:
                self._insert_compiled_ngui_text(self.txt_continuous, "1.0", self._plain_text_content)
                self.txt_continuous.config(state="disabled")
            else:
                self.txt_continuous.insert("1.0", self._plain_text_content)
                self._highlight_ngui_tags()
                self._highlight_continuous_matches()

            try:
                self.txt_raw.config(state="normal")
                self.txt_raw.delete("1.0", tk.END)
                if self.current_file_path:
                    self.txt_raw.insert("1.0", f"(Plain text file: {self.current_file_path})")
            finally:
                self.txt_raw.config(state="disabled")
            self._refresh_mtl_drawer_box()
            if hasattr(self, "_refresh_quick_edit_pane"):
                self._refresh_quick_edit_pane()
            return

        if not self.current_doc.boxes:
            if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
                self.panel_box0_metadata.pack_forget()
            self._clear_hidden_box0_widgets()
            self._hide_dialogue_preview_and_restore_editor()
            self.speaker_var.set("")
            self.lbl_voice_cue.config(text="")
            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            self.txt_continuous.config(state="normal")
            self.txt_continuous.delete("1.0", tk.END)
            try:
                self.txt_raw.config(state="normal")
                self.txt_raw.delete("1.0", tk.END)
            finally:
                self.txt_raw.config(state="disabled")
            self.lbl_box_counter.config(text="Box: 0 / 0")
            self._auto_resize_dialogue_box()
            self._refresh_mtl_drawer_box()
            if hasattr(self, "_refresh_quick_edit_pane"):
                self._refresh_quick_edit_pane()
            return

        if self.is_box0_active:
            if not self.current_doc or not self.current_doc.has_metadata():
                self.is_box0_active = False
            else:
                total_boxes = len(self.current_doc.boxes)
                self.speaker_var.set("")
                if hasattr(self, "entry_speaker"):
                    self.entry_speaker.config(state="disabled")
                if hasattr(self, "btn_speaker_dropdown"):
                    self.btn_speaker_dropdown.config(state="disabled")
                self.lbl_box_counter.config(text=f"Box: 0 / {total_boxes} (Story Metadata)")
                self.lbl_voice_cue.config(text="")
                if hasattr(self, "btn_prev"):
                    self.btn_prev.config(state="disabled")
                if hasattr(self, "btn_next"):
                    self.btn_next.config(state="normal" if total_boxes > 0 else "disabled")

                if self.var_continuous_view.get():
                    self._render_continuous_view()
                    self._focus_continuous_box(-1, move_cursor=True)
                else:
                    if hasattr(self, "dialogue_preview_canvas") and self._is_widget_packed(self.dialogue_preview_canvas):
                        self.dialogue_preview_canvas.pack_forget()
                    if hasattr(self, "clean_editor_row") and self._is_widget_packed(self.clean_editor_row):
                        self.clean_editor_row.pack_forget()
                    if hasattr(self, "ruler_clean") and self._is_widget_packed(self.ruler_clean):
                        self.ruler_clean.pack_forget()
                    if hasattr(self, "panel_box0_metadata") and not self._is_widget_packed(self.panel_box0_metadata):
                        self.panel_box0_metadata.pack(fill="both", expand=True)

                    meta = self.current_doc.get_metadata()
                    self.var_box0_title.set(meta.get("title", ""))
                    self.var_box0_subtitle.set(meta.get("subtitle", ""))
                    self.txt_box0_summary.delete("1.0", tk.END)
                    self.txt_box0_summary.insert("1.0", meta.get("summary", ""))
                    self._update_box0_char_counter()
                    self.gd_canvas.yview_moveto(0.0)

                self._update_raw_view()
                self._update_char_overflow_indicator()
                if hasattr(self, "_refresh_quick_edit_pane"):
                    self._refresh_quick_edit_pane()
                if hasattr(self, "_translator_dialog") and self._translator_dialog and self._translator_dialog.winfo_exists():
                    self._translator_dialog.refresh_box()
                return

        if hasattr(self, "panel_box0_metadata") and self._is_widget_packed(self.panel_box0_metadata):
            self.panel_box0_metadata.pack_forget()
        self._clear_hidden_box0_widgets()
        if compiled and not self.var_continuous_view.get():
            if hasattr(self, "clean_editor_row") and self._is_widget_packed(self.clean_editor_row):
                self.clean_editor_row.pack_forget()
            if hasattr(self, "ruler_clean") and self._is_widget_packed(self.ruler_clean):
                self.ruler_clean.pack_forget()
            if hasattr(self, "dialogue_preview_canvas") and not self._is_widget_packed(self.dialogue_preview_canvas):
                self.dialogue_preview_canvas.pack(fill="both", expand=True)
        else:
            self._hide_dialogue_preview_and_restore_editor()

        total_boxes = len(self.current_doc.boxes)
        self.current_box_idx = max(0, min(self.current_box_idx, total_boxes - 1))
        box = self.current_doc.boxes[self.current_box_idx]

        if hasattr(self, "entry_speaker"):
            self.entry_speaker.config(state="normal")
        if hasattr(self, "btn_speaker_dropdown"):
            self.btn_speaker_dropdown.config(state="normal")
        self.speaker_var.set(box.speaker)
        self._speaker_ac_user_typed = False
        self.lbl_box_counter.config(text=f"Box: {self.current_box_idx + 1} / {total_boxes}")
        if hasattr(self, "lbl_voice_cue"):
            self.lbl_voice_cue.config(text=f"Voice Cue: {box.voice_cue}" if box.voice_cue else "")
        if hasattr(self, "lbl_segs_badge"):
            self.lbl_segs_badge.config(text=f"{len(box.segs)} segs" if len(box.segs) > 1 else "")

        if hasattr(self, "btn_lock_box") and self.btn_lock_box.winfo_exists():
            is_locked = self.current_box_idx in self._locked_boxes
            lock_bg = self.theme["accent_yellow"] if is_locked else self.theme["bg_panel"]
            lock_fg = best_contrast_fg(lock_bg, self.theme["fg_text"], "#ffffff")
            self.btn_lock_box.config(
                text="🔒" if is_locked else "🔓",
                bg=lock_bg,
                fg=lock_fg,
                bd=0,
                relief="flat",
                highlightthickness=0,
            )

        if hasattr(self, "btn_prev"):
            can_prev = (self.current_box_idx > 0) or (self.current_doc and self.current_doc.has_metadata())
            self.btn_prev.config(state="normal" if can_prev else "disabled")
        if hasattr(self, "btn_next"):
            self.btn_next.config(state="normal" if self.current_box_idx < total_boxes - 1 else "disabled")

        if self.var_continuous_view.get():
            self._render_continuous_view()
            self._focus_continuous_box(self.current_box_idx, move_cursor=True)
        elif compiled:
            self._render_dialogue_preview_frame(box.speaker, box.clean_text)
            self.gd_canvas.yview_moveto(0.0)
            self.gd_inner.update_idletasks()
            self._sync_gd_scroll_bounds()
        else:
            self.txt_dialogue.config(state="normal")
            self.txt_dialogue.delete("1.0", tk.END)
            self.txt_dialogue.insert("1.0", box.clean_text)
            self.txt_dialogue.edit_modified(False)
            self._highlight_ngui_tags()
            self._highlight_dialogue_matches()
            self._highlight_secret_whitespace(self.txt_dialogue)
            self._update_gutter_clean()
            self.gd_canvas.yview_moveto(0.0)
            self._auto_resize_dialogue_box()

        self._update_raw_view()
        self._update_char_overflow_indicator()
        self._refresh_mtl_drawer_box()
        if hasattr(self, "_refresh_quick_edit_pane"):
            self._refresh_quick_edit_pane()
        if hasattr(self, "_translator_dialog") and self._translator_dialog and self._translator_dialog.winfo_exists():
            self._translator_dialog.refresh_box()

    def _update_raw_view(self) -> None:
        """Render Raw AST View and highlight records associated with current_box_idx or Box 0."""
        if getattr(self, "_raw_edit_mode", False):
            return
        self.txt_raw.config(state="normal")
        try:
            self.txt_raw.delete("1.0", tk.END)
            if not self.current_doc:
                return

            active_rec_indices = set()
            if getattr(self, "is_box0_active", False) and self.current_doc:
                for idx, r in enumerate(self.current_doc.records):
                    if (r.cmd_id == 0 and len(r.args) > 0 and r.args[0]) or \
                       (r.cmd_id == 32 and len(r.args) > 0 and r.args[0]) or \
                       (r.cmd_id == 1 and len(r.args) > 0 and r.args[0]):
                        active_rec_indices.add(idx)
            elif self.current_doc and self.current_doc.boxes and 0 <= self.current_box_idx < len(self.current_doc.boxes):
                active_box = self.current_doc.boxes[self.current_box_idx]
                active_uids = {s.record.uid for s in active_box.segs}
                active_rec_indices = {i for i, r in enumerate(self.current_doc.records) if r.uid in active_uids}

            raw_lines = []
            first_active_line = None
            for i, r in enumerate(self.current_doc.records):
                args_str = "  ".join(f"'{a}'" for a in r.args)
                is_active = i in active_rec_indices
                if is_active and first_active_line is None:
                    first_active_line = i + 1
                marker = " >> " if is_active else "    "
                raw_lines.append(f"{marker}[{i:03d}] {r.cmd_name:<14} {args_str}")

            self.txt_raw.insert("1.0", "\n".join(raw_lines))
            if first_active_line is not None:
                self.txt_raw.see(f"{first_active_line}.0")
        finally:
            self.txt_raw.config(state="disabled")

    def _sync_raw_edit_buttons(self) -> None:
        """Sync visibility and enabled state of Raw Commands edit/apply/cancel buttons."""
        in_edit = bool(getattr(self, "_raw_edit_mode", False))
        has_doc = self.current_doc is not None
        if hasattr(self, "btn_edit_raw") and self.btn_edit_raw.winfo_exists():
            if in_edit:
                self.btn_edit_raw.pack_forget()
            else:
                self.btn_edit_raw.config(state="normal" if has_doc else "disabled")
                if not self.btn_edit_raw.winfo_manager():
                    self.btn_edit_raw.pack(side="right", padx=(4, 0))
        if hasattr(self, "btn_apply_raw") and self.btn_apply_raw.winfo_exists():
            if in_edit:
                if not self.btn_apply_raw.winfo_manager():
                    self.btn_apply_raw.pack(side="right", padx=(4, 0))
            else:
                self.btn_apply_raw.pack_forget()
        if hasattr(self, "btn_cancel_raw") and self.btn_cancel_raw.winfo_exists():
            if in_edit:
                if not self.btn_cancel_raw.winfo_manager():
                    self.btn_cancel_raw.pack(side="right", padx=(4, 0))
            else:
                self.btn_cancel_raw.pack_forget()

    def _exit_raw_edit_mode(self, refresh: bool = True) -> None:
        """Exit Raw Commands edit mode cleanly and restore read-only state (BUG-37)."""
        self._raw_edit_mode = False
        if hasattr(self, "txt_raw") and self.txt_raw.winfo_exists():
            self.txt_raw.config(state="disabled")
        if hasattr(self, "_sync_raw_edit_buttons"):
            self._sync_raw_edit_buttons()
        if refresh:
            self._update_raw_view()

    def on_enter_raw_edit_mode(self) -> None:
        """Enter whole-file lossless v2 editing mode in Raw Commands (FEAT-11)."""
        if not self.current_doc:
            self.show_toast("No story document loaded")
            return
        self._flush_active_widget()
        self._raw_edit_mode = True
        self.txt_raw.config(state="normal")
        self.txt_raw.delete("1.0", tk.END)
        self.txt_raw.insert("1.0", self.current_doc.to_v2_text())
        self._sync_raw_edit_buttons()
        if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
            self.lbl_status.config(
                text="Raw Commands Edit Mode (v2) — click Apply Raw to commit or Revert / Cancel to discard."
            )

