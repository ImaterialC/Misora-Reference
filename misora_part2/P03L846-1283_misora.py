class NguiColorPickerPopup(tk.Toplevel):
    """Mini texture-editor style Color Picker & Gradient Builder with Screen Eyedropper."""

    SV_W = 180
    SV_H = 140
    HUE_W = 20
    HUE_H = 140

    def __init__(
        self,
        parent: "MisoraApp",
        primary_hex: str = "#7b42bc",
        secondary_hex: str = "#ff7da7",
    ):
        super().__init__(parent)
        self.app = parent
        self.theme = parent.theme
        self.title(f"NGUI Color & Gradient Picker (v{__version__})")
        self.configure(bg=self.theme["bg_panel"])
        self.transient(parent)

        try:
            self.stop_colors: List[str] = [
                primary_hex.lower() if HEX_COLOR_RE.match(primary_hex) else "#7b42bc",
                secondary_hex.lower() if HEX_COLOR_RE.match(secondary_hex) else "#ff7da7",
            ]
            self.active_stop: int = 0
            self._eyedropper_active: bool = False
            self._eyedropper_after_id: Optional[str] = None
            self._mouse_was_down: bool = False

            r = int(self.stop_colors[0][1:3], 16) / 255.0
            g = int(self.stop_colors[0][3:5], 16) / 255.0
            b = int(self.stop_colors[0][5:7], 16) / 255.0
            self._h, self._s, self._v = colorsys.rgb_to_hsv(r, g, b)

            self._sv_photo: Any = None
            self._hue_photo: Any = None
            self._grad_photo: Any = None

            self._build_ui()
            self._render_hue_bar()
            self._render_sv_map()
            self._sync_ui_from_hsv()

            self.update_idletasks()
            req_w = max(420, self.winfo_reqwidth())
            req_h = max(340, self.winfo_reqheight())
            px = parent.winfo_rootx() + (parent.winfo_width() // 2) - (req_w // 2)
            py = parent.winfo_rooty() + (parent.winfo_height() // 2) - (req_h // 2)
            self.geometry(f"{req_w}x{req_h}+{max(20, px)}+{max(20, py)}")
            self.minsize(req_w, req_h)
            self.resizable(False, False)
            self.app.logger.info("UI / Theme / Config", f"NguiColorPickerPopup initialized ({req_w}x{req_h})")
        except Exception:
            import traceback
            err = traceback.format_exc()
            try:
                self.app.logger.exception(f"NguiColorPickerPopup initialization failed:\n{err}")
            except Exception:
                pass
            messagebox.showerror("Color Picker Init Error", err)
            raise

        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self.bind("<Escape>", self._on_escape)

    def _build_ui(self) -> None:
        t = self.theme
        accent_fg = best_contrast_fg(t["misora_pink"])
        accent_hover_fg = best_contrast_fg(t["misora_pink_hover"])
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        stop_bar = tk.Frame(self, bg=t["bg_panel"])
        stop_bar.pack(fill="x", padx=12, pady=(10, 6))

        tk.Label(
            stop_bar,
            text="Target Stop:",
            font=("Segoe UI", 9, "bold"),
            bg=t["bg_panel"],
            fg=best_contrast_fg(t["bg_panel"], t["fg_text"], "#ffffff"),
        ).pack(side="left", padx=(0, 6))

        self.btn_stop0 = tk.Button(
            stop_bar,
            text="1: Primary / Top",
            font=("Segoe UI", 8, "bold"),
            relief="solid",
            bd=1,
            cursor="hand2",
            command=lambda: self._select_stop(0),
        )
        self.btn_stop0.pack(side="left", padx=(0, 4))

        self.btn_stop1 = tk.Button(
            stop_bar,
            text="2: Gradient Bottom",
            font=("Segoe UI", 8, "bold"),
            relief="solid",
            bd=1,
            cursor="hand2",
            command=lambda: self._select_stop(1),
        )
        self.btn_stop1.pack(side="left")

        map_row = tk.Frame(self, bg=t["bg_panel"])
        map_row.pack(fill="x", padx=12, pady=4)

        self.canvas_sv = tk.Canvas(
            map_row,
            width=self.SV_W,
            height=self.SV_H,
            bd=1,
            relief="solid",
            highlightthickness=0,
            cursor="crosshair",
        )
        self.canvas_sv.pack(side="left")
        self.canvas_sv.bind("<Button-1>", self._on_sv_drag)
        self.canvas_sv.bind("<B1-Motion>", self._on_sv_drag)

        self.canvas_hue = tk.Canvas(
            map_row,
            width=self.HUE_W,
            height=self.HUE_H,
            bd=1,
            relief="solid",
            highlightthickness=0,
            cursor="sb_v_double_arrow",
        )
        self.canvas_hue.pack(side="left", padx=(8, 10))
        self.canvas_hue.bind("<Button-1>", self._on_hue_drag)
        self.canvas_hue.bind("<B1-Motion>", self._on_hue_drag)

        side_col = tk.Frame(map_row, bg=t["bg_panel"])
        side_col.pack(side="left", fill="y")

        swatch_pair = tk.Frame(side_col, bg=t["bg_panel"])
        swatch_pair.pack(fill="x", pady=(0, 6))

        self.lbl_swatch_active = tk.Label(
            swatch_pair,
            width=7,
            height=2,
            bg=self.stop_colors[0],
            relief="solid",
            bd=1,
        )
        self.lbl_swatch_active.pack(side="left")

        self.canvas_grad_preview = tk.Canvas(
            swatch_pair,
            width=46,
            height=34,
            bd=1,
            relief="solid",
            highlightthickness=0,
        )
        self.canvas_grad_preview.pack(side="left", padx=(6, 0))

        hex_row = tk.Frame(side_col, bg=t["bg_panel"])
        hex_row.pack(fill="x", pady=2)
        tk.Label(hex_row, text="Hex:", font=("Segoe UI", 8, "bold"), bg=t["bg_panel"], fg=t["fg_muted"]).pack(side="left")
        self.var_hex = tk.StringVar(master=self, value=self.stop_colors[0].upper())
        ent_hex = tk.Entry(
            hex_row,
            textvariable=self.var_hex,
            width=9,
            font=("Consolas", 9, "bold"),
            bg=t["bg_editor"],
            fg=editor_fg,
            insertbackground=t["misora_pink"],
            bd=1,
            relief="solid",
            highlightthickness=0,
        )
        ent_hex.pack(side="right")
        ent_hex.bind("<Return>", self._on_hex_entry_commit)
        ent_hex.bind("<FocusOut>", self._on_hex_entry_commit)

        self.lbl_rgb = tk.Label(
            side_col,
            text="RGB: 123, 66, 188",
            font=("Consolas", 8),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
            anchor="w",
        )
        self.lbl_rgb.pack(fill="x", pady=(2, 6))

        self.btn_eyedropper = tk.Button(
            side_col,
            text="💧 Eyedropper",
            font=("Segoe UI", 8, "bold"),
            bg=t["bg_editor"],
            fg=editor_fg,
            activebackground=t["highlight_bg"],
            activeforeground=best_contrast_fg(t["highlight_bg"]),
            relief="solid",
            bd=1,
            padx=6,
            pady=3,
            cursor="hand2",
            command=self._toggle_eyedropper,
        )
        self.btn_eyedropper.pack(fill="x")

        self.lbl_eye_hint = tk.Label(
            side_col,
            text="",
            font=("Segoe UI", 7),
            bg=t["bg_panel"],
            fg=t["accent_blue"],
            wraplength=112,
            justify="left",
        )
        self.lbl_eye_hint.pack(fill="x", pady=(3, 0))

        sw_frame = tk.Frame(self, bg=t["bg_panel"])
        sw_frame.pack(fill="x", padx=12, pady=(6, 4))
        tk.Label(
            sw_frame,
            text="Quick Swatches:",
            font=("Segoe UI", 8),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
        ).pack(side="left", padx=(0, 6))

        for _name, hex_c in PRICONNE_SWATCHES:
            sb = tk.Button(
                sw_frame,
                width=2,
                height=1,
                bg=hex_c,
                activebackground=hex_c,
                relief="solid",
                bd=1,
                cursor="hand2",
                command=lambda c=hex_c: self._set_color_hex(c),
            )
            sb.pack(side="left", padx=1)

        act_bar = tk.Frame(self, bg=t["bg_panel"])
        act_bar.pack(fill="x", padx=12, pady=(8, 12))

        self.btn_insert_single = tk.Button(
            act_bar,
            text=f"Insert [{self.stop_colors[0][1:].upper()}]",
            font=("Segoe UI", 9, "bold"),
            bg=t["misora_pink"],
            fg=accent_fg,
            activebackground=t["misora_pink_hover"],
            activeforeground=accent_hover_fg,
            relief="flat",
            padx=10,
            pady=4,
            cursor="hand2",
            command=self._commit_single_color,
        )
        self.btn_insert_single.pack(side="left", padx=(0, 6))

        self.btn_insert_grad = tk.Button(
            act_bar,
            text="Insert Gradient [1-2]",
            font=("Segoe UI", 9, "bold"),
            bg=t["bg_editor"],
            fg=editor_fg,
            activebackground=t["highlight_bg"],
            activeforeground=best_contrast_fg(t["highlight_bg"]),
            relief="solid",
            bd=1,
            padx=10,
            pady=4,
            cursor="hand2",
            command=self._commit_gradient_color,
        )
        self.btn_insert_grad.pack(side="left")

        ttk.Button(act_bar, text="Close", style="TButton", command=self._on_close).pack(side="right")

    def _select_stop(self, stop_idx: int) -> None:
        self.active_stop = stop_idx
        hex_c = self.stop_colors[stop_idx]
        r = int(hex_c[1:3], 16) / 255.0
        g = int(hex_c[3:5], 16) / 255.0
        b = int(hex_c[5:7], 16) / 255.0
        self._h, self._s, self._v = colorsys.rgb_to_hsv(r, g, b)
        self._render_sv_map()
        self._sync_ui_from_hsv()

    def _render_hue_bar(self) -> None:
        w, h = self.HUE_W, self.HUE_H
        if Image is not None and ImageTk is not None:
            raw = bytearray(w * h * 3)
            h_denom = max(1, h - 1)
            idx = 0
            for y in range(h):
                hue = y / h_denom
                r, g, b = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
                rb = int(r * 255)
                gb = int(g * 255)
                bb = int(b * 255)
                for _ in range(w):
                    raw[idx] = rb
                    raw[idx + 1] = gb
                    raw[idx + 2] = bb
                    idx += 3
            im = Image.frombytes("RGB", (w, h), bytes(raw))
            img = ImageTk.PhotoImage(im, master=self)
        else:
            img = tk.PhotoImage(master=self, width=w, height=h)
            rows: List[str] = []
            for y in range(h):
                hue = y / max(1, h - 1)
                r, g, b = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
                hx = f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}"
                rows.append("{" + " ".join([hx] * w) + "}")
            img.put(" ".join(rows))
        self._hue_photo = img
        self.canvas_hue.image = img
        self.canvas_hue.delete("all")
        self.canvas_hue.create_image(0, 0, anchor="nw", image=img)

    def _render_sv_map(self) -> None:
        w, h = self.SV_W, self.SV_H
        hue = self._h
        if Image is not None and ImageTk is not None:
            raw = bytearray(w * h * 3)
            w_denom = max(1, w - 1)
            h_denom = max(1, h - 1)
            idx = 0
            for y in range(h):
                v = 1.0 - (y / h_denom)
                for x in range(w):
                    s = x / w_denom
                    r, g, b = colorsys.hsv_to_rgb(hue, s, v)
                    raw[idx] = int(r * 255)
                    raw[idx + 1] = int(g * 255)
                    raw[idx + 2] = int(b * 255)
                    idx += 3
            im = Image.frombytes("RGB", (w, h), bytes(raw))
            img = ImageTk.PhotoImage(im, master=self)
        else:
            img = tk.PhotoImage(master=self, width=w, height=h)
            rows = []
            w_denom = max(1, w - 1)
            h_denom = max(1, h - 1)
            for y in range(h):
                v = 1.0 - (y / h_denom)
                row_colors: List[str] = []
                for x in range(w):
                    s = x / w_denom
                    r, g, b = colorsys.hsv_to_rgb(hue, s, v)
                    row_colors.append(f"#{int(r * 255):02x}{int(g * 255):02x}{int(b * 255):02x}")
                rows.append("{" + " ".join(row_colors) + "}")
            img.put(" ".join(rows))
        self._sv_photo = img
        self.canvas_sv.image = img
        self.canvas_sv.delete("all")
        self.canvas_sv.create_image(0, 0, anchor="nw", image=img)

    def _render_gradient_preview(self) -> None:
        w, h = 46, 34
        c1, c2 = self.stop_colors[0], self.stop_colors[1]
        r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
        r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
        if Image is not None and ImageTk is not None:
            raw = bytearray(w * h * 3)
            denom = max(1, h - 1)
            idx = 0
            for y in range(h):
                t = y / denom
                r = int(r1 + (r2 - r1) * t)
                g = int(g1 + (g2 - g1) * t)
                b = int(b1 + (b2 - b1) * t)
                for _ in range(w):
                    raw[idx] = r
                    raw[idx + 1] = g
                    raw[idx + 2] = b
                    idx += 3
            im = Image.frombytes("RGB", (w, h), bytes(raw))
            img = ImageTk.PhotoImage(im, master=self)
        else:
            img = tk.PhotoImage(master=self, width=w, height=h)
            rows = []
            denom = max(1, h - 1)
            for y in range(h):
                t = y / denom
                r = int(r1 + (r2 - r1) * t)
                g = int(g1 + (g2 - g1) * t)
                b = int(b1 + (b2 - b1) * t)
                hx = f"#{r:02x}{g:02x}{b:02x}"
                rows.append("{" + " ".join([hx] * w) + "}")
            img.put(" ".join(rows))
        self._grad_photo = img
        self.canvas_grad_preview.image = img
        self.canvas_grad_preview.delete("all")
        self.canvas_grad_preview.create_image(0, 0, anchor="nw", image=img)

    def _sync_ui_from_hsv(self) -> None:
        t = self.theme
        r_f, g_f, b_f = colorsys.hsv_to_rgb(self._h, self._s, self._v)
        r_i, g_i, b_i = int(round(r_f * 255)), int(round(g_f * 255)), int(round(b_f * 255))
        hex_c = f"#{r_i:02x}{g_i:02x}{b_i:02x}"
        self.stop_colors[self.active_stop] = hex_c

        cx = int(round(self._s * (self.SV_W - 1)))
        cy = int(round((1.0 - self._v) * (self.SV_H - 1)))
        self.canvas_sv.delete("cursor")
        ring_color = best_contrast_fg(hex_c)
        self.canvas_sv.create_oval(cx - 5, cy - 5, cx + 5, cy + 5, outline=ring_color, width=2, tags="cursor")

        hy = int(round(self._h * (self.HUE_H - 1)))
        self.canvas_hue.delete("cursor")
        self.canvas_hue.create_rectangle(0, max(0, hy - 2), self.HUE_W, min(self.HUE_H, hy + 2), outline="#ffffff", width=2, tags="cursor")

        self.lbl_swatch_active.configure(bg=hex_c)
        self.var_hex.set(hex_c.upper())
        self.lbl_rgb.configure(text=f"RGB: {r_i}, {g_i}, {b_i}")
        self._render_gradient_preview()

        accent_fg = best_contrast_fg(t["misora_pink"])
        inactive_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        if self.active_stop == 0:
            self.btn_stop0.configure(bg=t["misora_pink"], fg=accent_fg)
            self.btn_stop1.configure(bg=t["bg_editor"], fg=inactive_fg)
        else:
            self.btn_stop0.configure(bg=t["bg_editor"], fg=inactive_fg)
            self.btn_stop1.configure(bg=t["misora_pink"], fg=accent_fg)

        c0_code = self.stop_colors[0][1:].upper()
        c1_code = self.stop_colors[1][1:].upper()
        self.btn_insert_single.configure(text=f"Insert [{c0_code}]")
        self.btn_insert_grad.configure(text=f"Insert [{c0_code}-{c1_code}]")

        self.app._set_ribbon_colors(self.stop_colors[0], self.stop_colors[1])

