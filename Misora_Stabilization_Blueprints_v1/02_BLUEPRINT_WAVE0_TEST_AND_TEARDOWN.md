# WAVE 0 BLUEPRINT — TEST HYGIENE, TKINTER TEARDOWN & WORKER LIFECYCLE (`STAB-W0-01`..`STAB-W0-03`)

**Wave Objective:** Achieve a deterministic, zero-abort monolithic test suite and leak-free Tk/dialog/worker teardown before modifying Wave 1 data-safety logic.  
**Exact Canonical Entries Covered (9/9):** `MAP-001`, `MAP-002`, `MAP-003`, `MAP-004`, `MAP-005`, `MAP-006`, `MAP-007`, `MAP-008`, `MAP-009`.

---

## `STAB-W0-01` (`v1.4.15.1`) — COMPLETED & PUSHED

- **Commits on `ImaterialC/Misora-Editor` `main`:**
  - Commit 1: `4212a792633ff868f4ebf3b55122659fde878bcb` (13 allowlisted files; `__version__ = "1.4.15.1"`, `DEC-16`, restored `misora_config.default.json`, fixed 3 non-fixture fails & `test_v15_s02:253` docstring, cleaned `63035967` provenance & Section E).
  - Commit 2 (N-4): `46b683044abeb42f8ab2e2dcea143e5176ef5ba8` (regenerated `docs/architecture/MISORA_SYMBOL_INDEX.md` — `CHECK PASS`).
  - Subsequent Repo Commit: `6176c162b1ddda730a9209d5993e47556fc1ee1b` (`Cloud Sync` workflow/scripts; production `.py` unchanged).
