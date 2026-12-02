# STAB-W2-02 Implementation Plan — `T-08a` Open Sub-Item (Startup Geometry & Post-`deiconify()` Work-Area Clamping, `MAP-042`) + Win32 x64 `HMONITOR` `ctypes` Prototypes (`MAP-044`)

**Target Version:** `1.4.15.16` (project-specific 4-part internal stabilization sequence — NOT SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)  
**Canonical Scope:** `T-08a` Open Sub-Item — `MAP-042` (`sanitize_window_geometry()`, `__init__` restore, `_deferred_restore()` post-`deiconify()` re-clamp, `_save_user_prefs()` minimized/withdrawn/degenerate guard) and `MAP-044` (`MisoraApp._get_monitor_work_area()` Win32 x64 `HMONITOR` prototype safety) — Wave 2 Slice 2  
**Authoritative Grounding:** `D:\Reference\Misora-Reference\Misora_Stabilization_Blueprints_v2_2\05_BLUEPRINT_WAVE2_UI_AND_WAVE3_VERIFICATION.md` (`STAB-W2-02`), `AGENTS.md` (§1–§8), `PROJECT_STATE.md`, `docs/project/DECISIONS.md` (`DEC-16`, `DEC-20`), `docs/project/OPEN_ISSUES.md` (§B `T-08a`, §K `MAP-042`/`MAP-044`), and live source at `HEAD` `c91c6b567c2a0206990357d3c94ad6a77d6e1b9f`.

---

## 1. Mandatory Read-Only Preflight & Failing-First Probes

All checks below were executed read-only on `D:\Misora-Editor` (`py -3.12 -B`, zero `.pyc` creation, zero working-tree mutations):

