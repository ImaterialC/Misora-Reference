# STAB-W0-01 Implementation Plan (Rev 2) — Wave 0 Test Hygiene & 4-Part Stabilization Version Activation (`1.4.15` -> `1.4.15.1`)

**Phase:** Phase 1 (`/plan`, STRICT READ-ONLY in `D:\Misora-Editor`)  
**Revision:** **Rev 2** (folding all 3 Qwen refinements + all 7 GPT-6 conditions)  
**Target Repository:** `D:\Misora-Editor` (`main`)  
**Baseline Editor HEAD:** `41282820ce0554694fb92c39c7ea8fe7e6202cd5`  
**Reference `MASTER_AUDIT_MAP.md` Provenance Commit:** `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (short `63035967`)  
**Reference HEAD (pre-Rev 2):** `ae38264b0c0e266f2afbaaf2cb3c54977b665549`  
**Target Version:** `1.4.15.1` (internal stabilization patch; latest released remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)  
**Status:** `PROPOSAL` — awaiting one-time Project Lead `STAB-W0-01` Execution Charter (`Proceed`).

---

## 1. Preflight & Baseline Verification

All checks below were executed read-only with `py -3.12 -B` (zero `.pyc` writes, zero `compileall`, zero file edits in `D:\Misora-Editor`):

| Check | Command / Source | Observed Result |
|---|---|---|
| Editor `HEAD` | `git -C D:\Misora-Editor rev-parse HEAD` | `41282820ce0554694fb92c39c7ea8fe7e6202cd5` |
| Editor Working Tree | `git -C D:\Misora-Editor status --short --untracked-files=all` | Clean (empty) |
| Reference `HEAD` (pre-Rev 2) | `git -C D:\Reference\Misora-Reference rev-parse HEAD` | `ae38264b0c0e266f2afbaaf2cb3c54977b665549` |
| Root `__init__.__version__` | `D:\Misora-Editor\__init__.py:2` | `"1.4.15"` |
| Discovered Test Count | `py -3.12 -B -c "import unittest; s = unittest.defaultTestLoader.discover('tests'); print('countTestCases:', s.countTestCases())"` | `countTestCases: 516` |
| Symbol Index Check | `py -3.12 -B tools\generate_symbol_index.py --check` | `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` |
| Pre-Plan `.pyc` Count | `(Get-ChildItem -Path D:\Misora-Editor -Recurse -Filter *.pyc -Force).Count` | `125` |
| BOM-Safe In-Memory `compile()` | `py -3.12 -B -c "... [compile(p.read_text(encoding='utf-8-sig'), str(p), 'exec') for p in files] ..."` | `BOM-safe compile OK, count: 105` |
| `CREATE ONLY` Config Preflight | `Test-Path D:\Misora-Editor\misora_config.default.json -PathType Leaf` | `False` (required before creation; **HARD STOP** if `True`) |
| `test_probe_8` Repo-Wide Grep | Python scan across all `.py`, `.md`, `.txt`, `.json` in `D:\Misora-Editor` | **1 hit** (`tests/test_v15_s01_stability_remediation.py:424`) — safe to rename |
| `file:///D:/Reference` & `db575a36` Grep | Python scan across `D:\Misora-Editor` | **2 hits** (`docs/project/OPEN_ISSUES.md:132`, `PROJECT_STATE.md:53`) — both cleaned in Commit 1 |

---

## 2. Verbatim Source & Failure Evidence

### 2.1 Verbatim Failure Output of the 3 Non-Fixture Hygiene Tests

Command:
```powershell
cd D:\Misora-Editor; py -3.12 -B -m unittest tests/test_v15_s01_stability_remediation.py tests/test_phase3_performance_config.py tests/test_s9c_workspace_safety.py
```

Verbatim summary & tracebacks (`Ran 21 tests in 36.261s`, `FAILED (failures=3)`):
```text
======================================================================
FAIL: test_probe_8_rebrand_and_derived_version_1_4_1 (tests.test_v15_s01_stability_remediation.TestV15S01StabilityRemediation.test_probe_8_rebrand_and_derived_version_1_4_1)
[Probe 8 — U00 / U04] __version__ == '1.4.1', derived parity, and 'Misora: Story Editor' rebrand.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_v15_s01_stability_remediation.py", line 426, in test_probe_8_rebrand_and_derived_version_1_4_1
    self.assertEqual(_read_root_version(), "1.4.1")
AssertionError: '1.4.15' != '1.4.1'
- 1.4.15
?      -
+ 1.4.1


======================================================================
FAIL: test_05_clean_committed_config_has_no_machine_paths (tests.test_phase3_performance_config.TestPhase3PerformanceAndConfig.test_05_clean_committed_config_has_no_machine_paths)
Committed default config template must contain clean default values with zero user machine paths.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_phase3_performance_config.py", line 117, in test_05_clean_committed_config_has_no_machine_paths
    self.assertEqual(data.get("saved_opened_files"), [])
AssertionError: Lists differ: ['D:\\$RECYCLE.BIN\\S-1-5-21-1095206761-25[48 chars]y3d'] != []

First list contains 1 additional elements.
First extra element 0:
'D:\\$RECYCLE.BIN\\S-1-5-21-1095206761-2564944947-1919898707-1001\\$R5FY70K\\1354003.unity3d'

- ['D:\\$RECYCLE.BIN\\S-1-5-21-1095206761-2564944947-1919898707-1001\\$R5FY70K\\1354003.unity3d']
+ []

======================================================================
FAIL: test_04_default_config_template_clean (tests.test_s9c_workspace_safety.TestS9cWorkspaceSafety.test_04_default_config_template_clean)
misora_config.default.json must exist with empty machine paths.
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_s9c_workspace_safety.py", line 162, in test_04_default_config_template_clean
    self.assertTrue(default_cfg.is_file(), "misora_config.default.json does not exist")
AssertionError: False is not true : misora_config.default.json does not exist

----------------------------------------------------------------------
Ran 21 tests in 36.261s

FAILED (failures=3)
```

