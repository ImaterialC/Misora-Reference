    def _on_box0_metadata_edited(self) -> bool:
        """Triggered on keystroke when editing Episode Title, Subtitle, or Synopsis in Box 0. Returns True if mutated (BUG-30)."""
        if not self.current_doc or not self.current_doc.has_metadata():
            return False
        if not getattr(self, "is_box0_active", False):
            return False
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            return False
        if hasattr(self, "panel_box0_metadata") and not self._is_widget_packed(self.panel_box0_metadata):
            return False
        self._flush_quick_edit_session()
        meta = self.current_doc.get_metadata()
        old_title = meta.get("title", "")
        old_subtitle = meta.get("subtitle", "")
        old_summary = meta.get("summary", "")

        new_title = self.var_box0_title.get()
        new_subtitle = self.var_box0_subtitle.get()
        new_summary = self.txt_box0_summary.get("1.0", "end-1c")

        if (old_title, old_subtitle, old_summary) != (new_title, new_subtitle, new_summary):
            self.undo_journal.record(
                MetadataDelta(
                    file_path=str(self.current_file_path or ""),
                    old_title=old_title,
                    new_title=new_title,
                    old_subtitle=old_subtitle,
                    new_subtitle=new_subtitle,
                    old_summary=old_summary,
                    new_summary=new_summary,
                ),
                label="Edit story metadata (Box 0)"
            )
            self.current_doc.set_metadata(title=new_title, subtitle=new_subtitle, summary=new_summary)
            self._mark_document_dirty(self.current_file_path)
            if hasattr(self, "_card_widgets") and -1 in self._card_widgets:
                c0_txt = self._card_widgets[-1].get("txt")
                if c0_txt and c0_txt.winfo_exists():
                    c0_txt.delete("1.0", tk.END)
                    c0_txt.insert("1.0", new_summary)
            self._update_box0_char_counter()
            self._update_raw_view()
            return True
        return False

    def _navigate_pinned_speaker(self, direction: str) -> None:
        """Navigate Prev/Next strictly within current StoryDocument matching _pinned_speaker_name (no wrap-around; U-02)."""
        self._flush_quick_edit_session()
        doc = self.current_doc
        if not doc or not doc.boxes:
            return
        target_sp = self._pinned_speaker_name
        matches = [i for i, b in enumerate(doc.boxes) if b.speaker == target_sp]
        disp = target_sp if target_sp else "(Narration)"
        total_m = len(matches)

        if direction == "next":
            start = 0 if getattr(self, "is_box0_active", False) else (self.current_box_idx + 1)
            nxt = next((i for i in matches if i >= start), None)
            if nxt is None:
                self.show_toast(f"Speaker {disp} — this is the last time speaking in this chapter")
                return
            self.is_box0_active = False
            self.current_box_idx = nxt
            k = matches.index(nxt) + 1
        else:
            if getattr(self, "is_box0_active", False):
                self.show_toast(f"Speaker {disp} — this is the first time speaking in this chapter")
                return
            prv = next((i for i in reversed(matches) if i < self.current_box_idx), None)
            if prv is None:
                self.show_toast(f"Speaker {disp} — this is the first time speaking in this chapter")
                return
            self.is_box0_active = False
            self.current_box_idx = prv
            k = matches.index(prv) + 1

        if self.var_continuous_view.get():
            self._focus_continuous_box(self.current_box_idx, move_cursor=True)
        else:
            self._update_views()
        self.show_toast(f"Speaker {disp} — Box #{self.current_box_idx + 1} ({k} of {total_m})")

    def on_prev_box(self) -> None:
        self._flush_quick_edit_session()
        self._close_speaker_autocomplete()
        if getattr(self, "_is_speaker_pinned", False) and self._pinned_speaker_name is not None:
            self._navigate_pinned_speaker("prev")
            return
        if self.is_box0_active:
            return

        if self.current_doc and self.current_box_idx == 0:
            if self.current_doc.has_metadata():
                self.is_box0_active = True
                if self.var_continuous_view.get():
                    self._focus_continuous_box(-1, move_cursor=True)
                else:
                    self._update_views()
            return

        if self.current_doc and self.current_box_idx > 0:
            self.current_box_idx -= 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
            else:
                self._update_views()

    def on_next_box(self) -> None:
        self._flush_quick_edit_session()
        self._close_speaker_autocomplete()
        if getattr(self, "_is_speaker_pinned", False) and self._pinned_speaker_name is not None:
            self._navigate_pinned_speaker("next")
            return
        if self.is_box0_active:
            self.is_box0_active = False
            self.current_box_idx = 0
            if self.var_continuous_view.get():
                self._focus_continuous_box(0, move_cursor=True)
            else:
                self._update_views()
            return

        if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
            self.current_box_idx += 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
            else:
                self._update_views()

    def is_box_locked(self, box_idx: int) -> bool:
        """Check if dialogue box at box_idx is locked against translation / batch mutations (Rule 20 D8 / S06)."""
        if self.current_doc and 0 <= box_idx < len(self.current_doc.boxes):
            b_uid = _get_box_uid(self.current_doc.boxes[box_idx])
            if b_uid is not None and b_uid in getattr(self, "_locked_box_uids", set()):
                return True
        return box_idx in getattr(self, "_locked_boxes", set())

    def _on_toggle_card_lock(self, box_idx: int) -> None:
        """Toggle Translation Lock on a specific dialogue box card."""
        if not self.current_doc or not self.current_doc.boxes:
            return
        if not (0 <= box_idx < len(self.current_doc.boxes)):
            return
        self.current_box_idx = box_idx
        self.is_box0_active = False
        self.on_toggle_lock_current_box()

    def on_toggle_lock_current_box(self) -> None:
        """Toggle Translation Lock on active dialogue box (Ctrl+L / Rule 20 D8 / S06)."""
        if not self.current_doc or not self.current_doc.boxes:
            return
        if getattr(self, "is_box0_active", False):
            self.show_toast("Box 0 metadata cannot be locked.")
            return
        b_idx = self.current_box_idx
        if not (0 <= b_idx < len(self.current_doc.boxes)):
            return
        box = self.current_doc.boxes[b_idx]
        b_uid = _get_box_uid(box)

        if not hasattr(self, "_locked_box_uids"):
            self._locked_box_uids = set()
        if not hasattr(self, "_locked_boxes"):
            self._locked_boxes = set()

        is_currently_locked = (b_uid is not None and b_uid in self._locked_box_uids) or (b_idx in self._locked_boxes)
        if is_currently_locked:
            if b_uid is not None:
                self._locked_box_uids.discard(b_uid)
            self._locked_boxes.discard(b_idx)
            self.show_toast(f"🔓 Box {b_idx + 1} unlocked")
        else:
            if b_uid is not None:
                self._locked_box_uids.add(b_uid)
            self._locked_boxes.add(b_idx)
            self.show_toast(f"🔒 Box {b_idx + 1} locked from batch/paste edits")

        if self.current_file_path:
            cur_p = Path(self.current_file_path).resolve()
            if cur_p in self.open_documents:
                self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
        if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
            if hasattr(self, "_patch_as_visible_card_header"):
                self._patch_as_visible_card_header(b_idx)
            if hasattr(self, "_sync_as_active_highlight"):
                self._sync_as_active_highlight()
            self._update_raw_view()
        else:
            self._update_views()

    def _resync_box_indices_from_uids(self) -> None:
        """Re-sync positional indices (_locked_boxes, _modified_boxes, _original_box_texts) from authoritative UIDs (S06 / S07)."""
        if self.current_doc and self.current_doc.boxes:
            if hasattr(self, "_locked_box_uids"):
                self._locked_boxes = {i for i, b in enumerate(self.current_doc.boxes) if _get_box_uid(b) in self._locked_box_uids}
            if hasattr(self, "_modified_box_uids"):
                self._modified_boxes = {i for i, b in enumerate(self.current_doc.boxes) if _get_box_uid(b) in self._modified_box_uids}
            if hasattr(self, "_original_jp_by_uid"):
                self._original_box_texts = {i: self._original_jp_by_uid.get(_get_box_uid(b), "") for i, b in enumerate(self.current_doc.boxes)}
        else:
            self._locked_boxes = set()
            self._modified_boxes = set()
            self._original_box_texts = {}

    def _get_dialogue_measure_font(self) -> tkfont.Font:
        """Return a cached tkfont.Font matching the active dialogue editor font."""
        d_fam, d_weight = self._resolve_active_dialogue_font_parts()
        d_sz = self.dialogue_font_size
        weight = d_weight or "normal"
        cached = getattr(self, "_dialogue_measure_font", None)
        if cached is None:
            cached = tkfont.Font(root=self, family=d_fam, size=d_sz, weight=weight)
            self._dialogue_measure_font = cached
        else:
            try:
                if (
                    cached.cget("family") != d_fam
                    or int(cached.cget("size")) != d_sz
                    or cached.cget("weight") != weight
                ):
                    cached.configure(family=d_fam, size=d_sz, weight=weight)
            except Exception:
                cached = tkfont.Font(root=self, family=d_fam, size=d_sz, weight=weight)
                self._dialogue_measure_font = cached
        return cached

    def _get_ruler_measure_font(self) -> tkfont.Font:
        """Return a cached tkfont.Font locked to Nunito Bold for constant 54d ruler calibration (U19)."""
        if hasattr(self, "font_manager"):
            r_fam, r_weight = self.font_manager.resolve_font_parts(
                PRESET_GLOBAL, available_families=self._get_available_font_families()
            )
        else:
            r_fam, r_weight = ("Segoe UI", None)
        r_sz = self.dialogue_font_size
        weight = r_weight or "normal"
        cached = getattr(self, "_ruler_measure_font", None)
        if cached is None:
            cached = tkfont.Font(root=self, family=r_fam, size=r_sz, weight=weight)
            self._ruler_measure_font = cached
        else:
            try:
                if (
                    cached.cget("family") != r_fam
                    or int(cached.cget("size")) != r_sz
                    or cached.cget("weight") != weight
                ):
                    cached.configure(family=r_fam, size=r_sz, weight=weight)
            except Exception:
                cached = tkfont.Font(root=self, family=r_fam, size=r_sz, weight=weight)
                self._ruler_measure_font = cached
        return cached

    def _get_54d_reference_safe_w(self) -> int:
        """Return canonical 54 digit-width pixel boundary using Nunito Bold reference font (U-07)."""
        rf = self._get_ruler_measure_font()
        sample = "1234567890" * (DIALOGUE_MAX_DIGITS // 10) + "1234567890"[: (DIALOGUE_MAX_DIGITS % 10)]
        return max(1, int(rf.measure(sample)))

    def _measure_dialogue_metrics(self, text: str) -> Dict[str, Any]:
        """Shared pixel-calibrated dialogue measurement helper (S17 / S02 / S09 U-07).

        Uses constant Nunito Bold ruler font for `safe_w` (54 digit-widths)
        and active editor font for rendered line widths, with O(1) fast-path
        for non-overflowing lines and O(log L) binary search when overflowing.
        """
        f = self._get_dialogue_measure_font()
        safe_w = self._get_54d_reference_safe_w()
        digit_w = safe_w / float(DIALOGUE_MAX_DIGITS)
        placeholder_sample = "PlayerName"

        raw_lines = text.split("\n") if text else [""]
        line_metrics: List[Dict[str, Any]] = []

        for line_no, raw_line in enumerate(raw_lines, start=1):
            units: List[Tuple[int, str]] = []
            pos = 0
            for m in NGUI_TOKEN_RE.finditer(raw_line):
                if m.start() > pos:
                    for j in range(pos, m.start()):
                        units.append((j, raw_line[j]))
                tok = m.group(0)
                ruby_m = RUBY_RE.fullmatch(tok)
                if ruby_m:
                    base_start = m.start(3)
                    base_end = m.end(3)
                    if base_start >= 0 and base_end >= base_start:
                        for j in range(base_start, base_end):
                            units.append((j, raw_line[j]))
                elif PLACEHOLDER_RE.fullmatch(tok):
                    units.append((m.start(), placeholder_sample))
                pos = m.end()
            if pos < len(raw_line):
                for j in range(pos, len(raw_line)):
                    units.append((j, raw_line[j]))

            full_rendered = "".join(piece for _, piece in units)
            pixel_width = int(f.measure(full_rendered)) if full_rendered else 0
            overflow_raw_start: Optional[int] = None

            if pixel_width > safe_w and units:
                lo, hi = 1, len(units)
                while lo < hi:
                    mid = (lo + hi) // 2
                    w_mid = int(f.measure("".join(piece for _, piece in units[:mid])))
                    if w_mid > safe_w:
                        hi = mid
                    else:
                        lo = mid + 1
                overflow_raw_start = units[lo - 1][0]

            line_metrics.append({
                "line_no": line_no,
                "pixel_width": pixel_width,
                "overflow_raw_start": overflow_raw_start,
                "raw_len": len(raw_line),
            })

        line_count = len(raw_lines)
        return {
            "safe_w": safe_w,
            "digit_w": digit_w,
            "line_count": line_count,
            "has_line_overflow": line_count >= 4,
            "has_width_overflow": any(l["overflow_raw_start"] is not None for l in line_metrics),
            "lines": line_metrics,
        }

    def _update_char_overflow_indicator(self, text: Optional[str] = None) -> None:
        """Update pixel-calibrated 54d x 3L indicator in dialogue header (U06, DEF-04)."""
        lbl = getattr(self, "lbl_char_overflow", None)
        if not lbl or not lbl.winfo_exists():
            return
        t = self.theme
        if getattr(self, "is_box0_active", False):
            lbl.config(text="Metadata (unmeasured)", fg=t["fg_muted"])
            return
        if text is None:
            if hasattr(self, "txt_dialogue") and self.txt_dialogue.winfo_exists():
                text = self.txt_dialogue.get("1.0", "end-1c")
            else:
                text = ""
        metrics = self._measure_dialogue_metrics(text)
        digit_w = max(1e-6, float(metrics["digit_w"]))
        max_px = max((l["pixel_width"] for l in metrics["lines"]), default=0)
        d_equiv = int(round(max_px / digit_w))
        line_count = metrics["line_count"]
        is_ov = bool(metrics["has_width_overflow"] or metrics["has_line_overflow"])
        ov_fg = "#c9184a" if self._is_light_theme() else "#ff5c7c"
        d_prefix = ">" if (metrics["has_width_overflow"] and d_equiv <= DIALOGUE_MAX_DIGITS) else ""
        lbl.config(
            text=f"{d_prefix}{d_equiv}/{DIALOGUE_MAX_DIGITS}d · {line_count}/{DIALOGUE_MAX_LINES}L",
            fg=ov_fg if is_ov else t["fg_muted"],
        )

    def _apply_overflow_highlights(self, widget: Optional[tk.Text]) -> None:
        """Apply inline horizontal (>54d) and full-line vertical (>= 4 lines) overflow highlights (Box 0 & Preview immune)."""
        if not widget or not widget.winfo_exists():
            return
        if widget is getattr(self, "txt_dialogue_preview", None):
            try:
                widget.tag_remove("line_overflow", "1.0", tk.END)
            except Exception:
                pass
            return
        if getattr(self, "is_box0_active", False) and widget in (
            getattr(self, "txt_dialogue", None),
            getattr(self, "txt_dialogue_preview", None),
        ):
            try:
                widget.tag_remove("line_overflow", "1.0", tk.END)
            except Exception:
                pass
            return
        try:
            widget.tag_remove("line_overflow", "1.0", tk.END)
            text = widget.get("1.0", "end-1c")
            metrics = self._measure_dialogue_metrics(text)
            for info in metrics["lines"]:
                ln = info["line_no"]
                ov_start = info["overflow_raw_start"]
                if ln >= 4:
                    widget.tag_add("line_overflow", f"{ln}.0", f"{ln}.end")
                elif ov_start is not None:
                    widget.tag_add("line_overflow", f"{ln}.{ov_start}", f"{ln}.end")
        except Exception:
            pass

    def _apply_gutter_overflow_tag(self, gutter_widget: Optional[tk.Text]) -> None:
        """Color vertical line-number gutter red from line 4+ (3 or more linebreaks)."""
        if not gutter_widget or not gutter_widget.winfo_exists():
            return
        if getattr(self, "is_box0_active", False) and gutter_widget == getattr(self, "gutter_clean", None):
            try:
                gutter_widget.tag_remove("gutter_overflow", "1.0", tk.END)
            except Exception:
                pass
            return
        try:
            ov_fg = "#ff5c7c" if not self._is_light_theme() else "#c9184a"
            d_sz = self.dialogue_font_size
            gutter_widget.tag_configure(
                "gutter_overflow",
                foreground=ov_fg,
                font=self._get_dialogue_font_tuple(d_sz, "bold"),
            )
            gutter_widget.tag_remove("gutter_overflow", "1.0", tk.END)
            total_lines = int(gutter_widget.index("end-1c").split(".")[0])
            if total_lines >= 4:
                gutter_widget.tag_add("gutter_overflow", "4.0", tk.END)
        except Exception:
            pass

    def _draw_single_pixel_ruler(self, canvas: tk.Canvas, x0: int) -> None:
        """Render tick marks and constant 54 digit-width overflow zone on a Canvas ruler (U19)."""
        if not canvas or not canvas.winfo_exists():
            return
        t = self.theme
        light = self._is_light_theme()
        gutter_bg = "#e8e8e8" if light else "#2d2d30"
        gutter_fg = "#707070" if light else "#858585"
        red_zone_bg = "#ffd6dc" if light else "#4a1c24"
        red_fg = "#c9184a" if light else "#ff5c7c"
        marker_fg = t["misora_pink"]

        canvas.configure(bg=gutter_bg)
        canvas.delete("all")

        safe_w = self._get_54d_reference_safe_w()
        digit_w = safe_w / float(DIALOGUE_MAX_DIGITS)
        ch = max(20, int(canvas.winfo_height() or 20))
        cw = max(int(canvas.winfo_width() or 0), int(x0 + safe_w + 180))

        # Red overflow zone past 54 digit-widths
        ov_x = x0 + safe_w
        canvas.create_rectangle(ov_x, 0, cw, ch, fill=red_zone_bg, outline="")
        canvas.create_line(x0, ch - 1, cw, ch - 1, fill=gutter_fg)

        col = 0
        while True:
            tx = x0 + int(round(col * digit_w))
            if tx > cw - 8:
                break
            is_major = (col % 10 == 0) or (col == DIALOGUE_MAX_DIGITS)
            tick_h = 8 if is_major else 4
            tick_col = red_fg if col > DIALOGUE_MAX_DIGITS else (marker_fg if col == DIALOGUE_MAX_DIGITS else gutter_fg)
            canvas.create_line(tx, ch - tick_h - 1, tx, ch - 1, fill=tick_col, width=2 if col == DIALOGUE_MAX_DIGITS else 1)
            if is_major:
                if col == DIALOGUE_MAX_DIGITS:
                    canvas.create_text(
                        ov_x - 3, 2, text=f"{DIALOGUE_MAX_DIGITS}d", anchor="ne", fill=tick_col, font=("Segoe UI", 7, "bold")
                    )
                elif col != 50:
                    canvas.create_text(
                        tx + 2, 2, text=str(col), anchor="nw", fill=tick_col, font=("Segoe UI", 7, "normal")
                    )
            if col == 50:
                col = DIALOGUE_MAX_DIGITS
            elif col == DIALOGUE_MAX_DIGITS:
                col = 55
            else:
                col += 5

        canvas.create_line(ov_x, 0, ov_x, ch, fill=marker_fg, width=2)
        canvas.create_text(ov_x + 5, 2, text=f">{DIALOGUE_MAX_DIGITS}d", anchor="nw", fill=red_fg, font=("Segoe UI", 7, "bold"))

    def _redraw_pixel_rulers(self) -> None:
        """Redraw both Clean and All Script Canvas rulers aligned to editor text origins."""
        if hasattr(self, "ruler_clean") and self.ruler_clean.winfo_exists():
            x0_clean = (self.gutter_clean.winfo_reqwidth() + 2 if getattr(self, "show_line_numbers", True) and hasattr(self, "gutter_clean") else 0) + 11
            try:
                if self.txt_dialogue.winfo_ismapped() and self.ruler_clean.winfo_ismapped():
                    x0_clean = (self.txt_dialogue.winfo_rootx() - self.ruler_clean.winfo_rootx()) + int(self.txt_dialogue.cget("bd") or 1) + int(self.txt_dialogue.cget("padx") or 10)
            except Exception:
                pass
            self._draw_single_pixel_ruler(self.ruler_clean, max(0, x0_clean))

        if hasattr(self, "ruler_cont") and self.ruler_cont.winfo_exists():
            x0_cont = 33
            try:
                vis_cards = getattr(self, "_as_visible_cards", {})
                first_txt = next(
                    (c.txt_body for c in vis_cards.values() if c and c.winfo_exists() and c.txt_body.winfo_ismapped()),
                    None,
                )
                if first_txt is not None and self.ruler_cont.winfo_ismapped():
                    x0_cont = (
                        (first_txt.winfo_rootx() - self.ruler_cont.winfo_rootx())
                        + int(first_txt.cget("bd") or 1)
                        + int(first_txt.cget("padx") or 8)
                    )
            except Exception:
                pass
            self._draw_single_pixel_ruler(self.ruler_cont, max(0, x0_cont))

    def on_revert_box(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    def on_insert_playername(self) -> None:
        self.apply_ngui_wrapper("{playername}", "")

    def _build_xuat_batch_targets(
        self,
        doc: Any,
        boxes_or_indices: Iterable[Any],
        orig_jp_map: Dict[int, str],
    ) -> Tuple[List[BatchSyncTarget], Dict[str, Any]]:
        """Resolve modified boxes/indices to deterministic BatchSyncTargets and caller metadata."""
        targets: List[BatchSyncTarget] = []
        meta: Dict[str, Any] = {
            "uid_to_indices": {},
            "index_to_uid": {},
            "token_to_indices": {},
            "token_to_uid": {},
            "ineligible_indices": set(),
            "ineligible_uids": set(),
            "ineligible_box_count": 0,
        }
        ineligible_tokens: Set[str] = set()
        boxes = getattr(doc, "boxes", None) if doc else None
        for seq, item in enumerate(boxes_or_indices):
            if isinstance(item, int):
                b_idx = item
                if not boxes or not (0 <= b_idx < len(boxes)):
                    meta["ineligible_indices"].add(b_idx)
                    ineligible_tokens.add(f"idx:{b_idx}")
                    continue
                box_obj = boxes[b_idx]
            else:
                box_obj = item
                if box_obj is None:
                    continue
                b_idx = getattr(box_obj, "index", -1)

            b_uid = _get_box_uid(box_obj)
            if b_idx >= 0:
                meta["index_to_uid"][b_idx] = b_uid
                if b_uid is not None:
                    meta["uid_to_indices"].setdefault(b_uid, set()).add(b_idx)

            orig_key = ""
            if b_uid is not None:
                # Prefer document's orig_jp_map before global sync_manager cache; no positional fallback
                orig_key = orig_jp_map.get(b_uid, "") or self.sync_manager.get_jp_key(b_uid, "")
            elif boxes and hasattr(self, "_original_box_texts") and 0 <= b_idx < len(boxes):
                orig_key = self._original_box_texts.get(b_idx, "")

            if not orig_key:
                if b_idx >= 0:
                    meta["ineligible_indices"].add(b_idx)
                if b_uid is not None:
                    meta["ineligible_uids"].add(b_uid)
                ineligible_tokens.add(f"uid:{b_uid}" if b_uid is not None else (f"idx:{b_idx}" if b_idx >= 0 else f"pos:{seq}"))
                continue

            token = f"uid:{b_uid}" if b_uid is not None else (f"idx:{b_idx}" if b_idx >= 0 else f"pos:{seq}")
            meta["token_to_uid"][token] = b_uid
            if b_idx >= 0:
                meta["token_to_indices"].setdefault(token, set()).add(b_idx)

            norm_exact = normalize_xuat_key(orig_key, strip_ngui=False)
            norm_stripped = normalize_xuat_key(orig_key, strip_ngui=True)
            targets.append(
                BatchSyncTarget(
                    target_token=token,
                    box_uid=b_uid,
                    jp_key=orig_key,
                    norm_key=norm_exact,
                    new_english=box_obj.clean_text,
                    box_index=b_idx,
                    norm_key_stripped=norm_stripped,
                )
            )
        meta["ineligible_box_count"] = len(ineligible_tokens)
        return targets, meta

    @staticmethod
    def _clearable_xuat_sets(result: BatchSyncResult, meta: Dict[str, Any], extra_uids: Optional[Set[int]] = None) -> Tuple[Set[int], Set[int], Set[str]]:
        """Map BatchSyncResult token outcomes back to clearable UIDs, indices, and retained failed tokens."""
        clearable_tokens = result.succeeded_tokens | result.unmatched_tokens
        failed_tokens = (
            result.conflict_skipped_tokens
            | result.freshness_failed_tokens
            | result.io_failed_tokens
        )
        clearable_uids: Set[int] = {
            uid for tok, uid in meta["token_to_uid"].items()
            if uid is not None and tok in clearable_tokens
        } | set(meta["ineligible_uids"]) | (set(extra_uids) if extra_uids else set())

        clearable_indices: Set[int] = set(meta["ineligible_indices"])
        for tok in clearable_tokens:
            clearable_indices.update(meta["token_to_indices"].get(tok, ()))
        for uid, idxs in meta["uid_to_indices"].items():
            if uid in clearable_uids:
                clearable_indices.update(idxs)
        return clearable_uids, clearable_indices, failed_tokens

    def _sync_modified_boxes_to_xuat(
        self,
        doc: Any,
        boxes_or_indices: Iterable[Any],
        orig_jp_map: Dict[int, str],
        backup_dir: Optional[Path] = None,
    ) -> Tuple[BatchSyncResult, Dict[str, Any]]:
        """
        Synchronize modified boxes to XUAT dictionaries in a single bounded pass (S11b2 / Q-02b)
        with immutable JP keys, strict Translation\\en\\Text alignment, single batched conflict gate,
        pre-write freshness check, and granular outcome reporting.
        """
        targets, meta = self._build_xuat_batch_targets(doc, boxes_or_indices, orig_jp_map)
        ineligible_count = int(meta.get("ineligible_box_count", 0) or 0)
        if not self.var_sync_xuat.get() or not self.xuat_search_roots or not doc or not getattr(doc, "boxes", None):
            return BatchSyncResult(), meta
        if not targets:
            if ineligible_count > 0:
                self.logger.info(
                    "XUAT Sync",
                    f"Synced 0/0 box(es) across 0 XUAT file(s) in 0.000s (scanned 0 files, 0 lines); "
                    f"skipped {ineligible_count} ineligible box(es) without JP key",
                )
            return BatchSyncResult(), meta

        def _prompt_c1_batch(conflicts: List[BatchConflictItem]) -> bool:
            if len(conflicts) == 1:
                c = conflicts[0]
                files_str = ", ".join(c.matched_files)
                prompt_msg = (
                    f"Conflicting translations found in XUAT dictionaries for:\n"
                    f"'{c.jp_key}'\n\n"
                    f"Conflicting file(s): {files_str}\n\n"
                    f"Do you want to overwrite all occurrences with:\n"
                    f"'{c.new_english}'?"
                )
            else:
                preview_lines = [
                    f"- '{c.jp_key}' ({', '.join(c.matched_files)})"
                    for c in conflicts[:8]
                ]
                if len(conflicts) > 8:
                    preview_lines.append(f"...and {len(conflicts) - 8} more key(s)")
                prompt_msg = (
                    f"Conflicting translations found in XUAT dictionaries for {len(conflicts)} keys:\n"
                    + "\n".join(preview_lines)
                    + "\n\nDo you want to overwrite all conflicting occurrences with the new translations?"
                )
            return bool(messagebox.askyesno("XUAT Translation Conflict", prompt_msg))

        result = self.sync_manager.batch_sync(
            targets=targets,
            search_roots=self.xuat_search_roots,
            backup=True,
            backup_dir=backup_dir,
            conflict_callback=_prompt_c1_batch,
            is_excluded_fn=_is_excluded_xuat_file,
            resolve_roots_fn=resolve_xuat_text_roots,
            backup_path_fn=make_collision_resistant_backup_path,
        )

        if result.c3_conflict_keys:
            self.logger.warning(
                "XUAT Sync",
                f"Skipped C3 (Same-JP/Different-EN) conflict key(s) and retained boxes for retry: {', '.join(result.c3_conflict_keys)}",
            )
        if result.c1_declined_keys:
            self.logger.warning(
                "XUAT Sync",
                f"Skipped declined C1 conflict key(s) and retained boxes for retry: {', '.join(result.c1_declined_keys)}",
            )
        if result.freshness_aborted_files:
            self.logger.warning(
                "XUAT Sync",
                f"Aborted Stage 4 freshness-modified XUAT file(s) and retained boxes for retry: {', '.join(result.freshness_aborted_files)}",
            )
        if result.io_failed_files:
            self.logger.warning(
                "XUAT Sync",
                f"Failed atomic write on XUAT file(s) and retained boxes for retry: {', '.join(result.io_failed_files)}",
            )

        ineligible_suffix = f"; skipped {ineligible_count} ineligible box(es) without JP key" if ineligible_count > 0 else ""
        self.logger.info(
            "XUAT Sync",
            f"Synced {len(result.succeeded_tokens)}/{len(targets)} box(es) across {len(result.synced_files)} XUAT file(s) "
            f"in {result.elapsed_seconds:.3f}s (scanned {result.files_scanned} files, {result.total_lines_scanned} lines){ineligible_suffix}",
        )
        return result, meta

    # -------------------------------------------------------------------------
    # Save & Patch Actions (Byte-Exact In-Place Repack)
    # -------------------------------------------------------------------------
    @staticmethod
    def _box_structural_signature(
        box: Any,
        text_override: Optional[str] = None,
    ) -> Tuple[str, str, int, str, Tuple[int, ...]]:
        """Build per-box structural identity signature (MAP-011 / DEC-21)."""
        kind = str(getattr(box, "kind", "") or "")
        speaker = str(getattr(box, "speaker", "") or "")
        segs = getattr(box, "segs", None) or []
        seg_count = len(segs)
        text_val = getattr(box, "clean_text", "") if text_override is None else text_override
        cmd_ids = tuple(
            int(seg.record.cmd_id)
            for seg in segs
            if getattr(seg, "record", None) is not None
        )
        return (kind, speaker, seg_count, text_val, cmd_ids)

    @classmethod
    def _build_doc_structural_signatures(
        cls,
        doc: Any,
        text_overrides: Optional[Dict[int, str]] = None,
    ) -> List[Tuple[str, str, int, str, Tuple[int, ...]]]:
        """Return ordered per-box structural signatures for a StoryDocument (MAP-011)."""
        if not doc or not getattr(doc, "boxes", None):
            return []
        overrides = text_overrides or {}
        return [
            cls._box_structural_signature(box, text_override=overrides.get(i))
            for i, box in enumerate(doc.boxes)
        ]

    def _snapshot_and_remap_doc_metadata(
        self,
        old_doc: Any,
        old_entry: Optional[Dict[str, Any]],
        new_doc: Any,
        expected_doc: Optional[Any] = None,
        allow_unlocked_mismatch: bool = False,
    ) -> Tuple[bool, Set[int], Dict[int, str], Set[int], str]:
        """Verify structural box identity and remap locks, JP keys, and modified UIDs (MAP-011).

        len(new_doc.boxes) == len(old_doc.boxes) is ONLY a necessary pre-check, never
        sufficient proof of identity. Requires full ordered structural signature parity
        (allowing ordinal tie-breaking only when the full box sequence is unchanged)
        alongside get_document_stable_locks() / restore_stable_locks().
        Returns (ok, new_locked_uids, new_jp_by_uid, new_modified_uids, error_reason).
        """
        entry = old_entry if isinstance(old_entry, dict) else {}
        old_locked_uids = set(entry.get("locked_box_uids", set()) or ())
        old_jp_by_uid = dict(entry.get("original_jp_by_uid", {}) or {})
        old_modified_uids = set(entry.get("modified_box_uids", set()) or ())

        new_boxes = getattr(new_doc, "boxes", None) or []
        if old_doc is None:
            new_jp = {
                _get_box_uid(b): b.clean_text
                for b in new_boxes
                if _get_box_uid(b) is not None
            }
            return True, set(), new_jp, set(), ""

        old_boxes = getattr(old_doc, "boxes", None) or []
        ref_doc = expected_doc if expected_doc is not None else old_doc
        ref_boxes = getattr(ref_doc, "boxes", None) or []

        stable_locks = get_document_stable_locks(old_doc, old_locked_uids, old_jp_by_uid)

        if len(new_boxes) != len(ref_boxes):
            return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(ref_boxes)})"

        if len(new_boxes) != len(old_boxes):
            if old_locked_uids or not allow_unlocked_mismatch:
                return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(old_boxes)})"

        ref_sigs = self._build_doc_structural_signatures(ref_doc)
        new_sigs = self._build_doc_structural_signatures(new_doc)

        if new_sigs != ref_sigs:
            if old_locked_uids or expected_doc is not None or not allow_unlocked_mismatch:
                if sorted(new_sigs) == sorted(ref_sigs):
                    reason = "boxes reordered or swapped on disk"
                else:
                    old_sigs = self._build_doc_structural_signatures(old_doc)
                    locked_ambiguous = any(
                        old_sigs.count(old_sigs[i]) > 1 or new_sigs.count(old_sigs[i]) > 1
                        for i, b in enumerate(old_boxes)
                        if _get_box_uid(b) in old_locked_uids
                    )
                    reason = (
                        "ambiguous duplicate locked box under changed layout"
                        if locked_ambiguous
                        else "structural box signature mismatch"
                    )
                return False, set(), {}, set(), reason
            new_jp = {
                _get_box_uid(b): b.clean_text
                for b in new_boxes
                if _get_box_uid(b) is not None
            }
            return True, set(), new_jp, set(), ""

        if not old_locked_uids and allow_unlocked_mismatch:
            new_jp = {
                _get_box_uid(b): b.clean_text
                for b in new_boxes
                if _get_box_uid(b) is not None
            }
            return True, set(), new_jp, set(), ""

        for i, old_box in enumerate(old_boxes):
            old_uid = _get_box_uid(old_box)
            if old_uid is not None and old_uid in old_locked_uids:
                if self._box_structural_signature(new_boxes[i]) != self._box_structural_signature(old_box):
                    return False, set(), {}, set(), f"locked box {i} changed content or structure"

        new_locked_uids: Set[int] = set()
        new_jp_by_uid: Dict[int, str] = {}
        new_modified_uids: Set[int] = set()

        for i, new_box in enumerate(new_boxes):
            new_uid = _get_box_uid(new_box)
            if new_uid is None:
                continue
            old_box = old_boxes[i]
            old_uid = _get_box_uid(old_box)
            if old_uid is not None and old_uid in old_locked_uids:
                new_locked_uids.add(new_uid)
            if old_uid is not None and old_uid in old_modified_uids:
                new_modified_uids.add(new_uid)
            if old_uid is not None and old_uid in old_jp_by_uid:
                new_jp_by_uid[new_uid] = old_jp_by_uid[old_uid]
            else:
                new_jp_by_uid[new_uid] = new_box.clean_text

        if stable_locks:
            verified_uids, unresolved = restore_stable_locks(new_doc, stable_locks, new_jp_by_uid)
            if unresolved or verified_uids != new_locked_uids:
                return False, set(), {}, set(), "stable lock verification failed"

        return True, new_locked_uids, new_jp_by_uid, new_modified_uids, ""

    def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:
        """Reload an inactive diverged open_documents entry from disk without switching tabs (DEC-21)."""
        new_env = None
        try:
            old_doc = entry.get("doc")
            old_env = entry.get("env")
            old_jp = entry.get("original_jp_by_uid", {})
            old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
            sync_mgr = getattr(self, "sync_manager", None)

            if entry.get("is_bundle", False):
                b_doc, new_env, b_obj, _ = load_bundle_story(file_path)
                new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, file_path)
                new_jp = {
                    _get_box_uid(b): b.clean_text
                    for b in (getattr(b_doc, "boxes", None) or [])
                    if _get_box_uid(b) is not None
                }
                if sync_mgr is not None:
                    if hasattr(sync_mgr, "register_jp_keys"):
                        sync_mgr.register_jp_keys(new_jp)
                    elif hasattr(sync_mgr, "register_jp_key"):
                        for b_uid, jp_txt in new_jp.items():
                            sync_mgr.register_jp_key(b_uid, jp_txt)
                if old_doc is not b_doc and hasattr(self, "_prune_document_caches"):
                    self._prune_document_caches(
                        file_path,
                        old_doc,
                        extra_uids=[u for u in old_uids if u not in new_jp],
                    )
                if hasattr(self, "_norm_meta_path_key") and hasattr(self, "_original_metadata_by_path"):
                    meta_key = self._norm_meta_path_key(file_path)
                    if meta_key:
                        self._original_metadata_by_path.pop(meta_key, None)
                if old_env is not None and old_env is not new_env:
                    dispose_unity_env(old_env)
                entry["doc"] = b_doc
                entry["env"] = new_env
                entry["obj"] = b_obj
                entry["plain_text"] = ""
                entry["dirty"] = False
                entry["stale_disk_diverged"] = False
                entry["source_fingerprint"] = new_fp
                entry["boxes_count"] = len(b_doc.boxes)
                entry["locked_box_uids"] = set()
                entry["modified_box_uids"] = set()
                entry["original_jp_by_uid"] = dict(new_jp)
                entry["current_box_idx"] = 0
                entry["is_box0_active"] = False
                self._record_saved_checkpoint(file_path, b_doc, "")
                self._refresh_opened_files_list()
                return True

            decoded = read_text_file_strictly(file_path)
            v2_doc = StoryDocument.from_v2_text(decoded.text) if decoded.text.startswith("#!priconne-story") else None
            if v2_doc is not None:
                new_jp = {
                    _get_box_uid(b): b.clean_text
                    for b in (getattr(v2_doc, "boxes", None) or [])
                    if _get_box_uid(b) is not None
                }
                if sync_mgr is not None:
                    if hasattr(sync_mgr, "register_jp_keys"):
                        sync_mgr.register_jp_keys(new_jp)
                    elif hasattr(sync_mgr, "register_jp_key"):
                        for b_uid, jp_txt in new_jp.items():
                            sync_mgr.register_jp_key(b_uid, jp_txt)
            else:
                new_jp = {}

            if old_doc is not v2_doc and hasattr(self, "_prune_document_caches"):
                self._prune_document_caches(
                    file_path,
                    old_doc,
                    extra_uids=[u for u in old_uids if u not in new_jp],
                )
            if hasattr(self, "_norm_meta_path_key") and hasattr(self, "_original_metadata_by_path"):
                meta_key = self._norm_meta_path_key(file_path)
                if meta_key:
                    self._original_metadata_by_path.pop(meta_key, None)
            if old_env is not None:
                dispose_unity_env(old_env)

            entry["encoding"] = decoded.encoding
            entry["has_bom"] = decoded.has_bom
            entry["newline"] = decoded.newline
            if v2_doc is not None:
                entry["doc"] = v2_doc
                entry["env"] = None
                entry["obj"] = None
                entry["plain_text"] = ""
                entry["boxes_count"] = len(v2_doc.boxes)
                entry["original_jp_by_uid"] = dict(new_jp)
                self._record_saved_checkpoint(file_path, v2_doc, "")
            else:
                entry["doc"] = None
                entry["env"] = None
                entry["obj"] = None
                entry["plain_text"] = decoded.text
                entry["boxes_count"] = 0
                entry["original_jp_by_uid"] = {}
                self._record_saved_checkpoint(file_path, None, decoded.text)
            entry["dirty"] = False
            entry["stale_disk_diverged"] = False
            entry["locked_box_uids"] = set()
            entry["modified_box_uids"] = set()
            entry["current_box_idx"] = 0
            entry["is_box0_active"] = False
            self._refresh_opened_files_list()
            return True
        except Exception as ex_reload:
            if new_env is not None and new_env is not entry.get("env"):
                try:
                    dispose_unity_env(new_env)
                except Exception:
                    pass
            self.logger.exception(f"Failed reloading diverged file '{file_path.name}':", ex_reload)
            messagebox.showerror("Reload Failed", f"Failed to reload '{file_path.name}' from disk:\n{ex_reload}")
        return False

    def _prompt_external_bundle_conflict(
        self,
        file_path: Path,
        entry: Optional[Dict[str, Any]],
        is_active: bool,
        is_missing: bool = False,
    ) -> bool:
        """Prompt user on external .unity3d modification/deletion before save (DEC-18).

        Returns True ONLY when user explicitly chooses Overwrite Anyway (No).
        Returns False on Reload (Yes) or Cancel (None).
        """
        if is_missing:
            title = "Bundle Missing on Disk"
            prompt_msg = (
                f"'{file_path.name}' no longer exists on disk (deleted or moved externally).\n\n"
                "Yes = Reload from Disk (unavailable while missing; keeps edits in memory)\n"
                "No = Overwrite Anyway (recreates bundle from current in-memory edits)\n"
                "Cancel = Cancel Save"
            )
        else:
            title = "External Bundle Modified"
            prompt_msg = (
                f"'{file_path.name}' was modified externally on disk since it was loaded.\n\n"
                "Yes = Reload from Disk (discards unsaved edits)\n"
                "No = Overwrite Anyway (overwrites external changes on disk)\n"
                "Cancel = Cancel Save"
            )
        ans = messagebox.askyesnocancel(
            title,
            prompt_msg,
            default=messagebox.CANCEL,
            icon=messagebox.WARNING,
            parent=self,
        )
        if ans is None:
            return False
        if ans:
            if is_missing or not Path(file_path).is_file():
                if isinstance(entry, dict):
                    entry["dirty"] = True
                    entry["stale_disk_diverged"] = True
                if is_active:
                    self.is_dirty = True
                err_msg = (
                    f"Cannot reload '{file_path.name}' because the file is missing on disk. "
                    "Unsaved edits in memory have been preserved."
                )
                if getattr(self, "logger", None):
                    self.logger.warning("File I/O", err_msg)
                messagebox.showerror("Reload Failed", err_msg, parent=self)
                return False
            if is_active:
                old_doc = entry.get("doc") if isinstance(entry, dict) else None
                reloaded = self.open_file(file_path, reload_from_disk=True)
                if reloaded:
                    matched_k = self._find_open_doc_key(file_path) if hasattr(self, "_find_open_doc_key") else None
                    if matched_k and matched_k in self.open_documents:
                        reloaded_entry = self.open_documents[matched_k]
                        if reloaded_entry is not entry or reloaded_entry.get("doc") is not old_doc:
                            reloaded_entry["stale_disk_diverged"] = False
            elif isinstance(entry, dict):
                self._reload_diverged_entry_from_disk(file_path, entry)
            return False
        return True

    def _check_external_bundle_conflict_before_save(
        self,
        file_path: Path,
        entry: Optional[Dict[str, Any]],
        is_active: bool,
    ) -> Tuple[bool, Optional[str]]:
        """Run Layer 1 DEC-18 external modification preflight for .unity3d bundles.

        Returns (proceed_with_save, expected_source_sha256).
        """
        stored = entry.get("source_fingerprint") if isinstance(entry, dict) else None
        if not isinstance(stored, FileFingerprint):
            return True, None

        try:
            st = file_path.stat()
        except FileNotFoundError:
            overwrite = self._prompt_external_bundle_conflict(
                file_path, entry, is_active=is_active, is_missing=True
            )
            return (True, None) if overwrite else (False, None)
        except OSError as exc:
            if getattr(self, "logger", None):
                self.logger.error("File I/O", f"Failed inspecting bundle '{file_path}': {exc}")
            messagebox.showerror(
                "Save Failed",
                f"Cannot inspect bundle '{file_path.name}' on disk:\n{exc}",
                parent=self,
            )
            return False, None

        if (st.st_size, st.st_mtime_ns) == (stored.size, stored.mtime_ns):
            return True, stored.sha256

        try:
            live = compute_file_fingerprint(file_path)
        except FileNotFoundError:
            overwrite = self._prompt_external_bundle_conflict(
                file_path, entry, is_active=is_active, is_missing=True
            )
            return (True, None) if overwrite else (False, None)
        except (OSError, BundleIOError) as exc:
            if getattr(self, "logger", None):
                self.logger.error("File I/O", f"Failed hashing bundle '{file_path}': {exc}")
            messagebox.showerror(
                "Save Failed",
                f"Cannot read bundle '{file_path.name}' on disk:\n{exc}",
                parent=self,
            )
            return False, None

        if live.sha256 == stored.sha256:
            if isinstance(entry, dict):
                entry["source_fingerprint"] = live
            return True, live.sha256

        overwrite = self._prompt_external_bundle_conflict(
            file_path, entry, is_active=is_active, is_missing=False
        )
        return (True, None) if overwrite else (False, None)

    def _handle_stale_disk_diverged_before_save(
        self,
        file_path: Path,
        entry: Optional[Dict[str, Any]],
        is_active: bool,
    ) -> Tuple[bool, bool]:
        """Enforce DEC-21 save guard before DEC-18 or disk write when stale_disk_diverged is set.

        Returns (proceed_with_save, restore_flag_if_save_fails).
        """
        if not isinstance(entry, dict) or not entry.get("stale_disk_diverged", False):
            return True, False

        ans = messagebox.askyesnocancel(
            "Disk Copy Diverged",
            f"'{file_path.name}' was updated on disk, but reloading its in-memory cache failed.\n\n"
            "Yes: Reload from Disk (discard stale in-memory state)\n"
            "No: Overwrite Disk with Stale Memory\n"
            "Cancel: Abort Save",
            default=messagebox.CANCEL,
            icon=messagebox.WARNING,
        )
        if ans is None:
            return False, False
        if ans:
            if is_active:
                old_doc = entry.get("doc")
                self.open_file(file_path, reload_from_disk=True)
                matched_k = self._find_open_doc_key(file_path)
                if matched_k and matched_k in self.open_documents:
                    reloaded_entry = self.open_documents[matched_k]
                    if reloaded_entry is not entry or reloaded_entry.get("doc") is not old_doc:
                        reloaded_entry["stale_disk_diverged"] = False
            else:
                self._reload_diverged_entry_from_disk(file_path, entry)
            return False, False

        entry["stale_disk_diverged"] = False
        return True, True

