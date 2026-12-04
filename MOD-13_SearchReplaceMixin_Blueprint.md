# MOD-13 Pre-PR Blueprint & Seam Inventory (`ui/mixins/search_replace.py` — `SearchReplaceMixin`)

**Repository:** `D:\Misora-Editor`  
**Branch / HEAD:** `main` @ `6361dd42e4b7bb0b8a00b2d08f83decbd769c0a8`  
**Version:** `1.4.15.31` (`__init__.__version__`)  
**Mode:** Strictly Read-Only Audit (`py -3.12 -B`)  

---

## 1. Preflight Check

| Check | Result |
| :--- | :--- |
| `git rev-parse HEAD` | `6361dd42e4b7bb0b8a00b2d08f83decbd769c0a8` |
| `git branch --show-current` | `main` |
| `git status --short --untracked-files=all` | *(empty — clean working tree)* |
| `__init__.__version__` | `1.4.15.31` |
| `pre_pyc_count` | `145` |
| `misora.py` line count | `12,518` lines |

---

## 2. Exact Candidate Inventory in `MisoraApp` (`misora.py`)

### 2.1 Candidate Methods (18 methods, 1,403 total lines)

| Method | Lines | Count | Signature | Prev / Next | Disposition |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `_resolve_project_search_roots` | 2171–2206 | 36L | `(self, proj_dir: Optional[Path])` | `_resolve_xuat_text_root` / `_detect_environment` | **EXTRACT** (only called by `on_start_search` at L9030) |
| `on_start_search` | 8971–9115 | 145L | `(self)` | `on_reload` / `_reset_search_results_state` | **EXTRACT** |
| `_reset_search_results_state` | 9117–9127 | 11L | `(self)` | `on_start_search` / `on_cancel_search` | **EXTRACT** |
| `on_cancel_search` | 9129–9139 | 11L | `(self)` | `_reset_search_results_state` / `_run_background_search` | **EXTRACT** |
| `_run_background_search` | 9141–9231 | 91L | `(self, paths: List[Path], options: SearchOptions, mem_docs: Optional[Dict[Path, Any]]=None, search_seq: int=1, skip_paths: Optional[set]=None, initial_skipped: Optional[List[Tuple[Path, str]]]=None, cancel_event: Optional[threading.Event]=None)` | `on_cancel_search` / `_process_search_queue` | **EXTRACT** |
| `_process_search_queue` | 9233–9343 | 111L | `(self)` | `_run_background_search` / `_render_search_results` | **EXTRACT** |
| `_render_search_results` | 9345–9406 | 62L | `(self)` | `_process_search_queue` / `_on_results_click` | **EXTRACT** |
| `_on_results_click` | 9408–9425 | 18L | `(self, event: tk.Event)` | `_render_search_results` / `_on_results_step` | **EXTRACT** |
| `_on_results_step` | 9427–9438 | 12L | `(self, delta: int)` | `_on_results_click` / `_select_result_index` | **EXTRACT** |
| `_select_result_index` | 9440–9526 | 87L | `(self, idx: int, jump: bool=True)` | `_on_results_step` / `on_clear_search` | **EXTRACT** |
| `on_clear_search` | 9528–9536 | 9L | `(self)` | `_select_result_index` / `on_open_file` | **EXTRACT** |
| `on_show_find` | 9680–9689 | 10L | `(self)` | `on_browse_project_folder` / `on_show_find_in_files` | **EXTRACT** |
| `on_show_find_in_files` | 9691–9693 | 3L | `(self)` | `on_show_find` / `on_show_replace` | **EXTRACT** |
| `on_show_replace` | 9695–9703 | 9L | `(self)` | `on_show_find_in_files` / `_apply_compiled_replacement` | **EXTRACT** |
| `_apply_compiled_replacement` | 9706–9751 | 46L | `(self, text: str, matcher: Callable[[str], List[Any]], replacement: str, is_regex: bool=False, ignore_ws: bool=False, count: int=0, regex_pattern: Optional[re.Pattern]=None)` | `on_show_replace` / `_replace_box_preserving_segments` | **EXTRACT** |
| `_replace_box_preserving_segments` | 9753–9821 | 69L | `(self, doc: Any, box_index: int, matcher: Callable[[str], List[Any]], replace_text: str, is_regex: bool=False, ignore_ws: bool=False, regex_pattern: Optional[re.Pattern]=None)` | `_apply_compiled_replacement` / `_confirm_closed_files_for_op` | **EXTRACT** (or KEEP if keeping `on_replace_all` in `misora.py`) |
| `on_replace_next` | 9863–9978 | 116L | `(self)` | `_confirm_closed_files_for_op` / `on_replace_all` | **EXTRACT** |
| `on_replace_all` | 9980–10611 | 632L | `(self)` | `on_replace_next` / `_restore_failed_undo_op` | **EXTRACT** (see Boundary Audit below) |

