# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `33` — lines `18061:1` to `18707:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `class_member` → `class_member`
- Standalone syntax: `fragment_or_incomplete_unit`
- Approx. tokens: `8071` (heuristic only)

## Enclosing scope
- `MisoraApp`
- `MisoraApp._set_mtl_drawer_mode`

## Declarations overlapping this part
- **MisoraApp** (class, L708–L20590)
  - Signature: `class MisoraApp`
- **MisoraApp._set_mtl_drawer_mode** (function, L18061–L18103)
  - Signature: `def _set_mtl_drawer_mode(self, mode: str) -> None:`
  - Calls: `MisoraApp._cancel_mtl_all_batch`, `MisoraApp._flush_mtl_all_scratchpad`, `MisoraApp._is_widget_packed`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp.destroy`, `_ReplaceRowProxy.pack_forget`
  - Called by: `MisoraApp._on_toggle_continuous_view`
- **MisoraApp._set_mtl_drawer_engine_enabled** (function, L18105–L18112)
  - Signature: `def _set_mtl_drawer_engine_enabled(self, engine_name: str, enabled: bool) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
- **MisoraApp._on_mtl_drawer_engine_toggled** (function, L18114–L18119)
  - Signature: `def _on_mtl_drawer_engine_toggled(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._save_user_prefs`
- **MisoraApp._rebuild_mtl_drawer_cards** (function, L18121–L18266)
  - Signature: `def _rebuild_mtl_drawer_cards(self) -> None:`
  - Calls: `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp._tag_role`, `MisoraApp.destroy`, `_ReplaceRowProxy.pack`
  - Called by: `MisoraApp._build_mtl_tab`, `MisoraApp._on_mtl_drawer_engine_toggled`, `MisoraApp._set_mtl_drawer_engine_enabled`, `MisoraApp._set_mtl_drawer_mode`
- **MisoraApp._rebuild_mtl_drawer_cards._local_undo** (function, L18232–L18237)
  - Signature: `def _local_undo(_event=None, w=scratch):`
  - Calls: `w.edit_undo`
- **MisoraApp._rebuild_mtl_drawer_cards._local_redo** (function, L18239–L18244)
  - Signature: `def _local_redo(_event=None, w=scratch):`
  - Calls: `w.edit_redo`
- **MisoraApp._on_mtl_globe_open** (function, L18268–L18288)
  - Signature: `def _on_mtl_globe_open(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.safe_clipboard_set`, `MisoraApp.show_toast`
