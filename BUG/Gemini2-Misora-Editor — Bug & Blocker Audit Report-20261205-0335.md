**Created:** 12/5/2026 3:35:40  
**Updated:** 12/5/2026 3:35:40  
**Exported:** 12/5/2026 3:43:17  

## Gemini:

> 4 Neon High

## 1. Files Inspected & Coverage Limits

**Baseline verified:** `ImaterialC/Misora-Editor` `main` @ `586e77ab4c27823f79f2208566128ad644483f4d` (`__version__ = "1.4.15.32"`).
- **Access note:** GitHub MCP `get_commit(detail="full_patch")` returned complete verbatim diffs for PR #17 (`586e77ab`, MOD-13) and PR #16 (`6361dd42`, MOD-12), while GitHub `get_file_contents` returned metadata/SHA acknowledgments without inline text bodies. Per your fallback instructions, full source files were read from the synced Google Drive backup (`GitHub-Backup/Misora-Editor`), verified against GitHub `586e77ab` via exact file byte sizes (`misora.py` = `607,489` bytes), `PROJECT_STATE.md` commit pin (`main@586e77ab4c27823f79f2208566128ad644483f4d`), and post-merge sync timestamp (`2026-12-04T16:29:41Z`). `core/perf_monitor.py` does not exist in `core/` at `586e77ab`.
- **Line-number discipline:** Exact line ranges (`Lstart–Lend`) are cited only where directly verified from GitHub unified diff hunks (`ui/mixins/search_replace.py`, `ui/mixins/mtl_drawer.py`). For full files read from the synced backup without line-number gutters, exact file paths and `Class.method` symbols are cited without guessing line numbers.

| Coverage Tier | Exact Files at `586e77ab` |
|---|---|
| **Read in Full** | `ui/legacy_seam.py`, `ui/theme_utils.py`, `ui/widgets.py` *(final 4 chars truncated)*, `ui/dialogs/common.py`, `ui/mixins/chrome.py`, `ui/mixins/side_drawer.py` *(final line truncated)*, `ui/mixins/speaker_autocomplete.py`, `ui/mixins/shell_integration.py`, `ui/mixins/mtl_drawer.py`, `ui/mixins/search_replace.py`, `core/bundle_io.py`, `core/mtl_engine.py`, `core/script_codec.py`, `core/search_engine.py`, `core/security.py`, `core/story_ast.py`, `core/text_encoding.py`, `core/undo_journal.py`, `core/xuat_cleanup.py`, `core/xuat_index.py`, `core/xunity_sync.py`, `tests/test_mod_12_ui_mixins_mtl_drawer_extract.py`, `tests/test_mod_13_ui_mixins_search_replace_extract.py` |
| **Read Partially** | `ui/mixins/all_script_view.py` *(read through `_highlight_continuous_matches`; trailing ~15 KB truncated by tool output cap)*, `ui/mixins/panels.py` *(opening of `_build_main_panels`)*, `ui/dialogs/mtl.py` & `ui/dialogs/xuat.py` *(module-level legacy seam helpers & class headers)*, `ui/geometry.py`, `core/font_manager.py`, `core/logger.py`, `core/ngui_tags.py`, `core/word_wrap.py`, `core/workspace.py` *(opening excerpts)*, `misora.py` *(MOD-12/13 diffs, symbol-index deltas, plus excerpts of `_apply_delta`, `_reload_diverged_entry_from_disk`, `_on_app_exit`, `on_box_paste`, `_show_paste_preview_and_apply`, `_update_raw_view`, `_apply_theme_and_fonts_live`, `on_import_from_xuat` from the verified SHA-256 `6a1b54cc…` split)* |
| **Not Inspected** *(tool-call budget reached)* | Full bodies of `misora.py` kernel methods (`__init__`, `_teardown_app_resources`, `open_file`, `on_save`, `close_file`, `on_replace_next`, `on_replace_all`, `_commit_widget_edit`, `_commit_speaker_edit`, `_on_mtl_all_script_translate_all`, `_poll_mtl_queue`), `ui/mixins/panels.py` body, `ui/dialogs/mtl.py` & `ui/dialogs/xuat.py` bodies, `assets/*`, and remaining `tests/*` |

---

## 2. Summary Table of Findings

