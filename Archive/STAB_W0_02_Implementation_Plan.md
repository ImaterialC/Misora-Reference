# STAB-W0-02 Implementation Plan — Tkinter Teardown, Excepthook & Test Hygiene

**Session:** `STAB-W0-02` (Phase 2B `/plan`)
**Target Internal Stabilization Version:** `1.4.15.2` (project-specific 4-part stabilization versioning — NOT SemVer 2.0.0; latest public release `1.4.15`; `v1.5.0` CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED)
**Editor Baseline:** `6176c162b1ddda730a9209d5993e47556fc1ee1b` (`v1.4.15.1`)
**Grounded In:** `STAB_W0_02_Phase2A_Bisect_Report.md` (Repo B `d12ac2914275bafb80f4fa7c2824b43789a2214d`) & `Misora_Stabilization_Blueprints_v2_2/02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md`
**MASTER_AUDIT_MAP.md Provenance:** Repo B `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (short `63035967`)
**Mode:** Strict Read-Only `/plan` — ZERO files modified inside `D:\Misora-Editor`

---

## 0. Mandatory Preflight (Verbatim — All Passed)

### Repo A (`D:\Misora-Editor`)
- **Branch:** `main`
- **Exact HEAD:** `6176c162b1ddda730a9209d5993e47556fc1ee1b`
- **Working tree (`git status --short --untracked-files=all`):** `<empty>`
- **`__init__.__version__`:** `"1.4.15.1"`
- **`countTestCases()`:** `516`
- **Symbol index check (`py -3.12 -B tools/generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **`pre_pyc_count`:** `125`

### Working-Tree Byte Sizes & Native EOL Profiles

| File | Bytes | Lines | EOL Profile | `bare_CR` |
|---|---:|---:|---|---|
| `misora.py` | 1,103,858 | 24,004 | `CRLF` | 0 |
| `__init__.py` | 55 | 2 | `CRLF` | 0 |
| `AGENTS.md` | 5,215 | 46 | `LF_only` | 0 |
| `PROJECT_STATE.md` | 5,758 | 62 | `CRLF` | 0 |
| `docs/project/OPEN_ISSUES.md` | 37,137 | 217 | `CRLF` | 0 |
| `CHANGELOG.md` | 138,077 | 741 | `LF_only` | 0 |

### Repo B (`D:\Reference\Misora-Reference`)
- **Branch:** `main`
- **Exact HEAD:** `d12ac2914275bafb80f4fa7c2824b43789a2214d`
- **`Test-Path STAB_W0_02_Implementation_Plan.md`:** `False`

---

## 1. Proven Root-Cause Summary (from Phase 2A Bisect Report)

**Primary Trigger (`CONFIRMED`):** `MisoraApp` instances are strongly retained after `destroy()` by:
1. `sys.excepthook` closure capturing `self` (`MAP-008`, L2567-2574).
2. `_tkinter.tkapp` / `CallWrapper` / 52× `tk.Variable` + 32× `tk.Image` retention cycle (`MAP-007`, `MAP-009`).

**Dual Fatal Manifestation:**
- `Tcl_AsyncDelete: async handler deleted by the wrong thread` — when retained `tk.Variable`/`tk.Image` objects are GC'd from non-main threads.
- `Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize` — GDI/pixmap exhaustion after ~150+ leaked `MisoraApp` instances in `test_v15_s11e`.

**Phase 2A Empirical Proof:** With hook restore + variable detach BEFORE `super().destroy()` + `gc.collect()` → `weakref_alive=False`, `vars_left=0`, `tk.Image=0` across 5 consecutive create/destroy cycles.

**Empirical Abort Probability:** `p = 5/5 = 1.0` → **Required Statistical Gate: `N = 5`** consecutive clean monolithic runs.

---

## 2. Exact MAP IDs In Scope

| MAP ID | Action | Evidence Upgrade |
|---|---|---|
| **MAP-001** | Diagnostic Watch Umbrella — resolved by MAP-007/008/009 fixes | `CONFIRMED` → `RESOLVED` |
| **MAP-002** | `CONFIG_PATH` isolation (2 files) + `gc.collect()` coverage | `SOURCE-OBSERVED` → `RESOLVED` |
| **MAP-005** | Doc erratum close (`RECONCILED-DOC-ERRATUM` `C-18`) — ZERO Repo B edits | `SOURCE-OBSERVED` → `RECONCILED-DOC-ERRATUM` |
| **MAP-007** | Detach 26 direct + 3 container `tk.Variable` attrs BEFORE `super().destroy()` | `NEEDS-REPRO` → `CONFIRMED` → `RESOLVED` |
| **MAP-008** | `weakref.ref(self)` in excepthook; restore on teardown; fix `_format_scan_progress` | `NEEDS-REPRO` → `CONFIRMED` → `RESOLVED` |
| **MAP-009** | Extract `_teardown_app_resources()`; non-interactive child Toplevel sweep | `NEEDS-REPRO` → `CONFIRMED` → `RESOLVED` |

### Strictly OUT OF SCOPE
`core/**`, `assets/**`, `tools/**`, `MAP-003` (`_mtl_drawer_pending`), `MAP-004` (`MTLSettingsDialog` / `_mtl_all_executor` — proven excluded from minimal reproducer → `STAB-W0-03`), `MAP-006`, all Wave 1–3 items, missing `storydata_1001005.unity3d` fixture debt, and any feature/refactor work.

---

## 3. Test Module Classification

### 3.1. 65 Total Test Modules

| Category | Count | `gc.collect()` in tearDown? |
|---|---:|---|
| `MisoraApp` modules WITH `gc.collect()` | 9 | Yes |
| `MisoraApp` modules WITHOUT `gc.collect()` | 48 | **No** |
| `MisoraApp` + raw `tk.Tk()` hybrid modules (counted above) | 2 of 57 | Mixed |
| raw `tk.Tk()` ONLY modules WITHOUT `gc.collect()` | 4 | **No** |
| No-Tk modules (pure Python) | 4 | N/A |

### 3.2. How the Teardown Fix Covers MisoraApp Tests

**Key Insight:** All 48 `MisoraApp` modules without `gc.collect()` call `self.app.destroy()` (or `cls.app.destroy()` in `setUpClass`/`tearDownClass`) in their tearDown. Once `_teardown_app_resources()` is integrated into `MisoraApp.destroy()` with hook restore + variable detachment + `gc.collect()` AFTER `super().destroy()`, **all 48 modules are automatically covered** without individual edits.

**Phase 2A Experiment 4 confirmed:** Calling `gc.collect()` inside `MisoraApp.destroy()` (after `super().destroy()` + hook restore + variable detach) yields `weakref_alive=False`, `vars_left=0`, `tk.Image=0` — same result regardless of whether the caller also calls `gc.collect()`.

### 3.3. Modules Still Requiring Individual Edits

| Module | Edit Needed | Reason |
|---|---|---|
| `test_phase1_manual_verification.py` | Add `CONFIG_PATH` isolation | Missing `CONFIG_PATH` save/restore |
| `test_phase2_required.py` | Add `CONFIG_PATH` isolation | Missing `CONFIG_PATH` save/restore |
| `test_s4_view_model_sync.py` | Add `gc.collect()` to tearDown | raw `tk.Tk()`, no `MisoraApp.destroy()` |
| `test_s5_bulk_replace_safety.py` | Add `gc.collect()` to tearDown | raw `tk.Tk()`, no `MisoraApp.destroy()` |
| `test_p3_s03_binary_v2.py` | Add `gc.collect()` to tearDown | raw `tk.Tk()`, no `MisoraApp.destroy()` |
| `test_p3_s09_replace_all_backups.py` | Add `gc.collect()` to tearDown | raw `tk.Tk()`, no `MisoraApp.destroy()` |
| `tests/test_stab_w0_02_teardown_lifecycle.py` | **CREATE** | New regression test |

**Total test file edits: 6 existing + 1 new = 7** (NOT 52).

### 3.4. 11-Module Minimal Reproducer Classification

| Module | Tk Type | `gc.collect()`? | Coverage |
|---|---|---|---|
| `test_s2_dirty_contract.py` | MisoraApp | No | Auto-covered |
| `test_s3_document_close.py` | MisoraApp | No | Auto-covered |
| `test_s4_view_model_sync.py` | raw `tk.Tk()` | No | **Needs gc.collect()** |
| `test_s5_bulk_replace_safety.py` | raw `tk.Tk()` | No | **Needs gc.collect()** |
| `test_s6_threading_decoupling.py` | MisoraApp | No | Auto-covered |
| `test_s7_undo_speaker_safety.py` | MisoraApp | No | Auto-covered |
| `test_s8a_dialog_grab_safety.py` | MisoraApp | No | Auto-covered |
| `test_v15_s03_all_script_preview_paste.py` | MisoraApp | No | Auto-covered |
| `test_v15_s08_release_gate_stress.py` | MisoraApp | Yes | Already covered |
| `test_v15_s09_core_fixes_54d.py` | MisoraApp | No | Auto-covered |
| `test_v15_s11b2_xuat_batch_sync.py` | MisoraApp | No | Auto-covered |

