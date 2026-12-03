# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `40` — lines `19001:1` to `19471:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5472` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._on_mtl_all_script_translate_all`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._on_mtl_all_script_translate_all** (function, L19001–L19192)
  - Signature: `def _on_mtl_all_script_translate_all(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._is_mtl_empty_or_punct`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp._on_mtl_all_script_translate_all._run_one** (function, L19069–L19099)
  - Signature: `def _run_one(orig_text: str, req_meta: Tuple[Any, ...]) -> None:`
  - Calls: `MTLEngine`, `batch_cancel.is_set`, `batch_cancel.wait`, `engine.translate`, `float`, `getattr`, `isinstance`, `out_q.put`, `pending_sem.release`, `str`, `t.is_alive`, `t.join` (+1 more)
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool** (class, L19101–L19159)
  - Signature: `class _DaemonMTLPool`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__** (function, L19104–L19117)
  - Signature: `def __init__(self, max_workers: int, cancel_ev: threading.Event):`
  - Calls: `queue.Queue`, `range`, `self._workers.append`, `t.start`, `threading.Event`, `threading.Thread`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool._worker_loop** (function, L19119–L19134)
  - Signature: `def _worker_loop(self) -> None:`
  - Calls: `fn`, `self._cancel_ev.is_set`, `self._q.empty`, `self._q.get`, `self._shutdown_ev.is_set`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit** (function, L19136–L19145)
  - Signature: `def submit(self, fn: Any, *args: Any) -> None:`
  - Calls: `RuntimeError`, `self._cancel_ev.is_set`, `self._q.put`, `self._shutdown_ev.is_set`
  - Called by: `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown** (function, L19147–L19159)
  - Signature: `def shutdown(self, wait: bool = False, cancel_futures: bool = False) -> None:`
  - Calls: `self._cancel_ev.set`, `self._q.empty`, `self._q.get_nowait`, `self._shutdown_ev.set`, `t.is_alive`, `t.join`
  - Called by: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
- **MisoraApp._on_mtl_all_script_translate_all._dispatch_loop** (function, L19164–L19186)
  - Signature: `def _dispatch_loop() -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`, `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit`
- **MisoraApp._on_mtl_all_script_apply_all** (function, L19194–L19271)
  - Signature: `def _on_mtl_all_script_apply_all(self) -> int:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp.on_translate_current_box** (function, L19273–L19319)
  - Signature: `def on_translate_current_box(self) -> None:`
  - Calls: `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp.on_translate_current_box.on_success** (function, L19304–L19305)
  - Signature: `def on_success(result: str):`
  - Calls: `mtl_q.put`
- **MisoraApp.on_translate_current_box.on_error** (function, L19307–L19308)
  - Signature: `def on_error(err: str):`
  - Calls: `mtl_q.put`, `str`
- **MisoraApp._poll_mtl_queue** (function, L19321–L19428)
  - Signature: `def _poll_mtl_queue(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp.on_batch_translate** (function, L19430–L19435)
  - Signature: `def on_batch_translate(self) -> None:`
  - Calls: `BatchTranslateDialog`, `messagebox.showwarning`
- **MisoraApp.on_copy_ai_prompt** (function, L19437–L19470)
  - Signature: `def on_copy_ai_prompt(self) -> None:`
  - Calls: `MisoraApp._commit_widget_edit`, `MisoraApp.safe_clipboard_set`, `MisoraApp.set_status`, `MisoraApp.show_toast`
  - Called by: `MisoraApp._on_misora_shortcut`

## Nearby declarations
- Previous: `MisoraApp._on_mtl_all_script_apply_selected` (L18949–L18999)
- Next: `MisoraApp._show_paste_preview_and_apply` (L19472–L19818)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 18977–19000
```text
            return False

        new_segs = [s.text for s in doc.boxes[b_idx].segs]
        self.undo_journal.record(
            BoxEditDelta(
                box_index=b_idx,
                old_speaker=old_sp,
                new_speaker=old_sp,
                old_text=old_tx,
                new_text=new_text,
                file_path=str(self.current_file_path) if self.current_file_path else "",
                box_uid=box_uid,
                source="mtl",
                old_seg_texts=old_segs,
                new_seg_texts=new_segs,
            )
        )
        self._modified_boxes.add(b_idx)
        self._mark_document_dirty(self.current_file_path)
        self._dirty_state_changed()
        self._update_views()
        self.show_toast(f"✓ Applied translation to Box {b_idx + 1}")
        return True

```

### After — source lines 19472–19495
```text
    def _show_paste_preview_and_apply(
        self,
        script_text: str,
        source_label: str = "Script Paste",
        confirm: bool = True,
        auto_word_wrap: bool = False,
    ) -> bool:
        """Unified method to parse, preview, and atomically apply script content to the open document (Phase 4 / Phase 5)."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return False

        if not script_text or not script_text.strip():
            messagebox.showwarning("Empty Script", "The provided script text contains no readable content.")
            return False

        result = parse(script_text)

        # Route @@! metadata-only payloads to Box 0 (AGENTS.md Rule 20 D4)
        if not result.blocks and not result.metadata.is_empty():
            self._commit_widget_edit()
            old_meta = self.current_doc.get_metadata()
            saved_records = copy.deepcopy(self.current_doc.records)
            saved_removed = set(self.current_doc.removed_records)
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