| ID | Severity | Category | Evidence Tag | File:Line & Symbol | One-Line Root Cause |
|---|---|---|---|---|---|
| **BUG-A01** | **High** | Data Safety / Undo | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `core/undo_journal.py` (`MasterUndoJournal.record`) | Coalescing merges `BoxEditDelta` across `saved_revision` boundary without incrementing `revision` or clearing `redo_stack`, breaking `is_clean()` and making the saved state unreachable via Undo. |
| **BUG-A02** | **High** | AST / Data Corruption | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `core/story_ast.py` (`StoryDocument.inject_box`) | Changing a `"print"` box's speaker to match an adjacent `"print"` box with no intervening breaker skips separator insertion and silently merges two boxes on `_rebuild_boxes()`, breaking Undo. |
| **BUG-A03** | **High** | XUAT Cleanup / Encoding | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `core/xuat_cleanup.py` (`execute_cleanup` -> `_verify_source_tmp`) | Post-write verification rejects pure-ASCII/empty output for CP932 source files because `detect_encoding_and_decode()` classifies ASCII as `"utf-8"`, aborting cleanup after the archive was already written. |
| **BUG-A04** | **High** | Concurrency / UI Desync | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `ui/mixins/mtl_drawer.py:L806-L830`, `L1060` (`MtlDrawerMixin._poll_mtl_drawer_queue`, `_refresh_mtl_all_script_view`) | Every completed All-Script MTL poll calls `_refresh_mtl_all_script_view()` -> `_load_mtl_all_scratchpad()` without flushing `txt_mtl_all_scratchpad`, erasing in-progress user edits and local undo history. |
| **BUG-A05** | **High** | Concurrency / Queue | `SOURCE-OBSERVED + EDGE-CASE` | `ui/mixins/search_replace.py:L20-L39`, `L356-L366`, `L452-L459` (`on_cancel_search`, `_run_background_search`) | Cancelling when bounded `search_queue` is full causes `_put_queue_cancellable` to drop the `"finished"` sentinel, stopping queue polling while leaving `btn_find` permanently disabled. |
| **BUG-A06** | **Medium** | UI State Desync | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `ui/mixins/all_script_view.py` (`_on_toggle_continuous_view`, `_focus_continuous_box`) & `ui/mixins/speaker_autocomplete.py` (`_jump_to_speaker`) | View toggle and speaker jump omit `_flush_active_widget()`, discarding uncommitted `entry_speaker` edits before the 20ms deferred focus-out runs; `_focus_continuous_box()` omits `_refresh_mtl_drawer_box()`. |
| **BUG-A07** | **Medium** | Search / UI Navigation | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `ui/mixins/search_replace.py:L703-L755` (`SearchReplaceMixin._select_result_index`) | Does not verify `open_file()` succeeded or bounds-check stale `res.box_index`, allowing navigation/highlighting to mutate the previously open document or assign an out-of-range index. |
| **BUG-A08** | **Medium** | Post-Mod Seam | `SOURCE-OBSERVED + EDGE-CASE` | `ui/widgets.py`, `ui/dialogs/{common,mtl,xuat}.py` (`_resolve_*` helpers) | MOD-02..05 modules bypass `ui/legacy_seam.py` and query only `sys.modules.get("misora")`, silently missing `__main__` host symbols when launched via `python misora.py`. |
| **BUG-A09** | **Medium** | UI State Desync | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `ui/mixins/side_drawer.py` (`SideDrawerMixin._on_font_pref_changed`) | Adjusting any font-size spinbox unconditionally reads `var_font_family` (built-in preset) and overwrites `prefs["dialogue_font_family"]`, silently resetting active Custom Fonts. |
| **BUG-A10** | **Medium** | OS / Shell / Teardown | `SOURCE-OBSERVED + EDGE-CASE` | `ui/mixins/shell_integration.py` (`_init_drag_and_drop`, `_copy_to_clipboard`, `_launch_editor_on_file`) | `_copy_to_clipboard` bypasses `safe_clipboard_set` (unhandled `TclError`), `_launch_editor_on_file` misses dirty background tabs, and DnD `after(50, ...)` is untracked on rapid exit. |
| **BUG-A11** | **Low** | UI Focus / View Mode | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `ui/mixins/chrome.py` (`ChromeMixin._hide_search_bar`) | Dismissing the Find bar in All Script View focuses the unpacked/hidden `txt_continuous` widget instead of the active virtualized card or Quick Edit pane. |
| **BUG-A12** | **Low** | MTL Engine | `SOURCE-OBSERVED + EDGE-CASE` | `core/mtl_engine.py` (`MTLEngine.translate`, `_translate_llm`) & `ui/mixins/mtl_drawer.py:L735-L755` | Default `use_xuat_cache=True` short-circuits all drawer engine cards to `xuat_cache` even on per-card Refresh; `_translate_llm` raises `AttributeError` if an LLM returns `content: null`. |
| **BUG-A13** | **Low** | Bundle I/O | `SOURCE-OBSERVED + EDGE-CASE` | `core/bundle_io.py` (`save_bundle_story`) | Backup filename uses 1-second timestamp with no path hash/counter (same-second overwrite), and `non_target_hashes` filters by `path_id` alone rather than `(assets_file.name, path_id)`. |
| **BUG-A14** | **Low** | Autocomplete Focus | `SOURCE-OBSERVED + CONCRETE-REPRO-PATH` | `ui/mixins/speaker_autocomplete.py` (`_accept_speaker_autocomplete_selection`, `_restore_speaker_entry_focus`) | Accepting via Down+Enter keeps focus on `entry_speaker`, so `focus_force()` never fires `<FocusIn>` and leaves `_suppress_speaker_popup = True`, eating the next focus-in popup open. |

---

## 3. Detailed Finding Cards