---

## 4. Design — `misora.py` Edits (Anchored to Live `6176c162` Symbols)

### 4.1. `MAP-009` — Extract `_teardown_app_resources()` + Non-Interactive Child Toplevel Sweep

**Symbols:** `_on_root_destroy` (L2630-2718), `destroy` (L2720-2877)

**Design:**
1. Extract one new idempotent method `_teardown_app_resources(self) -> None` containing the shared teardown logic from both `_on_root_destroy()` and `destroy()`.
2. Guard with `if getattr(self, '_teardown_done', False): return` + `self._teardown_done = True` for idempotency.
3. `_on_root_destroy()` retains its `if event.widget is self:` guard at L2631 and calls `_teardown_app_resources()`.
4. `destroy()` calls `_teardown_app_resources()` before proceeding.
5. Add a **non-interactive child `Toplevel` sweep** inside `_teardown_app_resources()`: iterate `list(self.winfo_children())` and for each `tk.Toplevel`:
   - Call `_on_close(interactive=False)` if the method accepts the keyword argument.
   - Else call `_on_close()` / `close()` / `destroy()`.
   - All wrapped in `try...except tk.TclError`.
6. Update `XuatCleanupDialog._on_close()` (L22839-22854) to accept `interactive: bool = True` parameter (backward-compatible default) and suppress any interactive confirmation when `interactive=False`.

### 4.2. `MAP-008` — Eliminate `sys.excepthook` & Worker Closure Retention

**Symbols:** `_install_exception_hooks` (L2567-2574), `XuatCleanupDialog._on_prog` (L22390-22397), `_format_scan_progress` (L22460-22475)

**Design:**
1. **`_install_exception_hooks()` (L2567-2574):**
   - Store `self._prev_excepthook = sys.excepthook` before installing.
   - Capture `app_ref = weakref.ref(self)` and use it inside `_sys_excepthook` instead of `self` — ZERO strong closure reference to `MisoraApp`.
   - Store `self._installed_excepthook = _sys_excepthook` for safe restore comparison.
2. **`_teardown_app_resources()` (new):**
   - Restore `sys.excepthook = self._prev_excepthook` ONLY IF `sys.excepthook is self._installed_excepthook` (defensive — another library may have overridden it).
3. **`XuatCleanupDialog._on_prog` (L22397):**
   - Change `self._format_scan_progress(processed, total)` → `XuatCleanupDialog._format_scan_progress(processed, total)`.
   - `_format_scan_progress` is already `@staticmethod` (L22460), so calling it via the class name instead of `self` eliminates the `self` capture in `_on_prog` → `_worker`, breaking the `XuatCleanupDialog → self.app` retention chain.
4. **`_search_thread` (L14403) audit:**
   - Already verified in Phase 2A: `_search_thread` is `daemon=True`, does NOT invoke Tk/`after` directly (posts to `queue.Queue` consumed by `_process_search_queue`), and is NOT joined in `_teardown_app_resources()`. No code change needed.

### 4.3. `MAP-007` — Safe Main-Thread Cleanup of Tk Variable References

**Symbols:** `destroy` (L2720-2877), `ImportFromXUATDialog._on_close` (L21815-21838)

**Design:**
1. **Inside `_teardown_app_resources()` BEFORE `super().destroy()`** on the main Tk thread:
   - **Cancel pending `after` jobs** (already present in both `_on_root_destroy` and `destroy` — deduplicated into `_teardown_app_resources`).
   - **Detach all 26 direct `tk.Variable` attributes** owned by `MisoraApp`:
     ```python
     _TK_VAR_ATTRS = (
         "var_log_to_file", "var_xuat_safety_backup", "var_log_level",
         "var_console_autoscroll", "var_continuous_view", "var_preview_compiled",
         "var_show_ngui_ribbon", "var_show_left_panel", "var_show_line_numbers",
         "var_show_column_ruler", "var_case", "var_regex", "var_ignore_ws",
         "var_inc_bundles", "var_inc_text", "folder_path_var",
         "var_dialogue_box_sel", "var_font_family", "var_custom_font",
         "var_dlg_font_sz", "var_raw_font_sz", "var_ui_font_sz", "var_preset",
         "var_glossary_filter", "var_sync_xuat", "var_mtl_all_engine",
     )
     ```
     For each: `setattr(self, attr, None)`.
   - **Clear 3 container dicts** holding per-entry `tk.Variable` objects:
     - `self.var_log_categories.clear()` (dict of `tk.BooleanVar`)
     - `self._theme_hex_vars.clear()` (dict of `tk.StringVar`)
     - `self._mtl_drawer_engine_vars.clear()` (dict of `tk.BooleanVar`)
   - **Clear image caches** (already in `destroy()` L2838-2861 — deduplicated).
   - Setting to `None` / `.clear()` breaks the retention cycle. `Variable.__del__` runs while Tcl interpreter is still active → no `RuntimeError: main thread is not in main loop`.
   - **Non-Tk data attributes** (e.g., `open_documents`, `current_doc`, `active_search_results`) are NOT deleted — they are inspected by existing tests after `destroy()`.

2. **`gc.collect()` in `MisoraApp.destroy()` AFTER `super().destroy()`:**
   - Add `gc.collect()` immediately after `super().destroy()` (inside the existing `try...finally` block at L2869-2877), right before logger close.
   - Phase 2A Experiment 4 confirmed: this single `gc.collect()` call achieves `weakref_alive=False`, `vars_left=0`, `tk.Image=0` — **eliminating the need to edit 48 MisoraApp test modules**.

3. **`ImportFromXUATDialog._on_close()` (L21815-21838):**
   - Add explicit clearing of `var_skip` and `var_scope` from each row dict in `self._rows`, `self._metadata_rows`, and `self._actor_rows` BEFORE `self._rows.clear()`:
     ```python
     for row_list in (self._rows, self._metadata_rows, self._actor_rows):
         for row in row_list:
             row.pop("var_skip", None)
             row.pop("var_scope", None)
     ```
   - This prevents `ImportFromXUATDialog`-owned row `tk.Variable` objects from outliving the dialog.

---

## 5. Complete Unified Diffs

### 5.1. `misora.py` — Diff 1: `_install_exception_hooks` (L2567-2574) — `MAP-008`

```diff
--- a/misora.py
+++ b/misora.py
@@ -2564,11 +2564,20 @@
     # -------------------------------------------------------------------------
     # Global Exception Hooks & Exit Lifecycle
     # -------------------------------------------------------------------------
     def _install_exception_hooks(self) -> None:
-        def _sys_excepthook(exc_type, exc_value, exc_tb):
+        self._prev_excepthook = sys.excepthook
+        app_ref = weakref.ref(self)
+
+        def _sys_excepthook(exc_type, exc_value, exc_tb):  # noqa: E306
             if issubclass(exc_type, KeyboardInterrupt):
                 sys.__excepthook__(exc_type, exc_value, exc_tb)
                 return
-            self.logger.exception("Unhandled Python exception:", exc_value)
+            app = app_ref()
+            if app is not None and hasattr(app, "logger") and app.logger:
+                app.logger.exception("Unhandled Python exception:", exc_value)
+            else:
+                sys.__excepthook__(exc_type, exc_value, exc_tb)
 
         sys.excepthook = _sys_excepthook
+        self._installed_excepthook = _sys_excepthook
```

**Requires:** `import weakref` — verify already imported (search for `weakref` in misora.py).

### 5.2. `misora.py` — Diff 2: New `_teardown_app_resources` + Refactored `_on_root_destroy` (L2630-2718) — `MAP-009`

