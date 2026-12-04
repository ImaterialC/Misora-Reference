# MOD-13 Pre-PR Blueprint & Seam Inventory (`ui/mixins/search_replace.py` — `SearchReplaceMixin`)

**Repository:** `D:\Misora-Editor`  
**Branch / HEAD:** `main` @ `6361dd42e4b7bb0b8a00b2d08f83decbd769c0a8`  
**Version:** `1.4.15.31` (`__init__.__version__`)  
**Mode:** Strictly Read-Only Audit (`py -3.12 -B`; zero files created, edited, deleted, committed, or pushed inside `D:\Misora-Editor`)  
**Date:** 2026-12-04  

---

## 1. Preflight Check

| Check | Observed Value | Expected / Target | Status |
|---|---|---|---|
| `git rev-parse HEAD` | `6361dd42e4b7bb0b8a00b2d08f83decbd769c0a8` | `6361dd42e4b7bb0b8a00b2d08f83decbd769c0a8` | PASS |
| `git branch --show-current` | `main` | `main` | PASS |
| `git status --short --untracked-files=all` | *(empty — clean working tree)* | *(empty)* | PASS |
| `__init__.__version__` | `"1.4.15.31"` | `"1.4.15.31"` | PASS |
| `pre_pyc_count` | `145` | — | RECORDED |
| `misora.py` line count | `13,692` (exact `\n` count & `splitlines()`) | `13,692` | PASS |

*(Note: PowerShell `Get-Content misora.py | Measure-Object -Line` reports `12,518` because Windows PowerShell 5.1 excludes empty lines in `Measure-Object -Line`; Python `len(raw.decode('utf-8-sig').splitlines())` and `raw.count(b'\n')` both confirm `13,692` total lines.)*

---

## 2. Exact Candidate Inventory in `MisoraApp` (`misora.py`)

### 2.1 Module-Level Search / Replace Helpers & Sentinels in `misora.py`
No Search/Replace-specific module-level constants or sentinels exist in `misora.py`. The relevant shared module-level helpers are:
- `_put_queue_cancellable(q: queue.Queue, item: Any, cancel_event: Optional[threading.Event] = None, legacy_flag_getter: Optional[Callable[[], bool]] = None) -> bool` (`L215–L234`, `20` lines): bounded queue put with cooperative `queue.Full` cancellation. Also resolved by `ui/dialogs/mtl.py:90` via `_resolve_legacy_callable("_put_queue_cancellable", ...)`. **KEEP in `misora.py`** and resolve via `ui.legacy_seam.resolve_legacy_callable` (with identical local fallback) if called from `SearchReplaceMixin`.
- `write_atomic_utf8(...)` (`L275–L283`, `9` lines): delegates to `core.text_encoding.write_atomic_encoded`. **KEEP in `misora.py`** (patched directly as `misora.write_atomic_utf8` in `test_s5_bulk_replace_safety.py`, `test_s9b_replace_all_bundle_safety.py`, `test_stab_w1_08_state_undo_lifecycle_safety.py`).
- `make_collision_resistant_backup_path(...)` (`L286–L314`, `29` lines): collision-resistant backup path builder. **KEEP in `misora.py`**.
- `_get_box_uid(box: Any) -> Optional[int]` (`L317–L326`, `10` lines): canonical UID resolver. **KEEP in `misora.py`** (patched as `misora._get_box_uid` in `test_mod_10`, `test_stab_w0_03`).

### 2.2 Absent / Already-Extracted Method Names Verified Against `misora.py`
The following names mentioned in generic checklists do **not** exist on `MisoraApp` in `misora.py` at `6361dd42`:
- `on_hide_find`: **NOT PRESENT** — Search bar hiding is already extracted in `ChromeMixin._hide_search_bar` (`ui/mixins/chrome.py:908–913`).
- `_on_search_scope_changed`, `_on_search_option_changed`, `_on_search_entry_changed`, `_schedule_live_search`, `_live_search_after_id`: **NOT PRESENT** (scope changes invoke `_sync_scope_widgets`; `folder_path_var` trace invokes `_on_folder_path_var_trace`).
- `_on_browse_search_folder`: **NOT PRESENT** (actual methods are `on_browse_scope_path` and `on_browse_project_folder`).
- `_poll_search_queue`: **NOT PRESENT** (actual method is `_process_search_queue`).
- `_cancel_background_search`: **NOT PRESENT** (actual method is `on_cancel_search`).
- `_on_results_double_click`: **NOT PRESENT** (actual handlers are `_on_results_click`, `_on_results_step`, and `ShellIntegrationMixin._on_results_right_click`).
- `on_find_next`, `on_find_prev`: **NOT PRESENT**.

### 2.3 Exhaustive Candidate Method Inventory (`28` Methods Scanned Across `MisoraApp`)

`MisoraApp` (`L391–L13648`, `253` methods) currently inherits:
`(ChromeMixin, PanelsMixin, SideDrawerMixin, SpeakerAutocompleteMixin, AllScriptViewMixin, ShellIntegrationMixin, MtlDrawerMixin, tk.Tk)`.

