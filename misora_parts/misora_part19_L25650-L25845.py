# misora.py PART 19/19 | ORIG L25650-L25845/25845 | SHA:fa13ca30b83a
# SYMS: L25650:BatchTranslateDialog.destroy, L25665:BatchTranslateDialog._start_batch, L25749:BatchTranslateDialog._poll_worker_queue, L25822:def main

    def destroy(self) -> None:
        if getattr(self, "_poll_job", None):
            try:
                self.after_cancel(self._poll_job)
            except Exception:
                pass
            self._poll_job = None
        for attr in ("var_engine", "var_scope", "var_delay"):
            if hasattr(self, attr):
                setattr(self, attr, None)
        try:
            super().destroy()
        except tk.TclError:
            pass

    def _start_batch(self):
        doc = self.app.current_doc
        if not doc or not doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return

        jp_regex = re.compile(r"[\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FFF]")
        scope = self.var_scope.get()
        targets: List[int] = []
        skipped_locked = 0

        for i, box in enumerate(doc.boxes):
            if scope == "from_current" and i < self.app.current_box_idx:
                continue
            if self.app.is_box_locked(i):
                skipped_locked += 1
                continue
            if scope == "untranslated":
                if jp_regex.search(box.clean_text):
                    targets.append(i)
            else:
                targets.append(i)

        if not targets:
            msg = "No boxes matching selected criteria."
            if skipped_locked > 0:
                msg += f" ({skipped_locked} locked boxes were skipped)"
            self.lbl_status.config(text=msg)
            messagebox.showinfo("Batch Complete", msg)
            return

        self._cancelled = False
        self._is_running = True
        self._close_requested = False
        self.btn_start.config(state="disabled")
        self.progress.config(maximum=len(targets), value=0)

        # Drain any stale messages from queue
        while not self.worker_queue.empty():
            try:
                self.worker_queue.get_nowait()
            except queue.Empty:
                break

        cfg = MTLConfig.from_dict(self.app.mtl_config.to_dict())
        cfg.active_engine = self.var_engine.get()
        delay = float(self.var_delay.get())
        engine = MTLEngine(cfg)
        xuat_cache = getattr(self.app, "xuat_entries", None)

        # Snapshot target box data on UI thread (Rule 15)
        target_inputs = [
            (b_idx, doc.boxes[b_idx].speaker, doc.boxes[b_idx].clean_text)
            for b_idx in targets
        ]

        # Begin undo batch on UI thread before worker thread starts
        self.app.undo_journal.begin_batch(f"Batch Translate ({len(targets)} boxes)")
        self._batch_open = True

        def worker():
            translated_count = 0
            try:
                for step, (b_idx, spk, raw_text) in enumerate(target_inputs):
                    if self._cancelled:
                        break
                    raw_clean = raw_text.strip()
                    if not raw_clean:
                        continue
                    try:
                        res = engine.translate(raw_clean, config=cfg, xuat_cache=xuat_cache)
                        translated_count += 1
                        self.worker_queue.put(("progress", step + 1, b_idx, spk, raw_text, res))
                    except Exception as exc:
                        self.worker_queue.put(("error", step + 1, b_idx, str(exc)))

                    if delay > 0 and step < len(target_inputs) - 1:
                        time.sleep(delay)
            finally:
                self.worker_queue.put(("done", translated_count, skipped_locked))

        threading.Thread(target=worker, daemon=True).start()
        self._schedule_poll()

    def _poll_worker_queue(self):
        self._poll_job = None
        if not self.winfo_exists():
            return
        done_received = False
        final_count = 0
        final_skipped = 0
        try:
            while True:
                msg = self.worker_queue.get_nowait()
                kind = msg[0]
                if kind == "progress":
                    _, step, b_idx, spk, old_tx, new_tx = msg
                    if self.winfo_exists() and not self._close_requested:
                        self.progress.config(value=step)
                        self.lbl_status.config(text=f"Translating Box {b_idx + 1} ({step} / {self.progress['maximum']})...")
                    # Apply on main UI thread (Rule 15)
                    doc = self.app.current_doc
                    if doc and 0 <= b_idx < len(doc.boxes):
                        if not self.app.is_box_locked(b_idx):
                            # Mutate AST first (S07 / BUG-13)
                            self.app._flush_quick_edit_session(sync_from_widget=False)
                            doc.inject_box(b_idx, spk, new_tx)
                            self.app.undo_journal.record(
                                BoxEditDelta(
                                    box_index=b_idx,
                                    old_speaker=spk,
                                    new_speaker=spk,
                                    old_text=old_tx,
                                    new_text=new_tx,
                                    file_path=str(self.app.current_file_path or ""),
                                    box_uid=doc.boxes[b_idx].uid,
                                    source="mtl",
                                )
                            )
                            self.app._modified_boxes.add(b_idx)
                elif kind == "error":
                    _, step, b_idx, err_str = msg
                    self.app.logger.warning("MTL", f"Batch translate failed on box {b_idx}: {err_str}")
                elif kind == "done":
                    _, final_count, final_skipped = msg
                    done_received = True
                    break
        except queue.Empty:
            pass

        if done_received:
            self._is_running = False
            self._end_undo_batch()
            if self.app.current_file_path:
                self.app._mark_document_dirty(self.app.current_file_path)
            self.app._dirty_state_changed()
            self.app._update_views()

            if self._close_requested:
                safe_grab_release(self)
                if self.winfo_exists():
                    self.destroy()
                return

            if self.winfo_exists():
                self.btn_start.config(state="normal")
                stat_txt = f"Completed: {final_count} boxes translated."
                toast_txt = f"✓ Batch translated {final_count} boxes"
                if final_skipped > 0:
                    stat_txt += f" ({final_skipped} locked boxes preserved)"
                    toast_txt += f" ({final_skipped} locked boxes preserved)"
                self.lbl_status.config(text=stat_txt)
                self.app.show_toast(toast_txt)
        elif self._is_running or self._close_requested:
            self._schedule_poll()


def main():
    """
    Application entry point.

    Initializes MisoraApp with a fast, lightweight splash screen
    running as a Toplevel of the root application window to avoid
    multi-root Tkinter event loop conflicts and variable orphaning.
    """
    init_process_dpi_awareness()

    initial_file = None
    show_splash = True
    for arg in sys.argv[1:]:
        if arg in ("--no-splash", "-ns"):
            show_splash = False
        elif not arg.startswith("-") and initial_file is None:
            initial_file = arg

    app = MisoraApp(initial_file, show_splash=show_splash)
    app.mainloop()


if __name__ == "__main__":
    main()
