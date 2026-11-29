# WAVE 1 BLUEPRINT (PART 1) — REPLACE ALL, SPEAKER/PASTE UNDO & AST INTEGRITY (`STAB-W1-01`..`STAB-W1-05`)

**Wave Objective:** Eliminate critical data-corruption, lock-bypass, multi-segment flattening, and AST round-trip defects while preserving `AGENTS.md §3/§4/§5/§6`, DEF-01 `" "` binary sentinels, and backward-compatible v2 parsing.  
**Exact Canonical Entries Covered in Part 1 (6 canonical + `CQ-01` + `STAB-EXTRA-01`):** `MAP-010`, `MAP-011`, `MAP-016`, `MAP-036`, `MAP-064`, `MAP-065`, plus `CQ-01` (`DEC-17`) and `STAB-EXTRA-01`.  
**CRITICAL ORDERING LOCK:** `PRE-W1-DOCS` (`DEC-17..21` recorded in `docs/project/DECISIONS.md`) MUST complete before Wave 1 starts, AND `STAB-W1-03` (`MAP-016`/`MAP-065`, fixing `misora.py:18959`) MUST execute BEFORE `STAB-W1-04` (`CQ-01` A1 `ValueError`).

---

## `STAB-W1-01` — Multi-File Replace All Lock Safety, Scan Errors & Cache Refresh

**Exact Canonical IDs:** `MAP-010` (P2-P3), `MAP-011` (P2).

### Technical Fix Designs

1. **`MAP-011` — Open `.unity3d` Translation Lock Bypass & Cache Divergence (`misora.py:15440-15558`; `core/story_ast.py:79, 225`):**
   - **Pre-Scan Active State Sync:** Call `self._save_active_document_state()` at the start of Multi-File Replace All so `open_documents[active_k]["locked_box_uids"]` is synchronized with `self._locked_box_uids`. Match open files via normalized canonical path (`os.path.normcase(os.path.abspath(...))`).
   - **Dirty Open-Document Handling (`BUG-24` Parity Check):** Preflight MUST inspect `tests/test_p3_s09_replace_all_backups.py` (`misora.py:15442`, `"Unsaved Changes in Open Files"` prompt) so existing `BUG-24` tests do NOT regress. Preserve the refuse/prompt safety gate on dirty open files (never silently reload from disk over unsaved in-memory edits).
   - **Structural-Signature Identity Check (NEVER Ordinal-Only Remap!):**
     - Extract shared helper `_snapshot_and_remap_doc_metadata(old_doc, old_entry, new_doc)` reused by `STAB-W1-08` (`BulkFileDelta` rollback) and `STAB-W1-09` (`_remap_locks_and_jp_keys`).
     - **Hard Rule:** `len(disk_doc.boxes) == len(old_doc.boxes)` is ONLY a pre-check, **NEVER** sufficient proof of box identity (`[Dialog A, Dialog B]` -> `[Dialog B, Dialog A]` has equal count `2` yet would migrate Lock A onto Dialog B).
     - Build per-box structural signatures (`(box.kind, box.speaker, len(box.segs), original_jp_or_pre_replace_clean_text, command_ids_tuple)` / `get_document_stable_locks()` at `misora.py:1561-1595`):
       * Pre-replace lock lookup: verify every locked `old_doc` box matches its target `disk_doc` box uniquely by structural signature. If box count differs, boxes were swapped, OR duplicate-content boxes make a locked box ambiguous -> **ABORT replacement for that file** and report in warnings/errors.
       * Post-replace reload remap: verify each reloaded box matches its expected pre- or post-replace signature uniquely before remapping `locked_box_uids` and `original_jp_by_uid` to new `Record.uid`s; call `sync_manager.unregister_jp_keys(old_uids)` and `register_jp_keys(new_jp_map)`; refresh `self.current_doc`, `self.current_unity_env`, `self.current_text_obj`, `self._locked_box_uids`, and `_resync_box_indices_from_uids()` if active.
   - **Cache Refresh Failure Guard (`DEC-21`, `misora.py:15543-15558`):** If `load_bundle_story()` fails AFTER disk write succeeded, set `entry["stale_disk_diverged"] = True`, alert user in summary, and enforce the `DEC-21` prompt guard in `on_save()` / `_save_document_entry()` (checked BEFORE `DEC-18` `source_fingerprint`).
   - **Shared Multi-Segment Replacement Helper (`misora.py:15495`):** Implement shared per-segment replacement helper directly in `STAB-W1-01` (reused in `STAB-W1-02`).