#### Group A — Scope Resolution, Display Path, Bar Visibility & Shortcuts (`12` methods)
| Method | Lines | Count | Decorators | Exact Signature | Immediate Neighbors (`prev` / `next`) | Disposition & Notes |
|---|---|---|---|---|---|---|
| `_resolve_project_search_roots` | `L2171–L2206` | 36 | `[]` | `(self, proj_dir: Optional[Path]) -> List[Path]` | `_resolve_xuat_text_root` / `_detect_environment` | **EXTRACT**. *Audit:* NOT shared with `_detect_environment` or `_process_opened_folder` (which call `_set_project_folder` → `_resolve_xuat_text_root`). Sole caller in `misora.py` is `on_start_search` (`L9030`). |
| `_on_ctrl_h` | `L3951–L3954` | 4 | `[]` | `(self, _e: Optional[tk.Event] = None) -> str` | `_bind_shortcuts` / `_on_ctrl_f` | **KEEP or EXTRACT** (bound in `MisoraApp._bind_shortcuts` at `L3913–L3914`; calls `self.on_show_replace()`). Extracting is safe, or keep next to `_bind_shortcuts` in `misora.py`. |
| `_on_ctrl_f` | `L3956–L3959` | 4 | `[]` | `(self, _e: Optional[tk.Event] = None) -> str` | `_on_ctrl_h` / `_on_ctrl_shift_f` | **KEEP or EXTRACT** (bound in `_bind_shortcuts` at `L3911`; calls `self.on_show_find()`). |
| `_on_ctrl_shift_f` | `L3961–L3964` | 4 | `[]` | `(self, _e: Optional[tk.Event] = None) -> str` | `_on_ctrl_f` / `_clear_hidden_box0_widgets` | **KEEP or EXTRACT** (bound in `_bind_shortcuts` at `L3912`; calls `self.on_show_find_in_files()`). |
| `_get_project_display_path` | `L9590–L9604` | 15 | `[]` | `(self) -> str` | `on_open_folder` / `_on_folder_path_var_trace` | **EXTRACT** (also called by `ShellIntegrationMixin.on_open_paths_dialog` at `ui/mixins/shell_integration.py:807,814,821`). Must resolve `SCRIPT_DIR` via `resolve_legacy_symbol`. |
| `_on_folder_path_var_trace` | `L9606–L9621` | 16 | `[]` | `(self) -> None` | `_get_project_display_path` / `_sync_scope_widgets` | **EXTRACT** (`folder_path_var` write trace from `ChromeMixin._build_search_bar:787`). |
| `_sync_scope_widgets` | `L9623–L9655` | 33 | `[]` | `(self) -> None` | `_on_folder_path_var_trace` / `on_browse_scope_path` | **EXTRACT** (packs/forgets `btn_browse_search_folder` & `folder_path_entry`). |
| `on_browse_scope_path` | `L9657–L9663` | 7 | `[]` | `(self) -> None` | `_sync_scope_widgets` / `on_browse_project_folder` | **EXTRACT**. |
| `on_browse_project_folder` | `L9665–L9675` | 11 | `[]` | `(self) -> None` | `on_browse_scope_path` / `on_show_find` | **EXTRACT**. |
| `on_show_find` | `L9680–L9689` | 10 | `[]` | `(self) -> None` | `on_browse_project_folder` / `on_show_find_in_files` | **EXTRACT**. |
| `on_show_find_in_files` | `L9691–L9693` | 3 | `[]` | `(self) -> None` | `on_show_find` / `on_show_replace` | **EXTRACT**. |
| `on_show_replace` | `L9695–L9703` | 9 | `[]` | `(self) -> None` | `on_show_find_in_files` / `_apply_compiled_replacement` | **EXTRACT**. |

#### Group B — Search Execution, Background Worker, Queue Polling, Results Rendering & Navigation (`11` methods)
| Method | Lines | Count | Decorators | Exact Signature | Immediate Neighbors (`prev` / `next`) | Disposition & Notes |
|---|---|---|---|---|---|---|
| `_highlight_dialogue_matches` | `L6545–L6577` | 33 | `[]` | `(self, explicit_span: Optional[Tuple[int, int]] = None) -> None` | `on_insert_font_size` / `_update_bottom_tab_styles` | **KEEP (Recommended)** — **Hard Test Seam:** `tests/test_mod_10_ui_mixins_all_script_view_extract.py:90,94` explicitly asserts `"_highlight_dialogue_matches" in misora.MisoraApp.__dict__`. Keep in `misora.py` alongside `txt_dialogue` rendering unless MOD-10 test file is also authorized for edit. |
| `on_start_search` | `L8971–L9115` | 145 | `[]` | `(self) -> None` | `on_reload` / `_reset_search_results_state` | **EXTRACT** (snapshots `open_documents` on UI thread, starts daemon `threading.Thread`, schedules `self.after(100, self._process_search_queue)`). |
| `_reset_search_results_state` | `L9117–L9127` | 11 | `[]` | `(self) -> None` | `on_start_search` / `on_cancel_search` | **EXTRACT**. |
| `on_cancel_search` | `L9129–L9139` | 11 | `[]` | `(self) -> None` | `_reset_search_results_state` / `_run_background_search` | **EXTRACT**. |
| `_run_background_search` | `L9141–L9231` | 91 | `[]` | `(self, paths: List[Path], options: SearchOptions, mem_docs: Optional[Dict[Path, Any]] = None, search_seq: int = 1, skip_paths: Optional[set] = None, initial_skipped: Optional[List[Tuple[Path, str]]] = None, cancel_event: Optional[threading.Event] = None) -> None` | `on_cancel_search` / `_process_search_queue` | **EXTRACT** (background thread only; zero Tk API calls; posts via `_put_queue_cancellable`). |
| `_process_search_queue` | `L9233–L9343` | 111 | `[]` | `(self) -> None` | `_run_background_search` / `_render_search_results` | **EXTRACT** (UI-thread queue consumer; schedules `self.after(100, ...)`). |
| `_render_search_results` | `L9345–L9406` | 62 | `[]` | `(self) -> None` | `_process_search_queue` / `_on_results_click` | **EXTRACT**. |
| `_on_results_click` | `L9408–L9425` | 18 | `[]` | `(self, event: tk.Event) -> str` | `_render_search_results` / `_on_results_step` | **EXTRACT**. |
| `_on_results_step` | `L9427–L9438` | 12 | `[]` | `(self, delta: int) -> str` | `_on_results_click` / `_select_result_index` | **EXTRACT**. |
| `_select_result_index` | `L9440–L9526` | 87 | `[]` | `(self, idx: int, jump: bool = True) -> None` | `_on_results_step` / `on_clear_search` | **EXTRACT**. |
| `on_clear_search` | `L9528–L9536` | 9 | `[]` | `(self) -> None` | `_select_result_index` / `on_open_file` | **EXTRACT**. |

