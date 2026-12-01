# Misora Stabilization — `STAB-W1-07` Implementation Plan (Target `v1.4.15.10`)

**Task ID:** `STAB-W1-07` (`MAP-063`: reconciled escape/unescape grammar & 2-tier XUAT key normalization on BOTH sides in `core/xunity_sync.py` + `misora.py`; `MAP-022`: protected legacy `find_and_update()` `.txt`-preserving collision-safe backup naming & unreadable-file reporting; `MAP-038`: `core/xuat_index.py` BOM / duplicate-precedence / `skipped_files` verification & regression closure)  
**Mode:** `/plan` (STRICT READ-ONLY on `D:\Misora-Editor`; zero source, test, `.pyc`, or git changes performed).  
**Target Internal Stabilization Version:** `1.4.15.10` (project-specific 4-part stabilization sequence; **NOT** SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`).

---

## 1. Mandatory Read-Only Preflight (`HEAD` `d487831c2f0163889616b466c62cc8540c72fb44`)

### 1.1 Repository, Environment & Baseline Parity
- **Repo A (`D:\Misora-Editor`) Branch:** `main`
- **Exact `HEAD`:** `d487831c2f0163889616b466c62cc8540c72fb44`
- **`git status --short --untracked-files=all`:** Clean (empty)
- **`CREATE ONLY` check (`Test-Path D:\Misora-Editor\tests\test_stab_w1_07_xuat_norm_escape_index.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **`py -3.12 -B tools/generate_symbol_index.py --check`:** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **`unittest.defaultTestLoader.discover('tests').countTestCases()`:** `579`

| File | Bytes | Native EOL Profile | SHA-256 (`HEAD` `d487831c2f0163889616b466c62cc8540c72fb44`) |
|---|---:|---|---|
| `__init__.py` | `55` | `CRLF` (`crlf=2, lf=0, bare_cr=0`) | `cd529661ffdf27166e49198fafd15c913e407fc76836701983561dea349f2a0c` |
| `core/xunity_sync.py` | `24,633` | `LF_only` (`crlf=0, lf=624, bare_cr=0`) | `a514738e701f3a6be2cac9c5e1a59d95539e5d0fba54479cbbf718fd2eaf58e0` |
| `core/xuat_index.py` *(read-only verified)* | `19,431` | `LF_only` (`crlf=0, lf=565, bare_cr=0`) | `78b2b1a44e999bacd94d20be295c998b3f17ffae0c8e8738b5a69812818f43a2` |
| `misora.py` | `1,160,284` | `CRLF` (`crlf=25092, lf=0, bare_cr=0`) | `0f096d968eb319017aefb4f0d4fb086abc1bb40aa8a4a47fb5b163bd91b95531` |
| `AGENTS.md` | `5,299` | `LF_only` (`crlf=0, lf=46, bare_cr=0`) | `50fd6801e21601b97e0efa65ecf5d67c356dccd9c2b352fc910b65a7b86399b5` |
| `PROJECT_STATE.md` | `6,197` | `CRLF` (`crlf=59, lf=0, bare_cr=0`) | `b570f80b4434bf88c6af2414b47f8643d3aba1980d00ce33483eff02784d4a61` |
| `docs/project/OPEN_ISSUES.md` | `42,888` | `CRLF` (`crlf=227, lf=0, bare_cr=0`) | `64b6f8890a4ca128bc4863ab99fc5fee2e1e12e8b62bc5ab20a8fa5ada6e29ec` |
| `CHANGELOG.md` | `162,017` | `LF_only` (`crlf=0, lf=858, bare_cr=0`) | `68d17d498d3568b6d287abb85aebdbdb917c4ad78b0d1a76173b8ee1eaf1d9ea` |

*(HARD STOP on any baseline mismatch at execution start.)*

### 1.2 Live Symbol & Contract Audit (HEAD `d487831c2f0163889616b466c62cc8540c72fb44`)
- **`core/xunity_sync.py` (`624` lines):**
  - `BatchSyncTarget` (`L35-42`): `(target_token, box_uid, jp_key, norm_key, new_english, box_index)` — no `norm_key_stripped` field yet. Positional 6-arg callers exist in `tests/test_stab_w1_06_xuat_mixed_eol_safety.py:145, 197-198`, so any new field MUST default (`norm_key_stripped: Optional[str] = None`) at the end.
  - `_default_backup_path()` (`L97-112`): collision-safe microsecond + `_counter` helper preserving `src_p.suffix` (`.txt`).
  - `split_xuat_line()` (`L135-160`): splits on the first `=` preceded by an even count of backslashes (`bs_count % 2 == 0`); leaves `\=` inside `key` intact.
  - `escape_xuat_value()` (`L163-168`): `val.replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n")` — does not inspect preceding backslashes, so `"foo\\\nbar"` becomes `r"foo\\nbar"` (even backslashes -> `unescape_xuat_value()` drops the newline!) and `r"foo\nbar"` becomes `r"foo\nbar"` (odd backslash -> `unescape_xuat_value()` injects a spurious newline!).
  - `XUnitySyncManager.preview_matches()` (`L215-271`): uses `norm_search()` (no `\=` unescaping, no Tier-1/Tier-2 NGUI fallback), legacy 4-suffix exclusion (omitting `.bak_*`, `.font.txt`, etc.), and silent `except Exception: continue` (`L245-246`).
  - `XUnitySyncManager.find_and_update()` (`L273-355` — **protected test-only API per `DEC-20`, zero production callers**): uses `norm_search()`, silent `except Exception: continue` (`L306-307`), legacy 4-suffix exclusion (`L299`), and `tf.with_suffix(f".bak_{ts}")` (`L341`) which drops `.txt` and collides within 1 second (`MAP-022`).
  - `XUnitySyncManager.batch_sync()` (`L357-624`): lazy-imports `resolve_xuat_text_roots` and `_is_excluded_xuat_file` (`L382-385`) to avoid circular import with `core.xuat_index`, but `L446` calls `norm_search(k_part)` instead of 2-tier `normalize_xuat_key()` (`MAP-063`).
- **`core/xuat_index.py` (`565` lines — NO code edits needed):**
  - `unescape_xuat_value()` (`L86-97`): `_PARITY_NL_RE = re.compile(r"(\\+)n")`; odd `len(bs)` -> `bs[:-1] + "\n"`, even `len(bs)` -> `m.group(0)` (preserves `\\n` as two backslashes).
  - `unescape_xuat_key()` (`L100-110`): calls `unescape_xuat_value(key)` then `_PARITY_EQ_RE` for `\=`.
  - `normalize_xuat_key()` (`L113-136`): calls `unescape_xuat_key(text)`, normalizes `\r\n`/`\r`, protects `{playername}`/`{0}`/`{N}`, optionally calls `strip_tags()` when `strip_ngui=True`, NFKC + `DASH_MAP` + `ALL_WS_RE` + `casefold()`.
  - `build_xuat_index()` (`L389-484`): delegates decoding to `detect_encoding_and_decode()` (strips UTF-8, UTF-16 LE, and UTF-16 BE BOMs before `split_lines_preserve_eol()` so line-1 keys never contain `\ufeff`), walks sorted `dirnames`/`filenames` (`key=str.casefold`) in ascending line order (`L472-473`) for deterministic duplicate precedence, and records all read/decode exceptions in `idx.skipped_files.append((clean_tf, str(exc)))` (`L430-432`) maintaining `files_scanned == len(files_indexed) + len(skipped_files)`.
- **`misora.py` (targeted ranges from `docs/architecture/MISORA_SYMBOL_INDEX.md` ONLY):**
  - `normalize_xuat_key` is already imported at `L82` and `L121`.
  - `_build_xuat_batch_targets()` (`L13947-14012`): `L14007` passes `norm_key=norm_search(orig_key)` to `BatchSyncTarget` (`MAP-063` client-side drift).
  - `_sync_modified_boxes_to_xuat()` (`L14036-14114`): delegates `targets` directly to `self.sync_manager.batch_sync(...)`.
  - `_poll_xuat_index_queue()` (`L20186-20240`): `L20209, 20213, 20218-20219` already surfaces `Skipped: {n_skipped}` when `n_skipped > 0`.
  - `ImportFromXUATDialog._populate_rows()` (`L22223-22290`): `L22264` already surfaces `Skipped: {len(self.xuat_index.skipped_files)}` in `self.lbl_summary`.

### 1.3 Inspected Existing Regression Suites & Grammar Flag
- `tests/test_p3_s10_xuat_integrity.py` (`4` tests): `test_guard_1` asserts `escape_xuat_value("Line 1\r\nLine 2\nLine 3\r") == "Line 1\\nLine 2\\nLine 3\\n"`.
- `tests/test_p3_s22_import_xuat.py` (`4` tests): `test_guard_1` asserts `escape_xuat_value("L1\nL2") == "L1\\nL2"`; **`test_probe_1` (`L131-134, 151-152`) explicitly asserts non-halving backslash parity in `unescape_xuat_value()`**:
  - `unescape_xuat_value(r"Line1\nLine2\\nLiteral\\\nLine3") == "Line1\n" + r"Line2\\nLiteral\\" + "\nLine3"`
  - `idx.lookup_translation("おはよう！") == "Good morning!\nNice day.\\\\nKeepSlash"`
- `tests/test_v15_s11b2_xuat_batch_sync.py` (`5` tests): `test_probe_3(a)` checks `preview_matches()` vs `batch_sync()` parity; `test_guard_1` checks bidirectional fresh-subprocess import safety (`core.xunity_sync` <-> `core.xuat_index`, zero `tkinter`/`misora`).
- `tests/test_v15_s11b_scanner_save_preview.py` (`5` tests): `test_probe_1` tests `ImportFromXUATDialog.lbl_summary` and `_poll_xuat_index_queue()` UI reporting (`Scanned: 4`, `Indexed: 3`, `Skipped: 1`).
- `tests/test_stab_w1_06_xuat_mixed_eol_safety.py` (`7` tests): constructs positional 6-arg `BatchSyncTarget("tok2", 2, "JP2", norm_search("JP2"), "New2", 0)`.

> [!WARNING]
> **XUnity Grammar vs `tests/test_p3_s22_import_xuat.py::test_probe_1` Audit Flag (`MAP-063`):**  
> Under standard C#/XUnity escaping (`\\` -> `\`, `\n` -> newline), `r"Line2\\nLiteral\\\n"` unescapes `\\` to a **single** backslash (`r"Line2\nLiteral\" + "\n"`). However, `core/xuat_index.py:unescape_xuat_value()` preserves `\\` as **two** backslashes (`2k` backslashes before `\n` or `n`), and `tests/test_p3_s22_import_xuat.py::test_probe_1` (`L131-134`, `L151-152`) explicitly locks that non-halving output (`r"Line2\\nLiteral\\"` and `"Good morning!\nNice day.\\\\nKeepSlash"`). Because `unescape_xuat_value()` always emits an even number of backslashes before `\n`/`n`, `"foo\\\nbar"` (1 backslash + real `\n`) is outside the mathematical image of `unescape_xuat_value()` unless `unescape_xuat_value()` is changed to halve `\\` -> `\` (which would break `test_p3_s22` without Project Lead authorization to alter an existing test).  
> **Plan Selection (Option A — Zero Existing Test Edits, `core/xuat_index.py` Unchanged):** `escape_xuat_value()` is upgraded to single-pass parity-preserving escaping (`_ESCAPE_NL_PARITY_RE`) so: (1) `"foo\\\nbar"` emits `r"foo\\\nbar"` (preserving the newline across `unescape_xuat_value()` instead of silently losing it), (2) `r"foo\nbar"` emits `r"foo\\nbar"` (preventing spurious newline injection), and (3) every string in `unescape_xuat_value()`'s range (`test_p3_s22` / `test_p3_s10`) round-trips 100% losslessly. If the Project Lead prefers Option B (full `\\` <-> `\` halving in `unescape_xuat_value()` + amending `test_p3_s22::test_probe_1` L133 & L152), advise before `Proceed`.

---

## 2. Version, Commit-1 Allowlist & Scope Lock

- **Target Internal Stabilization Version:** `1.4.15.10` (`__init__.py:__version__`).
- **Commit 1 Allowlist (EXACTLY 8 files — `core/xuat_index.py` OMITTED as verification-only):**
  1. `__init__.py` (`__version__ = "1.4.15.10"`)
  2. `core/xunity_sync.py` (`MAP-063`, `MAP-022`: `escape_xuat_value`, `BatchSyncTarget.norm_key_stripped`, `preview_matches`, `find_and_update`, `batch_sync`)
  3. `misora.py` (`MAP-063`: `_build_xuat_batch_targets` passing 2-tier `norm_key` & `norm_key_stripped`; `skipped_files` UI visibility already confirmed live)
  4. `tests/test_stab_w1_07_xuat_norm_escape_index.py` (`CREATE ONLY`, pure `CRLF`, `0` Tk roots / `0` GDI handles)
  5. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
  6. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving `<br>`, explicit `base HEAD d487831c2f0163889616b466c62cc8540c72fb44; post-STAB-W1-07`, next planned work -> `STAB-W1-08`)
  7. `docs/project/OPEN_ISSUES.md` (close `MAP-022`, `MAP-038`, `MAP-063` with symbol-based targets and observed test count)
  8. `CHANGELOG.md` (`[1.4.15.10]` — `STAB-W1-07 — Internal Stabilization Patch, NOT a Public Release`)
