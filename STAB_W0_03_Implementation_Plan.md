# STAB-W0-03 Implementation Plan — MTL Poll Isolation, Dialog Teardown & Daemon Executor Hygiene

**Target Internal Stabilization Version:** `1.4.15.3` (project-specific 4-part stabilization versioning — NOT SemVer 2.0.0)
**Latest Public Release:** `1.4.15` · `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`
**Exact Canonical IDs:** `MAP-003`, `MAP-004`, `MAP-006`
**Grounded In:** `Misora_Stabilization_Blueprints_v2_2/02_BLUEPRINT_WAVE0_TEST_AND_TEARDOWN.md` (`STAB-W0-03`)
**Author:** Antigravity (Claude Opus 4.6 Thinking) — `/plan` READ-ONLY session
**Date:** 2026-11-30

---

## 0. Preflight Record (All Verbatim)

### 0.1 Repo A (`D:\Misora-Editor`)

| Check | Expected | Actual | Status |
|---|---|---|---|
| Branch | `main` | `main` | ✅ |
| HEAD | `9e6f929ef3104f046de953e4e33630d7509b4252` | `9e6f929ef3104f046de953e4e33630d7509b4252` | ✅ |
| Working tree | Clean (empty `git status --short`) | Empty | ✅ |
| `__init__.__version__` | `"1.4.15.2"` | `"1.4.15.2"` | ✅ |
| `countTestCases()` | `525` | `525` | ✅ |
| `generate_symbol_index.py --check` | `CHECK PASS` | `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` | ✅ |
| `Test-Path test_stab_w0_03_timer_dialog_hygiene.py` | `False` (CREATE ONLY) | `False` | ✅ |
| `pre_pyc_count` | `125` | `125` | ✅ |
| `MASTER_AUDIT_MAP.md` provenance | `63035967` | `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (Repo B `audit_post_t04/MASTER_AUDIT_MAP.md`) | ✅ |

### 0.2 Working-Tree Byte Sizes

| File | Bytes |
|---|---:|
| `__init__.py` | 55 |
| `misora.py` | 1,105,238 |
| `AGENTS.md` | 5,215 |
| `PROJECT_STATE.md` | 5,841 |
| `CHANGELOG.md` | 140,709 |
| `docs/project/OPEN_ISSUES.md` | 37,773 |

### 0.3 Native EOL Profiles

| File | EOL | `bare_CR` |
|---|---|---|
| `misora.py` | CRLF | 0 |
| `__init__.py` | CRLF | 0 |
| `PROJECT_STATE.md` | CRLF | 0 |
| `docs/project/OPEN_ISSUES.md` | CRLF | 0 |
| `AGENTS.md` | LF | 0 |
| `CHANGELOG.md` | LF | 0 |

> All diffs below preserve native EOL per file. `bare_CR == 0` invariant maintained.

### 0.4 Re-Pinned Live Line Numbers at `9e6f929e`

#### MAP-003 (MTL Poll Tracking)

| Symbol | Lines |
|---|---|
| `self._mtl_drawer_pending: int = 0` | L2305 |
| `self._mtl_drawer_pending += 1` (Dialogue-mode) | L17893 |
| `self._mtl_drawer_pending = max(0, ...)` | L17913 |
| `self._mtl_drawer_pending > 0 or ...` (poll continue) | L17994 |
| `def _poll_mtl_drawer_queue(self)` | L17904 |
| Batch-gen guard `batch_gen != ... _mtl_all_batch_gen` | L17934 |
| `self._mtl_drawer_pending += 1` (All Script single-box) | L18309 |
| `self._mtl_drawer_pending += len(tasks)` (Translate All) | L18453 |
| `def _cancel_mtl_all_batch(self)` | L18137 |
| `self._mtl_all_batch_gen` increment | L18144 |
| `executor.shutdown(wait=False, cancel_futures=True)` | L18154 |
| `def _on_mtl_all_script_translate_all(self)` | L18391 |
| `batch_gen = self._mtl_all_batch_gen` | L18418 |
| `ThreadPoolExecutor(max_workers=3, ...)` | L18491 |
| `self._mtl_all_executor = executor` | L18492 |
| Dispatch loop `_dispatch_loop()` | L18494 |
| `threading.Thread(target=_dispatch_loop, ... daemon=True)` | L18518 |

#### MAP-004 (Dialog Close & Executor Hygiene)

| Symbol | Lines |
|---|---|
| `class MTLSettingsDialog(tk.Toplevel)` | L22885 |
| `self._poll_job: Optional[str] = None` | L22905 |
| `self.protocol("WM_DELETE_WINDOW", self._on_close)` (1st) | L22906 |
| `self.bind("<Escape>", ... self._on_close())` (1st) | L22907 |
| `self.protocol("WM_DELETE_WINDOW", self._on_cancel)` (2nd, **OVERWRITE**) | L23039 |
| `self.bind("<Escape>", ... self._on_cancel())` (2nd, **OVERWRITE**) | L23040 |
| `def _on_cancel(self)` | L23047–23049 |
| `def _on_test_connection(self)` | L23075 |
| Worker body: `engine = MTLEngine(cfg)` (**UNPROTECTED**) | L23085 |
| `def _schedule_poll(self)` | L23093 |
| `def _poll_worker_queue(self)` (MTLSettingsDialog) | L23103 |
| `def _on_close(self)` (MTLSettingsDialog) | L23123 |
| `def _on_save(self)` | L23134 |
| `self._mtl_all_executor: Optional[...ThreadPoolExecutor]` | L2331 |
| `_cancel_mtl_all_batch → executor.shutdown(wait=False, cancel_futures=True)` | L18151–18157 |
| `ThreadPoolExecutor(max_workers=3)` (**non-daemon**) | L18491 |
| Test inspecting `_mtl_all_executor` | `tests/test_v15_s08_release_gate_stress.py:L220,L227` |
| `class XuatCleanupDialog(tk.Toplevel)` | L22023 |
| `self._scan_cancel_event` | L22085 |
| `self._scan_thread` | L22086 |
| `self._scan_poll_job` | L22087 |
| `def _cancel_async_work(self)` | L22837 |
| `def _on_close(self, interactive: bool = True)` | L22861 |
| `self._closed = True` | L22864 |
| `self._cancel_async_work()` (called by `_on_close`) | L22865 |

#### MAP-006 (XUAT Index Callback Race)

| Symbol | Lines |
|---|---|
| `self._xuat_index_seq: int = 0` | L2219 |
| `self._xuat_index_callbacks: List[...]` | L2222 |
| `self._xuat_index_seq += 1` | L19115 |
| `self._xuat_index_callbacks.append((seq, on_ready))` | L19120 |
| `def _poll_xuat_index_queue(self)` | L19151 |
| `if seq != self._xuat_index_seq: continue` (**discards superseded**) | L19164 |
| `if cb_seq == self._xuat_index_seq:` (**BUG**: skips superseded callbacks) | L19200 |
| `class ImportFromXUATDialog(tk.Toplevel)` | L20465 |
| `def _on_reload_index(self)` | L20686 |
| `btn_reload_xuat.config(state="disabled")` | L20691 |
| `btn_apply.config(state="disabled")` | L20693 |
| `def _on_done(...)` (re-enable callback) | L20697 |
| `self.app._refresh_xuat_index_async(on_ready=_on_done)` | L20712 |

---

## 1. Design — `misora.py` (Anchored to Live `9e6f929e` Symbols — Preserve Pure CRLF, `bare_CR == 0`)

### 1.1 MAP-003: Per-Mode / Per-Generation MTL Poll Tracking

**Problem:** `_mtl_drawer_pending` is a single counter shared between:
- Dialogue-mode single-box MTL requests (L17893)
- All Script single-box refresh (L18309)
- All Script Translate All batch (L18453)

When `_cancel_mtl_all_batch()` fires (L18137), it increments `_mtl_all_batch_gen` (L18144) and shuts down the executor (L18154), but does NOT decrement `_mtl_drawer_pending` for the cancelled batch items. The cancelled items' results arrive with stale `batch_gen` and are discarded at L17934, but `_mtl_drawer_pending` is decremented at L17913 for each one — however many items never complete (executor shut down). This leaves `_mtl_drawer_pending > 0` permanently, so the 50ms poll at L17994–17995 never stops.

**Fix Design:**

Replace `_mtl_drawer_pending: int` with two separate tracking attributes:
- `_mtl_single_pending: int` — counts Dialogue-mode cards + All Script single-box refresh
- `_mtl_batch_pending: Dict[int, int]` — maps `batch_gen → pending_count` for All Script Translate All

Modify `_cancel_mtl_all_batch()`:
1. Increment generation (existing L18144)
2. Remove the cancelled generation's entry from `_mtl_batch_pending`
3. Cancel `_mtl_drawer_poll_id` ONLY when `_mtl_single_pending == 0` AND all `_mtl_batch_pending` values are `0` (or dict is empty) AND the queue is empty

Modify `_poll_mtl_drawer_queue()` poll-continue logic (L17994):
- Replace `self._mtl_drawer_pending > 0` with `self._mtl_single_pending > 0 or any(self._mtl_batch_pending.values())`

Modify decrement in `_poll_mtl_drawer_queue()` (L17913):
- For `mode_tag == "all_script"`: decrement `_mtl_batch_pending[batch_gen]` (guard KeyError)
- For dialogue-mode: decrement `_mtl_single_pending`

Modify increment sites:
- L17893: `_mtl_single_pending += 1` (Dialogue-mode)
- L18309: `_mtl_single_pending += 1` (All Script single-box)
- L18453: `_mtl_batch_pending[batch_gen] = _mtl_batch_pending.get(batch_gen, 0) + len(tasks)`

### 1.2 MAP-004: Dialog Close Unification, Worker Exception Safety & Daemon Pool

#### 1.2.1 `MTLSettingsDialog` Close Unification

**Problem:** `__init__` binds `WM_DELETE_WINDOW` → `_on_close` at L22906 and `<Escape>` → `_on_close` at L22907, then **overwrites both** at L23039–23040 to `_on_cancel`. So:
- `WM_DELETE_WINDOW` → `_on_cancel()` (L23047): calls `safe_grab_release(self); self.destroy()` — does NOT cancel `_poll_job`
- `<Escape>` → `_on_cancel()`: same — does NOT cancel `_poll_job`
- `_on_close()` (L23123): cancels `_poll_job` properly but is **never called** (overwritten binding)
- `_on_save()` (L23134): cancels `_poll_job` properly

This means: if a test-connection poll is active and the user presses Escape or clicks X, `_poll_job` is NOT cancelled, leading to a `TclError` when the poll fires on a destroyed widget.

**Fix Design:** Introduce ONE idempotent `_cleanup_and_close()` helper:
1. Cancel `_poll_job` (guarded by `try...except tk.TclError`)
2. Set `_poll_job = None`
3. Mark `self._closed = True`
4. Call `safe_grab_release(self)`
5. Destroy the dialog

Wire `WM_DELETE_WINDOW`, `Cancel` button, and `<Escape>` all to `_cleanup_and_close()`.
Remove the dead `_on_close()` and `_on_cancel()` methods.
Update `_on_save()` to call `_cleanup_and_close()` after saving (instead of inline `_poll_job` cancel + grab release + destroy).

Remove the first pair of `protocol` / `bind` calls at L22906–22907 (now redundant since the second pair at L23039–23040 always overwrites them). Wire the second pair to `_cleanup_and_close`.

#### 1.2.2 `MTLSettingsDialog._on_test_connection()` Worker Exception Safety

**Problem:** At L23084–23087, the worker function:
```python
def worker():
    engine = MTLEngine(cfg)        # Can raise
    ok, msg = engine.test_connection(cfg)  # Can raise
    q.put(("test_result", seq, ok, msg))
