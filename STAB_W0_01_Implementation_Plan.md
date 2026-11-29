# STAB-W0-01 Implementation Plan — Wave 0 Test Hygiene & 4-Part Stabilization Version Activation (`1.4.15` -> `1.4.15.1`)

**Phase:** Phase 1 (`/plan`, STRICT READ-ONLY in `D:\Misora-Editor`)  
**Target Repository:** `D:\Misora-Editor` (`main`)  
**Baseline Editor HEAD:** `41282820ce0554694fb92c39c7ea8fe7e6202cd5`  
**Baseline Reference HEAD:** `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee`  
**Target Version:** `1.4.15.1` (authoritative in root `__init__.py`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)  
**Status:** `PROPOSAL` — awaiting one-time Project Lead `STAB-W0-01` Execution Charter (`Proceed`).

---

## 1. Preflight & Baseline Verification

All checks below were executed read-only with `py -3.12 -B` (zero `.pyc` writes, zero `compileall`, zero file edits in `D:\Misora-Editor`):

| Check | Command / Source | Observed Result |
|---|---|---|
| Editor `HEAD` | `git -C D:\Misora-Editor rev-parse HEAD` | `41282820ce0554694fb92c39c7ea8fe7e6202cd5` |
| Editor Working Tree | `git -C D:\Misora-Editor status --short --untracked-files=all` | Clean (empty) |
| Reference `HEAD` | `git -C D:\Reference\Misora-Reference rev-parse HEAD` | `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` |
| Root `__init__.__version__` | `D:\Misora-Editor\__init__.py:2` | `"1.4.15"` |
| Discovered Test Count | `py -3.12 -B -c "import unittest; s = unittest.defaultTestLoader.discover('tests'); print('countTestCases:', s.countTestCases())"` | `countTestCases: 516` |
| Symbol Index Check | `py -3.12 -B tools\generate_symbol_index.py --check` | `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` |
| Pre-Plan `.pyc` Count | `(Get-ChildItem -Path D:\Misora-Editor -Recurse -Filter *.pyc -Force).Count` | `125` |
| BOM-Safe In-Memory `compile()` | `py -3.12 -B -c "... [compile(p.read_text(encoding='utf-8-sig'), str(p), 'exec') for p in files] ..."` | `BOM-safe compile OK, count: 105` |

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

### 2.2 Root-Cause Snippets (Config & Hygiene Tests)

1. **`misora_config.json` (gitignored at `.gitignore:19`, local user runtime state — MUST NOT be modified):**
   Lines 35–46 contain local machine paths (`C:\[Gacha]\PriconneRe-TL`, `C:\Program Files\Notepad++\notepad++.exe`, `D:\$RECYCLE.BIN\...\1354003.unity3d`).
   `git check-ignore -v misora_config.json` -> `.gitignore:19:misora_config.json`.
   `misora_config.default.json` was previously tracked (`8e40994:misora_config.default.json`) and removed in `e563b25`, while `README.md:171` still documents `misora_config.default.json`.
   Restoring `misora_config.default.json` with clean empty defaults resolves **both** `test_phase3_performance_config.py::test_05` and `test_s9c_workspace_safety.py::test_04` without touching local `misora_config.json`.

2. **`tests/test_phase3_performance_config.py:109-124`:**
```python
    def test_05_clean_committed_config_has_no_machine_paths(self):
        """Committed default config template must contain clean default values with zero user machine paths."""
        cfg_file = ROOT_DIR / "misora_config.default.json"
        if not cfg_file.is_file():
            cfg_file = ROOT_DIR / "misora_config.json"
        self.assertTrue(cfg_file.is_file(), "Default config template (misora_config.default.json) not found in root")
        data = json.loads(cfg_file.read_text(encoding="utf-8"))

        self.assertEqual(data.get("saved_opened_files"), [])
        self.assertEqual(data.get("saved_active_file"), "")
        self.assertEqual(data.get("recent_files"), [])
        self.assertEqual(data.get("project_folder"), "")
        self.assertEqual(data.get("bepinex_project_folder"), "")
        self.assertEqual(data.get("last_opened_dir"), "")
        self.assertEqual(data.get("window_geometry"), "")
```

