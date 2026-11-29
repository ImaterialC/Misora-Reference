# WAVE 1 BLUEPRINT (PART 2) — XUAT INTEGRITY, STATE SAFETY, JP-KEYS, WORKER GUARDS & BUNDLE FINGERPRINT (`STAB-W1-06`..`STAB-W1-11`)

**Wave Objective:** Close all remaining 29 canonical Wave 1 entries across 6 tightly scoped, non-overloaded sessions while upholding `AGENTS.md §4` (byte-exact preservation) and `AGENTS.md §6` (save/close safety).  
**Exact Canonical Entries Covered in Part 2 (29 canonical + `STAB-EXTRA-02`):** `MAP-012`, `013`, `014`, `015`, `017`, `018`, `019`, `020`, `021`, `022`, `023`, `024`, `025`, `026`, `027`, `028`, `029`, `030`, `031`, `032`, `033`, `034`, `035`, `037`, `038`, `039`, `060`, `061`, `063`, plus `STAB-EXTRA-02`.

---

## `STAB-W1-06` — Mixed-EOL XUAT Preservation & Cleanup Rollback Safety

**Exact Canonical IDs:** `MAP-023` (cleanup rollback report), `MAP-024` (`text_encoding` / `xuat_index` mixed-EOL), `MAP-033` (`batch_sync` mixed-EOL & unreadable skip), `MAP-034` (`xuat_cleanup` mixed-EOL line filtering), `MAP-037` (`is_xuat_file_meaningfully_empty(Path)` confirmation-gated false-empty).

### Technical Fix Designs

1. **Strictly ASCII CR/LF Line Splitter (NEVER `str.splitlines()`!):**
   - **Why `str.splitlines()` is FORBIDDEN here:** Python's `str.splitlines()` splits on Unicode separators (`\u2028`, `\u2029`, `\x85`, `\v`, `\f`, `\x1c..1e`) — corrupting XUAT entries containing U+2028 — AND strips trailing EOF newline distinctions.
   - **Shared Helper in `core/text_encoding.py`:** Add `split_lines_preserve_eol(text: str) -> List[Tuple[str, str]]` splitting ONLY on ASCII `\r\n`, `\n`, `\r` (e.g., via `re.finditer(r"([^\r\n]*)(\r\n|\r|\n|$)", ...)` handling empty trailing match cleanly), returning exact `(body, eol)` pairs such that `"".join(b + e for b, e in pairs) == text` is a mathematical identity!
   - **Byte-Exact Mixed-EOL Write Preservation (`MAP-024`, `MAP-033`, `MAP-034`):**
     - On read (`xuat_index.py`, `xunity_sync.py`, `xuat_cleanup.py`): iterate `body` from `split_lines_preserve_eol(text)`.
     - On write (`xunity_sync.py:581-593`, `xuat_cleanup.py:926-986`): update ONLY the `body` of modified lines while keeping every untouched line's original `eol` (and exact presence/absence of trailing EOF newline), rejoin `"".join(body + eol for body, eol in pairs)`, and call `write_atomic_encoded(..., newline=None)` so `encode_with_metadata()` does NOT normalize untouched lines to one global newline (`AGENTS.md §4`).
   - **Unreadable File Reporting in `batch_sync` (`MAP-033`, `L419-430`):** Add dedicated `scan_error_files: List[Tuple[str, str]] = field(default_factory=list)` on `BatchSyncResult` (do NOT conflate with `io_failed_files` tested by S11b2) and log each unreadable file.

2. **`MAP-037` — Confirmation-Gated False-Empty Fix (`core/xuat_cleanup.py:360-380, 1033-1044, 1049+`):**
   - Use `split_lines_preserve_eol()` in BOTH `Path` and `str` branches of `is_xuat_file_meaningfully_empty()`.
   - Preserve Step-6 `"never auto-delete"` contract (`delete_empty_xuat_files()` remains confirmation-gated with backup).

