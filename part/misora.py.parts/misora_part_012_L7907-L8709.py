    def _on_misora_shortcut(self, event: tk.Event) -> Optional[str]:
        """Central shortcut dispatcher on the MisoraShortcuts bindtag (Rule 12)."""
        # 1. Skip if modal grab is active (unless it's self)
        current_grab = self.grab_current()
        if current_grab is not None and current_grab != self:
            return None

        # 2. Skip IME composition / dead keys / empty keysyms
        keysym = getattr(event, "keysym", "")
        if not keysym or keysym.startswith("dead_") or keysym in ("Next_Virtual_Key", "VoidSymbol"):
            return None

        key_lower = keysym.lower()
        state = getattr(event, "state", 0)

        # Modifier bitmasks (Windows Tkinter standard):
        # Shift: 0x0001
        # CapsLock: 0x0002 (mask out)
        # Control: 0x0004
        # Alt: 0x0008 (Mod1) or 0x0020 (Mod3)
        # NumLock: 0x0100 (mask out)
        is_shift = bool(state & 0x0001)
        is_ctrl = bool(state & 0x0004)
        is_alt = bool((state & 0x0008) or (state & 0x0020))

        # 3. Handle explicit Ctrl+Alt application accelerators (X/C/V/A), protect all other keys for AltGr
        if is_ctrl and is_alt:
            if not is_shift:
                if key_lower == "x":
                    self.on_box_cut()
                    return "break"
                elif key_lower == "c":
                    self.on_box_copy()
                    return "break"
                elif key_lower == "v":
                    self.on_box_paste()
                    return "break"
                elif key_lower == "a":
                    self.on_select_whole_story()
                    return "break"
            return None

        # 4. Standard Ctrl+C / Ctrl+X / Ctrl+A: let native widget handlers process them
        if is_ctrl and not is_shift and not is_alt:
            if key_lower in ("c", "x", "a"):
                return None

        # 5. Ctrl+V in editor widget: CSIF detection
        if is_ctrl and not is_shift and not is_alt and key_lower == "v":
            clip_text = self.safe_clipboard_get()
            if clip_text and sniff_format(clip_text) == "csif":
                w = event.widget if isinstance(event.widget, tk.Widget) else self._get_active_text_widget()
                self._handle_editor_csif_paste(w, clip_text)
                return "break"
            return None  # Let standard paste proceed

        # 6. Whitelisted Application Shortcuts (return "break" on match)
        if is_ctrl and not is_alt:
            if not is_shift:
                if key_lower == "h":
                    self.on_show_replace()
                    return "break"
                elif key_lower == "s":
                    self.on_save_project()
                    return "break"
                elif key_lower == "o":
                    self.on_open_file()
                    return "break"
                elif key_lower == "f":
                    self.on_show_find()
                    return "break"
                elif key_lower == "n":
                    self.on_box_new()
                    return "break"
                elif key_lower == "z":
                    self.on_undo()
                    return "break"
                elif key_lower == "y":
                    self.on_redo()
                    return "break"
                elif key_lower == "t":
                    self.on_open_translator_assistant()
                    return "break"
                elif key_lower == "r":
                    self.on_insert_ruby()
                    return "break"
                elif key_lower == "b":
                    self._shortcut_wrap("[b]", "[/b]")
                    return "break"
                elif key_lower == "i":
                    self._shortcut_wrap("[i]", "[/i]")
                    return "break"
                elif key_lower == "u":
                    self._shortcut_wrap("[u]", "[/u]")
                    return "break"
                elif key_lower == "p":
                    self.on_insert_playername()
                    return "break"
                elif key_lower == "l":
                    self.on_toggle_lock_current_box()
                    return "break"
            else:  # is_shift
                if key_lower == "s":
                    self.on_save()
                    return "break"
                elif key_lower == "z":
                    self.on_redo()
                    return "break"
                elif key_lower == "c":
                    self.on_copy_script()
                    return "break"
                elif key_lower == "v":
                    self.on_paste_cross_box()
                    return "break"
                elif key_lower == "t":
                    self.on_copy_ai_prompt()
                    return "break"
                elif key_lower == "i":
                    self.on_import_script()
                    return "break"
                elif key_lower == "e":
                    self.on_export_script()
                    return "break"

        return None

    def _show_csif_paste_chooser(self, clip_text: str) -> Optional[str]:
        """Display modal 4-way chooser dialog when CSIF content is pasted into an editor (Part C.4)."""
        t = self.theme
        dlg = tk.Toplevel(self)
        dlg.title("CSIF Script Detected")
        dlg.transient(self)
        dlg.resizable(False, False)
        dlg.configure(bg=t["bg_panel"])

        choice: List[Optional[str]] = [None]

        def _choose(val: Optional[str]) -> None:
            choice[0] = val
            try:
                dlg.grab_release()
            except Exception:
                pass
            dlg.destroy()

        parsed = parse(clip_text)
        block_count = len(parsed.blocks)
        first_sp = ", ".join(
            (b.speaker if b.speaker else "Narration") for b in parsed.blocks[:3]
        )
        if block_count > 3:
            first_sp += f", ... (+{block_count - 3} more)"

        frame = tk.Frame(dlg, bg=t["bg_panel"], padx=16, pady=14)
        frame.pack(fill="both", expand=True)

        lbl_hdr = tk.Label(
            frame,
            text="Misora CSIF Script Detected in Clipboard",
            font=("Segoe UI", 11, "bold"),
            fg=t["misora_pink"],
            bg=t["bg_panel"],
        )
        lbl_hdr.pack(anchor="w", pady=(0, 6))

        info_txt = (
            f"The clipboard contains {block_count} structured dialogue block(s).\n"
            f"Speakers: {first_sp}\n\n"
            f"Please choose how you would like to apply this clipboard content:"
        )
        lbl_info = tk.Label(
            frame,
            text=info_txt,
            font=("Segoe UI", 9),
            fg=t["fg_text"],
            bg=t["bg_panel"],
            justify="left",
        )
        lbl_info.pack(anchor="w", pady=(0, 12))

        btn_box = tk.Frame(frame, bg=t["bg_panel"])
        btn_box.pack(fill="x", pady=(4, 0))

        btn_ins = tk.Button(
            btn_box,
            text="📥 Insert as New Boxes",
            font=("Segoe UI", 9, "bold"),
            bg=t["highlight_bg"],
            fg=best_contrast_fg(t["highlight_bg"]),
            relief="raised",
            bd=1,
            padx=10,
            pady=4,
            cursor="hand2",
            command=lambda: _choose("insert"),
        )
        btn_ins.pack(fill="x", pady=2)

        btn_rep = tk.Button(
            btn_box,
            text="🔄 Paste Across Boxes (Replace)",
            font=("Segoe UI", 9),
            bg=t["bg_editor"],
            fg=t["fg_text"],
            relief="raised",
            bd=1,
            padx=10,
            pady=4,
            cursor="hand2",
            command=lambda: _choose("replace"),
        )
        btn_rep.pack(fill="x", pady=2)

        btn_txt = tk.Button(
            btn_box,
            text="📝 Paste as Plain Text",
            font=("Segoe UI", 9),
            bg=t["bg_editor"],
            fg=t["fg_text"],
            relief="raised",
            bd=1,
            padx=10,
            pady=4,
            cursor="hand2",
            command=lambda: _choose("text"),
        )
        btn_txt.pack(fill="x", pady=2)

        btn_cancel = tk.Button(
            btn_box,
            text="❌ Cancel",
            font=("Segoe UI", 9),
            bg=t["bg_panel"],
            fg=t["fg_muted"],
            relief="groove",
            bd=1,
            padx=10,
            pady=4,
            cursor="hand2",
            command=lambda: _choose(None),
        )
        btn_cancel.pack(fill="x", pady=(4, 0))

        dlg.bind("<Escape>", lambda e: _choose(None))
        dlg.protocol("WM_DELETE_WINDOW", lambda: _choose(None))

        dlg.update_idletasks()
        try:
            pw = self.winfo_width()
            ph = self.winfo_height()
            px = self.winfo_rootx()
            py = self.winfo_rooty()
            dw = dlg.winfo_width()
            dh = dlg.winfo_height()
            dlg.geometry(f"+{px + max(0, (pw - dw) // 2)}+{py + max(0, (ph - dh) // 2)}")
        except Exception:
            pass

        try:
            dlg.grab_set()
            dlg.focus_set()
            self.wait_window(dlg)
        except Exception:
            pass

        return choice[0]

    def _handle_editor_csif_paste(self, widget: tk.Widget, clip_text: str) -> None:
        """Show 4-way chooser dialog when CSIF content is pasted into an editor (Part C.4)."""
        res = self._show_csif_paste_chooser(clip_text)
        if res == "insert":
            self.on_box_paste(confirm=False)
        elif res == "replace":
            self.on_paste_cross_box()
        elif res == "text":
            if isinstance(widget, tk.Text) and widget.winfo_exists():
                try:
                    sel = widget.tag_ranges("sel")
                    if sel:
                        widget.delete(sel[0], sel[1])
                except Exception:
                    pass
                widget.insert(tk.INSERT, clip_text)
                self._commit_widget_edit(widget)

    def _bind_shortcuts(self) -> None:
        self.bind_class("MisoraShortcuts", "<KeyPress>", self._on_misora_shortcut)
        for w in (
            getattr(self, "txt_dialogue", None),
            getattr(self, "entry_speaker", None),
            getattr(self, "txt_continuous", None),
            getattr(self, "txt_box0_summary", None),
            getattr(self, "entry_box0_title", None),
            getattr(self, "entry_box0_subtitle", None),
        ):
            if w is not None:
                self._install_shortcuts_bindtag(w)

        self.bind("<Control-o>", lambda e: self.on_open_file())
        self.bind("<Control-O>", lambda e: self.on_open_folder())
        self.bind("<Control-s>", lambda e: self.on_save_project())
        self.bind("<Control-Shift-S>", lambda e: self.on_save())
        self.bind("<Control-Shift-s>", lambda e: self.on_save())
        self.bind("<Control-q>", lambda e: self._on_app_exit())
        self.bind("<Control-r>", lambda e: self.on_insert_ruby())
        self.bind("<Control-R>", lambda e: self.on_insert_ruby())
        self.bind("<Control-p>", lambda e: self.on_insert_playername())
        self.bind_all("<Control-f>", self._on_ctrl_f)
        self.bind_all("<Control-F>", self._on_ctrl_shift_f)
        self.bind_all("<Control-h>", self._on_ctrl_h)
        self.bind_all("<Control-H>", self._on_ctrl_h)
        self.bind("<Control-z>", lambda e: self.on_undo())
        self.bind("<Control-y>", lambda e: self.on_redo())
        self.bind("<Control-Shift-Z>", lambda e: self.on_redo())
        self.bind("<Control-Shift-z>", lambda e: self.on_redo())
        self.bind("<Control-comma>", lambda e: self._toggle_side_drawer("customize"))
        self.bind("<F1>", lambda e: self._toggle_side_drawer("glossary"))
        self.bind("<F5>", lambda e: self.on_reload())
        self.bind("<F9>", lambda e: self.on_launch_datamine())
        self.bind("<Alt-Left>", lambda e: self.on_prev_box())
        self.bind("<Alt-Right>", lambda e: self.on_next_box())
        self.bind("<Alt-Up>", lambda e: self.on_prev_box())
        self.bind("<Alt-Down>", lambda e: self.on_next_box())
        self.bind("<Control-t>", lambda e: self.on_open_translator_assistant())
        self.bind("<Control-Shift-T>", lambda e: self.on_copy_ai_prompt())
        self.bind("<Control-Shift-t>", lambda e: self.on_copy_ai_prompt())
        self.bind("<Control-Shift-C>", lambda e: self.on_copy_script())
        self.bind("<Control-Shift-c>", lambda e: self.on_copy_script())
        self.bind("<Control-Shift-V>", lambda e: self.on_paste_cross_box())
        self.bind("<Control-Shift-v>", lambda e: self.on_paste_cross_box())
        self.bind("<Control-Shift-I>", lambda e: self.on_import_script())
        self.bind("<Control-Shift-i>", lambda e: self.on_import_script())
        self.bind("<Control-Shift-E>", lambda e: self.on_export_script())
        self.bind("<Control-Shift-e>", lambda e: self.on_export_script())
        self.bind("<Control-l>", lambda e: self.on_toggle_lock_current_box())
        self.bind("<Control-L>", lambda e: self.on_toggle_lock_current_box())
        self.bind("<Control-Alt-x>", lambda e: self.on_box_cut())
        self.bind("<Control-Alt-X>", lambda e: self.on_box_cut())
        self.bind("<Control-Alt-c>", lambda e: self.on_box_copy())
        self.bind("<Control-Alt-C>", lambda e: self.on_box_copy())
        self.bind("<Control-Alt-v>", lambda e: self.on_box_paste())
        self.bind("<Control-Alt-V>", lambda e: self.on_box_paste())
        self.bind("<Control-Alt-a>", lambda e: self.on_select_whole_story())
        self.bind("<Control-Alt-A>", lambda e: self.on_select_whole_story())
        self.bind("<F8>", lambda e: self.on_translate_current_box())

    def _toggle_continuous_shortcut(self) -> None:
        self.var_continuous_view.set(not self.var_continuous_view.get())
        self._on_toggle_continuous_view()

    def _on_ctrl_h(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+H (Find & Replace bar) returning 'break' (HYG-07)."""
        self.on_show_replace()
        return "break"

    def _on_ctrl_f(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+F (Find bar) returning 'break'."""
        self.on_show_find()
        return "break"

    def _on_ctrl_shift_f(self, _e: Optional[tk.Event] = None) -> str:
        """Bind_all handler for Ctrl+Shift+F (Find in files) returning 'break'."""
        self.on_show_find_in_files()
        return "break"

    # -------------------------------------------------------------------------
    # Document Loading & Box Display (Page Mode + Continuous Stream Mode)
    # -------------------------------------------------------------------------
    def _clear_hidden_box0_widgets(self) -> None:
        """Clear stale Box 0 widgets and move focus off them when Box 0 is hidden/inactive (T-15)."""
        if hasattr(self, "var_box0_title"):
            try:
                self.var_box0_title.set("")
            except Exception:
                pass
        if hasattr(self, "var_box0_subtitle"):
            try:
                self.var_box0_subtitle.set("")
            except Exception:
                pass
        txt_sum = getattr(self, "txt_box0_summary", None)
        if txt_sum is not None:
            try:
                if txt_sum.winfo_exists():
                    txt_sum.delete("1.0", tk.END)
            except Exception:
                pass
        try:
            self._update_box0_char_counter()
        except Exception:
            pass
        box0_widgets = tuple(
            w for w in (
                getattr(self, "entry_box0_title", None),
                getattr(self, "entry_box0_subtitle", None),
                txt_sum,
            )
            if w is not None
        )
        if box0_widgets:
            try:
                focused = self.focus_get()
            except Exception:
                focused = None
            if focused in box0_widgets:
                target_w = None
                if not (getattr(self, "var_continuous_view", None) and self.var_continuous_view.get()):
                    dlg_w = getattr(self, "txt_dialogue", None)
                    try:
                        if dlg_w is not None and dlg_w.winfo_exists() and str(dlg_w.cget("state")) != "disabled":
                            target_w = dlg_w
                    except Exception:
                        target_w = None
                try:
                    if target_w is not None:
                        target_w.focus_set()
                    else:
                        self.focus_set()
                except Exception:
                    pass

    def _flush_active_widget(self) -> bool:
        """Explicitly resolve the active editor widget and commit any pending edits (S1/S3).

        Returns True if flushed cleanly or no active widget, False on commit failure.
        """
        if getattr(self, "current_file_path", None) is None:
            return True

        self._flush_quick_edit_session()
        widget = None
        is_cont = bool(getattr(self, "var_continuous_view", None) and self.var_continuous_view.get())
        cards = getattr(self, "_card_widgets", {})

        if is_cont:
            if getattr(self, "current_doc", None) is None:
                candidate = getattr(self, "txt_continuous", None)
                if candidate is not None and candidate.winfo_exists():
                    widget = candidate
            # Technique A txt_all_script is read-only; still flush entry_speaker below if focused
        else:
            if getattr(self, "is_box0_active", False):
                candidate = getattr(self, "txt_box0_summary", None)
                if candidate is not None and candidate.winfo_exists():
                    widget = candidate
            else:
                candidate = getattr(self, "txt_dialogue", None)
                if candidate is not None and candidate.winfo_exists():
                    widget = candidate

        if widget is not None:
            try:
                self._commit_widget_edit(widget)
            except Exception as e:
                self.logger.exception("Failed to flush pending edit:", e)
                messagebox.showerror("Edit Commit Error", f"Could not preserve the current edit:\n{e}")
                return False

        try:
            focused = self.focus_get() if hasattr(self, "focus_get") else None
            if focused == getattr(self, "entry_speaker", None) or self._is_widget_in_speaker_popup(focused):
                self._close_speaker_autocomplete()
                self._commit_speaker_edit(source="flush")
        except Exception:
            pass
        return True

    @staticmethod
    def _norm_meta_path_key(fp: Optional[Union[str, Path]]) -> str:
        """Normalize file paths identically to ImportFromXUATDialog._norm_file_str."""
        if not fp:
            return ""
        try:
            return os.path.normcase(os.path.normpath(str(Path(fp).resolve())))
        except Exception:
            return os.path.normcase(os.path.abspath(str(fp)))

    def _extract_or_compute_bundle_fingerprint(
        self, doc: Any, file_path: Path
    ) -> Optional[FileFingerprint]:
        """Return stamped FileFingerprint from doc or safely compute from disk if available."""
        stamped = getattr(doc, "_source_fingerprint", None)
        if isinstance(stamped, FileFingerprint):
            return stamped
        try:
            p = Path(file_path)
            if p.is_file():
                return compute_file_fingerprint(p)
        except Exception as exc:
            if getattr(self, "logger", None):
                self.logger.warning(
                    "File I/O",
                    f"Could not compute bundle fingerprint for '{file_path}': {exc}",
                )
        return None

    def _refresh_entry_source_fingerprint(
        self, entry: Optional[Dict[str, Any]], file_path: Path
    ) -> Optional[FileFingerprint]:
        """Refresh entry['source_fingerprint'] after bundle write/reload without failing save."""
        fp: Optional[FileFingerprint] = None
        try:
            p = Path(file_path)
            if p.is_file():
                fp = compute_file_fingerprint(p)
        except Exception as exc:
            if getattr(self, "logger", None):
                self.logger.warning(
                    "File I/O",
                    f"Could not refresh bundle fingerprint for '{file_path}': {exc}",
                )
            fp = None
        if isinstance(entry, dict):
            entry["source_fingerprint"] = fp
        return fp

    def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:
        """Open and display a .unity3d bundle or plain-text script file."""
        file_path = Path(file_path).resolve()
        if not file_path.is_file():
            self.logger.error("File I/O", f"Cannot find file: {file_path}")
            messagebox.showerror("File Error", f"Cannot find file: {file_path}")
            return False

        staged = None
        ext = file_path.suffix.lower()

        # Cache-hit switches do not need a disk load, but still flush the old
        # editor context after staging/target resolution succeeds.
        cache_k = (
            self._find_open_doc_key(file_path)
            if hasattr(self, "_find_open_doc_key")
            else (file_path if file_path in self.open_documents else None)
        )
        if not reload_from_disk and cache_k is not None and cache_k in self.open_documents:
            entry = self.open_documents[cache_k]
            staged = {
                "kind": "cache",
                "entry": entry,
                "doc": entry.get("doc"),
                "env": entry.get("env"),
                "obj": entry.get("obj"),
                "is_bundle": entry.get("is_bundle", False),
                "dirty": entry.get("dirty", False),
                "plain_text": entry.get("plain_text", ""),
                "status": f"Switched to {file_path.name}",
            }
        elif ext in (".unity3d", ".asset"):
            try:
                doc, env, obj, asset_name = load_bundle_story(file_path)
                fp = self._extract_or_compute_bundle_fingerprint(doc, file_path)
                staged = {
                    "kind": "bundle",
                    "doc": doc,
                    "env": env,
                    "obj": obj,
                    "asset_name": asset_name,
                    "is_bundle": True,
                    "dirty": False,
                    "plain_text": "",
                    "status": (
                        f"Loaded Bundle: {file_path.name} ({asset_name}) | "
                        f"Size: {file_path.stat().st_size / 1024:.1f} KB | "
                        f"{len(doc.boxes)} dialogue boxes"
                    ),
                    "cache": {
                        "doc": doc,
                        "env": env,
                        "obj": obj,
                        "is_bundle": True,
                        "dirty": False,
                        "plain_text": "",
                        "boxes_count": len(doc.boxes),
                        "source_fingerprint": fp,
                    },
                }
            except Exception as e:
                self.logger.exception(f"Failed to open bundle '{file_path.name}':", e)
                messagebox.showerror("Bundle Load Error", f"Failed to open '{file_path.name}':\n{e}")
                return False
        else:
            try:
                decoded = read_text_file_strictly(file_path)
                content = decoded.text
                if content.startswith("#!priconne-story"):
                    doc = StoryDocument.from_v2_text(content)
                    staged = {
                        "kind": "v2",
                        "doc": doc,
                        "env": None,
                        "obj": None,
                        "is_bundle": False,
                        "dirty": False,
                        "plain_text": "",
                        "status": f"Loaded Script: {file_path.name} | {len(doc.boxes)} dialogue boxes",
                        "cache": {
                            "doc": doc,
                            "env": None,
                            "obj": None,
                            "is_bundle": False,
                            "dirty": False,
                            "plain_text": "",
                            "boxes_count": len(doc.boxes),
                            "encoding": decoded.encoding,
                            "has_bom": decoded.has_bom,
                            "newline": decoded.newline,
                        },
                    }
                else:
                    staged = {
                        "kind": "text",
                        "doc": None,
                        "env": None,
                        "obj": None,
                        "is_bundle": False,
                        "dirty": False,
                        "plain_text": content,
                        "status": f"Opened Text File: {file_path.name}",
                        "cache": {
                            "doc": None,
                            "env": None,
                            "obj": None,
                            "is_bundle": False,
                            "dirty": False,
                            "plain_text": content,
                            "boxes_count": 0,
                            "encoding": decoded.encoding,
                            "has_bom": decoded.has_bom,
                            "newline": decoded.newline,
                        },
                    }
            except Exception as e:
                self.logger.exception(f"Failed to read '{file_path.name}':", e)
                messagebox.showerror("File Load Error", f"Failed to read '{file_path.name}':\n{e}")
                return False

        # Flush the previous context only after the target is ready. Resolve
        # the actual editor widget explicitly; focus must not decide this switch.
        if not self._flush_active_widget():
            return False

        self._save_active_document_state()
        self._exit_raw_edit_mode(refresh=False)
        if hasattr(self, "_cancel_mtl_all_batch"):
            self._cancel_mtl_all_batch()

        doc = staged["doc"]
        is_bundle = staged["is_bundle"]
        plain_text = staged["plain_text"]

        self.current_file_path = file_path
        if hasattr(self, "_reset_speaker_pin"):
            self._reset_speaker_pin(notify=False)
        if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
            self.undo_journal.set_active_file(str(file_path))
        self.current_doc = doc
        self.current_unity_env = staged["env"]
        self.current_text_obj = staged["obj"]
        self.is_bundle_file = is_bundle
        self._plain_text_content = plain_text
        self._as_highlighted_idx = None

        if staged["kind"] == "cache":
            entry = staged["entry"]
            self.is_dirty = bool(entry.get("dirty", False))
            self.current_box_idx = int(entry.get("current_box_idx", 0))
            self.is_box0_active = bool(entry.get("is_box0_active", False))
            raw_sel = entry.get("selected_boxes", set())
            if isinstance(raw_sel, (set, list, tuple)):
                doc_len = len(doc.boxes) if (doc is not None and getattr(doc, "boxes", None)) else 0
                has_meta = bool(doc is not None and callable(getattr(doc, "has_metadata", None)) and doc.has_metadata())
                self._selected_boxes = {
                    int(i) for i in raw_sel
                    if isinstance(i, int) and ((i == -1 and has_meta) or (0 <= i < doc_len))
                }
            else:
                self._selected_boxes = set()
            self._locked_box_uids = set(entry.get("locked_box_uids", set()))
            self._modified_box_uids = set(entry.get("modified_box_uids", set()))
            self._original_jp_by_uid = dict(entry.get("original_jp_by_uid", {}))
            meta_key = self._norm_meta_path_key(file_path)
            if meta_key and meta_key not in self._original_metadata_by_path:
                orig_m = entry.get("original_metadata")
                if isinstance(orig_m, dict):
                    self._original_metadata_by_path[meta_key] = dict(orig_m)
        else:
            self.current_box_idx = 0
            self.is_box0_active = False
            self._selected_boxes = set()
            self.is_dirty = staged["dirty"]
            self._locked_box_uids = set()
            self._modified_box_uids = set()
            self._original_jp_by_uid = (
                {_get_box_uid(b): b.clean_text for b in doc.boxes if _get_box_uid(b) is not None}
                if doc is not None and doc.boxes
                else {}
            )
            staged_cache = staged.get("cache")
            if staged_cache is not None:
                staged_cache["current_box_idx"] = 0
                staged_cache["is_box0_active"] = False
                staged_cache["selected_boxes"] = set()
                staged_cache["locked_box_uids"] = set()
                staged_cache["modified_box_uids"] = set()
                staged_cache["original_jp_by_uid"] = dict(self._original_jp_by_uid)
        if not self.is_box0_active and hasattr(self, "_clear_hidden_box0_widgets"):
            self._clear_hidden_box0_widgets()

        if staged["kind"] != "cache":
            # Dispose prior UnityPy environment and prune prior caches BEFORE registering new JP keys (MAP-028 / MAP-029)
            prior_k = (
                self._find_open_doc_key(file_path)
                if hasattr(self, "_find_open_doc_key")
                else (file_path if file_path in self.open_documents else None)
            )
            if reload_from_disk and prior_k is not None and prior_k in self.open_documents:
                prior_entry = self.open_documents.pop(prior_k)
                if isinstance(prior_entry, dict):
                    prior_doc = prior_entry.get("doc")
                    prior_jp_uids = (
                        list(prior_entry.get("original_jp_by_uid", {}).keys())
                        if isinstance(prior_entry.get("original_jp_by_uid"), dict)
                        else ()
                    )
                    if hasattr(self, "_prune_document_caches"):
                        self._prune_document_caches(prior_k, prior_doc, extra_uids=prior_jp_uids)
                    if prior_entry.get("env"):
                        dispose_unity_env(prior_entry["env"])
                    prior_entry.clear()

        if doc is not None and doc.boxes:
            self.current_box_idx = max(0, min(self.current_box_idx, len(doc.boxes) - 1))
            self._locked_boxes = {i for i, b in enumerate(doc.boxes) if _get_box_uid(b) in self._locked_box_uids}
            self._modified_boxes = {i for i, b in enumerate(doc.boxes) if _get_box_uid(b) in self._modified_box_uids}
            self._original_box_texts = {i: self._original_jp_by_uid.get(_get_box_uid(b), "") for i, b in enumerate(doc.boxes)}
            if staged["kind"] == "cache":
                # Never backfill missing UIDs from b.clean_text on cache-hit tab switch (MAP-029)
                if hasattr(self, "sync_manager") and self.sync_manager is not None:
                    for b in doc.boxes:
                        b_uid = _get_box_uid(b)
                        if b_uid is not None and b_uid in self._original_jp_by_uid:
                            jp_txt = self._original_jp_by_uid[b_uid]
                            if jp_txt:
                                self.sync_manager.register_jp_key(b_uid, jp_txt)
            else:
                for b in doc.boxes:
                    b_uid = _get_box_uid(b)
                    if b_uid is not None:
                        if b_uid not in self._original_jp_by_uid:
                            self._original_jp_by_uid[b_uid] = b.clean_text
                        if hasattr(self, "sync_manager") and self.sync_manager is not None:
                            self.sync_manager.register_jp_key(b_uid, self._original_jp_by_uid[b_uid])
        else:
            self.current_box_idx = 0
            self._locked_boxes = set()
            self._modified_boxes = set()
            self._original_box_texts = {}

        if hasattr(self, "recent_files"):
            if file_path in self.recent_files:
                self.recent_files.remove(file_path)
        else:
            self.recent_files = []
        self.recent_files.insert(0, file_path)
        self.recent_files = self.recent_files[:15]
        self.last_opened_dir = file_path.parent
        self.title(self._build_window_title())

        if staged["kind"] == "cache":
            entry = staged["entry"]
            self.is_dirty = bool(entry.get("dirty", False))
        else:
            self.open_documents[file_path] = staged["cache"]
            # Q-08: Record immutable original Box 0 metadata snapshot after cache pruning
            meta_key = self._norm_meta_path_key(file_path)
            if meta_key and isinstance(staged.get("cache"), dict):
                orig_m = (
                    dict(doc.get_metadata() or {})
                    if doc is not None and callable(getattr(doc, "get_metadata", None))
                    else {}
                )
                staged["cache"]["original_metadata"] = dict(orig_m)
                self._original_metadata_by_path[meta_key] = dict(orig_m)
            # Record a fresh saved-state checkpoint for newly loaded documents
            self._record_saved_checkpoint(file_path, staged.get("doc"), staged.get("plain_text", ""))

        if refresh_ui:
            self._update_views()
            self._dirty_state_changed()
            self._sync_edit_menu_states()
            self.lbl_status.config(text=staged["status"])

        if staged["kind"] == "bundle":
            self.logger.info(
                "File I/O",
                f"Opened bundle '{file_path}' (asset={staged['asset_name']}, boxes={len(doc.boxes)})",
            )
        elif staged["kind"] == "v2":
            self.logger.info("File I/O", f"Opened v2 script '{file_path}' (boxes={len(doc.boxes)})")
        elif staged["kind"] == "text":
            self.logger.info("File I/O", f"Opened plain text file '{file_path}' ({len(plain_text)} chars)")
        return True