3. **`tests/test_s9c_workspace_safety.py:159-171`:**
```python
    def test_04_default_config_template_clean(self):
        """misora_config.default.json must exist with empty machine paths."""
        default_cfg = REPO_ROOT / "misora_config.default.json"
        self.assertTrue(default_cfg.is_file(), "misora_config.default.json does not exist")
        data = json.loads(default_cfg.read_text(encoding="utf-8"))
        self.assertEqual(data.get("saved_opened_files"), [])
        self.assertEqual(data.get("saved_active_file"), "")
        self.assertEqual(data.get("recent_files"), [])
        self.assertEqual(data.get("project_folder"), "")
        self.assertEqual(data.get("bepinex_project_folder"), "")
        self.assertEqual(data.get("last_opened_dir"), "")
        self.assertEqual(data.get("window_geometry"), "")
```

4. **`tests/test_v15_s01_stability_remediation.py:424-439`:**
   Note TWO stale expectations in `test_probe_8`:
   - Hardcoded `"1.4.1"` instead of reading `_read_root_version()` dynamically.
   - Mocked `misora.messagebox.showinfo` expecting `"Version 1.4.1"`, whereas `misora.py:19631-19680` (`on_about()`) was upgraded in S05 to a modal `tk.Toplevel(self)` (`self._about_dialog`, title `"About Misora: Story Editor"`, label `f"v{__version__}"`).
```python
    def test_probe_8_rebrand_and_derived_version_1_4_1(self):
        """[Probe 8 — U00 / U04] __version__ == '1.4.1', derived parity, and 'Misora: Story Editor' rebrand."""
        self.assertEqual(_read_root_version(), "1.4.1")
        self.assertEqual(misora.__version__, "1.4.1")
        self.assertEqual(splash._VERSION, "1.4.1")
        self.assertEqual(mtl_engine.APP_VERSION, "1.4.1")

        self.assertIn("Misora: Story Editor", self.app.title())
        with patch.object(misora.messagebox, "showinfo") as mock_info:
            self.app.on_about()
            mock_info.assert_called_once()
            title_arg, body_arg = mock_info.call_args[0][:2]
            self.assertIn("Misora: Story Editor", title_arg)
            self.assertIn("Misora: Story Editor", body_arg)
            self.assertIn("Version 1.4.1", body_arg)
```

### 2.3 Stale Docstring (`tests/test_v15_s02_fonts_ruler_metrics.py:252-259`)

```python
    def test_guard_2_box0_summary_stays_unmeasured(self):
        """Guard 2: Box 0 Summary does not trigger dialogue 50x3 red overflow violation (DEF-04)."""
        self._load_doc(("1234567890" * 6) + "\n2\n3\n4", include_box0=True)
        self.assertTrue(self.app.is_box0_active)
        self.assertEqual(self.app.txt_box0_summary.tag_ranges("line_overflow"), ())
        if hasattr(self.app, "lbl_char_overflow"):
            self.assertNotIn(str(self.app.lbl_char_overflow.cget("fg")).lower(), ("#c9184a", "#ff5c7c"))
```
Line 253 says `50x3` instead of `54d x 3`.

### 2.4 Exhaustive Audit of Version-Consumer Sites for `"1.4.15.1"` Compatibility

Full scan across all 105 `.py` files in `D:\Misora-Editor`:

