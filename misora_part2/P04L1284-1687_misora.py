    def _on_sv_drag(self, event: tk.Event) -> None:
        x = max(0, min(self.SV_W - 1, event.x))
        y = max(0, min(self.SV_H - 1, event.y))
        self._s = x / max(1, self.SV_W - 1)
        self._v = 1.0 - (y / max(1, self.SV_H - 1))
        self._sync_ui_from_hsv()

    def _on_hue_drag(self, event: tk.Event) -> None:
        y = max(0, min(self.HUE_H - 1, event.y))
        self._h = y / max(1, self.HUE_H - 1)
        self._render_sv_map()
        self._sync_ui_from_hsv()

    def _set_color_hex(self, hex_str: str) -> None:
        val = hex_str.strip()
        if not val.startswith("#"):
            val = "#" + val
        if not HEX_COLOR_RE.match(val):
            return
        val = val.lower()
        r = int(val[1:3], 16) / 255.0
        g = int(val[3:5], 16) / 255.0
        b = int(val[5:7], 16) / 255.0
        self._h, self._s, self._v = colorsys.rgb_to_hsv(r, g, b)
        self._render_sv_map()
        self._sync_ui_from_hsv()

    def _on_hex_entry_commit(self, _event: Optional[tk.Event] = None) -> None:
        val = self.var_hex.get().strip()
        if not val.startswith("#"):
            val = "#" + val
        if HEX_COLOR_RE.match(val):
            self._set_color_hex(val)
        else:
            self.var_hex.set(self.stop_colors[self.active_stop].upper())

    def _toggle_eyedropper(self) -> None:
        if self._eyedropper_active:
            self._stop_eyedropper()
            return

        if sys.platform != "win32":
            self.lbl_eye_hint.configure(text="Screen eyedropper requires Windows; use map or swatches.")
            return

        self._eyedropper_active = True
        self._waiting_for_release = True
        self.btn_eyedropper.configure(
            text="Sampling... (Click)",
            bg=self.theme["misora_pink"],
            fg=best_contrast_fg(self.theme["misora_pink"]),
        )
        self.lbl_eye_hint.configure(text="Move cursor over any pixel on screen & Left-Click (Esc to cancel).")
        self._poll_eyedropper()

    def _poll_eyedropper(self) -> None:
        if not self._eyedropper_active or not self.winfo_exists():
            return

        try:
            user32 = ctypes.windll.user32
            gdi32 = ctypes.windll.gdi32

            pt = wintypes.POINT()
            user32.GetCursorPos(ctypes.byref(pt))

            sampled_hex = None
            if ImageGrab is not None:
                try:
                    px = ImageGrab.grab(bbox=(pt.x, pt.y, pt.x + 1, pt.y + 1)).getpixel((0, 0))
                    sampled_hex = f"#{px[0]:02x}{px[1]:02x}{px[2]:02x}"
                except Exception:
                    pass

            if not sampled_hex:
                # Strict 64-bit safe signatures fallback
                user32.GetDC.restype = wintypes.HDC
                user32.GetDC.argtypes = [wintypes.HWND]
                user32.ReleaseDC.restype = ctypes.c_int
                user32.ReleaseDC.argtypes = [wintypes.HWND, wintypes.HDC]
                gdi32.GetPixel.restype = wintypes.COLORREF
                gdi32.GetPixel.argtypes = [wintypes.HDC, ctypes.c_int, ctypes.c_int]

                hdc = user32.GetDC(0)
                try:
                    colorref = gdi32.GetPixel(hdc, pt.x, pt.y)
                finally:
                    user32.ReleaseDC(0, hdc)

                if colorref != -1 and colorref != 0xFFFFFFFF:
                    r = colorref & 0xFF
                    g = (colorref >> 8) & 0xFF
                    b = (colorref >> 16) & 0xFF
                    sampled_hex = f"#{r:02x}{g:02x}{b:02x}"

            if sampled_hex:
                self._set_color_hex(sampled_hex)

            if user32.GetAsyncKeyState(0x1B) & 0x8000:
                self._stop_eyedropper()
                return

            mouse_down = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
            if self._waiting_for_release:
                if not mouse_down:
                    self._waiting_for_release = False
            else:
                if mouse_down:
                    self._stop_eyedropper()
                    self.lift()
                    return
        except Exception:
            self._stop_eyedropper()
            return

        self._eyedropper_after_id = self.after(35, self._poll_eyedropper)

    def _stop_eyedropper(self) -> None:
        self._eyedropper_active = False
        self._waiting_for_release = False
        if self._eyedropper_after_id is not None:
            try:
                self.after_cancel(self._eyedropper_after_id)
            except Exception:
                pass
            self._eyedropper_after_id = None
        if self.winfo_exists():
            self.btn_eyedropper.configure(
                text="💧 Eyedropper",
                bg=self.theme["bg_editor"],
                fg=best_contrast_fg(self.theme["bg_editor"], self.theme["fg_text"], "#ffffff"),
            )
            self.lbl_eye_hint.configure(text="")

    def _commit_single_color(self) -> None:
        self._stop_eyedropper()
        code = self.stop_colors[0][1:].upper()
        self.app.apply_ngui_wrapper(f"[{code}]", "[-]")
        self._on_close()

    def _commit_gradient_color(self) -> None:
        self._stop_eyedropper()
        c0 = self.stop_colors[0][1:].upper()
        c1 = self.stop_colors[1][1:].upper()
        self.app.apply_ngui_wrapper(f"[{c0}-{c1}]", "[-]")
        self._on_close()

    def _on_escape(self, _event: Optional[tk.Event] = None) -> None:
        if self._eyedropper_active:
            self._stop_eyedropper()
        else:
            self._on_close()

    def _on_close(self) -> None:
        self._stop_eyedropper()
        safe_grab_release(self)
        try:
            if hasattr(self, "app") and getattr(self.app, "_color_picker_win", None) is self:
                self.app._color_picker_win = None
            self._sv_photo = None
            self._hue_photo = None
            self._grad_photo = None
            if hasattr(self, "canvas_grad_preview"):
                self.canvas_grad_preview.image = None
        except Exception:
            pass
        self.destroy()


