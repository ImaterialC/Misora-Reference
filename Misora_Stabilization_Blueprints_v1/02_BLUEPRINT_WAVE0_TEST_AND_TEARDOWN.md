# WAVE 0 BLUEPRINT — TEST HYGIENE, TKINTER TEARDOWN & WORKER LIFECYCLE (`1.4.15.1` – `1.4.15.3`)

**Wave Objective:** Establish a deterministic, zero-abort, zero-hygiene-failure test baseline before modifying any core AST, bundle, XUAT, or UI logic in Waves 1–2.  
**Canonical Entries Covered:** `MAP-001`, `MAP-002`, `MAP-003`, `MAP-004`, `MAP-005`, `MAP-006`, `MAP-007`, `MAP-008`, `MAP-009` (all 9 Wave 0 entries) + 3 pre-existing non-fixture hygiene fails + 4-part version activation.

---

## Session 1 — `STAB-W0-01` (Target `v1.4.15.1`) — Test Hygiene & 4-Part Versioning Activation

- **Status:** Detailed implementation plan already exists in Repo B: `STAB_W0_01_Implementation_Plan.md` (Rev 2 @ `3a2e6d568340a8617e2c81636096bf9ab13e5b5d`, blob `b80fc1578ddb5b603c74a9a7c697427e2de725c9`).
- **Scope:** Strictly 13 allowlisted files in Commit 1 (`__init__.py`, `misora_config.default.json` [CREATE ONLY], 6 test files, 5 governance/doc files) + Step 2 N-4 post-commit `docs/architecture/MISORA_SYMBOL_INDEX.md` follow-up (zero `tools/**` edits, zero version bump).
- **4 Mandatory Overrides Folded into Execution Charter:**
  1. Single `## E. Automated test hygiene debt — STAB-W0-01 reconciled` heading in `docs/project/OPEN_ISSUES.md` (zero duplicate Section E).
  2. Convert `DOCS-02` in `PROJECT_STATE.md` from `(current)` active authority to historical note; provenance tag `63035967`; zero `file:///D:/...` links.
  3. Move `self.assertIsNotNone(about_dlg)` and ALL post-`on_about()` assertions inside `try...finally` in `tests/test_v15_s01_stability_remediation.py`.
  4. Rollback of `misora_config.default.json` requires BOTH verified session-ownership flag AND exact SHA-256 (`17D4C74FE5147721039DD5CBF304B7DC741BA3EBDA510E7720247A63B18B48E6`) match.
- **Expected Suite State After Session 1:** `516 = 476 PASS + 35 SKIP + 3 FAIL + 2 ERROR` (split-run; remaining 3 FAIL + 2 ERROR + 35 SKIP are strictly missing proprietary fixture `storydata_1001005.unity3d`). Monolithic `unittest discover` abort (`MAP-001`) remains honestly reported as deferred to Session 2.

---

## Session 2 — `STAB-W0-02` (Target `v1.4.15.2`) — `Tcl_AsyncDelete` Root-Cause Bisect & Teardown Hardening

**Canonical IDs:** `MAP-001` (Diagnostic Watch Umbrella), `MAP-004` (independent dialog/worker teardown), `MAP-007` (Tk `Variable` retention & test `tearDown` GC), `MAP-008` (global `sys.excepthook` closure retention), `MAP-009` (unjoined daemon workers retaining `self`).

### Strict Two-Phase Execution Mandate (NO BLIND PATCHING)

#### Phase 2A — Read-Only Instrumentation & Bisect (Mandatory Before Any Code Edit)
1. Reproduce the monolithic `py -3.12 -B -m unittest discover -s tests` abort (`Tcl_AsyncDelete: async handler deleted by the wrong thread` or `Variable.__del__` error) and capture verbatim stderr, exit code, and failing test boundary.
2. Run a read-only bisect harness (in-memory `-c` script, zero files written inside `D:\Misora-Editor`) to isolate:
   - The minimal test module pair `(Module_A, Module_B)` that triggers `Tcl_AsyncDelete`.
   - Active non-main threads (`threading.enumerate()`) alive after `app.destroy()`.
   - Strong reference retainers (`gc.get_referrers(app)`) keeping `MisoraApp` or `tk.Variable` instances alive after `app.destroy()` (testing specifically `sys.excepthook`, daemon worker closures, and dialog references).
3. **Escalation Check:** If bisect reveals a root cause completely outside `MAP-004`/`007`/`008`/`009`, STOP and escalate findings to external reviewers before writing Phase 2B patches.

