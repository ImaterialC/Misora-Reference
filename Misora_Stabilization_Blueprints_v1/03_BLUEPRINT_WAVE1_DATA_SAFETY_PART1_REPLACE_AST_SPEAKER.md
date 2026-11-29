# WAVE 1 BLUEPRINT (PART 1) — REPLACE ALL, SPEAKER/PASTE UNDO & AST INTEGRITY (`STAB-W1-01`..`STAB-W1-05`)

**Wave Objective:** Eliminate critical data-corruption, lock-bypass, multi-segment flattening, and AST round-trip defects while preserving `AGENTS.md §3/§4/§5/§6`, DEF-01 `" "` binary sentinels, and backward-compatible v2 parsing.  
**Exact Canonical Entries Covered in Part 1 (6 canonical + `CQ-01` + `STAB-EXTRA-01`):** `MAP-010`, `MAP-011`, `MAP-016`, `MAP-036`, `MAP-064`, `MAP-065`, plus `CQ-01` (Decision A1) and `STAB-EXTRA-01`.  
**CRITICAL ORDERING LOCK:** `STAB-W1-03` (`MAP-016`/`MAP-065`, fixing `misora.py:18959`) MUST execute BEFORE `STAB-W1-04` (`CQ-01` A1 `ValueError`).

---

## `STAB-W1-01` — Multi-File Replace All Lock Safety, Scan Errors & Cache Refresh

**Exact Canonical IDs:** `MAP-010` (P2-P3), `MAP-011` (P1-P2).

### Technical Fix Designs

1. **`MAP-011` — Open `.unity3d` Translation Lock Bypass & Cache Divergence (`misora.py:15455-15558`; `core/story_ast.py:79, 225`):**
   - **Pre-Scan Active State Sync:** Call `self._save_active_document_state()` at the start of Multi-File Replace All so `open_documents[active_k]["locked_box_uids"]` is synchronized with `self._locked_box_uids`. Match open files via normalized canonical path (`os.path.normcase(os.path.abspath(...))`).
   - **Explicit Dirty Open-Document Rule (Prevent Silent Overwrite of Unsaved Edits):**
     - If an open target file (`.unity3d` or `.txt`) has unsaved edits (`dirty == True`), **do NOT blindly reload from disk and overwrite unsaved in-memory edits** (where box indices may also have shifted). Instead, skip dirty open files during multi-file disk Replace All and report them explicitly in the preview/completion summary (`"Skipped N dirty open file(s) — save or revert first"`), ensuring 100% single-source consistency and zero accidental data loss.
   - **Shared Lock & JP-Key Remap Helper (Reused by `STAB-W1-08` `BulkFileDelta` Undo & `STAB-W1-09`):**
     - Extract a single canonical helper `_snapshot_and_remap_doc_metadata(old_doc, old_entry, new_doc)` used across Multi-File Replace All AND `BulkFileDelta` rollback:
       1. Snapshot `old_uids`, `locked_box_indices`, `get_document_stable_locks(...)` (`misora.py:1561-1595`), and `original_jp_by_uid` keyed by box index BEFORE disk write/reload.
       2. Enforce locks by `locked_box_indices` (validated against `len(disk_doc.boxes) == len(old_doc.boxes)` — if box count differs on disk vs memory, ABORT replacement for that file and warn user instead of remapping locks to the wrong boxes!).
       3. After save + reload succeeds, verify `len(new_doc.boxes) == len(old_doc.boxes)`; remap `locked_box_uids` and `original_jp_by_uid` to new `Record.uid`s; call `sync_manager.unregister_jp_keys(old_uids)` and `register_jp_keys(new_jp_map)`; update `self.current_doc`, `self.current_unity_env`, `self.current_text_obj`, `self._locked_box_uids`, and `_resync_box_indices_from_uids()` if active.
     - *(Note: Do NOT assume any `.misora` unopened lock store exists unless proven by repo grep at preflight.)*
   - **Cache Refresh Failure Guard (`misora.py:15543-15558`):**
     - If `load_bundle_story()` fails AFTER disk write succeeded, set `entry["stale_disk_diverged"] = True`, alert the user explicitly in the completion summary, AND enforce an active guard in `on_save()` and `_save_document_entry()` that refuses silent Save of a `stale_disk_diverged` document until reloaded or explicitly confirmed.
   - **Multi-Segment Consistency (`misora.py:15495`):** Apply the same multi-segment preservation helper used in `STAB-W1-02` (never flatten multi-segment boxes on disk replace).

