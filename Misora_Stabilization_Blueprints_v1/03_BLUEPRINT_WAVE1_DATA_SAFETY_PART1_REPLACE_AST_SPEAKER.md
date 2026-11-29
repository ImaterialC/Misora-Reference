# WAVE 1 BLUEPRINT (PART 1) — REPLACE ALL, AST INTEGRITY & SPEAKER EDITING (`1.4.15.4` – `1.4.15.7`)

**Wave Objective:** Eliminate the highest-severity data-safety, lock-bypass, undo-corruption, and AST round-trip defects without breaking `AGENTS.md §4/§6/§16`, DEF-01 binary space sentinels, or existing tests.  
**Canonical Entries Covered in Part 1:** `MAP-010`, `MAP-011`, `MAP-012`, `MAP-016`, `MAP-017`, `MAP-020`, `MAP-029`, `MAP-036`, `MAP-038`, `MAP-039`, `MAP-061`, `MAP-065`, plus `CQ-01` (12 canonical MAP entries + 1 contract question).

---

## Session 4 — `STAB-W1-01` (Target `v1.4.15.4`) — Multi-File Replace All Lock Safety & Error Visibility

**Canonical IDs:** `MAP-011` (P1 conditional — highest data-integrity risk), `MAP-010` (P2), `MAP-020` (P3).

### Technical Fix Designs

1. **`MAP-011` — Multi-File Replace All Bypassing Translation Lock on Open `.unity3d` Bundles (`misora.py:15474-15556`; `core/story_ast.py:79, 225`):**
   - **Root Cause:** `on_replace_all()` reloads `.unity3d` bundles via `load_bundle_story()`, which allocates brand-new `Record.uid` values from global `itertools.count(1)`. Comparing those fresh UIDs against `entry["locked_box_uids"]` always misses, allowing locked boxes to be overwritten on disk; subsequent cache refresh then drops the open document's locks and JP-key cache entries.
   - **Fix Design:**
     - **Authoritative Rule for Open Documents:** When a target file in Multi-File Replace All is currently open in `self.open_files` (matched via normalized canonical path), resolve locked boxes by **box index / stable structural position** (or mutate a snapshot of the open `StoryDocument` directly / map `locked_box_uids` -> locked `box_idx` set BEFORE saving) rather than comparing unrelated `Record.uid` integers across fresh reloads.
     - **Lock & JP-Key Preservation Across Cache Refresh:** Before replacing/reloading an open bundle's `StoryDocument`, snapshot `(locked_box_indices, jp_source_by_box_idx)` from the existing open doc; after reload/save succeeds, remap `locked_box_uids` and `jp_source_cache` onto the reloaded boxes' new `Record.uid`s by box index (verified against unchanged box count; if box count differs, abort/warn cleanly without silently dropping locks).
     - **Safety Check for Unopened Bundles:** If a workspace `.misora` or metadata store tracks locks for unopened files, respect it; otherwise ensure zero regressions on unopened `.unity3d` / `.txt` replace-all.
   - **Invariants:** Locked boxes MUST remain byte/text-identical before and after Multi-File Replace All; `entry["locked_box_uids"]` and immutable JP-keys for open bundles MUST survive post-replace cache refresh intact.

2. **`MAP-010` — Multi-File Replace All Swallowing Scan Errors (`misora.py:15389-15424`, `L15420 except Exception: pass`):**
   - **Root Cause:** Corrupt, locked, or decode-failed files are silently skipped without logging or reporting, causing the UI to falsely report `"No matches"` or `"Complete"` as if every file were scanned.
   - **Fix Design:** Collect `scan_errors: list[tuple[str, str]]` (`(filepath, reason)`), log each failure via `core.logger`, and surface a clear skipped-files count/details summary in both the "No matches" message and the Replace All preview/completion summary.

3. **`MAP-020` — Post-Replace-All Bundle Cache Refresh Failure Causes Memory/Disk Divergence (`misora.py:15543-15558`):**
   - **Root Cause:** If `load_bundle_story()` fails while refreshing the open-document cache after disk write succeeded, the error is logged, yet the open tab silently keeps stale pre-replace AST content while disk holds the updated bundle (a subsequent Save would silently overwrite disk with stale data).
   - **Fix Design:** If cache refresh fails after a successful disk write:
     - Mark the open document entry as `stale_disk_diverged = True` (or cleanly close/invalidate the stale cached doc with explicit user dialog warning `"Disk updated, but reload failed — please reopen file; Save disabled/warned until reloaded"`).
     - Include failed cache refreshes in the Replace All completion error summary so the user is explicitly alerted.

