# WAVE 1 BLUEPRINT (PART 2) — XUAT INTEGRITY, STATE SAFETY, JP-KEYS, WORKER GUARDS & BUNDLE FINGERPRINT (`STAB-W1-06`..`STAB-W1-11`)

**Wave Objective:** Close all remaining 29 canonical Wave 1 entries across 6 tightly scoped sessions while upholding `AGENTS.md §4` (byte-exact preservation) and `AGENTS.md §6` (save/close safety).  
**Exact Canonical Entries Covered in Part 2 (29 canonical + `STAB-EXTRA-02`):** `MAP-012`, `013`, `014`, `015`, `017`, `018`, `019`, `020`, `021`, `022`, `023`, `024`, `025`, `026`, `027`, `028`, `029`, `030`, `031`, `032`, `033`, `034`, `035`, `037`, `038`, `039`, `060`, `061`, `063`, plus `STAB-EXTRA-02`.

---

## `STAB-W1-06` — Mixed-EOL XUAT Preservation (ALL Paths Including `find_and_update`) & Cleanup Rollback

**Exact Canonical IDs:** `MAP-023` (cleanup rollback report), `MAP-024` (`text_encoding` / `xuat_index` mixed-EOL), `MAP-033` (**P2** — `batch_sync` mixed-EOL silent neighbor deletion & unreadable skip), `MAP-034` (`xuat_cleanup` mixed-EOL line filtering), `MAP-037` (`is_xuat_file_meaningfully_empty(Path)` confirmation-gated false-empty).

### Technical Fix Designs
1. **Strictly ASCII CR/LF Line Splitter (NEVER `str.splitlines()`, Zero Spurious Trailing Pair):**
   ```python
   def split_lines_preserve_eol(text: str) -> List[Tuple[str, str]]:
       if not text:
           return []
       pairs: List[Tuple[str, str]] = []
       for m in re.finditer(r"([^\r\n]*)(\r\n|\r|\n|$)", text):
           if m.start() == len(text):
               break
           pairs.append((m.group(1), m.group(2)))
       return pairs
   ```