2. **`MAP-010` — Per-File Scan Error Visibility (`misora.py:15389-15424`, `L15420 except Exception: pass`):**
   - Collect `scan_errors: list[tuple[str, str]]`, log each failure via `core.logger`, and surface skipped-file counts/paths in BOTH `"No matches"` and Replace All preview/completion dialogs.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_01_multifile_replace_safety.py`:
  1. Clean open `.unity3d` bundle with Box 0 locked and Box 1 unlocked: Box 0 preserved verbatim, Box 1 updated, Box 0 lock + JP-key preserved after reload (including active tab).
  2. **2-Box Swap Test (Same Count, Swapped Order):** Disk `[Dialog B, Dialog A]` vs open `[Dialog A (locked), Dialog B]` aborts safely without moving Lock A onto Dialog B.
  3. **Duplicate-Content Ambiguity Test:** Ambiguous duplicate locked boxes abort cleanly without mis-assigning locks.
  4. Dirty open `.unity3d` bundle respects `BUG-24` guard.
  5. Corrupt/unreadable file during scan is logged and surfaced (never hidden behind `"No matches"`).
  6. Failed post-replace cache refresh sets `stale_disk_diverged = True` and triggers `DEC-21` guard on `on_save()`.
- Regression suites: `test_p3_s09_replace_all_backups.py`, `test_s5_bulk_replace_safety.py`, `test_s9b_replace_all_bundle_safety.py`.

---

## `STAB-W1-02` — Single-File Replace All Hardening (`STAB-EXTRA-01`)

**Tracked ID:** `STAB-EXTRA-01` *(Real source findings at `misora.py:15268-15315`; distinct from canonical `MAP-012/038/039` per `SPLIT-SOURCE RULE`.)*

### Technical Fix Designs
1. **`begin_batch()` Exception Safety (`L15272, 15299`):** Wrap the replacement loop in `try: ... finally: self.undo_journal.end_batch()`.
2. **Transactional Mutation + Undo Ordering (`L15284` vs `L15296`):** Capture pre-mutation snapshot (`old_speaker`, `old_text`, `old_seg_texts = [s.text for s in box.segs]`), execute `doc.inject_box(...)` FIRST, record `BoxEditDelta` ONLY after `inject_box()` succeeds (rolling back the box on journal error), and add `self._modified_box_uids.add(box.uid)` alongside `self._modified_boxes.add(idx)`.
3. **Multi-Segment Preservation (`box.segs`, reusing helper from `STAB-W1-01`):** Replace per segment; if a match spans across a pause/segment boundary (0 per-segment hits despite flat match), **skip that boundary-spanning match and report `cross_segment_skipped_count`** in status rather than flattening pause boundaries.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_02_singlefile_replace_undo.py`: mid-loop `inject_box()` raise (`in_batch == False`, 0 phantom deltas), journal-push raise rollback, 2-segment Apply -> Undo -> Redo, and cross-segment match skip-and-report.
- Regression suites: `test_p3_s07_undo_locks_raw.py`, `test_s7_undo_speaker_safety.py`, `test_p3_s09_replace_all_backups.py`.

---

## `STAB-W1-03` — Speaker Rename & Paste-Script Multi-Segment + Transactional Undo (`MUST PRECEDE STAB-W1-04`)

**Exact Canonical IDs:** `MAP-016` (P2 — `_commit_speaker_edit` `L13011` AND `_show_paste_preview_and_apply` `L18956-18995`), `MAP-065` (P2 — undo-path missing `old_seg_texts`/`new_seg_texts` & pre-mutation recording at `L12996-13008`).

### Technical Fix Designs

