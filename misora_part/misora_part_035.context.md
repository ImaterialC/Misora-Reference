# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `35` — lines `19408:1` to `19989:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `7485` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp.on_batch_translate`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp.on_batch_translate** (function, L19408–L19413)
  - Signature: `def on_batch_translate(self) -> None:`
  - Calls: `BatchTranslateDialog`, `messagebox.showwarning`
- **MisoraApp.on_copy_ai_prompt** (function, L19415–L19448)
  - Signature: `def on_copy_ai_prompt(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._show_paste_preview_and_apply** (function, L19450–L19796)
  - Signature: `def _show_paste_preview_and_apply( self, script_text: str, source_label: str = "Script Paste", confirm: bool = True, auto_word_wrap: bool = False, ) -> bool:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp._dirty_state_changed`, `MisoraApp._get_word_wrap_params`, `MisoraApp._mark_document_dirty`, `MisoraApp._measure_dialogue_metrics`, `MisoraApp._resync_box_indices_from_uids`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
  - Called by: `MisoraApp.on_import_script`, `MisoraApp.on_paste_cross_box`
- **MisoraApp.on_paste_cross_box** (function, L19798–L19810)
  - Signature: `def on_paste_cross_box(self, confirm: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._show_paste_preview_and_apply`, `MisoraApp.safe_clipboard_get`
  - Called by: `MisoraApp._handle_editor_csif_paste`, `MisoraApp._on_misora_shortcut`
- **MisoraApp.on_import_script** (function, L19812–L19853)
  - Signature: `def on_import_script(self, file_path: Optional[Union[str, Path]] = None, confirm: bool = True) -> None:`
  - Calls: `MisoraApp._flush_quick_edit_session`, `MisoraApp._show_paste_preview_and_apply`
  - Called by: `MisoraApp._on_misora_shortcut`
- **MisoraApp._get_xuat_index_roots** (function, L19855–L19862)
  - Signature: `def _get_xuat_index_roots(self) -> List[Path]:`
  - Calls: `getattr`, `resolve_xuat_text_roots`, `roots.append`, `roots.extend`
  - Called by: `MisoraApp._get_or_build_xuat_index`, `MisoraApp._refresh_xuat_index_async`, `MisoraApp.on_clean_archive_xuat`
- **MisoraApp._refresh_xuat_index_async** (function, L19864–L19921)
  - Signature: `def _refresh_xuat_index_async( self, on_ready: Optional[Callable[[Optional[XuatIndex], Optional[str]], None]] = None, show_progress: bool = True, ) -> int:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp._set_project_folder`
- **MisoraApp._refresh_xuat_index_async._on_idx_progress** (function, L19903–L19907)
  - Signature: `def _on_idx_progress(cnt: int, fname: str) -> None:`
  - Calls: `cancel_ev.is_set`
- **MisoraApp._refresh_xuat_index_async._worker** (function, L19909–L19914)
  - Signature: `def _worker() -> None:`
  - Calls: `build_xuat_index`, `out_q.put`, `str`
- **MisoraApp._poll_xuat_index_queue** (function, L19923–L19977)
  - Signature: `def _poll_xuat_index_queue(self) -> None:`
  - Calls: `cb`, `getattr`, `len`, `list`, `mgr.complete`, `mgr.fail`, `self._xuat_index_queue.get_nowait`, `self.after`, `self.logger.warning`, `self.winfo_exists`, `str`
- **MisoraApp._get_or_build_xuat_index** (function, L19979–L19988)
  - Signature: `def _get_or_build_xuat_index(self, force_rebuild: bool = False) -> XuatIndex:`
  - Calls: `MisoraApp._get_xuat_index_roots`
  - Called by: `MisoraApp.on_import_from_xuat`

## Nearby declarations
- Previous: `MisoraApp._poll_mtl_queue` (L19299–L19406)
- Next: `MisoraApp.on_import_from_xuat` (L19990–L20013)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 19384–19407
```text
                    self.lbl_status.config(text=f"Box {found_idx + 1} translated via {engine_name}")

                elif kind in ("box_error", "error"):
                    if kind == "box_error":
                        _, req_meta, err_str, engine_name = msg
                    else:
                        _, req_meta, err_str = msg
                        engine_name = self.mtl_config.active_engine
                    file_path_str, doc_id, b_uid, src_hash, req_seq = req_meta
                    if self.current_doc and id(self.current_doc) == doc_id:
                        self.logger.error("MTL", f"Translation failed via {engine_name}: {err_str}")
                        self.show_toast(f"❌ Translation failed: {err_str}")
                        self.lbl_status.config(text=f"Translation failed: {err_str}")

        except queue.Empty:
            pass
        finally:
            if (
                (getattr(self, "_mtl_pending", 0) > 0 or not self._mtl_queue.empty())
                and self.winfo_exists()
                and not getattr(self, "_destroyed", False)
            ):
                self._mtl_poll_job = self.after(50, self._poll_mtl_queue)

```

### After — source lines 19990–20013
```text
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
            try:
                if existing.winfo_exists():
                    existing.lift()
                    existing.focus_force()
                    return existing
            except Exception:
                pass

        dlg = ImportFromXUATDialog(self, idx)
        self._import_xuat_dialog = dlg
        return dlg
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
