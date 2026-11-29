# WAVE 0 BLUEPRINT — TEST HYGIENE, TKINTER TEARDOWN & WORKER LIFECYCLE (`STAB-W0-01`..`STAB-W0-03`)

**Wave Objective:** Achieve a deterministic, zero-abort monolithic test suite and leak-free Tk/dialog/worker teardown before modifying Wave 1 data-safety logic.  
**Exact Canonical Entries Covered (9/9):** `MAP-001`, `MAP-002`, `MAP-003`, `MAP-004`, `MAP-005`, `MAP-006`, `MAP-007`, `MAP-008`, `MAP-009`.

---

## `STAB-W0-01` (`v1.4.15.1`) — COMPLETED & PUSHED

- **Commits on `ImaterialC/Misora-Editor` `main`:**
  - Commit 1: `4212a792633ff868f4ebf3b55122659fde878bcb` (13 allowlisted files; `__version__ = "1.4.15.1"`, `DEC-16`, restored `misora_config.default.json`, fixed 3 non-fixture fails & `test_v15_s02:253` docstring, cleaned `63035967` provenance & Section E).
  - Commit 2 (N-4): `46b683044abeb42f8ab2e2dcea143e5176ef5ba8` (regenerated `docs/architecture/MISORA_SYMBOL_INDEX.md` — `CHECK PASS`).
  - Subsequent Repo Commit: `6176c162b1ddda730a9209d5993e47556fc1ee1b` (`Cloud Sync`; production `.py` unchanged).
