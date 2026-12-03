# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `41` — lines `19472:1` to `20000:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6625` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._show_paste_preview_and_apply`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._show_paste_preview_and_apply** (function, L19472–L19818)
  - Signature: `def _show_paste_preview_and_apply( self, script_text: str, source_label: str = "Script Paste", confirm: bool = True, auto_word_wrap: bool = False, ) -> bool:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp.on_import_script`, `MisoraApp.on_paste_cross_box`
- **MisoraApp.on_paste_cross_box** (function, L19820–L19832)
  - Signature: `def on_paste_cross_box(self, confirm: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.safe_clipboard_get`
  - Called by: `MisoraApp._handle_editor_csif_paste`, `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_import_script** (function, L19834–L19875)
  - Signature: `def on_import_script(self, file_path: Optional[Union[str, Path]] = None, confirm: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._show_paste_preview_and_apply`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._get_xuat_index_roots** (function, L19877–L19884)
  - Signature: `def _get_xuat_index_roots(self) -> List[Path]:`
  - Calls: `getattr`, `resolve_xuat_text_roots`, `roots.append`, `roots.extend`
  - Called by: `MisoraApp._get_or_build_xuat_index`, `MisoraApp._refresh_xuat_index_async`, `MisoraApp.on_clean_archive_xuat`
- **MisoraApp._refresh_xuat_index_async** (function, L19886–L19943)
  - Signature: `def _refresh_xuat_index_async( self, on_ready: Optional[Callable[[Optional[XuatIndex], Optional[str]], None]] = None, show_progress: bool = True, ) -> int:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp._set_project_folder`
- **MisoraApp._refresh_xuat_index_async._on_idx_progress** (function, L19925–L19929)
  - Signature: `def _on_idx_progress(cnt: int, fname: str) -> None:`
  - Calls: `cancel_ev.is_set`
- **MisoraApp._refresh_xuat_index_async._worker** (function, L19931–L19936)
  - Signature: `def _worker() -> None:`
  - Calls: `build_xuat_index`, `out_q.put`, `str`
- **MisoraApp._poll_xuat_index_queue** (function, L19945–L19999)
  - Signature: `def _poll_xuat_index_queue(self) -> None:`
  - Calls: `cb`, `getattr`, `len`, `list`, `mgr.complete`, `mgr.fail`, `self._xuat_index_queue.get_nowait`, `self.after`, `self.logger.warning`, `self.winfo_exists`, `str`

## Nearby declarations
- Previous: `MisoraApp.on_copy_ai_prompt` (L19437–L19470)
- Next: `MisoraApp._get_or_build_xuat_index` (L20001–L20010)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 19448–19471
```text
                lines.append(hdr)
                lines.append("")
            lines.append("=" * 60)
            lines.append("TRANSLATION INSTRUCTIONS & RULES:")
            lines.append("1. Maintain character personalities, tone, and visual novel style.")
            lines.append("2. Strictly preserve all CSIF headers: @@Speaker and @@_ (narration).")
            lines.append("3. Strictly preserve NGUI tags: [b], [i], [u], [s], [sub], [sup], [c]...[/c], [rub:ruby]base[/rub], [-]")
            lines.append("4. Strictly preserve tokens: {playername}, {0}, and line breaks.")
            lines.append("5. Output ONLY the translated story blocks in CSIF format.")
            lines.append("=" * 60)
            lines.append("")

        csif_body = serialize(self.current_doc, scope="all", include_metadata="auto")
        lines.append(csif_body)

        full_prompt = "\n".join(lines)
        if self.safe_clipboard_set(full_prompt) is False:
            self.show_toast("Failed to copy AI prompt to clipboard", is_error=True)
            self.set_status("Failed to copy AI prompt to clipboard (OS clipboard busy).", is_error=True)
            return
        box_count = len(self.current_doc.boxes)
        self.show_toast(f"📋 Copied AI prompt for {box_count} boxes (CSIF)")
        self.lbl_status.config(text=f"Copied AI prompt ({box_count} boxes in CSIF) to clipboard")

```

### After — source lines 20001–20024
```text
    def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:
        """Return unified XuatIndex (D11), building synchronously if not yet cached."""
        strict_roots = self._get_xuat_index_roots()
        if not force_rebuild and isinstance(getattr(self, "xuat_index", None), XuatIndex):
            if self.xuat_index.roots == strict_roots:
                return self.xuat_index
        idx = build_xuat_index(strict_roots)
        self.xuat_index = idx
        self.xuat_entries = idx
        return idx

    def on_import_from_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["ImportFromXUATDialog"]:
        """Open separate floating Import from XUAT resolver; auto-closes MTL drawer (FEAT-14 / U-B34)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
            return None

        # Auto-close docked MTL drawer when opening Import from XUAT
        if getattr(self, "_side_drawer_visible", False) and getattr(self, "_side_drawer_tab", "") == "mtl":
            self._close_side_drawer()

        idx = xuat_index if xuat_index is not None else self._get_or_build_xuat_index()
        existing = getattr(self, "_import_xuat_dialog", None)
        if existing is not None:
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