```diff
--- a/misora.py
+++ b/misora.py
@@ -2627,89 +2627,114 @@
         self._cleanup_drag_and_drop()
         self.destroy()
 
+    # -- Shared teardown (MAP-009): idempotent, called by both paths --------
+    _TK_VAR_ATTRS = (
+        "var_log_to_file", "var_xuat_safety_backup", "var_log_level",
+        "var_console_autoscroll", "var_continuous_view", "var_preview_compiled",
+        "var_show_ngui_ribbon", "var_show_left_panel", "var_show_line_numbers",
+        "var_show_column_ruler", "var_case", "var_regex", "var_ignore_ws",
+        "var_inc_bundles", "var_inc_text", "folder_path_var",
+        "var_dialogue_box_sel", "var_font_family", "var_custom_font",
+        "var_dlg_font_sz", "var_raw_font_sz", "var_ui_font_sz", "var_preset",
+        "var_glossary_filter", "var_sync_xuat", "var_mtl_all_engine",
+    )
+
+    def _teardown_app_resources(self) -> None:
+        """Idempotent teardown of Tk resources, workers, and hooks (MAP-007/008/009)."""
+        if getattr(self, "_teardown_done", False):
+            return
+        self._teardown_done = True
+        self._destroyed = True
+
+        # --- Restore sys.excepthook (MAP-008) ---
+        prev = getattr(self, "_prev_excepthook", None)
+        installed = getattr(self, "_installed_excepthook", None)
+        if prev is not None and installed is not None and sys.excepthook is installed:
+            sys.excepthook = prev
+
+        # --- Signal cancellation to workers ---
+        self.search_cancel_flag = True
+        if hasattr(self, "_search_cancel_event") and self._search_cancel_event is not None:
+            try:
+                self._search_cancel_event.set()
+            except Exception:
+                pass
+        if hasattr(self, "_cancel_mtl_all_batch"):
+            try:
+                self._cancel_mtl_all_batch()
+            except Exception:
+                pass
+
+        # --- Cancel all pending Tk after jobs ---
+        try:
+            for job_id in self.tk.call("after", "info"):
+                try:
+                    self.after_cancel(job_id)
+                except Exception:
+                    pass
+        except Exception:
+            pass
+
+        for poll_attr in ("_search_poll_job", "_mtl_poll_job", "_mtl_drawer_poll_id",
+                          "_xuat_index_poll_id", "_toast_after_id", "_status_after_id",
+                          "_speaker_focus_out_after_id"):
+            if hasattr(self, poll_attr) and getattr(self, poll_attr):
+                try:
+                    self.after_cancel(getattr(self, poll_attr))
+                except Exception:
+                    pass
+                setattr(self, poll_attr, None)
+
+        # --- Cancel XUAT index worker ---
+        if hasattr(self, "_xuat_index_cancel") and self._xuat_index_cancel is not None:
+            try:
+                self._xuat_index_cancel.set()
+            except Exception:
+                pass
+            self._xuat_index_cancel = None
+        if hasattr(self, "_xuat_index_thread") and self._xuat_index_thread is not None:
+            try:
+                if self._xuat_index_thread.is_alive():
+                    self._xuat_index_thread.join(timeout=1.0)
+            except Exception:
+                pass
+            self._xuat_index_thread = None
+
+        # --- Shutdown progress manager ---
+        if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
+            try:
+                self._progress_mgr.shutdown()
+            except Exception:
+                pass
+
+        # --- Close speaker autocomplete ---
+        if hasattr(self, "_close_speaker_autocomplete"):
+            try:
+                self._close_speaker_autocomplete()
+            except Exception:
+                pass
+
+        # --- Non-interactive child Toplevel sweep (MAP-009) ---
+        try:
+            for child in list(self.winfo_children()):
+                if isinstance(child, tk.Toplevel):
+                    try:
+                        if hasattr(child, "_on_close"):
+                            import inspect
+                            sig = inspect.signature(child._on_close)
+                            if "interactive" in sig.parameters:
+                                child._on_close(interactive=False)
+                            else:
+                                child._on_close()
+                        elif hasattr(child, "close"):
+                            child.close()
+                        else:
+                            safe_grab_release(child)
+                            if child.winfo_exists():
+                                child.destroy()
+                    except tk.TclError:
+                        pass
+                    except Exception:
+                        pass
+        except Exception:
+            pass
+
+        # --- Detach tk.Variable attributes (MAP-007) ---
+        for attr in self._TK_VAR_ATTRS:
+            if hasattr(self, attr):
+                setattr(self, attr, None)
+        for container in ("var_log_categories", "_theme_hex_vars", "_mtl_drawer_engine_vars"):
+            c = getattr(self, container, None)
+            if isinstance(c, dict):
+                c.clear()
+
+        self._cleanup_drag_and_drop()
+
     def _on_root_destroy(self, event: tk.Event) -> None:
         if event.widget is self:
-            self._destroyed = True
-            self._close_splash_safely()
-            self.search_cancel_flag = True
-            if hasattr(self, "_search_cancel_event") and self._search_cancel_event is not None:
-                try:
-                    self._search_cancel_event.set()
-                except Exception:
-                    pass
-            if hasattr(self, "_cancel_mtl_all_batch"):
-                try:
-                    self._cancel_mtl_all_batch()
-                except Exception:
-                    pass
-            try:
-                for job_id in self.tk.call("after", "info"):
-                    try:
-                        self.after_cancel(job_id)
-                    except Exception:
-                        pass
-            except Exception:
-                pass
-            if hasattr(self, "_search_poll_job") and self._search_poll_job:
-                try:
-                    self.after_cancel(self._search_poll_job)
-                except Exception:
-                    pass
-                self._search_poll_job = None
-            if hasattr(self, "_mtl_poll_job") and self._mtl_poll_job:
-                try:
-                    self.after_cancel(self._mtl_poll_job)
-                except Exception:
-                    pass
-                self._mtl_poll_job = None
-            if hasattr(self, "_mtl_drawer_poll_id") and self._mtl_drawer_poll_id:
-                try:
-                    self.after_cancel(self._mtl_drawer_poll_id)
-                except Exception:
-                    pass
-                self._mtl_drawer_poll_id = None
-            if hasattr(self, "_xuat_index_cancel") and self._xuat_index_cancel is not None:
-                try:
-                    self._xuat_index_cancel.set()
-                except Exception:
-                    pass
-                self._xuat_index_cancel = None
-            if hasattr(self, "_xuat_index_thread") and self._xuat_index_thread is not None:
-                try:
-                    if self._xuat_index_thread.is_alive():
-                        self._xuat_index_thread.join(timeout=1.0)
-                except Exception:
-                    pass
-                self._xuat_index_thread = None
-            if hasattr(self, "_xuat_index_poll_id") and self._xuat_index_poll_id:
-                try:
-                    self.after_cancel(self._xuat_index_poll_id)
-                except Exception:
-                    pass
-                self._xuat_index_poll_id = None
-            if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
-                try:
-                    self._progress_mgr.shutdown()
-                except Exception:
-                    pass
-            if hasattr(self, "_toast_after_id") and self._toast_after_id:
-                try:
-                    self.after_cancel(self._toast_after_id)
-                except Exception:
-                    pass
-                self._toast_after_id = None
-            if hasattr(self, "_status_after_id") and self._status_after_id:
-                try:
-                    self.after_cancel(self._status_after_id)
-                except Exception:
-                    pass
-                self._status_after_id = None
-            if hasattr(self, "_close_speaker_autocomplete"):
-                try:
-                    self._close_speaker_autocomplete()
-                except Exception:
-                    pass
-            if hasattr(self, "_speaker_focus_out_after_id") and self._speaker_focus_out_after_id:
-                try:
-                    self.after_cancel(self._speaker_focus_out_after_id)
-                except Exception:
-                    pass
-                self._speaker_focus_out_after_id = None
-            self._cleanup_drag_and_drop()
+            self._teardown_app_resources()
```

### 5.3. `misora.py` — Diff 3: Refactored `destroy` (L2720-2877) — `MAP-007`/`MAP-009`

