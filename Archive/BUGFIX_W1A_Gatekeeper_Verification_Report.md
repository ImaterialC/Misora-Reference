# BUGFIX-W1A Gatekeeper Verification Report (`fix/bugfix-w1a-core-data-safety`, `v1.4.15.33`)

**Repository:** `D:\Misora-Editor`  
**PR / Branch:** PR #19 — `fix/bugfix-w1a-core-data-safety` (`HEAD`: `7b1937771e845c11483322f8debabe110fd65a7b`, base: `main` @ `0fcfbc3a87673a7fbdfe8d933c0240fcd7801992`)  
**Environment:** Windows 11 · Python `3.12.10` (`py -3.12 -B -W error::SyntaxWarning`)  
**Date:** 2026-12-05  
**Gatekeeper Status:** **STOP GATE TRIGGERED (Sub-batch 2 failure — awaiting Gatekeeper fix authorization)**

---

## 1. Preflight & Branch Checkout

- Pre-checkout `main`: `0fcfbc3a87673a7fbdfe8d933c0240fcd7801992`, clean working tree (`git status --short --untracked-files=all` empty).
- `pre_pyc_count`: **`151`**
- Checked out `fix/bugfix-w1a-core-data-safety` cleanly at `7b1937771e845c11483322f8debabe110fd65a7b`.
- `git diff --stat 0fcfbc3a87673a7fbdfe8d933c0240fcd7801992..HEAD` matched ONLY the exact 7 allowlisted files (`CHANGELOG.md`, `PROJECT_STATE.md`, `__init__.py`, `core/story_ast.py`, `core/undo_journal.py`, `core/xuat_cleanup.py`, `tests/test_bugfix_w1a_core_data_safety.py`), with empty `git status --short --untracked-files=all`.
- `git log -n 3 --oneline`:
  ```text
  7b19377 fix: close W1A core data-safety regressions
  0fcfbc3 Merge pull request #18 from ImaterialC/docs/agent-first-documentation-map-20261204
  d41e324 docs: polish agent context references
  ```

---

## 2. Static Compile, AST & Hygiene Audit (`py -3.12 -B -W error::SyntaxWarning`)

- **BOM-safe in-memory `compile()` (`encoding="utf-8-sig"`) & `ast.parse()`:** **PASS** across all 5 Python files:
  - `__init__.py`
  - `core/undo_journal.py`
  - `core/story_ast.py`
  - `core/xuat_cleanup.py`
  - `tests/test_bugfix_w1a_core_data_safety.py`
- **EOL & byte metrics across all 7 changed files:**
  - `__init__.py`: `bytes=56, crlf=2, bare_cr=0, bare_lf=0, bom=False`
  - `core/undo_journal.py`: `bytes=16059, crlf=413, bare_cr=0, bare_lf=0, bom=False`
  - `core/story_ast.py`: `bytes=50145, crlf=1158, bare_cr=0, bare_lf=0, bom=False`
  - `core/xuat_cleanup.py`: `bytes=44644, crlf=1097, bare_cr=0, bare_lf=0, bom=False`
  - `tests/test_bugfix_w1a_core_data_safety.py`: `bytes=12330, crlf=271, bare_cr=0, bare_lf=0, bom=False`
  - `CHANGELOG.md`: `bytes=243751, crlf=1295, bare_cr=0, bare_lf=0, bom=False`
  - `PROJECT_STATE.md`: `bytes=2803, crlf=27, bare_cr=0, bare_lf=0, bom=False` (`<= 15,360` bytes: `True`)

---

## 3. Sequential 19-Suite Windows / Python 3.12.10 Unittest Gate

- **Discovery `countTestCases()`:** **`720`** (`713 + 7`)
- **Sub-batch 1** (`tests.test_bugfix_w1a_core_data_safety`, `tests.test_p3_s03_binary_v2`, `tests.test_p3_s04_ast_mutations`, `tests.test_stab_w1_04_v2_empty_and_inject_contract`, `tests.test_stab_w1_05_ast_voice_span` — 5 suites, `-v`): **`36/36 PASS`** (`13.278s`, `0 SKIP / 0 FAIL / 0 ERROR`).
- **Sub-batch 2** (`tests.test_p3_s07_undo_locks_raw`, `tests.test_s7_undo_speaker_safety`, `tests.test_stab_w1_02_singlefile_replace_undo`, `tests.test_stab_w1_03_speaker_paste_undo`, `tests.test_stab_w1_08_state_undo_lifecycle_safety` — 5 suites): **`39/40 PASS, 1 FAIL`** (`32.585s`, `0 SKIP / 1 FAIL / 0 ERROR`).
- **Sub-batches 3 & 4:** **NOT RUN** (STOP GATE triggered immediately upon Sub-batch 2 failure).

### Verbatim Failure Traceback

```text
======================================================================
FAIL: test_06_multiseg_paste_script_and_adjacent_same_speaker_merge (tests.test_stab_w1_03_speaker_paste_undo.TestStabW103SpeakerPasteUndo.test_06_multiseg_paste_script_and_adjacent_same_speaker_merge)
Multi-seg Paste-Script preserves N-seg delta parity; adjacent print->print merge uses DocumentRecordsDelta.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_stab_w1_03_speaker_paste_undo.py", line 561, in test_06_multiseg_paste_script_and_adjacent_same_speaker_merge
    self.assertEqual(len(doc_merge.boxes), 1)
AssertionError: 2 != 1

----------------------------------------------------------------------
Ran 40 tests in 32.585s

FAILED (failures=1)
```

---

## 4. Root-Cause Diagnosis

PR #19 (`7b193777`) introduced a direct behavioral contract conflict between `CON-04` (`core/story_ast.py`) and the existing `STAB-W1-03` regression contract (`tests/test_stab_w1_03_speaker_paste_undo.py` + `misora.py`):

1. **What PR #19 changed (`core/story_ast.py`):**
   - Extracted `_insert_neighbor_breakers(self, box: Box, target_kind: str, target_sp: str)` from `set_box_kind()`.
   - In `StoryDocument.inject_box()` (lines 693–696), when a `print` box changes to a different non-empty speaker (`box.kind == "print" and norm_sp and norm_sp != old_speaker`), it now calls `self._insert_neighbor_breakers(box, "print", norm_sp)`, which inserts a canonical `Record(cmd_id=10, cmd_name="touch", args=[])` breaker before/after the box if an adjacent `print` box without a breaker has the same speaker (`norm_sp`).
   - Added `tests/test_bugfix_w1a_core_data_safety.py::test_04_inject_box_same_speaker_change_does_not_merge_adjacent_boxes`, asserting that changing Box 1's speaker (`"Kokkoro"` -> `"Pecorine"`) next to Box 0 (`"Pecorine"`, separated only by `Record(cmd_id=5, cmd_name="face", args=["smile"])`, with no `touch#10` breaker) inserts a `touch` breaker and keeps `len(doc.boxes) == 2`.
2. **What existing test `tests/test_stab_w1_03_speaker_paste_undo.py` expects:**
   - `test_06_multiseg_paste_script_and_adjacent_same_speaker_merge` (lines 545–592) constructs:
     ```python
     doc_merge = StoryDocument([
         Record(cmd_id=6, cmd_name="print", args=["Pecorine", "First {0}"]),
         Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Second {0}"]),
     ])
     ```
   - It then explicitly tests **adjacent `print->print` same-speaker merge (no `touch#10` breaker) -> `DocumentRecordsDelta`**:
     - Part (a) at lines 558–565: calls `app._commit_speaker_edit(source="keyboard")` with `speaker_var = "Pecorine"` and asserts `len(doc_merge.boxes) == 1` (line 561) and `isinstance(m_delta, DocumentRecordsDelta)` (line 565).
     - Part (b) at lines 575–584: calls `app._show_paste_preview_and_apply("@@Pecorine\nMerged {0}\n", confirm=False)` and asserts `len(doc_merge.boxes) == 1` (line 580) and `isinstance(p_delta, DocumentRecordsDelta)` (line 584).
   - Because `inject_box()` now inserts a `touch#10` breaker before Box 1, `doc_merge` does not merge into 1 box; `len(doc_merge.boxes)` remains `2`, failing line 561 (`AssertionError: 2 != 1`) — and line 580 would fail identically.
3. **Why PR #19's Linux run missed this:**
   - PR #19's Linux sandbox run executed only `tests.test_bugfix_w1a_core_data_safety` and selected headless tests from `test_p3_s03_binary_v2` and `test_p3_s04_ast_mutations`; it could not run Tk-dependent suites such as `test_stab_w1_03_speaker_paste_undo`.
4. **Architectural / Product Decision Needed:**
   - `misora-safety.md` Rule 6 requires: *"Clearing a speaker adjacent to narration MUST keep boxes separate (never implicitly merge)."* (`print -> tag` / `DEF-02`).
   - Meanwhile, `STAB-W1-03` (`MAP-016` / `MAP-065`, `misora.py:6994-7028` and `misora.py:12055-12093`, `tests/test_stab_w1_03_speaker_paste_undo.py:545-592`) explicitly implemented and tested **adjacent `print -> print` same-speaker merge** with `DocumentRecordsDelta` rollback/undo.
   - Gatekeeper / Project Lead ruling is required on whether:
     - **Option A (Keep `CON-04` non-merging for `print -> print`):** Update `tests/test_stab_w1_03_speaker_paste_undo.py::test_06` (and evaluate whether `DocumentRecordsDelta` merge paths in `misora.py` remain needed for any other case, or test `DocumentRecordsDelta` directly if kept), **OR**
     - **Option B (Preserve `STAB-W1-03` `print -> print` merge):** Revert/adjust the `CON-04` change in `core/story_ast.py` and `tests/test_bugfix_w1a_core_data_safety.py::test_04`.

---

## 5. Bytecode & Repository State at STOP GATE

- `pre_pyc_count`: **`151`**
- `post_pyc_count`: **`151`** (`0` new `.pyc` files)
- **Doc / Index updates:** **NOT PERFORMED** (honored STOP GATE; `CHANGELOG.md`, `PROJECT_STATE.md`, and `docs/architecture/MISORA_SYMBOL_INDEX.md` remain untouched on PR #19 `HEAD`).
- `git status --short --untracked-files=all`: **empty** (clean checkout at `7b1937771e845c11483322f8debabe110fd65a7b`).
- No Python or documentation files in `D:\Misora-Editor` were modified; no `git commit` or `git push` was run.