- **MisoraApp._get_mtl_drawer_active_box** (function, L18290–L18297)
  - Signature: `def _get_mtl_drawer_active_box(self) -> Optional[Tuple[int, Box]]:`
  - Calls: `getattr`, `len`
  - Called by: `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._on_mtl_drawer_apply_engine`, `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_globe_open`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_drawer_box`
- **MisoraApp._refresh_mtl_drawer_box** (function, L18299–L18355)
  - Signature: `def _refresh_mtl_drawer_box(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_as_box0_click`, `MisoraApp._on_as_card_click`, `MisoraApp._rebuild_mtl_drawer_cards`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_side_drawer_tab`, `MisoraApp._update_views`
- **MisoraApp._mtl_drawer_cache_put** (function, L18357–L18362)
  - Signature: `def _mtl_drawer_cache_put(self, engine_name: str, src_hash: str, result: str) -> None:`
  - Calls: `len`, `self._mtl_drawer_cache.move_to_end`, `self._mtl_drawer_cache.popitem`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`
- **MisoraApp._on_mtl_drawer_refresh_all** (function, L18364–L18402)
  - Signature: `def _on_mtl_drawer_refresh_all(self) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_hash_mtl_source`
- **MisoraApp._on_mtl_drawer_refresh_engine** (function, L18404–L18406)
  - Signature: `def _on_mtl_drawer_refresh_engine(self, engine_name: str) -> None:`
  - Calls: `MisoraApp._dispatch_mtl_drawer_engine`
- **MisoraApp._dispatch_mtl_drawer_engine** (function, L18408–L18463)
  - Signature: `def _dispatch_mtl_drawer_engine(self, engine_name: str, bypass_cache: bool = False) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp.show_toast`, `_get_box_uid`, `_hash_mtl_source`
  - Called by: `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._on_mtl_drawer_refresh_engine`
- **MisoraApp._poll_mtl_drawer_queue** (function, L18465–L18566)
  - Signature: `def _poll_mtl_drawer_queue(self) -> None:`
  - Calls: `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._mtl_drawer_cache_put`, `MisoraApp._refresh_mtl_all_script_view`, `_get_box_uid`, `_hash_mtl_source`
- **MisoraApp._on_mtl_drawer_apply_engine** (function, L18568–L18620)
  - Signature: `def _on_mtl_drawer_apply_engine(self, engine_name: str) -> bool:`
  - Calls: `MisoraApp._dirty_state_changed`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._get_mtl_drawer_active_box`, `MisoraApp._mark_document_dirty`, `MisoraApp._update_views`, `MisoraApp.is_box_locked`, `MisoraApp.set_status`, `MisoraApp.show_toast`, `_get_box_uid`
- **MisoraApp._is_mtl_empty_or_punct** (function, L18625–L18633)
  - Signature: `@staticmethod def _is_mtl_empty_or_punct(text: str) -> bool:`
  - Calls: `ch.isalnum`, `text.strip`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._on_mtl_all_script_translate_all`
- **MisoraApp._mtl_all_ctx_key** (function, L18635–L18637)
  - Signature: `def _mtl_all_ctx_key(self, box_uid: Any, engine_name: Optional[str] = None) -> Tuple[str, int, Any, str]:`
  - Calls: `hasattr`, `id`, `self.var_mtl_all_engine.get`, `str`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._refresh_mtl_all_script_view`
- **MisoraApp._find_box_index_by_uid** (function, L18639–L18646)
  - Signature: `def _find_box_index_by_uid(self, box_uid: Any) -> Optional[Tuple[int, Box]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._on_mtl_all_script_refresh_selected`
- **MisoraApp._flush_mtl_all_scratchpad** (function, L18648–L18663)
  - Signature: `def _flush_mtl_all_scratchpad(self) -> None:`
  - Calls: `getattr`, `hasattr`, `id`, `self._mtl_all_statuses.get`, `self.txt_mtl_all_scratchpad.get`, `self.txt_mtl_all_scratchpad.winfo_exists`
  - Called by: `MisoraApp._on_mtl_all_engine_changed`, `MisoraApp._on_mtl_all_list_click`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected`, `MisoraApp._set_mtl_drawer_mode`
- **MisoraApp._load_mtl_all_scratchpad** (function, L18665–L18706)
  - Signature: `def _load_mtl_all_scratchpad(self, force_text: Optional[str] = None) -> None:`
  - Calls: `MisoraApp._find_box_index_by_uid`, `MisoraApp._mtl_all_ctx_key`, `_hash_mtl_source`
  - Called by: `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._refresh_mtl_all_script_view`

## Nearby declarations
- Previous: `MisoraApp._apply_mtl_all_script_theme_tags` (L18038–L18059)
- Next: `MisoraApp._cancel_mtl_all_batch` (L18708–L18745)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 18037–18060
```text

    def _apply_mtl_all_script_theme_tags(self) -> None:
        """Configure the 5 static theme-aware status tags and block tags on All Script widgets."""
        if not hasattr(self, "txt_mtl_all_list") or not self.txt_mtl_all_list.winfo_exists():
            return
        t = self.theme
        editor_fg = best_contrast_fg(t["bg_editor"], t["fg_text"], "#ffffff")
        hl_fg = best_contrast_fg(t["highlight_bg"], t["fg_text"], "#ffffff")

        self.txt_mtl_all_list.configure(bg=t["bg_editor"], fg=editor_fg)
        self.txt_mtl_all_list.tag_configure("mtl_status_ready", foreground=t.get("accent_green", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_translating", foreground=t.get("accent_blue", t["misora_pink"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_error", foreground=t.get("accent_red", t["accent_yellow"]), font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_locked", foreground=t["fg_muted"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_status_empty", foreground=t["fg_muted"], font=("Segoe UI", 9))

        self.txt_mtl_all_list.tag_configure("mtl_block_header", foreground=t["misora_pink"], font=("Segoe UI", 9, "bold"))
        self.txt_mtl_all_list.tag_configure("mtl_block_src", foreground=t["fg_muted"], font=("Segoe UI", 8))
        self.txt_mtl_all_list.tag_configure("mtl_block_tr", foreground=editor_fg, font=("Segoe UI", 9))
        self.txt_mtl_all_list.tag_configure("mtl_block_selected", background=t["highlight_bg"], foreground=hl_fg)

        if hasattr(self, "txt_mtl_all_scratchpad") and self.txt_mtl_all_scratchpad.winfo_exists():
            self.txt_mtl_all_scratchpad.configure(bg=t["bg_editor"], fg=editor_fg, insertbackground=t["misora_pink"])

```

### After — source lines 18708–18731
```text
    def _cancel_mtl_all_batch(self) -> None:
        """Cooperatively cancel any in-flight All Script Translate All batch and shut down its executor.

        Note: Blocking urllib socket reads already in flight cannot always be forcefully killed
        mid-flight; pending queued items abort immediately, no new requests start, and any late
        in-flight reply is discarded by batch_gen/doc_id/req_seq guards on arrival.
        """
        old_gen = getattr(self, "_mtl_all_batch_gen", 0)
        self._mtl_all_batch_gen = old_gen + 1
        if hasattr(self, "_mtl_batch_pending"):
            self._mtl_batch_pending.pop(old_gen, None)
        cancel_ev = getattr(self, "_mtl_all_batch_cancel", None)
        if cancel_ev is not None:
            try:
                cancel_ev.set()
            except Exception:
                pass
        executor = getattr(self, "_mtl_all_executor", None)
        if executor is not None:
            try:
                executor.shutdown(wait=False, cancel_futures=True)
            except Exception:
                pass
            self._mtl_all_executor = None
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
