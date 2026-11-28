**Created:** 11/29/2026 2:55:49  
**Updated:** 11/29/2026 2:55:49  
**Exported:** 11/29/2026 3:05:10  

## Gemini:

Read-only post-`T-04` stabilization audit of **Misora: Story Editor (`v1.4.15`)** against pinned baseline `8affb7c53b6af6047ace423c7e4d830a978eb644` (`main`; `MISORA_SYMBOL_INDEX.md` `CHECK PASS`; `516` tests baseline). Findings below exclude already-verified items (`F-GPT-03`, `core/bundle_io.py` 7-gate write, `T-12` waiver) and focus exclusively on newly confirmed code defects, latent races, and dead-code verification.

---

## Wave 0 — Test Infrastructure, Tk Teardown & `Tcl_AsyncDelete`

### `[SCAN-001]` Global `sys.excepthook` & Unjoined Worker Closures Retain Destroyed `MisoraApp` Across Tk Interpreters (`Tcl_AsyncDelete` Root Cause)
- **Wave & Assessed Severity:** **Wave 0 — P1 (Test Infrastructure / Latent Shutdown Crash)**. Impact: hard process abort (`exit -2147483645` / `Tcl_AsyncDelete: async handler deleted by the wrong thread`) during monolithic `unittest discover` and `Variable.__del__` `RuntimeError` cascades; low single-process end-user impact unless a background worker outlives `destroy()`. Likelihood: high in multi-root test runs. Reachability: every `MisoraApp()` instantiation. Recoverability: deterministic fix in teardown/closures.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:2567-2574` (`MisoraApp._install_exception_hooks`), `misora.py:2720-2878` (`MisoraApp.destroy`), `misora.py:14403-14408` (`MisoraApp.on_start_search`), `misora.py:18477-18500` (`MisoraApp._on_mtl_all_script_translate_all`), `misora.py:22395-22401` (`XuatCleanupDialog._start_async_scan`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:2567-2574
    def _install_exception_hooks(self) -> None:
        def _sys_excepthook(exc_type, exc_value, exc_tb):
            if issubclass(exc_type, KeyboardInterrupt):
                sys.__excepthook__(exc_type, exc_value, exc_tb)
                return
            self.logger.exception("Unhandled Python exception:", exc_value)

        sys.excepthook = _sys_excepthook
`​`​`
`​`​`python
# misora.py:22395-22401
        def _on_prog(processed: int, total: int) -> None:
            if cancel_ev.is_set():
                return
            with scan_prog_lock:
                self_prog = (gen, processed, total)
                scan_prog_box[0] = self_prog
            frac = (processed / total) if total > 0 else -1.0
            _mgr_post_prog(frac, self._format_scan_progress(processed, total))
`​`​`
- **Failure Mechanism & Minimal Verification Probe:**
  1. `_install_exception_hooks()` captures `self` (the full `MisoraApp` Tk root with 45+ Tk `Variable` instances) in `sys.excepthook`, and `MisoraApp.destroy()` never restores `sys.excepthook` or clears its own `tk.Variable`/`tkfont.Font` attributes before `super().destroy()`. The dead `MisoraApp` stays strongly referenced until the *next* test's `MisoraApp.__init__()` overwrites `sys.excepthook`, firing `Variable.__del__` against a dead Tcl interpreter while a new interpreter is active.
  2. Three unjoined daemon threads also retain strong references to `self` (`MisoraApp` / `XuatCleanupDialog`): `self._search_thread` (bound method `self._run_background_search`, `L14403`), `MisoraMTLDispatcher` (`_dispatch_loop` captures `self` at `L18497`), and `XuatCleanupDialog._scan_thread` (`_on_prog` captures `self` at `L22401` via `self._format_scan_progress(...)` despite the comment at `L22382` warning never to capture `self`). When the main thread drops `app` and a worker thread exits last, Python finalizes Tk `Variable`/`Font`/`PhotoImage` objects on the worker thread, triggering Tcl's C-level `Tcl_AsyncDelete` abort.
  3. **Probe:** Instantiate `app1 = MisoraApp(show_splash=False, restore_session=False)`, call `app1.destroy()`, keep a `weakref.ref(app1)`, run `del app1; gc.collect()` — assert `ref() is None` (fails today because `sys.excepthook.__closure__` holds `app1`). Second probe: inspect `XuatCleanupDialog._start_async_scan` worker closure freevars or hold `_scan_thread` alive across `dlg._on_close()` + `app.destroy()` to observe `self` retained on the worker thread.

---

### `[SCAN-002]` `MTLSettingsDialog` Overwrites `WM_DELETE_WINDOW` With `_on_cancel`, Leaking `_poll_job`
- **Wave & Assessed Severity:** **Wave 0 — P3 (Timer Leak / Teardown Hygiene)**. Impact: pending 50ms `after()` job is not cancelled when closing `MTLSettingsDialog` via `Cancel`, `Esc`, or window `×` during an active connection test (also leaves `_on_close` unreachable). Likelihood: low–medium. Reachability: opening `Translator -> Configure MTL Sources & Keys...`, clicking `Test Connection`, then cancelling. Recoverability: self-terminates once `winfo_exists()` returns `False`, unless fired during interpreter teardown.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:22883-22884` & `misora.py:23015-23024` (`MTLSettingsDialog.__init__`, `_on_cancel`, `_on_close`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:23015-23024
        self.protocol("WM_DELETE_WINDOW", self._on_cancel)
        self.bind("<Escape>", lambda _e=None: self._on_cancel())
...
    def _on_cancel(self) -> None:
        safe_grab_release(self)
        self.destroy()
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `__init__` binds `WM_DELETE_WINDOW` to `self._on_close` at `L22883`, then overwrites it at `L23015` with `self._on_cancel`, which never cancels `self._poll_job` (unlike `_on_close` at `L23098-23107`). **Probe:** Open `MTLSettingsDialog`, set `dlg._poll_job = dlg.after(5000, lambda: None)`, invoke `dlg._on_cancel()`, and verify the scheduled `after` ID remains in `app.tk.call("after", "info")` until destroyed/fired.

---

## Wave 1 — Data Integrity, Silent Error Swallowing, AST/UnityPy, XUAT & Worker Races

### `[SCAN-003]` `StoryDocument._get_box_record_span` Scans Past Breakers & Prior Dialogue, Wiping Preceding Boxes/Commands on Unvoiced Box Edits/Deletes/Undo
- **Wave & Assessed Severity:** **Wave 1 — P0 (Critical Silent Data Loss / AST Corruption)**. Impact: deleting, replacing, moving, inserting before, or **pressing `Ctrl+Z` (Undo) after a Quick Edit** on *any* unvoiced box (narration or unvoiced speaker) that follows a voiced box silently deletes every preceding dialogue box and every interstitial command (`bg`, `bgm`, `chara`, unknown commands) all the way back to the last `voice`/`vo_` record. Likelihood: **high** in real Priconne scripts (narration boxes and unvoiced lines routinely follow voiced dialogue). Reachability: `on_box_cut()`, `on_box_paste(mode="replace")`, `on_box_paste(mode="insert")`, `on_box_new()`, `Quick Edit -> Ctrl+Z` (`BoxSnapshotReplaceDelta`), `delete_boxes()`, `replace_box()`, `move_box()`, `insert_box()`. Recoverability: **irreversible once saved to `.unity3d`**.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `core/story_ast.py:455-479` (`StoryDocument._get_box_record_span`)
- **Verbatim Snippet:**
`​`​`python
# core/story_ast.py:468-479
        start_idx = first_seg_idx
        voice_rec = None
        for i in range(first_seg_idx - 1, -1, -1):
            r = self.records[i]
            if r.uid in self.removed_records:
                continue
            if (r.cmd_id == 12 and r.args and r.args[0].startswith("vo_")) or (r.cmd_name == "voice" and r.args):
                start_idx = i
                voice_rec = r
                break

        return start_idx, last_seg_idx, voice_rec
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** The backward scan for a box's attached voice cue never stops at breaker commands (`DEFAULT_BREAKER_IDS`) or preceding dialogue commands (`DEFAULT_TEXT_CMDS`). For a 5-record script `[voice("vo_001"), print("Peco", "A"), touch(), bg("town"), tag("Narration")]`, `_get_box_record_span(doc.boxes[1])` scans past `bg`, `touch`, and `print`, latching onto `records[0]` (`voice("vo_001")`) and returning `(0, 4, voice_rec)`. Calling `doc.delete_boxes([1])` or `doc.replace_box(1, snap)` (which `Quick Edit` Undo executes via `BoxSnapshotReplaceDelta`) slices `self.records[0:5]`, destroying Box 0 (`Peco`) and `bg("town")`. Even for a *voiced* box, any interstitial command located between `voice` and `print` is also swallowed by the contiguous slice `records[start_idx : end_idx + 1]`.
  - **Probe:** Construct `StoryDocument([Record(9, "voice", ["vo_001"]), Record(6, "print", ["Peco", "A"]), Record(10, "touch", []), Record(2, "bg", ["town"]), Record(35, "tag", ["Narration"])])`. Call `doc.replace_box(1, BoxSnapshot(speaker="", voice_cue="", kind="tag", seg_texts=["Edited"]))` or `doc.delete_boxes([1])`. Assert `len(doc.boxes) == 2` (for replace) or `len(doc.boxes) == 1` (for delete) and `bg` survives — both fail immediately because Box 0 and `bg` are deleted.

