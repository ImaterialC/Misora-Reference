    def _get_xuat_index_roots(self) -> List[Path]:
        """Collect candidate roots for strict BepInEx\\Translation\\en\\Text XUAT indexing."""
        roots: List[Path] = []
        if getattr(self, "xuat_search_roots", None):
            roots.extend(self.xuat_search_roots)
        elif getattr(self, "project_folder", None):
            roots.append(self.project_folder)
        return resolve_xuat_text_roots(roots)

    def _refresh_xuat_index_async(
        self,
        on_ready: Optional[Callable[[Optional[XuatIndex], Optional[str]], None]] = None,
        show_progress: bool = True,
    ) -> int:
        """Start background XUAT dictionary indexing and report via unified progress controller (Rule 15 / U-13)."""
        if getattr(self, "_xuat_index_cancel", None) is not None:
            try:
                self._xuat_index_cancel.set()
            except Exception:
                pass
        strict_roots = self._get_xuat_index_roots()
        if not strict_roots:
            self.xuat_index = None
            self.xuat_entries = None
            self._xuat_index_cancel = None
            if on_ready is not None:
                try:
                    on_ready(None, None)
                except Exception:
                    pass
            return self._xuat_index_seq

        self._xuat_index_seq += 1
        seq = self._xuat_index_seq
        cancel_ev = threading.Event()
        self._xuat_index_cancel = cancel_ev
        if on_ready is not None:
            self._xuat_index_callbacks.append((seq, on_ready))

        mgr = getattr(self, "_progress_mgr", None) if show_progress else None
        if mgr is not None:
            mgr.start("reload_xuat", seq, "Reloading XUAT translations...", cancel_event=cancel_ev)

        # Capture pure-Python locals only (NEVER capture self/Tk widgets in worker closure!)
        out_q = self._xuat_index_queue
        progress_lock = mgr._progress_lock if mgr is not None else None
        latest_progress = mgr._latest_progress if mgr is not None else None

        def _on_idx_progress(cnt: int, fname: str) -> None:
            if cancel_ev.is_set() or progress_lock is None or latest_progress is None:
                return
            with progress_lock:
                latest_progress["reload_xuat"] = (seq, -1.0, f"Reloading XUAT ({cnt} files): {fname}")

        def _worker() -> None:
            try:
                idx = build_xuat_index(strict_roots, cancel_event=cancel_ev, progress_cb=_on_idx_progress)
                out_q.put(("xuat_index_ready", seq, idx))
            except Exception as exc:
                out_q.put(("xuat_index_error", seq, str(exc)))

        t = threading.Thread(target=_worker, daemon=True)
        t.start()
        self._xuat_index_thread = t
        if self._xuat_index_poll_id is None and self.winfo_exists():
            self._xuat_index_poll_id = self.after(50, self._poll_xuat_index_queue)
        return seq

    def _poll_xuat_index_queue(self) -> None:
        """Poll background XUAT index builds strictly while a build is in flight (BUG-27 / U-13)."""
        self._xuat_index_poll_id = None
        if not self.winfo_exists() or getattr(self, "_destroyed", False):
            return
        latest_applied = False
        latest_idx: Optional[XuatIndex] = None
        latest_err: Optional[str] = None
        mgr = getattr(self, "_progress_mgr", None)

        try:
            while True:
                kind, seq, payload = self._xuat_index_queue.get_nowait()
                if seq != self._xuat_index_seq:
                    continue
                if kind == "xuat_index_ready":
                    self.xuat_index = payload
                    self.xuat_entries = payload
                    latest_idx = payload
                    latest_applied = True
                    if mgr is not None:
                        n_indexed = len(getattr(payload, "files_indexed", ())) if payload is not None else 0
                        n_scanned = getattr(payload, "files_scanned", n_indexed) if payload is not None else 0
                        n_skipped = len(getattr(payload, "skipped_files", ())) if payload is not None else 0
                        n_entries = getattr(payload, "entries_read", getattr(payload, "entry_count", 0)) if payload is not None else 0
                        n_unique = getattr(payload, "unique_keys", 0) if payload is not None else 0
                        n_dup = getattr(payload, "duplicate_entries", 0) if payload is not None else 0
                        skip_part = f", Skipped: {n_skipped}" if n_skipped else ""
                        mgr.complete(
                            "reload_xuat",
                            seq,
                            (
                                f"XUAT index reloaded (Scanned: {n_scanned}, Indexed: {n_indexed}"
                                f"{skip_part} | Entries: {n_entries}, Unique: {n_unique}, Dup: {n_dup})."
                            ),
                        )
                elif kind == "xuat_index_error":
                    self.logger.warning("XUAT Index", f"Background XUAT index failed: {payload}")
                    latest_err = str(payload)
                    latest_applied = True
                    if mgr is not None:
                        mgr.fail("reload_xuat", seq, f"XUAT index reload failed: {payload}")
        except queue.Empty:
            pass

        if latest_applied:
            pending_cbs = list(getattr(self, "_xuat_index_callbacks", ()))
            self._xuat_index_callbacks = []
            for _cb_seq, cb in pending_cbs:
                try:
                    cb(latest_idx, latest_err)
                except Exception:
                    pass
        elif self.winfo_exists() and not getattr(self, "_destroyed", False):
            self._xuat_index_poll_id = self.after(50, self._poll_xuat_index_queue)

    def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:
        """Return unified XuatIndex (D11), building synchronously if not yet cached."""
        strict_roots = self._get_xuat_index_roots()
        if not force_rebuild and isinstance(getattr(self, "xuat_index", None), XuatIndex):
            if self.xuat_index.roots == strict_roots:
                return self.xuat_index
        idx = build_xuat_index(strict_roots)
        self.xuat_index = idx
        self.xuat_entries = idx
        return idx

    def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:
        """Open separate floating Import from XUAT resolver; auto-closes MTL drawer (FEAT-14 / U-B34)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None

        # Auto-close docked MTL drawer when opening Import from XUAT
        if getattr(self, "_side_drawer_visible", False) and getattr(self, "_side_drawer_tab", "") == "mtl":
            self._close_side_drawer()

        idx = xuat_index if xuat_index is not None else self._get_or_build_xuat_index()
        existing = getattr(self, "_import_xuat_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_force()
                    return existing
            except Exception:
                pass

        dlg = ImportFromXUATDialog(self, idx)
        self._import_xuat_dialog = dlg
        return dlg

    def _get_xuat_archive_dir(self) -> Path:
        """Return configured XUAT archive directory, defaulting to SCRIPT_DIR/backups/xuat_archive."""
        raw_dir = getattr(self, "xuat_archive_dir", None)
        if raw_dir:
            return Path(raw_dir)
        return default_archive_dir(SCRIPT_DIR)

    def _on_toggle_xuat_safety_backup(self) -> None:
        """Toggle automatic XUAT safety backups (Debug > Safety), requiring confirmation to turn OFF."""
        new_val = bool(self.var_xuat_safety_backup.get())
        if not new_val:
            ok = messagebox.askyesno(
                "Disable Automatic XUAT Safety Backups?",
                "Disabling 'Auto-backup XUAT files before cleanup edits' means modified or emptied "
                "XUAT files will NOT receive a per-file safety backup before cleanup writes.\n\n"
                "Disable automatic XUAT safety backups?",
                icon="warning",
                default=messagebox.NO,
                parent=self,
            )
            if not ok:
                self.var_xuat_safety_backup.set(True)
                self.xuat_safety_backup_enabled = True
                return
        self.xuat_safety_backup_enabled = new_val
        self._save_user_prefs(silent=True)
        state_lbl = "ON" if new_val else "OFF (Not Recommended)"
        self.logger.info("UI / Theme / Config", f"XUAT cleanup safety backup toggled: {state_lbl}")
        self.lbl_status.config(text=f"XUAT cleanup safety backup: {state_lbl}")
        cleanup_dlg = getattr(self, "_xuat_cleanup_dialog", None)
        if cleanup_dlg is not None:
            try:
                if cleanup_dlg.winfo_exists():
                    cleanup_dlg._refresh_safety_banner()
            except Exception:
                pass

    def _on_xuat_cleanup_settings_dialog(self) -> Optional["XuatCleanupSettingsDialog"]:
        """Open Debug > Safety > XUAT Cleanup & Archive Settings... modal dialog."""
        existing = getattr(self, "_xuat_cleanup_settings_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_force()
                    return existing
            except Exception:
                pass
        dlg = XuatCleanupSettingsDialog(self)
        self._xuat_cleanup_settings_dialog = dlg
        return dlg

    def _close_existing_xuat_cleanup_dialog(self) -> bool:
        """Close any existing _xuat_cleanup_dialog safely; clear reference only when destroyed (MAP-019)."""
        existing = getattr(self, "_xuat_cleanup_dialog", None)
        if existing is None:
            return True
        still_exists = False
        try:
            still_exists = bool(existing.winfo_exists())
        except tk.TclError:
            still_exists = False
        except Exception as exc:
            if getattr(self, "logger", None):
                self.logger.warning("XUAT Cleanup", f"Failed checking XUAT cleanup dialog state: {exc}")
            return False

        if still_exists:
            try:
                if hasattr(existing, "_on_close"):
                    existing._on_close(interactive=False)
                else:
                    existing.destroy()
            except tk.TclError as exc:
                if getattr(self, "logger", None):
                    self.logger.warning("XUAT Cleanup", f"TclError closing XUAT cleanup dialog: {exc}")
            except Exception as exc:
                if getattr(self, "logger", None):
                    self.logger.error("XUAT Cleanup", f"Failed closing existing XUAT cleanup dialog: {exc}")
                return False

            try:
                still_exists = bool(existing.winfo_exists())
            except tk.TclError:
                still_exists = False
            except Exception as exc:
                if getattr(self, "logger", None):
                    self.logger.warning("XUAT Cleanup", f"Failed verifying XUAT cleanup dialog teardown: {exc}")
                return False

        if still_exists:
            if getattr(self, "logger", None):
                self.logger.warning("XUAT Cleanup", "Existing XUAT cleanup dialog remains alive after close; keeping reference.")
            return False

        self._xuat_cleanup_dialog = None
        return True

    def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:
        """Open XUAT Translation Archiving dialog asynchronously against the active story (Tools -> XUAT Translation Archiving...)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None

        if not self._close_existing_xuat_cleanup_dialog():
            existing = getattr(self, "_xuat_cleanup_dialog", None)
            if existing is not None:
                try:
                    if existing.winfo_exists():
                        existing.lift()
                        existing.focus_force()
                except tk.TclError:
                    pass
            return existing

        fps = dict(getattr(xuat_index, "file_fingerprints", {}) or {}) if xuat_index is not None else {}
        dlg = XuatCleanupDialog(
            self,
            xuat_index=xuat_index,
            doc=self.current_doc,
            applied_records=(),
            source_fingerprints=fps,
            mode="manual",
            xuat_roots=self._get_xuat_index_roots() if xuat_index is None else None,
        )
        self._xuat_cleanup_dialog = dlg
        return dlg

    def on_export_script(self, file_path: Optional[Union[str, Path]] = None) -> Optional[Path]:
        """Export active story in CSIF format to a file (Ctrl+Shift+E)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return None

        if not file_path:
            init_name = f"{self.current_file_path.stem}.csif.txt" if self.current_file_path else "story_export.csif.txt"
            file_types = [
                ("CSIF Text File (*.txt)", "*.txt"),
                ("CSIF Script (*.csif)", "*.csif"),
                ("All Files (*.*)", "*.*"),
            ]
            selected = filedialog.asksaveasfilename(
                title="Export Script (CSIF)",
                defaultextension=".txt",
                initialfile=init_name,
                filetypes=file_types,
                parent=self,
            )
            if not selected:
                return None
            target_path = Path(selected)
        else:
            target_path = Path(file_path)

        self._commit_widget_edit()
        try:
            csif_text = serialize(self.current_doc, scope="all", include_metadata="auto")
            target_path.parent.mkdir(parents=True, exist_ok=True)
            write_atomic_encoded(target_path, csif_text, encoding="utf-8", newline="\n")
        except Exception as exc:
            self.logger.exception("Failed to export script:", exc)
            messagebox.showerror("Export Failed", f"Could not write export file:\n{exc}", parent=self)
            return None

        box_count = len(self.current_doc.boxes)
        self.show_toast(f"✓ Exported {box_count} boxes to {target_path.name}")
        self.lbl_status.config(text=f"Exported script to {target_path}")
        return target_path

    # Universal alias for cross-box script pasting
    on_apply_translation_clipboard = on_paste_cross_box

    def _get_word_wrap_params(self) -> Tuple[Callable[[str], int], int]:
        """Return (measure_fn, constant_54d_safe_width) calibrated to Nunito Bold 54d."""
        f = self._get_dialogue_measure_font()
        safe_w = self._get_54d_reference_safe_w()
        return f.measure, safe_w

    def apply_auto_word_wrap(
        self,
        scope: str = "all",
        reflow_existing_breaks: bool = False,
    ) -> Dict[str, int]:
        """Apply lossless pixel-calibrated Auto Word Wrap across selected dialogue scope in ONE Undo batch."""
        stats = {"wrapped": 0, "skipped_locked": 0, "still_over_3": 0, "total_targets": 0}
        doc = self.current_doc
        if not doc or not doc.boxes:
            self.show_toast("No story document loaded")
            return stats

        self._commit_widget_edit()
        self._flush_quick_edit_session()
        total = len(doc.boxes)
        if scope == "current":
            if getattr(self, "is_box0_active", False):
                self.show_toast("Box 0 metadata cannot be word-wrapped.")
                return stats
            targets = [self.current_box_idx] if 0 <= self.current_box_idx < total else []
        elif scope == "selected":
            targets = sorted(i for i in getattr(self, "_selected_boxes", set()) if 0 <= i < total)
        else:
            targets = list(range(total))

        stats["total_targets"] = len(targets)
        if not targets:
            self.show_toast("No dialogue boxes selected for Auto Word Wrap.")
            return stats

        measure_fn, safe_w = self._get_word_wrap_params()
        wrapped_count = 0
        skipped_locked = 0
        still_over_3 = 0

        self.undo_journal.begin_batch("Auto Word Wrap")
        try:
            for b_idx in targets:
                if not (0 <= b_idx < len(doc.boxes)):
                    continue
                if self.is_box_locked(b_idx):
                    skipped_locked += 1
                    continue

                box = doc.boxes[b_idx]
                b_uid = _get_box_uid(box)
                old_sp = box.speaker
                old_tx = box.clean_text

                if len(box.segs) > 1:
                    old_segs = [game_to_xuat(s.text) for s in box.segs]
                    new_segs = [
                        wrap_text(
                            seg_tx,
                            measure_fn,
                            safe_w,
                            reflow_existing_breaks=reflow_existing_breaks,
                        ).wrapped_text
                        if seg_tx
                        else ""
                        for seg_tx in old_segs
                    ]
                    if new_segs != old_segs:
                        joined_tx = "".join(new_segs)
                        doc.inject_box(b_idx, old_sp, joined_tx, seg_texts=new_segs)
                        refreshed_box = doc.boxes[b_idx]
                        committed_tx = refreshed_box.clean_text
                        committed_new_segs = [game_to_xuat(s.text) for s in refreshed_box.segs]
                        self.undo_journal.record(
                            BoxEditDelta(
                                box_index=b_idx,
                                old_speaker=old_sp,
                                new_speaker=old_sp,
                                old_text=old_tx,
                                new_text=committed_tx,
                                file_path=str(self.current_file_path or ""),
                                box_uid=b_uid,
                                source="word_wrap",
                                old_seg_texts=old_segs,
                                new_seg_texts=committed_new_segs,
                            )
                        )
                        self._modified_boxes.add(b_idx)
                        if b_uid is not None and hasattr(self, "_modified_box_uids"):
                            self._modified_box_uids.add(b_uid)
                        wrapped_count += 1
                else:
                    res = wrap_text(
                        old_tx,
                        measure_fn,
                        safe_w,
                        reflow_existing_breaks=reflow_existing_breaks,
                    )
                    if res.changed:
                        doc.inject_box(b_idx, old_sp, res.wrapped_text)
                        refreshed_box = doc.boxes[b_idx]
                        committed_tx = refreshed_box.clean_text
                        self.undo_journal.record(
                            BoxEditDelta(
                                box_index=b_idx,
                                old_speaker=old_sp,
                                new_speaker=old_sp,
                                old_text=old_tx,
                                new_text=committed_tx,
                                file_path=str(self.current_file_path or ""),
                                box_uid=b_uid,
                                source="word_wrap",
                                old_seg_texts=None,
                                new_seg_texts=None,
                            )
                        )
                        self._modified_boxes.add(b_idx)
                        if b_uid is not None and hasattr(self, "_modified_box_uids"):
                            self._modified_box_uids.add(b_uid)
                        wrapped_count += 1

                if self._measure_dialogue_metrics(doc.boxes[b_idx].clean_text)["has_line_overflow"]:
                    still_over_3 += 1
        finally:
            self.undo_journal.end_batch()

        if wrapped_count > 0:
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()
            self._update_char_overflow_indicator()

        summary = f"Wrapped {wrapped_count} | Skipped {skipped_locked} locked | {still_over_3} still >3 lines"
        self.show_toast(summary)
        if hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
            self.lbl_status.config(text=summary)
        return {
            "wrapped": wrapped_count,
            "skipped_locked": skipped_locked,
            "still_over_3": still_over_3,
            "total_targets": len(targets),
        }

    def on_open_auto_word_wrap(self) -> Optional["AutoWordWrapDialog"]:
        """Open the Auto Word Wrap dialog (Tools -> Auto Word Wrap...)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None
        self._commit_widget_edit()
        dlg = AutoWordWrapDialog(self)
        self._auto_word_wrap_dialog = dlg
        return dlg

    def on_clear_dialogue_skeleton(self) -> None:
        """Clear all dialogue text across all boxes, keeping speaker names and skeleton intact."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return
        total = len(self.current_doc.boxes)
        ans = messagebox.askyesno(
            "Clear Dialogue Skeleton",
            f"Clear all dialogue text across all {total} boxes?\n\n"
            "This preserves speaker names, tags, and box timing while resetting dialogue to blank for a fresh translation pass.\n\n"
            "This operation can be undone via Ctrl+Z."
        )
        if not ans:
            return

        cleared_count = 0
        preserved_count = 0
        self._flush_quick_edit_session()
        self.undo_journal.begin_batch("Clear Dialogue Skeleton")
        try:
            for i, box in enumerate(self.current_doc.boxes):
                if self.is_box_locked(i):
                    preserved_count += 1
                    continue
                if box.clean_text:
                    old_sp = box.speaker
                    old_tx = box.clean_text
                    box_uid = box.uid
                    try:
                        self.current_doc.inject_box(i, old_sp, "")
                    except Exception as e:
                        self.logger.exception(f"Failed to clear box {i}:", e)
                        continue

                    self.undo_journal.record(
                        BoxEditDelta(
                            box_index=i,
                            old_speaker=old_sp,
                            new_speaker=old_sp,
                            old_text=old_tx,
                            new_text="",
                            file_path=str(self.current_file_path) if self.current_file_path else "",
                            box_uid=box_uid,
                            source="clear",
                        )
                    )
                    self._modified_boxes.add(i)
                    cleared_count += 1
        finally:
            self.undo_journal.end_batch()

        if cleared_count > 0:
            self._mark_document_dirty(self.current_file_path)
            self._dirty_state_changed()
            self._update_views()

        msg = f"Cleared dialogue skeleton for {cleared_count} boxes"
        if preserved_count > 0:
            msg += f" (preserved {preserved_count} locked)"
        self.show_toast(f"✓ {msg}")
        self.lbl_status.config(text=f"{msg}.")

    def on_register_unity3d_association(self) -> None:
        """Register or verify .unity3d file association for current Windows user (#8)."""
        bat_path = SCRIPT_DIR / "misora.bat"
        if not bat_path.exists():
            messagebox.showerror("Association Error", f"Cannot find {bat_path}")
            return

        cmd_str = f'"{bat_path}" "%1"'
        try:
            already_registered = False
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d") as key:
                    val, _ = winreg.QueryValueEx(key, "")
                    if val == "Misora.Unity3dBundle":
                        already_registered = True
            except OSError:
                pass

            if already_registered:
                ans = messagebox.askyesno(
                    ".unity3d File Association",
                    ".unity3d files are currently associated with Misora.\n\nDo you want to unregister (remove) this association?"
                )
                if ans:
                    try:
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open\command")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle")
                        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d")
                        self.show_toast("✓ Removed .unity3d file association")
                        messagebox.showinfo("Success", ".unity3d association removed successfully.")
                    except Exception as exc:
                        self.logger.exception("Failed to remove .unity3d association:", exc)
                        messagebox.showerror("Error", f"Failed to remove association:\n{exc}")
                return

            ans = messagebox.askyesno(
                "Register .unity3d File Association",
                f"Associate .unity3d story files with Misora for the current user?\n\nTarget launcher:\n{bat_path}\n\nThis does not require Administrator privileges."
            )
            if not ans:
                return

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\.unity3d") as k1:
                winreg.SetValueEx(k1, "", 0, winreg.REG_SZ, "Misora.Unity3dBundle")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle") as k2:
                winreg.SetValueEx(k2, "", 0, winreg.REG_SZ, "Unity3D Story Bundle (Misora)")

            with winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\Misora.Unity3dBundle\shell\open\command") as k3:
                winreg.SetValueEx(k3, "", 0, winreg.REG_SZ, cmd_str)

            try:
                ctypes.windll.shell32.SHChangeNotify(0x08000000, 0, 0, 0)
            except Exception:
                pass

            self.logger.info("Config", "Registered .unity3d file association for HKCU")
            self.show_toast("✓ Registered .unity3d file association")
            messagebox.showinfo("Success", ".unity3d story bundles are now associated with Misora!")
        except Exception as exc:
            self.logger.exception("Failed to register .unity3d association:", exc)
            messagebox.showerror("Registration Failed", f"Could not write registry keys:\n{exc}")

    def on_about(self) -> None:
        """Show modal About dialog with Support Me launcher (U05, Rule 3)."""
        existing = getattr(self, "_about_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_set()
                    return
            except Exception:
                pass

        t = self.theme
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_muted = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], fg_panel)

        dlg = tk.Toplevel(self)
        self._about_dialog = dlg
        dlg.title("About Misora: Story Editor")
        dlg.resizable(False, False)
        dlg.transient(self)
        dlg.configure(bg=t["bg_panel"])
        apply_window_icon(dlg)

        body = tk.Frame(dlg, bg=t["bg_panel"], padx=22, pady=18)
        body.pack(fill="both", expand=True)

        tk.Label(
            body,
            text="PriconneRe:TL",
            font=("Segoe UI", 16, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(anchor="center")

        tk.Label(
            body,
            text="Misora: Story Editor",
            font=("Segoe UI", 13, "bold"),
            bg=t["bg_panel"],
            fg=fg_panel,
        ).pack(anchor="center", pady=(2, 0))

        tk.Label(
            body,
            text=f"v{__version__}",
            font=("Segoe UI", 10, "bold"),
            bg=t["bg_panel"],
            fg=fg_panel,
        ).pack(anchor="center", pady=(2, 10))

        tk.Label(
            body,
            text=(
                "A specialized GUI text editor for Princess Connect! Re:Dive\n"
                "Unity3D story bundles (.unity3d) and XUAT translation files.\n\n"
                "Created by Cornelia · PriconneRe:TL\n"
                "MIT License — Built for the Princess Connect! Re:Dive Modding Community."
            ),
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_muted,
            justify="center",
        ).pack(anchor="center", pady=(0, 14))

        def _close_about(_e: Optional[tk.Event] = None) -> None:
            if self._about_dialog is dlg:
                self._about_dialog = None
            safe_grab_release(dlg)
            try:
                if dlg.winfo_exists():
                    dlg.destroy()
            except Exception:
                pass

        def _launch_support() -> None:
            _close_about()
            self.on_support_me()

        btn_row = tk.Frame(body, bg=t["bg_panel"])
        btn_row.pack(fill="x")

        ttk.Button(
            btn_row,
            text="Support the Creator",
            style="Pink.TButton",
            command=_launch_support,
        ).pack(side="left", expand=True, fill="x", padx=(0, 6))

        ttk.Button(
            btn_row,
            text="Close",
            style="TButton",
            command=_close_about,
        ).pack(side="right", expand=True, fill="x", padx=(6, 0))

        dlg.protocol("WM_DELETE_WINDOW", _close_about)
        dlg.bind("<Escape>", _close_about)

        dlg.update_idletasks()
        try:
            px = self.winfo_rootx() + (self.winfo_width() - dlg.winfo_width()) // 2
            py = self.winfo_rooty() + (self.winfo_height() - dlg.winfo_height()) // 2
            dlg.geometry(f"+{max(0, px)}+{max(0, py)}")
        except Exception:
            pass
        try:
            dlg.grab_set()
        except Exception:
            pass

    def on_support_me(self) -> None:
        """Open the SupportMeDialog with sequential-frame GIF streaming (U05)."""
        existing = getattr(self, "_support_me_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_set()
                    return
            except Exception:
                pass
        self._support_me_dialog = SupportMeDialog(self)


# =============================================================================
# Support Me Dialog (U05 — Sequential-Frame GIF Streaming)
# =============================================================================
# =============================================================================
# Script Paste / Import Preview Dialog (Phase 4)
# =============================================================================
# =============================================================================
# Auto Word Wrap Dialog (S06 / U07)
# =============================================================================
# =============================================================================
# Floating Import from XUAT Resolver Dialog (S22 / FEAT-14 / U-B34)
# =============================================================================


# =============================================================================
# Translator Suite Dialogs (#4A, #16, #17)
# =============================================================================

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