- **Verified Post-`STAB-W0-01` Tally:** Targeted 8-suite gate `56/56 OK`; 7-batch split-run across `516` tests = `476 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (`0` non-fixture failures; remaining debt strictly missing `storydata_1001005.unity3d`). Monolithic `unittest discover` remains subject to `MAP-001` (`Tcl_AsyncDelete`).

---

## `STAB-W0-02` (Next Session — `v1.4.15.2`) — `Tcl_AsyncDelete` Bisect, Test Harness Hygiene & Core Teardown

**Exact Canonical IDs:** `MAP-001` (Diagnostic Watch Umbrella), `MAP-002` (13 Tk roots / 8/13 `gc.collect()` / 2 missing `CONFIG_PATH` isolations), `MAP-005` (`04_priority_watch_audit.md` doc erratum — administrative close ONLY), `MAP-007` (80+ Tk `Variable` references + dialog variables), `MAP-008` (`sys.excepthook` & daemon closures retaining `self`), `MAP-009` (duplicated teardown between `destroy()` and `_on_root_destroy()`).  
*(Dynamic Scope Rule: If Phase 2A bisect proves a `MAP-004` dialog/executor worker triggers monolithic `Tcl_AsyncDelete`, pull that sub-item into `STAB-W0-02` immediately rather than deferring it to `STAB-W0-03`.)*

### Strict Two-Phase Execution Mandate (NO BLIND PATCHING)

#### Phase 2A — Read-Only Instrumentation & Empirical Bisect (Before Any Code Edit)
1. Reproduce monolithic `py -3.12 -B -m unittest discover -s tests` over `N_base` runs (e.g., 5 runs) to measure baseline abort rate `p` and capture verbatim stderr, exit code, and failing module boundary.
2. Run a read-only in-memory bisect script (`py -3.12 -B -c ...`, zero files written to `D:\Misora-Editor`) to isolate:
   - Minimal failing module pair `(Module_A, Module_B)`;
   - Harness-only experiment: verify whether adding main-thread `gc.collect()` in `tearDown()` alone stops the abort (testing `ZA` hypothesis on `MAP-002` before altering production teardown);
   - Active non-main threads (`threading.enumerate()`) and strong referrers (`gc.get_referrers(app)`) surviving `app.destroy()`;
   - Empirically compare clearing `tk.Variable` references BEFORE vs AFTER `super().destroy()` on the main Tk thread.
3. **Escalation Gate:** If bisect identifies a root cause completely outside `MAP-002/004/007/008/009`, STOP and escalate to external reviewers before Phase 2B.

#### Phase 2B — Targeted Fixes (Anchored by Symbol, Re-Pinned at Live `HEAD`)
1. **`MAP-009` — Unify Duplicated Teardown (`destroy()` vs `_on_root_destroy()`):**
   - Extract a single idempotent `_teardown_app_resources()` helper invoked by both `destroy()` and `_on_root_destroy()` (preserving `if event.widget is not self: return` guard on `<Destroy>`).
   - Sweep ALL live child `tk.Toplevel` instances via `list(self.winfo_children())` (covering `_xuat_cleanup_dialog`, `_xuat_cleanup_settings_dialog`, `_import_xuat_dialog`, `_translator_dialog`, `_color_picker_win`, `_support_me_dialog`, `_about_dialog`, `MTLSettingsDialog`, `BatchTranslateDialog`) using a **non-interactive** close path (e.g., `dlg._on_close(interactive=False)` or `_cleanup_for_teardown()` that NEVER displays `messagebox` or calls `wait_window()`, and is strictly idempotent if called twice).
2. **`MAP-008` — Eliminate `sys.excepthook` & Daemon Closure Retention of `self`:**
   - In `_install_exception_hooks()`: store `self._prev_excepthook` and capture `app_ref = weakref.ref(self)` inside the hook closure (ZERO strong reference to `MisoraApp`). In `_teardown_app_resources()`, restore `sys.excepthook = self._prev_excepthook` ONLY if `sys.excepthook is self._installed_excepthook`.
   - Audit daemon worker closures: fix hidden closure leak at `XuatCleanupDialog` (`misora.py:22382`: change `self._format_scan_progress(...)` to `XuatCleanupDialog._format_scan_progress(...)` so `_worker` does not capture `self -> self.app`), and audit `_search_thread` (`L14403`) + other daemon threads so workers never retain strong `self` or invoke Tk/`after` directly from worker threads.
   - **Deadlock-Free Join Rule:** Before calling any bounded `thread.join(timeout=...)` on the Tk main thread, verify that the worker ONLY posts results to a thread-safe `queue.Queue` and NEVER calls `app.after()` / `tk.call()` synchronously (which would deadlock when mainloop is not running).
3. **`MAP-007` — Safe Main-Thread Cleanup of Tk `Variable` References:**
   - Inside `_teardown_app_resources()` (main Tk thread, order confirmed by Phase 2A), cancel pending `after` jobs and detach `tk.Variable` attributes owned by `self` (including container dicts `var_log_categories`, `_theme_hex_vars`, `_mtl_drawer_engine_vars`) WITHOUT deleting non-Tk data attributes inspected by tests post-`destroy()`.
   - Also clear dialog-owned `tk.Variable` containers (e.g., `ImportFromXUATDialog._rows` `var_skip`/`var_scope`) inside each dialog's `_on_close()` before `destroy()`.
4. **`MAP-002` — Test Harness Isolation & Main-Thread GC:**
   - Isolate `CONFIG_PATH` in the 2 un-isolated test modules (`tests/test_s8b2`, `s8b3`, `s4`, `s5` — verified via grep at Phase 2A) so no test reads/writes local `misora_config.json`.
   - Add deterministic `app.destroy()` + main-thread `gc.collect()` in `tearDown()` of the 8/13 Tk test modules lacking it.
5. **`MAP-005` — Administrative Erratum Closeout (ZERO Edits to Immutable Artifacts):**
   - Record `MAP-005` (`04_priority_watch_audit.md` mislabeling `misora.py:14403` search worker as XUAT index worker `L19126`) as `RECONCILED-DOC-ERRATUM` (`C-18`) in `OPEN_ISSUES.md` without touching any of the 25 immutable Repo B files.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w0_02_teardown_lifecycle.py`:
  1. `weakref.ref(app)()` becomes `None` after `app.destroy()` + `gc.collect()` (proving `sys.excepthook` & closures do not retain `MisoraApp`).
  2. Calling `_teardown_app_resources()` / `destroy()` twice is idempotent and closes tracked/untracked child `Toplevel` dialogs non-interactively without hanging.
  3. Worker threads joined during `destroy()` post only to queues (test verifies a worker making zero Tk calls exits cleanly under bounded join with zero deadlock/RuntimeError).
  4. `XuatCleanupDialog._worker` closure holds zero strong reference to `XuatCleanupDialog` / `MisoraApp`.
- **Statistical Monolithic Discover Gate:** Using Phase 2A baseline abort probability `p`, execute monolithic `py -3.12 -B -m unittest discover -s tests` for `N >= max(5, ceil(ln(0.05) / ln(1 - p)))` consecutive runs (e.g., if `p = 0.30`, `N >= 9` runs; if `p = 1.0`, `N = 5` runs) with **ZERO** `Tcl_AsyncDelete` aborts and `0` new regressions.

---

## `STAB-W0-03` (Planned) — MTL Poll Isolation, Dialog Teardown & Daemon Executor Hygiene

**Exact Canonical IDs:** `MAP-003` (shared `_mtl_drawer_pending` 50 ms poll loop), `MAP-004` (independent dialog/worker teardown: `XuatCleanupDialog`, `MTLSettingsDialog`, `_mtl_all_executor`), `MAP-006` (`ImportFromXUATDialog` worker/button race).

### Technical Fix Designs