#### Group C — In-File & Multi-File Replace + Undo Confirmation (`5` methods)
| Method | Lines | Count | Decorators | Exact Signature | Immediate Neighbors (`prev` / `next`) | Disposition & Notes |
|---|---|---|---|---|---|---|
| `_apply_compiled_replacement` | `L9706–L9751` | 46 | `[]` | `(self, text: str, matcher: Callable[[str], List[Any]], replacement: str, is_regex: bool = False, ignore_ws: bool = False, count: int = 0, regex_pattern: Optional[re.Pattern] = None) -> Tuple[str, int]` | `on_show_replace` / `_replace_box_preserving_segments` | **EXTRACT** (pure string/regex transform; zero AST/Undo/disk mutation; also directly unit-tested on `self.app` in `test_p3_s09_replace_all_backups.py:409–431`). |
| `_replace_box_preserving_segments` | `L9753–L9821` | 69 | `[]` | `(self, doc: Any, box_index: int, matcher: Callable[[str], List[Any]], replace_text: str, is_regex: bool = False, ignore_ws: bool = False, regex_pattern: Optional[re.Pattern] = None) -> Tuple[bool, int, bool]` | `_apply_compiled_replacement` / `_confirm_closed_files_for_op` | **KEEP (Recommended)** — directly mutates `doc.inject_box(...)` with `seg_texts`. *(Or EXTRACT only under full-replace option).* |
| `_confirm_closed_files_for_op` | `L9823–L9861` | 39 | `[]` | `(self, op: Any, is_undo: bool = True) -> bool` | `_replace_box_preserving_segments` / `on_replace_next` | **KEEP** — Undo/Redo helper ONLY called by `on_undo` (`L10645`) and `on_redo` (`L10705`). Not a Search/Replace method. |
| `on_replace_next` | `L9863–L9978` | 116 | `[]` | `(self) -> None` | `_confirm_closed_files_for_op` / `on_replace_all` | **KEEP (Recommended)** — mutates `current_doc.inject_box`, records `BoxEditDelta` / `PlainTextDelta`, mutates `_modified_boxes` / `_plain_text_content`, enforces `is_box_locked`. |
| `on_replace_all` | `L9980–L10611` | 632 | `[]` | `(self) -> None` | `on_replace_next` / `_restore_failed_undo_op` | **KEEP (Recommended)** — heavy kernel AST/Undo/Bundle-IO/Cache/Disk mutator (details in §2.4). |

### 2.4 Critical Kernel, AST/Undo & Threading Boundary Audit
1. **Model, AST, Lock & Undo Mutations (Kernel Boundary):**
   - `_replace_box_preserving_segments`: calls `doc.inject_box(box_index, None, new_tx)` and `doc.inject_box(box_index, None, new_flat_text, seg_texts=new_seg_texts)`.
   - `on_replace_next`: checks `self.is_box_locked(...)`, calls `self.current_doc.inject_box(...)`, calls `self.undo_journal.record(BoxEditDelta(...))` / `PlainTextDelta(...)`, updates `self._modified_boxes`, `self._plain_text_content`, and `self.open_documents[matched_k]["plain_text"]`, and calls `_mark_document_dirty` / `_dirty_state_changed`.
   - `on_replace_all`:
     - Single-file branch: calls `self.undo_journal.begin_batch(...)` / `end_batch()`, checks `self.is_box_locked(idx)`, calls `self._replace_box_preserving_segments(...)` (`doc.inject_box`), rolls back `inject_box` on exception, records `BoxEditDelta` / `PlainTextDelta`, updates `self._modified_boxes`, `self._modified_box_uids`, and `self._plain_text_content`.
     - Multi-file branch: calls `_save_active_document_state`, loads `.unity3d`/`.asset` via `load_bundle_story` + `dispose_unity_env`, remaps lock metadata via `_snapshot_and_remap_doc_metadata`, creates backups via `make_collision_resistant_backup_path`, writes bundles via `save_bundle_story(..., expected_source_sha256=...)` and text via `write_atomic_utf8`, prunes caches (`_prune_document_caches`), updates `sync_manager` JP keys, refreshes `open_documents` entries + active `current_doc` / `current_unity_env` / `current_text_obj` / `_locked_box_uids` / `_original_jp_by_uid` / `_modified_box_uids`, calls `_record_saved_checkpoint` & `_resync_box_indices_from_uids`, and records `BulkFileDelta`.
2. **Threading & Queue Boundary:**
   - `on_start_search`: snapshots `open_documents` (`StoryDocument([Record(...)])` / `str(plain_text)`) on the UI thread before starting daemon `threading.Thread` (`L9106`), increments `self._search_seq`, creates per-job `cancel_event = threading.Event()` stored in `self._search_cancel_event`, resets `self.search_cancel_flag = False`, starts `self._progress_mgr.start(...)`, and schedules `self._search_poll_job = self.after(100, self._process_search_queue)` (`L9115`).
   - `_run_background_search`: executes on worker thread; **zero Tkinter calls**; checks `cancel_event.is_set()` / `_destroyed`; posts `("progress", ...)`, `("batch", ...)`, and `("finished", ...)` (in `finally`) via `_put_queue_cancellable` into bounded `self.search_queue` (`maxsize=2048` at `L645`).
   - `_process_search_queue`: executes on UI thread via `self.after(100, self._process_search_queue)` (`L9341`); drops stale messages where `seq != self._search_seq`; updates `active_search_results`, `search_file_groups`, `_file_group_lookup`, and re-renders results / editor highlights.
   - `on_cancel_search`: sets `self.search_cancel_flag = True` and `self._search_cancel_event.set()`.
