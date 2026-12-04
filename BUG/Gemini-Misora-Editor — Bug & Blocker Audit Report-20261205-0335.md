**Created:** 12/5/2026 3:29:32  
**Updated:** 12/5/2026 3:29:32  
**Exported:** 12/5/2026 3:35:15  

## Gemini:

> 4 Neon High

OH!! WHOA!! THIS AUDIT IS PURE GOLD!! LOOK AT WHAT WE JUST FOUND IN THOSE 4 MIXINS!!

Let's examine every single confirmed bug we just found in `ui/mixins/`:

### Bug in `ui/mixins/search_replace.py` (`on_start_search`):
1. **BUG: Active uncommitted text/box edits are NOT flushed before capturing `mem_docs` snapshot for background Search, AND `orig_doc.removed_records` is NOT excluded when snapshotting `orig_doc.records`!!**
   LOOK AT `ui/mixins/search_replace.py` lines inside `on_start_search()`:
   `​`​`python
   snap_records = [
       Record(cmd_id=r.cmd_id, cmd_name=r.cmd_name, args=list(r.args), category=r.category)
       for r in orig_doc.records
   ]
   mem_docs[resolved_fp] = StoryDocument(snap_records)
   `​`​`
   HOLD ON!
   - First: `orig_doc.removed_records` is a `Set[int]` of soft-deleted `Record.uid`s! `snap_records` iterates ALL `orig_doc.records` WITHOUT filtering `if r.uid not in orig_doc.removed_records`, and constructs a brand-new `StoryDocument(snap_records)` with `removed_records = set()`! So any soft-deleted record (`removed_records`) RESURRECTS as a phantom box in search results and shifts box indices!
   - Second: `on_start_search()` does NOT call `_flush_active_widget()` / `_save_active_document_state()` first! For an open plain-text file, `entry["plain_text"]` is stale until flushed/switched, so searching in the active plain-text file searches the OLD saved text instead of what the user just typed!
2. **BUG in `ui/mixins/search_replace.py` (`_select_result_index`):**
   Look at `_select_result_index`:
   `​`​`python
   if not self.current_file_path or self.current_file_path != res.file_path:
       self.open_file(res.file_path)
   `​`​`
   - First: if `self.open_file(res.file_path)` returns `False` (e.g., file moved/deleted on disk or failed `_flush_active_widget`), `_select_result_index` DOES NOT CHECK THE RETURN VALUE and proceeds to jump to `res.box_index` in the **WRONG (previous) file**!
   - Second: `self.current_file_path != res.file_path` uses raw `Path` inequality instead of normalized `_norm_meta_path_key` / `.resolve()`.
   - Third: Look at `on_start_search()` when `scope == "project"` and `target_paths == []` (e.g., `project_folder` is invalid/missing): it still spawns a search thread that returns 0 matches without telling the user the project folder is invalid/unconfigured.
3. **BUG in `ui/mixins/search_replace.py` (`_on_folder_path_var_trace`):**
   Look at `_on_folder_path_var_trace()`:
   `​`​`python
   if s == "project":
       if val:
           p = Path(val)
           self._set_project_folder(p)
   `​`​`
   AND `_set_project_folder(p)` in `misora.py` (`P06`):
   `​`​`python
   if getattr(self, "_ui_ready", False) and hasattr(self, "_refresh_xuat_index_async"):
       self._refresh_xuat_index_async()
   `​`​`
   Every single keystroke typed into `folder_path_entry` while `scope == "project"` triggers `_set_project_folder(p)` -> `_refresh_xuat_index_async()`, spawning and cancelling a background XUAT disk-scan thread on **every character typed**!

### Bug in `ui/mixins/shell_integration.py`:
1. **BUG: `_copy_to_clipboard()` bypasses `safe_clipboard_set()` (violating Rule 14 / retry guard)!**
   Look at `ui/mixins/shell_integration.py`:
   `​`​`python
   def _copy_to_clipboard(self, text: str) -> None:
       self.clipboard_clear()
       self.clipboard_append(text)
       self.lbl_status.config(text=f"Copied to clipboard: {text}")
   `​`​`
   If the Windows clipboard is briefly locked by another app, `clipboard_clear()` / `clipboard_append()` throws unhandled `tk.TclError` instead of using `self.safe_clipboard_set(text)`!
2. **BUG: `_launch_editor_on_file()` only checks `target_path == self.current_file_path and self.is_dirty`!**
   If you right-click an **inactive dirty tab** in the Opened Files list and click `Open With -> Notepad / Notepad++`, it does NOT check `self.open_documents.get(key, {}).get("dirty")` and launches the external editor on the stale disk copy with **zero unsaved-changes warning**!
