# PA-04 Implementation Plan — Experimental Continuation Box

**Contract Lock:** Issue #38 (`#issuecomment-7556953059`) · `PROJECT-LEAD-GO` · Tagged `EXPERIMENTAL`  
**Target Branch (`D:\Misora-Editor`):** `feat/pa-04-experimental-continuation-box` @ `b6e27d2` (clean working tree)  
**Internal Version Authority:** `__version__ = "1.4.15.38"` in `__init__.py` (unchanged)  
**Baseline `.pyc` Count (`D:\Misora-Editor`):** `160` (verified read-only via `py -3.12 -B -W error::SyntaxWarning`)  
**Two-Repo Boundary Policy:**
- `D:\Misora-Editor`: Read-only during `/plan`; NEVER run `git commit`, `git push`, `git reset`, `git clean`, or `git stash`. Always run Python with `py -3.12 -B -W error::SyntaxWarning` (`pre_pyc_count == post_pyc_count == 160`).
- `D:\Reference\Misora-Reference`: Hosts `PA-04_Implementation_Plan.md` (this file), and after approval/implementation hosts `PA-04_Walkthrough.md` + Win32 `PrintWindow` screenshots & `metrics.json` in `pa04_qa_screenshots\`. Only `D:\Reference\Misora-Reference` is committed and pushed.

---

## Live-Source Pre-Audit Findings

Before authoring the plan, all affected live modules and contract tests were inspected directly:

1. **AST Span & Breaker Mechanics (`core/story_ast.py`):**
   - `StoryDocument._get_box_record_span(box)` (lines 493–515) returns `(start_idx, last_seg_idx, voice_rec)`. `last_seg_idx` is the exact index of `box.segs[-1].record` in `doc.records`.
   - `StoryDocument.insert_box(index, snapshot)` (lines 759–811) anchors at `dest_start` of `boxes[index]` (AFTER intervening staging/control-flow commands). Therefore `insert_continuation_box()` MUST NOT delegate to `StoryDocument.insert_box(i + 1, ...)` and MUST instead splice directly at `anchor = last_seg_idx + 1`.
   - `StoryDocument._rebuild_boxes()` (lines 348–400) merges consecutive `print`/`tag` records only when `(kind, speaker)` match without an intervening `cmd_id in DEFAULT_BREAKER_IDS` (`{0, 1, 4, 10, 36}`), and resets `cur = None; cur_voice = ""; cur_voice_rec = None` on `cmd_id == 10` (`touch#10`).
   - **UID-preservation subtlety with `_collapse_duplicate_breakers()` (lines 517–530):** If we blindly inserted `[NEW_touch#10, new_rec, NEW_touch#10]` before an existing `OLD_touch#10` at `end_idx + 1`, `_collapse_duplicate_breakers()` would drop `OLD_touch#10` and break its `Record.uid`. Instead, inserting `[Record(cmd_id=10, cmd_name="touch", args=[]), new_rec]` at `anchor = end_idx + 1` places `NEW_touch#10` between `source_box.segs[-1]` (a text command, never a breaker) and `new_rec` (a text command), preserving any existing `OLD_touch#10` immediately following `end_idx` with its original `Record.uid` intact and zero stacked empty breakers! A trailing `touch#10` is appended ONLY in the rare edge case where a malformed `print("", ...)` normalized to `tag` would otherwise merge with an immediately following unseparated `tag` record. `_collapse_duplicate_breakers()` and `_rebuild_boxes()` then run unconditionally.
   - **Voice-cue firewall:** Even if a multi-segment source box had an interleaved `touch#12("vo_*")` or `voice#9` between segments, inserting `NEW_touch#10` (`cmd_id=10 in DEFAULT_BREAKER_IDS`) immediately before `new_rec` clears `cur_voice` and `cur_voice_rec` in `_rebuild_boxes()`, guaranteeing `voice_cue == ""` and `voice_record is None` on the continuation box.
   - **DEF-01 / DEF-02 serialization:** `Record.render_v2()` uses `escape_arg("") -> "\\e"` (lossless v2 round-trip to `""`), while `StoryDocument.to_binary()` (line 1078) encodes `""` as `" "` (`DEF-01` / `DEC-07`), preserving argument arity and preventing premature length-0 termination. Narration records strictly use `cmd_id=35` (`tag`), never colliding with Box 0 subtitle `cmd_id=32` (`cmd_32`, `DEF-02`).