- **Step 2 (Post-Commit N-4, NO version bump):** `py -3.12 -B tools/generate_symbol_index.py` + `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
- **Strictly Out of Scope:** `MAP-020`, `MAP-021`, `MAP-025..032`, `MAP-039`, `MAP-060` (`STAB-W1-08..11`), deleting `find_and_update()` (protected per `DEC-20`), `core/xuat_index.py` edits, `assets/**`, `tools/**`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Fix Design

### 3.1 `MAP-063` — Escape Parity & Both-Sides 2-Tier Normalization (`core/xunity_sync.py` + `misora.py`)
1. **`core/xunity_sync.py:escape_xuat_value(val)`:**
   - Single-pass `_ESCAPE_NL_PARITY_RE = re.compile(r"(\\*)(\r\n|\r|\n|n)")`:
     - Real newline (`\r\n`/`\r`/`\n`): preceded by even backslashes -> `bs + "\\n"`; preceded by odd backslashes -> `bs + "\\\\n"` (keeps total backslashes odd before `n` so `unescape_xuat_value()` preserves the newline instead of dropping it).
     - Literal `'n'`: preceded by odd backslashes (e.g. `r"foo\nbar"`) -> `bs + "\\n"` (makes count even so `unescape_xuat_value()` never injects a fake newline); even backslashes (`r"Line2\\n"`) -> unchanged.
     - Equals (`=`) in values is intentionally NOT escaped because `split_xuat_line()` splits only on the first unescaped `=` (`unescape_xuat_value()` does not unescape `\=`, whereas `unescape_xuat_key()` handles `\=` in keys).
2. **`BatchSyncTarget` & `misora.py:_build_xuat_batch_targets()`:**
   - Add `norm_key_stripped: Optional[str] = None` at the end of `BatchSyncTarget` (100% backward compatible with all 6-arg positional/keyword callers).
   - In `MisoraApp._build_xuat_batch_targets()`, set `norm_key=normalize_xuat_key(orig_key, strip_ngui=False)` (Tier 1) and `norm_key_stripped=normalize_xuat_key(orig_key, strip_ngui=True)` (Tier 2).
3. **`core/xunity_sync.py:batch_sync()`, `preview_matches()`, `find_and_update()`:**
   - Use **function-scope lazy import** `from .xuat_index import _is_excluded_xuat_file, normalize_xuat_key` inside all three methods so `test_v15_s11b2::test_guard_1` bidirectional circular-import safety stays `0` cycles / `0` `tkinter` imports.
   - In `batch_sync()`:
     - Compute `t1 = normalize_xuat_key(t.jp_key, strip_ngui=False) or t.norm_key` and `t2 = t.norm_key_stripped if t.norm_key_stripped is not None else normalize_xuat_key(t.jp_key, strip_ngui=True)` (ensuring even direct `norm_search()` callers gain `\=` + 2-tier normalization).
     - Stage 1+2 indexes both `nk1` (into `tier1_hits`) and `nk2` (into `tier2_hits`) in a single file pass.
     - Resolution assigns each target to `("t1", t1)` if `tier1_hits.get(t1)` is non-empty (claiming those physical `(path, line_index)` locations in `tier1_claimed_lines`), falling back to `("t2", t2)` excluding `tier1_claimed_lines` only when Tier 1 misses. Eliminates false C1/C3 conflicts when both exact-tagged and plain keys exist.
   - In `preview_matches()` and `find_and_update()`: match Tier 1 (`strip_ngui=False`) first and fall back to Tier 2 (`strip_ngui=True`) only on Tier-1 miss, giving `\=` + NGUI parity across all 3 sync APIs.

### 3.2 `MAP-022` — Protected Legacy `find_and_update()` (`DEC-20`)
- Preserve exact `find_and_update()` signature and `List[SyncMatch]` return type.
- Switch backup path generation to `_default_backup_path(tf, target_backup_dir, "bak")` (for both `backup_dir=None` using `tf.parent` and explicit `backup_dir`), preserving `.txt` suffix and using microsecond + counter uniqueness so rapid calls within 1 second never collide.
- Filter candidates with `_is_excluded_xuat_file(tf)` (deduplicating via `seen_paths`) so `.bak_*.txt` backups created by Call 1 are never scanned/mutated by Call 2.
- Initialize `self.last_scan_errors: List[Tuple[str, str]] = []` on `XUnitySyncManager` (reset per `find_and_update()`/`preview_matches()` call); log unreadable/decode-failing files via `_logger.warning(...)` and append `(str(tf), str(exc))` to `self.last_scan_errors` instead of silent `except Exception: continue`.

### 3.3 `MAP-038` — `core/xuat_index.py` Verification & Closure (Zero Code Edits)
- Verified line-1 BOM stripping (`UTF-8`, `UTF-16 LE`, `UTF-16 BE` via `detect_encoding_and_decode()`), deterministic `str.casefold` walk + line-number duplicate precedence, `skipped_files` accounting (`files_scanned == len(files_indexed) + len(skipped_files)`), and live UI `Skipped: N` surfacing in `misora.py:_poll_xuat_index_queue()` and `ImportFromXUATDialog._populate_rows()`. Close `MAP-038` with permanent regression tests.

---

## 4. Dedicated Zero-GDI Regression Suite (`tests/test_stab_w1_07_xuat_norm_escape_index.py` — `CREATE ONLY`)

- **Zero-GDI Discipline & Encoding:** Pure `unittest.TestCase` (`TestStabW107XuatNormEscapeIndex`), `0` Tk roots, `0` Windows GDI handles (uses `MisoraApp.__new__(MisoraApp)` lightweight stubs for `_build_xuat_batch_targets()` and `_poll_xuat_index_queue()`), pure `CRLF`.
- **6 Focused Test Methods:**
  1. `test_01_map063_escape_unescape_parity_and_equals_key_escaping`: standard newlines, S22 round-trip, `"foo\\\nbar"` newline preservation, `"foo\\\\\nbar"` even-backslash round-trip, `r"foo\nbar"` no-spurious-newline, plus `split_xuat_line()` / `unescape_xuat_key()` on `\=` and `\\=`.
  2. `test_02_map063_end_to_end_build_targets_and_batch_sync_equals_and_ngui`: end-to-end `_build_xuat_batch_targets()` + `batch_sync()`, `preview_matches()`, and `find_and_update()` on `A\=B`, exact-tagged `[FF0000]赤い[-] {0}`, and Tier-2 fallback `[00FF00]青い空[-]`.
  3. `test_03_map063_tier1_exact_priority_vs_tier2_fallback_no_false_conflicts`: verifies `[FF0000]` and `[00FF00]` match Tier 1 independently without C1/C3 false conflicts, plain `おはよう！=Old Plain` stays untouched, and unmatched `[0000FF]ありがとう[-]` falls back to Tier 2.
  4. `test_04_map063_bidirectional_subprocess_import_safety`: fresh `py -3.12 -B -c` subprocess imports in both orders (`core.xunity_sync` -> `core.xuat_index` and reverse) asserting `0` errors and zero `tkinter`/`misora` imports.
  5. `test_05_map022_find_and_update_collision_safe_txt_backups_and_unreadable_logging`: rapid `find_and_update()` calls with frozen `datetime.now()` produce 2 distinct `.txt` backups (for both `backup_dir=None` and explicit `backup_dir`), never corrupt `.bak_*.txt` on call 2, and log/record `Broken.txt` via `assertLogs(..., level="WARNING")` + `mgr.last_scan_errors`.
  6. `test_06_map038_xuat_index_bom_duplicate_precedence_and_skipped_files`: UTF-8 / UTF-16 LE / UTF-16 BE BOM line-1 stripping, deterministic multi-file/multi-line duplicate precedence, `skipped_files` accounting, and `_poll_xuat_index_queue` `Skipped: 1` surfacing.

---

## 5. Complete Pre-Validated Unified Diffs & Sandbox Evidence

### 5.1 Pre-Validation Summary (Isolated `%TEMP%` Sandbox — `D:\Misora-Editor` Untouched)
- **`git -C D:\Misora-Editor apply --check`:** `exit 0`
- **BOM-safe `utf-8-sig` `compile()` (`SyntaxWarning` treated as error) across all 4 Python Commit-1 files:** `COMPILE OK`
- **Isolated sandbox new suite (`py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_stab_w1_07_xuat_norm_escape_index`):** `Ran 6 tests in 0.565s — OK`
- **Isolated sandbox 6 existing XUAT suites (`test_stab_w1_06_xuat_mixed_eol_safety`, `test_p3_s10_xuat_integrity`, `test_p3_s22_import_xuat`, `test_v15_s11b2_xuat_batch_sync`, `test_v15_s11b_scanner_save_preview`, `test_misora_core`):** `Ran 46 tests in 48.136s — OK (skipped=2)` (combined 7-suite gate: `52/52 OK`, `skipped=2` missing `.unity3d` fixture)
- **`git diff --numstat`:**
```text
1	1	AGENTS.md
13	0	CHANGELOG.md
9	9	PROJECT_STATE.md
1	1	__init__.py
246	116	core/xunity_sync.py
3	3	docs/project/OPEN_ISSUES.md
4	1	misora.py
329	0	tests/test_stab_w1_07_xuat_norm_escape_index.py
```

### 5.2 Projected Post-Patch File Metrics & EOL Parity (Before Placeholder Resolution)

| File | Projected Bytes | Cap | Native EOL Profile |
|---|---:|---:|---|
| `__init__.py` | `56` | — | `CRLF` (`crlf=2, lf=0, bare_cr=0`) |
| `core/xunity_sync.py` | `30,160` | — | `LF_only` (`crlf=0, lf=754, bare_cr=0`) |
| `misora.py` | `1,160,475` | — | `CRLF` (`crlf=25095, lf=0, bare_cr=0`) |
| `tests/test_stab_w1_07_xuat_norm_escape_index.py` | `16,469` | — | `CRLF` (`crlf=329, lf=0, bare_cr=0`) |
| `AGENTS.md` | `5,313` | `<= 6,144` | `LF_only` (`crlf=0, lf=46, bare_cr=0`) |
| `PROJECT_STATE.md` | `6,163` | `<= 15,360` | `CRLF` (`crlf=59, lf=0, bare_cr=0`) |
| `docs/project/OPEN_ISSUES.md` | `44,341` | — | `CRLF` (`crlf=227, lf=0, bare_cr=0`) |
| `CHANGELOG.md` | `164,678` | — | `LF_only` (`crlf=0, lf=871, bare_cr=0`) |

*(Re-verify final byte sizes and EOLs after Section 6 placeholder resolution prior to Commit 1.)*

### 5.3 Unified Diffs (All 8 Commit-1 Files)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index 96940b8..885bd37 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.9` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, `1.4.15.9`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.10` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, `1.4.15.9`, `1.4.15.10`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index c2c50e8..21c75d0 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,19 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.10] — <TBD_YYYY_MM_DD> (STAB-W1-07 — Internal Stabilization Patch, NOT a Public Release)
+- **Escape Parity & Both-Sides 2-Tier XUAT Key Normalization (`MAP-063` — `core/xunity_sync.py`, `misora.py`):**
+  - Updated `escape_xuat_value()` to preserve backslash parity before real newlines and odd-backslash literal `n`, preventing lost newlines on `"foo\\\nbar"` and spurious newlines on `r"foo\nbar"` while maintaining exact round-trip parity across `unescape_xuat_value()`'s range (`test_p3_s22` / `test_p3_s10` compatible).
+  - Added backward-compatible `norm_key_stripped: Optional[str] = None` on `BatchSyncTarget` and updated `MisoraApp._build_xuat_batch_targets()` plus `XUnitySyncManager.batch_sync()`, `preview_matches()`, and `find_and_update()` (via function-scope lazy import of `normalize_xuat_key`) to match Tier 1 (`strip_ngui=False`, unescaping `\=`) first and fall back to Tier 2 (`strip_ngui=True`) only on Tier-1 miss without false C1/C3 conflicts.
+- **Protected Legacy `find_and_update()` Hardening (`MAP-022` — `core/xunity_sync.py`):**
+  - Preserved `find_and_update()` signature (`DEC-20`), switched backups to `_default_backup_path()` (`.txt`-preserving, microsecond + counter collision-safe for both `backup_dir=None` and explicit `backup_dir`), excluded `.bak_*` and non-dictionary files via `_is_excluded_xuat_file()`, and logged/recorded unreadable or decode-failing files via `_logger.warning` and `self.last_scan_errors`.
+- **`core/xuat_index.py` Verification & Closure (`MAP-038` — zero code changes required):**
+  - Verified UTF-8 / UTF-16 LE / UTF-16 BE BOM stripping before line-1 key indexing, deterministic `str.casefold` walk + line-number duplicate precedence, `skipped_files` accounting, and existing UI `Skipped: N` surfacing in `_poll_xuat_index_queue()` and `ImportFromXUATDialog._populate_rows()`.
+- **Regression Tests & Governance (`tests/test_stab_w1_07_xuat_norm_escape_index.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_07_xuat_norm_escape_index.py` (`<TBD_NEW_TESTS>` zero-GDI tests covering `MAP-063`, `MAP-022`, and `MAP-038`).
+  - Updated `__init__.__version__` (`1.4.15.10`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-08`), and `docs/project/OPEN_ISSUES.md` (`MAP-022`, `MAP-038`, `MAP-063` resolved).
+- **Verification:** `countTestCases() == <TBD_TOTAL_DISCOVERED>`; targeted 7-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` in `<TBD_NEW_SECS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>` in `<TBD_REG_SECS>`); monolithic `unittest discover -s tests` `<TBD_MONOLITHIC_SUMMARY>`.
+
 ## [1.4.15.9] — 2026-12-01 (STAB-W1-06 — Internal Stabilization Patch, NOT a Public Release)
 - **Mixed-EOL ASCII Line Splitter (`MAP-024` — `core/text_encoding.py`, `core/xuat_index.py`):**
   - Added `split_lines_preserve_eol(text: str) -> List[Tuple[str, str]]` splitting strictly on ASCII `\r\n`/`\r`/`\n` without splitting Unicode separators (`U+2028`/`U+2029`/`U+0085`), without emitting a spurious trailing `("", "")` pair on strings ending with an EOL, and returning `[]` for `""`.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index a9c04f8..cb06c07 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-01 `STAB-W1-06` (`MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037`) on `v1.4.15.9` (base HEAD `82b15a99829f83463ce59aaff0e2afae5e25873d`; post-STAB-W1-06)<br>
+**Last reconciled:** <TBD_YYYY_MM_DD> `STAB-W1-07` (`MAP-022`, `MAP-038`, `MAP-063`) on `v1.4.15.10` (base HEAD `d487831c2f0163889616b466c62cc8540c72fb44`; post-STAB-W1-07)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.9` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.10` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-06 on `v1.4.15.9`)
+## 2. Verification baseline (STAB-W1-07 on `v1.4.15.10`)
 
-`579` discovered test methods (`countTestCases() == 579`, `+7` in `test_stab_w1_06_xuat_mixed_eol_safety`, `0` GDI handles): targeted 8-suite gate `52/52 OK` (`7/7` in `0.195s` + `45/45` in `88.764s`); monolithic `unittest discover -s tests` cleared `573` tests (`533 PASS + 35 SKIP + 3 FAIL + 2 ERROR`, `0` `Tcl_AsyncDelete`, `0` new regressions) before hitting Windows GDI `Fail to create pixmap with Tk_GetPixmap` on trailing `test_v15_s11e_polish_splash_menu_tooltips` (which passed `9/9 OK` in `33.865s` standalone). `MAP-023`, `MAP-024`, `MAP-033`, `MAP-034`, `MAP-037` resolved across `core/text_encoding.py`, `core/xuat_index.py`, `core/xunity_sync.py`, and `core/xuat_cleanup.py`.
+`<TBD_TOTAL_DISCOVERED>` discovered test methods (`countTestCases() == <TBD_TOTAL_DISCOVERED>`, `+<TBD_NEW_TESTS>` in `test_stab_w1_07_xuat_norm_escape_index`, `0` GDI handles): targeted 7-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` in `<TBD_NEW_SECS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>` in `<TBD_REG_SECS>`); monolithic `unittest discover -s tests` `<TBD_MONOLITHIC_SUMMARY>`. `MAP-022`, `MAP-063` resolved in `core/xunity_sync.py` and `misora.py`; `MAP-038` verified and closed in `core/xuat_index.py`.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 579 |
-| Targeted 8-suite gate | `52/52 OK` (`7/7` + `45/45`) |
-| Monolithic `discover` | `573` cleared (`Fail to create pixmap with Tk_GetPixmap` GDI ceiling on trailing `test_v15_s11e`, `9/9 OK` standalone) |
+| Total discovered (`countTestCases()`) | <TBD_TOTAL_DISCOVERED> |
+| Targeted 7-suite gate | `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>`) |
+| Monolithic `discover` | <TBD_MONOLITHIC_TABLE> |
 
-**579 is the total discovered count, not 579 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**<TBD_TOTAL_DISCOVERED> is the total discovered count, not <TBD_TOTAL_DISCOVERED> passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-07` (`MAP-022`, `MAP-038`, `MAP-063` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-08` (`MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061`, `STAB-EXTRA-02` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index 766e333..905a1cb 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.9"
+__version__ = "1.4.15.10"
diff --git a/core/xunity_sync.py b/core/xunity_sync.py
index 4ccc301..b7dd589 100644
--- a/core/xunity_sync.py
+++ b/core/xunity_sync.py
@@ -7,6 +7,7 @@ Strictly preserves BOM, line endings, key whitespace, and escapes newlines in va
 """
 from __future__ import annotations
 
+import logging
 import os
 import re
 import shutil
@@ -16,9 +17,11 @@ from datetime import datetime
 from pathlib import Path
 from typing import Callable, Dict, Iterable, List, Optional, Set, Tuple, Union
 
-from .story_ast import norm_search
 from .text_encoding import detect_encoding_and_decode, encode_with_metadata, split_lines_preserve_eol, write_atomic_encoded
 
+_logger = logging.getLogger(__name__)
+_ESCAPE_NL_PARITY_RE = re.compile(r"(\\*)(\r\n|\r|\n|n)")
+
 
 @dataclass
 class SyncMatch:
@@ -40,6 +43,7 @@ class BatchSyncTarget:
     norm_key: str
     new_english: str
     box_index: int
+    norm_key_stripped: Optional[str] = None
 
 
 @dataclass
@@ -163,9 +167,23 @@ def split_xuat_line(line: str) -> Optional[Tuple[str, str]]:
 def escape_xuat_value(val: str) -> str:
     """
     Escape real newlines in translated values so each translation remains
-    strictly on a single physical dictionary line.
+    strictly on a single physical dictionary line, preserving odd/even backslash
+    parity compatible with unescape_xuat_value().
     """
-    return val.replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n")
+    if not val:
+        return val
+
+    def _repl(m: re.Match) -> str:
+        bs, tok = m.group(1), m.group(2)
+        if tok == "n":
+            if len(bs) % 2 == 1:
+                return bs + "\\n"
+            return m.group(0)
+        if len(bs) % 2 == 1:
+            return bs + "\\\\n"
+        return bs + "\\n"
+
+    return _ESCAPE_NL_PARITY_RE.sub(_repl, val)
 
 
 class XUnitySyncManager:
@@ -178,6 +196,7 @@ class XUnitySyncManager:
         self.project_root = Path(project_root) if project_root else None
         # Cache of immutable Japanese source keys per box uid / identity
         self.jp_source_cache: Dict[int, str] = {}
+        self.last_scan_errors: List[Tuple[str, str]] = []
 
     def register_jp_key(self, box_uid: Optional[int], jp_text: str) -> None:
         """Register an immutable Japanese source key for a box to prevent English overwrite."""
@@ -219,30 +238,45 @@ class XUnitySyncManager:
     ) -> List[SyncMatch]:
         """
         Preview matching lines across search_roots without writing any changes to disk.
-        Flags duplicate or conflicting translations for user inspection.
+        Uses Tier-1 (strip_ngui=False) matching first, falling back to Tier-2 (strip_ngui=True)
+        only when Tier-1 has zero matches. Flags duplicate or conflicting translations.
         """
+        self.last_scan_errors = []
         if not japanese_key:
             return []
 
-        norm_target = norm_search(japanese_key)
-        matches: List[SyncMatch] = []
-        seen_translations: Set[str] = set()
+        from .xuat_index import _is_excluded_xuat_file, normalize_xuat_key
+
+        t1_target = normalize_xuat_key(japanese_key, strip_ngui=False)
+        t2_target = normalize_xuat_key(japanese_key, strip_ngui=True)
+        if not t1_target and not t2_target:
+            return []
+
+        tier1_matches: List[SyncMatch] = []
+        tier2_matches: List[SyncMatch] = []
+        seen_paths: Set[str] = set()
 
         for root in search_roots:
             root = Path(root)
             if not root.exists():
                 continue
 
-            txt_files = list(root.rglob("*.txt")) if root.is_dir() else [root]
+            txt_files = sorted(root.rglob("*.txt")) if root.is_dir() else [root]
             for tf in txt_files:
-                if tf.name.endswith((".missing.txt", ".report.txt", "_SUMMARY.txt", "_warnings.txt")):
+                if tf.suffix.lower() != ".txt" or _is_excluded_xuat_file(tf):
+                    continue
+                tf_norm = _normcase_path(tf)
+                if tf_norm in seen_paths:
                     continue
+                seen_paths.add(tf_norm)
 
                 try:
                     raw_bytes = tf.read_bytes()
                     decoded = detect_encoding_and_decode(raw_bytes)
                     text = decoded.text
-                except Exception:
+                except Exception as exc:
+                    _logger.warning("Skipping unreadable/undecodable XUAT file %s: %s", tf, exc)
+                    self.last_scan_errors.append((str(tf), str(exc)))
                     continue
 
                 for idx, (line, _eol) in enumerate(split_lines_preserve_eol(text), 1):
@@ -250,19 +284,37 @@ class XUnitySyncManager:
                     if not pair:
                         continue
                     k_part, v_part = pair
-                    if norm_search(k_part) == norm_target:
-                        is_conf = (bool(seen_translations) and v_part not in seen_translations)
-                        seen_translations.add(v_part)
-                        m = SyncMatch(
-                            file_path=tf,
-                            line_number=idx,
-                            raw_key=k_part,
-                            old_translation=v_part,
-                            new_translation="",
-                            success=False,
-                            is_conflict=is_conf
+                    if t1_target and normalize_xuat_key(k_part, strip_ngui=False) == t1_target:
+                        tier1_matches.append(
+                            SyncMatch(
+                                file_path=tf,
+                                line_number=idx,
+                                raw_key=k_part,
+                                old_translation=v_part,
+                                new_translation="",
+                                success=False,
+                                is_conflict=False,
+                            )
+                        )
+                    elif t2_target and normalize_xuat_key(k_part, strip_ngui=True) == t2_target:
+                        tier2_matches.append(
+                            SyncMatch(
+                                file_path=tf,
+                                line_number=idx,
+                                raw_key=k_part,
+                                old_translation=v_part,
+                                new_translation="",
+                                success=False,
+                                is_conflict=False,
+                            )
                         )
-                        matches.append(m)
+
+        matches = tier1_matches if tier1_matches else tier2_matches
+        seen_translations: Set[str] = set()
+        for m in matches:
+            if seen_translations and m.old_translation not in seen_translations:
+                m.is_conflict = True
+            seen_translations.add(m.old_translation)
 
         if len(seen_translations) > 1:
             for m in matches:
@@ -280,77 +332,101 @@ class XUnitySyncManager:
     ) -> List[SyncMatch]:
         """
         Search for matching translation entries and update them with atomic write.
-        Strictly preserves BOM, CRLF/LF line endings, key whitespace, and escapes newlines.
+        Protected legacy API (DEC-20): preserves signature, BOM, mixed CRLF/LF/CR endings,
+        key whitespace, collision-safe .txt-preserving backup naming, Tier-1-then-Tier-2
+        normalization parity, and unreadable-file reporting via logging & last_scan_errors.
         """
+        self.last_scan_errors = []
         if not japanese_key:
             return []
 
-        norm_target = norm_search(japanese_key)
-        matches: List[SyncMatch] = []
+        from .xuat_index import _is_excluded_xuat_file, normalize_xuat_key
+
+        t1_target = normalize_xuat_key(japanese_key, strip_ngui=False)
+        t2_target = normalize_xuat_key(japanese_key, strip_ngui=True)
+        if not t1_target and not t2_target:
+            return []
+
         escaped_new_val = escape_xuat_value(new_english_text)
+        seen_paths: Set[str] = set()
+        tier1_files: List[Tuple[Path, object, List[Tuple[str, str]], List[Tuple[int, str, str]]]] = []
+        tier2_files: List[Tuple[Path, object, List[Tuple[str, str]], List[Tuple[int, str, str]]]] = []
 
         for root in search_roots:
             root = Path(root)
             if not root.exists():
                 continue
 
-            txt_files = list(root.rglob("*.txt")) if root.is_dir() else [root]
+            txt_files = sorted(root.rglob("*.txt")) if root.is_dir() else [root]
             for tf in txt_files:
-                if tf.name.endswith((".missing.txt", ".report.txt", "_SUMMARY.txt", "_warnings.txt")):
+                if tf.suffix.lower() != ".txt" or _is_excluded_xuat_file(tf):
                     continue
+                tf_norm = _normcase_path(tf)
+                if tf_norm in seen_paths:
+                    continue
+                seen_paths.add(tf_norm)
 
                 try:
                     raw_bytes = tf.read_bytes()
                     decoded = detect_encoding_and_decode(raw_bytes)
                     text = decoded.text
-                except Exception:
+                except Exception as exc:
+                    _logger.warning("Skipping unreadable/undecodable XUAT file %s: %s", tf, exc)
+                    self.last_scan_errors.append((str(tf), str(exc)))
                     continue
 
-                # Preserve per-line native line endings (including mixed CRLF/LF/CR)
                 line_pairs = split_lines_preserve_eol(text)
-                file_modified = False
-                new_pairs: List[Tuple[str, str]] = []
+                t1_hits: List[Tuple[int, str, str]] = []
+                t2_hits: List[Tuple[int, str, str]] = []
 
-                for idx, (line, orig_eol) in enumerate(line_pairs, 1):
+                for idx, (line, _orig_eol) in enumerate(line_pairs):
                     pair = split_xuat_line(line)
-                    if pair:
-                        k_part, v_part = pair
-                        if norm_search(k_part) == norm_target:
-                            m = SyncMatch(
-                                file_path=tf,
-                                line_number=idx,
-                                raw_key=k_part,
-                                old_translation=v_part,
-                                new_translation=escaped_new_val,
-                                success=True
-                            )
-                            # Preserve exact key whitespace, escape value newlines
-                            line = f"{k_part}={escaped_new_val}"
-                            file_modified = True
-                            matches.append(m)
-                    new_pairs.append((line, orig_eol))
-
-                if file_modified:
-                    if backup:
-                        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
-                        if backup_dir is not None:
-                            bd = Path(backup_dir)
-                            bd.mkdir(parents=True, exist_ok=True)
-                            bak_path = bd / f"{tf.stem}.bak_{ts}{tf.suffix}"
-                        else:
-                            bak_path = tf.with_suffix(f".bak_{ts}")
-                        shutil.copy2(tf, bak_path)
-
-                    # Reassemble with preserved BOM, encoding, and per-line endings via atomic write (BUG-26)
-                    updated_text = "".join(f"{line}{eol}" for line, eol in new_pairs)
-                    write_nl = _select_write_newline(new_pairs, decoded.newline)
-                    write_atomic_encoded(
-                        tf,
-                        updated_text,
-                        encoding=decoded.encoding,
-                        has_bom=decoded.has_bom,
-                        newline=write_nl,
+                    if not pair:
+                        continue
+                    k_part, v_part = pair
+                    if t1_target and normalize_xuat_key(k_part, strip_ngui=False) == t1_target:
+                        t1_hits.append((idx, k_part, v_part))
+                    elif t2_target and normalize_xuat_key(k_part, strip_ngui=True) == t2_target:
+                        t2_hits.append((idx, k_part, v_part))
+
+                if t1_hits:
+                    tier1_files.append((tf, decoded, line_pairs, t1_hits))
+                elif t2_hits:
+                    tier2_files.append((tf, decoded, line_pairs, t2_hits))
+
+        selected_files = tier1_files if tier1_files else tier2_files
+        matches: List[SyncMatch] = []
+
+        for tf, decoded, line_pairs, hits in selected_files:
+            new_pairs = list(line_pairs)
+            for idx, k_part, v_part in hits:
+                _old_line, orig_eol = new_pairs[idx]
+                new_pairs[idx] = (f"{k_part}={escaped_new_val}", orig_eol)
+                matches.append(
+                    SyncMatch(
+                        file_path=tf,
+                        line_number=idx + 1,
+                        raw_key=k_part,
+                        old_translation=v_part,
+                        new_translation=escaped_new_val,
+                        success=True,
                     )
+                )
+
+            if backup:
+                target_backup_dir = Path(backup_dir) if backup_dir is not None else tf.parent
+                bak_path = _default_backup_path(tf, target_backup_dir, "bak")
+                shutil.copy2(tf, bak_path)
+
+            updated_text = "".join(f"{line}{eol}" for line, eol in new_pairs)
+            write_nl = _select_write_newline(new_pairs, decoded.newline)
+            write_atomic_encoded(
+                tf,
+                updated_text,
+                encoding=decoded.encoding,
+                has_bom=decoded.has_bom,
+                newline=write_nl,
+            )
 
         return matches
 
@@ -368,8 +444,10 @@ class XUnitySyncManager:
         """
         Bounded single-pass batched XUAT sync (O(F + E + B + M)).
         Validates roots strictly to Translation\\en\\Text, streams Stage 1+2 retaining
-        snapshots ONLY for matched files, runs single-batched conflict confirmation (C1..C4),
-        checks pre-write stat freshness, and writes each modified file atomically once.
+        snapshots ONLY for matched files using 2-tier normalization (Tier-1 strip_ngui=False
+        first, Tier-2 strip_ngui=True fallback on miss), runs single-batched conflict
+        confirmation (C1..C4), checks pre-write stat freshness, and writes each modified
+        file atomically once.
         """
         t0 = time.perf_counter()
         result = BatchSyncResult()
@@ -379,40 +457,47 @@ class XUnitySyncManager:
             return result
 
         # Function-scope lazy imports avoid top-level circular dependency with core.xuat_index
+        from .xuat_index import normalize_xuat_key
         if resolve_roots_fn is None:
             from .xuat_index import resolve_xuat_text_roots as resolve_roots_fn
         if is_excluded_fn is None:
             from .xuat_index import _is_excluded_xuat_file as is_excluded_fn
 
-        valid_targets: List[BatchSyncTarget] = []
+        prepared_targets: List[Tuple[BatchSyncTarget, str, str]] = []
         for t in targets:
-            if not t.jp_key or not t.norm_key:
+            t1 = normalize_xuat_key(t.jp_key, strip_ngui=False) or t.norm_key
+            t2 = (
+                t.norm_key_stripped
+                if t.norm_key_stripped is not None
+                else normalize_xuat_key(t.jp_key, strip_ngui=True)
+            )
+            if not t.jp_key or not t1:
                 result.unmatched_tokens.add(t.target_token)
             else:
-                valid_targets.append(t)
+                prepared_targets.append((t, t1, t2))
 
-        if not valid_targets or not search_roots:
-            for t in valid_targets:
+        if not prepared_targets or not search_roots:
+            for t, _t1, _t2 in prepared_targets:
                 result.unmatched_tokens.add(t.target_token)
             result.elapsed_seconds = time.perf_counter() - t0
             return result
 
         validated_roots = resolve_roots_fn(search_roots)
         if not validated_roots:
-            for t in valid_targets:
+            for t, _t1, _t2 in prepared_targets:
                 result.unmatched_tokens.add(t.target_token)
             result.elapsed_seconds = time.perf_counter() - t0
             return result
 
-        target_map: Dict[str, List[BatchSyncTarget]] = {}
-        for t in valid_targets:
-            target_map.setdefault(t.norm_key, []).append(t)
+        tier1_wanted: Set[str] = {t1 for _t, t1, _t2 in prepared_targets}
+        tier2_wanted: Set[str] = {t2 for _t, _t1, t2 in prepared_targets if t2}
 
         # Stage 1+2: Streamed single-pass scan & match (retain snapshot ONLY for matched files)
         seen_paths: Set[str] = set()
         matched_snapshots: Dict[str, FileSnapshot] = {}
         canonical_paths: Dict[str, Path] = {}
-        matches_by_key: Dict[str, List[BatchMatchRecord]] = {}
+        tier1_hits: Dict[str, List[BatchMatchRecord]] = {}
+        tier2_hits: Dict[str, List[BatchMatchRecord]] = {}
 
         def _scan_file(tf: Path) -> None:
             if tf.suffix.lower() != ".txt":
@@ -443,16 +528,28 @@ class XUnitySyncManager:
                 if not pair:
                     continue
                 k_part, v_part = pair
-                nk = norm_search(k_part)
-                if nk in target_map:
+                nk1 = normalize_xuat_key(k_part, strip_ngui=False)
+                nk2 = normalize_xuat_key(k_part, strip_ngui=True)
+                if nk1 in tier1_wanted:
+                    file_had_match = True
+                    tier1_hits.setdefault(nk1, []).append(
+                        BatchMatchRecord(
+                            file_path=tf,
+                            line_index=idx,
+                            raw_key=k_part,
+                            old_value=v_part,
+                            norm_key=nk1,
+                        )
+                    )
+                if nk2 and nk2 in tier2_wanted:
                     file_had_match = True
-                    matches_by_key.setdefault(nk, []).append(
+                    tier2_hits.setdefault(nk2, []).append(
                         BatchMatchRecord(
                             file_path=tf,
                             line_index=idx,
                             raw_key=k_part,
                             old_value=v_part,
-                            norm_key=nk,
+                            norm_key=nk2,
                         )
                     )
 
@@ -483,72 +580,105 @@ class XUnitySyncManager:
                     if fname.lower().endswith(".txt"):
                         _scan_file(dp / fname)
 
-        # Any target with zero matches in the tree is unmatched
-        for nk, group_targets in target_map.items():
-            if nk not in matches_by_key:
-                for t in group_targets:
-                    result.unmatched_tokens.add(t.target_token)
+        # Resolve 2-tier matching per target: Tier-1 first, Tier-2 only when Tier-1 misses
+        GroupKey = Tuple[str, str]
+        target_map: Dict[GroupKey, List[BatchSyncTarget]] = {}
+        matches_by_key: Dict[GroupKey, List[BatchMatchRecord]] = {}
+        tier1_claimed_lines: Set[Tuple[str, int]] = set()
+        tier2_pending: List[Tuple[BatchSyncTarget, str]] = []
+
+        for t, t1, t2 in prepared_targets:
+            t1_recs = tier1_hits.get(t1)
+            if t1_recs:
+                gk = ("t1", t1)
+                target_map.setdefault(gk, []).append(t)
+                if gk not in matches_by_key:
+                    matches_by_key[gk] = list(t1_recs)
+                    for m in t1_recs:
+                        tier1_claimed_lines.add((_normcase_path(m.file_path), m.line_index))
+            else:
+                tier2_pending.append((t, t2))
+
+        for t, t2 in tier2_pending:
+            t2_recs = [
+                m for m in tier2_hits.get(t2, ())
+                if (_normcase_path(m.file_path), m.line_index) not in tier1_claimed_lines
+            ]
+            if t2_recs:
+                gk = ("t2", t2)
+                target_map.setdefault(gk, []).append(t)
+                if gk not in matches_by_key:
+                    matches_by_key[gk] = t2_recs
+            else:
+                result.unmatched_tokens.add(t.target_token)
 
-        active_keys: Set[str] = set(matches_by_key.keys())
+        active_keys: Set[GroupKey] = set(matches_by_key.keys())
         if not active_keys:
             result.elapsed_seconds = time.perf_counter() - t0
             return result
 
         # Stage 3: Conflict detection (C3 Same-JP/Diff-EN -> C1 batched -> C2/C4)
         # Pass 3a: C3 (Same-JP / Different-EN in same save batch — explicit skip, no prompt)
-        for nk in list(active_keys):
-            group_targets = target_map[nk]
+        for gk in list(active_keys):
+            group_targets = target_map[gk]
             escaped_vals = {escape_xuat_value(t.new_english) for t in group_targets}
             if len(escaped_vals) > 1:
                 result.c3_conflict_keys.append(group_targets[0].jp_key)
                 for t in group_targets:
                     result.conflict_skipped_tokens.add(t.target_token)
-                active_keys.discard(nk)
+                active_keys.discard(gk)
 
         # Pass 3b: Collect ALL remaining C1 differing old_value groups across the batch
-        c1_conflicts: List[BatchConflictItem] = []
-        for nk in sorted(active_keys):
-            key_matches = matches_by_key[nk]
+        c1_conflicts: List[Tuple[GroupKey, BatchConflictItem]] = []
+        for gk in sorted(active_keys):
+            key_matches = matches_by_key[gk]
             old_vals = list(dict.fromkeys(m.old_value for m in key_matches))
             if len(old_vals) > 1:
-                rep = target_map[nk][0]
+                rep = target_map[gk][0]
                 c1_conflicts.append(
-                    BatchConflictItem(
-                        norm_key=nk,
-                        jp_key=rep.jp_key,
-                        new_english=rep.new_english,
-                        old_values=old_vals,
-                        matched_files=sorted({m.file_path.name for m in key_matches}),
+                    (
+                        gk,
+                        BatchConflictItem(
+                            norm_key=gk[1],
+                            jp_key=rep.jp_key,
+                            new_english=rep.new_english,
+                            old_values=old_vals,
+                            matched_files=sorted({m.file_path.name for m in key_matches}),
+                        ),
                     )
                 )
 
         # Pass 3c: Single batched C1 conflict callback (at most ONCE per batch_sync call)
         if c1_conflicts:
-            accepted = bool(conflict_callback(c1_conflicts)) if conflict_callback is not None else False
+            accepted = (
+                bool(conflict_callback([item for _gk, item in c1_conflicts]))
+                if conflict_callback is not None
+                else False
+            )
             if not accepted:
-                for item in c1_conflicts:
+                for gk, item in c1_conflicts:
                     result.c1_declined_keys.append(item.jp_key)
-                    for t in target_map[item.norm_key]:
+                    for t in target_map[gk]:
                         result.conflict_skipped_tokens.add(t.target_token)
-                    active_keys.discard(item.norm_key)
+                    active_keys.discard(gk)
 
         if not active_keys:
             result.elapsed_seconds = time.perf_counter() - t0
             return result
 
         # Group remaining active matches by file and map tokens <-> matched files
-        matches_by_file: Dict[str, List[BatchMatchRecord]] = {}
+        matches_by_file: Dict[str, List[Tuple[GroupKey, BatchMatchRecord]]] = {}
         tokens_by_file: Dict[str, Set[str]] = {}
         files_by_token: Dict[str, Set[str]] = {}
         active_tokens: Set[str] = set()
 
-        for nk in active_keys:
-            group_targets = target_map[nk]
+        for gk in active_keys:
+            group_targets = target_map[gk]
             toks = {t.target_token for t in group_targets}
             active_tokens.update(toks)
-            for m in matches_by_key[nk]:
+            for m in matches_by_key[gk]:
                 tf_norm = _normcase_path(m.file_path)
-                matches_by_file.setdefault(tf_norm, []).append(m)
+                matches_by_file.setdefault(tf_norm, []).append((gk, m))
                 tokens_by_file.setdefault(tf_norm, set()).update(toks)
                 for tok in toks:
                     files_by_token.setdefault(tok, set()).add(tf_norm)
@@ -583,9 +713,9 @@ class XUnitySyncManager:
             snap = matched_snapshots[tf_norm]
             line_pairs = split_lines_preserve_eol(snap.decoded_text)
 
-            for m in file_matches:
-                # All targets in target_map[m.norm_key] agree on escaped new_english (Pass 3a C3 checked)
-                escaped_val = escape_xuat_value(target_map[m.norm_key][0].new_english)
+            for gk, m in file_matches:
+                # All targets in target_map[gk] agree on escaped new_english (Pass 3a C3 checked)
+                escaped_val = escape_xuat_value(target_map[gk][0].new_english)
                 _old_line, orig_eol = line_pairs[m.line_index]
                 line_pairs[m.line_index] = (f"{m.raw_key}={escaped_val}", orig_eol)
 
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index d02b368..d185b33 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -164,7 +164,7 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-019** | P4 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:21800-21802` | `_on_apply_import` clears `_xuat_cleanup_dialog = None` even if `_on_close()` fails. |
 | **MAP-020** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:204-205, 300-303` | Source bundle fingerprint is captured at save start, not file open; external edits while open are overwritten on save (`DEC-18` Option B1). |
 | **MAP-021** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:161-172` | `_get_raw_bytes` `b""` fallback can make non-target SHA-256 verification vacuous. |
-| **MAP-022** | P4 (test-only) | `SOURCE-OBSERVED` | `core/xunity_sync.py:262-331, 406-422` | Confirmed test-only API (`P4` parity, protected per `DEC-20`). Legacy `find_and_update` skips unreadable XUAT files silently (`except: continue`), drops `.txt` on backup, and can collide within 1 second. |
+| **MAP-022** | P4 (test-only) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `<TBD_YYYY_MM_DD>`) | `core/xunity_sync.py:XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches, _default_backup_path` | **RESOLVED:** Preserved protected `find_and_update()` signature (`DEC-20`), switched backups to `_default_backup_path()` (`.txt`-preserving, microsecond + counter collision-safe), excluded `.bak_*` via `_is_excluded_xuat_file`, and logged/recorded unreadable files via `_logger.warning` + `last_scan_errors`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`, 0 GDI handles). |
 | **MAP-023** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Moved `report.rolled_back_files.append(src_path)` inside `try:` after rollback restore succeeds; failed restores append only to `report.errors`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`, 0 GDI handles). |
 | **MAP-024** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/text_encoding.py:split_lines_preserve_eol`, `core/xuat_index.py:build_xuat_index` | **RESOLVED:** Added strict ASCII CRLF/CR/LF `split_lines_preserve_eol()` helper (no U+2028/U+2029 split, zero spurious trailing pair) and replaced `decoded.text.split(nl)` in `build_xuat_index()`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-025** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:679-710`, `misora.py:9783-9786, 11105, 11437, 11662` | `F-GPT-07` provenance gap: `clone_boxes` (`core/story_ast.py:942-963`) is test-only (zero production callers, protected per `DEC-20`); live provenance path is `insert_box` / `_records_from_snapshot` (`core/story_ast.py:679-710`) + `misora.py` callers where inserted boxes get fresh UIDs with current text registered as JP key. |
@@ -180,11 +180,11 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-035** | P4 | `SOURCE-OBSERVED` | `core/story_ast.py:317` | `Box.__deepcopy__` raises `TypeError` by design (`BoxSnapshot` used, preserved per `AGENTS.md §3`); close via 1 isolation guard test. |
 | **MAP-036** | P2-low | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-05` `2026-12-01`) | `core/story_ast.py:Box.voice_record, _rebuild_boxes, _get_box_owned_record_indices, _get_box_record_span, set_box_kind, insert_box, replace_box, delete_boxes, move_box` | **RESOLVED:** Added `Box.voice_record` projection in `_rebuild_boxes()`, non-contiguous `_get_box_owned_record_indices()`, and active `voice_record` lookup in `_get_box_record_span()` (eliminating the single-step `break` bug); aligned all 5 callers (`delete_boxes`, `replace_box`, `move_box`, `insert_box`, `set_box_kind`) so intervening staging commands (`face`, `bgm`, `se`) are never deleted, overwritten, or moved. Verified by `test_stab_w1_05_ast_voice_span` (`7/7 PASS`, 0 GDI handles). |
 | **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:is_xuat_file_meaningfully_empty, execute_cleanup, delete_empty_xuat_files` | **RESOLVED:** Replaced `text.split(nl)` / `re.split` in both `Path` and `str` branches of `is_xuat_file_meaningfully_empty()` with `split_lines_preserve_eol()`, preventing false-empty detection on mixed-EOL files (`# comment\nJP=EN\r\n` -> `False`) while keeping `delete_empty_xuat_files()` confirmation-gated. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
-| **MAP-038** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_index.py` | XUAT index build error-swallowing / duplicate-key / BOM edge cases. |
+| **MAP-038** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `<TBD_YYYY_MM_DD>`) | `core/xuat_index.py:build_xuat_index, XuatIndex.lookup_candidates`, `misora.py:_poll_xuat_index_queue, ImportFromXUATDialog._populate_rows` | **RESOLVED (verification closure):** Confirmed UTF-8/UTF-16 LE/BE BOM stripping before line-1 key parsing, deterministic `str.casefold` walk + line-number duplicate precedence, `skipped_files` accounting (`files_scanned == len(files_indexed) + len(skipped_files)`), and UI surfacing of `Skipped: N`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
 | **MAP-039** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:16260-16367` | `close_file` / `close_all_files` edge cases when active file is removed from disk before close/switch. |
 | **MAP-060** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13855-13874` (`13866`/`13868`) | **`_clearable_xuat_sets` ineligible/orphan clearing (`DEC-19` Option C1):** Lines `13866` and `13868` fold `ineligible_uids` / `ineligible_indices` into `clearable_uids` / `clearable_indices` without user feedback. Note (`CHANGELOG.md` L79, `### S11b2 (v1.4.12)`): `"Updated on_save() and _save_document_entry() to clear ONLY (succeeded | unmatched) | ineligible/orphan targets across _modified_boxes, _modified_box_uids, and entry[\"modified_box_uids\"] (fixing the premature entry[\"modified_box_uids\"] = set() clear before XUAT sync in _save_document_entry(), and fixing index-vs-UID mapping without swapped tuple unpacking)."` |
 | **MAP-061** | P3 | `SOURCE-OBSERVED` | `misora.py:2585-2628` | `_on_app_exit` flush-failure abort is `AGENTS.md §6` compliant; optional UX log only. |
-| **MAP-063** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:149-154, 424-430` | `escape_xuat_value` (`149-154`) and `batch_sync` (`424-430`) key normalization drift vs `XuatIndex` (escaped `\=` and NGUI tags). |
+| **MAP-063** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `<TBD_YYYY_MM_DD>`) | `core/xunity_sync.py:escape_xuat_value, BatchSyncTarget, XUnitySyncManager.batch_sync, XUnitySyncManager.preview_matches, XUnitySyncManager.find_and_update`, `misora.py:MisoraApp._build_xuat_batch_targets` | **RESOLVED:** Added backslash-parity newline/literal-`n` escaping in `escape_xuat_value()` compatible with `unescape_xuat_value()`, added optional `BatchSyncTarget.norm_key_stripped`, and aligned 2-tier normalization (`strip_ngui=False` Tier 1 first, `strip_ngui=True` Tier 2 fallback on miss) across `MisoraApp._build_xuat_batch_targets()` and `core/xunity_sync.py` via function-scope lazy import of `normalize_xuat_key` (preserving bidirectional circular-import safety). Verified by `test_stab_w1_07_xuat_norm_escape_index` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
 | **MAP-064** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-04` `2026-12-01`) | `core/story_ast.py:escape_arg, unescape_arg, from_v2_text` | **RESOLVED:** Added collision-free `\e` empty-string sentinel in `escape_arg()`/`unescape_arg()`, switched `from_v2_text()` to strict ASCII line splitting (`\r\n`/`\n`/`\r`) with exact empty-line (`l == ""`) argument delimiter so empty strings, Unicode whitespace-only args, and `\x1c-\x1f` control chars round-trip losslessly while preserving DEF-01 binary `" "`. Verified by `test_stab_w1_04_v2_empty_and_inject_contract` (`7/7 PASS`). |
 | **MAP-065** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-03` `2026-12-01`) | `misora.py:_commit_speaker_edit` | **RESOLVED:** `_commit_speaker_edit` mutates first via `inject_box(..., seg_texts=...)`, re-resolves box by `_get_box_uid`, records `BoxEditDelta` with clean/XUAT `old_seg_texts`/`new_seg_texts` (or `DocumentRecordsDelta` on merge) ONLY after mutation succeeds, rolls back `saved_records` on failure, and releases Speaker Pin only after both mutation and journal record succeed. Verified by `test_stab_w1_03_speaker_paste_undo` (`6/6 PASS`). |
 
diff --git a/misora.py b/misora.py
index a7cc747..fa52c3c 100644
--- a/misora.py
+++ b/misora.py
@@ -13999,14 +13999,17 @@ class MisoraApp(tk.Tk):
             if b_idx >= 0:
                 meta["token_to_indices"].setdefault(token, set()).add(b_idx)
 
+            norm_exact = normalize_xuat_key(orig_key, strip_ngui=False)
+            norm_stripped = normalize_xuat_key(orig_key, strip_ngui=True)
             targets.append(
                 BatchSyncTarget(
                     target_token=token,
                     box_uid=b_uid,
                     jp_key=orig_key,
-                    norm_key=norm_search(orig_key),
+                    norm_key=norm_exact,
                     new_english=box_obj.clean_text,
                     box_index=b_idx,
+                    norm_key_stripped=norm_stripped,
                 )
             )
         return targets, meta
diff --git a/tests/test_stab_w1_07_xuat_norm_escape_index.py b/tests/test_stab_w1_07_xuat_norm_escape_index.py
new file mode 100644
index 0000000..5f3a377
--- /dev/null
+++ b/tests/test_stab_w1_07_xuat_norm_escape_index.py
@@ -0,0 +1,329 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+STAB-W1-07 Regression Suite — XUAT Key Normalization (Both Sides), Escape Parity,
+Legacy find_and_update() Hardening & XuatIndex Edge Verification.
+
+Pure-core zero-GDI tests (0 Tk roots, 0 Windows GDI handles) covering:
+  - MAP-063: escape_xuat_value() / unescape_xuat_value() backslash-parity symmetry,
+             \\= key escaping, and split_xuat_line() / unescape_xuat_key() parity
+  - MAP-063: End-to-end MisoraApp._build_xuat_batch_targets() + batch_sync() with
+             escaped \\= and [FF0000]...[-] NGUI tags (plus preview_matches/find_and_update)
+  - MAP-063: Tier-1 (strip_ngui=False) priority vs Tier-2 (strip_ngui=True) fallback
+             with zero false C1/C3 conflicts
+  - MAP-063: Bidirectional fresh-subprocess import safety (core.xunity_sync <-> core.xuat_index)
+  - MAP-022: Protected legacy find_and_update() .txt-preserving collision-safe backups
+             (backup_dir=None & explicit backup_dir) + unreadable-file logging & last_scan_errors
+  - MAP-038: core/xuat_index.py BOM stripping (UTF-8 / UTF-16 LE & BE), deterministic
+             duplicate-key precedence, and skipped_files accounting & UI queue surfacing
+"""
+from __future__ import annotations
+
+import datetime
+import queue
+import subprocess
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
+import misora  # noqa: E402
+from core.story_ast import Record, StoryDocument  # noqa: E402
+from core.text_encoding import BOM_UTF8, BOM_UTF16_BE, BOM_UTF16_LE  # noqa: E402
+from core.xuat_index import (  # noqa: E402
+    build_xuat_index,
+    normalize_xuat_key,
+    unescape_xuat_key,
+    unescape_xuat_value,
+)
+from core.xunity_sync import (  # noqa: E402
+    BatchSyncTarget,
+    XUnitySyncManager,
+    escape_xuat_value,
+    split_xuat_line,
+)
+
+
+class TestStabW107XuatNormEscapeIndex(unittest.TestCase):
+    """Zero-GDI tests for MAP-063, MAP-022, and MAP-038."""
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
+    def test_01_map063_escape_unescape_parity_and_equals_key_escaping(self) -> None:
+        """MAP-063: escape_xuat_value() preserves newline/backslash parity and round-trips cleanly."""
+        # Standard newlines (S10 / S22 compatibility)
+        self.assertEqual(escape_xuat_value("Line 1\r\nLine 2\nLine 3\r"), "Line 1\\nLine 2\\nLine 3\\n")
+        self.assertEqual(escape_xuat_value("L1\nL2"), "L1\\nL2")
+
+        # S22 parity range exact round-trip
+        raw_s22 = r"Line1\nLine2\\nLiteral\\\nLine3"
+        unesc_s22 = unescape_xuat_value(raw_s22)
+        self.assertEqual(unesc_s22, "Line1\n" + r"Line2\\nLiteral\\" + "\nLine3")
+        self.assertEqual(escape_xuat_value(unesc_s22), raw_s22)
+
+        # Odd backslash before real newline ("foo\\\nbar") MUST NOT lose its newline
+        odd_bs_nl = "foo\\\nbar"
+        esc_odd = escape_xuat_value(odd_bs_nl)
+        self.assertNotIn("\n", esc_odd)
+        self.assertEqual(esc_odd, r"foo\\\nbar")
+        self.assertIn("\n", unescape_xuat_value(esc_odd))
+        self.assertEqual(escape_xuat_value(unescape_xuat_value(esc_odd)), esc_odd)
+
+        # Even backslashes before real newline round-trip identically
+        even_bs_nl = "foo\\\\\nbar"
+        self.assertEqual(unescape_xuat_value(escape_xuat_value(even_bs_nl)), even_bs_nl)
+
+        # Odd backslash before literal 'n' (r"foo\nbar") MUST NOT inject a fake newline
+        lit_bs_n = r"foo\nbar"
+        esc_lit = escape_xuat_value(lit_bs_n)
+        self.assertEqual(esc_lit, r"foo\\nbar")
+        self.assertNotIn("\n", unescape_xuat_value(esc_lit))
+
+        # Escaped '=' key grammar (split_xuat_line + unescape_xuat_key)
+        self.assertEqual(split_xuat_line(r"a\=b=val=part"), (r"a\=b", "val=part"))
+        self.assertEqual(unescape_xuat_key(r"a\=b"), "a=b")
+        self.assertEqual(split_xuat_line(r"a\\=b=val"), (r"a\\", "b=val"))
+        self.assertEqual(unescape_xuat_key(r"a\\"), r"a\\")
+        self.assertEqual(unescape_xuat_key(r"a\\\=b"), r"a\\=b")
+
+    def test_02_map063_end_to_end_build_targets_and_batch_sync_equals_and_ngui(self) -> None:
+        """MAP-063: MisoraApp._build_xuat_batch_targets + batch_sync/preview/find_and_update handle \\= and NGUI tags."""
+        proj, en_text = self._make_en_text_dir("e2e_proj")
+        dict_file = en_text / "Dialogue.txt"
+        dict_file.write_bytes(
+            (
+                r"A\=B=Old Equals" + "\r\n"
+                + "[FF0000]赤い[-]\u3000{playername}=Old Red\r\n"
+                + "青い空=Old Plain Blue\r\n"
+            ).encode("utf-8")
+        )
+
+        doc = StoryDocument(
+            [
+                Record(cmd_id=6, cmd_name="print", args=["Peco", "A=B"]),
+                Record(cmd_id=10, cmd_name="touch", args=[]),
+                Record(cmd_id=6, cmd_name="print", args=["Peco", "[FF0000]赤い[-] {0}"]),
+                Record(cmd_id=10, cmd_name="touch", args=[]),
+                Record(cmd_id=6, cmd_name="print", args=["Peco", "[00FF00]青い空[-]"]),
+            ]
+        )
+        orig_jp_map = {
+            misora._get_box_uid(doc.boxes[0]): "A=B",
+            misora._get_box_uid(doc.boxes[1]): "[FF0000]赤い[-] {0}",
+            misora._get_box_uid(doc.boxes[2]): "[00FF00]青い空[-]",
+        }
+        doc.inject_box(0, "Peco", "New Equals")
+        doc.inject_box(1, "Peco", "New Red")
+        doc.inject_box(2, "Peco", "New Green->Plain")
+
+        app_stub = misora.MisoraApp.__new__(misora.MisoraApp)
+        app_stub.sync_manager = XUnitySyncManager()
+        app_stub._original_box_texts = {}
+
+        targets, _meta = app_stub._build_xuat_batch_targets(doc, [0, 1, 2], orig_jp_map)
+        self.assertEqual(len(targets), 3)
+        self.assertEqual(targets[0].norm_key, "a=b")
+        self.assertEqual(targets[2].norm_key, "[00ff00]青い空[-]")
+        self.assertEqual(targets[2].norm_key_stripped, "青い空")
+
+        res = app_stub.sync_manager.batch_sync(targets, [proj], backup=False)
+        self.assertEqual(res.succeeded_tokens, {t.target_token for t in targets})
+        self.assertEqual(res.unmatched_tokens, set())
+
+        content = dict_file.read_bytes().decode("utf-8")
+        self.assertIn(r"A\=B=New Equals" + "\r\n", content)
+        self.assertIn("[FF0000]赤い[-]\u3000{playername}=New Red\r\n", content)
+        self.assertIn("青い空=New Green->Plain\r\n", content)
+
+        # Verify preview_matches() and find_and_update() parity on escaped \= and Tier-2 NGUI tag
+        prev_eq = app_stub.sync_manager.preview_matches("A=B", [en_text])
+        self.assertEqual(len(prev_eq), 1)
+        self.assertEqual(prev_eq[0].raw_key, r"A\=B")
+
+        upd_eq = app_stub.sync_manager.find_and_update("A=B", "Legacy Equals", [en_text], backup=False)
+        self.assertEqual(len(upd_eq), 1)
+        self.assertIn(r"A\=B=Legacy Equals" + "\r\n", dict_file.read_bytes().decode("utf-8"))
+
+    def test_03_map063_tier1_exact_priority_vs_tier2_fallback_no_false_conflicts(self) -> None:
+        """MAP-063: Tier-1 exact-tag match wins over plain fallback without C1/C3 false conflicts."""
+        _proj, en_text = self._make_en_text_dir("tier_proj")
+        dict_file = en_text / "Tags.txt"
+        dict_file.write_bytes(
+            (
+                "[FF0000]おはよう！[-]=Old Red\n"
+                "[00FF00]おはよう！[-]=Old Green\n"
+                "おはよう！=Old Plain\n"
+                "ありがとう=Old Plain Only\n"
+            ).encode("utf-8")
+        )
+
+        mgr = XUnitySyncManager()
+        c1_calls = []
+
+        def _capture_c1(items):
+            c1_calls.append(items)
+            return False
+
+        # Case A: Both [FF0000] and [00FF00] match Tier-1 independently with different EN -> NO C1/C3 false conflict,
+        # while plain "おはよう！=Old Plain" stays untouched; [0000FF]ありがとう[-] falls back to Tier-2.
+        targets = [
+            BatchSyncTarget("t_red", 1, "[FF0000]おはよう！[-]", normalize_xuat_key("[FF0000]おはよう！[-]", False), "Red Morning", 0),
+            BatchSyncTarget("t_grn", 2, "[00FF00]おはよう！[-]", normalize_xuat_key("[00FF00]おはよう！[-]", False), "Green Morning", 1),
+            BatchSyncTarget("t_blu", 3, "[0000FF]ありがとう[-]", normalize_xuat_key("[0000FF]ありがとう[-]", False), "Blue Thanks", 2),
+        ]
+        res = mgr.batch_sync(targets, [en_text], backup=False, conflict_callback=_capture_c1)
+        self.assertEqual(c1_calls, [])
+        self.assertEqual(res.c3_conflict_keys, [])
+        self.assertEqual(res.succeeded_tokens, {"t_red", "t_grn", "t_blu"})
+
+        after = dict_file.read_text(encoding="utf-8")
+        self.assertIn("[FF0000]おはよう！[-]=Red Morning\n", after)
+        self.assertIn("[00FF00]おはよう！[-]=Green Morning\n", after)
+        self.assertIn("おはよう！=Old Plain\n", after)
+        self.assertIn("ありがとう=Blue Thanks\n", after)
+
+        # Case B: preview_matches and find_and_update also pick Tier-1 over Tier-2
+        prev = mgr.preview_matches("[FF0000]おはよう！[-]", [en_text])
+        self.assertEqual(len(prev), 1)
+        self.assertEqual(prev[0].raw_key, "[FF0000]おはよう！[-]")
+        self.assertFalse(prev[0].is_conflict)
+
+    def test_04_map063_bidirectional_subprocess_import_safety(self) -> None:
+        """MAP-063: Bidirectional core.xunity_sync <-> core.xuat_index imports remain cycle-free and Tk-free."""
+        for order_code in (
+            "import sys; import core.xunity_sync; import core.xuat_index; "
+            "assert 'tkinter' not in sys.modules and 'misora' not in sys.modules",
+            "import sys; import core.xuat_index; import core.xunity_sync; "
+            "assert 'tkinter' not in sys.modules and 'misora' not in sys.modules",
+        ):
+            proc = subprocess.run(
+                [sys.executable, "-B", "-c", order_code],
+                cwd=str(MISORA_DIR),
+                capture_output=True,
+                text=True,
+                timeout=30,
+            )
+            self.assertEqual(proc.returncode, 0, f"Import order failed: {proc.stderr}")
+
+    def test_05_map022_find_and_update_collision_safe_txt_backups_and_unreadable_logging(self) -> None:
+        """MAP-022: Rapid find_and_update calls preserve .txt without 1s collisions and log unreadable files."""
+        work_dir = self.tmp_dir / "map022"
+        work_dir.mkdir(parents=True, exist_ok=True)
+        valid_file = work_dir / "Dialogue.txt"
+        valid_file.write_bytes(b"KEY1=Initial\r\n")
+
+        corrupt_file = work_dir / "Broken.txt"
+        corrupt_file.write_bytes(b"\x81\x00\xff\xfe\x80\x81")
+
+        mgr = XUnitySyncManager()
+        fixed_now = datetime.datetime(2026, 12, 1, 19, 45, 0, 123456)
+
+        with patch("core.xunity_sync.datetime") as mock_dt, self.assertLogs("core.xunity_sync", level="WARNING") as cm:
+            mock_dt.now.return_value = fixed_now
+            m1 = mgr.find_and_update("KEY1", "FirstUpdate", [work_dir], backup=True, backup_dir=None)
+            m2 = mgr.find_and_update("KEY1", "SecondUpdate", [work_dir], backup=True, backup_dir=None)
+
+        self.assertEqual(len(m1), 1)
+        self.assertEqual(len(m2), 1)
+        self.assertEqual(valid_file.read_bytes(), b"KEY1=SecondUpdate\r\n")
+
+        # Both backups in work_dir preserve .txt suffix and neither collided or was modified on call 2
+        baks_in_place = sorted(p.name for p in work_dir.glob("Dialogue.bak_*.txt"))
+        self.assertEqual(len(baks_in_place), 2, f"Expected 2 distinct .txt backups, got {baks_in_place}")
+        bak_contents = sorted((work_dir / name).read_bytes() for name in baks_in_place)
+        self.assertEqual(bak_contents, [b"KEY1=FirstUpdate\r\n", b"KEY1=Initial\r\n"])
+
+        # Unreadable/corrupt file logged and recorded in last_scan_errors
+        self.assertTrue(any("Broken.txt" in rec for rec in cm.output))
+        self.assertEqual(len(mgr.last_scan_errors), 1)
+        self.assertIn("Broken.txt", mgr.last_scan_errors[0][0])
+
+        # Explicit backup_dir also produces 2 distinct .txt backups in same timestamp
+        exp_bak_dir = self.tmp_dir / "explicit_baks"
+        with patch("core.xunity_sync.datetime") as mock_dt:
+            mock_dt.now.return_value = fixed_now
+            mgr.find_and_update("KEY1", "ThirdUpdate", [work_dir], backup=True, backup_dir=exp_bak_dir)
+            mgr.find_and_update("KEY1", "FourthUpdate", [work_dir], backup=True, backup_dir=exp_bak_dir)
+        baks_exp = sorted(p.name for p in exp_bak_dir.glob("Dialogue.bak_*.txt"))
+        self.assertEqual(len(baks_exp), 2, f"Expected 2 distinct explicit backups, got {baks_exp}")
+
+    def test_06_map038_xuat_index_bom_duplicate_precedence_and_skipped_files(self) -> None:
+        """MAP-038: XuatIndex strips BOM on line 1, resolves duplicates deterministically, and tracks skipped_files."""
+        proj, en_text = self._make_en_text_dir("idx_edge")
+
+        # Line-1 BOM stripping across UTF-8 BOM, UTF-16 LE BOM, and UTF-16 BE BOM
+        f_utf8 = en_text / "01_Utf8Bom.txt"
+        f_utf8.write_bytes(BOM_UTF8 + "BOM_U8=FromUtf8\r\nSHARED=ValA\r\nSHARED=ValA_Line3\r\n".encode("utf-8"))
+
+        f_u16le = en_text / "02_Utf16Le.txt"
+        f_u16le.write_bytes(BOM_UTF16_LE + "BOM_U16LE=FromLe\r\nSHARED=ValB\r\n".encode("utf-16-le"))
+
+        f_u16be = en_text / "03_Utf16Be.txt"
+        f_u16be.write_bytes(BOM_UTF16_BE + "BOM_U16BE=FromBe\r\n".encode("utf-16-be"))
+
+        f_bad = en_text / "99_Corrupt.txt"
+        f_bad.write_bytes(b"\x81\x00\xff\xfe\x80\x81")
+
+        idx = build_xuat_index([proj])
+        self.assertEqual(idx.files_scanned, 4)
+        self.assertEqual(len(idx.files_indexed), 3)
+        self.assertEqual(len(idx.skipped_files), 1)
+        self.assertEqual(idx.skipped_files[0][0], f_bad)
+        self.assertEqual(idx.files_scanned, len(idx.files_indexed) + len(idx.skipped_files))
+
+        # No stray U+FEFF on line-1 raw_key
+        raw_keys = {e.raw_key for e in idx.entries}
+        self.assertIn("BOM_U8", raw_keys)
+        self.assertIn("BOM_U16LE", raw_keys)
+        self.assertIn("BOM_U16BE", raw_keys)
+        self.assertFalse(any(k.startswith("\ufeff") for k in raw_keys))
+        self.assertEqual(idx.lookup_translation("BOM_U8"), "FromUtf8")
+        self.assertEqual(idx.lookup_translation("BOM_U16LE"), "FromLe")
+        self.assertEqual(idx.lookup_translation("BOM_U16BE"), "FromBe")
+
+        # Deterministic duplicate-key precedence: sorted file order then ascending line number
+        dup = idx.lookup_candidates("SHARED")
+        self.assertEqual(dup.status, "duplicate")
+        self.assertEqual([c.value for c in dup.candidates], ["ValA", "ValA_Line3", "ValB"])
+        self.assertEqual(idx.lookup_translation("SHARED"), "ValA")
+
+        # Zero-GDI verification that _poll_xuat_index_queue surfaces skipped_files count
+        class _FakeMgr:
+            def __init__(self):
+                self.completed = None
+
+            def complete(self, task_id, seq, message):
+                self.completed = (task_id, seq, message)
+
+        stub = misora.MisoraApp.__new__(misora.MisoraApp)
+        stub.winfo_exists = lambda: True
+        stub._destroyed = False
+        stub._xuat_index_poll_id = None
+        stub._xuat_index_seq = 7
+        stub._xuat_index_queue = queue.Queue()
+        stub._xuat_index_callbacks = []
+        stub._progress_mgr = _FakeMgr()
+        stub._xuat_index_queue.put(("xuat_index_ready", 7, idx))
+        stub._poll_xuat_index_queue()
+        self.assertIsNotNone(stub._progress_mgr.completed)
+        self.assertIn("Skipped: 1", stub._progress_mgr.completed[2])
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
| `<TBD_NEW_TESTS>` | `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, `CHANGELOG.md` | Replace with actual executed count from `test_stab_w1_07_xuat_norm_escape_index` (`6` expected). |
| `<TBD_TOTAL_DISCOVERED>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual `countTestCases()` observed post-patch (`585` expected). |
| `<TBD_GATE_PASS>` / `<TBD_GATE_TOTAL>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual targeted 7-suite pass/total counts observed post-patch (`52/52 OK`, `skipped=2` expected). |
| `<TBD_NEW_SECS>` / `<TBD_REG_PASS>` / `<TBD_REG_TOTAL>` / `<TBD_REG_SECS>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual observed targeted-suite timings and regression counts. |
| `<TBD_MONOLITHIC_SUMMARY>` / `<TBD_MONOLITHIC_TABLE>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace verbatim with the observed `1x` monolithic `unittest discover -s tests` result (and standalone `test_v15_s11e` confirmation if Windows GDI ceiling is hit). |

*(Verify zero `<TBD_*>`, zero `<COMMIT_HASH`, and zero `file:///D:/` placeholders remain in any Commit-1 file before `git commit`.)*

---

## 7. Execution Verification Gates & Step 2 N-4

1. **Syntax, Byte & EOL Verification (post-edit):**
   - BOM-safe `utf-8-sig` `compile()` with `-W error::SyntaxWarning` (`py -3.12 -B`, zero `.pyc` emitted) across `__init__.py`, `core/xunity_sync.py`, `misora.py`, and `tests/test_stab_w1_07_xuat_norm_escape_index.py`.
   - Verify `AGENTS.md <= 6,144` bytes (`LF_only`), `PROJECT_STATE.md <= 15,360` bytes (`CRLF`, `<br>` preserved), `OPEN_ISSUES.md` (`CRLF`), `CHANGELOG.md` (`LF_only`), `tests/test_stab_w1_07_xuat_norm_escape_index.py` (`CRLF`), `bare_CR == 0`, and zero unresolved placeholders.
   - Verify `countTestCases()` (`585` expected) and zero edits outside the 8-file allowlist (especially zero `core/xuat_index.py`, `assets/**`, `tools/**` edits).
2. **Targeted 7-Suite Regression Gate (`py -3.12 -B -m unittest -v ...`):**
   - New suite (`0` GDI handles):
     `tests.test_stab_w1_07_xuat_norm_escape_index`
   - Existing XUAT/core regression suites (6 suites):
     `tests.test_stab_w1_06_xuat_mixed_eol_safety`, `tests.test_p3_s10_xuat_integrity`, `tests.test_p3_s22_import_xuat`, `tests.test_v15_s11b2_xuat_batch_sync`, `tests.test_v15_s11b_scanner_save_preview`, `tests.test_misora_core`
3. **Full Monolithic Discovery (`1x`, redirected to `%TEMP%` to save tokens):**
   - `py -3.12 -B -m unittest discover -s tests -v > "$env:TEMP\stab_w1_07_monolithic.log" 2>&1`
   - Record exact totals + any pre-existing missing `storydata_1001005.unity3d` fixture debt (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`). If Windows GDI `Fail to create pixmap with Tk_GetPixmap` / `Fail to allocate bitmap` ceiling is hit on trailing `test_v15_s11e_polish_splash_menu_tooltips`, report it honestly and run `py -3.12 -B -m unittest -v tests.test_v15_s11e_polish_splash_menu_tooltips` standalone to confirm `9/9 OK`.
4. **Commit 1 (8 allowlisted files ONLY)** after resolving all Section 6 placeholders with actual observed counts.
5. **Step 2 (Post-Commit N-4, NO version bump):**
   - Run `py -3.12 -B tools/generate_symbol_index.py`
   - Run `py -3.12 -B tools/generate_symbol_index.py --check` -> require `CHECK PASS`
   - Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## 8. Pinned Hash-Verified File-Scoped Rollback (NO `HEAD`, NO `git reset --hard`)

If `STAB-W1-07` must be rolled back before or after Commit 1, restore **only** the allowlisted tracked files directly from exact baseline commit `d487831c2f0163889616b466c62cc8540c72fb44` (never `HEAD`, never `git reset --hard`, never `git clean`) and delete the newly created test file only after verifying its SHA-256 against `$EXPECTED_NEW_TEST_SHA256`:

```powershell
$BASELINE_SHA = "d487831c2f0163889616b466c62cc8540c72fb44"
$CREATED_BY_STAB_W1_07 = "D:\Misora-Editor\tests\test_stab_w1_07_xuat_norm_escape_index.py"
$EXPECTED_NEW_TEST_SHA256 = "<ACTUAL_COMMITTED_SHA256_OF_test_stab_w1_07_xuat_norm_escape_index.py>"

# 1. Restore tracked files from pinned pre-session SHA (including symbol index if Step 2 ran)
git -C D:\Misora-Editor restore --source=$BASELINE_SHA -- `
    __init__.py `
    core/xunity_sync.py `
    misora.py `
    AGENTS.md `
    PROJECT_STATE.md `
    docs/project/OPEN_ISSUES.md `
    CHANGELOG.md `
    docs/architecture/MISORA_SYMBOL_INDEX.md

# 2. Hash-gated removal of CREATE-ONLY test file
if (Test-Path -LiteralPath $CREATED_BY_STAB_W1_07 -PathType Leaf) {
    $actual = (Get-FileHash -LiteralPath $CREATED_BY_STAB_W1_07 -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -eq $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        Remove-Item -LiteralPath $CREATED_BY_STAB_W1_07
    } else {
        throw "Refusing to delete ${CREATED_BY_STAB_W1_07}: SHA-256 mismatch ($actual != $EXPECTED_NEW_TEST_SHA256)"
    }
}
```

---

STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED
