# WAVE 1 BLUEPRINT (PART 2) — XUAT INTEGRITY, STATE SAFETY, JP-KEYS, WORKER GUARDS & BUNDLE FINGERPRINT (`STAB-W1-06`..`STAB-W1-11`)

**Wave Objective:** Close all remaining 29 canonical Wave 1 entries across 6 tightly scoped sessions while upholding `AGENTS.md §4` (byte-exact preservation) and `AGENTS.md §6` (save/close safety).  
**Exact Canonical Entries Covered in Part 2 (29 canonical + `STAB-EXTRA-02`):** `MAP-012`, `013`, `014`, `015`, `017`, `018`, `019`, `020`, `021`, `022`, `023`, `024`, `025`, `026`, `027`, `028`, `029`, `030`, `031`, `032`, `033`, `034`, `035`, `037`, `038`, `039`, `060`, `061`, `063`, plus `STAB-EXTRA-02`.

---

## `STAB-W1-06` — Mixed-EOL XUAT Preservation (ALL Paths Including `find_and_update`) & Cleanup Rollback

**Exact Canonical IDs:** `MAP-023` (cleanup rollback report), `MAP-024` (`text_encoding` / `xuat_index` mixed-EOL), `MAP-033` (**P2** — `batch_sync` mixed-EOL silent neighbor deletion & unreadable skip), `MAP-034` (`xuat_cleanup` mixed-EOL line filtering), `MAP-037` (`is_xuat_file_meaningfully_empty(Path)` confirmation-gated false-empty).

### Technical Fix Designs

1. **Strictly ASCII CR/LF Line Splitter (NEVER `str.splitlines()`, Zero Spurious Trailing Pair — Binding Note E-3):**
   - Add `split_lines_preserve_eol(text: str) -> List[Tuple[str, str]]` in `core/text_encoding.py` splitting ONLY on ASCII `\r\n`, `\n`, `\r`:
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
   - **Verified Properties:** `split_lines_preserve_eol("") == []`, `split_lines_preserve_eol("a\n") == [("a", "\n")]` (1 line), `split_lines_preserve_eol("a") == [("a", "")]` (1 line, NO spurious trailing `("", "")` pair), `"".join(b + e for b, e in pairs) == text` holds identically for all inputs, and Unicode `\u2028`/`\u2029`/`\x85` are NEVER split.
2. **Byte-Exact Mixed-EOL Coverage Across ALL 4 XUAT Readers/Writers (`MAP-024`, `MAP-033`, `MAP-034` + `find_and_update`):**
   - Update ALL 4 call sites to use `split_lines_preserve_eol(text)` on read AND preserve per-line `eol` + `write_atomic_encoded(..., newline=None)` on write (`AGENTS.md §4`):
     1. `core/xuat_index.py` (read/index)
     2. `core/xunity_sync.py::batch_sync()` (read + write)
     3. **`core/xunity_sync.py::find_and_update()`** (read + write — explicitly covered so legacy API cannot corrupt or normalize mixed-EOL!)
     4. `core/xuat_cleanup.py` (line filtering + write)
   - Add `scan_error_files: List[Tuple[str, str]] = field(default_factory=list)` on `BatchSyncResult` (`MAP-033`, `L419-430`) without conflating with `io_failed_files`.