1. **`MAP-003` — Per-Generation / Per-Mode Pending Tracking (`misora.py:17875, 17975-17977, 18119-18139, 18435`):**
   - **Critical Constraint:** `_mtl_drawer_pending` is shared across **3 paths** (Dialogue-mode cards `L17875`, single-box All Script refresh `L18290`, and All Script Translate All batch `L18435`). NEVER reset a global counter to `0` on batch cancel (doing so would prematurely stop polling while an active Dialogue-mode request is in flight!).
   - **Fix Design:** Track single-request pending count (`_mtl_single_pending: int`) separately from per-generation batch pending (`_mtl_batch_pending: Dict[int, int]`).
     - `_cancel_mtl_all_batch()` increments generation, removes/cancels ONLY the cancelled generation's pending count, discards queued results carrying the cancelled generation token, and cancels `_mtl_drawer_poll_id` ONLY when `_mtl_single_pending == 0` AND all active batch pending counts == `0` AND the queue is empty.
     - Ensure cancelled/pre-start futures still clean up cleanly and subsequent Translate All runs work normally.

2. **`MAP-004` — Dialog Close Unification, Unguarded Worker Constructor & Process-Exit Daemon Workers (`misora.py:2329, 2810-2817, 18133-18139, 18473, 22079, 22343-22458, 22881-23107`):**
   - **`MTLSettingsDialog` (`L22881, 23014-23024, 23098-23107`):** Unify `WM_DELETE_WINDOW`, `Cancel`, and `<Escape>` through ONE idempotent close helper (`_cleanup_and_close()`) that cancels `_poll_job` (guarded by `try...except tk.TclError`), sets `_poll_job = None`, marks `_closed = True`, and destroys the dialog.
   - **`MTLSettingsDialog._on_test_connection()` (`L23059-23062`):** Wrap the entire worker body starting BEFORE `MTLEngine(cfg)` in `try...except Exception as exc:`, posting the existing tuple format `("test_result", seq, False, f"Error: {exc}")` so `_poll_worker_queue()` deterministically re-enables the Test button, displays the error, and stops polling.
   - **`XuatCleanupDialog` (`L22079, 22343-22458`):** Ensure `_on_close(interactive=False)` sets `_scan_cancel_event`, cancels `_poll_job`, joins `_scan_thread` boundedly (queue-only worker), and is idempotent.
   - **`_mtl_all_executor` Process-Exit Hang (`L18133-18139, 18473`):** Note that `L18136` ALREADY calls `shutdown(wait=False, cancel_futures=True)`, which does NOT prevent `concurrent.futures.thread._python_exit` (`atexit`) from joining in-flight non-daemon worker threads for up to `timeout_sec` (12–60 s).
     - **Fix:** Replace `ThreadPoolExecutor(max_workers=3)` in `_on_mtl_all_script_translate_all` with a lightweight daemon worker pool (`3` `threading.Thread(..., daemon=True)` workers reading a bounded `queue.Queue`, preserving `pending_sem = Semaphore(8)` and cooperative `batch_cancel`). First grep `tests/` for `_mtl_all_executor` and maintain a compatible shutdown shim if any test inspects that attribute.

3. **`MAP-006` — `ImportFromXUATDialog` Reload/Callback Race (`misora.py:18440, 19178-19186`):**
   - **Root Cause:** When concurrent XUAT reloads increment `_xuat_index_seq`, `_poll_xuat_index_queue()` discards callbacks with `cb_seq < self._xuat_index_seq`, leaving `ImportFromXUATDialog` Reload/Apply buttons permanently disabled.
   - **Fix:** When the latest reload completes (`_xuat_index_seq`), invoke ALL queued pending callbacks `(cb_seq, cb)` with `(latest_idx, latest_err)` (guarded by widget `winfo_exists()` check) so no dialog ever stalls permanently disabled on concurrent reloads or early errors.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w0_03_timer_dialog_hygiene.py`:
  1. `MAP-003`: Cancelling Translate All batch stops 50 ms poll when idle, discards late results from cancelled generation, allows retry batch to succeed, AND keeps polling alive when a concurrent Dialogue-mode MTL request is still pending.
  2. `MAP-004` (`MTLSettingsDialog`): Closing via `WM_DELETE_WINDOW`, `Cancel`, and `<Escape>` during active test connection cancels `_poll_job` cleanly with zero `TclError`; `MTLEngine(cfg)` raising inside worker posts `("test_result", seq, False, ...)`, re-enables button, and stops poll.
  3. `MAP-004` (Process Exit): **Subprocess exit test** spawning a Python child process with an in-flight sleeping MTL request (e.g., 10 s sleep), cancelling/tearing down, and asserting the subprocess exits cleanly within `< 2.0 s` (proving `atexit` hang is truly eliminated).
  4. `MAP-006`: Concurrent XUAT index reload (seq 1 superseded by seq 2) still invokes `ImportFromXUATDialog` callback and re-enables Reload/Apply buttons.
- Regression suites: `test_p3_s11_mtl_threading.py`, `test_s6_threading_decoupling.py`, `test_s8a_dialog_grab_safety.py`, `test_p3_s22_import_xuat.py`, `test_stab_w0_02_teardown_lifecycle.py`.
