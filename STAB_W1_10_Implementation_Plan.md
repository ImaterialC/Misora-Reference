# STAB-W1-10 Implementation Plan — `BatchTranslateDialog` Document-Identity Guard, Bundle Non-Target Raw-Byte Verification, Production Test-Mock Removal & `Box.__deepcopy__` Isolation Guard

**Target Version:** `1.4.15.13` (project-specific 4-part internal stabilization sequence — NOT SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)
**Canonical Scope:** `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`
**Authoritative Grounding:** `D:\Reference\Misora-Reference\Misora_Stabilization_Blueprints_v2_2\04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` (`STAB-W1-10`), `AGENTS.md` (§1–§8), `PROJECT_STATE.md`, `docs/project/DECISIONS.md` (`DEC-16`, `DEC-17`, `DEC-20`), `docs/project/OPEN_ISSUES.md`, and live source at `HEAD` `77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182`.

---

## 1. Mandatory Read-Only Preflight & Baseline

All checks below were executed read-only on `D:\Misora-Editor` (`py -3.12 -B`, zero `.pyc` creation, zero working-tree mutations):

- **Branch:** `main`
- **HEAD:** `77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182`
- **Working Tree (`git -C D:\Misora-Editor status --short --untracked-files=all`):** Empty (0 entries)
- **`CREATE ONLY` Target Check (`Test-Path D:\Misora-Editor\tests\test_stab_w1_10_batch_rawbytes_mock_deepcopy.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **Symbol Index Check (`py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **Discovered Test Count (`countTestCases()`):** `603`

### Baseline File Metrics & SHA-256

| File | Bytes | Native EOL | Bare CR | SHA-256 |
|---|---:|---|---:|---|
| `__init__.py` | 56 | `CRLF` | 0 | `bc5b3e66c052ad5c679f40623f719167c5cca57fe3d7f4724832ba1eab00b15f` |
| `core/bundle_io.py` | 13,064 | `CRLF` | 0 | `840f22e3cb23034caa1a9b4ed143a3cbec323f2ac490de36717e767eef8aabc3` |
| `core/text_encoding.py` | 7,786 | `LF_only` | 0 | `eafb925602312ea1bb878defeec85fc44bbb59ff63cd7d125608459c9454b8cb` |
| `misora.py` | 1,200,288 | `CRLF` | 0 | `fa13ca30b83a530421f1739a53965a2313985ac5fa84e2797fa9e7d04b65a128` |
| `tests/test_s2_dirty_contract.py` | 34,818 | `LF_only` | 0 | `81045e0fa276fa5b6edda57be0e7526327dc0828784622e9ba2b0d829aaabda0` |
| `AGENTS.md` | 5,212 | `LF_only` | 0 | `00ff76e0dab0dc2644a6b47c12f221f67d34be2953686dd03fd7a5db2b78e1cc` |
| `PROJECT_STATE.md` | 6,233 | `CRLF` | 0 | `3768b70580c0d662056a294329e5ea9aed817cb33ba9f79385e2e2db9b25094b` |
| `docs/project/OPEN_ISSUES.md` | 49,764 | `CRLF` | 0 | `1e9ba166a16f97cb6a297249d52e3cc9b6b65f23183ca2c80d3028b7a9ee8d4a` |
| `CHANGELOG.md` | 172,129 | `LF_only` | 0 | `30e0be65af035a1d28ad6bfc07f1c040306bcd9bef85588afe2be67e4485a711` |
| `docs/architecture/MISORA_SYMBOL_INDEX.md` *(Step 2 N-4 only)* | 112,682 | `LF_only` | 0 | `bb19a38909c781b636e09f2faffeec773efa54276cb84c2f8aaca30c91771007` |

### Preflight Greps & UnityPy Inspection

1. **`patch.*write_text` & `_mock_name` across `tests/`, `misora.py`, `core/`:**
   - `tests/`: ONLY `tests/test_s2_dirty_contract.py:281` (`with patch.object(Path, "write_text", side_effect=OSError("Disk full")):`) matched `patch.*write_text`; `0` matches for `_mock_name` in `tests/`.
   - `misora.py` & `core/`: ONLY `core/text_encoding.py:207` (`if hasattr(Path.write_text, "_mock_name"):`) matched `_mock_name`.
2. **Other `tests/` target symbol greps:**
   - `_get_raw_bytes`: `0` matches in `tests/`.
   - `BundleIOError`: `test_misora_core.py:24, 34, 437`; `test_p3_s03_binary_v2.py:21, 207, 216`; `test_v15_s01_stability_remediation.py:318`.
   - `BatchTranslateDialog`: `test_p3_s11_mtl_threading.py` (`test_probe_2_bug14...`, `test_guard_2...`); `test_p3_s23_dead_code_cleanup.py:86` (asserts `_toggle_pin_top` removed); `test_s6_threading_decoupling.py` (`test_03`..`test_08`); `test_s8a_dialog_grab_safety.py:279` (`test_10`).
   - `__deepcopy__`: `0` matches in `tests/`.
3. **Installed UnityPy Inspection (`UnityPy 1.25.0`):**
   - `Environment.objects` returns `[val for val in item.objects.values()]` from `SerializedFile.objects: Dict[int, ObjectReader]` (skipping `is_dependency=True`).
   - `ObjectReader` attributes matching `raw`/`data`: `['data', 'get_raw_data', 'set_raw_data']`. `ObjectReader.raw_data` is `NoneType` (not defined on `ObjectReader`).
   - `ObjectReader.get_raw_data(self) -> bytes` seeks to start, calls `self.reader.read_bytes(self.byte_size)`, restores position, and returns `bytes` (including `b""` when `byte_size == 0`).
   - **Preflight Finding for `MAP-021`:** `UnityPy` does **not** emit benign metadata objects lacking `get_raw_data()` into `env.objects`. Therefore `_get_raw_bytes()` should return `bytes` and **raise `BundleIOError` directly** whenever both `get_raw_data` and `raw_data` are absent, whenever `get_raw_data()` raises, or whenever a non-bytes value (`None`, `int`, `str`, `MagicMock`, etc.) is returned.

---

## 2. Scope, Version Lock & Allowlist

### Commit 1 Allowlist (EXACTLY 10 Files — `core/story_ast.py` & `TranslatorAssistantDialog` STRICTLY UNTOUCHED)

1. `__init__.py` (`__version__ = "1.4.15.13"`, pure `CRLF`)
2. `core/bundle_io.py` (`MAP-021`: `_get_raw_bytes` fail-closed non-target verification, pure `CRLF`)
3. `core/text_encoding.py` (`MAP-027`: remove `hasattr(Path.write_text, "_mock_name")` production branch, pure `LF_only`)
4. `misora.py` (`MAP-017`: `BatchTranslateDialog` ONLY, pure `CRLF`, `bare_CR == 0`)
5. `tests/test_s2_dirty_contract.py` (`MAP-027`: migrate `test_04` strictly to `patch.object(Path, "write_bytes", side_effect=OSError("Disk full"))`, pure `LF_only`)
6. `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py` (`CREATE ONLY`, pure `CRLF`, **0 Tk roots / 0 GDI handles**, 5 focused isolated test methods)
7. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
8. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; explicit `base HEAD 77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182; post-STAB-W1-10`; next planned work -> `STAB-W1-11` `MAP-020`)
9. `docs/project/OPEN_ISSUES.md` (close `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035` with symbol-based targets and actual observed pass count before Commit 1, pure `CRLF`)
10. `CHANGELOG.md` (`[1.4.15.13]` — `STAB-W1-10 — Internal Stabilization Patch, NOT a Public Release`, pure `LF_only`)