### BUG-A01 — Undo Journal Coalesces Across Save Boundaries & Corrupts Clean State / Redo Stack
- **Severity:** High | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `core/undo_journal.py` (`MasterUndoJournal.record`, `MasterUndoJournal.mark_saved`, `MasterUndoJournal.is_clean`)
- **Code Evidence:**
  `​`​`python
  if (
      isinstance(delta, BoxEditDelta)
      and state.undo_stack
      and len(state.undo_stack[-1].deltas) == 1
      and isinstance(state.undo_stack[-1].deltas[0], BoxEditDelta)
  ):
      ...
      if same_box and same_source and same_file and (now - state.undo_stack[-1].timestamp) <= COALESCE_WINDOW_SECS:
          prev_delta.new_text = delta.new_text
          prev_delta.new_speaker = delta.new_speaker
          if delta.new_seg_texts is not None:
              prev_delta.new_seg_texts = delta.new_seg_texts
          state.undo_stack[-1].timestamp = now
          state.undo_stack[-1].coalesced = True
          return
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. At `t = 0.0s`, user types `"Hello"` in Box #1 (`old="JP"`, `new="Hello"`). `record()` pushes op #1; `state.revision = 1`, `state.saved_revision = 0`.
  2. At `t = 0.5s`, user saves (`Ctrl+Shift+S`). Disk now contains `"Hello"`; `mark_saved()` sets `state.saved_revision = 1`.
  3. At `t = 1.2s` (within `COALESCE_WINDOW_SECS = 2.0`), user types `" world"` in the same Box #1. `record()` coalesces into op #1 (`new_text = "Hello world"`) and returns early without incrementing `state.revision`.
  4. **Secondary trigger:** Undo one op (so `state.redo_stack` is non-empty), then type in the box at the new top of `state.undo_stack` within `2.0s` — the early `return` skips `state.redo_stack.clear()`.
- **Real Impact:** `undo_journal.is_clean()` erroneously returns `True` (`revision == 1 == saved_revision`) despite unsaved edits on screen; pressing Undo jumps straight past the saved state `"Hello"` back to `"JP"` (making the saved revision unreachable via Undo); and undoing then editing within 2s leaves a stale `redo_stack` that can later apply inconsistent deltas.
- **Minimal Fix Direction:** Disallow coalescing whenever `state.revision == state.saved_revision` (or whenever `state.redo_stack` is non-empty), or record a save-barrier flag on the top `UndoOperation` in `mark_saved()` so post-save edits always push a new revision and clear `redo_stack`.

---

### BUG-A02 — `StoryDocument.inject_box()` Silently Merges Adjacent Same-Speaker Boxes & Breaks Undo
- **Severity:** High | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `core/story_ast.py` (`StoryDocument.inject_box`, `StoryDocument._rebuild_boxes`) and `misora.py` (`MisoraApp._apply_delta`)
- **Code Evidence:**
  `​`​`python
  # core/story_ast.py — StoryDocument.inject_box()
  if new_speaker is not None:
      norm_sp = PLAYER_PLACEHOLDER_RE.sub("{0}", new_speaker)
      if not norm_sp and box.kind == "print":
          self.set_box_kind(box_index, "tag", rebuild=False)
          ...
      elif norm_sp and box.kind == "tag":
          self.set_box_kind(box_index, "print", rebuild=False)
          ...
          box.speaker = norm_sp
      else:
          box.speaker = norm_sp
  ...
  self._rebuild_boxes()
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Open a story containing two consecutive `"print"` records with different speakers and no intervening breaker in `DEFAULT_BREAKER_IDS` (e.g., `print("Pecorine", "A")` followed by `face`/`chara` and `print("Kokkoro", "B")`). `_rebuild_boxes()` projects these as Box #1 and Box #2.
  2. Change Box #2's speaker from `"Kokkoro"` to `"Pecorine"` (speaker entry, autocomplete, CSIF apply, or Replace).
  3. `inject_box()` enters the `else:` branch (kind remains `"print"`), skipping `set_box_kind()`'s neighbor-breaker insertion, writes `"Pecorine"` to Box #2's record, and calls `_rebuild_boxes()`.
  4. `_rebuild_boxes()` sees consecutive `"print"` records with identical speaker `"Pecorine"` and no breaker, merging Box #1 and Box #2 into one 2-segment Box #1 (`"AB"`).
  5. Pressing `Ctrl+Z` invokes `_apply_delta` with `BoxEditDelta(box_index=1, box_uid=old_box2_uid)`. `old_box2_uid` is now `seg[1]` of Box #0 (not `segs[0].record.uid` of any box), so UID lookup misses and Undo falls back to `box_index=1` (skipping if out of range or mutating Box #3).
- **Real Impact:** Silent AST structural corruption (two boxes merged into one, total box count decremented) and broken/misdirected Undo.
- **Minimal Fix Direction:** Factor `set_box_kind()`'s preceding/following same-kind/same-speaker breaker check into a shared helper on `StoryDocument` and invoke it in `inject_box()`'s `else:` branch whenever a `"print"` box's speaker changes.

---