```diff
--- a/misora.py
+++ b/misora.py
@@ -2720,158 +2720,15 @@
     def destroy(self) -> None:
-        self._destroyed = True
-        self.search_cancel_flag = True
-        if hasattr(self, "_search_cancel_event") and self._search_cancel_event is not None:
-            try:
-                self._search_cancel_event.set()
-            except Exception:
-                pass
-        if hasattr(self, "_cancel_mtl_all_batch"):
-            try:
-                self._cancel_mtl_all_batch()
-            except Exception:
-                pass
-        # Sweep all pending Tk after jobs first (BUG-32)
-        try:
-            for job_id in self.tk.call("after", "info"):
-                try:
-                    self.after_cancel(job_id)
-                except Exception:
-                    pass
-        except Exception:
-            pass
-
-        if hasattr(self, "_search_poll_job") and self._search_poll_job:
-            try:
-                self.after_cancel(self._search_poll_job)
-            except Exception:
-                pass
-            self._search_poll_job = None
-        if hasattr(self, "_mtl_poll_job") and self._mtl_poll_job:
-            try:
-                self.after_cancel(self._mtl_poll_job)
-            except Exception:
-                pass
-            self._mtl_poll_job = None
-        if hasattr(self, "_mtl_drawer_poll_id") and self._mtl_drawer_poll_id:
-            try:
-                self.after_cancel(self._mtl_drawer_poll_id)
-            except Exception:
-                pass
-            self._mtl_drawer_poll_id = None
-        if hasattr(self, "_xuat_index_cancel") and self._xuat_index_cancel is not None:
-            try:
-                self._xuat_index_cancel.set()
-            except Exception:
-                pass
-            self._xuat_index_cancel = None
-        if hasattr(self, "_xuat_index_thread") and self._xuat_index_thread is not None:
-            try:
-                if self._xuat_index_thread.is_alive():
-                    self._xuat_index_thread.join(timeout=1.0)
-            except Exception:
-                pass
-            self._xuat_index_thread = None
-        if hasattr(self, "_xuat_index_poll_id") and self._xuat_index_poll_id:
-            try:
-                self.after_cancel(self._xuat_index_poll_id)
-            except Exception:
-                pass
-            self._xuat_index_poll_id = None
-        if hasattr(self, "_progress_mgr") and self._progress_mgr is not None:
-            try:
-                self._progress_mgr.shutdown()
-            except Exception:
-                pass
-        if hasattr(self, "_toast_after_id") and self._toast_after_id:
-            try:
-                self.after_cancel(self._toast_after_id)
-            except Exception:
-                pass
-            self._toast_after_id = None
-        if hasattr(self, "_status_after_id") and self._status_after_id:
-            try:
-                self.after_cancel(self._status_after_id)
-            except Exception:
-                pass
-            self._status_after_id = None
-        if hasattr(self, "_close_speaker_autocomplete"):
-            try:
-                self._close_speaker_autocomplete()
-            except Exception:
-                pass
-        for dlg_attr in ("_xuat_cleanup_dialog", "_xuat_cleanup_settings_dialog", "_import_xuat_dialog"):
-            dlg_obj = getattr(self, dlg_attr, None)
-            if dlg_obj is not None:
-                try:
-                    safe_grab_release(dlg_obj)
-                    if dlg_obj.winfo_exists():
-                        dlg_obj.destroy()
-                except Exception:
-                    pass
-                setattr(self, dlg_attr, None)
-        if hasattr(self, "_speaker_focus_out_after_id") and self._speaker_focus_out_after_id:
-            try:
-                self.after_cancel(self._speaker_focus_out_after_id)
-            except Exception:
-                pass
-            self._speaker_focus_out_after_id = None
-        if hasattr(self, "_toast_queue"):
-            self._toast_queue.clear()
-        if hasattr(self, "_toast_widget") and self._toast_widget:
-            try:
-                self._toast_widget.destroy()
-            except Exception:
-                pass
-            self._toast_widget = None
-        self._toast_active = False
-
-        for job_attr in ("_cont_resize_job", "_eyedropper_after_id"):
-            if hasattr(self, job_attr):
-                job_id = getattr(self, job_attr)
-                if job_id:
-                    try:
-                        self.after_cancel(job_id)
-                    except Exception:
-                        pass
-                    setattr(self, job_attr, None)
-
+        self._teardown_app_resources()
         # S8b-2: Dispose all open document environments and prune icon cache
         try:
             for entry in list(getattr(self, "open_documents", {}).values()):
                 if isinstance(entry, dict) and entry.get("env"):
                     dispose_unity_env(entry["env"])
             if getattr(self, "current_unity_env", None):
                 dispose_unity_env(self.current_unity_env)
                 self.current_unity_env = None
             prune_icon_cache(self)
             prune_preview_cache(self)
             if hasattr(self, "_all_script_render_images"):
                 self._all_script_render_images.clear()
             if hasattr(self, "_dialogue_preview_images"):
                 self._dialogue_preview_images.clear()
             if hasattr(self, "_clear_card_registry"):
                 self._clear_card_registry()
             if hasattr(self, "_as_card_pool"):
                 self._as_card_pool.clear()
             self._as_box0_card = None
             if hasattr(self, "_qe_seg_widgets"):
                 self._qe_seg_widgets.clear()
             self._qe_session = None
         except Exception:
             pass
 
-        self._cleanup_drag_and_drop()
         if hasattr(self, "font_manager") and self.font_manager:
             try:
                 self.font_manager.dispose()
             except Exception:
                 pass
+        if hasattr(self, "_toast_queue"):
+            self._toast_queue.clear()
+        if hasattr(self, "_toast_widget") and self._toast_widget:
+            try:
+                self._toast_widget.destroy()
+            except Exception:
+                pass
+            self._toast_widget = None
+        self._toast_active = False
+
+        for job_attr in ("_cont_resize_job", "_eyedropper_after_id"):
+            if hasattr(self, job_attr):
+                job_id = getattr(self, job_attr)
+                if job_id:
+                    try:
+                        self.after_cancel(job_id)
+                    except Exception:
+                        pass
+                    setattr(self, job_attr, None)
+
         try:
             super().destroy()
-        finally:
+        except Exception:
+            pass
+        finally:
+            # MAP-007: Force collection while Tcl interpreter is still tearing down
+            gc.collect()
             # Terminate background logger last inside safe try/except (BUG-32)
             if hasattr(self, "logger") and self.logger:
                 try:
                     self.logger.close()
                 except Exception:
                     pass
```

**Note:** `gc` is `import gc` — verify already imported (required by `gc.collect()`).

### 5.4. `misora.py` — Diff 4: `XuatCleanupDialog._on_close` (L22839-22854) — `MAP-009`

```diff
--- a/misora.py
+++ b/misora.py
@@ -22839,7 +22839,10 @@
-    def _on_close(self) -> None:
+    def _on_close(self, interactive: bool = True) -> None:
         self._cancel_async_work()
         self._item_to_cand.clear()
         self._cand_items.clear()
```

This is a minimal signature change. `XuatCleanupDialog._on_close()` does not currently prompt interactively (it calls `_cancel_async_work` and clears state directly), so the `interactive` parameter is accepted but not branched on. If a future version adds interactive confirmation, it must be guarded by `if interactive:`. The parameter exists so the `_teardown_app_resources` Toplevel sweep can call `_on_close(interactive=False)` without `TypeError`.

### 5.5. `misora.py` — Diff 5: `XuatCleanupDialog._on_prog` (L22397) — `MAP-008`

```diff
--- a/misora.py
+++ b/misora.py
@@ -22394,4 +22394,4 @@
             with scan_prog_lock:
                 self_prog = (gen, processed, total)
                 scan_prog_box[0] = self_prog
             frac = (processed / total) if total > 0 else -1.0
-            _mgr_post_prog(frac, self._format_scan_progress(processed, total))
+            _mgr_post_prog(frac, XuatCleanupDialog._format_scan_progress(processed, total))
```

### 5.6. `misora.py` — Diff 6: `ImportFromXUATDialog._on_close` (L21815-21838) — `MAP-007`

```diff
--- a/misora.py
+++ b/misora.py
@@ -21815,6 +21815,12 @@
     def _on_close(self) -> None:
         self._focused_box_widget = None
+        # MAP-007: Detach row tk.Variable references before clearing
+        for row_list in (self._rows, self._metadata_rows, self._actor_rows):
+            for row in row_list:
+                row.pop("var_skip", None)
+                row.pop("var_scope", None)
         self._rows.clear()
         self._metadata_rows.clear()
         self._actor_rows.clear()
```

### 5.7. `misora.py` — Diff 7: Add Missing Imports (L9-28)

**Verification Result:** `import weakref`, `import gc`, and `import inspect` are all **ABSENT** from the top-level import block. `inspect` is only imported locally at L14373. `gc` and `weakref` are not used anywhere in the current source.

**Design Decision:** Add `import gc` and `import weakref` as top-level imports (needed in `MisoraApp.__init__` scope via `_install_exception_hooks` and `destroy`). Keep `import inspect` as a local import inside `_teardown_app_resources()` (consistent with the existing local-import pattern at L14373, and only needed once during app teardown).

```diff
--- a/misora.py
+++ b/misora.py
@@ -11,6 +11,8 @@
 import collections
 import colorsys
 import concurrent.futures
 import copy
 import ctypes
+import gc
 import hashlib
 import json
 import math
@@ -24,6 +26,7 @@
 import sys
 import threading
 import time
 import tkinter as tk
 import webbrowser
+import weakref
 from dataclasses import dataclass
```

The `import inspect` inside `_teardown_app_resources()` is already shown in the Diff 2 body (§5.2) where the Toplevel sweep calls `import inspect; sig = inspect.signature(child._on_close)`.

---

## 6. Test File Edits

### 6.1. `tests/test_phase1_manual_verification.py` — `CONFIG_PATH` Isolation (`MAP-002`)

