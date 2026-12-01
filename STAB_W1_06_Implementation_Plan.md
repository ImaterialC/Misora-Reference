# Misora Stabilization — `STAB-W1-06` Implementation Plan (Target `v1.4.15.9`)

**Task ID:** `STAB-W1-06` (`MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` — Mixed-EOL line splitting, `split_lines_preserve_eol()`, unreadable-file handling, and XUAT cleanup/sync/index safety)  
**Mode:** `/plan` (STRICT READ-ONLY on `D:\Misora-Editor`; zero source, test, `.pyc`, or git changes performed).  
**Target Internal Stabilization Version:** `1.4.15.9` (project-specific 4-part stabilization sequence; **NOT** SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`).

---

## 1. Mandatory Read-Only Preflight (`HEAD` `82b15a99829f83463ce59aaff0e2afae5e25873d`)

### 1.1 Repository, Environment & Baseline Parity
- **Repo A (`D:\Misora-Editor`) Branch:** `main`
- **Exact `HEAD`:** `82b15a99829f83463ce59aaff0e2afae5e25873d`
- **`git status --short --untracked-files=all`:** Clean (empty)
- **`CREATE ONLY` check (`Test-Path D:\Misora-Editor\tests\test_stab_w1_06_xuat_mixed_eol_safety.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **`py -3.12 -B tools/generate_symbol_index.py --check`:** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **`unittest.defaultTestLoader.discover('tests').countTestCases()`:** `572`

| File | Bytes | Native EOL Profile | SHA-256 (`HEAD` `82b15a99829f83463ce59aaff0e2afae5e25873d`) |
|---|---:|---|---|
| `__init__.py` | `55` | `CRLF` (`crlf=2, lf=0, bare_cr=0`) | `bf6c3f24e3f3e7c6080f1e51b26db54a0eb615416d145b6c626442fda57e043d` |
| `core/text_encoding.py` | `7,164` | `LF_only` (`crlf=0, lf=214, bare_cr=0`) | `05f5ae747a4412353c7688db3a988c9507cb272c0cbf94e42c139569a7687c13` |
| `core/xuat_index.py` | `19,418` | `LF_only` (`crlf=0, lf=566, bare_cr=0`) | `ae0845114a08ecbd30110f5b9a1fe6d99d7475b35aec693b38a2d0140fcd226f` |
| `core/xunity_sync.py` | `23,780` | `LF_only` (`crlf=0, lf=612, bare_cr=0`) | `6db2fb6e245196af3e81fe1782648b8701deb71593724be75fc3ff1ba2a03132` |
| `core/xuat_cleanup.py` | `41,982` | `LF_only` (`crlf=0, lf=1064, bare_cr=0`) | `c67386319f50a781345b389d01cf32c37296587e5a84ecdc6d7de09c08a6478d` |
| `AGENTS.md` | `5,287` | `LF_only` (`crlf=0, lf=46, bare_cr=0`) | `219c01fa7d1c7cdd73659ba597b1467fff491b483c1681b02e4198fb65e5397e` |
| `PROJECT_STATE.md` | `6,094` | `CRLF` (`crlf=59, lf=0, bare_cr=0`) | `627d87195f51d2df660e65aefdbe5348860a3e13a8fb72b9428403f0829be079` |
| `docs/project/OPEN_ISSUES.md` | `41,772` | `CRLF` (`crlf=227, lf=0, bare_cr=0`) | `e805e8a460ef6e0176f3d69decd95c0bc85afc0ef339f383357c555ca5928b03` |
| `CHANGELOG.md` | `158,902` | `LF_only` (`crlf=0, lf=842, bare_cr=0`) | `f9a1ff17ea782314acf5a22cb0869c8ee7d1081a3cd3ed163c89f780fada2845` |

*(HARD STOP on any baseline mismatch at execution start.)*

### 1.2 Live Symbol & `.split(...)` / `.splitlines()` / `newline=` Audit
All `.split(...)`, `.splitlines()`, and `newline` sites across the 4 target `core/` modules at `HEAD` `82b15a99829f83463ce59aaff0e2afae5e25873d`:
- **`core/text_encoding.py` (`214` lines):**
  - `DecodedText` (`L31-38`): stores `(text, encoding, has_bom, newline, bom_bytes)`.
  - `detect_encoding_and_decode()` (`L66-140`): sets `newline = "\r\n"` whenever `"\r\n" in text`, `"\r"` if `"\r" in text and "\n" not in text`, else `"\n"` (`L127-132`).
  - `encode_with_metadata()` (`L143-166`): `if newline is not None:` splits via `re.split(r"\r\n|\r|\n", text)` and joins with `newline` (`L150-153`). When `newline is None`, encodes `text` verbatim while still prepending `BOM_UTF8`/`BOM_UTF16_LE`/`BOM_UTF16_BE` when `has_bom=True`.
  - `write_atomic_encoded()` (`L176-214`): passes `newline` directly to `encode_with_metadata()` (`L185`).
- **`core/xuat_index.py` (`566` lines):**
  - `build_xuat_index._process_file()` (`L441-442`): `nl = decoded.newline or "\n"; for line_no, raw_line in enumerate(decoded.text.split(nl), start=1):` — merges any `\n`-terminated lines in a `\r\n`-dominant mixed-EOL file into the preceding key's value (`MAP-024`).
- **`core/xunity_sync.py` (`612` lines):**
  - `BatchSyncResult` (`L78-94`): lacks `scan_error_files` (`MAP-033`).
  - `XUnitySyncManager.preview_matches()` (`L234-235`): `newline = decoded.newline or ...; lines = text.split(newline)` — mixed-EOL parity gap with `batch_sync()`/`XuatIndex`.
  - `XUnitySyncManager.find_and_update()` (`L299-300, 335-342`): `lines = text.split(newline)`, `newline.join(new_lines)`, `write_atomic_encoded(..., newline=decoded.newline)` — test-only protected API (`DEC-20`) with mixed-EOL corruption; `MAP-022` backup naming/skip at `L295-296, 325-332` remains out of scope for `STAB-W1-07`.
  - `XUnitySyncManager.batch_sync()` (`L421-425, 573-593`):
    - Stage 1+2 (`L421-422`): silent `except Exception: return` drops unreadable/decode-failing files without recording them in `BatchSyncResult` (`MAP-033`).
    - Stage 1+2 (`L424-425`): `lines = text.split(newline)` merges LF-only neighbor lines into preceding entry (`MAP-033`).
    - Stage 5 (`L573-593`): `lines = snap.decoded_text.split(newline)`, `newline.join(lines)`, and `write_atomic_encoded(..., newline=snap.newline)` flattens mixed EOLs and risks dropping/corrupting neighbor lines (`MAP-033`).
- **`core/xuat_cleanup.py` (`1,064` lines):**
  - `is_xuat_file_meaningfully_empty()` (`L361-380`): `Path` branch (`L371-372`) uses `text.split(nl)` (returning false `True` on `b"# comment\nJP=EN\r\n"` — `MAP-037`), and `str` branch (`L374`) uses `re.split(r"\r\n|\r|\n", str(path_or_text))`.
  - `_write_combined_archive()` (`L760-798`): canonical UTF-8 (no BOM) + `LF` (`newline="\n"`).
  - `_write_per_source_archive()` (`L801-858`): preserves original encoding/BOM/header EOL (`src_nl = dec.newline or "\n"`).
  - `execute_cleanup()` Step 3 & Step 5 (`L934-960, 1004, 1020-1028`):
    - `L934-960`: `decoded.text.split(nl)` + `nl.join(new_lines)` merges LF lines in CRLF-dominant mixed-EOL files (`MAP-034`), causing out-of-range line numbers (`untouched_files`) or neighbor line loss!
    - `L1004`: `encode_with_metadata(..., newline=dec.newline)` flattens mixed EOLs on write.
    - `L1020-1028`: rollback `except Exception: pass` (`L1025-1026`) swallows restore failure and unconditionally executes `report.rolled_back_files.append(src_path)` (`L1027`, `MAP-023`).

### 1.3 Inspected Existing XUAT / Encoding Regression Suites
- `tests/test_p3_s10_xuat_integrity.py` (`4` tests): **`test_probe_2_bug26_find_and_update_atomic_write_preserves_bom_and_crlf` (`L307`) explicitly asserts `write_atomic_encoded` receives `newline == "\r\n"` on uniform-CRLF files (`AtomicTest.txt`)!** Preserved by passing `newline=None` ONLY when `len(unique_eols) > 1` and preserving `decoded.newline` / `unique_eols` single value on uniform files.
- `tests/test_p3_s22_import_xuat.py` (`4` tests): verifies `XuatIndex` unescaping, NGUI/`{playername}` normalization, `ImportFromXUATDialog`, and zero XUAT pruning.
- `tests/test_s8b3_encoding_detection.py` (`10` tests): verifies `detect_encoding_and_decode` and `encode_with_metadata` across UTF-8 BOM, UTF-8, UTF-16 LE/BE, CP932, and strict decode errors.
- `tests/test_v15_s07_xuat_cleanup_archive.py` (`9` tests): verifies `execute_cleanup` BOM/CRLF/LF/CP932/UTF-16 preservation, `keep_blank_line` & `remove_line_break`, SHA-256 `StaleSourceError`, `per_source_file`/`combined` archives, `is_xuat_file_meaningfully_empty`, confirmation-gated `delete_empty_xuat_files`, and `rolled_back_files` / `errors` (`test_probe_4`).
- `tests/test_v15_s11_xuat_archiving_progress.py` (`7` tests): verifies async archiving worker, U-11 actor exclusion, and pure-core `core.xuat_cleanup`/`core.xuat_index` boundary.
- `tests/test_v15_s11b2_xuat_batch_sync.py` (`5` tests): verifies `batch_sync()` single-pass scan, `preview_matches()` parity, C1/C3 conflict handling, Stage 4 freshness abort, Stage 5 atomic write, and `test_guard_1` bidirectional circular-import safety (`core.xunity_sync` <-> `core.xuat_index`).
- `tests/test_v15_s11d_import_ux_productivity.py` (`6` tests): verifies import mousewheel, tri-state selection, synopsis import, and identity guard.

*(Note: Zero `misora.py` call sites are cited in the `STAB-W1-06` blueprint for `MAP-023/024/033/034/037`; `misora.py` was NOT read and is strictly untouched.)*

---

## 2. Version, Allowlist & Scope Lock

- **Target Internal Stabilization Version:** `1.4.15.9` (`__init__.py:__version__`).
- **Commit 1 Allowlist (EXACTLY 10 files — ZERO `misora.py` edits):**
  1. `__init__.py` (`__version__ = "1.4.15.9"`)
  2. `core/text_encoding.py` (`split_lines_preserve_eol()`)
  3. `core/xuat_index.py` (`MAP-024`: `build_xuat_index()` via `split_lines_preserve_eol()`)
  4. `core/xunity_sync.py` (`MAP-033`: `BatchSyncResult.scan_error_files`, `batch_sync()`, `find_and_update()`, `preview_matches()`)
  5. `core/xuat_cleanup.py` (`MAP-023`, `MAP-034`, `MAP-037`: `is_xuat_file_meaningfully_empty()`, `execute_cleanup()`)
  6. `tests/test_stab_w1_06_xuat_mixed_eol_safety.py` (`CREATE ONLY`, pure `CRLF`, `0` Tk roots / `0` GDI handles)
  7. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
  8. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; explicit `base HEAD 82b15a99829f83463ce59aaff0e2afae5e25873d; post-STAB-W1-06`; next planned work -> `STAB-W1-07` `MAP-022`, `MAP-038`, `MAP-063`)
  9. `docs/project/OPEN_ISSUES.md` (close `MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` with symbol-based targets and actual observed test count before Commit 1)
  10. `CHANGELOG.md` (`[1.4.15.9]` — `STAB-W1-06 — Internal Stabilization Patch, NOT a Public Release`)
