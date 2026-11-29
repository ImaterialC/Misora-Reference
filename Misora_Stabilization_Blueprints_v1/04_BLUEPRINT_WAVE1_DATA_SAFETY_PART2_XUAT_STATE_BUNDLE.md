# WAVE 1 BLUEPRINT (PART 2) — XUAT INTEGRITY, STATE SAFETY, JP-KEYS & BUNDLE EDGE CASES (`1.4.15.8` – `1.4.15.11`)

**Wave Objective:** Close all remaining Wave 1 data-safety defects across mixed-EOL XUAT files, key normalization/escaping, rollback/state divergence, JP-key provenance, dialog worker guards, and bundle edge cases.  
**Canonical Entries Covered in Part 2:** `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-021`, `MAP-022`, `MAP-023`, `MAP-024`, `MAP-025`, `MAP-026`, `MAP-027`, `MAP-028`, `MAP-030`, `MAP-031`, `MAP-032`, `MAP-033`, `MAP-034`, `MAP-035`, `MAP-037`, `MAP-060`, `MAP-063`, `MAP-064` (23 canonical entries).

---

## Session 8 — `STAB-W1-05` (Target `v1.4.15.8`) — Mixed CRLF/LF XUAT Splitting & Cleanup Safety

**Canonical IDs:** `MAP-023` (P2), `MAP-037` (P2 conditional, confirmation-gated), `MAP-026` (P3).

### Technical Fix Designs

1. **`MAP-023` — Mixed CRLF/LF XUAT Files Merging Neighboring Entries (`core/text_encoding.py:127-132`; `core/xunity_sync.py:299-300, 424-425, 573-581`; `core/xuat_index.py:441-442`; `core/xuat_cleanup.py:936`):**
   - **Root Cause:** Readers/writers detect one dominant newline (`
` or `
`) and run `text.split(newline)`. On a mixed-EOL file where `
` dominates, any `
`-terminated line is glued onto the next entry, corrupting lookup AND causing updates to the first key to swallow/delete the following entry on write.
   - **Fix Design:**
     - Add a shared helper in `core/text_encoding.py` (e.g., `split_lines_universal(text: str)` or `splitlines(keepends=True)` helper) that splits on `
`, `
`, and `
` accurately without gluing mixed lines.
     - On read (`xuat_index.py`, `xunity_sync.py`, `xuat_cleanup.py`): iterate universally split lines (`text.splitlines()`).
     - On write (`xunity_sync.py`, `xuat_cleanup.py`): preserve each untouched line's original line ending (or normalize safely per `detect_encoding_and_newline` without merging entries) — **CRITICAL:** verify trailing-newline preservation and zero silent loss of neighboring entries when updating line 1 of `b"JP1=EN1
JP2=EN2
JP3=EN3
"`.

2. **`MAP-037` — `is_xuat_file_meaningfully_empty(Path)` False-Empty on Comment-Leading Mixed-EOL Input (`core/xuat_cleanup.py:367-380, 1033-1044, 1049+`):**
   - **Root Cause:** For `b"# comment
JP=EN
"`, splitting on `
` turns the entire file into one line starting with `"# comment..."`, so the comment check skips it and returns `True` (meaningfully empty).
   - **Fix Design:** Use universal line splitting (`splitlines()`) inside `is_xuat_file_meaningfully_empty()` for BOTH `Path` and `str` branches.
   - **Invariant:** Preserve Step-6 `"never auto-delete"` contract (`delete_empty_xuat_files()` remains confirmation-gated with backup).

3. **`MAP-026` — `execute_cleanup()` Reporting Failed Restore Inside `rolled_back_files` (`core/xuat_cleanup.py:1025-1028`):**
   - **Root Cause:** If restoring a backup fails during rollback, `except` logs/appends to `errors`, yet the path still gets appended to `rolled_back_files`.
   - **Fix Design:** Append to `rolled_back_files` ONLY inside the `try:` block AFTER restore succeeds (or inside `else:`), never after a failed restore.

### Likely File Allowlist
- `core/text_encoding.py`, `core/xunity_sync.py`, `core/xuat_index.py`, `core/xuat_cleanup.py`
- New regression test file `tests/test_stab_w1_05_xuat_mixed_eol_cleanup.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.8`, etc.) + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first tests:
  1. Mixed-EOL XUAT file `b"JP1=EN1
JP2=EN2
JP3=EN3
"`: indexing sees all 3 keys; `batch_sync` updating `JP1` preserves `JP2=EN2` and `JP3=EN3` verbatim on disk.
  2. Exact `MAP-037` repro: `is_xuat_file_meaningfully_empty(Path)` on `b"# comment
JP=EN
"` returns `False`.
  3. Simulated restore failure in `execute_cleanup()` records the path in `errors` and does NOT include it in `rolled_back_files`.
- Regression suites: `test_p3_s10_xuat_integrity.py`, `test_s8b3_encoding_detection.py`, `test_v15_s07_xuat_cleanup_archive.py`, `test_v15_s11_xuat_archiving_progress.py`, `test_v15_s11b2_xuat_batch_sync.py`.

---

## Session 9 — `STAB-W1-06` (Target `v1.4.15.9`) — XUAT Key Normalization, Escape Parity & Decode Reporting

**Canonical IDs:** `MAP-024` (P2), `MAP-063` (P2/P3), `MAP-025` (P3), `MAP-027` (P3 — test-only API).

### Technical Fix Designs

1. **`MAP-024` — Key Normalization Mismatch Between `batch_sync` vs `XuatIndex` (`core/xunity_sync.py:435`, `misora.py:13847` vs `core/xuat_index.py:113-136`):**
   - **Root Cause:** `XuatIndex` normalizes keys with `normalize_xuat_key()` (unescaping `\=` and stripping NGUI tags), whereas `batch_sync` uses `norm_search` (lacking `\=` unescaping and NGUI stripping), causing keys containing `\=` or NGUI tags to be found by index/import yet fail to sync on Save.
   - **Fix Design:** Align `batch_sync` key matching with `normalize_xuat_key()` (matching via canonical normalized key while still respecting exact-key priority if multiple variants exist so ambiguous collisions never overwrite the wrong line).