3. **`MAP-037` (`core/xuat_cleanup.py:360-380, 1033-1044, 1049+`):** Use `split_lines_preserve_eol()` in BOTH `Path` and `str` branches of `is_xuat_file_meaningfully_empty()`, keeping `delete_empty_xuat_files()` confirmation-gated with backup.
4. **`MAP-023` (`core/xuat_cleanup.py:1020-1027`):** Move `report.rolled_back_files.append(src_path)` inside `try:` AFTER restore succeeds; append failed restores only to `report.errors`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_06_xuat_mixed_eol_cleanup.py` with **EXACT raw byte fixtures**:
  1. `split_lines_preserve_eol` unit tests for `""`, `"a"`, `"a\n"`, `"a\r\nb\nc\r\n"` (exact pair count + identity check).
  2. CRLF-dominant mixed-EOL `b"JP1=EN1\r\nJP2=EN2\nJP3=EN3\r\n"`: indexing sees all 3 keys; BOTH `batch_sync()` AND `find_and_update()` updating `JP2` preserve `JP3=EN3\r\n` (no silent neighbor deletion!) and preserve every untouched line's exact `\r\n` vs `\n` bytes.
  3. LF-dominant mixed-EOL `b"JP1=EN1\nJP2=EN2\r\nJP3=EN3\n"`: zero stray `\r` in values; BOM and presence/absence of trailing EOF newline preserved identically.
  4. Bare-CR (`\r`) and Unicode U+2028 (`"JP1=EN1\u2028still_line1\r\n"`) remain a single entry.
  5. **Exact `MAP-037` repro:** `is_xuat_file_meaningfully_empty(Path)` on `b"# comment\nJP=EN\r\n"` returns `False` (and `str` branch likewise).
  6. `MAP-023` failed restore excluded from `rolled_back_files`; `MAP-033` unreadable file recorded in `result.scan_error_files`.
- Regression suites: `test_p3_s10_xuat_integrity.py`, `test_s8b3_encoding_detection.py`, `test_v15_s07_xuat_cleanup_archive.py`, `test_v15_s11_xuat_archiving_progress.py`, `test_v15_s11b2_xuat_batch_sync.py`.

---

## `STAB-W1-07` — XUAT Key Normalization (Both Sides), Escape Parity, Index Edges & Legacy `find_and_update`

**Exact Canonical IDs:** `MAP-022` (legacy protected `find_and_update`), `MAP-038` (`core/xuat_index.py` edge verification), `MAP-063` (`escape_xuat_value` + `batch_sync` / `BatchSyncTarget` key normalization parity).

### Technical Fix Designs

1. **`MAP-063` — Reconciled Escape/Unescape Grammar & 2-Tier Matching on BOTH Sides (`core/xunity_sync.py`, `core/xuat_index.py`, AND `misora.py` `BatchSyncTarget.norm_key`):**
   - **Escape/Unescape Reconciliation:** Audit `core/xuat_index.py:66-97` against `test_p3_s10_xuat_integrity.py`, `test_p3_s22_import_xuat.py::test_probe_1`, and `test_v15_s11b2_xuat_batch_sync.py`, and reconcile `escape_xuat_value()` + `unescape_xuat_value()` consistently against XUnity.AutoTranslator escaping semantics (escalate ONLY if S10/S22 assertions contradict XUnity grammar).
   - **Both-Sides 2-Tier Normalization (Claude #7 Fix):** Update BOTH `core/xunity_sync.py::batch_sync()` (using **function-scope lazy import** of `normalize_xuat_key` to preserve `test_v15_s11b2_xuat_batch_sync.py::test_guard_1` bidirectional circular-import safety) AND `misora.py` where `BatchSyncTarget.norm_key` is constructed, matching Tier 1 `strip_ngui=False` first (exact-tag priority, handles `\=` and `\n`) and falling back to Tier 2 `strip_ngui=True` ONLY when Tier 1 finds no match.
2. **`MAP-022` (`core/xunity_sync.py:262-331`):** Preserve `find_and_update()` signature (NEVER delete!); switch backup naming (`L325-331`) to `_default_backup_path()` (`L100`) preserving `.txt` without 1-second collisions; log/record unreadable files instead of silent `except: continue`.
3. **`MAP-038` (`core/xuat_index.py`):** Per Claude's source verification (`build_xuat_index` already strips BOM before split and tracks `skipped_files`), verify whether the UI surfaces `skipped_files` cleanly, verify deterministic duplicate-key precedence, and close `MAP-038` with focused regression tests (no unnecessary rewrite).

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_07_xuat_norm_escape_index.py`:
  1. `MAP-063`: End-to-end target construction (`misora.py`) + `batch_sync()` matches keys containing `\=` and `[FF0000]...[-]`; exact-tag vs plain collision honors Tier-1 priority; property tests for escape/unescape round-trip; bidirectional subprocess import test passes.
  2. `MAP-022`: Two `find_and_update()` calls within 1 second create 2 distinct `.txt` backups; unreadable file logged/reported; mixed-EOL preservation verified.
  3. `MAP-038`: UTF-8-BOM line-1 key, duplicate precedence, and `skipped_files` visibility verified.
