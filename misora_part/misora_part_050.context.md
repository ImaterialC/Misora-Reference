# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `50` — lines `23904:1` to `24390:13`
- Parser: `python_ast`; source status: `valid`
- Boundary: `top_level` → `file_end`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `5412` (heuristic only)

## Enclosing scope
- `BatchTranslateDialog`

## Declarations overlapping this part
- **BatchTranslateDialog** (class, L23904–L24364)
  - Signature: `class BatchTranslateDialog`
- **BatchTranslateDialog.__init__** (function, L23906–L23982)
  - Signature: `def __init__(self, parent: "MisoraApp"):`
  - Calls: `_ReplaceRowProxy.pack`
- **BatchTranslateDialog._end_undo_batch** (function, L23984–L23991)
  - Signature: `def _end_undo_batch(self) -> None:`
  - Calls: `getattr`, `self.app.logger.warning`, `self.app.undo_journal.end_batch`
  - Called by: `BatchTranslateDialog._on_close`, `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog.destroy`
- **BatchTranslateDialog._is_target_doc_active** (function, L23993–L24008)
  - Signature: `def _is_target_doc_active( self, msg_norm_path: Optional[str] = None, msg_doc_id: Optional[int] = None, ) -> bool:`
  - Calls: `MisoraApp._norm_meta_path_key`
  - Called by: `BatchTranslateDialog._poll_worker_queue`
- **BatchTranslateDialog._schedule_poll** (function, L24010–L24018)
  - Signature: `def _schedule_poll(self):`
  - Calls: `self.after`, `self.after_cancel`, `self.winfo_exists`
  - Called by: `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog._start_batch`
- **BatchTranslateDialog._on_close** (function, L24020–L24040)
  - Signature: `def _on_close(self):`
  - Calls: `BatchTranslateDialog._end_undo_batch`, `BatchTranslateDialog.destroy`
- **BatchTranslateDialog.destroy** (function, L24042–L24059)
  - Signature: `def destroy(self) -> None:`
  - Calls: `BatchTranslateDialog._end_undo_batch`
  - Called by: `BatchTranslateDialog._on_close`, `BatchTranslateDialog._poll_worker_queue`
- **BatchTranslateDialog._start_batch** (function, L24061–L24174)
  - Signature: `def _start_batch(self):`
  - Calls: `BatchTranslateDialog._schedule_poll`, `MisoraApp._norm_meta_path_key`, `_get_box_uid`, `_hash_mtl_source`
- **BatchTranslateDialog._start_batch.worker** (function, L24141–L24171)
  - Signature: `def worker():`
  - Calls: `engine.translate`, `enumerate`, `len`, `raw_text.strip`, `self.worker_queue.put`, `str`, `time.sleep`
- **BatchTranslateDialog._poll_worker_queue** (function, L24176–L24364)
  - Signature: `def _poll_worker_queue(self):`
  - Calls: `BatchTranslateDialog._end_undo_batch`, `BatchTranslateDialog._is_target_doc_active`, `BatchTranslateDialog._schedule_poll`, `BatchTranslateDialog.destroy`, `_get_box_uid`, `_hash_mtl_source`
- **main** (function, L24367–L24386)
  - Signature: `def main():`
  - Calls: `MisoraApp`, `app.mainloop`, `arg.startswith`, `init_process_dpi_awareness`

## Nearby declarations
- Previous: `TranslatorAssistantDialog._on_copy` (L23896–L23901)
- Next: none

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 23880–23903
```text
                file_path=str(self.app.current_file_path) if self.app.current_file_path else "",
                box_uid=box_uid,
                source="mtl",
            )
        )
        self.app._modified_boxes.add(b_idx)
        self.app._mark_document_dirty(self.app.current_file_path)
        self.app._dirty_state_changed()
        self.app._update_views()
        self.app.show_toast(f"✓ Applied translation to Box {b_idx + 1}")
        return True

    def _on_apply_and_next(self):
        if self._on_apply():
            self._on_next()

    def _on_copy(self):
        t = self.txt_trans.get("1.0", tk.END).strip()
        if t:
            self.clipboard_clear()
            self.clipboard_append(t)
            self.app.show_toast("📋 Copied translation to clipboard")


```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