### 2.2 Root-Cause Snippets

1. **`misora_config.json` (gitignored at `.gitignore:19`, local runtime state — MUST NOT be modified):**
   Contains local machine paths (`C:\[Gacha]\PriconneRe-TL`, `D:\$RECYCLE.BIN\...\1354003.unity3d`). `misora_config.default.json` was removed in `e563b25` while `README.md:171` still documents it; `test_phase3::test_05` falls back to `misora_config.json` when `misora_config.default.json` is absent, and `test_s9c::test_04` fails directly on missing `misora_config.default.json`.
   Restoring `misora_config.default.json` (`186` bytes, LF, SHA-256 `17D4C74FE5147721039DD5CBF304B7DC741BA3EBDA510E7720247A63B18B48E6`) resolves both tests without touching `misora_config.json`.

2. **`tests/test_v15_s01_stability_remediation.py:14, 424-439`:**
   - Line 14 docstring hardcodes `__version__ == "1.4.1"`.
   - Line 424 `test_probe_8_rebrand_and_derived_version_1_4_1` (only 1 hit repo-wide) hardcodes `"1.4.1"` and mocks `misora.messagebox.showinfo` expecting `"Version 1.4.1"`, whereas `misora.py:19631-19680` (`on_about()`) uses a modal `tk.Toplevel(self)` (`self._about_dialog`) displaying `f"v{__version__}"`.

3. **`tests/test_v15_s02_fonts_ruler_metrics.py:253`:**
   - `"""Guard 2: Box 0 Summary does not trigger dialogue 50x3 red overflow violation (DEF-04)."""` -> stale `50x3`, update to `54d x 3`.

### 2.3 Exhaustive Audit of Version-Consumer Sites for `"1.4.15.1"` Compatibility

| File & Line(s) | Current Behavior | 4-Part `"1.4.15.1"` Impact | Action Needed |
|---|---|---|---|
| `__init__.py:2` | `__version__ = "1.4.15"` | Authoritative source | Bump to `"1.4.15.1"` |
| `misora.py:179-199, 779, 19676` | `_get_app_version()` reads `__init__.__version__`; displays `v{__version__}` | **Compatible** | None |
| `assets/splash.py:30-43, 131` | `_load_app_version()` parses `__init__.__version__`; displays `v{_VERSION}` | **Compatible** | None |
| `core/mtl_engine.py:29-44, 252, 349` | `_get_app_version()` parses `__init__.__version__`; `User-Agent` header | **Compatible** | None |
| `tests/test_phase4_import_export_preview.py:91` | `self.assertRegex(expected_version, r"^\d+\.\d+\.\d+$")` | **WOULD FAIL** | Update regex to `r"^\d+\.\d+\.\d+(?:\.\d+)?$"` |
| `tests/test_p3_s02_hygiene.py:157` | `self.assertRegex(root_ver, r"^\d+\.\d+\.\d+$")` | **WOULD FAIL** | Update regex to `r"^\d+\.\d+\.\d+(?:\.\d+)?$"` |
| `tests/test_v15_s08_release_gate_stress.py:378, 381, 389` | Uses `"semver"` wording, `r"^\d+\.\d+\.\d+$"` at L381, and `ver_re = re.compile(r"^1\.[345]\.\d+$")` at L389 | **WOULD FAIL** at L381 & misses 4-part literals at L389 | Update L378/L381 to neutral `"project version"` wording + 4-part regex; update L389 `ver_re` to `r"^1\.[345]\.\d+(?:\.\d+)?$"` |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py:346-350, 366, 388, 701` | Hardcodes `"1.4.15"` / `"v1.4.15"` and `r"^\d+\.\d+\.\d+$"` | **WOULD FAIL** | Derive `root_ver = _read_root_init_version()` + 4-part regex |
| `tests/test_v15_s01_stability_remediation.py:14, 424-439` | Hardcodes `"1.4.1"` + mocks `messagebox.showinfo` | **FAILS** | Rename to `test_probe_8_rebrand_and_derived_version`, derive `root_ver`, wrap `_about_dialog` assertions in `try: ... finally:` |

---

## 3. Minimal Unified Diffs (All 13 Commit-1 Files — Pre-Validated via `git apply --check`)

`git -C D:\Misora-Editor apply --check -` exited with **`0`** across all **13** files below.

### 3.1 `__init__.py` (CRLF)
```diff
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15"
+__version__ = "1.4.15.1"
```

### 3.2 `misora_config.default.json` (new file, LF, 186 bytes, SHA-256 `17D4C74FE5147721039DD5CBF304B7DC741BA3EBDA510E7720247A63B18B48E6`)
```diff
--- /dev/null
+++ b/misora_config.default.json
@@ -0,0 +1,9 @@
+{
+  "saved_opened_files": [],
+  "saved_active_file": "",
+  "recent_files": [],
+  "project_folder": "",
+  "bepinex_project_folder": "",
+  "last_opened_dir": "",
+  "window_geometry": ""
+}
```

### 3.3 `tests/test_v15_s01_stability_remediation.py` (LF)
```diff
--- a/tests/test_v15_s01_stability_remediation.py
+++ b/tests/test_v15_s01_stability_remediation.py
@@ -11,7 +11,7 @@
 - BUG-05: Idempotent, producer-safe MisoraLogger.close() even when _file_queue is full.
 - BUG-06: Atomic _is_saving guard placement in save_bundle_story().
 - BONUS-03: On-demand polling & elimination of double bundle load in BulkFileDelta.
