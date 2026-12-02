# misora.py PART 11/19 | ORIG L14268-L15710/26392 | SHA:a00dc33fc7cd
# SYMS: L14268:MisoraApp._measure_dialogue_metrics, L14337:MisoraApp._update_char_overflow_indicator, L14364:MisoraApp._apply_overflow_highlights, L14397:MisoraApp._apply_gutter_overflow_tag, L14422:MisoraApp._draw_single_pixel_ruler, L14475:MisoraApp._redraw_pixel_rulers, L14504:MisoraApp.on_revert_box, L14508:MisoraApp.on_insert_playername, L14511:MisoraApp._build_xuat_batch_targets, L14586:MisoraApp._clearable_xuat_sets, L14608:MisoraApp._sync_modified_boxes_to_xuat, L14701:MisoraApp._box_structural_signature, L14719:MisoraApp._build_doc_structural_signatures, L14734:MisoraApp._snapshot_and_remap_doc_metadata, L14844:MisoraApp._reload_diverged_entry_from_disk, L14964:MisoraApp._prompt_external_bundle_conflict, L15030:MisoraApp._check_external_bundle_conflict_before_save, L15091:MisoraApp._handle_stale_disk_diverged_before_save, L15131:MisoraApp.on_save, L15345:MisoraApp._save_active_document_state, L15384:MisoraApp._find_open_doc_key, L15401:MisoraApp._save_document_entry, L15534:MisoraApp.on_reload, L15541:MisoraApp.on_start_search, L15687:MisoraApp._reset_search_results_state, L15699:MisoraApp.on_cancel_search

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

    def on_save(self) -> bool:
        """Repack and save the active file in-place, with optional XUAT dictionary sync.

        Returns True on successful primary save, False on failure or no active file (S2).
        Secondary XUAT failure logs a warning, retains _modified_boxes, and returns True.
        """
        if not self.current_file_path:
            messagebox.showinfo("Nothing to Save", "No active file is open.")
            return False

        self._flush_quick_edit_session()
        cur_p = Path(self.current_file_path).resolve()
        matched_k = self._find_open_doc_key(cur_p)
        active_entry = self.open_documents.get(matched_k) if matched_k else None
        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
            cur_p, active_entry, is_active=True
        )
        if not proceed_save:
            return False

        bypass_dec18 = bool(restore_stale_on_fail)
        expected_bundle_sha256: Optional[str] = None
        if self.is_bundle_file and not bypass_dec18:
            proceed_dec18, expected_bundle_sha256 = self._check_external_bundle_conflict_before_save(
                cur_p, active_entry, is_active=True
            )
            if not proceed_dec18:
                return False

        try:
            backup_dir = self._get_backup_dir()

            if not self.is_bundle_file and not self.current_doc:
                if self.current_file_path.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(self.current_file_path, backup_dir, tag="bak")
                    shutil.copy2(self.current_file_path, bak_path)
                if not getattr(self, "var_preview_compiled", None) or not self.var_preview_compiled.get():
                    content = self.txt_continuous.get("1.0", "end-1c") if self.var_continuous_view.get() else self.txt_dialogue.get("1.0", "end-1c")
                    self._plain_text_content = content
                else:
                    content = self._plain_text_content
                doc_entry = self.open_documents.get(cur_p, {})
                enc = doc_entry.get("encoding", "utf-8")
                has_bom = bool(doc_entry.get("has_bom", False))
                nl = doc_entry.get("newline", None)
                write_atomic_encoded(self.current_file_path, content, encoding=enc, has_bom=has_bom, newline=nl)
                if cur_p in self.open_documents:
                    self.open_documents[cur_p]["dirty"] = False
                    self.open_documents[cur_p]["plain_text"] = content
                self.is_dirty = False
                self._record_saved_checkpoint(self.current_file_path, None, content)
                self.undo_journal.mark_saved(str(self.current_file_path))
                self._dirty_state_changed()
                self.lbl_status.config(text=f"[SAVED] {self.current_file_path.name} saved successfully!")
                self.logger.info("File I/O", f"Saved plain text file '{self.current_file_path}' (backup in {backup_dir.name if backup_dir else 'none'})")
                return True

            if getattr(self, "is_box0_active", False):
                self._on_box0_metadata_edited()
            elif not self.current_doc.boxes:
                # 0-box metadata-only story (BUG-19)
                pass
            elif self.var_preview_compiled.get():
                if 0 <= self.current_box_idx < len(self.current_doc.boxes):
                    box = self.current_doc.boxes[self.current_box_idx]
                    new_sp = self.speaker_var.get()
                    if new_sp != box.speaker:
                        self.current_doc.inject_box(self.current_box_idx, new_sp, box.clean_text)
            elif self.var_continuous_view.get():
                self._sync_continuous_box_from_widget()
                if 0 <= self.current_box_idx < len(self.current_doc.boxes):
                    box = self.current_doc.boxes[self.current_box_idx]
                    new_sp = self.speaker_var.get()
                    if new_sp != box.speaker:
                        self.current_doc.inject_box(self.current_box_idx, new_sp, box.clean_text)
            else:
                if 0 <= self.current_box_idx < len(self.current_doc.boxes):
                    box = self.current_doc.boxes[self.current_box_idx]
                    new_sp = self.speaker_var.get()
                    new_tx = self.txt_dialogue.get("1.0", "end-1c")
                    if new_tx != box.clean_text or new_sp != box.speaker:
                        self.current_doc.inject_box(self.current_box_idx, new_sp, new_tx)
                        self._modified_boxes.add(self.current_box_idx)
                        box = self.current_doc.boxes[self.current_box_idx]
                        b_uid = _get_box_uid(box)
                        if b_uid is not None:
                            if not hasattr(self, "_modified_box_uids"):
                                self._modified_box_uids = set()
                            self._modified_box_uids.add(b_uid)

            if self.is_bundle_file:
                if self.current_file_path.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(self.current_file_path, backup_dir, tag="bak")
                    shutil.copy2(self.current_file_path, bak_path)
                try:
                    written_size = save_bundle_story(
                        self.current_unity_env,
                        self.current_text_obj,
                        self.current_doc,
                        self.current_file_path,
                        backup_dir=None,
                        expected_source_sha256=expected_bundle_sha256,
                    )
                except ExternalBundleModifiedError:
                    if not self._prompt_external_bundle_conflict(
                        cur_p, active_entry, is_active=True, is_missing=not cur_p.is_file()
                    ):
                        if restore_stale_on_fail and isinstance(active_entry, dict):
                            active_entry["stale_disk_diverged"] = True
                        return False
                    written_size = save_bundle_story(
                        self.current_unity_env,
                        self.current_text_obj,
                        self.current_doc,
                        self.current_file_path,
                        backup_dir=None,
                        expected_source_sha256=None,
                    )
                self._refresh_entry_source_fingerprint(active_entry, cur_p)
                if isinstance(active_entry, dict):
                    active_entry["dirty"] = False
                elif cur_p in self.open_documents:
                    self.open_documents[cur_p]["dirty"] = False
                self.is_dirty = False
                self._record_saved_checkpoint(self.current_file_path, self.current_doc, "")
                self.undo_journal.mark_saved(str(self.current_file_path))
                self._dirty_state_changed()
                self.lbl_status.config(text=f"[SAVED & PATCHED] {self.current_file_path.name} ({written_size / 1024:.1f} KB) in-place successfully!")
                self.logger.info("File I/O", f"Patched bundle '{self.current_file_path}' ({written_size} bytes)")
            else:
                if self.current_file_path.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(self.current_file_path, backup_dir, tag="bak")
                    shutil.copy2(self.current_file_path, bak_path)
                v2_text = self.current_doc.to_v2_text()
                doc_entry = self.open_documents.get(cur_p, {})
                enc = doc_entry.get("encoding", "utf-8")
                has_bom = bool(doc_entry.get("has_bom", False))
                nl = doc_entry.get("newline", None)
                write_atomic_utf8(self.current_file_path, v2_text, encoding=enc, has_bom=has_bom, newline=nl)
                if cur_p in self.open_documents:
                    self.open_documents[cur_p]["dirty"] = False
                self.is_dirty = False
                self._record_saved_checkpoint(self.current_file_path, self.current_doc, "")
                self.undo_journal.mark_saved(str(self.current_file_path))
                self._dirty_state_changed()
                self.lbl_status.config(text=f"[SAVED] {self.current_file_path.name} saved successfully!")
                self.logger.info("File I/O", f"Saved v2 script '{self.current_file_path}'")

            if self.var_sync_xuat.get() and self.xuat_search_roots:
                try:
                    if self.current_doc and getattr(self.current_doc, "boxes", None) and getattr(self, "_original_jp_by_uid", None) is None:
                        self._original_jp_by_uid = {
                            _get_box_uid(b): b.clean_text for b in self.current_doc.boxes if _get_box_uid(b) is not None
                        }
                        for b_uid, jp in self._original_jp_by_uid.items():
                            self.sync_manager.register_jp_key(b_uid, jp)

                    if self._modified_boxes:
                        boxes_to_sync = sorted(self._modified_boxes)
                    elif (
                        self.current_doc
                        and getattr(self.current_doc, "boxes", None)
                        and not getattr(self, "is_box0_active", False)
                        and 0 <= self.current_box_idx < len(self.current_doc.boxes)
                    ):
                        boxes_to_sync = [self.current_box_idx]
                    else:
                        boxes_to_sync = []
                    result, meta = self._sync_modified_boxes_to_xuat(
                        doc=self.current_doc,
                        boxes_or_indices=boxes_to_sync,
                        orig_jp_map=getattr(self, "_original_jp_by_uid", {}),
                        backup_dir=backup_dir,
                    )
                    if result.synced_files:
                        files_str = ", ".join(sorted(result.synced_files))
                        self.lbl_status.config(text=self.lbl_status.cget("text") + f" | Synced XUAT file(s): {files_str}")
                        self.logger.info("XUAT Sync", f"Synced XUAT file(s): {files_str}")

                    clearable_uids, clearable_indices, failed_tokens = self._clearable_xuat_sets(result, meta)
                    if failed_tokens:
                        self.lbl_status.config(text=self.lbl_status.cget("text") + f" | (XUAT retained {len(failed_tokens)} box(es))")
                    ineligible_count = int(meta.get("ineligible_box_count", 0) or 0)
                    lbl = getattr(self, "lbl_status", None)
                    if ineligible_count > 0 and lbl is not None and (not hasattr(lbl, "winfo_exists") or lbl.winfo_exists()):
                        lbl.config(
                            text=lbl.cget("text") + f" | (XUAT skipped {ineligible_count} box(es) without JP key)"
                        )

                    self._modified_boxes -= clearable_indices
                    if hasattr(self, "_modified_box_uids"):
                        self._modified_box_uids -= clearable_uids
                    if cur_p in self.open_documents:
                        cached_uids = self.open_documents[cur_p].get("modified_box_uids", set())
                        self.open_documents[cur_p]["modified_box_uids"] = cached_uids - clearable_uids
                except Exception as xuat_err:
                    self.logger.warning("XUAT Sync", f"Secondary XUAT sync failed (primary save succeeded): {xuat_err}")
                    self.lbl_status.config(text=self.lbl_status.cget("text") + f" | (XUAT sync failed: {xuat_err})")
            else:
                self._modified_boxes.clear()
                if hasattr(self, "_modified_box_uids"):
                    self._modified_box_uids.clear()
                if cur_p in self.open_documents:
                    self.open_documents[cur_p]["modified_box_uids"] = set()

            return True

        except Exception as e:
            if restore_stale_on_fail and isinstance(active_entry, dict):
                active_entry["stale_disk_diverged"] = True
            self.logger.exception(f"Save/Patch failed for '{self.current_file_path}':", e)
            messagebox.showerror("Save Failed", f"Failed to repack or save:\n{e}")
            return False

    def _save_active_document_state(self) -> None:
        """Save mutable UI/view state for active document into open_documents cache (S06 / BUG-12)."""
        if not self.current_file_path:
            return
        cur_p = Path(self.current_file_path).resolve()
        if cur_p not in self.open_documents:
            return

        if not hasattr(self, "_modified_box_uids"):
            self._modified_box_uids = set()
        if not hasattr(self, "_locked_box_uids"):
            self._locked_box_uids = set()

        if self.current_doc and self.current_doc.boxes:
            for idx in getattr(self, "_modified_boxes", set()):
                if 0 <= idx < len(self.current_doc.boxes):
                    b_uid = _get_box_uid(self.current_doc.boxes[idx])
                    if b_uid is not None:
                        self._modified_box_uids.add(b_uid)
            for idx in getattr(self, "_locked_boxes", set()):
                if 0 <= idx < len(self.current_doc.boxes):
                    b_uid = _get_box_uid(self.current_doc.boxes[idx])
                    if b_uid is not None:
                        self._locked_box_uids.add(b_uid)

        entry = self.open_documents[cur_p]
        entry["current_box_idx"] = getattr(self, "current_box_idx", 0)
        entry["is_box0_active"] = getattr(self, "is_box0_active", False)
        entry["locked_box_uids"] = set(getattr(self, "_locked_box_uids", set()))
        entry["modified_box_uids"] = set(getattr(self, "_modified_box_uids", set()))
        if hasattr(self, "_original_jp_by_uid"):
            entry["original_jp_by_uid"] = dict(self._original_jp_by_uid)
        meta_key = self._norm_meta_path_key(cur_p)
        if meta_key and "original_metadata" not in entry and meta_key in getattr(self, "_original_metadata_by_path", {}):
            entry["original_metadata"] = dict(self._original_metadata_by_path[meta_key])
        if not self.current_doc:
            entry["plain_text"] = getattr(self, "_plain_text_content", "")
        entry["dirty"] = getattr(self, "is_dirty", False)

    def _find_open_doc_key(self, path: Union[str, Path]) -> Optional[Path]:
        """Find matching canonical Path key in open_documents normalized for Windows path casing (BUG-24)."""
        if not path or not hasattr(self, "open_documents") or not self.open_documents:
            return None
        try:
            target_norm = os.path.normcase(str(Path(path).resolve()))
        except Exception:
            target_norm = os.path.normcase(str(path))
        for k in self.open_documents.keys():
            try:
                k_norm = os.path.normcase(str(Path(k).resolve()))
            except Exception:
                k_norm = os.path.normcase(str(k))
            if k_norm == target_norm:
                return k if isinstance(k, Path) else Path(k)
        return None

    def _save_document_entry(self, path: Union[str, Path]) -> bool:
        """Save an open document entry to disk without switching active UI context (S06 / BUG-12)."""
        cur_p = Path(path).resolve()
        if cur_p == (Path(self.current_file_path).resolve() if self.current_file_path else None):
            return self.on_save()

        matched_k = self._find_open_doc_key(cur_p)
        if matched_k is None or matched_k not in self.open_documents:
            self.logger.warning("File I/O", f"Cannot save non-open document: {cur_p}")
            return False

        entry = self.open_documents[matched_k]
        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
            cur_p, entry, is_active=False
        )
        if not proceed_save:
            return False

        bypass_dec18 = bool(restore_stale_on_fail)
        expected_bundle_sha256: Optional[str] = None
        if entry.get("is_bundle", False) and not bypass_dec18:
            proceed_dec18, expected_bundle_sha256 = self._check_external_bundle_conflict_before_save(
                cur_p, entry, is_active=False
            )
            if not proceed_dec18:
                return False

        backup_dir = self._get_backup_dir()
        modified_uids = set(entry.get("modified_box_uids", set()))

        try:
            if entry.get("is_bundle", False):
                env = entry.get("env")
                obj = entry.get("obj")
                doc = entry.get("doc")
                if not doc:
                    if restore_stale_on_fail and isinstance(entry, dict):
                        entry["stale_disk_diverged"] = True
                    return False
                if cur_p.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(cur_p, backup_dir, tag="bak")
                    shutil.copy2(cur_p, bak_path)
                try:
                    written_size = save_bundle_story(
                        env,
                        obj,
                        doc,
                        cur_p,
                        backup_dir=None,
                        expected_source_sha256=expected_bundle_sha256,
                    )
                except ExternalBundleModifiedError:
                    if not self._prompt_external_bundle_conflict(
                        cur_p, entry, is_active=False, is_missing=not cur_p.is_file()
                    ):
                        if restore_stale_on_fail and isinstance(entry, dict):
                            entry["stale_disk_diverged"] = True
                        return False
                    written_size = save_bundle_story(
                        env,
                        obj,
                        doc,
                        cur_p,
                        backup_dir=None,
                        expected_source_sha256=None,
                    )
                self._refresh_entry_source_fingerprint(entry, cur_p)
                entry["dirty"] = False
                self._record_saved_checkpoint(cur_p, doc, "")
                self.undo_journal.mark_saved(str(cur_p))
                self.logger.info("File I/O", f"Saved inactive bundle '{cur_p}' ({written_size} bytes)")
            elif entry.get("doc") is not None:
                doc = entry.get("doc")
                if cur_p.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(cur_p, backup_dir, tag="bak")
                    shutil.copy2(cur_p, bak_path)
                v2_text = doc.to_v2_text()
                enc = entry.get("encoding", "utf-8")
                has_bom = bool(entry.get("has_bom", False))
                nl = entry.get("newline", None)
                write_atomic_encoded(cur_p, v2_text, encoding=enc, has_bom=has_bom, newline=nl)
                entry["dirty"] = False
                self._record_saved_checkpoint(cur_p, doc, "")
                self.undo_journal.mark_saved(str(cur_p))
                self.logger.info("File I/O", f"Saved inactive v2 script '{cur_p}'")
            else:
                if cur_p.is_file() and backup_dir:
                    bak_path = make_collision_resistant_backup_path(cur_p, backup_dir, tag="bak")
                    shutil.copy2(cur_p, bak_path)
                content = entry.get("plain_text", "")
                enc = entry.get("encoding", "utf-8")
                has_bom = bool(entry.get("has_bom", False))
                nl = entry.get("newline", None)
                write_atomic_encoded(cur_p, content, encoding=enc, has_bom=has_bom, newline=nl)
                entry["dirty"] = False
                self._record_saved_checkpoint(cur_p, None, content)
                self.undo_journal.mark_saved(str(cur_p))
                self.logger.info("File I/O", f"Saved inactive plain text file '{cur_p}'")

            if self.var_sync_xuat.get() and self.xuat_search_roots and entry.get("doc") and modified_uids:
                doc = entry.get("doc")
                orig_by_uid = entry.get("original_jp_by_uid", {})
                try:
                    boxes_to_sync = [b for b in doc.boxes if _get_box_uid(b) in modified_uids]
                    found_uids = {_get_box_uid(b) for b in boxes_to_sync if _get_box_uid(b) is not None}
                    orphan_uids = modified_uids - found_uids
                    result, meta = self._sync_modified_boxes_to_xuat(
                        doc=doc,
                        boxes_or_indices=boxes_to_sync,
                        orig_jp_map=orig_by_uid,
                        backup_dir=backup_dir,
                    )
                    if orphan_uids:
                        self.logger.info(
                            "XUAT Sync",
                            f"Cleared {len(orphan_uids)} orphan modified box UID(s) for '{cur_p.name}' without active status mutation.",
                        )
                    clearable_uids, _clear_idx, _failed = self._clearable_xuat_sets(result, meta, extra_uids=orphan_uids)
                    entry["modified_box_uids"] = modified_uids - clearable_uids
                except Exception as e:
                    entry["modified_box_uids"] = modified_uids
                    self.logger.warning("XUAT Sync", f"Secondary XUAT sync failed for inactive doc: {e}")
            else:
                entry["modified_box_uids"] = set()

            self._refresh_opened_files_list()
            return True
        except Exception as exc:
            if restore_stale_on_fail and isinstance(entry, dict):
                entry["stale_disk_diverged"] = True
            self.logger.exception(f"Failed saving document entry '{cur_p}':", exc)
            return False

    def on_reload(self) -> None:
        if self.current_file_path:
            self.open_file(self.current_file_path, reload_from_disk=True)

    # -------------------------------------------------------------------------
    # Search Engine, Background Worker & Substring Result Highlighting
    # -------------------------------------------------------------------------
    def on_start_search(self) -> None:
        if getattr(self, "_is_searching", False) and getattr(self, "_search_thread", None) and self._search_thread.is_alive():
            return

        query = self.search_var.get().strip()
        if not query:
            self._is_searching = False
            return

        if self.var_regex.get():
            try:
                flags = 0 if self.var_case.get() else re.IGNORECASE
                re.compile(query, flags)
            except re.error as e:
                self._is_searching = False
                messagebox.showerror("Search", f"Invalid regular expression:\n{e}")
                return

        opts = SearchOptions(
            query=query,
            match_case=self.var_case.get(),
            use_regex=self.var_regex.get(),
            ignore_whitespace=self.var_ignore_ws.get(),
            include_bundles=self.var_inc_bundles.get(),
            include_text=self.var_inc_text.get()
        )
        self.active_search_options = opts

        scope = self.scope_var.get()
        target_paths: List[Path] = []

        if scope == "current":
            if getattr(self, "open_documents", None):
                target_paths = list(self.open_documents.keys())
            elif self.current_file_path:
                target_paths = [self.current_file_path]
            else:
                self._is_searching = False
                messagebox.showinfo("Search", "No file is currently open.")
                return
        elif scope == "folder":
            ent_val = self.folder_path_var.get().strip() if hasattr(self, "folder_path_var") else ""
            if ent_val and Path(ent_val).is_dir():
                self.selected_search_folder = Path(ent_val)
            if self.selected_search_folder and self.selected_search_folder.is_dir():
                target_paths = [self.selected_search_folder]
            else:
                fld = filedialog.askdirectory(title="Select Folder to Search In")
                if not fld:
                    self._is_searching = False
                    return
                self.selected_search_folder = Path(fld)
                self.folder_path_var.set(str(fld))
                target_paths = [self.selected_search_folder]
        else:
            ent_val = self.folder_path_var.get().strip() if hasattr(self, "folder_path_var") else ""
            if ent_val and Path(ent_val).is_dir():
                self._set_project_folder(Path(ent_val))
            active_proj = getattr(self, "project_folder", None) or getattr(self, "bepinex_project_folder", None)
            target_paths = self._resolve_project_search_roots(active_proj)

        self._reset_search_results_state()
        self._switch_dock_tab("search")
        self.lbl_results_title.config(text="Searching...")
        self.btn_find.config(state="disabled")
        self.btn_cancel.config(state="normal")
        cancel_event = threading.Event()
        self._search_cancel_event = cancel_event
        self.search_cancel_flag = False
        self._search_seq = getattr(self, "_search_seq", 0) + 1
        current_seq = self._search_seq
        self._is_searching = True
        if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
            self._progress_mgr.start("search", current_seq, f"Searching '{query}'...", cancel_event=cancel_event)
        self.logger.info("Search", f"Started search query='{query}' scope={scope} roots={len(target_paths)}")

        mem_docs: Dict[Path, Any] = {}
        skip_paths: set = set()
        initial_skipped: List[Tuple[Path, str]] = []

        if getattr(self, "open_documents", None):
            for fp, entry in self.open_documents.items():
                resolved_fp = Path(fp).resolve()
                if isinstance(entry, dict):
                    if entry.get("doc"):
                        orig_doc = entry["doc"]
                        # Capture immutable snapshot on UI thread before thread start (Rule 15 / SEARCH-RACE)
                        try:
                            snap_records = [
                                Record(cmd_id=r.cmd_id, cmd_name=r.cmd_name, args=list(r.args), category=r.category)
                                for r in orig_doc.records
                            ]
                            mem_docs[resolved_fp] = StoryDocument(snap_records)
                        except Exception as ex:
                            self.logger.warning("Search", f"Failed to snapshot open document {fp}: {ex}")
                            # Grok-E02: NEVER pass live orig_doc; isolate and skip
                            skip_paths.add(resolved_fp)
                            skip_paths.add(Path(fp))
                            initial_skipped.append((Path(fp), f"Snapshot error: {ex}"))
                    elif entry.get("plain_text") is not None:
                        txt_val = str(entry["plain_text"])
                        mem_docs[resolved_fp] = txt_val

        target_fn = self._run_background_search
        try:
            import inspect
            eff = getattr(target_fn, "side_effect", None)
            fn_to_check = eff if callable(eff) else target_fn
            sig = inspect.signature(fn_to_check)
            params = list(sig.parameters.values())
            has_varargs = any(p.kind == inspect.Parameter.VAR_POSITIONAL for p in params)
            has_varkw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params)

            if has_varargs or len(params) >= 7:
                t_args = (target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped, cancel_event)
                t_kwargs = {}
            elif len(params) == 6:
                t_args = (target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped)
                t_kwargs = {"cancel_event": cancel_event} if has_varkw else {}
            elif has_varkw:
                t_args = (target_paths, opts, mem_docs)
                t_kwargs = {
                    "search_seq": current_seq,
                    "skip_paths": skip_paths,
                    "initial_skipped": initial_skipped,
                    "cancel_event": cancel_event,
                }
            else:
                avail_args = [target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped, cancel_event]
                t_args = tuple(avail_args[:len(params)])
                t_kwargs = {}
        except Exception:
            t_args = (target_paths, opts, mem_docs, current_seq, skip_paths, initial_skipped, cancel_event)
            t_kwargs = {}

        t = threading.Thread(
            target=target_fn,
            args=t_args,
            kwargs=t_kwargs,
            daemon=True
        )
        self._search_thread = t
        t.start()
        if getattr(self, "_search_poll_job", None) is None and self.winfo_exists():
            self._search_poll_job = self.after(100, self._process_search_queue)

    def _reset_search_results_state(self) -> None:
        self.active_search_results.clear()
        self.search_file_groups.clear()
        self._file_group_lookup.clear()
        self._result_line_map.clear()
        self._result_idx_to_line.clear()
        self._selected_result_idx = None

        self.txt_results.config(state="normal")
        self.txt_results.delete("1.0", tk.END)
        self.txt_results.config(state="disabled")

    def on_cancel_search(self) -> None:
        self.search_cancel_flag = True
        if hasattr(self, "_search_cancel_event") and self._search_cancel_event is not None:
            self._search_cancel_event.set()
        self._is_searching = False
        self.btn_cancel.config(state="disabled")
        if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
            self._progress_mgr.cancel("search", getattr(self, "_search_seq", 0), "Cancelling search...")
        else:
            self.lbl_status.config(text="Cancelling search...")
        self.logger.info("Search", "Search cancelled by user.")