2. **Byte-Exact Mixed-EOL Coverage Across ALL 4 XUAT Readers/Writers (`AGENTS.md §4`):** Use `split_lines_preserve_eol(text)` on read + preserve per-line `eol` + `write_atomic_encoded(..., newline=None)` on write in: (1) `core/xuat_index.py`, (2) `core/xunity_sync.py::batch_sync()`, (3) `core/xunity_sync.py::find_and_update()` (protected test-only API parity), and (4) `core/xuat_cleanup.py`. Add `scan_error_files: List[Tuple[str, str]] = field(default_factory=list)` on `BatchSyncResult` (`MAP-033`).
3. **`MAP-037` (`core/xuat_cleanup.py:360-380, 1033-1044, 1049+`):** Use `split_lines_preserve_eol()` in BOTH `Path` and `str` branches of `is_xuat_file_meaningfully_empty()`, keeping `delete_empty_xuat_files()` confirmation-gated with backup.
4. **`MAP-023` (`core/xuat_cleanup.py:1020-1027`):** Move `report.rolled_back_files.append(src_path)` inside `try:` AFTER restore succeeds; append failed restores only to `report.errors`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_06_xuat_mixed_eol_cleanup.py` with **EXACT raw byte fixtures**:
  1. `split_lines_preserve_eol` unit tests (`""`, `"a"`, `"a\n"`, mixed).
  2. CRLF-dominant `b"JP1=EN1\r\nJP2=EN2\nJP3=EN3\r\n"`: indexing sees 3 keys; BOTH `batch_sync()` AND `find_and_update()` updating `JP2` preserve `JP3=EN3\r\n` and all untouched EOLs byte-for-byte.
  3. LF-dominant `b"JP1=EN1\nJP2=EN2\r\nJP3=EN3\n"`: zero stray `\r`, BOM & trailing-EOF-newline parity.
  4. Bare-CR (`\r`) and Unicode U+2028 (`"JP1=EN1\u2028still_line1\r\n"`) remain a single entry.
  5. **Exact `MAP-037` repro:** `is_xuat_file_meaningfully_empty(Path)` on `b"# comment\nJP=EN\r\n"` returns `False`.
  6. `MAP-023` failed restore excluded from `rolled_back_files`; `MAP-033` unreadable file recorded in `result.scan_error_files`.
- Regression suites: `test_p3_s10_xuat_integrity.py`, `test_s8b3_encoding_detection.py`, `test_v15_s07_xuat_cleanup_archive.py`, `test_v15_s11_xuat_archiving_progress.py`, `test_v15_s11b2_xuat_batch_sync.py`.

---

## `STAB-W1-07` — XUAT Key Normalization (Both Sides), Escape Parity, Index Edges & Legacy `find_and_update`

**Exact Canonical IDs:** `MAP-022` (**P4 test-only API** — verified zero production callers; protected, never delete), `MAP-038` (`core/xuat_index.py` edge verification), `MAP-063` (`escape_xuat_value` + `batch_sync` / `BatchSyncTarget.norm_key` parity).

### Technical Fix Designs
1. **`MAP-063` (`core/xunity_sync.py`, `core/xuat_index.py`, AND `misora.py` `BatchSyncTarget.norm_key`):**
   - Reconcile `escape_xuat_value()` + `unescape_xuat_value()` against `test_p3_s10`, `test_p3_s22::test_probe_1`, `test_v15_s11b2`, and XUnity.AutoTranslator grammar.
   - Align 2-tier key normalization on BOTH sides (`core/xunity_sync.py::batch_sync()` using **function-scope lazy import** to preserve `test_guard_1` bidirectional circular-import safety, AND `misora.py` `BatchSyncTarget.norm_key`): Tier 1 `strip_ngui=False` first, fallback to Tier 2 `strip_ngui=True` only when Tier 1 misses.
2. **`MAP-022` (`core/xunity_sync.py:262-331` — Test-Only Protected API):** Keep signature intact (NEVER delete!); switch backup naming (`L325-331`) to `_default_backup_path()` (`L100`) preserving `.txt` without 1-second collisions; log/record unreadable files.
3. **`MAP-038` (`core/xuat_index.py`):** Confirm BOM stripping, deterministic duplicate-key precedence, and whether UI surfaces `skipped_files`; close with focused regression tests.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_07_xuat_norm_escape_index.py` covering `MAP-063` (end-to-end `misora.py` + `batch_sync`, Tier-1 priority, round-trip property tests, bidirectional import subprocess), `MAP-022` (2 rapid backups + unreadable file + mixed-EOL), and `MAP-038`.
- Regression suites: `test_p3_s10_xuat_integrity.py`, `test_p3_s22_import_xuat.py`, `test_v15_s11b2_xuat_batch_sync.py`, `test_stab_w1_06_xuat_mixed_eol_cleanup.py`.

---

## `STAB-W1-08` — `BulkFileDelta` Rollback, Open/Close State, Checkpoint & Prefs Hygiene

**Exact Canonical IDs:** `MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061` *(DISMISSED as safety defect — `AGENTS.md §6` compliant; optional UX log/status note only without altering abort)*, plus `STAB-EXTRA-02` (`misora_config.json.tmp` orphan cleanup).