#### Phase 2B — Targeted Fixes (Scoped Strictly to Proven Causes + Verified Teardown Leaks)
1. **`MAP-008` (`misora.py:2567-2574`, `_install_exception_hooks`):**
   - Store the previous `sys.excepthook` (and `threading.excepthook` if hooked) on `self._prev_excepthook`.
   - Hold `self` via `weakref.ref(self)` inside the hook closure (never a strong closure reference to `MisoraApp`).
   - Restore `sys.excepthook` cleanly inside `MisoraApp.destroy()` if the current hook is still this instance's installed hook.
2. **`MAP-004` (`misora.py:2802-2811, 22079, 22390-22397, 22839`, `XuatCleanupDialog` teardown):**
   - In `MisoraApp.destroy()`, when closing tracked child dialogs, invoke `dlg._on_close()` (if callable) instead of calling `dlg.destroy()` directly so `_scan_cancel_event.set()`, `_poll_job` cancellation, and worker shutdown run deterministically.
   - Ensure `XuatCleanupDialog._on_close()` is idempotent (safe if invoked twice).
3. **`MAP-009` (`misora.py:2767-2773, 14403, 18497/18500, 23635, 23884-23905`, unjoined daemon workers):**
   - Audit every background daemon thread spawned by `MisoraApp` / dialogs (`search`, `MTL`, `compare`, `batch translate`, `xuat_index`).
   - Signal their cancel/stop events during `destroy()`, pass data snapshots instead of strong `self` references where feasible (or guard callbacks with weakref + `_is_destroying` flag), and perform a bounded `thread.join(timeout=...)` so background threads do not outlive `destroy()` and trigger `Variable.__del__` on a non-main thread during GC.
4. **`MAP-007` (`misora.py:2720-2877` `destroy()` & Tk test `tearDown` hygiene):**
   - In `MisoraApp.destroy()`, explicitly cancel remaining `after` jobs and detach/clear `tk.Variable` attributes owned by `self` (on the main Tk thread BEFORE `super().destroy()`), eliminating cross-thread finalization hazards.
   - Where test modules create Tk roots without forcing main-thread GC (verified in Phase 2A bisect), add deterministic `app.destroy()` + `gc.collect()` in `tearDown()` on the main thread.

### Likely File Allowlist
- `misora.py` (strictly `destroy()`, `_install_exception_hooks()`, `XuatCleanupDialog._on_close()`, and proven worker teardown sites)
- Affected Tk test modules (only those proven by Phase 2A bisect) + 1 new dedicated regression test file `tests/test_stab_w0_02_teardown_lifecycle.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.2`, `AGENTS.md`, `PROJECT_STATE.md`, `OPEN_ISSUES.md`, `CHANGELOG.md`) + N-4 follow-up `MISORA_SYMBOL_INDEX.md`.

### Required TDD & Acceptance Criteria
- New unit tests proving:
  1. `sys.excepthook` does not retain a strong reference to a destroyed `MisoraApp` (`weakref.ref(app)()` becomes `None` after `destroy()` + `gc.collect()`).
  2. `MisoraApp.destroy()` triggers `XuatCleanupDialog._on_close()` and sets `_scan_cancel_event`.
  3. Destroyed `MisoraApp` leaves zero orphan Tk `Variable` objects finalized on worker threads.
  4. Bounded shutdown leaves zero leaking app-owned worker threads referencing `self`.
- **Primary Gate:** Monolithic `py -3.12 -B -m unittest discover -s tests` runs to completion **3 consecutive times** with ZERO `Tcl_AsyncDelete` abort and ZERO new test regressions.

---

## Session 3 — `STAB-W0-03` (Target `v1.4.15.3`) — Timer & Dialog Worker Teardown Hygiene

**Canonical IDs:** `MAP-002`, `MAP-003`, `MAP-005`, `MAP-006`.

### Technical Fix Designs

1. **`MAP-002` — Permanent 50 ms Poll Loop After Cancelling Translate All (`misora.py:18435, 17895, 17976-17977, 18136`):**
   - **Root Cause:** `_cancel_mtl_all_batch()` cancels futures without resetting `_mtl_drawer_pending` (and/or cancelling the active `_mtl_drawer_poll_job`), leaving `_poll_mtl_drawer_queue()` rescheduling itself at 20 Hz until app exit.
   - **Fix:** Inside `_cancel_mtl_all_batch()`, reset `_mtl_drawer_pending = False` (or clear pending set/counter), drain/discard stale queue items for the cancelled generation, cancel any scheduled `after` poll job cleanly, and ensure `_poll_mtl_drawer_queue()` stops rescheduling when idle/cancelled.
   - **Invariant:** Cancelling Translate All mid-flight MUST NOT break subsequent Translate All invocations (generation token increments cleanly).