### Step 2 (Post-Commit N-4, NO Version Bump)
- Run `py -3.12 -B tools/generate_symbol_index.py` and `py -3.12 -B tools/generate_symbol_index.py --check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

### Strictly Out of Scope & Pre-Existing Debt Notice
- **Out of Scope:** `MAP-020` (`STAB-W1-11` `DEC-18` load-time bundle fingerprint), `TranslatorAssistantDialog`, editing `core/story_ast.py` (`Box.__deepcopy__` preserved per `AGENTS.md §3`), `Wave 2/3` items, `assets/**`, `tools/**`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.
- **Pre-Existing `HEAD` Failure Observed (`test_s2_dirty_contract.py::test_07_on_save_xuat_failure_keeps_true_retains_modified_boxes`):** Reproduced identically on clean `HEAD` `77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182` (`Ran 1 test in 9.970s — FAIL: 0 not greater than 0`). Root cause is inherited from `STAB-W1-09` (`MAP-029` / `MAP-060`): `test_07` opens a plain `.txt` file (`_original_jp_by_uid = {}`), swaps `app.current_doc = doc` without populating `_original_jp_by_uid`, and `STAB-W1-09` intentionally stopped `on_save()` from backfilling `_original_jp_by_uid = {}` from `b.clean_text` (`skipped 2 ineligible box(es) without JP key`), so `sync_manager.batch_sync` is never called and `_clearable_xuat_sets()` clears `_modified_boxes`. Per `AGENTS.md §8` ("never expand scope to force a gate pass"), `test_07` is **NOT** modified in `STAB-W1-10` and is reported transparently as a pre-existing `HEAD` failure.

---

## 3. Technical Design

**Logger Hygiene (`AGENTS.md` / `core/logger.py`):** All diagnostics in `BatchTranslateDialog` use `logger.warning("MTL", ...)` and `logger.exception(message, exc)` (note `MisoraLogger.exception(self, message: str, exc: Optional[BaseException] = None)` takes `(message, exc)`, NOT `(category, message)`) guarded via `logger = getattr(self.app, "logger", None)` — zero `print()`, zero bare `except Exception: pass`.

### Part A — `MAP-017` (`misora.py:BatchTranslateDialog` ONLY — uses `self.app`, NEVER `self.parent`)
1. **Target Identity Snapshot at `_start_batch()`:**
   - Initialize `_target_doc`, `_target_doc_id`, `_target_file_path`, `_target_norm_path`, `_applied_count`, and `_aborted_doc_mismatch` in `BatchTranslateDialog.__init__()` (and clear `_target_doc = None` in `destroy()` for teardown GC safety).
   - At `_start_batch()`, capture `target_doc = doc`, `doc_obj_id = id(target_doc)`, `target_file_path = getattr(self.app, "current_file_path", None)`, and `target_norm_path = MisoraApp._norm_meta_path_key(target_file_path) if target_file_path else ""` (calling static `MisoraApp._norm_meta_path_key(...)` handles `None`, unresolved `Path`s in `test_s6`/`test_p3_s11`, and lightweight `SimpleNamespace` stubs).
   - Pass `file_path=str(target_file_path or "")` to `self.app.undo_journal.begin_batch(...)`.
2. **Per-Item Provenance Tuple & Worker Queue Message:**
   - Capture `(b_idx, _get_box_uid(doc.boxes[b_idx]), doc.boxes[b_idx].speaker, doc.boxes[b_idx].clean_text, _hash_mtl_source(doc.boxes[b_idx].clean_text))` per target box.
   - Worker emits `("progress", step + 1, b_idx, spk, raw_text, res, target_norm_path, doc_obj_id, box_uid, pre_src_hash)`.
3. **4-Factor Guard, UID Re-Resolution, Multi-Segment Undo & Exception Resilience in `_poll_worker_queue()`:**
   - Extract `_is_target_doc_active(self, msg_norm_path=None, msg_doc_id=None) -> bool` (placed before callers per `AGENTS.md §3`) verifying `active_doc is not None and active_doc is self._target_doc`, `id(active_doc) == expected_doc_id`, and canonical `MisoraApp._norm_meta_path_key(active_fp)` matches `expected_norm`.
   - On active-document mismatch: discard result, set `self._aborted_doc_mismatch = True` and `self._cancelled = True`, log a structured warning once via `logger.warning("MTL", ...)`, call `self._end_undo_batch()` (idempotent via `_batch_open`, preserving `BUG-14` single-`end_batch` contract), and `continue` draining the queue.
   - Re-resolve `resolved_idx` by `_get_box_uid(b) == box_uid` (falling back to positional `b_idx` only when `box_uid is None`), re-check `not self.app.is_box_locked(resolved_idx)`, and verify `_hash_mtl_source(target_box.clean_text) == pre_src_hash`. Skip missing/locked/stale boxes cleanly.
   - Capture `old_seg_texts = [game_to_xuat(s.text) for s in target_box.segs] if len(target_box.segs) > 1 else None` before `doc.inject_box(resolved_idx, spk, new_tx)` and `new_seg_texts` from `doc.boxes[resolved_idx]` afterward; pass both to `BoxEditDelta` (`DEC-17` multi-segment undo parity).
   - Update `self.app._modified_boxes.add(resolved_idx)` and `if applied_uid is not None and hasattr(self.app, "_modified_box_uids"): self.app._modified_box_uids.add(applied_uid)`.
   - Wrap per-box `_flush_quick_edit_session` + `inject_box` + `undo_journal.record` + tracking in `try/except Exception` logging via `logger.exception(...)` so `_poll_worker_queue()` never crashes out and strands `_is_running = True` / `_batch_open = True`.
4. **Fix `done_received` False-Dirty Bug:**
   - Track `self._applied_count` (UI-thread applied mutations) and `self._aborted_doc_mismatch`.
   - On `done_received`, ONLY call `self.app._mark_document_dirty(self._target_file_path)`, `self.app._dirty_state_changed()`, and `self.app._update_views()` when `self._applied_count > 0 and not self._aborted_doc_mismatch and self._is_target_doc_active()`. Never mark a switched-to Doc B dirty or mark Doc A dirty when `self._applied_count == 0`.

### Part B — `MAP-021` (`core/bundle_io.py:_get_raw_bytes`, `save_bundle_story`)
- Replace the silent `except Exception: pass` / `return b""` fallback in `_get_raw_bytes(o: Any) -> bytes`:
  1. If `callable(getattr(o, "get_raw_data", None))`: call `get_raw_data()`. Re-raise `BundleIOError` or wrap any other exception in `BundleIOError(...)` immediately (never falling through to `o.raw_data` or `b""`). Validate `isinstance(raw, (bytes, bytearray, memoryview))` before `bytes(raw)`, raising `BundleIOError` on `None` or non-bytes (`int`, `str`, `MagicMock`, etc.).
  2. Otherwise if `hasattr(o, "raw_data")`: read `raw_data` (wrapping attribute exceptions in `BundleIOError`), validate `isinstance(raw, (bytes, bytearray, memoryview))`, and return `bytes(raw)`, raising `BundleIOError` on non-bytes/`None`.
  3. If neither accessor is present: raise `BundleIOError(...)` directly (grounded in `UnityPy 1.25.0` preflight confirming `env.objects` yields only `ObjectReader` instances with `get_raw_data()`).
  4. Preserve genuinely empty `b""` assets and 100% compatibility with `test_p3_s03_binary_v2::test_probe_5_bug09_synthetic_multi_object_non_target_verification`.

### Part C — `MAP-027` (`core/text_encoding.py` + `tests/test_s2_dirty_contract.py`)
- Remove `if hasattr(Path.write_text, "_mock_name"): tmp_file.write_text("")` from `core/text_encoding.py::write_atomic_encoded()`.
- Migrate `tests/test_s2_dirty_contract.py::test_04_on_save_returns_false_on_primary_write_failure` strictly to `patch.object(Path, "write_bytes", side_effect=OSError("Disk full"))` (preserving `misora_s2` module aliasing compatibility and avoiding `os.replace` retry sleep).

### Part D — `MAP-035` (`core/story_ast.py:Box.__deepcopy__` — ZERO edits to `core/story_ast.py`)
- Preserve `Box.__deepcopy__` raising `TypeError` per `AGENTS.md §3` and close `MAP-035` via a permanent isolation guard test asserting `copy.deepcopy(box)` raises `TypeError` referencing `BoxSnapshot` and both `Box.snapshot()` / `BoxSnapshot.from_box()` and `StoryDocument.clone_boxes([0], 0)` produce mutation-independent multi-segment copies.

---

## 4. Complete Explicit Unified Diffs (Commit 1 — All 10 Files)

### Projected Post-Patch File Sizes, `--numstat` & Native EOL Profiles

| File | `--numstat` | Projected Bytes | Native EOL | Bare CR |
|---|---|---:|---|---:|
| `__init__.py` | `+1 / -1` | 56 | `CRLF` | 0 |
| `core/bundle_io.py` | `+32 / -9` | 14,115 | `CRLF` | 0 |
| `core/text_encoding.py` | `+0 / -4` | 7,599 | `LF_only` | 0 |
| `misora.py` | `+179 / -39` | 1,207,061 | `CRLF` | 0 |
| `tests/test_s2_dirty_contract.py` | `+2 / -2` | 34,820 | `LF_only` | 0 |
| `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py` | `+466 / -0` | 21,029 | `CRLF` | 0 |
| `AGENTS.md` | `+1 / -1` | 5,212 (`<= 6,144`) | `LF_only` | 0 |
| `PROJECT_STATE.md` | `+9 / -9` | 6,049 (`<= 15,360`) | `CRLF` | 0 |
| `docs/project/OPEN_ISSUES.md` | `+4 / -4` | 51,449 | `CRLF` | 0 |
| `CHANGELOG.md` | `+15 / -0` | 174,966 | `LF_only` | 0 |

### `<PENDING_*>` Placeholder Resolution Checklist (Before Commit 1)
- `<PENDING_FINAL_COUNT>`: Replace with actual `countTestCases()` observed after adding `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py` (`PROJECT_STATE.md`, `CHANGELOG.md`).
- `<PENDING_GATE_PASS_COUNT>`: Replace with actual observed pass/skip/pre-existing counts from the targeted 12-suite gate (`PROJECT_STATE.md`, `CHANGELOG.md`).
- `<PENDING_NEW_SUITE_PASS>`: Replace with actual observed pass count (`5/5`) for `test_stab_w1_10_batch_rawbytes_mock_deepcopy` (`docs/project/OPEN_ISSUES.md`).
- `<PENDING_DISCOVER_SUMMARY>`: Replace with actual observed `unittest discover -s tests` outcome (`PROJECT_STATE.md`, `CHANGELOG.md`).

### Explicit Unified Diffs

```diff
diff --git a/AGENTS.md b/AGENTS.md
index e29fff0..4500696 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.12` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.12`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.13` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.13`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 8ba13ba..bd63d2c 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,21 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.13] — 2026-12-02 (STAB-W1-10 — Internal Stabilization Patch, NOT a Public Release)
+- **`BatchTranslateDialog` Document-Identity Guard & Multi-Segment Undo Parity (`MAP-017` — `misora.py`):**
+  - Snapshotted `(target_doc, doc_obj_id, target_file_path, target_norm_path)` and per-item `(b_idx, box_uid, spk, clean_text, pre_src_hash)` in `BatchTranslateDialog._start_batch()`, passing `file_path` to `undo_journal.begin_batch()`.
+  - Added `_is_target_doc_active()` and enforced 4-factor verification in `_poll_worker_queue()`: discards queued results on active-document mismatch, sets `_cancelled` + `_aborted_doc_mismatch`, logs via `logger.warning`, and closes `_batch_open` strictly once (`BUG-14`).
+  - Re-resolves targets by `_get_box_uid()` instead of positional index, re-checks `is_box_locked(resolved_idx)` and `_hash_mtl_source()`, records `old_seg_texts`/`new_seg_texts` on `BoxEditDelta` and `box_uid` in `_modified_box_uids`, logs per-box mutation errors via `logger.exception`, and gates `done_received` dirty/view updates strictly on `_applied_count > 0 and not _aborted_doc_mismatch and _is_target_doc_active()`.
+- **Fail-Closed Bundle Non-Target Raw-Byte Verification (`MAP-021` — `core/bundle_io.py`):**
+  - Eliminated the vacuous `b""` fallback in `_get_raw_bytes()`; `get_raw_data()` exceptions, non-bytes returns (`None`, `int`, `str`, `MagicMock`), and missing raw-byte accessors now raise `BundleIOError` immediately without falling back to stale `raw_data`, while preserving genuinely empty `b""` assets and `test_p3_s03_binary_v2` compatibility.
+- **Production Test-Mock Removal & `Box.__deepcopy__` Isolation Guard (`MAP-027`, `MAP-035` — `core/text_encoding.py`, `tests/test_s2_dirty_contract.py`):**
+  - Removed `hasattr(Path.write_text, "_mock_name")` from `write_atomic_encoded()` and migrated `test_s2_dirty_contract.py::test_04` to `patch.object(Path, "write_bytes", side_effect=OSError("Disk full"))`.
+  - Kept `core/story_ast.py` untouched (`Box.__deepcopy__` preserved per `AGENTS.md §3`) and closed `MAP-035` via permanent `Box.__deepcopy__` / `BoxSnapshot` / `clone_boxes` isolation guard test.
+- **Regression Tests & Governance (`tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py`, `__init__.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py` (`5` zero-GDI tests, `0` Tk roots).
+  - Updated `__init__.__version__` (`1.4.15.13`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-11` `MAP-020`), and `docs/project/OPEN_ISSUES.md` (closed `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`).
+- **Verification:** `countTestCases() == <PENDING_FINAL_COUNT>`; targeted 12-suite gate `<PENDING_GATE_PASS_COUNT>`; monolithic `unittest discover -s tests` `<PENDING_DISCOVER_SUMMARY>`.
+
 ## [1.4.15.12] — 2026-12-02 (STAB-W1-09 — Internal Stabilization Patch, NOT a Public Release)
 - **JP-Key Provenance & Anti-Poisoning (`MAP-025`, `MAP-029`, `MAP-030`, `MAP-031` — `core/undo_journal.py`, `misora.py`):**
   - Added optional backward-compatible `jp_keys: Optional[List[Optional[str]]] = None` on `BoxStructuralDelta` (`core/undo_journal.py`) and initialized `self._box_clipboard_jp_keys: Optional[List[Optional[str]]] = None` in `MisoraApp.__init__()` alongside `_box_clipboard` (without modifying `BoxSnapshot`).
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index 6a4c2d9..dfb6f90 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-02 `STAB-W1-09` (`MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060`) on `v1.4.15.12` (base HEAD `fd1d34d23f37bf05682d20574bf1c0a0dccbd0e3`; post-STAB-W1-09)<br>
+**Last reconciled:** 2026-12-02 `STAB-W1-10` (`MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`) on `v1.4.15.13` (base HEAD `77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182`; post-STAB-W1-10)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.12` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.13` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-09 on `v1.4.15.12`)
+## 2. Verification baseline (STAB-W1-10 on `v1.4.15.13`)
 
-`603` discovered test methods (`countTestCases() == 603`, `+7` in `test_stab_w1_09_jpkey_provenance_xuat_clear`, `0` Tk roots / `0` GDI handles): targeted 11-suite gate 83/83 OK (`7/7` in `0.040s` + `48/48` in `103.835s` + `28/28` `skipped=5` in `71.357s`); monolithic `unittest discover -s tests` cleared to trailing `test_v15_s11e_polish_splash_menu_tooltips` before hitting Windows GDI `Fail to create pixmap with Tk_GetPixmap` (`0x80000003`; standalone `test_v15_s11e` passed `9/9 OK` in `32.987s`). `MAP-025`, `MAP-026`, `MAP-028..031`, and `MAP-060` (`DEC-19` Option C1) resolved in `core/undo_journal.py` and `misora.py`.
+`<PENDING_FINAL_COUNT>` discovered test methods (`countTestCases() == <PENDING_FINAL_COUNT>`, `+5` in `test_stab_w1_10_batch_rawbytes_mock_deepcopy`, `0` Tk roots / `0` GDI handles): targeted 12-suite gate `<PENDING_GATE_PASS_COUNT>`; monolithic `unittest discover -s tests` `<PENDING_DISCOVER_SUMMARY>`. `MAP-017` (`BatchTranslateDialog`), `MAP-021` (`core/bundle_io._get_raw_bytes`), and `MAP-027` (`core/text_encoding.write_atomic_encoded` + `test_s2_dirty_contract::test_04`) resolved; `MAP-035` (`Box.__deepcopy__`) closed via permanent isolation guard test.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | `603` |
-| Targeted 11-suite gate | 83/83 OK (`7/7` in `0.040s` + `48/48` in `103.835s` + `28/28` `skipped=5` in `71.357s`) |
-| Monolithic `discover` | Cleared to trailing `test_v15_s11e` (`Fail to create pixmap with Tk_GetPixmap`, `9/9 OK` in `32.987s` standalone) |
+| Total discovered (`countTestCases()`) | `<PENDING_FINAL_COUNT>` |
+| Targeted 12-suite gate | `<PENDING_GATE_PASS_COUNT>` |
+| Monolithic `discover` | `<PENDING_DISCOVER_SUMMARY>` |
 
-**`603` is the total discovered count, not `603` passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**`<PENDING_FINAL_COUNT>` is the total discovered count, not `<PENDING_FINAL_COUNT>` passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-10` (`MAP-017`, `MAP-021`, `MAP-027`, `MAP-035` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-11` (`MAP-020` `DEC-18` load-time bundle fingerprint — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index 3fcb7d8..0707652 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.12"
+__version__ = "1.4.15.13"
diff --git a/core/bundle_io.py b/core/bundle_io.py
index 64ee85d..21ac81b 100644
--- a/core/bundle_io.py
+++ b/core/bundle_io.py
@@ -159,18 +159,41 @@ def _obj_key(o: Any) -> Any:
 
 
 def _get_raw_bytes(o: Any) -> bytes:
-    """Extract raw bytes from UnityPy object reader or mock container."""
-    if hasattr(o, "get_raw_data"):
+    """Extract raw bytes from a UnityPy ObjectReader or mock container; fail closed on errors or non-bytes."""
+    get_raw = getattr(o, "get_raw_data", None)
+    if callable(get_raw):
         try:
-            return bytes(o.get_raw_data())
-        except Exception:
-            pass
+            raw = get_raw()
+        except BundleIOError:
+            raise
+        except Exception as exc:
+            raise BundleIOError(
+                f"Failed to read raw bytes from bundle object {_obj_key(o)}: {exc}"
+            ) from exc
+        if not isinstance(raw, (bytes, bytearray, memoryview)):
+            raise BundleIOError(
+                f"Bundle object {_obj_key(o)} get_raw_data() returned invalid type {type(raw).__name__}; expected bytes."
+            )
+        return bytes(raw)
+
     if hasattr(o, "raw_data"):
         try:
-            return bytes(o.raw_data)
-        except Exception:
-            pass
-    return b""
+            raw = getattr(o, "raw_data")
+        except BundleIOError:
+            raise
+        except Exception as exc:
+            raise BundleIOError(
+                f"Failed to access raw_data on bundle object {_obj_key(o)}: {exc}"
+            ) from exc
+        if not isinstance(raw, (bytes, bytearray, memoryview)):
+            raise BundleIOError(
+                f"Bundle object {_obj_key(o)} raw_data has invalid type {type(raw).__name__}; expected bytes."
+            )
+        return bytes(raw)
+
+    raise BundleIOError(
+        f"Bundle object {_obj_key(o)} exposes neither get_raw_data() nor raw_data."
+    )
 
 
 def save_bundle_story(
diff --git a/core/text_encoding.py b/core/text_encoding.py
index f8739e1..c8bc2b3 100644
--- a/core/text_encoding.py
+++ b/core/text_encoding.py
@@ -203,10 +203,6 @@ def write_atomic_encoded(
 
     tmp_file = path.with_name(f"{path.name}.{os.getpid()}_{time.time_ns()}.tmp")
     try:
-        # Trigger mock if Path.write_text is patched to simulate disk write failure (S2 / test_04)
-        if hasattr(Path.write_text, "_mock_name"):
-            tmp_file.write_text("")
-
         # Always write pre-encoded bytes to preserve exact newlines and BOMs (BUG-18 / S06)
         tmp_file.write_bytes(data)
 
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 02f451a..adf311a 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -159,17 +159,17 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-014** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:open_file, _ensure_delta_target_active, _apply_delta, close_file, _reset_editor_to_empty_state` | **RESOLVED:** Returned strict `bool` from `open_file()`; added canonical Windows path check + active-target verification in `_ensure_delta_target_active()` across all 6 single-doc `_apply_delta()` branches; iterated remaining open tabs in `close_file()` and reset to `_reset_editor_to_empty_state()` when none can activate. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-015** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_record_saved_checkpoint, _evaluate_checkpoints_for_op` | **RESOLVED:** Logged `to_v2_text()` failure in `_record_saved_checkpoint()` and invalidated stale `_saved_state_checkpoints` key; hardened `_evaluate_checkpoints_for_op()` against missing/invalid baselines with `undo_journal.is_clean()` fallback so freshly saved docs never strand false-dirty. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-016** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-03` `2026-12-01`) | `misora.py:_commit_speaker_edit, _show_paste_preview_and_apply, ScriptPastePreviewDialog` | **RESOLVED:** `_commit_speaker_edit` preserves `[game_to_xuat(s.text) for s in box.segs]` via `seg_texts` on normalized pure speaker rename and syncs `txt_dialogue`; `_show_paste_preview_and_apply` removes corrupt 1-element `new_segs`, adds `saved_records` rollback + `overflow="ignore"`, handles pure `@@_` narration and `@@!`-only metadata deltas cleanly, and uses `DocumentRecordsDelta` on adjacent same-speaker merges. Verified by `test_stab_w1_03_speaker_paste_undo` (`6/6 PASS`). |
-| **MAP-017** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:23718, 23802, 23919-23947` | `BatchTranslateDialog._poll_worker_queue` applies results by positional index to `current_doc` without document-identity guard (`grab_set` is only barrier). |
+| **MAP-017** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-10` `2026-12-02`) | `misora.py:BatchTranslateDialog._start_batch, BatchTranslateDialog._is_target_doc_active, BatchTranslateDialog._poll_worker_queue` | **RESOLVED:** Snapshots `(target_norm_path, doc_obj_id, box_uid, pre_src_hash)` in `_start_batch()`, validates 4-factor identity via `_is_target_doc_active()` + `_get_box_uid()` resolution + lock/`_hash_mtl_source()` staleness check before applying, records `old_seg_texts`/`new_seg_texts` on `BoxEditDelta` and `_modified_box_uids`, logs per-box failures cleanly, and gates `done_received` dirty/view updates on `_applied_count > 0 and not _aborted_doc_mismatch`. Verified by `test_stab_w1_10_batch_rawbytes_mock_deepcopy` (`<PENDING_NEW_SUITE_PASS>` PASS, 0 GDI handles). |
 | **MAP-018** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_save_user_prefs, _on_app_exit` | **RESOLVED:** Returned `bool` from `_save_user_prefs()`, logged explicit exit warning on failure without blocking `destroy()`, and guarded status/toast UI updates with `winfo_exists()` + `tk.TclError` handling. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-019** | P4 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_close_existing_xuat_cleanup_dialog, on_clean_archive_xuat, ImportFromXUATDialog._on_apply_import, XuatCleanupDialog._on_close` | **RESOLVED:** Added shared `_close_existing_xuat_cleanup_dialog()` with `winfo_exists()` + `tk.TclError` guard clearing `_xuat_cleanup_dialog = None` only after verified teardown, and hardened `XuatCleanupDialog._on_close()`. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-020** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:204-205, 300-303` | Source bundle fingerprint is captured at save start, not file open; external edits while open are overwritten on save (`DEC-18` Option B1). |
-| **MAP-021** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:161-172` | `_get_raw_bytes` `b""` fallback can make non-target SHA-256 verification vacuous. |
+| **MAP-021** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-10` `2026-12-02`) | `core/bundle_io.py:_get_raw_bytes, save_bundle_story` | **RESOLVED:** Removed silent `b""` fallback in `_get_raw_bytes()`; `get_raw_data()` exceptions, non-bytes returns (`None`, `int`, `str`, `MagicMock`), and missing accessors now raise `BundleIOError` immediately (never falling back to stale `raw_data`), while genuinely empty `b""` assets remain valid. Verified by `test_stab_w1_10_batch_rawbytes_mock_deepcopy` (`<PENDING_NEW_SUITE_PASS>` PASS) and `test_p3_s03_binary_v2`. |
 | **MAP-022** | P4 (test-only) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xunity_sync.py:XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches, _default_backup_path` | **RESOLVED:** Preserved protected `find_and_update()` signature (`DEC-20`), switched backups to `_default_backup_path()` (`.txt`-preserving, microsecond + counter collision-safe), excluded `.bak_*` via `_is_excluded_xuat_file`, and logged/recorded unreadable files via `_logger.warning` + `last_scan_errors`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`, 0 GDI handles). |
 | **MAP-023** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Moved `report.rolled_back_files.append(src_path)` inside `try:` after rollback restore succeeds; failed restores append only to `report.errors`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`, 0 GDI handles). |
 | **MAP-024** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/text_encoding.py:split_lines_preserve_eol`, `core/xuat_index.py:build_xuat_index` | **RESOLVED:** Added strict ASCII CRLF/CR/LF `split_lines_preserve_eol()` helper (no U+2028/U+2029 split, zero spurious trailing pair) and replaced `decoded.text.split(nl)` in `build_xuat_index()`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-025** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `core/undo_journal.py:BoxStructuralDelta.jp_keys`, `misora.py:MisoraApp.on_box_copy, on_box_paste, on_box_new, _sync_modified_uids_from_indices, _apply_delta` | **RESOLVED:** Propagated immutable JP keys via parallel `_box_clipboard_jp_keys` and `BoxStructuralDelta.jp_keys` onto newly allocated `Record.uid`s on Paste-Insert and multi-cycle Cut/Undo/Redo without modifying `BoxSnapshot`; external clipboard, `on_box_new()`, and overflow caret pastes never register English text as JP keys. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`7/7 PASS, 0 GDI handles`). |
 | **MAP-026** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp._remap_locks_and_jp_keys, on_apply_raw_commands, _apply_delta` | **RESOLVED:** Replaced ordinal-only remap with two-pass `_box_structural_signature` matching (Pass 1 across positions with `voice_cue` tie-breaker only on duplicates; Pass 2 in-place structural-shell text edit with swapped `voice_cue` guard; direct lock & `_modified_box_uids` remap via `verified_old_to_new`; never fabricating `b.clean_text`), plus non-destructive `BoxStructuralDelta.jp_keys` across repeated Undo/Redo cycles. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`7/7 PASS, 0 GDI handles`). |
-| **MAP-027** | P4 (test-only) | `SOURCE-OBSERVED` | `core/text_encoding.py:190-191` | **Test-only:** `write_atomic_encoded` branches on a test-mock attribute in production code (`Qwen4Max SCAN-010`). |
+| **MAP-027** | P4 (test-only) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-10` `2026-12-02`) | `core/text_encoding.py:write_atomic_encoded`, `tests/test_s2_dirty_contract.py:test_04_on_save_returns_false_on_primary_write_failure` | **RESOLVED:** Removed `hasattr(Path.write_text, "_mock_name")` test-mock branch from `write_atomic_encoded()` and migrated `test_s2_dirty_contract.py::test_04` to `patch.object(Path, "write_bytes", side_effect=OSError("Disk full"))`. Verified by `test_stab_w1_10_batch_rawbytes_mock_deepcopy` (`<PENDING_NEW_SUITE_PASS>` PASS) and `test_s2_dirty_contract`. |
 | **MAP-028** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp.open_file, close_file, on_apply_raw_commands, on_box_cut, on_box_paste, _apply_delta` | **RESOLVED:** Enforced `sync_manager.unregister_jp_keys()` across `close_file()` (active-tab union), `open_file(reload_from_disk=True)` (via `_find_open_doc_key()` before new registration), `on_apply_raw_commands()`, `_apply_delta(DocumentRecordsDelta)`, `on_box_cut()`, `_apply_delta(BoxStructuralDelta)` delete branch, and `on_box_paste(mode="replace")` (all `replaced_old_uids`). Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`7/7 PASS, 0 GDI handles`). |
 | **MAP-029** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp.open_file, on_save, on_box_paste` | **RESOLVED:** Stopped `open_file()` cache-hit backfill from `b.clean_text`, gated `on_save()` fallback strictly on `_original_jp_by_uid is None`, and updated `on_box_paste(mode="replace")` to unregister all `replaced_old_uids`, discard `old_uid` from `_modified_box_uids`, sync `open_documents`, and defer `sync_manager` + `_modified_box_uids` rollback safety until after `replace_box()` succeeds. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`7/7 PASS, 0 GDI handles`). |
 | **MAP-030** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp._sync_modified_uids_from_indices, on_box_paste, on_box_new, _on_card_paste_caret, _build_xuat_batch_targets, _sync_modified_boxes_to_xuat, on_save` | **RESOLVED:** Synced `_modified_box_uids` (including prior `_modified_boxes` edits) and `open_documents[open_k]["modified_box_uids"]` before `_resync_box_indices_from_uids()` across Paste-Insert, `on_box_new()`, and `_on_card_paste_caret()`, and surfaced deduplicated `meta["ineligible_box_count"]` via `INFO` log and `on_save()` status suffix (`DEC-19` Option C1). Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`7/7 PASS, 0 GDI handles`). |
@@ -177,7 +177,7 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-032** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_apply_delta, _restore_failed_undo_op, on_undo, on_redo` | **RESOLVED:** `_apply_delta()` returns `bool` on aborted target switch/bounds/missing-doc guards and `on_undo()`/`on_redo()` catch failures and restore `undo_journal` stack/revision cleanly. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-033** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xunity_sync.py:BatchSyncResult.scan_error_files, XUnitySyncManager.batch_sync, XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches` | **RESOLVED:** Updated `batch_sync`, `find_and_update`, and `preview_matches` to use `split_lines_preserve_eol()` and per-line EOL preservation (`write_atomic_encoded(..., newline=None)` on mixed-EOL files); added `BatchSyncResult.scan_error_files` to record unreadable/decode-failing files. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-034** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Replaced `decoded.text.split(nl)` in `execute_cleanup()` with `split_lines_preserve_eol()` and per-line EOL reassembly/encoding (`newline=None` on mixed-EOL files) for both `remove_line_break` and `keep_blank_line`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
-| **MAP-035** | P4 | `SOURCE-OBSERVED` | `core/story_ast.py:317` | `Box.__deepcopy__` raises `TypeError` by design (`BoxSnapshot` used, preserved per `AGENTS.md §3`); close via 1 isolation guard test. |
+| **MAP-035** | P4 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-10` `2026-12-02`) | `core/story_ast.py:Box.__deepcopy__, BoxSnapshot.from_box, StoryDocument.clone_boxes` | **RESOLVED (isolation guard closure — zero `core/story_ast.py` edits):** Confirmed `Box.__deepcopy__` raises `TypeError` referencing `BoxSnapshot` (`AGENTS.md §3`), and both `Box.snapshot()`/`BoxSnapshot.from_box()` and `StoryDocument.clone_boxes()` produce mutation-independent multi-segment copies. Verified by `test_stab_w1_10_batch_rawbytes_mock_deepcopy` (`<PENDING_NEW_SUITE_PASS>` PASS). |
 | **MAP-036** | P2-low | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-05` `2026-12-01`) | `core/story_ast.py:Box.voice_record, _rebuild_boxes, _get_box_owned_record_indices, _get_box_record_span, set_box_kind, insert_box, replace_box, delete_boxes, move_box` | **RESOLVED:** Added `Box.voice_record` projection in `_rebuild_boxes()`, non-contiguous `_get_box_owned_record_indices()`, and active `voice_record` lookup in `_get_box_record_span()` (eliminating the single-step `break` bug); aligned all 5 callers (`delete_boxes`, `replace_box`, `move_box`, `insert_box`, `set_box_kind`) so intervening staging commands (`face`, `bgm`, `se`) are never deleted, overwritten, or moved. Verified by `test_stab_w1_05_ast_voice_span` (`7/7 PASS`, 0 GDI handles). |
 | **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:is_xuat_file_meaningfully_empty, execute_cleanup, delete_empty_xuat_files` | **RESOLVED:** Replaced `text.split(nl)` / `re.split` in both `Path` and `str` branches of `is_xuat_file_meaningfully_empty()` with `split_lines_preserve_eol()`, preventing false-empty detection on mixed-EOL files (`# comment\nJP=EN\r\n` -> `False`) while keeping `delete_empty_xuat_files()` confirmation-gated. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-038** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xuat_index.py:build_xuat_index, XuatIndex.lookup_candidates`, `misora.py:_poll_xuat_index_queue, ImportFromXUATDialog._populate_rows` | **RESOLVED (verification closure):** Confirmed UTF-8/UTF-16 LE/BE BOM stripping before line-1 key parsing, deterministic `str.casefold` walk + line-number duplicate precedence, `skipped_files` accounting (`files_scanned == len(files_indexed) + len(skipped_files)`), and UI surfacing of `Skipped: N`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`). |
diff --git a/misora.py b/misora.py
index 15a85e9..b8590d3 100644
--- a/misora.py
+++ b/misora.py
@@ -25554,6 +25554,12 @@ class BatchTranslateDialog(tk.Toplevel):
         self._batch_open: bool = False
         self._close_requested: bool = False
         self._poll_job: Optional[str] = None
+        self._target_doc: Optional[Any] = None
+        self._target_doc_id: Optional[int] = None
+        self._target_file_path: Optional[Union[str, Path]] = None
+        self._target_norm_path: str = ""
+        self._applied_count: int = 0
+        self._aborted_doc_mismatch: bool = False
         self.worker_queue: queue.Queue = queue.Queue()
 
         content = tk.Frame(self, bg=t["bg_panel"], padx=18, pady=12)
@@ -25615,6 +25621,23 @@ class BatchTranslateDialog(tk.Toplevel):
             except Exception as exc:
                 self.app.logger.warning("MTL", f"end_batch error: {exc}")
 
+    def _is_target_doc_active(
+        self,
+        msg_norm_path: Optional[str] = None,
+        msg_doc_id: Optional[int] = None,
+    ) -> bool:
+        """Verify target document object identity and canonical path still match active document."""
+        active_doc = getattr(self.app, "current_doc", None)
+        if active_doc is None or self._target_doc is None or active_doc is not self._target_doc:
+            return False
+        expected_doc_id = self._target_doc_id if msg_doc_id is None else msg_doc_id
+        if expected_doc_id is not None and id(active_doc) != expected_doc_id:
+            return False
+        active_fp = getattr(self.app, "current_file_path", None)
+        active_norm = MisoraApp._norm_meta_path_key(active_fp) if active_fp else ""
+        expected_norm = self._target_norm_path if msg_norm_path is None else msg_norm_path
+        return active_norm == expected_norm
+
     def _schedule_poll(self):
         if self._poll_job:
             try:
@@ -25654,7 +25677,7 @@ class BatchTranslateDialog(tk.Toplevel):
             except Exception:
                 pass
             self._poll_job = None
-        for attr in ("var_engine", "var_scope", "var_delay"):
+        for attr in ("var_engine", "var_scope", "var_delay", "_target_doc"):
             if hasattr(self, attr):
                 setattr(self, attr, None)
         try:
@@ -25712,20 +25735,40 @@ class BatchTranslateDialog(tk.Toplevel):
         engine = MTLEngine(cfg)
         xuat_cache = getattr(self.app, "xuat_entries", None)
 
-        # Snapshot target box data on UI thread (Rule 15)
+        # Snapshot target document identity & box provenance on UI thread (Rule 15 / MAP-017)
+        target_doc = doc
+        doc_obj_id = id(target_doc)
+        target_file_path = getattr(self.app, "current_file_path", None)
+        target_norm_path = MisoraApp._norm_meta_path_key(target_file_path) if target_file_path else ""
+        self._target_doc = target_doc
+        self._target_doc_id = doc_obj_id
+        self._target_file_path = target_file_path
+        self._target_norm_path = target_norm_path
+        self._applied_count = 0
+        self._aborted_doc_mismatch = False
+
         target_inputs = [
-            (b_idx, doc.boxes[b_idx].speaker, doc.boxes[b_idx].clean_text)
+            (
+                b_idx,
+                _get_box_uid(doc.boxes[b_idx]),
+                doc.boxes[b_idx].speaker,
+                doc.boxes[b_idx].clean_text,
+                _hash_mtl_source(doc.boxes[b_idx].clean_text),
+            )
             for b_idx in targets
         ]
 
         # Begin undo batch on UI thread before worker thread starts
-        self.app.undo_journal.begin_batch(f"Batch Translate ({len(targets)} boxes)")
+        self.app.undo_journal.begin_batch(
+            f"Batch Translate ({len(targets)} boxes)",
+            file_path=str(target_file_path or ""),
+        )
         self._batch_open = True
 
         def worker():
             translated_count = 0
             try:
-                for step, (b_idx, spk, raw_text) in enumerate(target_inputs):
+                for step, (b_idx, box_uid, spk, raw_text, pre_src_hash) in enumerate(target_inputs):
                     if self._cancelled:
                         break
                     raw_clean = raw_text.strip()
@@ -25734,7 +25777,18 @@ class BatchTranslateDialog(tk.Toplevel):
                     try:
                         res = engine.translate(raw_clean, config=cfg, xuat_cache=xuat_cache)
                         translated_count += 1
-                        self.worker_queue.put(("progress", step + 1, b_idx, spk, raw_text, res))
+                        self.worker_queue.put((
+                            "progress",
+                            step + 1,
+                            b_idx,
+                            spk,
+                            raw_text,
+                            res,
+                            target_norm_path,
+                            doc_obj_id,
+                            box_uid,
+                            pre_src_hash,
+                        ))
                     except Exception as exc:
                         self.worker_queue.put(("error", step + 1, b_idx, str(exc)))
 
@@ -25753,40 +25807,118 @@ class BatchTranslateDialog(tk.Toplevel):
         done_received = False
         final_count = 0
         final_skipped = 0
+        logger = getattr(self.app, "logger", None)
         try:
             while True:
                 msg = self.worker_queue.get_nowait()
                 kind = msg[0]
                 if kind == "progress":
-                    _, step, b_idx, spk, old_tx, new_tx = msg
+                    if len(msg) >= 10:
+                        _, step, b_idx, spk, old_tx, new_tx, msg_norm_path, msg_doc_id, box_uid, pre_src_hash = msg[:10]
+                    else:
+                        _, step, b_idx, spk, old_tx, new_tx = msg[:6]
+                        msg_norm_path = self._target_norm_path
+                        msg_doc_id = self._target_doc_id
+                        box_uid = None
+                        pre_src_hash = _hash_mtl_source(old_tx)
+
+                    if not self._is_target_doc_active(msg_norm_path, msg_doc_id):
+                        if not self._aborted_doc_mismatch:
+                            self._aborted_doc_mismatch = True
+                            self._cancelled = True
+                            if logger is not None:
+                                logger.warning(
+                                    "MTL",
+                                    f"Batch translate aborted: active document changed from '{self._target_norm_path}' "
+                                    f"(doc_id={self._target_doc_id}); discarding stale result for box #{b_idx + 1}.",
+                                )
+                            self._end_undo_batch()
+                        continue
+
+                    doc = self.app.current_doc
+                    resolved_idx: Optional[int] = None
+                    if doc and box_uid is not None:
+                        resolved_idx = next(
+                            (i for i, b in enumerate(doc.boxes) if _get_box_uid(b) == box_uid),
+                            None,
+                        )
+                    elif doc and 0 <= b_idx < len(doc.boxes):
+                        resolved_idx = b_idx
+
                     if self.winfo_exists() and not self._close_requested:
                         self.progress.config(value=step)
-                        self.lbl_status.config(text=f"Translating Box {b_idx + 1} ({step} / {self.progress['maximum']})...")
-                    # Apply on main UI thread (Rule 15)
-                    doc = self.app.current_doc
-                    if doc and 0 <= b_idx < len(doc.boxes):
-                        if not self.app.is_box_locked(b_idx):
-                            # Mutate AST first (S07 / BUG-13)
+                        disp_idx = resolved_idx if resolved_idx is not None else b_idx
+                        self.lbl_status.config(
+                            text=f"Translating Box {disp_idx + 1} ({step} / {self.progress['maximum']})..."
+                        )
+
+                    if resolved_idx is None:
+                        if logger is not None:
+                            logger.warning(
+                                "MTL",
+                                f"Batch translate skipped missing box uid={box_uid} (orig idx={b_idx}).",
+                            )
+                        continue
+
+                    if self.app.is_box_locked(resolved_idx):
+                        continue
+
+                    target_box = doc.boxes[resolved_idx]
+                    if _hash_mtl_source(target_box.clean_text) != pre_src_hash:
+                        if logger is not None:
+                            logger.warning(
+                                "MTL",
+                                f"Batch translate skipped stale box #{resolved_idx + 1} (uid={box_uid}): source changed in flight.",
+                            )
+                        continue
+
+                    # Mutate AST first (S07 / BUG-13 / MAP-017)
+                    old_seg_texts = (
+                        [game_to_xuat(s.text) for s in target_box.segs]
+                        if len(target_box.segs) > 1
+                        else None
+                    )
+                    try:
+                        if hasattr(self.app, "_flush_quick_edit_session"):
                             self.app._flush_quick_edit_session(sync_from_widget=False)
-                            doc.inject_box(b_idx, spk, new_tx)
-                            self.app.undo_journal.record(
-                                BoxEditDelta(
-                                    box_index=b_idx,
-                                    old_speaker=spk,
-                                    new_speaker=spk,
-                                    old_text=old_tx,
-                                    new_text=new_tx,
-                                    file_path=str(self.app.current_file_path or ""),
-                                    box_uid=doc.boxes[b_idx].uid,
-                                    source="mtl",
-                                )
+                        doc.inject_box(resolved_idx, spk, new_tx)
+                        updated_box = doc.boxes[resolved_idx]
+                        new_seg_texts = (
+                            [game_to_xuat(s.text) for s in updated_box.segs]
+                            if len(updated_box.segs) > 1
+                            else None
+                        )
+                        applied_uid = box_uid if box_uid is not None else _get_box_uid(updated_box)
+                        self.app.undo_journal.record(
+                            BoxEditDelta(
+                                box_index=resolved_idx,
+                                old_speaker=spk,
+                                new_speaker=spk,
+                                old_text=old_tx,
+                                new_text=new_tx,
+                                file_path=str(self._target_file_path or ""),
+                                box_uid=applied_uid,
+                                source="mtl",
+                                old_seg_texts=old_seg_texts,
+                                new_seg_texts=new_seg_texts,
+                            )
+                        )
+                        self.app._modified_boxes.add(resolved_idx)
+                        if applied_uid is not None and hasattr(self.app, "_modified_box_uids"):
+                            self.app._modified_box_uids.add(applied_uid)
+                        self._applied_count += 1
+                    except Exception as exc:
+                        if logger is not None:
+                            logger.exception(
+                                f"MTL: Batch translate failed to apply box #{resolved_idx + 1} (uid={box_uid})",
+                                exc,
                             )
-                            self.app._modified_boxes.add(b_idx)
                 elif kind == "error":
                     _, step, b_idx, err_str = msg
-                    self.app.logger.warning("MTL", f"Batch translate failed on box {b_idx}: {err_str}")
+                    if logger is not None:
+                        logger.warning("MTL", f"Batch translate failed on box {b_idx}: {err_str}")
                 elif kind == "done":
-                    _, final_count, final_skipped = msg
+                    _, final_count, final_skipped = msg[:3]
                     done_received = True
                     break
         except queue.Empty:
@@ -25795,10 +25927,15 @@ class BatchTranslateDialog(tk.Toplevel):
         if done_received:
             self._is_running = False
             self._end_undo_batch()
-            if self.app.current_file_path:
-                self.app._mark_document_dirty(self.app.current_file_path)
-            self.app._dirty_state_changed()
-            self.app._update_views()
+            if (
+                self._applied_count > 0
+                and not self._aborted_doc_mismatch
+                and self._is_target_doc_active()
+            ):
+                if self._target_file_path:
+                    self.app._mark_document_dirty(self._target_file_path)
+                self.app._dirty_state_changed()
+                self.app._update_views()
 
             if self._close_requested:
                 safe_grab_release(self)
@@ -25808,13 +25945,16 @@ class BatchTranslateDialog(tk.Toplevel):
 
             if self.winfo_exists():
                 self.btn_start.config(state="normal")
-                stat_txt = f"Completed: {final_count} boxes translated."
-                toast_txt = f"✓ Batch translated {final_count} boxes"
-                if final_skipped > 0:
-                    stat_txt += f" ({final_skipped} locked boxes preserved)"
-                    toast_txt += f" ({final_skipped} locked boxes preserved)"
-                self.lbl_status.config(text=stat_txt)
-                self.app.show_toast(toast_txt)
+                if self._aborted_doc_mismatch:
+                    self.lbl_status.config(text="Batch aborted: active document changed.")
+                else:
+                    stat_txt = f"Completed: {self._applied_count} boxes translated."
+                    toast_txt = f"✓ Batch translated {self._applied_count} boxes"
+                    if final_skipped > 0:
+                        stat_txt += f" ({final_skipped} locked boxes preserved)"
+                        toast_txt += f" ({final_skipped} locked boxes preserved)"
+                    self.lbl_status.config(text=stat_txt)
+                    self.app.show_toast(toast_txt)
         elif self._is_running or self._close_requested:
             self._schedule_poll()
 
diff --git a/tests/test_s2_dirty_contract.py b/tests/test_s2_dirty_contract.py
index d633c6e..ca4dde2 100644
--- a/tests/test_s2_dirty_contract.py
+++ b/tests/test_s2_dirty_contract.py
@@ -277,8 +277,8 @@ class TestS2DirtyContract(unittest.TestCase):
         if path in self.app.open_documents:
             self.app.open_documents[path]["dirty"] = True
 
-        # Patch write_text to raise OSError
-        with patch.object(Path, "write_text", side_effect=OSError("Disk full")):
+        # Patch write_bytes to raise OSError
+        with patch.object(Path, "write_bytes", side_effect=OSError("Disk full")):
             res = self.app.on_save()
 
         self.assertIs(type(res), bool, "on_save() must return a strict bool on failure")
diff --git a/tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py b/tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py
new file mode 100644
index 0000000..2930e98
--- /dev/null
+++ b/tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py
@@ -0,0 +1,466 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+STAB-W1-10 Regression Suite — Zero Tk Roots / Zero GDI Handles
+===============================================================
+Covers:
+  - MAP-017: BatchTranslateDialog document-identity guard, UID re-resolution, lock/staleness
+             skip, multi-segment BoxEditDelta undo parity, _modified_box_uids, exception
+             resilience, and zero false-dirty on document switch or zero applied mutations.
+  - MAP-021: core/bundle_io._get_raw_bytes & save_bundle_story fail-closed verification.
+  - MAP-027: Production mock-branch removal in core/text_encoding.write_atomic_encoded.
+  - MAP-035: Box.__deepcopy__ isolation guard + BoxSnapshot / clone_boxes independence.
+"""
+
+import ast
+import copy
+import inspect
+import queue
+import shutil
+import sys
+import tempfile
+import types
+import unittest
+from pathlib import Path
+from types import SimpleNamespace
+from unittest.mock import MagicMock, patch
+
+_REPO = Path(__file__).resolve().parent.parent
+if str(_REPO) not in sys.path:
+    sys.path.insert(0, str(_REPO))
+
+import misora  # noqa: E402
+from core import bundle_io, text_encoding  # noqa: E402
+from core.mtl_engine import MTLConfig  # noqa: E402
+from core.story_ast import BoxSnapshot, Record, StoryDocument  # noqa: E402
+from core.undo_journal import MasterUndoJournal  # noqa: E402
+
+
+class _FakeLogger:
+    def __init__(self):
+        self.warnings = []
+        self.exceptions = []
+
+    def warning(self, category, message):
+        self.warnings.append((category, message))
+
+    def exception(self, message, exc=None):
+        self.exceptions.append((message, exc))
+
+
+class _FakeProgress:
+    def __init__(self):
+        self.data = {"maximum": 0, "value": 0}
+
+    def config(self, **kwargs):
+        self.data.update(kwargs)
+
+    def __getitem__(self, key):
+        return self.data[key]
+
+
+class TestStabW110BatchRawbytesMockDeepcopy(unittest.TestCase):
+    """Isolated zero-GDI regression suite for MAP-017, MAP-021, MAP-027, MAP-035."""
+
+    def setUp(self):
+        self.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_w1_10_"))
+
+    def tearDown(self):
+        shutil.rmtree(self.tmp_dir, ignore_errors=True)
+
+    @staticmethod
+    def _make_doc(texts):
+        recs = [Record(cmd_id=0, cmd_name="title", args=["Title"])]
+        for idx, item in enumerate(texts):
+            if idx > 0:
+                recs.append(Record(cmd_id=10, cmd_name="touch", args=[]))
+            if isinstance(item, list):
+                for seg_txt in item:
+                    recs.append(Record(cmd_id=6, cmd_name="print", args=["Pecorine", seg_txt]))
+            else:
+                recs.append(Record(cmd_id=6, cmd_name="print", args=["Pecorine", item]))
+        return StoryDocument(recs)
+
+    @staticmethod
+    def _make_batch_app_and_dialog(doc, file_path):
+        app = SimpleNamespace()
+        app.current_doc = doc
+        app.current_file_path = file_path
+        app.current_box_idx = 0
+        app.mtl_config = MTLConfig(active_engine="Google")
+        app.xuat_entries = None
+        app.undo_journal = MasterUndoJournal()
+        app.logger = _FakeLogger()
+        app.locked_indices = set()
+        app.is_box_locked = lambda idx: idx in app.locked_indices
+        app._modified_boxes = set()
+        app._modified_box_uids = set()
+        app.dirty_marks = []
+        app.dirty_state_changes = 0
+        app.view_updates = 0
+        app.toasts = []
+        app.flush_calls = 0
+
+        def _flush_qe(sync_from_widget=True):
+            app.flush_calls += 1
+            return True
+
+        def _mark_dirty(fp):
+            app.dirty_marks.append(fp)
+
+        def _dirty_changed():
+            app.dirty_state_changes += 1
+
+        def _update_views():
+            app.view_updates += 1
+
+        def _show_toast(msg):
+            app.toasts.append(msg)
+
+        app._flush_quick_edit_session = _flush_qe
+        app._mark_document_dirty = _mark_dirty
+        app._dirty_state_changed = _dirty_changed
+        app._update_views = _update_views
+        app.show_toast = _show_toast
+
+        dlg = SimpleNamespace()
+        dlg.app = app
+        dlg._cancelled = False
+        dlg._is_running = False
+        dlg._batch_open = False
+        dlg._close_requested = False
+        dlg._poll_job = None
+        dlg._target_doc = None
+        dlg._target_doc_id = None
+        dlg._target_file_path = None
+        dlg._target_norm_path = ""
+        dlg._applied_count = 0
+        dlg._aborted_doc_mismatch = False
+        dlg.worker_queue = queue.Queue()
+        dlg.var_engine = SimpleNamespace(get=lambda: "Google")
+        dlg.var_scope = SimpleNamespace(get=lambda: "all")
+        dlg.var_delay = SimpleNamespace(get=lambda: 0.0)
+        dlg.btn_start = SimpleNamespace(config=lambda **_kw: None)
+        dlg.progress = _FakeProgress()
+        dlg.lbl_status = SimpleNamespace(text="", config=lambda **kw: setattr(dlg.lbl_status, "text", kw.get("text", dlg.lbl_status.text)))
+        dlg.winfo_exists = lambda: True
+        dlg.after = lambda _ms, _fn: "poll_job_1"
+        dlg.after_cancel = lambda _job: None
+        dlg.destroy = lambda: None
+
+        for name in (
+            "_end_undo_batch",
+            "_is_target_doc_active",
+            "_schedule_poll",
+            "_start_batch",
+            "_poll_worker_queue",
+        ):
+            setattr(dlg, name, types.MethodType(getattr(misora.BatchTranslateDialog, name), dlg))
+
+        return app, dlg
+
+    # ------------------------------------------------------------------
+    # MAP-017 Test 1: Document-switch / close guard & zero false-dirty
+    # ------------------------------------------------------------------
+    def test_01_map017_batch_doc_switch_close_and_zero_applied_no_dirty(self):
+        path_a = self.tmp_dir / "doc_a.unity3d"
+        path_b = self.tmp_dir / "doc_b.unity3d"
+        doc_a = self._make_doc(["Orig A1", "Orig A2"])
+        doc_b = self._make_doc(["Orig B1", "Orig B2"])
+        app, dlg = self._make_batch_app_and_dialog(doc_a, path_a)
+
+        end_calls = []
+        orig_end = app.undo_journal.end_batch
+
+        def spy_end():
+            end_calls.append(1)
+            return orig_end()
+
+        class _InlineThread:
+            def __init__(self, target, daemon=True):
+                self._target = target
+
+            def start(self):
+                self._target()
+
+        with patch.object(app.undo_journal, "end_batch", side_effect=spy_end), \
+             patch("misora.MTLEngine.translate", side_effect=lambda tx, **_kw: f"EN:{tx}"), \
+             patch("misora.threading.Thread", _InlineThread):
+            dlg._start_batch()
+            app.current_doc = doc_b
+            app.current_file_path = path_b
+            dlg._poll_worker_queue()
+
+        # Doc B and Doc A must both remain untouched
+        self.assertEqual(doc_b.boxes[0].clean_text, "Orig B1")
+        self.assertEqual(doc_b.boxes[1].clean_text, "Orig B2")
+        self.assertEqual(doc_a.boxes[0].clean_text, "Orig A1")
+        self.assertEqual(doc_a.boxes[1].clean_text, "Orig A2")
+        self.assertTrue(dlg._aborted_doc_mismatch)
+        self.assertTrue(dlg._cancelled)
+        self.assertFalse(dlg._batch_open)
+        self.assertFalse(dlg._is_running)
+        self.assertEqual(len(end_calls), 1, "end_batch() must be called strictly once (BUG-14)")
+        self.assertTrue(any("active document changed" in msg for _c, msg in app.logger.warnings))
+        self.assertEqual(app.dirty_marks, [], "Switched-to Doc B must never be marked dirty")
+        self.assertEqual(app.dirty_state_changes, 0)
+        self.assertEqual(app.view_updates, 0)
+
+        # Case 2: Zero applied mutations on still-active clean Doc A (e.g. all boxes error) -> no false-dirty
+        app2, dlg2 = self._make_batch_app_and_dialog(doc_a, path_a)
+        with patch("misora.MTLEngine.translate", side_effect=RuntimeError("API down")), \
+             patch("misora.threading.Thread", _InlineThread):
+            dlg2._start_batch()
+            dlg2._poll_worker_queue()
+
+        self.assertEqual(dlg2._applied_count, 0)
+        self.assertEqual(app2.dirty_marks, [], "Doc A must stay clean when _applied_count == 0")
+        self.assertEqual(app2.dirty_state_changes, 0)
+        self.assertEqual(app2.view_updates, 0)
+
+        # Case 3: Closing active document (current_doc = None) mid-flight aborts cleanly
+        app3, dlg3 = self._make_batch_app_and_dialog(doc_a, path_a)
+        with patch("misora.MTLEngine.translate", side_effect=lambda tx, **_kw: f"EN:{tx}"), \
+             patch("misora.threading.Thread", _InlineThread):
+            dlg3._start_batch()
+            app3.current_doc = None
+            app3.current_file_path = None
+            dlg3._poll_worker_queue()
+
+        self.assertTrue(dlg3._aborted_doc_mismatch)
+        self.assertEqual(app3.dirty_marks, [])
+        self.assertEqual(doc_a.boxes[0].clean_text, "Orig A1")
+
+    # ------------------------------------------------------------------
+    # MAP-017 Test 2: UID resolution, lock/staleness, multi-seg & exc
+    # ------------------------------------------------------------------
+    def test_02_map017_uid_resolution_lock_staleness_multiseg_and_exception(self):
+        path = self.tmp_dir / "multi.unity3d"
+        doc = self._make_doc([["Seg1", "Seg2"], "Box1", "Box2", "Box3"])
+        uid_b0 = misora._get_box_uid(doc.boxes[0])
+        uid_b1 = misora._get_box_uid(doc.boxes[1])
+        uid_b2 = misora._get_box_uid(doc.boxes[2])
+        uid_b3 = misora._get_box_uid(doc.boxes[3])
+        app, dlg = self._make_batch_app_and_dialog(doc, path)
+
+        class _InlineThread:
+            def __init__(self, target, daemon=True):
+                self._target = target
+
+            def start(self):
+                self._target()
+
+        with patch("misora.MTLEngine.translate", side_effect=lambda tx, **_kw: f"TR:{tx}"), \
+             patch("misora.threading.Thread", _InlineThread):
+            dlg._start_batch()
+
+        # Mutate document structure & state while messages are queued in flight:
+        # 1) Insert a new box at index 0 so old Box 0..3 shift to indices 1..4
+        doc.insert_box(0, BoxSnapshot(speaker="Kokkoro", voice_cue="", kind="print", seg_texts=["Inserted"]))
+        # 2) Lock shifted orig Box 1 (now index 2)
+        app.locked_indices.add(2)
+        # 3) Edit shifted orig Box 2 (now index 3) in-flight -> stale pre_src_hash
+        doc.inject_box(3, "Pecorine", "Edited in flight")
+
+        # 4) Force inject_box to raise ONLY for orig Box 3 (now index 4)
+        orig_inject = doc.inject_box
+
+        def flaky_inject(idx, spk, txt, *args, **kwargs):
+            if idx == 4:
+                raise RuntimeError("Simulated inject failure")
+            return orig_inject(idx, spk, txt, *args, **kwargs)
+
+        with patch.object(doc, "inject_box", side_effect=flaky_inject):
+            dlg._poll_worker_queue()
+
+        # Shifted orig Box 0 (now index 1) translated accurately at resolved_idx=1
+        self.assertEqual(doc.boxes[1].clean_text, "TR:Seg1Seg2")
+        self.assertIn(1, app._modified_boxes)
+        self.assertIn(uid_b0, app._modified_box_uids)
+
+        # Locked shifted orig Box 1 (index 2) & stale shifted orig Box 2 (index 3) preserved
+        self.assertEqual(doc.boxes[2].clean_text, "Box1")
+        self.assertNotIn(uid_b1, app._modified_box_uids)
+        self.assertEqual(doc.boxes[3].clean_text, "Edited in flight")
+        self.assertNotIn(uid_b2, app._modified_box_uids)
+
+        # Exception on index 4 logged via app.logger.exception and did NOT strand dialog flags
+        self.assertEqual(doc.boxes[4].clean_text, "Box3")
+        self.assertNotIn(uid_b3, app._modified_box_uids)
+        self.assertEqual(len(app.logger.exceptions), 1)
+        self.assertFalse(dlg._is_running)
+        self.assertFalse(dlg._batch_open)
+        self.assertEqual(dlg._applied_count, 1)
+
+        # Verify multi-segment BoxEditDelta undo parity
+        op = app.undo_journal.pop_undo(path)
+        self.assertIsNotNone(op)
+        delta = op.deltas[0]
+        self.assertEqual(delta.box_index, 1)
+        self.assertEqual(delta.box_uid, uid_b0)
+        self.assertEqual(delta.old_seg_texts, ["Seg1", "Seg2"])
+        self.assertEqual(len(delta.new_seg_texts), 2)
+        doc.inject_box(delta.box_index, delta.old_speaker, delta.old_text, seg_texts=delta.old_seg_texts)
+        self.assertEqual([s.text for s in doc.boxes[1].segs], ["Seg1", "Seg2"])
+
+    # ------------------------------------------------------------------
+    # MAP-021 Test 3: _get_raw_bytes & save_bundle_story fail-closed
+    # ------------------------------------------------------------------
+    def test_03_map021_get_raw_bytes_and_save_bundle_fail_closed(self):
+        # 1) Raising get_raw_data() must raise BundleIOError immediately (even if raw_data exists!)
+        class _RaisingGetter:
+            path_id = 99
+            raw_data = b"stale_should_never_be_used"
+
+            def get_raw_data(self):
+                raise OSError("corrupt stream")
+
+        with self.assertRaises(bundle_io.BundleIOError):
+            bundle_io._get_raw_bytes(_RaisingGetter())
+
+        # 2) Non-bytes returns from get_raw_data() / raw_data must raise BundleIOError
+        for bad_val in (None, 5, "abc", MagicMock()):
+            obj = SimpleNamespace(path_id=10, get_raw_data=lambda v=bad_val: v)
+            with self.assertRaises(bundle_io.BundleIOError):
+                bundle_io._get_raw_bytes(obj)
+
+        obj_bad_raw_attr = SimpleNamespace(path_id=11, raw_data="not_bytes")
+        with self.assertRaises(bundle_io.BundleIOError):
+            bundle_io._get_raw_bytes(obj_bad_raw_attr)
+
+        # 3) Missing both accessors must raise BundleIOError
+        with self.assertRaises(bundle_io.BundleIOError):
+            bundle_io._get_raw_bytes(SimpleNamespace(path_id=12))
+
+        # 4) Genuine empty b"" asset must succeed cleanly
+        empty_obj = SimpleNamespace(path_id=13, get_raw_data=lambda: b"")
+        self.assertEqual(bundle_io._get_raw_bytes(empty_obj), b"")
+
+        # 5) End-to-end save_bundle_story fail-closed checks
+        class _MockAsset:
+            def __init__(self, path_id, type_name, raw_bytes, name="asset", get_fn=None):
+                self.path_id = path_id
+                self.type = SimpleNamespace(name=type_name)
+                self.assets_file = SimpleNamespace(name="archive")
+                self._data = SimpleNamespace(m_Name=name, m_Script=raw_bytes, save=lambda: None)
+                self._raw = raw_bytes
+                if get_fn is not None:
+                    self.get_raw_data = get_fn
+                else:
+                    self.get_raw_data = lambda: self._raw
+
+            def read(self):
+                return self._data
+
+        doc = self._make_doc(["Modified line"])
+        orig_bin = self._make_doc(["Orig line"]).to_binary()
+        target_obj = _MockAsset(1, "TextAsset", orig_bin, name="storydata_1")
+        out_path = self.tmp_dir / "bundle.unity3d"
+        out_path.write_bytes(b"ORIGINAL_BUNDLE_CONTENT")
+
+        # (a) Pre-save failing non-target raises BundleIOError and preserves file & _is_saving=False
+        env_pre_fail = SimpleNamespace(
+            objects=[target_obj, _MockAsset(2, "MonoBehaviour", b"x", get_fn=lambda: (_ for _ in ()).throw(RuntimeError("boom")))],
+            file=SimpleNamespace(save=lambda **_kw: b"rep"),
+        )
+        with self.assertRaises(bundle_io.BundleIOError):
+            bundle_io.save_bundle_story(env_pre_fail, target_obj, doc, out_path)
+        self.assertEqual(out_path.read_bytes(), b"ORIGINAL_BUNDLE_CONTENT")
+        self.assertFalse(bundle_io._is_saving)
+
+        # (b) Post-save non-target returning None raises BundleIOError and preserves original
+        env_ok = SimpleNamespace(
+            objects=[target_obj, _MockAsset(2, "MonoBehaviour", b"valid")],
+            file=SimpleNamespace(save=lambda **_kw: b"REPACKED"),
+        )
+        check_env_bad = SimpleNamespace(
+            objects=[
+                _MockAsset(1, "TextAsset", doc.to_binary(), name="storydata_1"),
+                _MockAsset(2, "MonoBehaviour", b"valid", get_fn=lambda: None),
+            ]
+        )
+        with patch("core.bundle_io.get_unitypy") as mock_upy:
+            mock_upy.return_value.load.return_value = check_env_bad
+            with self.assertRaises(bundle_io.BundleIOError):
+                bundle_io.save_bundle_story(env_ok, target_obj, doc, out_path)
+        self.assertEqual(out_path.read_bytes(), b"ORIGINAL_BUNDLE_CONTENT")
+        self.assertFalse(bundle_io._is_saving)
+
+        # (c) Genuinely empty b"" non-target object succeeds cleanly
+        env_empty_ok = SimpleNamespace(
+            objects=[target_obj, _MockAsset(2, "MonoBehaviour", b"")],
+            file=SimpleNamespace(save=lambda **_kw: b"REPACKED_EMPTY_OK"),
+        )
+        check_env_empty_ok = SimpleNamespace(
+            objects=[
+                _MockAsset(1, "TextAsset", doc.to_binary(), name="storydata_1"),
+                _MockAsset(2, "MonoBehaviour", b""),
+            ]
+        )
+        with patch("core.bundle_io.get_unitypy") as mock_upy:
+            mock_upy.return_value.load.return_value = check_env_empty_ok
+            size = bundle_io.save_bundle_story(env_empty_ok, target_obj, doc, out_path)
+        self.assertEqual(size, len(b"REPACKED_EMPTY_OK"))
+        self.assertEqual(out_path.read_bytes(), b"REPACKED_EMPTY_OK")
+
+    # ------------------------------------------------------------------
+    # MAP-027 Test 4: No mock-name branch in text_encoding + write_bytes fail
+    # ------------------------------------------------------------------
+    def test_04_map027_no_mock_branch_in_text_encoding_and_write_bytes_failure(self):
+        src = inspect.getsource(text_encoding.write_atomic_encoded)
+        self.assertNotIn("_mock_name", src)
+        self.assertNotIn("write_text", src)
+
+        tree = ast.parse(src)
+        attr_names = {
+            node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)
+        }
+        self.assertNotIn("_mock_name", attr_names)
+        self.assertNotIn("write_text", attr_names)
+
+        target = self.tmp_dir / "sample.txt"
+        target.write_bytes(b"ORIGINAL_BYTES")
+
+        with patch.object(Path, "write_bytes", side_effect=OSError("Disk full")):
+            with self.assertRaises(OSError):
+                text_encoding.write_atomic_encoded(target, "NEW_CONTENT")
+
+        self.assertEqual(target.read_bytes(), b"ORIGINAL_BYTES")
+        leftover_tmps = list(self.tmp_dir.glob("*.tmp"))
+        self.assertEqual(leftover_tmps, [], "No orphaned .tmp files may remain after write_bytes failure")
+
+    # ------------------------------------------------------------------
+    # MAP-035 Test 5: Box.__deepcopy__ isolation guard & BoxSnapshot/clone
+    # ------------------------------------------------------------------
+    def test_05_map035_box_deepcopy_isolation_guard(self):
+        doc = StoryDocument([
+            Record(cmd_id=9, cmd_name="voice", args=["vo_001"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Part 1"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Part 2"]),
+        ])
+        orig_box = doc.boxes[0]
+
+        with self.assertRaises(TypeError) as ctx:
+            copy.deepcopy(orig_box)
+        self.assertIn("BoxSnapshot", str(ctx.exception))
+
+        snap_from_method = orig_box.snapshot()
+        snap_from_cls = BoxSnapshot.from_box(orig_box)
+        self.assertEqual(snap_from_method.seg_texts, ["Part 1", "Part 2"])
+        self.assertEqual(snap_from_cls.seg_texts, ["Part 1", "Part 2"])
+
+        # Mutating snapshot list must not affect orig_box or snap_from_cls
+        snap_from_method.seg_texts[0] = "Mutated Snap"
+        self.assertEqual([s.text for s in orig_box.segs], ["Part 1", "Part 2"])
+        self.assertEqual(snap_from_cls.seg_texts, ["Part 1", "Part 2"])
+
+        # StoryDocument.clone_boxes([0], 0) produces an independent multi-segment clone
+        cloned = doc.clone_boxes([0], 0)
+        self.assertEqual(len(cloned), 1)
+        self.assertEqual(len(doc.boxes), 2)
+        self.assertEqual([s.text for s in cloned[0].segs], ["Part 1", "Part 2"])
+
+        doc.inject_box(1, "Kokkoro", "Replaced", seg_texts=["New 1", "New 2"])
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual([s.text for s in doc.boxes[0].segs], ["Part 1", "Part 2"])
+        self.assertEqual(doc.boxes[1].speaker, "Kokkoro")
+        self.assertEqual([s.text for s in doc.boxes[1].segs], ["New 1", "New 2"])
+
+
+if __name__ == "__main__":
+    unittest.main(verbosity=2)
```

---

## 5. Sandbox Pre-Validation & Post-Proceed Execution Gates

### Sandbox Pre-Validation Results (`%TEMP%\misora_w1_10_sandbox`, cleaned up after verification)
- `git -C D:\Misora-Editor apply --check`: **EXIT 0**
- BOM-safe `utf-8-sig` `compile(..., 'exec')` with `-W error::SyntaxWarning` on `__init__.py`, `core/bundle_io.py`, `core/text_encoding.py`, `misora.py`, `tests/test_s2_dirty_contract.py`, `tests/test_stab_w1_10_batch_rawbytes_mock_deepcopy.py`: **COMPILE_OK**
- Sandbox `countTestCases()`: **`608`** (`603 + 5`)
- New zero-GDI suite (`tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy`, 0 Tk roots / 0 GDI handles): **Ran 5 tests in 0.037s — OK**
- Targeted Batch 1 (`test_p3_s03_binary_v2`, `test_s6_threading_decoupling`, `test_p3_s11_mtl_threading`, `test_s8a_dialog_grab_safety`, `test_s8b3_encoding_detection`, `test_v15_s01_stability_remediation`): **Ran 57 tests in 94.776s — OK**
- Targeted Batch 2 (`test_s2_dirty_contract`, `test_s3_document_close`, `test_p3_s06_doc_state_save`, `test_s9b_replace_all_bundle_safety`, `test_stab_w0_02_teardown_lifecycle`): **Ran 45 tests in 117.113s** — `39 PASS`, `5 SKIP` (missing `storydata_1001005.unity3d`), `1 FAIL` (`test_s2_dirty_contract::test_07_on_save_xuat_failure_keeps_true_retains_modified_boxes`, confirmed pre-existing at clean `HEAD` `77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182`). `test_s2_dirty_contract::test_04` **PASS**.

### Post-Proceed Execution Gates (On `D:\Misora-Editor`)
1. Apply Commit 1 allowlist edits (`10` files) preserving native EOLs (`bare_CR == 0`, `AGENTS.md <= 6,144` bytes, `PROJECT_STATE.md <= 15,360` bytes).
2. Run BOM-safe `utf-8-sig` `compile(..., 'exec')` with `-W error::SyntaxWarning` across all 6 touched/created Python files.
3. Run targeted 12-suite regression gate via `py -3.12 -B -m unittest`:
   - New suite: `tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy`
   - Batch 1: `tests.test_p3_s03_binary_v2`, `tests.test_s6_threading_decoupling`, `tests.test_p3_s11_mtl_threading`, `tests.test_s8a_dialog_grab_safety`, `tests.test_s8b3_encoding_detection`, `tests.test_v15_s01_stability_remediation`
   - Batch 2: `tests.test_s2_dirty_contract`, `tests.test_s3_document_close`, `tests.test_p3_s06_doc_state_save`, `tests.test_s9b_replace_all_bundle_safety`, `tests.test_stab_w0_02_teardown_lifecycle`
4. Run `1x` monolithic `py -3.12 -B -m unittest discover -s tests` redirected to `%TEMP%\w1_10_discover.log` (and standalone `tests.test_v15_s11e_polish_splash_menu_tooltips` if Windows GDI ceiling hits).
5. Resolve all `<PENDING_*>` placeholders in `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, and `CHANGELOG.md` with exact observed counts, then commit Commit 1 (`1.4.15.13`).
6. Step 2 (NO version bump): Run `py -3.12 -B tools/generate_symbol_index.py` and `py -3.12 -B tools/generate_symbol_index.py --check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## 6. Hash-Verified File-Scoped Rollback

Pinned strictly to baseline SHA `77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182` (NO `HEAD`, NO `git reset --hard`, NO `git clean`):

```powershell
$ErrorActionPreference = 'Stop'
cd D:\Misora-Editor
$BASE_SHA = "77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182"
$CREATED_BY_STAB_W1_10 = "tests\test_stab_w1_10_batch_rawbytes_mock_deepcopy.py"
$EXPECTED_NEW_TEST_SHA256 = "<RECORD_SHA256_AFTER_CREATION>"

$MODIFIED_FILES = @(
    "__init__.py",
    "core/bundle_io.py",
    "core/text_encoding.py",
    "misora.py",
    "tests/test_s2_dirty_contract.py",
    "AGENTS.md",
    "PROJECT_STATE.md",
    "docs/project/OPEN_ISSUES.md",
    "CHANGELOG.md",
    "docs/architecture/MISORA_SYMBOL_INDEX.md"
)

if (Test-Path $CREATED_BY_STAB_W1_10 -PathType Leaf) {
    $actualSha = (Get-FileHash -Algorithm SHA256 -Path $CREATED_BY_STAB_W1_10).Hash.ToLowerInvariant()
    if ($actualSha -ne $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        throw "Refusing to remove $CREATED_BY_STAB_W1_10: SHA-256 mismatch ($actualSha != $EXPECTED_NEW_TEST_SHA256)"
    }
    Remove-Item -LiteralPath $CREATED_BY_STAB_W1_10 -Force
}

git checkout $BASE_SHA -- @MODIFIED_FILES
git status --short --untracked-files=all
```

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