2. **`MAP-010` — Per-File Scan Error Visibility (`misora.py:15389-15424`, `L15420 except Exception: pass`):**
   - Collect `scan_errors: list[tuple[str, str]]`, log each failure via `core.logger`, and surface skipped-file counts and paths in BOTH `"No matches"` and Replace All preview/completion dialogs.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_01_multifile_replace_safety.py`:
  1. Clean open `.unity3d` bundle with Box 0 locked and Box 1 unlocked: Multi-File Replace All preserves Box 0 verbatim, updates Box 1, and preserves Box 0 lock + JP-key cache after reload (including when active tab).
  2. Dirty open `.unity3d` bundle with unsaved edits is skipped and reported (in-memory edits untouched).
  3. Structural mismatch (`len(disk_doc.boxes) != len(open_doc.boxes)`) aborts lock remap and warns without corrupting locks.
  4. Corrupt/unreadable file during scan is logged and surfaced in summary (never hidden behind `"No matches"`).
  5. Failed post-replace cache refresh marks `stale_disk_diverged = True` and blocks silent `on_save()` overwrite.
- Regression suites: `test_p3_s09_replace_all_backups.py`, `test_s5_bulk_replace_safety.py`, `test_s9b_replace_all_bundle_safety.py`.

---

## `STAB-W1-02` — Single-File Replace All Hardening (`STAB-EXTRA-01`)

**Tracked ID:** `STAB-EXTRA-01` *(Real source findings at `misora.py:15268-15315`; kept distinct from canonical `MAP-012/038/039` per `SPLIT-SOURCE RULE`.)*

### Technical Fix Designs
1. **`begin_batch()` Exception Safety (`L15272, 15299`):** Wrap the replacement loop in `try: ... finally: self.undo_journal.end_batch()`.
2. **Transactional Mutation + Undo Ordering (`L15284` vs `L15296`):**
   - Capture pre-mutation snapshot (`old_speaker`, `old_text`, `old_seg_texts = [s.text for s in box.segs]`).
   - Execute `doc.inject_box(...)` FIRST.
   - Record `BoxEditDelta` ONLY after `inject_box()` succeeds; if recording the delta fails, roll back the box via `doc.inject_box(idx, old_speaker, old_text, seg_texts=old_seg_texts)` before re-raising so document and undo journal never diverge.
   - Also add `self._modified_box_uids.add(box.uid)` alongside `self._modified_boxes.add(idx)` (`L15297`).
3. **Multi-Segment Preservation Rule (`box.segs` — NEVER `box.segments`):**
   - For boxes with `len(box.segs) > 1`:
     - Perform replacement per segment (`new_seg_texts`).
     - If one or more segments changed: pass `seg_texts=new_seg_texts` to `doc.inject_box()` and record exact `old_seg_texts` and post-apply `new_seg_texts` on `BoxEditDelta`.
     - **Explicit Cross-Segment Boundary Rule:** If a match spans across a pause/segment boundary (so per-segment replacement yields 0 hits even though flat text matched), **skip that boundary-spanning match and report `cross_segment_skipped_count`** in the completion status rather than silently flattening pause boundaries.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_02_singlefile_replace_undo.py`:
  1. Exception in `inject_box()` mid-loop closes undo batch cleanly (`in_batch == False`) with zero phantom `BoxEditDelta`.
  2. Exception in undo journal recording rolls back the box mutation cleanly.
  3. Multi-segment box (`["Hello world", "Second pause"]`) replaced within segments preserves 2 segments across Apply -> Undo -> Redo.
  4. Cross-segment match (`"worldSecond"` or `"world Second"` across segment boundary) is skipped and reported without flattening pause boundaries.
- Regression suites: `test_p3_s07_undo_locks_raw.py`, `test_s7_undo_speaker_safety.py`, `test_p3_s09_replace_all_backups.py`.

---

## `STAB-W1-03` — Speaker Rename & Paste-Script Multi-Segment + Undo Snapshot (`MUST PRECEDE STAB-W1-04`)

**Exact Canonical IDs:** `MAP-016` (P2 — apply-path flattening at `_commit_speaker_edit` `L13011` AND `_show_paste_preview_and_apply` `L18956-18995`), `MAP-065` (P2 — undo-path missing `old_seg_texts`/`new_seg_texts` & pre-mutation recording at `L12996-13008`).

### Technical Fix Designs

1. **Mandatory Locked 6-Step Isolated Failing-First Probe for `MAP-065` (Using `box.segs` + `try...finally`):**
   1. Capture original 2-segment snapshot `orig_seg_texts = [s.text for s in box.segs]`.
   2. Wrap ONLY the initial `inject_box()` call during `_commit_speaker_edit()` inside `try: ... finally:`, forwarding `orig_seg_texts`.
   3. Confirm initial mutation preserves both segments (isolating out `MAP-016`).
   4. Confirm recorded `BoxEditDelta` still has `old_seg_texts is None` and `new_seg_texts is None`.
   5. Restore original `inject_box()` unconditionally in `finally:`.
   6. Execute real `on_undo()` and `on_redo()` and verify segment-snapshot loss (`MAP-065`).