*(Note: `_confirm_closed_files_for_op` at L9823–9861 is an undo/redo helper and stays in `misora.py`.)*

### 2.2 Kernel, AST/Undo & Threading Boundary Audit
- **Threading & Queue:** `on_start_search`, `on_cancel_search`, `_run_background_search`, and `_process_search_queue` manage `self._search_thread`, `self._search_cancel_event` (`threading.Event`), `self.search_cancel_flag`, `self._search_seq`, `self.search_queue` (bounded `queue.Queue`), and `self._search_poll_job` (`self.after(100, self._process_search_queue)`). Worker threads never call Tkinter APIs.
- **Undo / Model / Disk Mutation:**
  - `on_replace_next` and `on_replace_all` mutate `current_doc.inject_box`, record `BoxEditDelta`, `PlainTextDelta`, and `BulkFileDelta` onto `self.undo_journal` (`begin_batch` / `end_batch`), update `self._modified_box_uids`, check `self.is_box_locked(...)`, and (in `on_replace_all`) mutate `open_documents` bundle entries and write `.unity3d` / `.txt` files on disk with `make_collision_resistant_backup_path`.
  - **Recommendation:** All 18 methods have zero `super()` calls and zero name collisions with existing mixins (`ChromeMixin`, `PanelsMixin`, `SideDrawerMixin`, `SpeakerAutocompleteMixin`, `AllScriptViewMixin`, `ShellIntegrationMixin`, `MtlDrawerMixin`) or `tk.Tk`/`tk.Misc`/`tk.Wm`. Full extraction into `SearchReplaceMixin` is clean; alternatively, `on_replace_all` (632L) + `_replace_box_preserving_segments` (69L) can be kept in `misora.py` if you prefer to keep heavy disk/bundle/undo-journal mutations in `misora.py`.

---

## 3. Free-Global, Import, Timer & State Dependency Map

### 3.1 Free Globals Referenced
- **Stdlib:** `os`, `queue`, `re`, `shutil`, `threading`, `inspect`, `Path` (`pathlib`), `Any`, `Callable`, `Dict`, `List`, `Optional`, `Set`, `Tuple` (`typing`), `tk` (`tkinter`), `filedialog`, `messagebox` (`tkinter`).
- **Core / Misora:** `BoxEditDelta`, `BulkFileDelta`, `PlainTextDelta`, `ProjectSearchEngine`, `Record`, `SearchOptions`, `SearchResult`, `StoryDocument`, `dispose_unity_env`, `game_to_xuat`, `load_bundle_story`, `read_text_file_strictly`, `save_bundle_story`, `_get_box_uid` (L317), `_put_queue_cancellable` (L215), `make_collision_resistant_backup_path` (L286), `write_atomic_utf8` (L275).

