# BUGFIX-W1B Gatekeeper Verification Report (`fix/bugfix-w1b-replace-undo-save-kernel`, `v1.4.15.34`)

**Repository:** `D:\Misora-Editor`  
**PR / Branch:** PR #20 — `fix/bugfix-w1b-replace-undo-save-kernel` (`HEAD`: `d42f2032c44ecd9014496ebd6599384ea7a24875`, base: `main` @ `b362d6722971d23cf4060ab5a13f6e107cb7fd91`)  
**Environment:** Windows 11 · Python `3.12.10` (`py -3.12 -B -W error::SyntaxWarning`)  
**Date:** 2026-12-05  
**Gatekeeper Status:** **STOP GATE TRIGGERED (Sub-batch 1 errors in `tests/test_bugfix_w1b_replace_undo_save_kernel.py` — awaiting Gatekeeper fix authorization)**

---

## 1. Preflight & Branch Checkout

- Pre-checkout `main`: `b362d6722971d23cf4060ab5a13f6e107cb7fd91`, clean working tree (`git status --short --untracked-files=all` empty).
- `pre_pyc_count`: **`151`**
- Checked out `fix/bugfix-w1b-replace-undo-save-kernel` cleanly at `d42f2032c44ecd9014496ebd6599384ea7a24875`.
- `git diff --stat b362d6722971d23cf4060ab5a13f6e107cb7fd91..HEAD` matched ONLY the exact 5 allowlisted files (`CHANGELOG.md`, `PROJECT_STATE.md`, `__init__.py`, `misora.py`, `tests/test_bugfix_w1b_replace_undo_save_kernel.py`), with empty `git status --short --untracked-files=all`.
- `git log -n 3 --oneline`:
  ```text
  d42f203 BUGFIX-W1B: fix Replace, Undo, and Save data-safety kernels
  b362d67 Merge pull request #19 from ImaterialC/fix/bugfix-w1a-core-data-safety (BUGFIX-W1A v1.4.15.33)
  62690d4 BUGFIX-W1A: regenerate MISORA_SYMBOL_INDEX.md (N-4)
  ```

---

## 2. Static Compile, AST & Hygiene Audit (`py -3.12 -B -W error::SyntaxWarning`)

- **BOM-safe in-memory `compile()` (`encoding="utf-8-sig"`) & `ast.parse()`:** **3/3 PASS** across:
  - `__init__.py`
  - `misora.py`
  - `tests/test_bugfix_w1b_replace_undo_save_kernel.py`
- **EOL & byte metrics across all 5 changed files:**
  - `CHANGELOG.md`: `bytes=247747, crlf=1317, bare_cr=0, bare_lf=0, bom=False` (`[1.4.15.34]` escaped backticks: `0`)
  - `PROJECT_STATE.md`: `bytes=3487, crlf=30, bare_cr=0, bare_lf=0, bom=False` (`<= 15,360` bytes: `True`; escaped backticks: `0`)
  - `__init__.py`: `bytes=56, crlf=2, bare_cr=0, bare_lf=0, bom=False`
  - `misora.py`: `bytes=625395, crlf=13057, bare_cr=0, bare_lf=0, bom=False`
  - `tests/test_bugfix_w1b_replace_undo_save_kernel.py`: `bytes=22497, crlf=445, bare_cr=0, bare_lf=0, bom=False`

---

## 3. Sequential 29-Suite Windows / Python 3.12.10 Unittest Gate

- **Discovery `countTestCases()`:** **`725`** (`718 + 7`)
- **Sub-batch 1** (15 suites, `-v`: `test_bugfix_w1b_replace_undo_save_kernel`, `test_bugfix_w1a_core_data_safety`, `test_mod_13`..`test_mod_01`): **`71/78 PASS, 7 ERROR`** (`Ran 78 tests in 6.708s`, `FAILED (errors=7)`):
  - `tests.test_bugfix_w1b_replace_undo_save_kernel`: `test_01` ok, `test_02` ok, `test_03` ok, **`test_04` ERROR (1)**, **`test_05` ERROR (6 subtests)**, `test_06` ok, `test_07` ok.
  - `tests.test_bugfix_w1a_core_data_safety`: **5/5 PASS**.
  - `tests.test_mod_13` .. `tests.test_mod_01`: **66/66 PASS**.
- **Sub-batches 2, 3 & 4:** **NOT RUN** (STOP GATE triggered immediately upon Sub-batch 1 errors).

### Verbatim Error Tracebacks

