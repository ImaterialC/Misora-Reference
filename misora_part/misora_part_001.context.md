# Part context — misora.py

- Source SHA-256: `0c6620dfbde809d14c94ac9cf1b72eff0bde1af713e0caa48d6b8b82d76e037c`
- Part: `1` — lines `1:1` to `505:3`
- Parser: `python_ast`; source status: `valid`
- Boundary: `file_start` → `top_level`
- Standalone syntax: `valid_python_unit`
- Approx. tokens: `6286` (heuristic only)

## Enclosing scope
- Top-level / no known enclosing scope

## Declarations overlapping this part
- **_put_queue_cancellable** (function, L192–L211)
  - Signature: `def _put_queue_cancellable( q: queue.Queue, item: Any, cancel_event: Optional[threading.Event] = None, legacy_flag_getter: Optional[Callable[[], bool]] = None, ) -> bool:`
  - Calls: `cancel_event.is_set`, `legacy_flag_getter`, `q.put`
  - Called by: `MisoraApp._run_background_search`, `MisoraApp._run_background_search.on_prog`
- **_get_app_version** (function, L214–L232)
  - Signature: `def _get_app_version() -> str:`
  - Calls: `hasattr`, `init_file.is_file`, `init_file.read_text`, `init_file.read_text.splitlines`, `len`, `line.split`, `line.strip`, `line.strip.startswith`, `strip`, `strip.strip`
- **write_atomic_utf8** (function, L399–L407)
  - Signature: `def write_atomic_utf8( path: Union[str, Path], content: str, encoding: str = "utf-8", has_bom: bool = False, newline: Optional[str] = None, ) -> None:`
  - Calls: `write_atomic_encoded`
  - Called by: `MisoraApp._apply_delta`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **make_collision_resistant_backup_path** (function, L410–L438)
  - Signature: `def make_collision_resistant_backup_path( source_path: Union[str, Path], backup_dir: Union[str, Path], tag: str = "bak", ) -> Path:`
  - Calls: `Path`, `b_dir.mkdir`, `candidate.exists`, `datetime.now`, `datetime.now.strftime`, `hashlib.sha256`, `hashlib.sha256.hexdigest`, `norm_str.encode`, `os.path.normcase`, `src_p.resolve`, `str`
  - Called by: `MisoraApp._save_document_entry`, `MisoraApp.on_replace_all`, `MisoraApp.on_save`
- **_get_box_uid** (function, L441–L450)
  - Signature: `def _get_box_uid(box: Any) -> Optional[int]:`
  - Calls: `getattr`, `hasattr`
  - Called by: `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog._start_batch`, `ImportFromXUATDialog._capture_doc_identity`, `ImportFromXUATDialog._get_immutable_jp_key`, `ImportFromXUATDialog._on_apply_import`, `ImportFromXUATDialog._populate_rows`, `ImportFromXUATDialog._validate_document_identity`, `MisoraApp._apply_delta`, `MisoraApp._bind_as_pool_card`, `MisoraApp._build_xuat_batch_targets`, `MisoraApp._commit_speaker_edit`, `MisoraApp._dispatch_mtl_all_box` (+44 more)
- **_hash_mtl_source** (function, L453–L455)
  - Signature: `def _hash_mtl_source(text: str) -> str:`
  - Calls: `hashlib.sha256`, `hashlib.sha256.hexdigest`, `strip`, `strip.encode`
  - Called by: `BatchTranslateDialog._poll_worker_queue`, `BatchTranslateDialog._start_batch`, `MisoraApp._dispatch_mtl_all_box`, `MisoraApp._dispatch_mtl_drawer_engine`, `MisoraApp._load_mtl_all_scratchpad`, `MisoraApp._on_mtl_all_script_apply_all`, `MisoraApp._on_mtl_all_script_translate_all`, `MisoraApp._on_mtl_drawer_refresh_all`, `MisoraApp._poll_mtl_drawer_queue`, `MisoraApp._poll_mtl_queue`, `MisoraApp._refresh_mtl_all_script_view`, `MisoraApp._refresh_mtl_drawer_box` (+4 more)
- **compute_stable_lock_key** (function, L458–L460)
  - Signature: `def compute_stable_lock_key(box_ordinal: int, original_jp_text: str) -> Tuple[int, str]:`
  - Calls: `hashlib.sha256`, `hashlib.sha256.hexdigest`, `original_jp_text.encode`
  - Called by: `get_document_stable_locks`
- **get_document_stable_locks** (function, L463–L477)
  - Signature: `def get_document_stable_locks( doc: Any, locked_uids: Set[int], original_jp_by_uid: Dict[int, str], ) -> List[Tuple[int, str]]:`
  - Calls: `_get_box_uid`, `compute_stable_lock_key`
  - Called by: `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.on_apply_raw_commands`, `MisoraApp.save_project`
- **restore_stable_locks** (function, L480–L503)
  - Signature: `def restore_stable_locks( doc: Any, stable_locks: Iterable[Tuple[int, str]], original_jp_by_uid: Optional[Dict[int, str]] = None, ) -> Tuple[Set[int], List[Tuple[int, str]]]:`
  - Calls: `_get_box_uid`
  - Called by: `MisoraApp._remap_locks_and_jp_keys`, `MisoraApp._snapshot_and_remap_doc_metadata`, `MisoraApp.open_project`

## Nearby declarations
- Previous: none
- Next: `_ReplaceRowProxy` (L506–L532)

Imports and constructor attributes are listed once in README_AI.md. Do not load every context note or the machine-oriented manifest for routine navigation.

### After — source lines 506–529
```text
class _ReplaceRowProxy:
    """Proxy object maintaining backwards compatibility for self.row_replace."""

    def __init__(self, app: Any) -> None:
        self.app = app

    def pack_forget(self) -> None:
        if hasattr(self.app, "_hide_replace_row"):
            self.app._hide_replace_row()

    def grid_remove(self) -> None:
        if hasattr(self.app, "_hide_replace_row"):
            self.app._hide_replace_row()

    def pack(self, *args: Any, **kwargs: Any) -> None:
        if hasattr(self.app, "_show_replace_row"):
            self.app._show_replace_row()

    def grid(self, *args: Any, **kwargs: Any) -> None:
        if hasattr(self.app, "_show_replace_row"):
            self.app._show_replace_row()

    def winfo_viewable(self) -> bool:
        return bool(getattr(self.app, "_replace_row_visible", False))
```

## Editing rule
This is a source fragment, not necessarily a standalone Python module. Edit only the numbered source part; context excerpts are read-only. Use Verify/Join to validate reconstruction.