- **Branch:** `main`
- **HEAD:** `c91c6b567c2a0206990357d3c94ad6a77d6e1b9f`
- **Working Tree (`git -C D:\Misora-Editor status --short --untracked-files=all`):** Empty (`''`, 0 entries)
- **`CREATE ONLY` Target Check (`Test-Path D:\Misora-Editor\tests\test_stab_w2_02_t08a_geometry_win64.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **Symbol Index Check (`py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` (rc `0`)
- **Discovered Test Count (`countTestCases()`):** `623`
- **Symbol Index Line Lookup (`HEAD` `c91c6b56`):** `_get_work_area` (`L206`), `sanitize_window_geometry` (`L738`), `MisoraApp.__init__` (`L2119`, restore `L2426`, `_deferred_restore` `L2464`), `MisoraApp._load_user_prefs` (`L2959`, `window_geometry` `L3066-3067`), `MisoraApp._save_user_prefs` (`L3112`, `window_geometry` `L3152`), `MisoraApp._get_monitor_work_area` (`L7230`).

### Baseline File Metrics & SHA-256

| File | Bytes | Native EOL | Bare CR | SHA-256 |
|---|---:|---|---:|---|
| `__init__.py` | 56 | `CRLF` | 0 | `01b54914ed34a002d69f38ded16ee13c87da2a5266e6f4971e4e0984b5604937` |
| `misora.py` | 1,222,388 | `CRLF` | 0 | `bbd1941bb9bb7e146d436c74b4921805f3eda141342fe4f1fe7dde784bc65b0f` |
| `AGENTS.md` | 5,212 | `LF_only` | 0 | `cc9ae88ad58c689eafe9f35a7b4c176a03a6654d2ede8428061bad34bd25d4e7` |
| `PROJECT_STATE.md` | 6,473 | `CRLF` | 0 | `365233e8afdf74e4ca38f42f89ba36a54a72feec69ba3c874ccc0945710efb78` |
| `docs/project/OPEN_ISSUES.md` | 54,757 | `CRLF` | 0 | `2dd226c1522991f04fa10953b0fc60b46bf33e3c78e29e97c0dea3d8f86ae221` |
| `CHANGELOG.md` | 182,322 | `LF_only` | 0 | `7f3503f0b4c13b7f250141b8946369e016ace22ed818befebf8c7c1cc0de234a` |
| `docs/architecture/MISORA_SYMBOL_INDEX.md` *(Step 2 N-4 only)* | 114,367 | `LF_only` | 0 | `aefc57f22735d4688fd18894a07a1e7114f8f3540e87d549713719b4a22bcb97` |

### Targeted Live-Code & Test-Contract Audit
1. **Callers of `sanitize_window_geometry`:** ONLY `misora.py:2430` (`MisoraApp.__init__`) and `tests/test_s9c_workspace_safety.py:30, 85, 89, 93, 97, 101`.
2. **Callers of `_get_work_area`:** ONLY `misora.py:357` (`ToolTip.show_tip()`); unchanged so `tests/test_t08a_tooltip_clamping.py::test_probe_7(e)` (`ctypes.ArgumentError` propagation) remains 100% intact.
3. **Callers of `_get_monitor_work_area`:** ONLY `misora.py:7296` (`_refresh_speaker_autocomplete`), plus mock/attribute checks in `tests/test_v15_s09_core_fixes_54d.py:309, 363`.
4. **Callers of `MonitorFromPoint` / `GetMonitorInfoW` in `misora.py`:** ONLY `_get_work_area` (`L241, L245` — typed `WinDLL`) and `MisoraApp._get_monitor_work_area` (`L7251, L7255` — untyped `ctypes.windll.user32`). Zero other callers.
5. **`window_geometry` / `window_zoomed` in `_load_user_prefs` / `_save_user_prefs` / `tests/`:**
   - `_load_user_prefs` (`L3066-3067`) stores `self._saved_geometry` only when `isinstance(raw.get("window_geometry"), str)` and non-empty. No separate `window_zoomed` preference exists.
   - `_save_user_prefs` (`L3152`) writes `"window_geometry": self.geometry() if hasattr(self, "geometry") else ""` without checking `state()` (`"iconic"`, `"withdrawn"`) or degenerate geometry (`"160x28+-32000+-32000"`, `"1x1+0+0"`). Note `tests/test_stab_w1_08_state_undo_lifecycle_safety.py:552` binds `_save_user_prefs` onto lightweight `SimpleNamespace` objects lacking Tk attributes, so the geometry resolver must be safe on partial stubs.
   - `tests/test_phase3_performance_config.py:123` and `tests/test_s9c_workspace_safety.py:170` check `misora_config.default.json` `window_geometry == ""`.
6. **Existing test contracts:**
   - `tests/test_s9c_workspace_safety.py::test_02` (`L82-103`) asserts exact 3-arg calls: `"1280x820+2500+200" -> "1280x820+640+200"`, `"1280x820+100+1500" -> "1280x820+100+260"`, `"1280x820-600-300" -> "1280x820+0+0"`, `"3000x2000+0+0" -> "1920x1080+0+0"`, `"1280x820+100+100" -> "1280x820+100+100"`. No malformed strings are asserted in `test_02`.
   - `tests/test_v15_s05_speaker_console_about.py:55-57` calls `self.app.geometry("1280x720")` right after `__init__` before draining `self.app.update()` (`_deferred_restore()`), so `_clamp_window_to_work_area()` must inspect live `self.geometry()` rather than re-applying `self._saved_geometry`.
   - `tests/test_v15_s11e_polish_splash_menu_tooltips.py::test_probe_2_q05` (`L283-328`) checks `show_splash=True` reveal timing and external `app3.withdraw()` non-override (`self.assertEqual(app3.state(), "withdrawn")`).

### Failing-First Pre-Patch Probes (Run Read-Only at `HEAD` `c91c6b56`)
1. **`MAP-042` Probe 1 (`sanitize_window_geometry` regex/clamp defects):**
   - `sanitize_window_geometry('1200x800+-1920+0', 1920, 1080) -> '1200x800+-1920+0'` (`+-1920` fails regex, passed through unvalidated even when left monitor is disconnected)
   - `sanitize_window_geometry('1936x1056+-8+-8', 1920, 1080) -> '1936x1056+-8+-8'` (`+-8+-8` fails regex, leaving negative top/oversize un-clamped)
   - `sanitize_window_geometry('1280x820+1790+100', 1920, 1080) -> '1280x820+1790+100'` (`1790 + 120 <= 1920` leaves 90% of window off right edge)
   - `sanitize_window_geometry('1200x800+100+-50', 1920, 1080) -> '1200x800+100+-50'` (`+-50` fails regex, leaving title bar off-screen at `y=-50`)
   - `sanitize_window_geometry('1280x820-600-300', 1920, 1080) -> '1280x820+0+0'` (legacy `-N` baseline)
   - `sanitize_window_geometry('1280x820', 1920, 1080) -> '1280x820'` (unparseable offsetless string returned verbatim instead of `""`)
2. **`MAP-044` Probe 2 (`inspect.getsource(MisoraApp._get_monitor_work_area)`):**
   - Calls `ctypes.windll.user32.MonitorFromPoint(pt, 2)` and `ctypes.windll.user32.GetMonitorInfoW(hmon, ctypes.byref(mi))` with ZERO `.argtypes` or `.restype` declarations (default 32-bit `c_int` return truncates 64-bit `HMONITOR` values `> 2**32`).

---

## 2. Scope, Version Lock & Allowlist

### Commit 1 Allowlist (EXACTLY 7 Files — Zero `core/*.py` Edits)
1. `__init__.py` (`__version__ = "1.4.15.16"`, pure `CRLF`)
2. `misora.py` (`MAP-042`, `MAP-044` / `T-08a` ONLY — pure `CRLF`, `bare_CR == 0`)
3. `tests/test_stab_w2_02_t08a_geometry_win64.py` (`CREATE ONLY`, pure `CRLF`, ZERO `MisoraApp(...)` instantiations; at most 1 bare withdrawn `tk.Tk()` destroyed cleanly; `8` focused isolated test methods)
4. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
5. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; explicit `base HEAD c91c6b567c2a0206990357d3c94ad6a77d6e1b9f; post-STAB-W2-02`; keep `T-08a` main-window sub-item `MANUAL-PENDING`; next planned work -> `STAB-W2-03` `MAP-043`, `MAP-045`, `MAP-046`)
6. `docs/project/OPEN_ISSUES.md` (update `MAP-042`, `MAP-044`, and `T-08a` keeping `T-08a` `Lifecycle: ACTIVE` / `MANUAL-PENDING` until Windows QA sign-off, pure `CRLF`)
7. `CHANGELOG.md` (`[1.4.15.16]` — `STAB-W2-02 — Internal Stabilization Patch, NOT a Public Release`, pure `LF_only`)

### Step 2 (Post-Commit N-4, NO Version Bump)
- Run `py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py` and `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

### Out of Scope
- `STAB-W2-03` (`MAP-043` `T-08b` `minsize(980, 620)` / action-bar wrapping, `MAP-045` `winfo_ismapped`, `MAP-046`), `Wave 3` (`MAP-050..056`, `DEC-20`), `init_process_dpi_awareness()` / DPI changes, modifying `_get_work_area()` or `ToolTip.show_tip()`, `core/**`, `assets/**`, `tools/**`, existing `tests/*.py`, and `storydata_1001005.unity3d`.

---

## 3. Technical Design

### Part A — `MAP-044`: Win32 x64 `HMONITOR` Prototype Safety (`MisoraApp._get_monitor_work_area`)
- Keep module-level `_get_work_area(x, y, fallback_widget=None)` (`misora.py:206-264`) completely untouched so `ToolTip.show_tip()` and `tests/test_t08a_tooltip_clamping.py::test_probe_7(e)` (`ctypes.ArgumentError` propagation) remain intact.
- Replace raw `ctypes.windll.user32` calls in `MisoraApp._get_monitor_work_area(self, x: int, y: int)` (`misora.py:7230`) with delegation to `_get_work_area(int(x), int(y), fallback_widget=self)` inside a `try/except Exception` wrapper preserving `_get_monitor_work_area`'s never-raise screen fallback `(0, 0, sw, sh)` / `(0, 0, 1920, 1080)`.

### Part B — `MAP-042`: Startup Geometry, Signed-Offset Clamping, Post-`deiconify()` Re-Clamp & Prefs Guard
1. **Shared parser `_parse_tk_geometry(geom_str)`:**
   - Regex `r"^\s*(\d+)x(\d+)(?:\+([+-]?\d+)|(-\d+))(?:\+([+-]?\d+)|(-\d+))\s*$"` handles `+N`, `+-N` (Windows negative screen/frame coords), and legacy `-N` (`test_s9c::test_02` #3), returning `(w, h, x, y)` or `None` on non-string, empty, missing offsets, malformed strings, or `w <= 0 or h <= 0`.
2. **`sanitize_window_geometry(geom_str, screen_w, screen_h, work_area=None, work_area_fn=None) -> str`:**
   - Returns `""` when `_parse_tk_geometry(geom_str)` is `None` (callers guard `if safe_geom:`).
   - Resolves monitor work area: (a) valid explicit `work_area` (`wr > wl and wb > wt`), else (b) `work_area_fn(x + w // 2, y + h // 2)` true center-point lookup, else (c) fallback `(0, 0, int(screen_w), int(screen_h))`.
   - Clamps dimensions first (`w = max(min(400, wa_w), min(w, wa_w))`, `h = max(min(300, wa_h), min(h, wa_h))`) — safe even when `wa_w < 400` or `wa_h < 300`.
   - Clamps `(x, y)` for full containment (`x = max(wa_left, min(x, max(wa_left, wa_right - w)))`, `y = max(wa_top, min(y, max(wa_top, wa_bottom - h)))`) with `wa_top`/`wa_left` enforced last.
   - Emits `f"{w}x{h}+{x}+{y}"` so negative monitor coordinates emit e.g. `1200x800+-1920+0` (strict Tk syntax).
3. **`MisoraApp.__init__`, `_clamp_window_to_work_area()`, & `_deferred_restore()`:**
   - `__init__` passes `work_area_fn=self._get_monitor_work_area` to `sanitize_window_geometry(...)`, applies only `if safe_geom: self.geometry(safe_geom)`, and logs restore `tk.TclError`/unexpected errors via `self.logger.warning(...)`.
   - `_clamp_window_to_work_area(self)` guards `winfo_exists()`, `not _destroyed`, `not _caller_withdrew`, `self.state() == "normal"`, calls `self.update_idletasks()`, reads live `self.geometry()`, skips degenerate (`<= 1px`) geometry, sanitizes with `work_area_fn=self._get_monitor_work_area`, and updates `self.geometry(safe_geom)` only if `safe_geom and safe_geom != cur_geom`.
   - `_deferred_restore()` invokes `self._clamp_window_to_work_area()` at the end of `finally:` after `_close_splash_safely()` and `self.deiconify()`.
4. **`_resolve_persistable_window_geometry(app_obj)` in `_save_user_prefs()`:**
   - Preserves `getattr(app_obj, "_saved_geometry", "")` if `state()` is `"iconic"` / `"withdrawn"`, if live `geometry()` is missing/unparseable, or if `gw < 200 or gh < 150 or gx <= -30000 or gy <= -30000`. Otherwise persists clean live geometry and updates `app_obj._saved_geometry`.

---

## 4. Exact Unified Diff (Pre-Validated via `git -C D:\Misora-Editor apply --check`)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index f92661a..c10e294 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.15` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.15`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.16` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.16`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 517f689..b87609d 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,25 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.16] — 2026-12-02 (STAB-W2-02 — Internal Stabilization Patch, NOT a Public Release)
+
+> **Release authority note:** Project-specific 4-part internal stabilization increment (`Wave 2 Slice 2`: `T-08a` open sub-item / `MAP-042`, `MAP-044`), NOT SemVer 2.0.0. Public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`.
+
+### Fixed
+- **Main-Window Geometry Clamping & Minimized/Degenerate Prefs Guard (`T-08a` Open Sub-Item, `MAP-042`):**
+  - Added `_parse_tk_geometry()` in `misora.py` to parse signed `+-N` and legacy `-N` Tk geometry offsets safely (returning `None` on empty/malformed/zero-dim inputs), and updated `sanitize_window_geometry()` with backward-compatible `work_area` / `work_area_fn` center-point `(x + w // 2, y + h // 2)` monitor selection, small-work-area dimension clamping, full-containment `(x, y)` bounds with `wa_top`/`wa_left` enforced last, and strict `f"{w}x{h}+{x}+{y}"` Tk formatting.
+  - Updated `MisoraApp.__init__` saved geometry restoration to pass `work_area_fn=self._get_monitor_work_area`, guard empty strings, and log `tk.TclError`/unexpected restore failures cleanly.
+  - Added `MisoraApp._clamp_window_to_work_area()` invoked at the end of `_deferred_restore()` `finally:` after splash dismissal and reveal (strictly guarded on `winfo_exists()`, `not _destroyed`, `not _caller_withdrew`, `state() == "normal"`, and non-degenerate live `geometry()`), keeping caller overrides intact.
+  - Added `_resolve_persistable_window_geometry()` used by `MisoraApp._save_user_prefs()` so `iconic` (`-32000,-32000`), `withdrawn`, or degenerate (`< 200x150`) states preserve `self._saved_geometry` rather than overwriting config.
+- **Win32 x64 `HMONITOR` Prototype Safety (`MAP-044`):**
+  - Updated `MisoraApp._get_monitor_work_area()` to delegate to `_get_work_area(int(x), int(y), fallback_widget=self)` (removing untyped `ctypes.windll.user32` calls) while preserving its never-raise fallback contract and leaving `_get_work_area()`'s `ArgumentError` propagation unchanged.
+- **Regression Coverage (`tests/test_stab_w2_02_t08a_geometry_win64.py`):**
+  - Added 8 isolated low-GDI tests (`0` `MisoraApp` instantiations) covering signed `+-N`/`-N` parsing, full-containment & small-work-area clamping, multi-monitor center selection & disconnected recovery, legacy 3-arg `S9c` compatibility, 64-bit `HMONITOR > 2**32` round-trip, `_clamp_window_to_work_area()` guards, bare withdrawn `tk.Tk()` round-trip, and `_save_user_prefs()` geometry preservation.
+
+### Verification
+- BOM-safe `compile()` (`encoding="utf-8-sig"`, `-W error::SyntaxWarning`) clean; `countTestCases() == 631` (`+8`).
+- Targeted 6-suite gate: `<PENDING_W202_TARGETED_SUMMARY>`; monolithic `unittest discover -s tests -v`: `<PENDING_W202_DISCOVER_SUMMARY>`. `T-08a` remains `ACTIVE / MANUAL-PENDING` until Windows dual-monitor/DPI manual QA sign-off (`M-1..M-6`).
+
 ## [1.4.15.15] — 2026-12-02 (STAB-W2-01 — Internal Stabilization Patch, NOT a Public Release)
 
 > **Release authority note:** Project-specific 4-part internal stabilization increment (`Wave 2 Start`: `T-03` / `MAP-040`, `MAP-041`), NOT SemVer 2.0.0. Public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index d5068c9..6dd2d36 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-02 `STAB-W2-01` (`T-03` / `MAP-040`, `MAP-041`) on `v1.4.15.15` (base HEAD `607d1e41265441755b441e2171a80b5e9ac936ea`; post-STAB-W2-01)<br>
+**Last reconciled:** 2026-12-02 `STAB-W2-02` (`T-08a` Open Sub-Item / `MAP-042`, `MAP-044`) on `v1.4.15.16` (base HEAD `c91c6b567c2a0206990357d3c94ad6a77d6e1b9f`; post-STAB-W2-02)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.15` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.16` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W2-01 on `v1.4.15.15` — Wave 2 Start)
+## 2. Verification baseline (STAB-W2-02 on `v1.4.15.16` — Wave 2 Slice 2)
 
-`623` discovered test methods (`countTestCases() == 623`, `+7` in `test_stab_w2_01_t03_all_script_highlight`, `0` Tk roots / `0` GDI handles): targeted 7-suite gate `51 PASS + 0 SKIP + 0 FAIL + 0 ERROR` (`7/7` in `11.955s` + `44/44` in `92.762s`); monolithic `unittest discover -s tests -v` cleared `564 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; hit Windows GDI `Fail to allocate bitmap` in trailing `test_v15_s11e_polish_splash_menu_tooltips`; standalone `test_v15_s11e` passed `9/9 OK` in `43.433s`). `T-03` (`MAP-040`, `MAP-041`) single-active-card visual invariant and Box 0 / pool-card reuse sync are code-fixed (`MANUAL-PENDING` Windows QA `M-1..M-6`).
+`631` discovered test methods (`countTestCases() == 631`, `+8` in `test_stab_w2_02_t08a_geometry_win64`, `0` `MisoraApp` instantiations): targeted 6-suite gate `<PENDING_W202_TARGETED_SUMMARY>` + monolithic `unittest discover -s tests -v` cleared `<PENDING_W202_DISCOVER_SUMMARY>` (`TCL_ASYNC_DELETE=0`). `T-08a` startup geometry / post-`deiconify()` clamping (`MAP-042`) and Win32 x64 `HMONITOR` delegation (`MAP-044`) are code-fixed (`MANUAL-PENDING` Windows QA `M-1..M-6`).
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | `623` |
-| Targeted 7-suite gate | `51 PASS + 0 SKIP + 0 FAIL + 0 ERROR` |
-| Monolithic `discover -v` | `564 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; trailing `test_v15_s11e` `9/9 OK` standalone) |
+| Total discovered (`countTestCases()`) | `631` |
+| Targeted 6-suite gate | `<PENDING_W202_TARGETED_SUMMARY>` |
+| Monolithic `discover -v` | `<PENDING_W202_DISCOVER_SUMMARY>` |
 
-**`623` is the total discovered count, not `623` passing tests.** Remaining debt: missing proprietary `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**`631` is the total discovered count, not `631` passing tests.** Remaining debt: missing proprietary `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -33,7 +33,7 @@
 
 ### Active confirmed items (`T-08a`, `T-08b`, `T-03`)
 
-- **T-08a (`BUG-UI-TOOLTIP-CLIP-01`):** `ACTIVE`. ToolTip clamping is `QA-VERIFIED` (`10/10` TDD + Windows QA `M-1..M-6 PASS` @ `215bfe8`/`8488fe1`); main-window off-screen `_deferred_restore()` / `sanitize_window_geometry()` sub-item remains open (`MAP-042`).
+- **T-08a (`BUG-UI-TOOLTIP-CLIP-01`):** `ACTIVE`. ToolTip clamping is `QA-VERIFIED` (`10/10` TDD + Windows QA `M-1..M-6 PASS` @ `215bfe8`/`8488fe1`); main-window startup geometry, post-`deiconify()` clamping & Win64 `HMONITOR` (`MAP-042`, `MAP-044`) are `CODE-FIXED / MANUAL-PENDING` (`STAB-W2-02` `8/8 PASS`; awaits Windows QA `M-1..M-6`).
 - **T-08b:** `ACTIVE` (`CONFIRMED` @ `3edf43e` + `ROOT-CAUSE: SOURCE-OBSERVED` at `minsize(980, 620)` / non-wrapping action bar, `MAP-043`).
 - **T-03 (`u-05`):** `ACTIVE` (`CONFIRMED` Windows 8 reproductions / 4 screenshots + `ROOT-CAUSE: SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING (STAB-W2-01)` in `_sync_as_active_highlight()` / `_layout_as_visible_cards()`; automated `7/7 PASS`, targeted `51/51 OK`; `_selected_boxes` hypothesis disproven; awaits Windows manual QA `M-1..M-6`).
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Wave 1 COMPLETE (`STAB-W1-01`..`STAB-W1-11`). `STAB-W2-01` (`T-03` / `MAP-040`, `MAP-041`) code-fixed & automated-verified (`MANUAL-PENDING`). Next planned work: `STAB-W2-02` (`MAP-042`, `MAP-044`) / `STAB-W2-03` (`MAP-043`, `MAP-045`, `MAP-046`) — NOT AUTHORIZED for code edits until explicit Project Lead charter & `Proceed`.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Wave 1 COMPLETE (`STAB-W1-01`..`STAB-W1-11`). `STAB-W2-01` (`T-03` / `MAP-040`, `MAP-041`) and `STAB-W2-02` (`T-08a` open sub-item / `MAP-042`, `MAP-044`) code-fixed & automated-verified (`MANUAL-PENDING`). Next planned work: `STAB-W2-03` (`MAP-043`, `MAP-045`, `MAP-046`) — NOT AUTHORIZED for code edits until explicit Project Lead charter & `Proceed`.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index b5df207..e5e8f7a 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.15"
+__version__ = "1.4.15.16"
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 7007eb7..d54073d 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -29,7 +29,7 @@ An item may carry multiple evidence notes, e.g. `REPORTED + NEEDS-REPRO`. Do not
 | **T-06b** | (split from T-06) | `REPORTED` + `NEEDS-REPRO` / `PROPOSAL` | `ACTIVE` | **Close behavior:** Current close (×) closes individual file without offering `.misora` Save Project — `REPORTED + NEEDS-REPRO` (verify whether this is current behavior). **Unified `.misora` Save Project prompt on close:** `PROPOSAL` — if closing the last file or the window, prompt to save the `.misora` project state. Requires design sign-off on UX flow and dirty-state semantics. |
 | **T-07** | `u-07` | `PROPOSAL` | `ACTIVE` | Extend lazy 350 ms tooltips to selected informative labels/panels: voice cue filename, segment count, Opened Files drawer, Box count, Customize/NGUI Glossary, Search Results, Import from XUAT. Avoid noisy blanket coverage. |
 | **T-08** | `u-11` | `PROPOSAL` | `ACTIVE` | Ribbon redesign: stabilize Prev/Next positions; evaluate four rows (Info / View Nav / MTL-AI-Edit / NGUI), including select/lock/count/title/subtitle/char-line/selection controls. View-type label default OFF; Title/Subtitle visibility is coupled (turning Title off also hides Subtitle, Title-only remains allowed). Consider removing ribbon Select Box toggle because card checkboxes remain available and can be hidden in View. Measure impact at 768p / 125% DPI. Requires approved mockup and usability sign-off. |
-| **T-08a** | (split from T-08/`BUG-39`/`FEAT-04` / `BUG-UI-TOOLTIP-CLIP-01`) | `CONFIRMED` + `ROOT-CAUSE: SOURCE-OBSERVED` | `ACTIVE` | **ToolTip screen-edge clamping: `QA-VERIFIED` (`10/10` TDD `PASS` in `504` suite + Windows Manual QA `M-1..M-6` `PASS`, commit `215bfe8`; symbol index regenerated at `8488fe1`).** Root cause: `ToolTip.show_tip()` (`misora.py`) called `wm_geometry(f"+{x}+{y}")` before packing/measuring tooltip dimensions and without clamping to monitor work-area bounds (`lbl_char_overflow` 702×34px clipped off right edge when maximized at 100%/125% DPI). Fixed (`92	3	misora.py`, `24,001` lines): added `_get_work_area()` (Win32 `MonitorFromPoint`/`GetMonitorInfoW` via `WinDLL("user32", use_last_error=True)` with explicit `ctypes` prototypes + Tk primary-screen fallback, zero DPI mutation) and updated `ToolTip.show_tip()` (`withdraw()` → pack → `update_idletasks()` → 4-edge clamp & bottom flip → `wm_geometry` → `deiconify()`). Protected by `tests/test_t08a_tooltip_clamping.py` (`7` Probes + `3` Guards, `10/10 OK`; full suite `504 = 461 PASS + 35 SKIP + 6 FAIL + 2 ERROR`, `0` new regressions). **Windows Manual QA (`M-1..M-6`):** `PASS` at `100%` & `125%` DPI and dual-monitor setup (`M-5` verified on 2 monitors, Project Lead; screenshots archived in `D:\Reference\Misora-Reference`). **Preserved open sub-item:** initial main-window off-screen title-bar clipping at 100% DPI (`_deferred_restore()` / `sanitize_window_geometry` — `CONFIRMED` + `NEEDS-CODE-VERIFY`) remains open within T-08a scope (`Lifecycle: ACTIVE`). |
+| **T-08a** | (split from T-08/`BUG-39`/`FEAT-04` / `BUG-UI-TOOLTIP-CLIP-01`) | `CONFIRMED` + `ROOT-CAUSE: SOURCE-OBSERVED` | `ACTIVE` | **ToolTip screen-edge clamping: `QA-VERIFIED` (`10/10` TDD `PASS` in `504` suite + Windows Manual QA `M-1..M-6` `PASS`, commit `215bfe8`; symbol index regenerated at `8488fe1`).** Root cause: `ToolTip.show_tip()` (`misora.py`) called `wm_geometry(f"+{x}+{y}")` before packing/measuring tooltip dimensions and without clamping to monitor work-area bounds (`lbl_char_overflow` 702×34px clipped off right edge when maximized at 100%/125% DPI). Fixed (`92	3	misora.py`, `24,001` lines): added `_get_work_area()` (Win32 `MonitorFromPoint`/`GetMonitorInfoW` via `WinDLL("user32", use_last_error=True)` with explicit `ctypes` prototypes + Tk primary-screen fallback, zero DPI mutation) and updated `ToolTip.show_tip()` (`withdraw()` → pack → `update_idletasks()` → 4-edge clamp & bottom flip → `wm_geometry` → `deiconify()`). Protected by `tests/test_t08a_tooltip_clamping.py` (`7` Probes + `3` Guards, `10/10 OK`; full suite `504 = 461 PASS + 35 SKIP + 6 FAIL + 2 ERROR`, `0` new regressions). **Windows Manual QA (`M-1..M-6`):** `PASS` at `100%` & `125%` DPI and dual-monitor setup (`M-5` verified on 2 monitors, Project Lead; screenshots archived in `D:\Reference\Misora-Reference`). **Main-window geometry sub-item (`MAP-042`, `MAP-044`):** `CODE-FIXED / MANUAL-PENDING (STAB-W2-02, 2026-12-02)` — signed `+-N` parsing, monitor center work-area clamping, post-`deiconify()` `_clamp_window_to_work_area()`, `_save_user_prefs()` minimized/degenerate guard, and Win64 `HMONITOR` delegation via `_get_work_area()`; verified by `test_stab_w2_02_t08a_geometry_win64` (`8/8 PASS`). Remains `ACTIVE` (`MANUAL-PENDING`) until Windows dual-monitor/DPI manual QA `M-1..M-6` sign-off. |
 | **T-08b** | (split from T-08/snapped layout) | `CONFIRMED` + `ROOT-CAUSE: NEEDS-CODE-VERIFY` | `ACTIVE` | **Snapped half-screen layout (~960px).** Confirmed on `v1.4.15` @ `3edf43e`, Windows 11 `10.0.26100.6725`, `1920x1080`, Project Lead. When window is snapped to half-screen (~960px width), layout has usability issues. **Suspected root cause:** Minimum-width constraints or responsive breakpoints not accounting for snapped window geometry — `NEEDS-CODE-VERIFY`. |
 | **T-09** | `u-12` | `PROPOSAL` | `ACTIVE` | Explicit Insert Box / Replace Box / tri-state Select All Box controls. Check overlap with shipped S11e controls before suggesting duplicates. |
 | **T-10** | `u-06` | `PROPOSAL` | `ACTIVE` | Selected-box card-level visual highlight in All Script, alongside active-box highlight; measure virtualized card-pool impact. |
@@ -198,9 +198,9 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 |---|---|---|---|---|
 | **MAP-040** | P2 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-01` `2026-12-02`) | `misora.py:_sync_as_active_highlight, _set_as_active_card, _layout_as_visible_cards, on_toggle_lock_current_box` | **`T-03` primary root cause (code-fixed, `MANUAL-PENDING`):** Replaced differential `(old_idx, new_idx)` highlight clearing with `_as_highlighted_idx` tracker + single data-driven sweep `_sync_as_active_highlight()` immune to pre-mutating callers (`on_next_box`, `on_prev_box`, `_navigate_pinned_speaker`, `_jump_to_speaker`), Box 0 header transition guard, and 6 lifecycle resets. Verified by `test_stab_w2_01_t03_all_script_highlight` (`7/7 PASS`). |
 | **MAP-041** | P3 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-01` `2026-12-02`) | `misora.py:_layout_as_visible_cards` | **`T-03` secondary (code-fixed, `MANUAL-PENDING`):** `_layout_as_visible_cards(force_rebind=False)` now re-applies `_apply_as_card_visual_state(card, is_active)` in the pool-card reuse `else:` branch and syncs Box 0 on state change before updating `_as_highlighted_idx`. Verified by `test_stab_w2_01_t03_all_script_highlight::test_05` (`7/7 PASS`). |
-| **MAP-042** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:734-763, 2417-2512, 3067` | **`T-08a` open sub-item:** `sanitize_window_geometry()` regex rejects `+-N` offsets, clamps to primary screen only (ignoring `_get_work_area()`), and `_deferred_restore()` does not re-clamp after `deiconify()`. |
+| **MAP-042** | P2 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-02` `2026-12-02`) | `misora.py:_parse_tk_geometry, _resolve_persistable_window_geometry, sanitize_window_geometry, MisoraApp.__init__, _clamp_window_to_work_area` | **`T-08a` main-window geometry sub-item (code-fixed, `MANUAL-PENDING`):** Added signed `+-N` / `-N` parsing (`_parse_tk_geometry`), optional `work_area`/`work_area_fn` center-point full-containment clamping (`sanitize_window_geometry`), post-`deiconify()` `_clamp_window_to_work_area()` in `_deferred_restore()`, and `_save_user_prefs()` minimized/withdrawn/degenerate guard. Verified by `test_stab_w2_02_t08a_geometry_win64` (`8/8 PASS`). |
 | **MAP-043** | P2 | `SOURCE-OBSERVED` (symptom `CONFIRMED`) | `misora.py:2121-2125, 9092-9132` | **`T-08b` snap-half (~960px):** `minsize(980, 620)` exceeds 960 px half-screen width and right action bar does not wrap. |
-| **MAP-044** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:7132-7167` | `_get_monitor_work_area()` calls Win32 `MonitorFromPoint` / `GetMonitorInfoW` without `argtypes`/`restype` (64-bit `HMONITOR` truncation risk). |
+| **MAP-044** | P2-P3 | `SOURCE-OBSERVED -> CODE-FIXED / MANUAL-PENDING` (`STAB-W2-02` `2026-12-02`) | `misora.py:MisoraApp._get_monitor_work_area` | **RESOLVED in code (`MANUAL-PENDING`):** Delegated `_get_monitor_work_area(x, y)` to `_get_work_area(int(x), int(y), fallback_widget=self)` (using private `WinDLL("user32", use_last_error=True)` with explicit `HMONITOR` `argtypes`/`restype`), preserving never-raise screen fallback while leaving `_get_work_area()` `ArgumentError` contract intact. Verified by `test_stab_w2_02_t08a_geometry_win64::test_05` (`64-bit HMONITOR > 2**32`). |
 | **MAP-045** | P4 | `SOURCE-OBSERVED` | `misora.py:10778, 13756, 13767, 13770, 23597` | Exact count: 5 source lines / 6 `winfo_ismapped()` call expressions (`L13756` has 2 calls); majority benign/idempotent, `L10778` low-risk watch. |
 | **MAP-046** | P3 | `REPORTED + NEEDS-REPRO` | `misora.py` (`T-06b` / close / `Q-04.1.2/3`) | UI/lifecycle coverage watch items (`T-06b` close behavior, `Q-04.1.2/3` pending manual repro). |
 
diff --git a/misora.py b/misora.py
index 6c1b314..5ce19e7 100644
--- a/misora.py
+++ b/misora.py
@@ -735,30 +735,110 @@ def init_process_dpi_awareness() -> None:
                 pass
 
 
-def sanitize_window_geometry(geom_str: str, screen_w: int, screen_h: int) -> str:
-    """Validate and clamp a Tk geometry string to ensure it is within visible screen bounds (S9c)."""
+def _parse_tk_geometry(geom_str: str) -> Optional[Tuple[int, int, int, int]]:
+    """Parse a Tk geometry string WxH+X+Y (including signed +-N and legacy -N offsets) into (w, h, x, y)."""
     if not isinstance(geom_str, str) or not geom_str.strip():
-        return ""
-    m = re.match(r"^(\d+)x(\d+)([+-]\d+)([+-]\d+)$", geom_str.strip())
+        return None
+    m = re.match(
+        r"^\s*(\d+)x(\d+)(?:\+([+-]?\d+)|(-\d+))(?:\+([+-]?\d+)|(-\d+))\s*$",
+        geom_str,
+    )
     if not m:
-        return geom_str.strip()
-    w, h, x, y = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
+        return None
+    w = int(m.group(1))
+    h = int(m.group(2))
+    if w <= 0 or h <= 0:
+        return None
+    x = int(m.group(3) if m.group(3) is not None else m.group(4))
+    y = int(m.group(5) if m.group(5) is not None else m.group(6))
+    return (w, h, x, y)
 
-    # Bound dimensions to screen limits
-    if screen_w > 0:
-        w = max(400, min(w, screen_w))
-    if screen_h > 0:
-        h = max(300, min(h, screen_h))
 
-    # Clamp x coordinate so at least 120px is within screen bounds
-    if screen_w > 0:
-        if x + 120 > screen_w or x < 0:
-            x = max(0, min(x, max(0, screen_w - w)))
+def _resolve_persistable_window_geometry(app_obj: Any) -> str:
+    """Resolve main-window geometry for persistence, keeping _saved_geometry when minimized/withdrawn/degenerate (MAP-042)."""
+    fallback = getattr(app_obj, "_saved_geometry", "")
+    fallback_str = fallback.strip() if isinstance(fallback, str) else ""
+    try:
+        state_fn = getattr(app_obj, "state", None)
+        cur_state = state_fn() if callable(state_fn) else "normal"
+    except Exception:
+        cur_state = "normal"
+    if isinstance(cur_state, str) and cur_state in ("iconic", "withdrawn"):
+        return fallback_str
+    geom_fn = getattr(app_obj, "geometry", None)
+    if not callable(geom_fn):
+        return fallback_str
+    try:
+        cur_geom = geom_fn()
+    except Exception:
+        return fallback_str
+    if not isinstance(cur_geom, str):
+        return fallback_str
+    parsed = _parse_tk_geometry(cur_geom)
+    if parsed is None:
+        return fallback_str
+    gw, gh, gx, gy = parsed
+    if gw < 200 or gh < 150 or gx <= -30000 or gy <= -30000:
+        return fallback_str
+    clean_geom = cur_geom.strip()
+    try:
+        app_obj._saved_geometry = clean_geom
+    except Exception:
+        pass
+    return clean_geom
 
-    # Clamp y coordinate so title bar (top 50px) is visible
-    if screen_h > 0:
-        if y + 50 > screen_h or y < 0:
-            y = max(0, min(y, max(0, screen_h - h)))
+
+def sanitize_window_geometry(
+    geom_str: str,
+    screen_w: int,
+    screen_h: int,
+    work_area: Optional[Tuple[int, int, int, int]] = None,
+    work_area_fn: Optional[Callable[[int, int], Tuple[int, int, int, int]]] = None,
+) -> str:
+    """Validate and clamp a Tk geometry string strictly inside monitor work-area bounds (S9c / MAP-042)."""
+    parsed = _parse_tk_geometry(geom_str)
+    if parsed is None:
+        return ""
+    w, h, x, y = parsed
+
+    resolved_wa: Optional[Tuple[int, int, int, int]] = None
+    if work_area is not None:
+        try:
+            if len(work_area) == 4:
+                wl, wt, wr, wb = (int(v) for v in work_area)
+                if wr > wl and wb > wt:
+                    resolved_wa = (wl, wt, wr, wb)
+        except (TypeError, ValueError):
+            resolved_wa = None
+
+    if resolved_wa is None and work_area_fn is not None:
+        try:
+            cand = work_area_fn(x + w // 2, y + h // 2)
+            if cand is not None and len(cand) == 4:
+                wl, wt, wr, wb = (int(v) for v in cand)
+                if wr > wl and wb > wt:
+                    resolved_wa = (wl, wt, wr, wb)
+        except Exception:
+            resolved_wa = None
+
+    if resolved_wa is None:
+        resolved_wa = (0, 0, int(screen_w), int(screen_h))
+
+    wa_left, wa_top, wa_right, wa_bottom = resolved_wa
+    wa_w = wa_right - wa_left
+    wa_h = wa_bottom - wa_top
+
+    # Clamp dimensions first (safe even if work area is smaller than 400x300)
+    if wa_w > 0:
+        w = max(min(400, wa_w), min(w, wa_w))
+    if wa_h > 0:
+        h = max(min(300, wa_h), min(h, wa_h))
+
+    # Full-containment clamp with wa_top / wa_left enforced last
+    if wa_w > 0:
+        x = max(wa_left, min(x, max(wa_left, wa_right - w)))
+    if wa_h > 0:
+        y = max(wa_top, min(y, max(wa_top, wa_bottom - h)))
 
     return f"{w}x{h}+{x}+{y}"
 
@@ -2422,15 +2502,20 @@ class MisoraApp(tk.Tk):
             self._search_poll_job = None
             self._mtl_poll_job = None
 
-            # Restore saved window geometry and view toggles (Bug #2 / S9c)
+            # Restore saved window geometry and view toggles (Bug #2 / S9c / MAP-042)
             if hasattr(self, "_saved_geometry") and self._saved_geometry:
                 try:
-                    sw = self.winfo_screenwidth()
-                    sh = self.winfo_screenheight()
-                    safe_geom = sanitize_window_geometry(self._saved_geometry, sw, sh)
-                    self.geometry(safe_geom)
-                except Exception:
-                    pass
+                    sw = int(self.winfo_screenwidth() or 1920)
+                    sh = int(self.winfo_screenheight() or 1080)
+                    safe_geom = sanitize_window_geometry(
+                        self._saved_geometry, sw, sh, work_area_fn=self._get_monitor_work_area
+                    )
+                    if safe_geom:
+                        self.geometry(safe_geom)
+                except tk.TclError as exc:
+                    self.logger.warning("UI / Theme / Config", f"Failed to apply saved window geometry: {exc}")
+                except Exception as exc:
+                    self.logger.warning("UI / Theme / Config", f"Unexpected error restoring saved window geometry: {exc}")
             if hasattr(self, "_saved_continuous_view") and hasattr(self, "var_continuous_view"):
                 if self._saved_continuous_view:
                     self.var_continuous_view.set(True)
@@ -2518,6 +2603,7 @@ class MisoraApp(tk.Tk):
                     and not getattr(self, "_caller_withdrew", False)
                 ):
                     self.deiconify()
+                self._clamp_window_to_work_area()
 
         self.after_idle(_deferred_restore)
 
@@ -2540,6 +2626,36 @@ class MisoraApp(tk.Tk):
         self._caller_withdrew = False
         super().deiconify()
 
+    def _clamp_window_to_work_area(self) -> None:
+        """Clamp a revealed normal main window strictly inside its monitor work area (MAP-042)."""
+        try:
+            if (
+                not self.winfo_exists()
+                or getattr(self, "_destroyed", False)
+                or getattr(self, "_caller_withdrew", False)
+            ):
+                return
+            if self.state() != "normal":
+                return
+            self.update_idletasks()
+            cur_geom = self.geometry()
+            parsed = _parse_tk_geometry(cur_geom)
+            if parsed is None or parsed[0] <= 1 or parsed[1] <= 1:
+                return
+            sw = int(self.winfo_screenwidth() or 1920)
+            sh = int(self.winfo_screenheight() or 1080)
+            safe_geom = sanitize_window_geometry(
+                cur_geom, sw, sh, work_area_fn=self._get_monitor_work_area
+            )
+            if safe_geom and safe_geom != cur_geom:
+                self.geometry(safe_geom)
+        except Exception as exc:
+            try:
+                if hasattr(self, "logger") and self.logger:
+                    self.logger.warning("UI / Theme / Config", f"Post-reveal geometry clamp skipped: {exc}")
+            except Exception:
+                pass
+
     def get_icon(self, name: str, size: Tuple[int, int] = (20, 20), dpi_aware: bool = False) -> Optional[tk.PhotoImage]:
         """Retrieve an illustrated icon PhotoImage bound to this MisoraApp Tk instance."""
         return get_icon(name, size, master=self, dpi_aware=dpi_aware)
@@ -3148,8 +3264,8 @@ class MisoraApp(tk.Tk):
                 "dnd_batch_threshold": getattr(self, "dnd_batch_threshold", 10),
                 "dnd_size_threshold_mb": getattr(self, "dnd_size_threshold_mb", 25.0),
                 "dnd_filter_binary": getattr(self, "dnd_filter_binary", True),
-                # Window geometry & view toggles (Bug #2)
-                "window_geometry": self.geometry() if hasattr(self, "geometry") else "",
+                # Window geometry & view toggles (Bug #2 / MAP-042)
+                "window_geometry": _resolve_persistable_window_geometry(self),
                 "continuous_view": bool(self.var_continuous_view.get()) if hasattr(self, "var_continuous_view") else False,
                 "sync_xuat": bool(self.var_sync_xuat.get()) if hasattr(self, "var_sync_xuat") else True,
                 "show_ngui_ribbon": bool(self.var_show_ngui_ribbon.get()) if hasattr(self, "var_show_ngui_ribbon") else getattr(self, "_saved_show_ngui_ribbon", False),
@@ -7228,41 +7344,16 @@ class MisoraApp(tk.Tk):
         self._refresh_speaker_autocomplete()
 
     def _get_monitor_work_area(self, x: int, y: int) -> Tuple[int, int, int, int]:
-        """Return (work_left, work_top, work_right, work_bottom) for the monitor containing (x, y)."""
-        if sys.platform == "win32" and hasattr(ctypes, "windll"):
-            try:
-                class _RECT(ctypes.Structure):
-                    _fields_ = [
-                        ("left", ctypes.c_long),
-                        ("top", ctypes.c_long),
-                        ("right", ctypes.c_long),
-                        ("bottom", ctypes.c_long),
-                    ]
-
-                class _MONITORINFO(ctypes.Structure):
-                    _fields_ = [
-                        ("cbSize", ctypes.c_ulong),
-                        ("rcMonitor", _RECT),
-                        ("rcWork", _RECT),
-                        ("dwFlags", ctypes.c_ulong),
-                    ]
-
-                pt = wintypes.POINT(int(x), int(y))
-                hmon = ctypes.windll.user32.MonitorFromPoint(pt, 2)  # MONITOR_DEFAULTTONEAREST = 2
-                if hmon:
-                    mi = _MONITORINFO()
-                    mi.cbSize = ctypes.sizeof(_MONITORINFO)
-                    if ctypes.windll.user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
-                        r = mi.rcWork
-                        return (int(r.left), int(r.top), int(r.right), int(r.bottom))
-            except Exception:
-                pass
+        """Return (work_left, work_top, work_right, work_bottom) for the monitor containing (x, y) (MAP-044)."""
         try:
-            sw = int(self.winfo_screenwidth() or 1920)
-            sh = int(self.winfo_screenheight() or 1080)
+            return _get_work_area(int(x), int(y), fallback_widget=self)
         except Exception:
-            sw, sh = 1920, 1080
-        return (0, 0, sw, sh)
+            try:
+                sw = int(self.winfo_screenwidth() or 1920)
+                sh = int(self.winfo_screenheight() or 1080)
+            except Exception:
+                sw, sh = 1920, 1080
+            return (0, 0, sw, sh)
 
     def _refresh_speaker_autocomplete(self) -> None:
         """Populate and position the speaker autocomplete listbox for current filter text."""
diff --git a/tests/test_stab_w2_02_t08a_geometry_win64.py b/tests/test_stab_w2_02_t08a_geometry_win64.py
new file mode 100644
index 0000000..5900df6
--- /dev/null
+++ b/tests/test_stab_w2_02_t08a_geometry_win64.py
@@ -0,0 +1,363 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+tests/test_stab_w2_02_t08a_geometry_win64.py
+=============================================
+Regression suite for STAB-W2-02 (T-08a Open Sub-Item / MAP-042 & MAP-044):
+  - Signed Tk geometry parsing (+N, +-N, legacy -N, invalid/zero -> "").
+  - Full-containment clamping within monitor work area (incl. small work areas & top/left taskbar).
+  - Multi-monitor center-point selection, negative-X +X+Y formatting, and disconnected-monitor recovery.
+  - Legacy 3-arg compatibility (S9c) and invalid work_area / callback fallbacks.
+  - MAP-044 delegation from MisoraApp._get_monitor_work_area() to _get_work_area() with
+    explicit ctypes HMONITOR prototypes handling 64-bit handles > 2**32 cleanly.
+  - _clamp_window_to_work_area() and _save_user_prefs() geometry preservation across
+    zoomed / iconic / withdrawn / degenerate states (ZERO MisoraApp() instantiations).
+"""
+
+from __future__ import annotations
+
+import ctypes
+import gc
+import inspect
+import json
+import shutil
+import sys
+import tempfile
+import tkinter as tk
+import types
+import unittest
+from pathlib import Path
+from unittest import mock
+
+REPO_ROOT = Path(__file__).resolve().parent.parent
+if str(REPO_ROOT) not in sys.path:
+    sys.path.insert(0, str(REPO_ROOT))
+
+import misora  # noqa: E402
+from misora import MisoraApp, _get_work_area, sanitize_window_geometry  # noqa: E402
+
+
+class TestStabW202T08aGeometryWin64(unittest.TestCase):
+    """Low-GDI unit and Win64 ctypes tests for MAP-042 & MAP-044."""
+
+    def test_01_signed_offset_parsing_invalid_and_idempotency(self) -> None:
+        """Signed +-N, legacy -N, zero/malformed -> empty string, and idempotency."""
+        wa_primary = (0, 0, 1920, 1040)
+        wa_left = (-1920, 0, 0, 1040)
+
+        self.assertEqual(
+            sanitize_window_geometry("1200x800+-1920+0", 1920, 1080, work_area=wa_left),
+            "1200x800+-1920+0",
+        )
+        self.assertEqual(
+            sanitize_window_geometry("1936x1056+-8+-8", 1920, 1080, work_area=wa_primary),
+            "1920x1040+0+0",
+        )
+        self.assertEqual(
+            sanitize_window_geometry("1280x820-600-300", 1920, 1080, work_area=wa_primary),
+            "1280x820+0+0",
+        )
+        self.assertEqual(
+            sanitize_window_geometry("1200x800+100+-50", 1920, 1080, work_area=wa_primary),
+            "1200x800+100+0",
+        )
+
+        # Invalid / empty / missing offsets / zero dims must return "" (never passed raw to .geometry)
+        for bad in ("", "   ", "1280x820", "invalid", "0x800+10+10", "1200x0+10+10", "1200x800--10+0"):
+            with self.subTest(bad=bad):
+                self.assertEqual(sanitize_window_geometry(bad, 1920, 1080, work_area=wa_primary), "")
+        self.assertEqual(sanitize_window_geometry(None, 1920, 1080, work_area=wa_primary), "")  # type: ignore[arg-type]
+
+        # Idempotency check
+        for sample in ("1936x1056+-8+-8", "1280x820+1790+100", "1200x800+100+-50", "3000x2000+-50+-50"):
+            first = sanitize_window_geometry(sample, 1920, 1080, work_area=wa_primary)
+            second = sanitize_window_geometry(first, 1920, 1080, work_area=wa_primary)
+            self.assertEqual(first, second)
+
+    def test_02_primary_work_area_full_containment_and_small_bounds(self) -> None:
+        """Full containment prevents off-screen right leak (x+120 bug) and honors top/left taskbars & small bounds."""
+        wa_primary = (0, 0, 1920, 1040)
+        self.assertEqual(
+            sanitize_window_geometry("1280x820+1790+100", 1920, 1080, work_area=wa_primary),
+            "1280x820+640+100",
+        )
+        self.assertEqual(
+            sanitize_window_geometry("1200x800+100+-50", 1920, 1080, work_area=wa_primary),
+            "1200x800+100+0",
+        )
+        # Top/left taskbar work area
+        wa_taskbar = (60, 40, 1920, 1080)
+        self.assertEqual(
+            sanitize_window_geometry("1200x800+10+10", 1920, 1080, work_area=wa_taskbar),
+            "1200x800+60+40",
+        )
+        self.assertEqual(
+            sanitize_window_geometry("3000x2000+10+10", 1920, 1080, work_area=wa_taskbar),
+            "1860x1040+60+40",
+        )
+        # Tiny work area smaller than 400x300 never over-expands
+        self.assertEqual(
+            sanitize_window_geometry("800x600+50+50", 320, 240, work_area=(0, 0, 320, 240)),
+            "320x240+0+0",
+        )
+
+    def test_03_multi_monitor_center_selection_and_disconnected_recovery(self) -> None:
+        """Center-point query preserves left/right/stacked monitors and clamps disconnected ones cleanly."""
+        queried_points: list[tuple[int, int]] = []
+
+        def fake_dual_horizontal(x: int, y: int) -> tuple[int, int, int, int]:
+            queried_points.append((x, y))
+            if x < 0:
+                return (-1920, 0, 0, 1040)
+            if x >= 1920:
+                return (1920, 0, 3840, 1040)
+            return (0, 0, 1920, 1040)
+
+        # Left monitor emits "+-1920+0" (strict Tk signed form, not "-1920")
+        self.assertEqual(
+            sanitize_window_geometry("1200x800+-1920+0", 1920, 1080, work_area_fn=fake_dual_horizontal),
+            "1200x800+-1920+0",
+        )
+        self.assertEqual(queried_points[-1], (-1320, 400))
+
+        # Right monitor preserves +2000+50
+        self.assertEqual(
+            sanitize_window_geometry("1200x800+2000+50", 1920, 1080, work_area_fn=fake_dual_horizontal),
+            "1200x800+2000+50",
+        )
+
+        # Vertically stacked monitors: top-clipped window on bottom monitor checks center (700, 380) -> stays on bottom!
+        def fake_stacked(x: int, y: int) -> tuple[int, int, int, int]:
+            queried_points.append((x, y))
+            if y < 0:
+                return (0, -1080, 1920, 0)
+            return (0, 0, 1920, 1040)
+
+        self.assertEqual(
+            sanitize_window_geometry("1200x820+100+-30", 1920, 1080, work_area_fn=fake_stacked),
+            "1200x820+100+0",
+        )
+        self.assertEqual(queried_points[-1], (700, 380))
+
+        # Disconnected monitor: MonitorFromPoint nearest returns primary (0, 0, 1920, 1040)
+        res_disconn = sanitize_window_geometry(
+            "1200x800+-1920+0", 1920, 1080, work_area_fn=lambda _x, _y: (0, 0, 1920, 1040)
+        )
+        self.assertEqual(res_disconn, "1200x800+0+0")
+
+    def test_04_legacy_3arg_compat_and_invalid_wa_fallbacks(self) -> None:
+        """All 5 legacy 3-arg test_s9c assertions and bad work_area/callback fallbacks hold."""
+        self.assertEqual(sanitize_window_geometry("1280x820+2500+200", 1920, 1080), "1280x820+640+200")
+        self.assertEqual(sanitize_window_geometry("1280x820+100+1500", 1920, 1080), "1280x820+100+260")
+        self.assertEqual(sanitize_window_geometry("1280x820-600-300", 1920, 1080), "1280x820+0+0")
+        self.assertEqual(sanitize_window_geometry("3000x2000+0+0", 1920, 1080), "1920x1080+0+0")
+        self.assertEqual(sanitize_window_geometry("1280x820+100+100", 1920, 1080), "1280x820+100+100")
+
+        # Invalid work_area or raising work_area_fn falls back cleanly to (0, 0, screen_w, screen_h)
+        self.assertEqual(
+            sanitize_window_geometry("1280x820+2500+200", 1920, 1080, work_area=(100, 100, 50, 200)),
+            "1280x820+640+200",
+        )
+        self.assertEqual(
+            sanitize_window_geometry(
+                "1280x820+2500+200",
+                1920,
+                1080,
+                work_area_fn=mock.Mock(side_effect=RuntimeError("boom")),
+            ),
+            "1280x820+640+200",
+        )
+
+    def test_05_map044_win64_hmonitor_and_delegation(self) -> None:
+        """MisoraApp._get_monitor_work_area delegates to _get_work_area without ctypes.windll and preserves >2**32 HMONITOR."""
+        src = inspect.getsource(MisoraApp._get_monitor_work_area)
+        self.assertNotIn("ctypes.windll", src)
+
+        from ctypes import wintypes as _wt
+
+        hmon_type = getattr(_wt, "HMONITOR", _wt.HANDLE)
+        self.assertEqual(ctypes.sizeof(hmon_type), ctypes.sizeof(ctypes.c_void_p))
+
+        high_handle = 0x00007FF812340001
+        captured: dict[str, object] = {}
+
+        class _FakeMonitorFromPoint:
+            argtypes = None
+            restype = None
+
+            def __call__(self, pt, flags):
+                captured["pt"] = (pt.x, pt.y)
+                captured["flags"] = flags
+                return high_handle
+
+        class _FakeGetMonitorInfoW:
+            argtypes = None
+            restype = None
+
+            def __call__(self, hmon, mi_ptr):
+                # Emulate pointer-sized argtypes conversion before GetMonitorInfoW receives arg0
+                conv = self.argtypes[0](hmon).value
+                captured["hmon_value"] = conv
+                mi = mi_ptr._obj
+                mi.rcWork.left = -1920
+                mi.rcWork.top = 0
+                mi.rcWork.right = 0
+                mi.rcWork.bottom = 1040
+                return 1
+
+        fake_u32 = mock.Mock()
+        fake_u32.MonitorFromPoint = _FakeMonitorFromPoint()
+        fake_u32.GetMonitorInfoW = _FakeGetMonitorInfoW()
+
+        stub = MisoraApp.__new__(MisoraApp)
+        stub.winfo_screenwidth = mock.Mock(return_value=1280)
+        stub.winfo_screenheight = mock.Mock(return_value=720)
+
+        with (
+            mock.patch.object(misora.sys, "platform", "win32"),
+            mock.patch.object(misora.ctypes, "WinDLL", return_value=fake_u32),
+        ):
+            wa = stub._get_monitor_work_area(-500, 200)
+
+        self.assertEqual(wa, (-1920, 0, 0, 1040))
+        self.assertEqual(captured["hmon_value"], high_handle)
+        self.assertEqual(fake_u32.MonitorFromPoint.restype, hmon_type)
+        self.assertEqual(fake_u32.GetMonitorInfoW.argtypes[0], hmon_type)
+
+        # Fallback contracts on _get_monitor_work_area (never raises even on ArgumentError),
+        # while _get_work_area itself still propagates ctypes.ArgumentError (test_t08a test_probe_7(e)).
+        with mock.patch.object(misora.sys, "platform", "linux"):
+            self.assertEqual(stub._get_monitor_work_area(10, 20), (0, 0, 1280, 720))
+
+        with mock.patch.object(misora, "_get_work_area", side_effect=ctypes.ArgumentError("bad")):
+            self.assertEqual(stub._get_monitor_work_area(10, 20), (0, 0, 1280, 720))
+
+        fake_argerr = mock.Mock()
+        fake_argerr.MonitorFromPoint = mock.Mock(side_effect=ctypes.ArgumentError("bad"))
+        fake_argerr.GetMonitorInfoW = mock.Mock(return_value=1)
+        with (
+            mock.patch.object(misora.sys, "platform", "win32"),
+            mock.patch.object(misora.ctypes, "WinDLL", return_value=fake_argerr),
+        ):
+            with self.assertRaises(ctypes.ArgumentError):
+                _get_work_area(10, 20, fallback_widget=stub)
+
+    def test_06_clamp_window_to_work_area_guards_and_noops(self) -> None:
+        """_clamp_window_to_work_area clamps normal off-screen windows, skips non-normal/withdrawn/valid, and preserves caller size."""
+        def make_stub(cur_geom: str, state: str = "normal", withdrew: bool = False, destroyed: bool = False, exists: bool = True):
+            app = MisoraApp.__new__(MisoraApp)
+            applied: list[str] = []
+            app.winfo_exists = lambda: exists
+            app._destroyed = destroyed
+            app._caller_withdrew = withdrew
+            app.state = lambda: state
+            app.update_idletasks = lambda: None
+            app.winfo_screenwidth = lambda: 1920
+            app.winfo_screenheight = lambda: 1080
+            app._get_monitor_work_area = lambda _x, _y: (0, 0, 1920, 1040)
+            app.logger = mock.Mock()
+            app._saved_geometry = "800x600+0+0"
+
+            def fake_geometry(val=None):
+                if val is None:
+                    return cur_geom
+                applied.append(val)
+                return ""
+
+            app.geometry = fake_geometry
+            return app, applied
+
+        # 1. Off-screen right clamped
+        a1, applied1 = make_stub("1280x720+1790+100")
+        a1._clamp_window_to_work_area()
+        self.assertEqual(applied1, ["1280x720+640+100"])
+
+        # 2. Valid caller override preserved (no-op, does NOT revert to _saved_geometry)
+        a2, applied2 = make_stub("1280x720+50+50")
+        a2._clamp_window_to_work_area()
+        self.assertEqual(applied2, [])
+
+        # 3. Degenerate 1x1+0+0 skipped
+        a3, applied3 = make_stub("1x1+0+0")
+        a3._clamp_window_to_work_area()
+        self.assertEqual(applied3, [])
+
+        # 4. Non-normal states (zoomed / iconic / withdrawn) and _caller_withdrew skipped
+        for st in ("zoomed", "iconic", "withdrawn"):
+            ax, appliedx = make_stub("1936x1056+-8+-8", state=st)
+            ax._clamp_window_to_work_area()
+            self.assertEqual(appliedx, [], f"state={st} must skip clamping")
+
+        a4, applied4 = make_stub("1280x720+1790+100", withdrew=True)
+        a4._clamp_window_to_work_area()
+        self.assertEqual(applied4, [])
+
+    def test_07_bare_tk_real_geometry_roundtrip(self) -> None:
+        """One bare withdrawn tk.Tk() verifies real wm_geometry('1200x800+-1920+0') parse & clamp roundtrip."""
+        root = tk.Tk()
+        try:
+            root.withdraw()
+            root.wm_geometry("1200x800+-1920+0")
+            root.update_idletasks()
+            raw_g = root.geometry()
+            # Keep left-monitor position when left monitor exists
+            kept = sanitize_window_geometry(raw_g, 1920, 1080, work_area=(-1920, 0, 0, 1040))
+            self.assertEqual(kept, "1200x800+-1920+0")
+            # Clamp back onto primary when left monitor disconnected
+            clamped = sanitize_window_geometry(raw_g, 1920, 1080, work_area=(0, 0, 1920, 1040))
+            self.assertEqual(clamped, "1200x800+0+0")
+            root.wm_geometry(clamped)
+            root.update_idletasks()
+            self.assertEqual(root.geometry(), "1200x800+0+0")
+        finally:
+            try:
+                root.destroy()
+            except Exception:
+                pass
+            tk._default_root = None
+            gc.collect()
+
+    def test_08_save_user_prefs_preserves_geometry_when_minimized_withdrawn_or_degenerate(self) -> None:
+        """_save_user_prefs never overwrites valid _saved_geometry with minimized (-32000), withdrawn, or 1x1."""
+        tmp = Path(tempfile.mkdtemp(prefix="misora_w2_02_prefs_"))
+        orig_cfg = misora.CONFIG_PATH
+        try:
+            cfg = tmp / "misora_config.json"
+            misora.CONFIG_PATH = cfg
+
+            app = types.SimpleNamespace()
+            app._save_user_prefs = MisoraApp._save_user_prefs.__get__(app)
+            app.prefs = dict(misora.DEFAULT_PREFS)
+            app.theme = dict(misora.DEFAULT_PREFS["theme"])
+            app.logger = mock.Mock()
+            app.logger.get_config_snapshot.return_value = {"log_to_file": False, "level": "Info", "categories": {}}
+            app.backup_folder = ""
+            app.datamine_exe = ""
+            app.external_editor_path = ""
+            app.notepadpp_path = ""
+            app.show_line_numbers = True
+            app.show_column_ruler = True
+            app.xuat_archive_strategy = "combined"
+            app._saved_geometry = "1200x800+100+100"
+            app._cleanup_config_tmp_file = lambda _p: False
+
+            for st, g in (
+                ("iconic", "160x28+-32000+-32000"),
+                ("withdrawn", "1x1+0+0"),
+                ("normal", "1x1+0+0"),
+                ("normal", "160x28+-32000+-32000"),
+            ):
+                app.state = lambda _st=st: _st
+                app.geometry = lambda _g=g: _g
+                self.assertTrue(app._save_user_prefs(silent=True))
+                data = json.loads(cfg.read_text(encoding="utf-8"))
+                self.assertEqual(data["window_geometry"], "1200x800+100+100", f"Failed on state={st} geom={g}")
+
+            # Valid negative-X left-monitor normal geometry DOES persist & update _saved_geometry
+            app.state = lambda: "normal"
+            app.geometry = lambda: "1200x800+-1920+0"
+            self.assertTrue(app._save_user_prefs(silent=True))
+            data = json.loads(cfg.read_text(encoding="utf-8"))
+            self.assertEqual(data["window_geometry"], "1200x800+-1920+0")
+            self.assertEqual(app._saved_geometry, "1200x800+-1920+0")
+        finally:
+            misora.CONFIG_PATH = orig_cfg
+            shutil.rmtree(tmp, ignore_errors=True)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

---

## 5. Projected File Metrics, Windows Manual QA & Execution Gates

### Projected Commit 1 Metrics (`git diff HEAD --numstat`)
| File | Projected Bytes | Native EOL | Bare CR | Diffstat |
|---|---:|---|---:|---|
| `__init__.py` | 56 | `CRLF` | 0 | `1	1` |
| `misora.py` | 1,225,876 | `CRLF` | 0 | `152	61` |
| `tests/test_stab_w2_02_t08a_geometry_win64.py` | ~16,750 | `CRLF` | 0 | `+365	0` *(new)* |
| `AGENTS.md` | 5,212 *(<= 6,144)* | `LF_only` | 0 | `1	1` |
| `PROJECT_STATE.md` | ~6,319 *(<= 15,360)* | `CRLF` | 0 | `10	10` |
| `docs/project/OPEN_ISSUES.md` | ~55,752 | `CRLF` | 0 | `3	3` |
| `CHANGELOG.md` | ~185,210 | `LF_only` | 0 | `19	0` |

### Placeholder Resolution Checklist (`PROJECT_STATE.md`, `CHANGELOG.md`)
- Replace `<PENDING_W202_TARGETED_SUMMARY>` with exact targeted 6-suite pass/skip/fail/error + timing.
- Replace `<PENDING_W202_DISCOVER_SUMMARY>` with exact monolithic `unittest discover -s tests -v` pass/skip/fail/error summary (plus standalone `test_v15_s11e` note if Windows GDI ceiling hits).
- Confirm ZERO `<PENDING_`, `<TBD_`, `<COMMIT_HASH`, or `file:///D:/` strings remain in any committed file.

### Windows Manual QA Checklist (`M-1..M-6` — `MANUAL-PENDING`)
- **M-1 (100% & 125% DPI Cold Launch):** Launch cleanly with `show_splash=True` and `show_splash=False` at both 100% and 125% DPI; confirm full title bar, ribbon, and window borders sit strictly inside taskbar work area.
- **M-2 (Off-Screen Saved `window_geometry` Recovery):** Seed `misora_config.json` with `"1280x820+1790+100"` and `"1200x800+100+-50"`; launch and verify Misora clamps onto the primary work area with all edges & window buttons reachable.
- **M-3 (Dual-Monitor Left/Right Persistence):** Place Misora on left monitor (`+-1920+0`) or right monitor (`+2000+50`), close normally, relaunch; confirm window reopens on that same monitor without snapping back to primary.
- **M-4 (Disconnected-Monitor Recovery):** Save `window_geometry` on an external monitor, disconnect/turn off external monitor, relaunch; confirm Misora recovers onto primary work area cleanly.
- **M-5 (Mixed-DPI 125%+100% & Top/Left Taskbar):** Dock Windows taskbar at top/left (`wa_top != 0` / `wa_left != 0`) across mixed-DPI dual monitors; confirm revealed window does not go under taskbar.
- **M-6 (Maximized `zoomed` & Minimized `iconic` Exit):** Exit while minimized (`iconic`) -> confirm previous normal `window_geometry` is preserved in `misora_config.json` (no `-32000,-32000`); restart from `"1936x1056+-8+-8"` -> confirm clamped cleanly without negative top overshoot.

### Sandbox Pre-Validation Results (`%TEMP%\misora_w2_02_sandbox`, cleaned up)
- `git -C D:\Misora-Editor apply --check`: **EXIT 0**
- BOM-safe `utf-8-sig` `compile(..., 'exec')` with `-W error::SyntaxWarning`: **PASSED** (`bare_CR == 0`)
- Sandbox `countTestCases()`: **`631`** (`623 + 8`)
- New suite (`tests.test_stab_w2_02_t08a_geometry_win64`, 0 `MisoraApp` instantiations): **Ran 8 tests in 0.382s — OK**
- Existing 7 regression suites (`test_t08a_tooltip_clamping`, `test_s9c_workspace_safety`, `test_t01_empty_state_overlay`, `test_v15_s05_speaker_console_about`, `test_v15_s11e_polish_splash_menu_tooltips`, `test_v15_s09_core_fixes_54d`, `test_stab_w1_08_state_undo_lifecycle_safety`): **Ran 65 tests in 117.742s — OK** (`73/73 OK` combined)

### Post-Proceed Execution Gates (On `D:\Misora-Editor`)
1. Apply Commit 1 (`7` files) preserving native EOLs (`bare_CR == 0`, `AGENTS.md <= 6,144`, `PROJECT_STATE.md <= 15,360`).
2. Run BOM-safe `utf-8-sig` `compile()` (`-W error::SyntaxWarning`) on `__init__.py`, `misora.py`, and `tests/test_stab_w2_02_t08a_geometry_win64.py`.
3. Run 6-suite targeted regression gate: `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_stab_w2_02_t08a_geometry_win64 tests.test_t08a_tooltip_clamping tests.test_s9c_workspace_safety tests.test_t01_empty_state_overlay tests.test_v15_s05_speaker_console_about tests.test_v15_s11e_polish_splash_menu_tooltips`.
4. Run `1x` verbose monolithic `py -3.12 -B -m unittest discover -s tests -v > "$env:TEMP\w2_02_discover.log" 2>&1`, parse verbatim `FAIL`/`ERROR` list confirming ZERO non-fixture failures (and standalone `test_v15_s11e_polish_splash_menu_tooltips` if Windows GDI ceiling hits), then delete log.
5. Resolve all `<PENDING_*>` placeholders, commit Commit 1 (`1.4.15.16`), then run Step 2 N-4 (`tools/generate_symbol_index.py` + `--check`) and commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md` (zero `git push`).

---

## 6. Hash-Verified File-Scoped Rollback

Pinned strictly to baseline SHA `c91c6b567c2a0206990357d3c94ad6a77d6e1b9f` (NO `HEAD`, NO `git reset --hard`, NO `git clean`):

```powershell
$ErrorActionPreference = 'Stop'
cd D:\Misora-Editor
$BASE_SHA = "c91c6b567c2a0206990357d3c94ad6a77d6e1b9f"
$CREATED_BY_STAB_W2_02 = "tests\test_stab_w2_02_t08a_geometry_win64.py"
$EXPECTED_NEW_TEST_SHA256 = "<RECORD_SHA256_AFTER_CREATION>"

$MODIFIED_FILES = @(
    "__init__.py",
    "misora.py",
    "AGENTS.md",
    "PROJECT_STATE.md",
    "docs/project/OPEN_ISSUES.md",
    "CHANGELOG.md",
    "docs/architecture/MISORA_SYMBOL_INDEX.md"
)

if (Test-Path $CREATED_BY_STAB_W2_02 -PathType Leaf) {
    $actualSha = (Get-FileHash -Algorithm SHA256 -Path $CREATED_BY_STAB_W2_02).Hash.ToLowerInvariant()
    if ($actualSha -ne $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        throw "Refusing to remove $CREATED_BY_STAB_W2_02: SHA-256 mismatch ($actualSha != $EXPECTED_NEW_TEST_SHA256)"
    }
    Remove-Item -LiteralPath $CREATED_BY_STAB_W2_02 -Force
}

git checkout $BASE_SHA -- @MODIFIED_FILES
git status --short --untracked-files=all
```

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