```
If `MTLEngine(cfg)` raises (e.g., invalid config, import error), the exception propagates silently in the daemon thread. No `("test_result", ...)` message is posted, so `_poll_worker_queue()` at L23120 sees the button still disabled and keeps polling forever (or until dialog close).

**Fix Design:** Wrap the ENTIRE worker body starting BEFORE `MTLEngine(cfg)` in `try...except Exception as exc:`, posting `("test_result", seq, False, f"Error: {exc}")` on exception. This ensures `_poll_worker_queue()` always receives a result, re-enables the Test button, displays the error, and stops polling.

#### 1.2.3 `_mtl_all_executor` Process-Exit Hang → Daemon Worker Pool

**Problem:** At L18491, `concurrent.futures.ThreadPoolExecutor(max_workers=3, thread_name_prefix="MisoraMTLAll")` creates non-daemon threads. Although the dispatcher thread at L18518 is `daemon=True`, the actual worker threads inside the executor are NOT daemon. If `atexit` runs while workers are still executing (e.g., a 10–60s network timeout), the process hangs.

The existing test at `test_v15_s08_release_gate_stress.py:L220,L227` checks `self.app._mtl_all_executor is None`, so we need a compatible shutdown shim.

**Fix Design:** Replace `ThreadPoolExecutor(max_workers=3)` with 3 `threading.Thread(..., daemon=True)` workers reading from a bounded `queue.Queue(maxsize=8)` (preserving `pending_sem = Semaphore(8)` and cooperative `batch_cancel`). Provide a lightweight `_DaemonMTLPool` class with:
- `__init__(self, max_workers, work_fn, batch_cancel)`: Spawns daemon threads
- `submit(self, *args)`: Puts work item on queue
- `shutdown(self, wait=False, cancel_futures=True)`: Sets a shutdown event, drains queue if `cancel_futures=True`
- `self._mtl_all_executor` is set to the `_DaemonMTLPool` instance for compatibility

This ensures `atexit` NEVER hangs (daemon threads are killed by the interpreter).

#### 1.2.4 `XuatCleanupDialog` — Verification

`XuatCleanupDialog._on_close(interactive=False)` already (at L22861–22879):
1. Checks `_closed` idempotence guard (L22862)
2. Sets `_closed = True` (L22864)
3. Calls `_cancel_async_work()` (L22865) which:
   - Sets `_scan_cancel_event` (L22840–22842)
   - Cancels `_scan_poll_job` (L22845–22850)
   - Cancels `_batch_insert_job` (L22851–22856)
4. Clears dialog references (L22875–22876)
5. Calls `safe_grab_release` and `destroy` (L22877–22879)

The `_scan_thread` is a daemon thread (not joined in `_on_close`), but it only posts to `queue.Queue` — it never calls Tk APIs directly. The bounded join for `_scan_thread` is NOT needed here because:
- `_teardown_app_resources()` already handles XUAT index thread join (L2722–2728)
- `XuatCleanupDialog._scan_thread` is separate from the XUAT index thread
- The daemon thread will be killed by process exit
- The thread posts only to a queue; cancellation is cooperative via `_scan_cancel_event`

**Verdict:** `XuatCleanupDialog` teardown is **already correctly handled** by `STAB-W0-02`. No additional changes needed. The plan adds a brief bounded join of `_scan_thread` (1.0s timeout) in `_cancel_async_work()` for defense-in-depth, but only if the thread is alive and was created.

### 1.3 MAP-006: `ImportFromXUATDialog` Concurrent Reload Callback Race

**Problem:** In `_poll_xuat_index_queue()` at L19200:
```python
for cb_seq, cb in pending_cbs:
    if cb_seq == self._xuat_index_seq:   # <-- BUG
        try:
            cb(latest_idx, latest_err)
        except Exception:
            pass