3. **Non-`"misora"` Module Loaders in `tests/`:**
   - `tests/test_misora_ui_integration.py` (loads `misora.py` as `"misora_main"`): calls `self.app._sync_scope_widgets()`, `self.app._select_result_index(0, jump=True)`, sets `self.app.selected_search_folder` and `self.app.folder_path_var` (which triggers `_on_folder_path_var_trace`). Patches **zero** module globals.
   - `tests/test_s2_dirty_contract.py` (loads `misora.py` as `"misora_s2"`): calls `self.app.on_replace_next()` (`L502`). Only patches `misora.messagebox.*` (which mutates the singleton `tkinter.messagebox` module) and `misora.translate_async` (for MTL, not Search/Replace).
   - `tests/test_s1_open_file_safety.py` (`"misora_s1"`) and `tests/test_s3_document_close.py` (`"misora_s3"`): do **not** call or patch any Search/Replace methods or Search/Replace-only globals.
   - *(Caveat for `ui/legacy_seam.py`: `_get_legacy_host_module()` checks `sys.modules.get("misora")` and `sys.modules.get("__main__")` only — NOT `"misora_main"` or `"misora_s2"`. When `misora_main` runs standalone, `resolve_legacy_symbol` / `resolve_legacy_callable` returns its `fallback` argument. That is safe for `SCRIPT_DIR`, `messagebox`, `filedialog`, `_put_queue_cancellable`, etc. as long as fallbacks are exact!)*
4. **Disposition Recommendation (Contrast):**
   - **Recommended (Strangler-Fig Kernel Boundary — consistent with MOD-10, MOD-11, MOD-12):**
     Extract **20 methods (`743` lines)** into `SearchReplaceMixin`:
     - Scope & Bar UI (`9` methods, `140` lines): `_resolve_project_search_roots`, `_get_project_display_path`, `_on_folder_path_var_trace`, `_sync_scope_widgets`, `on_browse_scope_path`, `on_browse_project_folder`, `on_show_find`, `on_show_find_in_files`, `on_show_replace`.
     - Search Execution, Worker, Queue, Results & Nav (`10` methods, `557` lines): `on_start_search`, `_reset_search_results_state`, `on_cancel_search`, `_run_background_search`, `_process_search_queue`, `_render_search_results`, `_on_results_click`, `_on_results_step`, `_select_result_index`, `on_clear_search`.
     - Pure replacement helper (`1` method, `46` lines): `_apply_compiled_replacement`.
     - Optional shortcut forwarders (`3` methods, `12` lines — keep in `misora.py` next to `_bind_shortcuts`, or extract cleanly): `_on_ctrl_h`, `_on_ctrl_f`, `_on_ctrl_shift_f`.
     - **KEEP in `misora.py`:** `_highlight_dialogue_matches` (asserted in `MisoraApp.__dict__` by `test_mod_10`), `_confirm_closed_files_for_op` (Undo/Redo helper), and the 3 AST/Undo/Disk-mutating Replace kernel methods (`_replace_box_preserving_segments`, `on_replace_next`, `on_replace_all` — `817` lines total).
     - *Result:* `743` lines extracted from `misora.py` (`755` if including `_on_ctrl_*`), zero MOD-10 test changes needed, zero risk to `BulkFileDelta`/`BoxEditDelta`/`inject_box`/`save_bundle_story` patch seams in 10+ regression suites.
   - **Alternative (Full Search + Replace Extraction):**
     Additionally extract `_replace_box_preserving_segments`, `on_replace_next`, and `on_replace_all` (`+817` lines, `23` methods total). Safe functionally (zero `super()` / zero MRO collisions, and `test_s5_bulk_replace_safety.py:118` `MisoraApp.on_replace_all.__get__(app)` still resolves via MRO), **but** requires routing `11` extra host-patched symbols (`load_bundle_story`, `save_bundle_story`, `dispose_unity_env`, `read_text_file_strictly`, `write_atomic_utf8`, `make_collision_resistant_backup_path`, `_get_box_uid`, `BoxEditDelta`, `BulkFileDelta`, `PlainTextDelta`, `game_to_xuat`) through `resolve_legacy_symbol` / `resolve_legacy_callable` in `SearchReplaceMixin` so `patch("misora.<sym>")` in `test_p3_s09`, `test_s5`, `test_s9b`, `test_stab_w1_01`, `test_stab_w1_02`, and `test_stab_w1_11` continues to intercept them, and breaks the MOD-10/11/12 convention of keeping `inject_box` + `undo_journal` mutators in `misora.py`.

### 2.5 `super()` Calls, Class-Body Aliases & Name Collisions
- **`super()` calls:** `0` across all `28` candidate methods.
- **Class-body aliases on `MisoraApp`:** None of the `MisoraApp` class-body assignments (`_TK_VAR_ATTRS` at `L987`, `_prompt_insert_ruby = on_insert_ruby` at `L3457`, `on_copy_script_triple_enter = on_copy_script` at `L5366`, `on_apply_translation_clipboard = on_paste_cross_box` at `L13308`) involve Search/Replace.
- **Name collisions:** `0` overlaps between the `28` candidate method names and:
  - `ChromeMixin` (`16` methods) + `_ReplaceRowProxy`
  - `PanelsMixin` (`13` methods)
  - `SideDrawerMixin` (`22` methods)
  - `SpeakerAutocompleteMixin` (`21` methods)
  - `AllScriptViewMixin` (`55` methods) + `_AllScriptPoolCard` / `_AllScriptBox0Card`
  - `ShellIntegrationMixin` (`27` methods)
  - `MtlDrawerMixin` (`26` methods)
  - `tk.Tk`, `tk.Misc`, `tk.Wm`

---

## 3. Exhaustive Free-Global, Import, Timer & State Dependency Map

### 3.1 Free Globals Referenced Across Candidate Methods & Canonical Origins in `misora.py`

