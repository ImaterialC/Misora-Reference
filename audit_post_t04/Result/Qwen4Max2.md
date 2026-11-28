# Misora Story Editor Stabilization Audit

**Source:** Qwen  
**Date:** 11/29/2026, 4:18:46 AM  
**Link:** [https://chat.qwen.ai/c/4b98d4ee-98c4-410f-9c96-17f5401afdba](https://chat.qwen.ai/c/4b98d4ee-98c4-410f-9c96-17f5401afdba)  
**Method:** API  

## Prompt:
# MISORA: STORY EDITOR — POST-T-04 READ-ONLY STABILIZATION, BUG & DEAD-CODE AUDIT

You are performing a strictly **READ-ONLY** technical audit of **Misora: Story Editor** (`v1.4.15`) during a **Stabilization, Reliability & Technical Debt Audit** phase (feature freeze: do NOT propose new features or UI redesigns).

## 1. Single Pinned Baseline & Reference Artifacts (MANDATORY)
- Editor Repo: https://github.com/ImaterialC/Misora-Editor (`main` @ HEAD **`8affb7c53b6af6047ace423c7e4d830a978eb644`**)
  * Product version: `1.4.15`; `MISORA_SYMBOL_INDEX.md --check`: `CHECK PASS`; `516` tests (`473 PASS + 35 SKIP + 6 FAIL + 2 ERROR`).
- Reference Repo: https://github.com/ImaterialC/Misora-Reference (`main`, folder `audit_post_t04/`)
  * Already completed local AST + Priority Watch reports are in `audit_post_t04/00_AUDIT_SUMMARY.md`, `01_ast_static_report.md`, and `04_priority_watch_audit.md` (note: `ruff` and `vulture` were not installed locally, so if you have access to static analysis tools or deep code reading, focus on gaps not yet covered).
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

if you have trouble of mapping misora.py
there is a split part and mapping on
https://github.com/ImaterialC/Misora-Reference/tree/main/references/misora_parts
https://github.com/ImaterialC/Misora-Reference/blob/main/references/misora_parts/00_INDEX_misora.md

## Response:
I'll start by establishing ground truth: fetching the pinned baseline files directly. Let me first test whether the sandbox has network access to GitHub raw content at the pinned commit.

The sandbox has no direct network access, so I'll ground everything through the web extractor against raw files at the pinned commit, then compute exact line numbers locally.

# MISORA: STORY EDITOR — POST‑T‑04 READ‑ONLY STABILIZATION, BUG & DEAD‑CODE AUDIT

**Baseline inspected:** `ImaterialC/Misora-Editor` `main` @ `8affb7c53b6af6047ace423c7e4d830a978eb644` · product `1.4.15` · `misora.py` = 24,004 lines, SHA‑256 `cae07e6eef413949…` (matches the split‑part headers and the symbol‑index fingerprint).
**Mode:** strictly read‑only. No edits, no test execution, no `ruff`/`vulture` run. All snippets below are verbatim from the pinned source (fetched via the `Misora-Reference/references/misora_parts` splits + raw `core/**` + raw docs/tests).

**Grounding notes (read first):**
- Mandatory docs read: `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md`, `docs/architecture/MISORA_SYMBOL_INDEX.md`. `docs/archive/` **not** loaded.
- The symbol index's *Indexed Source Revision* field says `02de57f1…` (the T‑04 commit), **but** its per‑file SHA‑256 for `misora.py` is `cae07e6eef413949…`, identical to the pinned `8affb7c5` content. `8affb7c5` did not change `misora.py`; the index is content‑current (consistent with the reported `--check: CHECK PASS`). Line numbers cited use the AST `def` line (for `@staticmethod` the part‑SYMS header lists the decorator line, i.e. −1; I use the index/`def` line).
- The web extractor strips backslash literals and collapses double blank lines. Snippets chosen below contain **no backslash literals**; absolute `core/**` line numbers were cross‑checked against the AST report + symbol index rather than a byte‑exact sandbox recount. This is disclosed in the Verification Boundary.
- Already‑verified items (F‑GPT‑03 exit/close, `bundle_io` 7‑gate, T‑12 waiver, AST 0‑duplicate/0‑unreachable/0‑mutable‑default) are **not** re‑reported.

---

## WAVE 0 — Test Infrastructure & Tk Teardown

### [SCAN-001] `destroy()` leaves daemon MTL workers unjoined and retains the app via `sys.excepthook`; cross‑test GC of Tk Variables drives `Variable.__del__` / `Tcl_AsyncDelete`
- **Wave & Severity:** Wave 0 — **P2** (reliability of monolithic `unittest discover`; *not* a proven production crash). Impact: hard process abort (`exit -2147483645`) mid‑suite; likelihood: intermittent, GC‑timing dependent; reachability: only multi‑root test runs (split runs clean per `PROJECT_STATE`); recoverability: re‑run split suites.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` · Lifecycle `ACTIVE` (watch).
- **Location:** `misora.py:2567-2574` (`_install_exception_hooks`), `misora.py:2720-2881` (`destroy`), `misora.py:18119-18139` (`_cancel_mtl_all_batch`), `misora.py:18500` (MTL dispatcher daemon).
- **Verbatim snippet (retention root):**
```python
            self.logger.exception("Unhandled Python exception:", exc_value)

        sys.excepthook = _sys_excepthook
```
- **Failure mechanism:** `MisoraApp.__init__` creates 80+ `tk.*Var(master=self)`. `destroy()` cancels `after` jobs and joins **only** `_xuat_index_thread` (`join(timeout=1.0)`); it never joins the MTL dispatcher (`MisoraMTLDispatcher`, daemon, L18500) or the 5 other daemon workers, and `_cancel_mtl_all_batch` shuts the executor with `wait=False, cancel_futures=True` (non‑blocking). It also never clears the Tk Variables. Meanwhile `_install_exception_hooks` stores a closure capturing `self` into the **global** `sys.excepthook`, keeping the destroyed‑but‑not‑collected app (and its Variables) alive across tests until the *next* test replaces the hook. Grounded against stdlib `tkinter`: `Variable.__del__` calls `self._tk.call("info","exists",…)` / `globalunsetvar` / `deletecommand`, and `Tk.destroy()` does **not** null `self.tk` or the Variables. When a still‑alive daemon worker holds the last reference and GC runs on that worker thread, `__del__` touches Tcl off the creating thread → `RuntimeError: main thread is not in main loop` (the observed `test_s8b3` warnings) and, if the `Tk` object itself is deallocated there, cross‑thread `Tcl_DeleteInterp` → `Tcl_AsyncDelete` abort.
- **Minimal verification probe (no fix):** run `python -m unittest discover -s tests -p "test_s8b*.py" -v` in one process with `PYTHONFAULTHANDLER=1`; confirm the abort follows `Variable.__del__` warnings. Then prove retention: after `app.destroy()` in a test, assert `sys.excepthook.__closure__` still references the app cell, and that `threading.enumerate()` still lists `MisoraMTLDispatcher`/worker threads. A controlled repro: start a Translate‑All batch, `destroy()` immediately, force `gc.collect()` on a worker thread → observe the fault. (Read‑only audit: probe specified, not executed.)

---

## WAVE 1 — Data Integrity, Silent Swallowing, UnityPy & XUAT Edge Cases

### [SCAN-002] `on_replace_all` candidate‑scan loop silently drops unreadable/corrupt files (`except Exception: pass`)
- **Wave & Severity:** Wave 1 — **P2/P3**. Impact: multi‑file Replace All under‑reports scope (a corrupt/inaccessible bundle or undecodable `.txt` is skipped with no warning), so the user confirms a replacement believing it covers fewer files than intended; likelihood: moderate on real mod folders with mixed encodings; reachability: Ctrl+H → Replace All (project/folder scope); recoverability: backups exist per modified file, but skipped files are invisible.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` · `ACTIVE`.
- **Location:** `misora.py:15415-15420` (`on_replace_all`, candidate counting loop).
- **Verbatim snippet:**
```python
                        c = len(matcher(decoded.text))
                        if c > 0:
                            matching_files[cf] = c
                            total_matches += c
                except Exception:
                    pass
```
- **Failure mechanism:** the *scan* phase swallows every per‑file error (contrast: the later *write* phase logs via `self.logger.error`). A file that fails `load_bundle_story`/`read_text_file_strictly` simply never enters `matching_files`; the confirmation dialog and final toast report only the survivors. No `skipped` list is surfaced (unlike the search worker, which reports skipped paths).
- **Probe:** place one valid `.txt` with a match plus one truncated/corrupt `.unity3d` in the scope folder; run Replace All; assert the corrupt file is absent from both the confirmation count and any warning, while a direct `load_bundle_story` on it raises.

### [SCAN-003] `execute_cleanup` reports a file as “rolled back” even when the rollback restore itself fails (`except Exception: pass`)
- **Wave & Severity:** Wave 1 — **P2 (low likelihood)**. Impact: a source XUAT file could be left modified/partial while `CleanupReport.rolled_back_files` claims it was preserved; the restore failure is hidden (only the *original* exception is recorded). Likelihood: low (requires `os.replace`/write failure during rollback, e.g. AV lock); reachability: Tools → XUAT Archiving → Archive & Clean; recoverability: safety backup usually exists, but the report misleads recovery.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` · `ACTIVE`.
- **Location:** `core/xuat_cleanup.py:~1020-1026` (`execute_cleanup`, per‑file transaction except branch; AST‑flagged L1025).
- **Verbatim snippet:**
```python
            try:
                lp_src = _to_long_path(src_path)
                if not lp_src.exists() or lp_src.read_bytes() != orig_bytes:
                    _atomic_write_verified_bytes(src_path, orig_bytes)
            except Exception:
                pass
            report.rolled_back_files.append(src_path)
```
- **Failure mechanism:** if `_atomic_write_verified_bytes(src_path, orig_bytes)` raises, the inner `pass` discards it; the file is appended to `rolled_back_files` regardless of actual on‑disk state.
- **Probe:** monkeypatch `_atomic_write_verified_bytes` to raise on the restore call; assert `report.rolled_back_files` contains the path while the file bytes ≠ `orig_bytes`, and no error entry reflects the restore failure.

### [SCAN-004] `_record_saved_checkpoint` swallows fingerprint failures → dirty flag can stick after undo‑to‑saved
- **Wave & Severity:** Wave 1 — **P3**. Impact: if `doc.to_v2_text()` raises at save/open, no baseline is stored; `_evaluate_checkpoints_for_op` then “leaves dirty as‑is” and never clears it on undo back to the saved state. Cosmetic/state‑hygiene, no data loss; recoverable by re‑save.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` · `ACTIVE`.
- **Location:** `misora.py:10972-10979` (`_record_saved_checkpoint`).
- **Verbatim snippet:**
```python
            self._saved_state_checkpoints[key] = hashlib.sha256(
                content.encode("utf-8", errors="replace")
            ).hexdigest()
        except Exception:
            pass
```
- **Probe:** force `to_v2_text` to raise during `on_save`; assert `_saved_state_checkpoints` lacks the key and that a subsequent undo to the saved revision leaves `is_dirty == True`.

### [SCAN-005] Triage correction — several AST‑flagged “critical‑path `except: pass`” are benign guards, NOT silent data loss
- **Wave & Severity:** Wave 1 — **Informational (downgrade)**. Prevents mis‑prioritization.
- **Evidence:** `SOURCE-OBSERVED` · `ACTIVE`.
- **Locations & verbatim proof:**
  - `misora.py:3100` (`_save_user_prefs`): the `pass` is inside the `DPAPISecurityError` handler’s toast guard; real save failures are logged (`except Exception as e: self.logger.error(...)`). Snippet:
```python
        except DPAPISecurityError as sec_err:
            self.logger.error("UI / Theme / Config", f"DPAPI security failure: {sec_err}. Preferences save aborted to prevent secret leakage.")
```
  - `misora.py:16337` (`close_file`): `try: self.title(self._build_window_title()) except Exception: pass` — title‑refresh guard only.
  - `misora.py:21800` (`_on_apply_import`): the `pass` guards closing an existing cleanup dialog; the import transaction itself has full rollback + `logger.exception` + `messagebox.showerror`.
  - `misora.py:15665,15673` (`_restore_bundle_atomic`): `pass` is on `tmp_path.unlink()` cleanup **before re‑raise**; the actual error propagates.
  - `misora.py:15684,16032` (`_apply_delta`): caret capture/restore guards.
- **Mechanism/probe:** none required — these do not swallow save/restore errors; verify by reading the surrounding `raise`/`logger` calls (done).

### [SCAN-006] XUAT JP‑key hygiene on box replace via `on_box_paste` (stale `sync_manager` cache entry)
- **Wave & Severity:** Wave 1 — **P3 (hygiene)**. Impact: slow unbounded growth of `jp_source_cache` across many Paste‑Replace operations in a long session; no key drift (the new UID is registered with the preserved JP). Likelihood: high frequency, tiny per‑op cost; recoverable on close (`_prune_document_caches` unregisters).
- **Evidence:** `SOURCE-OBSERVED` · `ACTIVE`.
- **Location:** `misora.py:~11520-11526` (`on_box_paste`, replace path) vs `misora.py:15790-15796` (`_apply_delta`, which *does* unregister).
- **Verbatim snippet (paste path registers new UID but never unregisters old):**
```python
                if old_uid in self._original_jp_by_uid:
                    jp_val = self._original_jp_by_uid.pop(old_uid)
                    self._original_jp_by_uid[new_uid] = jp_val
                    if hasattr(self, "sync_manager") and self.sync_manager is not None:
                        self.sync_manager.register_jp_key(new_uid, jp_val)
```
- **Probe:** repeat Paste‑Replace on one box N times; assert `len(sync_manager.jp_source_cache)` grows by N while `_original_jp_by_uid` stays bounded.
- **Related coverage (verified‑mitigated, no new finding):** late worker callbacks are guarded — `_poll_mtl_queue` (5 identity guards: doc_id/path/uid/src_hash/seq/lock), `_poll_mtl_drawer_queue` (doc_id/path/openness/batch_gen/uid/hash/seq), `_poll_xuat_index_queue` (seq), `XuatCleanupDialog._poll_scan_queue` (gen + `winfo_exists`). Insert/clone JP keys use the `clean_text` fallback and are self‑consistent across save→reopen (re‑registered from disk). **Not audited (boundary):** `core/story_ast.py` unknown‑command preservation in `to_binary`, multi‑segment `inject_box` internals, and `text_encoding` mixed‑EOL edge — see Boundary.

---

## WAVE 2 — UI & Lifecycle Bugs

### [SCAN-007] T‑03 ROOT CAUSE (confirmed in source): navigation mutates `current_box_idx` *before* `_focus_continuous_box` computes `old_idx`, so `_set_as_active_card` never unhighlights the previous card → orphaned purple
- **Wave & Severity:** Wave 2 — **P2** (confirmed UI defect, matches all 4 Windows reproductions). Impact: stale purple “active” cards accumulate in All Script; likelihood: every shortcut/speaker jump in continuous view; reachability: Alt+←/→, ↑/↓ at editor edges, speaker dropdown jump, pinned‑speaker nav; recoverability: switching Dialogue↔All Script force‑rebinds and clears.
- **Evidence:** `SOURCE-OBSERVED` (root cause) + `CONFIRMED` (symptom per OPEN_ISSUES) · `ACTIVE`.
- **Locations:** `misora.py:13409-13412` (`on_next_box`), `misora.py:7016-7019` (`_jump_to_speaker`), `misora.py:12459` (`_focus_continuous_box` `old_idx`), `misora.py:12094-12097` (`_set_as_active_card` guard). Same pattern in `on_prev_box` (13369) and `_navigate_pinned_speaker` (13331).
- **Verbatim snippets:**
```python
        if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
            self.current_box_idx += 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
```
```python
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
```
```python
        if old_idx is not None and old_idx >= 0 and old_idx != new_idx:
            old_card = vis_cards.get(old_idx)
            if old_card is not None and old_card.winfo_exists() and old_card.bound_box_idx == old_idx:
                self._apply_as_card_visual_state(old_card, False)
```
- **Failure mechanism:** `on_next_box` does `self.current_box_idx += 1` **then** calls `_focus_continuous_box(self.current_box_idx)`. Inside, `old_idx = … self.current_box_idx` reads the *already‑incremented* value, so `old_idx == new_idx`; the `old_idx != new_idx` guard fails and the previously‑active card keeps `highlight_bg`. `_jump_to_speaker` sets `self.current_box_idx = next_idx` before `_focus_continuous_box(next_idx)` — identical defect. Clicking a card (`_on_as_card_click`) computes `old_idx` correctly, so it clears only the *immediately* previous active card, leaving earlier orphans (exactly Repro 6/7). Pin OFF / Select Box OFF is irrelevant — this is the active‑highlight path, not `_selected_boxes` (the ledger’s suspected `_selected_boxes` corruption is **not** the cause).
- **Minimal verification probe:** open a bundle in All Script; press Alt+Right 5×; assert >1 card has `highlight_bg` while `current_box_idx` points to one. Instrument `_set_as_active_card` to log `(old_idx, new_idx)` — shortcut nav yields `old_idx == new_idx`. (Specified, not executed.)

### [SCAN-008] T‑08b root cause: `minsize(980, 620)` exceeds the ~960px half‑snap width; right‑packed Save/Revert action bar clips
- **Wave & Severity:** Wave 2 — **P2**. Impact: window cannot shrink into a 960px snap region; the root‑level action bar’s right‑packed controls overflow the visible edge. Likelihood: every Win+←/→ snap on 1920px; reachability: main window; recoverability: unsnap/maximize.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` · `ACTIVE`.
- **Location:** `misora.py:2121-2123` (`__init__`), `misora.py:9118-9131` (`_build_status_bar`, `btn_revert`/`btn_save` packed `side="right"`).
- **Verbatim snippet:**
```python
        self.title("Misora: Story Editor")
        self.geometry("1280x820")
        self.minsize(980, 620)
```
- **Failure mechanism:** Tk enforces a 980px minimum width; a 960px snap target is rejected, leaving the window ~20px wider than the snap area so the rightmost packed widgets (XUAT checkbox / Revert / Save group) sit past the screen edge. `sanitize_window_geometry` clamps to `screen_w` but cannot override `minsize`.
- **Probe:** on 1920×1080, Win+Right snap; assert `app.winfo_width() >= 980` while the snap work area is 960, and that `btn_save.winfo_rootx() + btn_save.winfo_width() > screen_width`.

### [SCAN-009] T‑08a open sub‑item: `sanitize_window_geometry` uses a permissive “120px visible” clamp and primary‑screen‑only bounds (no work area / multi‑monitor)
- **Wave & Severity:** Wave 2 — **P2**. Impact: a saved geometry near the right/bottom edge restores mostly off‑screen (caption buttons unreachable); a secondary‑monitor position is force‑moved to primary. Likelihood: moderate (edge‑snapped prior session); reachability: startup `_saved_geometry` restore; recoverability: manual move.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` · `ACTIVE` (open sub‑item of T‑08a; `_deferred_restore` itself does **not** touch geometry — the restore happens in `__init__`).
- **Location:** `misora.py:734-760` (`sanitize_window_geometry`), call site `misora.py:~2452-2459` (`winfo_screenwidth/height`).
- **Verbatim snippet:**
```python
    # Clamp x coordinate so at least 120px is within screen bounds
    if screen_w > 0:
        if x + 120 > screen_w or x < 0:
            x = max(0, min(x, max(0, screen_w - w)))
```
- **Failure mechanism:** the guard only fires when `x + 120 > screen_w`; a window at `x = 1790` (1280 wide) on a 1920 screen passes unchanged (`1790+120 = 1910 ≤ 1920`), leaving only 130px visible and the right‑side title‑bar buttons off‑screen. Bounds come from `winfo_screenwidth/height` (primary, taskbar‑inclusive), unlike the T‑08a tooltip fix which added `_get_work_area()`; the regex also returns non‑`+x+y` geometry strings unsanitized.
- **Probe:** call `sanitize_window_geometry("1280x820+1790+100", 1920, 1080)` → assert it returns the input unchanged; set that as `window_geometry` in config and launch → window restores mostly off‑screen.

### [SCAN-010] Residual `winfo_ismapped()` (5 sites) — T‑01‑class visibility risk; the select‑box site is the most reachable during withdrawn startup
- **Wave & Severity:** Wave 2 — **P3**. Impact: during withdrawn/`_deferred_restore` startup, `winfo_ismapped()` returns 0 and can trigger redundant/reordered `pack`; ruler sites are cosmetic; the comparison‑frame site is user‑triggered on a visible dialog (low). Likelihood: low‑moderate; recoverability: next idle redraw.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` · `ACTIVE`.
- **Locations:** `misora.py:10778` (`_update_dialogue_select_box_ui`), `13756/13767/13770` (`_redraw_pixel_rulers`), `23597` (`TranslatorAssistantDialog._on_fetch_all`).
- **Verbatim snippet (most reachable):**
```python
        if not self.cb_dialogue_select.winfo_ismapped():
            if hasattr(self, "lbl_gd_title") and self.lbl_gd_title.winfo_exists():
                self.cb_dialogue_select.pack(side="left", padx=(10, 0), after=self.lbl_gd_title)
```
- **Probe:** open a document while root is withdrawn (as in `_deferred_restore`); assert `cb_dialogue_select` is re‑packed despite already being managed. Recommend the T‑01 pattern (`winfo_manager() == "pack"`) for consistency (future charter; not a fix here).

---

## WAVE 3 — Dead Code Verification (Conservative “Opsi b”)

### [SCAN-011] 12 production `UNVERIFIED-DEAD` methods + public top‑level function sweep
- **Wave & Severity:** Wave 3 — **P3 (tech debt)**. No runtime impact proven; risk is misleading future edits.
- **Evidence:** `UNVERIFIED-DEAD` (kept; **none upgraded** to `VERIFIED-UNREFERENCED`). Dynamic dispatch (`command=`, `.bind`, `.after`, `.protocol`, `getattr`) was checked across all read parts; `tests/test_p3_s23_dead_code_cleanup.py` was read in full — it only asserts removal of `_update_gutter_cont` and `BatchTranslateDialog._toggle_pin_top`, **not** these 12, so it provides no upgrade evidence. Per Opsi b, symbols stay `UNVERIFIED-DEAD` pending a full‑repo grep + tests check.
- **Representative verbatim snippets:**
```python
    def selected_candidates(self) -> List[CleanupCandidate]:
        return [c for c in self.candidates if c.selected]
```
```python
    def clear_jp_keys(self) -> None:
        """Clear cached Japanese source keys."""
        self.jp_source_cache.clear()
```
```python
    def resolve_font_family(
        self,
        selection: Optional[str],
        available_families: Optional[Iterable[str]] = None,
    ) -> str:
        """Resolve a preset or custom font selection to a Tk font family string."""
        fam, _ = self.resolve_font_parts(selection, available_families=available_families)
        return fam
```
- **Classification table (name resolved from source/index; line per AST report):**

| # | Location | Symbol | Class | Dynamic‑dispatch seen? | Disposition |
|---|---|---|---|---|---|
| 1 | `core/xuat_cleanup.py:110` | `CleanupAnalysis.selected_candidates` | dataclass helper | No (dialog uses inline `[c for c in … if c.selected]`) | UNVERIFIED‑DEAD · harmless |
| 2 | `core/font_manager.py:223` | `FontManager.resolve_font_family` | wrapper | No (callers use `resolve_font_parts`) | UNVERIFIED‑DEAD · harmless |
| 3 | `core/xunity_sync.py:188` | `XUnitySyncManager.clear_jp_keys` | cache helper | No (prune uses `unregister_jp_keys`) | UNVERIFIED‑DEAD · harmless |
| 4 | `misora.py:1626` | `_ReplaceRowProxy.winfo_viewable` | compat shim | No (`winfo_manager` is the used sibling) | UNVERIFIED‑DEAD · harmless |
| 5 | `misora.py:10632` | `_copy_single_card_dialogue` | legacy card | No | UNVERIFIED‑DEAD · **misleading** (old `_card_widgets` path) |
| 6 | `misora.py:10640` | `_card_shortcut_wrap` | legacy card | No | UNVERIFIED‑DEAD · **misleading** |
| 7 | `misora.py:10681` | `_on_cont_mousewheel` | legacy continuous | No (pool uses `_on_as_mousewheel`) | UNVERIFIED‑DEAD · **misleading** |
| 8 | `misora.py:10689` | `_resize_cont_canvas` | legacy continuous | No (pool uses `_on_as_viewport_resized`) | UNVERIFIED‑DEAD · **misleading** |
| 9 | `misora.py:12514` | `_nearest_continuous_box_to_index` | compat shim | No (`_find_continuous_box_at_index` is used) | UNVERIFIED‑DEAD · harmless |
| 10 | `misora.py:16906` | `on_open_bepinex_folder` | alias | No (menus use `on_open_project_folder`) | UNVERIFIED‑DEAD · harmless alias |
| 11 | `misora.py:20768` | `ImportFromXUATDialog._build_section_header` | superseded | No (replaced by `_make_tristate_group_header`) | UNVERIFIED‑DEAD · harmless |
| 12 | `misora.py:21424` | `ImportFromXUATDialog._select_candidate` | wrapper | No (buttons bind `_step_section_candidate`) | UNVERIFIED‑DEAD · harmless |

- **Public top‑level sweep (the AST script skipped these):** **all are live, none dead.** `write_atomic_utf8` (1497, used in `on_save`/`_apply_delta`/`on_replace_all`), `make_collision_resistant_backup_path` (1508), `compute_stable_lock_key` (1556), `get_document_stable_locks` (1561), `restore_stable_locks` (1578), `create_tooltip` (387), `wcag_relative_luminance`/`wcag_contrast_ratio`/`best_contrast_fg` (638/653/661), `init_process_dpi_awareness` (709, called by `main`), `sanitize_window_geometry` (734), `safe_grab_release` (1369). Evidence: direct call sites observed in read parts.
- **Probe (to upgrade later, under a charter):** full‑repo token grep for each name across `misora.py` + `core/**` + `tests/**`, plus a string‑literal scan for `getattr`/`hasattr`/`command=`/`.bind`/`.after`/`.protocol`; only then promote to `VERIFIED-UNREFERENCED`. Items 5–8 are the bug‑prone/misleading candidates (they advertise a superseded non‑virtualized continuous‑view architecture).

---

## Deduplicated Summary Table

| ID | Wave | Sev | Title | Evidence | Primary location |
|---|---|---|---|---|---|
| SCAN-001 | 0 | P2 | Tk teardown: unjoined daemon MTL workers + `sys.excepthook` retention → `Variable.__del__`/`Tcl_AsyncDelete` | SOURCE‑OBSERVED + NEEDS‑REPRO | `misora.py:2567-2574, 2720-2881, 18119-18139` |
| SCAN-002 | 1 | P2/P3 | Replace All scan silently skips corrupt/unreadable files | SOURCE‑OBSERVED + NEEDS‑REPRO | `misora.py:15415-15420` |
| SCAN-003 | 1 | P2 (rare) | XUAT cleanup claims “rolled back” even if restore fails | SOURCE‑OBSERVED + NEEDS‑REPRO | `core/xuat_cleanup.py:~1020-1026` |
| SCAN-004 | 1 | P3 | Saved‑checkpoint swallow → sticky dirty after undo‑to‑saved | SOURCE‑OBSERVED + NEEDS‑REPRO | `misora.py:10972-10979` |
| SCAN-005 | 1 | Info | Several flagged “critical‑path except:pass” are benign (downgrade) | SOURCE‑OBSERVED | `misora.py:3100,16337,21800,15665/15673,15684/16032` |
| SCAN-006 | 1 | P3 | Paste‑Replace leaves stale `sync_manager` JP cache entry | SOURCE‑OBSERVED | `misora.py:~11520-11526` |
| SCAN-007 | 2 | P2 | **T‑03 root cause**: nav mutates idx before `old_idx` → orphan purple | SOURCE‑OBSERVED / CONFIRMED | `misora.py:13409-13412, 7016-7019, 12459, 12094-12097` |
| SCAN-008 | 2 | P2 | **T‑08b**: `minsize(980,620)` > 960 snap → Save/Revert clip | SOURCE‑OBSERVED + NEEDS‑REPRO | `misora.py:2121-2123, 9118-9131` |
| SCAN-009 | 2 | P2 | **T‑08a open**: permissive 120px clamp + primary‑screen‑only | SOURCE‑OBSERVED + NEEDS‑REPRO | `misora.py:734-760` |
| SCAN-010 | 2 | P3 | Residual `winfo_ismapped` (5) T‑01‑class risk | SOURCE‑OBSERVED + NEEDS‑REPRO | `misora.py:10778,13756/13767/13770,23597` |
| SCAN-011 | 3 | P3 | 12 dead methods (kept UNVERIFIED‑DEAD); public top‑levels all live | UNVERIFIED‑DEAD | table above |

**Highest‑value actionable:** SCAN‑007 (T‑03, now source‑confirmed), SCAN‑008/009 (T‑08b/T‑08a), SCAN‑001 (suite reliability). No new P1. Feature freeze respected — no fixes or redesigns proposed.

---

## Verification Boundary (exact)

**Read at `8affb7c5` (verbatim via pinned raw / split parts):**
- Docs: `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md` (full); `docs/architecture/MISORA_SYMBOL_INDEX.md` (header + fingerprints + symbol table; middle of the `core` symbol rows was truncated by the extractor, but `misora.py` rows and all needed fingerprints were obtained).
- Reference reports: `audit_post_t04/00_AUDIT_SUMMARY.md`, `04_priority_watch_audit.md` (full); `01_ast_static_report.md` (partial — §7/§8 lists obtained; §4 middle truncated, so the 12‑method list was taken from the task prompt and each name re‑resolved against source).
- `misora.py` parts read **in full**: 01 (L1–1496), 02 (1497–2881), 03 (2882–4346), 06 (6901–8382), 07 (8383–9876), 08 (9877–11364), 09 (11365–12784), 10 (12785–14267), 11 (14268–15676), 12 (15677–16971), 13 (16972–18372), 14 (18373–19868), 15 (19869–21355), 16 (21356–22838), 17 (22839–24004). **Not read:** parts 04 (4347–5327) and 05 (5328–6900) — i.e. `_apply_styles`/`_build_menu`/`_build_search_bar`/`_build_main_panels` bodies were **not** inspected; menu `command=` wiring there was not exhaustively grepped (relevant to fully upgrading SCAN‑011 items 4/10).
- `core/**` read in full: `xunity_sync.py`, `xuat_cleanup.py`, `font_manager.py`. **Not read:** `story_ast.py`, `text_encoding.py`, `bundle_io.py` (relied on prior verified report), `xuat_index.py`, `undo_journal.py`, `script_codec.py`, `search_engine.py`, `mtl_engine.py`, `logger.py`, `workspace.py`, `word_wrap.py`, `ngui_tags.py`, `security.py`.
- Tests read in full: `tests/test_p3_s23_dead_code_cleanup.py`. **Not read:** the other ~102 test files (incl. `test_s8b2_memory_guards.py`, `test_s8b3_encoding_detection.py` — their setUp/tearDown pattern was taken from `04_priority_watch_audit.md`, not re‑verified byte‑exact).
- Stdlib `tkinter/__init__.py` (`Variable.__del__`, `Tk.destroy`) read from the sandbox CPython **3.10** install to ground SCAN‑001; user runtime is 3.12.10 (these two methods are unchanged in substance across 3.10–3.12, but exact 3.12 source was not fetched).

**Not done / limits:** no runtime reproduction, no `unittest`/`ruff`/`vulture` execution (read‑only; sandbox has no network and no `_tkinter`). Absolute `core/**` line numbers for SCAN‑003/011 were cross‑checked against the AST report + symbol index (extractor collapses double blank lines and strips backslashes); snippet *text* is verbatim, but a byte‑exact line recount of `core/**` was not performed. UnityPy binary unknown‑command preservation, multi‑segment `inject_box` internals, and mixed‑EOL/BOM edge cases in `text_encoding`/`story_ast` were **not** source‑verified and carry no finding here. Dynamic‑dispatch coverage for SCAN‑011 excludes unread parts 04/05 and unread tests — hence all 12 remain `UNVERIFIED-DEAD` (conservative Opsi b), none upgraded.

*End of read‑only audit. Awaiting Project Lead triage; no implementation authorized.*

