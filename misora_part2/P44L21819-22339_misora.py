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