### BUG-A03 — `execute_cleanup()` Always Fails Verification on CP932 Files Emptied or Reduced to ASCII, Leaving Orphaned Archive Writes
- **Severity:** High | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `core/xuat_cleanup.py` (`execute_cleanup` -> `_verify_source_tmp`) interacting with `core/text_encoding.py` (`detect_encoding_and_decode`)
- **Code Evidence:**
  `​`​`python
  # core/xuat_cleanup.py — execute_cleanup() Step 5
  def _verify_source_tmp(raw_tmp: bytes) -> None:
      check_dec = detect_encoding_and_decode(raw_tmp)
      if check_dec.encoding.lower().replace("_", "-") != dec.encoding.lower().replace("_", "-"):
          raise ValueError(f"Encoding verification failed for {src_path.name}")
      if bool(check_dec.has_bom) != bool(dec.has_bom):
          raise ValueError(f"BOM verification failed for {src_path.name}")
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Run Tools -> XUAT Translation Archiving (`execute_cleanup`) on a batch containing a CP932/Shift-JIS `.txt` file (`dec.encoding == "cp932"`, `dec.has_bom == False`) where all JP translation lines in that file are selected for removal (leaving `updated_text` empty or ASCII comments only).
  2. Step 4 writes and commits the archive file first (covering all prepared files in the batch).
  3. Step 5 encodes `updated_text` to pure ASCII/empty bytes and runs `_verify_source_tmp(raw_tmp)`.
  4. `detect_encoding_and_decode(raw_tmp)` decodes UTF-8 first, succeeds on ASCII/empty bytes, and returns `check_dec.encoding == "utf-8"`.
  5. `"utf-8" != "cp932"` raises `ValueError("Encoding verification failed...")`, rolls back the source file, records an error, and executes `break` — aborting all remaining files in the batch.
- **Real Impact:** Emptying a CP932 XUAT file during cleanup always fails (making Step 6 empty-file detection unreachable for CP932), aborts subsequent files in the cleanup batch, and leaves Step 4's archive already populated with lines whose source files were never cleaned (producing duplicate archive blocks on retry).
- **Minimal Fix Direction:** In `_verify_source_tmp` (and `_write_per_source_archive`'s `_verify`), treat `check_dec.encoding == "utf-8"` as valid when `dec.encoding == "cp932"` and `raw_tmp` is pure ASCII (all bytes `< 0x80` and `raw_tmp.decode("cp932") == updated_text`), since ASCII bytes are identical under both encodings.

---

### BUG-A04 — Background All-Script MTL Responses Overwrite Active User Edits in `txt_mtl_all_scratchpad`
- **Severity:** High | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `ui/mixins/mtl_drawer.py:L806-L830` (`MtlDrawerMixin._poll_mtl_drawer_queue`) and `ui/mixins/mtl_drawer.py:L975-L1060` (`MtlDrawerMixin._refresh_mtl_all_script_view`)
- **Code Evidence:**
  `​`​`python
  # ui/mixins/mtl_drawer.py:L811-L829
  if (
      b_uid == getattr(self, "_mtl_all_selected_uid", None)
      and hasattr(self, "var_mtl_all_engine")
      and self.var_mtl_all_engine.get() == eng
  ):
      self._load_mtl_all_scratchpad(force_text=payload)
  elif kind == "error":
      self._mtl_all_statuses[ctx_key] = "error"
      self._mtl_all_errors[ctx_key] = str(payload)
  if getattr(self, "_mtl_drawer_mode", "dialogue") == "all_script":
      self._refresh_mtl_all_script_view(preserve_scroll=True)
  `​`​`
  `​`​`python
  # ui/mixins/mtl_drawer.py:L1057-L1060 (_refresh_mtl_all_script_view)
  finally:
      self.txt_mtl_all_list.config(state="disabled")

  self._load_mtl_all_scratchpad()
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Switch MTL Drawer to **All Script** mode and start **Translate All** on a multi-box story.
  2. Once Box #1 finishes, click Box #1 and begin manually editing its translation inside `txt_mtl_all_scratchpad`.
  3. Moments later, Box #2 finishes in the background worker pool.
  4. `_poll_mtl_drawer_queue()` receives Box #2's message and calls `_refresh_mtl_all_script_view(preserve_scroll=True)` without calling `_flush_mtl_all_scratchpad()`.
  5. `_refresh_mtl_all_script_view()` unconditionally calls `_load_mtl_all_scratchpad()`, which runs `delete("1.0", tk.END)`, reinserts the stale `self._mtl_all_results[ctx]` for Box #1, and calls `edit_reset()`.
- **Real Impact:** Every incoming batch translation for *any* box in the chapter silently erases the translator's unsaved scratchpad edits on the selected box and wipes its local Ctrl+Z undo stack.
- **Minimal Fix Direction:** Add a `reload_scratchpad: bool = True` parameter to `_refresh_mtl_all_script_view()` (passing `reload_scratchpad=False` from `_poll_mtl_drawer_queue()` since the selected box is already updated explicitly when `b_uid == _mtl_all_selected_uid`), or call `self._flush_mtl_all_scratchpad()` prior to refreshing when the selected box did not change.

---

