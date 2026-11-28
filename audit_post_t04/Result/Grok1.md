**Created:** 11/29/2026 0:30:23  
**Updated:** 11/29/2026 0:39:05  
**Exported:** 11/29/2026 0:47:14  

## Response:
> **Thoughts:**
>
> - Thinking about your request
> - Inspecting Misora Story Editor codebase
> - Auditing Misora Story Editor source code
> - Verifying dead code references
> - Analyzing function call patterns and dead code
> - Analyzing tkinter destroy sequence and Tcl async errors
> - Analyzing Tcl async handler thread safety
> - Analyzing daemon thread closure risks
> - Analyzing scan worker closure risks
> - Analyzing batch translate worker thread safety
> - Analyzing race conditions in batch translate worker
> - Analyzing search thread closure risks
> - Investigating Tcl async abort during test teardown
> - Analyzing Tcl abort during test teardown
> - Analyzing orphaned purple highlight race conditions
> - Identifying root cause of orphaned purple highlights
> - Analyzing active versus orphaned highlight states
> - Tracing the purple highlight state persistence
> - Investigating orphaned purple highlight persistence
> - Analyzing the active versus orphaned highlight states
> - Analyzing the purple highlight state persistence
> - Verifying the root cause of the purple highlight bug
> - Analyzing silent exception handling in replace and checkpoint logic
> - Auditing undo consistency and rollback failure handling
> - Analyzing winfo_ismapped behavior during window withdrawal
> - Evaluating winfo_ismapped reliability for canvas widgets
> - Analyzing window geometry sanitization logic
> - Analyzing window geometry clipping at high DPI
> - Auditing JP key cache drift during undo operations
> - Analyzing window geometry restoration logic
> - Classifying dead code and verifying unreferenced methods
> - Auditing dead code and misleading wrappers in ImportFromXUATDialog
> - Classifying severity of undo and save failure mechanisms
> - Classifying severity of rollback and scan findings
> - Analyzing box navigation logic and dead code findings
> - Drafting the final audit report
> - Structuring the final audit report
> - Verifying navigation logic and finalizing audit report
> - Finalizing the comprehensive audit report

I'll audit Misora at the pinned commit only, starting from the required docs and the existing post-T-04 reports before any code.

The workspace is an app scaffold, not the editor. I'll clone both pinned repos and read the required docs before any code inspection.

Prior reports stop short of the teardown path, T-03 navigation, silent `except`s, and the 12 unverified-dead symbols. I'll read those slices next.

Post-T-04 read-only audit at `8affb7c53b6af6047ace423c7e4d830a978eb644` (`v1.4.15`, `misora.py` 24004 lines). No files were modified. F-GPT-03, the bundle 7-gate save, and the T-12 synchronous `batch_sync` waiver were re-read only enough to avoid re-reporting them.

## [SCAN-001] Tk teardown never drops Variables; daemon workers can release `MisoraApp` off-thread

**Wave & severity:** Wave 0. **P1 for the test runner** (monolithic `discover` abort, `exit -2147483645`), **P2 for a user exit during search/MTL**. Not a proven in-session edit-corruption bug. Recoverable by splitting the suite; not recoverable mid-abort.

**Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` (this pass did not execute `unittest`).

**Location:** [misora.py](https://github.com/ImaterialC/Misora-Editor/blob/8affb7c53b6af6047ace423c7e4d830a978eb644/misora.py) `2630-2877` (`_on_root_destroy`, `destroy`); thread sites `14403-14408`, `18476-18500`.

**Verbatim snippet:**

```2720:2741:misora.py
def destroy(self) -> None:
    self._destroyed = True
    self.search_cancel_flag = True
    ...
    try:
        for job_id in self.tk.call("after", "info"):
            try:
                self.after_cancel(job_id)
            except Exception:
                pass
    except Exception:
        pass
```

```18496:18500:misora.py
                finally:
                    try:
                        executor.shutdown(wait=False, cancel_futures=batch_cancel.is_set())
                    except Exception:
                        pass
                    if getattr(self, "_mtl_all_executor", None) is executor:
                        self._mtl_all_executor = None
            threading.Thread(target=_dispatch_loop, name="MisoraMTLDispatcher", daemon=True).start()
