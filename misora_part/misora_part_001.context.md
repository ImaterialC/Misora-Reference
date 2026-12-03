# Part context — misora.py

- Source SHA-256: `155e52ed2d774bf3fcf47455515b26f5d309187153a278a6877cc6a239b0d0d3`
- Part: `1` — lines `1:1` to `641:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `file_start` → `top_level`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `8127` (heuristic only)

## Enclosing scope
- Top-level / no known enclosing scope

## Declarations overlapping this part
- **_put_queue_cancellable** (function, L207–L226)
  - Signature: `def _put_queue_cancellable( q: queue.Queue, item: Any, cancel_event: Optional[threading.Event] = None, legacy_flag_getter: Optional[Callable[[], bool]] = None, ) -> bool:`
  - Calls: `cancel_event.is_set`, `legacy_flag_getter`, `q.put`
  - Called by: `MisoraApp._run_background_search`, `MisoraApp._run_background_search.on_prog`
- **_get_app_version** (function, L229–L247)
  - Signature: `def _get_app_version() -> str:`
  - Calls: `hasattr`, `init_file.is_file`, `init_file.read_text`, `init_file.read_text.splitlines`, `len`, `line.split`, `line.strip`, `line.strip.startswith`, `strip`, `strip.strip`
- **write_atomic_utf8** (function, L414–L422)
  - Signature: `def write_atomic_utf8( path: Union[str, Path], content: str, encoding: str = "utf-8", has_bom: bool = False, newline: Optional[str] = None, ) -> None:`
  - Calls: `write_atomic_encoded`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **make_collision_resistant_backup_path** (function, L425–L453)
  - Signature: `def make_collision_resistant_backup_path( source_path: Union[str, Path], backup_dir: Union[str, Path], tag: str = "bak", ) -> Path:`
  - Calls: `Path`, `b_dir.mkdir`, `candidate.exists`, `datetime.now`, `datetime.now.strftime`, `hashlib.sha256`, `hashlib.sha256.hexdigest`, `norm_str.encode`, `os.path.normcase`, `src_p.resolve`, `str`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **_get_box_uid** (function, L456–L465)
  - Signature: `def _get_box_uid(box: Any) -> Optional[int]:`
  - Calls: `getattr`, `hasattr`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp._bind_as_pool_card`, `MisoraApp._build_xuat_batch_targets`, `MisoraApp._commit_speaker_edit`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._find_box_index_by_uid`, `MisoraApp._flush_quick_edit_session`, `MisoraApp._layout_as_visible_cards`, `MisoraApp._on_card_paste_caret`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_apply_selected` (+34 more)
- **_hash_mtl_source** (function, L468–L470)
  - Signature: `def _hash_mtl_source(text: str) -> str:`
  - Calls: `hashlib.sha256`, `hashlib.sha256.hexdigest`, `strip`, `strip.encode`
  - Called by: `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._refresh_mtl_drawer_box`, `MisoraApp.on_translate_current_box`
- **compute_stable_lock_key** (function, L473–L475)
  - Signature: `def compute_stable_lock_key(box_ordinal: int, original_jp_text: str) -> Tuple[int, str]:`
  - Calls: `hashlib.sha256`, `hashlib.sha256.hexdigest`, `original_jp_text.encode`
  - Called by: `get_document_stable_locks`
- **get_document_stable_locks** (function, L478–L492)
  - Signature: `def get_document_stable_locks( doc: Any, locked_uids: Set[int], original_jp_by_uid: Dict[int, str], ) -> List[Tuple[int, str]]:`
  - Calls: `_get_box_uid`, `compute_stable_lock_key`
  - Called by: `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.save_project`
- **restore_stable_locks** (function, L495–L518)
  - Signature: `def restore_stable_locks( doc: Any, stable_locks: Iterable[Tuple[int, str]], original_jp_by_uid: Optional[Dict[int, str]] = None, ) -> Tuple[Set[int], List[Tuple[int, str]]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.open_project`
- **_ReplaceRowProxy** (class, L521–L547)
  - Signature: `class _ReplaceRowProxy`