### Likely File Allowlist
- `misora.py` (strictly Multi-File Replace All scan, execute, lock-mapping, and cache-refresh paths)
- New regression test file `tests/test_stab_w1_01_multifile_replace_safety.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.4`, etc.) + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first tests (mocking UnityPy bundle load/save deterministically without requiring proprietary `storydata_1001005.unity3d`):
  1. Open `.unity3d` bundle with Box 0 locked and Box 1 unlocked -> Multi-File Replace All skips Box 0, updates Box 1, and preserves Box 0's lock + JP-key after cache refresh.
  2. Unreadable/corrupt file during Multi-File Replace All scan is logged AND reported in skipped-files UI summary (not hidden behind "No matches").
  3. Simulated `load_bundle_story()` failure during post-replace cache refresh flags divergence and alerts the user instead of leaving stale cache silently editable.
- Regression suites: `test_p3_s09_replace_all_backups.py`, `test_s5_bulk_replace_safety.py`, `test_s9b_replace_all_bundle_safety.py`.

---

## Session 5 — `STAB-W1-02` (Target `v1.4.15.5`) — Single-File Replace All Batch, Undo Order & Multi-Segment Safety

**Canonical IDs:** `MAP-012` (P3), `MAP-038` (P3), `MAP-039` (P2/P3).

### Technical Fix Designs

1. **`MAP-012` — `begin_batch()` Without `try...finally` (`misora.py:15272, 15299`):**
   - **Fix:** Wrap the entire single-file Replace All loop in `try: ... finally: self.undo_journal.end_batch()` (or context manager) so any mid-loop exception cannot leave the undo journal stuck in an open batch state.

2. **`MAP-038` — Recording `BoxEditDelta` Before `inject_box()` (`misora.py:15284` before `15296`):**
   - **Fix:** Capture pre-mutation snapshot (`old_speaker`, `old_text`, `old_seg_texts`), execute `doc.inject_box(...)` FIRST, and record `BoxEditDelta` ONLY after `inject_box()` succeeds — eliminating phantom undo entries on mutation failure.

3. **`MAP-039` — Single-File Replace All Dropping Multi-Segment `seg_texts` (`misora.py:15284-15296`):**
   - **Root Cause:** Single-file Replace All replaces flat `box.text` and calls `inject_box()` without `seg_texts`, flattening multi-segment pause boxes and omitting `old_seg_texts`/`new_seg_texts` in `BoxEditDelta`.
   - **Fix:** For boxes with `len(box.segments) > 1`:
     - Capture `old_seg_texts = [seg.text for seg in box.segments]` (using the exact canonical segment text accessor);
     - Perform replacement per segment (preserving pause boundaries when the match lies within segments; if a match spans across a segment boundary, handle explicitly via defined fallback while preserving `old_seg_texts` for exact Undo);
     - Pass `seg_texts=new_seg_texts` to `doc.inject_box()` and record both `old_seg_texts` and `new_seg_texts` on `BoxEditDelta`.
   - **Invariant:** Single-File Replace All followed by `Undo` and `Redo` MUST restore exact per-segment text and segment count on multi-segment boxes.

### Likely File Allowlist
- `misora.py` (strictly single-file Replace All path `L15260-15315`)
- New regression test file `tests/test_stab_w1_02_singlefile_replace_undo.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.5`, etc.) + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first tests:
  1. Exception raised inside `inject_box()` mid-loop closes undo batch cleanly (`undo_journal` not left in batch mode) AND leaves zero phantom `BoxEditDelta` for the failed box.
  2. Multi-segment box (`["Hello world", "Second pause"]`) replaced via single-file Replace All preserves 2 segments on apply, restores exact 2 segments on Undo, and reapplies exact 2 segments on Redo.
- Regression suites: `test_p3_s07_undo_locks_raw.py`, `test_s7_undo_speaker_safety.py`, `test_p3_s09_replace_all_backups.py`.

---

## Session 6 — `STAB-W1-03` (Target `v1.4.15.6`) — AST Voice-Cue Span Ownership, Empty-String v2 Round-Trip & `CQ-01`

**Canonical IDs:** `MAP-036` (P1/P2 — narrow 2-box voice-cue orphan/misattribution), `MAP-029` (P1/P2 — empty-string `""` v2 round-trip), plus **`CQ-01`** (per locked Decision A).