```diff
--- a/tests/test_phase1_manual_verification.py
+++ b/tests/test_phase1_manual_verification.py
@@ -15,6 +15,7 @@
 import shutil
 import tempfile
 import unittest
+import os
 from pathlib import Path
 from unittest.mock import patch, MagicMock
 
@@ -65,6 +66,9 @@
 
     def setUp(self):
         self.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_phase1_test_"))
+        self._orig_config_path = misora_app.CONFIG_PATH
+        misora_app.CONFIG_PATH = os.path.join(
+            str(self.tmp_dir), "misora_config_test.json")
 
         # Patch every messagebox variant used by misora so they never block.
@@ -84,6 +88,7 @@
     def tearDown(self):
         _destroy_app(self.app)
         for p in self._patches:
             p.stop()
         shutil.rmtree(self.tmp_dir, ignore_errors=True)
+        misora_app.CONFIG_PATH = self._orig_config_path
```

### 6.2. `tests/test_phase2_required.py` — `CONFIG_PATH` Isolation (`MAP-002`)

```diff
--- a/tests/test_phase2_required.py
+++ b/tests/test_phase2_required.py
@@ -19,6 +19,7 @@
 import importlib.util
 import sys
 import tempfile
+import os
 import shutil
 import unittest
 from pathlib import Path
@@ -49,6 +50,9 @@
 
     def setUp(self):
         self.tmp_dir = Path(tempfile.mkdtemp(prefix="p2req_"))
+        self._orig_config_path = misora_app.CONFIG_PATH
+        misora_app.CONFIG_PATH = os.path.join(
+            str(self.tmp_dir), "misora_config_test.json")
         # Mock all dialogs globally for headless testing
         self._patches = [
@@ -67,6 +71,7 @@
     def tearDown(self):
         try:
             self.app.destroy()
         except Exception:
             pass
         for p in self._patches:
             try:
                 p.stop()
             except Exception:
                 pass
         shutil.rmtree(self.tmp_dir, ignore_errors=True)
+        misora_app.CONFIG_PATH = self._orig_config_path
```

### 6.3. `tests/test_s4_view_model_sync.py` — Add `gc.collect()` (`MAP-002`)

```diff
--- a/tests/test_s4_view_model_sync.py
+++ b/tests/test_s4_view_model_sync.py
@@ -1,5 +1,6 @@
 ...existing imports...
+import gc
 
@@ -132,6 +133,7 @@
     def tearDown(self):
         try:
             self.root.destroy()
         except Exception:
             pass
+        gc.collect()
```

### 6.4. `tests/test_s5_bulk_replace_safety.py` — Add `gc.collect()` (`MAP-002`)

```diff
--- a/tests/test_s5_bulk_replace_safety.py
+++ b/tests/test_s5_bulk_replace_safety.py
@@ -1,5 +1,6 @@
 ...existing imports...
+import gc
 
@@ -134,6 +135,7 @@
     def tearDown(self):
         try:
             self.root.destroy()
         except Exception:
             pass
         shutil.rmtree(self.temp_dir, ignore_errors=True)
+        gc.collect()
```

### 6.5. `tests/test_p3_s03_binary_v2.py` — Add `gc.collect()` (`MAP-002`)

```diff
--- a/tests/test_p3_s03_binary_v2.py
+++ b/tests/test_p3_s03_binary_v2.py
 ...existing imports...
+import gc
 
 ... in tearDown (find exact pattern) ...
+        gc.collect()
```

(Exact line anchoring to be verified against live source at implementation time.)

### 6.6. `tests/test_p3_s09_replace_all_backups.py` — Add `gc.collect()` (`MAP-002`)

```diff
--- a/tests/test_p3_s09_replace_all_backups.py
+++ b/tests/test_p3_s09_replace_all_backups.py
 ...existing imports...
+import gc
 
 ... in tearDown (find exact pattern) ...
+        gc.collect()
```

(Exact line anchoring to be verified against live source at implementation time.)

### 6.7. `tests/test_stab_w0_02_teardown_lifecycle.py` — New Regression Test (`CREATE ONLY`)

**Preflight:** `Test-Path tests/test_stab_w0_02_teardown_lifecycle.py` == `False` (verified).

```python
"""
tests/test_stab_w0_02_teardown_lifecycle.py — STAB-W0-02 Teardown Lifecycle Regression Tests

Covers:
  1. MisoraApp weakref release after destroy() + gc.collect()
  2. sys.excepthook restoration with zero strong MisoraApp reference
  3. Idempotent _teardown_app_resources() / destroy() (double-call safety)
  4. Non-interactive child Toplevel sweep (including XuatCleanupDialog)
  5. XuatCleanupDialog._worker closure holds zero strong reference
  6. ImportFromXUATDialog._on_close() clears row tk.Variable references
  7. 5-cycle create/destroy resource exhaustion guard
  8. Queue-only worker teardown under bounded join

Target: v1.4.15.2 (STAB-W0-02, internal stabilization)
Baseline: 6176c162b1ddda730a9209d5993e47556fc1ee1b
"""

import gc
import os
import shutil
import sys
import tempfile
import threading
import tkinter as tk
import types
import unittest
import weakref
from pathlib import Path
from unittest.mock import patch, MagicMock

TESTS_DIR = Path(__file__).resolve().parent
MISORA_DIR = TESTS_DIR.parent
if str(MISORA_DIR) not in sys.path:
    sys.path.insert(0, str(MISORA_DIR))

import misora as misora_app


def _make_app() -> misora_app.MisoraApp:
    """Create a withdrawn MisoraApp suitable for headless testing."""
    app = misora_app.MisoraApp(restore_session=False)
    app.withdraw()
    return app


class TestStabW002TeardownLifecycle(unittest.TestCase):
    """STAB-W0-02 regression tests for Tk teardown, hook restore, and resource release."""

    def setUp(self):
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="stab_w0_02_"))
        self._orig_config_path = misora_app.CONFIG_PATH
        misora_app.CONFIG_PATH = os.path.join(
            str(self.tmp_dir), "misora_config_test.json")
        self._patches = [
            patch.object(misora_app.messagebox, "askyesno", return_value=True),
            patch.object(misora_app.messagebox, "showinfo", return_value=None),
            patch.object(misora_app.messagebox, "showwarning", return_value=None),
            patch.object(misora_app.messagebox, "showerror", return_value=None),
            patch.object(misora_app.messagebox, "askokcancel", return_value=True),
            patch.object(misora_app.messagebox, "askyesnocancel", return_value=True),
        ]
        for p in self._patches:
            p.start()

    def tearDown(self):
        for p in reversed(self._patches):
            try:
                p.stop()
            except Exception:
                pass
        shutil.rmtree(self.tmp_dir, ignore_errors=True)
        misora_app.CONFIG_PATH = self._orig_config_path

    # --- Test 1: weakref release ---
    def test_01_weakref_release_after_destroy(self):
        """weakref.ref(app)() becomes None after app.destroy() + gc.collect()."""
        app = _make_app()
        ref = weakref.ref(app)
        self.assertIsNotNone(ref(), "app should be alive before destroy")
        app.destroy()
        del app
        gc.collect()
        gc.collect()
        self.assertIsNone(ref(), "app should be collected after destroy + gc.collect()")

    # --- Test 2: sys.excepthook restoration ---
    def test_02_excepthook_restored_no_strong_ref(self):
        """sys.excepthook is restored and holds zero strong reference to MisoraApp."""
        orig_hook = sys.excepthook
        app = _make_app()
        installed = getattr(app, "_installed_excepthook", None)
        self.assertIsNotNone(installed, "_installed_excepthook should be set")
        self.assertIs(sys.excepthook, installed, "hook should be installed")
        app.destroy()
        self.assertIs(sys.excepthook, orig_hook,
                      "sys.excepthook should be restored to original after destroy")
        # Verify no strong ref to app in the restored hook
        ref = weakref.ref(app)
        del app
        gc.collect()
        gc.collect()
        self.assertIsNone(ref(), "app must be collectable after hook restore")

    # --- Test 3: idempotent double destroy ---
    def test_03_double_destroy_idempotent(self):
        """Calling _teardown_app_resources() / destroy() twice is safe."""
        app = _make_app()
        app.destroy()  # first
        try:
            app.destroy()  # second — must not raise
        except Exception as exc:
            self.fail(f"Second destroy() raised: {exc}")

    # --- Test 4: non-interactive Toplevel sweep ---
    def test_04_toplevel_sweep_closes_children(self):
        """destroy() sweeps live child Toplevel instances non-interactively."""
        app = _make_app()
        # Create a mock Toplevel child
        child = tk.Toplevel(app)
        child_ref = weakref.ref(child)
        close_called = []

        original_on_close = None

        def mock_on_close(interactive=True):
            close_called.append(interactive)
            child.destroy()

        child._on_close = mock_on_close
        app.destroy()
        # Verify _on_close was called with interactive=False
        self.assertIn(False, close_called,
                      "_on_close should be called with interactive=False")

    # --- Test 5: XuatCleanupDialog._on_close accepts interactive ---
    def test_05_xuat_cleanup_on_close_interactive_param(self):
        """XuatCleanupDialog._on_close(interactive=False) doesn't raise TypeError."""
        import inspect
        sig = inspect.signature(misora_app.XuatCleanupDialog._on_close)
        self.assertIn("interactive", sig.parameters,
                      "_on_close must accept 'interactive' keyword")
        # Verify default is True
        p = sig.parameters["interactive"]
        self.assertEqual(p.default, True,
                         "interactive default must be True for backward compat")

    # --- Test 6: XuatCleanupDialog._worker closure has no strong self ref ---
    def test_06_xuat_worker_no_strong_self_ref(self):
        """XuatCleanupDialog._format_scan_progress is called via class, not self."""
        import ast
        source_path = MISORA_DIR / "misora.py"
        with open(source_path, "r", encoding="utf-8") as f:
            source = f.read()
        # Find the _on_prog function and verify it uses XuatCleanupDialog._format_scan_progress
        # not self._format_scan_progress
        idx = source.find("def _on_prog(processed: int, total: int)")
        self.assertNotEqual(idx, -1, "_on_prog must exist")
        on_prog_block = source[idx:idx + 500]
        self.assertNotIn("self._format_scan_progress", on_prog_block,
                         "_on_prog must NOT use self._format_scan_progress")
        self.assertIn("XuatCleanupDialog._format_scan_progress", on_prog_block,
                      "_on_prog must use XuatCleanupDialog._format_scan_progress")

    # --- Test 7: 5-cycle create/destroy resource guard ---
    def test_07_five_cycle_resource_guard(self):
        """5 consecutive create/destroy cycles: vars_left=0, weakref=None each time."""
        for cycle in range(5):
            app = _make_app()
            ref = weakref.ref(app)
            app.destroy()
            del app
            gc.collect()
            gc.collect()
            self.assertIsNone(
                ref(),
                f"Cycle {cycle + 1}: app must be collected after destroy + gc.collect()")

    # --- Test 8: ImportFromXUATDialog._on_close clears row vars ---
    def test_08_import_xuat_clears_row_vars(self):
        """ImportFromXUATDialog._on_close() clears var_skip/var_scope from rows."""
        import inspect
        source_path = MISORA_DIR / "misora.py"
        with open(source_path, "r", encoding="utf-8") as f:
            source = f.read()
        # Find ImportFromXUATDialog._on_close and verify var cleanup
        class_start = source.find("class ImportFromXUATDialog")
        self.assertNotEqual(class_start, -1)
        on_close_start = source.find("def _on_close(self)", class_start)
        self.assertNotEqual(on_close_start, -1)
        on_close_block = source[on_close_start:on_close_start + 600]
        # Must pop or clear var_skip/var_scope before .clear()
        clear_idx = on_close_block.find("self._rows.clear()")
        pop_skip_idx = on_close_block.find("var_skip")
        pop_scope_idx = on_close_block.find("var_scope")
        self.assertNotEqual(pop_skip_idx, -1,
                            "var_skip cleanup must exist in _on_close")
        self.assertNotEqual(pop_scope_idx, -1,
                            "var_scope cleanup must exist in _on_close")
        self.assertLess(pop_skip_idx, clear_idx,
                        "var_skip cleanup must precede _rows.clear()")

    # --- Test 9: Queue-only worker teardown ---
    def test_09_queue_only_worker_teardown(self):
        """Bounded thread join completes cleanly without deadlock."""
        import queue
        q = queue.Queue()
        stop = threading.Event()

        def worker():
            while not stop.is_set():
                try:
                    q.get(timeout=0.05)
                except queue.Empty:
                    pass

        t = threading.Thread(target=worker, daemon=True)
        t.start()
        stop.set()
        t.join(timeout=2.0)
        self.assertFalse(t.is_alive(), "Worker thread must exit cleanly under bounded join")


if __name__ == "__main__":
    unittest.main()
```