1. **Mandatory Locked 6-Step Isolated Failing-First Probe for `MAP-065` (Using `box.segs` + `try...finally`):**
   1. Capture `orig_seg_texts = [s.text for s in box.segs]`.
   2. Wrap ONLY the initial `inject_box()` call during `_commit_speaker_edit()` inside `try: ... finally:`, forwarding `orig_seg_texts`.
   3. Confirm initial mutation preserves both segments (isolating out `MAP-016`).
   4. Confirm recorded `BoxEditDelta` still has `old_seg_texts is None` and `new_seg_texts is None`.
   5. Restore original `inject_box()` unconditionally in `finally:`.
   6. Execute real `on_undo()` and `on_redo()` and observe segment-snapshot loss (`MAP-065`).

2. **Fix in `_commit_speaker_edit()` (`misora.py:12949-13045`):**
   - Capture `box_uid`, `old_speaker`, `old_text = box.clean_text`, `old_seg_texts = [s.text for s in box.segs]`.
   - **Widget-Normalized `cur_tx == old_text` Guard:** Normalize widget text via the exact same boundary helper used by `_on_dialogue_edited` so pure speaker rename through a real `tk.Text` widget NEVER misfires `cur_tx != old_text`. Pass `seg_texts=old_seg_texts` when normalized `cur_tx == old_text`; if user genuinely edited text before changing speaker, pass `seg_texts=None` to preserve typed text while recording `old_seg_texts` for lossless Undo.
   - Mutate FIRST via `doc.inject_box(...)`; re-resolve box by `box_uid` (`BUG-02`); capture `new_seg_texts = [s.text for s in updated_box.segs]`; push `BoxEditDelta` ONLY after mutation succeeds (rolling back on journal error); add `self._modified_box_uids.add(updated_box.uid)`.