### Technical Fix Designs
1. **`MAP-012` & `MAP-013` (`misora.py:15940-16032`):** Never swallow `from_v2_text()` failures or set `dirty = False`; track `rollback_disk_failures` and `rollback_reload_failures` separately; reuse `_snapshot_and_remap_doc_metadata()` from `STAB-W1-01`; set `stale_disk_diverged = True` (`DEC-21`) and NEVER display `"Safely rolled back"` if either list is non-empty.
2. **`MAP-014`, `MAP-032`, `MAP-039` (`misora.py:9608-9611, 15665-15732, 16260-16367`):** Return `bool` from `open_file()`; check result in `close_file()` (try remaining open tabs or reset to `_clear_editor_to_empty_state()`) AND in all 6 `_apply_delta()` branches (`L15691, 15716, 15726, 15763, 15795, 15826`).
3. **`MAP-015` (`misora.py:10963-10980`):** Log `to_v2_text()` exception in `_record_saved_checkpoint()` and invalidate stale baseline explicitly (unit test verifying never false-clean).
4. **`MAP-018`, `MAP-061`, `STAB-EXTRA-02` (`misora.py:2585-2628, 3090-3104`):** Clean up `tmp` on `os.replace()` failure (`STAB-EXTRA-02`); return `bool` from `_save_user_prefs()` and log at `WARNING`/`ERROR` on exit failure without blocking exit (`MAP-018`, `F-GPT-03`); optionally add structured log/status note when `_on_app_exit` aborts on `_flush_active_widget() == False` while preserving exact `AGENTS.md §6` abort behavior (`MAP-061`).
5. **`MAP-019` (`misora.py:21800-21802`):** Clear `self.app._xuat_cleanup_dialog = None` ONLY if `_on_close()` succeeded and dialog no longer `winfo_exists()`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_08_rollback_state_prefs.py` covering all items above.
- Regression suites: `test_s1_open_file_safety.py`, `test_s2_dirty_contract.py`, `test_s3_document_close.py`, `test_p3_s06_doc_state_save.py`, `test_p3_s12_lifecycle_security.py`.

---

## `STAB-W1-09` — JP-Key Provenance (Live `insert_box` Target + Structural Signature Guard), Unregister Hygiene & `MAP-060`

**Exact Canonical IDs:** `MAP-025` *(target corrected to live `insert_box` / `_records_from_snapshot` at `core/story_ast.py:679-710` + `misora.py:9783-9786, 11105, 11437, 11662`; `clone_boxes` is test-only)*, `MAP-026`, `MAP-028` *(cross-doc UID collision DISMISSED; unregister-on-close/reload cache hygiene only)*, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060` (`DEC-19`).

### Technical Fix Designs
1. **`MAP-025`, `MAP-029`, `MAP-030`, `MAP-031`:** Propagate immutable JP-keys through internal `_box_clipboard` / `insert_box` and `BoxStructuralDelta` (Cut/Delete Undo) onto newly allocated `Record.uid`s; NEVER register raw external system-clipboard English text as an immutable JP-key; call `sync_manager.unregister_jp_keys([old_uid])` on `on_box_paste(mode="replace")` (`L11516-11520`).
2. **`MAP-026` & `MAP-028` (`_remap_locks_and_jp_keys` + Unregister Hygiene):**
   - **Structural-Signature Identity Rule (NEVER Ordinal-Only Remap!):** Equal box count does NOT prove identity (`[Box A, Box B]` -> `[Box B, Box A]` in Raw v2 has equal count `2`). Verify per-box structural signature before preserving `old_jp` onto `new_box.uid`; follow swapped boxes uniquely by signature; leave **ambiguous** boxes unregistered + log warning (never bind an unverified JP-key). Do NOT use a naive Japanese-character regex rejecting valid numeric/symbol/`{playername}` boxes.
   - `MAP-028`: Call `sync_manager.unregister_jp_keys(old_uids)` on `close_file()`, document reload, Raw v2 remap, and paste-replace.
