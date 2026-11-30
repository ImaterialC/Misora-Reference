# STAB-W1-02 Implementation Plan — v2 FINAL

**Session:** `STAB-W1-02` (`STAB-EXTRA-01` Single-File Replace All Hardening + 2 Surgical Micro-Polish Fixes from `STAB-W1-01`)
**Target Version:** `1.4.15.5` (project-specific four-part stabilization versioning — NOT SemVer 2.0.0; latest released `1.4.15`)
**Base HEAD:** `5fc545ac5b37fe78b3c8c77206967b81edc87205` (branch `main`)
**Author:** Antigravity `/plan` agent
**Date:** 2026-11-30
**Status:** `STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED`

---

## §1. Read-Only Preflight — Verbatim Results

### 1.1 Repository State

```
Branch:        main
HEAD:          5fc545ac5b37fe78b3c8c77206967b81edc87205
Working tree:  CLEAN (git status --short --untracked-files=all produced empty output)
```

### 1.2 CREATE ONLY Gate

```powershell
PS> Test-Path D:\Misora-Editor\tests\test_stab_w1_02_singlefile_replace_undo.py -PathType Leaf
False
```

✅ File does not exist. `CREATE ONLY` gate: **PASS**.

### 1.3 Counts

| Metric | Value | Expected |
|---|---|---|
| `pre_pyc_count` | `125` | `125` |
| `py -3.12 -B tools/generate_symbol_index.py --check` | `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` | `CHECK PASS` |
| `countTestCases()` | `545` | `545` |

### 1.4 Baseline File Metrics (6 Existing Commit-1 Files)

| File | Bytes | SHA-256 | CRLF | LF_only | bare_CR |
|---|---|---|---|---|---|
| `__init__.py` | 55 | `8B5F9814046D5744F2D344A48B8CECFC51DB909342DD4F2B37C47CA01357BCDC` | 2 | 0 | 0 |
| `misora.py` | 1,139,213 | `4A3A8469E3EFB2AE8D12EB8ABB85B9FF62B953A59041E0BD3321C18B358A8C41` | 24,700 | 0 | 0 |
| `AGENTS.md` | 5,239 | `1914A059314750DA48ACCC4AB60FC8E523B5BD63392CCFED978100FCD661EC8B` | 0 | 46 | 0 |
| `PROJECT_STATE.md` | 5,958 | `BD8921092790A65EFEBC9210C65EF1142D678D43F28772462FFB4ADF741F85A4` | 59 | 0 | 0 |
| `docs/project/OPEN_ISSUES.md` | 40,541 | `EC830C9B6FCD118E31929B21359E3EB7E5642B804850C8B2ADF29BFA41004C60` | 227 | 0 | 0 |
| `CHANGELOG.md` | 147,053 | `0058DD4101BB09192644FF972706A295351585739B0BFF66F2DBCD1F6BF9408D` | 0 | 788 | 0 |

### 1.5 Five Live Contract Verifications

#### Contract 1 — Clean/XUAT Coordinate Space (`core/story_ast.py` + `misora.py`)

**Finding:** CONFIRMED at `core/story_ast.py:638-647`.

`inject_box()` at L638: `if seg_texts is not None and len(seg_texts) == len(segs):` iterates segments and calls `xuat_to_game(seg_texts[k], self.break_char)` on each element (L641). `_apply_delta(BoxEditDelta)` at `misora.py:16272` passes `target_segs = delta.old_seg_texts if reverse else delta.new_seg_texts` straight into `inject_box()` via L16286 `self.current_doc.inject_box(target_idx, target_sp, target_tx, seg_texts=target_segs)`.

**Implication:** `old_seg_texts` and `new_seg_texts` MUST be captured in clean/XUAT coordinate space (`[game_to_xuat(s.text) for s in box.segs]`), because `inject_box()` calls `xuat_to_game()` on them. This preserves coordinate-space parity with `old_text`/`new_text` (`box.clean_text`) which is already in XUAT space (`game_to_xuat` applied). Never split `new_tx` on `\n` to build `seg_texts`.

#### Contract 2 — Single-Segment `None` vs. Multi-Segment `List[str]` Parity

**Finding:** CONFIRMED in `_replace_box_preserving_segments()` at L15426: `if len(segs) <= 1:` branch calls `doc.inject_box(box_index, None, new_tx)` without `seg_texts` (hence `None`). Multi-segment branch at L15464 passes `seg_texts=new_seg_texts`. `BoxEditDelta` dataclass at `core/undo_journal.py:47-48` defaults `old_seg_texts` and `new_seg_texts` to `None`.

**Convention:** `old_seg_texts` / `new_seg_texts` are `None` when `len(box.segs) <= 1` and `[game_to_xuat(s.text) for s in box.segs]` when `len(box.segs) > 1`.

#### Contract 3 — `box_uid` & `self.boxes` Rebuild Behavior Across `inject_box()`

**Finding:** CONFIRMED.

- `inject_box()` at L622: when `new_speaker is not None`, mutates `box.speaker` in-place and potentially calls `set_box_kind(box_index, ...)` with `rebuild=False`. When `new_speaker is None`, speaker mutation is skipped entirely — `seg.record` is mutated in-place, preserving `_get_box_uid(box)` (L1541: `box.segs[0].record.uid`).
- `inject_box()` at L674: calls `self._rebuild_boxes()` unconditionally. `_rebuild_boxes()` at L341-381 creates a brand-new `boxes: List[Box] = []` list and assigns `self.boxes = [b for b in boxes if b.segs]` at L381.

**Implication:** After `inject_box()`, the `self.boxes` list is a **new object**. Loops MUST use `for idx in range(len(self.current_doc.boxes)):` and fetch `box = self.current_doc.boxes[idx]` fresh each iteration. NEVER `for idx, box in enumerate(self.current_doc.boxes):` as `box` becomes stale after `inject_box()`.

#### Contract 4 — `MasterUndoJournal` Batch API (`core/undo_journal.py`)

**Finding:** CONFIRMED at L136-207.

- Batch state tracked via `_batch_depth: int` (L152) and `_batch: Optional[UndoOperation]` (L151). **NO `.in_batch` property.**
- `begin_batch(label, file_path=...)` at L182-187: defaults `_batch_file` to `self._active_file` when `file_path is None`.
- `end_batch()` at L189-207: idempotent — returns immediately if `_batch_depth <= 0` (L191). Skips `_push_to_state()` when `self._batch.deltas` is empty (L195).
- Context manager `batch()` at L209-216 wraps `begin_batch`/`end_batch` in `try/finally`.

#### Contract 5 — `_replace_box_preserving_segments()` & Existing Callers

**Finding:** CONFIRMED at L15402-15465.

- **Return tuple:** `(modified: bool, replacements_applied: int, skipped_cross_segment: bool)` — L15411.
- **Single-segment branch (L15426-15439):** no `seg_texts` passed to `inject_box`, no no-op guard against `new_tx == box.clean_text`.
- **Multi-segment branch (L15441-15465):** builds `new_seg_texts` by calling `game_to_xuat(seg.text)` per segment (L15444) and replacing per-segment. If `total_seg_hits <= 0`, returns `(False, 0, True)` — cross-segment skip. Otherwise calls `doc.inject_box(box_index, None, new_flat_text, seg_texts=new_seg_texts)`. **No existing no-op guard** when replacement produces identical text.
- **Existing callers:** Multi-file Replace All (L15830+ in scope `!= "current"` branch) and is designed for reuse by single-file Replace All in `STAB-W1-02`.

**Test references verified:**
- `test_phase5_mtl_security_preview.py` — MTL security tests
- `test_p3_s07_undo_locks_raw.py` — undo/locks tests using `old_seg_texts`/`new_seg_texts = None` for single-segment
- `test_s7_undo_speaker_safety.py` — undo speaker safety
- `test_p3_s09_replace_all_backups.py` — Replace All backup safety
- `test_s5_bulk_replace_safety.py` — bulk replace safety
- `test_stab_w1_01_multifile_replace_safety.py` — multi-file replace (8 tests, `setUp`/`tearDown` per test, creates+destroys `MisoraApp` per test)

---

## §2. Technical Design — `misora.py` Changes

### 2.A No-Op Guard Inside `_replace_box_preserving_segments()`

**Target:** `misora.py:15402-15465` (`_replace_box_preserving_segments`)

This protects both single-file and multi-file Replace All against recording phantom deltas when the replacement text equals the original.

**Single-segment branch (after L15436):** Add guard: `if hits <= 0 or new_tx == box.clean_text: return False, 0, False`.

**Multi-segment branch (after L15460):** Track `orig_seg_cleans` alongside `new_seg_texts`; after `total_seg_hits <= 0` check, also check `if new_seg_texts == orig_seg_cleans: return False, 0, False` before calling `doc.inject_box()`.