2. **Fix in `_commit_speaker_edit()` (`misora.py:12949-13045`):**
   - Capture `box_uid = box.uid`, `old_speaker = box.speaker`, `old_text = box.clean_text`, `old_seg_texts = [s.text for s in box.segs]`.
   - **Un-Committed Text Guard:** Pass `seg_texts=old_seg_texts` ONLY when `cur_tx == old_text` (pure speaker rename); if user edited dialogue text in `txt_dialogue` before changing speaker (`cur_tx != old_text`), do NOT discard `cur_tx` — pass `seg_texts=None` so `cur_tx` is preserved, while still recording `old_seg_texts` for lossless Undo.
   - Mutate FIRST via `doc.inject_box(...)`; re-resolve updated box by `box_uid` (protecting `BUG-02` `print <-> tag` conversion); capture `new_seg_texts = [s.text for s in updated_box.segs]`.
   - Push `BoxEditDelta(..., old_seg_texts=old_seg_texts, new_seg_texts=new_seg_texts)` ONLY after mutation succeeds (rolling back mutation if journal push raises); add `self._modified_box_uids.add(updated_box.uid)`.

3. **Fix in `_show_paste_preview_and_apply()` (`misora.py:18950-18995` — Second Half of `MAP-016` + Pre-Requisite for `CQ-01` A1):**
   - **CRITICAL FIX (`misora.py:18959`):** Remove the buggy `new_segs = [new_blk.text] if len(old_box.segs) > 1 else None` (which created length-1 `new_seg_texts` on 2-segment boxes and would crash Redo under `CQ-01` A1!).
   - Snapshot `(old_speaker, old_text, old_seg_texts = [s.text for s in old_box.segs])` for each targeted box BEFORE `apply_to_document()`.
   - Execute `apply_to_document()` FIRST.
   - ONLY after `apply_to_document()` succeeds, read `new_speaker = doc.boxes[b_idx].speaker` and `new_seg_texts = [s.text for s in doc.boxes[b_idx].segs]` from the actual updated boxes, push `BoxEditDelta` entries, and update `self._modified_box_uids`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_03_speaker_paste_undo.py`:
  1. Full pipeline invariant gate: `Speaker Rename -> Apply -> Undo -> Redo -> Save -> Reload` preserves exact segment count, per-segment text, speaker, unmanaged args, and binary arity.
  2. `MAP-065` locked 6-step isolated probe (with `try...finally`).
  3. Un-committed dialogue edit + speaker rename does NOT discard typed dialogue text, and Undo restores original 2 segments.
  4. Exception in `inject_box()` (speaker) or `apply_to_document()` (paste preview) leaves zero phantom undo entries and consistent model state.
  5. Multi-segment Paste-Script preview Apply -> Undo -> Redo records valid `len(new_seg_texts) == len(box.segs)` (ready for `CQ-01` A1).
- Regression suites: `test_s7_undo_speaker_safety.py`, `test_v15_s03_all_script_preview_paste.py`, `test_p3_s07_undo_locks_raw.py`.

---

## `STAB-W1-04` — Empty-String v2 Round-Trip & `inject_box()` Contract (`AFTER STAB-W1-03`)

**Exact Canonical IDs:** `MAP-064` (P2 — empty-string `""` v2 round-trip, `core/story_ast.py:143-178, 1067-1077`), plus **`CQ-01`** (Locked Decision A1, `core/story_ast.py:596-671`).

### Technical Fix Designs

1. **`MAP-064` — Collision-Free Empty-String Sentinel in `escape_arg()` / `unescape_arg()` (`core/story_ast.py:143-199, 1067-1077`):**
   - Pre-flight check: verify `escape_arg("")` currently returns `""` (blank line) and verify `from_v2_text()` splits records on blank lines.
   - Use whole-line sentinel `r"\e"` (verify zero conflict in existing v2 escape table):
     - At top of `escape_arg(s)`: `if s == "": return r"\e"`. (Literal `r"\e"` continues to backslash-escaping -> `r"\\e"` — zero collision; DEF-01 `" "` continues to `r"\s"` — zero collision.)
     - At top of `unescape_arg(s)` (after `\b64:` check, NOT inside single-char dict `m`!): `if s == r"\e": return ""`.
   - Confirm `from_v2_text()` treats `\e` as a valid argument line, never a blank record separator, and verify golden-corpus compatibility with all existing v2 text fixtures in `tests/`.

2. **`CQ-01` — Decision A1 Enforcement (`core/story_ast.py:596-671`):**
   - Run repo-wide grep for `inject_box(` across `misora.py`, `core/`, `tests/` to confirm zero remaining mismatched callers.
   - Add validation BEFORE any mutation: `if seg_texts is not None and len(seg_texts) != len(box.segs): raise ValueError(...)`.
   - Keep existing 3-branch redistribution fallback ONLY for `seg_texts is None`; update docstring explicitly.
   - Add defensive guard in `misora.py:_apply_delta(BoxEditDelta)` if `target_segs` ever mismatches `len(box.segs)` after external mutation.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_04_v2_empty_and_inject_contract.py`:
  1. `MAP-064`: `to_v2_text` -> `from_v2_text` round-trip on `args = ["", " ", "hello", r"\e", r"\\e", ""]` yields exact identical `(cmd_id, cmd_name, args)` tuples, zero spurious `(0, 'Other', [])`, and byte-identical DEF-01 `" "` via `to_binary()`.
  2. Golden corpus: all legacy v2 text strings in existing test suites parse identically.
  3. `CQ-01`: `seg_texts=None` uses fallback; matching length updates each segment; too-short and too-long `seg_texts` raise `ValueError` with ZERO mutation to `records`, `boxes`, `removed_records`, or raw args (tested on 1-segment and multi-segment boxes).
- Regression suites: `test_misora_core.py`, `test_p3_s03_binary_v2.py`, `test_p3_s04_ast_mutations.py`, `test_p3_s19_raw_commands_edit.py`, `test_stab_w1_03_speaker_paste_undo.py`.

---

## `STAB-W1-05` — AST Voice-Cue Span Ownership (`MAP-036` Dedicated Session)

**Exact Canonical ID:** `MAP-036` (P2-low — narrow two-box voice-cue orphan; GeminiNeon P0 destructive-wipe remains REFUTED).

### Technical Fix Design (`core/story_ast.py:341-382, 455-479` + All 5 Callers)
- **Narrow Non-Contiguous Ownership Helper (Avoid Over-Refactored Global Rewrites):**
  - Record the effective owned `voice_record: Optional[Record]` on `Box` during `_rebuild_boxes()` using the exact existing `DEFAULT_BREAKER_IDS` clearing rules (so `[vo_1, face, vo_2, print]` binds the effective voice cue matching `_rebuild_boxes()`).
  - Add a focused helper `_get_box_owned_record_indices(box)` returning the exact non-contiguous set `{seg.record indices} | ({voice_record index} if owned)` — NEVER swallowing unrelated intervening staging commands (`face`, `bgm`, `se`).
  - **Audit & Align ALL 5 Callers of `_get_box_record_span()`:**
    1. `delete_boxes()` (`L844`): remove ONLY owned record indices (`vo_A` + box `print`/text records) in one undoable operation so `face_X` stays in place and Box 1 does NOT inherit `vo_A`.
    2. `replace_box()` (`L785`): replace cleanly without stranding owned `vo_*` or deleting `face_X`.
    3. `move_box()` (`L887, 922`): move owned `vo_*` + box text records together (leaving `face_X` in place), anchoring insertion at `min(target_first_seg_idx, target_voice_idx)` so inserting before `[vo_B, face_Y, print_1]` never splits `vo_B` from Box 1!
    4. `insert_box()` (`L747/751/756`): when inserting before a target box with `[vo_B, face_Y, print_1]`, place new box + `touch#10` breaker BEFORE `vo_B` (`min(first_seg_idx, voice_idx)`), preventing `touch#10` from detaching `vo_B` from Box 1.
    5. `set_box_kind()` (`L511`): verify span handling preserves `vo_*` and `face_X`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_05_ast_voice_span.py`:
  1. `[vo_A, face_X, print_0, print_1]`: deleting Box 0 removes `vo_A` + `print_0`, preserves `face_X`, leaves `Box 1.voice == ""`; Undo restores `vo_A` to its exact original position (`to_binary()` byte-identical!).
  2. `[print_0, vo_B, face_Y, print_1]`: deleting Box 1 preserves Box 0 and `face_Y`, removes `vo_B` + `print_1`; inserting a box before Box 1 keeps `vo_B` attached to Box 1.
  3. Multiple voice cues `[vo_A, vo_B, face_X, print_0, print_1]` and Box 0 metadata interaction verified cleanly.
  4. `move_box` and `replace_box` preserve `face_X` and never orphan voice cues.
- Regression suites: `test_misora_core.py`, `test_p3_s03_binary_v2.py`, `test_p3_s04_ast_mutations.py`.