### BUG-A05 — Cancelling Search Under Bounded `search_queue` Backpressure Drops `"finished"` and Permanently Disables `btn_find`
- **Severity:** High | **Evidence Tag:** `SOURCE-OBSERVED + EDGE-CASE`
- **Exact Location:** `ui/mixins/search_replace.py:L20-L39` (`_fallback_put_queue_cancellable`), `L356-L366` (`SearchReplaceMixin.on_cancel_search`), `L452-L459` (`SearchReplaceMixin._run_background_search`), `L558-L571` (`SearchReplaceMixin._process_search_queue`)
- **Code Evidence:**
  `​`​`python
  # ui/mixins/search_replace.py:L356-L366
  def on_cancel_search(self) -> None:
      self.search_cancel_flag = True
      if hasattr(self, "_search_cancel_event") and self._search_cancel_event is not None:
          self._search_cancel_event.set()
      self._is_searching = False
      self.btn_cancel.config(state="disabled")
      ...
  `​`​`
  `​`​`python
  # ui/mixins/search_replace.py:L452-L459 (_run_background_search)
  finally:
      _legacy_put_queue_cancellable(
          self.search_queue,
          ("finished", total_found, skipped_entries, search_seq),
          cancel_event=cancel_event,
          legacy_flag_getter=_is_cancelled if cancel_event is None else None,
      )
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Start a large Project/Folder search (`on_start_search()` sets `self.btn_find.config(state="disabled")`).
  2. While `self.search_queue` (bounded) is full between 100ms UI poll ticks, user clicks **Cancel**.
  3. `on_cancel_search()` sets `cancel_event`, sets `_is_searching = False`, disables `btn_cancel`, and leaves `btn_find` disabled (expecting `_process_search_queue` to re-enable it upon receiving `"finished"`).
  4. The worker exits into `finally:` and calls `_legacy_put_queue_cancellable(..., ("finished", ...), cancel_event=cancel_event)`. Because the queue is full and `cancel_event.is_set()` is True, `_put_queue_cancellable` returns `False` after 50ms and **drops `"finished"`**.
  5. The worker exits; `_process_search_queue` drains queued batches, never sees `"finished"`, computes `keep_polling == False`, and terminates polling.
- **Real Impact:** `btn_find` stays permanently disabled and `lbl_results_title` remains stuck on `"Searching..."` for the rest of the session (unless the user triggers search via Return in `search_entry`).
- **Minimal Fix Direction:** Re-enable `self.btn_find.config(state="normal")` directly in `on_cancel_search()`, and in `_process_search_queue` finalize the cancelled header/button state whenever polling terminates (`not keep_polling`) without having received `"finished"`.

---

### BUG-A06 — Unflushed Edits on View Switch / Speaker Jump and Missing MTL Drawer Sync in `_focus_continuous_box()`
- **Severity:** Medium | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `ui/mixins/all_script_view.py` (`AllScriptViewMixin._on_toggle_continuous_view`, `AllScriptViewMixin._focus_continuous_box`) and `ui/mixins/speaker_autocomplete.py` (`SpeakerAutocompleteMixin._jump_to_speaker`)
- **Code Evidence:**
  `​`​`python
  # ui/mixins/all_script_view.py — _on_toggle_continuous_view()
  def _on_toggle_continuous_view(self) -> None:
      self._flush_quick_edit_session()
      self._as_highlighted_idx = None
      if self.var_continuous_view.get():
          ...
          self._update_views()
  `​`​`
  `​`​`python
  # ui/mixins/speaker_autocomplete.py — _jump_to_speaker()
  def _jump_to_speaker(self, speaker_name: str) -> Optional[int]:
      if not self.current_doc or not self.current_doc.boxes:
          return None
      self._close_speaker_autocomplete()
      ...
      self.is_box0_active = False
      self.current_box_idx = next_idx
      if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
          self._focus_continuous_box(next_idx, move_cursor=True)
      else:
          self._update_views()
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. **Lost speaker edit:** In Dialogue View, type a new speaker name in `entry_speaker` (note `_on_speaker_key_release` intentionally does not commit to AST, and `_on_speaker_focus_out` defers commit by 20ms). Immediately press `Ctrl+Alt+C` or toggle View -> All Script View. `_on_toggle_continuous_view()` calls only `_flush_quick_edit_session()`, NOT `_flush_active_widget()`, then calls `_update_views()` which resets `speaker_var` to the old AST speaker before the 20ms deferred focus-out runs.
  2. **Speaker Jump desync:** In All Script View, edit in Quick Edit (or `entry_speaker`), then click the speaker dropdown (`▼`) to jump to another box. `_jump_to_speaker()` mutates `self.current_box_idx` without calling `_flush_active_widget()` / `_flush_quick_edit_session()`. Additionally, `_focus_continuous_box()` updates Quick Edit, Raw View, and overflow indicators, but omits `self._refresh_mtl_drawer_box()` (unlike `_on_as_card_click()`).
- **Real Impact:** Silent loss of uncommitted speaker edits on view toggle, potential missed Quick Edit flush on Speaker Jump, and a stale MTL Drawer box display after programmatic All Script box jumps.
- **Minimal Fix Direction:** Call `self._flush_active_widget()` at the top of `_on_toggle_continuous_view()` and `_jump_to_speaker()`, and invoke `self._refresh_mtl_drawer_box()` inside `_focus_continuous_box()`.

---

### BUG-A07 — `_select_result_index()` Navigates Without Verifying `open_file()` Success or Bounds-Checking Stale `res.box_index`
- **Severity:** Medium | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `ui/mixins/search_replace.py:L703-L755` (`SearchReplaceMixin._select_result_index`)
- **Code Evidence:**
  `​`​`python
  # ui/mixins/search_replace.py:L703-L733
  if not self.current_file_path or self.current_file_path != res.file_path:
      self.open_file(res.file_path)
  ...
  self.is_box0_active = False
  if res.box_index is not None and self.current_doc:
      self.current_box_idx = res.box_index
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Run a multi-file search and leave results populated while `File A` is open.
  2. Delete, move, or corrupt `File B` on disk, then click a search result belonging to `File B`. `self.open_file(res.file_path)` fails and leaves `self.current_file_path == File A` and `self.current_doc == Doc A`. Because `_select_result_index` does not verify that `current_file_path` actually changed to `res.file_path`, it jumps `Doc A` to `res.box_index` and highlights `File B`'s offsets on `Doc A`.
  3. Similarly, if the user deletes boxes from the active document after searching and clicks an older result with `res.box_index >= len(self.current_doc.boxes)`, `self.current_box_idx` is set out of bounds without validation.
- **Real Impact:** Clicking a stale or broken search result corrupts the active navigation state by jumping/highlighting inside the wrong document or setting an invalid box index.
- **Minimal Fix Direction:** After `self.open_file(res.file_path)`, compare normalized `self.current_file_path` against `res.file_path` and abort navigation on mismatch; validate `0 <= res.box_index < len(self.current_doc.boxes)` before assigning `self.current_box_idx`.

---

### BUG-A08 — Post-Modularization Seam Split: MOD-02..05 Modules Bypass `ui/legacy_seam.py` and Miss `__main__` Under `python misora.py`
- **Severity:** Medium | **Evidence Tag:** `SOURCE-OBSERVED + EDGE-CASE`
- **Exact Location:** `ui/widgets.py` (`_resolve_work_area`, `NguiColorPickerPopup._on_close`), `ui/dialogs/common.py` (`_resolve_show_paypal_button`), `ui/dialogs/mtl.py` (`_resolve_legacy_callable`, `_resolve_norm_meta_path_key`), `ui/dialogs/xuat.py` (`_resolve_legacy_symbol`) vs `ui/legacy_seam.py` (`_get_legacy_host_module`)
- **Code Evidence:**
  `​`​`python
  # ui/dialogs/common.py (same pattern in ui/widgets.py, ui/dialogs/mtl.py, ui/dialogs/xuat.py)
  def _resolve_show_paypal_button() -> bool:
      misora_mod = sys.modules.get("misora")
      return getattr(misora_mod, "SHOW_PAYPAL_BUTTON", True) if misora_mod is not None else True
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Launch Misora normally via `python misora.py` (as invoked by `misora.bat`). Python executes `misora.py` as `sys.modules["__main__"]`; when the repo directory is named `Misora-Editor`, `from misora.core import ...` falls back to `from core import ...`, so `sys.modules.get("misora")` is `None`.
  2. While MOD-06..13 mixins use `ui/legacy_seam.py` (which explicitly falls back to `sys.modules["__main__"]` when `__file__` is `misora.py`), MOD-02..05 widgets/dialogs check only `sys.modules.get("misora")`.
  3. Consequently, any host-side symbol override or feature flag on `misora.py` (`SHOW_PAYPAL_BUTTON`, `_get_work_area`, `safe_grab_release`, `translate_async`, `_get_box_uid`, `_hash_mtl_source`, `_put_queue_cancellable`, `make_collision_resistant_backup_path`) is bypassed under `python misora.py` and silently reverts to module-local fallbacks.