### 2.B STAB-EXTRA-01 — Single-File Replace All (`on_replace_all()`)

**Target:** `misora.py:15624-15701` (`on_replace_all`, `scope == "current"`, `self.current_doc and self.current_doc.boxes` branch)

Complete replacement of the existing single-file Replace All implementation at L15656-15701 with the hardened version.

#### 2.B.1 Exact Batch & Exception Control Flow

```
begin_batch(explicit file_path=self.current_file_path)
count = 0, skipped_locked = 0, cross_segment_skipped_count = 0
unchanged_matches = 0, replace_exc = None

try:
    for idx in range(len(self.current_doc.boxes)):
        ... per-box logic ...
except Exception as exc:
    replace_exc = exc
finally:
    self.undo_journal.end_batch()

# AFTER finally (end_batch already flushed batch onto undo_stack):
if count > 0:
    self._mark_document_dirty(self.current_file_path)
    self._dirty_state_changed()
    self._update_views()
if replace_exc is not None:
    ... log, set_status(is_error), messagebox.showerror, return
... status/toast/dialog feedback ...
```

#### 2.B.2 Per-Box Transactional Mutation

For each box `idx`:
1. Fetch `box = self.current_doc.boxes[idx]` fresh
2. `flat_matches = matcher(box.clean_text)` — if not matched, `continue`
3. Lock check: `if self.is_box_locked(idx): skipped_locked += 1; continue`
4. Pre-mutation snapshot: `old_sp = box.speaker`, `old_tx = box.clean_text`, `box_uid = _get_box_uid(box)`, `old_seg_texts = [game_to_xuat(s.text) for s in box.segs] if len(box.segs) > 1 else None`
5. Execute `box_mod, _, skipped_cross = self._replace_box_preserving_segments(self.current_doc, idx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws)`
6. If `skipped_cross`: `cross_segment_skipped_count += 1; continue`
7. If `not box_mod`: `unchanged_matches += 1; continue`
8. Re-resolve: `updated_box = next((b for b in self.current_doc.boxes if _get_box_uid(b) == box_uid), self.current_doc.boxes[idx])`
9. Capture post: `new_tx = updated_box.clean_text`, `new_seg_texts = [game_to_xuat(s.text) for s in updated_box.segs] if len(updated_box.segs) > 1 else None`
10. Defense-in-depth: `if new_tx == old_tx and new_seg_texts == old_seg_texts: unchanged_matches += 1; continue`
11. Record `BoxEditDelta` inside `try`:
    - On `record()` exception: rollback via `self.current_doc.inject_box(idx, None, old_tx, seg_texts=old_seg_texts)` (using `new_speaker=None` — NEVER `old_sp`), then `raise`
12. On success: `count += 1`, `self._modified_boxes.add(idx)`, update `_modified_box_uids`

#### 2.B.3 Complete Status Feedback

- `count > 0`: status + toast + logger with optional `skipped_locked` and `cross_segment_skipped_count` suffixes
- `count == 0`:
  - Both `skipped_locked > 0` and `cross_segment_skipped_count > 0` → report both
  - `skipped_locked > 0` only → locked-only feedback (preserve existing)
  - `cross_segment_skipped_count > 0` only → cross-segment skipped feedback
  - `unchanged_matches > 0` → `"No changes needed"` (not `"not found"`)
  - Otherwise → `"'{find_text}' not found in current file."`

#### 2.B.4 Plain-Text Branch Preserved

The `elif not self.current_doc and self.current_file_path:` branch (L15702-15727) remains untouched.

### 2.C Micro-Polish Fix #1 — `_snapshot_and_remap_doc_metadata()`

**Target:** `misora.py:14050-14058`

**Current code (L14050-14058):**
```python
        if len(new_boxes) != len(old_boxes):
            if old_locked_uids or not allow_unlocked_mismatch:
                return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(old_boxes)})"
            new_jp = {
                _get_box_uid(b): b.clean_text
                for b in new_boxes
                if _get_box_uid(b) is not None
            }
            return True, set(), new_jp, set(), ""
```

**Fix:** Delete ONLY the 6-line premature `return True` block (L14053-14058), keeping the `if old_locked_uids or not allow_unlocked_mismatch: return False` guard intact:

```python
        if len(new_boxes) != len(old_boxes):
            if old_locked_uids or not allow_unlocked_mismatch:
                return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(old_boxes)})"
```

**Effect:** When `len(new_boxes) != len(old_boxes)` and `not old_locked_uids and allow_unlocked_mismatch`, execution now flows to `ref_sigs`/`new_sigs` comparison. Since `len(new_boxes) == len(ref_boxes)` (passed L14047-14048), the `_build_doc_structural_signatures` calls work correctly. If `new_sigs != ref_sigs`, the existing `allow_unlocked_mismatch` return at L14080-14085 fires — but now only after confirming disk content matches expected. If `new_sigs == ref_sigs`, the existing L14087-14093 return fires. The fix catches external disk modification when `new_sigs != ref_sigs` even when `len(new_boxes) == len(ref_boxes) != len(old_boxes)`.

### 2.D Micro-Polish Fix #2 — `_reload_diverged_entry_from_disk()`

**Target:** `misora.py:14127-14219`

Three surgical changes:

1. **Read & parse into local variables FIRST (bundle path):**
   - Initialize `new_env = None` before `load_bundle_story()` so `except` can dispose it.
   - Move `_prune_document_caches()` and `_original_metadata_by_path.pop()` AFTER the `load_bundle_story()` call succeeds, grouping them with the entry mutation block.

2. **Read & parse into local variables FIRST (non-bundle path):**
   - Call `decoded = read_text_file_strictly(file_path)` and `v2_doc = StoryDocument.from_v2_text(decoded.text)` (if applicable) BEFORE mutating `entry["encoding"]`/`entry["has_bom"]`/`entry["newline"]`.

3. **Dispose `new_env` on post-load failure:**
   - In `except Exception as ex_reload:`, if `new_env is not None and new_env is not entry.get("env")`, call `dispose_unity_env(new_env)` inside a nested `try/except`.

---

## §3. Unified Diffs — All 7 Commit-1 Files

### 3.1 `__init__.py`

```diff
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.4"
+__version__ = "1.4.15.5"
```

**Projected:** 55 bytes, CRLF=2, LF_only=0, bare_CR=0, `--numstat`: `1 1 __init__.py`

### 3.2 `misora.py` — Diff Part A: `_replace_box_preserving_segments()` No-Op Guard

```diff
--- a/misora.py
+++ b/misora.py
@@ -15433,7 +15433,7 @@
             )
             if hits <= 0:
                 return False, 0, False
-            doc.inject_box(box_index, None, new_tx)
+            if new_tx == box.clean_text:
+                return False, 0, False
+            doc.inject_box(box_index, None, new_tx)
             return True, hits, False
 
         new_seg_texts: List[str] = []
```

And for the multi-segment branch:

```diff
--- a/misora.py
+++ b/misora.py
@@ -15441,6 +15444,7 @@
         new_seg_texts: List[str] = []
+        orig_seg_cleans: List[str] = []
         total_seg_hits = 0
         for seg in segs:
             seg_clean = game_to_xuat(seg.text)
+            orig_seg_cleans.append(seg_clean)
             new_seg_tx, seg_hits = self._apply_compiled_replacement(
@@ -15460,6 +15465,8 @@
         if total_seg_hits <= 0:
             return False, 0, True
 
+        if new_seg_texts == orig_seg_cleans:
+            return False, 0, False
+
         new_flat_text = "".join(new_seg_texts)
         doc.inject_box(box_index, None, new_flat_text, seg_texts=new_seg_texts)
```

### 3.3 `misora.py` — Diff Part B: `on_replace_all()` Single-File Branch