```

**Failure mechanism:** `destroy()` / `_on_root_destroy()` cancel `after` jobs, set the search/MTL/XUAT cancel events, shut down `_mtl_all_executor` with `wait=False`, and join only `_xuat_index_thread` (1s). They never unset or drop the 80+ `tk.Variable(master=self)` attributes before `super().destroy()`. The search worker is a bound method (`target=self._run_background_search`, `14403`) and is not joined. `_dispatch_loop` closes over `self` and writes `_mtl_all_executor` from a daemon thread. The XUAT index worker (`19119-19126`) does not close over `self`; the scan progress callback (`22390-22397`) does, but only calls the static `_format_scan_progress`.

When the last `MisoraApp` reference dies on a non-UI thread, `Variable.__del__` calls Tcl off the interpreter thread and Tcl aborts with `Tcl_AsyncDelete`. The same abort is the known multi-`Tk()` failure mode when a later test constructs a new root before the previous test’s variables are collected. That matches the recorded monolithic-discover abort and the clean split runs. `core/logger.py`’s writer is a daemon and does not hold Tk variables; `destroy()` does join it (1s).

**Probe:** In one process, `setUp`/`tearDown` a real `MisoraApp` twice, call `update()` so `_deferred_restore` runs, start a search so `_search_thread` is alive, then `destroy()` and drop the app reference without `join`. Expect `Variable.__del__` / `Tcl_AsyncDelete` rather than a clean exit. Control: null every `tk.Variable` and `join` non-daemon-equivalent workers before `super().destroy()`.

## [SCAN-002] T-03 root cause: Next/Prev/jump capture `old_idx` after the index already moved

**Wave & severity:** Wave 2. **P1 UI correctness.** Reachable on every All Script shortcut/ribbon Next/Prev with Pin off (and also with Pin on). Clicking a card only clears the immediate predecessor, so orphans stick until Dialogue ↔ All Script forces a rebind. Checkboxes are not involved.

**Evidence:** `SOURCE-OBSERVED` for the control flow (deterministic). Pixel color was not re-run here; Windows screenshots in `OPEN_ISSUES.md` are already `CONFIRMED`. `_selected_boxes` corruption is **disproven**.

**Location:** `on_next_box` `13394-13414`, `on_prev_box` `13369-13392`, `_navigate_pinned_speaker` `13342-13364`, `_jump_to_speaker` `7016-7019`, `_focus_continuous_box` `12447-12486`, `_set_as_active_card` `12087-12101`, `_layout_as_visible_cards` `12188-12220`. Dispatch: ribbon `5671`/`5676`, `Alt-Left/Right/Up/Down` `9500-9503`, card Up/Down `12284-12287`.

**Verbatim snippet:**

```13409:13412:misora.py
        if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
            self.current_box_idx += 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
```

```12459:12486:misora.py
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        if box_idx == -1:
            self.is_box0_active = True
            target_idx = -1
        else:
            self.is_box0_active = False
            self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
            target_idx = self.current_box_idx
        ...
            self._layout_as_visible_cards()

        self._set_as_active_card(old_idx, target_idx)
```

```12094:12097:misora.py
        if old_idx is not None and old_idx >= 0 and old_idx != new_idx:
            old_card = vis_cards.get(old_idx)
            if old_card is not None and old_card.winfo_exists() and old_card.bound_box_idx == old_idx:
                self._apply_as_card_visual_state(old_card, False)
```

**Failure mechanism:** `on_next_box` / `on_prev_box` / pinned jump / speaker jump write `current_box_idx` (and sometimes clear `is_box0_active`) **before** `_focus_continuous_box`. That method then sets `old_idx` from the already-updated index, so `old_idx == target_idx`. `_set_as_active_card` therefore skips unhighlight. `_layout_as_visible_cards` only calls `_bind_as_pool_card` for a free card or a UID change; a card reused for the same index keeps `highlight_bg` (`#e8dbfa` on “Misora Purple & White”; inactive chrome is `bg_panel` `#ffffff`) and the `▶` badge. Each shortcut step paints the new card and leaves every still-visible previous card purple.

`_on_as_card_click` (`12347-12350`) snapshots `old_idx` **before** assignment, so a click clears only that one card. That matches repro 6/7. Entering All Script calls `_update_views` → `_render_continuous_view(..., force_rebind=True)` (`12442`) before focus, which repaints from the single `current_box_idx`. That matches “Dialogue and back clears the highlights.”

Box 0 boundary is the same bug: `on_prev_box` sets `is_box0_active = True` before focus, so `old_idx` becomes `-1` and dialogue card 0 is not cleared. `on_next_box` from Box 0 clears `is_box0_active` first, so Box 0’s card is not passed as `old_idx`.

`_selected_boxes` is not written on these paths. Repro 8’s empty `[ ]` checkbox is expected.

**Probe:** All Script, ≥4 boxes, all on screen, Pin off, Select Box off. Alt+Right three times. Expect cards N, N+1, and N+2 all `highlightbackground`/`▶`, while `current_box_idx` is only the last. Then click another card: only the previous `current_box_idx` returns to `bg_panel`. Toggle Dialogue and back: one active card.

## [SCAN-003] T-08b snap-half: root `minsize` is 980×620 and the action bar does not wrap

**Wave & severity:** Wave 2. **P2 usability.** Confirmed on Windows at ~960px; this is the layout constraint, not a second independent bug. No data loss.

**Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` (no Windows snap in this sandbox).

**Location:** `MisoraApp.__init__` `2122-2123`; `_build_status_bar` `9092-9132`.

**Verbatim snippet:**

```2121:2123:misora.py
        self.title("Misora: Story Editor")
        self.geometry("1280x820")
        self.minsize(980, 620)
```

```9121:9128:misora.py
        self.btn_revert = ttk.Button(action_bar, text=" Revert Box", ...)
        self.btn_revert.pack(side="right", padx=4)
        ...
        self.btn_save = ttk.Button(action_bar, text=" Save File / Patch Bundle (Ctrl+Shift+S)", ...)
        self.btn_save.pack(side="right", padx=4)
```

**Failure mechanism:** A 1920px snap-half is 960px. `minsize(980, 620)` is 20px wider, so Snap either overlaps the other half or forces 960 and clips. The action bar packs a long Save caption and the XUAT checkbox to the right and the status text to the left, with no wrap or overflow menu. Paned minsizes (left 160 + right 420) are not the 960px constraint.

**Probe:** On a 1920-wide display, snap the main window to the left half. Record `winfo_width()` and whether `btn_save` / `btn_revert` are fully inside the root. Compare with `minsize(960, 620)` only as a measurement, not a fix.

## [SCAN-004] T-08a open sub-item: geometry clamp ignores work area and is not reapplied after reveal

**Wave & severity:** Wave 2. **P2 startup placement.** Tooltip clamping is already fixed and is a different function. Title-bar clipping stays `ACTIVE`.

**Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`.

**Location:** `sanitize_window_geometry` `734-759`; call site `2417-2424`; `_deferred_restore` `2456-2512`; existing work-area helper `_get_work_area` `202-252` (used by tooltips, not by this path).

**Verbatim snippet:**

```749:757:misora.py
    if screen_w > 0:
        if x + 120 > screen_w or x < 0:
            x = max(0, min(x, max(0, screen_w - w)))
    if screen_h > 0:
        if y + 50 > screen_h or y < 0:
            y = max(0, min(y, max(0, screen_h - h)))
    return f"{w}x{h}+{x}+{y}"
```

```2418:2423:misora.py
            if hasattr(self, "_saved_geometry") and self._saved_geometry:
                try:
                    sw = self.winfo_screenwidth()
                    sh = self.winfo_screenheight()
                    safe_geom = sanitize_window_geometry(self._saved_geometry, sw, sh)
                    self.geometry(safe_geom)
```

**Failure mechanism:** Clamp uses primary `winfo_screenwidth/height`, not `rcWork` from `_get_work_area` (taskbar excluded, per-monitor). `y == 0` is treated as visible. A saved height equal to the full screen at `+0+0` extends under the taskbar; the shell can shift the frame up and clip the title bar. Geometry is applied while the root is still withdrawn (`super().withdraw()` at `2125`) and `_deferred_restore` only `deiconify()`s (`2512`). It does not measure or clamp again. A string that fails the `WxH±X±Y` regex is returned unchanged (`740`).

**Probe:** Save `window_geometry` as `{screen_w}x{screen_h}+0+0` with a top or bottom taskbar, cold-start with splash, and record root `winfo_rooty()` versus `_get_work_area(0,0)[1]` after deiconify.