- **Real Impact:** Silent runtime divergence between `python misora.py` and `import misora` (e.g., `SHOW_PAYPAL_BUTTON` in `misora.py` is ignored under `__main__` launch if configured `False`), plus 4 duplicated fallback implementations prone to drift.
- **Minimal Fix Direction:** Replace the ad-hoc `sys.modules.get("misora")` helpers in `ui/widgets.py` and `ui/dialogs/{common,mtl,xuat}.py` with calls to `ui.legacy_seam.resolve_legacy_symbol` / `resolve_legacy_callable`.

---

### BUG-A09 — Adjusting Any Font Size in Customize Drawer Silently Resets Active Custom Font to Built-In Preset
- **Severity:** Medium | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `ui/mixins/side_drawer.py` (`SideDrawerMixin._build_customize_tab`, `_on_custom_font_selected`, `_on_font_pref_changed`)
- **Code Evidence:**
  `​`​`python
  # ui/mixins/side_drawer.py — _on_font_pref_changed()
  def _on_font_pref_changed(self) -> None:
      _legacy_builtin_font_presets = resolve_legacy_symbol("BUILTIN_FONT_PRESETS", BUILTIN_FONT_PRESETS)
      fam = self.var_font_family.get().strip() or self.prefs["dialogue_font_family"]
      if hasattr(self, "var_custom_font") and fam in _legacy_builtin_font_presets:
          self.var_custom_font.set("")
      ...
      self.prefs["dialogue_font_family"] = fam
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Open Customize side drawer and pick a custom `.ttf`/`.otf` font from **Custom Font** (`_on_custom_font_selected()` sets `self.prefs["dialogue_font_family"] = "MyFont"`, leaving `self.var_font_family` holding `"Global — Nunito Bold"`).
  2. Click up/down (or press Return / FocusOut) on any of the three size spinboxes (**Dialogue Size**, **Raw Script Size**, or **UI & Search Size**).
  3. All three spinboxes call `_on_font_pref_changed()`, which unconditionally reads `self.var_font_family.get()`, clears `self.var_custom_font`, overwrites `self.prefs["dialogue_font_family"]` back to `"Global — Nunito Bold"`, and persists prefs.
- **Real Impact:** Users using a custom dialogue font lose their custom font selection (both live and persisted to `misora_config.json`) whenever they change any font size in the Customize drawer.
- **Minimal Fix Direction:** Only update `self.prefs["dialogue_font_family"]` from `self.var_font_family` when the built-in font combobox triggers a dedicated `_on_builtin_font_selected()` handler, and keep `_on_font_pref_changed()` focused on size spinbox updates without clobbering `var_custom_font`.

---

### BUG-A10 — Shell Integration Clipboard Crash, Missed Background Dirty Warning, and Untracked DnD Timer
- **Severity:** Medium | **Evidence Tag:** `SOURCE-OBSERVED + EDGE-CASE`
- **Exact Location:** `ui/mixins/shell_integration.py` (`ShellIntegrationMixin._init_drag_and_drop`, `_handle_dropped_paths`, `_copy_to_clipboard`, `_launch_editor_on_file`)
- **Code Evidence:**
  `​`​`python
  # _copy_to_clipboard()
  def _copy_to_clipboard(self, text: str) -> None:
      self.clipboard_clear()
      self.clipboard_append(text)
      self.lbl_status.config(text=f"Copied to clipboard: {text}")
  `​`​`
  `​`​`python
  # _launch_editor_on_file()
  if target_path == self.current_file_path and self.is_dirty:
      warn = messagebox.askokcancel("Unsaved Changes", ...)
  `​`​`
  `​`​`python
  # _init_drag_and_drop() WNDPROC
  if dropped and not self._dnd_in_progress:
      self._dnd_in_progress = True
      self.after(50, self._handle_dropped_paths, dropped)
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Right-click a file in Search Results or Opened Files -> **Copy Full Path** / **Copy File Name** while another Windows process temporarily locks the clipboard: raw `clipboard_clear()`/`clipboard_append()` throws an unhandled `tk.TclError` (bypassing `safe_clipboard_set()`).
  2. Edit File A (dirty), switch to File B, then right-click File A in Opened Files -> **Open With -> Notepad++**: `target_path != self.current_file_path`, so it launches the external editor on the stale disk file with no unsaved-changes warning.
  3. Drop a file and immediately close the app within 50ms: the untracked `self.after(50, self._handle_dropped_paths, dropped)` fires on a destroyed Tk root without a `_destroyed`/`winfo_exists()` guard, hitting `except Exception` and invoking `messagebox.showerror` during shutdown.