-- U00 / U04: Single-source __version__ == "1.4.1" and "Misora: Story Editor" rebrand.
+- U00 / U04: Derived single-source __version__ parity and "Misora: Story Editor" rebrand.
 """
 
 import importlib.util
@@ -421,19 +421,37 @@
         self.assertIs(self.app.current_doc, new_doc)
         self.assertFalse(self.app.is_dirty)
 
-    def test_probe_8_rebrand_and_derived_version_1_4_1(self):
-        """[Probe 8 — U00 / U04] __version__ == '1.4.1', derived parity, and 'Misora: Story Editor' rebrand."""
-        self.assertEqual(_read_root_version(), "1.4.1")
-        self.assertEqual(misora.__version__, "1.4.1")
-        self.assertEqual(splash._VERSION, "1.4.1")
-        self.assertEqual(mtl_engine.APP_VERSION, "1.4.1")
+    def test_probe_8_rebrand_and_derived_version(self):
+        """[Probe 8 — U00 / U04] Derived single-source __version__ parity and 'Misora: Story Editor' rebrand."""
+        root_ver = _read_root_version()
+        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+(?:\.\d+)?$")
+        self.assertEqual(misora.__version__, root_ver)
+        self.assertEqual(splash._VERSION, root_ver)
+        self.assertEqual(mtl_engine.APP_VERSION, root_ver)
 
         self.assertIn("Misora: Story Editor", self.app.title())
-        with patch.object(misora.messagebox, "showinfo") as mock_info:
-            self.app.on_about()
-            mock_info.assert_called_once()
-            title_arg, body_arg = mock_info.call_args[0][:2]
-            self.assertIn("Misora: Story Editor", title_arg)
-            self.assertIn("Misora: Story Editor", body_arg)
-            self.assertIn("Version 1.4.1", body_arg)
+        self.app.on_about()
+        about_dlg = getattr(self.app, "_about_dialog", None)
+        self.assertIsNotNone(about_dlg)
+        try:
+            self.assertTrue(about_dlg.winfo_exists())
+            self.assertIn("Misora: Story Editor", about_dlg.title())
+            texts = []
+            stack = [about_dlg]
+            while stack:
+                w = stack.pop()
+                stack.extend(w.winfo_children())
+                try:
+                    texts.append(str(w.cget("text")))
+                except Exception:
+                    pass
+            joined = "\n".join(texts)
+            self.assertIn("Misora: Story Editor", joined)
+            self.assertIn(f"v{root_ver}", joined)
+        finally:
+            try:
+                if about_dlg.winfo_exists():
+                    about_dlg.destroy()
+            except Exception:
+                pass
```

### 3.4 `tests/test_phase4_import_export_preview.py` (CRLF)
```diff
--- a/tests/test_phase4_import_export_preview.py
+++ b/tests/test_phase4_import_export_preview.py
@@ -88,7 +88,7 @@
 
         expected_version = getattr(root_mod, "__version__", None)
         self.assertIsInstance(expected_version, str)
-        self.assertRegex(expected_version, r"^\d+\.\d+\.\d+$")
+        self.assertRegex(expected_version, r"^\d+\.\d+\.\d+(?:\.\d+)?$")
 
         self.assertEqual(misora.__version__, expected_version)
         self.assertEqual(misora._get_app_version(), expected_version)
```

### 3.5 `tests/test_p3_s02_hygiene.py` (LF)
```diff
--- a/tests/test_p3_s02_hygiene.py
+++ b/tests/test_p3_s02_hygiene.py
@@ -154,7 +154,7 @@
     def test_guard_1_root_version_untouched(self):
         """[Guard 1] Single-source __init__.__version__ parity across modules (U00)."""
         root_ver = _read_root_version()
-        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+$")
+        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+(?:\.\d+)?$")
         import assets.splash as splash
         import core.mtl_engine as mtl_engine
         import misora
```

### 3.6 `tests/test_v15_s08_release_gate_stress.py` (LF)
```diff
--- a/tests/test_v15_s08_release_gate_stress.py
+++ b/tests/test_v15_s08_release_gate_stress.py
@@ -375,18 +375,18 @@
         self.assertEqual(str(self.app.txt_dialogue_preview.cget("wrap")), "none")
 
     def test_stress_5_version_parity_and_no_hardcoded_duplicates(self) -> None:
-        """[Stress 5] Single-source semver __version__ parity across all modules with zero hardcoded version strings."""
+        """[Stress 5] Single-source project version parity across all modules with zero hardcoded version strings."""
         import re
         root_ver = _read_root_init_version()
-        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+$", f"Invalid semver format: {root_ver!r}")
+        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+(?:\.\d+)?$", f"Invalid project version format: {root_ver!r}")
         self.assertEqual(misora.__version__, root_ver)
         self.assertEqual(misora._get_app_version(), root_ver)
         self.assertEqual(mtl_engine.APP_VERSION, root_ver)
         self.assertEqual(splash._VERSION, root_ver)
         self.assertIn("Misora: Story Editor", self.app.title())
 
         # AST check: version-related functions/assignments must not contain hardcoded "1.4.x"/"1.5.x" literals
-        ver_re = re.compile(r"^1\.[345]\.\d+$")
+        ver_re = re.compile(r"^1\.[345]\.\d+(?:\.\d+)?$")
         for rel_path in ("misora.py", "core/mtl_engine.py", "assets/splash.py"):
             src = (_REPO / rel_path).read_text(encoding="utf-8")
             tree = ast.parse(src, filename=rel_path)
```

### 3.7 `tests/test_v15_s11e_polish_splash_menu_tooltips.py` (LF)
```diff
--- a/tests/test_v15_s11e_polish_splash_menu_tooltips.py
+++ b/tests/test_v15_s11e_polish_splash_menu_tooltips.py
@@ -343,11 +343,12 @@
             self.assertTrue(closed_on_err, "Startup exception must close active splash immediately")
 
     def test_probe_3_q13_priconneretl_and_cornelia_branding_splash_and_about(self) -> None:
-        """[Probe 3 — Q-13] Splash & About prominently display bold/larger PriconneRe:TL + Cornelia + v1.4.15 parity."""
-        self.assertEqual(_read_root_init_version(), "1.4.15")
-        self.assertEqual(misora.__version__, "1.4.15")
-        self.assertEqual(splash_mod._VERSION, "1.4.15")
-        self.assertEqual(mtl_mod.APP_VERSION, "1.4.15")
+        """[Probe 3 — Q-13] Splash & About prominently display bold/larger PriconneRe:TL + Cornelia + derived __version__ parity."""
+        root_ver = _read_root_init_version()
+        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+(?:\.\d+)?$")
+        self.assertEqual(misora.__version__, root_ver)
+        self.assertEqual(splash_mod._VERSION, root_ver)
+        self.assertEqual(mtl_mod.APP_VERSION, root_ver)
 
         # 1. Splash screen canvas branding
         sp = splash_mod.MisoraSplashScreen(parent=self.app)
@@ -363,7 +364,7 @@
             self.assertIn("PriconneRe:TL", joined)
             self.assertIn("Cornelia", joined)
             self.assertIn("Misora: Story Editor", joined)
-            self.assertIn("v1.4.15", joined)
+            self.assertIn(f"v{root_ver}", joined)
 
             brand_fonts = [f for t, f in text_items if "PriconneRe:TL" in t]
             self.assertTrue(brand_fonts)
@@ -385,7 +386,7 @@
         self.assertIn("PriconneRe:TL", joined_lbls)
         self.assertIn("Cornelia", joined_lbls)
         self.assertIn("Misora: Story Editor", joined_lbls)
-        self.assertIn("v1.4.15", joined_lbls)
+        self.assertIn(f"v{root_ver}", joined_lbls)
         self.assertIn("Support the Creator", joined_btns)
 
         brand_lbls = [w for w in labels if "PriconneRe:TL" in str(w.cget("text"))]
@@ -698,7 +699,7 @@
                 app_g.destroy()
 
         root_ver = _read_root_init_version()
-        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+$")
+        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+(?:\.\d+)?$")
         self.assertEqual(misora.__version__, root_ver)
         self.assertEqual(misora._get_app_version(), root_ver)
         self.assertEqual(splash_mod._VERSION, root_ver)
```

### 3.8 `tests/test_v15_s02_fonts_ruler_metrics.py` (LF)
```diff
--- a/tests/test_v15_s02_fonts_ruler_metrics.py
+++ b/tests/test_v15_s02_fonts_ruler_metrics.py
@@ -250,7 +250,7 @@
         self.assertGreater(m_player["lines"][0]["pixel_width"], 0)
 
     def test_guard_2_box0_summary_stays_unmeasured(self):
-        """Guard 2: Box 0 Summary does not trigger dialogue 50x3 red overflow violation (DEF-04)."""
+        """Guard 2: Box 0 Summary does not trigger dialogue 54d x 3 red overflow violation (DEF-04)."""
         self._load_doc(("1234567890" * 6) + "\n2\n3\n4", include_box0=True)
         self.assertTrue(self.app.is_box0_active)
         self.assertEqual(self.app.txt_box0_summary.tag_ranges("line_overflow"), ())
```

### 3.9 `AGENTS.md` (LF, §8 only — projected `5,215` bytes <= `6,144` bytes cap)
```diff
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Product `1.4.15`; `v1.5.0` campaign `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.1` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
```

### 3.10 `docs/project/DECISIONS.md` (LF)
```diff
--- a/docs/project/DECISIONS.md
+++ b/docs/project/DECISIONS.md
@@ -4,7 +4,7 @@
 
 | ID | Date | Lifecycle | Area | Binding decision |
 |---|---|---|---|---|
-| DEC-01A | 2026-11-28 | `ACTIVE` | Release authority | Current product version is `1.4.15`. The `v1.5.0` release campaign is `CANCELLED`; release status is `NOT RELEASED`; version promotion is `NOT AUTHORIZED`. Reconsideration requires a new explicit Project Lead-approved release charter and new gates. |
+| DEC-01A | 2026-11-29 | `ACTIVE` | Release authority | Latest released product version is `1.4.15`; current internal stabilization code version is `1.4.15.1`. The `v1.5.0` release campaign is `CANCELLED`; release status is `NOT RELEASED`; version promotion is `NOT AUTHORIZED`. Reconsideration requires a new explicit Project Lead-approved release charter and new gates. |
 | DEC-01 | 2026-11-28 | `SUPERSEDED` | Historical release gate | Old wording “v1.5.0 STRICTLY ON HOLD” is superseded as current status by DEC-01A. Preserve it in the verbatim S11e `PROJECT_STATE.md` archive; do not display it as active authority. |
 | DEC-02 | 2026-11-28 | `ACTIVE` | Documentation layers | Maintain lean Layer 0 (`AGENTS.md` <= 6 KiB, `PROJECT_STATE.md` <= 15 KiB), on-demand router/ledgers/index, and opt-in verbatim history. Never delete history or load archives by default. |
 | DEC-03 | 2026-11-28 | `ACTIVE` | Q-17 tooltips | Single-box 350 ms `ToolTip` with concise `Name — Action (Shortcut)` across approved coverage tiers. Multi-stage timed tooltips remain rejected due to timer/lifecycle risk. |
@@ -20,6 +20,7 @@
 | DEC-13 | 2026-11-28 | `ACTIVE` | Evidence/lifecycle model | Evidence and lifecycle labels are separate axes. A repeated report is not confirmation. T-01..T-04 remain REPORTED / NEEDS-REPRO until current-version evidence exists. |
 | DEC-14 | 2026-11-28 | `ACTIVE` | Context loading | Layer 0 always contains AGENTS and Project State. Router selects only 1–3 relevant Layer 1 references. Source slices are Layer 2; archives are Layer 3 opt-in. |
 | DEC-15 | 2026-11-28 | `ACTIVE` | Archive integrity | Old root AGENTS and Project State are copied as raw bytes before root replacement; archives are not decorated or normalized. Record SHA-256/byte parity separately; keep HISTORY_INDEX outside the verbatim files. |
+| DEC-16 | 2026-11-29 | `ACTIVE` | Stabilization versioning | Internal stabilization slices increment a project-specific 4th version segment (`1.4.15.1`, `1.4.15.2`, ...) per completed code-change session (explicitly NOT SemVer 2.0.0). Docs-only follow-up commits (e.g., N-4 symbol-index regeneration) do NOT increment the version. |
 
 ## Decision status vocabulary
```

### 3.11 `CHANGELOG.md` (LF — `<POST_PATCH_VERIFICATION_COUNTS>` populated ONLY after post-patch execution)
```diff
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -2,12 +2,16 @@
 
 All notable changes to this project will be documented in this file.
 
-The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
-and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
+The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
+This project uses a **project-specific four-part stabilization versioning** scheme (`1.4.15.1`, `1.4.15.2`, ...; NOT SemVer 2.0.0) on top of latest released `1.4.15` (`DEC-16`).
 
-## [Unreleased] (Target: v1.5.0)
+> **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
-> **Versioning Policy (`U00` — `A.b.c`):** `A` = major product pivot; `b` = official release milestone after all planned sessions and release gates pass; `c` = incremented `+1` per completed session (`1.4.1`..`1.4.15`, then official release `1.5.0`). `BLOCKED`/`REVERTED` sessions are documented without bumping a release version.
+## [1.4.15.1] — 2026-11-29 (STAB-W0-01 — Internal Stabilization Patch, NOT a Public Release)
+- **Test Hygiene & Version Activation (`__init__.py`, `misora_config.default.json`, `tests/`):**
+  - Activated 4-part internal stabilization version `"1.4.15.1"` in root `__init__.py` and updated 4-part version regex/derived-parity checks across `test_phase4_import_export_preview.py`, `test_p3_s02_hygiene.py`, `test_v15_s08_release_gate_stress.py`, and `test_v15_s11e_polish_splash_menu_tooltips.py` (with zero production functional changes).
+  - Resolved all 3 pre-existing non-fixture hygiene failures: restored clean `misora_config.default.json` (fixing `test_phase3_performance_config.py::test_05` and `test_s9c_workspace_safety.py::test_04` without touching local `misora_config.json`), updated `test_v15_s01_stability_remediation.py::test_probe_8_rebrand_and_derived_version` to derive `__version__` dynamically and inspect modal `self.app._about_dialog`, and fixed stale `50x3` docstring in `test_v15_s02_fonts_ruler_metrics.py:253` to `54d x 3`.
+  - Verification: `<POST_PATCH_VERIFICATION_COUNTS — populate ONLY after post-patch test execution>`.
```

### 3.12 `docs/project/OPEN_ISSUES.md` (CRLF — `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>` populated ONLY after post-patch execution)
```diff
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -1,6 +1,6 @@
 # Misora — Open Issues, Test Debt & Manual QA Ledger
 
-**Baseline context:** `v1.4.15 @ 8affb7c53b6af6047ace423c7e4d830a978eb644` (`DOCS-02` reconciled; historical `S11e` baseline `ead65077a2a6cf3a664543cfb50f855268a29e2a`, `DOCS-01` `9fa26637`)<br>
+**Baseline context:** `v1.4.15.1` (`STAB-W0-01` internal stabilization patch on base `41282820ce0554694fb92c39c7ea8fe7e6202cd5`; latest released `v1.4.15`; historical `S11e` `ead65077a2a6cf3a664543cfb50f855268a29e2a`)<br>
 **Purpose:** Preserve reports, proposals, test debt, fixture blockers, manual QA, and deferred limitations without conflating them.
 
 ## Status model — separate axes
@@ -66,11 +66,12 @@
 
 ## E. Automated test hygiene debt — recorded S11e baseline
 
-**Three non-fixture failures recorded:**
-1. `tests/test_phase3_performance_config.py::test_05` — local `misora_config.json` isolation hygiene.
-2. `tests/test_s9c_workspace_safety.py::test_04` — default config template contract hygiene.
-3. `tests/test_v15_s01_stability_remediation.py::test_probe_8` — hard-coded expected version `1.4.1` vs current `1.4.15`.
+## E. Automated test hygiene debt — STAB-W0-01 reconciled
+
+**Three non-fixture failures resolved in `STAB-W0-01` (`v1.4.15.1`):**
+1. `tests/test_phase3_performance_config.py::test_05` — resolved by restoring clean `misora_config.default.json`.
+2. `tests/test_s9c_workspace_safety.py::test_04` — resolved by restoring clean `misora_config.default.json`.
+3. `tests/test_v15_s01_stability_remediation.py::test_probe_8_rebrand_and_derived_version` — resolved via dynamic `__version__` + modal `_about_dialog` check.
+*(Post-patch verification tally: `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`)*
 
 **Fixture-dependent failures/errors and skips:**
 - Missing proprietary `storydata_1001005.unity3d` was recorded as causing 3 failures + 2 errors in `tests/test_s8b2_memory_guards.py::test_01..test_05`, and 35 skips across fixture-gated tests.
@@ -83,7 +84,7 @@
 
 ### E.2 Phase 6 test hygiene — `tests/test_v15_s02_fonts_ruler_metrics.py:253`
 
-Recorded test at line 253 uses a hardcoded font-metric expectation that may drift if system fonts or DPI differ across machines. Watch item — not a current failure, but a fragility note for future cross-environment runs.
+Stale `50x3` docstring at line 253 updated to `54d x 3` in `STAB-W0-01`. Underlying font-metric fragility remains a watch item for cross-environment runs.
 
 ## F. DEF-01..DEF-10 — deferred core limitations / blocked definitions
 
@@ -129,7 +130,7 @@
 
 ## K. Post-T-04 Audit Map (`MAP-001..065` — 58 Canonical Entries + `CQ-01`, `DOCS-02` Reconciled @ `8affb7c5`)
 
-Consolidated from the 25-artifact Post-T-04 audit in [MASTER_AUDIT_MAP.md](file:///D:/Reference/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md) (Repo B `db575a36`). **Feature Freeze remains active: ZERO code/STAB/dead-code-removal edits are authorized here.**
+Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md` (Repo B `63035967`). **Feature Freeze remains active: ZERO code/STAB/dead-code-removal edits are authorized here.**
```

### 3.13 `PROJECT_STATE.md` (CRLF — projected `5,961` bytes <= `15,360` bytes cap; `<POPULATE...>` cells populated ONLY after post-patch execution)
```diff
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-11-29 DOCS-02 on `v1.4.15`, base HEAD `8affb7c53b6af6047ace423c7e4d830a978eb644`<br>
+**Last reconciled:** 2026-11-29 STAB-W0-01 on `v1.4.15.1` (internal stabilization), base HEAD `41282820ce0554694fb92c39c7ea8fe7e6202cd5`<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current product version:** `1.4.15` (root `__init__.py` is authoritative)
+**Current version:** `1.4.15.1` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,21 +13,20 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (current) is a **strictly docs-only** reconciliation charter on `v1.4.15` (`8affb7c5`). It authorizes **ZERO `.py` edits**, **ZERO code/STAB/dead-code-removal changes**, and **ZERO `git add`/`commit`/`push`/`reset --hard`**.
 
-## 2. Verification baseline (at `8affb7c5` — post-T-04)
+## 2. Verification baseline (STAB-W0-01 on `v1.4.15.1` — populate ONLY after post-patch execution)
 
-`516` discovered test methods (`countTestCases() == 516`; `504` post-T-08a + `12` in `tests/test_t04_overflow_line4_numerator.py`): split-run coverage yielded `473 PASS`, `35 SKIP`, `6 FAIL`, and `2 ERROR` (`0` new T-04 regressions), while monolithic `unittest discover` hit the pre-existing `Tcl_AsyncDelete` cross-test teardown abort (`exit -2147483645` after `Variable.__del__` warnings). `tools/generate_symbol_index.py --check` → `CHECK PASS` (`docs/architecture/MISORA_SYMBOL_INDEX.md`).
+`516` discovered test methods (`countTestCases() == 516`): split-run target `<POPULATE_AFTER_RUN: 476 PASS, 35 SKIP, 3 FAIL, 2 ERROR>` (`0` new regressions; 3 non-fixture hygiene failures resolved), while monolithic `unittest discover` remains subject to the pre-existing `Tcl_AsyncDelete` cross-test teardown abort (`MAP-001`, reserved for Session 2).
 
 | Result | Count |
 |---|---:|
 | Total discovered (`countTestCases()`) | 516 |
-| Split-run PASS | 473 |
-| Split-run SKIP | 35 |
-| Split-run FAIL | 6 |
-| Split-run ERROR | 2 |
-| Monolithic `discover` | `Tcl_AsyncDelete` abort |
-| New T-04 regressions | 0 |
+| Split-run PASS | `<POPULATE: 476>` |
+| Split-run SKIP | `<POPULATE: 35>` |
+| Split-run FAIL | `<POPULATE: 3>` |
+| Split-run ERROR | `<POPULATE: 2>` |
+| Monolithic `discover` | `Tcl_AsyncDelete` abort (`MAP-001`) |
 
-**516 is the total discovered count, not 516 passing tests.** The 6 failures and 2 errors are unchanged pre-existing S11e baseline debt: 3 non-fixture hygiene failures + 3 fixture failures and 2 fixture errors in `test_s8b2_memory_guards` (plus 35 fixture skips) due to unavailable `storydata_1001005.unity3d`.
+**516 is the total discovered count, not 516 passing tests.** Remaining failures/errors/skips are strictly missing-fixture debt (`storydata_1001005.unity3d`: 3 FAIL + 2 ERROR in `test_s8b2_memory_guards` + 35 SKIP).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -41,16 +40,13 @@
 - **T-08b:** `ACTIVE` (`CONFIRMED` @ `3edf43e` + `ROOT-CAUSE: SOURCE-OBSERVED` at `minsize(980, 620)` / non-wrapping action bar, `MAP-043`).
 - **T-03 (`u-05`):** `ACTIVE` (`CONFIRMED` Windows 8 reproductions / 4 screenshots + `ROOT-CAUSE: SOURCE-OBSERVED` in `_set_as_active_card()` / pre-mutating callers `MAP-040` and pool-card recycling `MAP-041`; `_selected_boxes` hypothesis disproven).
 
-Three non-fixture test-hygiene failures recorded:
-1. `tests/test_phase3_performance_config.py::test_05` — local `misora_config.json` isolation hygiene.
-2. `tests/test_s9c_workspace_safety.py::test_04` — default config template contract hygiene.
-3. `tests/test_v15_s01_stability_remediation.py::test_probe_8` — hard-coded expected version `1.4.1` conflicts with `1.4.15`.
+Three non-fixture test-hygiene failures resolved in `STAB-W0-01` (`v1.4.15.1`): `test_phase3_performance_config.py::test_05`, `test_s9c_workspace_safety.py::test_04`, and `test_v15_s01_stability_remediation.py::test_probe_8_rebrand_and_derived_version`.
 
 Fixture-related debt: `tests/test_s8b2_memory_guards.py::test_01..test_05` depend on missing `storydata_1001005.unity3d` (3 FAIL + 2 ERROR); 35 fixture-dependent skips are also recorded. Do not invent fixture outcomes or weaken tests.
 
 ## 3. Post-T-04 audit & issue posture
 
-- **Consolidated Audit Map:** [MASTER_AUDIT_MAP.md](file:///D:/Reference/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md) (in Repo B `D:\Reference\Misora-Reference`, HEAD `db575a36`, 25 immutable audit artifacts + 15-AI synthesis) logs **58 canonical entries** (`MAP-001..009` Wave 0 [9], `MAP-010..039`, `MAP-060..061`, `MAP-063..065` Wave 1 [35], `MAP-040..046` Wave 2 [7], `MAP-050..056` Wave 3 [7]) plus **1 separate `CONTRACT-QUESTION` note `CQ-01`** (retired `MAP-062` slot), all mirrored in `docs/project/OPEN_ISSUES.md`.
+- **Consolidated Audit Map:** `ImaterialC/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md` (in Repo B `ImaterialC/Misora-Reference`, commit `63035967`, 25 immutable audit artifacts + 15-AI synthesis) logs **58 canonical entries** (`MAP-001..009` Wave 0 [9], `MAP-010..039`, `MAP-060..061`, `MAP-063..065` Wave 1 [35], `MAP-040..046` Wave 2 [7], `MAP-050..056` Wave 3 [7]) plus **1 separate `CONTRACT-QUESTION` note `CQ-01`** (retired `MAP-062` slot), all mirrored in `docs/project/OPEN_ISSUES.md`.
```

### 3.14 Projected `git diff HEAD --numstat`, Byte Caps & Native EOL Matrix (All 13 Files)

| File | `--numstat` (del / add) | Projected Bytes (Cap) | Projected Lines | Native EOL (`crlf` / `lf_only` / `bare_cr`) |
|---|---:|---:|---:|---|
| `__init__.py` | `1 / 1` | `55` | 2 | `crlf=2, lf_only=0, bare_cr=0` |
| `misora_config.default.json` | `0 / 9` | `186` | 9 | `crlf=0, lf_only=9, bare_cr=0` |
| `tests/test_v15_s01_stability_remediation.py` | `14 / 32` | `23,062` | 509 | `crlf=0, lf_only=509, bare_cr=0` |
| `tests/test_phase4_import_export_preview.py` | `1 / 1` | `12,244` | 306 | `crlf=306, lf_only=0, bare_cr=0` |
| `tests/test_p3_s02_hygiene.py` | `1 / 1` | `7,438` | 181 | `crlf=0, lf_only=181, bare_cr=0` |
| `tests/test_v15_s08_release_gate_stress.py` | `3 / 3` | `23,148` | 486 | `crlf=0, lf_only=486, bare_cr=0` |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py` | `8 / 9` | `37,765` | 739 | `crlf=0, lf_only=739, bare_cr=0` |
| `tests/test_v15_s02_fonts_ruler_metrics.py` | `1 / 1` | `12,253` | 262 | `crlf=0, lf_only=262, bare_cr=0` |
| `AGENTS.md` | `1 / 1` | **`5,215`** (`<= 6,144`) | 46 | `crlf=0, lf_only=46, bare_cr=0` |
| `docs/project/DECISIONS.md` | `1 / 2` | `5,310` | 35 | `crlf=0, lf_only=35, bare_cr=0` |
| `CHANGELOG.md` | `6 / 10` | `137,813` | 741 | `crlf=0, lf_only=741, bare_cr=0` |
| `docs/project/OPEN_ISSUES.md` | `9 / 10` | `36,974` | 217 | `crlf=217, lf_only=0, bare_cr=0` |
| `PROJECT_STATE.md` | `16 / 12` | **`5,961`** (`<= 15,360`) | 62 | `crlf=62, lf_only=0, bare_cr=0` |

---

## 4. Strict File Ownership Matrix, One-Time Charter Gate & Two-Commit N-4 Sequence

### 4.1 Commit 1 Allowlist (13 Files)
`__init__.py`, `misora_config.default.json`, `tests/test_v15_s01_stability_remediation.py`, `tests/test_phase4_import_export_preview.py`, `tests/test_p3_s02_hygiene.py`, `tests/test_v15_s08_release_gate_stress.py`, `tests/test_v15_s11e_polish_splash_menu_tooltips.py`, `tests/test_v15_s02_fonts_ruler_metrics.py`, `AGENTS.md`, `docs/project/DECISIONS.md`, `CHANGELOG.md`, `docs/project/OPEN_ISSUES.md`, `PROJECT_STATE.md`.

**Explicitly Untouched:** `misora.py`, `core/**`, `assets/**`, `tools/**`, `misora_config.json` (user's untracked runtime config), `misora.bat`, `requirements.txt`, `backups/**`, `README.md`.

### 4.2 One-Time Charter Gate & N-4 Two-Commit Symbol-Index Procedure
- **One-Time Charter Gate:** Modifying `__init__.py`, `misora_config.default.json`, and `tests/**` is prohibited under `ENV-01` read-only rules (`AGENTS.md` §2). Execution requires a dedicated **one-time Project Lead `STAB-W0-01` Execution Charter** authorizing this exact 13-file allowlist plus the post-commit N-4 follow-up below.
- **Why `tools/generate_symbol_index.py` Cannot Run Before Commit 1:** `tools/generate_symbol_index.py` invokes `check_clean_indexed_sources()` (`L48-69`), which inspects `INDEXED_PATHSPECS = ("__init__.py", "misora.py", ":(glob)core/*.py", ":(glob)assets/*.py")` and refuses to regenerate while `__init__.py` has uncommitted changes.
- **Authorized Two-Commit Sequence (Zero `tools/**` Edits):**
  1. **Commit 1 (`STAB-W0-01`, `v1.4.15.1`):** Commit the 13 allowlisted files (zero edits to `tools/**` or `docs/architecture/MISORA_SYMBOL_INDEX.md`).
  2. **Step 2 (Post-Commit N-4 Follow-Up, NO version bump):** After Commit 1 makes indexed sources clean, run:
     ```powershell
     py -3.12 -B tools/generate_symbol_index.py
     py -3.12 -B tools/generate_symbol_index.py --check
     ```
     Verify `CHECK PASS` (exit `0`), then commit **ONLY** `docs/architecture/MISORA_SYMBOL_INDEX.md` as a separate docs-only follow-up commit (`DEC-16`: does not increment `1.4.15.1`).

---

## 5. Strict TDD & Exact Suite Arithmetic (Zero-`.pyc`, NO-`compileall`)

1. **Pre-Patch Failing-First:** `test_v15_s01::test_probe_8` (`FAIL`), `test_phase3::test_05` (`FAIL`), `test_s9c::test_04` (`FAIL`); 4 version-parity suites pass on `1.4.15` (would fail on `1.4.15.1` without 4-part updates).
2. **Post-Patch Targeted Verification (`py -3.12 -B -m unittest`):**
   - `test_v15_s01_stability_remediation.py`, `test_phase3_performance_config.py`, `test_s9c_workspace_safety.py` -> expected `21/21 PASS` (`0 FAIL`).
   - `test_phase4_import_export_preview.py`, `test_p3_s02_hygiene.py`, `test_v15_s08_release_gate_stress.py`, `test_v15_s11e_polish_splash_menu_tooltips.py`, `test_v15_s02_fonts_ruler_metrics.py` -> expected all `PASS` on `1.4.15.1`.
   - BOM-safe in-memory `compile()` across all `.py` files -> `OK`.
3. **Expected Aggregate Suite Profile (`N = 0` new test methods, `countTestCases() == 516`):**
   - Expected split-run tally: **`516 = 476 PASS + 35 SKIP + 3 FAIL + 2 ERROR`** (`+3 PASS` from resolving the 3 non-fixture hygiene fails, `0` new regressions; leaving ONLY the `35 SKIP + 3 FAIL + 2 ERROR` missing-fixture debt in `test_s8b2_memory_guards`).
   - **Strict evidence rule:** `PROJECT_STATE.md`, `OPEN_ISSUES.md`, and `CHANGELOG.md` tally cells are populated **ONLY after actual post-patch test execution**; monolithic `unittest discover` remains subject to the pre-existing `Tcl_AsyncDelete` abort (`MAP-001`, reserved for Session 2 `v1.4.15.2`).

---

## 6. Pinned Rollback Commands (With SHA-256-Verified `misora_config.default.json` Guard)

Pinned strictly to baseline SHA `41282820ce0554694fb92c39c7ea8fe7e6202cd5` (file-scoped `git checkout`, NO `HEAD`, NO `git reset --hard`):

```powershell
git -C D:\Misora-Editor checkout 41282820ce0554694fb92c39c7ea8fe7e6202cd5 -- __init__.py tests/test_v15_s01_stability_remediation.py tests/test_phase4_import_export_preview.py tests/test_p3_s02_hygiene.py tests/test_v15_s08_release_gate_stress.py tests/test_v15_s11e_polish_splash_menu_tooltips.py tests/test_v15_s02_fonts_ruler_metrics.py AGENTS.md docs/project/DECISIONS.md CHANGELOG.md docs/project/OPEN_ISSUES.md PROJECT_STATE.md

$cfg = "D:\Misora-Editor\misora_config.default.json"
$expectedSha = "17D4C74FE5147721039DD5CBF304B7DC741BA3EBDA510E7720247A63B18B48E6"
if (Test-Path $cfg -PathType Leaf) {
    $actualSha = (Get-FileHash -Path $cfg -Algorithm SHA256).Hash.ToUpperInvariant()
    if ($actualSha -eq $expectedSha) {
        Remove-Item -LiteralPath $cfg
    } else {
        throw "HARD STOP: $cfg SHA-256 mismatch ($actualSha != $expectedSha); refusing to delete."
    }
}
```

Post-rollback verification:
- `git -C D:\Misora-Editor status --short --untracked-files=all` -> empty
- `py -3.12 -B -c "import sys; sys.path.insert(0, r'D:\Misora-Editor'); import __init__; print(__init__.__version__)"` -> `1.4.15`
- `countTestCases()` -> `516`
- `tools/generate_symbol_index.py --check` -> `CHECK PASS`

---

## 7. Post-Plan Integrity Gate

- `D:\Misora-Editor` remained **strictly read-only** throughout Phase 1 (Rev 2).
- `git -C D:\Misora-Editor status --short --untracked-files=all`: verified clean (empty).
- `post_pyc_count == pre_pyc_count == 125`.
- Only one file updated: `D:\Reference\Misora-Reference\STAB_W0_01_Implementation_Plan.md`.