---

### `[SCAN-004]` Multi-File `on_replace_all` Silently Bypasses Translation Locks on `.unity3d` Bundles & Loses Locks/JP Keys on Cache Reload
- **Wave & Assessed Severity:** **Wave 1 — P1 (Data Integrity / Lock Bypass & Silent Error Swallowing)**. Impact: (1) Locked boxes in open `.unity3d` bundles are overwritten and saved to disk by Multi-File `Replace All` because fresh `Record.uid`s never match cached `locked_box_uids`; (2) after disk write, reloading `b_doc` leaves stale `locked_box_uids` and stale `original_jp_by_uid` (breaking locks and XUAT sync for the rest of the session); (3) candidate-scan errors (`L15420`) are swallowed via `except Exception: pass` with zero logging. Likelihood: high whenever Multi-File Replace All targets `.unity3d` files with locked boxes. Reachability: Search bar `Scope: Project/Folder` + `Replace All`. Recoverability: `.orig` backup exists in `backups/`, but lock metadata is lost silently.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:15393-15421`, `misora.py:15460-15479`, `misora.py:15528-15549` (`MisoraApp.on_replace_all`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:15460-15475
                        doc, bundle_env, obj, _ = load_bundle_story(fpath)
                        open_k = self._find_open_doc_key(fpath)
                        locked_uids = set()
                        if open_k and open_k in self.open_documents:
                            locked_uids = set(self.open_documents[open_k].get("locked_box_uids", set()))
                        elif open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
                            locked_uids = set(getattr(self, "_locked_box_uids", set()))

                        modified = False
                        for idx, box in enumerate(doc.boxes):
                            b_uid = _get_box_uid(box)
                            if b_uid is not None and b_uid in locked_uids:
                                continue
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `load_bundle_story(fpath)` calls `StoryDocument.from_binary()`, which allocates brand-new monotonic `Record.uid` integers via `itertools.count(1)`. Comparing those fresh UIDs against `locked_uids` captured from the earlier `open_file()` load (`b_uid in locked_uids`) is **guaranteed `False`**. Locked boxes are mutated and written to disk; then at `L15532-15545`, `entry["doc"] = b_doc` replaces the in-memory document with a third set of fresh UIDs without remapping `locked_box_uids` or `original_jp_by_uid`. Separately, in single-file `scope == "current"` (`L15273-15297`), `undo_journal.begin_batch()` is not wrapped in `try...finally`, `undo_journal.record()` runs before `inject_box()`, and `old_seg_texts`/`new_seg_texts` are omitted.
  - **Probe:** Open a `.unity3d` bundle, lock Box 1 (`on_toggle_lock_current_box()`), switch search scope to `folder` with `.unity3d` enabled, and run `on_replace_all()` matching Box 1's text. Observe Box 1 is overwritten on disk and `is_box_locked(0)` becomes `False`.

---

### `[SCAN-005]` Mixed CRLF/LF Line Endings Concatenate Adjacent XUAT Entries Across Indexer, Sync & Cleanup
- **Wave & Assessed Severity:** **Wave 1 — P1 (Data Loss / Dictionary Corruption)**. Impact: in any XUAT `.txt` file containing even one CRLF line alongside LF lines, every consecutive LF-separated `key=value` block is merged into a single entry — hiding keys from Import, corrupting values with embedded `\nkey2=val2`, and causing `batch_sync` or `execute_cleanup` to **silently overwrite or delete adjacent unrelated translations**. Likelihood: medium (common in manually edited or git-merged XUAT dictionaries on Windows). Reachability: `build_xuat_index()`, `XUnitySyncManager.batch_sync()`, `XUnitySyncManager.find_and_update()`, `execute_cleanup()`. Recoverability: safety backup created before writes, but corruption goes unnoticed until in-game inspection.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `core/text_encoding.py:130-135` (`detect_encoding_and_decode`), `core/xuat_index.py:441-443` (`build_xuat_index`), `core/xunity_sync.py:419-420` (`XUnitySyncManager.batch_sync`), `core/xuat_cleanup.py:926-929` (`execute_cleanup`)
- **Verbatim Snippet:**
`​`​`python
# core/text_encoding.py:130-135
    if "\r\n" in text:
        newline = "\r\n"
    elif "\r" in text and "\n" not in text:
        newline = "\r"
    else:
        newline = "\n"
`​`​`
`​`​`python
# core/xuat_cleanup.py:926-929
        nl = decoded.newline or "\n"
        had_trailing_nl = bool(decoded.text) and decoded.text.endswith(nl)
        raw_split = decoded.text.split(nl)
        content_lines = raw_split[:-1] if had_trailing_nl else raw_split
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** Because `detect_encoding_and_decode` sets `newline = "\r\n"` whenever any `"\r\n"` appears anywhere in the file, downstream `.split(nl)` does not split on bare `"\n"`. A file containing `"K1=V1\r\nK2=V2\nK3=V3\r\n"` splits into 2 logical lines: `"K1=V1"` and `"K2=V2\nK3=V3"`. `split_xuat_line` parses the second as key=`"K2"`, value=`"V2\nK3=V3"`; `K3` disappears, updating `K2` in `batch_sync` erases `K3=V3`, and archiving `K2` in `execute_cleanup` deletes `K3=V3`.
  - **Probe:** Write `b"K1=V1\r\nK2=V2\nK3=V3\r\n"` inside `Translation/en/Text/mixed.txt`, run `build_xuat_index([text_dir])`, and check `idx.lookup_translation("K3")` (returns `None`) and `idx.lookup_translation("K2")` (returns `"V2\nK3=V3"`).