- **_ReplaceRowProxy.__init__** (function, L524–L525)
  - Signature: `def __init__(self, app: Any) -> None:`
- **_ReplaceRowProxy.pack_forget** (function, L527–L529)
  - Signature: `def pack_forget(self) -> None:`
  - Calls: `hasattr`, `self.app._hide_replace_row`
  - Called by: `MisoraApp._on_toggle_line_numbers`, `MisoraApp._rebuild_quick_edit_widgets`, `MisoraApp._set_mtl_drawer_mode`, `MisoraApp._switch_side_drawer_tab`
- **_ReplaceRowProxy.grid_remove** (function, L531–L533)
  - Signature: `def grid_remove(self) -> None:`
  - Calls: `hasattr`, `self.app._hide_replace_row`
- **_ReplaceRowProxy.pack** (function, L535–L537)
  - Signature: `def pack(self, *args: Any, **kwargs: Any) -> None:`
  - Calls: `hasattr`, `self.app._show_replace_row`
  - Called by: `MisoraApp._build_customize_tab`, `MisoraApp._build_glossary_tab`, `MisoraApp._build_main_panels`, `MisoraApp._build_mtl_all_script_pane`, `MisoraApp._build_mtl_tab`, `MisoraApp._build_search_bar`, `MisoraApp._build_side_drawer`, `MisoraApp._build_status_bar`, `MisoraApp._on_dnd_settings_dialog`, `MisoraApp._on_toggle_line_numbers`, `MisoraApp._open_speaker_autocomplete`, `MisoraApp._prompt_append_speaker_attribute` (+9 more)
- **_ReplaceRowProxy.grid** (function, L539–L541)
  - Signature: `def grid(self, *args: Any, **kwargs: Any) -> None:`
  - Calls: `hasattr`, `self.app._show_replace_row`
- **_ReplaceRowProxy.winfo_viewable** (function, L543–L544)
  - Signature: `def winfo_viewable(self) -> bool:`
  - Calls: `bool`, `getattr`
- **_ReplaceRowProxy.winfo_manager** (function, L546–L547)
  - Signature: `def winfo_manager(self) -> str:`
  - Calls: `getattr`
- **_AllScriptPoolCard** (class, L550–L639)
  - Signature: `class _AllScriptPoolCard`
- **_AllScriptPoolCard.__init__** (function, L553–L639)
  - Signature: `def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:`
  - Calls: `self.app._install_shortcuts_bindtag`, `self.body_wrap.pack`, `self.body_wrap.pack_propagate`, `self.hdr.pack`, `self.lbl_badge.pack`, `self.lbl_lock.bind`, `self.lbl_lock.pack`, `self.lbl_segs.pack`, `self.lbl_sel.bind`, `self.lbl_sel.pack`, `self.lbl_speaker.pack`, `self.lbl_voice.pack` (+10 more)

## Nearby declarations
- Previous: none
- Next: `_AllScriptBox0Card` (L642–L702)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### After — source lines 642–665
```text
class _AllScriptBox0Card(tk.Frame):
    """Full-width, auto-wrapped Box 0 Story Metadata & Synopsis block for All Script (U-17, U-18)."""

    def __init__(self, master: tk.Misc, app: "MisoraApp") -> None:
        super().__init__(master, bd=0, highlightthickness=1, takefocus=0)
        self.app = app
        self.bound_box_idx: int = -1
        self.win_id: Optional[int] = None

        self.hdr = tk.Frame(self, padx=8, pady=4)
        self.hdr.pack(fill="x")

        self.sel_slot = tk.Frame(self.hdr, width=30, height=20)
        self.sel_slot.pack_propagate(False)
        self.sel_slot.pack(side="left", padx=(0, 4))
        self.lbl_sel = tk.Label(
            self.sel_slot, text="    ", font=("Consolas", 9, "bold"), anchor="w", cursor="hand2"
        )
        self.lbl_sel.pack(fill="both", expand=True)

        self.lbl_lock_pad = tk.Label(self.hdr, text="   ", width=3, anchor="center")
        self.lbl_lock_pad.pack(side="left", padx=(0, 4))

        self.lbl_badge = tk.Label(
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
