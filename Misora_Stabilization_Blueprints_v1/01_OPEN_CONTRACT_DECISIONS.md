# OPEN CONTRACT & POLICY DECISIONS (RULINGS REQUIRED BEFORE WAVE 1)

This file consolidates the **4 explicit product/architectural decisions** that cannot be decided purely by defect triage. Reviewers (GPT-6 / Qwen) are asked to issue a clear recommendation for each item so the Project Lead can lock them once in `docs/project/DECISIONS.md` before Wave 1 begins.

---

## Decision A — `CQ-01` (Retired `MAP-062` Slot): `StoryDocument.inject_box()` Segment-Count Mismatch Contract

- **Location:** `core/story_ast.py:596-671` (`StoryDocument.inject_box()`)
- **Verified Docstring (`L604-608`):**
  > `"Update a dialogue box in-place, redistributing text across underlying binary segments. Preserves unmanaged command arguments, updates seg.raw, and enforces narration rules. Rejects records not owned by this document."`
- **Current Behavior (`L638-671`):** Implements a 3-branch redistribution fallback when `seg_texts` is `None` OR when `len(seg_texts) != len(segs)` (silently redistributing and clearing non-target segments to `fill`).
- **Context:** Calling `inject_box()` with `seg_texts=None` is legitimate when callers only have flat text; however, passing an explicit `seg_texts` list whose length does NOT match `len(segs)` can silently discard/flatten segment boundaries without warning.

### Options
- **Option A1 (Recommended — Differentiated Contract):**
  - Keep `seg_texts=None` using the existing 3-branch redistribution fallback (backward-compatible for flat-text callers and legacy tests).
  - When `seg_texts is not None` and `len(seg_texts) != len(segs)`: **raise `ValueError`** (fail loud on explicit caller bug) OR log a structured warning if any verified production caller relies on mismatched lengths.
  - Prerequisite before coding Session 6: run a repo-wide grep of all `inject_box(` callers (production + tests) to verify zero legitimate callers intentionally pass mismatched `seg_texts`.
- **Option A2 (Document-Only Retention):** Keep silent 3-branch fallback for both `None` and length mismatch, and update the docstring to explicitly document that contract.

**Requested Reviewer Ruling:** Recommend **A1** (strict on explicit mismatch, fallback on `None`) or **A2** (document existing fallback).

---

## Decision B — `MAP-022` (`AGENTS.md §4`): Load-Time External-Modification Detection in `core/bundle_io.py`

- **Location:** `core/bundle_io.py:204-205, 300-306` (`save_bundle_story` / `load_bundle_story`)
- **Current Behavior:** `bundle_io.py` captures the on-disk bundle fingerprint only at the start of Save, not at Open/Load time. If another tool or user edits the `.unity3d` bundle on disk between Open and Save, Misora overwrites the external changes silently (while still passing its own 7-gate atomic write self-check).
- **Governance Link:** `AGENTS.md §4` protects `.unity3d` atomic save integrity and requires careful handling of any `bundle_io.py` contract change.

### Options
- **Option B1 (Recommended — Opt-In Expected-Fingerprint Parameter + Conflict Guard):**
  - Return/store a lightweight load-time disk fingerprint (e.g., `(mtime_ns, size, sha256)` captured during `load_bundle_story()` or stored on the open document entry in `misora.py`).
  - Add an optional keyword parameter `expected_source_sha256: Optional[str] = None` to `save_bundle_story()` (preserving 100% backward compatibility with all existing callers and unit tests).
  - If provided and the current on-disk file SHA-256 differs from `expected_source_sha256`, abort save before writing and raise a typed exception (e.g., `ExternalBundleModifiedError`), allowing the UI to prompt the user: *Reload from Disk / Overwrite Anyway / Cancel*.
  - After a successful save, update the document entry's stored fingerprint to the newly written file's SHA-256.
- **Option B2 (Defer / Accept Last-Writer-Wins):** Document that `bundle_io.py` guarantees atomic self-consistency during Save only, and defer external-modification detection to a future feature phase.

**Requested Reviewer Ruling:** Recommend **B1** (backward-compatible `expected_source_sha256` conflict detection) or **B2** (defer).

---

## Decision C — `MAP-060`: `_clearable_xuat_sets()` Clearing Modified Status for Ineligible/Orphan UIDs

- **Location:** `misora.py:13854-13874` (`_clearable_xuat_sets()`, folding at `L13866` & `L13868`)
- **Verified Historical Contract (`CHANGELOG.md` L79, `### S11b2 (v1.4.12)`):**
  > `"Updated on_save() and _save_document_entry() to clear ONLY (succeeded | unmatched) | ineligible/orphan targets across _modified_boxes, _modified_box_uids, and entry["modified_box_uids"] (fixing the premature entry["modified_box_uids"] = set() clear before XUAT sync in _save_document_entry(), and fixing index-vs-UID mapping without swapped tuple unpacking)."`
- **Tension:** Clearing ineligible/orphan UIDs was intentional in S11b2 so a user isn't permanently stuck with an un-clearable "modified" indicator after saving a box that has no JP-key / cannot sync to XUAT. However, doing so without informing the user can make them believe XUAT was updated when some boxes were actually skipped as ineligible.

### Options
- **Option C1 (Recommended — Keep S11b2 Clearing Logic + Add Non-Blocking UX/Log Visibility):**
  - Keep `_clearable_xuat_sets()` clearing `(succeeded | unmatched) | ineligible/orphan` so existing S11b2 tests and dirty-state UX do NOT regress.
  - When `len(ineligible_uids) > 0` during XUAT sync on Save, surface a clear non-blocking status bar / notification message and structured log entry (e.g., `"XUAT sync: X updated, Y skipped (no JP source key / ineligible)"`).
- **Option C2 (Keep As-Is, Close as WAD):** Close `MAP-060` as Working-As-Designed per `S11b2` without UX changes.
- **Option C3 (Do Not Clear Ineligible UIDs):** Stop folding `ineligible_uids` into `clearable_uids` (HIGH RISK: breaks S11b2 contract and leaves permanent stale modified markers unless a separate clear mechanism is built).

**Requested Reviewer Ruling:** Recommend **C1**, **C2**, or **C3**.

---

## Decision D — Wave 3 Dead Code Scope Policy (`MAP-050`..`MAP-056`, Session 15 `1.4.15.15`)

- **Current Rule:** `VERIFIED-UNREFERENCED != APPROVED-FOR-REMOVAL`. Zero deletion is currently authorized.
- **Question:** Confirm that Wave 3 remains **strictly gated behind a separate Project Lead post-Wave-2 charter**, limited at most to the 4 misleading dead methods (`MAP-050`), `_ReplaceRowProxy` (`MAP-051`), duplicate `if` (`MAP-054`), and no-op `finally` (`MAP-056`), while deferring passive dead code (`MAP-052`, `MAP-053`) to `DEF-10` and permanently protecting test-only symbols (`MAP-055` `clear_icon_cache`, `has_jp_key`, `find_and_update`, `clone_boxes`).

**Requested Reviewer Ruling:** Confirm **KEEP STRICTLY GATED / SEPARATE CHARTER** (or propose adjustments).