## [SCAN-005] Bulk text undo: v2 parse failure falls through to plain text and marks the doc clean

**Wave & severity:** Wave 1. **P2 data integrity.** Only if `StoryDocument.from_v2_text` throws. Disk is already written. Recoverable from the backup inside the delta, not from the in-memory doc.

**Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`.

**Location:** `_apply_delta` `15937-15969`. Related swallow at `15999-16000` (bundle reload during rollback) and `_record_saved_checkpoint` `10979-10980`.

**Verbatim snippet:**

```15940:15969:misora.py
                            if text_to_set.startswith("#!priconne-story") and entry.get("doc") is not None:
                                try:
                                    v2_doc = StoryDocument.from_v2_text(text_to_set)
                                    ...
                                    entry["dirty"] = False
                                    ...
                                    continue
                                except Exception:
                                    pass
                            entry["plain_text"] = text_to_set
                            entry["dirty"] = False
```

**Failure mechanism:** `write_atomic_utf8` has already replaced the file (`15931-15934`). On parse failure the `except` does not restore the `StoryDocument`, does not re-raise, and does not log. The open entry keeps the old `doc`, stores the v2 blob in `plain_text`, and sets `dirty = False`. A later save of `entry["doc"]` writes the pre-undo AST over the undone file. The bundle rollback path at `15999` logs the outer error but, if `load_bundle_story` fails after a successful `_restore_bundle_atomic`, still tells the user the operation “was safely rolled back” (`16015-16018`) while the cache stays on the failed document.

`_record_saved_checkpoint`’s bare `pass` only skips the fingerprint. Missing checkpoints are not cleared speculatively (`_evaluate_checkpoints_for_op`), so this sticks dirty rather than marking a dirty file clean. `_save_user_prefs` `3100` only swallows a toast after a logged DPAPI abort; the save itself returns. `_on_app_exit` `2620-2622` and `close_file` `16337` only swallow `after_cancel` / `title()`.

**Probe:** Build a `per_file` text delta whose new text starts with `#!priconne-story` but is not valid v2. Apply it to an open story entry. Expect `entry["doc"]` unchanged, `entry["plain_text"]` equal to the blob, `dirty is False`, and the file on disk equal to the blob.

## [SCAN-006] Replace All drops unreadable candidates with no per-file error

**Wave & severity:** Wave 1. **P2.** Under-count, then a partial replace. Not a silent overwrite of the files that were counted.

**Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`.

**Location:** `on_replace_all` `15389-15424`.

**Verbatim snippet:**

```15414:15421:misora.py
                    else:
                        decoded = read_text_file_strictly(cf)
                        c = len(matcher(decoded.text))
                        if c > 0:
                            matching_files[cf] = c
                            total_matches += c
                except Exception:
                    pass
```

**Failure mechanism:** Any exception while loading a bundle or decoding a text file removes that path from `matching_files` with no log and no dialog. The later prompt and write use only `matching_files`. A locked or undecodable file is reported as “no matches” or omitted from the count.

**Probe:** Point Replace All at a directory with one valid `.txt` hit and one unreadable file. Expect the dialog count to omit the unreadable file and no status line naming it.

## [SCAN-007] Remaining `winfo_ismapped` calls are not a second T-01 overlay

**Wave & severity:** Wave 2. **P3.** The checkbox and comparison-frame uses re-pack a single widget. The ruler uses `ismapped` only as an alignment hint.

**Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO` for ruler pixels.

**Location:** `10778`, `13756`, `13767`, `13770`, `23597`.

**Verbatim snippet:**

```13765:13770:misora.py
                vis_cards = getattr(self, "_as_visible_cards", {})
                first_txt = next(
                    (c.txt_body for c in vis_cards.values() if c and c.winfo_exists() and c.txt_body.winfo_ismapped()),
                    None,
                )
                if first_txt is not None and self.ruler_cont.winfo_ismapped():
```

**Failure mechanism:** T-01 was `ismapped()==0` while the root was withdrawn, which left two widgets packed. `10778` and `23597` call `pack()` on the same widget when `ismapped()` is 0. A second `pack()` on an already packed widget does not create a second geometry manager. While withdrawn this is a redundant pack; once the window is mapped, `ismapped` matches visibility.

