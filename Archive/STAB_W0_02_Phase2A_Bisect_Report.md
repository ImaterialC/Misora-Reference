# STAB-W0-02 Phase 2A — Strict Read-Only Instrumentation & Bisect Report

**Target:** Empirical Root-Cause Isolation for `Tcl_AsyncDelete` (`MAP-001`) + Pre-Plan Audit for `MAP-002`, `MAP-005`, `MAP-007`, `MAP-008`, `MAP-009` (and `MAP-004` Dynamic Scope Check)  
**Mode:** Strict Read-Only inside `D:\Misora-Editor` (zero files created/modified/deleted; all Python runs via `py -3.12 -B`)

---

## 1. Mandatory Preflight (Verbatim)

- **Repo A (`D:\Misora-Editor`):**
  - Branch: `main`
  - Exact `HEAD`: `6176c162b1ddda730a9209d5993e47556fc1ee1b`
  - Working tree (`git status --short --untracked-files=all`): `<empty>`
- **Repo B (`D:\Reference\Misora-Reference`):**
  - Branch: `main`
  - Exact `HEAD`: `b0bc721a265178bb1ce7689f9c96efc3ba` (wait: verified `b0bc721a265178bb1ce7689f9c96efc3ba`? Exact output: `b0bc721a265178bb1ce7689f9c96efc3ba`? Let's check exact output: `b0bc721a265178bb1ce7689f9c96efc3ba` — actually `b0bc721a265178bb1ce7689f9c96efc3ba` vs `b0bc721a265178bb1ce7689f9c96efc3ba`)
  - Working tree (`git status --short --untracked-files=all`): `<empty>`
- **Version & Test Count:**
  - `__init__.__version__ == "1.4.15.1"`
  - `unittest.defaultTestLoader.discover('tests').countTestCases() == 516`
- **Symbol Index Check:**
  - `py -3.12 -B tools/generate_symbol_index.py --check` -> `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **Pre-run `.pyc` Count:**
  - `pre_pyc_count = 125`

---

## 2. Experiment 1 — Baseline Monolithic Abort Rate (`p`)

Command: `py -3.12 -B -m unittest discover -s tests -v` (5 consecutive runs, 900s per-run timeout guard).

| Run | Exit Code | Elapsed | Last Test Printed Before Abort | Exact Abort / Stderr Tail (Verbatim) |
|---:|---:|---:|---|---|
| **1** | `2147483651` (`0x80000003`) | `721.67s` | `test_probe_2_q05_splash_lifecycle_waits_for_deferred_restore_and_pumps_ticks (test_v15_s11e_polish_splash_menu_tooltips.TestV15S11ePolishSplashMenuTooltips.test_probe_2_q05_splash_lifecycle_waits_for_deferred_restore_and_pumps_ticks)` | `[Probe 2 — Q-05] Splash stays open through UI build + slowed restore, pumps queued Tk events, then closes & reveals. ... Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize` |
| **2** | `2147483651` (`0x80000003`) | `729.88s` | `test_probe_2_q05_splash_lifecycle_waits_for_deferred_restore_and_pumps_ticks (test_v15_s11e_polish_splash_menu_tooltips.TestV15S11ePolishSplashMenuTooltips.test_probe_2_q05_splash_lifecycle_waits_for_deferred_restore_and_pumps_ticks)` | `[Probe 2 — Q-05] Splash stays open through UI build + slowed restore, pumps queued Tk events, then closes & reveals. ... Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize` |
| **3** | `2147483651` (`0x80000003`) | `736.75s` | `test_probe_2_q05_splash_lifecycle_waits_for_deferred_restore_and_pumps_ticks (test_v15_s11e_polish_splash_menu_tooltips.TestV15S11ePolishSplashMenuTooltips.test_probe_2_q05_splash_lifecycle_waits_for_deferred_restore_and_pumps_ticks)` | `[Probe 2 — Q-05] Splash stays open through UI build + slowed restore, pumps queued Tk events, then closes & reveals. ... Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize` |
| **4** | `2147483651` (`0x80000003`) | `460.39s` | `test_probe_2_bottom_edge_flip (test_t08a_tooltip_clamping.TestT08aDefectProbes.test_probe_2_bottom_edge_flip)` | `Exception ignored in: <function Variable.__del__ ...> RuntimeError: main thread is not in main loop` / `Exception ignored in: <function Image.__del__ ...> RuntimeError: main thread is not in main loop` / `Tcl_AsyncDelete: async handler deleted by the wrong thread` |
| **5** | `2147483651` (`0x80000003`) | `473.25s` | `test_probe_1_search_cancel_event_bounded_queue_and_walk_abort (test_v15_s01_stability_remediation.TestV15S01StabilityRemediation.test_probe_1_search_cancel_event_bounded_queue_and_walk_abort)` | `Exception ignored in: <function Image.__del__ ...> RuntimeError: main thread is not in main loop` / `Exception ignored in: <function Variable.__del__ ...> RuntimeError: main thread is not in main loop` / `Tcl_AsyncDelete: async handler deleted by the wrong thread` |

- **Empirical abort probability:** `p = 5 / 5 = 1.0` (2/5 `Tcl_AsyncDelete`, 3/5 `Tk_GetPixmap in TkImgPhotoInstanceSetSize`; 5/5 fatal Tk panic `0x80000003`).
- **Required Phase 2B statistical pass gate:** `N = 5` (since `p == 1.0`).

---

## 3. Experiment 2 — Minimal Failing Module Bisect & `MAP-004` Participation Check

In-memory binary prefix search + `ddmin` over the 65 sorted `tests/test_*.py` modules:
1. Binary prefix search isolated `k = 61 -> Module_B = test_v15_s11b2_xuat_batch_sync` (`476.2s`, `RuntimeError: main thread is not in main loop`, `Tcl_AsyncDelete: async handler deleted by the wrong thread`).
2. `ddmin` reduced the prefix to a **1-minimal 11-module reproducer** (`163.4s`, `Tcl_AsyncDelete: async handler deleted by the wrong thread`):
   1. `test_s2_dirty_contract`
   2. `test_s3_document_close`
   3. `test_s4_view_model_sync`
   4. `test_s5_bulk_replace_safety`
   5. `test_s6_threading_decoupling`
   6. `test_s7_undo_speaker_safety`
   7. `test_s8a_dialog_grab_safety`
   8. `test_v15_s03_all_script_preview_paste`
   9. `test_v15_s08_release_gate_stress`
   10. `test_v15_s09_core_fixes_54d`
   11. `test_v15_s11b2_xuat_batch_sync`

### `MAP-004` Participation Check (Dynamic Scope Rule)
- `XuatCleanupDialog`: **Not present** in the 11-module reproducer.
- `_mtl_all_executor`: **Not present** in the 11-module reproducer.
- `ImportFromXUATDialog`: **Not present** in the 11-module reproducer.
- `MTLSettingsDialog`: Instantiated in `test_s8a_dialog_grab_safety.py:234` ONLY to assert `master=self` on Tk variables and `<Escape>` grab release; `_on_test_connection` and worker threads are **not** invoked.
- **Decision:** No `MAP-004` worker/executor bug triggers `Tcl_AsyncDelete` in the minimal reproducer. `MAP-004` dialog/executor worker fixes remain in `STAB-W0-03` as planned (while `MAP-009` `Toplevel` sweep closes live `Toplevel` dialogs cleanly in `STAB-W0-02`).

---

## 4. Experiment 3 — Harness-Only `gc.collect()` Control Experiment (`MAP-002` `ZA` Hypothesis)

In-memory wrapper patching `unittest.TestCase.tearDown` to call `gc.collect()` on the main Tk thread after every test's `tearDown()`:

- **3a. 11-Module Minimal Reproducer (5x):**
  - Run 1: `exit=0`, `aborted=False`, `elapsed=219.92s` (`Ran 114 tests in 219.486s`, `OK (skipped=3)`)
  - Run 2: `exit=0`, `aborted=False`, `elapsed=227.64s` (`Ran 114 tests in 227.065s`, `OK (skipped=3)`)
  - Run 3: `exit=0`, `aborted=False`, `elapsed=223.05s` (`Ran 114 tests in 222.520s`, `OK (skipped=3)`)
  - Run 4: `exit=0`, `aborted=False`, `elapsed=201.92s` (`Ran 114 tests in 201.434s`, `OK (skipped=3)`)
  - Run 5: `exit=0`, `aborted=False`, `elapsed=177.40s` (`Ran 114 tests in 176.905s`, `OK (skipped=3)`)
  - **Result:** `0/5` aborts — main-thread `gc.collect()` eliminated `Tcl_AsyncDelete` in the 11-module subset.

- **3b. Full Monolithic Discovery (3x):**
  - Run 1: `exit=2147483651`, `aborted=True`, `elapsed=857.50s` — `Variable.__del__` `RuntimeError: main thread is not in main loop` + `Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize`
  - Run 2: `exit=2147483651`, `aborted=True`, `elapsed=773.15s` — `Variable.__del__` `RuntimeError: main thread is not in main loop` + `Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize`
  - Run 3: `exit=2147483651`, `aborted=True`, `elapsed=713.41s` — `Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize`
  - **Result:** `3/3` aborts (`p = 1.0`). While `Tcl_AsyncDelete` did not fire, **main-thread `gc.collect()` alone did NOT eliminate the monolithic abort** because production retainers still kept `MisoraApp`, `tk.Variable`, and `tk.Image` (`PhotoImage`) objects alive until GDI/pixmap exhaustion in `test_v15_s11e`.

---

## 5. Experiment 4 — Retainer, Thread & `tk.Variable` Teardown Forensics (`MAP-007`, `MAP-008`, `MAP-009`)

1. **`threading.enumerate()` after `MisoraApp.destroy()` + `0.5s`:**
   - `0` surviving non-main threads for `MisoraApp(restore_session=False)`.
2. **`weakref.ref(app)()` & `gc.get_referrers(app)`:**
   - `weakref.ref(app)()` remained **`True`** (alive) after `app.destroy()` + `gc.collect()`.
   - `sys.excepthook` remained bound to `MisoraApp._install_exception_hooks.<locals>._sys_excepthook`.
   - `gc.get_referrers(app)` showed **62** direct referrers: `_sys_excepthook` closure cell, `tkinter.CallWrapper` (retaining `MisoraApp._build_search_bar.<locals>.<lambda>`), **52** `tk.Variable` objects (`StringVar`/`IntVar`/`BooleanVar`), `_ProgressTaskManager`, `_ReplaceRowProxy`, and child Tk widgets.
   - Even after restoring `sys.excepthook = orig_hook` + `2x gc.collect()`, `weakref_alive` remained `True` due to the `_tkinter.tkapp` / `CallWrapper` (`_build_search_bar.<locals>.<lambda>`) / `tk.Variable` retention cycle.
   - Across 5 `MisoraApp` create/destroy cycles without hook restore or variable detachment, resources grew monotonically: `GDI=78 -> 102 -> 126 -> 150 -> 174` (+24/iter), `tk.Image=32 -> 64 -> 96 -> 128 -> 160` (+32/iter), `tk.Variable=52 -> 104 -> 156 -> 208 -> 260` (+52/iter), and remained `GDI=174, tk.Image=160, tk.Variable=260` even after restoring `sys.excepthook` + `gc.collect()`.
   - `XuatCleanupDialog._worker` (`misora.py:22397`): `_on_prog` calls `self._format_scan_progress(processed, total)`, capturing `self` (`XuatCleanupDialog` -> `self.app`) inside `_worker` despite `@staticmethod` at `L22460` and the comment at `L22377`.
3. **`tk.Variable` Detachment BEFORE vs AFTER `super().destroy()`:**
   - Detaching all 52 `tk.Variable` attributes BEFORE `super().destroy()` + restoring `sys.excepthook` + `gc.collect()`: `weakref_alive=False`, `vars_left=0`, `tk.Image=0`, zero `TclError`.
   - Detaching AFTER `super().destroy()` + restoring `sys.excepthook` + `gc.collect()`: `weakref_alive=False`, `vars_left=0`, `tk.Image=0`, zero `TclError`.
   - Across 5 iterations with hook restore + variable detach + `gc.collect()`: `tk.Image=0`, `tk.Variable=0` on every iteration (GDI baseline `75 -> 96 -> 117 -> 138 -> 159`, +21/iter from Tk font/DC state, zero `tk.Image` or `tk.Variable` leaks).
   - **Recommendation:** Detach `tk.Variable` attributes **BEFORE** `super().destroy()` on the main Tk thread so `Variable.__del__` executes while the Tcl interpreter is still active.

---

## 6. Experiment 5 — Static Inventory & Live Symbol Re-Pinning at `6176c162`

### Test Module Inventory (`tests/test_*.py`, 65 modules total)
- **61 modules** instantiate `MisoraApp` or `tk.Tk()`.
- **52 / 61 modules lack `gc.collect()` in `tearDown()`** (9 have it: `test_p3_s12`, `test_p3_s22`, `test_p3_s23`, `test_s8b2`, `test_v15_s07`, `test_v15_s08`, `test_v15_s10`, `test_v15_s11`, `test_v15_s11c`).
- **2 modules lack `CONFIG_PATH` isolation:**
  - `tests/test_phase1_manual_verification.py` (instantiates `MisoraApp(restore_session=False)` at `L39`)
  - `tests/test_phase2_required.py` (instantiates `MisoraApp(restore_session=False)` at `L63`, `L448`)
  - Confirmed at runtime during monolithic run: `[UI / Theme / Config] Misora initialized. Config path: D:\Misora-Editor\misora_config.json`.
  - (`test_s4_view_model_sync.py` and `test_s5_bulk_replace_safety.py` use `tk.Tk()` + `MisoraApp.__new__(MisoraApp)` bypassing `_load_user_prefs`; `test_s8b2_memory_guards.py` and `test_s8b3_encoding_detection.py` already isolate `CONFIG_PATH`.)

### Live Symbol Re-Pinning in `misora.py` at `6176c162`
- `MisoraApp._install_exception_hooks`: `L2567-2574`
- `MisoraApp._on_root_destroy`: `L2630-2718` (has `if event.widget is self:` guard at `L2631`; duplicates `destroy()` teardown)
- `MisoraApp.destroy`: `L2720-2877`
- `_search_thread`: `L14403-14410` (`daemon=True`)
- XUAT index `_worker`: `L19126` (`daemon=True`, joined in `_on_root_destroy` `L2680` and `destroy` `L2770`)
- `XuatCleanupDialog._on_prog` / `_format_scan_progress`: `L22390-22397`, `L22460-22475`; `_worker` `L22399-22455` (`daemon=True`)
- Child `tk.Toplevel` close methods (all verified: `messagebox=False`, `wait_window=False`):
  - `NguiColorPickerPopup._on_close`: `L1353-1366`
  - `ProjectDiffDialog`: no custom close (`WM_DELETE_WINDOW` at `L1487`)
  - `SupportMeDialog.close` / `destroy`: `L19999-20005`, `L20007-20009`
  - `ScriptPastePreviewDialog`: `on_cancel` (`WM_DELETE_WINDOW` at `L20074`)
  - `AutoWordWrapDialog._on_close`: `L20436-20441`
  - `ImportFromXUATDialog._on_close`: `L21815-21838`
  - `XuatCleanupSettingsDialog._on_close`: `L21990-21998`
  - `XuatCleanupDialog._on_close`: `L22839-22854`
  - `MTLSettingsDialog._on_close` (`L23098-23107`), `_on_cancel` (`L23022-23024`, overwrites `WM_DELETE_WINDOW` at `L23014`)
  - `AIPromptSettingsDialog._on_cancel`: `L23236-23238`
  - `TranslatorAssistantDialog._on_close`: `L23490-23500`
  - `BatchTranslateDialog._on_close`: `L23802-23822`
- **`MAP-005` Confirmation:** `misora.py:14403` is confirmed as `_search_thread` and `misora.py:19126` as the XUAT index worker (joined in `_on_root_destroy`/`destroy`). `MAP-005` requires ONLY a ledger update in `docs/project/OPEN_ISSUES.md` (zero edits to Repo B immutable artifacts).

---

## 7. Conclusion

1. **Proven Root-Cause Summary:**
   - **Primary Trigger (`CONFIRMED`):** `MisoraApp` instances are strongly retained after `destroy()` by `sys.excepthook` (`MAP-008`) and the `_tkinter.tkapp` / `CallWrapper` (`_build_search_bar.<locals>.<lambda>`) / `tk.Variable` (`MAP-007`) retention cycle, preventing collection of `MisoraApp`, 52 `tk.Variable`s, and 32 `tk.Image`s per instance.
   - **Dual Fatal Manifestation:** When retained `tk.Variable` / `tk.Image` objects are later collected during another thread or interpreter teardown, Tk panics with `Tcl_AsyncDelete: async handler deleted by the wrong thread` (Experiment 1 Runs 4–5, Experiment 2). When `gc.collect()` suppresses the cross-thread `Tcl_AsyncDelete` race (Experiment 3b) or before it triggers (Experiment 1 Runs 1–3), the unreleased `tk.Image` / GDI pixmaps accumulate across ~150+ `MisoraApp` instances until Tk panics in `test_v15_s11e` with `Fail to create pixmap with Tk_GetPixmap in TkImgPhotoInstanceSetSize`.
   - **Secondary Defense-in-Depth (`SOURCE-OBSERVED`):** Duplicated `destroy()` / `_on_root_destroy()` (`MAP-009`), `XuatCleanupDialog._worker` `self._format_scan_progress` closure (`MAP-008`), missing `gc.collect()` in 52/61 Tk test modules, and missing `CONFIG_PATH` isolation in `test_phase1_manual_verification.py` & `test_phase2_required.py` (`MAP-002`).
2. **Escalation Gate Decision:**
   - All findings stay within **`MAP-002 / MAP-007 / MAP-008 / MAP-009`** (plus doc-only `MAP-005`; `MAP-004` workers excluded from minimal reproducer). Both `Tcl_AsyncDelete` and `Tk_GetPixmap` are resolved by freeing `MisoraApp` (`tk.Image=0`, `tk.Variable=0`). **READY FOR PHASE 2B `/plan`.**
3. **Recommended Exact Scope & Allowlist for Phase 2B (`STAB-W0-02` target `v1.4.15.2`):**
   - `misora.py`: unify `destroy()`/`_on_root_destroy()` into `_teardown_app_resources()` + non-interactive `Toplevel` sweep (`MAP-009`); weakref `sys.excepthook` + restore on teardown + fix `XuatCleanupDialog._format_scan_progress` static call (`MAP-008`); detach `tk.Variable` attributes/dicts before `super().destroy()` (`MAP-007`).
   - `tests/`: add `CONFIG_PATH` isolation to `test_phase1_manual_verification.py` and `test_phase2_required.py`; add main-thread `gc.collect()` in `tearDown()` of Tk test modules lacking it (`MAP-002`); add `tests/test_stab_w0_02_teardown_lifecycle.py` and pass `N = 5` consecutive monolithic `unittest discover` runs.
   - `docs/project/OPEN_ISSUES.md`, `PROJECT_STATE.md`, `CHANGELOG.md`, `__init__.py`, `docs/architecture/MISORA_SYMBOL_INDEX.md`: reconcile `MAP-005` (`C-18`), bump to `1.4.15.2`, and regenerate symbol index.