3. **Transactional Fix in `_show_paste_preview_and_apply()` (`misora.py:18950-18995` — Pre-Requisite for `CQ-01` A1):**
   - **Remove Buggy `misora.py:18959`:** Delete `new_segs = [new_blk.text] if len(old_box.segs) > 1 else None`.
   - **Pre-Apply Multi-Box Snapshot & Atomic Rollback:** Snapshot EVERY target box `(b_idx, box_uid, old_speaker, old_text, old_seg_texts)` before `apply_to_document()`. If `apply_to_document()` raises mid-way after partially mutating earlier boxes, restore ALL snapshotted boxes in reverse order and push **ZERO** undo deltas.
   - ONLY after `apply_to_document()` succeeds for ALL targeted boxes, read `new_speaker` and `new_seg_texts = [s.text for s in doc.boxes[b_idx].segs]` from actual updated boxes, push all `BoxEditDelta` entries in one `try...finally` batch (rolling back all boxes if journal commit fails), and update `self._modified_box_uids`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_03_speaker_paste_undo.py`: full pipeline (`Speaker Rename -> Apply -> Undo -> Redo -> Save -> Reload`), real-widget pure rename vs un-committed text edit, `MAP-065` 6-step probe, partial multi-box failure rollback (`0` deltas, Box 0/1 restored), and multi-segment Paste-Script Apply -> Undo -> Redo with valid `len(new_seg_texts) == len(box.segs)`.
- Regression suites: `test_s7_undo_speaker_safety.py`, `test_v15_s03_all_script_preview_paste.py`, `test_p3_s07_undo_locks_raw.py`.

---

## `STAB-W1-04` — Empty-String & Whitespace v2 Round-Trip + `inject_box()` Contract (`AFTER STAB-W1-03`)

**Exact Canonical IDs:** `MAP-064` (P2 — `core/story_ast.py:143-199, 1067-1077`), plus **`CQ-01`** (`DEC-17`, `core/story_ast.py:596-671`).

### Technical Fix Designs

1. **`MAP-064` — Complete Collision-Free v2 Round-Trip (`core/story_ast.py:143-199, 1067-1077`):**
   - **Sentinel for `""`:** At top of `escape_arg(s)`: `if s == "": return r"\e"`. At top of `unescape_arg(s)` (after `\b64:` check, NOT inside single-char dict `m`): `if s == r"\e": return ""`. (Literal `r"\e"` -> `r"\\e"` — zero collision; DEF-01 `" "` -> `r"\s"` — zero collision.)
   - **Golden-Fixture Preflight & Whitespace-Only Completeness (v2.2 Catch):**
     - **MANDATORY PREFLIGHT:** Scan ALL v2 text fixtures across `tests/` before tightening `if not l.strip():` to `if l == "":` to verify zero legacy test fixtures use whitespace-padded blank separator lines (`"   \n"`) between records!
     - Split v2 text strictly on ASCII `\r\n`/`\n` (not `str.splitlines()`), treat exact empty line `l == ""` as record delimiter (or if any legacy golden fixture requires padded separators, escape whitespace-only args `\u00a0`, `\u2003`, `\u202f`, `\x1f`, `\t` inside `escape_arg()` via `\b64:` so both goals hold simultaneously!), and ensure `\x1c–\x1e` round-trip losslessly.

2. **`CQ-01` (`DEC-17` Enforcement, `core/story_ast.py:596-671`):**
   - Run repo-wide grep for `inject_box(` across `misora.py`, `core/`, `tests/` confirming zero remaining mismatched callers.
   - Validate BEFORE any mutation: `if seg_texts is not None and len(seg_texts) != len(box.segs): raise ValueError(...)`.
   - Keep 3-branch redistribution fallback ONLY for `seg_texts is None`; add defensive guard in `misora.py:_apply_delta(BoxEditDelta)`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_04_v2_empty_and_inject_contract.py`:
  1. `MAP-064`: Round-trip `to_v2_text` -> `from_v2_text` on `args = ["", " ", "hello", r"\e", r"\\e", "\u00a0", "\u2003", "\u202f", "\x1f", "a\x1cb", ""]` yields exact identical `(cmd_id, cmd_name, args)` tuples, zero spurious `(0, 'Other', [])`, and byte-identical DEF-01 `" "` via `to_binary()`.
  2. Golden corpus: all legacy v2 text fixtures in `tests/` parse identically.
  3. `CQ-01`: `seg_texts=None` uses fallback; matching length updates segments; too-short/too-long `seg_texts` raise `ValueError` with ZERO mutation to `records`, `boxes`, `removed_records`, or raw args.
- Regression suites: `test_misora_core.py`, `test_p3_s03_binary_v2.py`, `test_p3_s04_ast_mutations.py`, `test_p3_s19_raw_commands_edit.py`, `test_stab_w1_03_speaker_paste_undo.py`.

---

## `STAB-W1-05` — AST Voice-Cue Span Ownership (`MAP-036` Dedicated Session)

**Exact Canonical ID:** `MAP-036` (P2-low/P3 — narrow two-box voice-cue orphan; GeminiNeon P0 destructive-wipe remains REFUTED).

### Technical Fix Design (`core/story_ast.py:341-382, 455-479` + All 5 Callers)
- Record effective owned `voice_record: Optional[Record]` on `Box` during `_rebuild_boxes()` under the exact existing `DEFAULT_BREAKER_IDS` rules.
- Add focused helper `_get_box_owned_record_indices(box)` returning exact non-contiguous set `{seg.record indices} | ({voice_record index} if owned)` — NEVER deleting intervening staging commands (`face`, `bgm`, `se`).
- Audit & align ALL 5 callers of `_get_box_record_span()`: `delete_boxes()` (`L844`), `replace_box()` (`L785`), `move_box()` (`L887, 922`, anchor at `min(target_first_seg_idx, target_voice_idx)`), `insert_box()` (`L747/751/756`, insert + `touch#10` BEFORE `min(first_seg_idx, voice_idx)`), and `set_box_kind()` (`L511`).

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_05_ast_voice_span.py`:
  1. `[vo_A, face_X, print_0, print_1]`: deleting Box 0 removes `vo_A` + `print_0`, preserves `face_X`, leaves `Box 1.voice == ""`; Undo via `BoxStructuralDelta` / `insert_box` restores **exact semantic/structural projection** (`Box 0.voice == "vo_A"`, `face_X` preserved, `Box 1.voice == ""`, zero orphaned voice cue).
  2. `[print_0, vo_B, face_Y, print_1]`: deleting Box 1 preserves Box 0 and `face_Y`, removes `vo_B` + `print_1`; inserting before Box 1 keeps `vo_B` attached to Box 1.
  3. Multiple voice cues `[vo_A, vo_B, face_X, print_0, print_1]`, Box 0 metadata, `move_box`, and `replace_box`.
- Regression suites: `test_misora_core.py`, `test_p3_s03_binary_v2.py`, `test_p3_s04_ast_mutations.py`.