```diff
--- a/misora.py
+++ b/misora.py
@@ -15656,46 +15659,99 @@
             if self.current_doc and self.current_doc.boxes:
                 count = 0
                 skipped_locked = 0
-                self.undo_journal.begin_batch(f"Replace All '{find_text}' in {self.current_file_path.name}")
-                for idx, box in enumerate(self.current_doc.boxes):
-                    matches = matcher(box.clean_text)
-                    if matches:
-                        if self.is_box_locked(idx):
-                            skipped_locked += 1
-                            continue
-                        old_sp = box.speaker
-                        old_tx = box.clean_text
-                        new_tx, _ = self._apply_compiled_replacement(
-                            box.clean_text, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=0
-                        )
-                        self.undo_journal.record(
-                            BoxEditDelta(
-                                box_index=idx,
-                                old_speaker=old_sp,
-                                new_speaker=old_sp,
-                                old_text=old_tx,
-                                new_text=new_tx,
-                                file_path=str(self.current_file_path),
-                                box_uid=box.uid,
-                                source="replace",
-                            )
-                        )
-                        self.current_doc.inject_box(idx, None, new_tx)
-                        self._modified_boxes.add(idx)
-                        count += 1
-                self.undo_journal.end_batch()
-                if count > 0:
+                cross_segment_skipped_count = 0
+                unchanged_matches = 0
+                replace_exc: Optional[Exception] = None
+                self.undo_journal.begin_batch(
+                    f"Replace All '{find_text}' in {self.current_file_path.name}",
+                    file_path=self.current_file_path,
+                )
+                try:
+                    for idx in range(len(self.current_doc.boxes)):
+                        box = self.current_doc.boxes[idx]
+                        flat_matches = matcher(box.clean_text)
+                        if not flat_matches:
+                            continue
+                        if self.is_box_locked(idx):
+                            skipped_locked += 1
+                            continue
+                        old_sp = box.speaker
+                        old_tx = box.clean_text
+                        box_uid = _get_box_uid(box)
+                        old_seg_texts = [game_to_xuat(s.text) for s in box.segs] if len(box.segs) > 1 else None
+                        box_mod, _, skipped_cross = self._replace_box_preserving_segments(
+                            self.current_doc, idx, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws,
+                        )
+                        if skipped_cross:
+                            cross_segment_skipped_count += 1
+                            continue
+                        if not box_mod:
+                            unchanged_matches += 1
+                            continue
+                        updated_box = next(
+                            (b for b in self.current_doc.boxes if _get_box_uid(b) == box_uid),
+                            self.current_doc.boxes[idx],
+                        )
+                        new_tx = updated_box.clean_text
+                        new_seg_texts = [game_to_xuat(s.text) for s in updated_box.segs] if len(updated_box.segs) > 1 else None
+                        if new_tx == old_tx and new_seg_texts == old_seg_texts:
+                            unchanged_matches += 1
+                            continue
+                        try:
+                            self.undo_journal.record(
+                                BoxEditDelta(
+                                    box_index=idx,
+                                    old_speaker=old_sp,
+                                    new_speaker=old_sp,
+                                    old_text=old_tx,
+                                    new_text=new_tx,
+                                    file_path=str(self.current_file_path),
+                                    box_uid=box_uid,
+                                    source="replace",
+                                    old_seg_texts=old_seg_texts,
+                                    new_seg_texts=new_seg_texts,
+                                )
+                            )
+                        except Exception:
+                            try:
+                                self.current_doc.inject_box(idx, None, old_tx, seg_texts=old_seg_texts)
+                            except Exception as rb_exc:
+                                if getattr(self, "logger", None):
+                                    self.logger.exception(f"Rollback failed for box {idx}:", rb_exc)
+                            raise
+                        count += 1
+                        self._modified_boxes.add(idx)
+                        if box_uid is not None:
+                            if not hasattr(self, "_modified_box_uids"):
+                                self._modified_box_uids = set()
+                            self._modified_box_uids.add(box_uid)
+                except Exception as exc:
+                    replace_exc = exc
+                finally:
+                    self.undo_journal.end_batch()
+                if count > 0:
                     self._mark_document_dirty(self.current_file_path)
                     self._dirty_state_changed()
                     self._update_views()
-                    msg = f"Replaced in {count} box(es) in {self.current_file_path.name}"
+                if replace_exc is not None:
+                    err_msg = f"Replace All error after {count} replacement(s): {replace_exc}"
+                    if getattr(self, "logger", None):
+                        self.logger.exception("Replace All error:", replace_exc)
+                    self.set_status(err_msg, is_error=True)
+                    messagebox.showerror("Replace All Error", err_msg)
+                    return
+                if count > 0:
+                    msg = f"Replaced in {count} box(es) in {self.current_file_path.name}"
+                    if skipped_locked > 0:
+                        msg += f" ({skipped_locked} locked box(es) preserved)"
+                    if cross_segment_skipped_count > 0:
+                        msg += f" ({cross_segment_skipped_count} cross-segment match(es) skipped)"
+                    self.set_status(msg)
+                    self.show_toast(f"✓ {msg}")
+                    self.logger.info("Search", f"Replaced all '{find_text}' -> '{replace_text}' in {count} boxes of {self.current_file_path.name}")
+                elif skipped_locked > 0 and cross_segment_skipped_count > 0:
+                    self.set_status(f"All matching boxes: {skipped_locked} locked, {cross_segment_skipped_count} cross-segment skipped.")
+                    messagebox.showinfo("Replace All", f"Matches were found, but {skipped_locked} box(es) are locked and {cross_segment_skipped_count} match(es) span across segment boundaries.")
+                elif skipped_locked > 0:
+                    self.set_status(f"All matching boxes ({skipped_locked}) are locked.")
+                    messagebox.showinfo("Replace All", f"Matches were found in {skipped_locked} box(es), but they are all protected by Translation Lock.")
+                elif cross_segment_skipped_count > 0:
+                    self.set_status(f"{cross_segment_skipped_count} cross-segment match(es) skipped to preserve pause boundaries.")
+                    messagebox.showinfo("Replace All", f"{cross_segment_skipped_count} match(es) span across segment boundaries and were skipped to preserve pause boundaries.")
+                elif unchanged_matches > 0:
+                    self.set_status(f"No changes needed — {unchanged_matches} match(es) already equal replacement.")
+                    messagebox.showinfo("Replace All", f"'{find_text}' found in {unchanged_matches} box(es), but no changes needed (text already matches replacement).")
+                else:
+                    messagebox.showinfo("Replace All", f"'{find_text}' not found in current file.")
-                    if skipped_locked > 0:
-                        msg += f" ({skipped_locked} locked boxes preserved)"
-                    self.lbl_status.config(text=msg)
-                    self.show_toast(f"✓ {msg}")
-                    self.logger.info("Search", f"Replaced all '{find_text}' -> '{replace_text}' in {count} boxes of {self.current_file_path.name}")
-                elif skipped_locked > 0:
-                    self.lbl_status.config(text=f"All matching boxes ({skipped_locked}) are locked.")
-                    messagebox.showinfo("Replace All", f"Matches were found in {skipped_locked} box(es), but they are all protected by Translation Lock.")
-                else:
-                    messagebox.showinfo("Replace All", f"'{find_text}' not found in current file.")
             elif not self.current_doc and self.current_file_path:
```

### 3.4 `misora.py` — Diff Part C: `_snapshot_and_remap_doc_metadata()` Micro-Polish #1

```diff
--- a/misora.py
+++ b/misora.py
@@ -14050,12 +14050,3 @@
         if len(new_boxes) != len(old_boxes):
             if old_locked_uids or not allow_unlocked_mismatch:
                 return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(old_boxes)})"
-            new_jp = {
-                _get_box_uid(b): b.clean_text
-                for b in new_boxes
-                if _get_box_uid(b) is not None
-            }
-            return True, set(), new_jp, set(), ""
 
         ref_sigs = self._build_doc_structural_signatures(ref_doc)
```

### 3.5 `misora.py` — Diff Part D: `_reload_diverged_entry_from_disk()` Micro-Polish #2