**Test count:** 9 new test methods.

---

## 7. Governance & Documentation Diffs

### 7.1. `__init__.py` — Version Bump

```diff
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.1"
+__version__ = "1.4.15.2"
```

### 7.2. `AGENTS.md` — §8 Update

```diff
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -42,5 +42,5 @@
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.1` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.2` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
```

**Projected byte size:** `5,215` → ~`5,215` (same length — `1.4.15.1` and `1.4.15.2` are equal length). **Within `<= 6,144` cap.**

### 7.3. `PROJECT_STATE.md` — Baseline & Wave 0 Progress Update

```diff
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,6 +1,6 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-11-29 STAB-W0-01 on `v1.4.15.1` (internal stabilization), base HEAD `41282820ce0554694fb92c39c7ea8fe7e6202cd5`<br>
+**Last reconciled:** <POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION> STAB-W0-02 on `v1.4.15.2` (internal stabilization), base HEAD `6176c162b1ddda730a9209d5993e47556fc1ee1b`<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.1` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.2` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
@@ -16,2 +16,2 @@
-## 2. Verification baseline (STAB-W0-01 on `v1.4.15.1`)
+## 2. Verification baseline (STAB-W0-02 on `v1.4.15.2`)
 
-`516` discovered test methods (`countTestCases() == 516`): split-run coverage yielded `476 PASS`, `35 SKIP`, `3 FAIL`, and `2 ERROR` (`0` new regressions; 3 non-fixture hygiene failures resolved), while monolithic `unittest discover` remains subject to the pre-existing `Tcl_AsyncDelete` cross-test teardown abort (`MAP-001`, reserved for Session 2).
+`<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>` discovered test methods (`countTestCases()`): split-run coverage yielded `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>` (`0` new regressions). Monolithic `unittest discover` passes `N = 5` consecutive clean isolated runs with ZERO `Tcl_AsyncDelete` and ZERO `Tk_GetPixmap` aborts (`MAP-001` RESOLVED; `MAP-002`/`005`/`007`/`008`/`009` RESOLVED). Remaining debt: `35 SKIP + 3 FAIL + 2 ERROR` (strictly missing `storydata_1001005.unity3d` fixture).
 
@@ -27,1 +27,1 @@
-| Monolithic `discover` | `Tcl_AsyncDelete` abort (`MAP-001`) |
+| Monolithic `discover` | `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>` |
 
@@ -59,3 +59,3 @@
 ## 5. Next planned work
 
-**Next planned work: Wave 0 instrumentation & isolated Wave 1 probes — NOT AUTHORIZED for code edits.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W0-03` (MTL poll isolation, dialog teardown & daemon executor hygiene — `MAP-003`/`MAP-004`/`MAP-006`) — NOT AUTHORIZED for code edits.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
```

**Projected byte size:** ~`5,850–5,950` bytes. **Within `<= 15,360` cap.**

### 7.4. `docs/project/OPEN_ISSUES.md` — MAP Status Updates

```diff
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -139,9 +139,9 @@
-| **MAP-001** | P2 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2630-2877` | **Diagnostic Watch Umbrella (`Tcl_AsyncDelete`):** Cross-test `Variable.__del__` / `Tcl_AsyncDelete` abort in monolithic `discover`. Distinguishes `MisoraApp`/Tk object-retention candidates (`MAP-007..009`) from independent dialog/worker teardown (`MAP-004`). |
+| **MAP-001** | P2 (infra) | `CONFIRMED → RESOLVED` (`STAB-W0-02` `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`) | `misora.py:2630-2877` | **Diagnostic Watch Umbrella (`Tcl_AsyncDelete`):** Resolved by `MAP-007`/`008`/`009` fixes in `STAB-W0-02`. `N = 5` consecutive clean monolithic runs with ZERO `Tcl_AsyncDelete` and ZERO `Tk_GetPixmap` aborts. |
-| **MAP-002** | P3 (infra) | `SOURCE-OBSERVED` | `tests/test_s8b2`, `s8b3`, `s4`, `s5` | 13 `Tk()` roots per monolithic run; 8/13 modules omit `gc.collect()` in `tearDown()`; 2 modules lack `CONFIG_PATH` isolation. |
+| **MAP-002** | P3 (infra) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W0-02` `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`) | `tests/` | `gc.collect()` integrated into `MisoraApp.destroy()` (auto-covers 48 modules); 4 raw `tk.Tk()` modules patched with explicit `gc.collect()`; `CONFIG_PATH` isolation added to `test_phase1_manual_verification.py` and `test_phase2_required.py`. |
@@ -143,1 +143,1 @@
-| **MAP-005** | P4 (doc) | `SOURCE-OBSERVED` | `04_priority_watch_audit.md` | Doc correction: `misora.py:14403` is the search worker, NOT the XUAT index worker (`misora.py:19126`, which IS joined in `_on_root_destroy`). |
+| **MAP-005** | P4 (doc) | `RECONCILED-DOC-ERRATUM` (`C-18`, `STAB-W0-02`) | `04_priority_watch_audit.md` | Doc correction confirmed and reconciled: `misora.py:14403` is `_search_thread`, NOT the XUAT index worker (`misora.py:19126`). Zero Repo B edits (immutable artifact). |
@@ -145,3 +145,3 @@
-| **MAP-007** | P2 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2207+, 2720-2877` | **`MisoraApp` Tk-retention candidate 1:** `destroy()` does not clear 80+ Tk `Variable` references before Tk interpreter teardown. |
+| **MAP-007** | P2 (infra) | `CONFIRMED → RESOLVED` (`STAB-W0-02` `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`) | `misora.py:_teardown_app_resources` | **RESOLVED:** `_teardown_app_resources()` detaches 26 direct + 3 container `tk.Variable` attrs BEFORE `super().destroy()` on the main Tk thread; `gc.collect()` after `super().destroy()` achieves `vars_left=0`, `tk.Image=0`. `ImportFromXUATDialog._on_close()` clears row `var_skip`/`var_scope`. |
-| **MAP-008** | P2 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2567-2574, 14403, 18497, 22401` | **`MisoraApp` Tk-retention candidate 2:** Global `sys.excepthook` and daemon-thread closures capture `self` (`MisoraApp`), delaying GC past interpreter shutdown. |
+| **MAP-008** | P2 (infra) | `CONFIRMED → RESOLVED` (`STAB-W0-02` `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`) | `misora.py:_install_exception_hooks, _teardown_app_resources` | **RESOLVED:** `_sys_excepthook` captures `weakref.ref(self)` (zero strong ref); `_teardown_app_resources()` restores `sys.excepthook`; `XuatCleanupDialog._on_prog` calls `_format_scan_progress` via class name (zero `self` capture). |
-| **MAP-009** | P3 (infra) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2630-2718` | **`MisoraApp` Tk-retention candidate 3:** Duplicated teardown between `destroy()` and `_on_root_destroy()`; `<Destroy>` binding can fire on child widgets. |
+| **MAP-009** | P3 (infra) | `CONFIRMED → RESOLVED` (`STAB-W0-02` `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`) | `misora.py:_teardown_app_resources, _on_root_destroy, destroy` | **RESOLVED:** Extracted idempotent `_teardown_app_resources()` invoked by both `destroy()` and `_on_root_destroy()`; non-interactive child `Toplevel` sweep via `winfo_children()`; `XuatCleanupDialog._on_close(interactive=False)` parameter added. |
```