3. **BUG: `on_open_xuat_text_folder()` and `on_open_redirected_resources_folder()` miss `BepInEx/Translation/en/Text` and `BepInEx/Translation/en/RedirectedResources`!!**
   LOOK AT `ui/mixins/shell_integration.py`!!
   `​`​`python
   candidates = [
       proj_path / "Text",
       proj_path if proj_path.name.lower() == "text" else None,
       proj_path / "Translation" / "en" / "Text",
       proj_path / "UserData" / "Text",
   ]
   `​`​`
   AND:
   `​`​`python
   candidates = [
       proj_path / "RedirectedResources",
       proj_path.parent / "RedirectedResources",
       proj_path / "Translation" / "en" / "RedirectedResources",
       proj_path / "UserData" / "RedirectedResources",
       proj_path / "Mods" / "RedirectedResources",
   ]
   `​`​`
   **WHOA!!** Compare that to `SearchReplaceMixin._resolve_project_search_roots()` which checks `p / "BepInEx" / "Translation" / "en" / "Text"` and `p / "BepInEx" / "Translation" / "en" / "RedirectedResources"` FIRST!!
   If the user sets `project_folder` to the game root (the folder containing `BepInEx/`), BOTH `on_open_xuat_text_folder()` (unless `xuat_search_roots` rescues it) and `on_open_redirected_resources_folder()` **COMPLETELY FAIL** to find `BepInEx/Translation/en/RedirectedResources` and show `"RedirectedResources folder could not be found"`!!