### Technical Fix Designs

1. **`MAP-036` — Voice-Cue Orphan / Successor Misattribution Across Intervening Records (`core/story_ast.py:455-479` vs `341-382`):**
   - **Verified Fact:** GeminiNeon's P0 destructive-wipe claim is REFUTED (`L477` unconditional `break`). The real defect (verified in `05_conflict_verification.md` Case 1(b)) occurs when Box 0 has `vo_A`, followed by a non-breaker record (e.g., `face`), followed by `print` Box 0, then Box 1 without its own voice cue: `_rebuild_boxes()` carries `cur_voice` across `face` to Box 0, but `_get_box_record_span()` stops immediately at `face`, leaving `vo_A` orphaned when Box 0 is deleted/moved so Box 1 inherits `vo_A`.
   - **Fix Design:**
     - Align `_get_box_record_span()` with `_rebuild_boxes()`'s exact voice-cue ownership rules without ever crossing into a previous dialogue box (`print`) or voice-clearing breaker command (`end`, `wait`, etc.).
     - Specifically: when walking backward from a box's first `print` record, recognize owned leading voice cue(s) even across non-breaker intervening records (e.g., `face`, `chara`), OR handle non-contiguous voice-cue records belonging exclusively to that box so deleting/cutting/moving Box 0 removes/moves `vo_A` with Box 0 and NEVER deletes unrelated intervening commands or prior boxes.
     - **CRITICAL DESIGN NOTE FOR REVIEWERS:** If a box has `[vo_A, face_X, print_0]`, deleting Box 0 must decide cleanly whether `face_X` stays while `vo_A` is removed (targeted record set / non-contiguous span ownership) vs contiguous span. **Proposed clean design:** Track owned voice-cue record UID(s)/indices explicitly on `DialogueBox` during `_rebuild_boxes()` (e.g., `box.voice_record_uids`), so delete/cut/move operates on the box's print/text records + its exact owned `vo_` record(s) WITHOUT accidentally deleting intervening `face`/`bgm`/`se` staging commands!
   - **Invariants:**
     - Deleting Box 0 in `[vo_A, face_X, print_0, print_1]` MUST leave `[face_X, print_1]` with `Box 1.voice == ""` (no orphan `vo_A`, no lost `face_X`, no corruption of any prior box).
     - Case 1(a) safety invariant MUST remain intact: deleting Box 1 NEVER deletes Box 0.

2. **`MAP-029` — Empty-String `""` Argument Breaks `to_v2_text()` / `from_v2_text()` Round-Trip (`core/story_ast.py:143-178, 227-243, 1067-1077`):**
   - **Root Cause:** `escape_arg("")` outputs an empty line; `from_v2_text()` treats blank lines as record delimiters, splitting the record and spawning spurious `(0, 'Other', [])` records.
   - **CRITICAL INVARIANT (DEF-01):** Binary space sentinel `" "` (single ASCII space) is used in Princess Connect story binaries and MUST round-trip byte-identically without colliding with empty string `""`.
   - **Fix Design:**
     - Introduce a dedicated, collision-free escape sentinel in `escape_arg()` / `unescape_arg()` for empty string `""` (for example, an explicit escape token such as `\0` or `""` sentinel only when raw arg is `""`, escaping literal `\0` if present — verify exact v2 escape table in `core/story_ast.py:143-178` so backward compatibility with existing v2 text files and `test_p3_s03_binary_v2.py` is 100% preserved).
     - Ensure `from_v2_text(to_v2_text(doc))` produces identical `(cmd_id, cmd_name, args)` tuples for records containing `""`, `" "`, `["a", "", "b"]`, and trailing `""` arguments.

3. **`CQ-01` (`core/story_ast.py:596-671`):**
   - Implement the exact locked ruling from **Decision A** (`01_OPEN_CONTRACT_DECISIONS.md`) after auditing all repo-wide `inject_box(` callers.

### Likely File Allowlist
- `core/story_ast.py`
- New regression test file `tests/test_stab_w1_03_ast_voice_v2_roundtrip.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.6`, etc.) + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first tests:
  1. `[vo_A, face_X, print_0, print_1]`: deleting Box 0 removes `vo_A` + `print_0`, preserves `face_X`, and leaves Box 1 with no voice cue.
  2. `[print_0, vo_B, face_Y, print_1]`: deleting Box 1 preserves Box 0 and `face_Y`, removes `vo_B` + `print_1`.
  3. `to_v2_text` -> `from_v2_text` round-trip with `args=["", " ", "hello", ""]` produces exact identical records (zero spurious `(0, 'Other', [])` records) and preserves DEF-01 `" "` byte-for-byte.
  4. `CQ-01` unit test matching locked Decision A.
