# BUGFIX-W2A Gatekeeper Verification Report (`fix/bugfix-w2a-search-engine-mixin`, `v1.4.15.35`)

**Repository:** `D:\Misora-Editor`  
**PR / Branch:** PR #23 — `fix/bugfix-w2a-search-engine-mixin` (`HEAD`: `9f8bdd342dfe45c87eeb32d891e2f9a0b2e7f698`, base: `main` @ `7f17da83c9ac93c6bff0ba592ad7d7ab612aaca4`)  
**Environment:** Windows 11 · Python `3.12.10` (`py -3.12 -B -W error::SyntaxWarning`)  
**Date:** 2026-12-05  
**Gatekeeper Status:** **STOP GATE TRIGGERED (Sub-batch 1 failure in `tests/test_bugfix_w2a_search_engine_mixin.py` — awaiting Gatekeeper fix authorization)**

---

## 1. Preflight & Branch Checkout

- Pre-checkout `main`: `7f17da83c9ac93c6bff0ba592ad7d7ab612aaca4`, clean working tree (`git status --short --untracked-files=all` empty).
- `pre_pyc_count`: **`151`**
- Checked out `fix/bugfix-w2a-search-engine-mixin` cleanly at `9f8bdd342dfe45c87eeb32d891e2f9a0b2e7f698`.
- `git diff --stat 7f17da83c9ac93c6bff0ba592ad7d7ab612aaca4..HEAD` matched ONLY the exact 3 allowlisted PR files:
  - `core/search_engine.py | 52 ++--`
  - `tests/test_bugfix_w2a_search_engine_mixin.py | 386 +++++++++++++++++++++++++++`
  - `ui/mixins/search_replace.py | 291 ++++++++++++--------`
  - `3 files changed, 599 insertions(+), 130 deletions(-)`
- `git status --short --untracked-files=all` immediately after checkout: **empty**.
- `git log -n 3 --oneline`:
  ```text
  9f8bdd3 BUGFIX-W2A: harden search snapshots, queue lifecycle, navigation and matcher parity
  7f17da8 Merge pull request #20 from ImaterialC/fix/bugfix-w1b-replace-undo-save-kernel (BUGFIX-W1B v1.4.15.34)
  acaf2b7 BUGFIX-W1B: regenerate MISORA_SYMBOL_INDEX.md (N-4)
  ```

---

## 2. Static Compile, AST & Hygiene Audit (`py -3.12 -B -W error::SyntaxWarning`)

- **BOM-safe in-memory `compile()` (`encoding="utf-8-sig"`) & `ast.parse()`:** **3/3 PASS** across:
  - `core/search_engine.py`
  - `ui/mixins/search_replace.py`
  - `tests/test_bugfix_w2a_search_engine_mixin.py`
- **EOL & byte metrics across all 3 changed files:**
  - `core/search_engine.py`: `bytes=20587, crlf=503, bare_cr=0, bare_lf=0, bom=False`
  - `ui/mixins/search_replace.py`: `bytes=41949, crlf=880, bare_cr=0, bare_lf=0, bom=False`
  - `tests/test_bugfix_w2a_search_engine_mixin.py`: `bytes=16926, crlf=386, bare_cr=0, bare_lf=0, bom=False`

---

## 3. Sequential 12-Suite Windows / Python 3.12.10 Unittest Gate

- **Discovery `countTestCases()`:** **`740`** (`725 + 15`)
- **Sub-batch 1** (5 suites, `-v`: `test_bugfix_w2a_search_engine_mixin`, `test_mod_13_ui_mixins_search_replace_extract`, `test_s9a_search_unicode`, `test_bugfix_w1b_replace_undo_save_kernel`, `test_bugfix_w1a_core_data_safety`): **`37/38 PASS, 1 FAIL`** (`Ran 38 tests in 0.772s`, `FAILED (failures=1)`):
  - `tests.test_bugfix_w2a_search_engine_mixin`: **14/15 PASS, 1 FAIL** (`test_04_unicode_line_separators_do_not_increment_ascii_line_number` failed).
  - `tests.test_mod_13_ui_mixins_search_replace_extract`: **5/5 PASS**.
  - `tests.test_s9a_search_unicode`: **6/6 PASS**.
  - `tests.test_bugfix_w1b_replace_undo_save_kernel`: **7/7 PASS**.
  - `tests.test_bugfix_w1a_core_data_safety`: **5/5 PASS**.
