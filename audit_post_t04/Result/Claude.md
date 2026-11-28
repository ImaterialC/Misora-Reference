# Misora story editor stability audit

**Source:** Claude  
**Date:** 11/29/2026, 3:49:22 AM  
**Link:** [https://claude.ai/chat/7bae5fcc-e182-48cc-876e-f6cda82d6a66](https://claude.ai/chat/7bae5fcc-e182-48cc-876e-f6cda82d6a66)  
**Model:** claude-sonnet-5-5  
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

the repository also in my Google drive with the same name if you prefer there

## Response:
Status: wrapping up the dead-code verification. I'm searching Drive for `tests/**` references to the twelve candidates, since the conservative policy requires that check before any upgrade.

Status: audit done on the baseline-equivalent Drive copy. I found six defect candidates (T-03 and T-08a root causes among them), a dead-code table, and a list of what I did not audit. Nothing was modified.

## Baseline used

- **Public GitHub `main` is not the baseline.** It shows a 12,144-line `misora.py`, README v1.4.0, 234 tests and no `docs/` folder. I could not fetch `8affb7c5` itself, so I read your Drive copy instead.
- **Drive `misora.py`** has 24,004 lines, which matches the T-04 figure in `PROJECT_STATE.md`. Every anchor you gave (`L2585`, `L2630`, `L2720`, `L2329` and all six thread lines) lands exactly on the expected code.
- **Commit identity:** the Drive `01_ast_static_report.md` states baseline `8affb7c5`, but I could not confirm the commit hash myself.
- **Independence:** a Drive search snippet incidentally showed another agent's SCAN-001 headline. I derived the T-03 conclusion before seeing it and did not open those files.

Snippets below are verbatim, with leading indentation trimmed uniformly.

---

### [SCAN-001] T-03 root cause: Next/Prev pass the new box as both old and new active card
- **Wave / severity:** Wave 2, P2. Every Next/Prev/Alt+Arrow in All Script triggers it. There is no data loss, and it is recoverable by clicking a card or rebuilding the view.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:13409-13412` (`on_next_box`), `13387-13390` (`on_prev_box`), `12459-12466` (`_focus_continuous_box`), `12094-12097` (`_set_as_active_card`)
```python
if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
    self.current_box_idx += 1
    if self.var_continuous_view.get():
        self._focus_continuous_box(self.current_box_idx, move_cursor=True)
```
```python
old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
...
    self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
```
```python
if old_idx is not None and old_idx >= 0 and old_idx != new_idx:
    old_card = vis_cards.get(old_idx)
    ...
    self._apply_as_card_visual_state(old_card, False)
```
- **Mechanism:** The caller mutates `current_box_idx` first, so `_focus_continuous_box` captures `old_idx == target_idx`. The `old_idx != new_idx` guard then skips un-highlighting the card that was actually active. That card keeps `highlight_bg`, the pink 2px border and the `▶` badge (`L11943-11957`).
  - `_layout_as_visible_cards` does not restyle reused cards (`L12202-12209`), so the stale card persists until it is recycled.
  - **Box 0 variants:** `L13400-13404` leaves the Box 0 card highlighted after Next from Box 0. `L13380-13382` leaves card #1 highlighted after Prev into Box 0.
  - **Why clicks work:** `_on_as_card_click` captures `old_idx` before mutating (`L12347-12350`).
  - **Same pattern per grep, bodies unread:** `7017→7019`, `13360→13364`, `14793→14797`.
- **Probe:** Open a 3-box document in continuous view and call `_focus_continuous_box(0)`, then `on_next_box()`. Assert `app._as_visible_cards[0].cget("highlightthickness") == 1` and that `lbl_badge` text starts with `◆`. Expect a failure (2 and `▶`).
- **Fix direction (not applied):** capture `old_idx` before the mutation in the callers.

### [SCAN-002] Batch Translate applies queued results to whatever document is current
- **Wave / severity:** Wave 1, P2 (needs a repro). If it triggers, it silently overwrites the wrong document, though only in memory. Likelihood depends on Tk grab/withdraw behavior.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:23925-23930` (`BatchTranslateDialog._poll_worker_queue`), `23802-23809` (`_on_close`), `23718` (`grab_set`)
```python
doc = self.app.current_doc
if doc and 0 <= b_idx < len(doc.boxes):
    if not self.app.is_box_locked(b_idx):
        # Mutate AST first (S07 / BUG-13)
        self.app._flush_quick_edit_session(sync_from_widget=False)
        doc.inject_box(b_idx, spk, new_tx)
```
```python
def _on_close(self):
    if self._is_running:
        self._cancelled = True
        self._close_requested = True
        try:
            self.withdraw()
        except Exception:
            pass
```
- **Mechanism:** Only `(b_idx, speaker, text)` is snapshotted at `L23875-23878`, with no document identity. Close during a run withdraws the dialog and keeps polling until `done`. The in-flight request can run up to the timeout, and queued `progress` messages are still injected.
  - **If withdraw drops the grab:** the user can switch to document B, and A's indices get injected into B with a B-path undo delta.
  - **If the grab persists on the invisible window:** the main UI is frozen until the request returns (a T-01-class bug).
  - **Smaller issue:** the `worker` sleeps the full `delay` (`L23900-23901`) after cancel.
- **Probe:** Patch `MTLEngine.translate` to sleep 2s. Start a batch on A with at least 3 boxes, press Close, then check `grab_current()` and try `open_file(B)`. After `done`, compare A and B contents.

### [SCAN-003] `_apply_delta` never checks that `open_file(target_file)` succeeded
- **Wave / severity:** Wave 1, P3. This is a latent gap: it needs a failed open, and close prunes deltas per AGENTS §16. Impact would be high because `DocumentRecordsDelta` replaces whole records.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:15691-15695` (BoxEditDelta), `15714-15718` (MetadataDelta), `15726-15732` (DocumentRecordsDelta)
```python
if target_file and target_file != self.current_file_path:
    self.open_file(target_file)
self._exit_raw_edit_mode(refresh=False)
if self.current_doc:
    target_recs = delta.old_records if reverse else delta.new_records
    target_removed = delta.old_removed_records if reverse else delta.new_removed_records
    self.current_doc.records = copy.deepcopy(target_recs)
```
- **Mechanism:** `open_file` is not read, so I don't know whether it raises or returns silently on failure. If it fails, the delta is applied to the unrelated current document by positional index (`L15703-15704`) or by replacing its records. Dirty is then marked against `target_file or current_file_path`.
- **Probe:** Undo a delta whose backing file is unavailable (renamed or locked, not in `open_documents`) and assert that the current document is unchanged.

### [SCAN-004] Replace-All pre-scan swallows per-file read errors and can report "No matches"
- **Wave / severity:** Wave 1, P3. This is an AGENTS §15 violation. The user is told nothing was found when files could not be read.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:15415-15421` (`on_replace_all`)
```python
decoded = read_text_file_strictly(cf)
c = len(matcher(decoded.text))
if c > 0:
    matching_files[cf] = c
    total_matches += c
except Exception:
    pass
```
- **Mechanism:** Strict-decode failures, locked files and corrupt bundles are dropped silently. If `matching_files` is empty, the dialog says "No matches … across N files" (`L15423-15425`).
- **Probe:** Use a project folder with one CP932-invalid `.txt` containing the find text plus a valid file. Run Replace All and confirm there is no skipped-file report.

### [SCAN-005] T-08a root cause candidate: `sanitize_window_geometry` rejects Tk's `+-N` offsets
- **Wave / severity:** Wave 2, P2. The window can start off-screen after a monitor change. It is recoverable but confusing.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`. I ran the regex probe myself; the Tk output format is the part that needs confirming.
- **Location:** `misora.py:738-741` (`sanitize_window_geometry`), `2420-2423` (caller), `3067` (saved via `self.geometry()`)
```python
m = re.match(r"^(\d+)x(\d+)([+-]\d+)([+-]\d+)$", geom_str.strip())
if not m:
    return geom_str.strip()
```
```python
sw = self.winfo_screenwidth()
sh = self.winfo_screenheight()
safe_geom = sanitize_window_geometry(self._saved_geometry, sw, sh)
self.geometry(safe_geom)
```
- **Mechanism:** Executed probe results:
  - Returns `True` for `1200x800+100+50`.
  - Returns `False` for `1200x800+-1920+0` and `1936x1056+-8+-8`.
  - Returns `True` for `1200x800-1920+0`.
  - Tk normally writes negative offsets as `+-N`, so a position saved on a left-hand monitor falls through unclamped.
  - Clamping uses only the primary screen's size, so a window legitimately on a right-hand monitor gets pulled back.
  - `L2424-2425` swallows any `TclError` silently.
- **Probe:** Drag the window onto a left monitor, close, unplug it and relaunch. Print the saved `window_geometry` string.
- **Not examined:** T-08b.

### [SCAN-006] Daemon-thread closures capture Tk-owning objects (`Tcl_AsyncDelete` candidate)
- **Wave / severity:** Wave 0, P3. It hits test teardown and possibly process exit after save. It is a hypothesis.
- **Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:18492-18500` (`_dispatch_loop`), `23888/23896` (batch `worker`), `23635` (compare `worker`)
```python
finally:
    try:
        executor.shutdown(wait=False, cancel_futures=batch_cancel.is_set())
    except Exception:
        pass
    if getattr(self, "_mtl_all_executor", None) is executor:
        self._mtl_all_executor = None
```
- **Mechanism:** These closures hold `self` (`MisoraApp`, or the dialog) on a non-Tk thread. If that thread drops the last reference after `destroy()`, `Variable.__del__` runs off the Tk thread. That is the `Tcl_AsyncDelete` abort pattern.
  - **Contrast:** `L19108` explicitly forbids capturing `self`, and the XUAT worker (`L19119`) and test-connection worker (`L23059`) obey it.
  - **Negative result:** all 79 `tk.*Var(` constructors pass `master=`, so a missing master is not the cause.
  - **Teardown side notes:** `_on_root_destroy` duplicates most of `destroy()`. `destroy()` can freeze the UI up to 1s on `_xuat_index_thread.join(timeout=1.0)` (`L2767-2773`).
- **Probe:** Patch `MTLEngine.translate` to sleep 1s and start Translate-All. Then run `app.destroy(); del app; gc.collect()` and wait. Check `gc.get_referrers(app)` for dispatcher frames and watch for `Variable.__del__` output. Also bisect `discover` order, since the first warning appears in `test_s8b3`.

### [SCAN-007] The five `winfo_ismapped()` sites
- **Wave / severity:** Wave 2, P4. No bug needing action; all fail benign.
- **Evidence:** `SOURCE-OBSERVED`
- **Findings:**
  - `10778` and `23597` re-pack an already-packed widget when it is merely unmapped. This is idempotent.
  - `13756`, `13767` and `13770` fall back to hard-coded ruler offsets (33, 11) when unmapped. The result is cosmetic misalignment until the next redraw.

---

## [SCAN-008] Wave 3: dead-code verification

I checked every name for whole-word and string references across the full `misora.py`. I also checked the three `core/*` files, using the Drive copies dated 11-25 to 11-27, which may predate the baseline. I did not read `tests/**`. A Drive full-text search found no `tests/*.py` hits, but that is not a grep of the pinned tree. So no symbol is upgraded to `VERIFIED-UNREFERENCED`.

| Symbol | Location | Refs found | Class |
|---|---|---|---|
| `winfo_viewable` | `misora.py:1626` | 0 | Harmless; shim API parity |
| `_copy_single_card_dialogue` | `10632` | 0 | Harmless legacy |
| `_card_shortcut_wrap` | `10640` | 0 | Bug-prone if revived (calls `_commit_widget_edit`) |
| `_on_cont_mousewheel` | `10681` | 0 | Misleading; superseded by `_on_as_mousewheel` (`12242`) |
| `_resize_cont_canvas` | `10689` | 0 | Misleading; `destroy()` still cancels `_cont_resize_job` (`L2828`) |
| `_nearest_continuous_box_to_index` | `12514` | 0 | Misleading shim; ignores its argument |
| `on_open_bepinex_folder` | `16906` | 0 | Harmless; documented alias |
| `_build_section_header` | `20768` | 0 | Harmless |
| `_select_candidate` | `21424` | 0 | Harmless wrapper |
| `selected_candidates` | `core/xuat_cleanup.py:110` | 0 | Harmless; test file `test_v15_s07_xuat_cleanup_archive.py` unread |
| `resolve_font_family` | `core/font_manager.py:223` | 0 | Harmless |
| `clear_jp_keys` | `core/xunity_sync.py:188` | 0 | Harmless |

All twelve stay `UNVERIFIED-DEAD`. The public top-level function scan found no unreferenced functions in `misora.py`.

## Checked and cleared
- **`L3100`:** the nested toast-suppress in `_save_user_prefs` is benign.
- **`L10979`:** a missing checkpoint leaves the document dirty, which is the documented fail-safe (`L10987`, `L11014-11016`).
- **`L15665`/`L15673`:** swallowed `unlink` leaves at most a stray `.tmp`. An orphan `.tmp` is possible if `shutil.copy2` fails (`L15654`).
- **`_on_app_exit` after-sweep (`L2616-2623`):** the swallowed `after_cancel` errors are benign.

## Summary

| ID | Wave | Sev | Evidence | Topic |
|---|---|---|---|---|
| SCAN-001 | 2 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | T-03 stale highlight (old/new index) |
| SCAN-002 | 1 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | Batch Translate wrong-doc / invisible modal |
| SCAN-003 | 1 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | `_apply_delta` unchecked `open_file` |
| SCAN-004 | 1 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | Replace-All silent undercount |
| SCAN-005 | 2 | P2 | SOURCE-OBSERVED + NEEDS-REPRO | T-08a geometry regex |
| SCAN-006 | 0 | P3 | SOURCE-OBSERVED + NEEDS-REPRO | Thread closures vs `Tcl_AsyncDelete` |
| SCAN-007 | 2 | P4 | SOURCE-OBSERVED | `winfo_ismapped` ×5 |
| SCAN-008 | 3 | – | UNVERIFIED-DEAD (12) | Dead-code candidates |

## Verification boundary

**Read in `misora.py` (Drive copy):**
- `1618-1640`, `734-800`
- `2408-2530`, `2585-2840`, `3060-3104`
- `10628-10700`, `10765-10790`, `10965-11030`
- `11935-12262`, `12300-12360`, `12447-12535`, `13005-13035`
- `13745-13780`, `13369-13440`
- `14385-14440`, `15368-15425`, `15640-16040`
- `16900-16925`, `18120-18145`, `18400-18505`
- `19100-19175`, `20768-20780`, `21424-21436`
- `22425-22470`, `23040-23085`, `23585-23660`, `23700-24004`

I also ran whole-file regex and AST scans for threads, `winfo_ismapped`, `tk.*Var(`, call sites and public top-level functions.

**Other files read:**
- GitHub `main`: root page, README and `AGENTS.md`. This is not pinned and may differ from the baseline.
- Drive `PROJECT_STATE.md`.
- `core/xuat_cleanup.py`, `core/font_manager.py` and `core/xunity_sync.py`, around the cited lines only.

**Not read or not done:**
- **Docs and reports:** `OPEN_ISSUES.md`, `CONTEXT_ROUTER.md`, the symbol index, and the `Misora-Reference` reports (I never fetched that repo).
- **Source files:** `core/bundle_io.py`, `story_ast.py`, `text_encoding.py`, `undo_journal.py`, `search_engine.py`, the module defining `build_xuat_index`, and all of `tests/**`.
- **`misora.py` regions:** the rest of `destroy()` after `L2840`, all 26 `after()` sites, the search thread target and the scan worker body (`22454`), `open_file`, and `_save_document_entry`.
- **Audit coverage:** UnityPy/XUAT edge cases (BOM, CRLF/LF, duplicate keys, multi-segment edits, UID/JP-key cloning) were not audited. `ruff` and `vulture` were not run.
- **Execution:** nothing was run against a live Tk app, so every behavioral claim above needs its probe.