def safe_grab_release(dialog: Optional[tk.Toplevel]) -> None:
    """Safely release modal grab on a Toplevel dialog before destruction (Rule 3, S8a)."""
    if dialog is not None:
        try:
            if dialog.winfo_exists():
                dialog.grab_release()
        except Exception:
            pass


class ProjectDiffDialog(tk.Toplevel):
    """Modal U-B18 Project Difference Mapping dialog before opening a .misora workspace."""

    def __init__(
        self,
        parent: "MisoraApp",
        diff_entries: List[WorkspaceDiffEntry],
        target_name: str = "",
    ) -> None:
        super().__init__(parent)
        self.parent = parent
        self.result: str = "cancel"
        self.title("Open Project — Review Open Files")
        self.geometry("620x380")
        self.minsize(480, 280)
        apply_window_icon(self)

        t = dict(getattr(parent, "theme", None) or THEME)
        t.setdefault("bg_main", t.get("bg_dark", THEME["bg_dark"]))
        self.configure(bg=t["bg_main"])
        fg_main = best_contrast_fg(t["bg_main"], t["fg_text"], "#ffffff")
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")

        header_frame = tk.Frame(self, bg=t["bg_panel"], padx=12, pady=10)
        header_frame.pack(fill="x")
        proj_label = f"'{target_name}'" if target_name else "this project"
        tk.Label(
            header_frame,
            text=f"Opening {proj_label} will replace your currently open files.",
            bg=t["bg_panel"],
            fg=t.get("misora_pink", fg_panel),
            font=("Segoe UI", 10, "bold"),
            anchor="w",
        ).pack(fill="x")
        tk.Label(
            header_frame,
            text="Review the file changes below. Unsaved edits will be lost unless you save first.",
            bg=t["bg_panel"],
            fg=fg_panel,
            font=("Segoe UI", 9),
            anchor="w",
        ).pack(fill="x", pady=(2, 0))

        table_frame = tk.Frame(self, bg=t["bg_main"], padx=12, pady=8)
        table_frame.pack(fill="both", expand=True)

        cols = ("file", "status", "dirty")
        tree = ttk.Treeview(table_frame, columns=cols, show="headings", height=10)
        tree.heading("file", text="File")
        tree.heading("status", text="Change")
        tree.heading("dirty", text="State")
        tree.column("file", width=340, anchor="w")
        tree.column("status", width=110, anchor="center")
        tree.column("dirty", width=110, anchor="center")

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        status_labels = {"added": "Added", "removed": "Removed", "kept": "Kept"}
        for entry in diff_entries:
            tree.insert(
                "",
                "end",
                values=(
                    entry.display_name,
                    status_labels.get(entry.status, entry.status.title()),
                    "* Unsaved" if entry.is_dirty else "Clean",
                ),
            )

        btn_bar = tk.Frame(self, bg=t["bg_main"], padx=12, pady=10)
        btn_bar.pack(fill="x")

        def _finish(choice: str) -> None:
            self.result = choice
            safe_grab_release(self)
            try:
                if self.winfo_exists():
                    self.destroy()
            except Exception:
                pass

        has_dirty = any(e.is_dirty for e in diff_entries)
        btn_save = ttk.Button(
            btn_bar,
            text="Save Current",
            style="Accent.TButton" if has_dirty else "TButton",
            command=lambda: _finish("save"),
        )
        btn_save.pack(side="right", padx=(6, 0))
        if not has_dirty:
            btn_save.state(["disabled"])

        ttk.Button(
            btn_bar,
            text="Discard & Open",
            style="TButton" if has_dirty else "Accent.TButton",
            command=lambda: _finish("discard"),
        ).pack(side="right", padx=(6, 0))
        ttk.Button(
            btn_bar,
            text="Cancel",
            style="TButton",
            command=lambda: _finish("cancel"),
        ).pack(side="right")

        self.protocol("WM_DELETE_WINDOW", lambda: _finish("cancel"))
        self.bind("<Escape>", lambda _e: _finish("cancel"))
        self.transient(parent)
        try:
            self.grab_set()
        except Exception:
            pass
        parent.wait_window(self)