- Regression suites: `test_p3_s10_xuat_integrity.py`, `test_p3_s22_import_xuat.py`, `test_v15_s11b2_xuat_batch_sync.py`, `test_stab_w1_06_xuat_mixed_eol_cleanup.py`.

---

## `STAB-W1-08` — `BulkFileDelta` Rollback, Open/Close State, Checkpoint & Prefs Hygiene

**Exact Canonical IDs:** `MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061`, plus `STAB-EXTRA-02` (`misora_config.json.tmp` orphan cleanup).

### Technical Fix Designs
1. **`MAP-012` & `MAP-013` (`misora.py:15940-16032`):** Never swallow `from_v2_text()` failures or set `dirty = False` on reload fail; track `rollback_disk_failures` and `rollback_reload_failures` separately; reuse `_snapshot_and_remap_doc_metadata()` from `STAB-W1-01` (with structural-signature validation); set `stale_disk_diverged = True` (`DEC-21`) and NEVER display `"Safely rolled back"` if either failure list is non-empty.
2. **`MAP-014`, `MAP-032`, `MAP-039` (`misora.py:9608-9611, 15665-15732, 16260-16367`):** Return `bool` from `open_file()` (`True`/`False`, backward-compatible); check result in `close_file()` (try remaining open tabs or cleanly reset to `_clear_editor_to_empty_state()`) AND in all 6 `_apply_delta()` branches (`L15691, 15716, 15726, 15763, 15795, 15826`).
3. **`MAP-015` (`misora.py:10963-10980`):** Log `to_v2_text()` exception in `_record_saved_checkpoint()` and invalidate stale baseline with explicit unit tests verifying dirty-state direction (never false-clean).
4. **`MAP-018`, `MAP-061`, `STAB-EXTRA-02` (`misora.py:2585-2628, 3090-3104`):** Clean up `tmp` on `os.replace()` failure (`STAB-EXTRA-02`); return `bool` from `_save_user_prefs()` and log at `WARNING`/`ERROR` on exit failure without blocking exit (`MAP-018`, `F-GPT-03`); log + status note on `_on_app_exit` flush abort (`MAP-061`).
5. **`MAP-019` (`misora.py:21800-21802`):** Clear `self.app._xuat_cleanup_dialog = None` ONLY if `_on_close()` succeeded and dialog no longer `winfo_exists()`.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_08_rollback_state_prefs.py` covering all 9 canonical IDs + `STAB-EXTRA-02`.
- Regression suites: `test_s1_open_file_safety.py`, `test_s2_dirty_contract.py`, `test_s3_document_close.py`, `test_p3_s06_doc_state_save.py`, `test_p3_s12_lifecycle_security.py`.

---

## `STAB-W1-09` — JP-Key Provenance (Structural Signature Guard), Unregister Hygiene & `MAP-060` XUAT Clear UX

**Exact Canonical IDs:** `MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060` (`DEC-19`).

### Technical Fix Designs
1. **`MAP-025`, `MAP-029`, `MAP-030`, `MAP-031`:** Propagate immutable JP-keys through internal `_box_clipboard` and `BoxStructuralDelta` (Cut/Delete Undo) onto newly allocated `Record.uid`s; NEVER register raw external system-clipboard English text as an immutable JP-key; call `sync_manager.unregister_jp_keys([old_uid])` on `on_box_paste(mode="replace")` (`L11516-11520`).
2. **`MAP-026` & `MAP-028` (`_remap_locks_and_jp_keys` & Unregister Hygiene — Closes GPT-6 HOLD #1 Part B):**
   - **Structural-Signature Identity Rule (NEVER Ordinal-Only Remap!):** In `_remap_locks_and_jp_keys()` (`misora.py:10250-10260`), equal box count (`len(new_boxes) == len(old_boxes)`) does **NOT** prove that box `i` in `new_boxes` is the same logical box as box `i` in `old_boxes` (Raw v2 edits can swap `[Box A, Box B]` -> `[Box B, Box A]` while keeping `len == 2`!).
   - Verify per-box structural identity (command record signature / unchanged speaker+voice+segment layout / exact text match) before preserving `old_jp` onto `new_box.uid`:
     * If box `i` uniquely matches `old_box[i]` by structural signature (or only its translated text changed in-place while surrounding non-dialogue anchors/voice/speaker identify it uniquely), preserve `old_jp`.
     * If two boxes swapped positions, match uniquely by structural/content signature so JP-key A follows Box A to its new position.
     * If mapping is **ambiguous** (e.g., swapped/edited duplicate boxes where identity cannot be uniquely proven), **do NOT bind an unverified JP-key** — leave that box unregistered (ineligible) and log a structured warning so XUAT Sync never overwrites the wrong Japanese entry!
   - Do NOT use a naive Japanese-character regex that rejects valid numeric/symbol/`{playername}` boxes.
   - `MAP-028` (per Claude's source note: UIDs are globally monotonic so cross-doc collision cannot occur; the real defect is cache growth): call `sync_manager.unregister_jp_keys(old_uids)` on `close_file()`, document reload, Raw v2 remap, and paste-replace.
3. **`MAP-060` (`DEC-19`):** Keep `_clearable_xuat_sets()` clearing intact; track deduplicated `meta["ineligible_box_count"]`, guard empty/Box-0 fallback (`misora.py:14083`), and surface concise non-blocking status + `INFO` log when `ineligible_box_count > 0` and Sync XUAT is enabled.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py`:
  1. `MAP-025/029/030/031`: Internal Paste-Insert & Cut-Undo preserve JP-key; external clipboard paste does NOT poison `jp_source_cache`; Paste-Replace unregisters `old_uid`.
  2. **2-Box Swap & Ambiguity Tests (`MAP-026`):** Raw v2 reordering `[Box A, Box B]` -> `[Box B, Box A]` (same box count!) moves JP-key A with Box A (never onto Box B); ambiguous duplicate swap leaves ambiguous box unregistered + logs warning.
  3. `MAP-028`: `close_file()` and reload unregister all closed-doc UIDs from `sync_manager.jp_source_cache`.
  4. `MAP-060`: S11b2 clearing preserved; deduplicated `ineligible_box_count` reported; Box-0/empty-doc fallback emits zero false skipped notices.
