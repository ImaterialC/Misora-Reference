# misora.py PART 15/18 | ORIG L20049-L21538/24804 | SHA:dcc7cb5b91ed
# SYMS: L20049:MisoraApp.on_clean_archive_xuat, L20077:MisoraApp.on_export_script, L20121:MisoraApp._get_word_wrap_params, L20127:MisoraApp.apply_auto_word_wrap, L20265:MisoraApp.on_open_auto_word_wrap, L20275:MisoraApp.on_clear_dialogue_skeleton, L20337:MisoraApp.on_register_unity3d_association, L20402:MisoraApp.on_about, L20513:MisoraApp.on_support_me, L20530:class SupportMeDialog, L20533:SupportMeDialog.__init__, L20640:SupportMeDialog._hex_to_rgb, L20650:SupportMeDialog._open_external_url, L20654:SupportMeDialog._init_gif_player, L20669:SupportMeDialog._render_static_fallback, L20689:SupportMeDialog._render_gif_frame, L20730:SupportMeDialog._advance_gif_frame, L20742:SupportMeDialog._close_gif_handle, L20756:SupportMeDialog._cleanup_resources, L20770:SupportMeDialog.close, L20778:SupportMeDialog.destroy, L20786:class ScriptPastePreviewDialog, L20789:ScriptPastePreviewDialog.__init__, L20848:ScriptPastePreviewDialog._build_ui, L20992:ScriptPastePreviewDialog._populate_tree, L21046:ScriptPastePreviewDialog.on_apply, L21054:ScriptPastePreviewDialog.on_cancel, L21063:class AutoWordWrapDialog, L21066:AutoWordWrapDialog.__init__, L21103:AutoWordWrapDialog._build_ui, L21198:AutoWordWrapDialog._on_apply, L21207:AutoWordWrapDialog._on_close, L21218:class ImportFromXUATDialog, L21226:ImportFromXUATDialog.__init__, L21275:ImportFromXUATDialog._build_ui, L21416:ImportFromXUATDialog._refresh_archive_optout_warning, L21426:ImportFromXUATDialog._on_rows_configure, L21430:ImportFromXUATDialog._on_canvas_configure, L21434:ImportFromXUATDialog._on_outer_mousewheel, L21439:ImportFromXUATDialog._on_reload_index, L21467:ImportFromXUATDialog._get_immutable_jp_key, L21479:ImportFromXUATDialog._norm_file_str, L21488:ImportFromXUATDialog._get_current_doc_revision, L21495:ImportFromXUATDialog._capture_doc_identity, L21508:ImportFromXUATDialog._validate_document_identity, L21527:ImportFromXUATDialog._bind_mousewheel_recursive

    def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:
        """Open XUAT Translation Archiving dialog asynchronously against the active story (Tools -> XUAT Translation Archiving...)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None

        existing = getattr(self, "_xuat_cleanup_dialog", None)
        if existing is not None:
            try:
                if existing.winfo_exists():
                    existing._on_close()
            except Exception:
                pass
            self._xuat_cleanup_dialog = None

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
class SupportMeDialog(tk.Toplevel):
    """Modal Support Me dialog with memory-bounded sequential GIF playback (U05)."""

    def __init__(self, parent: "MisoraApp", gif_path: Optional[Path] = None) -> None:
        super().__init__(parent)
        self.app = parent
        self._gif_path: Path = (
            Path(gif_path)
            if gif_path is not None
            else (SCRIPT_DIR / "assets" / "Service.gif")
        )
        self._gif_image: Optional[Any] = None
        self._gif_frame_count: int = 0
        self._gif_frame_idx: int = 0
        self._gif_after_id: Optional[str] = None
        self._current_frame_photo: Optional[Any] = None
        self._fallback_photo: Optional[Any] = None
        self._closed: bool = False
        self.support_buttons: Dict[str, tk.Widget] = {}

        self.title("Support the Creator — Misora: Story Editor")
        self.resizable(False, False)
        self.transient(parent)
        apply_window_icon(self)

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_muted = _wcag_muted_fg(t["fg_muted"], t["bg_panel"], fg_panel)

        container = tk.Frame(self, bg=t["bg_panel"], padx=20, pady=16)
        container.pack(fill="both", expand=True)

        self.lbl_gif = tk.Label(
            container,
            bg=t["bg_panel"],
            fg=t["misora_pink"],
            bd=0,
            highlightthickness=0,
        )
        self.lbl_gif.pack(pady=(0, 12))

        tk.Label(
            container,
            text=SUPPORT_CAPTION_EN,
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_panel,
            wraplength=580,
            justify="center",
        ).pack(pady=(0, 14))

        btn_row = tk.Frame(container, bg=t["bg_panel"])
        btn_row.pack(fill="x", pady=(0, 8))

        providers: List[Tuple[str, str, str]] = [
            ("Ko-fi", "kofi", SUPPORT_URL_KOFI),
            ("Patreon", "patreon", SUPPORT_URL_PATREON),
        ]
        if SHOW_PAYPAL_BUTTON:
            providers.append(("PayPal", "paypal", SUPPORT_URL_PAYPAL))

        for label, icon_name, url in providers:
            ico = get_icon(icon_name, (18, 18), master=self)
            btn = ttk.Button(
                btn_row,
                text=f" {label}" if ico is not None else label,
                image=ico if ico is not None else "",
                compound="left" if ico is not None else "none",
                style="TButton",
                command=lambda u=url: self._open_external_url(u),
            )
            if ico is not None:
                setattr(btn, "_support_icon_ref", ico)
            btn.pack(side="left", expand=True, fill="x", padx=4)
            self.support_buttons[label] = btn

        tk.Label(
            container,
            text="Links open in your browser. Misora does not process payments.",
            font=("Segoe UI", 8),
            bg=t["bg_panel"],
            fg=fg_muted,
            justify="center",
        ).pack(pady=(2, 10))

        ttk.Button(
            container,
            text="Close",
            style="Pink.TButton",
            command=self.close,
        ).pack(anchor="center")

        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda _e: self.close())

        self._init_gif_player()

        self.update_idletasks()
        try:
            px = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
            py = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 2
            self.geometry(f"+{max(0, px)}+{max(0, py)}")
        except Exception:
            pass
        try:
            self.grab_set()
        except Exception:
            pass

    @staticmethod
    def _hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
        hx = (hex_color or "#ffffff").strip().lstrip("#")
        if len(hx) != 6:
            return (255, 255, 255)
        try:
            return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))
        except Exception:
            return (255, 255, 255)

    @staticmethod
    def _open_external_url(url: str) -> None:
        webbrowser.open(url, new=2)

    def _init_gif_player(self) -> None:
        """Open Service.gif lazily and start sequential single-PhotoImage streaming."""
        if Image is None or ImageTk is None or not self._gif_path.is_file():
            self._render_static_fallback()
            return
        try:
            img = Image.open(self._gif_path)
            self._gif_image = img
            self._gif_frame_count = max(1, int(getattr(img, "n_frames", 1)))
            self._gif_frame_idx = 0
            self._render_gif_frame(0)
        except Exception:
            self._close_gif_handle()
            self._render_static_fallback()

    def _render_static_fallback(self) -> None:
        """Render a clean static placeholder when Service.gif is absent or unreadable."""
        if not hasattr(self, "lbl_gif") or not self.lbl_gif.winfo_exists():
            return
        ico = get_icon("sparkle", (48, 48), master=self)
        if ico is not None:
            self._fallback_photo = ico
            self.lbl_gif.configure(
                image=ico,
                text="  Misora: Story Editor",
                compound="left",
                font=("Segoe UI", 11, "bold"),
            )
        else:
            self.lbl_gif.configure(
                image="",
                text="Misora: Story Editor",
                font=("Segoe UI", 11, "bold"),
            )

    def _render_gif_frame(self, frame_idx: int) -> None:
        """Seek a single GIF frame, composite onto bg_panel RGB, and paste into one PhotoImage."""
        if self._closed or self._gif_image is None or Image is None or ImageTk is None:
            return
        try:
            self._gif_image.seek(frame_idx)
            rgba = self._gif_image.convert("RGBA")
            w, h = rgba.size
            sw = self.winfo_screenwidth()
            sh = self.winfo_screenheight()
            screen_max_w = max(320, sw - 80) if sw > 0 else 600
            screen_max_h = max(220, sh - 260) if sh > 0 else 360
            target_w = min(600, screen_max_w)
            scale = min(float(target_w) / max(1, w), float(screen_max_h) / max(1, h))
            tw = max(1, int(round(w * scale)))
            th = max(1, int(round(h * scale)))
            if (w, h) != (tw, th):
                rgba = rgba.resize((tw, th), Image.Resampling.LANCZOS)

            bg_rgb = self._hex_to_rgb(self.app.theme.get("bg_panel", "#ffffff"))
            composite = Image.new("RGB", (tw, th), bg_rgb)
            composite.paste(rgba, (0, 0), mask=rgba.split()[3])

            if (
                self._current_frame_photo is None
                or self._current_frame_photo.width() != tw
                or self._current_frame_photo.height() != th
            ):
                self._current_frame_photo = ImageTk.PhotoImage(composite, master=self)
                if self.lbl_gif.winfo_exists():
                    self.lbl_gif.configure(image=self._current_frame_photo, text="")
            else:
                self._current_frame_photo.paste(composite)

            delay_ms = max(40, int(self._gif_image.info.get("duration", 80) or 80))
            if self._gif_frame_count > 1 and not self._closed:
                self._gif_after_id = self.after(delay_ms, self._advance_gif_frame)
        except Exception:
            self._close_gif_handle()
            self._render_static_fallback()

    def _advance_gif_frame(self) -> None:
        self._gif_after_id = None
        if self._closed or self._gif_image is None or self._gif_frame_count <= 1:
            return
        try:
            if not self.winfo_exists():
                return
        except Exception:
            return
        self._gif_frame_idx = (self._gif_frame_idx + 1) % self._gif_frame_count
        self._render_gif_frame(self._gif_frame_idx)

    def _close_gif_handle(self) -> None:
        if self._gif_after_id is not None:
            try:
                self.after_cancel(self._gif_after_id)
            except Exception:
                pass
            self._gif_after_id = None
        if self._gif_image is not None:
            try:
                self._gif_image.close()
            except Exception:
                pass
            self._gif_image = None

    def _cleanup_resources(self) -> None:
        self._closed = True
        self._close_gif_handle()
        self._current_frame_photo = None
        self._fallback_photo = None
        try:
            if hasattr(self, "lbl_gif") and self.lbl_gif.winfo_exists():
                self.lbl_gif.configure(image="")
        except Exception:
            pass
        if getattr(self.app, "_support_me_dialog", None) is self:
            self.app._support_me_dialog = None
        safe_grab_release(self)

    def close(self) -> None:
        self._cleanup_resources()
        try:
            if self.winfo_exists():
                self.destroy()
        except Exception:
            pass

    def destroy(self) -> None:
        self._cleanup_resources()
        super().destroy()


# =============================================================================
# Script Paste / Import Preview Dialog (Phase 4)
# =============================================================================
class ScriptPastePreviewDialog(tk.Toplevel):
    """Interactive preview and confirmation dialog for script paste and import operations (Part C.5 / Phase 4)."""

    def __init__(
        self,
        parent: "MisoraApp",
        parsed_result,
        start_idx: int,
        source_label: str = "Script Paste",
    ):
        super().__init__(parent)
        self.app = parent
        self.result = parsed_result
        self.start_idx = start_idx
        self.source_label = source_label
        self.confirmed = False

        self.title("Paste / Import Script Preview")
        self.geometry("860x640")
        self.minsize(720, 480)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        fg_panel = best_contrast_fg(t["bg_panel"])
        fg_editor = best_contrast_fg(t["bg_editor"])

        total_doc_boxes = len(self.app.current_doc.boxes) if self.app.current_doc else 0
        blocks = self.result.blocks
        if self.result.is_sparse:
            self.count = len(blocks)
            has_speakers = any(bool(b.speaker.strip()) for b in blocks)
        else:
            self.count = min(len(blocks), max(0, total_doc_boxes - start_idx))
            has_speakers = any(bool(b.speaker.strip()) for b in blocks[:self.count])
        has_meta = not self.result.metadata.is_empty()

        self.var_apply_speakers = tk.BooleanVar(master=self, value=has_speakers)
        self.var_apply_metadata = tk.BooleanVar(master=self, value=has_meta)
        self.var_auto_word_wrap = tk.BooleanVar(master=self, value=False)

        self.apply_speakers = has_speakers
        self.apply_metadata = has_meta
        self.auto_word_wrap = False

        self._build_ui(t, fg_panel, fg_editor, total_doc_boxes, blocks, has_meta)

        # Center on parent window
        self.update_idletasks()
        try:
            px = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
            py = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 2
            self.geometry(f"+{max(0, px)}+{max(0, py)}")
        except Exception:
            pass

        self.protocol("WM_DELETE_WINDOW", self.on_cancel)
        self.bind("<Escape>", lambda _e=None: self.on_cancel())

    def _build_ui(self, t: dict, fg_panel: str, fg_editor: str, total_doc_boxes: int, blocks: list, has_meta: bool) -> None:
        container = tk.Frame(self, bg=t["bg_panel"], padx=14, pady=10)
        container.pack(fill="both", expand=True)

        # 1. Header Banner & Info
        hdr_frame = tk.Frame(container, bg=t["bg_panel"])
        hdr_frame.pack(fill="x", pady=(0, 8))

        lbl_title = tk.Label(
            hdr_frame,
            text=f"Script Preview — {self.source_label}",
            font=("Segoe UI", 12, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        )
        lbl_title.pack(anchor="w")

        if self.result.is_sparse:
            sparse_box_names = ", ".join(f"Box {b.index}" for b in blocks if b.index is not None)
            info_lines = [
                f"Format: {self.result.format.upper()} (Sparse)  |  Detected: {len(blocks)} blocks  |  Targets: {sparse_box_names} (of {total_doc_boxes})"
            ]
        else:
            info_lines = [
                f"Format: {self.result.format.upper()}  |  Detected: {len(blocks)} blocks  |  Target: Box {self.start_idx + 1} to {self.start_idx + self.count} (of {total_doc_boxes})"
            ]
            if len(blocks) > self.count:
                excess = len(blocks) - self.count
                info_lines.append(f"⚠ Notice: {excess} excess block(s) will be skipped as they exceed total boxes.")
        if has_meta:
            m = self.result.metadata
            m_parts = []
            if m.title:
                m_parts.append(f"Title: '{m.title}'")
            if m.subtitle:
                m_parts.append(f"Subtitle: '{m.subtitle}'")
            if m_parts:
                info_lines.append("Metadata detected: " + ", ".join(m_parts))

        lbl_info = tk.Label(
            hdr_frame,
            text="\n".join(info_lines),
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_panel,
            justify="left",
        )
        lbl_info.pack(anchor="w", pady=(2, 0))

        # 2. Options Checkboxes
        opts_frame = tk.Frame(container, bg=t["bg_panel"])
        opts_frame.pack(fill="x", pady=(4, 6))

        cb_speakers = ttk.Checkbutton(
            opts_frame,
            text="Apply speaker names from script",
            variable=self.var_apply_speakers,
            command=self._populate_tree,
        )
        cb_speakers.pack(side="left", padx=(0, 16))

        if has_meta:
            cb_meta = ttk.Checkbutton(
                opts_frame,
                text="Apply metadata (title / subtitle / summary) to Box 0",
                variable=self.var_apply_metadata,
            )
            cb_meta.pack(side="left", padx=(0, 16))

        cb_wrap = ttk.Checkbutton(
            opts_frame,
            text=f"Auto Word Wrap imported lines to {DIALOGUE_MAX_DIGITS}d x {DIALOGUE_MAX_LINES}",
            variable=self.var_auto_word_wrap,
            command=self._populate_tree,
        )
        cb_wrap.pack(side="left")

        # 3. Comparison Treeview
        tree_frame = tk.Frame(container, bg=t["bg_editor"], bd=1, relief="solid")
        tree_frame.pack(fill="both", expand=True, pady=(2, 8))

        columns = ("box", "cur_spk", "new_spk", "cur_text", "new_text")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="browse")

        self.tree.heading("box", text="Box #")
        self.tree.heading("cur_spk", text="Current Speaker")
        self.tree.heading("new_spk", text="Incoming Speaker")
        self.tree.heading("cur_text", text="Current Text (Preview)")
        self.tree.heading("new_text", text="Incoming Text (Preview)")

        self.tree.column("box", width=70, minwidth=50, anchor="center")
        self.tree.column("cur_spk", width=120, minwidth=80, anchor="w")
        self.tree.column("new_spk", width=130, minwidth=80, anchor="w")
        self.tree.column("cur_text", width=250, minwidth=140, anchor="w")
        self.tree.column("new_text", width=250, minwidth=140, anchor="w")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        self._populate_tree()

        # 4. Action Buttons
        btn_row = tk.Frame(container, bg=t["bg_panel"])
        btn_row.pack(fill="x", pady=(4, 0))

        btn_apply = tk.Button(
            btn_row,
            text="Apply Changes",
            bg=t["accent_blue"],
            fg="#ffffff",
            activebackground=t["accent_blue"],
            activeforeground="#ffffff",
            font=("Segoe UI", 9, "bold"),
            padx=16,
            pady=4,
            relief="raised",
            cursor="hand2",
            command=self.on_apply,
        )
        btn_apply.pack(side="right", padx=(8, 0))

        btn_cancel = tk.Button(
            btn_row,
            text="Cancel",
            bg=t["bg_editor"],
            fg=fg_editor,
            activebackground=t["bg_editor"],
            activeforeground=fg_editor,
            font=("Segoe UI", 9),
            padx=14,
            pady=4,
            relief="raised",
            cursor="hand2",
            command=self.on_cancel,
        )
        btn_cancel.pack(side="right")

    def _populate_tree(self) -> None:
        for item in self.tree.get_children():
            self.tree.delete(item)

        blocks = self.result.blocks
        apply_speakers = self.var_apply_speakers.get()
        auto_wrap = bool(self.var_auto_word_wrap.get())
        measure_fn = None
        safe_w = 1
        if auto_wrap:
            measure_fn, safe_w = self.app._get_word_wrap_params()

        if self.result.is_sparse:
            for new_blk in blocks:
                if new_blk.index is None:
                    continue
                b_idx = new_blk.index - 1
                if not (0 <= b_idx < len(self.app.current_doc.boxes)):
                    continue
                old_box = self.app.current_doc.boxes[b_idx]
                cur_spk = old_box.speaker or "(narration)"
                if apply_speakers:
                    new_spk = new_blk.speaker if new_blk.speaker else "(narration)"
                else:
                    new_spk = f"{cur_spk} (keep)"

                cur_txt = " ".join(old_box.clean_text.splitlines())[:80]
                if auto_wrap and measure_fn is not None:
                    w_txt = wrap_text(new_blk.text, measure_fn, safe_w, reflow_existing_breaks=False).wrapped_text
                    new_txt = " ↵ ".join(w_txt.splitlines())[:80]
                else:
                    new_txt = " ".join(new_blk.text.splitlines())[:80]
                self.tree.insert("", "end", values=(f"Box {new_blk.index}", cur_spk, new_spk, cur_txt, new_txt))
        else:
            for k in range(self.count):
                b_idx = self.start_idx + k
                old_box = self.app.current_doc.boxes[b_idx]
                new_blk = blocks[k]

                cur_spk = old_box.speaker or "(narration)"
                if apply_speakers:
                    new_spk = new_blk.speaker if new_blk.speaker else "(narration)"
                else:
                    new_spk = f"{cur_spk} (keep)"

                cur_txt = " ".join(old_box.clean_text.splitlines())[:80]
                if auto_wrap and measure_fn is not None:
                    w_txt = wrap_text(new_blk.text, measure_fn, safe_w, reflow_existing_breaks=False).wrapped_text
                    new_txt = " ↵ ".join(w_txt.splitlines())[:80]
                else:
                    new_txt = " ".join(new_blk.text.splitlines())[:80]

                self.tree.insert("", "end", values=(f"Box {b_idx + 1}", cur_spk, new_spk, cur_txt, new_txt))

    def on_apply(self) -> None:
        self.apply_speakers = self.var_apply_speakers.get()
        self.apply_metadata = self.var_apply_metadata.get()
        self.auto_word_wrap = bool(self.var_auto_word_wrap.get())
        self.confirmed = True
        safe_grab_release(self)
        self.destroy()

    def on_cancel(self) -> None:
        self.confirmed = False
        safe_grab_release(self)
        self.destroy()


# =============================================================================
# Auto Word Wrap Dialog (S06 / U07)
# =============================================================================
class AutoWordWrapDialog(tk.Toplevel):
    """Modal configuration dialog for Tools -> Auto Word Wrap... (U07)."""

    def __init__(self, parent: "MisoraApp"):
        super().__init__(parent)
        self.app = parent
        self.applied_stats: Optional[Dict[str, int]] = None

        self.title(f"Auto Word Wrap ({DIALOGUE_MAX_DIGITS}d x {DIALOGUE_MAX_LINES})")
        self.geometry("460x290")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        doc = self.app.current_doc
        total_boxes = len(doc.boxes) if doc and doc.boxes else 0
        sel_count = len([i for i in getattr(self.app, "_selected_boxes", set()) if 0 <= i < total_boxes])
        is_box0 = bool(getattr(self.app, "is_box0_active", False))

        default_scope = "selected" if sel_count > 0 else ("all" if is_box0 else "current")
        self.var_scope = tk.StringVar(master=self, value=default_scope)
        self.var_preserve_breaks = tk.BooleanVar(master=self, value=True)

        self._build_ui(t, sel_count, is_box0, total_boxes)

        self.update_idletasks()
        try:
            px = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
            py = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 2
            self.geometry(f"+{max(0, px)}+{max(0, py)}")
        except Exception:
            pass

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.bind("<Escape>", lambda _e=None: self._on_close())

    def _build_ui(self, t: dict, sel_count: int, is_box0: bool, total_boxes: int) -> None:
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        container = tk.Frame(self, bg=t["bg_panel"], padx=16, pady=12)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text=f"Auto Word Wrap to {DIALOGUE_MAX_DIGITS}d x {DIALOGUE_MAX_LINES}",
            font=("Segoe UI", 11, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(anchor="w")

        tk.Label(
            container,
            text="Wraps overflowing lines losslessly while skipping 🔒 locked boxes.",
            font=("Segoe UI", 8),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
        ).pack(anchor="w", pady=(2, 10))

        scope_box = tk.LabelFrame(
            container,
            text="Target Scope",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=6,
        )
        scope_box.pack(fill="x", pady=(0, 8))

        rb_cur = ttk.Radiobutton(
            scope_box,
            text=f"Current Box (#{self.app.current_box_idx + 1})" if not is_box0 else "Current Box (Box 0 metadata skipped)",
            variable=self.var_scope,
            value="current",
            style="Panel.TRadiobutton",
            state="disabled" if (is_box0 or total_boxes == 0) else "normal",
        )
        rb_cur.pack(anchor="w", pady=1)

        rb_sel = ttk.Radiobutton(
            scope_box,
            text=f"Selected Boxes ({sel_count})",
            variable=self.var_scope,
            value="selected",
            style="Panel.TRadiobutton",
            state="disabled" if sel_count == 0 else "normal",
        )
        rb_sel.pack(anchor="w", pady=1)

        rb_all = ttk.Radiobutton(
            scope_box,
            text=f"All Boxes in Document ({total_boxes})",
            variable=self.var_scope,
            value="all",
            style="Panel.TRadiobutton",
            state="disabled" if total_boxes == 0 else "normal",
        )
        rb_all.pack(anchor="w", pady=1)

        opt_box = tk.LabelFrame(
            container,
            text="Line Break Handling",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=6,
        )
        opt_box.pack(fill="x", pady=(0, 10))

        ttk.Radiobutton(
            opt_box,
            text="Preserve existing line breaks (wrap long lines only)",
            variable=self.var_preserve_breaks,
            value=True,
            style="Panel.TRadiobutton",
        ).pack(anchor="w", pady=1)

        ttk.Radiobutton(
            opt_box,
            text="Reflow all paragraphs",
            variable=self.var_preserve_breaks,
            value=False,
            style="Panel.TRadiobutton",
        ).pack(anchor="w", pady=1)

        btn_row = tk.Frame(container, bg=t["bg_panel"])
        btn_row.pack(fill="x", side="bottom")

        ttk.Button(btn_row, text="Cancel", style="TButton", command=self._on_close).pack(side="right", padx=(6, 0))
        ttk.Button(btn_row, text="Apply Wrap", style="Pink.TButton", command=self._on_apply).pack(side="right")

    def _on_apply(self) -> None:
        scope = self.var_scope.get()
        reflow = not bool(self.var_preserve_breaks.get())
        self.applied_stats = self.app.apply_auto_word_wrap(
            scope=scope,
            reflow_existing_breaks=reflow,
        )
        self._on_close()

    def _on_close(self) -> None:
        if getattr(self.app, "_auto_word_wrap_dialog", None) is self:
            self.app._auto_word_wrap_dialog = None
        safe_grab_release(self)
        if self.winfo_exists():
            self.destroy()


# =============================================================================
# Floating Import from XUAT Resolver Dialog (S22 / FEAT-14 / U-B34)
# =============================================================================
class ImportFromXUATDialog(tk.Toplevel):
    """Separate floating resolver pairing Story metadata/actors/boxes (left) with XUAT matches (right).

    Both sides are strictly read-only (state='disabled') with uniform pixel-exact 54d widths:
      - Metadata (Title / Subtitle) & Unique Actors: 1 line x 54d
      - Ordinary Dialogue (Box 0 excluded): 3 lines x 54d
    """

    def __init__(self, parent: "MisoraApp", xuat_index: XuatIndex):
        super().__init__(parent)
        self.app = parent
        self.xuat_index = xuat_index
        self._rows: List[Dict[str, Any]] = []
        self._metadata_rows: List[Dict[str, Any]] = []
        self._actor_rows: List[Dict[str, Any]] = []
        self._group_select_states: Dict[str, str] = {}
        self._group_select_buttons: Dict[str, ttk.Button] = {}
        self._group_select_icons: Dict[str, Optional[tk.PhotoImage]] = {
            "none": self.app.get_icon("BoxSelectNone", (20, 20), dpi_aware=True),
            "partial": self.app.get_icon("BoxSelectOne", (20, 20), dpi_aware=True),
            "all": self.app.get_icon("BoxSelectAll", (20, 20), dpi_aware=True),
        }
        self._bulk_updating_group: bool = False
        self._lbl_empty_state: Optional[tk.Label] = None
        self._focused_box_widget: Optional[tk.Text] = None
        self._active_filter: str = "all"
        self._filter_buttons: Dict[str, ttk.Button] = {}
        self._canvas_win_id: Optional[int] = None
        self._reload_in_progress: bool = False

        # U-14 Document Identity Guard snapshot
        self._target_doc_ref: Any = None
        self._target_file_path: str = ""
        self._target_doc_revision: int = 0
        self._target_box_uids: List[Tuple[Any, str]] = []
        self._target_meta_snapshot: Dict[str, str] = {}

        self.title("Import from XUAT (Read-Only Paired Resolver)")
        self.geometry("1020x720")
        self.minsize(840, 540)
        self.transient(parent)

        t = self.app.theme
        self.configure(bg=t["bg_panel"])
        apply_window_icon(self)

        self.var_archive_xuat = tk.BooleanVar(master=self, value=True)
        self.var_auto_word_wrap = tk.BooleanVar(master=self, value=False)
        self._build_ui()
        self._populate_rows()

        self.var_archive_xuat.trace_add("write", lambda *_a: self._refresh_archive_optout_warning())
        self._refresh_archive_optout_warning()

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.bind("<Escape>", lambda _e=None: self._on_close())

    def _build_ui(self) -> None:
        t = self.app.theme
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")

        top = tk.Frame(self, bg=t["bg_panel"], padx=12, pady=8)
        top.pack(fill="x")

        title_row = tk.Frame(top, bg=t["bg_panel"])
        title_row.pack(fill="x")

        tk.Label(
            title_row,
            text="Import from XUAT Dictionary",
            font=("Segoe UI", 12, "bold"),
            bg=t["bg_panel"],
            fg=t["misora_pink"],
        ).pack(side="left")

        self.btn_reload_xuat = ttk.Button(
            title_row,
            text="↻ Reload XUAT Index",
            style="Small.TButton",
            command=self._on_reload_index,
        )
        self.btn_reload_xuat.pack(side="right")
        create_tooltip(self.btn_reload_xuat, "Reload XUAT Index — Rescan project XUAT .txt translation files in background")

        self.lbl_summary = tk.Label(
            top,
            text="Dialogue: 0 matched | Speakers: 0 matched",
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=fg_panel,
            anchor="w",
        )
        self.lbl_summary.pack(fill="x", pady=(4, 4))

        ctrl_row = tk.Frame(top, bg=t["bg_panel"])
        ctrl_row.pack(fill="x", pady=(2, 0))

        filter_tips = {
            "all": "Show All Rows — Display all metadata, actors, and dialogue entries",
            "duplicates": "Show Duplicates — Filter to keys with multiple conflicting XUAT candidates",
            "missing": "Show Missing — Filter to lines with no matching XUAT translation",
            "matched": "Show Matched — Filter to lines with at least one matching XUAT entry",
        }
        for f_key, f_label in (
            ("all", "All"),
            ("duplicates", "Duplicates"),
            ("missing", "Missing"),
            ("matched", "Matched"),
        ):
            btn = ttk.Button(
                ctrl_row,
                text=f_label,
                style="Pink.TButton" if f_key == "all" else "TButton",
                command=lambda k=f_key: self._set_filter(k),
            )
            btn.pack(side="left", padx=(0, 4))
            create_tooltip(btn, filter_tips[f_key])
            self._filter_buttons[f_key] = btn

        self.cb_archive_xuat = tk.Checkbutton(
            ctrl_row,
            text="Archive the XUAT translation",
            variable=self.var_archive_xuat,
            bg=t["bg_panel"],
            fg=fg_panel,
            selectcolor=t["bg_dark"],
            activebackground=t["bg_panel"],
            activeforeground=fg_panel,
        )
        self.cb_archive_xuat.pack(side="right")
        create_tooltip(self.cb_archive_xuat, "Archive XUAT Lines — Move imported entries to XUAT backup archive after applying")

        opts_row = tk.Frame(top, bg=t["bg_panel"])
        opts_row.pack(fill="x", pady=(4, 0))
        self.cb_auto_word_wrap = tk.Checkbutton(
            opts_row,
            text=f"Auto Word Wrap imported lines to {DIALOGUE_MAX_DIGITS}d x {DIALOGUE_MAX_LINES}",
            variable=self.var_auto_word_wrap,
            bg=t["bg_panel"],
            fg=fg_panel,
            selectcolor=t["bg_dark"],
            activebackground=t["bg_panel"],
            activeforeground=fg_panel,
        )
        self.cb_auto_word_wrap.pack(side="right")
        create_tooltip(
            self.cb_auto_word_wrap,
            f"Auto Word Wrap — Reflow imported lines to <= {DIALOGUE_MAX_DIGITS}d across <= {DIALOGUE_MAX_LINES} lines on Apply",
        )

        self.lbl_archive_optout_warning = tk.Label(
            top,
            text=(
                "⚠ Skipping XUAT archiving leaves imported lines inside your XUAT .txt files. "
                "XUnity.AutoTranslator may re-apply or conflict with future edits."
            ),
            font=("Segoe UI", 8, "bold"),
            bg="#4a3118",
            fg="#ffd99a",
            padx=8,
            pady=4,
            anchor="w",
            justify="left",
            wraplength=940,
        )

        # Outer scrollable list (single outer vertical scrollbar)
        list_wrap = tk.Frame(self, bg=t["bg_dark"], bd=1, relief="solid")
        list_wrap.pack(fill="both", expand=True, padx=12, pady=6)

        self.list_canvas = tk.Canvas(list_wrap, bg=t["bg_dark"], highlightthickness=0)
        self.outer_vsb = ttk.Scrollbar(list_wrap, orient="vertical", command=self.list_canvas.yview)
        self.list_canvas.configure(yscrollcommand=self.outer_vsb.set)

        self.outer_vsb.pack(side="right", fill="y")
        self.list_canvas.pack(side="left", fill="both", expand=True)

        self.rows_frame = tk.Frame(self.list_canvas, bg=t["bg_dark"])
        self._canvas_win_id = self.list_canvas.create_window((0, 0), window=self.rows_frame, anchor="nw")

        self.rows_frame.bind("<Configure>", self._on_rows_configure)
        self.list_canvas.bind("<Configure>", self._on_canvas_configure)
        self.list_canvas.bind("<MouseWheel>", self._on_outer_mousewheel)
        self.rows_frame.bind("<MouseWheel>", self._on_outer_mousewheel)

        # Bottom action bar
        btn_bar = tk.Frame(self, bg=t["bg_panel"], padx=12, pady=8)
        btn_bar.pack(fill="x", side="bottom")

        self.btn_cancel = ttk.Button(btn_bar, text="Cancel", style="TButton", command=self._on_close)
        self.btn_cancel.pack(side="right", padx=4)
        create_tooltip(self.btn_cancel, "Cancel Import — Close without changing the active story document (Esc)")
        self.btn_apply = ttk.Button(
            btn_bar, text="Apply Import", style="Pink.TButton", command=self._on_apply_import
        )
        self.btn_apply.pack(side="right", padx=4)
        create_tooltip(self.btn_apply, "Apply Import — Write selected XUAT translations into the active story document")

    def _refresh_archive_optout_warning(self) -> None:
        if not self.winfo_exists() or self.var_archive_xuat is None:
            return
        if not bool(self.var_archive_xuat.get()):
            if not self.lbl_archive_optout_warning.winfo_manager():
                self.lbl_archive_optout_warning.pack(fill="x", pady=(4, 0))
        else:
            if self.lbl_archive_optout_warning.winfo_manager():
                self.lbl_archive_optout_warning.pack_forget()

    def _on_rows_configure(self, _event: Optional[tk.Event] = None) -> None:
        if self.list_canvas.winfo_exists():
            self.list_canvas.configure(scrollregion=self.list_canvas.bbox("all"))

    def _on_canvas_configure(self, event: tk.Event) -> None:
        if self.list_canvas.winfo_exists() and self._canvas_win_id is not None:
            self.list_canvas.itemconfig(self._canvas_win_id, width=event.width)

    def _on_outer_mousewheel(self, event: tk.Event) -> str:
        if self.list_canvas.winfo_exists() and getattr(event, "delta", 0):
            self.list_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        return "break"

    def _on_reload_index(self) -> None:
        if self._reload_in_progress:
            return
        self._reload_in_progress = True
        if self.btn_reload_xuat.winfo_exists():
            self.btn_reload_xuat.config(state="disabled")
        if self.btn_apply.winfo_exists():
            self.btn_apply.config(state="disabled")
        if self.lbl_summary.winfo_exists():
            self.lbl_summary.config(text="Reloading XUAT index in background...")

        def _on_done(new_idx: Optional[XuatIndex], err: Optional[str]) -> None:
            if not self.winfo_exists():
                return
            self._reload_in_progress = False
            if self.btn_reload_xuat.winfo_exists():
                self.btn_reload_xuat.config(state="normal")
            if self.btn_apply.winfo_exists():
                self.btn_apply.config(state="normal")
            if err:
                self.lbl_summary.config(text=f"XUAT reload failed: {err}")
                return
            if new_idx is not None:
                self.xuat_index = new_idx
            self._populate_rows()

        self.app._refresh_xuat_index_async(on_ready=_on_done)

    def _get_immutable_jp_key(self, box_idx: int, box: Box) -> str:
        """Resolve immutable JP source key by box_uid (BUG-25 / DEP-7)."""
        b_uid = _get_box_uid(box)
        orig_map = getattr(self.app, "_original_jp_by_uid", {})
        if b_uid is not None and b_uid in orig_map and orig_map[b_uid]:
            return orig_map[b_uid]
        if hasattr(self.app, "sync_manager") and self.app.sync_manager is not None:
            jp = self.app.sync_manager.get_jp_key(b_uid)
            if jp:
                return jp
        return box.clean_text

    @staticmethod
    def _norm_file_str(fp: Optional[Union[str, Path]]) -> str:
        if not fp:
            return ""
        try:
            return os.path.normcase(os.path.normpath(str(Path(fp).resolve())))
        except Exception:
            return os.path.normcase(os.path.normpath(str(fp)))

    def _get_current_doc_revision(self) -> int:
        try:
            state = self.app.undo_journal._get_state(self.app.current_file_path)
            return int(getattr(state, "revision", 0))
        except Exception:
            return 0

    def _capture_doc_identity(self, doc: Any) -> None:
        self._target_doc_ref = doc
        self._target_file_path = self._norm_file_str(self.app.current_file_path)
        self._target_doc_revision = self._get_current_doc_revision()
        self._target_box_uids = [
            (_get_box_uid(b), self._get_immutable_jp_key(idx, b))
            for idx, b in enumerate(getattr(doc, "boxes", ()) or ())
        ]
        if doc and callable(getattr(doc, "get_metadata", None)):
            self._target_meta_snapshot = dict(doc.get_metadata() or {})
        else:
            self._target_meta_snapshot = {}

    def _validate_document_identity(self) -> bool:
        doc = self.app.current_doc
        if doc is None or doc is not self._target_doc_ref:
            return False
        if self._norm_file_str(self.app.current_file_path) != self._target_file_path:
            return False
        if self._get_current_doc_revision() != self._target_doc_revision:
            return False
        cur_boxes = [
            (_get_box_uid(b), self._get_immutable_jp_key(idx, b))
            for idx, b in enumerate(getattr(doc, "boxes", ()) or ())
        ]
        if cur_boxes != self._target_box_uids:
            return False
        cur_meta = dict(doc.get_metadata() or {}) if callable(getattr(doc, "get_metadata", None)) else {}
        if cur_meta != self._target_meta_snapshot:
            return False
        return True

    def _bind_mousewheel_recursive(self, widget: tk.Misc) -> None:
        """Bind outer canvas MouseWheel across labels, checkboxes, buttons, headers, and scope_cmb (Q-06).

        Explicitly skips tk.Text so focus-gated inner scroll on txt_left/txt_right
        from _bind_paired_box_events() is never overwritten.
        """
        if isinstance(widget, tk.Text):
            return
        widget.bind("<MouseWheel>", self._on_outer_mousewheel)
        for child in widget.winfo_children():
            self._bind_mousewheel_recursive(child)