3. **`MAP-023` — `execute_cleanup()` Rollback Reporting (`core/xuat_cleanup.py:1020-1027`):**
   - Move `report.rolled_back_files.append(src_path)` INSIDE the `try:` block AFTER restore succeeds; on failure, append only to `report.errors` (never to `rolled_back_files`).

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_06_xuat_mixed_eol_cleanup.py` with **EXACT raw byte fixtures**:
  1. CRLF-dominant mixed-EOL `b"JP1=EN1\r\nJP2=EN2\nJP3=EN3\r\n"`: indexing sees all 3 keys; `batch_sync` updating `JP1` preserves exact `\n` on `JP2=EN2\n` and `\r\n` on `JP3=EN3\r\n` byte-for-byte.
  2. LF-dominant mixed-EOL `b"JP1=EN1\nJP2=EN2\r\nJP3=EN3\n"`: no stray `\r` leaks into parsed values; updating `JP1` preserves untouched bytes and exact trailing-newline presence/absence + BOM preservation.
  3. Bare-CR (`\r`) and Unicode U+2028 (`"JP1=EN1\u2028still_line1\r\n"`) remain a single entry (NOT split at U+2028).
  4. **Exact `MAP-037` repro:** `is_xuat_file_meaningfully_empty(Path)` on `b"# comment\nJP=EN\r\n"` returns `False` (and `str` branch likewise).
  5. `MAP-023`: simulated restore failure populates `report.errors` and excludes the failed path from `report.rolled_back_files`.
  6. `MAP-033`: unreadable XUAT file populates `result.scan_error_files`.
- Regression suites: `test_p3_s10_xuat_integrity.py`, `test_s8b3_encoding_detection.py`, `test_v15_s07_xuat_cleanup_archive.py`, `test_v15_s11_xuat_archiving_progress.py`, `test_v15_s11b2_xuat_batch_sync.py`.

---

## `STAB-W1-07` — XUAT Key Normalization, Escape Parity, Index Edges & Legacy `find_and_update`

**Exact Canonical IDs:** `MAP-022` (legacy protected `find_and_update`), `MAP-038` (`core/xuat_index.py` edge cases), `MAP-063` (`escape_xuat_value` + `batch_sync` key normalization drift).

### Technical Fix Designs

1. **`MAP-063` — Reconciled Escape/Unescape Grammar & 2-Tier `batch_sync` Key Matching (`core/xunity_sync.py:149-154, 424-430`; `core/xuat_index.py:66-97`):**
   - **Mathematical Reconciliation of `escape_xuat_value` vs `unescape_xuat_value`:**
     - Audit `core/xuat_index.py:66-97` alongside existing assertions in `test_p3_s10_xuat_integrity.py`, `test_p3_s22_import_xuat.py::test_probe_1`, and `test_v15_s11b2_xuat_batch_sync.py`.
     - Because current `unescape_xuat_value` returns `bs[:-1] + "\n"` for odd `len(bs)` (always yielding an EVEN number of backslashes before `\n`), reconcile BOTH `escape_xuat_value()` and `unescape_xuat_value()` consistently against official XUnity.AutoTranslator escaping semantics (or explicitly document & enforce the exact supported subset if S10/S22 locks `\\n` verbatim — escalate ONLY if S10/S22 tests contradict XUnity grammar).
   - **2-Tier Key Matching & Lazy Import (`batch_sync`):**
     - Import `normalize_xuat_key` via **function-scope lazy import** inside `core/xunity_sync.py` (preserving `tests/test_v15_s11b2_xuat_batch_sync.py::test_guard_1` bidirectional circular-import safety!).
     - Match in 2 tiers: **Tier 1** `normalize_xuat_key(..., strip_ngui=False)` (handles `\=` and `\n` with exact NGUI tag priority); fallback to **Tier 2** `strip_ngui=True` ONLY when Tier 1 finds no match, and never overwrite two colliding variants silently.

2. **`MAP-022` — Legacy Protected Test-Only API `find_and_update()` (`core/xunity_sync.py:262-331, 406-422`):**
   - Keep function signature intact (NEVER delete!).
   - Replace custom backup naming (`L325-331`) with existing `_default_backup_path()` (`core/xunity_sync.py:100`) so `.txt` is preserved and rapid calls within 1 second never collide.
   - Log/record unreadable files instead of silent `except: continue`.

3. **`MAP-038` — `core/xuat_index.py` Build Edge Cases:**
   - Audit and harden duplicate-key priority, UTF-8 BOM handling on line 1 (`\ufeff`), and decode/read error logging/reporting during index build so unreadable files are visible in index stats rather than silently dropped.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_07_xuat_norm_escape_index.py`:
  1. `MAP-063`: Key with `\=` and NGUI tag `[FF0000]...[-]` matches & updates in `batch_sync`; exact-tag vs plain collision honors Tier-1 priority; randomized/property round-trip tests across backslash/newline/`=` combinations; bidirectional subprocess import check passes.
  2. `MAP-022`: Two `find_and_update()` calls within 1 second create 2 distinct `.txt` backups without clobbering; unreadable file is logged/reported.
  3. `MAP-038`: UTF-8-BOM line-1 key parses without `\ufeff` prefix; duplicate keys follow deterministic precedence; unreadable file is recorded in index build stats.