- Regression suites: `test_p3_s07_undo_locks_raw.py`, `test_p3_s10_xuat_integrity.py`, `test_v15_s11b_scanner_save_preview.py`, `test_v15_s11b2_xuat_batch_sync.py`.

---

## `STAB-W1-10` — `BatchTranslateDialog` Guard, `_get_raw_bytes`, Mock Hygiene & Deepcopy Guard

**Exact Canonical IDs:** `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`.

### Technical Fix Designs
1. **`MAP-017` (`misora.py:23718, 23802, 23919-23947`):** Capture `(file_path, doc_obj_id, box_uid, pre_src_hash)` per queued item in `BatchTranslateDialog` and verify all 4 before writing to `app.current_doc[b_idx]`; record `old_seg_texts`/`new_seg_texts` on `BoxEditDelta` and `app._modified_box_uids.add(box_uid)`.
2. **`MAP-021` (`core/bundle_io.py:161-172` — Conservative Safety Check per Claude):**
   - Preflight grep ALL mock `env.objects` in `tests/` AND inspect real UnityPy `ObjectReader` API (`get_raw_data()` / `raw_data`).
   - Return `Optional[bytes]` (`None` when accessor missing/failing, distinct from genuine empty `b""`). Raise `BundleIOError` ONLY when an object exposes a readable accessor before save that later fails/disappears, or log a structured warning + verify presence/type parity without breaking benign UnityPy metadata objects when proprietary `storydata_1001005.unity3d` is unavailable in CI (test manually on a real `.unity3d` bundle during Windows QA!).