- **Sub-batches 2 & 3:** **NOT RUN** (STOP GATE triggered immediately upon Sub-batch 1 failure).

### Verbatim Failure Traceback

```text
======================================================================
FAIL: test_04_unicode_line_separators_do_not_increment_ascii_line_number (tests.test_bugfix_w2a_search_engine_mixin.BugfixW2ASearchEngineMixinTests.test_04_unicode_line_separators_do_not_increment_ascii_line_number)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_bugfix_w2a_search_engine_mixin.py", line 149, in test_04_unicode_line_separators_do_not_increment_ascii_line_number
    self.assertEqual([r.line_number for r in results], [1, 2])
AssertionError: Lists differ: [1, 3] != [1, 2]

First differing element 1:
3
2

- [1, 3]
?     ^

+ [1, 2]
?     ^


----------------------------------------------------------------------
Ran 38 tests in 0.772s

FAILED (failures=1)
```

---

## 4. Root-Cause Diagnosis

1. **Direct Cause (Test-Side Windows `os.linesep` Translation in `Path.write_text`):**
   - In `tests/test_bugfix_w2a_search_engine_mixin.py:145-150`:
     ```python
     def test_04_unicode_line_separators_do_not_increment_ascii_line_number(self):
         path = self.root / "unicode.txt"
         path.write_text("prefix\u2028needle\r\nneedle", encoding="utf-8")
         results = self.engine.search_file(path, SearchOptions("needle", include_bundles=False))
         self.assertEqual([r.line_number for r in results], [1, 2])
         self.assertEqual(results[0].full_text, "prefix\u2028needle")
     ```
   - `Path.write_text(..., encoding="utf-8")` uses `newline=None` by default. On Windows (`os.linesep == "\r\n"`), Python text-mode encoding translates the `\n` inside `"\r\n"` into `"\r\n"`, writing **`b'prefix\xe2\x80\xa8needle\r\r\nneedle'`** (`\r\r\n`) to disk (verified directly with `py -3.12 -B`).
   - `ProjectSearchEngine.search_file()` (`core/search_engine.py:403-404`) reads the file with `read_text_file_strictly(file_path)` and calls `split_lines_preserve_eol(decoded.text)` (`core/text_encoding.py:41-55`).
   - `split_lines_preserve_eol("prefix\u2028needle\r\r\nneedle")` matches `r"([^\r\n]*)(\r\n|\r|\n|$)"` and splits `\r\r\n` into:
     `[('prefix\u2028needle', '\r'), ('', '\r\n'), ('needle', '')]`, placing the second `"needle"` on **line 3** instead of **line 2** (`[1, 3]`).
2. **Why Linux Sandbox Missed This:**
   - On Linux/POSIX (`os.linesep == "\n"`), `Path.write_text` with `newline=None` performs no translation and writes `b'prefix\xe2\x80\xa8needle\r\nneedle'` verbatim, yielding `[1, 2]`.
3. **Production Code Status (`core/search_engine.py`, `core/text_encoding.py`):**
   - Production code is behaving as designed: `U+2028` did **not** split line 1 (`results[0].line_number == 1`), and `split_lines_preserve_eol` accurately split the literal `\r\r\n` sequence present in the file on Windows.
4. **Proposed Fix (Awaiting Gatekeeper Authorization):**
   - In `tests/test_bugfix_w2a_search_engine_mixin.py:147`, pass `newline=""` (or write UTF-8 bytes directly):
     ```python
     path.write_text("prefix\u2028needle\r\nneedle", encoding="utf-8", newline="")
     ```

---

## 5. Bytecode & Repository State at STOP GATE

- `pre_pyc_count`: **`151`**
- `post_pyc_count`: **`151`** (`0` new `.pyc` files)
- **Version Bump / Doc / Index Updates:** **NOT PERFORMED** (honored STOP GATE; `__init__.py`, `CHANGELOG.md`, `PROJECT_STATE.md`, and `docs/architecture/MISORA_SYMBOL_INDEX.md` remain untouched on PR #23 `HEAD`).
- `git status --short --untracked-files=all`: **empty** (clean checkout at `9f8bdd342dfe45c87eeb32d891e2f9a0b2e7f698`).
- No repository files in `D:\Misora-Editor` were modified; no `git commit`, `git push`, or `tools/generate_symbol_index.py` was run.