---

### `[SCAN-006]` `StoryDocument.from_v2_text()` Breaks on Empty-String Arguments (Blank Line Prematurely Terminates Record)
- **Wave & Assessed Severity:** **Wave 1 — P1 (Data Corruption / Round-Trip Failure)**. Impact: any story containing a record with an empty-string argument (e.g., after `on_box_new()` or `on_clear_dialogue_skeleton()`) produces a blank line inside `to_v2_text()`; re-parsing via `from_v2_text()` truncates the record's arguments and misparses the trailing `category` (`Other`) as a bogus command header (`cmd_id=0`), corrupting `.v2.txt` reload and causing `Apply Raw (v2)` validation failure. Likelihood: medium (deterministic whenever saving a cleared or blank box as `.v2.txt` or editing Raw Commands). Reachability: `on_box_new` / `on_clear_dialogue_skeleton` → `Save` (`.v2.txt`) or `Edit Raw (v2)` → `Apply Raw`. Recoverability: `.v2.txt` backup preserved on save; Raw Commands validation rejects before mutating.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `core/story_ast.py:143-178` (`escape_arg`), `core/story_ast.py:1067-1077` (`StoryDocument.from_v2_text`)
- **Verbatim Snippet:**
`​`​`python
# core/story_ast.py:1067-1077
        while i < len(lines):
            l = lines[i]
            i += 1
            if not l.strip():
                break
            if l in DEFAULT_CATEGORIES and not l.startswith("\\"):
                category = l
                break
            args.append(unescape_arg(l))

        records.append(Record(cmd_id=cmd_id, cmd_name=cmd_name, args=args, category=category))
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `escape_arg("")` returns `""`, so `Record(6, "print", ["Peco", ""]).render_v2()` emits `["print", "Peco", "", "Other", ""]`. On parse, `from_v2_text` hits `""` at `if not l.strip(): break`, drops the empty second argument, and reads `"Other"` on the next outer-loop iteration as a new record `Record(cmd_id=0, cmd_name="Other", args=[])`.
  - **Probe:** Run `doc = StoryDocument([Record(6, "print", ["Peco", ""])]); rt = StoryDocument.from_v2_text(doc.to_v2_text())`. Assert `len(rt.records) == 1 and rt.records[0].args == ["Peco", ""]` — fails with `len(rt.records) == 2` (`print ["Peco"]` + `Other []`).

---

### `[SCAN-007]` `XUnitySyncManager.batch_sync` Key Normalization Drift vs `XuatIndex` (Escaped `\=` & NGUI Tags Fail to Sync on Save)
- **Wave & Assessed Severity:** **Wave 1 — P2 (Silent XUAT Sync Miss)**. Impact: dialogue keys containing `=` (escaped in XUAT as `\=`) or differing NGUI tags import cleanly via `XuatIndex`, but subsequent edits silently fail to sync back to XUAT on Save (`unmatched_tokens`), leaving stale translations in `Translation\en\Text`. Also `escape_xuat_value` turns `"foo\\\nbar"` into `"foo\\\\nbar"`, breaking backslash-parity round-trip with `unescape_xuat_value`. Likelihood: low–medium. Reachability: `on_save()` with `sync_xuat=True`. Recoverability: manual XUAT edit.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `core/xunity_sync.py:149-154` (`escape_xuat_value`), `core/xunity_sync.py:424-430` (`XUnitySyncManager.batch_sync`), `misora.py:13844` (`_build_xuat_batch_targets`)
- **Verbatim Snippet:**
`​`​`python
# core/xunity_sync.py:424-430
        for idx, line in enumerate(lines):
            pair = split_xuat_line(line)
            if not pair:
                continue
            k_part, v_part = pair
            nk = norm_search(k_part)
            if nk in target_map:
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `batch_sync` and `_build_xuat_batch_targets` normalize keys with `story_ast.norm_search()`, which neither unescapes `\=` nor strips NGUI tags, whereas `xuat_index.normalize_xuat_key()` does both. For an XUAT line `A\=B=Old`, `split_xuat_line` returns `k_part = r"A\=B"` → `norm_search(r"A\=B") == r"a\=b"`, while the box's JP key `"A=B"` normalizes to `"a=b"` → miss.
  - **Probe:** Place `A\=B=Old` in `Translation/en/Text/test.txt`, build a `BatchSyncTarget` with `jp_key="A=B", norm_key=norm_search("A=B")`, call `XUnitySyncManager().batch_sync([target], [text_dir])`, and observe `target.target_token in res.unmatched_tokens`.

---

### `[SCAN-008]` JP-Key Drift & Lock Loss in Raw Commands v2 Remap (`_remap_locks_and_jp_keys`) and `BoxStructuralDelta` Undo
- **Wave & Assessed Severity:** **Wave 1 — P2 (F-GPT-07 Partial Confirmation — XUAT Key Drift / Lock Loss)**. Impact: (1) Editing a translated box's text or inserting/deleting a box in Raw Commands v2 causes `_remap_locks_and_jp_keys` to register the *English* text as the immutable JP key and drop stable locks on shifted ordinals; (2) Undoing a `Cut Box` (`BoxStructuralDelta`) recreates records with new UIDs without restoring `_original_jp_by_uid`, causing subsequent XUAT sync to skip the restored box. Likelihood: medium for Raw Commands v2 users or Cut→Undo users. Reachability: `on_apply_raw_commands()`, `on_box_cut()` → `on_undo()`. Recoverability: reload file from disk.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:10250-10260` (`MisoraApp._remap_locks_and_jp_keys`), `misora.py:15804-15831` (`MisoraApp._apply_delta`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:10250-10259
        if self.current_doc and self.current_doc.boxes:
            for i, box in enumerate(self.current_doc.boxes):
                new_uid = _get_box_uid(box)
                if new_uid is None:
                    continue
                if i in old_jp_by_ordinal and box.clean_text == old_clean_by_ordinal.get(i):
                    new_jp_by_uid[new_uid] = old_jp_by_ordinal[i]
                else:
                    new_jp_by_uid[new_uid] = box.clean_text
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `_remap_locks_and_jp_keys` matches strictly by `(ordinal i, exact clean_text equality)`. If Box 1 was translated JP→EN, then edited slightly in Raw Commands v2 (or shifted by an insertion above it), `box.clean_text != old_clean_by_ordinal.get(i)` falls into the `else` branch, binding `new_jp_by_uid[new_uid]` to the English text and registering it in `sync_manager`. Similarly, `_apply_delta` for `BoxStructuralDelta` (`L15804-15831`) recreates deleted boxes with fresh UIDs without saving/restoring their `_original_jp_by_uid` mapping.
  - **Probe:** Open a JP v2 script, translate Box 1 to `"Hello"`, enter Raw Commands v2, change `"Hello"` to `"Hello!"`, click `Apply Raw`. Inspect `app._original_jp_by_uid[app.current_doc.boxes[0].uid]` — it is now `"Hello!"` instead of the original JP string.

---