- **Verified Post-`STAB-W0-01` Tally:** Targeted 8-suite gate `56/56 OK`; 7-batch split-run across `516` tests = `476 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`0` non-fixture failures; remaining debt strictly missing `storydata_1001005.unity3d`).

---

## `STAB-W0-02` (Next Session — `v1.4.15.2`) — `Tcl_AsyncDelete` Bisect, Test Harness Hygiene & Core Teardown

**Exact Canonical IDs:** `MAP-001` (Diagnostic Watch Umbrella), `MAP-002` (Tk root teardown `gc.collect()` + missing `CONFIG_PATH` isolation), `MAP-005` (`04_priority_watch_audit.md` doc erratum — administrative close ONLY), `MAP-007` (80+ Tk `Variable` references + dialog variables), `MAP-008` (`sys.excepthook` & daemon closures retaining `self`), `MAP-009` (duplicated teardown between `destroy()` and `_on_root_destroy()`).  
*(Dynamic Scope Rule: If Phase 2A bisect proves a `MAP-004` dialog/executor worker triggers monolithic `Tcl_AsyncDelete`, pull that sub-item into `STAB-W0-02` immediately.)*

### Strict Two-Phase Execution Mandate (NO BLIND PATCHING)

#### Phase 2A — Read-Only Instrumentation & Empirical Bisect (Before Any Code Edit)
1. Confirm `git diff --stat 8affb7c5..6176c162 -- misora.py core assets` is empty (confirming production code parity with the audit baseline).
2. Reproduce monolithic `py -3.12 -B -m unittest discover -s tests -v` over `N_base = 5` consecutive runs to measure baseline abort probability `p = aborts / 5` and capture verbatim stderr, exit code, and failing module boundary.
3. Run a read-only in-memory bisect script (`py -3.12 -B -c ...`, zero files written inside `D:\Misora-Editor`) to isolate:
   - Minimal failing module pair `(Module_A, Module_B)`;
   - Harness-only experiment: verify whether adding main-thread `gc.collect()` in `tearDown()` alone stops the abort (`MAP-002` ZA hypothesis);
   - Active non-main threads (`threading.enumerate()`) and strong referrers (`gc.get_referrers(app)`) surviving `app.destroy()`;
   - Empirically compare detaching `tk.Variable` references BEFORE vs AFTER `super().destroy()` on the main Tk thread;
   - **Exact Live `CONFIG_PATH` & `gc.collect()` Audit (`MAP-002`):** Run a repo-wide static scan across ALL `tests/test_*.py` files to produce the exact verified count and full filenames of: (a) every Tk-root test module lacking `gc.collect()` in `tearDown()`, and (b) every test module lacking `CONFIG_PATH` isolation (auditing `test_s4_view_model_sync.py`, `test_s5_bulk_replace_safety.py`, `test_s8b2_memory_guards.py`, `test_s8b3_encoding_detection.py`, and all other test files — resolving the v2 `"2 modules"` vs 4-name wording discrepancy cleanly from live source).
4. **Escalation Gate:** If bisect identifies a root cause completely outside `MAP-002/004/007/008/009`, STOP and escalate to external reviewers before Phase 2B.

#### Phase 2B — Targeted Fixes (Anchored by Symbol, Re-Pinned at Live `HEAD`)
1. **`MAP-009` — Unify Duplicated Teardown (`destroy()` vs `_on_root_destroy()`):**
   - Extract a single idempotent `_teardown_app_resources()` helper invoked by both `destroy()` and `_on_root_destroy()` (preserving `if event.widget is not self: return` guard on `<Destroy>`).
   - Sweep ALL live child `tk.Toplevel` instances via `list(self.winfo_children())` using a **non-interactive** close path (`dlg._on_close(interactive=False)` or `_cleanup_for_teardown()` that NEVER displays `messagebox` or calls `wait_window()`, and is strictly idempotent).
2. **`MAP-008` — Eliminate `sys.excepthook` & Daemon Closure Retention of `self`:**
   - In `_install_exception_hooks()`: store `self._prev_excepthook` and capture `app_ref = weakref.ref(self)` inside the hook closure. Restore `sys.excepthook = self._prev_excepthook` in `_teardown_app_resources()` ONLY if `sys.excepthook is self._installed_excepthook`.
   - Fix hidden closure leak at `XuatCleanupDialog` (`misora.py:22382`: `self._format_scan_progress(...)` -> `XuatCleanupDialog._format_scan_progress(...)`) and audit `_search_thread` (`L14403`) + other daemon workers.
   - **Deadlock-Free Join Rule:** Only perform bounded `thread.join(timeout=...)` on the Tk main thread for workers verified to post ONLY to a `queue.Queue` (NEVER calling `app.after()` / `tk.call()` directly from the worker thread).
3. **`MAP-007` — Safe Main-Thread Cleanup of Tk `Variable` References:**
   - Inside `_teardown_app_resources()` (main Tk thread, order verified in Phase 2A), cancel pending `after` jobs and detach `tk.Variable` attributes owned by `self` (including container dicts `var_log_categories`, `_theme_hex_vars`, `_mtl_drawer_engine_vars`) WITHOUT deleting non-Tk data attributes inspected by tests post-`destroy()`.
   - Clear dialog-owned `tk.Variable` containers (e.g., `ImportFromXUATDialog._rows` `var_skip`/`var_scope`) inside each dialog's `_on_close()`.
4. **`MAP-002` — Test Harness Isolation & Main-Thread GC:**
   - Isolate `CONFIG_PATH` in every exact un-isolated test file confirmed by the Phase 2A live scan.
   - Add deterministic `app.destroy()` + main-thread `gc.collect()` in `tearDown()` of every Tk test module lacking it.
5. **`MAP-005` — Administrative Erratum Closeout (ZERO Edits to Immutable Artifacts):**
   - Record `MAP-005` (`04_priority_watch_audit.md` erratum `C-18`) as `RECONCILED-DOC-ERRATUM` in `OPEN_ISSUES.md` without touching any of the 25 immutable Repo B files.

### Required TDD & Exact Statistical Monolithic Discover Gate
- New regression test file `tests/test_stab_w0_02_teardown_lifecycle.py`:
  1. `weakref.ref(app)()` becomes `None` after `app.destroy()` + `gc.collect()`.
  2. Calling `_teardown_app_resources()` / `destroy()` twice is idempotent and closes child `Toplevel` dialogs non-interactively without hanging.
  3. Queue-only workers joined during `destroy()` exit cleanly without deadlock or `RuntimeError`.
  4. `XuatCleanupDialog._worker` closure holds zero strong reference to `XuatCleanupDialog` / `MisoraApp`.
- **Well-Defined Statistical Monolithic Discover Gate (Zero Division-by-Zero / Domain Errors):**
  - **Case `p == 0` (0 aborts in Phase 2A baseline):** Do **NOT** divide by zero and do **NOT** claim `MAP-001` was reproduced/fixed; keep `MAP-001` marked `WATCH / UNREPRODUCED-IN-PHASE2A` while still landing and verifying the deterministic teardown/hygiene fixes (`MAP-002/005/007/008/009`) across `N = 5` clean monolithic runs.
  - **Case `p == 1.0` (5/5 aborts in Phase 2A):** Require `N = 5` consecutive clean monolithic runs (`0` aborts).
  - **Case `0 < p < 1.0`:** Require `N = max(5, ceil(ln(0.05) / ln(1 - p)))` consecutive clean monolithic runs (`0` aborts; e.g., `p = 0.2 -> N = 14`, `p = 0.4 -> N = 6`, `p = 0.6 -> N = 5`).

---

## `STAB-W0-03` (Planned) — MTL Poll Isolation, Dialog Teardown & Daemon Executor Hygiene

**Exact Canonical IDs:** `MAP-003` (shared `_mtl_drawer_pending` 50 ms poll loop), `MAP-004` (independent dialog/worker teardown: `XuatCleanupDialog`, `MTLSettingsDialog`, `_mtl_all_executor`), `MAP-006` (`ImportFromXUATDialog` worker/button race).

### Technical Fix Designs
1. **`MAP-003` (`misora.py:17875, 17975-17977, 18119-18139, 18435`):** Separate `_mtl_single_pending: int` (Dialogue-mode & single-box refresh) from `_mtl_batch_pending: Dict[int, int]` (per-generation All Script batch). `_cancel_mtl_all_batch()` cancels ONLY the cancelled generation's count, discards stale queued items for that generation, and cancels `_mtl_drawer_poll_id` ONLY when `_mtl_single_pending == 0` AND all active batch counts == `0` AND queue is empty.
2. **`MAP-004` (`misora.py:2329, 2810-2817, 18133-18139, 18473, 22079, 22343-22458, 22881-23107`):**
   - `MTLSettingsDialog`: unify `WM_DELETE_WINDOW`, `Cancel`, and `<Escape>` through ONE idempotent `_cleanup_and_close()` cancelling `_poll_job`; wrap entire `_on_test_connection()` worker starting BEFORE `MTLEngine(cfg)` in `try...except Exception as exc:`, posting `("test_result", seq, False, f"Error: {exc}")`.
   - `XuatCleanupDialog`: idempotent `_on_close(interactive=False)` cancelling `_poll_job`, setting `_scan_cancel_event`, and bounded-joining queue-only `_scan_thread`.
   - `_mtl_all_executor`: replace non-daemon `ThreadPoolExecutor(max_workers=3)` with 3 `threading.Thread(..., daemon=True)` workers reading a bounded `queue.Queue` (preserving `pending_sem = Semaphore(8)` and cooperative `batch_cancel`; keep a compatible shutdown shim if any test inspects `_mtl_all_executor`) so `atexit` NEVER hangs up to 12–60 s on process exit.
3. **`MAP-006` (`misora.py:18440, 19178-19186`):** When the latest `_xuat_index_seq` completes in `_poll_xuat_index_queue()`, invoke ALL queued pending callbacks `(cb_seq, cb)` with `(latest_idx, latest_err)` (guarded by `winfo_exists()`) so `ImportFromXUATDialog` Reload/Apply buttons never stall permanently disabled.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w0_03_timer_dialog_hygiene.py`:
  1. `MAP-003`: Cancel Translate All stops 50 ms poll when idle, discards late cancelled-generation results, allows retry batch, AND keeps polling alive while a concurrent Dialogue-mode request is in flight.
  2. `MAP-004` (`MTLSettingsDialog`): Close via `WM_DELETE_WINDOW`, `Cancel`, and `<Escape>` during test connection cancels `_poll_job` with zero `TclError`; `MTLEngine(cfg)` error posts `("test_result", seq, False, ...)`, re-enables button, stops poll.
  3. `MAP-004` (Subprocess Exit): Spawn Python child process with an in-flight sleeping MTL request (`10 s`), cancel/destroy, assert process exits cleanly within `< 2.0 s`.
  4. `MAP-006`: Concurrent XUAT index reload (`seq 1` superseded by `seq 2`) still invokes `ImportFromXUATDialog` callback and re-enables buttons.
- Regression suites: `test_p3_s11_mtl_threading.py`, `test_s6_threading_decoupling.py`, `test_s8a_dialog_grab_safety.py`, `test_p3_s22_import_xuat.py`, `test_stab_w0_02_teardown_lifecycle.py`.