- **Real Impact:** Unhandled clipboard errors under Windows clipboard contention, unwarned external edits against dirty background tabs, and shutdown callback errors on rapid drop-then-close.
- **Minimal Fix Direction:** Route `_copy_to_clipboard` through `self.safe_clipboard_set(text)` with error toast on `False`; check `self.open_documents.get(target_path, {}).get("dirty")` in `_launch_editor_on_file`; store the DnD `after` ID for cancellation in teardown and guard `_handle_dropped_paths` with `if getattr(self, "_destroyed", False) or not self.winfo_exists(): return`.

---

### BUG-A11 — `_hide_search_bar()` Focuses Unpacked `txt_continuous` in All Script View
- **Severity:** Low | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `ui/mixins/chrome.py` (`ChromeMixin._hide_search_bar`)
- **Code Evidence:**
  `​`​`python
  def _hide_search_bar(self) -> None:
      if hasattr(self, "search_frame"):
          self.search_frame.pack_forget()
          self._search_bar_visible = False
      target = self.txt_continuous if self.var_continuous_view.get() else self.txt_dialogue
      target.focus_set()
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Open a `.unity3d` story bundle and enter **All Script View** (`Ctrl+Alt+C`), where `_render_continuous_view()` unpacks `self.txt_continuous` and displays virtualized `_AllScriptPoolCard` widgets on `cont_canvas`.
  2. Press `Ctrl+F` then `Escape` (or click `✕`). `_hide_search_bar()` focuses the unmapped/hidden `self.txt_continuous` widget.
- **Real Impact:** Keyboard focus disappears into an invisible plain-text widget after dismissing Find/Replace in All Script View (and similarly focuses hidden `txt_dialogue` when Box 0 is active in Dialogue View), breaking arrow/Enter navigation until the user clicks back into the editor.
- **Minimal Fix Direction:** When `var_continuous_view.get()` and `self.current_doc` are active, focus the active visible card's `txt_body` (or `cont_canvas`); in Dialogue View with `is_box0_active`, focus `txt_box0_summary`; use `txt_continuous` only for plain-text files.

---

### BUG-A12 — `MTLEngine.translate()` Short-Circuits Non-XUAT Engines to `xuat_cache` & `_translate_llm()` Crashes on `content: null`
- **Severity:** Low | **Evidence Tag:** `SOURCE-OBSERVED + EDGE-CASE`
- **Exact Location:** `core/mtl_engine.py` (`MTLEngine.translate`, `MTLEngine._translate_llm`) and `ui/mixins/mtl_drawer.py:L735-L755`, `L1095-L1112`
- **Code Evidence:**
  `​`​`python
  # core/mtl_engine.py — MTLEngine.translate()
  if cfg.use_xuat_cache and xuat_cache:
      if hasattr(xuat_cache, "lookup_translation"):
          hit = xuat_cache.lookup_translation(raw)
          if hit is not None:
              return hit
  ...
  # core/mtl_engine.py — MTLEngine._translate_llm()
  msg = choices[0].get("message", {})
  return msg.get("content", "").strip()
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. With `MTLConfig.use_xuat_cache = True` (default) and a non-empty `self.xuat_entries`, clicking per-card **Refresh** (`bypass_cache=True`) on **Google**, **DeepL**, **Local / Sugoi**, or **LLM / OpenAI** in the MTL Drawer passes `cfg.use_xuat_cache = True` and `xuat_cache = self.xuat_entries`. `MTLEngine.translate()` returns the XUAT dictionary match before ever reaching the requested provider.
  2. Independently, if an OpenAI-compatible endpoint returns `{"choices": [{"message": {"content": null}}]}`, `msg.get("content", "")` yields `None`, causing `None.strip()` to raise `AttributeError`.
- **Real Impact:** Per-engine comparison cards in the MTL Drawer can silently return identical XUAT entries instead of live Google/DeepL/LLM outputs when `xuat_entries` contains the line; `content: null` LLM responses surface an internal `AttributeError`.
- **Minimal Fix Direction:** In `MtlDrawerMixin._dispatch_mtl_drawer_engine` and `_dispatch_mtl_all_box`, set `cfg.use_xuat_cache = (engine_name == "XUAT Cache")` so non-XUAT cards actually query their target engine; in `_translate_llm`, change to `(msg.get("content") or "").strip()`.

---