3. **`MAP-060` (`DEC-19`):** Keep `_clearable_xuat_sets()` clearing intact; track deduplicated `meta["ineligible_box_count"]`, guard empty/Box-0 fallback (`misora.py:14083`), and surface concise non-blocking status + `INFO` log when `ineligible_box_count > 0` and Sync XUAT is enabled.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py`: live `insert_box` / Paste-Insert & Cut-Undo JP-key propagation, external clipboard non-poisoning, Paste-Replace unregister, 2-box swap + duplicate-ambiguity Raw v2 remap (`MAP-026`), `close_file()` unregister (`MAP-028`), and `MAP-060` deduplicated notice + Box-0 guard.
- Regression suites: `test_p3_s07_undo_locks_raw.py`, `test_p3_s10_xuat_integrity.py`, `test_v15_s11b_scanner_save_preview.py`, `test_v15_s11b2_xuat_batch_sync.py`.

---

## `STAB-W1-10` — `BatchTranslateDialog` Guard, `_get_raw_bytes`, Mock Hygiene & Deepcopy Guard

**Exact Canonical IDs:** `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035` *(DISMISSED as bug — `Box.__deepcopy__` raises `TypeError` by design; close with 1 isolation guard test)*.

### Technical Fix Designs
1. **`MAP-017` (`misora.py:23718, 23802, 23919-23947`):** Capture `(file_path, doc_obj_id, box_uid, pre_src_hash)` per queued item in `BatchTranslateDialog`, verify all 4 before applying, record `old_seg_texts`/`new_seg_texts` on `BoxEditDelta`, and update `app._modified_box_uids`.
2. **`MAP-021` (`core/bundle_io.py:161-172`):** Preflight grep ALL mock `env.objects` in `tests/` + real UnityPy `ObjectReader`; distinguish `None` (missing/failing accessor) from genuine empty `b""` without breaking benign UnityPy metadata objects (verify on a real `.unity3d` bundle during Windows manual QA).
3. **`MAP-027` (`core/text_encoding.py:190-191`):** Remove `hasattr(Path.write_text, "_mock_name")` from `write_atomic_encoded()` and update `tests/test_s2_dirty_contract.py::test_04`.
4. **`MAP-035` (`core/story_ast.py:317`):** Confirm `Box.__deepcopy__` raises `TypeError` and `clone_boxes`/`BoxSnapshot` produces independent multi-segment copies; add 1 permanent isolation guard test and close `MAP-035`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py` covering `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`.
- Regression suites: `test_s2_dirty_contract.py`, `test_p3_s03_binary_v2.py`, `test_p3_s11_mtl_threading.py`, `test_s8b3_encoding_detection.py`.

---

## `STAB-W1-11` — Dedicated Session: Load-Time External Bundle Fingerprint (`MAP-020`, `DEC-18`)

**Exact Canonical ID:** `MAP-020` (`core/bundle_io.py:204-205, 300-303` + `misora.py` Open/Save/Replace/Rollback/Exit).

### Technical Fix Design (Locked `DEC-18` + `DEC-21` Precedence)
1. Add `FileFingerprint(size, mtime_ns, sha256)` `NamedTuple` and zero-TOCTOU sibling `load_bundle_story_with_fingerprint(path)` (keeping legacy 4-tuple `load_bundle_story(path)` as a thin wrapper).
2. **UI Preflight Fast-Path:** Check `stale_disk_diverged` (`DEC-21`) **first**; if already handled via confirmed Overwrite, bypass redundant `DEC-18` prompt for that Save attempt. Otherwise, BEFORE `.bak` (`misora.py:14046, 14203`) and repack, check `(size, mtime_ns)` against stored `FileFingerprint`; hash disk bytes only if metadata differs, raising `ExternalBundleModifiedError(BundleIOError)` on content SHA-256 mismatch.
3. **Authoritative Save Boundary:** `save_bundle_story(..., expected_source_sha256: Optional[str] = None)` independently verifies live source SHA-256 before repack/write whenever `expected_source_sha256` is provided, preserving all 7 existing atomic-write gates and intra-save `(mtime_ns, size)` check right before `os.replace()`.
4. **Refresh on ALL 6 Actual Bundle Write/Reload Paths:** `open_file()`, `on_save()`, `_save_document_entry()`, F5 reload, Multi-File Replace All (`STAB-W1-01`), and `BulkFileDelta` Undo/Redo rollback (`STAB-W1-08`).
5. **Conflict Resolution & Multi-Document Exit (`AGENTS.md §6`):** Existing `messagebox` (*Reload / Overwrite Anyway / Cancel*). *Cancel* or *Reload* returns `False`. In multi-document `_on_app_exit()`, conflict Cancel/Reload on Doc A aborts exit cleanly while keeping Doc B intact without silent loss or corruption.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_11_bundle_external_fingerprint.py`: direct `save_bundle_story` SHA check + backward-compat `None`, pre-`.bak` rejection + mtime-only non-conflict, *Overwrite Anyway* + refresh, *Reload* + `False` return, **`DEC-21` -> `DEC-18` single-prompt precedence test**, multi-document `_on_app_exit()` test, and Replace All / `BulkFileDelta` fingerprint refresh.
- Regression suites: `test_p3_s03_binary_v2.py`, `test_s2_dirty_contract.py`, `test_s3_document_close.py`, `test_s9b_replace_all_bundle_safety.py`, `test_p3_s06_doc_state_save.py`.
