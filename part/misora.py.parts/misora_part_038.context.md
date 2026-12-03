# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `38` — lines `18060:1` to `18486:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `5503` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._apply_mtl_all_script_theme_tags`

## Declarations overlapping this part
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp._apply_mtl_all_script_theme_tags** (function, L18060–L18081)
  - Signature: `def _apply_mtl_all_script_theme_tags(self) -> None:`
  - Calls: `best_contrast_fg`, `hasattr`, `self.txt_mtl_all_list.configure`, `self.txt_mtl_all_list.tag_configure`, `self.txt_mtl_all_list.winfo_exists`, `self.txt_mtl_all_scratchpad.configure`, `self.txt_mtl_all_scratchpad.winfo_exists`, `t.get`
  - Called by: `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._build_mtl_all_script_pane`
- **MisoraApp._set_mtl_drawer_mode** (function, L18083–L18125)
  - Signature: `def _set_mtl_drawer_mode(self, mode: str) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._is_widget_packed`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._refresh_mtl_drawer_box`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._set_mtl_drawer_engine_enabled** (function, L18127–L18134)
  - Signature: `def _set_mtl_drawer_engine_enabled(self, engine_name: str, enabled: bool) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
- **MisoraApp._on_mtl_drawer_engine_toggled** (function, L18136–L18141)
  - Signature: `def _on_mtl_drawer_engine_toggled(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
- **MisoraApp._rebuild_mtl_drawer_cards** (function, L18143–L18288)
  - Signature: `def _rebuild_mtl_drawer_cards(self) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._tag_role`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`, `MisoraApp._on_mtl_drawer_engine_toggled`, `MisoraApp._set_mtl_drawer_engine_enabled`, `MisoraApp._set_mtl_drawer_mode`
- **MisoraApp._rebuild_mtl_drawer_cards._local_undo** (function, L18254–L18259)
  - Signature: `def _local_undo(_event=None, w=scratch):`
  - Calls: `w.edit_undo`
- **MisoraApp._rebuild_mtl_drawer_cards._local_redo** (function, L18261–L18266)
  - Signature: `def _local_redo(_event=None, w=scratch):`
  - Calls: `w.edit_redo`
- **MisoraApp._on_mtl_globe_open** (function, L18290–L18310)
  - Signature: `def _on_mtl_globe_open(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.safe_clipboard_set`, `MisoraApp.show_toast`
- **MisoraApp._get_mtl_drawer_active_box** (function, L18312–L18319)
  - Signature: `def _get_mtl_drawer_active_box(self) -> Optional[Tuple[int, Box]]:`
  - Calls: `getattr`, `len`
  - Called by: `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_globe_open`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_drawer_box`
- **MisoraApp._refresh_mtl_drawer_box** (function, L18321–L18377)
  - Signature: `def _refresh_mtl_drawer_box(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_side_drawer_tab`, `MisoraApp._update_views`
- **MisoraApp._mtl_drawer_cache_put** (function, L18379–L18384)
  - Signature: `def _mtl_drawer_cache_put(self, engine_name: str, src_hash: str, result: str) -> None:`
  - Calls: `len`, `self._mtl_drawer_cache.move_to_end`, `self._mtl_drawer_cache.popitem`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`
- **MisoraApp._on_mtl_drawer_refresh_all** (function, L18386–L18424)
  - Signature: `def _on_mtl_drawer_refresh_all(self) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_hash_mtl_source`
- **MisoraApp._on_mtl_drawer_refresh_engine** (function, L18426–L18428)
  - Signature: `def _on_mtl_drawer_refresh_engine(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`
- **MisoraApp._dispatch_mtl_drawer_engine** (function, L18430–L18485)
  - Signature: `def _dispatch_mtl_drawer_engine(self, engine_name: str, bypass_cache: bool = False) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_drawer_refresh_engine`

## Nearby declarations
- Previous: `MisoraApp._build_mtl_all_script_pane._local_all_redo` (L18044–L18049)
- Next: `MisoraApp._poll_mtl_drawer_queue` (L18487–L18588)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 18036–18059
```text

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

```

### After — source lines 18487–18510
```text
    def _poll_mtl_drawer_queue(self) -> None:
        """Poll MTL drawer worker results on the Tk main thread (BUG-27, Rule 15)."""
        self._mtl_drawer_poll_id = None
        if not self.winfo_exists() or getattr(self, "_destroyed", False):
            return

        try:
            while True:
                msg = self._mtl_drawer_queue.get_nowait()
                _meta = msg[1] if isinstance(msg, tuple) and len(msg) >= 2 and isinstance(msg[1], tuple) else None
                _msg_mode = _meta[6] if _meta is not None and len(_meta) >= 7 else "dialogue"
                is_batch = (_msg_mode == "all_script" and _meta is not None and len(_meta) >= 8)
                if is_batch:
                    _msg_bgen = _meta[7]
                    if _msg_bgen in self._mtl_batch_pending:
                        self._mtl_batch_pending[_msg_bgen] -= 1
                        if self._mtl_batch_pending[_msg_bgen] <= 0:
                            self._mtl_batch_pending.pop(_msg_bgen, None)
                else:
                    self._mtl_single_pending = max(0, self._mtl_single_pending - 1)
                if not isinstance(msg, tuple) or len(msg) < 3:
                    continue
                kind, req_meta, payload = msg[0], msg[1], msg[2]
                if not isinstance(req_meta, tuple) or len(req_meta) < 6:
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