- **Step 2 (Post-Commit N-4, NO version bump):** `py -3.12 -B tools/generate_symbol_index.py` + `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
- **Strictly Out of Scope:** `MAP-022`, `MAP-038`, `MAP-063` (`STAB-W1-07`), `STAB-W1-08..11`, `misora.py`, `assets/**`, `tools/**`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Fix Design (Grounded in Blueprint & Live `core/*.py`)

### 3.1 `split_lines_preserve_eol()` & Exact Edge Cases (`core/text_encoding.py` — `MAP-024`)
```python
def split_lines_preserve_eol(text: str) -> List[Tuple[str, str]]:
    """Split text strictly on ASCII CRLF/CR/LF while preserving each line's exact EOL.

    Never splits on Unicode line separators (U+2028, U+2029, U+0085, etc.), never
    emits a spurious trailing ("", "") pair when text ends with an EOL, and returns
    [] for an empty string.
    """
    if not text:
        return []
    pairs: List[Tuple[str, str]] = []
    for m in re.finditer(r"([^\r\n]*)(\r\n|\r|\n|$)", text):
        if m.start() == len(text):
            break
        pairs.append((m.group(1), m.group(2)))
    return pairs
```
- **Verified Edge Cases:**
  - `""` -> `[]`
  - `"a"` -> `[("a", "")]`
  - `"a\n"` -> `[("a", "\n")]`, `"a\r\n"` -> `[("a", "\r\n")]`, `"a\r"` -> `[("a", "\r")]` (zero spurious `("", "")` pair).
  - `"\r\n\n\r"` -> `[("", "\r\n"), ("", "\n"), ("", "\r")]`.
  - Mixed `"L1\r\nL2\nL3\rL4"` -> `[("L1", "\r\n"), ("L2", "\n"), ("L3", "\r"), ("L4", "")]`.
  - Unicode separators `U+2028`, `U+2029`, `U+0085`, `\x0b`, `\x0c` stay inside `group(1)` because the negated class `[^\r\n]*` matches strictly against ASCII `\r` and `\n`.
  - Lossless reassembly invariant: `"".join(f"{line}{eol}" for line, eol in pairs) == text`.
- **Write-Side `newline` Selection (Preserves Mixed EOLs + `test_p3_s10` Spy Contract):**
  - Compute `unique_eols = {eol for _, eol in new_pairs if eol}`.
  - When `len(unique_eols) > 1` (mixed EOLs present), pass `newline=None` to `write_atomic_encoded()` / `encode_with_metadata()` so per-line EOLs already in `updated_text` are encoded byte-for-byte alongside BOM (`utf-8`, `utf-8-sig`, `utf-16-le`, `utf-16-be`) and `cp932`.
  - When `len(unique_eols) == 1`, pass the surviving single EOL (`next(iter(unique_eols))`), preserving `test_p3_s10::test_probe_2`'s `newline == "\r\n"` spy assertion on uniform CRLF files AND avoiding re-introducing deleted CRLF endings when only LF lines survive cleanup.

### 3.2 `core/xuat_index.py` (`MAP-024`)
- Import `split_lines_preserve_eol` from `.text_encoding` (zero circular dependency with `core.xunity_sync`).
- In `build_xuat_index._process_file()`, replace `nl = decoded.newline or "\n"; decoded.text.split(nl)` with:
  ```python
  for line_no, (raw_line, _eol) in enumerate(split_lines_preserve_eol(decoded.text), start=1):
  ```
- Guarantees exact `1`-based `line_number` provenance matching `execute_cleanup()` and eliminates merged LF-only lines inside CRLF-dominant dictionaries.

### 3.3 `core/xunity_sync.py` (`MAP-033` — `batch_sync()`, `find_and_update()`, `preview_matches()`)
1. **`BatchSyncResult`:** Add `scan_error_files: List[Tuple[str, str]] = field(default_factory=list)`.
2. **`batch_sync()` Stage 1+2 (`_scan_file`):**
   - Replace silent `except Exception: return` with `except Exception as exc: result.scan_error_files.append((str(tf), str(exc))); return`.
   - Iterate `line_pairs = split_lines_preserve_eol(text)`, increment `result.files_scanned += 1` and `result.total_lines_scanned += len(line_pairs)`, and index `for idx, (line, _eol) in enumerate(line_pairs):`.
3. **`batch_sync()` Stage 5:**
   - Split `snap.decoded_text` via `line_pairs = split_lines_preserve_eol(snap.decoded_text)`.
   - Replace matched line content while preserving its exact `orig_eol`: `_old_line, orig_eol = line_pairs[m.line_index]; line_pairs[m.line_index] = (f"{m.raw_key}={escaped_val}", orig_eol)`.
   - Reassemble `updated_text = "".join(f"{line}{eol}" for line, eol in line_pairs)` and pass `write_nl = None if len(unique_eols) > 1 else (next(iter(unique_eols)) if unique_eols else snap.newline)` to `write_atomic_encoded(...)`.
4. **`find_and_update()` (Protected Test-Only API Parity — `DEC-20`):**
   - Use `line_pairs = split_lines_preserve_eol(text)` + `new_pairs.append((line, orig_eol))` + `write_nl` selection above, leaving `MAP-022` backup naming/unreadable handling untouched for `STAB-W1-07`.
5. **`preview_matches()`:**
   - Iterate `split_lines_preserve_eol(text)` so preview line numbers and key extraction match `batch_sync()` and `XuatIndex` on mixed-EOL files (`test_v15_s11b2::test_probe_3(a)`).

### 3.4 `core/xuat_cleanup.py` (`MAP-023`, `MAP-034`, `MAP-037`)
1. **`MAP-037` (`is_xuat_file_meaningfully_empty()`):**
   - Both `Path` and `str` branches feed `split_lines_preserve_eol(text)`.
   - `b"# comment\nJP=EN\r\n"` yields `[("# comment", "\n"), ("JP=EN", "\r\n")]` -> returns `False` (never false-empty). Truly blank/comment/directive mixed-EOL files still return `True`, and `delete_empty_xuat_files()` remains strictly confirmation-gated with safety backup.
2. **`MAP-034` (`execute_cleanup()` Step 3 & Step 5):**
   - Replace `decoded.text.split(nl)` with `line_pairs = split_lines_preserve_eol(decoded.text)`.
   - Extract `archived_raw_lines = [line_pairs[ln - 1][0] for ln in line_nums]` and preserve `had_trailing_nl = bool(line_pairs and line_pairs[-1][1])`.
   - `keep_blank_line`: replace matched entries with `("", eol)` preserving each line's original `eol`.
   - `remove_line_break`: keep unmatched `(line, eol)` pairs; if `not had_trailing_nl` and the last surviving line was preceded by a deleted line, strip its trailing `eol` (`(new_pairs[-1][0], "")`) to preserve EOF newline absence.
   - Reassemble `updated_text = "".join(f"{line}{eol}" for line, eol in new_pairs) if new_pairs else ""` and compute `target_nl = None if len(unique_eols) > 1 else (next(iter(unique_eols)) if unique_eols else None)` for Step 5 `encode_with_metadata(...)`.
3. **`MAP-023` (`execute_cleanup()` Step 5 Rollback Reporting):**
   - Record the primary failure in `report.errors.append((src_path, str(exc)))` before attempting restore.
   - Move `report.rolled_back_files.append(src_path)` **inside** the `try:` block immediately after `orig_bytes` check/restore succeeds.
   - In `except Exception as rb_exc:`, append ONLY to `report.errors.append((src_path, f"Rollback restore failed: {rb_exc}"))` and NEVER append to `report.rolled_back_files`.

---

## 4. Dedicated Regression Test Suite (`tests/test_stab_w1_06_xuat_mixed_eol_safety.py` — `CREATE ONLY`)

- **Zero-GDI Discipline & Encoding:** Pure `unittest.TestCase` (`TestStabW106XuatMixedEolSafety`), `0` Tk roots, `0` Windows GDI handles, pure `CRLF`.
- **7 Focused Test Methods:**
  1. `test_01_split_lines_preserve_eol_edge_cases`: `""`, `"a"`, `"a\n"`, `"a\r\n"`, `"a\r"`, `"\n"`, `"\r\n\n\r"`, mixed `"L1\r\nL2\nL3\rL4"`, Unicode `U+2028`/`U+2029`/`U+0085`/`\x0b`/`\x0c`, and lossless round-trip invariant.
  2. `test_02_map024_xuat_index_mixed_eol_and_unicode_separators`: `build_xuat_index` on CRLF-dominant (`b"JP1=EN1\r\nJP2=EN2\nJP3=EN3\r\n"`), LF-dominant (`b"LF1=Val1\nLF2=Val2\r\nLF3=Val3\n"`), bare-CR + `U+2028`, and empty `b""` with exact `line_number` provenance.
  3. `test_03_map033_batch_sync_and_find_and_update_crlf_dominant_mixed_eol`: BOM + CRLF-dominant `b"\xef\xbb\xbfJP1=EN1\r\nJP2=EN2\nJP3=EN3\r\n"` updated at `JP2` via `batch_sync()`, `find_and_update()`, and inspected via `preview_matches()`, verifying `JP3=EN3\r\n` and all untouched EOLs/BOM preserved byte-for-byte.
  4. `test_04_map033_lf_dominant_bare_cr_u2028_and_unreadable_scan_error`: LF-dominant `b"JP1=EN1\nJP2=EN2\r\nJP3=EN3\n"` (both `batch_sync()` and `find_and_update()`), bare-CR + `U+2028` with no EOF newline, plus corrupt-encoding and `PermissionError` unreadable files recorded in `result.scan_error_files` without aborting valid siblings.
  5. `test_05_map034_xuat_cleanup_mixed_eol_filtering_preserves_neighbors`: `execute_cleanup()` on BOM + mixed-EOL fixture under both `remove_line_break` and `keep_blank_line`, plus removing the sole `\r\n` line so surviving `\n` line remains `\n`.
  6. `test_06_map037_is_xuat_file_meaningfully_empty_mixed_eol`: exact `MAP-037` repro (`b"# comment\nJP=EN\r\n"` -> `False` on both `Path` and `str` branches), truly empty mixed-EOL (`True`), partial cleanup (`empty_files == []`), and last-entry cleanup (`empty_files` flagged without auto-delete until `delete_empty_xuat_files()`).
  7. `test_07_map023_execute_cleanup_rollback_failure_excluded_from_rolled_back_files`: failed rollback restore excluded from `report.rolled_back_files` with both primary + rollback errors in `report.errors`, contrasted with successful rollback populating `report.rolled_back_files`.

---

## 5. Complete Pre-Validated Unified Diffs & Validation Evidence

### 5.1 Pre-Validation Summary (Isolated `%TEMP%` Git Sandbox — `D:\Misora-Editor` Untouched)
- **`git -C D:\Misora-Editor apply --check <temp_patch>`:** `exit 0`
- **BOM-safe `utf-8-sig` `compile()` (`-W error::SyntaxWarning`) across all 6 Python Commit-1 files:** `COMPILE OK`
- **Isolated sandbox new suite (`py -3.12 -B -m unittest -v tests.test_stab_w1_06_xuat_mixed_eol_safety`):** `Ran 7 tests in 0.108s — OK`
- **Isolated sandbox 7 existing XUAT/encoding suites (`test_p3_s10_xuat_integrity`, `test_p3_s22_import_xuat`, `test_s8b3_encoding_detection`, `test_v15_s07_xuat_cleanup_archive`, `test_v15_s11_xuat_archiving_progress`, `test_v15_s11b2_xuat_batch_sync`, `test_v15_s11d_import_ux_productivity`):** `Ran 45 tests in 85.595s — OK` (combined 8-suite gate: `52/52 OK`)
- **`git diff --numstat`:**
```text
1	1	AGENTS.md
16	0	CHANGELOG.md
9	9	PROJECT_STATE.md
1	1	__init__.py
18	1	core/text_encoding.py
30	28	core/xuat_cleanup.py
2	3	core/xuat_index.py
25	24	core/xunity_sync.py
5	5	docs/project/OPEN_ISSUES.md
427	0	tests/test_stab_w1_06_xuat_mixed_eol_safety.py
```

### 5.2 Projected Post-Patch File Metrics & EOL Parity (Before Placeholder Resolution)

| File | Projected Bytes | Cap | Native EOL Profile |
|---|---:|---:|---|
| `__init__.py` | `55` | — | `CRLF` (`crlf=2, lf=0, bare_cr=0`) |
| `core/text_encoding.py` | `7,786` | — | `LF_only` (`crlf=0, lf=231, bare_cr=0`) |
| `core/xuat_index.py` | `19,431` | — | `LF_only` (`crlf=0, lf=565, bare_cr=0`) |
| `core/xunity_sync.py` | `24,272` | — | `LF_only` (`crlf=0, lf=613, bare_cr=0`) |
| `core/xuat_cleanup.py` | `42,288` | — | `LF_only` (`crlf=0, lf=1066, bare_cr=0`) |
| `tests/test_stab_w1_06_xuat_mixed_eol_safety.py` | `20,045` | — | `CRLF` (`crlf=427, lf=0, bare_cr=0`) |
| `AGENTS.md` | `5,299` | `<= 6,144` | `LF_only` (`crlf=0, lf=46, bare_cr=0`) |
| `PROJECT_STATE.md` | `6,139` | `<= 15,360` | `CRLF` (`crlf=59, lf=0, bare_cr=0`) |
| `docs/project/OPEN_ISSUES.md` | `43,058` | — | `CRLF` (`crlf=227, lf=0, bare_cr=0`) |
| `CHANGELOG.md` | `161,899` | — | `LF_only` (`crlf=0, lf=858, bare_cr=0`) |

*(Re-verify final byte sizes and EOLs after Section 6 placeholder resolution prior to Commit 1.)*

### 5.3 Unified Diffs (All 10 Commit-1 Files)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index 2ed63db..96940b8 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.8` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.9` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, `1.4.15.9`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 9fc928f..cfcc26c 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,22 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.9] — <TBD_YYYY_MM_DD> (STAB-W1-06 — Internal Stabilization Patch, NOT a Public Release)
+- **Mixed-EOL ASCII Line Splitter (`MAP-024` — `core/text_encoding.py`, `core/xuat_index.py`):**
+  - Added `split_lines_preserve_eol(text: str) -> List[Tuple[str, str]]` splitting strictly on ASCII `\r\n`/`\r`/`\n` without splitting Unicode separators (`U+2028`/`U+2029`/`U+0085`), without emitting a spurious trailing `("", "")` pair on strings ending with an EOL, and returning `[]` for `""`.
+  - Updated `build_xuat_index()` to iterate `split_lines_preserve_eol(decoded.text)`, eliminating merged LF-only lines inside CRLF-dominant mixed-EOL XUAT dictionaries.
+- **Batch Sync, Legacy Sync & Unreadable-File Reporting (`MAP-033` — `core/xunity_sync.py`):**
+  - Added `scan_error_files: List[Tuple[str, str]]` to `BatchSyncResult` and recorded unreadable/decode-failing files in `batch_sync()` instead of silently dropping them.
+  - Updated `batch_sync()`, `find_and_update()`, and `preview_matches()` to parse via `split_lines_preserve_eol()` and reassemble per-line `(line, orig_eol)` pairs, passing `newline=None` to `write_atomic_encoded()` on mixed-EOL files (preserving untouched EOLs, BOM, and uniform-EOL spy compatibility).
+- **XUAT Cleanup Mixed-EOL Filtering, False-Empty Fix & Rollback Reporting (`MAP-023`, `MAP-034`, `MAP-037` — `core/xuat_cleanup.py`):**
+  - Updated both `Path` and `str` branches of `is_xuat_file_meaningfully_empty()` to use `split_lines_preserve_eol()`, preventing false-empty flagging on mixed-EOL files (`# comment\nJP=EN\r\n` -> `False`) while keeping `delete_empty_xuat_files()` confirmation-gated.
+  - Updated `execute_cleanup()` to split and reassemble per-line `(line, eol)` pairs across both `remove_line_break` and `keep_blank_line` policies and pass `newline=None` to `encode_with_metadata()` when mixed EOLs remain.
+  - Fixed `execute_cleanup()` rollback reporting (`MAP-023`): moved `report.rolled_back_files.append(src_path)` inside `try:` after rollback restore succeeds and recorded restore failures only in `report.errors`.
+- **Regression Tests & Governance (`tests/test_stab_w1_06_xuat_mixed_eol_safety.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_06_xuat_mixed_eol_safety.py` (`<TBD_NEW_TESTS>` zero-GDI tests covering `split_lines_preserve_eol` edge cases, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037`, and `MAP-023`).
+  - Updated `__init__.__version__` (`1.4.15.9`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-07` `MAP-022`/`MAP-038`/`MAP-063`), and `docs/project/OPEN_ISSUES.md` (`MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` resolved).
+- **Verification:** `countTestCases() == <TBD_TOTAL_DISCOVERED>`; targeted 8-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` in `<TBD_NEW_SECS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>` in `<TBD_REG_SECS>`); monolithic `unittest discover -s tests` `<TBD_MONOLITHIC_SUMMARY>`.
+
 ## [1.4.15.8] — 2026-12-01 (STAB-W1-05 — Internal Stabilization Patch, NOT a Public Release)
 - **AST Voice-Cue Span Ownership (`MAP-036` — `core/story_ast.py`):**
   - Added backward-compatible `voice_record: Optional[Record] = None` field to `Box` and tracked `cur_voice_rec` alongside `cur_voice` inside `StoryDocument._rebuild_boxes()` under the exact existing `DEFAULT_BREAKER_IDS` and `voice`/`cmd_id==12 vo_*` attachment rules.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index a167e39..3f6af2a 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-01 `STAB-W1-05` (`MAP-036`) on `v1.4.15.8` (base HEAD `43ad8ff96c640d799f9f7baba3da127351800c84`; post-STAB-W1-05)<br>
+**Last reconciled:** <TBD_YYYY_MM_DD> `STAB-W1-06` (`MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037`) on `v1.4.15.9` (base HEAD `82b15a99829f83463ce59aaff0e2afae5e25873d`; post-STAB-W1-06)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.8` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.9` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-05 on `v1.4.15.8`)
+## 2. Verification baseline (STAB-W1-06 on `v1.4.15.9`)
 
-`572` discovered test methods (`countTestCases() == 572`, `+7` in `test_stab_w1_05_ast_voice_span`, `0` GDI handles): targeted 6-suite gate `55/55 OK` (`7/7` in `0.003s` + `48/48` in `14.398s`, `skipped=2`); monolithic `unittest discover -s tests` cleared `570` tests (`530 PASS + 35 SKIP + 3 FAIL + 2 ERROR`, `0` `Tcl_AsyncDelete`, `0` `0x80000003` aborts, `0` new regressions) before hitting Windows GDI `Fail to create pixmap with Tk_GetPixmap` on trailing `test_v15_s11e_polish_splash_menu_tooltips` (which passed `9/9 OK` in `35.001s` standalone). `MAP-036` resolved in `core/story_ast.py`.
+`<TBD_TOTAL_DISCOVERED>` discovered test methods (`countTestCases() == <TBD_TOTAL_DISCOVERED>`, `+<TBD_NEW_TESTS>` in `test_stab_w1_06_xuat_mixed_eol_safety`, `0` GDI handles): targeted 8-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` in `<TBD_NEW_SECS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>` in `<TBD_REG_SECS>`); monolithic `unittest discover -s tests` `<TBD_MONOLITHIC_SUMMARY>`. `MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` resolved across `core/text_encoding.py`, `core/xuat_index.py`, `core/xunity_sync.py`, and `core/xuat_cleanup.py`.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 572 |
-| Targeted 6-suite gate | `55/55 OK` (`7/7` + `48/48`, `skipped=2`) |
-| Monolithic `discover` | `570` cleared (`Fail to create pixmap with Tk_GetPixmap` GDI ceiling on trailing `test_v15_s11e`, `9/9 OK` standalone) |
+| Total discovered (`countTestCases()`) | <TBD_TOTAL_DISCOVERED> |
+| Targeted 8-suite gate | `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>`) |
+| Monolithic `discover` | <TBD_MONOLITHIC_TABLE> |
 
-**572 is the total discovered count, not 572 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**<TBD_TOTAL_DISCOVERED> is the total discovered count, not <TBD_TOTAL_DISCOVERED> passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-06` (`MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-07` (`MAP-022`, `MAP-038`, `MAP-063` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index 1b51769..766e333 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.8"
+__version__ = "1.4.15.9"
diff --git a/core/text_encoding.py b/core/text_encoding.py
index b3080a4..f8739e1 100644
--- a/core/text_encoding.py
+++ b/core/text_encoding.py
@@ -21,7 +21,7 @@ import re
 import time
 from dataclasses import dataclass
 from pathlib import Path
-from typing import Optional, Union
+from typing import List, Optional, Tuple, Union
 
 BOM_UTF8: bytes = b"\xef\xbb\xbf"
 BOM_UTF16_LE: bytes = b"\xff\xfe"
@@ -38,6 +38,23 @@ class DecodedText:
     bom_bytes: bytes
 
 
+def split_lines_preserve_eol(text: str) -> List[Tuple[str, str]]:
+    """Split text strictly on ASCII CRLF/CR/LF while preserving each line's exact EOL.
+
+    Never splits on Unicode line separators (U+2028, U+2029, U+0085, etc.), never
+    emits a spurious trailing ("", "") pair when text ends with an EOL, and returns
+    [] for an empty string.
+    """
+    if not text:
+        return []
+    pairs: List[Tuple[str, str]] = []
+    for m in re.finditer(r"([^\r\n]*)(\r\n|\r|\n|$)", text):
+        if m.start() == len(text):
+            break
+        pairs.append((m.group(1), m.group(2)))
+    return pairs
+
+
 def _is_plausible_cp932(text: str) -> bool:
     """Verify that decoded CP932 text genuinely represents Japanese text.
 
diff --git a/core/xuat_cleanup.py b/core/xuat_cleanup.py
index efa7a4c..670d9ac 100644
--- a/core/xuat_cleanup.py
+++ b/core/xuat_cleanup.py
@@ -34,6 +34,7 @@ from .text_encoding import (
     DecodedText,
     detect_encoding_and_decode,
     encode_with_metadata,
+    split_lines_preserve_eol,
 )
 from .xuat_index import (
     XuatEntry,
@@ -368,12 +369,10 @@ def is_xuat_file_meaningfully_empty(path_or_text: Union[str, Path]) -> bool:
         raw_bytes = _to_long_path(path_or_text).read_bytes()
         decoded = detect_encoding_and_decode(raw_bytes)
         text = decoded.text
-        nl = decoded.newline or "\n"
-        lines = text.split(nl)
     else:
-        lines = re.split(r"\r\n|\r|\n", str(path_or_text))
+        text = str(path_or_text)
 
-    for line in lines:
+    for line, _eol in split_lines_preserve_eol(text):
         pair = split_xuat_line(line)
         if pair and pair[0].strip():
             return False
@@ -926,40 +925,43 @@ def execute_cleanup(
     verify_source_fingerprints(target_files, source_fingerprints)
 
     # Step 3: Strictly read & prepare edits + extract exact raw physical lines (Guardrails 3 & 4)
-    prepared: List[Tuple[Path, str, bytes, DecodedText, List[str], str, int]] = []
+    prepared: List[Tuple[Path, str, bytes, DecodedText, List[str], str, Optional[str], int]] = []
     for k in ordered_keys:
         src_path, file_cands = grouped[k]
         raw_bytes = _to_long_path(src_path).read_bytes()
         decoded = detect_encoding_and_decode(raw_bytes)
-        nl = decoded.newline or "\n"
-        had_trailing_nl = bool(decoded.text) and decoded.text.endswith(nl)
-        raw_split = decoded.text.split(nl)
-        content_lines = raw_split[:-1] if had_trailing_nl else raw_split
-        if decoded.text == "":
-            content_lines = []
+        line_pairs = split_lines_preserve_eol(decoded.text)
 
         line_nums = sorted(
-            {int(c.line_number) for c in file_cands if 1 <= int(c.line_number) <= len(content_lines)}
+            {int(c.line_number) for c in file_cands if 1 <= int(c.line_number) <= len(line_pairs)}
         )
         if not line_nums:
             report.untouched_files.append(src_path)
             continue
 
-        archived_raw_lines = [content_lines[ln - 1] for ln in line_nums]
+        archived_raw_lines = [line_pairs[ln - 1][0] for ln in line_nums]
         remove_set = set(line_nums)
+        had_trailing_nl = bool(line_pairs and line_pairs[-1][1])
 
         if linebreak_policy == "keep_blank_line":
-            new_lines = list(content_lines)
-            for ln in sorted(remove_set, reverse=True):
-                new_lines[ln - 1] = ""
+            new_pairs = [
+                ("", eol) if idx in remove_set else (line, eol)
+                for idx, (line, eol) in enumerate(line_pairs, start=1)
+            ]
         else:
-            new_lines = [
-                line for idx, line in enumerate(content_lines, start=1) if idx not in remove_set
+            new_pairs = [
+                (line, eol)
+                for idx, (line, eol) in enumerate(line_pairs, start=1)
+                if idx not in remove_set
             ]
+            if new_pairs and not had_trailing_nl and new_pairs[-1][1] != "":
+                new_pairs[-1] = (new_pairs[-1][0], "")
 
-        updated_text = (nl.join(new_lines) + (nl if had_trailing_nl else "")) if new_lines else ""
+        updated_text = "".join(f"{line}{eol}" for line, eol in new_pairs) if new_pairs else ""
+        unique_eols = {eol for _, eol in new_pairs if eol}
+        target_nl: Optional[str] = None if len(unique_eols) > 1 else (next(iter(unique_eols)) if unique_eols else None)
         rel_lbl = file_cands[0].rel_path or src_path.name
-        prepared.append((src_path, rel_lbl, raw_bytes, decoded, archived_raw_lines, updated_text, len(line_nums)))
+        prepared.append((src_path, rel_lbl, raw_bytes, decoded, archived_raw_lines, updated_text, target_nl, len(line_nums)))
 
     if not prepared:
         return report
@@ -968,14 +970,14 @@ def execute_cleanup(
     if not allow_unarchived_deletion:
         if archive_strategy == "combined":
             comb_target = arch_dir_path / f"xuat_removed_archive{_normalize_ext(archive_ext)}"
-            sections = [(sp, rel_lbl, dec, raw_lines) for sp, rel_lbl, _, dec, raw_lines, _, _ in prepared]
+            sections = [(sp, rel_lbl, dec, raw_lines) for sp, rel_lbl, _, dec, raw_lines, _, _, _ in prepared]
             _write_combined_archive(comb_target, sections, op_id, ts_str, story_name, reason)
             report.archived_files.append(comb_target)
         else:
             per_map = _resolve_per_file_archive_targets(
                 arch_dir_path, _normalize_ext(archive_ext), [p[0] for p in prepared]
             )
-            for sp, rel_lbl, _, dec, raw_lines, _, _ in prepared:
+            for sp, rel_lbl, _, dec, raw_lines, _, _, _ in prepared:
                 tgt = per_map[sp]
                 _write_per_source_archive(tgt, rel_lbl, dec, raw_lines, op_id, ts_str, story_name, reason)
                 report.archived_files.append(tgt)
@@ -988,7 +990,7 @@ def execute_cleanup(
         else arch_dir_path.parent / "xuat_safety_backups"
     )
 
-    for idx, (src_path, _rel_lbl, orig_bytes, dec, _raw_lines, updated_text, removed_n) in enumerate(prepared):
+    for idx, (src_path, _rel_lbl, orig_bytes, dec, _raw_lines, updated_text, target_nl, removed_n) in enumerate(prepared):
         bak_path: Optional[Path] = None
         try:
             if safety_backup_enabled:
@@ -1001,7 +1003,7 @@ def execute_cleanup(
                 updated_text,
                 encoding=dec.encoding,
                 has_bom=dec.has_bom,
-                newline=dec.newline,
+                newline=target_nl,
             )
 
             def _verify_source_tmp(raw_tmp: bytes) -> None:
@@ -1018,14 +1020,14 @@ def execute_cleanup(
             report.removed_count += removed_n
         except Exception as exc:
             # Ensure src_path is preserved intact with orig_bytes
+            report.errors.append((src_path, str(exc)))
             try:
                 lp_src = _to_long_path(src_path)
                 if not lp_src.exists() or lp_src.read_bytes() != orig_bytes:
                     _atomic_write_verified_bytes(src_path, orig_bytes)
-            except Exception:
-                pass
-            report.rolled_back_files.append(src_path)
-            report.errors.append((src_path, str(exc)))
+                report.rolled_back_files.append(src_path)
+            except Exception as rb_exc:
+                report.errors.append((src_path, f"Rollback restore failed: {rb_exc}"))
             for rem_item in prepared[idx + 1 :]:
                 report.untouched_files.append(rem_item[0])
             break
diff --git a/core/xuat_index.py b/core/xuat_index.py
index 738e468..9436e81 100644
--- a/core/xuat_index.py
+++ b/core/xuat_index.py
@@ -26,7 +26,7 @@ from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Set,
 
 from .ngui_tags import strip_tags
 from .story_ast import ALL_WS_RE, DASH_MAP, PLAYER_PLACEHOLDER_RE
-from .text_encoding import detect_encoding_and_decode
+from .text_encoding import detect_encoding_and_decode, split_lines_preserve_eol
 from .xunity_sync import split_xuat_line
 
 _EXCLUDED_FILE_TAILS: Tuple[str, ...] = (
@@ -438,8 +438,7 @@ def build_xuat_index(
 
         idx.files_indexed.append(clean_tf)
         idx.file_fingerprints[clean_tf] = sha256_hex
-        nl = decoded.newline or "\n"
-        for line_no, raw_line in enumerate(decoded.text.split(nl), start=1):
+        for line_no, (raw_line, _eol) in enumerate(split_lines_preserve_eol(decoded.text), start=1):
             pair = split_xuat_line(raw_line)
             if not pair:
                 continue
diff --git a/core/xunity_sync.py b/core/xunity_sync.py
index 7e0b637..b5f89f0 100644
--- a/core/xunity_sync.py
+++ b/core/xunity_sync.py
@@ -17,7 +17,7 @@ from pathlib import Path
 from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple, Union
 
 from .story_ast import norm_search
-from .text_encoding import detect_encoding_and_decode, encode_with_metadata, write_atomic_encoded
+from .text_encoding import detect_encoding_and_decode, encode_with_metadata, split_lines_preserve_eol, write_atomic_encoded
 
 
 @dataclass
@@ -88,6 +88,7 @@ class BatchSyncResult:
     c1_declined_keys: List[str] = field(default_factory=list)
     freshness_aborted_files: List[str] = field(default_factory=list)
     io_failed_files: List[str] = field(default_factory=list)
+    scan_error_files: List[Tuple[str, str]] = field(default_factory=list)
     total_lines_scanned: int = 0
     files_scanned: int = 0
     elapsed_seconds: float = 0.0
@@ -231,10 +232,7 @@ class XUnitySyncManager:
                 except Exception:
                     continue
 
-                newline = decoded.newline or ("\r\n" if "\r\n" in text else "\n")
-                lines = text.split(newline)
-
-                for idx, line in enumerate(lines, 1):
+                for idx, (line, _eol) in enumerate(split_lines_preserve_eol(text), 1):
                     pair = split_xuat_line(line)
                     if not pair:
                         continue
@@ -295,13 +293,12 @@ class XUnitySyncManager:
                 except Exception:
                     continue
 
-                # Preserve native line endings
-                newline = decoded.newline or ("\r\n" if "\r\n" in text else "\n")
-                lines = text.split(newline)
+                # Preserve per-line native line endings (including mixed CRLF/LF/CR)
+                line_pairs = split_lines_preserve_eol(text)
                 file_modified = False
-                new_lines = []
+                new_pairs: List[Tuple[str, str]] = []
 
-                for idx, line in enumerate(lines, 1):
+                for idx, (line, orig_eol) in enumerate(line_pairs, 1):
                     pair = split_xuat_line(line)
                     if pair:
                         k_part, v_part = pair
@@ -318,7 +315,7 @@ class XUnitySyncManager:
                             line = f"{k_part}={escaped_new_val}"
                             file_modified = True
                             matches.append(m)
-                    new_lines.append(line)
+                    new_pairs.append((line, orig_eol))
 
                 if file_modified:
                     if backup:
@@ -331,14 +328,16 @@ class XUnitySyncManager:
                             bak_path = tf.with_suffix(f".bak_{ts}")
                         shutil.copy2(tf, bak_path)
 
-                    # Reassemble with preserved BOM, encoding, and native line endings via atomic write (BUG-26)
-                    updated_text = newline.join(new_lines)
+                    # Reassemble with preserved BOM, encoding, and per-line endings via atomic write (BUG-26)
+                    updated_text = "".join(f"{line}{eol}" for line, eol in new_pairs)
+                    unique_eols = {eol for _, eol in new_pairs if eol}
+                    write_nl = None if len(unique_eols) > 1 else (next(iter(unique_eols)) if unique_eols else decoded.newline)
                     write_atomic_encoded(
                         tf,
                         updated_text,
                         encoding=decoded.encoding,
                         has_bom=decoded.has_bom,
-                        newline=decoded.newline,
+                        newline=write_nl,
                     )
 
         return matches
@@ -418,16 +417,16 @@ class XUnitySyncManager:
                 raw_bytes = tf.read_bytes()
                 decoded = detect_encoding_and_decode(raw_bytes)
                 text = decoded.text
-            except Exception:
+            except Exception as exc:
+                result.scan_error_files.append((str(tf), str(exc)))
                 return
 
-            newline = decoded.newline or ("\r\n" if "\r\n" in text else "\n")
-            lines = text.split(newline)
+            line_pairs = split_lines_preserve_eol(text)
             result.files_scanned += 1
-            result.total_lines_scanned += len(lines)
+            result.total_lines_scanned += len(line_pairs)
 
             file_had_match = False
-            for idx, line in enumerate(lines):
+            for idx, (line, _eol) in enumerate(line_pairs):
                 pair = split_xuat_line(line)
                 if not pair:
                     continue
@@ -570,15 +569,17 @@ class XUnitySyncManager:
         for tf_norm, file_matches in matches_by_file.items():
             tf_path = canonical_paths[tf_norm]
             snap = matched_snapshots[tf_norm]
-            newline = snap.newline or ("\r\n" if "\r\n" in snap.decoded_text else "\n")
-            lines = snap.decoded_text.split(newline)
+            line_pairs = split_lines_preserve_eol(snap.decoded_text)
 
             for m in file_matches:
                 # All targets in target_map[m.norm_key] agree on escaped new_english (Pass 3a C3 checked)
                 escaped_val = escape_xuat_value(target_map[m.norm_key][0].new_english)
-                lines[m.line_index] = f"{m.raw_key}={escaped_val}"
+                _old_line, orig_eol = line_pairs[m.line_index]
+                line_pairs[m.line_index] = (f"{m.raw_key}={escaped_val}", orig_eol)
 
-            updated_text = newline.join(lines)
+            updated_text = "".join(f"{line}{eol}" for line, eol in line_pairs)
+            unique_eols = {eol for _, eol in line_pairs if eol}
+            write_nl = None if len(unique_eols) > 1 else (next(iter(unique_eols)) if unique_eols else snap.newline)
             try:
                 if backup:
                     target_backup_dir = Path(backup_dir) if backup_dir is not None else tf_path.parent
@@ -589,7 +590,7 @@ class XUnitySyncManager:
                     updated_text,
                     encoding=snap.encoding,
                     has_bom=snap.has_bom,
-                    newline=snap.newline,
+                    newline=write_nl,
                 )
                 result.synced_files.add(tf_path.name)
                 written_files.add(tf_norm)
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 1ff6196..0e04954 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -165,8 +165,8 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-020** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:204-205, 300-303` | Source bundle fingerprint is captured at save start, not file open; external edits while open are overwritten on save (`DEC-18` Option B1). |
 | **MAP-021** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:161-172` | `_get_raw_bytes` `b""` fallback can make non-target SHA-256 verification vacuous. |
 | **MAP-022** | P4 (test-only) | `SOURCE-OBSERVED` | `core/xunity_sync.py:262-331, 406-422` | Confirmed test-only API (`P4` parity, protected per `DEC-20`). Legacy `find_and_update` skips unreadable XUAT files silently (`except: continue`), drops `.txt` on backup, and can collide within 1 second. |
-| **MAP-023** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:1020-1027` | `execute_cleanup` rollback restore swallows failure (`except pass` `1025`) while still reporting `rolled_back`. |
-| **MAP-024** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/text_encoding.py:127-132`, `core/xuat_index.py:441-443` | `detect_encoding_and_decode` (`127-132`) selects `"\r\n"` whenever any CRLF exists; downstream `split(newline)` in `xuat_index` / `xunity_sync` merges LF-only lines in mixed-EOL files. |
+| **MAP-023** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `<TBD_YYYY_MM_DD>`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Moved `report.rolled_back_files.append(src_path)` inside `try:` after rollback restore succeeds; failed restores append only to `report.errors`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`, 0 GDI handles). |
+| **MAP-024** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `<TBD_YYYY_MM_DD>`) | `core/text_encoding.py:split_lines_preserve_eol`, `core/xuat_index.py:build_xuat_index` | **RESOLVED:** Added strict ASCII CRLF/CR/LF `split_lines_preserve_eol()` helper (no U+2028/U+2029 split, zero spurious trailing pair) and replaced `decoded.text.split(nl)` in `build_xuat_index()`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
 | **MAP-025** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:679-710`, `misora.py:9783-9786, 11105, 11437, 11662` | `F-GPT-07` provenance gap: `clone_boxes` (`core/story_ast.py:942-963`) is test-only (zero production callers, protected per `DEC-20`); live provenance path is `insert_box` / `_records_from_snapshot` (`core/story_ast.py:679-710`) + `misora.py` callers where inserted boxes get fresh UIDs with current text registered as JP key. |
 | **MAP-026** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10250-10260, 15804-15831` | `_remap_locks_and_jp_keys` / `BoxStructuralDelta` undo/redo edge cases on lock and JP-key remapping. |
 | **MAP-027** | P4 (test-only) | `SOURCE-OBSERVED` | `core/text_encoding.py:190-191` | **Test-only:** `write_atomic_encoded` branches on a test-mock attribute in production code (`Qwen4Max SCAN-010`). |
@@ -175,11 +175,11 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-030** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13787-13853` | `_build_xuat_batch_targets` / `_sync_modified_boxes_to_xuat` skips newly inserted/cloned boxes without original JP key silently. |
 | **MAP-031** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:11433-11560` | Paste-Replace / structural paste UID/JP-key edge cases. |
 | **MAP-032** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15665-15684` | `_apply_delta` / undo journal error-handling edge cases. |
-| **MAP-033** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:419-430, 581-593` | `batch_sync` mixed-EOL `split(newline)` + unreadable-file skip handling. |
-| **MAP-034** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:926-929` | `xuat_cleanup` mixed-EOL `split(nl)` during cleanup line filtering. |
+| **MAP-033** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `<TBD_YYYY_MM_DD>`) | `core/xunity_sync.py:BatchSyncResult.scan_error_files, XUnitySyncManager.batch_sync, XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches` | **RESOLVED:** Updated `batch_sync`, `find_and_update`, and `preview_matches` to use `split_lines_preserve_eol()` and per-line EOL preservation (`write_atomic_encoded(..., newline=None)` on mixed-EOL files); added `BatchSyncResult.scan_error_files` to record unreadable/decode-failing files. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
+| **MAP-034** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `<TBD_YYYY_MM_DD>`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Replaced `decoded.text.split(nl)` in `execute_cleanup()` with `split_lines_preserve_eol()` and per-line EOL reassembly/encoding (`newline=None` on mixed-EOL files) for both `remove_line_break` and `keep_blank_line`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
 | **MAP-035** | P4 | `SOURCE-OBSERVED` | `core/story_ast.py:317` | `Box.__deepcopy__` raises `TypeError` by design (`BoxSnapshot` used, preserved per `AGENTS.md §3`); close via 1 isolation guard test. |
 | **MAP-036** | P2-low | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-05` `2026-12-01`) | `core/story_ast.py:Box.voice_record, _rebuild_boxes, _get_box_owned_record_indices, _get_box_record_span, set_box_kind, insert_box, replace_box, delete_boxes, move_box` | **RESOLVED:** Added `Box.voice_record` projection in `_rebuild_boxes()`, non-contiguous `_get_box_owned_record_indices()`, and active `voice_record` lookup in `_get_box_record_span()` (eliminating the single-step `break` bug); aligned all 5 callers (`delete_boxes`, `replace_box`, `move_box`, `insert_box`, `set_box_kind`) so intervening staging commands (`face`, `bgm`, `se`) are never deleted, overwritten, or moved. Verified by `test_stab_w1_05_ast_voice_span` (`7/7 PASS`, 0 GDI handles). |
-| **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:360-380, 1033-1044, 1049+` | **Confirmation-gated false-empty (NOT auto-delete):** `is_xuat_file_meaningfully_empty(Path)` splits on `decoded.newline` (`372`), returning false `True` on mixed CRLF/LF files (`# comment\nJP=EN\r\n`); `execute_cleanup` (`1033-1044`) flags `EmptyFileInfo` for `delete_empty_xuat_files` (`1049+`, confirmation-gated). |
+| **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `<TBD_YYYY_MM_DD>`) | `core/xuat_cleanup.py:is_xuat_file_meaningfully_empty, execute_cleanup, delete_empty_xuat_files` | **RESOLVED:** Replaced `text.split(nl)` / `re.split` in both `Path` and `str` branches of `is_xuat_file_meaningfully_empty()` with `split_lines_preserve_eol()`, preventing false-empty detection on mixed-EOL files (`# comment\nJP=EN\r\n` -> `False`) while keeping `delete_empty_xuat_files()` confirmation-gated. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
 | **MAP-038** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_index.py` | XUAT index build error-swallowing / duplicate-key / BOM edge cases. |
 | **MAP-039** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:16260-16367` | `close_file` / `close_all_files` edge cases when active file is removed from disk before close/switch. |
 | **MAP-060** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13855-13874` (`13866`/`13868`) | **`_clearable_xuat_sets` ineligible/orphan clearing (`DEC-19` Option C1):** Lines `13866` and `13868` fold `ineligible_uids` / `ineligible_indices` into `clearable_uids` / `clearable_indices` without user feedback. Note (`CHANGELOG.md` L79, `### S11b2 (v1.4.12)`): `"Updated on_save() and _save_document_entry() to clear ONLY (succeeded | unmatched) | ineligible/orphan targets across _modified_boxes, _modified_box_uids, and entry[\"modified_box_uids\"] (fixing the premature entry[\"modified_box_uids\"] = set() clear before XUAT sync in _save_document_entry(), and fixing index-vs-UID mapping without swapped tuple unpacking)."` |
diff --git a/tests/test_stab_w1_06_xuat_mixed_eol_safety.py b/tests/test_stab_w1_06_xuat_mixed_eol_safety.py
new file mode 100644
index 0000000..936b41c
--- /dev/null
+++ b/tests/test_stab_w1_06_xuat_mixed_eol_safety.py
@@ -0,0 +1,427 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+STAB-W1-06 Regression Suite — Mixed-EOL Line Splitting, Unreadable-File Safety & XUAT Cleanup/Sync.
+
+Pure-core zero-GDI tests (0 Tk roots, 0 Windows GDI handles) covering:
+  - split_lines_preserve_eol() edge cases (empty, trailing EOL, bare CR, mixed, U+2028/U+2029)
+  - MAP-024: core/xuat_index.py mixed-EOL indexing & Unicode line-separator safety
+  - MAP-033: core/xunity_sync.py batch_sync() & find_and_update() mixed-EOL + scan_error_files
+  - MAP-034: core/xuat_cleanup.py execute_cleanup() mixed-EOL filtering & neighbor EOL preservation
+  - MAP-037: core/xuat_cleanup.py is_xuat_file_meaningfully_empty() (Path & str) mixed-EOL safety
+  - MAP-023: core/xuat_cleanup.py execute_cleanup() rollback restore failure excluded from rolled_back_files
+"""
+from __future__ import annotations
+
+import sys
+import tempfile
+import unittest
+from pathlib import Path
+from unittest.mock import patch
+
+MISORA_DIR = Path(__file__).resolve().parent.parent
+if str(MISORA_DIR) not in sys.path:
+    sys.path.insert(0, str(MISORA_DIR))
+
+from core.story_ast import Record, StoryDocument, norm_search  # noqa: E402
+from core.text_encoding import (  # noqa: E402
+    BOM_UTF8,
+    split_lines_preserve_eol,
+)
+import core.xuat_cleanup as xuat_cleanup_mod  # noqa: E402
+from core.xuat_cleanup import (  # noqa: E402
+    AppliedXuatRecord,
+    classify_cleanup_candidates,
+    delete_empty_xuat_files,
+    execute_cleanup,
+    is_xuat_file_meaningfully_empty,
+)
+from core.xuat_index import build_xuat_index  # noqa: E402
+from core.xunity_sync import BatchSyncTarget, XUnitySyncManager  # noqa: E402
+
+
+class TestStabW106XuatMixedEolSafety(unittest.TestCase):
+    """Zero-GDI tests for MAP-023, MAP-024, MAP-033, MAP-034, MAP-037."""
+
+    def setUp(self) -> None:
+        self._tmp = tempfile.TemporaryDirectory()
+        self.tmp_dir = Path(self._tmp.name)
+
+    def tearDown(self) -> None:
+        self._tmp.cleanup()
+
+    def _make_en_text_dir(self, name: str = "proj") -> tuple[Path, Path]:
+        proj = self.tmp_dir / name
+        en_text = proj / "BepInEx" / "Translation" / "en" / "Text"
+        en_text.mkdir(parents=True, exist_ok=True)
+        return proj, en_text
+
+    def test_01_split_lines_preserve_eol_edge_cases(self) -> None:
+        """split_lines_preserve_eol handles empty, trailing EOL, bare CR, mixed EOLs, and U+2028/U+2029."""
+        self.assertEqual(split_lines_preserve_eol(""), [])
+        self.assertEqual(split_lines_preserve_eol("a"), [("a", "")])
+        self.assertEqual(split_lines_preserve_eol("a\n"), [("a", "\n")])
+        self.assertEqual(split_lines_preserve_eol("a\r\n"), [("a", "\r\n")])
+        self.assertEqual(split_lines_preserve_eol("a\r"), [("a", "\r")])
+        self.assertEqual(split_lines_preserve_eol("\n"), [("", "\n")])
+        self.assertEqual(split_lines_preserve_eol("\r\n\n\r"), [("", "\r\n"), ("", "\n"), ("", "\r")])
+
+        mixed = "L1\r\nL2\nL3\rL4"
+        self.assertEqual(
+            split_lines_preserve_eol(mixed),
+            [("L1", "\r\n"), ("L2", "\n"), ("L3", "\r"), ("L4", "")],
+        )
+
+        # Unicode line/paragraph separators and NEL/VT/FF must NOT split lines
+        unicode_line = "JP1=EN1\u2028still_1\u2029still_2\x85still_3\x0bstill_4\x0cstill_5\r\n"
+        self.assertEqual(
+            split_lines_preserve_eol(unicode_line),
+            [("JP1=EN1\u2028still_1\u2029still_2\x85still_3\x0bstill_4\x0cstill_5", "\r\n")],
+        )
+
+        # Lossless round-trip invariant
+        for sample in ("", "a", "a\n", "a\r\n", "a\r", mixed, unicode_line, "X=1\nY=2\r\n"):
+            pairs = split_lines_preserve_eol(sample)
+            self.assertEqual("".join(f"{line}{eol}" for line, eol in pairs), sample)
+
+    def test_02_map024_xuat_index_mixed_eol_and_unicode_separators(self) -> None:
+        """MAP-024: build_xuat_index splits mixed CRLF/LF/bare-CR without merging lines or splitting U+2028."""
+        proj, en_text = self._make_en_text_dir("idx_proj")
+
+        f_crlf_dom = en_text / "crlf_dom.txt"
+        f_crlf_dom.write_bytes(b"JP1=EN1\r\nJP2=EN2\nJP3=EN3\r\n")
+
+        f_lf_dom = en_text / "lf_dom.txt"
+        f_lf_dom.write_bytes(b"LF1=Val1\nLF2=Val2\r\nLF3=Val3\n")
+
+        f_bare_cr_u2028 = en_text / "cr_u2028.txt"
+        f_bare_cr_u2028.write_bytes(
+            "CR1=V1\rCR2=V2\u2028still_line2\r\nCR3=V3".encode("utf-8")
+        )
+
+        f_empty = en_text / "empty.txt"
+        f_empty.write_bytes(b"")
+
+        idx = build_xuat_index([proj])
+        self.assertEqual(idx.files_scanned, 4)
+        self.assertEqual(len(idx.files_indexed), 4)
+        self.assertEqual(idx.skipped_files, [])
+
+        self.assertEqual(idx.lookup_translation("JP1"), "EN1")
+        self.assertEqual(idx.lookup_translation("JP2"), "EN2")
+        self.assertEqual(idx.lookup_translation("JP3"), "EN3")
+
+        self.assertEqual(idx.lookup_translation("LF1"), "Val1")
+        self.assertEqual(idx.lookup_translation("LF2"), "Val2")
+        self.assertEqual(idx.lookup_translation("LF3"), "Val3")
+
+        self.assertEqual(idx.lookup_translation("CR1"), "V1")
+        self.assertEqual(idx.lookup_translation("CR2"), "V2\u2028still_line2")
+        self.assertEqual(idx.lookup_translation("CR3"), "V3")
+
+        by_file_lines = {
+            (e.file_path.name, e.raw_key): e.line_number for e in idx.entries
+        }
+        self.assertEqual(by_file_lines[("crlf_dom.txt", "JP1")], 1)
+        self.assertEqual(by_file_lines[("crlf_dom.txt", "JP2")], 2)
+        self.assertEqual(by_file_lines[("crlf_dom.txt", "JP3")], 3)
+
+    def test_03_map033_batch_sync_and_find_and_update_crlf_dominant_mixed_eol(self) -> None:
+        """MAP-033: batch_sync, find_and_update, and preview_matches preserve mixed CRLF/LF + BOM."""
+        raw_fixture = BOM_UTF8 + b"JP1=EN1\r\nJP2=EN2\nJP3=EN3\r\n"
+
+        # (a) batch_sync()
+        _proj_a, en_a = self._make_en_text_dir("sync_a")
+        f_a = en_a / "DictA.txt"
+        f_a.write_bytes(raw_fixture)
+
+        mgr = XUnitySyncManager()
+        prev_a = mgr.preview_matches("JP2", [en_a])
+        self.assertEqual(len(prev_a), 1)
+        self.assertEqual(prev_a[0].line_number, 2)
+        self.assertEqual(prev_a[0].old_translation, "EN2")
+
+        res = mgr.batch_sync(
+            [BatchSyncTarget("tok2", 2, "JP2", norm_search("JP2"), "New2", 0)],
+            [en_a],
+            backup=False,
+        )
+        self.assertEqual(res.succeeded_tokens, {"tok2"})
+        self.assertEqual(res.total_lines_scanned, 3)
+        self.assertEqual(
+            f_a.read_bytes(),
+            BOM_UTF8 + b"JP1=EN1\r\nJP2=New2\nJP3=EN3\r\n",
+        )
+
+        # (b) find_and_update() parity
+        _proj_b, en_b = self._make_en_text_dir("sync_b")
+        f_b = en_b / "DictB.txt"
+        f_b.write_bytes(raw_fixture)
+
+        matches = mgr.find_and_update("JP2", "New2B", [en_b], backup=False)
+        self.assertEqual(len(matches), 1)
+        self.assertEqual(matches[0].line_number, 2)
+        self.assertEqual(matches[0].old_translation, "EN2")
+        self.assertEqual(
+            f_b.read_bytes(),
+            BOM_UTF8 + b"JP1=EN1\r\nJP2=New2B\nJP3=EN3\r\n",
+        )
+
+    def test_04_map033_lf_dominant_bare_cr_u2028_and_unreadable_scan_error(self) -> None:
+        """MAP-033: LF-dominant, bare-CR/U+2028 mixed EOLs preserved; unreadable files recorded in scan_error_files."""
+        _proj, en_text = self._make_en_text_dir("sync_lf")
+        f_lf = en_text / "LfDom.txt"
+        f_lf.write_bytes(b"JP1=EN1\nJP2=EN2\r\nJP3=EN3\n")
+
+        f_no_eof = en_text / "NoEof.txt"
+        f_no_eof.write_bytes(
+            "CR1=V1\rCR2=V2\u2028tail\r\nCR3=V3".encode("utf-8")
+        )
+
+        # Unreadable / invalid-encoding file in same Text tree
+        f_bad = en_text / "Corrupt.txt"
+        f_bad.write_bytes(b"\xff\xff\xff\x00\x01\x02\x80\x81")
+
+        # Also simulate an OS read error on a second bad file
+        f_perm = en_text / "Locked.txt"
+        f_perm.write_bytes(b"LOCKED=Val\n")
+        orig_read_bytes = Path.read_bytes
+
+        def _read_with_perm_err(path_self: Path) -> bytes:
+            if path_self.name == "Locked.txt":
+                raise PermissionError("Simulated sharing violation")
+            return orig_read_bytes(path_self)
+
+        mgr = XUnitySyncManager()
+        targets = [
+            BatchSyncTarget("t_lf", 1, "JP2", norm_search("JP2"), "UpdatedLF", 0),
+            BatchSyncTarget("t_cr", 2, "CR2", norm_search("CR2"), "UpdatedCR", 1),
+        ]
+        with patch.object(Path, "read_bytes", _read_with_perm_err):
+            res = mgr.batch_sync(targets, [en_text], backup=False)
+
+        self.assertEqual(res.succeeded_tokens, {"t_lf", "t_cr"})
+        self.assertEqual(res.files_scanned, 2)
+        self.assertEqual(f_lf.read_bytes(), b"JP1=EN1\nJP2=UpdatedLF\r\nJP3=EN3\n")
+        self.assertEqual(f_no_eof.read_bytes(), b"CR1=V1\rCR2=UpdatedCR\r\nCR3=V3")
+
+        err_names = {Path(p).name: msg for p, msg in res.scan_error_files}
+        self.assertIn("Corrupt.txt", err_names)
+        self.assertIn("Locked.txt", err_names)
+        self.assertIn("sharing violation", err_names["Locked.txt"])
+
+        # find_and_update() parity on LF-dominant mixed EOL
+        f_lf.write_bytes(b"JP1=EN1\nJP2=EN2\r\nJP3=EN3\n")
+        matches = mgr.find_and_update("JP2", "UpdatedFind", [f_lf], backup=False)
+        self.assertEqual(len(matches), 1)
+        self.assertEqual(f_lf.read_bytes(), b"JP1=EN1\nJP2=UpdatedFind\r\nJP3=EN3\n")
+
+    def test_05_map034_xuat_cleanup_mixed_eol_filtering_preserves_neighbors(self) -> None:
+        """MAP-034: execute_cleanup preserves mixed EOLs & neighbors in both remove_line_break and keep_blank_line."""
+        proj, en_text = self._make_en_text_dir("clean_proj")
+        f_mix = en_text / "MixedClean.txt"
+        f_mix.write_bytes(
+            BOM_UTF8 + b"# comment\nJP1=AppliedOne\r\nJP2=KeepNeighbor\nJP3=KeepTail\r\n"
+        )
+        idx = build_xuat_index([proj])
+        doc = StoryDocument([Record(cmd_id=6, cmd_name="print", args=["Pecorine", "JP1"])])
+        applied = [
+            AppliedXuatRecord(file_path=f_mix, line_number=2, raw_key="JP1", value="AppliedOne", box_index=0)
+        ]
+        analysis = classify_cleanup_candidates(idx, doc, applied_records=applied)
+        report = execute_cleanup(
+            candidates=analysis.candidates,
+            source_fingerprints=idx.file_fingerprints,
+            archive_dir=self.tmp_dir / "arch_a",
+            linebreak_policy="remove_line_break",
+            safety_backup_dir=self.tmp_dir / "safe_a",
+        )
+        self.assertEqual(report.errors, [])
+        self.assertEqual(report.empty_files, [])
+        self.assertEqual(
+            f_mix.read_bytes(),
+            BOM_UTF8 + b"# comment\nJP2=KeepNeighbor\nJP3=KeepTail\r\n",
+        )
+
+        # (b) keep_blank_line preserves mixed EOLs on untouched lines and removed line's EOL
+        f_mix.write_bytes(
+            BOM_UTF8 + b"# comment\nJP1=AppliedOne\r\nJP2=KeepNeighbor\nJP3=KeepTail\r\n"
+        )
+        idx2 = build_xuat_index([proj])
+        analysis2 = classify_cleanup_candidates(idx2, doc, applied_records=applied)
+        report2 = execute_cleanup(
+            candidates=analysis2.candidates,
+            source_fingerprints=idx2.file_fingerprints,
+            archive_dir=self.tmp_dir / "arch_b",
+            linebreak_policy="keep_blank_line",
+            safety_backup_dir=self.tmp_dir / "safe_b",
+        )
+        self.assertEqual(report2.errors, [])
+        self.assertEqual(
+            f_mix.read_bytes(),
+            BOM_UTF8 + b"# comment\n\r\nJP2=KeepNeighbor\nJP3=KeepTail\r\n",
+        )
+
+        # (c) Removing the sole CRLF line leaves remaining LF line as LF (not converted to CRLF)
+        f_only_lf_left = en_text / "LfSurvives.txt"
+        f_only_lf_left.write_bytes(b"JP1=AppliedOne\r\nJP2=KeepLF\n")
+        idx3 = build_xuat_index([proj])
+        applied3 = [
+            AppliedXuatRecord(file_path=f_only_lf_left, line_number=1, raw_key="JP1", value="AppliedOne", box_index=0)
+        ]
+        analysis3 = classify_cleanup_candidates(idx3, doc, applied_records=applied3)
+        report3 = execute_cleanup(
+            candidates=[c for c in analysis3.candidates if c.file_path == f_only_lf_left],
+            source_fingerprints=idx3.file_fingerprints,
+            archive_dir=self.tmp_dir / "arch_c",
+            linebreak_policy="remove_line_break",
+            safety_backup_dir=self.tmp_dir / "safe_c",
+        )
+        self.assertEqual(report3.errors, [])
+        self.assertEqual(f_only_lf_left.read_bytes(), b"JP2=KeepLF\n")
+
+    def test_06_map037_is_xuat_file_meaningfully_empty_mixed_eol(self) -> None:
+        """MAP-037: is_xuat_file_meaningfully_empty returns False on mixed-EOL non-empty files and True only when truly empty."""
+        proj, en_text = self._make_en_text_dir("empty_proj")
+
+        # Exact MAP-037 repro: comment ending in \n followed by live entry ending in \r\n
+        f_non_empty = en_text / "NotEmpty.txt"
+        f_non_empty.write_bytes(b"# comment\nJP=EN\r\n")
+        self.assertFalse(is_xuat_file_meaningfully_empty(f_non_empty))
+        self.assertFalse(is_xuat_file_meaningfully_empty("# comment\nJP=EN\r\n"))
+
+        # Mixed-EOL comment/directive/whitespace-only file IS meaningfully empty
+        f_truly_empty = en_text / "TrulyEmpty.txt"
+        f_truly_empty.write_bytes(b"# comment 1\n// comment 2\r\n; comment 3\r   \nr:^foo$=bar\n")
+        self.assertTrue(is_xuat_file_meaningfully_empty(f_truly_empty))
+        self.assertTrue(
+            is_xuat_file_meaningfully_empty("# comment 1\n// comment 2\r\n; comment 3\r   \n")
+        )
+        self.assertTrue(is_xuat_file_meaningfully_empty(""))
+
+        # execute_cleanup on mixed-EOL file with 2 entries removing only 1 must NOT flag empty_files
+        f_partial = en_text / "Partial.txt"
+        f_partial.write_bytes(b"# comment\nJP1=EN1\r\nJP2=EN2\n")
+        idx = build_xuat_index([proj])
+        doc = StoryDocument([Record(cmd_id=6, cmd_name="print", args=["A", "JP1"])])
+        applied = [
+            AppliedXuatRecord(file_path=f_partial, line_number=2, raw_key="JP1", value="EN1", box_index=0)
+        ]
+        analysis = classify_cleanup_candidates(idx, doc, applied_records=applied)
+        rep_partial = execute_cleanup(
+            candidates=[c for c in analysis.candidates if c.file_path == f_partial],
+            source_fingerprints=idx.file_fingerprints,
+            archive_dir=self.tmp_dir / "arch_partial",
+            safety_backup_dir=self.tmp_dir / "safe_partial",
+        )
+        self.assertEqual(rep_partial.errors, [])
+        self.assertEqual(rep_partial.empty_files, [])
+        self.assertEqual(f_partial.read_bytes(), b"# comment\nJP2=EN2\n")
+
+        # Removing the sole entry flags empty_files without auto-delete until delete_empty_xuat_files()
+        f_last = en_text / "LastOne.txt"
+        f_last.write_bytes(b"# comment\nJP1=EN1\r\n")
+        idx2 = build_xuat_index([proj])
+        applied2 = [
+            AppliedXuatRecord(file_path=f_last, line_number=2, raw_key="JP1", value="EN1", box_index=0)
+        ]
+        analysis2 = classify_cleanup_candidates(idx2, doc, applied_records=applied2)
+        rep_empty = execute_cleanup(
+            candidates=[c for c in analysis2.candidates if c.file_path == f_last],
+            source_fingerprints=idx2.file_fingerprints,
+            archive_dir=self.tmp_dir / "arch_last",
+            safety_backup_dir=self.tmp_dir / "safe_last",
+        )
+        self.assertEqual(rep_empty.errors, [])
+        self.assertEqual([e.file_path for e in rep_empty.empty_files], [f_last])
+        self.assertTrue(f_last.is_file())
+        deleted, del_errs = delete_empty_xuat_files([e.file_path for e in rep_empty.empty_files])
+        self.assertEqual(deleted, [f_last])
+        self.assertEqual(del_errs, [])
+        self.assertFalse(f_last.is_file())
+
+    def test_07_map023_execute_cleanup_rollback_failure_excluded_from_rolled_back_files(self) -> None:
+        """MAP-023: failed rollback restore is NOT reported in rolled_back_files and IS recorded in errors."""
+        proj, en_text = self._make_en_text_dir("rb_proj")
+        f1 = en_text / "A_Ok.txt"
+        f2 = en_text / "B_Fail.txt"
+        f1.write_bytes(b"KEY1=Val1\nKEEP1=K1\n")
+        f2_orig = b"KEY2=Val2\nKEEP2=K2\n"
+        f2.write_bytes(f2_orig)
+
+        idx = build_xuat_index([proj])
+        doc = StoryDocument([
+            Record(cmd_id=6, cmd_name="print", args=["A", "KEY1"]),
+            Record(cmd_id=6, cmd_name="print", args=["B", "KEY2"]),
+        ])
+        applied = [
+            AppliedXuatRecord(file_path=f1, line_number=1, raw_key="KEY1", value="Val1", box_index=0),
+            AppliedXuatRecord(file_path=f2, line_number=1, raw_key="KEY2", value="Val2", box_index=1),
+        ]
+        analysis = classify_cleanup_candidates(idx, doc, applied_records=applied)
+
+        orig_atomic = xuat_cleanup_mod._atomic_write_verified_bytes
+        calls_for_f2 = {"count": 0}
+
+        def _fail_write_and_fail_rollback(target_path: Path, data: bytes, verify_fn=None) -> None:
+            if target_path == f2:
+                calls_for_f2["count"] += 1
+                if calls_for_f2["count"] == 1:
+                    target_path.write_bytes(b"CORRUPTED")
+                    raise OSError("Primary write failed on B_Fail.txt")
+                raise OSError("Simulated rollback write failure")
+            return orig_atomic(target_path, data, verify_fn=verify_fn)
+
+        with patch.object(
+            xuat_cleanup_mod,
+            "_atomic_write_verified_bytes",
+            side_effect=_fail_write_and_fail_rollback,
+        ):
+            report = execute_cleanup(
+                candidates=analysis.candidates,
+                source_fingerprints=idx.file_fingerprints,
+                archive_dir=self.tmp_dir / "arch_rb",
+                safety_backup_dir=self.tmp_dir / "safe_rb",
+            )
+
+        self.assertEqual(report.modified_files, [f1])
+        self.assertNotIn(f2, report.rolled_back_files)
+        f2_errs = [msg for p, msg in report.errors if p == f2]
+        self.assertEqual(len(f2_errs), 2)
+        self.assertIn("Primary write failed", f2_errs[0])
+        self.assertIn("Rollback restore failed", f2_errs[1])
+
+        # Verify successful rollback DOES populate rolled_back_files
+        f1.write_bytes(b"KEY1=Val1\nKEEP1=K1\n")
+        f2.write_bytes(f2_orig)
+        idx_ok = build_xuat_index([proj])
+        analysis_ok = classify_cleanup_candidates(idx_ok, doc, applied_records=applied)
+        calls_ok = {"count": 0}
+
+        def _fail_write_succeed_rollback(target_path: Path, data: bytes, verify_fn=None) -> None:
+            if target_path == f2:
+                calls_ok["count"] += 1
+                if calls_ok["count"] == 1:
+                    target_path.write_bytes(b"CORRUPTED")
+                    raise OSError("Primary write failed on B_Fail.txt")
+            return orig_atomic(target_path, data, verify_fn=verify_fn)
+
+        with patch.object(
+            xuat_cleanup_mod,
+            "_atomic_write_verified_bytes",
+            side_effect=_fail_write_succeed_rollback,
+        ):
+            report_ok = execute_cleanup(
+                candidates=analysis_ok.candidates,
+                source_fingerprints=idx_ok.file_fingerprints,
+                archive_dir=self.tmp_dir / "arch_rb_ok",
+                safety_backup_dir=self.tmp_dir / "safe_rb_ok",
+            )
+
+        self.assertEqual(report_ok.rolled_back_files, [f2])
+        self.assertEqual(f2.read_bytes(), f2_orig)
+        self.assertEqual(len(report_ok.errors), 1)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

---

## 6. Placeholder Resolution Checklist (MUST Resolve to ZERO `<TBD_*>` Before Commit 1)

| Placeholder | File(s) | Resolution Rule |
|---|---|---|
| `<TBD_YYYY_MM_DD>` | `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, `CHANGELOG.md` | Replace with exact execution reconciliation date (`YYYY-MM-DD`). |
| `<TBD_NEW_TESTS>` | `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, `CHANGELOG.md` | Replace with actual executed count from `test_stab_w1_06_xuat_mixed_eol_safety` (`7` expected). |
| `<TBD_TOTAL_DISCOVERED>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual `countTestCases()` observed post-patch (`579` expected). |
| `<TBD_GATE_PASS>` / `<TBD_GATE_TOTAL>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual targeted 8-suite pass/total counts observed post-patch. |
| `<TBD_NEW_SECS>` / `<TBD_REG_PASS>` / `<TBD_REG_TOTAL>` / `<TBD_REG_SECS>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual observed targeted-suite timings and regression counts. |
| `<TBD_MONOLITHIC_SUMMARY>` / `<TBD_MONOLITHIC_TABLE>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace verbatim with the observed `1x` monolithic `unittest discover -s tests` result (and standalone `test_v15_s11e` confirmation if Windows GDI ceiling is hit). |

*(Verify zero `<TBD_*>`, zero `<COMMIT_HASH`, and zero `file:///D:/` placeholders remain in any Commit-1 file before `git commit`.)*

---

## 7. Execution Verification Gates & Step 2 N-4

1. **Syntax, Byte & EOL Verification (post-edit):**
   - BOM-safe `utf-8-sig` `compile()` with `-W error::SyntaxWarning` (`py -3.12 -B`, zero `.pyc` emitted) across `__init__.py`, `core/text_encoding.py`, `core/xuat_index.py`, `core/xunity_sync.py`, `core/xuat_cleanup.py`, and `tests/test_stab_w1_06_xuat_mixed_eol_safety.py`.
   - Verify `AGENTS.md <= 6,144` bytes (`LF_only`), `PROJECT_STATE.md <= 15,360` bytes (`CRLF`, `<br>` preserved), `OPEN_ISSUES.md` (`CRLF`), `CHANGELOG.md` (`LF_only`), `tests/test_stab_w1_06_xuat_mixed_eol_safety.py` (`CRLF`), `bare_CR == 0`, and zero unresolved placeholders.
   - Verify `countTestCases()` (`579` expected) and zero edits outside the 10-file allowlist (especially zero `misora.py`, `assets/**`, `tools/**` edits).
2. **Targeted 8-Suite Regression Gate (`py -3.12 -B -m unittest -v ...`):**
   - New suite (`0` GDI handles):
     `tests.test_stab_w1_06_xuat_mixed_eol_safety`
   - Existing XUAT/encoding regression suites (7 suites):
     `tests.test_p3_s10_xuat_integrity`, `tests.test_p3_s22_import_xuat`, `tests.test_s8b3_encoding_detection`, `tests.test_v15_s07_xuat_cleanup_archive`, `tests.test_v15_s11_xuat_archiving_progress`, `tests.test_v15_s11b2_xuat_batch_sync`, `tests.test_v15_s11d_import_ux_productivity`
3. **Full Monolithic Discovery (`1x`, redirected to `%TEMP%` to save tokens):**
   - `py -3.12 -B -m unittest discover -s tests -v > "$env:TEMP\stab_w1_06_monolithic.log" 2>&1`
   - Record exact totals + any pre-existing missing `storydata_1001005.unity3d` fixture debt (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`). If Windows GDI `Fail to create pixmap with Tk_GetPixmap` / `Fail to allocate bitmap` ceiling is hit on trailing `test_v15_s11e_polish_splash_menu_tooltips`, report it honestly and run `py -3.12 -B -m unittest -v tests.test_v15_s11e_polish_splash_menu_tooltips` standalone to confirm `9/9 OK`.
4. **Commit 1 (10 allowlisted files ONLY)** after resolving all Section 6 placeholders with actual observed counts.
5. **Step 2 (Post-Commit N-4, NO version bump):**
   - Run `py -3.12 -B tools/generate_symbol_index.py`
   - Run `py -3.12 -B tools/generate_symbol_index.py --check` -> require `CHECK PASS`
   - Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## 8. Pinned Hash-Verified File-Scoped Rollback (NO `HEAD`, NO `git reset --hard`)

If `STAB-W1-06` must be rolled back before or after Commit 1, restore **only** the allowlisted tracked files directly from exact baseline commit `82b15a99829f83463ce59aaff0e2afae5e25873d` (never `HEAD`, never `git reset --hard`, never `git clean`) and delete the newly created test file only after verifying its SHA-256 against `$EXPECTED_NEW_TEST_SHA256`:

```powershell
$BASELINE_SHA = "82b15a99829f83463ce59aaff0e2afae5e25873d"
$CREATED_BY_STAB_W1_06 = "D:\Misora-Editor\tests\test_stab_w1_06_xuat_mixed_eol_safety.py"
$EXPECTED_NEW_TEST_SHA256 = "<ACTUAL_COMMITTED_SHA256_OF_test_stab_w1_06_xuat_mixed_eol_safety.py>"

# 1. Restore tracked files from pinned pre-session SHA (including symbol index if Step 2 ran)
git -C D:\Misora-Editor restore --source=$BASELINE_SHA -- `
    __init__.py `
    core/text_encoding.py `
    core/xuat_index.py `
    core/xunity_sync.py `
    core/xuat_cleanup.py `
    AGENTS.md `
    PROJECT_STATE.md `
    docs/project/OPEN_ISSUES.md `
    CHANGELOG.md `
    docs/architecture/MISORA_SYMBOL_INDEX.md

# 2. Hash-gated removal of CREATE-ONLY test file
if (Test-Path -LiteralPath $CREATED_BY_STAB_W1_06 -PathType Leaf) {
    $actual = (Get-FileHash -LiteralPath $CREATED_BY_STAB_W1_06 -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -eq $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        Remove-Item -LiteralPath $CREATED_BY_STAB_W1_06
    } else {
        throw "Refusing to delete ${CREATED_BY_STAB_W1_06}: SHA-256 mismatch ($actual != $EXPECTED_NEW_TEST_SHA256)"
    }
}
```

---

STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED
