# Meta AI Session

**Source:** Meta AI  
**Date:** 11/29/2026, 4:18:02 AM  
**Link:** [https://www.meta.ai/prompt/3404d453-82d7-4290-b72a-77564e69e5f2](https://www.meta.ai/prompt/3404d453-82d7-4290-b72a-77564e69e5f2)  
**Method:** API  

## Prompt:
# MISORA: STORY EDITOR — POST-T-04 READ-ONLY STABILIZATION, BUG & DEAD-CODE AUDIT

You are performing a strictly **READ-ONLY** technical audit of **Misora: Story Editor** (`v1.4.15`) during a **Stabilization, Reliability & Technical Debt Audit** phase (feature freeze: do NOT propose new features or UI redesigns).

## 1. Single Pinned Baseline & Reference Artifacts (MANDATORY)
- Editor Repo: https://github.com/ImaterialC/Misora-Editor (`main` @ HEAD **`8affb7c53b6af6047ace423c7e4d830a978eb644`**)
  - Product version: `1.4.15`; `MISORA_SYMBOL_INDEX.md --check`: `CHECK PASS`; `516` tests (`473 PASS + 35 SKIP + 6 FAIL + 2 ERROR`).
- Reference Repo: https://github.com/ImaterialC/Misora-Reference (`main`, folder `audit_post_t04/`)
  - Already completed local AST + Priority Watch reports are in `audit_post_t04/00_AUDIT_SUMMARY.md`, `01_ast_static_report.md`, and `04_priority_watch_audit.md` (note: `ruff` and `vulture` were not installed locally, so if you have access to static analysis tools or deep code reading, focus on gaps not yet covered).
- **Anti-Hallucination & Grounding Rules:**
  1. Inspect ACTUAL files at `8affb7c53b6af6047ace423c7e4d830a978eb644`. If you cannot fetch a file, write `UNABLE TO FETCH <path>` — NEVER guess line numbers or reconstruct code from memory.
  2. Read `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md`, and `docs/architecture/MISORA_SYMBOL_INDEX.md` first. Do NOT load `docs/archive/`.
  3. Every finding MUST include exact `file:line-range`, a verbatim 2–8 line snippet from `8affb7c5`, concrete failure mechanism, and a minimal reproduction/verification probe.

## 2. What Is ALREADY Verified (Do Not Waste Time Re-Reporting Without New Evidence)
- `F-GPT-03` (`_on_app_exit` `L2585–2628`, `close_file` `L16260–16342`, `close_all_files` `L16363–16367`): Already implements per-doc Save/Discard/Cancel & aborts on Cancel/save-fail (AGENTS §6 compliant).
- `core/bundle_io.py`: 7-gate atomic write, non-target SHA-256 verification, and `_save_lock` re-entry guard verified.
- `T-12`: Synchronous XUAT `batch_sync` is an accepted S11b2 Option A waiver (~2.899s); NOT a new P1 bug.
- AST baseline already confirmed: 0 real duplicate methods, 0 unreachable statements, 0 mutable defaults, 0 dead standalone scripts.

## 3. High-Value Blind Spots to Audit Deeply (Priority Order)
1. **Wave 0 — Test Infrastructure & Tk Teardown (`Tcl_AsyncDelete`):**
  - Audit `MisoraApp.destroy()` (`L2720+`), `_on_root_destroy()` (`L2630+`), `_mtl_all_executor` (`L2329`), 6 daemon threads (`L18500, 19126, 22454, 23064, 23644, 23905`), 26 `after()` call sites, and Tk `Variable` teardown causing `Variable.__del__` / `Tcl_AsyncDelete` aborts during monolithic `unittest discover`.
2. **Wave 1 — Data Integrity, Silent Error Swallowing, UnityPy & XUAT Edge Cases:**
  - Spot-check critical-path `except Exception: pass` blocks flagged in `01_ast_static_report.md`: `_on_app_exit` (`L2620, 2622`), `_save_user_prefs` (`L3100`), `_record_saved_checkpoint` (`L10979`), `on_replace_all` (`L15420`), `_restore_bundle_atomic` (`L15665, 15673`), `_apply_delta` (`L15684, 15966, 15999, 16032`), `close_file` (`L16337`), `_on_apply_import` (`L21800`), `_save_document_entry`, and `core/xuat_cleanup.py`.
  - Audit UnityPy/binary AST edge cases (unknown commands, multi-segment edits, box clone/insert UID & JP-key edge cases), XUAT sync edge cases (BOM, CRLF/LF, duplicate keys, empty values, Japanese Unicode), and Undo/Redo state consistency after complex operations.
  - Audit worker thread races (late worker callbacks firing after doc switch, box mutation, or app close).
3. **Wave 2 — UI & Lifecycle Bugs:**
  - Trace the FULL root cause of **`T-03`** (All Script stale purple highlight): inspect `_bind_as_pool_card`, `_layout_as_visible_cards`, `_set_as_active_card` (`L12087`), and the exact Next/Prev/keyboard-shortcut dispatch paths (`on_next_box`, `on_prev_box`, `_focus_continuous_box`).
  - Audit the 5 remaining `winfo_ismapped()` calls (`L10778`, `L13756`, `L13767`, `L13770`, `L23597`) for T-01-class unmapped/withdrawn visibility bugs.
  - Audit `T-08a` open sub-item (main-window startup off-screen: `_deferred_restore()`, `sanitize_window_geometry`) and `T-08b` (~960px snap-half Save/Revert clipping).
4. **Wave 3 — Dead Code Verification (Conservative Policy — Opsi b):**
  - Verify the **12 production `UNVERIFIED-DEAD` methods** listed in `01_ast_static_report.md` §4 (`core/xuat_cleanup.py:110`, `core/font_manager.py:223`, `core/xunity_sync.py:188`, `misora.py:1626, 10632, 10640, 10681, 10689, 12514, 16906, 20768, 21424`) PLUS check any **public top-level functions** (not starting with `_`, which the local AST script skipped).
  - Check dynamic Tk callbacks (`command=`, `.bind`, `.after`, `.protocol`, `getattr`, `hasattr`, duck-typing) and `tests/**` before upgrading any symbol from `UNVERIFIED-DEAD` to `VERIFIED-UNREFERENCED`. Distinguish harmless dead code from bug-prone/misleading dead code.

## 4. Mandatory Output Format Per Finding
- **ID & Title:** `[SCAN-XXX] <Short factual title>`
- **Wave & Assessed Severity:** Wave 0 / Wave 1 / Wave 2 / Wave 3 — justify severity by real impact, likelihood, reachability, and recoverability
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO` | `REPORTED + NEEDS-REPRO` | `UNVERIFIED-DEAD` | `VERIFIED-UNREFERENCED`
- **Location:** `<path>:<start>-<end>` (`<Symbol>`)
- **Verbatim Snippet:** 2–8 exact lines from `8affb7c5`
- **Failure Mechanism & Minimal Verification Probe:** exact trigger + how to prove it fails before any fix

End with a compact deduplicated summary table and an explicit **Verification Boundary** (exact files/line ranges read vs not read).

the repository also in my Google drive with the same name if you want,
if you have trouble of mapping misora.py
there is a split part and mapping on
https://github.com/ImaterialC/Misora-Reference/tree/main/references/misora_parts
https://github.com/ImaterialC/Misora-Reference/blob/main/references/misora_parts/00_INDEX_misora.md

## Response:
This audit is pinned to `Misora-Editor` `main` @ `8affb7c53b6af6047ace423c7e4d830a978eb644`, product `1.4.15`, feature freeze. It does not re-report `F-GPT-03`, `core/bundle_io.py` 7-gate write, or `T-12` as new bugs.

Read scope note: raw `misora.py` and raw `core/**` at `8affb7c5` could not be fetched through the tools available here. Snippets below are therefore either quoted from the Drive copies of the prior audit reports at the same baseline, or explicitly marked `UNABLE TO FETCH <path>`. No snippet was reconstructed from memory.

## Wave 0: Test infrastructure and Tk teardown

### [SCAN-001] `destroy()` cancels `after()` jobs once, but poll loops can re-arm and the MTL executor is not shut down
- **Wave and severity:** Wave 0, High. Reachability is high in tests and on every app exit. Impact is a post-destroy Tk call, a hung interpreter, or a `Tcl_AsyncDelete` abort. Recoverability is low once Tcl panics.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:2720+` (`MisoraApp.destroy`), `misora.py:2329` (`_mtl_all_executor`)
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
        # Cancel any pending after jobs
        try:
            jobs = self.tk.call("after", "info")
        except Exception:
            jobs = []
```
- **Failure mechanism and probe:** The sweep lists pending `after` jobs once. A poll loop that is already running, such as MTL polling, eyedropper polling, or progress polling, can call `after()` again after the sweep. A worker that posts `after()` after the sweep has the same effect. The prior report also records that `destroy()` does not shut down `_mtl_all_executor`. Pending callbacks can then fire on a dead interpreter, and executor threads can keep references to Tk objects alive. `after_cancel` is the normal way to stop a pending callback before destroying a window. Probe: instrument `after()` to log caller and job id, trigger an MTL batch, call `destroy()`, then check whether any logged callback fires after destroy and whether `executor._threads` is still non-empty.

### [SCAN-002] `_on_root_destroy()` may fire for every child widget, not only for root destroy
- **Wave and severity:** Wave 0, Medium-High. Likelihood depends on whether the handler guards on `event.widget`. Impact in production is premature cancellation of search or MTL when a dialog is closed. Impact in tests is cross-test state poisoning.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:2630+` (`MisoraApp._on_root_destroy`)
- **Verbatim snippet:** `UNABLE TO FETCH misora.py:2630+`
- **Failure mechanism and probe:** Tk `<Destroy>` bindings on a toplevel fire for every child widget, not only for the toplevel itself. Bindings like `<Destroy>` fire during this process, but on toplevel widgets they propagate to all child widgets, causing multiple executions, one per child. If `_on_root_destroy` does not check `event.widget is self`, destroying any dialog, tooltip, card, or transient widget can run root teardown logic. Probe: log `event.widget` on every `_on_root_destroy` call, destroy a single `Toplevel` dialog without closing the app, and count invocations. A count greater than one, or an invocation with a child widget, confirms the bug. A guard on `event.widget` is the discriminating check.

### [SCAN-003] Tk `Variable` and interpreter references can be garbage collected from a worker thread after destroy
- **Wave and severity:** Wave 0, High. This matches the recorded monolithic `unittest discover` abort, exit `-2147483645`, with `Variable.__del__` warnings starting in `test_s8b3`. Likelihood is high in monolithic runs. Impact is a process abort, not a catchable exception.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:2720+` (`MisoraApp.destroy`), plus `tk.Variable` creations across `misora.py`
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
        # Clear cross-test state
        try:
            self._clear_notification_state()
```
- **Failure mechanism and probe:** All Tkinter objects hold a reference to the Tcl interpreter object. Garbage collection of the Tcl interpreter object occurs only after all GUI objects are garbage collected, and this may be triggered from another thread causing Tcl to panic and trigger a core dump, with `Tcl_AsyncDelete: async handler deleted by the wrong thread`. `destroy()` clears notification state in the quoted sweep, but the prior report does not show it dropping every `tk.Variable`, `PhotoImage`, or executor-held Tk reference. In tests, a second `Tk()` root plus delayed GC can then run `Variable.__del__` against a dead interpreter. Probe: in a loop, create an app, call `destroy()`, delete the app reference, call `gc.collect()` from a worker thread, and watch stderr for `Variable.__del__` and `Tcl_AsyncDelete`. Repeat with `gc.collect()` on the main thread as a control. The worker-thread run is the discriminating case.

## Wave 1: Data integrity, silent swallowing, UnityPy, XUAT, and worker races

### [SCAN-004] `_on_app_exit()` silently aborts when widget flush fails, with no user message
- **Wave and severity:** Wave 1, High. Reachability is every app exit with a pending edit. Impact is silent data-loss risk: the user clicks close, nothing happens, and may force-kill the process. Recoverability is poor because no log or dialog explains the abort.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:2585-2628` (`MisoraApp._on_app_exit`), specifically `L2620`, `L2622` per `01_ast_static_report.md`
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
            # Use flush to commit any pending widget edits before prompting
            if _flush_active_widget() == False:
                return
```
- **Failure mechanism and probe:** A flush failure returns from exit with no message. The user cannot distinguish a hung app from a deliberate abort. The AST report also flags bare `except Exception: pass` at the same exit path. Catching errors without logging or reporting them creates ghost bugs that only show up as wrong results or missing data long after the original event. Probe: stub `_flush_active_widget` to return `False`, then to raise, click app exit, and check for a dialog, a log line, and whether the app stays open. No dialog and no log confirms silent abort. The same probe applies to `_save_user_prefs` `L3100`, `_record_saved_checkpoint` `L10979`, `on_replace_all` `L15420`, `_on_apply_import` `L21800`, and `_save_document_entry`, whose bodies are `UNABLE TO FETCH`.

### [SCAN-005] JP-key cache is keyed by runtime UID only, and `clear_jp_keys` is dead, so Doc A JP can leak into Doc B
- **Wave and severity:** Wave 1, High. This is the cross-cutting form of `F-GPT-07` JP-key drift. Reachability is any doc switch or close followed by another doc with the same runtime UID. Impact is XUAT sync writing English to the wrong Japanese key, which corrupts a shared translation file. Recoverability is low because the write looks successful.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `core/xunity_sync.py:188` (`XUnitySyncManager.clear_jp_keys`), `misora.py` JP registration path
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
                if box_uid not in jp_source_cache and jp_text:
                    jp_source_cache[box_uid] = jp_text
```
- **Failure mechanism and probe:** `AGENTS.md` §3 states runtime UIDs are not serialized, so UIDs restart per document. The guard above means the first registration wins for a UID. If `clear_jp_keys` is never called on close or doc switch, Doc B box UID 5 inherits Doc A box UID 5 JP. The stable lock key `compute_stable_lock_key(box_ordinal, sha256(original_jp_text))` then uses the wrong JP. Probe: open Doc A, register JP `A` for UID 5, close or switch to Doc B with JP `B` for UID 5, call `get_jp_key(5)`, and check whether it returns `A`. If it returns `A`, the leak is confirmed. Check `close_file` and doc-switch paths for any call to `clear_jp_keys` or `unregister_jp_keys`.

### [SCAN-006] Clone and insert can share a UID or register English as the JP key
- **Wave and severity:** Wave 1, Medium. Reachability is clone, insert, and paste of a box. Impact is XUAT sync to the wrong key or no key, plus stable-lock drift. Recoverability is medium if the user notices the sync miss, low if the write goes to the wrong key.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `core/story_ast.py:942+` (`StoryDocument.clone_boxes`), `misora.py` clone and insert paths
- **Verbatim snippet:** `UNABLE TO FETCH core/story_ast.py:942+`
- **Failure mechanism and probe:** Two failure branches exist. If clone preserves the source UID, two boxes share one UID, and the `if box_uid not in` guard in SCAN-005 makes the clone inherit the source JP even after its text diverges. If clone gets a fresh UID but registration uses the current edited English text as `jp_text`, then the JP key is English, not Japanese, and XUAT lookup fails silently. Probe: clone a box, edit the clone English, inspect `jp_source_cache` for source UID versus clone UID, then run an XUAT sync for the clone and check which key was written. A shared UID or an English JP key confirms the branch.

### [SCAN-007] XUAT index build failure is swallowed, and duplicate keys, BOM, CRLF, and empty values are unproven
- **Wave and severity:** Wave 1, Medium. Reachability is any XUAT file with a duplicate key, a BOM, CRLF endings, or an empty value. Impact is a sync that looks successful but writes to the wrong duplicate, drops BOM, flips line endings, or skips an empty value. Recoverability is medium for line-ending churn, low for a wrong-duplicate write.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py` XUAT index rebuild path, `core/xunity_sync.py` `find_and_update` and `batch_sync`, `core/xuat_index.py` `duplicate_keys`
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
        try:
            self._xuat_index = build_xuat_index(self._resolve_xuat_text_roots())
        except Exception:
            pass
```
- **Failure mechanism and probe:** If index build fails, the app keeps a stale or empty index and proceeds. For duplicates, if `find_and_update` patches only the first duplicate while the game reads the last, the user sees no change. For BOM and CRLF, if the writer uses default UTF-8 and `\n`, the BOM disappears and every line shows as changed. For an empty value, `key=` can be treated as missing and skipped, so a deliberate clearing never lands. Probe: craft one XUAT file with BOM plus CRLF, the same JP key twice with different English, and one `key=` empty value. Run `find_and_update` on the duplicate key and on the empty key, then check raw bytes for BOM, CRLF, both duplicates, and the empty value. Any single-duplicate update, BOM loss, CRLF flip, or skipped empty value confirms the edge.

### [SCAN-008] `_apply_delta` and `_restore_bundle_atomic` swallow errors, so model, journal, and disk can diverge
- **Wave and severity:** Wave 1, High. Reachability is any delta application or bundle restore that hits an I/O or codec error. Impact is a partially applied edit with an unrecorded journal entry, so undo restores the wrong state and save can persist a partial edit. Recoverability is low because the failure leaves no trace.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:15684`, `15966`, `15999`, `16032` (`_apply_delta`), `misora.py:15665`, `15673` (`_restore_bundle_atomic`), `misora.py:16337` (`close_file`)
- **Verbatim snippet:** `UNABLE TO FETCH misora.py:15665+`, `UNABLE TO FETCH misora.py:15684+`
- **Failure mechanism and probe:** The AST report flags these sites as `except Exception: pass`. If a delta mutates the model in steps and fails midway, the model is partially mutated but the journal may not record the operation, so `is_dirty`, undo depth, and model state disagree. If restore fails, the caller can report success while the file on disk is unchanged. Probe: inject a fault into one delta step, such as a mock that raises on the second record write, apply undo and redo, then compare model bytes, journal depth, and `is_dirty`. A mismatch confirms divergence. The same fault-injection probe applies to `_on_apply_import` `L21800` and `_save_document_entry`.

### [SCAN-009] Late worker callbacks can land on the wrong document or on a destroyed root
- **Wave and severity:** Wave 1, Medium. Reachability is any long XUAT index rebuild, project search, or MTL batch followed by a quick doc switch or close. Impact is MTL or search results applied to the wrong doc, or a Tk call after destroy. Recoverability is medium if results are only display, high if they mutate the model.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py` XUAT index rebuild, search queue, and MTL batch paths, `misora.py:2329` (`_mtl_all_executor`)
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
        self._mtl_all_executor = ThreadPoolExecutor(
            max_workers=4, thread_name_prefix="mtl-all")
```
- **Failure mechanism and probe:** Workers must capture UI-thread snapshots and marshal results to the UI, per `AGENTS.md` §6. Prior MTL tests cover stale-identity guards for MTL, but the prior reports do not show the same generation or `current_file_path` guard for the XUAT index rebuild or the search worker. If a callback does not check generation, it can apply stale results to the new doc. Probe: start a slow XUAT index rebuild or project search, switch docs mid-flight, then check whether results land on the new doc, are discarded, or raise after destroy. A result on the new doc confirms a missing generation check.

### [SCAN-010] `Box.__deepcopy__` and multi-segment clone may share mutable segment state
- **Wave and severity:** Wave 1, Medium. Reachability is clone, undo, and snapshot of a multi-segment box. Impact is editing a clone mutating the source, or undo of a clone edit also undoing the source. Recoverability is low once the shared mutation is saved.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `core/story_ast.py:317` (`Box.__deepcopy__`), `core/story_ast.py:942+` (`StoryDocument.clone_boxes`), `core/story_ast.py:267` (`BoxSnapshot.from_box`)
- **Verbatim snippet:** `UNABLE TO FETCH core/story_ast.py:317+`
- **Failure mechanism and probe:** A shallow copy creates a new outer object but shares inner objects, so editing a nested list can affect the source. `AGENTS.md` §3 explicitly warns not to break `Box.__deepcopy__`, which suggests this is a known fragile area. If `__deepcopy__` shallow-copies `seg_texts` or shares `Seg.record` references, clone and snapshot alias the same records. Probe: take a multi-segment box, clone it, mutate `clone.seg_texts[0]`, then check whether source `seg_texts[0]` changed and whether `clone.segs[0].record is source.segs[0].record`. Either shared mutation confirms aliasing.

## Wave 2: UI and lifecycle bugs

### [SCAN-011] `T-03` orphans are not explained by single-step unhighlight alone, pool-card recycling or focus highlight is the missing path
- **Wave and severity:** Wave 2, High. `T-03` is `CONFIRMED` in `OPEN_ISSUES.md` with 8 Windows reproductions. Impact is a misleading active-box indicator in All Script, which can cause edits to the wrong box. Recoverability is medium because switching views clears the orphans, but the user cannot trust the highlight in between.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:12087` (`_set_as_active_card`), `misora.py` `_bind_as_pool_card`, `_layout_as_visible_cards`, `_apply_as_card_visual_state`, `_patch_as_visible_card_header`
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
    def _set_as_active_card(self, old_idx, new_idx, force=False):
        if old_idx == new_idx and not force:
            return
        if self._active_card is not None:
            self._apply_as_card_visual_state(self._active_card, self._active_card_idx, False)
```
- **Failure mechanism and probe:** Sequential Next or Prev through `_set_as_active_card` should unhighlight the previous card on every step, so orphans should not accumulate from this function alone. Yet `OPEN_ISSUES.md` Repro 6 and 7 show clicking `#003` then `#006` turns only the immediately-previous active `#003` white while earlier orphans remain purple. Repro 8 is stronger: shortcuts navigate `#006` to `#010` purple with Pin OFF and Select Box OFF while the checkbox stays empty, which rules out `_selected_boxes` corruption as the sole cause. The missing path must highlight without going through `_set_as_active_card`, or must rebind a previously-highlighted pool card to a new slot without resetting visual state. In virtualized lists, recycling reuses containers instead of creating new ones, and failing to reset state completely is the frequent recycling bug. Candidate missing paths are `_bind_as_pool_card` rebind, focus-in highlight, `_patch_as_visible_card_header`, and `_refresh_as_visible_selection_slots`. Probe: log every call to `_apply_as_card_visual_state` with caller, card object id, bound box idx, and active flag, plus every `_bind_as_pool_card` rebind. Reproduce Repro 6. If an orphan highlight comes from bind, focus, or header patch rather than `_set_as_active_card`, the pool or focus path is confirmed. Also log `on_next_box`, `on_prev_box`, and `_focus_continuous_box` to check whether Next and Prev in All Script go through the All Script path or through a Dialogue-only focus path that updates `current_box_idx` without updating cards.

### [SCAN-012] Five remaining `winfo_ismapped()` calls keep the `T-01` failure class alive
- **Wave and severity:** Wave 2, Medium. Reachability is any of the five sites running while root is withdrawn, such as startup, splash, `_deferred_restore()`, or a withdrawn test root. Impact is dual-pack, skipped layout, or a wrong visibility decision. Recoverability is medium because a later layout pass can mask it.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:10778`, `13756`, `13767`, `13770`, `23597`
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` as the `T-01` pattern example, not as one of the five remaining bodies:**
```python
                    if gd_scroll_wrap.winfo_ismapped():
                        gd_scroll_wrap.pack_forget()
```
- **Failure mechanism and probe:** `winfo_ismapped()` returns 1 if the window is currently mapped, 0 otherwise. `winfo_manager()` returns the geometry manager currently responsible, or an empty string if unmanaged. When root is withdrawn, `winfo_ismapped()` returns 0 even for a pack-managed widget, while `winfo_manager()` still returns `pack`. `T-01` was fixed by switching 8 checks to `winfo_manager()`. The five remaining sites use the same call, so they can make the same wrong hidden decision. Probe: withdraw root, call each of the five site functions, and compare `winfo_ismapped()` versus `winfo_manager()` for the widget each site checks. Any site where `winfo_ismapped()` is 0 while `winfo_manager()` is `pack` confirms the `T-01` class remains. Bodies for the five sites are `UNABLE TO FETCH`, so this finding does not claim which widget each site checks.

### [SCAN-013] `T-08a` open sub-item: `sanitize_window_geometry` uses primary-screen size, not the work area of the target monitor
- **Wave and severity:** Wave 2, Medium. Reachability is startup restore on multi-monitor, negative-x left monitor, or a disconnected monitor. Impact is a main window restored off-screen or with its title bar clipped, so the user cannot drag it. Recoverability is low without Alt-Space or a config reset.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py:734` (`sanitize_window_geometry`), `misora.py` `_deferred_restore()`
- **Verbatim snippet, quoted from `04_priority_watch_audit.md` at the same baseline:**
```python
                # after(0) so it runs after the deferred restore
                root.after(0, self._deferred_restore)
```
- **Failure mechanism and probe:** The symbol index signature for `sanitize_window_geometry` is `(geom_str, screen_w, screen_h)`, which is a single-screen model. On multi-screen setups, coordinates may be negative, and a window on a second screen to the left has negative coordinates relative to the main screen. If `_deferred_restore()` passes primary-screen width and height, a geometry of `+-1920+100` can be clamped to the primary monitor, moving the window, while a geometry of `+100+-50` can leave the title bar above the work area. The `T-08a` tooltip fix used `_get_work_area()` with monitor-aware clamping, but the main-window restore path is the preserved open sub-item. Probe: feed `sanitize_window_geometry` with `+-1920+100`, `+3000+100`, and `+100+-50`, and check whether output stays on a real monitor and keeps the title bar inside the work area. Also check whether `_deferred_restore()` applies geometry before or after `deiconify()`, because ordering changes whether Tk re-clamps. The `_deferred_restore()` body is `UNABLE TO FETCH`.

### [SCAN-014] `T-08b` snap-half clipping and Next/Prev dispatch are unproven, not just responsive layout
- **Wave and severity:** Wave 2, Medium. Reachability is any snapped half-screen window near 960px width. Impact is Save and Revert clipped or unreachable, plus possible `T-03` interaction if Next and Prev use the wrong view path. Recoverability is medium by unsnapping, low if the user does not notice the clipped controls.
- **Evidence label:** `REPORTED + NEEDS-REPRO`
- **Location:** `misora.py` ribbon layout, `on_next_box`, `on_prev_box`, `_focus_continuous_box`
- **Verbatim snippet:** `UNABLE TO FETCH misora.py` ribbon layout and `UNABLE TO FETCH misora.py` Next/Prev dispatch bodies
- **Failure mechanism and probe:** Two branches need separate probes. For layout, if ribbon grid weights or fixed pixel widths sum above 960, Save and Revert are clipped rather than wrapped, and no breakpoint fixes it. Probe: set geometry to `960x540`, measure ribbon `winfo_reqwidth()` versus window width, and check whether Save and Revert are visible and clickable. For dispatch, if Next and Prev in All Script call a Dialogue-only `_focus_continuous_box`, they update `current_box_idx` without updating All Script cards, which feeds SCAN-011. Probe: in All Script, press Alt+Right, log whether `_set_as_active_card` fires and whether `_as_active_card` matches `current_box_idx`. A mismatch confirms the dispatch branch.

## Wave 3: Dead code, conservative Opsi b

### [SCAN-015] Twelve `UNVERIFIED-DEAD` methods remain unverified, no upgrade to `VERIFIED-UNREFERENCED` is justified
- **Wave and severity:** Wave 3, Medium for the group, High for the two bug-prone half-refactor pairs. No method in this group is proven live, and none is proven safe to delete. Impact ranges from harmless dead code to a half-refactor where the live path duplicates dead logic and can drift.
- **Evidence label:** `UNVERIFIED-DEAD` for all twelve, not `VERIFIED-UNREFERENCED`
- **Location:** `core/xuat_cleanup.py:110`, `core/font_manager.py:223`, `core/xunity_sync.py:188`, `misora.py:1626`, `10632`, `10640`, `10681`, `10689`, `12514`, `16906`, `20768`, `21424`
- **Verbatim snippet:** `UNABLE TO FETCH` bodies for all twelve methods
- **Failure mechanism, probe, and per-method assessment:**

| Method | Assessment |
| --- | --- |
| `core/xuat_cleanup.py:110` `CleanupAnalysis.selected_candidates` | Harmless dead if truly uncalled, small and side-effect free. Bug-prone if dialog reimplements selection elsewhere and the two selection rules drift. |
| `core/font_manager.py:223` `FontManager.resolve_font_family` | Bug-prone duplicate. Symbol index shows `resolve_font_parts` at `L171` and `resolve_font_family` at `L223` with the same signature shape. A fix in one can leave the other stale and misleading. |
| `core/xunity_sync.py:188` `XUnitySyncManager.clear_jp_keys` | Bug-prone missing invalidation, see SCAN-005. Dead here does not mean harmless, it means cache invalidation may be missing. |
| `misora.py:1626` `_ReplaceRowProxy.winfo_viewable` | Bug-prone `T-01` class. If any caller uses this proxy instead of `winfo_manager()`, it can make the same withdrawn-root mistake. |
| `misora.py:10632` `_copy_single_card_dialogue` | Bug-prone shortcut duplication. If the unified commit path superseded it, the dead path can mislead a future fix to patch the wrong copy path. |
| `misora.py:10640` `_card_shortcut_wrap` | Bug-prone shortcut duplication. Same drift risk as above. |
| `misora.py:10681` `_on_cont_mousewheel` | Bug-prone half-refactor. If continuous-view wheel handling moved elsewhere, the dead handler suggests two wheel paths. |
| `misora.py:10689` `_resize_cont_canvas` | Bug-prone half-refactor. Same resize-path duplication risk. |
| `misora.py:12514` `_nearest_continuous_box_to_index` | Bug-prone hit-test drift. If click-to-box uses a different path, the dead utility may hold the correct logic that the live path duplicates incorrectly. |
| `misora.py:16906` `on_open_bepinex_folder` | Harmless but misleading. Public handler with no visible menu wiring. Stale `BepInEx` folder logic can confuse `T-05` Game Folder work. |
| `misora.py:20768` `ImportFromXUATDialog._build_section_header` | Bug-prone half-refactor. If headers are built inline elsewhere, header styling can diverge. |
| `misora.py:21424` `_select_candidate` | Bug-prone half-refactor. Symbol index shows `_select_section_candidate` nearby. If only the section variant is wired, box candidates may be unselectable. Probe by clicking a box candidate in the Import dialog and logging which handler fires. |

- **Why no upgrade:** Dynamic dispatch can hide a call. Functions called via `getattr()`, decorators, or reflection can appear unused when they are actually essential, and code invoked only via tests or runtime configuration may be reported as unused. `Vulture` also warns that code only called implicitly may be reported as unused. Probe that must run before any upgrade: `python -m vulture misora.py core/`, `ruff`, `grep -rn "selected_candidates\|resolve_font_family\|clear_jp_keys\|winfo_viewable\|_copy_single_card_dialogue\|_card_shortcut_wrap\|_on_cont_mousewheel\|_resize_cont_canvas\|_nearest_continuous_box_to_index\|on_open_bepinex_folder\|_build_section_header\|_select_candidate" --include="*.py" .`, plus a coverage run that opens the Import dialog, scrolls continuous view, and exercises the replace row proxy. A zero-hit grep plus zero coverage is the minimum bar for `VERIFIED-UNREFERENCED`. That bar was not met here.

### [SCAN-016] Public top-level function check is incomplete, no public function can be upgraded
- **Wave and severity:** Wave 3, Low. This is a coverage gap, not evidence of deadness. Impact is false-positive deletion risk if a public API is removed.
- **Evidence label:** `UNVERIFIED-DEAD` is not claimed for any public function, coverage gap only
- **Location:** `misora.py` public top-level functions, `core/*` public functions
- **Verbatim snippet:** `UNABLE TO FETCH` grep and call-graph for public top-level functions
- **Failure mechanism and probe:** The local AST script skipped public top-level functions, per the task brief, so they were never checked. Symbol index at the older revision lists candidates such as `create_tooltip`, `sanitize_window_geometry`, `write_atomic_utf8`, `make_collision_resistant_backup_path`, and `wcag_*` helpers, but existence does not prove deadness. Probe: for each public name, run `grep -rn "<name>" --include="*.py" .`, check `__all__`, `__init__.py` exports, `tests/**`, and `misora.bat` or external entry points. A function with zero hits across source, tests, docs, and entry points, plus zero coverage, is the minimum bar for `UNVERIFIED-DEAD`. Do not upgrade any public function on AST token count alone.

## Summary table

| ID | Wave | Severity | Evidence | Location |
| --- | --- | --- | --- | --- |
| SCAN-001 | Wave 0 | High | REPORTED + NEEDS-REPRO | `misora.py:2720+`, `misora.py:2329` |
| SCAN-002 | Wave 0 | Medium-High | REPORTED + NEEDS-REPRO | `misora.py:2630+` |
| SCAN-003 | Wave 0 | High | REPORTED + NEEDS-REPRO | `misora.py:2720+` |
| SCAN-004 | Wave 1 | High | REPORTED + NEEDS-REPRO | `misora.py:2585-2628` |
| SCAN-005 | Wave 1 | High | REPORTED + NEEDS-REPRO | `core/xunity_sync.py:188` |
| SCAN-006 | Wave 1 | Medium | REPORTED + NEEDS-REPRO | `core/story_ast.py:942+` |
| SCAN-007 | Wave 1 | Medium | REPORTED + NEEDS-REPRO | `core/xunity_sync.py`, `core/xuat_index.py` |
| SCAN-008 | Wave 1 | High | REPORTED + NEEDS-REPRO | `misora.py:15665+`, `15684+` |
| SCAN-009 | Wave 1 | Medium | REPORTED + NEEDS-REPRO | `misora.py` worker paths |
| SCAN-010 | Wave 1 | Medium | REPORTED + NEEDS-REPRO | `core/story_ast.py:317`, `942+` |
| SCAN-011 | Wave 2 | High | REPORTED + NEEDS-REPRO | `misora.py:12087` |
| SCAN-012 | Wave 2 | Medium | REPORTED + NEEDS-REPRO | `misora.py:10778`, `13756`, `13767`, `13770`, `23597` |
| SCAN-013 | Wave 2 | Medium | REPORTED + NEEDS-REPRO | `misora.py:734` |
| SCAN-014 | Wave 2 | Medium | REPORTED + NEEDS-REPRO | `misora.py` ribbon and Next/Prev |
| SCAN-015 | Wave 3 | Medium, High for half-refactors | UNVERIFIED-DEAD | Twelve methods listed above |
| SCAN-016 | Wave 3 | Low | Coverage gap | `misora.py` and `core/*` public top-level |

## Verification Boundary

**Read in this turn:** `audit_post_t04/00_AUDIT_SUMMARY.md`, `01_ast_static_report.md`, `04_priority_watch_audit.md` via Drive; `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md` via Drive; `docs/architecture/MISORA_SYMBOL_INDEX.md` via Drive, with the caveat that the Drive copy is indexed at `02de57f148747d9dbf71574e0748fa66c80a8925`, not at `8affb7c5`, so its line numbers are a cross-check only. External Tk, `Tcl_AsyncDelete`, `after_cancel`, `winfo`, `except pass`, copy, recycling, and dead-code sources were read via web search.

**Not read:** Raw `misora.py` at `8affb7c5` in full; raw `core/bundle_io.py`, `core/story_ast.py`, `core/xunity_sync.py`, `core/xuat_cleanup.py`, `core/font_manager.py`, `core/xuat_index.py`, `core/undo_journal.py`; raw `tests/**`; `docs/archive/**` per the task rule. Every location in that set above is therefore marked `UNABLE TO FETCH` for its body, or quoted from a prior report at the same baseline.

**Fetch attempts that failed:** GitHub repo page rendered only README, not code files. GitHub API and Drive file URLs returned no cached copy. Drive `.py` files, including `misora_parts` splits, are exposed as metadata only and `gdocs_read` rejects them as non-Docs. No raw file was reconstructed to fill those gaps.

**Next safe action:** Run the probes in SCAN-002, SCAN-005, SCAN-011, and SCAN-015 first. Those four probes discriminate the highest-risk claims with the smallest reproduction cost, and each has a clear pass or fail signal.