**Subset A — Needed by Recommended 20-Method Extraction (UI + Scope + Worker/Queue/Results + `_apply_compiled_replacement`):**
| Symbol | Canonical Origin in `misora.py` | Referencing Candidate Methods | Legacy Seam Needed? |
|---|---|---|---|
| `Any`, `Callable`, `Dict`, `List`, `Optional`, `Tuple` | `from typing import ...` (`L35`) | `on_start_search`, `_run_background_search`, `_process_search_queue`, `_render_search_results`, `_apply_compiled_replacement`, `_resolve_project_search_roots` | No |
| `Path` | `from pathlib import Path` (`L33`) | `_resolve_project_search_roots`, `on_start_search`, `_run_background_search`, `_process_search_queue`, `_render_search_results`, `_get_project_display_path`, `_on_folder_path_var_trace`, `on_browse_project_folder` | No (or optional `resolve_legacy_symbol` if tests patch `misora.Path`) |
| `re` | `import re` (`L22`) | `on_start_search`, `_apply_compiled_replacement` | No |
| `queue` | `import queue` (`L21`) | `_process_search_queue` | No |
| `threading` | `import threading` (`L26`) | `on_start_search`, `_run_background_search` | No |
| `inspect` *(local import inside `on_start_search:L9076`)* | `import inspect` | `on_start_search` | No |
| `tk` | `import tkinter as tk` (`L28`) | `_reset_search_results_state`, `_render_search_results`, `_on_results_click`, `_select_result_index`, `on_clear_search`, `on_show_find`, `on_show_replace`, `_on_ctrl_*` | No |
| `filedialog` | `from tkinter import filedialog` (`L34`) | `on_start_search`, `on_browse_project_folder` | Recommended (`resolve_legacy_symbol("filedialog", filedialog)`) |
| `messagebox` | `from tkinter import messagebox` (`L34`) | `on_start_search` | Recommended (`resolve_legacy_symbol("messagebox", messagebox)`) |
| `Record`, `SearchOptions`, `SearchResult`, `StoryDocument` | `from misora.core import ...` / `from core import ...` (`L90–L160`) | `on_start_search`, `_run_background_search`, `_process_search_queue` | Recommended (`resolve_legacy_symbol` for `SearchOptions`/`StoryDocument`/`Record` if patched, or direct `core` import) |
| `SCRIPT_DIR` | `misora.py:L49` (`Path(__file__).resolve().parent`) | `_get_project_display_path` (`L9601`) | **YES** (`resolve_legacy_symbol("SCRIPT_DIR", _DEFAULT_SCRIPT_DIR)`) |
| `_put_queue_cancellable` | `misora.py:L215–L234` | `_run_background_search` (`L9174, L9216, L9226`) | **YES** (`resolve_legacy_callable("_put_queue_cancellable", _fallback_put_queue_cancellable)`) |

**Subset B — Additional Free Globals Referenced ONLY by Kept Replace Kernel Methods (`_replace_box_preserving_segments`, `_confirm_closed_files_for_op`, `on_replace_next`, `on_replace_all`):**
| Symbol | Canonical Origin in `misora.py` | Referencing Methods |
|---|---|---|
| `os`, `shutil` | `import os` (`L20`), `import shutil` (`L23`) | `on_replace_all` |
| `Set` | `from typing import Set` (`L35`) | `on_replace_all` |
| `BoxEditDelta`, `BulkFileDelta`, `PlainTextDelta` | `core` (`L93–L94` / `L133–L134`) | `_confirm_closed_files_for_op`, `on_replace_next`, `on_replace_all` |
| `ProjectSearchEngine` | `core` (`L94` / `L134`) | `on_replace_next`, `on_replace_all` |
| `dispose_unity_env`, `game_to_xuat`, `load_bundle_story`, `read_text_file_strictly`, `save_bundle_story` | `core` (`L95–L156`) | `_replace_box_preserving_segments`, `on_replace_all` |
| `_get_box_uid` | `misora.py:L317` | `on_replace_all` |
| `make_collision_resistant_backup_path` | `misora.py:L286` | `on_replace_all` |
| `write_atomic_utf8` | `misora.py:L275` | `on_replace_all` |

### 3.2 Tk Variables (`tk.*Var`) Audit
- **Created inside candidate methods:** **NONE** (`0` `StringVar`/`BooleanVar`/`IntVar`/`DoubleVar` instantiations inside any candidate method).
- **Referenced inside candidate methods** (all created in `MisoraApp.__init__` / `ChromeMixin` with `master=self`, and all present in `MisoraApp._TK_VAR_ATTRS` at `L987–L998` and cleared in `_teardown_app_resources()` at `L1145–L1147`):
  - `search_var` (`ChromeMixin._build_search_bar:662`, `master=self`, in `_TK_VAR_ATTRS:L997`)
  - `replace_var` (`ChromeMixin._build_search_bar:701`, `master=self`, in `_TK_VAR_ATTRS:L997`)
  - `scope_var` (`ChromeMixin._build_search_bar:756`, `master=self`, in `_TK_VAR_ATTRS:L997`)
  - `folder_path_var` (`ChromeMixin._build_search_bar:786`, `master=self`, in `_TK_VAR_ATTRS:L992`)
  - `var_case` (`ChromeMixin._build_search_bar:735`, `master=self`, in `_TK_VAR_ATTRS:L991`)
  - `var_regex` (`ChromeMixin._build_search_bar:736`, `master=self`, in `_TK_VAR_ATTRS:L991`)
  - `var_ignore_ws` (`ChromeMixin._build_search_bar:737`, `master=self`, in `_TK_VAR_ATTRS:L991`)
  - `var_inc_bundles` (`ChromeMixin._build_search_bar:738`, `master=self`, in `_TK_VAR_ATTRS:L992`)
  - `var_inc_text` (`ChromeMixin._build_search_bar:739`, `master=self`, in `_TK_VAR_ATTRS:L992`)
  - `var_continuous_view` (`ChromeMixin._build_menu:219`, `master=self`, in `_TK_VAR_ATTRS:L989`)
  - `var_preview_compiled` (`ChromeMixin._build_menu:220`, `master=self`, in `_TK_VAR_ATTRS:L989`)