3. **`MAP-027` (`core/text_encoding.py:190-191`):** Remove `hasattr(Path.write_text, "_mock_name")` from `write_atomic_encoded()` and update `tests/test_s2_dirty_contract.py::test_04` to mock the proper atomic write boundary.
4. **`MAP-035` (`core/story_ast.py:317`):** Per Claude's source verification (`Box.__deepcopy__` raises `TypeError` by design; cloning uses `BoxSnapshot`), verify isolation of `clone_boxes` / `BoxSnapshot` across multi-segment boxes and close `MAP-035` with one permanent isolation guard test.

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py` covering `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`.
- Regression suites: `test_s2_dirty_contract.py`, `test_p3_s03_binary_v2.py`, `test_p3_s11_mtl_threading.py`, `test_s8b3_encoding_detection.py`.

---

## `STAB-W1-11` — Dedicated Session: Load-Time External Bundle Fingerprint (`MAP-020`, `DEC-18`)

**Exact Canonical ID:** `MAP-020` (`core/bundle_io.py:204-205, 300-303` + `misora.py` Open/Save/Replace/Rollback/Exit).

### Technical Fix Design (Locked `DEC-18`)
1. Add `FileFingerprint(size, mtime_ns, sha256)` `NamedTuple` and zero-TOCTOU sibling `load_bundle_story_with_fingerprint(path)` (keeping legacy 4-tuple `load_bundle_story(path)` as a thin wrapper).
2. **UI Preflight Fast-Path:** Before `.bak` creation (`misora.py:14046, 14203`) and repack, check `(size, mtime_ns)` against stored `FileFingerprint`; only hash disk bytes if metadata changed, raising `ExternalBundleModifiedError(BundleIOError)` if content SHA-256 differs.
3. **Authoritative Save Boundary:** `save_bundle_story(..., expected_source_sha256: Optional[str] = None)` independently verifies current source SHA-256 directly before repack/write whenever `expected_source_sha256` is supplied, while preserving all 7 existing atomic-write gates and the intra-save `(mtime_ns, size)` check right before `os.replace()`.
4. **Refresh on ALL 6 Actual Bundle Write/Reload Paths (Binding Note E-4):** `open_file()`, `on_save()`, `_save_document_entry()`, F5 reload, Multi-File Replace All (`STAB-W1-01`), and `BulkFileDelta` Undo/Redo rollback (`STAB-W1-08`).
5. **Conflict Resolution & Multi-Document Exit (`AGENTS.md §6`):** Use existing `messagebox` (*Reload / Overwrite Anyway / Cancel*). *Cancel* or *Reload* returns `False` from `on_save()`/`_save_document_entry()`. In multi-document `_on_app_exit()`, if Document A conflicts and is Cancelled/Reloaded, abort app exit cleanly without silently discarding or corrupting Document B (allow independent handling/saving of other open documents).

### Required TDD & Acceptance Criteria
- New regression test file `tests/test_stab_w1_11_bundle_external_fingerprint.py`:
  1. Direct `save_bundle_story(..., expected_source_sha256=old_sha)` rejects externally modified bundle even without UI preflight; caller omitting `expected_source_sha256` stays 100% backward-compatible.
  2. External edit between Open and Save raises `ExternalBundleModifiedError` BEFORE creating `.bak` or writing disk; mtime-only touch (same bytes) does NOT trigger false conflict.
  3. *Overwrite Anyway* succeeds and refreshes stored `FileFingerprint`; subsequent Save succeeds.
  4. *Reload* refreshes AST, env, object, locks, JP-keys, and `FileFingerprint`, returning `False` to `close_file()`/`_on_app_exit()`.
  5. **Multi-Document Exit Test:** Open dirty Doc A + dirty Doc B; modify Doc A externally; trigger `_on_app_exit()`; Cancel/Reload Doc A -> app exit aborts (`AGENTS.md §6`), Doc A is not overwritten, and Doc B's dirty/save state is handled cleanly without silent loss.
  6. Multi-File Replace All and `BulkFileDelta` rollback refresh stored `FileFingerprint`.
- Regression suites: `test_p3_s03_binary_v2.py`, `test_s2_dirty_contract.py`, `test_s3_document_close.py`, `test_s9b_replace_all_bundle_safety.py`, `test_p3_s06_doc_state_save.py`.