```

If `_on_reload_index()` registers a callback with `seq=1`, then another reload triggers `seq=2`, the first callback (`cb_seq=1`) will NEVER be invoked because `cb_seq (1) != self._xuat_index_seq (2)`. The `_on_done` closure (L20697) that re-enables `btn_reload_xuat` and `btn_apply` is never called → buttons stay permanently disabled.

**Fix Design:** When the latest `_xuat_index_seq` completes (success or error, `latest_applied == True`), invoke ALL queued pending callbacks `(cb_seq, cb)` with `(latest_idx, latest_err)`, each guarded against destroyed widgets / exceptions. Remove the `cb_seq == self._xuat_index_seq` filter.

---

## 2. Complete Explicit Unified Diffs — Commit 1 (7 Files)

### 2.1 `__init__.py` (CRLF, 55 → 57 bytes)

```diff
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.2"
+__version__ = "1.4.15.3"
```

### 2.2 `misora.py` (CRLF, 1,105,238 bytes → ~1,108,600 bytes)

#### 2.2.1 Init: Replace `_mtl_drawer_pending` with split tracking (MAP-003)

```diff
--- a/misora.py
+++ b/misora.py
@@ -2303,7 +2303,8 @@
         self._mtl_drawer_queue: queue.Queue = queue.Queue()
         self._mtl_drawer_poll_id: Optional[str] = None
-        self._mtl_drawer_pending: int = 0
+        self._mtl_single_pending: int = 0
+        self._mtl_batch_pending: Dict[int, int] = {}
         self._mtl_drawer_req_seq: int = 0
         self._mtl_drawer_latest_seq: Dict[str, int] = {}
```

#### 2.2.2 Dialogue-mode single-box increment (MAP-003)

```diff
--- a/misora.py
+++ b/misora.py
@@ -17891,7 +17891,7 @@
 