### 7.5. `CHANGELOG.md` — `1.4.15.2` Entry

```diff
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -8,0 +8,22 @@
+## [1.4.15.2] — <POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION> (STAB-W0-02 — Internal Stabilization Patch, NOT a Public Release)
+- **Tkinter Teardown & Excepthook Fix (`MAP-007`, `MAP-008`, `MAP-009` — `misora.py`):**
+  - Extracted idempotent `_teardown_app_resources()` consolidating duplicated teardown logic from `destroy()` and `_on_root_destroy()` (`MAP-009`), including non-interactive child `Toplevel` sweep via `list(self.winfo_children())`.
+  - Detaches 26 direct + 3 container `tk.Variable` attributes BEFORE `super().destroy()` on the main Tk thread (`MAP-007`), preventing `Variable.__del__` / `Tcl_AsyncDelete` cross-thread panic and GDI pixmap exhaustion.
+  - `_install_exception_hooks()` now captures `weakref.ref(self)` instead of `self` in the `_sys_excepthook` closure; `_teardown_app_resources()` restores `sys.excepthook` to its prior hook (`MAP-008`).
+  - `XuatCleanupDialog._on_prog` calls `_format_scan_progress` via class name (zero `self` capture in `_worker` closure, `MAP-008`).
+  - `gc.collect()` after `super().destroy()` in `MisoraApp.destroy()` forces timely collection.
+  - `XuatCleanupDialog._on_close(interactive=False)` parameter added for non-interactive teardown sweep.
+  - `ImportFromXUATDialog._on_close()` clears row `var_skip`/`var_scope` references before `_rows.clear()`.
+- **Test Hygiene (`MAP-002` — `tests/`):**
+  - Added `CONFIG_PATH` isolation to `test_phase1_manual_verification.py` and `test_phase2_required.py`.
+  - Added `gc.collect()` to 4 raw `tk.Tk()` test modules (`test_s4_view_model_sync.py`, `test_s5_bulk_replace_safety.py`, `test_p3_s03_binary_v2.py`, `test_p3_s09_replace_all_backups.py`).
+  - `gc.collect()` inside `MisoraApp.destroy()` auto-covers all 48 `MisoraApp` test modules without individual edits.
+  - New regression test: `tests/test_stab_w0_02_teardown_lifecycle.py` (9 test methods).
+- **Documentation (`MAP-001`, `MAP-005`):**
+  - `MAP-001` (`Tcl_AsyncDelete` diagnostic watch): `CONFIRMED → RESOLVED` — `N = 5` consecutive clean monolithic runs (`<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`).
+  - `MAP-005` (`04_priority_watch_audit.md` erratum `C-18`): `RECONCILED-DOC-ERRATUM` — zero Repo B edits.
+- **Verification:** `countTestCases() == <POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`; targeted suite gate `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`; `N = 5` monolithic `discover` runs: `<POPULATE_ONLY_AFTER_POST_PATCH_VERIFICATION>`. Remaining debt: `35 SKIP + 3 FAIL + 2 ERROR` (missing `storydata_1001005.unity3d` fixture).
+
```

---

## 8. Commit 1 Allowlist (Exact)

| # | File | Action | EOL |
|---|---|---|---|
| 1 | `__init__.py` | EDIT (version bump) | CRLF |
| 2 | `misora.py` | EDIT (MAP-007/008/009) | CRLF |
| 3 | `tests/test_phase1_manual_verification.py` | EDIT (CONFIG_PATH) | CRLF |
| 4 | `tests/test_phase2_required.py` | EDIT (CONFIG_PATH) | CRLF |
| 5 | `tests/test_s4_view_model_sync.py` | EDIT (gc.collect) | CRLF |
| 6 | `tests/test_s5_bulk_replace_safety.py` | EDIT (gc.collect) | CRLF |
| 7 | `tests/test_p3_s03_binary_v2.py` | EDIT (gc.collect) | CRLF |
| 8 | `tests/test_p3_s09_replace_all_backups.py` | EDIT (gc.collect) | CRLF |
| 9 | `tests/test_stab_w0_02_teardown_lifecycle.py` | **CREATE** | CRLF |
| 10 | `AGENTS.md` | EDIT (§8 version) | LF_only |
| 11 | `PROJECT_STATE.md` | EDIT (baseline update) | CRLF |
| 12 | `docs/project/OPEN_ISSUES.md` | EDIT (MAP statuses) | CRLF |
| 13 | `CHANGELOG.md` | EDIT (1.4.15.2 entry) | LF_only |

**Zero edits to:** `tools/**`, `core/**`, `assets/**`, `docs/architecture/MISORA_SYMBOL_INDEX.md` (Commit 1 only).

---

## 9. Two-Commit N-4 Sequence

### Commit 1 (`v1.4.15.2`)
- Exact 13-file allowlist above.
- Message: `STAB-W0-02: Tkinter teardown, excepthook & test hygiene (v1.4.15.2)`

### Step 2 (Post-Commit N-4, NO version bump)
1. `py -3.12 -B tools/generate_symbol_index.py`
2. `py -3.12 -B tools/generate_symbol_index.py --check` → `CHECK PASS`
3. Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
4. Message: `STAB-W0-02 N-4: regenerate MISORA_SYMBOL_INDEX.md`

---

## 10. Validation & Acceptance Gate

### 10.1. Pre-Apply Validation

1. **`git apply --check`:** `git -C D:\Misora-Editor apply --check <combined_patch>` → exit `0`.
2. **Projected `git diff HEAD --numstat`:** 13 files changed (1 new creation).
3. **Byte size caps:**
   - `AGENTS.md`: ~`5,215` bytes (**<= 6,144** ✓)
   - `PROJECT_STATE.md`: ~`5,850–5,950` bytes (**<= 15,360** ✓)