```text
======================================================================
ERROR: test_04_replace_next_preserves_multisegment_boundaries_and_records_uid (tests.test_bugfix_w1b_replace_undo_save_kernel.TestBugfixW1BReplaceUndoSaveKernel.test_04_replace_next_preserves_multisegment_boundaries_and_records_uid)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w1b_replace_undo_save_kernel.py", line 241, in test_04_replace_next_preserves_multisegment_boundaries_and_records_uid
    operation = app.undo_journal._file_states[str(app.current_file_path)].undo_stack[-1]
                ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'C:\\Users\\Cornelia\\AppData\\Local\\Temp\\misora_w1b_segments_epm462su\\story.txt'

======================================================================
ERROR: test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception (tests.test_bugfix_w1b_replace_undo_save_kernel.TestBugfixW1BReplaceUndoSaveKernel.test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception) (action='undo', failure='false')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w1b_replace_undo_save_kernel.py", line 307, in test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception
    journal_state = app.undo_journal._file_states[str(app.current_file_path)]
                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'C:\\Users\\Cornelia\\AppData\\Local\\Temp\\misora_w1b_undo_8w5mujn4\\undo.txt'

======================================================================
ERROR: test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception (tests.test_bugfix_w1b_replace_undo_save_kernel.TestBugfixW1BReplaceUndoSaveKernel.test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception) (action='undo', failure='exception')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w1b_replace_undo_save_kernel.py", line 307, in test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception
    journal_state = app.undo_journal._file_states[str(app.current_file_path)]
                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'C:\\Users\\Cornelia\\AppData\\Local\\Temp\\misora_w1b_undo_8w5mujn4\\undo.txt'

======================================================================
ERROR: test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception (tests.test_bugfix_w1b_replace_undo_save_kernel.TestBugfixW1BReplaceUndoSaveKernel.test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception) (action='redo', failure='false')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w1b_replace_undo_save_kernel.py", line 307, in test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception
    journal_state = app.undo_journal._file_states[str(app.current_file_path)]
                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'C:\\Users\\Cornelia\\AppData\\Local\\Temp\\misora_w1b_undo_8w5mujn4\\undo.txt'

======================================================================
ERROR: test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception (tests.test_bugfix_w1b_replace_undo_save_kernel.TestBugfixW1BReplaceUndoSaveKernel.test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception) (action='redo', failure='exception')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w1b_replace_undo_save_kernel.py", line 307, in test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception
    journal_state = app.undo_journal._file_states[str(app.current_file_path)]
                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'C:\\Users\\Cornelia\\AppData\\Local\\Temp\\misora_w1b_undo_8w5mujn4\\undo.txt'

======================================================================
ERROR: test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception (tests.test_bugfix_w1b_replace_undo_save_kernel.TestBugfixW1BReplaceUndoSaveKernel.test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception) (action='undo', rollback='fails')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w1b_replace_undo_save_kernel.py", line 332, in test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception
    journal_state = app.undo_journal._file_states[str(app.current_file_path)]
                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'C:\\Users\\Cornelia\\AppData\\Local\\Temp\\misora_w1b_undo_8w5mujn4\\undo.txt'

======================================================================
ERROR: test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception (tests.test_bugfix_w1b_replace_undo_save_kernel.TestBugfixW1BReplaceUndoSaveKernel.test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception) (action='redo', rollback='fails')
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w1b_replace_undo_save_kernel.py", line 332, in test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception
    journal_state = app.undo_journal._file_states[str(app.current_file_path)]
                    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
KeyError: 'C:\\Users\\Cornelia\\AppData\\Local\\Temp\\misora_w1b_undo_8w5mujn4\\undo.txt'

----------------------------------------------------------------------
Ran 78 tests in 6.708s

FAILED (errors=7)
```

---

## 4. Root-Cause Diagnosis

1. **Direct Cause (Test-Side Unnormalized Dict Lookup on Windows):**
   - In `core/undo_journal.py`, `MasterUndoJournal._file_states` is keyed by `_norm_path(p)` (`core/undo_journal.py:24-33`, `:156-171`):
     ```python
     return os.path.normcase(os.path.normpath(s))
     ```
   - On Windows, `os.path.normcase()` lowercases drive letters and path components (`C:\Users\Cornelia\...` -> `c:\users\cornelia\...`).
   - In `tests/test_bugfix_w1b_replace_undo_save_kernel.py`, three lines index `app.undo_journal._file_states` directly with the raw unnormalized `str(app.current_file_path)`:
     - Line 241 (`test_04_replace_next_preserves_multisegment_boundaries_and_records_uid`)
     - Line 307 (`test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception`)
     - Line 332 (`test_05_on_undo_and_on_redo_rollback_atomic_on_mid_batch_false_or_exception`)
2. **Why Linux Sandbox Missed This:**
   - On POSIX/Linux, `os.path.normcase()` is a no-op (case-sensitive), so `os.path.normcase(os.path.normpath(str(p)))` equals `str(p)` for temp paths like `/tmp/misora_w1b_...`.
   - On Windows, `tempfile.TemporaryDirectory()` returns mixed-case `C:\Users\Cornelia\AppData\Local\Temp\...`, causing all three raw `str(app.current_file_path)` lookups against `_file_states` to raise `KeyError`.
3. **Production Code Status (`misora.py`):**
   - The underlying production behavior exercised before those three test assertions (multi-segment Replace Next in `test_04`, and `on_undo`/`on_redo` rollback + `_restore_failed_undo_op` in `test_05`) had already passed all preceding assertions before hitting the `_file_states[str(app.current_file_path)]` lookup.
4. **Proposed Fix (Awaiting Gatekeeper Authorization):**
   - In `tests/test_bugfix_w1b_replace_undo_save_kernel.py` lines 241, 307, and 332, replace `app.undo_journal._file_states[str(app.current_file_path)]` with `app.undo_journal._get_state(str(app.current_file_path))` (or `app.undo_journal._file_states[app.undo_journal._get_key(app.current_file_path)]`).

---

## 5. Bytecode & Repository State at STOP GATE

- `pre_pyc_count`: **`151`**
- `post_pyc_count`: **`151`** (`0` new `.pyc` files)
- **Doc / Index updates:** **NOT PERFORMED** (honored STOP GATE; `CHANGELOG.md`, `PROJECT_STATE.md`, and `docs/architecture/MISORA_SYMBOL_INDEX.md` remain untouched on PR #20 `HEAD`).
- `git status --short --untracked-files=all`: **empty** (clean checkout at `d42f2032c44ecd9014496ebd6599384ea7a24875`).
- No Python or documentation files in `D:\Misora-Editor` were modified; no `git commit` or `git push` was run.
