# STAB-W2-04b Implementation Plan — `v1.4.15.19` (`T-15` `M-4` Micro-Hotfix)

> **Status:** `PLAN ONLY — READY FOR GATEKEEPER AUDIT`
> **Target Stabilization Version:** `1.4.15.19` (4-part internal stabilization sequence; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)
> **Base Commit (Repo A `D:\Misora-Editor`):** `main` @ `b9d716c126a0bd17916ef6a7582c0237d0f55768` (`v1.4.15.18`, `STAB-W2-04`)
> **Defect Scope:** `T-15` (`P1`) Windows Manual QA `M-4` failure on `v1.4.15.18` — `MisoraApp.on_box_copy()` while standing on Box 0 (`is_box0_active == True`) with empty `_selected_boxes` (`set()`, e.g., after `Select None` in Dialogue view) copies **Box 0 metadata + Box 1 (`index 0`)** instead of **Box 0 metadata ONLY**, and `is_box0_active == True` with explicit dialogue selection excluding `-1` leaks Box 0 metadata.

---

## 1. Mandatory Read-Only Preflight (Repo A: `D:\Misora-Editor`)

All preflight checks executed strictly read-only with `py -3.12 -B` (zero `.pyc` writes, zero repo modifications):

- **Branch:** `main`
- **Exact `HEAD`:** `b9d716c126a0bd17916ef6a7582c0237d0f55768`
- **Working Tree (`git status --short --untracked-files=all`):** `<empty>` (clean)
- **`pre_pyc_count`:** `125`
- **Symbol Index Check (`py -3.12 -B tools/generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` (exit `0`)
- **Test Discovery (`unittest.TestLoader().discover(..., top_level_dir=...)`):** `countTestCases: 645`
- **Read-Only Test Caller Audit (`on_box_copy` / `on_box_cut` / `is_box0_active` across `tests/`):**
  - Inspected all callers in `tests/test_phase1_manual_verification.py`, `tests/test_phase2_required.py`, `tests/test_s2_dirty_contract.py`, `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py`, `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`, `tests/test_v15_s09_core_fixes_54d.py`, `tests/test_p3_s07_undo_locks_raw.py`, and `tests/test_p3_s13_ribbon_shortcuts.py`.
  - Confirmed **zero** existing tests expect `on_box_copy()` with `is_box0_active=True` and empty `_selected_boxes` to copy Box 1 (`index 0`).

### Commit-1 Baseline File Inventory (`b9d716c126a0bd17916ef6a7582c0237d0f55768`)

| File | Bytes | CRLF | `bare_CR` | `bare_LF` | SHA-256 |
|---|---:|---:|---:|---:|---|
| `__init__.py` | 56 | 2 | 0 | 0 | `5e0490365c4263617f6e267c753bf597252391ecaaa853b0e869f753f01559c6` |
| `misora.py` | 1233243 | 26537 | 0 | 0 | `561b96dbc542d8f5afd4d9742b1c6ecabcf9fc4747697a7a6079bbe4556e5729` |
| `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py` | 13640 | 317 | 0 | 0 | `3303683106e60cc22eb34eb1d6a203867660bf14102b5951019ba28add1f840e` |
| `PROJECT_STATE.md` | 2528 | 23 | 0 | 0 | `218f20d77470c0ae17fb726bfcb2d56955be78e38758502dcaba1cbd4392f8e6` |
| `docs/project/ISSUES.md` | 11677 | 75 | 0 | 0 | `94cbeb034e589f7a5e5f40ad7b2f6177bd71f1ad698b443c925b14d21f9bec48` |
| `CHANGELOG.md` | 193431 | 1019 | 0 | 0 | `959f48cb3eae423cf02ef7a0c3924711f3e9ba35e04c034fbdeb9a488ce9f03c` |

---

## 2. Scope & Version Lock

- **Commit 1 Allowlist (EXACTLY 6 existing tracked files — ZERO new files):**
  1. `__init__.py` (`__version__ = "1.4.15.19"`, pure `CRLF`)
  2. `misora.py` (`MisoraApp.on_box_copy()` ONLY, pure `CRLF`, `bare_CR == 0`, `bare_LF == 0`)
  3. `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py` (append `test_08` & `test_09` to `TestStabW204T15CrossFileClipboardMeta` -> `645 + 2 = 647` total tests, pure `CRLF`)
  4. `PROJECT_STATE.md` (`v1.4.15.19`, base `b9d716c126a0bd17916ef6a7582c0237d0f55768`, `647` tests, `<= 15,360` bytes, pure `CRLF`)
  5. `docs/project/ISSUES.md` (record `v1.4.15.18` QA `M-1/M-2/M-3/M-5 PASS, M-4 NOT PASS` + `STAB-W2-04b` hotfix awaiting `M-4` re-check, pure `CRLF`)
  6. `CHANGELOG.md` (`[1.4.15.19]` entry, pure `CRLF`)
- **Step 2 (Post-Commit N-4, NO version bump):**
  - Run `py -3.12 -B tools/generate_symbol_index.py` and `py -3.12 -B tools/generate_symbol_index.py --check`, committing `docs/architecture/MISORA_SYMBOL_INDEX.md` separately after Commit 1.
- **Strictly Out of Scope:** `AGENTS.md`, `core/**`, `assets/**`, `tools/**`, all other `tests/*.py`, `T-16..T-22`, `T-08`, `DEF-10`, `Wave 3`.

---

## 3. Root Cause & Surgical Fix (`misora.py` `on_box_copy()` ONLY)

### Root Cause (`misora.py:11700-11722`)
1. `targets = sorted(sel_set) if sel_set else [self.current_box_idx]` always fell back to `[self.current_box_idx]` (`[0]` = Box 1) when `_selected_boxes` was empty, even when `self.is_box0_active` was `True`.
2. `if getattr(self, "is_box0_active", False) or (-1 in sel_set): include_meta = True` forced Box 0 metadata inclusion whenever `is_box0_active` was `True`, even if the user explicitly selected only dialogue boxes (`_selected_boxes = {1}`) without `-1`.

### Fixed Behavior Matrix

| `sel_set` (`_selected_boxes`) | `is_box0_active` | `copy_meta_only` | `targets` | `include_meta` | Resulting Clipboard Payload |
|---|---|---|---|---|---|
| `set()` | `True` | `True` | `[]` | `scope="metadata", True` | Box 0 metadata ONLY (`_box_clipboard = []`, `_box_clipboard_jp_keys = None`; toast `"📋📦 Copied Box 0 metadata (CSIF)"`) |
| `{-1}` | `True` or `False` | `False` | `[]` | `scope="metadata", True` | Box 0 metadata ONLY (`_box_clipboard = []`, `_box_clipboard_jp_keys = None`) |
| `{1}` (no `-1`) | `True` or `False` | `False` | `[1]` | `"auto"` | Box 2 ONLY (NO Box 0 metadata bleed via `core/script_codec.py:serialize`) |
| `{-1, 1}` | `True` or `False` | `False` | `[1]` | `True` | Box 0 metadata + Box 2 |
| `set()` | `False` | `False` | `[self.current_box_idx]` | `"auto"` | Current dialogue box ONLY (unchanged) |

All `safe_clipboard_set(...) is False` error-handling and `None`-returning mock compatibility are preserved verbatim.

---

## 4. New Regression Tests (`tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`)

Append two tests to `TestStabW204T15CrossFileClipboardMeta`:
1. `test_08_on_box_copy_on_active_box0_with_empty_selection_copies_only_box0`:
   - Opens a 2-box file with metadata (`"Title B"`, `"Sub B"`, `"Summary B"`), navigates to Box 0 via `on_prev_box()` (`is_box0_active == True`, `current_box_idx == 0`), clears selection via `_on_select_all_boxes()` + `_on_deselect_all_boxes()` (`_selected_boxes == set()`), invokes `on_box_copy()`, and asserts clipboard contains `Title B` / `Sub B` / `Summary B` ONLY, contains neither Box 1 (`"Kokkoro"`, `"B1"`) nor Box 2 (`"Karyl"`, `"B2"`), and `_box_clipboard == []` / `_box_clipboard_jp_keys is None`.
2. `test_09_on_box_copy_with_explicit_dialogue_selection_while_on_box0_excludes_unchecked_box0`:
   - Opens the 2-box file, navigates to Box 0 (`is_box0_active == True`), sets `_selected_boxes = {1}` (Box 2 only, `-1` unchecked), invokes `on_box_copy()`, and asserts clipboard contains `"Karyl"` / `"B2"` ONLY without leaking Box 0 metadata (`"Title B"`, `"Sub B"`, `"Summary B"`) or Box 1 (`"Kokkoro"`, `"B1"`), with `len(_box_clipboard) == 1`.

**Failing-First Probe (observed in `%TEMP%` sandbox on unpatched `b9d716c1`):**
- `test_01..test_07`: `ok`
- `test_08`: `FAIL` (`AssertionError: 'Kokkoro' unexpectedly found in '@@!title\nTitle B\n@@!subtitle\nSub B\n@@!summary\nSummary B\n@@Kokkoro\nB1\n'`)
- `test_09`: `FAIL` (`AssertionError: 'Title B' unexpectedly found in '@@!title\nTitle B\n@@!subtitle\nSub B\n@@!summary\nSummary B\n@@Karyl\nB2\n'`)
- Result before fix: `Ran 9 tests in 8.797s — FAILED (failures=2)`.

---

## 5. Exact Unified Diffs (Commit 1 — Sandbox `git apply --check` Validated)

```diff
diff --git a/__init__.py b/__init__.py
index d157156..4a2c567 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.18"
+__version__ = "1.4.15.19"
diff --git a/misora.py b/misora.py
index ae75124..642f40d 100644
--- a/misora.py
+++ b/misora.py
@@ -11698,10 +11698,17 @@ class MisoraApp(tk.Tk):
             return
         self._commit_widget_edit()
         sel_set = set(getattr(self, "_selected_boxes", set()) or ())
-        targets = sorted(sel_set) if sel_set else [self.current_box_idx]
+        box0_active = bool(getattr(self, "is_box0_active", False))
+        copy_meta_only = (not sel_set) and box0_active
+        if sel_set:
+            targets = sorted(sel_set)
+        elif box0_active:
+            targets = []
+        else:
+            targets = [self.current_box_idx]
         targets = [idx for idx in targets if 0 <= idx < len(self.current_doc.boxes)]
         if not targets:
-            if -1 in sel_set and self.current_doc.has_metadata():
+            if (copy_meta_only or -1 in sel_set) and self.current_doc.has_metadata():
                 meta_csif = serialize(self.current_doc, scope="metadata", include_metadata=True)
                 if meta_csif:
                     if self.safe_clipboard_set(meta_csif) is False:
@@ -11717,9 +11724,7 @@ class MisoraApp(tk.Tk):
             self.show_toast("No dialogue boxes selected to copy")
             return
 
-        include_meta = "auto"
-        if getattr(self, "is_box0_active", False) or (-1 in sel_set):
-            include_meta = True
+        include_meta = True if (-1 in sel_set) else "auto"
 
         csif_str = serialize(
             self.current_doc,
diff --git a/tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py b/tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py
index 09e48c1..987efa6 100644
--- a/tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py
+++ b/tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py
@@ -312,6 +312,55 @@ class TestStabW204T15CrossFileClipboardMeta(unittest.TestCase):
         self.assertIn("B1", captured.get("txt", ""))
         self.assertEqual(len(self.app._box_clipboard), 1)
 
+    def test_08_on_box_copy_on_active_box0_with_empty_selection_copies_only_box0(self) -> None:
+        """M-4: on_box_copy() on active Box 0 with empty selection must copy Box 0 metadata ONLY, never Box 1."""
+        fb = self._make_v2_file(
+            self.tmp_dir / "t08_b.txt", "Title B", "Sub B", "Summary B",
+            [("Kokkoro", "B1"), ("Karyl", "B2")],
+        )
+        self.assertTrue(self.app.open_file(fb))
+        self.app.on_prev_box()
+        self.assertTrue(self.app.is_box0_active)
+        self.assertEqual(self.app.current_box_idx, 0)
+
+        self.app._on_select_all_boxes()
+        self.app._on_deselect_all_boxes()
+        self.assertEqual(self.app._selected_boxes, set())
+
+        self.app.on_box_copy()
+        clip_now = self.app.safe_clipboard_get()
+        self.assertIn("Title B", clip_now)
+        self.assertIn("Sub B", clip_now)
+        self.assertIn("Summary B", clip_now)
+        self.assertNotIn("Kokkoro", clip_now)
+        self.assertNotIn("B1", clip_now)
+        self.assertNotIn("Karyl", clip_now)
+        self.assertNotIn("B2", clip_now)
+        self.assertEqual(self.app._box_clipboard, [])
+        self.assertIsNone(self.app._box_clipboard_jp_keys)
+
+    def test_09_on_box_copy_with_explicit_dialogue_selection_while_on_box0_excludes_unchecked_box0(self) -> None:
+        """Explicit dialogue selection without -1 while standing on Box 0 must copy only selected boxes (no Box 0 bleed)."""
+        fb = self._make_v2_file(
+            self.tmp_dir / "t09_b.txt", "Title B", "Sub B", "Summary B",
+            [("Kokkoro", "B1"), ("Karyl", "B2")],
+        )
+        self.assertTrue(self.app.open_file(fb))
+        self.app.on_prev_box()
+        self.assertTrue(self.app.is_box0_active)
+
+        self.app._selected_boxes = {1}
+        self.app.on_box_copy()
+        clip_now = self.app.safe_clipboard_get()
+        self.assertIn("Karyl", clip_now)
+        self.assertIn("B2", clip_now)
+        self.assertNotIn("Title B", clip_now)
+        self.assertNotIn("Sub B", clip_now)
+        self.assertNotIn("Summary B", clip_now)
+        self.assertNotIn("Kokkoro", clip_now)
+        self.assertNotIn("B1", clip_now)
+        self.assertEqual(len(self.app._box_clipboard), 1)
+
 
 if __name__ == "__main__":
     unittest.main(verbosity=2)
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index 676f956..5d6dc88 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,7 +1,7 @@
 # Misora — Project State
 
-**Snapshot:** `v1.4.15.18` (`STAB-W2-04`, base `main@c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b`) · 2026-12-03 `T-15` P1 fix + `T-16` audit.
-**Version authority:** root `__init__.py`. Latest public release: `1.4.15`; internal stabilization: `1.4.15.18`.
+**Snapshot:** `v1.4.15.19` (`STAB-W2-04b`, base `main@b9d716c126a0bd17916ef6a7582c0237d0f55768`) · 2026-12-03 `T-15` `M-4` `on_box_copy()` Box 0 micro-hotfix.
+**Version authority:** root `__init__.py`. Latest public release: `1.4.15`; internal stabilization: `1.4.15.19`.
 **Release:** `v1.5.0` campaign `CANCELLED`; `NOT RELEASED`; promotion `NOT AUTHORIZED`.
 
 ## Current engineering state
@@ -9,14 +9,14 @@
 - Stabilization Wave 2 (`STAB-W2-01..03`):
   - `T-03` (`MAP-040/041`) and `T-08a` (`MAP-042/044`): `QA-VERIFIED / CLOSED` on Windows 11 (`v1.4.15.17` @ `84da761c`, 2 monitors, 100% & 125% DPI; archived in [ISSUE_HISTORY.md](docs/archive/ISSUE_HISTORY.md)).
   - `T-08b` (`MAP-043`): remains `ACTIVE` (`M-3..M-5 PASS`; `M-1/M-2 NOT PASS`, tied to post-freeze `T-08` ribbon redesign). `MAP-045` resolved; `MAP-046` dispositioned.
-- Stabilization Wave 2 Slice 4 (`STAB-W2-04`, `v1.4.15.18`): `T-15` (P1 cross-file Box 0 metadata overwrite, `_selected_boxes` leak, silent `on_box_copy` `{-1}` no-op & `safe_clipboard_set` failure) is `CODE-FIXED / MANUAL-PENDING` (`M-1..M-5`); `T-16` audited as `NOT-FOUND` (`NEEDS-REPRO` awaiting screenshot/log). Prioritized UX/terminology proposals `T-17..T-22` remain logged in [ISSUES.md](docs/project/ISSUES.md).
+- Stabilization Wave 2 Slice 4 (`STAB-W2-04` `v1.4.15.18` + `STAB-W2-04b` `v1.4.15.19`): `T-15` Windows Manual QA on `v1.4.15.18` (`b9d716c1`) recorded `M-1`, `M-2`, `M-3`, `M-5` `PASS`; `M-4` `NOT PASS` (`on_box_copy()` while active on Box 0 with empty selection copied Box 0 + Box 1). `STAB-W2-04b` (`v1.4.15.19`) hotfixes `on_box_copy()` -> `CODE-FIXED / MANUAL-PENDING` (`M-4` re-check). `T-16` remains `NOT-FOUND` (`NEEDS-REPRO`); proposals `T-17..T-22` remain logged in [ISSUES.md](docs/project/ISSUES.md).
 - Feature Freeze remains active. `T-08` ribbon redesign requires mockup/usability sign-off.
 - `DEF-10` decomposition remains deferred/unscheduled; Wave 3 (`MAP-050..056`, `STAB-EXTRA-03`) remains verification-only under `DEC-20`.
 
-## Verification snapshot (STAB-W2-04)
-- Discovered: `645` test cases (`+7` in `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`); this is not a pass count.
-- Targeted 12-suite gate: `121` tests run (`108 PASS / 13 SKIP / 0 FAIL / 0 ERROR`; skips are missing proprietary `storydata_1001005.unity3d` in `test_misora_ui_integration`).
-- Monolithic discovery: `586` parsed `PASS / 35 SKIP / 3 FAIL / 2 ERROR` (`TCL_ASYNC_DELETE=0`; all `5` FAIL/ERROR solely in fixture-blocked `test_s8b2_memory_guards` `test_01..test_05`) before Windows GDI bitmap allocation ceiling (`exit -2147483645`) in final suite `test_v15_s11e_polish_splash_menu_tooltips`; standalone `test_v15_s11e`: `9/9 PASS` (`OK`).
+## Verification snapshot (STAB-W2-04b)
+- Discovered: `647` test cases (`+2` in `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`, `9/9` in suite); this is not a pass count.
+- `STAB-W2-04b` targeted 8-suite gate (sandbox pre-validation): `72` tests run (`51 PASS / 21 SKIP / 0 FAIL / 0 ERROR`; `9/9 OK` in `test_stab_w2_04_t15_cross_file_clipboard_meta`; skips solely missing proprietary `storydata_1001005.unity3d`).
+- Prior `v1.4.15.18` baseline: 12-suite gate `121` run (`108 PASS / 13 SKIP / 0 FAIL / 0 ERROR`); monolithic discovery `586` parsed `PASS / 35 SKIP / 3 FAIL / 2 ERROR` (all `5` in fixture-blocked `test_s8b2_memory_guards`).
 - Re-run on the target Windows/Python 3.12 environment before treating this snapshot as current.
 
 ## Context loading
diff --git a/docs/project/ISSUES.md b/docs/project/ISSUES.md
index 0cdfbbb..2b7ccd3 100644
--- a/docs/project/ISSUES.md
+++ b/docs/project/ISSUES.md
@@ -1,6 +1,6 @@
 # Current Issue Ledger
 
-**Snapshot:** `v1.4.15.18` (`STAB-W2-04`, base `main@c15b2b651d08fe4a1a0ee8220f5b70415d8f0e4b`) · 2026-12-03 `T-15` code-fix + `T-16` source audit.
+**Snapshot:** `v1.4.15.19` (`STAB-W2-04b`, base `main@b9d716c126a0bd17916ef6a7582c0237d0f55768`) · 2026-12-03 `T-15` `M-4` `on_box_copy()` Box 0 micro-hotfix.
 **Owner:** Canonical record for active bugs, prioritized proposals, and pending manual QA. Closed bugs (`T-01..T-04`, `T-08a`), research findings, test debt, deferrals, and milestones live in separate ledgers.
 
 ## Evidence and lifecycle
@@ -12,7 +12,7 @@
 
 | ID | Priority | Legacy / Note ref | Evidence | Lifecycle | Description / closure criteria |
 |---|---|---|---|---|---|
-| **T-15** | **P1** | `ITEM-02` (reported on `v1.4.15.11`) | `CONFIRMED` -> `CODE-FIXED / MANUAL-PENDING` (`STAB-W2-04`) | `ACTIVE` | **External Copy/Paste & file switch corrupts metadata / copies boxes from previous file into active file.** Live `v1.4.15.17` probe confirmed: (a) `open_file()` / `_update_views()` left `txt_box0_summary` focused & populated with File A metadata when hiding Box 0, causing `_get_active_text_widget()` -> `_commit_widget_edit()` -> `_on_box0_metadata_edited()` on Copy to overwrite File B metadata; (b) `_selected_boxes` leaked across `open_file()`; (c) `on_box_copy()` silently returned on `{-1}` and `safe_clipboard_set()` swallowed `TclError`. Fixed in `STAB-W2-04` (`v1.4.15.18`); pending Windows Manual QA `M-1..M-5`. |
+| **T-15** | **P1** | `ITEM-02` (reported on `v1.4.15.11`) | `CONFIRMED` -> `CODE-FIXED / MANUAL-PENDING` (`STAB-W2-04b`) | `ACTIVE` | **External Copy/Paste & file switch corrupts metadata / copies boxes from previous file into active file.** `STAB-W2-04` (`v1.4.15.18` @ `b9d716c1`) fixed hidden Box 0 focus/widget leak, `_selected_boxes` leak, `{-1}` Box 0-only copy, and `safe_clipboard_set` `bool` failure reporting; Windows Manual QA passed `M-1`, `M-2`, `M-3`, `M-5` but failed `M-4` (`on_box_copy()` while active on Box 0 with `_selected_boxes == set()` fell back to `[current_box_idx]`, copying Box 0 + Box 1, and `is_box0_active` forced `include_meta=True` on explicit dialogue selections without `-1`). Hotfixed in `STAB-W2-04b` (`v1.4.15.19`); awaiting Windows Manual QA `M-4` re-check. |
 | **T-16** | **P2** | `ITEM-05` (reported on `v1.4.15.11`) | `REPORTED` + `NEEDS-REPRO` (`NOT-FOUND` in `v1.4.15.11` & `v1.4.15.17`) | `ACTIVE` | **Spurious XUAT low-character-count info popup on Save (intermittent).** Exhaustive read-only audit on `v1.4.15.17` (`c15b2b65`) & `v1.4.15.11` (`fd1d34d`) found zero low-char popups on `on_save()`, `_save_document_entry()`, `_sync_modified_boxes_to_xuat()`, or `core/xunity_sync.py` (only `XUAT Translation Conflict` askyesno on C1 conflict; `MIN_UNIQUE_RIGHT_SIDE_CHARS = 6` in `core/xuat_cleanup.py` only populates the `XuatCleanupDialog` Treeview `Classification Reason` cell). Zero code changes made; awaiting Project Lead screenshot, verbatim popup text, or log excerpt. |
 | **T-08b** | **P2** | split from `T-08` (`MAP-043`) | `CONFIRMED` + `PARTIAL-QA` (`STAB-W2-03`) | `ACTIVE` | **Snapped half-screen layout (`~960px` / `768px` @ 125% DPI).** `STAB-W2-03` (`v1.4.15.17`) lowered `minsize(720, 620)` and prioritized `action_bar` packing (`7/7` TDD, `88/88` targeted). **Windows Manual QA (`v1.4.15.17` @ `84da761c`, Windows 11, 2 monitors, 100% & 125% DPI, Project Lead):** `M-3=PASS`, `M-4=PASS`, `M-5=PASS` (status bar truncation, Dialogue/All Script switching, unsnap restore verified); `M-1=NOT PASS` and `M-2=NOT PASS` (top header/ribbon layout still overflows and requires post-freeze `T-08` ribbon redesign). Remains `ACTIVE` until `T-08` ships and `M-1..M-2` pass. |
 
@@ -51,7 +51,7 @@
 - **Q-04.1.2 / Q-04.1.3:** `NEEDS-REPRO`; Project Lead reproduction confirmation needed if still applicable.
 
 ### D.2 MANUAL-PENDING
-- `T-15` (`STAB-W2-04` `v1.4.15.18` Windows Manual QA `M-1..M-5`): (M-1) File A Box 0 focus/edit -> Copy All (incl. Box 0) -> paste to Notepad; (M-2) switch to File B -> Copy All (incl. Box 0) -> paste to Notepad while Misora loses focus (verify File B metadata intact & Notepad gets File B); (M-3) select boxes in File A -> switch to File B (verify clean selection) -> switch back to File A (selection intact); (M-4) select only Box 0 -> Copy Box (verify OS clipboard never retains stale File A); (M-5) intentional Box 0 edit on File B -> Next Box -> Save (`Ctrl+Shift+S`).
+- `T-15` (`STAB-W2-04` `v1.4.15.18` @ `b9d716c1` Windows Manual QA: `M-1`, `M-2`, `M-3`, `M-5` `PASS`; `M-4` `NOT PASS` -> hotfixed in `STAB-W2-04b` `v1.4.15.19`, `M-4` re-check `MANUAL-PENDING`): navigate to Box 0 (`is_box0_active == True`) with empty selection (`_selected_boxes == set()`, e.g. after `Select None` in Dialogue view) and trigger `on_box_copy()` -> verify clipboard receives Box 0 metadata ONLY (never Box 1) and never retains stale File A; also verify explicit dialogue selection without `-1` while standing on Box 0 copies only selected boxes without Box 0 bleed.
 - `T-16` (P2): `NOT-FOUND` on source audit (`v1.4.15.11` & `v1.4.15.17`); awaiting Project Lead screenshot / verbatim popup text / `misora_debug.log` if observed again.
 - `T-08b` (`M-1..M-2` Win+Left/Right snap-half at 100% & 125% DPI): blocked on post-freeze `T-08` ribbon redesign (`M-3..M-5` already `PASS` on `v1.4.15.17` @ `84da761c`).
 - S11c: Ctrl+Z Undo after Import from XUAT following a Quick Edit change.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 1c658ff..d4572bb 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -12,6 +12,21 @@ This project uses a **project-specific four-part stabilization versioning** sche
 - Split AI-maintainer context into technical specification, active issues/QA, test debt, deferrals, roadmap, milestones, research findings, and closed-issue history.
 - Reduced `OPEN_ISSUES.md` to a routing index; kept Layer 0 compact and historical snapshots immutable.
 
+## [1.4.15.19] — 2026-12-03 (STAB-W2-04b — Internal Stabilization Patch, NOT a Public Release)
+
+> **Release authority note:** Project-specific 4-part internal stabilization increment (`T-15` `M-4` micro-hotfix for `on_box_copy()` at active Box 0), NOT SemVer 2.0.0. Public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`.
+
+### Fixed
+- **Active Box 0 `on_box_copy()` Empty-Selection & Explicit-Selection Scope (`T-15` `M-4`):**
+  - Updated `MisoraApp.on_box_copy()` in `misora.py` so that standing on Box 0 (`is_box0_active == True`) with an empty `_selected_boxes` set treats the target strictly as Box 0 metadata (`copy_meta_only = True`, `targets = []`) instead of falling back to `[self.current_box_idx]` (which previously copied Box 0 metadata + Box 1).
+  - Updated `include_meta` in `MisoraApp.on_box_copy()` to set `True` only when `-1 in sel_set` (otherwise `"auto"`), preventing Box 0 metadata bleed when the user is on Box 0 with an explicit dialogue-only selection that excludes `-1`, while preserving `[self.current_box_idx]` + `include_meta="auto"` when `not sel_set` and `not is_box0_active`.
+- **Regression Coverage (`tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`):**
+  - Appended `test_08_on_box_copy_on_active_box0_with_empty_selection_copies_only_box0` and `test_09_on_box_copy_with_explicit_dialogue_selection_while_on_box0_excludes_unchecked_box0` (`9/9 OK`).
+
+### Verification
+- `STAB-W2-04` (`v1.4.15.18`) Windows Manual QA: `M-1`, `M-2`, `M-3`, `M-5` `PASS`; `M-4` `NOT PASS` -> hotfixed in `STAB-W2-04b` (`v1.4.15.19`, `M-4` re-check `MANUAL-PENDING`).
+- Discovered test count: `647` (`+2`); BOM-safe `compile()` (`-W error::SyntaxWarning`) clean; targeted 8-suite gate: `72` run (`51 PASS / 21 SKIP / 0 FAIL / 0 ERROR`; `9/9 OK` in `test_stab_w2_04_t15_cross_file_clipboard_meta`).
+
 ## [1.4.15.18] — 2026-12-03 (STAB-W2-04 — Internal Stabilization Patch, NOT a Public Release)
 
 > **Release authority note:** Project-specific 4-part internal stabilization increment (`T-15` cross-file Box 0 metadata overwrite, `_selected_boxes` leak, and clipboard failure reporting), NOT SemVer 2.0.0. Public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED`.
```

---

## 6. Sandbox Pre-Validation & Execution Verification Gates

All checks below were executed in a clean `%TEMP%` `git clone --shared` sandbox (`py -3.12 -B`); `%TEMP%` sandboxes were deleted afterward.

- **Patch Integrity & EOL Check (`git apply --check` + `git apply`):** `PASS` (`6 files changed, 85 insertions(+), 16 deletions(-)`). All 6 files preserved pure `CRLF` (`bare_CR == 0`, `bare_LF == 0`). `PROJECT_STATE.md` size: `2,708` bytes (`<= 15,360`).
- **BOM-safe `compile()` (`encoding="utf-8-sig"`, `-W error::SyntaxWarning`):** `PASS` across `__init__.py`, `misora.py`, `tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py`.
- **Test Discovery (`countTestCases()`):** `647` (`+2` over `645`).
- **Targeted 8-Suite Gate (Sandbox Execution, `py -3.12 -B -m unittest -v`):**

| Suite | Run | Pass | Skip | Fail | Error | Notes |
|---|---:|---:|---:|---:|---:|---|
| `tests.test_stab_w2_04_t15_cross_file_clipboard_meta` | 9 | 9 | 0 | 0 | 0 | `OK` (`8.693s`) |
| `tests.test_phase1_manual_verification` | 8 | 0 | 8 | 0 | 0 | `OK (skipped=8)` missing proprietary fixture |
| `tests.test_phase2_required` | 13 | 3 | 10 | 0 | 0 | `OK (skipped=10)` missing proprietary fixture |
| `tests.test_s2_dirty_contract` | 12 | 9 | 3 | 0 | 0 | `OK (skipped=3)` missing proprietary fixture |
| `tests.test_v15_s09_core_fixes_54d` | 13 | 13 | 0 | 0 | 0 | `OK` (`28.119s`) |
| `tests.test_stab_w1_09_jpkey_provenance_xuat_clear` | 7 | 7 | 0 | 0 | 0 | `OK` (`0.049s`) |
| `tests.test_p3_s15_selection_drawer_open` | 4 | 4 | 0 | 0 | 0 | `OK` (`13.085s`) |
| `tests.test_v15_s11d_import_ux_productivity` | 6 | 6 | 0 | 0 | 0 | `OK` (`18.950s`) |
| **Total (8 Suites)** | **72** | **51** | **21** | **0** | **0** | **0 failures, 0 errors** |

- **Step 2 (Post-Commit N-4 Symbol Index Check, Sandbox Execution):**
  - After committing Commit 1: `py -3.12 -B tools/generate_symbol_index.py` -> `WROTE: docs/architecture/MISORA_SYMBOL_INDEX.md`; `py -3.12 -B tools/generate_symbol_index.py --check` -> `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` (dirty path: `M docs/architecture/MISORA_SYMBOL_INDEX.md` only; zero version bump).
- **Post-Implementation Manual QA Gate (`M-4` Re-Check):**
  - Open a multi-box file with Box 0 metadata, navigate to Box 0 (`is_box0_active == True`), ensure selection is empty (`Select None` / `_selected_boxes == set()`), press Copy Box (`on_box_copy()`), paste into Notepad -> verify clipboard contains Box 0 (`@@!title`, `@@!subtitle`, `@@!summary`) ONLY and does NOT include Box 1.
  - While standing on Box 0, check only Box 2 (`{1}`, `-1` unchecked), press Copy Box -> verify clipboard contains Box 2 ONLY without Box 0 metadata bleed.

---

## 7. File-Scoped Rollback (Pinned to `b9d716c126a0bd17916ef6a7582c0237d0f55768`)

Do **NOT** use `HEAD`, `git reset --hard`, or `git clean`. To restore all 6 Commit-1 files cleanly to pre-`STAB-W2-04b` state:

```powershell
git -C D:\Misora-Editor checkout b9d716c126a0bd17916ef6a7582c0237d0f55768 -- __init__.py misora.py tests/test_stab_w2_04_t15_cross_file_clipboard_meta.py PROJECT_STATE.md docs/project/ISSUES.md CHANGELOG.md
```

If Step 2 (`docs/architecture/MISORA_SYMBOL_INDEX.md`) was also applied, include `docs/architecture/MISORA_SYMBOL_INDEX.md` in the file-scoped checkout from `b9d716c126a0bd17916ef6a7582c0237d0f55768`.

---

## 8. Repo A Read-Only Guarantee

`D:\Misora-Editor` remained 100% unmodified throughout `/plan` (`post_pyc_count == 125`, `git status --short --untracked-files=all` clean, `HEAD == b9d716c126a0bd17916ef6a7582c0237d0f55768`).

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