2. **`MAP-003` — `MTLSettingsDialog` Overwrites `WM_DELETE_WINDOW` Leaking `_poll_job` (`misora.py:22881, 23014, 23022-23024, 23098-23107`):**
   - **Root Cause:** Second `protocol("WM_DELETE_WINDOW", self._on_cancel)` overwrites `self._on_close`, and `_on_cancel()` fails to cancel `self._poll_job` when the dialog closes during a connection test.
   - **Fix:** Unify close/cancel teardown into a single idempotent cleanup helper (`_cleanup_poll_and_close()`) called by both `_on_close()` and `_on_cancel()`, cancelling `self._poll_job` (with `after_cancel` guarded by `try...except tk.TclError`), setting `self._poll_job = None`, and setting cancel/closed flag so background callbacks do not touch destroyed widgets.

3. **`MAP-005` — Non-Daemon `ThreadPoolExecutor` Holding Process Exit (`misora.py:18133-18139, 18473`; `core/mtl_engine.py:82`):**
   - **Root Cause:** Standard `concurrent.futures.ThreadPoolExecutor` uses non-daemon threads (`atexit` joins them at interpreter exit); an in-flight HTTP request with `timeout_sec=12.0` can hang process exit for up to 12 seconds.
   - **Fix:** During `MisoraApp.destroy()` / MTL shutdown:
     - Set a cooperative cancellation flag checked before/after requests;
     - Call `executor.shutdown(wait=False, cancel_futures=True)`;
     - Evaluate whether replacing/wrapping the MTL worker pool with daemon-safe worker management or shorter cooperative polling/socket-abort is cleanest without breaking `test_p3_s11_mtl_threading.py` or `test_s6_threading_decoupling.py`.
   - **Invariant:** Do NOT break active MTL translation cancellation UX or existing threading tests (`test_p3_s11`, `test_s6`).

4. **`MAP-006` — `MTLSettingsDialog` Test Connection Worker Unguarded Constructor (`misora.py:23059-23062`):**
   - **Root Cause:** `MTLEngine(cfg)` runs before/outside `try...except` inside the worker thread; if construction raises (e.g., invalid config/endpoint), the thread dies silently, leaving the Test button permanently disabled and the 50 ms poll loop spinning forever.
   - **Fix:** Wrap the entire worker body (starting from `MTLEngine(cfg)` construction through test execution) in `try...except Exception as exc:` and always post a terminal result tuple `("error", str(exc))` to the result queue in `except` (or guarantee terminal sentinel via `finally`), so the poller always re-enables the button, displays the error, and stops polling.

### Likely File Allowlist
- `misora.py` (strictly the 4 targeted MTL/dialog sites)
- `core/mtl_engine.py` (only if cooperative cancel hook is needed for `MAP-005`; otherwise untouched)
- New regression test file `tests/test_stab_w0_03_timer_dialog_hygiene.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.3`, `AGENTS.md`, `PROJECT_STATE.md`, `OPEN_ISSUES.md`, `CHANGELOG.md`) + N-4 follow-up `MISORA_SYMBOL_INDEX.md`.

### Required TDD & Acceptance Criteria
- Failing-first tests covering:
  1. `_cancel_mtl_all_batch()` stops `_poll_mtl_drawer_queue` rescheduling (zero pending poll job after cancel) and allows a fresh batch to succeed afterward.
  2. Closing `MTLSettingsDialog` via Cancel OR `WM_DELETE_WINDOW` during active test connection cancels `_poll_job` and causes zero `TclError`.
  3. `MTLEngine(cfg)` raising `ValueError`/`RuntimeError` in test-connection worker posts error result, stops poll loop, and re-enables Test button.
  4. Executor shutdown path calls `shutdown(wait=False, cancel_futures=True)` and does not block app teardown when a mocked request sleeps.
- Regression suites: `test_p3_s11_mtl_threading.py`, `test_s6_threading_decoupling.py`, `test_s8a_dialog_grab_safety.py`, `test_stab_w0_02_teardown_lifecycle.py`, plus full suite verification.