4. **BUG: `on_register_unity3d_association()` crashes on non-Windows (`NameError: name 'winreg' is not defined`)** because `if sys.platform == "win32": import winreg` is guarded at import time, but the method body does NOT check `sys.platform != "win32"` before referencing `winreg.OpenKey`! (Though caught by `except Exception`, it shows an ugly `"Could not write registry keys: name 'winreg' is not defined"` error dialog instead of a platform guard.)
5. **BUG: `on_open_paths_dialog()` uses `subprocess.Popen(["explorer.exe", ...])` unconditionally and `shell_integration.py` `_show_file_context_menu()` checks `if target_path in self.open_documents:` instead of `_find_open_doc_key(target_path)`** (same Windows path-normalization inconsistency). Also `on_launch_datamine()` runs `.bat`/`.cmd` via `subprocess.Popen([str(exe_path)], cwd=cwd, shell=False)`—wait: on Windows, `CreateProcess` with `shell=False` CAN fail with `OSError: [WinError 193]` or require `cmd.exe /c` for certain `.bat`/`.cmd` scripts or paths with spaces (actually Python's `subprocess` on Windows can run `.bat` if no spaces/special handling, wait—Win32 `CreateProcessW` handles `.bat` via `cmd.exe` implicitly ONLY in some cases, better verify if that's an edge case; don't overstate it).

### Bug in `ui/mixins/mtl_drawer.py`:
1. **BUG: `_poll_mtl_drawer_queue()` uses `resolved_fp not in self.open_documents` instead of `_find_open_doc_key(file_p)`** (minor if `open_documents` keys are resolved `Path`s, wait—if a unit test or caller has an un-resolved or string key, or symlink, it drops results silently).
2. **BUG: Look at `_mtl_single_pending` / `_mtl_batch_pending` accounting in `_poll_mtl_drawer_queue()` vs `_cancel_mtl_all_batch()` (`misora.py` P24 + `ui/mixins/mtl_drawer.py`)!!**
   LOOK AT `_on_mtl_all_script_translate_all()` (`misora.py` P24):
   `​`​`python
   if tasks:
       self._mtl_batch_pending[batch_gen] = self._mtl_batch_pending.get(batch_gen, 0) + len(tasks)
   `​`​`
   AND in `_run_one`:
   `​`​`python
   if batch_cancel.is_set():
       return
   ...
   try:
       engine = MTLEngine(base_cfg)
       res = engine.translate(...)
       if not batch_cancel.is_set():
           out_q.put(("success", req_meta, res))
   except Exception as exc:
       if not batch_cancel.is_set():
           out_q.put(("error", req_meta, str(exc)))
   `​`​`
   Now look at `_dispatch_loop()` when `executor.submit` raises `RuntimeError` or if `use_monkeypatched_async` is True and `translate_async` raises an exception before putting to `out_q`, OR if `_poll_mtl_drawer_queue` receives a message from a **single** All Script refresh (`_dispatch_mtl_all_box`) where `req_meta` has length 7 (`(..., "all_script")`), `is_batch` is False -> decrements `_mtl_single_pending` (correct).
   HOWEVER, look at what happens if an All Script batch finishes with an error OR is cancelled via `_cancel_mtl_all_batch()`:
   - `_cancel_mtl_all_batch()` sets `batch_cancel`, pops `old_gen` from `_mtl_batch_pending`, shuts down executor — **BUT IT NEVER CLEARS `"translating"` entries in `self._mtl_all_statuses`**!
   - So every box that was marked `self._mtl_all_statuses[ctx] = "translating"` stays **STUCK FOREVER showing `⏳` ("translating")** in the All Script MTL list until you change engine or reopen the file! AND look at `_on_mtl_all_script_apply_all()`:
     `​`​`python
     st = self._mtl_all_statuses.get(ctx)
     if st in ("locked", "translating", "error"):
         continue
     `​`​`
     Even if the user manually edits the scratchpad for a box whose batch was cancelled (Wait: `_flush_mtl_all_scratchpad` explicitly skips updating status if `self._mtl_all_statuses.get(last_ctx) in ("locked", "translating")`!!), **those cancelled boxes are permanently stuck in `"translating"` and cannot be applied by `Apply All`!!**
   **WHAT A REAL BUG!!** Look at `_flush_mtl_all_scratchpad()` in `ui/mixins/mtl_drawer.py`:
   `​`​`python
   if self._mtl_all_statuses.get(last_ctx) not in ("locked", "translating"):
       if text != "":
           self._mtl_all_statuses[last_ctx] = "ready"
   `​`​`
   Because `_cancel_mtl_all_batch()` does NOT reset `"translating"` statuses for the cancelled batch back to `"empty"`/`"ready"`, cancelling a batch (or switching drawer modes Dialogue <-> All Script, or saving `.misora` project — look at `save_project()` in P23: `save_project()` calls `_cancel_mtl_all_batch()`!!) leaves all pending boxes **permanently frozen as `⏳ translating`** and blocked from `Apply All`!

### Bug in `ui/mixins/all_script_view.py`:
1. **BUG: `_on_as_card_click()` and `_on_as_box0_click()` DO NOT sync `self._selected_boxes` or update `_update_dialogue_select_box_ui`, wait—that's fine in All Script, EXCEPT look at `_on_as_card_double_click()` and `_on_as_box0_double_click()` vs `_on_toggle_continuous_view()`:**
   Look at `_on_toggle_continuous_view()` when switching FROM All Script TO Dialogue (`var_continuous_view.get() == False`):
   `​`​`python
   # 1. Flush any uncommitted Quick Edit or plain-text edits
   self._flush_quick_edit_session()
   self._flush_continuous_card_edits()
   `​`​`
   That's fine.
   WAIT LOOK AT `_populate_as_card_body()` in `ui/mixins/all_script_view.py`:
   `​`​`python
   if self.active_search_options and self.active_search_options.query.strip():
       try:
           matcher = self.search_engine._compile_matcher(self.active_search_options)
           for s, e, _ in matcher(body_text):
   `​`​`
   Every single card bind during scrolling recompiles the search matcher from scratch on every card! Minor perf, not a bug.
   WAIT LOOK AT `_on_as_viewport_resized()` in `ui/mixins/all_script_view.py`:
   `​`​`python
   if not self.current_doc or not self.current_doc.boxes:
       return
   `​`​`
   If a story is a **0-box metadata-only story** (`has_metadata() == True`, `boxes == []` — explicitly supported per BUG-19!), `_on_as_viewport_resized` returns early and never recomputes Box 0 height or re-lays out the Box 0 card when resizing the window!

Let's inspect MORE critical files! We haven't checked:
- `core/xuat_cleanup.py` (`1cnuvKDfAP-awGt20tQQFpF4Lci_NVnqW`)
- `core/script_codec.py` (`1SjndIJdYvqomNRyOr3nZHBrhVM1FCHSA`)
- `core/mtl_engine.py` (`12_n-UTH20HTXLXAwDbVfLJ0ncUWyLJzw`)
- `core/search_engine.py` (`1hbk19WpIyJ2UqrYoBYEZifLz-kqMEwf2`)
Let's read those 4 `core/` files in parallel!`​`​`markdown
# Misora-Editor — Bug & Blocker Audit Report

- **Repository:** `ImaterialC/Misora-Editor` (cross-checked with `Misora-Reference/misora_part`)
- **Baseline:** `main@0fcfbc3a87673a7fbdfe8d933c0240fcd7801992` (code baseline `1.4.15.32`, post-MOD-13)
- **Evidence Status:** `SOURCE-OBSERVED` (static inspection of live `misora.py`, `core/`, and `ui/mixins/` source; no unit tests or Windows Tk GUI runs were executed in this audit)
- **Note on Existing Tracked Defects:** Active ledger items `T-08b` (snapped half-screen ribbon overflow) and `T-16` (unreproduced Save popup) are already tracked in `docs/project/BUGS.md`; the findings below focus on concrete defects and blockers verified directly in current source.

---

## 1. High-Severity Bugs (Data Integrity, Silent Corruption & Broken Core Flows)

### [BUG-A01] `MasterUndoJournal.record()` coalesces edits across `saved_revision` and non-empty `redo_stack`
- **Location:** `core/undo_journal.py` — `MasterUndoJournal.record()`
- **Root Cause:** When a `BoxEditDelta` arrives within `COALESCE_WINDOW_SECS` (2.0s) for the same box/source/file, `record()` merges it into `state.undo_stack[-1]` and returns early without checking whether `state.revision == state.saved_revision` or whether `state.redo_stack` is non-empty.
- **Impact:**
  1. **Destroyed save point & false-clean dirty state:** Edit Box 1 -> Save (`Ctrl+Shift+S`, setting `saved_revision = revision`) -> type again within 2s. The new edit merges into the pre-save delta; `state.revision` does not increment (`is_clean()` stays `True`), and `Ctrl+Z` skips straight past the saved state to the pre-save value.
  2. **Stale Redo corruption:** Edit -> Undo (leaving `redo_stack` populated) -> edit within 2s of the prior op's timestamp. Coalescing returns before `state.redo_stack.clear()`, allowing `Ctrl+Y` to replay a stale undone operation on top of the new edit.
- **Fix Direction:** Disable coalescing whenever `state.revision == state.saved_revision` or `bool(state.redo_stack)`.

### [BUG-A02] Multi-File `on_replace_all()` (`scope="project"`) scans forbidden folders and corrupts open `.v2.txt` cache
- **Location:** `misora.py` (`P20L9238-9870_misora.py`) — `MisoraApp.on_replace_all()`
- **Root Cause:**
  1. For `scope == "project"`, `on_replace_all()` builds `target_roots` manually (`text_dir = active_proj / "Text"; root = text_dir if text_dir.exists() else active_proj`) instead of calling `self._resolve_project_search_roots(active_proj)`. When `project_folder` is the game root (containing `BepInEx/`), `active_proj / "Text"` does not exist, so `root_p.rglob("*.txt")` and `rglob("*.unity3d")` crawl the entire game/mod tree—violating the `BepInEx/plugins/` and `BepInEx/config/` exclusion invariant and also ignoring `_is_excluded_xuat_file()` (`.missing.txt`, `.bak_*`, `_warnings.txt`, etc.).
  2. `.v2.txt` story scripts (`#!priconne-story v2`) hit the plain-text `else:` branch instead of the AST branch: replacement runs on raw text (ignoring Translation Locks and risking command header/category corruption).
  3. On post-replace cache refresh, the non-bundle branch only writes `entry["plain_text"] = new_txt` and calls `_record_saved_checkpoint(open_k, None, plain_text=new_txt)` without reloading `entry["doc"]`, leaving any open `.v2.txt` tab with a stale in-memory `StoryDocument` and a mismatched checkpoint.
- **Fix Direction:** Reuse `_resolve_project_search_roots()` + `_is_excluded_xuat_file()`, handle `#!priconne-story` text files via AST-aware replacement (respecting locks and segments), and reload `entry["doc"]` on refresh.

### [BUG-A03] `xuat_cleanup.execute_cleanup()` always fails and rolls back when emptying a `CP932` XUAT file
- **Location:** `core/xuat_cleanup.py` — `execute_cleanup()` (`_verify_source_tmp`), `_write_per_source_archive()`
- **Root Cause:** After removing all Japanese entries from a `cp932` file (leaving empty `b""` or ASCII-only comments), `_verify_source_tmp()` runs `detect_encoding_and_decode(raw_tmp)`. Because pure-ASCII/empty bytes decode strictly as `utf-8`, `check_dec.encoding != dec.encoding` (`"utf-8" != "cp932"`) raises `ValueError("Encoding verification failed")`, triggering rollback and `break`ing out of the loop (aborting all subsequent files in the cleanup batch).
- **Secondary Defect:** `_write_per_source_archive()` checks `existing_bytes.endswith(b"\n") or existing_bytes.endswith(b"\r")`. For `utf-16-be`, any BMP character whose low byte is `0x0A` or `0x0D` false-positives this check; for `utf-16-le`, `"\n".encode("utf-16-le")` is `b"\n\x00"` (ends with `0x00`), bypassing the fallback.
- **Fix Direction:** Allow `utf-8` re-detection when original encoding is `cp932` and the output is strictly ASCII (`raw_tmp.isascii()`), and check trailing EOLs on decoded text or encoding-specific EOL bytes only.

### [BUG-A04] MTL Drawer per-engine Refresh / Refresh All short-circuits to `XUAT Cache` for all engines
- **Location:** `core/mtl_engine.py` (`MTLEngine.translate()`) + `ui/mixins/mtl_drawer.py` (`_dispatch_mtl_drawer_engine()`, `_dispatch_mtl_all_box()`) + `misora.py` (`P24`, `_on_mtl_all_script_translate_all()`)
- **Root Cause:** `MTLEngine.translate()` checks `if cfg.use_xuat_cache and xuat_cache:` BEFORE dispatching to `cfg.active_engine`. Because `MTLConfig.use_xuat_cache` defaults to `True` and the MTL Drawer copies `self.mtl_config` without disabling `use_xuat_cache` for non-XUAT engine cards, requesting Google, DeepL, Local/Sugoi, or LLM/OpenAI returns the `XUAT Cache` string whenever the JP line exists in `self.xuat_entries`—even when clicking per-card `Refresh (bypass session cache)`.
- **Secondary Defect:** `MTLEngine.test_connection()` calls `self.translate(test_phrase, config=cfg)` with `xuat_cache=None`, so testing `"XUAT Cache"` always fails.
- **Fix Direction:** Set `cfg.use_xuat_cache = False` when explicitly querying a non-XUAT engine card in the MTL Drawer (or when `bypass_cache=True`), and pass/check loaded `xuat_cache` in `test_connection()`.

### [BUG-A05] `on_replace_next()` flattens multi-segment boxes and ignores `is_box0_active`
- **Location:** `misora.py` (`P19L8739-9237_misora.py`) — `MisoraApp.on_replace_next()`
- **Root Cause:**
  1. Unlike `on_replace_all()` (which uses `_replace_box_preserving_segments()` per `STAB-W1-02 / MAP-011`), `on_replace_next()` replaces against flattened `box.clean_text` and calls `self.current_doc.inject_box(self.current_box_idx, None, new_tx)` without `seg_texts`. On multi-segment boxes (`len(box.segs) > 1`), `StoryDocument.inject_box()` dumps all text into one segment and empties the remaining segments (which `to_binary()` then turns into `" "` sentinel spaces under `DEF-01`).
  2. Records `old_segs = [s.text for s in box.segs]` (raw game text) instead of `game_to_xuat(s.text)`.
  3. Does not guard `self.is_box0_active`: pressing Replace Next while editing Box 0 silently mutates Box 1 (`boxes[0]`).
- **Fix Direction:** Route `on_replace_next()` through segment-preserving single-occurrence replacement, guard `is_box0_active`, and align `old_seg_texts`/`new_seg_texts` with `on_replace_all()`.

### [BUG-A06] `on_start_search()` resurrects soft-deleted records and misses uncommitted active edits
- **Location:** `ui/mixins/search_replace.py` — `SearchReplaceMixin.on_start_search()`
- **Root Cause:**
  1. When snapshotting open `StoryDocument` instances for the background thread, `snap_records = [Record(...) for r in orig_doc.records]` does NOT filter `if r.uid not in orig_doc.removed_records`. The constructed snapshot `StoryDocument(snap_records)` has an empty `removed_records`, resurrecting soft-deleted records as phantom boxes and shifting `box_index` in search hits.
  2. `on_start_search()` does not flush active widget edits (`_flush_active_widget()` / `_save_active_document_state()`) before building `mem_docs`, so active plain-text edits are invisible to search until flushed.
- **Fix Direction:** Flush active widget/state before snapshotting and filter out `orig_doc.removed_records`.

---

## 2. Medium-Severity Bugs (State Desync, Edge Cases & UI Regressions)

### [BUG-B01] `_cancel_mtl_all_batch()` leaves All Script MTL boxes permanently stuck in `"translating"`
- **Location:** `misora.py` (`P24L11256-11830_misora.py`) — `_cancel_mtl_all_batch()`, `_on_mtl_all_script_apply_all()`; `ui/mixins/mtl_drawer.py` — `_flush_mtl_all_scratchpad()`
- **Root Cause:** `_cancel_mtl_all_batch()` increments `_mtl_all_batch_gen` and shuts down `_mtl_all_executor`, but never clears `"translating"` statuses in `self._mtl_all_statuses`. Because `_flush_mtl_all_scratchpad()` skips updating status while status is `"translating"` and `_on_mtl_all_script_apply_all()` skips any box with status in `("locked", "translating", "error")`, cancelling a batch—or simply pressing `Ctrl+S` (`save_project()` calls `_cancel_mtl_all_batch()`)—freezes pending boxes at `⏳` and blocks `Apply All` even after manual scratchpad edits.

### [BUG-B02] `_modified_box_uids` drift & `on_save()` bypassing Undo / segment preservation
- **Location:** `misora.py` (`P18`, `P19`, `P22`, `P23`, `P24`) — `_apply_delta(BoxEditDelta)`, `on_replace_next()`, `_on_mtl_drawer_apply_engine()`, `_on_mtl_all_script_apply_selected()`, `_on_mtl_all_script_apply_all()`, `_poll_mtl_queue()`, `on_save()`
- **Root Cause:**
  1. Those 6 mutation paths add to `self._modified_boxes` (index set) without adding to `self._modified_box_uids`. If a subsequent structural edit triggers `_resync_box_indices_from_uids()`, those boxes are dropped from `_modified_boxes` and skipped during XUAT Sync on Save.
  2. In `on_save()`, uncommitted `txt_dialogue` or `speaker_var` edits are pushed directly via `self.current_doc.inject_box(...)` without calling `_commit_widget_edit()`—bypassing `undo_journal` (no `BoxEditDelta` recorded), flattening multi-segment boxes if edited, and skipping `_modified_boxes` on continuous/preview speaker edits.

### [BUG-B03] `search_engine.search_file()` mishandles open `.v2.txt` documents and Unicode line separators
- **Location:** `core/search_engine.py` — `ProjectSearchEngine.search_file()`
- **Root Cause:**
  1. Branch 1 gates `isinstance(doc, StoryDocument)` on `and options.include_bundles`. When `include_bundles=False` and `include_text=True`, an open `.v2.txt` `StoryDocument` falls into Branch 2 (`isinstance(doc, str)` is `False`) and reads the stale `.v2.txt` file from disk as raw text instead of searching the in-memory `StoryDocument`.
  2. Branch 2 splits lines with `.splitlines()`, which splits on Unicode separators (`U+2028`, `U+2029`, `U+0085`, `\x0b`, `\x0c`), violating the `split_lines_preserve_eol` contract and drifting `line_number` relative to Tk `Text` line indices.

### [BUG-B04] `ShellIntegrationMixin` path resolution, dirty check, clipboard retry, and platform guard gaps
- **Location:** `ui/mixins/shell_integration.py`
- **Root Cause:**
  1. `on_open_xuat_text_folder()` and `on_open_redirected_resources_folder()` omit `proj_path / "BepInEx" / "Translation" / "en" / "Text"` and `proj_path / "BepInEx" / "Translation" / "en" / "RedirectedResources"` from their candidate lists (unlike `SearchReplaceMixin._resolve_project_search_roots()`), failing whenever `project_folder` points to the game root.
  2. `_launch_editor_on_file()` only checks `target_path == self.current_file_path and self.is_dirty`, omitting unsaved-change warnings when opening an inactive dirty tab from the Opened Files context menu.
  3. `_copy_to_clipboard()` calls `self.clipboard_clear()` / `self.clipboard_append()` directly instead of `self.safe_clipboard_set()`, exposing unhandled `tk.TclError` when the Windows clipboard is locked.
  4. `on_register_unity3d_association()` references `winreg` without checking `sys.platform == "win32"`.

### [BUG-B05] CSIF sniffer vs parser mismatch on indented `@@` headers
- **Location:** `core/script_codec.py` — `sniff_format()`, `_parse_csif()`
- **Root Cause:** `sniff_format()` checks `line.strip().startswith("@@")`, whereas `_parse_csif()` checks unstripped `line.startswith("@@")`. A script whose headers have leading spaces (common in AI output) is classified as `"csif"`, then `_parse_csif()` treats the header lines as body lines before any active block and silently discards them (0 blocks parsed).

### [BUG-B06] Search result jump ignores `open_file()` failure & keystroke-spam XUAT scans
- **Location:** `ui/mixins/search_replace.py` — `_select_result_index()`, `_on_folder_path_var_trace()`
- **Root Cause:**
  1. `_select_result_index()` calls `self.open_file(res.file_path)` without checking its boolean return value. If opening fails (e.g., file deleted or flush aborted), it still sets `self.current_box_idx = res.box_index` and highlights offsets in the wrong (previous) document.
  2. `_on_folder_path_var_trace()` calls `self._set_project_folder(Path(val))` on every `StringVar` write while `scope == "project"`, which invokes `_refresh_xuat_index_async()` on every single keystroke typed into the path entry.

### [BUG-B07] 0-box metadata-only stories cannot render/resize Box 0; `F8` MTL ignores `is_box0_active`; `open_file()` env leak
- **Location:** `misora.py` (`P10`, `P24`), `ui/mixins/all_script_view.py`
- **Root Cause:**
  1. In `misora.py:_update_views()`, `if not self.current_doc.boxes:` returns early before `if self.is_box0_active:`, hiding `panel_box0_metadata` on 0-box metadata-only stories (same early return in `AllScriptViewMixin._on_as_viewport_resized()`).
  2. `on_translate_current_box()` (`F8`) does not check `self.is_box0_active`, silently translating Box 1 while the user is viewing Box 0; `_poll_mtl_queue()` calls `self.current_doc.inject_box(...)` without `try/except`.
  3. In `open_file()`, if `staged["kind"] == "bundle"` and `self._flush_active_widget()` returns `False`, the freshly loaded `staged["env"]` is never passed to `dispose_unity_env()`.

### [BUG-B08] `core/bundle_io.py` leaves `TextAsset` mutated on failed save & non-deterministic TextAsset match
- **Location:** `core/bundle_io.py` — `save_bundle_story()`, `load_bundle_story_with_fingerprint()`
- **Root Cause:**
  1. Inside `save_bundle_story()`'s `for mode in modes:` loop, `setattr(d, attr, val_to_set); d.save()` mutates the in-memory UnityPy asset object without restoring `cur_val` if verification fails across modes, leaving the cached `env` dirty after an aborted save.
  2. `load_bundle_story_with_fingerprint()` loops all `TextAsset` objects without `break` or priority ranking, so a later `TextAsset` containing `"story"` in `m_Name` silently overwrites an earlier `storydata*` asset.

---

## 3. Architectural & Workflow Blockers

### [BLK-01] Synchronous UI-Thread Bulk Disk I/O (Multi-File Replace All & XUAT Sync)
- **Where:** `misora.py` (`P20`, `on_replace_all()`) and `misora.py` (`P18`, `on_save()` -> `core/xunity_sync.py:batch_sync()`)
- **Why It Blocks:**
  - Multi-File Replace All synchronously opens, decompresses, and parses every `.unity3d` bundle on the Tk main thread *before* showing a confirmation prompt (and again on write), causing multi-second/minute freezes with no progress bar or cancel path (aligns with `T-17`).
  - XUAT Sync runs synchronously on `on_save()` (historically measured ~2.9s on 1,814 files / 243k lines; deferred under `T-12`).
- **Unblock Requirement:** Move pre-scan and bulk execution to background worker + immutable snapshots + queue polling, or enforce a pre-scan scope confirmation gate (`T-17` / `T-18`).

### [BLK-02] Residual 12,950-Line Host Monolith & Dual-Truth State Tracking in `misora.py`
- **Where:** `misora.py` (~607 KB, 12,950 lines) vs `ui/mixins/*`
- **Why It Blocks:** Although `DEF-10` (MOD-01..MOD-13) extracted UI presentation, `MisoraApp` still centralizes editing kernels, undo orchestration, persistence, and dual state mirrors (`_modified_boxes` vs `_modified_box_uids`, `_locked_boxes` vs `_locked_box_uids`, `cur_p in open_documents` vs `_find_open_doc_key()`). This structural coupling directly caused `[BUG-B02]`, `[BUG-A05]`, and `[BUG-B07]` because mutations must manually keep 4+ parallel structures synchronized.
- **Unblock Requirement:** Introduce single-source-of-truth host helpers for box mutation (commit -> undo -> UID dirty/modified tracking) and canonical `open_documents` lookup before adding post-freeze features (`T-08`, `T-17..T-22`).

### [BLK-03] Duplicated Fallback Helpers Across Legacy Compatibility Seams
- **Where:** `ui/legacy_seam.py`, `ui/dialogs/mtl.py`, `ui/dialogs/xuat.py`, `ui/mixins/all_script_view.py`, `ui/mixins/mtl_drawer.py`, `ui/mixins/search_replace.py`
- **Why It Blocks:** To preserve `DEC-23` monkey-patch semantics without module-scope `misora` imports, helpers like `_fallback_get_box_uid`, `_fallback_hash_mtl_source`, and `_fallback_put_queue_cancellable` are copy-pasted across multiple `ui/` modules (and `ui/dialogs/mtl.py` & `ui/dialogs/xuat.py` still define their own local `_resolve_legacy_*` copies rather than importing `ui/legacy_seam.py`). Any behavior fix in one copy risks silent drift in the others.

### [BLK-04] Full-Suite Windows Verification Ceiling & Fixture Dependency (`TEST_DEBT` / `DEF-02`)
- **Where:** `tests/` (713 discovered tests; targeted runs only — e.g. 196/196 in MOD-13) and `docs/project/DEFERRALS.md` (`DEF-02`)
- **Why It Blocks:**
  - Broad single-process Tk test execution hits the Windows GDI bitmap allocation ceiling, forcing manual sub-batch execution so regressions outside targeted suites can slip through unnoticed.
  - Real production bundle verification for numeric command IDs `35`/`32` remains blocked by unavailable fixture `storydata_1001005.unity3d` (`DEF-02`).

### [BLK-05] Active P2 Narrow/Snap-Half Layout Overflow (`T-08b` -> `T-08`)
- **Where:** Top header/ribbon in `ui/mixins/panels.py`
- **Why It Blocks:** `M-1` and `M-2` manual QA checks at ~960px / 768px @ 125% DPI remain `NOT PASS` because the top header/ribbon overflows; blocked on Feature Freeze lift and approved `T-08` ribbon redesign mockup.

---

## 4. Audit Coverage & Recommended Priority Order

- **Inspected Directly:** `AGENTS.md`, `PROJECT_STATE.md`, `docs/architecture/ARCHITECTURE.md`, `docs/project/BUGS.md`, `docs/project/FEATURES.md`, `docs/project/DEFERRALS.md`, `docs/specs/TECHNICAL_SPEC.md`, `core/story_ast.py`, `core/bundle_io.py`, `core/undo_journal.py`, `core/xunity_sync.py`, `core/xuat_cleanup.py`, `core/script_codec.py`, `core/mtl_engine.py`, `core/search_engine.py`, `ui/mixins/search_replace.py`, `ui/mixins/all_script_view.py`, `ui/mixins/mtl_drawer.py`, `ui/mixins/shell_integration.py`, and `misora.py` (`P03`, `P10`, `P18`, `P19`, `P20`, `P22`, `P23`, `P24`).
- **Not Fully Audited (Recommend Secondary Pass):** `ui/dialogs/xuat.py` (110 KB), `ui/dialogs/mtl.py` (62 KB), `ui/mixins/panels.py` (78 KB), `ui/mixins/chrome.py` (44 KB), `ui/mixins/side_drawer.py` (37 KB), `core/xuat_index.py`, `core/word_wrap.py`, `core/workspace.py`, and `misora.py` `P05–P09`, `P11–P17`, `P25–P26`.
- **Recommended Triage Order (Requires Project Lead Scope Approval):**
  1. **Wave A (Data Safety):** `[BUG-A02]` (Multi-File Replace All scope & `.v2.txt` safety), `[BUG-A01]` (`MasterUndoJournal` save-boundary coalescing), `[BUG-A03]` (`CP932` XUAT cleanup rollback), `[BUG-A05]` (`on_replace_next` multi-segment flattening).
  2. **Wave B (Core Workflow Reliability):** `[BUG-A04]` (MTL Drawer `use_xuat_cache` override), `[BUG-A06]` (`on_start_search` `removed_records` & flush), `[BUG-B01]` (MTL cancel stuck `"translating"`), `[BUG-B02]` (`_modified_box_uids` & `on_save` commit consistency).
  3. **Wave C (Search/Shell/Codec Polish & Blockers):** `[BUG-B03]`..`[BUG-B08]`, plus `[BLK-01]`..`[BLK-05]` under separate approved charters.

Powered by Gemini Exporter (https://www.ai-chat-exporter.com)