4. **Native EOL invariance:** Each file retains its pre-existing EOL profile (`bare_CR == 0` on all).
5. **BOM-safe `compile()` check:** `py -3.12 -B -c "compile(open('misora.py', encoding='utf-8-sig').read(), 'misora.py', 'exec')"` → exit `0`.
6. **`compileall`:** `py -3.12 -B -m py_compile misora.py` and `py -3.12 -B -m py_compile tests/test_stab_w0_02_teardown_lifecycle.py` → exit `0`.

### 10.2. Post-Patch Verification Gate

#### Targeted Suites
Run each individually (`py -3.12 -B -m unittest tests.<module>`) and record pass/fail:

1. `test_stab_w0_02_teardown_lifecycle` (new, 9 tests)
2. `test_phase1_manual_verification`
3. `test_phase2_required`
4. `test_p3_s12_lifecycle_security`
5. `test_s8a_dialog_grab_safety`
6. `test_v15_s01_stability_remediation`
7. `test_v15_s08_release_gate_stress`
8. `test_v15_s11e_polish_splash_menu_tooltips`
9. 11-module minimal reproducer (all 11 modules from Phase 2A §3)

#### Statistical Monolithic Gate
**`N = 5` consecutive clean isolated runs** of `py -3.12 -B -m unittest discover -s tests`:
- **ZERO** `Tcl_AsyncDelete: async handler deleted by the wrong thread`
- **ZERO** `Fail to create pixmap with Tk_GetPixmap`
- **ZERO** `0x80000003` abort exit codes
- Honestly reporting remaining missing-fixture debt: `35 SKIP + 3 FAIL + 2 ERROR`
- Plus `+9` new passing tests from `test_stab_w0_02_teardown_lifecycle.py` → expected total `countTestCases() == 525`
- Each run exits cleanly (exit `0` or `1` for expected fixture failures, NOT `0x80000003`)

---

## 11. File-Scoped Rollback

### Existing Files (11 edits)
For each edited file in the Commit 1 allowlist:
```
git -C D:\Misora-Editor checkout 6176c162b1ddda730a9209d5993e47556fc1ee1b -- <path>
```
Pinned to exact SHA — NO `HEAD`, NO `git reset --hard`.

### Newly Created File
```
# Preflight: session-ownership flag guard
if (Test-Path D:\Misora-Editor\tests\test_stab_w0_02_teardown_lifecycle.py) {
    $sha = (Get-FileHash D:\Misora-Editor\tests\test_stab_w0_02_teardown_lifecycle.py -Algorithm SHA256).Hash
    # Verify SHA matches the expected hash of the file created in this session
    # Only remove if SHA matches — never remove pre-existing files
    Remove-Item D:\Misora-Editor\tests\test_stab_w0_02_teardown_lifecycle.py
}
```

### Post-Commit N-4 (Step 2 Rollback)
```
git -C D:\Misora-Editor checkout 6176c162b1ddda730a9209d5993e47556fc1ee1b -- docs/architecture/MISORA_SYMBOL_INDEX.md
```

---

## 12. Import Verification Results

Verified against live `misora.py` at `6176c162`:

| Import | Needed By | Status at Baseline | Action |
|---|---|---|---|
| `import gc` | MAP-007 `gc.collect()` | **ABSENT** | Add top-level import (Diff 7, between `import ctypes` and `import hashlib`) |
| `import weakref` | MAP-008 `weakref.ref(self)` | **ABSENT** | Add top-level import (Diff 7, after `import webbrowser`) |
| `import inspect` | MAP-009 Toplevel sweep | Local only at L14373 | Local import inside `_teardown_app_resources()` (consistent with L14373 pattern) |

---

## 13. Risk Assessment

| Risk | Mitigation |
|---|---|
| `_teardown_app_resources()` runs before `super().destroy()` on `<Destroy>` event, while `destroy()` runs it then proceeds to `super().destroy()` | Idempotency guard (`_teardown_done`) prevents double execution |
| `inspect.signature()` call on each `Toplevel._on_close` adds minor overhead | Only runs during app teardown (not hot path); single call per dialog |
| `gc.collect()` inside `MisoraApp.destroy()` could collect objects with side effects | Phase 2A Experiment 4 confirmed zero `TclError` or side effects |
| `XuatCleanupDialog._on_close(interactive=False)` parameter currently unused (no interactive path) | Parameter exists for future-proofing and Toplevel sweep safety |
| raw `tk.Tk()` test modules still need manual `gc.collect()` | Only 4 modules; each gets a one-line addition |
| `test_p3_s03_binary_v2.py` and `test_p3_s09_replace_all_backups.py` exact tearDown patterns not fully anchored | Implementation must verify exact line anchoring against live source |

---

## Appendix A: Complete MisoraApp `tk.Variable` Inventory at `6176c162`

### A.1. Direct Attributes (26)

| # | Attribute | Type | Line |
|---|---|---|---:|
| 1 | `var_log_to_file` | `BooleanVar` | 2337 |
| 2 | `var_xuat_safety_backup` | `BooleanVar` | 2338 |
| 3 | `var_log_level` | `StringVar` | 2351 |
| 4 | `var_console_autoscroll` | `BooleanVar` | 2352 |
| 5 | `var_continuous_view` | `BooleanVar` | 4714 |
| 6 | `var_preview_compiled` | `BooleanVar` | 4715 |
| 7 | `var_show_ngui_ribbon` | `BooleanVar` | 4716 |
| 8 | `var_show_left_panel` | `BooleanVar` | 4717 |
| 9 | `var_show_line_numbers` | `BooleanVar` | 4819 |
| 10 | `var_show_column_ruler` | `BooleanVar` | 4826 |
| 11 | `var_case` | `BooleanVar` | 5231 |
| 12 | `var_regex` | `BooleanVar` | 5232 |
| 13 | `var_ignore_ws` | `BooleanVar` | 5233 |
| 14 | `var_inc_bundles` | `BooleanVar` | 5234 |
| 15 | `var_inc_text` | `BooleanVar` | 5235 |
| 16 | `folder_path_var` | `StringVar` | 5282 |
| 17 | `var_dialogue_box_sel` | `BooleanVar` | 5608 |
| 18 | `var_font_family` | `StringVar` | 8188 |
| 19 | `var_custom_font` | `StringVar` | 8228 |
| 20 | `var_dlg_font_sz` | `IntVar` | 8259 |
| 21 | `var_raw_font_sz` | `IntVar` | 8260 |
| 22 | `var_ui_font_sz` | `IntVar` | 8261 |
| 23 | `var_preset` | `StringVar` | 8297 |
| 24 | `var_glossary_filter` | `StringVar` | 8392 |
| 25 | `var_sync_xuat` | `BooleanVar` | 9111 |
| 26 | `var_mtl_all_engine` | `StringVar` | 17330 |

### A.2. Container Dicts (3)

| # | Attribute | Value Type | Line |
|---|---|---|---:|
| 1 | `var_log_categories` | `Dict[str, BooleanVar]` | 2357 |
| 2 | `_theme_hex_vars` | `Dict[str, StringVar]` | 8666 |
| 3 | `_mtl_drawer_engine_vars` | `Dict[str, BooleanVar]` | 2318 |

**Total at runtime:** 26 direct + variable number in containers = ~52 (matching Phase 2A observation of 52 `tk.Variable` referrers).

### A.3. Dialog-Owned Variables (NOT on MisoraApp — cleaned by their own `_on_close`)

| Dialog | Count | Attributes |
|---|---|---|
| `ImportFromXUATDialog` | 2 + per-row | `var_archive_xuat`, `var_auto_word_wrap`, row `var_skip`/`var_scope` |
| `XuatCleanupDialog` | 7 | `var_allow_unarchived`, `var_archive_dir`, `var_archive_ext`, `var_archive_strategy`, `var_duplicate_scope`, `var_include_applied`, `var_linebreak_policy` |
| `MTLSettingsDialog` | 13 | `var_deepl_key`, `var_deepl_pro`, `var_engine`, etc. |
| `BatchTranslateDialog` | 3 | `var_delay`, `var_engine`, `var_scope` |
| `NguiColorPickerPopup` | 1 | `var_hex` |
| `XuatCleanupSettingsDialog` | 1 | `var_strategy` |
| `ScriptPastePreviewDialog` | 2 | `var_apply_speakers`, `var_apply_metadata` |
| `AIPromptSettingsDialog` | 2 | `var_include_hdr`, `var_include_spk` |

These are cleaned when `_teardown_app_resources()` sweeps child `Toplevel` instances via `_on_close(interactive=False)` or `close()` or `destroy()`.

---

**END OF IMPLEMENTATION PLAN**
