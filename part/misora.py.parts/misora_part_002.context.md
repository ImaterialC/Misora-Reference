# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `2` — lines `506:1` to `1001:60`
- Parser: `python_ast`; source status: `valid`
- Boundary: `top_level` → `function_statement`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `7225` (heuristic only)

## Enclosing scope
- `_ReplaceRowProxy`

## Declarations overlapping this part
- **_ReplaceRowProxy** (class, L506–L532)
  - Signature: `class _ReplaceRowProxy`
- **_ReplaceRowProxy.__init__** (function, L509–L510)
  - Signature: `def __init__(self, app: Any) -> None:`
- **_ReplaceRowProxy.pack_forget** (function, L512–L514)
  - Signature: `def pack_forget(self) -> None:`
  - Calls: `hasattr`, `self.app._hide_replace_row`
  - Called by: `ImportFromXUATDialog._set_filter`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._rebuild_quick_edit_widgets`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_side_drawer_tab`
- **_ReplaceRowProxy.grid_remove** (function, L516–L518)
  - Signature: `def grid_remove(self) -> None:`
  - Calls: `hasattr`, `self.app._hide_replace_row`
- **_ReplaceRowProxy.pack** (function, L520–L522)
  - Signature: `def pack(self, *args: Any, **kwargs: Any) -> None:`
  - Calls: `hasattr`, `self.app._show_replace_row`
  - Called by: `AIPromptSettingsDialog.__init__`, `BatchTranslateDialog.__init__`, `ImportFromXUATDialog._build_section_header`, `ImportFromXUATDialog._build_ui`, `ImportFromXUATDialog._create_paired_box_row`, `ImportFromXUATDialog._make_tristate_group_header`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._set_filter`, `MTLSettingsDialog.__init__`, `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_main_panels` (+22 more)
- **_ReplaceRowProxy.grid** (function, L524–L526)
  - Signature: `def grid(self, *args: Any, **kwargs: Any) -> None:`
  - Calls: `hasattr`, `self.app._show_replace_row`
  - Called by: `XuatCleanupDialog._build_ui`
- **_ReplaceRowProxy.winfo_viewable** (function, L528–L529)
  - Signature: `def winfo_viewable(self) -> bool:`
  - Calls: `bool`, `getattr`
- **_ReplaceRowProxy.winfo_manager** (function, L531–L532)
  - Signature: `def winfo_manager(self) -> str:`
  - Calls: `getattr`
  - Called by: `ImportFromXUATDialog._set_filter`
- **_AllScriptPoolCard** (class, L535–L624)
  - Signature: `class _AllScriptPoolCard`
- **_AllScriptPoolCard.__init__** (function, L538–L624)
  - Signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
  - Calls: `self.app._install_shortcuts_bindtag`, `self.body_wrap.pack`, `self.body_wrap.pack_propagate`, `self.hdr.pack`, `self.lbl_badge.pack`, `self.lbl_lock.bind`, `self.lbl_lock.pack`, `self.lbl_segs.pack`, `self.lbl_sel.bind`, `self.lbl_sel.pack`, `self.lbl_speaker.pack`, `self.lbl_voice.pack` (+10 more)
- **_AllScriptBox0Card** (class, L627–L687)
  - Signature: `class _AllScriptBox0Card`
- **_AllScriptBox0Card.__init__** (function, L630–L687)
  - Signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
  - Calls: `self.app._install_shortcuts_bindtag`, `self.hdr.pack`, `self.lbl_badge.pack`, `self.lbl_lock_pad.pack`, `self.lbl_meta.pack`, `self.lbl_sel.bind`, `self.lbl_sel.pack`, `self.lbl_title_tag.pack`, `self.sel_slot.pack`, `self.sel_slot.pack_propagate`, `self.txt_summary.pack`, `super` (+5 more)
- **_XuatBoxSnapshot** (class, L690–L695)
  - Signature: `class _XuatBoxSnapshot`
- **_XuatDocSnapshot** (class, L698–L727)
  - Signature: `class _XuatDocSnapshot`
- **_XuatDocSnapshot.__init__** (function, L701–L724)
  - Signature: `def __init__(self, doc: Any) -> None:`
  - Calls: `_XuatDocSnapshot.get_metadata`
- **_XuatDocSnapshot.get_metadata** (function, L726–L727)
  - Signature: `def get_metadata(self) -> Dict[str, str]:`
  - Calls: `dict`
  - Called by: `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._on_apply_import`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`, `MisoraApp._build_window_title`, `MisoraApp.open_file`, `_XuatDocSnapshot.__init__`
- **MisoraApp** (class, L730–L20612)
  - Signature: `class MisoraApp`
- **MisoraApp.__init__** (function, L733–L1142)
  - Signature: `def __init__(self, initial_path: Optional[str] = None, show_splash: bool = True, _progress_callback=None, restore_session: bool = True):`
  - Calls: `MisoraApp.__init__._rpt`, `MisoraApp._apply_styles`, `MisoraApp._apply_theme_and_fonts_live`, `MisoraApp._bind_shortcuts`, `MisoraApp._build_main_panels`, `MisoraApp._build_menu`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._detect_environment`, `MisoraApp._init_drag_and_drop`, `MisoraApp._install_exception_hooks` (+5 more)
- **MisoraApp.__init__._rpt** (function, L755–L767)
  - Signature: `def _rpt(val: float, msg: str = ""):`
  - Calls: `_progress_callback`, `getattr`, `sp.process_events`, `sp.set_progress`
  - Called by: `MisoraApp.__init__`, `MisoraApp.__init__._deferred_restore`

## Nearby declarations
- Previous: `restore_stable_locks` (L480–L503)
- Next: `MisoraApp.__init__._deferred_restore` (L1083–L1140)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### Before — source lines 482–505
```text
    stable_locks: Iterable[Tuple[int, str]],
    original_jp_by_uid: Optional[Dict[int, str]] = None,
) -> Tuple[Set[int], List[Tuple[int, str]]]:
    """Restore stable lock keys against doc.boxes, returning (matched_uids, unresolved_locks) (S06 / BUG-12)."""
    matched_uids: Set[int] = set()
    unresolved: List[Tuple[int, str]] = []
    if not doc or not getattr(doc, "boxes", None):
        return matched_uids, list(stable_locks)

    orig_map = original_jp_by_uid or {}
    for ordinal, expected_hash in stable_locks:
        if 0 <= ordinal < len(doc.boxes):
            box = doc.boxes[ordinal]
            b_uid = _get_box_uid(box)
            jp_text = orig_map.get(b_uid, box.clean_text)
            actual_hash = hashlib.sha256(jp_text.encode("utf-8")).hexdigest()
            if actual_hash == expected_hash:
                if b_uid is not None:
                    matched_uids.add(b_uid)
                continue
        unresolved.append((ordinal, expected_hash))
    return matched_uids, unresolved


```

### After — source lines 1002–1025
```text
        self._mtl_poll_job: Optional[str] = None
        self._hash_mtl_source = _hash_mtl_source
        self._get_box_uid = _get_box_uid

        # Auto-detect project paths
        self._detect_environment()

        try:
            _rpt(0.55, "Building UI layout…")
            # Build UI
            self._apply_styles()
            self._build_menu()
            self._build_search_bar()

            _rpt(0.70, "Initializing editor panels…")
            self._build_main_panels()
            self._build_side_drawer()
            self._build_status_bar()
            self._bind_shortcuts()

            _rpt(0.85, "Applying theme and fonts…")
            # Sync initial widget fonts & colors with saved preferences
            self._apply_theme_and_fonts_live(save=False)
            self._update_empty_state_visibility()
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