### 3.3 Timers, Queues, Threads & Teardown Cross-Check
| Resource / Attribute | Created / Scheduled | Cancelled / Teardown in `misora.py` |
|---|---|---|
| `self.search_queue` | `MisoraApp.__init__:L645` (`queue.Queue(maxsize=2048)`) | Drained/ignored on `_destroyed` / cancel |
| `self._search_cancel_event` | `MisoraApp.__init__:L646` & `on_start_search:L9037` (`threading.Event()`) | `_teardown_app_resources:L1021–L1023` (`.set()`) |
| `self.search_cancel_flag` | `MisoraApp.__init__:L647` (`False`) | `_teardown_app_resources:L1020` (`= True`) |
| `self._search_thread` | `on_start_search:L9106–L9112` (`threading.Thread(..., daemon=True)`) | Cooperative cancellation via `_search_cancel_event` & `_destroyed` |
| `self._search_poll_job` | `on_start_search:L9115` (`self.after(100, self._process_search_queue)`), `_process_search_queue:L9341` (`self.after(100, self._process_search_queue)`) | `_on_app_exit:L956–L963` (`after info` sweep) & `_teardown_app_resources:L1033–L1060` (both `after info` sweep and explicit `job_attr == "_search_poll_job"` `after_cancel`) |
| `_live_search_after_id` | *Does not exist in `misora.py`* | N/A |
| `after_idle` calls in candidate methods | **None (`0`)** | N/A |

### 3.4 `self.<attr>` Reads/Writes, Outbound `self.*` Calls & Inbound Callers

- **`self.<attr>` Writes (Recommended 20-Method Extraction):**
  `_is_searching`, `_search_bar_visible`, `_search_cancel_event`, `_search_poll_job`, `_search_seq`, `_search_thread`, `_selected_result_idx`, `_syncing_folder_path_var`, `active_search_options`, `bepinex_project_folder`, `current_box_idx`, `is_box0_active`, `project_folder`, `search_cancel_flag`, `selected_search_folder`.
  *(If Replace kernel methods were included, also writes: `_locked_box_uids`, `_modified_box_uids`, `_modified_boxes` [via `.add()`], `_original_jp_by_uid`, `_plain_text_content`, `current_doc`, `current_text_obj`, `current_unity_env`, `is_dirty`.)*

- **`self.<attr>` Non-Call Reads (Recommended 20-Method Extraction):**
  `_file_group_lookup`, `_process_search_queue`, `_progress_mgr`, `_result_idx_to_line`, `_result_line_map`, `_run_background_search`, `_search_cancel_event`, `_search_seq`, `_search_thread`, `_selected_result_idx`, `active_search_results`, `btn_browse_search_folder`, `btn_cancel`, `btn_find`, `current_doc`, `current_file_path`, `entry_box0_subtitle`, `entry_box0_title`, `entry_speaker`, `folder_path_entry`, `folder_path_var`, `h_paned`, `lbl_results_title`, `lbl_status`, `logger`, `open_documents`, `progress_bar`, `scope_var`, `search_engine`, `search_entry`, `search_file_groups`, `search_frame`, `search_queue`, `search_var`, `selected_search_folder`, `txt_box0_summary`, `txt_continuous`, `txt_dialogue`, `txt_results`, `var_case`, `var_continuous_view`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `var_preview_compiled`, `var_regex`, `xuat_search_roots`.

- **Outbound `self.<method>()` Calls (Recommended 20-Method Extraction → `MisoraApp` / Other Mixins):**
  - `MisoraApp`: `_flush_quick_edit_session`, `_highlight_dialogue_matches`, `_save_user_prefs`, `_set_project_folder`, `_update_views`, `after`, `open_file`, `winfo_exists`
  - `ChromeMixin`: `_hide_replace_row`, `_show_replace_row`, `show_toast`
  - `AllScriptViewMixin`: `_focus_continuous_box`, `_highlight_continuous_matches`
  - `PanelsMixin`: `_switch_dock_tab`
  - `ShellIntegrationMixin`: `on_open_folder`
  - Internal to `SearchReplaceMixin`: `_apply_compiled_replacement`, `_get_project_display_path`, `_render_search_results`, `_reset_search_results_state`, `_resolve_project_search_roots`, `_select_result_index`, `_sync_scope_widgets`, `on_browse_project_folder`, `on_show_find`.

- **Inbound Callers into `SearchReplaceMixin`:**
  - `misora.py`:
    - `L2083, L2094, L2121, L2133` (`_process_opened_folder` → `_sync_scope_widgets`)
    - `L3664, L3673` (`_on_misora_shortcut` → `on_show_replace`, `on_show_find`)
    - `L3953, L3958, L3963` (`_on_ctrl_h`, `_on_ctrl_f`, `_on_ctrl_shift_f` → `on_show_replace`, `on_show_find`, `on_show_find_in_files`)
    - `L11853, L11884` (`open_project` → `_sync_scope_widgets`)
  - `ui/mixins/chrome.py` (`ChromeMixin`):
    - `L362–L366` (Search menu → `on_show_find`, `on_show_find_in_files`, `on_show_replace`, `on_clear_search`)
    - `L679, L684, L687, L781, L787, L801, L805` (`_build_search_bar` → `on_start_search`, `on_cancel_search`, `on_browse_scope_path`, `_on_folder_path_var_trace`, `_sync_scope_widgets`; note `L718, L722, L723` call kept `on_replace_next` / `on_replace_all`, and `L758, L762, L766` bind `_sync_scope_widgets`)
  - `ui/mixins/panels.py` (`PanelsMixin`):
    - `L56` (`btn_tab_search` double-click → `on_show_find`)
    - `L99` (`btn_clear_res` → `on_clear_search`)
    - `L162, L164, L165` (`txt_results` → `_on_results_click`, `_on_results_step`)
  - `ui/mixins/shell_integration.py` (`ShellIntegrationMixin`):
    - `L807, L814, L821` (`on_open_paths_dialog` → `_get_project_display_path`)

---

## 4. Exhaustive `tests/` Seam & AST-Loader Inventory