2. **Chrome Mixin Contract Constraints (`ui/mixins/chrome.py` & `tests/test_mod_06_ui_mixins_chrome_extract.py`):**
   - `test_mod_06` strictly enforces **exactly 16 callables** on `ChromeMixin` (line 83) and **exactly 16 `tk.*Var`s** (line 226), plus zero `super()`, zero `after_idle()`, and zero module-scope `import misora`.
   - Therefore, PA-04 adds zero new methods and zero new Tk vars to `ChromeMixin`. It modifies only `_build_menu()` (adding `Edit -> Insert Continuation Box (Experimental)...` and caching `self._idx_edit_insert_continuation`) and `_sync_edit_menu_states()` (toggling that entry's `state` based on `current_doc`, `current_doc.boxes`, and `not is_box0_active`).

3. **Host Undo / Selection / `_widget_owners` / `DEC-19` / Dual View Interactions (`misora.py`, `ui/dual_view.py`, `ui/mixins/bottom_dock.py`):**
   - `MisoraApp._apply_delta` for `DocumentRecordsDelta` (lines 10850–10892) deep-copies `old_records`/`new_records` (preserving exact `Record.uid`s for byte-exact `to_binary()` Insert → Undo → Redo), restores `_locked_box_uids` and `_original_jp_by_uid`, updates `sync_manager` and `open_documents`, and calls `_resync_box_indices_from_uids()`.
   - **Three critical safety hardenings needed in `MisoraApp._apply_delta(DocumentRecordsDelta)`** (without altering `core/undo_journal.py` or `DocumentRecordsDelta`'s dataclass signature):
     1. Call `self._clear_widget_owners()` before replacing `self.current_doc.records` so stale widget ownership cannot bleed during Undo/Redo.
     2. Remap `self._selected_boxes` by surviving box UID (plus `-1` if Box 0 was selected and metadata remains) and sync `open_documents[open_k]["selected_boxes"]`, preventing out-of-range or shifted selection indices after Undo/Redo.
     3. Maintain `_modified_box_uids` accurately on Undo/Redo without leaving orphan UIDs: discard `outgoing_box_uids = prev_box_uids - new_box_uids` on Undo/Redo and on Redo (`not reverse`) add `incoming_box_uids = new_box_uids - prev_box_uids` (syncing `open_documents[open_k]["modified_box_uids"]`). Verified compatible with `test_stab_w1_09` Override 6(a).
   - **Tier-1 Raw Text Snapshot & Dual View (`core/raw_text_snapshot.py`, `ui/dual_view.py`, `ui/mixins/bottom_dock.py`):**
     - `resolve_raw_text_snapshot` already matches shifted original boxes by `(DialogueBoxIdentity, seg_texts)` (Pass 1) and unique actor/structure (Pass 2), while leaving the newly inserted continuation box unmatched (`original_for_current_index -> None`).
     - `_update_views()` -> `_update_raw_view()` -> `_refresh_raw_text_view()` disables `btn_restore_dialogue_box` when `original is None` and invokes `dual.refresh_source()`. Calling `dual.refresh_source()` (and `dual._sync_pool_cards()` in All Script mode) explicitly after `_update_views()` in `on_insert_continuation_box()` ensures Dual View updates in all layout states.
   - **Governance & Test Migration (`docs/project/FEATURES.md`, `docs/project/MILESTONES.md`, `tests/test_pa03_headless_contract.py`):**
     - `PA-03` is already canonically recorded in `docs/project/MILESTONES.md` (line 39: `PR #36`, `f20d33c990336e48aa94e98847d5c0705aa8f997`, `Issue #35`, closure comment `#7539533133`).
     - `tests/test_pa03_headless_contract.py` (lines 402–407) currently asserts the temporary `PA-03` pointer in `FEATURES.md`; we will migrate that governance assertion to `MILESTONES.md` when removing the temporary `PA-03` pointer from `FEATURES.md`.
   - **Dialog Package Isolation (`ui/dialogs/__init__.py`):**
     - Following `options_modal.py` and `debug_console.py`, `ui/dialogs/continuation_warning.py` will NOT modify `ui/dialogs/__init__.py` (preserving MOD-03/04/05 extraction assertions untouched).

---

## Detailed File-by-File Plan

### 1. CREATE `core/continuation_box.py`
Pure-Python module importing ONLY stdlib + `core.story_ast` (`DEFAULT_BREAKER_IDS`, `DEFAULT_TEXT_CMDS`, `Record`, `StoryDocument`).

- **Constants:**
  - `CONTINUATION_HAZARD_CMDS`: ordered mapping of the 6 nearby ADV control-flow command IDs to `(cmd_name, description)`:
    - `91`: `choice`
    - `92`: `choice_jump`
    - `122`: `flag_jump`
    - `14`: `movie`
    - `80`: `window_visible`
    - `125`: `end`
- **`scan_continuation_hazards(doc: StoryDocument, source_box_idx: int) -> tuple[str, ...]`:**
  - Return `()` safely for invalid/empty `doc`, `bool` or non-`int` `source_box_idx`, or out-of-range `source_box_idx` (including `-1` / Box 0).
  - Compute the exact adjacent record window `[scan_start, scan_end)`:
    - `scan_start = doc._get_box_record_span(doc.boxes[source_box_idx - 1])[1] + 1` if `source_box_idx > 0` else `0`
    - `scan_end = doc._get_box_record_span(doc.boxes[source_box_idx + 1])[0]` if `source_box_idx + 1 < len(doc.boxes)` else `len(doc.records)`
  - Scan active records (`r.uid not in doc.removed_records`) in `doc.records[scan_start:scan_end]`, collecting deduplicated, deterministic human-readable hazard descriptions including canonical command name and `#<cmd_id>` (e.g., `"choice (#91) — branching choice menu adjacent to this box"`).
  - Distant hazards separated by other dialogue boxes (e.g. script-ending `end (#125)` when inserting after Box #1 of a multi-box script) are NOT falsely flagged; hazards immediately before Box X, interleaved inside Box X, or immediately after Box X (including `end (#125)` after the last box) ARE flagged.
- **`insert_continuation_box(doc: StoryDocument, source_box_idx: int, *, is_box0: bool = False) -> int`:**
  - Fail-closed validation (before any mutation):
    - Reject non-`StoryDocument` or `doc is None` or empty `doc.boxes` (`ValueError`).
    - Reject `is_box0=True`, `bool` or non-`int` `source_box_idx`, or `source_box_idx < 0` (Box 0 `-1` / negative) (`ValueError`).
    - Reject `source_box_idx >= len(doc.boxes)` (`IndexError`).
    - Compute `target_idx = source_box_idx + 1`; reject `target_idx <= 0` (`ValueError`).
    - Verify `source_box = doc.boxes[source_box_idx]` has non-empty `segs` and all segment UIDs belong to `doc.records` (`ValueError`).
  - **Strict Source Anchoring:**
    - `_, end_idx, _ = doc._get_box_record_span(source_box)`
    - `anchor = end_idx + 1` (immediately after Box X's last segment record, strictly BEFORE any intervening `face`, `se`, `bgm`, `choice`, `choice_jump`, `flag_jump`, `movie`, `window_visible`, `end`, `touch#10`, or Box X+1 `vo_*`).
  - **Single Clean Segment Construction (Zero Voice/Lip-Sync Cloning):**
    - `first_rec = source_box.segs[0].record`
    - Never emit `cmd_id=12` (`touch` with `vo_*`) or `cmd_id=9` (`voice`).
    - Spoken (`source_box.kind == "print"` and `source_box.speaker != ""`):
      - `new_rec = Record(cmd_id=6, cmd_name="print", args=[source_box.speaker, ""] + list(first_rec.args[2:]), category=first_rec.category)`
    - Narration (`source_box.kind == "tag"` or blank speaker):
      - `new_rec = Record(cmd_id=35, cmd_name="tag", args=[""] + list(first_rec.args[1:]), category=first_rec.category)` (strictly `cmd_id=35`, leaving `cmd_id=32` metadata untouched per `DEF-02`).
  - **Breaker Insertion & UID Preservation:**
    - Prepare `insert_recs = [Record(cmd_id=10, cmd_name="touch", args=[]), new_rec]`.
    - Check if the next active text record after `end_idx` (with no intervening `DEFAULT_BREAKER_IDS`) would merge with `new_rec` (only possible if a malformed `print("", ...)` normalized to `tag` directly precedes an unseparated `tag`); append a trailing `Record(cmd_id=10, cmd_name="touch", args=[])` ONLY in that edge case.
    - Splice `doc.records[anchor:anchor] = insert_recs`.
    - Call `doc._collapse_duplicate_breakers()` and `doc._rebuild_boxes()`.
    - Verify `0 < target_idx < len(doc.boxes)` and `doc.boxes[target_idx].uid == new_rec.uid` (and `doc.boxes[target_idx].voice_cue == ""` and `len(doc.boxes[target_idx].segs) == 1`).
    - Return `target_idx`.

### 2. CREATE `ui/dialogs/continuation_warning.py`
Standalone modal dialog with zero module-scope `import misora`, resolving legacy callables/symbols dynamically via `ui.legacy_seam`.

- **Class `ContinuationWarningDialog(tk.Toplevel)`** and helper **`ask_continuation_box_confirmation(...) -> tuple[bool, bool]`**:
  - `master=self` on `self.var_skip_session = tk.BooleanVar(master=self, value=False)`.
  - Calls `resolve_legacy_callable("apply_window_icon", apply_window_icon)(self)`.
  - Uses `best_contrast_fg`, `_ensure_wcag_fg`, `_wcag_muted_fg` from `ui.theme_utils` (resolved via legacy seam where appropriate) to guarantee **WCAG >= 4.5:1** contrast across both Light (`Misora Purple & White`) and Dark (`Misora Dark`) themes for every text element:
    - Experimental header banner + title
    - Priconne runtime freeze / dialogue desync risk warning
    - Backup recommendation (back up `.unity3d` / script before patching)
    - Explicit CSIF block-count shift line: `CSIF block count shifts: N -> N+1`
    - Explicit `DEF-01` / `DEC-07` blank-text binary serialization note (`""` serializes as `" "` in binary ADV, `\e` in v2)
    - Detected nearby ADV control-flow hazards panel (rendered prominently in a distinct warning surface when `hazards` is non-empty, or concise "No adjacent control-flow hazards detected" note when empty)
    - Session-only checkbox: `"Don't warn again this session (memory only — not saved to config)"`
  - **Cancel/Confirm Semantics:**
    - `Cancel` button (default safe focus), `<Escape>` binding, and `WM_DELETE_WINDOW` protocol all call `_on_cancel()`, setting `self.confirmed = False`, `self.skip_session = False` (cancelling NEVER activates session-skip!), invoking `safe_grab_release(self)`, and destroying the dialog cleanly.
    - `Insert Continuation Box` button calls `_on_confirm()`, setting `self.confirmed = True`, `self.skip_session = bool(self.var_skip_session.get())`, invoking `safe_grab_release(self)`, and destroying the dialog cleanly.
  - **DPI & Geometry Fit:**
    - `transient(parent)`, `resizable(True, True)`, wrapped label widths tuned so the entire dialog including multiple hazards and both action buttons fits cleanly on 125% DPI displays (`1280x800` / `768p`) with zero button clipping, centered on `parent` and clamped within screen bounds.
  - **Teardown Safety:** Zero `after` timers left running; releases Tk var/widget refs cleanly so `weakref.ref(dialog)()` and `weakref.ref(app)()` collect to `None`.

### 3. MODIFY `ui/mixins/chrome.py`
Preserve exact **16 callables** and **16 `tk.*Var`s** (`test_mod_06`).

- **`_build_menu()`:**
  - In `self.edit_menu`, after `Select Whole Story Dialogue` + separator (and before `Copy Script Across Boxes...`), add:
    ```python
    self.edit_menu.add_command(
        label="Insert Continuation Box (Experimental)...",
        command=self.on_insert_continuation_box,
        state="disabled",
    )
    self._idx_edit_insert_continuation = self.edit_menu.index("end")
    self.edit_menu.add_separator()
    ```
  - No accelerator added (keeps `Ctrl+N` / `on_box_new()` completely untouched).
- **`_sync_edit_menu_states()`:**
  - Add a guarded block updating `self._idx_edit_insert_continuation`:
    - `can_insert = bool(doc is not None and getattr(doc, "boxes", None) and not getattr(self, "is_box0_active", False))`
    - `self.edit_menu.entryconfigure(idx_cont, state="normal" if can_insert else "disabled")`

### 4. MODIFY `misora.py`
Minimal host wiring; `on_box_new()`, `Ctrl+N`, and `btn_box_new` remain 100% untouched.

- **Imports:** Import `insert_continuation_box`, `scan_continuation_hazards` from `core.continuation_box` (both `try/except` fallback import blocks matching `core.ai_prompt_presets` / `core.raw_text_snapshot`), and `ask_continuation_box_confirmation` from `ui.dialogs.continuation_warning`.
- **`MisoraApp.__init__` (near line 486):**
  - Initialize `self._pa04_skip_warning_session: bool = False` (strictly in-memory; never read from or written to `misora_config.json`).
- **Add `MisoraApp.on_insert_continuation_box(self) -> bool`:**
  1. Fail closed on no-doc / empty-doc / `is_box0_active` / invalid `current_box_idx` (show toast/status, return `False`).
  2. Flush pending edits BEFORE mutation: `self._flush_quick_edit_session()`, then `if self._flush_active_widget() is False: return False`. Re-verify preconditions after flush.
  3. Allow cloning locked source boxes without mutating the source box or its lock state.
  4. Scan hazards: `hazards = scan_continuation_hazards(self.current_doc, source_idx)`.
  5. If `not getattr(self, "_pa04_skip_warning_session", False)`:
     - Call `confirmed, skip_session = ask_continuation_box_confirmation(...)`.
     - If `not confirmed`: return `False` (zero side effects).
     - If `skip_session`: set `self._pa04_skip_warning_session = True` (never write config!).
  6. Lift pending modified indices: `self._sync_modified_uids_from_indices()`.
  7. Capture pre-mutation snapshots (`old_records = copy.deepcopy(self.current_doc.records)`, `old_removed`, `old_locked_uids`, `old_jp_by_uid`, `old_modified_uids`, `old_selected_boxes`, plus selected box UIDs and Box 0 selection flag).
  8. Call `self._clear_widget_owners()` before mutating `self.current_doc.records`.
  9. Call `ins_idx = insert_continuation_box(self.current_doc, source_idx)` (with clean exception rollback if anything fails).
  10. Mark ONLY the new box UID in `self._modified_box_uids` (preserving prior modified UIDs; zero JP-key registration in `self._original_jp_by_uid` or `self.sync_manager` per `MAP-025`/`DEC-19`).
  11. Record ONE atomic `DocumentRecordsDelta` (preserving all untouched `Record.uid`s, `old_locked_uids`/`new_locked_uids`, `old_jp_by_uid`/`new_jp_by_uid`, `old_box_idx=source_idx`, `new_box_idx=ins_idx`) with label `f"Insert Continuation Box #{ins_idx + 1}"`. Roll back atomically if `undo_journal.record()` raises.
  12. Safely remap `self._selected_boxes` by surviving UID (plus `-1` if Box 0 was selected) and mirror `modified_box_uids` / `selected_boxes` to `open_documents[open_k]`.
  13. Call `self._resync_box_indices_from_uids()` (locked source and shifted downstream locks preserved; only new box added to `_modified_boxes`).
  14. Set `self.is_box0_active = False`, `self.current_box_idx = ins_idx`, call `self._mark_document_dirty(self.current_file_path)`.
  15. Refresh all views: `self._update_views()`, `self._sync_clean_view_to_current_box()`, explicit `dual.refresh_source()` (and `dual._sync_pool_cards()` in All Script mode), `self._dirty_state_changed()`, `self._sync_edit_menu_states()`.
  16. Focus the new box editor (`txt_dialogue` in Dialogue View when editable; All Script already focuses `ins_idx`), emit toast/status/info log, return `True`.
- **Harden `MisoraApp._apply_delta` (`DocumentRecordsDelta` branch, lines 10850–10892):**
  - Call `self._clear_widget_owners()` before replacing `self.current_doc.records`.
  - Capture selected box UIDs (and `-1`) before replacing `self.current_doc.records` and remap `self._selected_boxes` after `_rebuild_boxes()`, syncing `open_documents[open_k]["selected_boxes"]`.
  - Update `self._modified_box_uids` cleanly on Undo/Redo (`discard(prev_box_uids - new_box_uids)`, and on `not reverse` `update(new_box_uids - prev_box_uids)`), syncing `open_documents[open_k]["modified_box_uids"]`, BEFORE calling `self._resync_box_indices_from_uids()`.

### 5. UPDATE `docs/project/FEATURES.md` & `.github/workflows/ci-headless.yml`
- **`docs/project/FEATURES.md`:**
  - Record `PA-04` as `PROJECT-LEAD-GO` · `Issue #38 comment 7556953059`, tagged `EXPERIMENTAL`, cross-linked to `T-09` (menu-only `Edit -> Insert Continuation Box (Experimental)...`; `PA-05..PA-06` remain frozen).
  - Remove the temporary `PA-03` pointer (`Issue #35 comment 7526835784`).
  - Cross-link the `T-09` row to `PA-04` (`EXPERIMENTAL`, Issue #38) while keeping broader `T-09` / `T-19` reconciliation as `PROPOSAL`.
- **`.github/workflows/ci-headless.yml`:**
  - Append `tests.test_pa04_headless_contract` to Step D (total **33 suites**).
  - Preserve `permissions:\n  contents: read`.

### 6. TESTS (UPDATE 2 + CREATE 2)
- **UPDATE `tests/test_pa03_headless_contract.py`:**
  - Migrate the `PA-03` governance assertion (lines 402–407) from `docs/project/FEATURES.md` to `docs/project/MILESTONES.md` (`PA-03`, `PR #36`, `Issue #35`, `7539533133`), and assert the temporary `PA-03` pointer is removed from `docs/project/FEATURES.md`.
- **UPDATE `tests/test_pa01_layout_contract.py`:**
  - Assert `Edit -> Insert Continuation Box (Experimental)...` (`command=self.on_insert_continuation_box`) routing inside `test_six_item_menubar_and_menu_routing`.
- **CREATE `tests/test_pa04_headless_contract.py`:**
  - Strict source anchoring at `_get_box_record_span(source_box)[1] + 1` BEFORE intervening staging (`face`, `se`, `bgm`) and control-flow (`choice`, `choice_jump`, `flag_jump`, `movie`, `window_visible`, `end`) records, and BEFORE Box X+1's `vo_*`.
  - Spoken (`print`, #6) preserving speaker + extra args `args[2:]`, narration (`tag`, #35) preserving extra args `args[1:]` and `cmd_id=32` metadata untouched (`DEF-02`), multi-segment source box collapsing to 1 clean continuation segment, voice stripping (`cmd_id` 12 & 9 never cloned, interleaved `vo_*` firewalled).
  - `DEF-01` binary (`" "`) and v2 (`\e`) round-trip fidelity + single `touch#10` separation without stacked empty breakers + untouched `Record.uid` preservation (including pre-existing `touch#10` UIDs).
  - Guard rejections: `None` / non-doc / empty doc / Box 0 (`-1` and `is_box0=True`) / negative index / out-of-range / `bool` / `target_idx <= 0`.
  - Hazard scanner (`scan_continuation_hazards`): flags all 6 ADV control-flow commands (`91`, `92`, `122`, `14`, `80`, `125`) when adjacent, ignores removed records, avoids distant false positives (e.g. script-end `end#125` when inserting after Box #1), returns `()` on invalid inputs.
  - Byte-exact `to_binary()` Insert → Undo → Redo via `DocumentRecordsDelta` + untouched `Record.uid` preservation.
  - `RawTextLoadSnapshot` reconciliation: shifted original boxes resolve cleanly (`original_for_current_index` non-None), newly inserted continuation box fails closed (`None`).
  - Static/governance guards: pure-Python `core/continuation_box.py` (no `tkinter`/`misora`/`ui`), zero module-scope `import misora` in `ui/dialogs/continuation_warning.py`, `master=` on Tk vars, `safe_grab_release` & `apply_window_icon` usage, `__version__ == "1.4.15.38"`, `on_box_new()` intact, CI registration (`tests.test_pa04_headless_contract`, 33 suites, `contents: read`), `FEATURES.md` governance (`PA-04`, `PROJECT-LEAD-GO`, `Issue #38 comment 7556953059`, `EXPERIMENTAL`, `T-09`).
- **CREATE `tests/test_pa04_live_tk.py`:**
  - `Edit -> Insert Continuation Box (Experimental)...` enabled/disabled states (no doc, empty doc, Box 0 active, dialogue box active).
  - Warning dialog: Cancel (`Cancel` button, `<Escape>`, `WM_DELETE_WINDOW`) performs zero mutation and never sets `_pa04_skip_warning_session`; Confirm inserts; `"Don't warn again this session"` skips subsequent prompts in memory while `misora_config.json` remains byte-identical; WCAG >= 4.5 contrast verified in both Light and Dark themes.
  - Dialogue View, All Script View, and Dual View live verification: shifted originals resolve with Restore enabled; inserted continuation box fails closed with Restore disabled.
  - Locked source box + locked downstream box: cloning locked source succeeds without mutating source; source lock stays at `source_idx`, downstream lock shifts cleanly to `k + 1`, new box is unlocked.
  - Insert → Edit → Undo → Redo cycle: byte-exact `to_binary()` parity, zero `_widget_owners` bleed, zero orphan modified UIDs after Undo, clean selection remap.
  - `DEC-19` save verification: saving after insertion registers zero JP key for the continuation box and emits the single deduplicated `"XUAT skipped 1 box(es) without JP key"` notice + INFO log.
  - Teardown lifecycle: `weakref.ref(app)() is None` after `destroy()` + `gc.collect()`.

---

## Forbidden Paths Checklist (Strictly Untouched)

- `__init__.py` (`1.4.15.38`)
- `ui/mixins/panels.py`
- `ui/dialogs/options_modal.py`
- `ui/dialogs/__init__.py`
- `assets/icons/**`
- `docs/architecture/MISORA_SYMBOL_INDEX.md`
- `AGENTS.md`, `CHANGELOG.md`, `docs/archive/**`
- `misora_config.json`, `misora_boot_crash.log`
- Legacy `on_box_new()` / `Ctrl+N` / `btn_box_new`
- `core/story_ast.py`, `core/raw_text_snapshot.py`, `core/undo_journal.py`

---

## Verification & QA Capture Plan (Executed After Approval)

All commands executed with `py -3.12 -B -W error::SyntaxWarning` (`pre_pyc_count == post_pyc_count == 160`):

1. **BOM-safe in-memory compile** across all Python files (`__init__.py`, `misora.py`, `core/`, `ui/`, `assets/`, `tools/`, `tests/`).
2. **All 33 headless CI suites** from `.github/workflows/ci-headless.yml` (including updated `test_pa01_layout_contract`, `test_pa03_headless_contract`, `test_mod_06_ui_mixins_chrome_extract`, and new `test_pa04_headless_contract`).
3. **Live-Tk verification suites (9 suites):**
   - `tests.test_pa04_live_tk`
   - `tests.test_p3_s04_ast_mutations`
   - `tests.test_p3_s03_binary_v2`
   - `tests.test_stab_w1_05_ast_voice_span`
   - `tests.test_stab_w1_09_jpkey_provenance_xuat_clear`
   - `tests.test_v15_s09_core_fixes_54d`
   - `tests.test_pa02b_live_tk`
   - `tests.test_pa03_live_tk`
   - `tests.test_stab_w0_02_teardown_lifecycle`
4. **Win32 `PrintWindow` QA Captures & `metrics.json`** in `D:\Reference\Misora-Reference\pa04_qa_screenshots\`:
   - Warning dialog (with hazards) at 125% DPI in Light & Dark themes (verifying WCAG >= 4.5 and zero button clipping).
   - Dual View showing shifted original box (resolved, Restore enabled) vs. newly inserted continuation box (fail-closed, Restore disabled) at 125% DPI in Light & Dark themes.
5. **Final Reporting:** Save `D:\Reference\Misora-Reference\PA-04_Walkthrough.md` + `pa04_qa_screenshots\`, then commit & push ONLY `D:\Reference\Misora-Reference`. Keep `D:\Misora-Editor` uncommitted with zero `.pyc` delta and clean `git status` limited strictly to the 10 authorized in-scope paths.