The ruler is different. All Script text lives in canvas window items. If `txt_body.winfo_ismapped()` stays 0, `x0_cont` stays the fallback `33` (`13763`) and the 54d marker is shifted. That is a mis-draw, not a dual-pack.

**Probe:** All Script, column ruler on, compare `ruler_cont` marker x with `txt_body.winfo_rootx()`. Repeat once after `withdraw()`/`deiconify()` without a `<Configure>`.

## [SCAN-008] Batch-translate apply trusts box index; modal grab is the only guard

**Wave & severity:** Wave 1. **P3 latent.** `grab_set()` (`23718`) blocks normal document switching. Not a proven cross-file clobber while the grab holds.

**Evidence:** `SOURCE-OBSERVED + NEEDS-REPRO`.

**Location:** `BatchTranslateDialog._poll_worker_queue` `23919-23942`. Contrast: `TranslatorAssistantDialog` checks UID and source hash at `23470-23474`.

**Verbatim snippet:**

```23924:23930:misora.py
                    # Apply on main UI thread (Rule 15)
                    doc = self.app.current_doc
                    if doc and 0 <= b_idx < len(doc.boxes):
                        if not self.app.is_box_locked(b_idx):
                            self.app._flush_quick_edit_session(sync_from_widget=False)
                            doc.inject_box(b_idx, spk, new_tx)
```

**Failure mechanism:** The worker snapshots `(index, speaker, text)` (`23875-23878`). The poll writes that index into whatever `current_doc` is now. There is no `id(doc)` or box UID check. The worker closure also reads `self._cancelled` off-thread (`23888`). If `grab_set` fails or a test swaps `current_doc` while the queue is draining, translations land on the new file’s indices and the undo delta records `current_file_path` at apply time (`23938`).

**Probe:** Open the dialog, start a batch, replace `app.current_doc` before the queue drains. Expect `inject_box` on the replacement document. Do not treat a normal modal run as a failure.

## [SCAN-009] Twelve production symbols are unreferenced; none are wired through Tk dispatch

**Wave & severity:** Wave 3. **P3 debt.** No behavior change until something calls them. Two are misleading leftovers of the pre-virtualization All Script editor. Do not delete under this freeze.

**Evidence:** `VERIFIED-UNREFERENCED` (token search of every `*.py` / `*.md` / `*.bat` outside `docs/archive`, plus `command=`, `.bind`, `.after`, `.protocol`). The only non-definition hits are `MISORA_SYMBOL_INDEX.md` and, for `clear_jp_keys`, `CHANGELOG.md`.

| Symbol | Lines | Verdict |
|---|---|---|
| `CleanupAnalysis.selected_candidates` | `core/xuat_cleanup.py:110-111` | Harmless. Callers read `c.selected` inline. |
| `FontManager.resolve_font_family` | `core/font_manager.py:223-230` | Harmless wrapper. Live path is `resolve_font_parts`. |
| `XUnitySyncManager.clear_jp_keys` | `core/xunity_sync.py:188-190` | Misleading. Live prune is `unregister_jp_keys` (`192-199`, called at `misora.py:15775` and `16258`). A full cache wipe is never invoked. Not a JP-key bug by itself: `register_jp_key` is first-write-wins (`168-171`), and `_build_xuat_batch_targets` prefers the per-doc map (`13826`) and **skips** a box with an empty key (`13830-13835`) instead of using current English. Paste-insert (`11437`) does not copy a JP key onto the new UID, so those boxes are XUAT-ineligible, not silently rewritten. |
| `_ReplaceRowProxy.winfo_viewable` | `misora.py:1626-1627` | Harmless duck method. Visibility uses `_replace_row_visible` (`15007`, `15021`). |
| `ImportFromXUATDialog._build_section_header` | `20768-20780` | Harmless unused builder. |
| `ImportFromXUATDialog._select_candidate` | `21424-21425` | Harmless one-line forwarder. Live path is `_select_section_candidate`. |
| `_copy_single_card_dialogue` | `10632-10638` | Misleading leftover. No menu/`command=` binding. |
| `_card_shortcut_wrap` | `10640-10650` | Misleading leftover of editable cards. Pool cards are read-only. |
| `_on_cont_mousewheel` | `10681-10687` | Misleading. Canvas bind is `_on_as_mousewheel` (`6571`). |
| `_resize_cont_canvas` | `10689-10696` | Misleading. `<Configure>` schedules `_on_as_viewport_resized` (`6569`). |
| `_nearest_continuous_box_to_index` | `12514-12516` | Harmless shim. Ignores `tk_index` and has no caller. |
| `on_open_bepinex_folder` | `16906-16908` | Harmless alias of `on_open_project_folder`. No menu bind. |

