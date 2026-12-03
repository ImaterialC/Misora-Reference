# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `39` — lines `18487:1` to `19000:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `6539` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._poll_mtl_drawer_queue`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._poll_mtl_drawer_queue** (function, L18487–L18588)
  - Signature: `def _poll_mtl_drawer_queue(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_drawer_cache_put`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp._on_mtl_drawer_apply_engine** (function, L18590–L18642)
  - Signature: `def _on_mtl_drawer_apply_engine(self, engine_name: str) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
- **MisoraApp._is_mtl_empty_or_punct** (function, L18647–L18655)
  - Signature: `@staticmethod def _is_mtl_empty_or_punct(text: str) -> bool:`
  - Calls: `ch.isalnum`, `text.strip`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_mtl_all_script_translate_all`
- **MisoraApp._mtl_all_ctx_key** (function, L18657–L18659)
  - Signature: `def _mtl_all_ctx_key(self, box_uid: Any, engine_name: Optional[str] = None) -> Tuple[str, int, Any, str]:`
  - Calls: `hasattr`, `id`, `self.var_mtl_all_engine.get`, `str`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._refresh_mtl_all_script_view`
- **MisoraApp._find_box_index_by_uid** (function, L18661–L18668)
  - Signature: `def _find_box_index_by_uid(self, box_uid: Any) -> Optional[Tuple[int, Box]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`
- **MisoraApp._flush_mtl_all_scratchpad** (function, L18670–L18685)
  - Signature: `def _flush_mtl_all_scratchpad(self) -> None:`
  - Calls: `getattr`, `hasattr`, `id`, `self._mtl_all_statuses.get`, `self.txt_mtl_all_scratchpad.get`, `self.txt_mtl_all_scratchpad.winfo_exists`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._set_mtl_drawer_mode`
- **MisoraApp._load_mtl_all_scratchpad** (function, L18687–L18728)
  - Signature: `def _load_mtl_all_scratchpad(self, force_text: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._find_box_index_by_uid`, `MisoraApp._mtl_all_ctx_key`, `_hash_mtl_source`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_all_script_view`
- **MisoraApp._cancel_mtl_all_batch** (function, L18730–L18767)
  - Signature: `def _cancel_mtl_all_batch(self) -> None:`
  - Calls: `MisoraApp._on_mtl_all_script_translate_all._DaemonMTLPool.shutdown`
  - Called by: `MisoraApp._close_all_documents_without_prompt`, `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._teardown_app_resources`, `MisoraApp.close_file`, `MisoraApp.open_file`, `MisoraApp.save_project`
- **MisoraApp._on_mtl_all_engine_changed** (function, L18769–L18772)
  - Signature: `def _on_mtl_all_engine_changed(self, _event=None) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
- **MisoraApp._on_mtl_all_list_click** (function, L18774–L18794)
  - Signature: `def _on_mtl_all_list_click(self, event: tk.Event) -> str:`
  - Calls: `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._refresh_mtl_all_script_view`
- **MisoraApp._refresh_mtl_all_script_view** (function, L18796–L18879)
  - Signature: `def _refresh_mtl_all_script_view(self, preserve_scroll: bool = False) -> None:`
  - Calls: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp.is_box_locked`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_refresh_selected`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_drawer_box`
- **MisoraApp._dispatch_mtl_all_box** (function, L18881–L18929)
  - Signature: `def _dispatch_mtl_all_box(self, box_idx: int, box: Box, eng: str, bypass_cache: bool = False) -> bool:`
  - Calls: `MisoraApp._is_mtl_empty_or_punct`, `MisoraApp._mtl_all_ctx_key`, `MisoraApp.is_box_locked`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_all_script_refresh_selected`
- **MisoraApp._on_mtl_all_script_refresh_selected** (function, L18931–L18947)
  - Signature: `def _on_mtl_all_script_refresh_selected(self) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp.is_box_locked`, `MisoraApp.show_toast`
- **MisoraApp._on_mtl_all_script_apply_selected** (function, L18949–L18999)
  - Signature: `def _on_mtl_all_script_apply_selected(self) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`

## Nearby declarations
- Previous: `MisoraApp._dispatch_mtl_drawer_engine` (L18430–L18485)
- Next: `MisoraApp._on_mtl_all_script_translate_all` (L19001–L19192)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 18463–18486
```text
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

```

### After — source lines 19001–19024
```text
    def _on_mtl_all_script_translate_all(self) -> None:
        """Batch-translate all unlocked, non-empty boxes using bounded workers + finite pending backpressure (BUG-02)."""
        doc = getattr(self, "current_doc", None)
        if not doc or not doc.boxes:
            self.show_toast("Open a story document to translate.")
            return
        eng = self.var_mtl_all_engine.get()

        if eng in self._MTL_DRAWER_PAID_ENGINES:
            uncached_count = 0
            for idx, box in enumerate(doc.boxes):
                if self.is_box_locked(idx) or self._is_mtl_empty_or_punct(box.clean_text):
                    continue
                if (eng, _hash_mtl_source(box.clean_text)) not in self._mtl_drawer_cache:
                    uncached_count += 1
            if uncached_count > 0:
                ok = messagebox.askyesno(
                    "Confirm Paid API Batch Call",
                    f"Translate All will call paid API '{eng}' for {uncached_count} uncached box(es).\n\nContinue?",
                    parent=self,
                )
                if not ok:
                    return

```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