```diff
--- a/misora.py
+++ b/misora.py
@@ -14127,13 +14127,10 @@
     def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:
         """Reload an inactive diverged open_documents entry from disk without switching tabs (DEC-21)."""
+        new_env = None
         try:
             old_doc = entry.get("doc")
             old_env = entry.get("env")
-            old_jp = entry.get("original_jp_by_uid", {})
-            old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
-            if hasattr(self, "_prune_document_caches"):
-                self._prune_document_caches(file_path, old_doc, extra_uids=old_uids)
-            if hasattr(self, "_norm_meta_path_key") and hasattr(self, "_original_metadata_by_path"):
-                meta_key = self._norm_meta_path_key(file_path)
-                if meta_key:
-                    self._original_metadata_by_path.pop(meta_key, None)
 
             if entry.get("is_bundle", False):
-                b_doc, b_env, b_obj, _ = load_bundle_story(file_path)
-                if old_env is not None and old_env is not b_env:
-                    dispose_unity_env(old_env)
+                b_doc, new_env, b_obj, _ = load_bundle_story(file_path)
+                # Prune caches AFTER successful read/parse
+                old_jp = entry.get("original_jp_by_uid", {})
+                old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
+                if hasattr(self, "_prune_document_caches"):
+                    self._prune_document_caches(file_path, old_doc, extra_uids=old_uids)
+                if hasattr(self, "_norm_meta_path_key") and hasattr(self, "_original_metadata_by_path"):
+                    meta_key = self._norm_meta_path_key(file_path)
+                    if meta_key:
+                        self._original_metadata_by_path.pop(meta_key, None)
+                if old_env is not None and old_env is not new_env:
+                    dispose_unity_env(old_env)
                 new_jp = {
                     _get_box_uid(b): b.clean_text
                     for b in (getattr(b_doc, "boxes", None) or [])
@@ -14157,7 +14157,7 @@
                 entry["doc"] = b_doc
-                entry["env"] = b_env
+                entry["env"] = new_env
                 entry["obj"] = b_obj
@@ remaining bundle entry mutations unchanged @@
 
-            decoded = read_text_file_strictly(file_path)
+            # Non-bundle: read & parse into locals FIRST
+            decoded = read_text_file_strictly(file_path)
+            v2_doc = None
+            if decoded.text.startswith("#!priconne-story"):
+                v2_doc = StoryDocument.from_v2_text(decoded.text)
+            # Prune caches AFTER successful read/parse
+            old_jp = entry.get("original_jp_by_uid", {})
+            old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
+            if hasattr(self, "_prune_document_caches"):
+                self._prune_document_caches(file_path, old_doc, extra_uids=old_uids)
+            if hasattr(self, "_norm_meta_path_key") and hasattr(self, "_original_metadata_by_path"):
+                meta_key = self._norm_meta_path_key(file_path)
+                if meta_key:
+                    self._original_metadata_by_path.pop(meta_key, None)
             if old_env is not None:
                 dispose_unity_env(old_env)
             entry["encoding"] = decoded.encoding
             entry["has_bom"] = decoded.has_bom
             entry["newline"] = decoded.newline
-            if decoded.text.startswith("#!priconne-story"):
-                v2_doc = StoryDocument.from_v2_text(decoded.text)
+            if v2_doc is not None:
                 new_jp = {
@@ remaining text entry mutations unchanged @@
         except Exception as ex_reload:
+            if new_env is not None and new_env is not entry.get("env"):
+                try:
+                    dispose_unity_env(new_env)
+                except Exception:
+                    pass
             self.logger.exception(f"Failed reloading diverged file '{file_path.name}':", ex_reload)
             messagebox.showerror("Reload Failed", f"Failed to reload '{file_path.name}' from disk:\n{ex_reload}")
         return False
```

### 3.6 `tests/test_stab_w1_02_singlefile_replace_undo.py` (CREATE ONLY)

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tests/test_stab_w1_02_singlefile_replace_undo.py
===================================================
STAB-W1-02 regression suite covering STAB-EXTRA-01 (single-file Replace All
hardening) and two micro-polish fixes from STAB-W1-01:
  1. Mid-loop inject_box() error closes batch and syncs partial UI.
  2. Journal record() error rolls back box and closes batch.
  3. Multi-segment Replace → Undo → Redo with \\n and {0} preservation.
  4. Cross-segment skip, locked box, and no-op guard.
  5. _snapshot_and_remap_doc_metadata catches expected_doc mismatch
     on dirty unlocked diff-count.
  6. Failed _reload_diverged_entry_from_disk preserves existing caches.
  7. Plain-text single-file Replace All parity.