### BUG-A13 — `save_bundle_story()` Backup Timestamp Collisions & Incomplete Multi-CAB `path_id` Filter
- **Severity:** Low | **Evidence Tag:** `SOURCE-OBSERVED + EDGE-CASE`
- **Exact Location:** `core/bundle_io.py` (`save_bundle_story`)
- **Code Evidence:**
  `​`​`python
  # Backup naming (1-second granularity, no path hash/counter)
  ts = datetime.now().strftime("%Y%m%d_%H%M%S")
  bak_path = backup_dir / f"{out_path.stem}.bak_{ts}{out_path.suffix}"
  shutil.copy2(out_path, bak_path)
  `​`​`
  `​`​`python
  # Pre-save non-target hash capture ignores assets_file namespace
  for o in env.objects:
      pid = getattr(o, "path_id", None)
      if pid is not None and pid != target_path_id:
          key = _obj_key(o)
          non_target_hashes[key] = hashlib.sha256(_get_raw_bytes(o)).hexdigest()
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Two saves of the same bundle (or two same-named bundles from different subdirectories sharing one `backup_dir`, e.g., during Replace All) occur within the same wall-clock second -> `shutil.copy2` silently overwrites the first `.bak_` file.
  2. In a multi-CAB Unity3D bundle where a non-target object in another `assets_file` happens to share `path_id == target_path_id`, pre-save hashing skips it and post-save verification matches solely on `path_id` without checking `assets_file.name`.
- **Real Impact:** Potential silent overwrite of pre-edit bundle backups during rapid/batch operations, and weakened integrity verification on multi-CAB bundles with colliding `path_id`s.
- **Minimal Fix Direction:** Reuse the collision-resistant backup naming pattern (microseconds + 8-char path SHA-256 + uniqueness counter) in `save_bundle_story`, and filter/match target objects using `_obj_key(o) == _obj_key(text_asset_obj)` instead of raw `path_id`.

---

### BUG-A14 — Keyboard Autocomplete Selection Leaves `_suppress_speaker_popup = True`
- **Severity:** Low | **Evidence Tag:** `SOURCE-OBSERVED + CONCRETE-REPRO-PATH`
- **Exact Location:** `ui/mixins/speaker_autocomplete.py` (`SpeakerAutocompleteMixin._accept_speaker_autocomplete_selection`, `_restore_speaker_entry_focus`, `_on_speaker_focus_in`)
- **Code Evidence:**
  `​`​`python
  # _accept_speaker_autocomplete_selection()
  self._suppress_speaker_popup = True
  self.after_idle(self._restore_speaker_entry_focus)
  `​`​`
  `​`​`python
  # _on_speaker_focus_in()
  if getattr(self, "_suppress_speaker_popup", False):
      self._suppress_speaker_popup = False
      return
  `​`​`
- **Concrete Trigger / Failure Scenario:**
  1. Focus `entry_speaker` (popup opens).
  2. Press `Down` (`_on_speaker_nav_down` highlights an item while keyboard focus remains on `entry_speaker`), then press `Return`.
  3. `_accept_speaker_autocomplete_selection()` sets `_suppress_speaker_popup = True` and schedules `_restore_speaker_entry_focus()`.
  4. `_restore_speaker_entry_focus()` calls `entry_speaker.focus_force()`, but because `entry_speaker` never lost focus, Tk does not fire `<FocusIn>`, leaving `_suppress_speaker_popup == True`.
  5. Move focus away and Tab back into `entry_speaker`: `_on_speaker_focus_in()` consumes the stale flag and suppresses the popup instead of opening it.
- **Real Impact:** Next keyboard focus into `entry_speaker` fails to open the autocomplete popup once.
- **Minimal Fix Direction:** Reset `self._suppress_speaker_popup = False` at the end of `_restore_speaker_entry_focus()` (after `focus_force()` / `update_idletasks()`) so the flag cannot persist past the focus-restoration cycle.

---

## 4. Checked & Found Clean (False-Alarm Preemption)

1. **`core/xunity_sync.py` (`XUnitySyncManager.batch_sync`):** Verified strict `Translation\en\Text` root enforcement, 2-tier matching with `tier1_claimed_lines` preventing Tier-2 collisions, C3 same-JP/diff-EN skipping, single-batched C1 conflict callback, pre-write `(mtime_ns, size, ino, dev)` freshness checks, and cross-file atomic token accounting (`req_files.issubset(written_files)`).
2. **`core/text_encoding.py` (`detect_encoding_and_decode`, `split_lines_preserve_eol`, `write_atomic_encoded`):** Verified deterministic BOM precedence (UTF-8 BOM -> UTF-16 LE/BE -> strict UTF-8 -> CP932 with C1 control rejection), strict ASCII-only EOL splitting (no unintended splits on U+2028/U+2029), and atomic same-directory `.tmp` writes with 5-attempt Windows `os.replace` retry and cleanup in `finally:`.
3. **`ui/widgets.py` (`_ProgressTaskManager` & `ToolTip`):** Verified Rule 15 worker/UI separation — `_ProgressTaskManager` isolates high-frequency O(1) lock-protected `_latest_progress` from discrete `_lifecycle_queue` events, drops stale generations (`gen < prev_latest`), and cancels timers/events in `shutdown()`. `ToolTip` safely tears down timers and popup windows on `<Leave>`/`<Destroy>` and clamps to monitor work areas.
4. **`core/script_codec.py` (`parse`, `serialize`, `apply_to_document`):** Verified BOM and outer code-fence stripping, `@@` body line escaping/unescaping, rejection of mixed sparse/non-sparse addressing, `include_metadata="auto"` isolation against Box 0 bleed on dialogue selections, and full atomic rollback (`saved_records`/`saved_removed`) on any exception in `apply_to_document()`.
5. **`ui/legacy_seam.py` & MOD-12/MOD-13 Mixin Hygiene (`MtlDrawerMixin`, `SearchReplaceMixin`):** Verified `ui/legacy_seam.py` properly resolves both `sys.modules["misora"]` and `__main__` (`misora.py`), neither mixin imports `misora` at module scope or evaluates legacy lookups in default arguments, and neither shadows `tk.Tk` / `tk.Misc` / `tk.Wm` or sibling mixin methods.

Powered by Gemini Exporter (https://www.ai-chat-exporter.com)