2. **`MAP-063` — `escape_xuat_value()` Backslash-Before-Newline Parity Bug (`core/xunity_sync.py:149-154` vs `core/xuat_index.py` `unescape_xuat_value`):**
   - **Root Cause:** `unescape_xuat_value` counts backslash parity before `n`/`r`/`=`, while `escape_xuat_value` does not escape backslashes preceding newline/escape sequences — corrupting `"foo\
bar"` or literal `"
"` on round-trip.
   - **Fix Design:** Audit the exact XUnity.AutoTranslator escaping grammar implemented by `unescape_xuat_value()` in `core/xuat_index.py`, then fix `escape_xuat_value()` so `unescape_xuat_value(escape_xuat_value(s)) == s` holds for all edge cases (`"a
b"`, `"a\nb"`, `"a\
b"`, `"a=b"`, `"a\=b"`, trailing `\`).
   - **Invariant:** Verify zero regressions on existing `test_p3_s10_xuat_integrity.py` and `test_v15_s11b2_xuat_batch_sync.py` XUAT formatting assertions.

3. **`MAP-025` — Silent Skip of Unreadable/Decode-Failed XUAT Files (`core/xunity_sync.py:231-232, 295-296, 421-422`):**
   - **Fix:** Instead of `except Exception: return/continue` silently, log the error and append the failed file path + reason to `io_failed` / scan error list so callers can distinguish genuine `unmatched` keys from unreadable files.

4. **`MAP-027` — `find_and_update()` Backup Drops `.txt` Extension & 1-Second Collision (`core/xunity_sync.py:325-331`, TEST-ONLY API):**
   - **Fix:** Preserve `.txt` extension (or match `batch_sync`'s collision-safe backup naming with microsecond/counter suffix) while keeping the `find_and_update()` signature intact (protected test-only API — NEVER delete).

### Likely File Allowlist
- `core/xunity_sync.py`, `core/xuat_index.py` (only if shared normalizer export needed), `misora.py` (only `L13847` if caller normalization must match)
- New regression test file `tests/test_stab_w1_06_xuat_norm_escape_parity.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.9`, etc.) + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first tests:
  1. Key containing `\=` and NGUI tag `[FF0000]...[-]` indexed by `XuatIndex` ALSO matches and updates in `batch_sync`.
  2. Round-trip property tests for `unescape_xuat_value(escape_xuat_value(s)) == s` across single/double/triple backslashes before `
`, `n`, `=`, and trailing backslashes.
  3. Unreadable XUAT file during `batch_sync` is recorded in `io_failed` (not silently ignored).
  4. Two rapid `find_and_update()` calls within the same second create two distinct backup files without clobbering the first or stripping `.txt`.

---

## Session 10 — `STAB-W1-07` (Target `v1.4.15.10`) — `BulkFileDelta` Rollback, Close/Open State & Prefs Hygiene

**Canonical IDs:** `MAP-018` (P2/P3), `MAP-019` (P3), `MAP-021` (P3), `MAP-032` (P3), `MAP-033` (P3), `MAP-034` (P4), `MAP-064` (P4).

### Technical Fix Designs

1. **`MAP-018` — `BulkFileDelta` Undo/Redo Silent `from_v2_text()` Fallthrough (`misora.py:15940-15974`, `L15966 except: pass`):**
   - **Fix:** Do NOT swallow `from_v2_text()` failures and do NOT set `dirty = False` when AST reload fails. Log error, keep/flag error state, and surface an explicit reload-failure warning to the user so subsequent Save cannot silently overwrite disk with stale AST.

2. **`MAP-019` — `BulkFileDelta` Rollback Swallowing Bundle Reload Failure (`misora.py:15985-16018`, `L15999 except: pass`):**
   - **Fix:** Track `reload_failures: list[str]`. If disk restore succeeded but in-memory bundle reload failed, NEVER display `"Safely Rolled Back"` unconditionally — report `"Disk restored, but failed to reload <files> in memory; please reopen before saving"` and flag/invalidate the stale open tab.

3. **`MAP-021` — `_record_saved_checkpoint()` Swallowing `to_v2_text()` Errors (`misora.py:10972-10980`, `L10979 except: pass`):**
   - **Fix:** Log the exception explicitly and clear/invalidate stale baseline snapshot rather than silently retaining an outdated checkpoint that corrupts future dirty-state comparison on Undo.

4. **`MAP-032` — `close_file()` Leaving Dangling `current_file_path` When Next File Is Missing (`misora.py:16316-16318, 9608-9611`):**
   - **Fix:** Check whether `open_file(next_file)` actually succeeded (or verify `current_file_path` updated); if `next_file` is missing on disk, try remaining open files or fall back cleanly to empty state (`_clear_editor_to_empty_state()`) so the editor never continues displaying the just-closed document.

5. **`MAP-033` — `_apply_delta()` Not Checking `open_file(target_file)` Result (`misora.py:15691-15695, 15714-15732`):**
   - **Fix:** After calling `open_file(target_file)`, assert `self.current_file_path` matches `target_file` (normalized); if `open_file` failed or returned early, abort applying the delta and log/notify instead of mutating an unrelated `current_doc`.

6. **`MAP-034` & `MAP-064` — Exit Prefs Save Failure & Orphan `.tmp` (`misora.py:3090-3092, 3103-3104, 2625-2626`):**
   - **`MAP-064`:** Wrap `os.replace(tmp, CONFIG_PATH)` in `try...except` that removes `tmp` (best-effort `os.unlink`) on failure so `misora_config.json.tmp` is never left orphaned.
   - **`MAP-034`:** Keep `AGENTS.md §6` save/close document compliance intact; when exit preference save fails, log cleanly at `WARNING` level and surface a non-blocking status/warning notice (without blocking app exit or violating `F-GPT-03`).

### Likely File Allowlist
- `misora.py` (strictly the 7 targeted state/rollback/prefs functions)
- New regression test file `tests/test_stab_w1_07_rollback_state_prefs.py`
- Governance/doc closeout files (`__init__.py` -> `1.4.15.10`, etc.) + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first unit tests covering all 7 IDs (`MAP-018`, `MAP-019`, `MAP-021`, `MAP-032`, `MAP-033`, `MAP-034`, `MAP-064`).
- Regression suites: `test_s1_open_file_safety.py`, `test_s2_dirty_contract.py`, `test_s3_document_close.py`, `test_p3_s06_doc_state_save.py`, `test_p3_s12_lifecycle_security.py`.

---

## Session 11 — `STAB-W1-08` (Target `v1.4.15.11`; *May Split into `11a` & `11b`*) — JP-Key Provenance, Worker Guards & Bundle Edge Cases

**Canonical IDs:** `MAP-013`, `MAP-014`, `MAP-015`, `MAP-060` (Sub-scope 11a) + `MAP-030`, `MAP-031`, `MAP-022`, `MAP-028`, `MAP-035` (Sub-scope 11b).  
*(Note: If Antigravity's read-only pre-check shows the combined diff exceeds safe single-session complexity, Gemini will split cleanly into `1.4.15.11` [Sub-scope 11a] and `1.4.15.12` [Sub-scope 11b], shifting subsequent version numbers by +1.)*

### Sub-Scope 11a — JP-Key Provenance & XUAT Clear Contract

1. **`MAP-013` (F-GPT-07) — Paste-Insert & Cut-Undo Losing Immutable JP-Key Provenance (`misora.py:11437-11438, 15795-15824`):**
   - **Fix:** Capture original immutable JP-key(s) alongside box clipboard payload and inside `BoxStructuralDelta` (for Cut/Delete); when Paste-Insert or Cut-Undo instantiates a box with a new `Record.uid`, register the preserved immutable JP-key onto the new UID so XUAT sync never silently skips it.

2. **`MAP-014` — Raw Commands v2 Registering English Text as Immutable JP-Key (`misora.py:10255-10266`, `_remap_locks_and_jp_keys()`):**
   - **Root Cause:** When translated English text is modified or box ordinals shift in Raw v2, the fallback registers `clean_text` (English) as the immutable JP source key.
   - **Fix:** Preserve old UID -> JP-key mapping via structural/index/text matching where possible; for truly unmapped/newly inserted boxes in Raw v2, ONLY register text as a JP-key if it passes Japanese-source provenance eligibility (or leave unregistered / mark ineligible rather than poisoning `jp_source_cache` with English text).

3. **`MAP-015` — Paste-Replace Not Calling `unregister_jp_keys(old_uid)` (`misora.py:11516-11520` vs `15774-15775`):**
   - **Fix:** Unregister `old_uid` cleanly when replacing a box (preserving the immutable JP-key on the replacement UID if semantics require keeping the slot's JP provenance, or unregistering orphaned UID to prevent unbounded cache growth).

4. **`MAP-060` (`misora.py:13854-13874`, `_clearable_xuat_sets()`):**
   - Implement the exact locked ruling from **Decision C** (`01_OPEN_CONTRACT_DECISIONS.md`; recommended C1: keep S11b2 clearing logic + add non-blocking skipped-ineligible UX/log notice).

### Sub-Scope 11b — Dialog Worker Guards, Bundle Edge Cases & Test-Coupling Removal

5. **`MAP-030` — `BatchTranslateDialog` Index-Only Apply Without Document-Identity Guard (`misora.py:23718, 23802-23810, 23875-23878, 23925-23930`):**
   - **Fix:** Mirror `TranslatorAssistantDialog`'s safety pattern: capture `(doc_file_path, doc_obj_id, box_uid, pre_hash)` per queued item and verify identity before applying results to `app.current_doc[b_idx]`. Skip & log on mismatch.

6. **`MAP-031` — Concurrent XUAT Reload Dropping `ImportFromXUATDialog` Callback (`misora.py:19178-19186`):**
   - **Fix:** Instead of silently discarding stale-seq callbacks and leaving Reload/Apply buttons permanently disabled, either queue/invoke completion cleanup to re-enable buttons with the latest index OR trigger a safe retry against the current `_xuat_index_seq`.

7. **`MAP-022` (`core/bundle_io.py:204-205, 300-306`):**
   - Implement the exact locked ruling from **Decision B** (`01_OPEN_CONTRACT_DECISIONS.md`; recommended B1: backward-compatible `expected_source_sha256` conflict detection + UI prompt, keeping 7-gate atomic write intact).

8. **`MAP-028` — `_get_raw_bytes()` Vacuous `b""` Fallback (`core/bundle_io.py:161-173, 216, 270`):**
   - **Fix:** Distinguish genuinely empty bytes `b""` from "accessor unavailable" (`None` / sentinel). When an object exposes neither `get_raw_data()` nor `raw_data`, log a structured diagnostic warning and verify presence/type explicitly instead of silently hashing `b""` on both sides.

9. **`MAP-035` — Production `write_atomic_encoded()` Inspecting Test Mock Attribute (`core/text_encoding.py:190-191`):**
   - **Fix:** Remove `hasattr(Path.write_text, "_mock_name")` from production `core/text_encoding.py` and update whichever unit test relied on mocking `Path.write_text` directly so it mocks the proper atomic temp-write boundary (or tests real temp files).

### Likely File Allowlist
- `misora.py`, `core/bundle_io.py`, `core/text_encoding.py`, `core/xunity_sync.py` (only if helper needed), plus updated mock in test affected by `MAP-035`
- New regression test file(s): `tests/test_stab_w1_08_jpkey_worker_bundle.py`
- Governance/doc closeout files + N-4 follow-up.

### Required TDD & Acceptance Criteria
- Failing-first tests covering all 9 IDs (`MAP-013`, `014`, `015`, `060`, `030`, `031`, `022`, `028`, `035`).
- Regression suites: `test_p3_s06_doc_state_save.py`, `test_p3_s10_xuat_integrity.py`, `test_p3_s22_import_xuat.py`, `test_v15_s11b_scanner_save_preview.py`, `test_v15_s11b2_xuat_batch_sync.py`, `test_s8b3_encoding_detection.py`.