### 4.1 AST / `inspect.getsource` / Source-Reading Tests Touching `misora.py`
1. **`tests/test_mod_10_ui_mixins_all_script_view_extract.py:90,94` — BREAKS IF `_highlight_dialogue_matches` IS MOVED:**
   - Asserts `self.assertIn("_highlight_dialogue_matches", misora.MisoraApp.__dict__)` and `self.assertNotIn("_highlight_dialogue_matches", AllScriptViewMixin.__dict__)`.
   - **Disposition:** Keep `_highlight_dialogue_matches` in `misora.py` (recommended), so MOD-10 tests stay 100% untouched.
2. **`tests/test_mod_06_ui_mixins_chrome_extract.py:234–247` (`test_04`)**:
   - Reads `misora.py` via `ast.parse` to check `_teardown_app_resources` references `TK_VARS`. Moving Search/Replace methods out of `misora.py` does **not** break this (since `_TK_VAR_ATTRS` and `_teardown_app_resources` remain in `misora.py`).
3. **`tests/test_mod_07_ui_mixins_panels_extract.py`, `test_mod_08`, `test_mod_09`, `test_mod_11`, `test_mod_12`**:
   - Parse `misora.py` for `_teardown_app_resources` / their own `EXCLUDED` lists and run `tools/generate_symbol_index.py` on temp trees. None of the 20 Search/Replace extraction candidates appear in any `EXCLUDED` list of `test_mod_06..12`.
4. **`tests/test_p3_s11_mtl_threading.py:100–139` (`test_probe_1_bug27_zero_after_idle_in_async_paths`)**:
   - Only inspects `on_translate_current_box`, `_on_test_connection`, `_on_translate`, `_on_fetch_all`. Unaffected.
5. **`tests/test_stab_w2_03_t08b1_narrow_reachability.py:309–327` (`test_06`)**:
   - Scans `misora.py` for `winfo_ismapped()` calls (`_redraw_pixel_rulers`). Unaffected (no `winfo_ismapped` in Search/Replace candidates).
6. **`tests/test_v15_s08_release_gate_stress.py:390–399` (`test_stress_5`)**:
   - Scans `misora.py`, `core/mtl_engine.py`, `assets/splash.py` for hardcoded version literals. Unaffected.
7. **`tests/test_v15_s11e_polish_splash_menu_tooltips.py:468`**:
   - Reads `misora.py` for `BoxReplace` icon wiring. Unaffected.

### 4.2 `mock.patch` / `patch.object` Targets Across `tests/*.py`
- **Targets on candidate methods:**
  - `tests/test_p3_s08_search_roots_focus.py:190`: `patch.object(self.app, "_run_background_search", side_effect=spy_background_search)` — safe under mixin inheritance (patched on instance `self.app`).
  - `tests/test_s6_threading_decoupling.py:113`: `patch.object(self.app, "_run_background_search", side_effect=spy_thread_target)` — safe.
  - `tests/test_v15_s01_stability_remediation.py:131`: `patch.object(self.app, "_run_background_search", side_effect=spy_run)` — safe.
  - `tests/test_phase2_required.py:188`: `patch.object(self.app, "on_show_replace", return_value=None)` — safe.
- **Targets on module globals (`misora.<symbol>`) used by Search/Replace:**
  - `misora.messagebox.*` (`askyesno`, `askyesnocancel`, `showinfo`, `showwarning`, `showerror`): patched in `test_p3_s08`, `test_p3_s09`, `test_p3_s13`, `test_p3_s16`, `test_s2` (`misora_s2.messagebox`), `test_s5`, `test_s8b3`, `test_s9b`, `test_stab_w1_01`, `test_stab_w1_02`, `test_stab_w1_11`, `test_v15_s01`, `test_v15_s08`, etc. *(Because `misora.messagebox` is the `tkinter.messagebox` module object, both direct `from tkinter import messagebox` and `resolve_legacy_symbol("messagebox", messagebox)` observe attribute patches on `misora.messagebox.askyesno` etc. Using `resolve_legacy_symbol("messagebox", messagebox)` additionally protects against full module replacement.)*
  - `misora.load_bundle_story`, `misora.save_bundle_story`, `misora.dispose_unity_env`, `misora.read_text_file_strictly`, `misora.write_atomic_utf8`, `misora._get_box_uid`: patched in `test_p3_s09`, `test_s5`, `test_s9b`, `test_stab_w1_01`, `test_stab_w1_02`, `test_stab_w1_11`. Keeping `on_replace_all` / `on_replace_next` / `_replace_box_preserving_segments` in `misora.py` leaves every one of these patch targets untouched!

