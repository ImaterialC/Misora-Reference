# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `34` — lines `18708:1` to `19407:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `8041` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._cancel_mtl_all_batch`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._cancel_mtl_all_batch** (function, L18708–L18745)
  - Signature: `def _cancel_mtl_all_batch(self) -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._teardown_app_resources`, `MisoraApp.close_file`, `MisoraApp.open_file`, `MisoraApp.save_project`
- **MisoraApp._on_mtl_all_engine_changed** (function, L18747–L18750)
  - Signature: `def _on_mtl_all_engine_changed(self, _event=None) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
- **MisoraApp._on_mtl_all_list_click** (function, L18752–L18772)
  - Signature: `def _on_mtl_all_list_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
- **MisoraApp._refresh_mtl_all_script_view** (function, L18774–L18857)
  - Signature: `def _refresh_mtl_all_script_view(self, preserve_scroll: bool = False) -> None:`
  - Calls: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp.is_box_locked`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_drawer_box`
- **MisoraApp._dispatch_mtl_all_box** (function, L18859–L18907)
  - Signature: `def _dispatch_mtl_all_box(self, box_idx: int, box: Box, eng: str, bypass_cache: bool = False) -> bool:`
  - Calls: `MisoraApp._is_mtl_empty_or_punct`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp.is_box_locked`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_all_script_refresh_selected`
- **MisoraApp._on_mtl_all_script_refresh_selected** (function, L18909–L18925)
  - Signature: `def _on_mtl_all_script_refresh_selected(self) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
- **MisoraApp._on_mtl_all_script_apply_selected** (function, L18927–L18977)
  - Signature: `def _on_mtl_all_script_apply_selected(self) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
- **MisoraApp._on_mtl_all_script_translate_all** (function, L18979–L19170)
  - Signature: `def _on_mtl_all_script_translate_all(self) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._is_mtl_empty_or_punct`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp._on_mtl_all_script_translate_all._run_one** (function, L19047–L19077)
  - Signature: `def _run_one(orig_text: str, req_meta: Tuple[Any, ...]) -> None:`
  - Calls: `MTLEngine`, `batch_cancel.is_set`, `batch_cancel.wait`, `engine.translate`, `float`, `getattr`, `isinstance`, `out_q.put`, `pending_sem.release`, `str`, `t.is_alive`, `t.join` (+1 more)
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool** (class, L19079–L19137)
  - Signature: `class _DaemonMTLPool`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.__init__** (function, L19082–L19095)
  - Signature: `def __init__(self, max_workers: int, cancel_ev: threading.Event):`
  - Calls: `queue.Queue`, `range`, `self._workers.append`, `t.start`, `threading.Event`, `threading.Thread`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool._worker_loop** (function, L19097–L19112)
  - Signature: `def _worker_loop(self) -> None:`
  - Calls: `fn`, `self._cancel_ev.is_set`, `self._q.empty`, `self._q.get`, `self._shutdown_ev.is_set`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit** (function, L19114–L19123)
  - Signature: `def submit(self, fn: Any, *args: Any) -> None:`
  - Calls: `RuntimeError`, `self._cancel_ev.is_set`, `self._q.put`, `self._shutdown_ev.is_set`
  - Called by: `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
- **MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown** (function, L19125–L19137)
  - Signature: `def shutdown(self, wait: bool = False, cancel_futures: bool = False) -> None:`
  - Calls: `self._cancel_ev.set`, `self._q.empty`, `self._q.get_nowait`, `self._shutdown_ev.set`, `t.is_alive`, `t.join`
  - Called by: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._on_mtl_all_script_translate_all._dispatch_loop`
- **MisoraApp._on_mtl_all_script_translate_all._dispatch_loop** (function, L19142–L19164)
  - Signature: `def _dispatch_loop() -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`, `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.submit`
- **MisoraApp._on_mtl_all_script_apply_all** (function, L19172–L19249)
  - Signature: `def _on_mtl_all_script_apply_all(self) -> int:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp.on_translate_current_box** (function, L19251–L19297)
  - Signature: `def on_translate_current_box(self) -> None:`
  - Calls: `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp.on_translate_current_box.on_success** (function, L19282–L19283)
  - Signature: `def on_success(result: str):`
  - Calls: `mtl_q.put`
- **MisoraApp.on_translate_current_box.on_error** (function, L19285–L19286)
  - Signature: `def on_error(err: str):`
  - Calls: `mtl_q.put`, `str`
- **MisoraApp._poll_mtl_queue** (function, L19299–L19406)
  - Signature: `def _poll_mtl_queue(self) -> None:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`

## Nearby declarations
- Previous: `MisoraApp._load_mtl_all_scratchpad` (L18665–L18706)
- Next: `MisoraApp.on_batch_translate` (L19408–L19413)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 18684–18707
```text
            self.txt_mtl_all_scratchpad.delete("1.0", tk.END)
            self.txt_mtl_all_scratchpad.edit_reset()
            return

        b_idx, box = found
        ctx = self._mtl_all_ctx_key(b_uid, eng)
        self._mtl_all_last_ctx = ctx
        if hasattr(self, "lbl_mtl_all_scratch_hdr") and self.lbl_mtl_all_scratch_hdr.winfo_exists():
            sp = box.speaker or "(Narration)"
            self.lbl_mtl_all_scratch_hdr.config(text=f"Scratchpad — Box #{b_idx + 1} ({sp}) [{eng}]")

        if force_text is not None:
            val = force_text
        elif ctx in self._mtl_all_results:
            val = self._mtl_all_results[ctx]
        else:
            src_hash = _hash_mtl_source(box.clean_text)
            val = self._mtl_drawer_cache.get((eng, src_hash), "")

        self.txt_mtl_all_scratchpad.delete("1.0", tk.END)
        if val:
            self.txt_mtl_all_scratchpad.insert("1.0", val)
        self.txt_mtl_all_scratchpad.edit_reset()

```

### After — source lines 19408–19431
```text
    def on_batch_translate(self) -> None:
        """Open automated batch translation dialog."""
        if not self.current_doc or not self.current_doc.boxes:
            messagebox.showwarning("No Story Open", "Open a story bundle or text file first.")
            return
        BatchTranslateDialog(self)

    def on_copy_ai_prompt(self) -> None:
        """Export active story in CSIF format with AI system rules and delimiters (Part C.5)."""
        if not self.current_doc or not self.current_doc.boxes:
            self.show_toast("No story document loaded")
            return

        self._commit_widget_edit()
        lines: List[str] = []
        if getattr(self.mtl_config, "ai_prompt_include_header", True):
            hdr = getattr(self.mtl_config, "llm_system_prompt", "").strip()
            if hdr:
                lines.append(hdr)
                lines.append("")
            lines.append("=" * 60)
            lines.append("TRANSLATION INSTRUCTIONS & RULES:")
            lines.append("1. Maintain character personalities, tone, and visual novel style.")
            lines.append("2. Strictly preserve all CSIF headers: @@Speaker and @@_ (narration).")
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