| File & Line(s) | Current Behavior | 4-Part `"1.4.15.1"` Impact | Action Needed |
|---|---|---|---|
| `__init__.py:2` | `__version__ = "1.4.15"` | Authoritative source | Bump to `"1.4.15.1"` |
| `misora.py:179-199, 779, 19676` | `_get_app_version()` reads `__init__.__version__`; displays `v{__version__}` in About & NGUI Picker | **Compatible** (string-based, no 3-part regex) | None |
| `assets/splash.py:30-43, 131` | `_load_app_version()` parses `__init__.__version__`; displays `Created by Cornelia · v{_VERSION}` | **Compatible** | None |
| `core/mtl_engine.py:29-44, 252, 349` | `_get_app_version()` parses `__init__.__version__`; `User-Agent: Misora-Story-Editor/{APP_VERSION}` | **Compatible** | None |
| `tests/test_phase4_import_export_preview.py:91` | `self.assertRegex(expected_version, r"^\d+\.\d+\.\d+$")` | **WOULD FAIL** on `"1.4.15.1"` | Update regex to `r"^\d+\.\d+\.\d+(?:\.\d+)?$"` |
| `tests/test_p3_s02_hygiene.py:157` | `self.assertRegex(root_ver, r"^\d+\.\d+\.\d+$")` | **WOULD FAIL** on `"1.4.15.1"` | Update regex to `r"^\d+\.\d+\.\d+(?:\.\d+)?$"` |
| `tests/test_v15_s08_release_gate_stress.py:381` | `self.assertRegex(root_ver, r"^\d+\.\d+\.\d+$", ...)` (AST literal check `^1\.[345]\.\d+$` at L389 only checks hardcoded literals inside `misora.py`/`mtl_engine.py`/`splash.py`, so it passes) | **WOULD FAIL** at L381 on `"1.4.15.1"` | Update regex at L381 to `r"^\d+\.\d+\.\d+(?:\.\d+)?$"` |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py:346-350, 366, 388, 701` | Hardcodes `"1.4.15"` / `"v1.4.15"` in `test_probe_3` and uses `r"^\d+\.\d+\.\d+$"` at L701 | **WOULD FAIL** on `"1.4.15.1"` | Derive `root_ver = _read_root_init_version()` in `test_probe_3` + update regexes to `r"^\d+\.\d+\.\d+(?:\.\d+)?$"` |
| `tests/test_v15_s01_stability_remediation.py:424-439` | Hardcodes `"1.4.1"` and mocks `messagebox.showinfo` | **FAILS** currently | Derive `root_ver = _read_root_version()`, update regex, and inspect `self.app._about_dialog` |

---

## 3. Minimal Unified Diffs (Pre-Validated via `git -C D:\Misora-Editor apply --check`)

`git -C D:\Misora-Editor apply --check -` exited with **`0`** across all 9 code/test/config/doc-link patches below.

### 3.1 `__init__.py` (CRLF)
```diff
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15"
+__version__ = "1.4.15.1"
```

### 3.2 `misora_config.default.json` (new file, LF)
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
@@ -422,18 +422,32 @@
         self.assertFalse(self.app.is_dirty)
 
     def test_probe_8_rebrand_and_derived_version_1_4_1(self):
-        """[Probe 8 — U00 / U04] __version__ == '1.4.1', derived parity, and 'Misora: Story Editor' rebrand."""
-        self.assertEqual(_read_root_version(), "1.4.1")
-        self.assertEqual(misora.__version__, "1.4.1")
-        self.assertEqual(splash._VERSION, "1.4.1")
-        self.assertEqual(mtl_engine.APP_VERSION, "1.4.1")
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
+        self.assertTrue(about_dlg.winfo_exists())
+        try:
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
+            about_dlg.destroy()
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
@@ -378,7 +378,7 @@
         """[Stress 5] Single-source semver __version__ parity across all modules with zero hardcoded version strings."""
         import re
         root_ver = _read_root_init_version()
-        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+$", f"Invalid semver format: {root_ver!r}")
+        self.assertRegex(root_ver, r"^\d+\.\d+\.\d+(?:\.\d+)?$", f"Invalid semver format: {root_ver!r}")
         self.assertEqual(misora.__version__, root_ver)
         self.assertEqual(misora._get_app_version(), root_ver)
         self.assertEqual(mtl_engine.APP_VERSION, root_ver)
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

### 3.9 `docs/project/OPEN_ISSUES.md` (CRLF — L132 portability fix + closeout reconciliation)
```diff
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -129,7 +129,7 @@
 
 ## K. Post-T-04 Audit Map (`MAP-001..065` — 58 Canonical Entries + `CQ-01`, `DOCS-02` Reconciled @ `8affb7c5`)
 