### 3.2 Tk Variables & Timers
- **Tk Variables (`MisoraApp._TK_VAR_ATTRS`):** `search_var`, `replace_var`, `scope_var`, `var_case`, `var_regex`, `var_ignore_ws`, `var_inc_bundles`, `var_inc_text`, `folder_path_var`, `var_continuous_view`, `var_preview_compiled`. None are created inside the candidate methods (all are created in `MisoraApp.__init__` / `ChromeMixin` and registered in `_TK_VAR_ATTRS`).
- **Timers / Threads:**
  - `on_start_search` (L9106): `threading.Thread(...)`
  - `on_start_search` (L9115): `self._search_poll_job = self.after(100, self._process_search_queue)`
  - `_process_search_queue` (L9341): `self._search_poll_job = self.after(100, self._process_search_queue)`
  - `_teardown_app_resources()` / `_on_app_exit()` already cancel `_search_poll_job` and set `_search_cancel_event`.

### 3.3 `self.<attr>` Writes, Outbound Calls & Inbound Callers
- **Writes:** `_is_searching`, `_locked_box_uids`, `_modified_box_uids`, `_original_jp_by_uid`, `_plain_text_content`, `_search_bar_visible`, `_search_cancel_event`, `_search_poll_job`, `_search_seq`, `_search_thread`, `_selected_result_idx`, `active_search_options`, `current_box_idx`, `current_doc`, `current_text_obj`, `current_unity_env`, `is_box0_active`, `is_dirty`, `search_cancel_flag`, `selected_search_folder`.
- **Outbound `self.*` calls:** `_box_structural_signature`, `_dirty_state_changed`, `_extract_or_compute_bundle_fingerprint`, `_find_open_doc_key`, `_flush_quick_edit_session`, `_focus_continuous_box`, `_get_backup_dir`, `_hide_replace_row`, `_highlight_continuous_matches`, `_highlight_dialogue_matches`, `_mark_document_dirty`, `_prune_document_caches`, `_record_saved_checkpoint`, `_resync_box_indices_from_uids`, `_save_active_document_state`, `_set_project_folder`, `_show_replace_row`, `_snapshot_and_remap_doc_metadata`, `_switch_dock_tab`, `_sync_scope_widgets`, `_update_views`, `after`, `is_box_locked`, `open_file`, `set_status`, `show_toast`, `winfo_exists`.
- **Inbound callers:**
  - `misora.py`: L3664, L3673, L3953, L3958, L3963 (keyboard shortcuts / command bindings).
  - `ui/mixins/chrome.py`: L362–366 (Search menu), L679, L684, L687, L718, L722, L723, L801 (Find/Replace bar buttons & `<Return>` bindings).
  - `ui/mixins/panels.py`: L56 (`btn_tab_search` double-click), L99 (`btn_clear_res`), L162, L164, L165 (`txt_results` click & `<Up>`/`<Down>` bindings).

---

## 4. `tests/` Seam & AST-Loader Inventory

- **AST / `inspect.getsource` tests:** Only `test_mod_04`..`test_mod_12` use `ast.parse` on their own mixin/dialog files and `misora.py` to verify extraction hygiene; none of them assert that Search/Replace methods remain in `misora.py`.
- **`mock.patch` targets:** `tests/` patches `misora.messagebox.*` and `misora.filedialog.*` via `patch.object(misora.messagebox, ...)` / `patch.object(misora.filedialog, ...)`, which mutates the underlying `tkinter.messagebox` / `tkinter.filedialog` module objects and remains compatible with `ui/mixins/search_replace.py`.
- **Direct test coverage:**
  - `tests.test_misora_ui_integration`
  - `tests.test_p3_s08_search_roots_focus`
  - `tests.test_p3_s09_replace_all_backups`
  - `tests.test_stab_w1_01_multifile_replace_safety`
  - `tests.test_stab_w1_02_singlefile_replace_undo`
  - `tests.test_stab_w1_11_bundle_external_fingerprint`
  - `tests.test_v15_s01_stability_remediation`
  - `tests.test_v15_s08_release_gate_stress`

---

## 5. Final Hygiene Check

- `post_pyc_count == pre_pyc_count == 145`
- `git status --short --untracked-files=all` is empty.
