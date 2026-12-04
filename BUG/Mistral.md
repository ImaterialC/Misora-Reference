I'll start by connecting to GitHub so I can clone and audit the pinned commit `586e77ab` of `ImaterialC/Misora-Editor`.
The clone's HEAD is at `0fcfbc3a`, not the pinned `586e77ab`. Fetching the exact pinned commit now.
Repo guidance and layout confirmed. Now scanning for the high-risk seam patterns across mixins and host.
`search_replace.py` read in full. Now locating and reading the host kernels in `misora.py` (undo/replace/open/save/close/teardown).
Now reading `core/story_ast.py` to verify `inject_box`/seg-text semantics and Box fields.
`story_ast.py` core read. The `on_replace_next` seg-text encoding divergence turns out mostly idempotent (`xuat_to_game` is a no-op on game-form text) — noting as an edge case only. Now auditing concurrency seams: worker threads vs Tk calls.
All Script pool logic reviewed — no concrete seam bug there. Now the Win32 shell integration (WNDPROC subclass, drop files, registry).
`security.py` checked — the ctypes buffer lifetime is actually safe via `cast`/`_objects` keep-alive. Now `bundle_io.py` and `close_file`/`on_save` remainder.
Host kernels are heavily guarded. Now targeted pattern sweeps across the remaining core modules and mixins.
Two final verification reads: `_flush_active_widget` and `_on_app_exit`.
I'll close the two biggest coverage gaps (panels/side_drawer/chrome grep sweep + xuat_cleanup failure paths), re-verify the exact snippets for each finding at the pinned commit, then deliver the final report.
All snippets verified against the pinned commit. One last check on the `on_start_search` re-entry guard to finalize H-1:
All evidence is now verified at the pinned commit. The grep sweep of `panels.py`, `side_drawer.py`, `chrome.py`, and `core/xuat_cleanup.py` closed the coverage holes — every `except Exception: pass` in those files is a harmless widget/teardown/pref-fallback guard, and `_atomic_write_verified_bytes` is a verified atomic write. One important correction to the earlier draft of H-1: the re-schedule guard at `search_replace.py:341` (`if getattr(self, "_search_poll_job", None) is None`) makes a dead poll loop **permanent** even across new searches — this strengthens the finding. Final report follows.

---

# MISORA: STORY EDITOR — Deep Post-Modularization Bug Hunt & Adversarial Code Critique