-Consolidated from the 25-artifact Post-T-04 audit in [MASTER_AUDIT_MAP.md](file:///D:/Reference/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md) (Repo B `db575a36`). **Feature Freeze remains active: ZERO code/STAB/dead-code-removal edits are authorized here.**
+Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Reference/audit_post_t04/MASTER_AUDIT_MAP.md` (Repo B `db575a36`). **Feature Freeze remains active: ZERO code/STAB/dead-code-removal edits are authorized here.**
```
*(Plus closeout status updates in `PROJECT_STATE.md` and `docs/project/OPEN_ISSUES.md` Section E after post-patch verification passes.)*

### 3.10 Projected `git diff HEAD --numstat`, Line Counts & Native EOL Matrix

| File | Projected `--numstat` (del / add) | Current Lines | Projected Lines | Native EOL (`crlf` / `lf_only` / `bare_cr`) |
|---|---:|---:|---:|---|
| `__init__.py` | `1 / 1` | 2 | 2 | `crlf=2, lf_only=0, bare_cr=0` |
| `misora_config.default.json` | `0 / 9` | (new) | 9 | `crlf=0, lf_only=9, bare_cr=0` |
| `tests/test_v15_s01_stability_remediation.py` | `12 / 26` | 491 | 505 | `crlf=0, lf_only=505, bare_cr=0` |
| `tests/test_phase4_import_export_preview.py` | `1 / 1` | 306 | 306 | `crlf=306, lf_only=0, bare_cr=0` |
| `tests/test_p3_s02_hygiene.py` | `1 / 1` | 181 | 181 | `crlf=0, lf_only=181, bare_cr=0` |
| `tests/test_v15_s08_release_gate_stress.py` | `1 / 1` | 486 | 486 | `crlf=0, lf_only=486, bare_cr=0` |
| `tests/test_v15_s11e_polish_splash_menu_tooltips.py` | `8 / 9` | 738 | 739 | `crlf=0, lf_only=739, bare_cr=0` |
| `tests/test_v15_s02_fonts_ruler_metrics.py` | `1 / 1` | 262 | 262 | `crlf=0, lf_only=262, bare_cr=0` |
| `docs/project/OPEN_ISSUES.md` | `1 / 1` (+ closeout) | 216 | ~216 | `crlf=*, lf_only=0, bare_cr=0` |
| `PROJECT_STATE.md` | (closeout) | 66 | ~66 | `crlf=*, lf_only=0, bare_cr=0` |

---

## 4. Strict File Ownership Matrix & One-Time Charter Gate

### 4.1 Minimal Allowlist
- `__init__.py`
- `misora_config.default.json`
- `tests/test_v15_s01_stability_remediation.py`
- `tests/test_phase4_import_export_preview.py`
- `tests/test_p3_s02_hygiene.py`
- `tests/test_v15_s08_release_gate_stress.py`
- `tests/test_v15_s11e_polish_splash_menu_tooltips.py`
- `tests/test_v15_s02_fonts_ruler_metrics.py`
- `docs/project/OPEN_ISSUES.md`
- `PROJECT_STATE.md`

**Explicitly Untouched:** `misora.py`, `core/**`, `assets/**`, `tools/**`, `misora_config.json` (user's untracked runtime config), `misora.bat`, `requirements.txt`, `backups/**`, `README.md`.

### 4.2 Governance & N-4 Symbol Index Note
- **One-Time Charter Gate:** Modifying `__init__.py`, `misora_config.default.json`, and `tests/**` is prohibited under `ENV-01` read-only rules (`AGENTS.md` §2). Execution requires a dedicated **one-time Project Lead `STAB-W0-01` Execution Charter** authorizing this exact allowlist.
- **N-4 Transient Symbol-Index Behavior:** `docs/architecture/MISORA_SYMBOL_INDEX.md:15` records the SHA-256 of `__init__.py` (`0` AST declarations). Updating `__init__.py` to `"1.4.15.1"` will cause `tools/generate_symbol_index.py --check` to report transient N-4 SHA-256 drift for `__init__.py` until regenerated post-commit by the Project Lead.

---

## 5. Strict TDD & Exact Suite Arithmetic (Zero-`.pyc`, NO-`compileall`)

1. **Pre-Patch Failing-First Expectations:**
   - `tests/test_v15_s01_stability_remediation.py::test_probe_8` -> `FAIL` (`'1.4.15' != '1.4.1'`)
   - `tests/test_phase3_performance_config.py::test_05` -> `FAIL` (fallback to local `misora_config.json`)
   - `tests/test_s9c_workspace_safety.py::test_04` -> `FAIL` (`misora_config.default.json does not exist`)
   - All 4 version-parity tests (`test_phase4`, `test_p3_s02`, `test_v15_s08`, `test_v15_s11e`) -> `PASS` on `1.4.15` (and would `FAIL` on `1.4.15.1` without the 4-part regex/dynamic updates).
2. **Post-Patch Targeted Verification (`py -3.12 -B -m unittest`):**
   - `test_v15_s01_stability_remediation.py`, `test_phase3_performance_config.py`, `test_s9c_workspace_safety.py` -> **`21/21 PASS` (`0 FAIL`)**.
   - `test_phase4_import_export_preview.py`, `test_p3_s02_hygiene.py`, `test_v15_s08_release_gate_stress.py`, `test_v15_s11e_polish_splash_menu_tooltips.py`, `test_v15_s02_fonts_ruler_metrics.py` -> **all `PASS` on `1.4.15.1`**.
   - BOM-safe in-memory `compile()` across all `.py` files -> `OK`.
3. **Expected Updated Aggregate Suite Profile (`N = 0` new test methods):**
   - Total discovered (`countTestCases()`): **`516`** (unchanged).
   - Split-run aggregate: **`516 = 476 PASS + 35 SKIP + 3 FAIL + 2 ERROR`** (`+3 PASS` from resolving the 3 non-fixture hygiene failures; `0` new regressions).
   - Remaining failures/errors/skips are **strictly** the pre-existing missing proprietary fixture (`storydata_1001005.unity3d`) debt (`35 SKIP + 3 FAIL + 2 ERROR` in `test_s8b2_memory_guards`).
   - **Honest split-run note:** Monolithic `unittest discover` remains subject to the pre-existing `Tcl_AsyncDelete` cross-test teardown abort (`MAP-001`), which is reserved for Sesi 2 (`v1.4.15.2`).

---

## 6. Pinned Rollback Commands

Pinned strictly to baseline SHA `41282820ce0554694fb92c39c7ea8fe7e6202cd5` (file-scoped `git checkout`, NO `HEAD`, NO `git reset --hard`):

```powershell
git -C D:\Misora-Editor checkout 41282820ce0554694fb92c39c7ea8fe7e6202cd5 -- __init__.py tests/test_v15_s01_stability_remediation.py tests/test_phase4_import_export_preview.py tests/test_p3_s02_hygiene.py tests/test_v15_s08_release_gate_stress.py tests/test_v15_s11e_polish_splash_menu_tooltips.py tests/test_v15_s02_fonts_ruler_metrics.py docs/project/OPEN_ISSUES.md PROJECT_STATE.md
if (Test-Path D:\Misora-Editor\misora_config.default.json) { Remove-Item D:\Misora-Editor\misora_config.default.json }
```

Post-rollback verification:
- `git -C D:\Misora-Editor status --short --untracked-files=all` -> empty
- `py -3.12 -B -c "import sys; sys.path.insert(0, r'D:\Misora-Editor'); import __init__; print(__init__.__version__)"` -> `1.4.15`
- `countTestCases()` -> `516`
- `tools/generate_symbol_index.py --check` -> `CHECK PASS`

---

## 7. Post-Plan Integrity Gate

- `D:\Misora-Editor` remained **strictly read-only** throughout Phase 1.
- Post-plan `git -C D:\Misora-Editor status --short --untracked-files=all`: verified clean (empty).
- Post-plan `.pyc` count == Pre-plan `.pyc` count (`125 == 125`).
- Only one plan file written: `D:\Reference\Misora-Reference\STAB_W0_01_Implementation_Plan.md`.
