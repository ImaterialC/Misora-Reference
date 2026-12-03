# misora.py PART 35/46 | ORIG L17909-L18486/24390 | SHA:0c6620dfbde8
# SYMS: L17909:MisoraApp._build_mtl_all_script_pane, L18060:MisoraApp._apply_mtl_all_script_theme_tags, L18083:MisoraApp._set_mtl_drawer_mode, L18127:MisoraApp._set_mtl_drawer_engine_enabled, L18136:MisoraApp._on_mtl_drawer_engine_toggled, L18143:MisoraApp._rebuild_mtl_drawer_cards, L18290:MisoraApp._on_mtl_globe_open, L18312:MisoraApp._get_mtl_drawer_active_box, L18321:MisoraApp._refresh_mtl_drawer_box, L18379:MisoraApp._mtl_drawer_cache_put, L18386:MisoraApp._on_mtl_drawer_refresh_all, L18426:MisoraApp._on_mtl_drawer_refresh_engine, L18430:MisoraApp._dispatch_mtl_drawer_engine

    def _build_mtl_all_script_pane(self, parent: tk.Frame) -> None:
        """Build the All Script MTL mode pane: 1 single-engine selector + exact 2 tk.Text widgets (FEAT-13, NO-03)."""
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")

        pane = self._tag_role(tk.Frame(parent, bg=t["bg_panel"]), "panel")
        self.mtl_all_script_frame = pane

        # Top single-engine selector
        top_bar = self._tag_role(tk.Frame(pane, bg=t["bg_panel"]), "panel")
        top_bar.pack(fill="x", padx=2, pady=(0, 4))

        self._tag_role(
            tk.Label(top_bar, text="Engine:", bg=t["bg_panel"], fg=t["fg_muted"], anchor="w"),
            "label_muted",
        ).pack(side="left", padx=(0, 4))

        default_eng = getattr(self.mtl_config, "active_engine", "Google") or "Google"
        if default_eng not in self._MTL_DRAWER_ENGINE_ORDER:
            default_eng = "Google"
        self.var_mtl_all_engine = tk.StringVar(master=self, value=default_eng)
        self.cmb_mtl_all_engine = ttk.Combobox(
            top_bar,
            textvariable=self.var_mtl_all_engine,
            values=list(self._MTL_DRAWER_ENGINE_ORDER),
            state="readonly",
            width=16,
        )
        self.cmb_mtl_all_engine.pack(side="left", fill="x", expand=True)
        self.cmb_mtl_all_engine.bind("<<ComboboxSelected>>", self._on_mtl_all_engine_changed)
        create_tooltip(self.cmb_mtl_all_engine, "Select single MTL engine for All Script batch mode")

        # Action bar: Refresh Selected, Apply Selected, Translate All, Apply All
        act_bar = self._tag_role(tk.Frame(pane, bg=t["bg_panel"]), "panel")
        act_bar.pack(fill="x", padx=2, pady=(0, 4))

        self.btn_mtl_all_refresh_sel = ttk.Button(
            act_bar,
            text="Refresh Selected" if getattr(self, "ico_refresh", None) else "↻ Refresh Selected",
            image=getattr(self, "ico_refresh", None),
            compound="left" if getattr(self, "ico_refresh", None) else "none",
            style="Small.TButton",
            command=self._on_mtl_all_script_refresh_selected,
        )
        self.btn_mtl_all_refresh_sel.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_mtl_all_refresh_sel, "Refresh selected box (bypass session cache)")

        self.btn_mtl_all_apply_sel = ttk.Button(
            act_bar,
            text="← Apply Selected",
            style="TButton",
            command=self._on_mtl_all_script_apply_selected,
        )
        self.btn_mtl_all_apply_sel.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_mtl_all_apply_sel, "Apply scratchpad to selected box (enforces lock)")

        act_bar2 = self._tag_role(tk.Frame(pane, bg=t["bg_panel"]), "panel")
        act_bar2.pack(fill="x", padx=2, pady=(0, 4))

        self.btn_mtl_all_translate = ttk.Button(
            act_bar2,
            text="Translate All",
            style="Pink.TButton",
            command=self._on_mtl_all_script_translate_all,
        )
        self.btn_mtl_all_translate.pack(side="left", padx=(0, 3))
        create_tooltip(self.btn_mtl_all_translate, "Batch-translate all unlocked boxes (uses session cache)")

        self.btn_mtl_all_apply_all = ttk.Button(
            act_bar2,
            text="Apply All",
            style="Pink.TButton",
            command=self._on_mtl_all_script_apply_all,
        )
        self.btn_mtl_all_apply_all.pack(side="left")
        create_tooltip(self.btn_mtl_all_apply_all, "Apply all ready translations to unlocked boxes in one Undo batch")

        # Widget 1: ONE read-only multi-line tk.Text list of clickable per-box tagged blocks
        list_wrap = self._tag_role(tk.Frame(pane, bg=t["bg_editor"], bd=1, relief="solid"), "editor_box")
        list_wrap.pack(fill="both", expand=True, padx=2, pady=(0, 4))

        self.txt_mtl_all_list = self._tag_role(
            tk.Text(
                list_wrap,
                wrap="word",
                state="disabled",
                font=("Segoe UI", 9),
                bg=t["bg_editor"],
                fg=editor_fg,
                bd=0,
                padx=6,
                pady=4,
                cursor="hand2",
            ),
            "entry_editor",
        )
        list_scroll = tk.Scrollbar(list_wrap, orient="vertical", command=self.txt_mtl_all_list.yview)
        list_scroll.pack(side="right", fill="y")
        self.txt_mtl_all_list.pack(side="left", fill="both", expand=True)
        self.txt_mtl_all_list.configure(yscrollcommand=list_scroll.set)
        self.txt_mtl_all_list.bind("<Button-1>", self._on_mtl_all_list_click)

        # Widget 2: ONE shared bottom editable tk.Text scratchpad synced to clicked box
        self.lbl_mtl_all_scratch_hdr = self._tag_role(
            tk.Label(pane, text="Scratchpad (No box selected)", bg=t["bg_panel"], fg=t["misora_pink"], anchor="w"),
            "label_accent",
        )
        self.lbl_mtl_all_scratch_hdr.pack(fill="x", padx=2, pady=(0, 2))

        self.txt_mtl_all_scratchpad = self._tag_role(
            tk.Text(
                pane,
                wrap="word",
                height=4,
                undo=True,
                font=("Segoe UI", 9),
                bg=t["bg_editor"],
                fg=editor_fg,
                insertbackground=t["misora_pink"],
                bd=1,
                relief="solid",
                padx=5,
                pady=4,
            ),
            "entry_editor",
        )
        self.txt_mtl_all_scratchpad.pack(fill="x", padx=2, pady=(0, 2))

        def _local_all_undo(_event=None):
            try:
                self.txt_mtl_all_scratchpad.edit_undo()
            except tk.TclError:
                pass
            return "break"

        def _local_all_redo(_event=None):
            try:
                self.txt_mtl_all_scratchpad.edit_redo()
            except tk.TclError:
                pass
            return "break"

        self.txt_mtl_all_scratchpad.bind("<Control-z>", _local_all_undo)
        self.txt_mtl_all_scratchpad.bind("<Control-Z>", _local_all_undo)
        self.txt_mtl_all_scratchpad.bind("<Control-y>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Y>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Shift-z>", _local_all_redo)
        self.txt_mtl_all_scratchpad.bind("<Control-Shift-Z>", _local_all_redo)

        self._apply_mtl_all_script_theme_tags()

    def _apply_mtl_all_script_theme_tags(self) -> None:
        """Configure the 5 static theme-aware status tags and block tags on All Script widgets."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.txt_mtl_all_list.configure(bg=t["bg_editor"], fg=editor_fg)
        self.txt_mtl_all_list.tag_configure("mtl_status_ready", foreground=t.get("accent_green", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_translating", foreground=t.get("accent_blue", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_error", foreground=t.get("accent_red", t["accent_yellow"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_locked", foreground=t["fg_muted"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_empty", foreground=t["fg_muted"], font=("Segoe UI", 9))

        self.txt_mtl_all_list.tag_configure("mtl_block_header", foreground=t["misora_pink"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_block_src", foreground=t["fg_muted"], font=("Segoe UI", 8))
        self.txt_mtl_all_list.tag_configure("mtl_block_tr", foreground=editor_fg, font=("Segoe UI", 9))
        self.txt_mtl_all_list.tag_configure("mtl_block_selected", background=t["highlight_bg"], foreground=hl_fg)

        if hasattr(self, "txt_mtl_all_scratchpad") and self.txt_mtl_all_scratchpad.winfo_exists():
            self.txt_mtl_all_scratchpad.configure(bg=t["bg_editor"], fg=editor_fg, insertbackground=t["misora_pink"])

    def _set_mtl_drawer_mode(self, mode: str) -> None:
        if mode == "all_script":
            self._mtl_drawer_mode = "all_script"
            if hasattr(self, "btn_mtl_mode_dialogue"):
                self.btn_mtl_mode_dialogue.configure(style="TButton")
            if hasattr(self, "btn_mtl_mode_all_script"):
                self.btn_mtl_mode_all_script.configure(style="Pink.TButton")
            if hasattr(self, "btn_mtl_refresh_all") and self._is_widget_packed(self.btn_mtl_refresh_all):
                self.btn_mtl_refresh_all.pack_forget()
            for w_name in ("_mtl_dialogue_ctx_bar", "_mtl_dialogue_wrap"):
                w = getattr(self, w_name, None)
                if w is not None and w.winfo_exists() and self._is_widget_packed(w):
                    w.pack_forget()
            body = getattr(self, "mtl_cards_body", None)
            if body is not None and body.winfo_exists():
                for child in list(body.winfo_children()):
                    child.destroy()
            if hasattr(self, "_mtl_drawer_cards") and isinstance(self._mtl_drawer_cards, dict):
                self._mtl_drawer_cards.clear()
            if hasattr(self, "mtl_all_script_frame") and self.mtl_all_script_frame.winfo_exists():
                if not self._is_widget_packed(self.mtl_all_script_frame):
                    self.mtl_all_script_frame.pack(fill="both", expand=True, padx=4, pady=(0, 6))
            self._refresh_mtl_drawer_box()
            return

        self._flush_mtl_all_scratchpad()
        if hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()
        self._mtl_drawer_mode = "dialogue"
        if hasattr(self, "btn_mtl_mode_dialogue"):
            self.btn_mtl_mode_dialogue.configure(style="Pink.TButton")
        if hasattr(self, "btn_mtl_mode_all_script"):
            self.btn_mtl_mode_all_script.configure(style="TButton")
        if hasattr(self, "mtl_all_script_frame") and self.mtl_all_script_frame.winfo_exists():
            if self._is_widget_packed(self.mtl_all_script_frame):
                self.mtl_all_script_frame.pack_forget()
        if hasattr(self, "btn_mtl_refresh_all") and not self._is_widget_packed(self.btn_mtl_refresh_all):
            self.btn_mtl_refresh_all.pack(side="right")
        if hasattr(self, "_mtl_dialogue_ctx_bar") and not self._is_widget_packed(self._mtl_dialogue_ctx_bar):
            self._mtl_dialogue_ctx_bar.pack(fill="x", padx=6, pady=(0, 4))
        if hasattr(self, "_mtl_dialogue_wrap") and not self._is_widget_packed(self._mtl_dialogue_wrap):
            self._mtl_dialogue_wrap.pack(fill="both", expand=True, padx=4, pady=(0, 6))
        self._rebuild_mtl_drawer_cards()

    def _set_mtl_drawer_engine_enabled(self, engine_name: str, enabled: bool) -> None:
        if engine_name not in self._MTL_DRAWER_ENGINE_ORDER:
            return
        self._mtl_drawer_enabled_engines[engine_name] = bool(enabled)
        if engine_name in self._mtl_drawer_engine_vars:
            self._mtl_drawer_engine_vars[engine_name].set(bool(enabled))
        self._rebuild_mtl_drawer_cards()
        self._save_user_prefs(silent=True)

    def _on_mtl_drawer_engine_toggled(self, engine_name: str) -> None:
        var = self._mtl_drawer_engine_vars.get(engine_name)
        if var is not None:
            self._mtl_drawer_enabled_engines[engine_name] = bool(var.get())
        self._rebuild_mtl_drawer_cards()
        self._save_user_prefs(silent=True)

    def _rebuild_mtl_drawer_cards(self) -> None:
        """Rebuild vertical card stack strictly for currently enabled engines."""
        body = getattr(self, "mtl_cards_body", None)
        if body is None or not body.winfo_exists():
            return
        for child in list(body.winfo_children()):
            child.destroy()
        self._mtl_drawer_cards.clear()

        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        enabled_engines = [e for e in self._MTL_DRAWER_ENGINE_ORDER if self._mtl_drawer_enabled_engines.get(e, False)]

        if not enabled_engines:
            self._tag_role(
                tk.Label(
                    body,
                    text="No engines enabled. Enable engines in Translator > Enabled Engines.",
                    bg=t["bg_panel"],
                    fg=t["fg_muted"],
                    wraplength=260,
                    justify="left",
                ),
                "label_muted",
            ).pack(fill="x", padx=8, pady=12)
            return

        for eng in enabled_engines:
            card = self._tag_role(
                tk.Frame(
                    body,
                    bg=t["bg_panel"],
                    bd=1,
                    relief="solid",
                    highlightbackground=t["border"],
                    highlightthickness=1,
                ),
                "panel_box",
            )
            card.pack(fill="x", padx=6, pady=4)

            card_hdr = self._tag_role(tk.Frame(card, bg=t["bg_panel"]), "panel")
            card_hdr.pack(fill="x", padx=6, pady=(4, 2))

            btn_apply = ttk.Button(
                card_hdr,
                text="←",
                style="Pink.TButton",
                width=3,
                command=lambda e=eng: self._on_mtl_drawer_apply_engine(e),
            )
            btn_apply.pack(side="left", padx=(0, 6))
            create_tooltip(btn_apply, f"Apply {eng} translation to active box (preserves whitespace)")

            lbl_engine = self._tag_role(
                tk.Label(card_hdr, text=eng, bg=t["bg_panel"], fg=t["misora_pink"], anchor="w"),
                "label_accent",
            )
            lbl_engine.pack(side="left")

            lbl_status = self._tag_role(
                tk.Label(card_hdr, text="Ready", bg=t["bg_panel"], fg=t["fg_muted"], anchor="w"),
                "label_muted",
            )
            lbl_status.pack(side="left", padx=(6, 4), fill="x", expand=True)

            ico_ref = getattr(self, "ico_refresh", None)
            btn_refresh = ttk.Button(
                card_hdr,
                text="↻",
                image=ico_ref,
                compound="none" if ico_ref else "left",
                style="Small.TButton",
                width=3,
                command=lambda e=eng: self._on_mtl_drawer_refresh_engine(e),
            )
            btn_refresh.pack(side="right", padx=(2, 0))
            create_tooltip(btn_refresh, f"Refresh {eng} (bypass session cache)")

            btn_globe = None
            if eng in self._MTL_GLOBE_URLS:
                btn_globe = ttk.Button(
                    card_hdr,
                    text="🌐",
                    style="Small.TButton",
                    width=3,
                    command=lambda e=eng: self._on_mtl_globe_open(e),
                )
                btn_globe.pack(side="right", padx=(2, 2))
                create_tooltip(btn_globe, f"Copy active box text & open {eng} web translator")

            scratch = self._tag_role(
                tk.Text(
                    card,
                    wrap="word",
                    height=3,
                    undo=True,
                    font=("Segoe UI", 9),
                    bg=t["bg_editor"],
                    fg=editor_fg,
                    insertbackground=t["misora_pink"],
                    bd=1,
                    relief="solid",
                    padx=5,
                    pady=4,
                ),
                "entry_editor",
            )
            scratch.pack(fill="x", padx=6, pady=(0, 6))

            # Isolate scratchpad from MisoraShortcuts and keep Ctrl+Z/Y strictly local
            def _local_undo(_event=None, w=scratch):
                try:
                    w.edit_undo()
                except tk.TclError:
                    pass
                return "break"

            def _local_redo(_event=None, w=scratch):
                try:
                    w.edit_redo()
                except tk.TclError:
                    pass
                return "break"

            scratch.bind("<Control-z>", _local_undo)
            scratch.bind("<Control-Z>", _local_undo)
            scratch.bind("<Control-y>", _local_redo)
            scratch.bind("<Control-Y>", _local_redo)
            scratch.bind("<Control-Shift-z>", _local_redo)
            scratch.bind("<Control-Shift-Z>", _local_redo)

            card_entry: Dict[str, Any] = {
                "frame": card,
                "lbl_engine": lbl_engine,
                "lbl_status": lbl_status,
                "btn_refresh": btn_refresh,
                "btn_apply": btn_apply,
                "scratchpad": scratch,
            }
            if btn_globe is not None:
                card_entry["btn_globe"] = btn_globe
            self._mtl_drawer_cards[eng] = card_entry

        self._mtl_drawer_active_context = None
        self._refresh_mtl_drawer_box()

    def _on_mtl_globe_open(self, engine_name: str) -> None:
        """Copy active dialogue box text to clipboard (omitted on Box 0) & open official web translator (Q-11)."""
        url = self._MTL_GLOBE_URLS.get(engine_name)
        if not url:
            return
        active = self._get_mtl_drawer_active_box()
        text = ""
        if active is not None:
            _, box = active
            text = box.clean_text or ""
        if text:
            if self.safe_clipboard_set(text) is False:
                self.show_toast(f"Clipboard busy — opened {engine_name}", is_error=True)
            else:
                self.show_toast(f"Copied active box text to clipboard — opened {engine_name}")
        else:
            self.show_toast(f"No active box text — opened {engine_name}")
        try:
            webbrowser.open(url, new=2)
        except Exception:
            self.show_toast(f"Failed to open {engine_name} web translator")

    def _get_mtl_drawer_active_box(self) -> Optional[Tuple[int, Box]]:
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes or getattr(self, "is_box0_active", False):
            return None
        b_idx = getattr(self, "current_box_idx", 0)
        if b_idx < 0 or b_idx >= len(doc.boxes):
            return None
        return b_idx, doc.boxes[b_idx]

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