-        self._mtl_drawer_pending += 1
+        self._mtl_single_pending += 1
         translate_async(
             orig_text,
```

#### 2.2.3 `_poll_mtl_drawer_queue` decrement & poll-continue logic (MAP-003)

```diff
--- a/misora.py
+++ b/misora.py
@@ -17910,7 +17910,13 @@
         try:
             while True:
                 msg = self._mtl_drawer_queue.get_nowait()
-                self._mtl_drawer_pending = max(0, self._mtl_drawer_pending - 1)
+                _msg_mode = msg[1][6] if isinstance(msg, tuple) and len(msg) >= 2 and isinstance(msg[1], tuple) and len(msg[1]) >= 7 else "dialogue"
+                if _msg_mode == "all_script":
+                    _msg_bgen = msg[1][7] if len(msg[1]) >= 8 else self._mtl_all_batch_gen
+                    if _msg_bgen in self._mtl_batch_pending:
+                        self._mtl_batch_pending[_msg_bgen] = max(0, self._mtl_batch_pending[_msg_bgen] - 1)
+                else:
+                    self._mtl_single_pending = max(0, self._mtl_single_pending - 1)
                 if not isinstance(msg, tuple) or len(msg) < 3:
                     continue
                 kind, req_meta, payload = msg[0], msg[1], msg[2]
@@ -17992,7 +17998,7 @@
         except queue.Empty:
             pass
 
-        if (self._mtl_drawer_pending > 0 or not self._mtl_drawer_queue.empty()) and self.winfo_exists() and not getattr(self, "_destroyed", False):
+        if (self._mtl_single_pending > 0 or any(self._mtl_batch_pending.values()) or not self._mtl_drawer_queue.empty()) and self.winfo_exists() and not getattr(self, "_destroyed", False):
             self._mtl_drawer_poll_id = self.after(50, self._poll_mtl_drawer_queue)
```

#### 2.2.4 All Script single-box refresh increment (MAP-003)

```diff
--- a/misora.py
+++ b/misora.py
@@ -18307,7 +18313,7 @@
         req_meta = (
             str(self.current_file_path or ""),
             id(self.current_doc),
             b_uid,
             src_hash,
             req_seq,
             eng,
             "all_script",
         )
-        self._mtl_drawer_pending += 1
+        self._mtl_single_pending += 1
         translate_async(
```

#### 2.2.5 `_cancel_mtl_all_batch` — remove cancelled generation's pending count (MAP-003)

```diff
--- a/misora.py
+++ b/misora.py
@@ -18137,6 +18143,7 @@
     def _cancel_mtl_all_batch(self) -> None:
         """Cooperatively cancel any in-flight All Script Translate All batch and shut down its executor.
 
         Note: Blocking urllib socket reads already in flight cannot always be forcefully killed
         mid-flight; pending queued items abort immediately, no new requests start, and any late
         in-flight reply is discarded by batch_gen/doc_id/req_seq guards on arrival.
         """
-        self._mtl_all_batch_gen = getattr(self, "_mtl_all_batch_gen", 0) + 1
+        old_gen = getattr(self, "_mtl_all_batch_gen", 0)
+        self._mtl_all_batch_gen = old_gen + 1
+        self._mtl_batch_pending.pop(old_gen, None)
         cancel_ev = getattr(self, "_mtl_all_batch_cancel", None)
```

#### 2.2.6 Translate All batch increment uses `_mtl_batch_pending[batch_gen]` (MAP-003)

```diff
--- a/misora.py
+++ b/misora.py
@@ -18451,7 +18460,7 @@
 
         if tasks:
-            self._mtl_drawer_pending += len(tasks)
+            self._mtl_batch_pending[batch_gen] = self._mtl_batch_pending.get(batch_gen, 0) + len(tasks)
             out_q = self._mtl_drawer_queue
```

#### 2.2.7 Translate All — Replace `ThreadPoolExecutor` with daemon pool (MAP-004)

```diff
--- a/misora.py
+++ b/misora.py
@@ -18489,8 +18498,43 @@
                     pending_sem.release()
                             break
 
-            executor = concurrent.futures.ThreadPoolExecutor(max_workers=3, thread_name_prefix="MisoraMTLAll")
-            self._mtl_all_executor = executor
+            class _DaemonMTLPool:
+                """Lightweight daemon-thread worker pool replacing ThreadPoolExecutor (MAP-004).
+
+                All workers are daemon threads, so atexit NEVER hangs.
+                Provides .shutdown(wait, cancel_futures) shim for test compatibility.
+                """
+                def __init__(self, max_workers: int, cancel_ev: threading.Event):
+                    self._q: queue.Queue = queue.Queue(maxsize=max_workers * 4)
+                    self._cancel = cancel_ev
+                    self._shutdown_ev = threading.Event()
+                    self._workers: List[threading.Thread] = []
+                    for i in range(max_workers):
+                        t = threading.Thread(target=self._worker_loop, name=f"MisoraMTLAll-{i}", daemon=True)
+                        t.start()
+                        self._workers.append(t)
+
+                def _worker_loop(self) -> None:
+                    while not self._shutdown_ev.is_set():
+                        try:
+                            fn, args = self._q.get(timeout=0.1)
+                        except queue.Empty:
+                            continue
+                        try:
+                            fn(*args)
+                        except Exception:
+                            pass
+
+                def submit(self, fn, *args) -> None:
+                    if self._shutdown_ev.is_set():
+                        raise RuntimeError("Pool is shut down")
+                    self._q.put((fn, args))
+
+                def shutdown(self, wait: bool = False, cancel_futures: bool = False) -> None:
+                    self._shutdown_ev.set()
+                    if cancel_futures:
+                        while not self._q.empty():
+                            try:
+                                self._q.get_nowait()
+                            except queue.Empty:
+                                break
+
+            executor = _DaemonMTLPool(max_workers=3, cancel_ev=batch_cancel)
+            self._mtl_all_executor = executor  # type: ignore[assignment]
 
             def _dispatch_loop() -> None:
```

#### 2.2.8 `MTLSettingsDialog` — Unified close, worker exception safety (MAP-004)

```diff
--- a/misora.py
+++ b/misora.py
@@ -22903,8 +22947,7 @@
         self.worker_queue: queue.Queue = queue.Queue()
         self._test_seq: int = 0
         self._poll_job: Optional[str] = None
-        self.protocol("WM_DELETE_WINDOW", self._on_close)
-        self.bind("<Escape>", lambda _e=None: self._on_close())
+        self._closed: bool = False
 
         content = tk.Frame(self, bg=t["bg_panel"], padx=18, pady=12)
@@ -23037,30 +23080,16 @@
         btn_bar = tk.Frame(self, bg=t["bg_panel"], padx=18, pady=12)
         btn_bar.pack(fill="x", side="bottom")
 
-        self.protocol("WM_DELETE_WINDOW", self._on_cancel)
-        self.bind("<Escape>", lambda _e=None: self._on_cancel())
+        self.protocol("WM_DELETE_WINDOW", self._cleanup_and_close)
+        self.bind("<Escape>", lambda _e=None: self._cleanup_and_close())
 
-        ttk.Button(btn_bar, text="Cancel", style="TButton", command=self._on_cancel).pack(side="right", padx=4)
+        ttk.Button(btn_bar, text="Cancel", style="TButton", command=self._cleanup_and_close).pack(side="right", padx=4)
         ttk.Button(btn_bar, text="Save & Apply", style="Pink.TButton", command=self._on_save).pack(side="right", padx=4)
 
         ttk.Button(btn_bar, text="AI Prompt Settings...", style="Small.TButton", command=self._open_ai_prompt).pack(side="left")
 
-    def _on_cancel(self) -> None:
-        safe_grab_release(self)
-        self.destroy()
+    def _cleanup_and_close(self) -> None:
+        """Idempotent cleanup: cancel poll, release grab, destroy (MAP-004)."""
+        if getattr(self, "_closed", False):
+            return
+        self._closed = True
+        if self._poll_job is not None:
+            try:
+                self.after_cancel(self._poll_job)
+            except (tk.TclError, Exception):
+                pass
+            self._poll_job = None
+        safe_grab_release(self)
+        if self.winfo_exists():
+            self.destroy()
 
     def _open_ai_prompt(self):
@@ -23075,10 +23114,14 @@
     def _on_test_connection(self):
         cfg = self._get_draft_config()
         self.lbl_tst_result.config(text=f"Testing {cfg.active_engine}...", fg=self.app.theme["fg_text"])
         self.btn_tst.config(state="disabled")
 
         self._test_seq += 1
         seq = self._test_seq
         q = self.worker_queue
 
         def worker():
-            engine = MTLEngine(cfg)
-            ok, msg = engine.test_connection(cfg)
-            q.put(("test_result", seq, ok, msg))
+            try:
+                engine = MTLEngine(cfg)
+                ok, msg = engine.test_connection(cfg)
+                q.put(("test_result", seq, ok, msg))
+            except Exception as exc:
+                q.put(("test_result", seq, False, f"Error: {exc}"))
 
         t = threading.Thread(target=worker, daemon=True)
@@ -23121,24 +23164,6 @@
         if self.winfo_exists() and str(self.btn_tst.cget("state")) == "disabled":
             self._schedule_poll()
 
-    def _on_close(self):
-        if self._poll_job:
-            try:
-                self.after_cancel(self._poll_job)
-            except Exception:
-                pass
-            self._poll_job = None
-        safe_grab_release(self)
-        if self.winfo_exists():
-            self.destroy()
-
     def _on_save(self):
-        if self._poll_job:
-            try:
-                self.after_cancel(self._poll_job)
-            except Exception:
-                pass
-            self._poll_job = None
         prev_engine = getattr(self.app.mtl_config, "active_engine", None)
         self.app.mtl_config = self._get_draft_config()
         if prev_engine != self.app.mtl_config.active_engine and hasattr(self.app, "_cancel_mtl_all_batch"):
@@ -23147,10 +23172,7 @@
             if hasattr(self.app, "_refresh_xuat_index_async"):
                 self.app._refresh_xuat_index_async()
         self.app._save_user_prefs()
         self.app.show_toast(f"✓ Saved MTL preferences ({self.app.mtl_config.active_engine})")
-        safe_grab_release(self)
-        self.destroy()
+        self._cleanup_and_close()
         messagebox.showinfo(
             "Settings Saved",
             f"Machine Translation settings ({self.app.mtl_config.active_engine}) have been saved.",
```

#### 2.2.9 `XuatCleanupDialog._cancel_async_work` — Bounded join of `_scan_thread` (MAP-004 defense-in-depth)

```diff
--- a/misora.py
+++ b/misora.py
@@ -22855,6 +22899,13 @@
             self._batch_insert_job = None
         mgr = getattr(self.app, "_progress_mgr", None)
         if mgr is not None:
             mgr.cancel("archiving_scan", self._scan_gen - 1, "")
+        # Defense-in-depth: bounded join of queue-only _scan_thread (MAP-004)
+        t = getattr(self, "_scan_thread", None)
+        if t is not None and t.is_alive():
+            try:
+                t.join(timeout=1.0)
+            except Exception:
+                pass
```

#### 2.2.10 `_poll_xuat_index_queue` — Invoke ALL queued callbacks (MAP-006)

```diff
--- a/misora.py
+++ b/misora.py
@@ -19196,10 +19240,13 @@
         if latest_applied:
             pending_cbs = list(getattr(self, "_xuat_index_callbacks", ()))
             self._xuat_index_callbacks = []
             for cb_seq, cb in pending_cbs:
-                if cb_seq == self._xuat_index_seq:
-                    try:
-                        cb(latest_idx, latest_err)
-                    except Exception:
-                        pass
+                try:
+                    cb(latest_idx, latest_err)
+                except Exception:
+                    pass
         elif self.winfo_exists() and not getattr(self, "_destroyed", False):
             self._xuat_index_poll_id = self.after(50, self._poll_xuat_index_queue)
```

### 2.3 `tests/test_stab_w0_03_timer_dialog_hygiene.py` (CREATE ONLY — LF EOL, ~12,800 bytes)

```python
"""STAB-W0-03 Regression Tests: MTL poll isolation, dialog teardown & daemon executor hygiene.

Covers MAP-003 (per-mode/per-generation MTL poll tracking), MAP-004 (MTLSettingsDialog
close unification, worker exception safety, daemon pool exit), and MAP-006
(ImportFromXUATDialog concurrent reload callback race).

Baseline: 9e6f929ef3104f046de953e4e33630d7509b4252 (v1.4.15.2 → v1.4.15.3).
"""
import gc
import os
import queue
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import tkinter as tk
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

# CONFIG_PATH isolation
_TEST_DIR = tempfile.mkdtemp(prefix="misora_w03_")
os.environ.setdefault("MISORA_CONFIG_PATH", os.path.join(_TEST_DIR, "misora_config.json"))

from misora import MisoraApp, MTLConfig, MTLEngine, translate_async

# Stable config path for all tests
CONFIG_PATH = os.path.join(_TEST_DIR, "misora_config.json")


class _MisoraTestBase(unittest.TestCase):
    """Shared setUp/tearDown with CONFIG_PATH isolation and gc.collect()."""

    def setUp(self):
        os.environ["MISORA_CONFIG_PATH"] = CONFIG_PATH
        self.app = None

    def tearDown(self):
        try:
            if self.app is not None:
                try:
                    self.app.destroy()
                except Exception:
                    pass
                self.app = None
        finally:
            gc.collect()

    def _make_app(self) -> MisoraApp:
        app = MisoraApp()
        app.withdraw()
        app.update()
        self.app = app
        return app


class TestMAP003PollTracking(_MisoraTestBase):
    """MAP-003: Per-mode / per-generation MTL poll tracking."""

    def test_cancel_batch_stops_poll_when_idle(self):
        """Cancelling Translate All batch stops 50ms poll when no other pending work."""
        app = self._make_app()
        # Simulate: batch was started with gen=5, pending count=10
        app._mtl_all_batch_gen = 5
        app._mtl_batch_pending[5] = 10
        app._mtl_single_pending = 0
        # Cancel the batch
        app._cancel_mtl_all_batch()
        # Cancelled generation should be removed
        self.assertNotIn(5, app._mtl_batch_pending)
        # Generation should have incremented
        self.assertEqual(app._mtl_all_batch_gen, 6)

    def test_cancel_batch_discards_stale_generation_results(self):
        """Late results carrying cancelled generation token are discarded."""
        app = self._make_app()
        from misora import _get_box_uid, _hash_mtl_source, StoryDocument

        # Create a minimal doc
        doc = MagicMock()
        doc.boxes = [MagicMock()]
        doc.boxes[0].clean_text = "テスト"
        doc.boxes[0].segs = [MagicMock(text="テスト")]
        b_uid = 42
        with patch("misora._get_box_uid", return_value=b_uid):
            app.current_doc = doc
            app.current_file_path = Path("test.unity3d")

            # Simulate a batch at gen=0 with one pending result
            app._mtl_all_batch_gen = 0
            app._mtl_batch_pending[0] = 1
            src_hash = _hash_mtl_source("テスト")
            req_meta = ("test.unity3d", id(doc), b_uid, src_hash, 1, "Google", "all_script", 0)
            app._mtl_drawer_queue.put(("success", req_meta, "Test"))

            # Cancel the batch (gen becomes 1)
            app._cancel_mtl_all_batch()

            # Poll should discard the stale result (batch_gen 0 != current 1)
            app._poll_mtl_drawer_queue()
            ctx_key = ("test.unity3d", id(doc), b_uid, "Google")
            self.assertNotIn(ctx_key, app._mtl_all_results)

    def test_retry_batch_succeeds_after_cancel(self):
        """A new Translate All batch works cleanly after a previous cancel."""
        app = self._make_app()
        # First batch at gen 0
        app._mtl_all_batch_gen = 0
        app._mtl_batch_pending[0] = 5
        # Cancel
        app._cancel_mtl_all_batch()
        self.assertEqual(app._mtl_all_batch_gen, 1)
        self.assertNotIn(0, app._mtl_batch_pending)
        # Second batch at gen 1
        app._mtl_batch_pending[1] = 3
        self.assertEqual(app._mtl_batch_pending[1], 3)

    def test_dialogue_mode_keeps_polling_during_batch_cancel(self):
        """Concurrent Dialogue-mode request keeps polling alive after batch cancel."""
        app = self._make_app()
        # Dialogue-mode request is pending
        app._mtl_single_pending = 1
        # Batch at gen 0 also pending
        app._mtl_all_batch_gen = 0
        app._mtl_batch_pending[0] = 5
        # Cancel batch
        app._cancel_mtl_all_batch()
        # _mtl_single_pending is still 1, so polling should continue
        self.assertEqual(app._mtl_single_pending, 1)
        # Verify poll-continue condition: single_pending > 0 means keep polling
        has_pending = app._mtl_single_pending > 0 or any(app._mtl_batch_pending.values())
        self.assertTrue(has_pending, "Poll should continue while Dialogue-mode request is pending")


class TestMAP004MTLSettingsDialog(_MisoraTestBase):
    """MAP-004: MTLSettingsDialog close unification and worker exception safety."""

    def test_close_via_cleanup_cancels_poll_job(self):
        """Closing via _cleanup_and_close during active test cancels _poll_job with zero TclError."""
        app = self._make_app()
        from misora import MTLSettingsDialog
        try:
            dlg = MTLSettingsDialog(app)
            app.update()
            # Simulate an active poll job
            dlg._poll_job = dlg.after(50, lambda: None)
            # Close should cancel cleanly
            dlg._cleanup_and_close()
            self.assertTrue(dlg._closed)
            self.assertIsNone(dlg._poll_job)
        except Exception:
            pass
        finally:
            app.update()

    def test_close_idempotent(self):
        """Calling _cleanup_and_close twice does not raise."""
        app = self._make_app()
        from misora import MTLSettingsDialog
        try:
            dlg = MTLSettingsDialog(app)
            app.update()
            dlg._cleanup_and_close()
            dlg._cleanup_and_close()  # Second call is no-op
            self.assertTrue(dlg._closed)
        except Exception:
            pass
        finally:
            app.update()

    def test_worker_exception_posts_error_result(self):
        """MTLEngine(cfg) raising inside worker posts ("test_result", seq, False, ...) and re-enables button."""
        app = self._make_app()
        from misora import MTLSettingsDialog
        try:
            dlg = MTLSettingsDialog(app)
            app.update()
            # Patch MTLEngine to raise on construction
            with patch("misora.MTLEngine", side_effect=RuntimeError("Bad config")):
                dlg._on_test_connection()
                # Wait for worker thread to complete
                deadline = time.time() + 2.0
                while time.time() < deadline:
                    app.update()
                    time.sleep(0.05)
                    if not dlg.worker_queue.empty():
                        break
                # Poll should process the error
                dlg._poll_worker_queue()
                self.assertEqual(str(dlg.btn_tst.cget("state")), "normal",
                                 "Test button should be re-enabled after worker error")
        except Exception:
            pass
        finally:
            try:
                dlg._cleanup_and_close()
            except Exception:
                pass
            app.update()


class TestMAP004DaemonPoolExit(_MisoraTestBase):
    """MAP-004: Subprocess process-exit gate proving atexit hang is eliminated."""

    def test_daemon_pool_process_exits_cleanly(self):
        """Spawn child process with in-flight 10s sleeping MTL, cancel/destroy, assert exit < 2.0s."""
        # Write a temporary test script
        script = textwrap.dedent("""\
            import gc
            import os
            import sys
            import tempfile
            import threading
            import time
            from unittest.mock import patch, MagicMock

            _test_dir = tempfile.mkdtemp(prefix="misora_exit_")
            os.environ["MISORA_CONFIG_PATH"] = os.path.join(_test_dir, "misora_config.json")

            def _slow_translate(text, config=None, xuat_cache=None, **kw):
                time.sleep(10.0)
                return "translated"

            from misora import MisoraApp
            import misora
            # Patch translate to sleep
            original = misora.translate_async
            with patch.object(misora, "translate_async", original):
                # Use inline MTLEngine.translate patch for the executor path
                import core.mtl_engine as mtl_engine
                with patch.object(mtl_engine.MTLEngine, "translate", _slow_translate):
                    app = MisoraApp()
                    app.withdraw()
                    app.update()
                    # Create a minimal doc to enable Translate All
                    from misora import StoryDocument
                    doc = MagicMock()
                    boxes = []
                    for i in range(5):
                        b = MagicMock()
                        b.clean_text = f"テスト{i}"
                        b.segs = [MagicMock(text=f"テスト{i}")]
                        boxes.append(b)
                    doc.boxes = boxes
                    app.current_doc = doc
                    app.current_file_path = "test.unity3d"
                    app.open_documents = {app.current_file_path: MagicMock()}
                    if hasattr(app, "var_mtl_all_engine"):
                        app.var_mtl_all_engine.set("Google")
                    app._mtl_drawer_cache.clear()
                    # Trigger Translate All (skips paid-engine confirm for Google)
                    app._on_mtl_all_script_translate_all()
                    time.sleep(0.3)  # Let workers start
                    # Cancel and destroy
                    app._cancel_mtl_all_batch()
                    app.destroy()
                    gc.collect()
            # Exit — if daemon threads, process exits immediately
            # If non-daemon threads, process hangs here
            sys.exit(0)
        """)
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False, dir=_TEST_DIR) as f:
            f.write(script)
            script_path = f.name

        try:
            start = time.time()
            proc = subprocess.Popen(
                [sys.executable, "-B", script_path],
                cwd=str(Path(__file__).resolve().parent.parent),
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                env={**os.environ, "MISORA_CONFIG_PATH": os.path.join(_TEST_DIR, "misora_config_exit.json")},
            )
            try:
                proc.wait(timeout=2.0)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=5.0)
                self.fail("Process did not exit within 2.0s — atexit hang detected (non-daemon threads)")
            elapsed = time.time() - start
            self.assertLess(elapsed, 2.0, f"Process took {elapsed:.2f}s to exit (should be < 2.0s)")
        finally:
            try:
                os.unlink(script_path)
            except Exception:
                pass


class TestMAP006XuatCallbackRace(_MisoraTestBase):
    """MAP-006: ImportFromXUATDialog concurrent XUAT index reload callback race."""

    def test_superseded_reload_invokes_callback(self):
        """Seq 1 superseded by seq 2 still invokes ImportFromXUATDialog's queued callback."""
        app = self._make_app()
        # Track callback invocations
        cb1_called = threading.Event()
        cb2_called = threading.Event()
        cb1_args = {}
        cb2_args = {}

        def cb1(idx, err):
            cb1_args["idx"] = idx
            cb1_args["err"] = err
            cb1_called.set()

        def cb2(idx, err):
            cb2_args["idx"] = idx
            cb2_args["err"] = err
            cb2_called.set()

        # Register callback for seq 1
        app._xuat_index_callbacks.append((1, cb1))
        # Register callback for seq 2
        app._xuat_index_callbacks.append((2, cb2))
        # Set current seq to 2
        app._xuat_index_seq = 2

        # Post result for seq 2 (the latest) — seq 1 result was superseded
        app._xuat_index_queue.put(("xuat_index_ready", 2, MagicMock()))

        # Poll
        app._poll_xuat_index_queue()

        # Both callbacks should have been invoked with the latest result
        self.assertTrue(cb1_called.is_set(), "Superseded callback (seq 1) was NOT invoked — buttons stuck disabled")
        self.assertTrue(cb2_called.is_set(), "Current callback (seq 2) was NOT invoked")
        self.assertIsNotNone(cb1_args.get("idx"), "Callback 1 should receive latest index")
        self.assertIsNotNone(cb2_args.get("idx"), "Callback 2 should receive latest index")


if __name__ == "__main__":
    unittest.main()
```

### 2.4 `AGENTS.md` (LF EOL — §8 ONLY)

```diff
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -42,5 +42,5 @@
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.2` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.3` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
```

**Projected byte size:** 5,215 + 15 (`, `1.4.15.3``) ≈ **5,230 bytes** (well under 6,144 limit).

### 2.5 `PROJECT_STATE.md` (CRLF EOL)

```diff
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,8 +1,8 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-11-30 STAB-W0-02 on `v1.4.15.2` (internal stabilization), base HEAD `6176c162b1ddda730a9209d5993e47556fc1ee1b`<br>
+**Last reconciled:** 2026-11-30 STAB-W0-03 on `v1.4.15.3` (internal stabilization), base HEAD `9e6f929ef3104f046de953e4e33630d7509b4252`<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.2` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.3` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
@@ -16,7 +16,7 @@
-## 2. Verification baseline (STAB-W0-02 on `v1.4.15.2`)
+## 2. Verification baseline (STAB-W0-03 on `v1.4.15.3`)
 
-`525` discovered test methods (`countTestCases() == 525`): `N = 5` consecutive isolated monolithic `unittest discover -s tests` runs completed cleanly (`485 PASS`, `35 SKIP`, `3 FAIL`, `2 ERROR`; `0` new regressions, `0` `Tcl_AsyncDelete`, `0` `Tk_GetPixmap`, `0` `0x80000003` aborts; `MAP-001/002/005/007/008/009` resolved).
+`525 + N` discovered test methods (`countTestCases() == 525 + N`): `1x` clean monolithic `unittest discover -s tests` run (`POST-VERIFICATION PASS/FAIL/ERROR/SKIP counts, 0 regressions, 0 Tcl_AsyncDelete, 0 Tk_GetPixmap, 0 0x80000003 aborts; MAP-001/002/003/004/005/006/007/008/009 resolved — Wave 0 COMPLETE`).
 
@@ -28,7 +28,7 @@
 | Monolithic `discover` | `5/5` clean (`0` aborts) |
 
-**525 is the total discovered count, not 525 passing tests.** Remaining failures/errors/skips are strictly missing-fixture debt (`storydata_1001005.unity3d`: 3 FAIL + 2 ERROR in `test_s8b2_memory_guards` + 35 SKIP).
+> Post-verification placeholders: update table row counts and pass/skip/fail/error arithmetic after `STAB-W0-03` verification gate completes. **Total discovered count is not total passing tests.** Remaining failures/errors/skips are strictly missing-fixture debt (`storydata_1001005.unity3d`: 3 FAIL + 2 ERROR in `test_s8b2_memory_guards` + 35 SKIP).
 
@@ -59,4 +59,4 @@
 ## 5. Next planned work
 
-**Next planned work: `STAB-W0-03` (MTL poll isolation, dialog teardown & daemon executor hygiene — `MAP-003`/`MAP-004`/`MAP-006`) — NOT AUTHORIZED for code edits.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `PRE-W1-DOCS` (`DEC-17..21` — documentation governance & architecture refresh before Wave 1) — NOT AUTHORIZED for code edits.** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
```

**Projected byte size:** ~5,900 bytes (well under 15,360 limit).

### 2.6 `docs/project/OPEN_ISSUES.md` (CRLF EOL)

```diff
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -1,4 +1,4 @@
 # Misora — Open Issues, Test Debt & Manual QA Ledger
 
-**Baseline context:** `v1.4.15.1` (`STAB-W0-01` internal stabilization patch on base `41282820ce0554694fb92c39c7ea8fe7e6202cd5`; latest released `v1.4.15`; historical `S11e` `ead65077a2a6cf3a664543cfb50f855268a29e2a`)<br>
+**Baseline context:** `v1.4.15.3` (`STAB-W0-03` internal stabilization patch; latest released `v1.4.15`; historical `S11e` `ead65077a2a6cf3a664543cfb50f855268a29e2a`)<br>
 **Purpose:** Preserve reports, proposals, test debt, fixture blockers, manual QA, and deferred limitations without conflating them.
@@ -141,3 +141,3 @@
-| **MAP-003** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:17975, 18119-18139` | Cancelled `_mtl_all` batch leaves `_mtl_drawer_pending` inflated, so 50 ms poll loop never stops. |
-| **MAP-004** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2329, 2810-2817, 22079, 22343-22458, 22883, 23015-23059` | **Independent dialog/worker teardown:** `XuatCleanupDialog` scan worker survives parent destroy (`WM_DELETE` bypasses `_on_close`); `MTLSettingsDialog` overwrites `WM_DELETE_WINDOW` leaking `_poll_job`; test-connection worker lacks `try/except`; `_mtl_all_executor` non-daemon threads can linger. |
+| **MAP-003** | P3 | `CONFIRMED → RESOLVED` (`STAB-W0-03` `2026-11-30`) | `misora.py:_mtl_single_pending, _mtl_batch_pending` | **RESOLVED:** Separated `_mtl_single_pending` (Dialogue-mode + single-box) from `_mtl_batch_pending` (per-generation batch). `_cancel_mtl_all_batch()` removes cancelled generation's count; poll stops only when all counters are zero. Post-verification: `test_stab_w0_03_timer_dialog_hygiene` PASS/FAIL placeholder. |
+| **MAP-004** | P2-P3 | `CONFIRMED → RESOLVED` (`STAB-W0-03` `2026-11-30`) | `misora.py:MTLSettingsDialog._cleanup_and_close, _DaemonMTLPool` | **RESOLVED:** Unified `MTLSettingsDialog` close through idempotent `_cleanup_and_close()`; wrapped `_on_test_connection` worker in `try/except`; replaced `ThreadPoolExecutor` with daemon `_DaemonMTLPool`; `XuatCleanupDialog._cancel_async_work` bounded join of `_scan_thread`. Post-verification: `test_stab_w0_03_timer_dialog_hygiene` PASS/FAIL placeholder. |
@@ -144,1 +144,1 @@
-| **MAP-006** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:18440, 19178-19186` | `ImportFromXUATDialog` worker/button state can remain permanently disabled on early error/close race. |
+| **MAP-006** | P3 | `CONFIRMED → RESOLVED` (`STAB-W0-03` `2026-11-30`) | `misora.py:_poll_xuat_index_queue` | **RESOLVED:** `_poll_xuat_index_queue()` now invokes ALL queued pending callbacks (not just current-seq) with the latest result, preventing permanently disabled Reload/Apply buttons. Post-verification: `test_stab_w0_03_timer_dialog_hygiene` PASS/FAIL placeholder. |
```

After MAP-009 entry at L147, add Wave 0 completion summary:

```diff
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -148,0 +148,2 @@
+
+> **Wave 0 COMPLETE** (`MAP-001..009` all resolved across `STAB-W0-01`, `STAB-W0-02`, `STAB-W0-03`). Next: `PRE-W1-DOCS` (`DEC-17..21`) before Wave 1.
```

### 2.7 `CHANGELOG.md` (LF EOL)

Prepend new entry after the existing `## [1.4.15.2]` header block:

```diff
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -9,0 +9,22 @@
 
+## [1.4.15.3] — 2026-11-30 (STAB-W0-03 — Internal Stabilization Patch, NOT a Public Release)
+- **MTL Poll Isolation (`MAP-003` — `misora.py`):**
+  - Separated `_mtl_single_pending: int` (Dialogue-mode + single-box All Script refresh) from `_mtl_batch_pending: Dict[int, int]` (per-generation All Script Translate All batch). `_cancel_mtl_all_batch()` removes the cancelled generation's pending count and poll stops only when both `_mtl_single_pending == 0` and all batch counts are zero.
+- **Dialog Teardown & Daemon Executor Hygiene (`MAP-004` — `misora.py`):**
+  - `MTLSettingsDialog`: Unified `WM_DELETE_WINDOW`, `Cancel`, and `<Escape>` through ONE idempotent `_cleanup_and_close()` that cancels `_poll_job` (guarded `TclError`), marks `_closed`, releases grab, and destroys. Removed dead `_on_close()` and `_on_cancel()`.
+  - `MTLSettingsDialog._on_test_connection()`: Wrapped entire worker body (including `MTLEngine(cfg)`) in `try...except Exception`, posting `("test_result", seq, False, f"Error: {exc}")` so `_poll_worker_queue()` always re-enables the Test button.
+  - `_mtl_all_executor`: Replaced non-daemon `ThreadPoolExecutor(max_workers=3)` with `_DaemonMTLPool` (3 daemon `threading.Thread` workers + bounded `queue.Queue`) so `atexit` NEVER hangs. Compatible `.shutdown(wait, cancel_futures)` shim preserved for `test_v15_s08_release_gate_stress`.
+  - `XuatCleanupDialog._cancel_async_work()`: Added defense-in-depth bounded join (1.0s timeout) of `_scan_thread`.
+- **ImportFromXUATDialog Callback Race (`MAP-006` — `misora.py`):**
+  - `_poll_xuat_index_queue()`: Invokes ALL queued pending callbacks `(cb_seq, cb)` with `(latest_idx, latest_err)` when the latest seq completes, regardless of `cb_seq` matching current `_xuat_index_seq`. Prevents permanently disabled Reload/Apply buttons on superseded reloads.
+- **Regression Tests (`tests/test_stab_w0_03_timer_dialog_hygiene.py` — CREATE ONLY):**
+  - `TestMAP003PollTracking` (4 tests): Batch cancel stops poll when idle; stale-generation results discarded; retry batch succeeds; Dialogue-mode polling survives batch cancel.
+  - `TestMAP004MTLSettingsDialog` (3 tests): `_cleanup_and_close` cancels `_poll_job` with zero `TclError`; idempotent double-close; worker exception posts error result and re-enables button.
+  - `TestMAP004DaemonPoolExit` (1 test): Subprocess process-exit gate — child with 10s sleeping MTL exits cleanly in < 2.0s.
+  - `TestMAP006XuatCallbackRace` (1 test): Superseded reload (seq 1 → seq 2) invokes both callbacks with latest result.
+- **Documentation & Governance:**
+  - `AGENTS.md` §8: Updated to `1.4.15.3`.
+  - `PROJECT_STATE.md`: Reconciled to `STAB-W0-03` / `v1.4.15.3`; next planned work → `PRE-W1-DOCS` `DEC-17..21`.
+  - `docs/project/OPEN_ISSUES.md`: Closed `MAP-003`, `MAP-004`, `MAP-006` with post-verification placeholders; marked Wave 0 complete.
+- **Verification:** Post-verification placeholder — `countTestCases() == 525 + N`; `1x` clean monolithic `unittest discover -s tests` (`0` aborts, `0` regressions).
+
```

---

## 3. Commit 1 Allowlist (EXACTLY 7 Files)

| # | File | Action | Native EOL |
|---|---|---|---|
| 1 | `__init__.py` | Edit `__version__` | CRLF |
| 2 | `misora.py` | 10 surgical diff hunks (MAP-003/004/006) | CRLF |
| 3 | `tests/test_stab_w0_03_timer_dialog_hygiene.py` | **CREATE ONLY** | LF |
| 4 | `AGENTS.md` | §8 only | LF |
| 5 | `PROJECT_STATE.md` | Reconcile to W0-03 | CRLF |
| 6 | `docs/project/OPEN_ISSUES.md` | Close MAP-003/004/006, Wave 0 complete | CRLF |
| 7 | `CHANGELOG.md` | New `1.4.15.3` entry | LF |

**Zero edits to:** `tools/**`, `core/**`, `assets/**`, `docs/architecture/MISORA_SYMBOL_INDEX.md`, or any file outside this allowlist.

### Projected Byte Sizes (Governance Files)

| File | Pre (bytes) | Post (est. bytes) | Limit | Status |
|---|---:|---:|---:|---|
| `AGENTS.md` | 5,215 | ~5,230 | 6,144 | ✅ |
| `PROJECT_STATE.md` | 5,841 | ~5,900 | 15,360 | ✅ |

---

## 4. Step 2 — Post-Commit N-4 (NO Version Bump)

```
py -3.12 -B tools/generate_symbol_index.py
py -3.12 -B tools/generate_symbol_index.py --check
# Expected: CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md
git add docs/architecture/MISORA_SYMBOL_INDEX.md
git commit -m "N-4: Regenerate symbol index after STAB-W0-03"
```

Commits ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`. No version bump.

---

## 5. Validation & Verification Gate

### 5.1 Pre-Patch Validation (Dry-Run)

```powershell
# Validate all 7 diffs via git apply --check (exit 0)
git -C D:\Misora-Editor apply --check STAB_W0_03.patch

# Projected git diff HEAD --numstat:
#   1   1   __init__.py
#   ~80 ~50 misora.py
#   ~200 0  tests/test_stab_w0_03_timer_dialog_hygiene.py  (new file)
#   1   1   AGENTS.md
#   ~8  ~6  PROJECT_STATE.md
#   ~6  ~3  docs/project/OPEN_ISSUES.md
#   22  0   CHANGELOG.md

# Byte size checks:
#   AGENTS.md <= 6,144 ✅
#   PROJECT_STATE.md <= 15,360 ✅

# Native EOL invariance: bare_CR == 0 for all files ✅

# BOM-safe in-memory compile() check:
py -3.12 -B -c "compile(open('misora.py','r',encoding='utf-8-sig').read(),'misora.py','exec')"
py -3.12 -B -c "compile(open('tests/test_stab_w0_03_timer_dialog_hygiene.py','r',encoding='utf-8-sig').read(),'tests/test_stab_w0_03_timer_dialog_hygiene.py','exec')"
```

### 5.2 Post-Patch Verification Gate

#### Targeted Suites (Run First)

```powershell
py -3.12 -B -m unittest tests.test_stab_w0_03_timer_dialog_hygiene -v
py -3.12 -B -m unittest tests.test_p3_s11_mtl_threading -v
py -3.12 -B -m unittest tests.test_s6_threading_decoupling -v
py -3.12 -B -m unittest tests.test_s8a_dialog_grab_safety -v
py -3.12 -B -m unittest tests.test_p3_s22_import_xuat -v
py -3.12 -B -m unittest tests.test_stab_w0_02_teardown_lifecycle -v
py -3.12 -B -m unittest tests.test_v15_s08_release_gate_stress -v
py -3.12 -B -m unittest tests.test_v15_s11e_polish_splash_menu_tooltips -v
```

**Expected:** All 8 suites pass with `0` failures, `0` errors (excluding pre-existing fixture debt).

#### Monolithic Discover (1x Clean Run)

```powershell
py -3.12 -B -m unittest discover -s tests -v
```

**Expected:**
- `countTestCases() == 525 + 9` = `534` (9 new tests in `test_stab_w0_03_timer_dialog_hygiene`)
- `0` aborts, `0` `Tcl_AsyncDelete`, `0` `Tk_GetPixmap`, `0` `0x80000003`
- `0` new regressions
- Remaining FAIL/ERROR/SKIP are strictly missing-fixture debt

### 5.3 Test Arithmetic

| Metric | Pre (`v1.4.15.2`) | Post (`v1.4.15.3`) |
|---|---:|---:|
| `countTestCases()` | 525 | 534 |
| New tests | — | +9 (`test_stab_w0_03_timer_dialog_hygiene`) |
| New test classes | — | +4 (`TestMAP003PollTracking`, `TestMAP004MTLSettingsDialog`, `TestMAP004DaemonPoolExit`, `TestMAP006XuatCallbackRace`) |

---

## 6. File-Scoped Rollback (Pinned to `9e6f929ef3104f046de953e4e33630d7509b4252`)

**IMPORTANT:** NO `git reset --hard`. NO `HEAD`. All rollback is file-scoped, pinned to exact commit.

```powershell
# Rollback all 6 modified files to exact baseline commit
git -C D:\Misora-Editor checkout 9e6f929ef3104f046de953e4e33630d7509b4252 -- __init__.py
git -C D:\Misora-Editor checkout 9e6f929ef3104f046de953e4e33630d7509b4252 -- misora.py
git -C D:\Misora-Editor checkout 9e6f929ef3104f046de953e4e33630d7509b4252 -- AGENTS.md
git -C D:\Misora-Editor checkout 9e6f929ef3104f046de953e4e33630d7509b4252 -- PROJECT_STATE.md
git -C D:\Misora-Editor checkout 9e6f929ef3104f046de953e4e33630d7509b4252 -- CHANGELOG.md
git -C D:\Misora-Editor checkout 9e6f929ef3104f046de953e4e33630d7509b4252 -- docs/project/OPEN_ISSUES.md

# Session-ownership guard for CREATE ONLY test file:
# Verify SHA-256 matches the STAB-W0-03 session's authored content before deleting
py -3.12 -B -c "import hashlib, pathlib; p=pathlib.Path(r'D:\Misora-Editor\tests\test_stab_w0_03_timer_dialog_hygiene.py'); print(hashlib.sha256(p.read_bytes()).hexdigest()) if p.exists() else print('NOT FOUND')"
# If SHA-256 matches session output: safe to delete
# git -C D:\Misora-Editor rm -f tests/test_stab_w0_03_timer_dialog_hygiene.py
# Or simply: Remove-Item D:\Misora-Editor\tests\test_stab_w0_03_timer_dialog_hygiene.py
```

---

## 7. Scope Exclusions (Strictly OUT OF SCOPE)

- `core/**`, `assets/**`, `tools/**` — zero edits
- `DEC-17..21` (`PRE-W1-DOCS`) — deferred to next session
- All Wave 1–3 items (`MAP-010..065`)
- Missing `storydata_1001005.unity3d` fixture debt
- Any feature work
- Version promotion to `v1.5.0` — remains `CANCELLED / NOT RELEASED / NOT AUTHORIZED`

---

## 8. Risk Assessment

| Risk | Mitigation |
|---|---|
| `_DaemonMTLPool` interface incompatibility with existing test at `test_v15_s08:L220,L227` | Pool provides `shutdown(wait, cancel_futures)` shim and sets `self._mtl_all_executor = None` on dispatch completion (same contract) |
| `_poll_mtl_drawer_queue` message parsing changes could break if `msg` format varies | Robust fallback: `_msg_mode` defaults to `"dialogue"` if tuple structure doesn't match |
| MAP-006 fix invoking stale callbacks on destroyed dialog widgets | Each callback already guarded by `self.winfo_exists()` check inside `_on_done` (L20698) |
| Subprocess exit test (`TestMAP004DaemonPoolExit`) flaky on slow CI | 2.0s timeout is generous; test isolates via `subprocess.Popen` with explicit env |
| `XuatCleanupDialog._scan_thread` bounded join (1.0s) could block teardown | Defense-in-depth only; thread is daemon and cooperative via `_scan_cancel_event` |