### 4.3 Direct Mentions of Candidate Methods & Search/Replace Attributes Across `tests/*.py`
- `tests/test_misora_core.py:231` (`selected_search_folder` — also uses `storydata_1001005.unity3d`)
- `tests/test_misora_ui_integration.py:58,77,81,86,91,148,153,156,169,367–369` (`_sync_scope_widgets`, `selected_search_folder`, `active_search_results`, `_selected_result_idx`, `_select_result_index` — also uses `storydata_1001005.unity3d` in `test_17`)
- `tests/test_mod_04_ui_dialogs_mtl_extract.py:55,62` (`_put_queue_cancellable`)
- `tests/test_mod_06_ui_mixins_chrome_extract.py:28,36–37,162,191–193,205–206` (`_build_search_bar`, `_show_replace_row`, `_hide_replace_row`, `_hide_search_bar`, `_replace_row_visible`, TkVars)
- `tests/test_mod_10_ui_mixins_all_script_view_extract.py:90` (`_highlight_dialogue_matches` in `MisoraApp.__dict__`)
- `tests/test_mod_11_ui_mixins_shell_integration_extract.py:56` (`on_open_selected_search_folder`)
- `tests/test_p3_s08_search_roots_focus.py` (`on_start_search`, `_run_background_search`, `_process_search_queue`, `_resolve_project_search_roots`, `_on_folder_path_var_trace`, `_select_result_index`, `_search_seq`, `_search_thread`, `search_queue`, `active_search_results`, `_result_idx_to_line`)
- `tests/test_p3_s09_replace_all_backups.py` (`on_replace_next`, `on_replace_all`, `_apply_compiled_replacement`, `selected_search_folder`)
- `tests/test_p3_s13_ribbon_shortcuts.py:216,281` (`on_show_replace`, `_on_ctrl_h`)
- `tests/test_p3_s14_toolbar_search_ui.py:71,129–159` (`on_show_replace`, `selected_search_folder`, `_sync_scope_widgets`)
- `tests/test_p3_s16_misora_workspace.py:124` (`_sync_scope_widgets`)
- `tests/test_phase2_required.py:186–189` (`on_show_replace` — file also uses `storydata_1001005.unity3d`)
- `tests/test_phase5_mtl_security_preview.py:227` (`on_replace_all`)
- `tests/test_s2_dirty_contract.py:495–503` (`on_replace_next` — file also uses `storydata_1001005.unity3d`)
- `tests/test_s4_view_model_sync.py:240` (`_highlight_dialogue_matches`)
- `tests/test_s5_bulk_replace_safety.py:118,272–328` (`MisoraApp.on_replace_all.__get__(app)`, `selected_search_folder`)
- `tests/test_s6_threading_decoupling.py:113–146` (`on_start_search`, `_run_background_search`, `search_queue`)
- `tests/test_s8b2_memory_guards.py:169–196` (`on_replace_all`, `selected_search_folder` — file also uses `storydata_1001005.unity3d`)
- `tests/test_s8b3_encoding_detection.py:191–228` (`on_replace_all`, `selected_search_folder`)
- `tests/test_s9b_replace_all_bundle_safety.py:85,128` (`on_replace_all` — file also uses `storydata_1001005.unity3d`)
- `tests/test_stab_w1_01_multifile_replace_safety.py` (`on_replace_all`)
- `tests/test_stab_w1_02_singlefile_replace_undo.py` (`on_replace_all`)
- `tests/test_stab_w1_11_bundle_external_fingerprint.py:196,730,750` (`selected_search_folder`, `on_replace_all`)
- `tests/test_v15_s01_stability_remediation.py:107–192` (`on_start_search`, `on_cancel_search`, `_run_background_search`, `search_queue`, `_search_cancel_event`, `_search_thread`)
- `tests/test_v15_s04_layout_drawer_controls.py:288,298` (`_search_bar_visible`)
- `tests/test_v15_s08_release_gate_stress.py:154–188` (`on_start_search`, `on_cancel_search`, `_search_thread`, `search_queue`)
- `tests/test_v15_s11e_polish_splash_menu_tooltips.py:627–629` (search bar widget attributes)

### 4.4 Recommended Targeted `tests.*` Suites for the Future `MOD-13` Windows Gate
*(Excludes all 8 suites referencing `storydata_1001005.unity3d`: `test_misora_core`, `test_misora_ui_integration`, `test_phase1_manual_verification`, `test_phase2_required`, `test_s1_open_file_safety`, `test_s2_dirty_contract`, `test_s8b2_memory_guards`, `test_s9b_replace_all_bundle_safety`. Split into 4 isolated sub-batches to stay well under the Windows GDI handle/bitmap ceiling.)*

- **Batch 1 — All Existing Mixin/Module Extraction Suites + New MOD-13 Suite (`13` suites, `~67` tests):**
  `tests.test_mod_01_ui_foundation_extract`, `tests.test_mod_02_ui_widgets_extract`, `tests.test_mod_03_ui_dialogs_common_extract`, `tests.test_mod_04_ui_dialogs_mtl_extract`, `tests.test_mod_05_ui_dialogs_xuat_extract`, `tests.test_mod_06_ui_mixins_chrome_extract`, `tests.test_mod_07_ui_mixins_panels_extract`, `tests.test_mod_08_ui_mixins_side_drawer_extract`, `tests.test_mod_09_ui_mixins_speaker_autocomplete_extract`, `tests.test_mod_10_ui_mixins_all_script_view_extract`, `tests.test_mod_11_ui_mixins_shell_integration_extract`, `tests.test_mod_12_ui_mixins_mtl_drawer_extract`, plus future `tests.test_mod_13_ui_mixins_search_replace_extract`.
- **Batch 2 — Search, Threading, Scope, Shortcuts & UI Layout (`7` suites, `49` tests):**
  `tests.test_p3_s08_search_roots_focus` (`6`), `tests.test_p3_s13_ribbon_shortcuts` (`4`), `tests.test_p3_s14_toolbar_search_ui` (`5`), `tests.test_s6_threading_decoupling` (`8`), `tests.test_v15_s01_stability_remediation` (`11`), `tests.test_v15_s04_layout_drawer_controls` (`8`), `tests.test_phase5_mtl_security_preview` (`7`).
- **Batch 3 — Replace Safety, Encoding, Undo & Workspace (`6` suites, `46` tests):**
  `tests.test_p3_s09_replace_all_backups` (`9`), `tests.test_p3_s16_misora_workspace` (`4`), `tests.test_s5_bulk_replace_safety` (`8`), `tests.test_s8b3_encoding_detection` (`10`), `tests.test_stab_w1_01_multifile_replace_safety` (`8`), `tests.test_stab_w1_02_singlefile_replace_undo` (`7`).
- **Batch 4 — View-Model Sync, Fingerprints, Hygiene & Stress (`4` suites, `35` tests):**
  `tests.test_s4_view_model_sync` (`14`), `tests.test_stab_w1_11_bundle_external_fingerprint` (`8`), `tests.test_v15_s08_release_gate_stress` (`8`), `tests.test_p3_s02_hygiene` (`5`).

*(Also include BOM-safe `compile()` + `ast`/`symtable` check and `py -3.12 -B tools/generate_symbol_index.py` regeneration + `--check` after PR edits.)*

---

## 5. Final Hygiene Verification

- `pre_pyc_count` == `post_pyc_count` (`145 == 145`).
- `git status --short --untracked-files=all` inside `D:\Misora-Editor` is completely empty (`0` modified, `0` untracked files).