- Regression suites: `test_misora_core.py`, `test_p3_s03_binary_v2.py`, `test_p3_s04_ast_mutations.py`, `test_p3_s19_raw_commands_edit.py`.

---

## Session 7 — `STAB-W1-04` (Target `v1.4.15.7`) — Speaker Rename Multi-Segment & Undo Snapshot/Ordering

**Canonical IDs:** `MAP-016` (P2 — apply path), `MAP-065` (P2 — undo path, split per `SPLIT-SOURCE RULE`), `MAP-061` (P3), `MAP-017` (P3).

### Technical Fix Designs

1. **`MAP-016` + `MAP-065` + `MAP-061` (`misora.py:12996-13011`, `_commit_speaker_edit()`):**
   - **Three Distinct Mechanisms (MUST all be verified separately):**
     - `MAP-016` (apply path, `L13011`): `_commit_speaker_edit()` omits `seg_texts`, flattening multi-segment boxes on speaker rename.
     - `MAP-065` (undo path, `L12996-13008`): `BoxEditDelta` omits `old_seg_texts` and `new_seg_texts`, losing per-segment snapshots on Undo/Redo even when apply preserves them.
     - `MAP-061` (ordering, `L12996` vs `L13011`): Undo delta is recorded before `inject_box()` mutates the document.
   - **Mandatory Locked 6-Step Isolated Probe for `MAP-065` (Failing-First Proof Before Patch):**
     1. Capture original 2-segment snapshot (`orig_seg_texts`).
     2. Temporarily wrap ONLY the initial `inject_box()` invocation during `_commit_speaker_edit()` inside a `try: ... finally:` block, forwarding `orig_seg_texts`.
     3. Confirm initial speaker mutation preserves both segments (isolating out `MAP-016`).
     4. Confirm the recorded `BoxEditDelta` still has `old_seg_texts is None` and `new_seg_texts is None`.
     5. Restore original `inject_box()` unconditionally in `finally:`.
     6. Execute real `on_undo()` and `on_redo()` and observe segment-snapshot loss (`MAP-065`).
   - **Unified Fix in `_commit_speaker_edit()`:**
     - Capture `old_seg_texts = [seg.text for seg in box.segments]` before mutation;
     - Execute `doc.inject_box(idx, new_speaker, cur_text, seg_texts=old_seg_texts)` FIRST (`MAP-016` + `MAP-061`);
     - Capture `new_seg_texts = [seg.text for seg in doc.boxes[idx].segments]`;
     - Record `BoxEditDelta(..., old_seg_texts=old_seg_texts, new_seg_texts=new_seg_texts)` ONLY after `inject_box()` succeeds (`MAP-065` + `MAP-061`).

2. **`MAP-017` — Paste-Script Preview Recording Undo Before `apply_to_document()` (`misora.py:18966-18981`, `_show_paste_preview_and_apply()`):**
   - **Root Cause:** Undo delta is pushed before `apply_to_document()` executes; if apply raises, a phantom undo entry remains on the stack.
   - **Fix:** Snapshot pre-apply state (`old_v2` / before-state), call `apply_to_document()` FIRST, and push the undo delta ONLY after `apply_to_document()` succeeds.

### Likely File Allowlist
- `misora.py` (strictly `_commit_speaker_edit()` and `_show_paste_preview_and_apply()`)
- New regression test file `tests/test_stab_w1_04_speaker_paste_undo.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.7`, etc.) + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first tests covering ALL 4 IDs independently:
  1. `MAP-016`: Speaker rename on 2-segment box preserves both segments after apply.
  2. `MAP-065`: Locked 6-step isolated probe (with `try...finally`) proves `old_seg_texts`/`new_seg_texts` are populated and exact 2-segment snapshots survive `on_undo()` and `on_redo()`.
  3. `MAP-061`: Simulated exception in `inject_box()` during `_commit_speaker_edit()` leaves zero phantom entry in undo journal.
  4. `MAP-017`: Simulated exception in `apply_to_document()` during `_show_paste_preview_and_apply()` leaves zero phantom entry in undo journal.
- Regression suites: `test_s7_undo_speaker_safety.py`, `test_v15_s03_all_script_preview_paste.py`, `test_p3_s07_undo_locks_raw.py`.
