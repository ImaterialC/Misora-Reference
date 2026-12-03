    def _refresh_mtl_drawer_box(self) -> None:
        """Sync MTL drawer box header, source preview, and cached scratchpads with active box."""
        if getattr(self, "_mtl_drawer_mode", "dialogue") == "all_script":
            if hasattr(self, "_refresh_mtl_all_script_view"):
                self._refresh_mtl_all_script_view()
            return
        if not hasattr(self, "lbl_mtl_box_info") or not self.lbl_mtl_box_info.winfo_exists():
            return
        active = self._get_mtl_drawer_active_box()
        if active is None:
            self._mtl_drawer_active_context = None
            if getattr(self, "is_box0_active", False) and self.current_doc:
                self.lbl_mtl_box_info.config(text=f"Box 0 / {len(self.current_doc.boxes)} (Metadata)")
                self.lbl_mtl_source_preview.config(text="Select a dialogue box to translate.")
            else:
                self.lbl_mtl_box_info.config(text="Box 0 / 0")
                self.lbl_mtl_source_preview.config(text="Open a story document to translate.")
            for card in self._mtl_drawer_cards.values():
                w = card["scratchpad"]
                if w.winfo_exists():
                    w.delete("1.0", tk.END)
                    w.edit_reset()
                if card["lbl_status"].winfo_exists():
                    card["lbl_status"].config(text="Ready")
            return

        b_idx, box = active
        total = len(self.current_doc.boxes)
        speaker = box.speaker or "(Narration)"
        self.lbl_mtl_box_info.config(text=f"Box {b_idx + 1} / {total} — {speaker}")
        preview = box.clean_text.replace("\n", " ")
        if len(preview) > 140:
            preview = preview[:137] + "..."
        self.lbl_mtl_source_preview.config(text=preview or "(Empty dialogue)")

        src_hash = _hash_mtl_source(box.clean_text)
        new_ctx = (str(self.current_file_path or ""), id(self.current_doc), _get_box_uid(box), src_hash)
        if new_ctx == getattr(self, "_mtl_drawer_active_context", None):
            return
        self._mtl_drawer_active_context = new_ctx

        for eng, card in self._mtl_drawer_cards.items():
            w = card["scratchpad"]
            lbl = card["lbl_status"]
            if not w.winfo_exists():
                continue
            cache_key = (eng, src_hash)
            w.delete("1.0", tk.END)
            if cache_key in self._mtl_drawer_cache:
                self._mtl_drawer_cache.move_to_end(cache_key)
                w.insert("1.0", self._mtl_drawer_cache[cache_key])
                if lbl.winfo_exists():
                    lbl.config(text="Cached")
            else:
                if lbl.winfo_exists():
                    lbl.config(text="Ready")
            w.edit_reset()

    def _mtl_drawer_cache_put(self, engine_name: str, src_hash: str, result: str) -> None:
        key = (engine_name, src_hash)
        self._mtl_drawer_cache[key] = result
        self._mtl_drawer_cache.move_to_end(key)
        while len(self._mtl_drawer_cache) > self._MTL_DRAWER_CACHE_MAX:
            self._mtl_drawer_cache.popitem(last=False)

    def _on_mtl_drawer_refresh_all(self) -> None:
        """Refresh all enabled engines for active box, using cache and confirming paid APIs."""
        active = self._get_mtl_drawer_active_box()
        if active is None:
            self.show_toast("Select a dialogue box to translate.")
            return
        _b_idx, box = active
        orig_text = box.clean_text
        if not orig_text.strip():
            self.show_toast("Current box has no text to translate.")
            return

        src_hash = _hash_mtl_source(orig_text)
        enabled = [e for e in self._MTL_DRAWER_ENGINE_ORDER if self._mtl_drawer_enabled_engines.get(e, False)]
        if not enabled:
            self.show_toast("No MTL engines enabled.")
            return

        paid_uncached = [
            e for e in enabled
            if e in self._MTL_DRAWER_PAID_ENGINES and (e, src_hash) not in self._mtl_drawer_cache
        ]
        allow_paid = True
        if paid_uncached:
            allow_paid = bool(
                messagebox.askyesno(
                    "Confirm Paid API Batch Call",
                    f"Refresh All will call paid API(s): {', '.join(paid_uncached)}.\n\nContinue?",
                    parent=self,
                )
            )

        for eng in enabled:
            if eng in self._MTL_DRAWER_PAID_ENGINES and (eng, src_hash) not in self._mtl_drawer_cache and not allow_paid:
                card = self._mtl_drawer_cards.get(eng)
                if card and card["lbl_status"].winfo_exists():
                    card["lbl_status"].config(text="Skipped (paid)")
                continue
            self._dispatch_mtl_drawer_engine(eng, bypass_cache=False)

    def _on_mtl_drawer_refresh_engine(self, engine_name: str) -> None:
        """Per-card Refresh: bypasses session cache for the specified engine."""
        self._dispatch_mtl_drawer_engine(engine_name, bypass_cache=True)

    def _dispatch_mtl_drawer_engine(self, engine_name: str, bypass_cache: bool = False) -> None:
        active = self._get_mtl_drawer_active_box()
        if active is None:
            self.show_toast("Select a dialogue box to translate.")
            return
        _b_idx, box = active
        orig_text = box.clean_text
        if not orig_text.strip():
            self.show_toast("Current box has no text to translate.")
            return

        src_hash = _hash_mtl_source(orig_text)
        card = self._mtl_drawer_cards.get(engine_name)

        if not bypass_cache and (engine_name, src_hash) in self._mtl_drawer_cache:
            self._mtl_drawer_cache.move_to_end((engine_name, src_hash))
            cached_val = self._mtl_drawer_cache[(engine_name, src_hash)]
            if card:
                if card["scratchpad"].winfo_exists():
                    card["scratchpad"].delete("1.0", tk.END)
                    card["scratchpad"].insert("1.0", cached_val)
                    card["scratchpad"].edit_reset()
                if card["lbl_status"].winfo_exists():
                    card["lbl_status"].config(text="Cached")
            return

        if card and card["lbl_status"].winfo_exists():
            card["lbl_status"].config(text="Translating...")

        self._mtl_drawer_req_seq += 1
        req_seq = self._mtl_drawer_req_seq
        self._mtl_drawer_latest_seq[engine_name] = req_seq

        cfg = MTLConfig.from_dict(self.mtl_config.to_dict())
        cfg.active_engine = engine_name
        cfg.protect_tags = True

        req_meta = (
            str(self.current_file_path or ""),
            id(self.current_doc),
            _get_box_uid(box),
            src_hash,
            req_seq,
            engine_name,
        )

        self._mtl_single_pending += 1
        translate_async(
            orig_text,
            cfg,
            out_queue=self._mtl_drawer_queue,
            metadata=req_meta,
            xuat_cache=getattr(self, "xuat_entries", None),
        )
        if self._mtl_drawer_poll_id is None and self.winfo_exists():
            self._mtl_drawer_poll_id = self.after(50, self._poll_mtl_drawer_queue)

    def _poll_mtl_drawer_queue(self) -> None:
        """Poll MTL drawer worker results on the Tk main thread (BUG-27, Rule 15)."""
        self._mtl_drawer_poll_id = None
        if not self.winfo_exists() or getattr(self, "_destroyed", False):
            return

        try:
            while True:
                msg = self._mtl_drawer_queue.get_nowait()
                _meta = msg[1] if isinstance(msg, tuple) and len(msg) >= 2 and isinstance(msg[1], tuple) else None
                _msg_mode = _meta[6] if _meta is not None and len(_meta) >= 7 else "dialogue"
                is_batch = (_msg_mode == "all_script" and _meta is not None and len(_meta) >= 8)
                if is_batch:
                    _msg_bgen = _meta[7]
                    if _msg_bgen in self._mtl_batch_pending:
                        self._mtl_batch_pending[_msg_bgen] -= 1
                        if self._mtl_batch_pending[_msg_bgen] <= 0:
                            self._mtl_batch_pending.pop(_msg_bgen, None)
                else:
                    self._mtl_single_pending = max(0, self._mtl_single_pending - 1)
                if not isinstance(msg, tuple) or len(msg) < 3:
                    continue
                kind, req_meta, payload = msg[0], msg[1], msg[2]
                if not isinstance(req_meta, tuple) or len(req_meta) < 6:
                    continue
                file_p, doc_id, b_uid, src_hash, req_seq, eng = req_meta[:6]
                mode_tag = req_meta[6] if len(req_meta) >= 7 else "dialogue"

                # Stale identity guard: discard if document, path, openness, or batch generation changed (BUG-03 / BONUS-01)
                if not self.current_doc or id(self.current_doc) != doc_id:
                    continue
                if str(self.current_file_path or "") != file_p:
                    continue
                if file_p and getattr(self, "open_documents", None):
                    resolved_fp = Path(file_p).resolve()
                    if resolved_fp not in self.open_documents:
                        continue

                if mode_tag == "all_script":
                    batch_gen = req_meta[7] if len(req_meta) >= 8 else None
                    if batch_gen is not None and batch_gen != getattr(self, "_mtl_all_batch_gen", 0):
                        continue
                    target_box = None
                    for b in self.current_doc.boxes:
                        if _get_box_uid(b) == b_uid:
                            target_box = b
                            break
                    if target_box is None:
                        continue
                    if _hash_mtl_source(target_box.clean_text) != src_hash:
                        continue
                    if req_seq < self._mtl_all_req_seqs.get((b_uid, eng), 0):
                        continue

                    ctx_key = (file_p, doc_id, b_uid, eng)
                    if kind == "success":
                        self._mtl_drawer_cache_put(eng, src_hash, payload)
                        self._mtl_all_results[ctx_key] = payload
                        self._mtl_all_statuses[ctx_key] = "ready"
                        self._mtl_all_errors.pop(ctx_key, None)
                        if (
                            b_uid == getattr(self, "_mtl_all_selected_uid", None)
                            and hasattr(self, "var_mtl_all_engine")
                            and self.var_mtl_all_engine.get() == eng
                        ):
                            self._load_mtl_all_scratchpad(force_text=payload)
                    elif kind == "error":
                        self._mtl_all_statuses[ctx_key] = "error"
                        self._mtl_all_errors[ctx_key] = str(payload)
                    if getattr(self, "_mtl_drawer_mode", "dialogue") == "all_script":
                        self._refresh_mtl_all_script_view(preserve_scroll=True)
                    continue

                active = self._get_mtl_drawer_active_box()
                if active is None:
                    continue
                _b_idx, curr_box = active
                if _get_box_uid(curr_box) != b_uid:
                    continue
                if _hash_mtl_source(curr_box.clean_text) != src_hash:
                    continue
                if req_seq < self._mtl_drawer_latest_seq.get(eng, 0):
                    continue

                card = self._mtl_drawer_cards.get(eng)
                if kind == "success":
                    self._mtl_drawer_cache_put(eng, src_hash, payload)
                    if card:
                        if card["scratchpad"].winfo_exists():
                            card["scratchpad"].delete("1.0", tk.END)
                            card["scratchpad"].insert("1.0", payload)
                            card["scratchpad"].edit_reset()
                        if card["lbl_status"].winfo_exists():
                            card["lbl_status"].config(text="✓ Ready")
                elif kind == "error":
                    if card and card["lbl_status"].winfo_exists():
                        card["lbl_status"].config(text=f"Error: {str(payload)[:40]}")
        except queue.Empty:
            pass

        if (self._mtl_single_pending > 0 or any(self._mtl_batch_pending.values()) or not self._mtl_drawer_queue.empty()) and self.winfo_exists() and not getattr(self, "_destroyed", False):
            self._mtl_drawer_poll_id = self.after(50, self._poll_mtl_drawer_queue)

    def _on_mtl_drawer_apply_engine(self, engine_name: str) -> bool:
        """Apply a card's scratchpad text to the active box (enforces lock, preserves whitespace)."""
        self._flush_quick_edit_session(sync_from_widget=False)
        active = self._get_mtl_drawer_active_box()
        if active is None:
            self.show_toast("Select a dialogue box before applying translation.")
            return False
        b_idx, old_box = active

        if self.is_box_locked(b_idx):
            self.show_toast(f"🔒 Box {b_idx + 1} is locked against translation.")
            if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
                self.lbl_status.config(text=f"Box {b_idx + 1} is locked against translation.")
            return False

        card = self._mtl_drawer_cards.get(engine_name)
        if not card or not card["scratchpad"].winfo_exists():
            return False

        new_text = card["scratchpad"].get("1.0", "end-1c")
        old_sp = old_box.speaker
        old_tx = old_box.clean_text
        box_uid = _get_box_uid(old_box)
        old_segs = [s.text for s in old_box.segs]

        try:
            self.current_doc.inject_box(b_idx, old_sp, new_text)
        except Exception as exc:
            self.logger.exception(f"MTL drawer apply failed for box {b_idx}:", exc)
            self.set_status(f"Error applying translation to Box #{b_idx + 1}: {exc}", is_error=True)
            return False

        new_segs = [s.text for s in self.current_doc.boxes[b_idx].segs]
        self.undo_journal.record(
            BoxEditDelta(
                box_index=b_idx,
                old_speaker=old_sp,
                new_speaker=old_sp,
                old_text=old_tx,
                new_text=new_text,
                file_path=str(self.current_file_path) if self.current_file_path else "",
                box_uid=box_uid,
                source="mtl",
                old_seg_texts=old_segs,
                new_seg_texts=new_segs,
            )
        )
        self._modified_boxes.add(b_idx)
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()
        self.show_toast(f"✓ Applied {engine_name} translation to Box {b_idx + 1}")
        return True

    # -------------------------------------------------------------------------
    # Docked Right-Side MTL Drawer — All Script Mode Helpers (FEAT-13)
    # -------------------------------------------------------------------------
    @staticmethod
    def _is_mtl_empty_or_punct(text: str) -> bool:
        """Return True if text is empty or contains only whitespace/punctuation."""
        if not text or not text.strip():
            return True
        for ch in text:
            if ch.isalnum():
                return False
        return True

    def _mtl_all_ctx_key(self, box_uid: Any, engine_name: Optional[str] = None) -> Tuple[str, int, Any, str]:
        eng = engine_name or (self.var_mtl_all_engine.get() if hasattr(self, "var_mtl_all_engine") else "Google")
        return (str(self.current_file_path or ""), id(self.current_doc), box_uid, eng)

    def _find_box_index_by_uid(self, box_uid: Any) -> Optional[Tuple[int, Box]]:
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            return None
        for idx, b in enumerate(doc.boxes):
            if _get_box_uid(b) == box_uid:
                return idx, b
        return None

    def _flush_mtl_all_scratchpad(self) -> None:
        """Persist current scratchpad text into document-scoped in-memory map before switching/applying."""
        if not hasattr(self, "txt_mtl_all_scratchpad") or not self.txt_mtl_all_scratchpad.winfo_exists():
            return
        last_ctx = getattr(self, "_mtl_all_last_ctx", None)
        if last_ctx is None:
            return
        _fp, doc_id, b_uid, eng = last_ctx
        if not self.current_doc or id(self.current_doc) != doc_id or b_uid is None:
            return
        text = self.txt_mtl_all_scratchpad.get("1.0", "end-1c")
        if last_ctx in self._mtl_all_results or text != "":
            self._mtl_all_results[last_ctx] = text
            if self._mtl_all_statuses.get(last_ctx) not in ("locked", "translating"):
                if text != "":
                    self._mtl_all_statuses[last_ctx] = "ready"

    def _load_mtl_all_scratchpad(self, force_text: Optional[str] = None) -> None:
        """Load selected box's translation into the shared bottom scratchpad."""
        if not hasattr(self, "txt_mtl_all_scratchpad") or not self.txt_mtl_all_scratchpad.winfo_exists():
            return
        doc = getattr(self, "current_doc", None)
        b_uid = getattr(self, "_mtl_all_selected_uid", None)
        eng = self.var_mtl_all_engine.get() if hasattr(self, "var_mtl_all_engine") else "Google"

        if not doc or not doc.boxes or b_uid is None:
            self._mtl_all_last_ctx = None
            if hasattr(self, "lbl_mtl_all_scratch_hdr") and self.lbl_mtl_all_scratch_hdr.winfo_exists():
                self.lbl_mtl_all_scratch_hdr.config(text="Scratchpad (No box selected)")
            self.txt_mtl_all_scratchpad.delete("1.0", tk.END)
            self.txt_mtl_all_scratchpad.edit_reset()
            return

        found = self._find_box_index_by_uid(b_uid)
        if found is None:
            self._mtl_all_last_ctx = None
            self.txt_mtl_all_scratchpad.delete("1.0", tk.END)
            self.txt_mtl_all_scratchpad.edit_reset()
            return

        b_idx, box = found
        ctx = self._mtl_all_ctx_key(b_uid, eng)
        self._mtl_all_last_ctx = ctx
        if hasattr(self, "lbl_mtl_all_scratch_hdr") and self.lbl_mtl_all_scratch_hdr.winfo_exists():
            sp = box.speaker or "(Narration)"
            self.lbl_mtl_all_scratch_hdr.config(text=f"Scratchpad — Box #{b_idx + 1} ({sp}) [{eng}]")

        if force_text is not None:
            val = force_text
        elif ctx in self._mtl_all_results:
            val = self._mtl_all_results[ctx]
        else:
            src_hash = _hash_mtl_source(box.clean_text)
            val = self._mtl_drawer_cache.get((eng, src_hash), "")

        self.txt_mtl_all_scratchpad.delete("1.0", tk.END)
        if val:
            self.txt_mtl_all_scratchpad.insert("1.0", val)
        self.txt_mtl_all_scratchpad.edit_reset()

    def _cancel_mtl_all_batch(self) -> None:
        """Cooperatively cancel any in-flight All Script Translate All batch and shut down its executor.

        Note: Blocking urllib socket reads already in flight cannot always be forcefully killed
        mid-flight; pending queued items abort immediately, no new requests start, and any late
        in-flight reply is discarded by batch_gen/doc_id/req_seq guards on arrival.
        """
        old_gen = getattr(self, "_mtl_all_batch_gen", 0)
        self._mtl_all_batch_gen = old_gen + 1
        if hasattr(self, "_mtl_batch_pending"):
            self._mtl_batch_pending.pop(old_gen, None)
        cancel_ev = getattr(self, "_mtl_all_batch_cancel", None)
        if cancel_ev is not None:
            try:
                cancel_ev.set()
            except Exception:
                pass
        executor = getattr(self, "_mtl_all_executor", None)
        if executor is not None:
            try:
                executor.shutdown(wait=False, cancel_futures=True)
            except Exception:
                pass
            self._mtl_all_executor = None
        if (
            getattr(self, "_mtl_single_pending", 0) == 0
            and not any(getattr(self, "_mtl_batch_pending", {}).values())
            and getattr(self, "_mtl_drawer_queue", None) is not None
            and self._mtl_drawer_queue.empty()
            and getattr(self, "_mtl_drawer_poll_id", None) is not None
        ):
            try:
                self.after_cancel(self._mtl_drawer_poll_id)
            except tk.TclError:
                pass
            except Exception:
                pass
            self._mtl_drawer_poll_id = None

    def _on_mtl_all_engine_changed(self, _event=None) -> None:
        self._flush_mtl_all_scratchpad()
        self._cancel_mtl_all_batch()
        self._refresh_mtl_all_script_view()

    def _on_mtl_all_list_click(self, event: tk.Event) -> str:
        """Select clicked box block in txt_mtl_all_list and sync bottom scratchpad."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return "break"
        try:
            idx_str = self.txt_mtl_all_list.index(f"@{event.x},{event.y}")
            clicked_line = int(idx_str.split(".")[0])
        except Exception:
            return "break"

        target_uid = None
        for start_l, end_l, b_uid in getattr(self, "_mtl_all_block_ranges", []):
            if start_l <= clicked_line <= end_l:
                target_uid = b_uid
                break

        if target_uid is not None and target_uid != self._mtl_all_selected_uid:
            self._flush_mtl_all_scratchpad()
            self._mtl_all_selected_uid = target_uid
            self._refresh_mtl_all_script_view(preserve_scroll=True)
        return "break"

    def _refresh_mtl_all_script_view(self, preserve_scroll: bool = False) -> None:
        """Render all boxes as non-truncated multi-line blocks in txt_mtl_all_list."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return

        y_frac = 0.0
        if preserve_scroll:
            try:
                y_frac = self.txt_mtl_all_list.yview()[0]
            except Exception:
                y_frac = 0.0

        doc = getattr(self, "current_doc", None)
        eng = self.var_mtl_all_engine.get() if hasattr(self, "var_mtl_all_engine") else "Google"
        self._mtl_all_block_ranges = []

        self.txt_mtl_all_list.config(state="normal")
        try:
            self.txt_mtl_all_list.delete("1.0", tk.END)
            if not doc or not doc.boxes:
                msg = "Open a story document to translate." if not doc else "Story document has 0 dialogue boxes."
                self.txt_mtl_all_list.insert("1.0", msg, ("mtl_status_empty",))
                self._mtl_all_selected_uid = None
                self._load_mtl_all_scratchpad()
                return

            valid_uids = [_get_box_uid(b) for b in doc.boxes]
            if self._mtl_all_selected_uid not in valid_uids:
                active_idx = max(0, min(getattr(self, "current_box_idx", 0), len(doc.boxes) - 1))
                self._mtl_all_selected_uid = valid_uids[active_idx]

            status_meta = {
                "ready": ("✓", "mtl_status_ready"),
                "translating": ("⏳", "mtl_status_translating"),
                "error": ("⚠", "mtl_status_error"),
                "locked": ("🔒", "mtl_status_locked"),
                "empty": ("-", "mtl_status_empty"),
            }

            for idx, box in enumerate(doc.boxes):
                b_uid = valid_uids[idx]
                ctx = self._mtl_all_ctx_key(b_uid, eng)
                src_text = box.clean_text
                src_hash = _hash_mtl_source(src_text)

                if self.is_box_locked(idx):
                    st_key = "locked"
                elif ctx in self._mtl_all_statuses:
                    st_key = self._mtl_all_statuses[ctx]
                elif ctx in self._mtl_all_results or (eng, src_hash) in self._mtl_drawer_cache:
                    st_key = "ready"
                else:
                    st_key = "empty"

                icon, st_tag = status_meta.get(st_key, ("-", "mtl_status_empty"))
                start_line = int(self.txt_mtl_all_list.index("end-1c").split(".")[0])

                speaker = box.speaker or "(Narration)"
                self.txt_mtl_all_list.insert(tk.END, f"{icon} ", (st_tag,))
                hdr_tags = ("mtl_block_header", "mtl_block_selected") if b_uid == self._mtl_all_selected_uid else ("mtl_block_header",)
                self.txt_mtl_all_list.insert(tk.END, f"Box #{idx + 1} — {speaker}\n", hdr_tags)

                # Full multi-line JP source (no single-line truncation)
                self.txt_mtl_all_list.insert(tk.END, (src_text if src_text else "(Empty)") + "\n", ("mtl_block_src",))

                tr_val = self._mtl_all_results.get(ctx)
                if tr_val is None and st_key == "ready":
                    tr_val = self._mtl_drawer_cache.get((eng, src_hash))
                if tr_val:
                    self.txt_mtl_all_list.insert(tk.END, f"→ {tr_val}\n", ("mtl_block_tr",))
                elif st_key == "error":
                    err_msg = self._mtl_all_errors.get(ctx, "Translation failed")
                    self.txt_mtl_all_list.insert(tk.END, f"⚠ {err_msg}\n", ("mtl_status_error",))

                end_line = int(self.txt_mtl_all_list.index("end-1c").split(".")[0]) - 1
                self._mtl_all_block_ranges.append((start_line, max(start_line, end_line), b_uid))
                self.txt_mtl_all_list.insert(tk.END, "\n")

            if preserve_scroll:
                self.txt_mtl_all_list.yview_moveto(y_frac)
        finally:
            self.txt_mtl_all_list.config(state="disabled")

        self._load_mtl_all_scratchpad()

    def _dispatch_mtl_all_box(self, box_idx: int, box: Box, eng: str, bypass_cache: bool = False) -> bool:
        """Dispatch translate_async for a single box in All Script mode, returning True if worker started."""
        b_uid = _get_box_uid(box)
        ctx = self._mtl_all_ctx_key(b_uid, eng)
        orig_text = box.clean_text

        if self.is_box_locked(box_idx):
            self._mtl_all_statuses[ctx] = "locked"
            return False
        if self._is_mtl_empty_or_punct(orig_text):
            self._mtl_all_statuses[ctx] = "empty"
            return False

        src_hash = _hash_mtl_source(orig_text)
        if not bypass_cache and (eng, src_hash) in self._mtl_drawer_cache:
            self._mtl_drawer_cache.move_to_end((eng, src_hash))
            self._mtl_all_results[ctx] = self._mtl_drawer_cache[(eng, src_hash)]
            self._mtl_all_statuses[ctx] = "ready"
            return False

        self._mtl_all_statuses[ctx] = "translating"
        self._mtl_drawer_req_seq += 1
        req_seq = self._mtl_drawer_req_seq
        self._mtl_all_req_seqs[(b_uid, eng)] = req_seq

        cfg = MTLConfig.from_dict(self.mtl_config.to_dict())
        cfg.active_engine = eng
        cfg.protect_tags = True

        req_meta = (
            str(self.current_file_path or ""),
            id(self.current_doc),
            b_uid,
            src_hash,
            req_seq,
            eng,
            "all_script",
        )
        self._mtl_single_pending += 1
        translate_async(
            orig_text,
            cfg,
            out_queue=self._mtl_drawer_queue,
            metadata=req_meta,
            xuat_cache=getattr(self, "xuat_entries", None),
        )
        if self._mtl_drawer_poll_id is None and self.winfo_exists():
            self._mtl_drawer_poll_id = self.after(50, self._poll_mtl_drawer_queue)
        return True

    def _on_mtl_all_script_refresh_selected(self) -> None:
        """Refresh the currently selected box in All Script mode (bypasses session cache)."""
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document to translate.")
            return
        found = self._find_box_index_by_uid(getattr(self, "_mtl_all_selected_uid", None))
        if found is None:
            self.show_toast("Select a box in the list to refresh.")
            return
        b_idx, box = found
        if self.is_box_locked(b_idx):
            self.show_toast(f"🔒 Box {b_idx + 1} is locked against translation.")
            return
        eng = self.var_mtl_all_engine.get()
        self._dispatch_mtl_all_box(b_idx, box, eng, bypass_cache=True)
        self._refresh_mtl_all_script_view(preserve_scroll=True)

    def _on_mtl_all_script_apply_selected(self) -> bool:
        """Apply scratchpad text to the selected box by box.uid (enforces lock, preserves whitespace)."""
        self._flush_quick_edit_session(sync_from_widget=False)
        self._flush_mtl_all_scratchpad()
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document first.")
            return False
        found = self._find_box_index_by_uid(getattr(self, "_mtl_all_selected_uid", None))
        if found is None:
            self.show_toast("Select a box before applying translation.")
            return False
        b_idx, old_box = found
        if self.is_box_locked(b_idx):
            self.show_toast(f"🔒 Box {b_idx + 1} is locked against translation.")
            return False

        new_text = self.txt_mtl_all_scratchpad.get("1.0", "end-1c")
        old_sp = old_box.speaker
        old_tx = old_box.clean_text
        box_uid = _get_box_uid(old_box)
        old_segs = [s.text for s in old_box.segs]

        try:
            doc.inject_box(b_idx, old_sp, new_text)
        except Exception as exc:
            self.logger.exception(f"All Script Apply Selected failed for box {b_idx}:", exc)
            self.set_status(f"Error applying translation to Box #{b_idx + 1}: {exc}", is_error=True)
            return False

        new_segs = [s.text for s in doc.boxes[b_idx].segs]
        self.undo_journal.record(
            BoxEditDelta(
                box_index=b_idx,
                old_speaker=old_sp,
                new_speaker=old_sp,
                old_text=old_tx,
                new_text=new_text,
                file_path=str(self.current_file_path) if self.current_file_path else "",
                box_uid=box_uid,
                source="mtl",
                old_seg_texts=old_segs,
                new_seg_texts=new_segs,
            )
        )
        self._modified_boxes.add(b_idx)
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()
        self.show_toast(f"✓ Applied translation to Box {b_idx + 1}")
        return True

    def _on_mtl_all_script_translate_all(self) -> None:
        """Batch-translate all unlocked, non-empty boxes using bounded workers + finite pending backpressure (BUG-02)."""
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document to translate.")
            return
        eng = self.var_mtl_all_engine.get()

        if eng in self._MTL_DRAWER_PAID_ENGINES:
            uncached_count = 0
            for idx, box in enumerate(doc.boxes):
                if self.is_box_locked(idx) or self._is_mtl_empty_or_punct(box.clean_text):
                    continue
                if (eng, _hash_mtl_source(box.clean_text)) not in self._mtl_drawer_cache:
                    uncached_count += 1
            if uncached_count > 0:
                ok = messagebox.askyesno(
                    "Confirm Paid API Batch Call",
                    f"Translate All will call paid API '{eng}' for {uncached_count} uncached box(es).\n\nContinue?",
                    parent=self,
                )
                if not ok:
                    return

        self._cancel_mtl_all_batch()
        batch_cancel = threading.Event()
        self._mtl_all_batch_cancel = batch_cancel
        batch_gen = self._mtl_all_batch_gen

        file_p_str = str(self.current_file_path or "")
        doc_id = id(doc)
        xuat_cache = getattr(self, "xuat_entries", None)
        base_cfg = MTLConfig.from_dict(self.mtl_config.to_dict())
        base_cfg.active_engine = eng
        base_cfg.protect_tags = True

        tasks: List[Tuple[str, Tuple[Any, ...]]] = []
        for idx, box in enumerate(doc.boxes):
            b_uid = _get_box_uid(box)
            ctx = self._mtl_all_ctx_key(b_uid, eng)
            orig_text = box.clean_text
            if self.is_box_locked(idx):
                self._mtl_all_statuses[ctx] = "locked"
                continue
            if self._is_mtl_empty_or_punct(orig_text):
                self._mtl_all_statuses[ctx] = "empty"
                continue
            src_hash = _hash_mtl_source(orig_text)
            if (eng, src_hash) in self._mtl_drawer_cache:
                self._mtl_drawer_cache.move_to_end((eng, src_hash))
                self._mtl_all_results[ctx] = self._mtl_drawer_cache[(eng, src_hash)]
                self._mtl_all_statuses[ctx] = "ready"
                continue

            self._mtl_all_statuses[ctx] = "translating"
            self._mtl_drawer_req_seq += 1
            req_seq = self._mtl_drawer_req_seq
            self._mtl_all_req_seqs[(b_uid, eng)] = req_seq
            req_meta = (file_p_str, doc_id, b_uid, src_hash, req_seq, eng, "all_script", batch_gen)
            tasks.append((orig_text, req_meta))

        if tasks:
            self._mtl_batch_pending[batch_gen] = self._mtl_batch_pending.get(batch_gen, 0) + len(tasks)
            out_q = self._mtl_drawer_queue
            use_monkeypatched_async = translate_async is not _ORIG_TRANSLATE_ASYNC
            pending_sem = threading.Semaphore(8)  # Finite pending-work bound (never 100s of queued Futures)
            worker_local = threading.local()

            def _run_one(orig_text: str, req_meta: Tuple[Any, ...]) -> None:
                try:
                    if batch_cancel.is_set():
                        return
                    count = getattr(worker_local, "count", 0)
                    delay = float(getattr(base_cfg, "rate_limit_delay", 0.0) or 0.0)
                    if count > 0 and delay > 0.0:
                        if batch_cancel.wait(delay):
                            return
                    worker_local.count = count + 1
                    if use_monkeypatched_async:
                        t = translate_async(
                            orig_text,
                            base_cfg,
                            out_queue=out_q,
                            metadata=req_meta,
                            xuat_cache=xuat_cache,
                        )
                        if isinstance(t, threading.Thread) and t.is_alive():
                            t.join()
                    else:
                        try:
                            engine = MTLEngine(base_cfg)
                            res = engine.translate(orig_text, config=base_cfg, xuat_cache=xuat_cache)
                            if not batch_cancel.is_set():
                                out_q.put(("success", req_meta, res))
                        except Exception as exc:
                            if not batch_cancel.is_set():
                                out_q.put(("error", req_meta, str(exc)))
                finally:
                    pending_sem.release()

            class _DaemonMTLPool:
                """Lightweight daemon-thread worker pool replacing ThreadPoolExecutor (MAP-004)."""