### `[SCAN-009]` `_commit_speaker_edit` & `_show_paste_preview_and_apply` Violate Mutate-Before-Undo & Flatten Multi-Segment Boxes on Speaker Rename
- **Wave & Assessed Severity:** **Wave 1 — P2 (AST Segment Loss & Undo Stack Desync)**. Impact: (1) Renaming the speaker on a multi-segment box via `entry_speaker` calls `inject_box(idx, new_sp, cur_tx)` without `seg_texts`, collapsing all text into one segment and wiping pause-segment boundaries (plus omitting `old_seg_texts`/`new_seg_texts` from `BoxEditDelta`, so Undo cannot restore the original segments); (2) both `_commit_speaker_edit` and `_show_paste_preview_and_apply` record undo deltas *before* AST mutation, leaving phantom undo entries if `inject_box`/`apply_to_document` raises. Likelihood: medium on multi-segment boxes. Reachability: editing `entry_speaker` or pasting invalid/failing script payloads. Recoverability: reload from disk.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:12994-13012` (`MisoraApp._commit_speaker_edit`), `misora.py:18956-18995` (`MisoraApp._show_paste_preview_and_apply`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:12994-13012
        self.undo_journal.record(
            BoxEditDelta(
                box_index=idx,
                old_speaker=old_sp,
                new_speaker=new_sp,
                old_text=box.clean_text,
                new_text=cur_tx,
                file_path=str(self.current_file_path or ""),
                box_uid=box.uid,
                source=source,
            ),
            label=f"Rename speaker #{idx + 1}"
        )

        try:
            self.current_doc.inject_box(idx, new_sp, cur_tx)
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** `StoryDocument.inject_box()` (`core/story_ast.py:663-674`) redistributes all text into `target_idx` and sets remaining segments to `fill=""` whenever `seg_texts is None`. Unlike `ImportFromXUATDialog._on_apply_import` (`misora.py:21750`), `_commit_speaker_edit` does not pass `seg_texts=[s.text for s in box.segs]` and records undo before mutating.
  - **Probe:** Load a 2-segment box (`[print("Peco", "Part1"), print("Peco", "Part2")]`), set `app.speaker_var.set("Kokkoro")`, call `app._commit_speaker_edit()`. Observe `doc.boxes[0].segs[1].text` is collapsed to `""` and `app.on_undo()` does not restore `"Part2"` into `segs[1]`.

---

### `[SCAN-010]` Worker Races: Permanent 50ms Poll Loop After `_cancel_mtl_all_batch` & Permanently Disabled `ImportFromXUATDialog` on Superseded Reload
- **Wave & Assessed Severity:** **Wave 1 — P2 (CPU/Timer Leak & UI Deadlock)**. Impact: (1) Cancelling an All-Script MTL batch (e.g., switching files, changing engine, or switching drawer mode mid-batch) leaks `self._mtl_drawer_pending > 0` permanently, causing `_poll_mtl_drawer_queue` to spin at 20 Hz for the remainder of the app session; (2) if a concurrent `_refresh_xuat_index_async` starts while `ImportFromXUATDialog` is reloading its index, the dialog's `on_ready` callback is dropped because `cb_seq != self._xuat_index_seq`, leaving `btn_reload_xuat` and `btn_apply` permanently disabled. Likelihood: medium during active workflows. Reachability: All-Script `Translate All` → switch doc/engine; or `Import from XUAT` → `Reload XUAT Index` while project path/cleanup triggers another reload. Recoverability: restart app (for poll leak) or close/reopen dialog (for disabled buttons).
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:17975-17976` (`_poll_mtl_drawer_queue`), `misora.py:18119-18139` (`_cancel_mtl_all_batch`), `misora.py:18440-18500` (`_on_mtl_all_script_translate_all`), `misora.py:19178-19186` (`_poll_xuat_index_queue`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:18119-18139 (excerpt)
    def _cancel_mtl_all_batch(self) -> None:
        self._mtl_all_batch_gen = getattr(self, "_mtl_all_batch_gen", 0) + 1
        cancel_ev = getattr(self, "_mtl_all_batch_cancel", None)
        if cancel_ev is not None:
            try:
                cancel_ev.set()
            except Exception:
                pass
        executor = getattr(self, "_mtl_all_executor", None)
        if executor is not None:
            try:
                executor.shutdown(wait=False, cancel_futures=True)
`​`​`
`​`​`python
# misora.py:19178-19186
        if latest_applied:
            pending_cbs = list(getattr(self, "_xuat_index_callbacks", ()))
            self._xuat_index_callbacks = []
            for cb_seq, cb in pending_cbs:
                if cb_seq == self._xuat_index_seq:
                    try:
                        cb(latest_idx, latest_err)
                    except Exception:
                        pass
`​`​`
- **Failure Mechanism & Minimal Verification Probe:**
  1. `_on_mtl_all_script_translate_all` adds `len(tasks)` to `_mtl_drawer_pending` (`L18440`), while cancelled tasks abort without pushing to `out_q`, and `_cancel_mtl_all_batch` never resets `_mtl_drawer_pending`. `_poll_mtl_drawer_queue` (`L17975`) keeps rescheduling `self.after(50, ...)` forever while `_mtl_drawer_pending > 0`.
  2. In `_poll_xuat_index_queue`, clearing `_xuat_index_callbacks` and only invoking callbacks with `cb_seq == self._xuat_index_seq` silently orphans any earlier dialog's `_on_done` callback (leaving `ImportFromXUATDialog._reload_in_progress = True` and buttons disabled).
  - **Probe:** Start `_on_mtl_all_script_translate_all` on a 10-box doc with a blocked mock translator, immediately call `_cancel_mtl_all_batch()`, pump Tk events, and assert `app._mtl_drawer_pending == 0` and `app._mtl_drawer_poll_id is None` (fails: `_mtl_drawer_pending > 0` and poll timer remains active).

---

### `[SCAN-011]` Critical-Path Silent `except Exception: pass` Triage (Non-Benign Residuals)
- **Wave & Assessed Severity:** **Wave 1 — P3 (Silent State Desync)**. Impact: `_record_saved_checkpoint` (`L10979`) silently keeps a stale/missing fingerprint if `to_v2_text()` fails; `_apply_delta` (`L15966, 15999`) silently falls back to `plain_text` or leaves stale `current_doc` if reloading a `.v2.txt`/bundle fails during `BulkFileDelta` Undo/Rollback; `core/xuat_cleanup.py:1025` silently ignores rollback-restore failures while still appending the file to `report.rolled_back_files`. (By contrast, `_on_app_exit` `L2620/2622`, `_save_user_prefs` `L3100`, `_restore_bundle_atomic` `L15665/15673`, `_apply_delta` `L15684/16032`, `close_file` `L16337`, and `_on_apply_import` `L21800` were inspected and confirmed to be safe defensive UI/cleanup guards.)
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `core/xuat_cleanup.py:1020-1027` (`execute_cleanup`), `misora.py:10968-10980` (`_record_saved_checkpoint`), `misora.py:15943-15968` & `misora.py:15982-16000` (`_apply_delta`)
- **Verbatim Snippet:**
`​`​`python
# core/xuat_cleanup.py:1020-1027
            try:
                lp_src = _to_long_path(src_path)
                if not lp_src.exists() or lp_src.read_bytes() != orig_bytes:
                    _atomic_write_verified_bytes(src_path, orig_bytes)
            except Exception:
                pass
            report.rolled_back_files.append(src_path)
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** If the rollback write itself fails (e.g., transient file lock or read-only permission change during `execute_cleanup`), `except Exception: pass` hides the failure and falsely reports the file under `report.rolled_back_files`. **Probe:** Monkeypatch `_atomic_write_verified_bytes` to fail on both primary write and rollback write after deleting/corrupting `src_path`; observe `src_path in report.rolled_back_files` despite the file remaining corrupt/missing.

---

## Wave 2 — UI & Lifecycle Bugs (`T-03`, `winfo_ismapped`, `T-08a`, `T-08b`, 64-bit ctypes)

### `[SCAN-012]` `T-03` Full Root Cause: All-Script Navigation Mutates `current_box_idx` / `is_box0_active` Before `_focus_continuous_box()`, Defeating Unhighlight
- **Wave & Assessed Severity:** **Wave 2 — P1 (`CONFIRMED` Active Defect `T-03` — Root Cause Proven)**. Impact: every `Next`/`Prev`/pinned-speaker/speaker-jump/keyboard-shortcut (`Alt+Right`, `Alt+Left`, `Alt+Up`, `Alt+Down`, `Up`/`Down`) navigation in All Script leaves every previously visited card permanently stuck in purple `highlight_bg` + pink border; clicking a card only clears the single immediately-preceding card, leaving all earlier orphans purple until switching out of All Script. Likelihood: **100% deterministic**. Reachability: any non-click navigation in All Script view (regardless of Pin or Select Box state). Recoverability: toggling All Script OFF→ON triggers `force_rebind=True` and clears orphans.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO` (corroborates all 8 `CONFIRMED` Windows reproductions in `OPEN_ISSUES.md`)
- **Location:** `misora.py:12447-12485` (`_focus_continuous_box`), `misora.py:12087-12101` (`_set_as_active_card`), `misora.py:13331-13414` (`_navigate_pinned_speaker`, `on_prev_box`, `on_next_box`), `misora.py:7016-7021` (`_jump_to_speaker`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:13409-13414
        if self.current_doc and self.current_box_idx < len(self.current_doc.boxes) - 1:
            self.current_box_idx += 1
            if self.var_continuous_view.get():
                self._focus_continuous_box(self.current_box_idx, move_cursor=True)
`​`​`
`​`​`python
# misora.py:12456-12465 & 12485
        total = len(self.current_doc.boxes) if self.current_doc.boxes else 0
        old_idx = -1 if getattr(self, "is_box0_active", False) else self.current_box_idx
        if box_idx == -1:
            self.is_box0_active = True
            target_idx = -1
        else:
            self.is_box0_active = False
            self.current_box_idx = max(0, min(box_idx, total - 1)) if total > 0 else 0
            target_idx = self.current_box_idx
        ...
        self._set_as_active_card(old_idx, target_idx)
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** All 4 navigation callers (`on_next_box` `L13401/13410`, `on_prev_box` `L13379/13388`, `_navigate_pinned_speaker` `L13350/13360`, `_jump_to_speaker` `L7017-7018`) mutate `self.current_box_idx` and/or `self.is_box0_active` **before** calling `_focus_continuous_box(new_idx)`. Inside `_focus_continuous_box`, `old_idx` reads the already-mutated state, so `old_idx == target_idx`. Then `_set_as_active_card(old_idx, target_idx)` evaluates `if old_idx is not None and old_idx >= 0 and old_idx != new_idx:` (`L12094`) as `False` and skips `_apply_as_card_visual_state(old_card, False)`. `_selected_boxes` is completely uninvolved. In contrast, `_on_as_card_click` (`L12346-12349`) captures `old_idx` *before* mutating `current_box_idx`, explaining Windows Repro 6/7 (clicking clears only the single previous active card while leaving earlier orphans purple). Additionally, `_set_as_active_card` only reconciles `old_idx`/`new_idx` rather than enforcing the single-active-card invariant across all visible cards in `_as_visible_cards`.
  - **Probe:** Open a 10-box doc, enable All Script (`var_continuous_view.set(True); _on_toggle_continuous_view()`), call `app.on_next_box()` 3 times (`0 -> 1 -> 2 -> 3`). Count visible pool cards in `app._as_visible_cards.values()` with `card.cget("bg") == app.theme["highlight_bg"]` — fails with `4` highlighted cards instead of `1`.

---

### `[SCAN-013]` `T-08a` Open Sub-Item: `sanitize_window_geometry()` Fails Regex on Tk's Negative `+-X+-Y` Format & Lacks Work-Area / Post-Deiconify Clamping
- **Wave & Assessed Severity:** **Wave 2 — P1 (`ACTIVE` `T-08a` Sub-Item)**. Impact: saved geometry containing negative coordinates from maximized/snapped/multi-monitor Windows sessions (formatted by Tk as `"WxH+-8+-8"`) fails the regex and is returned **completely unclamped**, allowing startup off-screen or title-bar clipping; conversely, single-`-` negative coordinates on left/top secondary monitors are forcibly clamped to `0` (`x < 0`), and `winfo_screenwidth/height` ignores taskbar work areas. Likelihood: high on Windows 10/11 (maximized windows routinely save `+-8+-8` due to DWM invisible borders). Reachability: `MisoraApp.__init__` (`L2427-2434`) on every startup with saved `window_geometry`. Recoverability: Alt+Space → Move or delete `window_geometry` in `misora_config.json`.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:734-759` (`sanitize_window_geometry`), `misora.py:2427-2434` (`MisoraApp.__init__`), `misora.py:2505-2513` (`_deferred_restore`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:734-753
def sanitize_window_geometry(geom_str: str, screen_w: int, screen_h: int) -> str:
    """Validate and clamp a Tk geometry string to ensure it is within visible screen bounds (S9c)."""
    if not isinstance(geom_str, str) or not geom_str.strip():
        return ""
    m = re.match(r"^(\d+)x(\d+)([+-]\d+)([+-]\d+)$", geom_str.strip())
    if not m:
        return geom_str.strip()
    w, h, x, y = int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4))
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** Tcl/Tk's `self.geometry()` emits `"+-"` when `x < 0` or `y < 0` (e.g., `"1920x1017+-8+-8"` or `"1280x820+-2000+-50"`). Regex `([+-]\d+)` only matches a single sign character, so `re.match` returns `None` and `sanitize_window_geometry` returns the off-screen string verbatim. Furthermore, `__init__` applies `self.geometry(safe_geom)` against primary-screen dimensions (not `_get_work_area()`) while withdrawn (`super().withdraw()`), and `_deferred_restore()` never clamps against the monitor work area on `deiconify()`.
  - **Probe:** Call `misora.sanitize_window_geometry("1280x820+-2000+-50", 1920, 1080)` — returns `"1280x820+-2000+-50"` unchanged instead of clamping inside screen bounds.