- Regression suites: `test_p3_s10_xuat_integrity.py`, `test_p3_s22_import_xuat.py`, `test_v15_s11b2_xuat_batch_sync.py`, `test_stab_w1_06_xuat_mixed_eol_cleanup.py`.

---

## `STAB-W1-08` — `BulkFileDelta` Rollback, Open/Close State, Checkpoint & Prefs Hygiene

**Exact Canonical IDs:** `MAP-012` (`BulkFileDelta` `from_v2_text` fallthrough), `MAP-013` (`BulkFileDelta` rollback reload failure), `MAP-014` (`_apply_delta`/`close_file` unchecked `open_file`), `MAP-015` (`_record_saved_checkpoint` swallow), `MAP-018` (exit prefs save failure), `MAP-019` (`_on_apply_import` clearing `_xuat_cleanup_dialog`), `MAP-032` (`_apply_delta` error edges), `MAP-039` (`close_file`/`close_all_files` missing disk file), `MAP-061` (`_on_app_exit` flush-fail UX), plus `STAB-EXTRA-02` (`misora_config.json.tmp` orphan cleanup).

### Technical Fix Designs
1. **`MAP-012` & `MAP-013` (`misora.py:15940-16032`):**
   - On `from_v2_text()` failure during `BulkFileDelta` Undo/Redo (`L15966`): log error, NEVER fall through silently with `dirty = False`, mark entry `stale_disk_diverged = True`, and alert user.
   - Track `rollback_disk_failures` and `rollback_reload_failures` separately (`L15985-16032`); reuse `_snapshot_and_remap_doc_metadata()` from `STAB-W1-01` when reloading bundles; NEVER display `"Safely rolled back"` if either list is non-empty.
