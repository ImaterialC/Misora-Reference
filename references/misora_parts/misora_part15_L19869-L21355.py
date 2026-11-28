# misora.py PART 15/17 | ORIG L19869-L21355/24004 | SHA:cae07e6eef41
# SYMS: L19869:SupportMeDialog._hex_to_rgb, L19879:SupportMeDialog._open_external_url, L19883:SupportMeDialog._init_gif_player, L19898:SupportMeDialog._render_static_fallback, L19918:SupportMeDialog._render_gif_frame, L19959:SupportMeDialog._advance_gif_frame, L19971:SupportMeDialog._close_gif_handle, L19985:SupportMeDialog._cleanup_resources, L19999:SupportMeDialog.close, L20007:SupportMeDialog.destroy, L20015:class ScriptPastePreviewDialog, L20018:ScriptPastePreviewDialog.__init__, L20077:ScriptPastePreviewDialog._build_ui, L20221:ScriptPastePreviewDialog._populate_tree, L20275:ScriptPastePreviewDialog.on_apply, L20283:ScriptPastePreviewDialog.on_cancel, L20292:class AutoWordWrapDialog, L20295:AutoWordWrapDialog.__init__, L20332:AutoWordWrapDialog._build_ui, L20427:AutoWordWrapDialog._on_apply, L20436:AutoWordWrapDialog._on_close, L20447:class ImportFromXUATDialog, L20455:ImportFromXUATDialog.__init__, L20504:ImportFromXUATDialog._build_ui, L20645:ImportFromXUATDialog._refresh_archive_optout_warning, L20655:ImportFromXUATDialog._on_rows_configure, L20659:ImportFromXUATDialog._on_canvas_configure, L20663:ImportFromXUATDialog._on_outer_mousewheel, L20668:ImportFromXUATDialog._on_reload_index, L20696:ImportFromXUATDialog._get_immutable_jp_key, L20708:ImportFromXUATDialog._norm_file_str, L20717:ImportFromXUATDialog._get_current_doc_revision, L20724:ImportFromXUATDialog._capture_doc_identity, L20737:ImportFromXUATDialog._validate_document_identity, L20756:ImportFromXUATDialog._bind_mousewheel_recursive, L20768:ImportFromXUATDialog._build_section_header, L20782:ImportFromXUATDialog._get_group_rows, L20791:ImportFromXUATDialog._make_tristate_group_header, L20825:ImportFromXUATDialog._on_group_select_all, L20844:ImportFromXUATDialog._update_group_header_state, L20897:ImportFromXUATDialog._create_paired_box_row, L21163:ImportFromXUATDialog._populate_rows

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

    def _on_group_select_all(self, group_key: str) -> None:
        """Toggle all eligible unlocked/matched rows in a group in O(1) header update (Q-07)."""
        current_state = self._group_select_states.get(group_key, "none")
        rows = self._get_group_rows(group_key)
        # "partial" or "all" -> deselect all (var_skip=True); "none" -> select all (var_skip=False)
        target_skip = current_state != "none"

        self._bulk_updating_group = True
        try:
            for row_dict in rows:
                if row_dict.get("is_locked", False):
                    continue
                if not row_dict.get("candidates"):
                    continue
                row_dict["var_skip"].set(target_skip)
        finally:
            self._bulk_updating_group = False
        self._update_group_header_state(group_key)

    def _update_group_header_state(self, group_key: str) -> None:
        """Recompute tri-state indicator ('none' / 'partial' / 'all') for a group header (Q-07 / Q-15)."""
        rows = self._get_group_rows(group_key)
        eligible = [r for r in rows if not r.get("is_locked", False) and r.get("candidates")]
        btn = self._group_select_buttons.get(group_key)
        if not eligible:
            self._group_select_states[group_key] = "none"
            if btn is not None and btn.winfo_exists():
                ico = self._group_select_icons.get("none")
                btn.configure(
                    text="Select All",
                    image=ico if ico else "",
                    compound="none" if ico else "left",
                    width=3 if ico else 14,
                    state="disabled",
                )
                tip = getattr(btn, "_tooltip", None)
                if tip is not None and hasattr(tip, "set_text"):
                    tip.set_text("No eligible items in group (all filters)")
            return
        selected = sum(1 for r in eligible if not r["var_skip"].get())
        if selected == 0:
            state_str, label, tip_text = (
                "none",
                "Select All",
                "No items selected — click to select all eligible rows in group (all filters)",
            )
        elif selected == len(eligible):
            state_str, label, tip_text = (
                "all",
                "Deselect All",
                "All eligible items selected — click to deselect all eligible rows in group (all filters)",
            )
        else:
            state_str, label, tip_text = (
                "partial",
                "Some selected",
                "Some selected (partially selected) — click to deselect all eligible rows in group (all filters)",
            )
        self._group_select_states[group_key] = state_str
        if btn is not None and btn.winfo_exists():
            ico = self._group_select_icons.get(state_str)
            btn.configure(
                text=label,
                image=ico if ico else "",
                compound="none" if ico else "left",
                width=3 if ico else 14,
                state="normal",
            )
            tip = getattr(btn, "_tooltip", None)
            if tip is not None and hasattr(tip, "set_text"):
                tip.set_text(tip_text)

    def _create_paired_box_row(
        self,
        *,
        row_list: List[Dict[str, Any]],
        header_text: str,
        left_label: str,
        right_label: str,
        left_text: str,
        lookup: XuatLookupResult,
        cand_idx: int,
        lines: int,
        is_locked: bool,
        lock_badge: str = "",
        show_scope: bool = False,
        norm_key: str = "",
        wrap_mode: str = "none",
        group_key: Optional[str] = None,
        extra_data: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Shared builder for Metadata (1x54d / multi-line Synopsis), Unique Actor (1x54d), and Dialogue (3x54d) rows."""
        t = self.app.theme
        fg_panel = best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff")
        fg_editor = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        fg_muted = t["fg_muted"]
        is_synopsis = bool(extra_data and extra_data.get("field") == "summary")

        measure_font = self.app._get_dialogue_measure_font()
        safe_w = self.app._get_54d_reference_safe_w()
        line_h = max(14, int(measure_font.metrics("linespace")))
        box_px_w = safe_w + 10
        box_px_h = line_h * lines + 8

        row_bg = t["bg_dark"] if is_locked else t["bg_panel"]
        card = tk.Frame(
            self.rows_frame,
            bg=row_bg,
            bd=1,
            relief="solid",
            highlightbackground=t["border"],
            highlightthickness=1,
            padx=8,
            pady=6,
        )
        card.pack(fill="x", padx=6, pady=4)

        hdr = tk.Frame(card, bg=row_bg)
        hdr.pack(fill="x", pady=(0, 4))

        tk.Label(
            hdr,
            text=header_text,
            font=("Segoe UI", 9, "bold"),
            bg=row_bg,
            fg=fg_muted if is_locked else t["misora_pink"],
        ).pack(side="left")

        if lock_badge:
            tk.Label(
                hdr,
                text=lock_badge,
                font=("Segoe UI", 8, "bold"),
                bg=row_bg,
                fg=fg_muted,
            ).pack(side="left", padx=(8, 4))

        var_skip = tk.BooleanVar(master=self, value=is_locked)
        cb_skip = tk.Checkbutton(
            hdr,
            text="Skip",
            variable=var_skip,
            state="disabled" if is_locked else "normal",
            bg=row_bg,
            fg=fg_muted if is_locked else fg_panel,
            disabledforeground=fg_muted,
            selectcolor=t["bg_dark"],
            activebackground=row_bg,
            activeforeground=fg_panel,
        )
        cb_skip.pack(side="right")
        create_tooltip(cb_skip, "Skip Row — Keep current story text instead of importing this row's XUAT value")

        prov_text = lookup.candidates[cand_idx].provenance if lookup.candidates else "No XUAT match"
        lbl_provenance = tk.Label(
            hdr,
            text=prov_text,
            font=("Consolas", 8),
            bg=row_bg,
            fg=fg_muted,
        )
        lbl_provenance.pack(side="right", padx=(6, 8))

        lbl_dup_counter = tk.Label(hdr, text="", font=("Segoe UI", 8, "bold"), bg=row_bg, fg=t["accent_blue"])
        var_scope = tk.StringVar(master=self, value="This Box")
        r_idx = len(row_list)
        scope_cmb: Optional[ttk.Combobox] = None
        btn_prev: Optional[ttk.Button] = None
        btn_next: Optional[ttk.Button] = None

        if len(lookup.candidates) > 1:
            if show_scope:
                scope_cmb = ttk.Combobox(
                    hdr,
                    textvariable=var_scope,
                    values=("This Box", "This Story", "Global"),
                    state="readonly",
                    width=10,
                )
                scope_cmb.pack(side="right", padx=(4, 4))
                scope_cmb.bind(
                    "<<ComboboxSelected>>",
                    lambda _e, idx_ref=r_idx: self._apply_conflict_scope(idx_ref),
                )
                create_tooltip(scope_cmb, "Duplicate Resolution Scope — Apply chosen candidate to This Box, This Story, or Global")
            btn_next = ttk.Button(
                hdr,
                text="▶",
                width=2,
                style="Small.TButton",
                command=lambda rl=row_list, idx_ref=r_idx, sc=show_scope: self._step_section_candidate(rl, idx_ref, 1, apply_scope=sc),
            )
            btn_next.pack(side="right", padx=(1, 2))
            create_tooltip(btn_next, "Next Candidate — Cycle to the next matching XUAT translation")
            lbl_dup_counter.config(text=f"{cand_idx + 1}/{len(lookup.candidates)}")
            lbl_dup_counter.pack(side="right", padx=2)
            btn_prev = ttk.Button(
                hdr,
                text="◀",
                width=2,
                style="Small.TButton",
                command=lambda rl=row_list, idx_ref=r_idx, sc=show_scope: self._step_section_candidate(rl, idx_ref, -1, apply_scope=sc),
            )
            btn_prev.pack(side="right", padx=(2, 1))
            create_tooltip(btn_prev, "Previous Candidate — Cycle to the previous matching XUAT translation")

        pair_frame = tk.Frame(card, bg=row_bg)
        pair_frame.pack(fill="x")

        left_col = tk.Frame(pair_frame, bg=row_bg)
        left_col.pack(side="left", padx=(0, 8))
        left_hdr = tk.Frame(left_col, bg=row_bg)
        left_hdr.pack(fill="x")
        tk.Label(left_hdr, text=left_label, font=("Segoe UI", 8), bg=row_bg, fg=fg_muted).pack(side="left")
        left_m = self.app._measure_dialogue_metrics(left_text)
        left_ov_badge = (
            ""
            if is_synopsis
            else (("▼" if (lines >= 3 and left_m["has_line_overflow"]) else "") + (
                "▶" if left_m["has_width_overflow"] else ""
            ))
        )
        lbl_left_overflow = tk.Label(
            left_hdr, text=left_ov_badge, font=("Segoe UI", 8, "bold"), bg=row_bg, fg=t["accent_yellow"]
        )
        lbl_left_overflow.pack(side="right")

        left_wrap = tk.Frame(left_col, width=box_px_w, height=box_px_h, bg=t["bg_editor"], bd=1, relief="solid")
        left_wrap.pack_propagate(False)
        left_wrap.pack()

        txt_left = tk.Text(
            left_wrap,
            font=measure_font,
            height=lines,
            width=50,
            wrap=wrap_mode,
            bg=t["bg_dark"] if is_locked else t["bg_editor"],
            fg=fg_muted if is_locked else fg_editor,
            bd=0,
            highlightthickness=0,
            padx=3,
            pady=2,
        )
        txt_left.insert("1.0", left_text)
        txt_left.config(state="disabled")
        txt_left.pack(fill="both", expand=True)

        right_col = tk.Frame(pair_frame, bg=row_bg)
        right_col.pack(side="left")
        right_hdr = tk.Frame(right_col, bg=row_bg)
        right_hdr.pack(fill="x")
        tk.Label(right_hdr, text=right_label, font=("Segoe UI", 8), bg=row_bg, fg=fg_muted).pack(side="left")

        right_text = lookup.candidates[cand_idx].value if lookup.candidates else ""
        right_m = self.app._measure_dialogue_metrics(right_text)
        right_ov_badge = (
            ""
            if is_synopsis
            else (("▼" if (lines >= 3 and right_m["has_line_overflow"]) else "") + (
                "▶" if right_m["has_width_overflow"] else ""
            ))
        )
        lbl_right_overflow = tk.Label(
            right_hdr, text=right_ov_badge, font=("Segoe UI", 8, "bold"), bg=row_bg, fg=t["accent_yellow"]
        )
        lbl_right_overflow.pack(side="right")

        right_wrap = tk.Frame(right_col, width=box_px_w, height=box_px_h, bg=t["bg_editor"], bd=1, relief="solid")
        right_wrap.pack_propagate(False)
        right_wrap.pack()

        txt_right = tk.Text(
            right_wrap,
            font=measure_font,
            height=lines,
            width=50,
            wrap=wrap_mode,
            bg=t["bg_dark"] if is_locked else t["bg_editor"],
            fg=fg_muted if is_locked else fg_editor,
            bd=0,
            highlightthickness=0,
            padx=3,
            pady=2,
        )
        txt_right.insert("1.0", right_text)
        txt_right.config(state="disabled")
        txt_right.pack(fill="both", expand=True)

        self._bind_paired_box_events(
            txt_left,
            is_synopsis or (lines >= 3 and left_m["has_line_overflow"]),
            False if is_synopsis else left_m["has_width_overflow"],
        )
        self._bind_paired_box_events(
            txt_right,
            is_synopsis or (lines >= 3 and right_m["has_line_overflow"]),
            False if is_synopsis else right_m["has_width_overflow"],
        )
        # Propagate MouseWheel across all non-Text descendants (tk.Text skipped intentionally)
        self._bind_mousewheel_recursive(card)

        if group_key:
            def _on_skip_changed(*_args, gk: str = group_key) -> None:
                if not self._bulk_updating_group:
                    self._update_group_header_state(gk)

            var_skip.trace_add("write", _on_skip_changed)

        row_dict: Dict[str, Any] = {
            "norm_key": norm_key,
            "group_key": group_key,
            "status": lookup.status,
            "candidates": lookup.candidates,
            "cand_idx": cand_idx,
            "is_locked": is_locked,
            "var_skip": var_skip,
            "cb_skip": cb_skip,
            "var_scope": var_scope,
            "scope_cmb": scope_cmb,
            "btn_prev": btn_prev,
            "btn_next": btn_next,
            "lines": lines,
            "frame": card,
            "left_wrap": left_wrap,
            "right_wrap": right_wrap,
            "txt_left": txt_left,
            "txt_right": txt_right,
            "lbl_left_overflow": lbl_left_overflow,
            "lbl_right_overflow": lbl_right_overflow,
            "lbl_provenance": lbl_provenance,
            "lbl_dup_counter": lbl_dup_counter,
        }
        if extra_data:
            row_dict.update(extra_data)
        row_list.append(row_dict)
        return row_dict

    def _populate_rows(self) -> None:
        for child in self.rows_frame.winfo_children():
            child.destroy()
        self._rows.clear()
        self._metadata_rows.clear()
        self._actor_rows.clear()
        self._group_select_buttons.clear()
        self._group_select_states.clear()
        self._lbl_empty_state = None
        self._focused_box_widget = None

        doc = self.app.current_doc
        t = self.app.theme
        if not doc or not doc.boxes:
            fg_muted = t.get("fg_muted", "#aaaaaa")
            lbl_empty = tk.Label(
                self.rows_frame,
                text="No dialogue boxes found in the active document.",
                font=("Segoe UI", 10),
                bg=t["bg_dark"],
                fg=fg_muted,
                pady=24,
            )
            lbl_empty.pack(fill="x", padx=12, pady=12)
            lbl_empty.bind("<MouseWheel>", self._on_outer_mousewheel)
            self._lbl_empty_state = lbl_empty
            self._on_rows_configure()
            return

        self._capture_doc_identity(doc)

        orig_map = getattr(self.app, "_original_jp_by_uid", {})
        stats = analyze_story_matches(doc, orig_map, self.xuat_index)
        self.lbl_summary.config(
            text=(
                f"Dialogue: {stats['dialogue_matched']}/{stats['dialogue_total']} matched "
                f"({stats['dialogue_duplicates']} duplicates, {stats['dialogue_missing']} missing)  |  "
                f"Speakers: {stats['speaker_matched']}/{stats['speaker_total']} matched "
                f"({stats['speaker_missing']} missing)  |  "
                f"Scanned: {getattr(self.xuat_index, 'files_scanned', len(self.xuat_index.files_indexed))}  |  "
                f"Indexed: {len(self.xuat_index.files_indexed)}"
                + (f"  |  Skipped: {len(self.xuat_index.skipped_files)}" if getattr(self.xuat_index, "skipped_files", None) else "")
                + f"  |  Entries: {getattr(self.xuat_index, 'entries_read', self.xuat_index.entry_count)} "
                f"(Unique: {getattr(self.xuat_index, 'unique_keys', len(self.xuat_index._norm_stripped_map))}, "
                f"Dup: {getattr(self.xuat_index, 'duplicate_entries', 0)})"
            )
        )

        chip_counts = {
            "all": stats["dialogue_total"],
            "duplicates": stats["dialogue_duplicates"],
            "missing": stats["dialogue_missing"],
            "matched": stats["dialogue_matched"],
        }
        chip_names = {"all": "All", "duplicates": "Duplicates", "missing": "Missing", "matched": "Matched"}
        for k, btn in self._filter_buttons.items():
            btn.config(text=f"{chip_names[k]} ({chip_counts[k]})")

        # Section 1: Metadata (Title & Subtitle 1x54d + Multi-line Synopsis using 4-tuple lookup; Q-08)
        meta = doc.get_metadata() if callable(getattr(doc, "get_metadata", None)) else {}
        orig_meta_map = getattr(self.app, "_original_metadata_by_path", {})
        norm_fp = self._norm_file_str(self.app.current_file_path)
        orig_meta = orig_meta_map.get(norm_fp, {})
        meta_fields: List[Tuple[str, str, str, str]] = []
        if meta.get("title"):
            meta_fields.append(("title", "Title (Box 0 Metadata)", meta["title"], meta["title"]))
        if meta.get("subtitle"):
            meta_fields.append(("subtitle", "Subtitle / Outline (Box 0 Metadata)", meta["subtitle"], meta["subtitle"]))
        current_summary = meta.get("summary", "") or ""
        original_jp_summary = orig_meta.get("summary", "") or ""
        synopsis_key = original_jp_summary or current_summary
        if synopsis_key:
            meta_fields.append(("summary", "Synopsis (Box 0 Metadata)", current_summary, synopsis_key))
        if meta_fields:
            self._make_tristate_group_header(
                "Story Metadata (Title, Subtitle: 1-line × 54d; Synopsis: multi-line)",
                "metadata",
                t,
            )
            for m_field, m_label, m_display, m_lookup_key in meta_fields:
                m_lookup = self.xuat_index.lookup_candidates(m_lookup_key)
                is_syn = (m_field == "summary")
                self._create_paired_box_row(
                    row_list=self._metadata_rows,
                    header_text=m_label,
                    left_label="Current Metadata",
                    right_label="XUAT Match",
                    left_text=m_display,
                    lookup=m_lookup,
                    cand_idx=0,
                    lines=5 if is_syn else 1,
                    is_locked=False,
                    norm_key=normalize_xuat_key(m_lookup_key, strip_ngui=True),
                    wrap_mode="word" if is_syn else "none",
                    group_key="metadata",
                    extra_data={"field": m_field, "orig_value": m_display},
                )
            self._update_group_header_state("metadata")

        # Section 2: Unique Actors / Speakers (1-line x 54d)
        speaker_boxes: Dict[str, List[int]] = {}
        for b_idx, box in enumerate(doc.boxes):
            if box.speaker:
                speaker_boxes.setdefault(box.speaker, []).append(b_idx)
        if speaker_boxes:
            self._make_tristate_group_header(
                "Unique Actors / Speakers (1-line × 54d — Locked boxes skipped automatically)",
                "actors",
                t,
            )
            for sp_name, b_indices in speaker_boxes.items():
                sp_lookup = self.xuat_index.lookup_candidates(sp_name)
                locked_indices = [i for i in b_indices if self.app.is_box_locked(i)]
                unlocked_indices = [i for i in b_indices if not self.app.is_box_locked(i)]
                all_locked = len(unlocked_indices) == 0
                lock_badge = ""
                if all_locked:
                    lock_badge = f"🔒 All {len(b_indices)} box(es) locked"
                elif locked_indices:
                    lock_badge = f"🔒 {len(locked_indices)}/{len(b_indices)} locked (will skip)"
                self._create_paired_box_row(
                    row_list=self._actor_rows,
                    header_text=f"Actor: {sp_name} ({len(b_indices)} box{'es' if len(b_indices) != 1 else ''})",
                    left_label="Story Speaker",
                    right_label="XUAT Actor Match",
                    left_text=sp_name,
                    lookup=sp_lookup,
                    cand_idx=0,
                    lines=1,
                    is_locked=all_locked,
                    lock_badge=lock_badge,
                    norm_key=normalize_xuat_key(sp_name, strip_ngui=True),
                    group_key="actors",
                    extra_data={
                        "orig_speaker": sp_name,
                        "box_indices": tuple(b_indices),
                        "unlocked_indices": tuple(unlocked_indices),
                        "locked_indices": tuple(locked_indices),
                    },
                )
            self._update_group_header_state("actors")

        # Section 3: Ordinary Dialogue (3-line x 54d; Box 0 excluded)
        self._make_tristate_group_header("Dialogue Boxes (3-line × 54d)", "dialogue", t)
        global_overrides = getattr(self.app, "_xuat_global_choice_overrides", {})

        for idx, box in enumerate(doc.boxes):
            b_uid = _get_box_uid(box)
            jp_key = self._get_immutable_jp_key(idx, box)
            norm_k = normalize_xuat_key(jp_key, strip_ngui=True)
            lookup = self.xuat_index.lookup_candidates(jp_key)
            is_locked = self.app.is_box_locked(idx)

            cand_idx = 0
            if lookup.candidates and norm_k in global_overrides:
                pref_val = global_overrides[norm_k]
                for ci, cand in enumerate(lookup.candidates):
                    if cand.value == pref_val:
                        cand_idx = ci
                        break

            spk_label = box.speaker if box.speaker else "(Narration)"
            self._create_paired_box_row(
                row_list=self._rows,
                header_text=f"Box #{idx + 1:03d} — {spk_label}",
                left_label="Story (JP / Current)",
                right_label="XUAT Match",
                left_text=jp_key,
                lookup=lookup,
                cand_idx=cand_idx,
                lines=3,
                is_locked=is_locked,
                lock_badge="🔒 Locked (Auto-Skip)" if is_locked else "",
                show_scope=True,
                norm_key=norm_k,
                group_key="dialogue",
                extra_data={"box_idx": idx, "box_uid": b_uid},
            )
        self._update_group_header_state("dialogue")

        # Filter zero-match placeholder label (bound explicitly to _on_outer_mousewheel)
        self._lbl_empty_state = tk.Label(
            self.rows_frame,
            text="No dialogue rows match the selected filter.",
            font=("Segoe UI", 9, "italic"),
            bg=t["bg_dark"],
            fg=t.get("fg_muted", "#aaaaaa"),
            pady=12,
        )
        self._lbl_empty_state.bind("<MouseWheel>", self._on_outer_mousewheel)

        self._set_filter(self._active_filter)