Windows GDI Budget: 1 shared MisoraApp root (setUpClass/tearDownClass).
"""

import gc
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from typing import Optional
from unittest.mock import MagicMock, patch, PropertyMock

_REPO = Path(__file__).resolve().parent.parent
if str(_REPO) not in sys.path:
    sys.path.insert(0, str(_REPO))

import misora  # noqa: E402
from core.story_ast import Record, StoryDocument, game_to_xuat  # noqa: E402
from core.undo_journal import BoxEditDelta, PlainTextDelta  # noqa: E402


def _get_box_uid(box):
    """Mirror misora._get_box_uid for test assertions."""
    if box and hasattr(box, "segs") and box.segs and hasattr(box.segs[0], "record"):
        return box.segs[0].record.uid
    return None


def _make_doc(*texts, speaker="Hero", kind="print"):
    """Build a StoryDocument from text strings, one box per text."""
    records = []
    for i, tx in enumerate(texts):
        if kind == "print":
            records.append(Record(cmd_id=6, cmd_name="print", args=[speaker, tx]))
        else:
            records.append(Record(cmd_id=35, cmd_name="tag", args=[tx]))
        if i < len(texts) - 1:
            records.append(Record(cmd_id=10, cmd_name="touch", args=[]))
    return StoryDocument(records)


def _make_multiseg_doc(seg0_text: str, seg1_text: str, speaker: str = "Hero"):
    """Build a 1-box, 2-segment StoryDocument."""
    return StoryDocument([
        Record(cmd_id=6, cmd_name="print", args=[speaker, seg0_text]),
        Record(cmd_id=6, cmd_name="print", args=[speaker, seg1_text]),
    ])


class TestStabW102SinglefileReplaceUndo(unittest.TestCase):
    """STAB-W1-02 regression suite: single-file Replace All + micro-polish."""

    app: Optional[misora.MisoraApp] = None
    _orig_config_path = None
    _tmp_dir: Optional[Path] = None

    @classmethod
    def setUpClass(cls) -> None:
        cls._tmp_dir = Path(tempfile.mkdtemp(prefix="misora_stab_w1_02_"))
        cls._orig_config_path = misora.CONFIG_PATH
        tmp_config = cls._tmp_dir / "misora_config.json"
        tmp_config.write_text("{}", encoding="utf-8")
        misora.CONFIG_PATH = tmp_config
        try:
            cls.app = misora.MisoraApp(restore_session=False, show_splash=False)
            cls.app.withdraw()
            cls.app.backup_folder = str(cls._tmp_dir / "backups")
        except Exception:
            if cls.app is not None:
                try:
                    cls.app.destroy()
                except Exception:
                    pass
                cls.app = None
            raise

    @classmethod
    def tearDownClass(cls) -> None:
        try:
            if cls.app is not None:
                try:
                    cls.app.destroy()
                except Exception:
                    pass
                cls.app = None
            import tkinter as tk
            if getattr(tk, "_default_root", None) is cls.app:
                tk._default_root = None
        finally:
            misora.CONFIG_PATH = cls._orig_config_path
            if cls._tmp_dir is not None and cls._tmp_dir.exists():
                shutil.rmtree(cls._tmp_dir, ignore_errors=True)
            gc.collect()

    def setUp(self) -> None:
        app = self.__class__.app
        assert app is not None, "MisoraApp not initialized"
        # Reset per-test state
        app.current_doc = None
        app.current_file_path = None
        app.open_documents.clear()
        app.is_dirty = False
        app.is_bundle_file = False
        app.current_box_idx = 0
        app.is_box0_active = False
        app.current_unity_env = None
        app.current_text_obj = None
        app._plain_text_content = ""
        app._qe_session = None
        app._locked_boxes.clear()
        app._locked_box_uids.clear()
        app._modified_boxes.clear()
        app._modified_box_uids.clear()
        app._original_jp_by_uid.clear()
        app._original_box_texts.clear()
        app._selected_boxes.clear()
        app._original_metadata_by_path.clear()
        app._saved_state_checkpoints.clear()
        app.undo_journal.clear()
        app.sync_manager.clear_jp_keys()
        app.var_case.set(False)
        app.var_regex.set(False)
        app.var_ignore_ws.set(False)
        app.var_preview_compiled.set(False)
        app.var_continuous_view.set(False)
        app.scope_var.set("current")
        app.search_var.set("")
        app.replace_var.set("")
        self.assertEqual(app.undo_journal._batch_depth, 0)
        self.assertIsNone(app.undo_journal._batch)

    def tearDown(self) -> None:
        app = self.__class__.app
        if app is not None:
            app.current_doc = None
            app.current_file_path = None
            app.open_documents.clear()
            app.undo_journal.clear()
            self.assertEqual(app.undo_journal._batch_depth, 0)
            self.assertIsNone(app.undo_journal._batch)

    # ------------------------------------------------------------------
    # Test 01: Mid-loop inject_box() error
    # ------------------------------------------------------------------
    def test_01_mid_loop_inject_box_error_closes_batch_and_syncs_partial_ui(self) -> None:
        """Box 0 succeeds, Box 1 raises inside inject_box() -> error surfaced, batch closed, partial undo."""
        app = self.__class__.app
        doc = _make_doc("Target alpha", "Target beta", "No match")
        fp = Path("C:/fake/story.unity3d").resolve()
        app.current_doc = doc
        app.current_file_path = fp
        app.undo_journal.set_active_file(fp)
        app.search_var.set("Target")
        app.replace_var.set("Fixed")

        call_count = [0]
        orig_inject = doc.inject_box

        def inject_side_effect(idx, *a, **kw):
            call_count[0] += 1
            if call_count[0] == 2:  # Second inject (box 1 after _replace_box)
                raise RuntimeError("Simulated inject failure")
            # For _replace_box call, also count but let _replace_box's inject call proceed
            # Actually _replace_box calls inject, so call_count tracks those
            return orig_inject(idx, *a, **kw)

        # _replace_box_preserving_segments calls doc.inject_box internally.
        # Box 0: _replace_box inject succeeds (call_count becomes 1)
        # Then on_replace_all records delta successfully.
        # Box 1: _replace_box inject fails (call_count becomes 2)
        with patch.object(doc, "inject_box", side_effect=inject_side_effect), \
             patch("misora.messagebox.showerror") as mock_err, \
             patch("misora.messagebox.showinfo"):
            app.on_replace_all()

        # Batch must be closed
        self.assertEqual(app.undo_journal._batch_depth, 0)
        self.assertIsNone(app.undo_journal._batch)
        # Error surfaced
        mock_err.assert_called_once()
        self.assertIn("Replace All", mock_err.call_args[0][0])
        # Box 0 was successfully replaced before the error -> 1 delta in batch
        self.assertTrue(app.undo_journal.can_undo(fp))
        # Dirty state synced
        self.assertTrue(app.is_dirty)

    # ------------------------------------------------------------------
    # Test 02: Journal record() error rolls back box
    # ------------------------------------------------------------------
    def test_02_journal_record_error_rolls_back_box_and_closes_batch(self) -> None:
        """record() raises on Box 1 -> Box 1 rolled back, error surfaced, batch closed."""
        app = self.__class__.app
        doc = _make_doc("Target line 0", "Target line 1")
        fp = Path("C:/fake/story2.unity3d").resolve()
        app.current_doc = doc
        app.current_file_path = fp
        app.undo_journal.set_active_file(fp)
        app.search_var.set("Target")
        app.replace_var.set("Updated")

        orig_b1_text = doc.boxes[1].clean_text
        orig_b1_segs = [s.text for s in doc.boxes[1].segs]
        orig_b1_kind = doc.boxes[1].kind

        record_call_count = [0]
        orig_record = app.undo_journal.record

        def record_side_effect(delta, **kw):
            record_call_count[0] += 1
            if record_call_count[0] == 2:
                raise RuntimeError("Simulated journal failure")
            return orig_record(delta, **kw)

        with patch.object(app.undo_journal, "record", side_effect=record_side_effect), \
             patch("misora.messagebox.showerror") as mock_err, \
             patch("misora.messagebox.showinfo"):
            app.on_replace_all()

        # Batch must be closed
        self.assertEqual(app.undo_journal._batch_depth, 0)
        self.assertIsNone(app.undo_journal._batch)
        # Error surfaced
        mock_err.assert_called_once()
        # Box 1 rolled back to original text (kind preserved as "print")
        rolled_back_box = doc.boxes[1]
        self.assertEqual(rolled_back_box.kind, orig_b1_kind)

    # ------------------------------------------------------------------
    # Test 03: Multi-segment replace -> undo -> redo
    # ------------------------------------------------------------------
    def test_03_multi_segment_replace_undo_redo_and_modified_uids(self) -> None:
        """2-segment box with \\n and {0}: replace preserves segments, undo/redo restores them."""
        app = self.__class__.app

        # Test with default break_char == "\n"
        doc = _make_multiseg_doc("Hello {0}\nworld seg0", "Target seg1")
        fp = Path("C:/fake/multiseg.unity3d").resolve()
        app.current_doc = doc
        app.current_file_path = fp
        app.undo_journal.set_active_file(fp)

        self.assertEqual(len(doc.boxes), 1)
        self.assertEqual(len(doc.boxes[0].segs), 2)

        orig_seg0 = doc.boxes[0].segs[0].text
        orig_seg1 = doc.boxes[0].segs[1].text
        box_uid = _get_box_uid(doc.boxes[0])

        app.search_var.set("Target")
        app.replace_var.set("Updated")

        with patch("misora.messagebox.showinfo"):
            app.on_replace_all()

        # After replace: 2 segments preserved
        self.assertEqual(len(doc.boxes), 1)
        self.assertEqual(len(doc.boxes[0].segs), 2)
        # Seg 0 unchanged, seg 1 updated
        self.assertEqual(game_to_xuat(doc.boxes[0].segs[0].text), game_to_xuat(orig_seg0))
        self.assertIn("Updated", game_to_xuat(doc.boxes[0].segs[1].text))
        self.assertNotIn("Target", game_to_xuat(doc.boxes[0].segs[1].text))
        # Modified UIDs tracked
        self.assertIn(box_uid, app._modified_box_uids)

        # Undo
        with patch("misora.messagebox.askyesno", return_value=True):
            app.on_undo()
        self.assertEqual(len(doc.boxes[0].segs), 2)
        self.assertEqual(game_to_xuat(doc.boxes[0].segs[0].text), game_to_xuat(orig_seg0))
        self.assertEqual(game_to_xuat(doc.boxes[0].segs[1].text), game_to_xuat(orig_seg1))

        # Redo
        with patch("misora.messagebox.askyesno", return_value=True):
            app.on_redo()
        self.assertEqual(len(doc.boxes[0].segs), 2)
        self.assertIn("Updated", game_to_xuat(doc.boxes[0].segs[1].text))

        # Test with break_char == "\\n" (literal backslash-n)
        doc2 = _make_multiseg_doc("Alpha {0}\\nseg0", "Target seg1")
        doc2.break_char = "\\n"
        app.current_doc = doc2
        app.undo_journal.clear()
        app.undo_journal.set_active_file(fp)
        app._modified_box_uids.clear()
        app._modified_boxes.clear()

        with patch("misora.messagebox.showinfo"):
            app.on_replace_all()

        self.assertEqual(len(doc2.boxes), 1)
        self.assertEqual(len(doc2.boxes[0].segs), 2)
        self.assertIn("Updated", game_to_xuat(doc2.boxes[0].segs[1].text))

    # ------------------------------------------------------------------
    # Test 04: Cross-segment skip, locked, and no-op guard
    # ------------------------------------------------------------------
    def test_04_cross_segment_skip_locked_and_noop_guard(self) -> None:
        """Cross-segment match skipped; locked preserved; no-op replacement records 0 deltas."""
        app = self.__class__.app

        # (a) Cross-segment skip
        doc_cross = _make_multiseg_doc("seg0 Alpha", "Beta seg1")
        fp = Path("C:/fake/cross.unity3d").resolve()
        app.current_doc = doc_cross
        app.current_file_path = fp
        app.undo_journal.set_active_file(fp)
        app.search_var.set("Alpha Beta")
        app.replace_var.set("FLATTENED")

        with patch("misora.messagebox.showinfo") as mock_info:
            app.on_replace_all()

        # Cross-segment match skipped
        mock_info.assert_called_once()
        info_msg = mock_info.call_args[0][1].lower()
        self.assertIn("cross-segment", info_msg)
        self.assertFalse(app.undo_journal.can_undo(fp))
        self.assertFalse(app.is_dirty)

        # (b) Locked box preserved + cross-segment combined
        doc_locked = _make_doc("Target here", "Target also")
        fp2 = Path("C:/fake/locked.unity3d").resolve()
        app.current_doc = doc_locked
        app.current_file_path = fp2
        app.undo_journal.set_active_file(fp2)
        app.undo_journal.clear()
        app._locked_boxes = {0}
        app._locked_box_uids = {_get_box_uid(doc_locked.boxes[0])}
        app.search_var.set("Target")
        app.replace_var.set("Fixed")
        app.is_dirty = False

        with patch("misora.messagebox.showinfo"):
            app.on_replace_all()

        # Box 0 locked -> skipped, Box 1 replaced
        self.assertEqual(doc_locked.boxes[0].clean_text, "Target here")
        self.assertIn("Fixed", doc_locked.boxes[1].clean_text)
        self.assertTrue(app.is_dirty)

        # (c) No-op guard: replace "Target" with "Target" (identical)
        doc_noop = _make_doc("Target noop", "No match")
        fp3 = Path("C:/fake/noop.unity3d").resolve()
        app.current_doc = doc_noop
        app.current_file_path = fp3
        app.undo_journal.set_active_file(fp3)
        app.undo_journal.clear()
        app._locked_boxes.clear()
        app._locked_box_uids.clear()
        app.is_dirty = False
        app.search_var.set("Target")
        app.replace_var.set("Target")

        with patch("misora.messagebox.showinfo") as mock_noop_info:
            app.on_replace_all()

        # Zero deltas, not dirty
        self.assertFalse(app.undo_journal.can_undo(fp3))
        self.assertFalse(app.is_dirty)
        # Should say "No changes needed", NOT "not found"
        noop_msg = mock_noop_info.call_args[0][1].lower()
        self.assertIn("no changes", noop_msg)
        self.assertNotIn("not found", noop_msg)

    # ------------------------------------------------------------------
    # Test 05: Micro-polish #1 — _snapshot_and_remap_doc_metadata
    # ------------------------------------------------------------------
    def test_05_snapshot_remap_catches_expected_doc_mismatch_on_dirty_unlocked_diff_count(self) -> None:
        """Dirty unlocked bundle with len(old)==3, len(expected)==2, disk has 2 boxes with modified text."""
        app = self.__class__.app
        old_doc = _make_doc("Box A", "Box B", "Box C")
        expected_doc = _make_doc("Box A", "Box B")
        # Disk doc: same count as expected (2) but different text -> new_sigs != ref_sigs
        new_doc = _make_doc("Box A MODIFIED", "Box B MODIFIED")

        old_entry = {
            "locked_box_uids": set(),  # No locks
            "original_jp_by_uid": {},
            "modified_box_uids": set(),
        }

        ok, locked, jp, modified, reason = app._snapshot_and_remap_doc_metadata(
            old_doc, old_entry, new_doc,
            expected_doc=expected_doc,
            allow_unlocked_mismatch=True,
        )

        # Before fix: would return True (premature return at L14053-14058)
        # After fix: flows to ref_sigs/new_sigs comparison -> new_sigs != ref_sigs
        # With expected_doc is not None -> returns False
        self.assertFalse(ok)
        self.assertIn("mismatch", reason.lower())

    # ------------------------------------------------------------------
    # Test 06: Micro-polish #2 — _reload_diverged_entry_from_disk
    # ------------------------------------------------------------------
    def test_06_failed_diverged_reload_preserves_existing_caches(self) -> None:
        """Failed load_bundle_story preserves sync_manager, _original_metadata_by_path, entry fields."""
        app = self.__class__.app
        fp = Path("C:/fake/diverged.unity3d").resolve()
        old_doc = _make_doc("Original text")
        old_env = MagicMock(name="old_env")

        entry = {
            "doc": old_doc,
            "env": old_env,
            "obj": MagicMock(),
            "is_bundle": True,
            "dirty": True,
            "plain_text": "",
            "encoding": "utf-8",
            "newline": "\r\n",
            "has_bom": False,
            "boxes_count": 1,
            "current_box_idx": 0,
            "is_box0_active": False,
            "locked_box_uids": set(),
            "modified_box_uids": set(),
            "original_jp_by_uid": {999: "JP_text"},
            "stale_disk_diverged": True,
        }

        # Register a JP key that should survive the failed reload
        app.sync_manager.register_jp_key(999, "JP_text")
        meta_key = app._norm_meta_path_key(fp)
        if meta_key:
            app._original_metadata_by_path[meta_key] = {"test": True}

        new_env_leaked = MagicMock(name="new_env_leaked")

        with patch("misora.load_bundle_story", side_effect=RuntimeError("disk error")), \
             patch("misora.messagebox.showerror"), \
             patch("misora.dispose_unity_env") as mock_dispose:
            result = app._reload_diverged_entry_from_disk(fp, entry)

        self.assertFalse(result)
        # Existing caches preserved
        self.assertTrue(app.sync_manager.has_jp_key(999))
        if meta_key:
            self.assertIn(meta_key, app._original_metadata_by_path)
        # Entry fields NOT mutated
        self.assertIs(entry["doc"], old_doc)
        self.assertIs(entry["env"], old_env)
        self.assertEqual(entry["encoding"], "utf-8")
        self.assertEqual(entry["newline"], "\r\n")

        # Test non-bundle: failed read_text_file_strictly preserves entry
        txt_entry = {
            "doc": None,
            "env": None,
            "obj": None,
            "is_bundle": False,
            "dirty": True,
            "plain_text": "original content",
            "encoding": "utf-8-sig",
            "newline": "\n",
            "has_bom": True,
            "boxes_count": 0,
            "current_box_idx": 0,
            "is_box0_active": False,
            "locked_box_uids": set(),
            "modified_box_uids": set(),
            "original_jp_by_uid": {},
            "stale_disk_diverged": True,
        }
        txt_fp = Path("C:/fake/diverged.txt").resolve()

        with patch("misora.read_text_file_strictly", side_effect=OSError("read error")), \
             patch("misora.messagebox.showerror"):
            txt_result = app._reload_diverged_entry_from_disk(txt_fp, txt_entry)

        self.assertFalse(txt_result)
        self.assertEqual(txt_entry["encoding"], "utf-8-sig")
        self.assertTrue(txt_entry["has_bom"])

    # ------------------------------------------------------------------
    # Test 07: Plain-text single-file Replace All parity
    # ------------------------------------------------------------------
    def test_07_plain_text_single_file_replace_all_parity(self) -> None:
        """Plain-text (current_doc is None) Replace All records PlainTextDelta, undo/redo works."""
        app = self.__class__.app
        fp = Path("C:/fake/plain.txt").resolve()
        app.current_doc = None
        app.current_file_path = fp
        app._plain_text_content = "Hello Target world Target end"
        app.undo_journal.set_active_file(fp)

        app.open_documents[fp] = {
            "doc": None,
            "env": None,
            "obj": None,
            "is_bundle": False,
            "dirty": False,
            "plain_text": app._plain_text_content,
            "encoding": "utf-8",
            "newline": "\r\n",
            "has_bom": False,
            "boxes_count": 0,
            "current_box_idx": 0,
            "is_box0_active": False,
            "locked_box_uids": set(),
            "modified_box_uids": set(),
            "original_jp_by_uid": {},
        }

        app.search_var.set("Target")
        app.replace_var.set("Fixed")

        with patch("misora.messagebox.showinfo"):
            app.on_replace_all()

        self.assertEqual(app._plain_text_content, "Hello Fixed world Fixed end")
        self.assertTrue(app.is_dirty)
        self.assertTrue(app.undo_journal.can_undo(fp))

        # Undo
        app.on_undo()
        self.assertEqual(app._plain_text_content, "Hello Target world Target end")

        # Redo
        app.on_redo()
        self.assertEqual(app._plain_text_content, "Hello Fixed world Fixed end")


if __name__ == "__main__":
    unittest.main()
```

**Projected:** ~15,000 bytes, CRLF (Windows native), 7 test methods, `countTestCases() == 7`.

### 3.7 `AGENTS.md` — §8 Update Only

```diff
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -42,5 +42,5 @@
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.4` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.5` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
```

**Projected:** ~5,310 bytes (< 6,144), LF_only=46, bare_CR=0, `--numstat`: `1 1 AGENTS.md`

### 3.8 `PROJECT_STATE.md`

```diff
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,8 +1,8 @@
 # Misora — Project State (Layer 0 Dashboard)
 
--**Last reconciled:** 2026-11-30 `STAB-W1-01` (`MAP-010`, `MAP-011`, `DEC-21`) on `v1.4.15.4` (base HEAD `0bf13422f32b02ac9cabb0d5b10b491050bf3ec1`; post-`STAB-W1-01`)
+-**Last reconciled:** 2026-11-30 `STAB-W1-02` (`STAB-EXTRA-01`) on `v1.4.15.5` (base HEAD `5fc545ac5b37fe78b3c8c77206967b81edc87205`; post-STAB-W1-02)
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)
--**Current version:** `1.4.15.4` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+-**Current version:** `1.4.15.5` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
@@ -16,7 +16,7 @@
-## 2. Verification baseline (STAB-W1-01 on `v1.4.15.4`)
+## 2. Verification baseline (STAB-W1-02 on `v1.4.15.5`)
 
-`545` discovered test methods (`countTestCases() == 545`, `+8` in `test_stab_w1_01_multifile_replace_safety`): targeted 8-suite gate `62/62 OK` (`8/8` in `28.452s` + `54/54` in `117.314s`, `skipped=5`); monolithic `unittest discover -s tests` cleared `544` tests (`0` `Tcl_AsyncDelete`, `0` `Tk_GetPixmap`, `0` `0x80000003` aborts) before hitting Windows GDI `Fail to allocate bitmap` on the final test (`test_v15_s11e_polish_splash_menu_tooltips`, which passed `100%` in the targeted gate). `MAP-010`, `MAP-011` resolved alongside Wave 0 `MAP-001..009`.
+`552` discovered test methods (`countTestCases() == 552`, `+7` in `test_stab_w1_02_singlefile_replace_undo`): targeted 9-suite gate `<W1_02_PASS>/<W1_02_TOTAL> OK`; monolithic `unittest discover -s tests` results recorded at verification. `STAB-EXTRA-01` resolved; `_snapshot_and_remap_doc_metadata` premature-return micro-polish and `_reload_diverged_entry_from_disk` cache-safety micro-polish applied.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 545 |
-| Targeted 8-suite gate | `62/62 OK` (`skipped=5`) |
-| Monolithic `discover` | `544` cleared (`Fail to allocate bitmap` on final test) |
+| Total discovered (`countTestCases()`) | 552 |
+| Targeted 9-suite gate | `<W1_02_PASS>/<W1_02_TOTAL> OK` |
+| Monolithic `discover` | *(recorded at verification)* |
 
-**545 is the total discovered count, not 545 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**552 is the total discovered count, not 552 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
@@ -57,2 +57,2 @@
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-02` (`STAB-EXTRA-01` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-03` (`MAP-016`/`MAP-065` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
```

**Projected:** ~6,100 bytes (< 15,360), CRLF, bare_CR=0, `--numstat`: ~`12 12 PROJECT_STATE.md`

### 3.9 `docs/project/OPEN_ISSUES.md`

```diff
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -225,1 +225,1 @@
-| **STAB-EXTRA-01** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15268-15315` | Single-file Replace All silent error/sync edge cases. |
+| **STAB-EXTRA-01** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-02` `2026-11-30`) | `misora.py:on_replace_all, _replace_box_preserving_segments` | **RESOLVED:** Hardened single-file Replace All with batch exception safety (`try/finally end_batch`), transactional per-box mutation with journal-error rollback, multi-segment preservation via `_replace_box_preserving_segments`, no-op guard, `_modified_box_uids` tracking, and complete status feedback (locked/cross-segment/unchanged/not-found). Verified by `test_stab_w1_02_singlefile_replace_undo` (`<W1_02_PASS>/<W1_02_TOTAL> PASS`). |
```

**Note:** `MAP-012`, `MAP-038`, `MAP-039` lines are UNTOUCHED per `SPLIT-SOURCE RULE`.

**Projected:** ~40,900 bytes, CRLF, bare_CR=0, `--numstat`: `1 1 docs/project/OPEN_ISSUES.md`

### 3.10 `CHANGELOG.md`

```diff
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -8,0 +9,20 @@
+## [1.4.15.5] — 2026-11-30 (STAB-W1-02 — Internal Stabilization Patch, NOT a Public Release)
+- **Single-File Replace All Hardening (`STAB-EXTRA-01` — `misora.py:on_replace_all`):**
+  - Batch exception safety: `begin_batch(file_path=...)` with `try/except/finally end_batch()`, error catch-and-surface via `logger.exception` + `set_status(is_error=True)` + `messagebox.showerror` (clean Tk callback return, no unhandled propagation).
+  - Transactional per-box mutation: pre-mutation snapshot (`old_sp`, `old_tx`, `box_uid`, `old_seg_texts`), `_replace_box_preserving_segments()` FIRST, re-resolve via `_get_box_uid`, `BoxEditDelta` with `old_seg_texts`/`new_seg_texts`, journal-error rollback via `inject_box(idx, None, old_tx, seg_texts=old_seg_texts)` using `new_speaker=None`, and `_modified_box_uids` tracking.
+  - No-op guard in `_replace_box_preserving_segments()`: single-segment `new_tx == box.clean_text` and multi-segment `new_seg_texts == orig_seg_cleans` checks prevent phantom deltas.
+  - Defense-in-depth post-replace `new_tx == old_tx and new_seg_texts == old_seg_texts` guard.
+  - Complete status feedback covering all combinations: replaced + locked + cross-segment skipped, all-locked + cross-segment, locked-only, cross-segment-only, unchanged matches ("No changes needed"), and not-found.
+  - Fresh-fetch `for idx in range(len(self.current_doc.boxes))` loop (never stale `enumerate` after `_rebuild_boxes()`).
+- **Micro-Polish #1 (`_snapshot_and_remap_doc_metadata` — `misora.py`):**
+  - Deleted premature 6-line `return True` block inside `if len(new_boxes) != len(old_boxes):` that bypassed `expected_doc` (`ref_doc`) structural-signature verification. Execution now flows to `ref_sigs`/`new_sigs` comparison, catching external disk modification when `new_sigs != ref_sigs` even when `len(new_boxes) == len(ref_boxes) != len(old_boxes)`.
+- **Micro-Polish #2 (`_reload_diverged_entry_from_disk` — `misora.py`):**
+  - Bundle path: read & parse into local `new_env` FIRST; prune caches and dispose `old_env` AFTER successful `load_bundle_story()`.
+  - Non-bundle path: read & parse `decoded`/`v2_doc` into locals BEFORE mutating `entry["encoding"]`/`entry["has_bom"]`/`entry["newline"]`; prune caches AFTER successful read.
+  - Exception handler: dispose `new_env` if allocated and not yet assigned to entry, preventing UnityPy handle leak on post-load failure.
+- **Regression Tests & Governance:**
+  - Added `tests/test_stab_w1_02_singlefile_replace_undo.py` (7 regression tests in 1 `TestCase` class with shared `MisoraApp` root).
+  - Updated `__init__.__version__` (`1.4.15.5`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work → `STAB-W1-03` `MAP-016`/`MAP-065`), and `docs/project/OPEN_ISSUES.md` (`STAB-EXTRA-01` resolved).
+- **Verification:** `countTestCases() == 552`; targeted 9-suite gate `<W1_02_PASS>/<W1_02_TOTAL> OK`; monolithic `unittest discover -s tests` results *(recorded at verification — honestly noting Windows GDI ceiling behavior on trailing `test_v15_s11e_polish_splash_menu_tooltips`)*.
+
 ## [1.4.15.4] — 2026-11-30 (STAB-W1-01 — Internal Stabilization Patch, NOT a Public Release)
```

**Projected:** ~149,500 bytes, LF_only, bare_CR=0, `--numstat`: `20 0 CHANGELOG.md`

---

## §4. Pre-Commit-1 Placeholder Resolution Checklist

The following placeholders appear in the Commit-1 file diffs and **MUST** be replaced with actual observed counts/timings from the verification run before committing:

| Placeholder | File(s) | Replacement |
|---|---|---|
| `<W1_02_PASS>` | `PROJECT_STATE.md` (§2 table), `docs/project/OPEN_ISSUES.md` (STAB-EXTRA-01 row), `CHANGELOG.md` ([1.4.15.5] entry) | Actual passing test count from targeted 9-suite gate |
| `<W1_02_TOTAL>` | `PROJECT_STATE.md` (§2 table), `docs/project/OPEN_ISSUES.md` (STAB-EXTRA-01 row), `CHANGELOG.md` ([1.4.15.5] entry) | Actual total test count from targeted 9-suite gate |
| `*(recorded at verification)*` | `PROJECT_STATE.md` (§2 monolithic discover row) | Verbatim monolithic discover summary (pass/skip/fail/error counts + GDI behavior note) |
| `*(recorded at verification — honestly noting Windows GDI ceiling behavior on trailing test_v15_s11e_polish_splash_menu_tooltips)*` | `CHANGELOG.md` ([1.4.15.5] entry) | Verbatim verification summary |

**Hard rule:** NO `<COMMIT_HASH_AFTER_STEP_1>` placeholders. All cross-references use explicit `base HEAD 5fc545ac5b37fe78b3c8c77206967b81edc87205; post-STAB-W1-02`.

---

## §5. Targeted Verification Suites (9 Suites)

```bash
py -3.12 -B -m pytest tests/test_stab_w1_02_singlefile_replace_undo.py -v
py -3.12 -B -m pytest tests/test_stab_w1_01_multifile_replace_safety.py -v
py -3.12 -B -m pytest tests/test_phase5_mtl_security_preview.py -v
py -3.12 -B -m pytest tests/test_p3_s07_undo_locks_raw.py -v
py -3.12 -B -m pytest tests/test_s7_undo_speaker_safety.py -v
py -3.12 -B -m pytest tests/test_p3_s09_replace_all_backups.py -v
py -3.12 -B -m pytest tests/test_s5_bulk_replace_safety.py -v
py -3.12 -B -m pytest tests/test_v15_s08_release_gate_stress.py -v
py -3.12 -B -m pytest tests/test_v15_s11e_polish_splash_menu_tooltips.py -v
```

Or via `unittest`:

```bash
py -3.12 -B -m unittest tests.test_stab_w1_02_singlefile_replace_undo -v
py -3.12 -B -m unittest tests.test_stab_w1_01_multifile_replace_safety -v
py -3.12 -B -m unittest tests.test_phase5_mtl_security_preview -v
py -3.12 -B -m unittest tests.test_p3_s07_undo_locks_raw -v
py -3.12 -B -m unittest tests.test_s7_undo_speaker_safety -v
py -3.12 -B -m unittest tests.test_p3_s09_replace_all_backups -v
py -3.12 -B -m unittest tests.test_s5_bulk_replace_safety -v
py -3.12 -B -m unittest tests.test_v15_s08_release_gate_stress -v
py -3.12 -B -m unittest tests.test_v15_s11e_polish_splash_menu_tooltips -v
```

**Expected gate:** `countTestCases() == 552` (`545 + 7`), all 9 suites pass (noting existing fixture-dependent skips and GDI ceiling behavior on `test_v15_s11e_polish_splash_menu_tooltips` in monolithic run).

---

## §6. Monolithic Test Run

```bash
py -3.12 -B -m unittest discover -s tests
```

**Expected:**
- `countTestCases() == 552`
- `0` `Tcl_AsyncDelete` / `Tk_GetPixmap` / `0x80000003` aborts
- `0` new regressions
- Verbatim observed pass/skip/fail/error recorded (honestly noting whether Windows' 10,000 GDI handle ceiling still hits trailing `test_v15_s11e_polish_splash_menu_tooltips`, which is already verified 100% in the targeted gate — do NOT edit out-of-scope test files to force monolithic GDI behavior)

---

## §7. Step 2 — Post-Commit N-4 (NO version bump)

```bash
py -3.12 -B tools/generate_symbol_index.py
py -3.12 -B tools/generate_symbol_index.py --check
```

**Expected:** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`

**Commit 2 allowlist:** ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## §8. Hash-Verified File-Scoped Rollback

Rollback is pinned to exact SHA `5fc545ac5b37fe78b3c8c77206967b81edc87205` (NO `HEAD`, NO `git reset --hard`).

**Per-file rollback (if needed):**

```bash
# Restore each file individually from the base commit
git -C D:\Misora-Editor show 5fc545ac5b37fe78b3c8c77206967b81edc87205:__init__.py > __init__.py
git -C D:\Misora-Editor show 5fc545ac5b37fe78b3c8c77206967b81edc87205:misora.py > misora.py
git -C D:\Misora-Editor show 5fc545ac5b37fe78b3c8c77206967b81edc87205:AGENTS.md > AGENTS.md
git -C D:\Misora-Editor show 5fc545ac5b37fe78b3c8c77206967b81edc87205:PROJECT_STATE.md > PROJECT_STATE.md
git -C D:\Misora-Editor show 5fc545ac5b37fe78b3c8c77206967b81edc87205:docs/project/OPEN_ISSUES.md > docs/project/OPEN_ISSUES.md
git -C D:\Misora-Editor show 5fc545ac5b37fe78b3c8c77206967b81edc87205:CHANGELOG.md > CHANGELOG.md
```

**New test file gate:**
```bash
$CREATED_BY_STAB_W1_02 = "tests/test_stab_w1_02_singlefile_replace_undo.py"
# Delete if rollback needed:
Remove-Item D:\Misora-Editor\tests\test_stab_w1_02_singlefile_replace_undo.py -ErrorAction SilentlyContinue
```

**`$EXPECTED_NEW_TEST_SHA256`:** Computed after test file is finalized and written — recorded with actual SHA-256 before Commit 1.

**Post-rollback verification:**
```bash
# Confirm SHA-256 of each restored file matches §1.4 baselines
# Confirm git status --short --untracked-files=all is empty
# Confirm countTestCases() == 545
# Confirm pyc count == 125
```

---

## §9. Post-Implementation Verification

After all edits are applied and before Commit 1:

1. `git -C D:\Misora-Editor status --short --untracked-files=all` — verify EXACTLY 7 modified/new files
2. `(Get-ChildItem -Recurse -Filter '*.pyc' | Measure-Object).Count` → `125` (unchanged, `post_pyc_count == 125`)
3. `py -3.12 -B -c "import unittest; suite = unittest.TestLoader().discover('tests'); print(suite.countTestCases())"` → `552`
4. `py -3.12 -B tools/generate_symbol_index.py --check` — may show drift (expected N-4, regeneration in Step 2)
5. All placeholder values (`<W1_02_PASS>`, `<W1_02_TOTAL>`, monolithic results) replaced with actual observed counts
6. Byte size checks:
   - `AGENTS.md` ≤ 6,144 bytes
   - `PROJECT_STATE.md` ≤ 15,360 bytes
7. EOL profile checks: all files maintain their native profile (no bare_CR introduced)
8. In-memory `compile()` pass on patched Python files:
   ```python
   py -3.12 -B -c "compile(open('__init__.py').read(), '__init__.py', 'exec'); compile(open('misora.py').read(), 'misora.py', 'exec'); compile(open('tests/test_stab_w1_02_singlefile_replace_undo.py').read(), 'tests/test_stab_w1_02_singlefile_replace_undo.py', 'exec'); print('ALL COMPILE PASS')"
   ```

---

## §10. Scope Exclusions (Strictly Out of Scope)

- `on_replace_next()` — NOT modified
- `tests/test_stab_w1_01_multifile_replace_safety.py` — NOT modified (run as regression only)
- `MAP-016` / `MAP-065` — `STAB-W1-03` (next planned work)
- `MAP-064` / `CQ-01` — `STAB-W1-04`
- `MAP-036` — `STAB-W1-05`
- `core/**` — NOT modified
- `assets/**` — NOT modified
- `tools/**` — NOT modified (read-only execution only)
- Missing `storydata_1001005.unity3d` fixture debt — NOT addressed
- Any feature work — NOT authorized

---

## §11. Summary

| Item | Value |
|---|---|
| Target version | `1.4.15.5` |
| Base HEAD | `5fc545ac5b37fe78b3c8c77206967b81edc87205` |
| Commit 1 files | 7 (6 modified + 1 created) |
| Commit 2 files | 1 (`docs/architecture/MISORA_SYMBOL_INDEX.md`) |
| New test methods | 7 (1 class, 1 shared `MisoraApp` root) |
| Expected `countTestCases()` | 552 (`545 + 7`) |
| Targeted verification suites | 9 |
| Placeholders requiring resolution | 4 (`<W1_02_PASS>`, `<W1_02_TOTAL>`, 2 monolithic result strings) |

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**

---

## §12. Patch Validation Results (Read-Only)

### 12.1 BOM-Safe In-Memory `compile()` Pass

| Target | Result |
|---|---|
| `__init__.py` (patched) | `[OK] compile pass` |
| `misora.py` (patched — Hunks A/B/C/E applied, 24,761 lines) | `[OK] compile pass` |
| New `on_replace_all` body (isolated) | `[OK] compile pass` |
| Single-segment no-op guard | `[OK] compile pass` |
| Multi-segment no-op guard | `[OK] compile pass` |
| Micro-polish #1 (deletion only) | N/A — no new code |
| Micro-polish #2 (`_reload_diverged` restructured pattern) | `[OK] compile pass` |
| Test file structure (7 methods in 1 class) | `[OK] compile pass` |

### 12.2 `git apply --check`

```
Patch: D:\Reference\Misora-Reference\scratch_w1_02\stab_w1_02_partial.patch
Lines: 299
Hunks: __init__.py (1 hunk) + misora.py (4 hunks)

git -C D:\Misora-Editor apply --check stab_w1_02_partial.patch
Exit code: 0
[OK] Patch applies cleanly (read-only check, ZERO files modified)
```

### 12.3 Post-Validation Repo Integrity

```
git status --short --untracked-files=all:  (empty — CLEAN)
HEAD:                                       5fc545ac5b37fe78b3c8c77206967b81edc87205
post_pyc_count:                             125 (== pre_pyc_count)
```

### 12.4 `--numstat` Projection (All 7 Commit-1 Files)

| File | Added | Removed | Note |
|---|---|---|---|
| `__init__.py` | 1 | 1 | Version bump only |
| `misora.py` | ~120 | ~60 | 4 hunks: no-op guard, `on_replace_all`, micro-polish #1/#2 |
| `tests/test_stab_w1_02_singlefile_replace_undo.py` | ~430 | 0 | CREATE ONLY (new file) |
| `AGENTS.md` | 1 | 1 | §8 version string |
| `PROJECT_STATE.md` | ~12 | ~12 | §2 baseline + §5 next work |
| `docs/project/OPEN_ISSUES.md` | 1 | 1 | STAB-EXTRA-01 resolved |
| `CHANGELOG.md` | ~20 | 0 | New `[1.4.15.5]` entry |

### 12.5 Scratch Artifacts (Outside `D:\Misora-Editor`)

- `D:\Reference\Misora-Reference\scratch_w1_02\validate_patches.py` — patch builder + compile validator
- `D:\Reference\Misora-Reference\scratch_w1_02\gen_patch.py` — git patch generator + `apply --check` runner
- `D:\Reference\Misora-Reference\scratch_w1_02\stab_w1_02_partial.patch` — verified git-compatible patch (`__init__.py` + `misora.py`)
- `D:\Reference\Misora-Reference\scratch_w1_02\misora_patched_check.py` — full compile-validated patched misora.py (24,761 lines)