2. **`MAP-014`, `MAP-032`, `MAP-039` (`misora.py:9608-9611, 15665-15732, 16260-16367`):**
   - Make `open_file()` return `bool` (`True` on success, `False` on missing file/error — 100% backward-compatible).
   - Check return value in `close_file()` (if next open tab's disk file is missing, try remaining open tabs or cleanly invoke `_clear_editor_to_empty_state()` so no dangling closed document remains displayed) AND in all 6 `_apply_delta()` branches (`L15691, 15716, 15726, 15763, 15795, 15826`), aborting cleanly on `False` instead of mutating the wrong `current_doc`.
3. **`MAP-015` (`misora.py:10963-10980`):** Log `to_v2_text()` exception in `_record_saved_checkpoint()` and invalidate stale baseline explicitly with unit tests verifying dirty-state direction (never false-clean after failed checkpoint).
4. **`MAP-018`, `MAP-061`, `STAB-EXTRA-02` (`misora.py:2585-2628, 3090-3104`):**
   - `STAB-EXTRA-02`: Wrap `os.replace(tmp, CONFIG_PATH)` in `try...except` with best-effort `os.unlink(tmp)` on failure.
   - `MAP-018`: Return `bool` from `_save_user_prefs()`, log at `WARNING`/`ERROR` on exit failure without blocking exit or breaking `F-GPT-03` / `test_p3_s12_lifecycle_security.py`.
   - `MAP-061`: Add explicit structured log + status note when `_on_app_exit` aborts on `_flush_active_widget() == False` (preserving `AGENTS.md §6` compliance).
5. **`MAP-019` (`misora.py:21800-21802`):** In `_on_apply_import`, clear `self.app._xuat_cleanup_dialog = None` ONLY if `_on_close()` succeeded / dialog no longer `winfo_exists()`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_08_rollback_state_prefs.py` covering all 9 canonical IDs + `STAB-EXTRA-02`.
- Regression suites: `test_s1_open_file_safety.py`, `test_s2_dirty_contract.py`, `test_s3_document_close.py`, `test_p3_s06_doc_state_save.py`, `test_p3_s12_lifecycle_security.py`.

---

## `STAB-W1-09` — JP-Key Provenance, Per-Document Scoping & `MAP-060` XUAT Clear UX

**Exact Canonical IDs:** `MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060` (Locked Decision C1).

### Technical Fix Designs
1. **`MAP-025`, `MAP-029`, `MAP-030`, `MAP-031` (Clipboard / Paste / Clone / Cut-Undo Provenance):**
   - Propagate immutable original JP-key(s) inside internal `_box_clipboard` and `BoxStructuralDelta` (Cut/Delete Undo) onto newly allocated `Record.uid`s on Paste-Insert / Cut-Undo.
   - **External Clipboard Guard:** Pasting raw text from external system clipboard (without internal `_box_clipboard` provenance) MUST NEVER poison `jp_source_cache` by registering translated English text as an immutable JP key.
   - On `on_box_paste(mode="replace")` (`L11516-11520`), call `sync_manager.unregister_jp_keys([old_uid])`.
2. **`MAP-026` & `MAP-028` (`_remap_locks_and_jp_keys` & Per-Document `jp_source_cache` Scoping):**
   - In `_remap_locks_and_jp_keys()` (`misora.py:10250-10260`): preserve `old_jp_by_ordinal[i]` when box count is unchanged (even when English text was edited in Raw v2); use structural/content matching when ordinals shift; do NOT use a naive Japanese-character regex that falsely rejects valid numeric/symbol/`{playername}` boxes; unregister old UIDs via `sync_manager.unregister_jp_keys(old_uids)`.
   - Ensure `close_file()`, reload, and document replacement cleanly unregister closed-doc UIDs (`MAP-028`).
3. **`MAP-060` (Locked Decision C1):**
   - Keep `_clearable_xuat_sets()` clearing `(succeeded | unmatched) | ineligible/orphan` untouched.
   - Track deduplicated `meta["ineligible_box_count"]` (NOT `len(uids) + len(indices)`), guard empty/Box-0 fallback at `misora.py:14083`, and surface one concise non-blocking status + `INFO` log per Save when `ineligible_box_count > 0` and Sync XUAT is active.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py` covering all 7 canonical IDs (`MAP-025/026/028/029/030/031/060`), including external-paste non-poisoning, Raw v2 ordinal preservation, `unregister_jp_keys` on close/paste-replace, Box-0/empty-doc guard, and deduplicated `ineligible_box_count`.
- Regression suites: `test_p3_s07_undo_locks_raw.py`, `test_p3_s10_xuat_integrity.py`, `test_v15_s11b_scanner_save_preview.py`, `test_v15_s11b2_xuat_batch_sync.py`.

---

## `STAB-W1-10` — `BatchTranslateDialog` Guard, `_get_raw_bytes`, Mock Hygiene & Deepcopy Watch

**Exact Canonical IDs:** `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`.

### Technical Fix Designs
1. **`MAP-017` — `BatchTranslateDialog` Identity Guard & Multi-Segment Parity (`misora.py:23718, 23802, 23919-23947`):**
   - Mirror `TranslatorAssistantDialog`: capture `(file_path, doc_obj_id, box_uid, pre_src_hash)` per queued item and verify all 4 before writing to `app.current_doc[b_idx]`. Skip & log on mismatch.
   - Also record `old_seg_texts` / `new_seg_texts` on `BoxEditDelta` and `app._modified_box_uids.add(box_uid)`.
2. **`MAP-021` — `_get_raw_bytes()` Non-Vacuous Verification (`core/bundle_io.py:161-172`):**
   - Pre-flight grep ALL mock `env.objects` in `tests/` to ensure mocks implement `get_raw_data()` or `raw_data`.
   - Distinguish genuine empty `b""` from missing/failing accessor (`None`), raising `BundleIOError` (fail-closed) when a non-target object lacks both accessors so `AGENTS.md §4` non-target SHA-256 verification can never be vacuous.
3. **`MAP-027` — Remove `_mock_name` Branch from Production (`core/text_encoding.py:190-191`):**
   - Remove `hasattr(Path.write_text, "_mock_name")` from `write_atomic_encoded()`.
   - Update `tests/test_s2_dirty_contract.py::test_04` (confirmed source consumer) to mock the proper atomic write boundary (`Path.write_bytes` / `write_atomic_encoded`).
4. **`MAP-035` — `Box.__deepcopy__` Verification Watch (`core/story_ast.py:317`):**
   - Audit `Box.__deepcopy__` / `clone_boxes` multi-segment independence; fix if any shared-reference mutation is reproduced, and add a permanent isolation regression test.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py` covering `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`.
- Regression suites: `test_s2_dirty_contract.py`, `test_p3_s03_binary_v2.py`, `test_p3_s11_mtl_threading.py`, `test_s8b3_encoding_detection.py`.

---

## `STAB-W1-11` — Dedicated Session: Load-Time External Bundle Fingerprint (`MAP-020`, Decision B1)

**Exact Canonical ID:** `MAP-020` (`core/bundle_io.py:204-205, 300-303` + `misora.py` Open/Save/Replace/Rollback).

### Technical Fix Design (Locked Decision B1)
- Implement `capture_file_fingerprint(path) -> Tuple[int, int, str]` (`size`, `mtime_ns`, `sha256`) and optional `expected_source_sha256: Optional[str] = None` parameter on `save_bundle_story()`, raising `ExternalBundleModifiedError(BundleIOError)` on content-hash mismatch (fast-path `(size, mtime_ns)` before hashing; pre-check executed BEFORE `.bak` creation and UnityPy repack, while keeping all 7 existing atomic-write gates and intra-save check before `os.replace()` 100% intact).
- Keep `load_bundle_story()` 4-tuple return `(doc, env, target_obj, target_name)` unchanged.
- Store and refresh `entry["source_fingerprint"]` across ALL self-write/reload paths: `open_file()`, `on_save()`, `_save_document_entry()`, Save As, F5 reload, Multi-File Replace All (`STAB-W1-01`), and `BulkFileDelta` rollback (`STAB-W1-08`).
- Handle conflict via existing `messagebox` (Feature Freeze) offering *Reload from Disk / Overwrite Anyway / Cancel*:
  - *Cancel* or *Reload* returns `False` from `on_save()` (`AGENTS.md §6` / `F-GPT-03` exit-save compliance).
  - *Overwrite Anyway* retries with `expected_source_sha256=None` (still protected by intra-save check) and refreshes stored fingerprint from newly written bytes.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_11_bundle_external_fingerprint.py`:
  1. External file edit between Open and Save raises `ExternalBundleModifiedError` before creating `.bak` or writing disk.
  2. Unchanged file saves normally; mtime-only touch (same bytes) does NOT trigger false conflict.
  3. Caller omitting `expected_source_sha256` stays 100% backward-compatible.
  4. User *Overwrite Anyway* succeeds and updates stored fingerprint; subsequent Save succeeds cleanly.
  5. User *Reload* refreshes AST, env, object, locks, JP-keys, and stored fingerprint, and returns `False` to `close_file()`/`_on_app_exit()`.
  6. Multi-File Replace All and `BulkFileDelta` rollback refresh stored fingerprint so subsequent Save does not false-trigger.
- Regression suites: `test_p3_s03_binary_v2.py`, `test_s2_dirty_contract.py`, `test_s3_document_close.py`, `test_s9b_replace_all_bundle_safety.py`, `test_p3_s06_doc_state_save.py`.