Public top-level functions in `misora.py`, `core/`, and `assets/` (the AST pass skipped names not starting with `_` only for methods; these were checked anyway) all have at least one in-repo caller. No new `VERIFIED-UNREFERENCED` public function.

**Probe:** `rg -n "selected_candidates|resolve_font_family|clear_jp_keys|winfo_viewable|_build_section_header|_select_candidate|_card_shortcut_wrap|_copy_single_card_dialogue|_nearest_continuous_box_to_index|_on_cont_mousewheel|_resize_cont_canvas|on_open_bepinex_folder"` from the repo root. Expect definition + symbol index only.

## Not re-filed

- F-GPT-03 `_on_app_exit` / `close_file` / `close_all_files`: per-doc Save/Discard/Cancel and abort on Cancel or save failure. Matches AGENTS §6.
- T-12 `batch_sync` on the UI thread: accepted S11b2 waiver.
- AST duplicate-method pair is `@property` / setter (`dialogue_font_family`, `dialogue_font_size`).
- `on_replace_all`’s file skip is SCAN-006; the other critical `except` sites named in the brief are cancel/title/toast, not save corruption, except SCAN-005.

## Summary

| ID | Wave | Severity | Label | Issue |
|---|---|---|---|---|
| SCAN-001 | 0 | P1 tests / P2 exit | `SOURCE-OBSERVED + NEEDS-REPRO` | Variables not dropped; search/MTL daemons hold `self` |
| SCAN-002 | 2 | P1 | `SOURCE-OBSERVED` (pixels already confirmed) | T-03: `old_idx` captured after Next/Prev/jump |
| SCAN-003 | 2 | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | T-08b: `minsize(980,620)` vs 960px snap; action bar does not wrap |
| SCAN-004 | 2 | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | T-08a: geometry clamp is full-screen, once, while withdrawn |
| SCAN-005 | 1 | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | Bulk v2 undo parse failure marks clean and splits doc/plain_text |
| SCAN-006 | 1 | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | Replace All swallows per-file read errors |
| SCAN-007 | 2 | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | 5 `winfo_ismapped` sites; not T-01; ruler fallback only |
| SCAN-008 | 1 | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | Batch translate applies by index; grab is the guard |
| SCAN-009 | 3 | P3 | `VERIFIED-UNREFERENCED` | 12 production methods; 4 are misleading leftovers |

## Verification boundary

**Read:** `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md` (symbol index used only as a locator). Reference `audit_post_t04/00_AUDIT_SUMMARY.md`, `01_ast_static_report.md` (sections 4–8), `04_priority_watch_audit.md`. Source slices: `misora.py` `202-260`, `709-759`, `1604-1631`, `2112-2125`, `2280-2358`, `2417-2718`, `2720-2877`, `3028-3105`, `5671-5676`, `6547-6572`, `6960-7026`, `9092-9146`, `9498-9503`, `10515-10696`, `10765-10782`, `10960-10980`, `11087-11118`, `11365-11540`, `11635-11672`, `11940-12516`, `13065-13083`, `13340-13414`, `13740-13778`, `13787-13954`, `14174-14259`, `14403-14410`, `15389-15424`, `15647-16033`, `16260-16342`, `16900-16908`, `18090-18504`, `19074-19132`, `20768-20780`, `21424-21425`, `21775-21813`, `22390-22458`, `23050-23066`, `23460-23500`, `23585-23646`, `23709-23979`; `core/story_ast.py` `79`, `712-764`, `942-960`; `core/xunity_sync.py` `121-199`; `core/xuat_cleanup.py` `103-111`, `930-1031`; `core/font_manager.py` `223-230`; `core/logger.py` `69-140`.

**Not read:** `docs/archive/**`, full bodies of `on_save`, `open_file`, `core/bundle_io.py` (prior audit already covered the 7-gate path), MTL drawer poll identity guards beyond the batch dialog, and no test execution.



---
Powered by [Grok Exporter](https://www.grokexporter.com)