**Audited commit:** `main @ 586e77ab4c27823f79f2208566128ad644483f4d` (verified: `git rev-parse HEAD` = `586e77ab…`, merge of PR #17 "MOD-13 v1.4.15.32"). The clone's original HEAD was `0fcfbc3a`; the pinned SHA was explicitly fetched and checked out. All line numbers below were read directly at this commit. Read-only audit — no files modified, no commits, no PRs.

---

## 1. Files Inspected & Coverage Limits

### Read IN FULL
| File | Notes |
|---|---|
| `ui/legacy_seam.py` | 57 lines — seam resolution, `__main__` vs `sys.modules["misora"]` fallbacks |
| `ui/mixins/search_replace.py` | 811 lines — search lifecycle, poll loop, `_apply_compiled_replacement` |
| `ui/mixins/speaker_autocomplete.py` | 423 lines |
| `core/undo_journal.py` | 411 lines — `MasterUndoJournal`, batching, coalescing, revisions |
| `core/security.py` | 140 lines — DPAPI encrypt/decrypt |
| `core/text_encoding.py` | 227 lines — BOM/CRLF detection |
| `core/bundle_io.py` | 465 lines — fingerprint preflight, verified atomic save |
| `core/logger.py` | 289 lines |
| `core/search_engine.py` | 490 lines — all matchers |

### Read SUBSTANTIALLY (targeted sections, exact ranges verified)
| File | Sections read |
|---|---|
| `misora.py` (~12,950 lines; ~30% read) | imports/queue-state init (1–700); teardown + `_on_app_exit` + after-sweep (919–1031, 1001–1291); `main()`/`__main__` (12927–12950); `open_file` (4082–4371); `_flush_active_widget` (3987–4041); `_flush_quick_edit_session`/`_commit_speaker_edit` (6845–7020); `_save_active_document_state`/`_find_open_doc_key` (8739–8798); `on_save` (8525–8739); `_replace_box_preserving_segments`/`_confirm_closed_files_for_op` (9011–9120); `on_replace_next` (9121–9210); `on_replace_all` (9238–9330); `_ensure_delta_target_active`/`_sync_open_*_after_disk_restore` (10043–10225); `_apply_delta` + undo/redo (10225–10778); `close_file` family (10778–10938); MTL batch pool + `_run_one` + `_DaemonMTLPool` (11400–11560); F8 translate + `_poll_mtl_queue` (11660–11810); shortcut bindtag (3560–3600) |
| `core/story_ast.py` | codec constants, dataclasses, `inject_box` full (640–732), `insert_box` head, `_records_from_snapshot` head; **serialization/binary/v2 sections (~410–632, 770–1141) NOT read** |
| `ui/mixins/all_script_view.py` | ~1,210 lines, substantially full (virtualized pool, recycling) |
| `ui/mixins/mtl_drawer.py` | 560–890 (refresh, dispatch, `_poll_mtl_drawer_queue`) |
| `ui/mixins/shell_integration.py` | WNDPROC 30–230, context menus/launchers 380–710 |
| `ui/dialogs/mtl.py` | 280–480, 850–1030, 1150–1445 (`BatchTranslateDialog` worker/poll/`_end_undo_batch`/`_on_close`/`destroy`) |
| `ui/dialogs/xuat.py` | 2060–2340 (scan worker + `_poll_scan_queue` batching) |
| `ui/dialogs/common.py` | 1–80 incl. `safe_grab_release` |
| `ui/widgets.py` | `_ProgressTaskManager` 829–949 |
| `core/mtl_engine.py` | `translate_async` 300–411, LLM/DeepL tests |
| `core/xunity_sync.py` | `find_and_update` + `batch_sync` scan stage |
| `core/xuat_cleanup.py` | **Coverage-closing pass (this session):** `CleanupReport`/`_norm_path_key` (130–165), `execute_cleanup` analysis core (480–540, 660–712), `_atomic_write_verified_bytes` (712–750) — all `except Exception` sites inspected |

### Coverage-closing grep sweep (this session)
- `ui/mixins/panels.py` — all 5 `except Exception` sites read (1266, 1643, 1648, 1690, 1740): all are after-cancel / config / sash-place / bbox widget guards. **No data-path swallows.** One noteworthy pattern: `_cont_resize_job` (panels.py:1264–1270) is cancelled and rescheduled correctly.
- `ui/mixins/side_drawer.py` — all 3 sites read (611, 617, 623): font-size `int()` parse fallbacks that re-sync the TkVar from prefs. Benign.
- `ui/mixins/chrome.py` — all 12 sites read (56–927): `set_status`/`show_toast`/`_reset_status` widget guards, menu `entryconfig` guards. Benign (note: `set_status` wraps everything in `except Exception: pass` — a status-update failure is intentionally silent, acceptable).
- `core/xuat_cleanup.py` — all 5 sites read (151, 500, 525, 683, 736): `_norm_path_key` resolve fallback, `get_metadata` fallback, progress-cb guards, tmp unlink in `finally`. `_atomic_write_verified_bytes` does byte-verify + bounded-retry `os.replace` + tmp cleanup. **Solid.**

### NOT inspected (no clean/dirty claims made for these)
`core/xuat_index.py`, `core/workspace.py`, `core/script_codec.py`, `core/word_wrap.py`, `core/font_manager.py`, `core/ngui_tags.py`, `core/perf_monitor.py`, `core/story_ast.py` serialization/binary/v2 (~410–632, 770–1141), `ui/geometry.py`, `ui/theme_utils.py`, `ui/widgets.py` (remainder), `ui/mixins/chrome.py` lines 130–825 & 927–938 (bulk beyond the sweep), `ui/mixins/panels.py` (bulk outside the sweep), `ui/mixins/side_drawer.py` (bulk outside the sweep), `ui/dialogs/xuat.py` lines 1–2060 & 2340–2559, `ui/dialogs/mtl.py` lines 480–850 & 1030–1150, ~70% of `misora.py`, `tests/`, `tools/`, most of `docs/`.

---

## 2. Summary Table of Findings

| ID | Severity | Category | Evidence Tag | File:Line & Symbol | One-Line Root Cause |
|---|---|---|---|---|---|
| **M-1** | **Medium** | Data corruption (AST segments) | SOURCE-OBSERVED + CONCRETE-REPRO-PATH | `misora.py:9166` `MisoraApp.on_replace_next` | Replace-Next calls `inject_box(idx, None, new_tx)` with `seg_texts=None`, so the 3-branch flat-redistribution fallback collapses a multi-segment box's text into one segment, destroying pause/page-break boundaries. |
| **M-2** | **Medium** | Silent failure / hung async batch | SOURCE-OBSERVED + EDGE-CASE | `misora.py:11478-11490` `_DaemonMTLPool._worker_loop` | `try: fn(*args) except Exception: pass` swallows `_run_one` crashes before any queue message is posted, so `_mtl_batch_pending` never reaches 0 and the drawer poll loop spins forever with boxes stuck "translating". |
| **L-1** | **Low** | Data corruption (edge-case offsets) | SOURCE-OBSERVED + EDGE-CASE | `core/search_engine.py:216-231` `case_insensitive_matcher` | Case-insensitive matching computes indices on `text.lower()` and assumes length preservation; chars whose lowercase expands (İ U+0130 → `i̇`) yield wrong spans → replacement writes at misaligned offsets. |
| **H-1** | **Low** | UI state desync / dead poll loop | SOURCE-OBSERVED + HYPOTHESIS/NEEDS-RUNTIME-CHECK | `ui/mixins/search_replace.py:461-574` `_process_search_queue` | Only `queue.Empty` is caught inside the drain loop; a `TclError` from `_render_search_results()` aborts the callback before `self._search_poll_job = None` and the reschedule tail, and the `is None` guard at line 341 then blocks any future re-scheduling — search polling is dead for the whole session. |

No Critical or High findings: no cross-thread Tk violation, no undo-journal corruption, no bundle-write verification gap, and no lock bypass was observed at this commit.

---

## 3. Detailed Finding Cards

### M-1 — Replace-Next flattens multi-segment boxes, destroying pause boundaries

- **Exact Location:** `misora.py:9153-9166` (`MisoraApp.on_replace_next`), interacting with `core/story_ast.py:634-713` (`StoryDocument.inject_box`) and contrast `misora.py:9011-9094` (`_replace_box_preserving_segments`)
- **Code Evidence** (verbatim at `586e77ab`):
  ```python
  old_segs = [s.text for s in box.segs] if len(box.segs) > 1 else None
  new_tx, _ = self._apply_compiled_replacement(
      box.clean_text, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=1
  )
  try:
      self.current_doc.inject_box(self.current_box_idx, None, new_tx)
  ```
  And the contract it trips, `core/story_ast.py:637-640`:
  ```python
  - Multi-segment callers preserving pause boundaries should pass seg_texts with length == len(box.segs).
  - When seg_texts is None, the 3-branch flat-text redistribution fallback applies.
  ```
  The fallback (`story_ast.py:705-713`) writes `core` into `target_idx` and the `fill` string into every other segment — i.e., the whole replacement text lands in one segment and all others are flattened to filler.
- **Concrete Trigger / Failure Scenario:**
  1. Open a bundle whose story has a multi-segment box (pause/page-break between segments, e.g. `"line one<pause>"` / `"line two"`).
  2. Search for text that matches inside that box (single occurrence).
  3. Press **Replace Next**.
  4. `inject_box(idx, None, new_tx)` takes the flat branch: all replacement text is consolidated into the first non-empty segment; the other segments become filler, and the pause boundary encoded in the segment structure is gone. The `new_seg_texts` snapshot (misora.py:9169-9173) then faithfully records the *already-corrupted* segment state into the undo delta, so **undo reproduces the flattened shape rather than restoring it**.
- **Real Impact:** Silent, permanent loss of the box's segment/pause structure in both the editor AST and (on save) the binary records — precisely the corruption class `_replace_box_preserving_segments` (misora.py:9011+, docstring: "pause boundaries are never flattened") was written to prevent and which `on_replace_all` correctly uses (misora.py:9260-9278). Replace-Next was simply never routed through the segment-preserving kernel after MOD-13.
- **Minimal Fix Direction:** Route the box branch of `on_replace_next` through `_replace_box_preserving_segments` with `count=1` semantics (it already skips cross-segment matches and does per-segment replacement), or compute the containing segment for the first match and pass a full-length `seg_texts` list to `inject_box`. If the match spans a segment boundary, follow the Replace-All convention (skip with a status toast) rather than flattening.

---

### M-2 — `_DaemonMTLPool._worker_loop` silently swallows task crashes → batch pending counter never drains

- **Exact Location:** `misora.py:11478-11490` (`_DaemonMTLPool._worker_loop` inside the MTL batch path), with `_run_one` at `misora.py:11428-11450` and counter init at `misora.py:11422`
- **Code Evidence** (verbatim):
  ```python
  def _worker_loop(self) -> None:
      while not self._cancel_ev.is_set():
          ...
          try:
              fn, args = self._q.get(timeout=0.05)
          except queue.Empty:
              ...
          try:
              fn(*args)
          except Exception:
              pass
  ```
  Counter registration, `misora.py:11422`:
  ```python
  self._mtl_batch_pending[batch_gen] = self._mtl_batch_pending.get(batch_gen, 0) + len(tasks)
  ```
- **Concrete Trigger / Failure Scenario:**
  1. Run **Translate All** with a custom `translate_async` (the monkeypatched path — `misora.py:11424`: `use_monkeypatched_async = translate_async is not _ORIG_TRANSLATE_ASYNC`; e.g. a user-supplied LLM connector whose thread object raises synchronously, or `_run_one` hitting an unanticipated error before its own `try`).
  2. `_worker_loop` calls `fn(*args)` = `_run_one(orig_text, req_meta)`. If `_run_one` raises **before** posting any `("error", ...)`/`("success", ...)` tuple to `out_q` (its outer guard covers the engine call, but the monkeypatched thread-join path at misora.py:11441-11444 and semaphore bookkeeping can raise first), the exception is swallowed by `pass`.
  3. No completion message is ever queued, so the drawer never decrements `_mtl_batch_pending[batch_gen]`; `_poll_mtl_drawer_queue` (`ui/mixins/mtl_drawer.py:~876`) keeps rescheduling its 50 ms `after` loop, and the affected boxes remain in "translating" state indefinitely.
- **Real Impact:** Silent hang of the batch UI: pending counter leak, permanently-rescheduled 50 ms poll timer, boxes stuck "translating" with no error surfaced to the user and nothing in the log (the swallow happens before `self.logger` is reachable in the worker). Recovery only via app restart. Narrow trigger (requires a raising monkeypatched async or an unguarded `_run_one` failure), hence Medium rather than High — but the failure mode is a state leak, exactly the Zone-6 class the user asked to flag.
- **Minimal Fix Direction:** Replace `except Exception: pass` with a handler that posts `out_q.put(("error", req_meta, repr(exc)))` for the failed task (the `_run_one` closure already owns `out_q`, `req_meta`, and `batch_cancel`), or decrement `_mtl_batch_pending` via a `finally:` in `_run_one`. At minimum, log the exception via the thread-safe logger.

---

### L-1 — Case-insensitive matcher computes spans on lowered text → offset misalignment for expanding case mappings

- **Exact Location:** `core/search_engine.py:216-231` (`_compile_matcher` → `case_insensitive_matcher`); consumer `ui/mixins/search_replace.py:795-811` (`_apply_compiled_replacement`, reverse-order span replacement)
- **Code Evidence** (verbatim):
  ```python
  if not options.match_case:
      q_lower = q.lower()

      def case_insensitive_matcher(text: str):
          t_lower = text.lower()
          matches = []
          start = 0
          while True:
              pos = t_lower.find(q_lower, start)
              if pos == -1:
                  break
              matches.append((pos, pos + len(q), text[pos:pos + len(q)]))
              start = pos + max(1, len(q))
          return matches
  ```
- **Concrete Trigger / Failure Scenario:**
  1. Search (Match Case OFF) for text containing a character whose `str.lower()` changes length — e.g. Turkish dotted capital `İ` (U+0130) lowercases to `i̇` (2 chars: `i` + U+0307), or certain ligature/descriptor mappings.
  2. `t_lower` is now **longer** than `text`; `pos` is an index into `t_lower`, but it is used to slice `text[pos:pos+len(q)]` and is returned as a span into the original.
  3. `_apply_compiled_replacement` (search_replace.py:803-811) splices `res[:start] + replacement + res[end:]` on the original text in reverse order using these shifted spans → characters before/after the match are overwritten at the wrong offsets.
- **Real Impact:** Silent text corruption in the replaced region for inputs containing length-changing case mappings. Very narrow trigger (most game scripts are ASCII/Latin-1, which is why this is Low), but the failure is real and silent — no crash, no warning.
- **Minimal Fix Direction:** Build a lowercase↔original index map once per text (like the `whitespace_matcher` above it already does with `spans[hit][0]`), or use `str.casefold()` with a span-preserving fold, or fall back to `re.escape(q)` with `re.IGNORECASE` (regex case-insensitive matching preserves original-string offsets natively). The whitespace matcher's span-table approach at search_engine.py:196-214 is the in-file template to copy.

---

### H-1 — Unhandled `TclError` in `_process_search_queue` kills the poll loop permanently (stale `_search_poll_job` blocks re-scheduling)

- **Exact Location:** `ui/mixins/search_replace.py:461-574` (`_process_search_queue`), with the re-schedule guard at `search_replace.py:341-342` (`on_start_search` tail)
- **Code Evidence** (verbatim, tail of `_process_search_queue`):
  ```python
          except queue.Empty:
              pass

          self._search_poll_job = None
          try:
              if getattr(self, "_destroyed", False) or not self.winfo_exists():
                  return
              ...
              if keep_polling:
                  self._search_poll_job = self.after(100, self._process_search_queue)
          except Exception:
              pass
  ```
  The `while True` drain loop above this tail is wrapped by a `try:` that catches **only** `except queue.Empty:` (line 565) — `_render_search_results()` (called at line 503 inside the `batch` branch) does raw `txt_results.insert/tag_add` with no TclError guard. And the only place polling is ever restarted, `search_replace.py:341`:
  ```python
  if getattr(self, "_search_poll_job", None) is None and self.winfo_exists():
      self._search_poll_job = self.after(100, self._process_search_queue)
  ```
- **Concrete Trigger / Failure Scenario:**
  1. A search is running; the results widget is torn down or reconfigured mid-render (e.g. view switch / teardown race / destroyed `txt_results` during a rapid tab or doc change). `_render_search_results()` raises `TclError`.
  2. The exception propagates out of `_process_search_queue` **before** `self._search_poll_job = None` (line 558) and before the reschedule tail. The `after(100, ...)` callback has now fired and will never be rescheduled — polling is dead.
  3. The `"finished"` message sits unprocessed: `_is_searching` stays True, `btn_find` stays disabled, progress stays visible.
  4. If the user retries a search once the worker thread is dead, the `on_start_search` re-entry guard (line 197: `_is_searching and thread.is_alive()`) passes and the search runs — **but** the guard at line 341 (`_search_poll_job is None`) sees the stale non-None id and skips scheduling. The new search's results are never drained or rendered. Search is broken for the entire session.
- **Real Impact:** Permanent loss of search functionality (and a stuck `_is_searching`/disabled `btn_find`) for the session after a single TclError in the render path. The flaw is fully source-observed (no TclError handling between the drain loop and the tail; the `is None` gate on re-scheduling); what needs runtime confirmation is which real interaction reliably raises TclError inside `_render_search_results` — hence HYPOTHESIS / NEEDS-RUNTIME-CHECK.
- **Minimal Fix Direction:** Wrap the entire body of `_process_search_queue` so that `self._search_poll_job = None` and the keep-polling decision execute in a `finally:` block regardless of exceptions, and clear `_search_poll_job`/`_is_searching` in a top-level `except Exception` (with a log line). Alternatively, defensively wrap the `_render_search_results()` call site (line 503) so a render failure degrades to an unhighlighted list instead of killing the poller.

---

## 4. Checked & Found Clean (False-Alarm Preemption)

1. **`on_replace_next` undo-delta seg-text form (game-form vs XUAT-form divergence)** — The delta records raw `s.text` (game-form) in `new_seg_texts` while some paths record `game_to_xuat` form (misora.py:9262-9266). Verified benign: `xuat_to_game()` is idempotent on already-game-form text, so replaying these seg-texts through `inject_box`'s `xuat_to_game(..., self.break_char)` is lossless. Cosmetic inconsistency only — **not a bug** (the real bug in this function is M-1, which is orthogonal).
2. **DPAPI buffer lifetime in `core/security.py:60-66, 101-107`** — `ctypes.cast(create_string_buffer(...), POINTER(...))` keeps the source buffer alive via `cast`'s `_objects` reference; no use-after-free. Entropy/credential handling also avoids stringifying secrets.
3. **`BatchTranslateDialog` undo-batch leak on dialog close** — `destroy()` (`ui/dialogs/mtl.py:1122-1137`) calls `_end_undo_batch()`; `_on_close` also routes through it. No open-forever undo batch.
4. **`_save_active_document_state` re-adding a just-closed document** — guarded by `if cur_p not in self.open_documents: return` (`misora.py:8743-8744`); close→save race cannot resurrect a closed doc key in the journal.
5. **WNDPROC subclass cleanup & `after()` teardown** — `_cleanup_drag_and_drop` (`ui/mixins/shell_integration.py`) restores the original WNDPROC, and app teardown sweeps all live timers via `self.tk.call("after", "info")` (`misora.py:1025-1031`) before destroy. `_on_app_exit` (`misora.py:919-960`) correctly prompts on dirty documents before teardown. The coverage-closing sweep of `panels.py`/`side_drawer.py`/`chrome.py` found only benign `after_cancel`-guarded resize/status/toast jobs.
6. **Queue bounding / deadlock & Rule 15 (no cross-thread Tk)** — `_mtl_queue`/`_mtl_drawer_queue` are unbounded (`misora.py:648`, `:584`); the search queue is bounded but written via `_put_queue_cancellable` (cooperative drop, no blocking producer). Search results are snapshot-before-thread and drained on the Tk thread (`_process_search_queue`); `_ProgressTaskManager` is lock-protected, latest-wins, zero Tk in workers. No Rule-15 violation observed.
7. **`core/xuat_cleanup.py` write path** (coverage-closing pass) — `_atomic_write_verified_bytes` writes a same-dir `.tmp`, byte-verifies on read-back, applies an optional `verify_fn`, retries `os.replace` 5× with exponential backoff, and unlinks the tmp in `finally`; the analysis pass threads a `cancel_event` through `_tick` and guards user `progress_cb` calls. Failure paths surface into `CleanupReport.errors` rather than vanishing.
8. **Undo journal invariants** (`core/undo_journal.py`, full) — `pop_undo`/`pop_redo` move ops between stacks with consistent `revision` bookkeeping; `saved_revision` clean-state tracking, `_batch_depth` nesting, and 2.0 s coalescing are all internally consistent; `normcase` keys prevent Windows case-path mismatch. `bundle_io`'s verified-save pipeline (sha256 fingerprint preflight → tmp → reopen+verify target by path_id/name + non-target raw-byte hashes → bounded-retry `os.replace`, `_save_lock`/`_is_saving` re-entrancy guard) showed no gaps in the sections read.