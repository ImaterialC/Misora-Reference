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

    def _build_section_header(self, title: str, t: dict) -> tk.Frame:
        hdr = tk.Frame(self.rows_frame, bg=t["bg_dark"], padx=8, pady=4)
        hdr.pack(fill="x", padx=4, pady=(6, 2))
        tk.Label(
            hdr,
            text=title,
            font=("Segoe UI", 9, "bold"),
            bg=t["bg_dark"],
            fg=t["misora_pink"],
            anchor="w",
        ).pack(side="left")
        self._bind_mousewheel_recursive(hdr)
        return hdr

    def _get_group_rows(self, group_key: str) -> List[Dict[str, Any]]:
        if group_key == "metadata":
            return self._metadata_rows
        if group_key == "actors":
            return self._actor_rows
        if group_key == "dialogue":
            return self._rows
        return []

    def _make_tristate_group_header(self, title: str, group_key: str, t: dict) -> tk.Frame:
        """Build a section header with a single-visual tri-state Select All ttk.Button (Q-07)."""
        hdr = tk.Frame(self.rows_frame, bg=t["bg_dark"], padx=8, pady=4)
        hdr.pack(fill="x", padx=4, pady=(6, 2))
        tk.Label(
            hdr,
            text=title,
            font=("Segoe UI", 9, "bold"),
            bg=t["bg_dark"],
            fg=t["misora_pink"],
            anchor="w",
        ).pack(side="left")

        none_ico = self._group_select_icons.get("none")
        btn_group_sel = ttk.Button(
            hdr,
            text="Select All",
            image=none_ico if none_ico else "",
            compound="none" if none_ico else "left",
            style="Small.TButton",
            width=3 if none_ico else 14,
            command=lambda gk=group_key: self._on_group_select_all(gk),
        )
        setattr(btn_group_sel, "_state_icons", dict(self._group_select_icons))
        btn_group_sel.pack(side="right", padx=(4, 2))
        create_tooltip(
            btn_group_sel,
            "No items selected — click to select all eligible rows in group (all filters)",
        )
        self._group_select_buttons[group_key] = btn_group_sel
        self._group_select_states[group_key] = "none"
        self._bind_mousewheel_recursive(hdr)
        return hdr