def write_atomic_utf8(
    path: Union[str, Path],
    content: str,
    encoding: str = "utf-8",
    has_bom: bool = False,
    newline: Optional[str] = None,
) -> None:
    """Write text content atomically: delegates to write_atomic_encoded (S3 / S8b-3)."""
    write_atomic_encoded(path, content, encoding=encoding, has_bom=has_bom, newline=newline)


def make_collision_resistant_backup_path(
    source_path: Union[str, Path],
    backup_dir: Union[str, Path],
    tag: str = "bak",
) -> Path:
    """Generate a unique, collision-resistant backup path for a source file (BUG-20 / QW-B17 + Grok-N03).

    Format: <stem>.<tag>_<timestamp_microseconds>_<sha256_path_prefix><suffix>
    Guarantees that same-stem files in different folders saved within the same second
    or microsecond never overwrite each other, disambiguating if the target already exists.
    """
    src_p = Path(source_path)
    b_dir = Path(backup_dir)
    b_dir.mkdir(parents=True, exist_ok=True)

    try:
        norm_str = os.path.normcase(str(src_p.resolve()))
    except Exception:
        norm_str = os.path.normcase(str(src_p))

    path_hash = hashlib.sha256(norm_str.encode("utf-8")).hexdigest()[:8]
    ts = datetime.now().strftime("%Y%m%d_%H%M%S_%f")

    candidate = b_dir / f"{src_p.stem}.{tag}_{ts}_{path_hash}{src_p.suffix}"
    counter = 1
    while candidate.exists():
        candidate = b_dir / f"{src_p.stem}.{tag}_{ts}_{path_hash}_{counter}{src_p.suffix}"
        counter += 1
    return candidate


def _get_box_uid(box: Any) -> Optional[int]:
    """Get runtime UID from a Box, falling back to its primary segment record UID (S06 / BUG-12)."""
    if box is None:
        return None
    uid = getattr(box, "uid", None)
    if uid is not None and uid != 0:
        return uid
    if hasattr(box, "segs") and box.segs and getattr(box.segs[0], "record", None):
        return getattr(box.segs[0].record, "uid", None)
    return uid


def _hash_mtl_source(text: str) -> str:
    """Canonical SHA-256 hash helper for MTL source text identity matching (BUG-27)."""
    return hashlib.sha256((text or "").strip().encode("utf-8")).hexdigest()


def compute_stable_lock_key(box_ordinal: int, original_jp_text: str) -> Tuple[int, str]:
    """Compute stable lock identity (box_ordinal, sha256(original_jp_text)) (S06 / BUG-12 / Invariant 6)."""
    return (box_ordinal, hashlib.sha256(original_jp_text.encode("utf-8")).hexdigest())


def get_document_stable_locks(
    doc: Any,
    locked_uids: Set[int],
    original_jp_by_uid: Dict[int, str],
) -> List[Tuple[int, str]]:
    """Extract list of stable lock keys (box_ordinal, sha256(jp)) for locked boxes in doc."""
    if not doc or not getattr(doc, "boxes", None):
        return []
    stable_locks: List[Tuple[int, str]] = []
    for i, box in enumerate(doc.boxes):
        b_uid = _get_box_uid(box)
        if b_uid is not None and b_uid in locked_uids:
            jp_text = original_jp_by_uid.get(b_uid, box.clean_text)
            stable_locks.append(compute_stable_lock_key(i, jp_text))
    return stable_locks


def restore_stable_locks(
    doc: Any,
    stable_locks: Iterable[Tuple[int, str]],
    original_jp_by_uid: Optional[Dict[int, str]] = None,
) -> Tuple[Set[int], List[Tuple[int, str]]]:
    """Restore stable lock keys against doc.boxes, returning (matched_uids, unresolved_locks) (S06 / BUG-12)."""
    matched_uids: Set[int] = set()
    unresolved: List[Tuple[int, str]] = []
    if not doc or not getattr(doc, "boxes", None):
        return matched_uids, list(stable_locks)

    orig_map = original_jp_by_uid or {}
    for ordinal, expected_hash in stable_locks:
        if 0 <= ordinal < len(doc.boxes):
            box = doc.boxes[ordinal]
            b_uid = _get_box_uid(box)
            jp_text = orig_map.get(b_uid, box.clean_text)
            actual_hash = hashlib.sha256(jp_text.encode("utf-8")).hexdigest()
            if actual_hash == expected_hash:
                if b_uid is not None:
                    matched_uids.add(b_uid)
                continue
        unresolved.append((ordinal, expected_hash))
    return matched_uids, unresolved