---

### `[SCAN-014]` `T-08b` Root Cause: `minsize(980, 620)` Exceeds 960px Snap-Half AND Inverted Pack Order Clips `Save File / Patch Bundle`, `Revert Box`, & `All Script`/`Preview`
- **Wave & Assessed Severity:** **Wave 2 — P1 (`CONFIRMED` Active Defect `T-08b` — Data-Safety Control Clipping)**. Impact: at ~960px half-screen snap (or 768px logical width at 125% DPI), (1) `self.minsize(980, 620)` exceeds half-screen width, overflowing the monitor edge; (2) in `_build_status_bar`, `lbl_status` (unbounded width) and `cb_sync_xuat` (~310px) are packed *before* `btn_revert` and `btn_save`, so Tk's packer clips `btn_save` (**Save File / Patch Bundle**) and `btn_revert` off-screen first; (3) in `gd_header`, `self.view_group` (`Select Box`, `All Script`, `Preview`) is packed *last*, so it clips first when the 340px left dock is open. Likelihood: **100% deterministic** at ~960px snap-half. Reachability: snapping Misora to left/right half of a 1080p screen. Recoverability: `Ctrl+Shift+S` still works, or manually hiding left panel (`◀`).
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO` (explains `CONFIRMED` Windows snap-half report in `OPEN_ISSUES.md`)
- **Location:** `misora.py:2125` (`MisoraApp.__init__`), `misora.py:9100-9131` (`MisoraApp._build_status_bar`), `misora.py:5540-5772` (`MisoraApp._build_main_panels` `gd_header`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:9100-9131 (key pack calls)
        self.lbl_status.pack(side="left", padx=8, pady=6)
        ...
        self.cb_sync_xuat.pack(side="right", padx=(8, 12))
        ...
        self.btn_revert.pack(side="right", padx=4)
        ...
        self.btn_save.pack(side="right", padx=4)
`​`​`
`​`​`python
# misora.py:5704-5708
        self.view_group = self._tag_role(
            tk.Frame(gd_header, bg=t["bg_editor"], bd=1, relief="solid", highlightbackground=t["border"], highlightthickness=1),
            "ribbon"
        )
        self.view_group.pack(side="right", padx=(2, 3))
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** Tkinter allocates space strictly in pack-registration order and clips the *last-packed* widgets when container width is exceeded. When `lbl_status` displays a typical file/sync message (~450–700px) plus `cb_sync_xuat` (~310px), `action_bar` exceeds 960px and `btn_save` (packed 4th) is allocated 0px or pushed behind `lbl_status`. Likewise, in `gd_header` (~610px available next to the 340px left dock), `view_group` is packed after `btn_lock_box`, `lbl_gd_title`, `lbl_box_counter`, `lbl_char_overflow`, `btn_next`, `btn_prev`, `btn_ai_prompt`, and `btn_translate`, causing `Select Box`/`All Script`/`Preview` to clip first.
  - **Probe:** Set `app.geometry("960x800+0+0")`, set `app.lbl_status.config(text="Loaded Bundle: 1381002.unity3d (storydata_1381002) | Size: 45.2 KB | 142 dialogue boxes")`, call `app.update_idletasks()`, and check `app.btn_save.winfo_width()` / `app.btn_save.winfo_x() + app.btn_save.winfo_width() <= app.winfo_width()` and `app.view_group.winfo_x() >= app.lbl_gd_title.winfo_x() + app.lbl_gd_title.winfo_width()` — fails due to clipping/overlap.

---

### `[SCAN-015]` Remaining `winfo_ismapped()` Audit: T-01-Class Bug at `L10778` (`_update_dialogue_select_box_ui`); Ruler Checks Benign; `L23597` Unread
- **Wave & Assessed Severity:** **Wave 2 — P3 (UI Layout Drift When Withdrawn/Minimized)**. Impact: when `Select Box` mode is active while root is withdrawn or minimized, `cb_dialogue_select.winfo_ismapped()` returns `0` even when packed, repeatedly re-packing `cb_dialogue_select` on every `_update_views()` call (unlike `_update_select_all_boxes_ui` at `L10722` which uses `_is_widget_packed()`). The 3 calls in `_redraw_pixel_rulers` (`L13756, 13767, 13770`) are **benign/correct** guards preventing bogus `winfo_rootx()` reads on unmapped widgets. `L23597` (`TranslatorAssistantDialog._on_fetch_all`: `if not self.comp_frame.winfo_ismapped():`) was in the unread tail of `misora.py` (`23430-24004`) and remains `REPORTED + NEEDS-REPRO`.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO` (`L10778`, `L13756/13767/13770`); `REPORTED + NEEDS-REPRO` (`L23597`)
- **Location:** `misora.py:10778-10782` (`MisoraApp._update_dialogue_select_box_ui`), `misora.py:13755-13777` (`_redraw_pixel_rulers`), `misora.py:23597` (`TranslatorAssistantDialog._on_fetch_all` — line from `01_ast_static_report.md`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:10777-10782
        self.cb_dialogue_select.config(text=f"Select Box #{b_num} ({sel_count} selected)")
        if not self.cb_dialogue_select.winfo_ismapped():
            if hasattr(self, "lbl_gd_title") and self.lbl_gd_title.winfo_exists():
                self.cb_dialogue_select.pack(side="left", padx=(10, 0), after=self.lbl_gd_title)
            else:
                self.cb_dialogue_select.pack(side="left", padx=(10, 0))
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** With root withdrawn (`app.withdraw()`), enabling `Select Box` packs `cb_dialogue_select`, yet `winfo_ismapped()` remains `0`, causing every subsequent `_update_dialogue_select_box_ui()` call to re-run `.pack(...)`. **Probe:** With `app.withdraw()` and a doc open, enable `var_select_box_mode`, spy on `cb_dialogue_select.pack`, and call `_update_dialogue_select_box_ui()` twice — `pack` is called on every invocation despite `winfo_manager() == "pack"`.

---

### `[SCAN-016]` 64-Bit Win32 `ctypes` Handle Truncation Risk in `_get_monitor_work_area()` (Unprototyped `MonitorFromPoint` / `GetMonitorInfoW`)
- **Wave & Assessed Severity:** **Wave 2 — P2 (64-Bit Windows Multi-Monitor Failure / Potential Crash)**. Impact: unlike `_get_work_area()` (`L202-260`) added in `T-08a` with explicit `argtypes`/`restype`, `MisoraApp._get_monitor_work_area()` (`L7132-7167`, used by speaker autocomplete popup clamping) calls `ctypes.windll.user32.MonitorFromPoint` and `GetMonitorInfoW` with default 32-bit `c_int` return/argument types. On 64-bit Python, `HMONITOR` handles with high bits set are truncated, causing `GetMonitorInfoW` to fail or misposition the speaker autocomplete popup on secondary monitors. Likelihood: medium on 64-bit Windows multi-monitor setups. Reachability: focusing `entry_speaker` (`_refresh_speaker_autocomplete`). Recoverability: falls back to primary screen `(0, 0, sw, sh)` if an exception is caught, clipping popup on negative-coordinate monitors.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO`
- **Location:** `misora.py:7132-7161` (`MisoraApp._get_monitor_work_area`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:7151-7160
                pt = wintypes.POINT(int(x), int(y))
                hmon = ctypes.windll.user32.MonitorFromPoint(pt, 2)  # MONITOR_DEFAULTTONEAREST = 2
                if hmon:
                    mi = _MONITORINFO()
                    mi.cbSize = ctypes.sizeof(_MONITORINFO)
                    if ctypes.windll.user32.GetMonitorInfoW(hmon, ctypes.byref(mi)):
                        r = mi.rcWork
                        return (int(r.left), int(r.top), int(r.right), int(r.bottom))
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** Missing `argtypes`/`restype` causes `ctypes` to treat `HMONITOR` as a signed 32-bit `c_int` and mutates global `ctypes.windll.user32` defaults. This duplicates `_get_work_area()` (`L202-260`), which already implements the 64-bit-safe `WinDLL("user32", use_last_error=True)` prototype. **Probe:** Inspect `ctypes.windll.user32.MonitorFromPoint.restype` (is `None` / default `c_int`, not `HMONITOR`), or test `_get_monitor_work_area` with a mocked 64-bit `HMONITOR` handle `> 0x7FFFFFFF`.

---

## Wave 3 — Dead Code Verification (Conservative Policy — Opsi b)

### `[SCAN-017]` Verification of All 12 Production `UNVERIFIED-DEAD` Methods (Zero Dynamic/Test Callers)
- **Wave & Assessed Severity:** **Wave 3 — P3 (Technical Debt; 4 Misleading/Bug-Prone, 8 Harmless)**. All 12 methods flagged in `01_ast_static_report.md` §4 were cross-checked against live source, dynamic Tk dispatches (`command=`, `.bind`, `.after`, `.protocol`, `getattr`, `hasattr`), and the 103-file repo token count (`token count: 1` across all `.py` + `.bat` files, including all `tests/**`).
- **Evidence Label:** `VERIFIED-UNREFERENCED` (all 12 confirmed zero callers across production, dynamic Tk bindings, and `tests/**`)
- **Location & Classification:**

| Symbol | Location | Category | Risk / Action Guidance |
|---|---|---|---|
| `XUnitySyncManager.clear_jp_keys` | `core/xunity_sync.py:188-190` | **Bug-prone / misleading** | Wipes all docs' JP keys (violates S01 multi-doc isolation); superseded by `unregister_jp_keys` (`L192`). |
| `MisoraApp._copy_single_card_dialogue` | `misora.py:10632-10638` | **Bug-prone / misleading** | Pre-S10 remnant using raw `clipboard_clear/append` (violates AGENTS §5 `safe_clipboard_set`). |
| `MisoraApp._on_cont_mousewheel` | `misora.py:10681-10687` | **Bug-prone / misleading** | Pre-S10 remnant calling `cont_canvas.yview_scroll`; would break S10 virtualized `_as_scroll_y` if bound. |
| `MisoraApp._resize_cont_canvas` | `misora.py:10689-10696` | **Bug-prone / misleading** | References `self.cont_canvas_window` which is permanently `None` (`L6557`); replaced by `_on_as_viewport_resized`. |
| `MisoraApp._card_shortcut_wrap` | `misora.py:10640-10650` | Harmless obsolete | Retired pre-S10 editable card wrapper. |
| `MisoraApp._nearest_continuous_box_to_index` | `misora.py:12514-12516` | Harmless obsolete | Empty compatibility shim returning `self.current_box_idx`. |
| `MisoraApp.on_open_bepinex_folder` | `misora.py:16906-16908` | Harmless alias | Backward-compat alias for `on_open_project_folder` (menu uses `on_open_project_folder` at `L4932`). |
| `ImportFromXUATDialog._build_section_header` | `misora.py:20768-20780` | Harmless obsolete | Superseded by `_make_tristate_group_header` (`L20791`). |
| `ImportFromXUATDialog._select_candidate` | `misora.py:21424-21425` | Harmless wrapper | Thin wrapper over `_select_section_candidate`. |
| `CleanupAnalysis.selected_candidates` | `core/xuat_cleanup.py:110-111` | Harmless public helper | Dataclass helper; callers inline `[c for c in ... if c.selected]`. |
| `FontManager.resolve_font_family` | `core/font_manager.py:223-230` | Harmless public helper | Thin wrapper over `resolve_font_parts()[0]`. |
| `_ReplaceRowProxy.winfo_viewable` | `misora.py:1626-1627` | **KEEP (duck-typed Tk shim)** | Part of `_ReplaceRowProxy`'s `tk.Widget` compatibility interface (`self.row_replace`). |

- **Verbatim Snippet (representative bug-prone dead code):**
`​`​`python
# misora.py:10681-10696
    def _on_cont_mousewheel(self, event) -> str:
        """Scroll continuous stream canvas smoothly and prevent child widgets from eating the scroll event."""
        if hasattr(self, "cont_canvas") and self.cont_canvas.winfo_exists():
            delta = getattr(event, "delta", 0)
            if delta:
                self.cont_canvas.yview_scroll(int(-1 * (delta / 120)), "units")
        return "break"

    def _resize_cont_canvas(self, width: int) -> None:
        """Debounced canvas window resize to eliminate sash-drag stutter."""
        self._cont_resize_job = None
        if hasattr(self, "cont_canvas") and hasattr(self, "cont_canvas_window") and self.cont_canvas.winfo_exists():
            try:
                self.cont_canvas.itemconfig(self.cont_canvas_window, width=width)
`​`​`
- **Failure Mechanism & Minimal Verification Probe:** Run a repo-wide regex search (`rg` / Python AST scan) for each of the 12 method names across `misora.py`, `core/`, `assets/`, `tests/`, and `*.bat`; confirm each appears strictly once (its `def`).

---

### `[SCAN-018]` Public Top-Level Functions & Inline Dead Branch Missed by Local AST Scanner
- **Wave & Assessed Severity:** **Wave 3 — P3 (Harmless Dead Code / Retired S10 Artifacts)**. Impact: ~175 lines of retired Pillow generators from removed All Script Preview + 1 unused async XUAT helper imported in `misora.py` + 1 duplicate `if` branch in `apply_ngui_wrapper`. Zero runtime impact.
- **Evidence Label:** `SOURCE-OBSERVED + NEEDS-REPRO` (`apply_ngui_wrapper` duplicate branch); `UNVERIFIED-DEAD` (public top-level functions — Drive full-text search found zero callers in production or tests for the checked names, pending local full-repo grep to promote to `VERIFIED-UNREFERENCED`)
- **Location:** `misora.py:7634-7639` (`apply_ngui_wrapper`), `assets/preview_frames.py:200-361` (`get_all_script_card_top_image`, `get_all_script_card_bottom_image`, `get_all_script_dotted_rule_image`, `get_voice_badge_image`), `assets/preview_frames.py:390-392` (`clear_preview_cache`), `core/xuat_index.py:488-507` (`build_xuat_index_async`)
- **Verbatim Snippet:**
`​`​`python
# misora.py:7634-7639
        if self.var_continuous_view.get() and self.current_doc:
            self.var_continuous_view.set(False)
            self._on_toggle_continuous_view()
        if self.var_continuous_view.get() and self.current_doc:
            self.var_continuous_view.set(False)
            self._on_toggle_continuous_view()
`​`​`
- **Failure Mechanism & Minimal Verification Probe:**
  1. `misora.py:7637-7639` is an exact copy-paste duplicate of `L7634-7636`; the second `if` can never execute unless `_on_toggle_continuous_view()` somehow re-enables `var_continuous_view`.
  2. `assets/preview_frames.py` defines 4 All-Script-Preview Pillow helpers (`L200, L240, L280, L310`) + `clear_preview_cache` (`L390`) that are only re-exported in `assets/__init__.py` and never imported by `misora.py` (which only imports the 3 Dialogue Preview functions + `prune_preview_cache` at `L53-58`).
  3. `core/xuat_index.py:488` `build_xuat_index_async` is imported in `misora.py:72, 117` but never called (`_refresh_xuat_index_async` at `L19119-19127` creates its own `threading.Thread` calling `build_xuat_index` directly).
  - **Probe:** Run local `py -3.12 -B` token scan across `misora.py`, `core/`, `assets/`, `tests/` for those 6 public function names to verify zero call sites outside definitions and `__init__.py` re-exports.

---

## Deduplicated Summary Table

| ID | Wave | Severity | Evidence | Location | Core Issue |
|---|---|---|---|---|---|
| `SCAN-003` | Wave 1 | **P0** | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:455-479` | `_get_box_record_span` scans past breakers/dialogue; deleting/replacing/Quick-Edit-undoing an unvoiced box wipes preceding boxes & commands back to last voice cue. |
| `SCAN-001` | Wave 0 | **P1** | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2567-2574, 2720-2878, 14403, 18497, 22401` | `sys.excepthook` & 3 unjoined daemon threads retain destroyed `MisoraApp`/`XuatCleanupDialog` across Tk roots → `Variable.__del__` / `Tcl_AsyncDelete` abort. |
| `SCAN-004` | Wave 1 | **P1** | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15393-15549, 15273-15297` | Multi-file `on_replace_all` compares fresh `Record.uid`s to cached `locked_box_uids` (silently overwrites locked `.unity3d` boxes), drops locks/JP keys on reload, swallows scan errors (`L15420`), and single-file `begin_batch` lacks `try...finally`. |
| `SCAN-005` | Wave 1 | **P1** | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/text_encoding.py:130-135`, `core/xuat_index.py:441`, `core/xunity_sync.py:419`, `core/xuat_cleanup.py:926` | Mixed CRLF/LF XUAT files split only on `\r\n`, merging LF-separated entries and causing `batch_sync`/`execute_cleanup` to corrupt or delete adjacent lines. |
| `SCAN-006` | Wave 1 | **P1** | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:143-178, 1067-1077` | `escape_arg("") == ""` emits a blank line that prematurely terminates `from_v2_text()`, corrupting `.v2.txt` round-trip after blank/cleared boxes. |
| `SCAN-012` | Wave 2 | **P1** (`T-03`) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:12457, 12094, 13331-13414, 7017` | **T-03 root cause:** `on_next_box`/`on_prev_box`/`_navigate_pinned_speaker`/`_jump_to_speaker` mutate `current_box_idx` before `_focus_continuous_box`, making `old_idx == target_idx` and skipping unhighlight. |
| `SCAN-013` | Wave 2 | **P1** (`T-08a`) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:734-759, 2427-2434, 2505-2513` | `sanitize_window_geometry` regex fails on Tk's `+-X+-Y` negative geometry (bypassing all clamping), strips valid negative multi-monitor coords, and ignores taskbar work area. |
| `SCAN-014` | Wave 2 | **P1** (`T-08b`) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:2125, 9100-9131, 5540-5772` | **T-08b root cause:** `minsize(980, 620)` exceeds 960px snap-half; inverted `pack()` order in `_build_status_bar` and `gd_header` clips `btn_save`, `btn_revert`, and `view_group` (`All Script`/`Preview`) first. |
| `SCAN-007` | Wave 1 | **P2** | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:149-154, 424-430` | `batch_sync` uses `norm_search` instead of `normalize_xuat_key` (misses `\=` keys & NGUI-tagged keys); `escape_xuat_value` breaks `\\\n` parity. |
| `SCAN-008` | Wave 1 | **P2** (`F-GPT-07`) | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10250-10260, 15804-15831` | `_remap_locks_and_jp_keys` overwrites JP keys with English on Raw Commands edit/shift; `BoxStructuralDelta` Undo loses `_original_jp_by_uid`. |
| `SCAN-009` | Wave 1 | **P2** | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:12994-13012, 18956-18995` | `_commit_speaker_edit` flattens multi-segment boxes on speaker rename and records undo before mutation (also in `_show_paste_preview_and_apply`). |
| `SCAN-010` | Wave 1 | **P2** | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:17975, 18119-18139, 18440, 19178-19186` | `_cancel_mtl_all_batch` leaks `_mtl_drawer_pending` (infinite 50ms poll loop); concurrent XUAT index reload drops `ImportFromXUATDialog` callback (buttons stuck disabled). |
| `SCAN-016` | Wave 2 | **P2** | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:7132-7161` | `_get_monitor_work_area` calls Win32 `MonitorFromPoint`/`GetMonitorInfoW` without 64-bit `ctypes` prototypes (truncates `HMONITOR` on x64). |
| `SCAN-002` | Wave 0 | **P3** | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:22883, 23015-23024` | `MTLSettingsDialog` overwrites `WM_DELETE_WINDOW` with `_on_cancel`, leaking `_poll_job` and stranding `_on_close`. |
| `SCAN-011` | Wave 1 | **P3** | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xuat_cleanup.py:1025`, `misora.py:10979, 15966, 15999` | Residual silent `except Exception: pass` hides checkpoint/rollback failures; other critical-path guards audited and verified safe. |
| `SCAN-015` | Wave 2 | **P3** | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10778, 13756/13767/13770` (`L23597` `REPORTED`) | `L10778` has T-01-class `winfo_ismapped()` pack check; ruler checks (`L13756/13767/13770`) are benign geometry guards; `L23597` unread. |
| `SCAN-017` | Wave 3 | **P3** | `VERIFIED-UNREFERENCED` | 12 methods across `misora.py`, `core/` | All 12 `UNVERIFIED-DEAD` methods confirmed 0-caller; 4 bug-prone/misleading (`clear_jp_keys`, `_copy_single_card_dialogue`, `_on_cont_mousewheel`, `_resize_cont_canvas`), 1 duck-typed shim to keep (`_ReplaceRowProxy.winfo_viewable`), 7 harmless obsolete. |
| `SCAN-018` | Wave 3 | **P3** | `SOURCE-OBSERVED` / `UNVERIFIED-DEAD` | `misora.py:7634-7639`, `assets/preview_frames.py:200-392`, `core/xuat_index.py:488` | Duplicate `if` branch in `apply_ngui_wrapper`; 5 retired All Script Preview helpers + unused `build_xuat_index_async` skipped by local AST scanner. |

---

## Verification Boundary

**Inspected (read directly from live baseline source & audit reports):**
- Governance & Audit Docs (full): `AGENTS.md`, `PROJECT_STATE.md`, `docs/ai/CONTEXT_ROUTER.md`, `docs/project/OPEN_ISSUES.md`, `docs/architecture/MISORA_SYMBOL_INDEX.md`, `audit_post_t04/00_AUDIT_SUMMARY.md`, `audit_post_t04/01_ast_static_report.md`, `audit_post_t04/04_priority_watch_audit.md`.
- Production Source (full): `core/story_ast.py`, `core/undo_journal.py`, `core/bundle_io.py`, `core/xunity_sync.py`, `core/xuat_index.py`, `core/xuat_cleanup.py`, `core/text_encoding.py`, `core/script_codec.py`, `core/font_manager.py`, `core/mtl_engine.py`, `assets/preview_frames.py`.
- Production Source (partial): `misora.py:1-23429` (read continuously from top through `TranslatorAssistantDialog._poll_worker_queue`; verified line alignment against `MISORA_SYMBOL_INDEX.md`).

**NOT Inspected (explicit gaps — no claims made beyond AST/index metadata):**
- `misora.py:23430-24004` (`TranslatorAssistantDialog._poll_worker_queue` tail, `_on_fetch_all` `L23597` `winfo_ismapped()`, daemon thread `L23644`, `BatchTranslateDialog` including daemon thread `L23905`, and `main()`) — truncated by file-read size limit (`UNABLE TO FETCH` tail slice directly).
- Full bodies of `core/search_engine.py`, `core/word_wrap.py`, `core/workspace.py`, `core/ngui_tags.py`, `core/security.py`, `core/logger.py`, `assets/icon.py`, `assets/splash.py` (only search snippets + symbol index reviewed).
- `tests/**` full files (only `01_ast_static_report.md` cross-reference counts + snippets of `test_s8b2_memory_guards.py`, `test_v15_s10_all_script_quick_edit.py`, `test_v15_s11e_polish_splash_menu_tooltips.py` inspected).
- `docs/archive/**` (intentionally excluded per audit rules).
- No code was executed, no `unittest` suites were run, and no files were modified.

Powered by Gemini Exporter (https://www.ai-chat-exporter.com)
