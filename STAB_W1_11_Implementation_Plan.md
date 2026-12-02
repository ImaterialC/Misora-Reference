# STAB-W1-11 Implementation Plan — Load-Time External Bundle Fingerprint & Authoritative Save Verification (`MAP-020`, `DEC-18` Option B1, `DEC-21`) + `test_s2_dirty_contract::test_07` Fixture Reconciliation (`E.3`)

**Target Version:** `1.4.15.14` (project-specific 4-part internal stabilization sequence — NOT SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)  
**Canonical Scope:** `MAP-020` (`DEC-18` Option B1, `DEC-21` precedence) + `OPEN_ISSUES.md` item `E.3` (`tests/test_s2_dirty_contract.py::test_07`) — Final Slice of Wave 1  
**Authoritative Grounding:** `D:\Reference\Misora-Reference\Misora_Stabilization_Blueprints_v2_2\04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md` (`STAB-W1-11`), `AGENTS.md` (§1–§8), `PROJECT_STATE.md`, `docs/project/DECISIONS.md` (`DEC-16`, `DEC-18`, `DEC-20`, `DEC-21`), `docs/project/OPEN_ISSUES.md`, and live source at `HEAD` `70c6f7dd59464d7d2b7cf9f4b3545342d222fa6c`.

---

## 1. Mandatory Read-Only Preflight & Baseline

All checks below were executed read-only on `D:\Misora-Editor` (`py -3.12 -B`, zero `.pyc` creation, zero working-tree mutations):

- **Branch:** `main`
- **HEAD:** `70c6f7dd59464d7d2b7cf9f4b3545342d222fa6c`
- **Working Tree (`git -C D:\Misora-Editor status --short --untracked-files=all`):** Empty (`''`, 0 entries)
- **`CREATE ONLY` Target Check (`Test-Path D:\Misora-Editor\tests\test_stab_w1_11_bundle_external_fingerprint.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **Symbol Index Check (`py -3.12 -B tools/generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` (rc `0`)
- **Discovered Test Count (`countTestCases()`):** `608`
- **Baseline `test_s2_dirty_contract::test_07` Reproduction at `HEAD` `70c6f7dd`:** `Ran 1 test in 9.388s — FAILED (failures=1)` (`AssertionError: 0 not greater than 0 : _modified_boxes must be RETAINED (not cleared) when XUAT sync fails`; log emitted `skipped 2 ineligible box(es) without JP key`).

### Baseline File Metrics & SHA-256

| File | Bytes | Native EOL | Bare CR | SHA-256 |
|---|---:|---|---:|---|
| `__init__.py` | 56 | `CRLF` | 0 | `918f036f1ca151c8ae476a4a17d73bcc5917edb07151152f29910df3762ee474` |
| `core/bundle_io.py` | 14,115 | `CRLF` | 0 | `d9d1c25d0c1d4cde93e6a88571e904e268e70a01cb493f9e4f429487aa648658` |
| `core/__init__.py` | 5,109 | `CRLF` | 0 | `0eb123b3460c22799295ab42e24760c43d114671f0a260fb0f59b9df8f4f24d2` |
| `misora.py` | 1,209,347 | `CRLF` | 0 | `0024fa1c3c60c35ad892498246abd41e8c2a4dcad313667e0eb388a55532c057` |
| `tests/test_s2_dirty_contract.py` | 34,820 | `LF_only` | 0 | `722f0a9b6cfdc12aebcdc40b68e0ce336a313a0b4f4f89ced8745c5a7ba06bd6` |
| `AGENTS.md` | 5,212 | `LF_only` | 0 | `b4d6083ff0e0cca3fd02495e62529d65978b2b978399fbc01f8e4136cc990482` |
| `PROJECT_STATE.md` | 6,707 | `CRLF` | 0 | `76a3cd09697798acea15020762a6a6141934ab4d04d71066997b72b8f30ba013` |
| `docs/project/OPEN_ISSUES.md` | 52,411 | `CRLF` | 0 | `7783d03a0160b4ca1b8afff9c4b513ad817120d32a3a657537cae27dc424090c` |
| `CHANGELOG.md` | 175,948 | `LF_only` | 0 | `b77b59c078e6914a6fb530d748f64e4c1bc0ae79e48a94720b0aee97d792a235` |
| `docs/architecture/MISORA_SYMBOL_INDEX.md` *(Step 2 N-4 only)* | 112,848 | `LF_only` | 0 | `4da8bd4b1152902738898b164f78339bbee0b3448e65628f80fc89395ff93d3c` |

### Preflight Greps & Structural Parity Checks

1. **`tests/` grep for `assert_called_with` / `assert_called_once_with` on `save_bundle_story` or `load_bundle_story`:**
   - Across `test_s1_open_file_safety`, `test_s2_dirty_contract`, `test_p3_s03_binary_v2`, `test_p3_s09_replace_all_backups`, `test_s8b2_memory_guards`, `test_s9b_replace_all_bundle_safety`, `test_v15_s01_stability_remediation`, `test_stab_w1_01`, `test_stab_w1_02`, `test_stab_w1_08`, and `test_stab_w1_09`: **ZERO** `assert_called_with` or `assert_called_once_with` assertions exist on `save_bundle_story` or `load_bundle_story` (`test_stab_w1_01:628` uses arg-agnostic `mock_save.assert_called_once()`; `test_v15_s01:420` asserts `mock_load.call_count == 1`; `test_stab_w1_09:145` stubs `_handle_stale_disk_diverged_before_save` as `lambda *_a, **_kw: (True, False)`).
2. **`StoryDocument.__slots__` check (`core/story_ast.py`):**
   - `__slots__` in `core/story_ast.py`: `False` (`StoryDocument` has no `__slots__`). Stamping `doc._source_fingerprint = fp` in `load_bundle_story_with_fingerprint()` is safe and does not affect `to_binary()` or `to_v2_text()`.
3. **`core/workspace.py` & `misora.py` workspace session check:**
   - `core/workspace.py` serializes strictly `WorkspaceSession` (`schema_version`, `files` with `rel_path`/`abs_path`/`locked_keys`, `active_file`, `active_box_idx`, `is_box0_active`, `view_mode`, `search_scope`) — it does **NOT** serialize `open_documents[k]["source_fingerprint"]` (avoiding `NamedTuple -> JSON list` corruption).
   - `MisoraApp._restore_workspace_session` (`misora.py:18110, 18160`) opens `.unity3d` files via `self.open_file(resolved, refresh_ui=False)`, which captures `entry["source_fingerprint"]` cleanly.
4. **Live `misora.py` Line Anchors (`docs/architecture/MISORA_SYMBOL_INDEX.md` at `HEAD` `70c6f7dd`):**
   - Imports (`from misora.core` / `from core`): `L64-70`, `L103-109`
   - `MisoraApp.__init__` (`_ui_ready`): `L2228`
   - `MisoraApp._on_app_exit`: `L2597-2655`
   - `MisoraApp.open_file`: `L9690-9958`
   - `MisoraApp._reload_diverged_entry_from_disk`: `L14677-14793`
   - `MisoraApp._handle_stale_disk_diverged_before_save`: `L14795-14833`
   - `MisoraApp.on_save`: `L14835-15018`
   - `MisoraApp._save_document_entry`: `L15076-15176`
   - `MisoraApp.on_replace_all`: `L16224-16845` (bundle load/save/reload at `L16603, L16660, L16710, L16766`)
   - `MisoraApp._sync_open_bundle_after_disk_restore`: `L17040-17120`
   - `MisoraApp.close_file`: `L17813-17893`

---

## 2. Scope, Version Lock & Allowlist

### Commit 1 Allowlist (EXACTLY 10 Files)

1. `__init__.py` (`__version__ = "1.4.15.14"`, pure `CRLF`)
2. `core/bundle_io.py` (`MAP-020` `DEC-18`: `FileFingerprint`, `ExternalBundleModifiedError`, `compute_file_fingerprint`, `load_bundle_story_with_fingerprint`, thin 4-tuple wrapper `load_bundle_story` stamping `doc._source_fingerprint`, `save_bundle_story(..., expected_source_sha256: Optional[str] = None)`, pure `CRLF`)
3. `core/__init__.py` (re-export `FileFingerprint`, `ExternalBundleModifiedError`, `compute_file_fingerprint`, `load_bundle_story_with_fingerprint`, pure `CRLF`)
4. `misora.py` (`MAP-020` `DEC-18` Layer 1 preflight BEFORE `inject_box()`/`.bak`/repack, Layer 2 `ExternalBundleModifiedError` catch without duplicate `.bak` or spurious `showerror`, `DEC-21` 2-tuple precedence, single-source-of-truth `entry["source_fingerprint"]` refreshed across all 6 bundle write/reload paths, `_on_app_exit` re-entrancy & multi-doc conflict safety — pure `CRLF`, `bare_CR == 0`)
5. `tests/test_s2_dirty_contract.py` (`E.3`: reconcile `test_07_on_save_xuat_failure_keeps_true_retains_modified_boxes` synthetic `_original_jp_by_uid` + `sync_manager.register_jp_key()` + `mock_batch_sync.assert_called_once()`, pure `LF_only`)
6. `tests/test_stab_w1_11_bundle_external_fingerprint.py` (`CREATE ONLY`, pure `CRLF`, **0 Tk roots / 0 GDI handles**, 8 focused isolated test methods)
7. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
8. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; explicit `base HEAD 70c6f7dd59464d7d2b7cf9f4b3545342d222fa6c; post-STAB-W1-11`; Wave 1 COMPLETE; next planned work -> `Wave 2 / STAB-W2-01` pending Project Lead charter)
9. `docs/project/OPEN_ISSUES.md` (close `MAP-020` and close `E.3` `test_s2_dirty_contract::test_07` with symbol-based targets, pre-Commit-1 `1 FAIL` baseline, and `<PENDING_*>` post-Commit-1 pass counts, pure `CRLF`)
10. `CHANGELOG.md` (`[1.4.15.14]` — `STAB-W1-11 — Internal Stabilization Patch, NOT a Public Release`, pure `LF_only`)

### Step 2 (Post-Commit N-4, NO Version Bump)
- Run `py -3.12 -B tools/generate_symbol_index.py` and `py -3.12 -B tools/generate_symbol_index.py --check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

### Strictly Out of Scope
- `Wave 2` (`MAP-040..046`, `T-03`, `T-08`), `Wave 3` (`MAP-050..056`, `DEC-20`), `.txt` external-modification prompts (scope is `.unity3d` bundle `MAP-020` / `DEC-18` only), ANY mock-detection shims or `_mock_name` checks in production code (`MAP-027`), editing `core/story_ast.py` or `core/workspace.py`, `assets/**`, `tools/**`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Design (`DEC-18` Option B1 & `DEC-21` Precedence)

**Logger & Anti-Mock-Detection Discipline:** All production diagnostics use `self.logger.info/warning/error` — ZERO `print()`, ZERO bare `except Exception: pass`, and **ZERO mock-detection shims** (no `_mock_name`, no `load_bundle_story is _core_load_bundle_story`).

### Part A — `core/bundle_io.py` & `core/__init__.py` (`MAP-020`, `DEC-18` Option B1)
1. **`FileFingerprint(NamedTuple)`:** `size: int`, `mtime_ns: int`, `sha256: str`.
2. **`ExternalBundleModifiedError(BundleIOError)`:** Stores `path: Optional[Path]`, `expected_sha256: Optional[str]`, and `actual_sha256: Optional[str]`.
3. **`compute_file_fingerprint(path: Union[str, Path]) -> FileFingerprint`:**
   - Opens `p = Path(path)` once (`open(p, "rb")`), captures `st_before = os.fstat(fh.fileno())`, streams in 64 KiB (`65536`) chunks into `hashlib.sha256()` while tracking `total_size`, and captures `st_after = os.fstat(fh.fileno())`.
   - Retries once if `(st_before.st_size, st_before.st_mtime_ns) != (st_after.st_size, st_after.st_mtime_ns)` or `total_size != st_after.st_size`; raises `BundleIOError` if still unstable across both attempts. Naturally preserves `FileNotFoundError` / `OSError` when the file is missing or unreadable.
4. **Zero-TOCTOU `load_bundle_story_with_fingerprint(path)` + Thin `load_bundle_story(path)`:**
   - Preserves `if not path.is_file(): raise FileNotFoundError(...)` before opening.
   - Reads `raw_bundle_bytes` from a single FD with before/after `os.fstat` stability check (1 retry, `BundleIOError` if unstable), capturing `fp = FileFingerprint(size=len(buf), mtime_ns=st_after.st_mtime_ns, sha256=hashlib.sha256(buf).hexdigest())`.
   - Passes `raw_bundle_bytes` to `get_unitypy().load(raw_bundle_bytes)`, preserving `BUG-04` disposal (`dispose_unity_env(env)` on every post-load failure; never calls `dispose_unity_env(None)` when `UnityPy.load` fails).
   - Stamps `doc._source_fingerprint = fp` and returns `(doc, env, target_obj, target_name, fp)`.
   - `load_bundle_story(path)` delegates to `load_bundle_story_with_fingerprint(path)` and returns `(doc, env, target_obj, target_name)` with `doc._source_fingerprint` already stamped.
5. **Authoritative Layer 2 `save_bundle_story(..., expected_source_sha256: Optional[str] = None) -> int`:**
   - Inside `try:` (under `_save_lock` / `_is_saving = True`), **BEFORE** `out_path.parent.mkdir(...)` and **BEFORE** `text_asset_obj.read()` / `d.save()` / backup / repack:
     * When `expected_source_sha256 is not None`: if `not out_path.is_file()`, raise `ExternalBundleModifiedError(..., actual_sha256=None)`; otherwise call `live_fp = compute_file_fingerprint(out_path)`, raise `ExternalBundleModifiedError` if `live_fp.sha256 != expected_source_sha256.lower()`, and reuse `source_fingerprint = (live_fp.mtime_ns, live_fp.size)` directly for Gate 7's intra-save `(mtime_ns, size)` check right before `os.replace()`.
   - Preserves all 7 atomic-write gates (`AGENTS.md §4`). Residual limitation (documented transparently): a tiny concurrent-write window remains if an external writer replaces a bundle with identical `(mtime_ns, size)` during the intra-save window after SHA-256 verification or when `expected_source_sha256=None` is passed intentionally (e.g., confirmed Overwrite).
6. **`core/__init__.py`:** Re-exports `FileFingerprint`, `ExternalBundleModifiedError`, `compute_file_fingerprint`, and `load_bundle_story_with_fingerprint`.

### Part B — `misora.py` (`MAP-020`, `DEC-18`, `DEC-21`, Multi-Doc Exit)
1. **Zero Mock-Detection Helpers & Single Source of Truth (`entry["source_fingerprint"]`):**
   - `_extract_or_compute_bundle_fingerprint(doc, file_path)` reads `getattr(doc, "_source_fingerprint", None)` if `isinstance(..., FileFingerprint)`; otherwise safely computes `compute_file_fingerprint(file_path)` when `file_path.is_file()` wrapped in `try/except Exception` (returning `None` on non-existent synthetic paths).
   - `_refresh_entry_source_fingerprint(entry, file_path)` updates `entry["source_fingerprint"]` wrapped in `try/except Exception` (logging warning + setting `None` on failure) so post-save refresh never fails a completed primary save.
   - Stored **ONLY** in `self.open_documents[matched_k]["source_fingerprint"]` (no shadow `self._current_source_fingerprint` attribute).
2. **`DEC-21` Precedence (Exact 2-Tuple Signature Preserved):**
   - `_handle_stale_disk_diverged_before_save()` remains `(proceed_with_save, restore_stale_on_fail)`.
   - `on_save()` and `_save_document_entry()` derive strictly per-attempt local `bypass_dec18 = bool(restore_stale_on_fail)` (never sticky on `entry`). When `bypass_dec18` is True, Layer 1 `DEC-18` is skipped and `expected_source_sha256=None` is passed for that Save attempt only.
3. **Layer 1 Preflight + Layer 2 Catch:**
   - `_prompt_external_bundle_conflict(file_path, entry, is_active, is_missing=False) -> bool` uses `messagebox.askyesnocancel(..., default=messagebox.CANCEL, icon=messagebox.WARNING, parent=self)`:
     * Modified on disk: `Yes = Reload from Disk (discards unsaved edits)` / `No = Overwrite Anyway (overwrites external changes on disk)` / `Cancel = Cancel Save`.
     * Missing on disk (`is_missing=True`): `Yes` preserves in-memory edits + sets `dirty=True` + `stale_disk_diverged=True` and shows `"Reload Failed"`, returning `False` (never loses edits); `No` returns `True` (recreates with `expected_source_sha256=None`); `Cancel` returns `False`.
     * Active *Reload* calls `self.open_file(file_path, reload_from_disk=True)` and clears `stale_disk_diverged` on success; inactive *Reload* calls `self._reload_diverged_entry_from_disk(file_path, entry)` without switching active tab or calling `_update_views()`.
   - `_check_external_bundle_conflict_before_save()` skips hashing when `(st.st_size, st.st_mtime_ns) == (stored.size, stored.mtime_ns)`, silently updates `entry["source_fingerprint"]` when `mtime_ns` changed but `sha256` matches, and prompts on SHA-256 mismatch or missing file.
   - Runs in `on_save()` and `_save_document_entry()` BEFORE `inject_box()` / `_on_box0_metadata_edited()` / `.bak` creation.
   - Layer 2 `save_bundle_story(..., expected_source_sha256=...)` is wrapped in `except ExternalBundleModifiedError:` before outer `except Exception:`: on Cancel/Reload returns `False` without `showerror("Save Failed", ...)`; on Overwrite executes ONE guarded retry with `expected_source_sha256=None` (zero duplicate `.bak`).
4. **All 6 Bundle Write/Reload Refresh Paths:**
   1. `open_file()` (initial load)
   2. `on_save()` (post-write `_refresh_entry_source_fingerprint`)
   3. `_save_document_entry()` (post-write `_refresh_entry_source_fingerprint`)
   4. F5 / explicit reload (`open_file(..., reload_from_disk=True)` and `_reload_diverged_entry_from_disk()` after `sync_manager.register_jp_keys()` succeeds)
   5. `on_replace_all()` (passes replacement-phase `rep_fp.sha256` to `save_bundle_story()` and updates `entry["source_fingerprint"]` on post-write reload)
   6. `_sync_open_bundle_after_disk_restore()` (`BulkFileDelta` Undo/Redo rollback, single `load_bundle_story` call)
5. **Multi-Document `_on_app_exit()` Re-Entrancy & Conflict Safety:**
   - Initializes `self._exit_in_progress = False` in `__init__`; guards `_on_app_exit()` with `if getattr(self, "_exit_in_progress", False): return`, setting `_exit_in_progress = True` and resetting it in `finally:` unless `self.destroy()` is reached (`completed_destroy = True`). Conflict Cancel or Reload in `_save_document_entry()` returns `False` and aborts exit cleanly with remaining docs intact.

### Part C — Reconcile `tests/test_s2_dirty_contract.py::test_07` (`OPEN_ISSUES.md` Item `E.3`)
- Right after `self.app.current_doc = doc`, populate `self.app._original_jp_by_uid = {misora._get_box_uid(b): b.clean_text for b in doc.boxes if misora._get_box_uid(b) is not None}`, register keys via `self.app.sync_manager.register_jp_key(b_uid, jp_txt)` (strictly test-fixture-only synthetic English key registration), and assert `mock_batch_sync.assert_called_once()`.

---

## 4. Complete Explicit Unified Diffs (Commit 1 — All 10 Files)

### Projected Post-Patch File Sizes, `--numstat` & Native EOL Profiles

| File | Projected Bytes | `--numstat` (`+` / `-`) | Native EOL | Bare CR | Size Cap Check |
|---|---:|---|---|---:|---|
| `__init__.py` | 56 | `1 / 1` | `CRLF` | 0 | N/A |
| `core/bundle_io.py` | 18,582 | `121 / 12` | `CRLF` | 0 | N/A |
| `core/__init__.py` | 5,364 | `8 / 2` | `CRLF` | 0 | N/A |
| `misora.py` | 1,221,037 | `313 / 59` | `CRLF` | 0 | N/A |
| `tests/test_s2_dirty_contract.py` | 35,198 | `10 / 1` | `LF_only` | 0 | N/A |
| `tests/test_stab_w1_11_bundle_external_fingerprint.py` | 41,377 | `850 / 0` | `CRLF` | 0 | `0` Tk roots / `0` GDI |
| `AGENTS.md` | 5,212 | `1 / 1` | `LF_only` | 0 | `<= 6,144` PASS |
| `PROJECT_STATE.md` | 6,146 | `9 / 9` | `CRLF` | 0 | `<= 15,360` PASS |
| `docs/project/OPEN_ISSUES.md` | 53,788 | `3 / 3` | `CRLF` | 0 | N/A |
| `CHANGELOG.md` | 178,564 | `13 / 0` | `LF_only` | 0 | N/A |

### Placeholder Resolution Checklist (To Be Resolved Post-Patch on `D:\Misora-Editor` Before Commit 1)

- `<PENDING_TARGETED_GATE_SUMMARY>` (`PROJECT_STATE.md`): Exact observed pass/skip/timing tally of the 14-suite targeted gate on `D:\Misora-Editor`.
- `<PENDING_TARGETED_GATE_COUNT>` (`PROJECT_STATE.md` table): Exact concise targeted gate tally.
- `<PENDING_MONO_DISCOVER_SUMMARY>` (`PROJECT_STATE.md`): Exact observed `unittest discover -s tests -v` pass/skip/fail/error tally (plus standalone `test_v15_s11e` if Windows GDI ceiling hits).
- `<PENDING_MONO_DISCOVER_COUNT>` (`PROJECT_STATE.md` table): Exact concise monolithic `discover -v` tally.
- `<PENDING_S2_PASS_COUNT>` (`docs/project/OPEN_ISSUES.md` `E.3`): Exact observed `tests.test_s2_dirty_contract` pass/skip tally after Commit 1 edits.
- `<PENDING_W1_11_PASS_COUNT>` (`docs/project/OPEN_ISSUES.md` `MAP-020`): Exact observed `tests.test_stab_w1_11_bundle_external_fingerprint` pass tally (`8/8 PASS` expected).
- `<PENDING_VERIFICATION_SUMMARY>` (`CHANGELOG.md` `[1.4.15.14]`): Exact `countTestCases() == 616`, 14-suite targeted gate, and monolithic `discover -v` results on `D:\Misora-Editor`.
- `<RECORD_SHA256_AFTER_CREATION>` (Rollback script): Exact SHA-256 of `tests\test_stab_w1_11_bundle_external_fingerprint.py` once created in `D:\Misora-Editor`.

### Unified Diff Patch (`git -C D:\Misora-Editor apply --check` Pre-Validated Exit `0`)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index 4500696..dc672c2 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.13` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.13`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.14` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.14`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index bf8dc56..4807f17 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,19 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.14] — 2026-12-02 (STAB-W1-11 — Internal Stabilization Patch, NOT a Public Release)
+- **Load-Time External Bundle Fingerprint & Authoritative Save Verification (`MAP-020`, `DEC-18` Option B1, `DEC-21` — `core/bundle_io.py`, `core/__init__.py`, `misora.py`):**
+  - Added `FileFingerprint(size, mtime_ns, sha256)`, `ExternalBundleModifiedError(BundleIOError)`, single-FD 64 KiB streaming `compute_file_fingerprint()` with `fstat` stability retry, and zero-TOCTOU `load_bundle_story_with_fingerprint()` while preserving thin 4-tuple `load_bundle_story()` stamping `doc._source_fingerprint` and `BUG-04` env disposal.
+  - Added optional `expected_source_sha256: Optional[str] = None` to `save_bundle_story()` checking disk existence + live SHA-256 before `mkdir`/`d.save()`/backup/repack and reusing the verified `(mtime_ns, size)` baseline for Gate 7 intra-save verification.
+  - Stored single-source-of-truth `entry["source_fingerprint"]` across all 6 bundle write/reload paths (`open_file`, `on_save`, `_save_document_entry`, `reload_from_disk`/`_reload_diverged_entry_from_disk`, `on_replace_all`, and `_sync_open_bundle_after_disk_restore`), preserving `DEC-21` `stale_disk_diverged` precedence via local non-sticky `bypass_dec18`.
+  - Added Layer 1 preflight (`_check_external_bundle_conflict_before_save` / `_prompt_external_bundle_conflict`) before `inject_box()`/`.bak`/repack (fast-path skipping unchanged `(size, mtime_ns)`, silent refresh on identical-SHA `mtime_ns`-only changes, missing-bundle recovery keeping edits + `dirty=True` + `stale_disk_diverged=True`), Layer 2 `ExternalBundleModifiedError` catch with single guarded retry and zero duplicate `.bak` or spurious `showerror`, and `_on_app_exit()` `_exit_in_progress` re-entrancy guard.
+- **Test-Fixture Reconciliation & Regression Suite (`tests/test_s2_dirty_contract.py`, `tests/test_stab_w1_11_bundle_external_fingerprint.py`):**
+  - Reconciled `tests/test_s2_dirty_contract.py::test_07` (`E.3`: populated synthetic English `_original_jp_by_uid` + `sync_manager.register_jp_key()` and asserted `mock_batch_sync.assert_called_once()`).
+  - Added `tests/test_stab_w1_11_bundle_external_fingerprint.py` (`8` zero-GDI tests, `0` Tk roots).
+- **Governance (`__init__.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Updated `__init__.__version__` (`1.4.15.14`), `AGENTS.md` §8, `PROJECT_STATE.md` (Wave 1 COMPLETE; next planned work -> `Wave 2 / STAB-W2-01` pending Project Lead charter), and `docs/project/OPEN_ISSUES.md` (closed `MAP-020` and `E.3`).
+- **Verification:** `<PENDING_VERIFICATION_SUMMARY>`
+
 ## [1.4.15.13] — 2026-12-02 (STAB-W1-10 — Internal Stabilization Patch, NOT a Public Release)
 - **`BatchTranslateDialog` Document-Identity Guard, Partial-Apply Safety & Teardown (`MAP-017` — `misora.py`):**
   - Snapshotted `(target_doc, doc_obj_id, target_file_path, target_norm_path)` and per-item `(b_idx, box_uid, spk, clean_text, pre_src_hash)` in `BatchTranslateDialog._start_batch()`, passing `file_path` to `undo_journal.begin_batch()`.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index e737ea6..0f75569 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-02 `STAB-W1-10` (`MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`) on `v1.4.15.13` (base HEAD `77674caf3e8d2d9cdd9e4c8a719dbeae6caf4182`; post-STAB-W1-10)<br>
+**Last reconciled:** 2026-12-02 `STAB-W1-11` (`MAP-020`, `DEC-18`, `E.3`) on `v1.4.15.14` (base HEAD `70c6f7dd59464d7d2b7cf9f4b3545342d222fa6c`; post-STAB-W1-11)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.13` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.14` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-10 on `v1.4.15.13`)
+## 2. Verification baseline (STAB-W1-11 on `v1.4.15.14` — Wave 1 COMPLETE)
 
-`608` discovered test methods (`countTestCases() == 608`, `+5` in `test_stab_w1_10_batch_rawbytes_mock_deepcopy`, `0` Tk roots / `0` GDI handles): targeted 13-suite gate `121 PASS + 7 SKIP + 1 pre-existing FAIL` (`5/5` in `0.078s` + `77/77` `skipped=2` in `74.467s` + `39/40` non-skipped `skipped=5` in `100.621s` with `test_s2_dirty_contract::test_07` failing identically on clean `HEAD` `77674caf`); monolithic `unittest discover -s tests -v` cleared `545 PASS + 35 SKIP + 4 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; hit Windows GDI `Fail to create pixmap with Tk_GetPixmap` `0x80000003` in trailing `test_v15_s11e`; standalone `test_v15_s11e` passed `9/9 OK` in `25.982s`). `MAP-017` (`BatchTranslateDialog`), `MAP-021` (`core/bundle_io._get_raw_bytes`), and `MAP-027` (`core/text_encoding` + `test_s2_dirty_contract::test_04`) resolved; `MAP-035` closed via permanent isolation guard. Pre-existing `STAB-W1-09` test-fixture drift `test_s2_dirty_contract::test_07` is tracked for `STAB-W1-11`.
+`616` discovered test methods (`countTestCases() == 616`, `+8` in `test_stab_w1_11_bundle_external_fingerprint`, `0` Tk roots / `0` GDI handles): targeted 14-suite gate `<PENDING_TARGETED_GATE_SUMMARY>`; monolithic `unittest discover -s tests -v`: `<PENDING_MONO_DISCOVER_SUMMARY>`. `MAP-020` (`DEC-18` Option B1 load-time bundle fingerprint + authoritative `save_bundle_story` SHA-256 verification + `DEC-21` precedence) and `E.3` (`test_s2_dirty_contract::test_07` fixture drift) resolved, completing **Wave 1** (all 35 canonical Wave 1 entries + `STAB-EXTRA-01/02` resolved).
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | `608` |
-| Targeted 13-suite gate | `121 PASS + 7 SKIP + 1 pre-existing FAIL` (`test_s2::test_07`) |
-| Monolithic `discover -v` | `545 PASS + 35 SKIP + 4 FAIL + 2 ERROR` (`TCL_ASYNC_DELETE=0`; trailing `test_v15_s11e` `9/9 OK` standalone) |
+| Total discovered (`countTestCases()`) | `616` |
+| Targeted 14-suite gate | `<PENDING_TARGETED_GATE_COUNT>` |
+| Monolithic `discover -v` | `<PENDING_MONO_DISCOVER_COUNT>` |
 
-**`608` is the total discovered count, not `608` passing tests.** Remaining debt: missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`) and pre-existing `STAB-W1-09` fixture drift `test_s2_dirty_contract::test_07` (`1 FAIL`, tracked for `STAB-W1-11`).
+**`616` is the total discovered count, not `616` passing tests.** Remaining debt: missing proprietary `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`; `test_s2_dirty_contract::test_07` resolved).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-11` (`MAP-020` `DEC-18` load-time bundle fingerprint + `test_s2_dirty_contract::test_07` fixture reconciliation — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Wave 1 COMPLETE (`STAB-W1-01`..`STAB-W1-11` closed). Next planned work: `Wave 2 / STAB-W2-01` (`MAP-040..046`: `T-03`, `T-08a`, `T-08b`, `MAP-044` — NOT AUTHORIZED for code edits until explicit Project Lead charter & `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index 0707652..f1e4924 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.13"
+__version__ = "1.4.15.14"
diff --git a/core/__init__.py b/core/__init__.py
index 773dea7..d38d3cf 100644
--- a/core/__init__.py
+++ b/core/__init__.py
@@ -2,7 +2,11 @@
 misora.core - Self-contained engine for Misora: Unity3D Revision Tool & Story Editor.
 """
 from .story_ast import StoryDocument, Box, BoxSnapshot, Seg, Record, game_to_xuat, xuat_to_game, norm_search
-from .bundle_io import load_bundle_story, save_bundle_story, BundleIOError, dispose_unity_env
+from .bundle_io import (
+    FileFingerprint, ExternalBundleModifiedError, compute_file_fingerprint,
+    load_bundle_story_with_fingerprint, load_bundle_story, save_bundle_story,
+    BundleIOError, dispose_unity_env,
+)
 from .search_engine import ProjectSearchEngine, SearchOptions, SearchResult
 from .xunity_sync import XUnitySyncManager, SyncMatch
 from .logger import MisoraLogger, LogEntry, LOG_CATEGORIES, LOG_LEVELS, ALWAYS_ON_CATEGORY
@@ -45,7 +49,9 @@ from .word_wrap import WrapResult, iter_graphemes, wrap_text
 
 __all__ = [
     "StoryDocument", "Box", "BoxSnapshot", "Seg", "Record", "game_to_xuat", "xuat_to_game", "norm_search",
-    "load_bundle_story", "save_bundle_story", "BundleIOError", "dispose_unity_env",
+    "FileFingerprint", "ExternalBundleModifiedError", "compute_file_fingerprint",
+    "load_bundle_story_with_fingerprint", "load_bundle_story", "save_bundle_story",
+    "BundleIOError", "dispose_unity_env",
     "ProjectSearchEngine", "SearchOptions", "SearchResult",
     "XUnitySyncManager", "SyncMatch",
     "MisoraLogger", "LogEntry", "LOG_CATEGORIES", "LOG_LEVELS", "ALWAYS_ON_CATEGORY",
diff --git a/core/bundle_io.py b/core/bundle_io.py
index 21ac81b..8b15ae8 100644
--- a/core/bundle_io.py
+++ b/core/bundle_io.py
@@ -13,7 +13,7 @@ import threading
 import time
 from datetime import datetime
 from pathlib import Path
-from typing import Any, Dict, List, Optional, Tuple, Union
+from typing import Any, Dict, List, NamedTuple, Optional, Tuple, Union
 
 from .story_ast import StoryDocument
 
@@ -47,6 +47,57 @@ class BundleIOError(Exception):
     pass
 
 
+class FileFingerprint(NamedTuple):
+    """Immutable file identity combining size, mtime_ns, and lowercase SHA-256."""
+
+    size: int
+    mtime_ns: int
+    sha256: str
+
+
+class ExternalBundleModifiedError(BundleIOError):
+    """Raised when a target .unity3d bundle on disk changed externally since load."""
+
+    def __init__(
+        self,
+        message: str,
+        path: Optional[Union[str, Path]] = None,
+        expected_sha256: Optional[str] = None,
+        actual_sha256: Optional[str] = None,
+    ) -> None:
+        super().__init__(message)
+        self.path: Optional[Path] = Path(path) if path is not None else None
+        self.expected_sha256: Optional[str] = expected_sha256
+        self.actual_sha256: Optional[str] = actual_sha256
+
+
+def compute_file_fingerprint(path: Union[str, Path]) -> FileFingerprint:
+    """Compute a single-FD stable (size, mtime_ns, sha256) fingerprint by 64 KiB streaming."""
+    p = Path(path)
+    for _attempt in range(2):
+        with open(p, "rb") as fh:
+            st_before = os.fstat(fh.fileno())
+            h = hashlib.sha256()
+            total_size = 0
+            while True:
+                chunk = fh.read(65536)
+                if not chunk:
+                    break
+                h.update(chunk)
+                total_size += len(chunk)
+            st_after = os.fstat(fh.fileno())
+        if (
+            (st_before.st_size, st_before.st_mtime_ns) == (st_after.st_size, st_after.st_mtime_ns)
+            and total_size == st_after.st_size
+        ):
+            return FileFingerprint(
+                size=total_size,
+                mtime_ns=st_after.st_mtime_ns,
+                sha256=h.hexdigest(),
+            )
+    raise BundleIOError(f"Bundle '{p.name}' was modified while computing its fingerprint.")
+
+
 def dispose_unity_env(env: Any) -> None:
     """Explicitly break circular reference cycles and release UnityPy Environment resources (S8b-2)."""
     if env is None:
@@ -104,22 +155,45 @@ def extract_raw_story_bytes(text_asset_obj: Any) -> bytes:
     return bytes(val)
 
 
-def load_bundle_story(path: Union[str, Path]) -> Tuple[StoryDocument, Any, Any, str]:
+def load_bundle_story_with_fingerprint(
+    path: Union[str, Path],
+) -> Tuple[StoryDocument, Any, Any, str, FileFingerprint]:
     """
-    Load a .unity3d bundle file directly into memory.
-    Locks onto the story TextAsset with its path_id.
+    Load a .unity3d bundle file directly into memory from a single FD with zero-TOCTOU
+    FileFingerprint capture.
     Returns:
-        (StoryDocument, UnityPy.Environment, TextAsset_Object, asset_name)
+        (StoryDocument, UnityPy.Environment, TextAsset_Object, asset_name, FileFingerprint)
     """
     path = Path(path)
     if not path.is_file():
         raise FileNotFoundError(f"File not found: {path}")
 
     try:
-        raw_bundle_bytes = path.read_bytes()
+        raw_bundle_bytes: Optional[bytes] = None
+        fp: Optional[FileFingerprint] = None
+        for _attempt in range(2):
+            with open(path, "rb") as fh:
+                st_before = os.fstat(fh.fileno())
+                buf = fh.read()
+                st_after = os.fstat(fh.fileno())
+            if (
+                (st_before.st_size, st_before.st_mtime_ns) == (st_after.st_size, st_after.st_mtime_ns)
+                and len(buf) == st_after.st_size
+            ):
+                raw_bundle_bytes = buf
+                fp = FileFingerprint(
+                    size=len(buf),
+                    mtime_ns=st_after.st_mtime_ns,
+                    sha256=hashlib.sha256(buf).hexdigest(),
+                )
+                break
+        if raw_bundle_bytes is None or fp is None:
+            raise BundleIOError(f"Bundle '{path.name}' was modified concurrently while loading.")
         env = get_unitypy().load(raw_bundle_bytes)
+    except BundleIOError:
+        raise
     except Exception as e:
-        raise BundleIOError(f"Failed to open Unity3D bundle '{path.name}': {e}")
+        raise BundleIOError(f"Failed to open Unity3D bundle '{path.name}': {e}") from e
 
     try:
         target_obj = None
@@ -144,12 +218,24 @@ def load_bundle_story(path: Union[str, Path]) -> Tuple[StoryDocument, Any, Any,
             doc = StoryDocument.from_binary(raw_bytes)
         except ValueError as ex:
             raise BundleIOError(f"Corrupted or invalid binary story data: {ex}") from ex
-        return doc, env, target_obj, target_name
+        doc._source_fingerprint = fp
+        return doc, env, target_obj, target_name, fp
     except Exception:
         dispose_unity_env(env)
         raise
 
 
+def load_bundle_story(path: Union[str, Path]) -> Tuple[StoryDocument, Any, Any, str]:
+    """
+    Load a .unity3d bundle file directly into memory.
+    Locks onto the story TextAsset with its path_id.
+    Returns:
+        (StoryDocument, UnityPy.Environment, TextAsset_Object, asset_name)
+    """
+    doc, env, target_obj, target_name, _fp = load_bundle_story_with_fingerprint(path)
+    return doc, env, target_obj, target_name
+
+
 def _obj_key(o: Any) -> Any:
     """Derive stable object identity key for bundle object verification."""
     af = getattr(o, "assets_file", None)
@@ -202,12 +288,14 @@ def save_bundle_story(
     doc: StoryDocument,
     out_path: Union[str, Path],
     backup_dir: Optional[Path] = None,
+    expected_source_sha256: Optional[str] = None,
 ) -> int:
     """
     Repack the modified StoryDocument back into the Unity3D bundle file in-place.
     Follows verified atomic save pipeline:
-    same-dir .tmp -> reopen tmp -> verify exact target TextAsset by path_id/name ->
-    verify object count and non-target bytes -> fingerprint check -> bounded retry os.replace.
+    optional expected_source_sha256 preflight -> same-dir .tmp -> reopen tmp ->
+    verify exact target TextAsset by path_id/name -> verify object count and non-target bytes ->
+    intra-save (mtime_ns, size) fingerprint check -> bounded retry os.replace.
     Never overwrites original before verification succeeds.
     """
     global _is_saving
@@ -221,11 +309,32 @@ def save_bundle_story(
 
     try:
         out_path = Path(out_path)
+        source_fingerprint: Optional[Tuple[int, int]] = None
+        if expected_source_sha256 is not None:
+            expected_norm = expected_source_sha256.lower()
+            if not out_path.is_file():
+                raise ExternalBundleModifiedError(
+                    f"Source bundle '{out_path.name}' no longer exists on disk.",
+                    path=out_path,
+                    expected_sha256=expected_norm,
+                    actual_sha256=None,
+                )
+            live_fp = compute_file_fingerprint(out_path)
+            if live_fp.sha256 != expected_norm:
+                raise ExternalBundleModifiedError(
+                    f"Source bundle '{out_path.name}' was modified externally on disk before save.",
+                    path=out_path,
+                    expected_sha256=expected_norm,
+                    actual_sha256=live_fp.sha256,
+                )
+            source_fingerprint = (live_fp.mtime_ns, live_fp.size)
+
         out_path.parent.mkdir(parents=True, exist_ok=True)
         tmp_path = out_path.with_name(f"{out_path.name}.{os.getpid()}_{id(doc)}.tmp")
 
-        source_stat = out_path.stat() if out_path.is_file() else None
-        source_fingerprint = (source_stat.st_mtime_ns, source_stat.st_size) if source_stat else None
+        if source_fingerprint is None:
+            source_stat = out_path.stat() if out_path.is_file() else None
+            source_fingerprint = (source_stat.st_mtime_ns, source_stat.st_size) if source_stat else None
         target_path_id = getattr(text_asset_obj, "path_id", None)
         target_name = getattr(text_asset_obj.read(), "m_Name", "")
         source_obj_count = len(list(env.objects))
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 6028f29..4f90df0 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -86,9 +86,9 @@ Manual results must record exact version, OS/DPI, steps, expected vs actual, fix
 
 Stale `50x3` docstring at line 253 updated to `54d x 3` in `STAB-W0-01`. Underlying font-metric fragility remains a watch item for cross-environment runs.
 
-### E.3 `ACTIVE` (Test Hygiene — `STAB-W1-11`): `tests/test_s2_dirty_contract.py::test_07_on_save_xuat_failure_keeps_true_retains_modified_boxes`
+### E.3 `RESOLVED` (Test Hygiene — `STAB-W1-11` `2026-12-02`): `tests/test_s2_dirty_contract.py::test_07_on_save_xuat_failure_keeps_true_retains_modified_boxes`
 
-`test_07` opens a plain `.txt` file (`_original_jp_by_uid = {}`) and swaps `app.current_doc = doc` without populating `_original_jp_by_uid`. Following `STAB-W1-09` (`MAP-029` / `MAP-060`), `on_save()` intentionally skips boxes without JP keys (`skipped 2 ineligible box(es) without JP key`), so `sync_manager.batch_sync` is not invoked and `_modified_boxes` is cleared (`1 FAIL` reproduced identically at clean `HEAD` `77674caf` and post-`STAB-W1-10`). Out of scope for `STAB-W1-10`; tracked for `STAB-W1-11` test-fixture reconciliation.
+Pre-Commit-1 baseline on clean `HEAD` `70c6f7dd` reproduced `1 FAIL` (`test_07` swapped `app.current_doc = doc` without populating `_original_jp_by_uid` or registering JP keys on `sync_manager`, causing `STAB-W1-09` `MAP-029`/`MAP-060` to skip ineligible boxes without invoking `batch_sync`). Reconciled in `STAB-W1-11` by populating synthetic English `_original_jp_by_uid` + `sync_manager.register_jp_key()` (strictly test-fixture-only) and asserting `mock_batch_sync.assert_called_once()`. Verified in `tests/test_s2_dirty_contract.py` (`<PENDING_S2_PASS_COUNT>`).
 
 ## F. DEF-01..DEF-10 — deferred core limitations / blocked definitions
 
@@ -166,7 +166,7 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-017** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-10` `2026-12-02`) | `misora.py:BatchTranslateDialog._start_batch, BatchTranslateDialog._is_target_doc_active, BatchTranslateDialog._poll_worker_queue, BatchTranslateDialog.destroy` | **RESOLVED:** Snapshots `(target_norm_path, doc_obj_id, box_uid, pre_src_hash)` in `_start_batch()`, validates 4-factor identity via `_is_target_doc_active()` + `_get_box_uid()` re-resolution (pre- and post-`inject_box`) + lock/`_hash_mtl_source()` check + live `speaker`/`clean_text`, rolls back AST if `undo_journal.record()` raises, marks target dirty and syncs `open_documents[open_k]["modified_box_uids"]` per applied box, gates `_update_views()` on `_is_target_doc_active()` (supporting Doc `A->B->A` bounce), skips dirtying when `_applied_count == 0`, and cancels/closes undo batch in `destroy()`. Verified by `test_stab_w1_10_batch_rawbytes_mock_deepcopy` (`5/5` PASS, 0 GDI handles). |
 | **MAP-018** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_save_user_prefs, _on_app_exit` | **RESOLVED:** Returned `bool` from `_save_user_prefs()`, logged explicit exit warning on failure without blocking `destroy()`, and guarded status/toast UI updates with `winfo_exists()` + `tk.TclError` handling. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-019** | P4 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_close_existing_xuat_cleanup_dialog, on_clean_archive_xuat, ImportFromXUATDialog._on_apply_import, XuatCleanupDialog._on_close` | **RESOLVED:** Added shared `_close_existing_xuat_cleanup_dialog()` with `winfo_exists()` + `tk.TclError` guard clearing `_xuat_cleanup_dialog = None` only after verified teardown, and hardened `XuatCleanupDialog._on_close()`. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
-| **MAP-020** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:204-205, 300-303` | Source bundle fingerprint is captured at save start, not file open; external edits while open are overwritten on save (`DEC-18` Option B1). |
+| **MAP-020** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-11` `2026-12-02`) | `core/bundle_io.py:FileFingerprint, ExternalBundleModifiedError, compute_file_fingerprint, load_bundle_story_with_fingerprint, load_bundle_story, save_bundle_story`, `core/__init__.py`, `misora.py:MisoraApp._extract_or_compute_bundle_fingerprint, _refresh_entry_source_fingerprint, _prompt_external_bundle_conflict, _check_external_bundle_conflict_before_save, open_file, on_save, _save_document_entry, _reload_diverged_entry_from_disk, on_replace_all, _sync_open_bundle_after_disk_restore, _on_app_exit` | **RESOLVED (`DEC-18` Option B1 + `DEC-21` precedence):** Added `FileFingerprint(size, mtime_ns, sha256)`, `ExternalBundleModifiedError`, single-FD 64 KiB streaming `compute_file_fingerprint()`, zero-TOCTOU `load_bundle_story_with_fingerprint()` (thin 4-tuple `load_bundle_story()` stamping `doc._source_fingerprint`), and authoritative Layer 2 `save_bundle_story(..., expected_source_sha256=...)` preserving all 7 atomic gates. UI Layer 1 preflight checks `(size, mtime_ns)` before `inject_box()`/`.bak`/repack (silent refresh on mtime-only identical SHA-256), Layer 2 catch prompts without duplicate `.bak` or spurious `showerror`, `DEC-21` evaluates first with local non-sticky `bypass_dec18`, `entry["source_fingerprint"]` refreshes across all 6 bundle write/reload paths, and `_on_app_exit()` guards re-entrancy and aborts cleanly on conflict Cancel/Reload. Verified by `tests/test_stab_w1_11_bundle_external_fingerprint.py` (`<PENDING_W1_11_PASS_COUNT>`, `0` GDI handles). |
 | **MAP-021** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-10` `2026-12-02`) | `core/bundle_io.py:_get_raw_bytes, save_bundle_story` | **RESOLVED (synthetic-verified; residual manual Windows smoke-save QA on a real `.unity3d` bundle since `storydata_1001005.unity3d` is absent):** Removed silent `b""` fallback in `_get_raw_bytes()`; `get_raw_data()` exceptions, non-bytes returns (`None`, `int`, `str`, `MagicMock`), and missing accessors raise `BundleIOError` immediately (accepting `bytes`/`bytearray`/`memoryview` and genuine `b""`). Verified by `test_stab_w1_10_batch_rawbytes_mock_deepcopy` (`5/5` PASS) and `test_p3_s03_binary_v2`. |
 | **MAP-022** | P4 (test-only) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xunity_sync.py:XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches, _default_backup_path` | **RESOLVED:** Preserved protected `find_and_update()` signature (`DEC-20`), switched backups to `_default_backup_path()` (`.txt`-preserving, microsecond + counter collision-safe), excluded `.bak_*` via `_is_excluded_xuat_file`, and logged/recorded unreadable files via `_logger.warning` + `last_scan_errors`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`, 0 GDI handles). |
 | **MAP-023** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Moved `report.rolled_back_files.append(src_path)` inside `try:` after rollback restore succeeds; failed restores append only to `report.errors`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`, 0 GDI handles). |
diff --git a/misora.py b/misora.py
index fa5152d..c527c97 100644
--- a/misora.py
+++ b/misora.py
@@ -63,6 +63,7 @@ try:
     from misora.assets.splash import MisoraSplashScreen
     from misora.core import (
         ALWAYS_ON_CATEGORY, LOG_CATEGORIES, LOG_LEVELS, Box, BoxSnapshot, BundleIOError,
+        ExternalBundleModifiedError, FileFingerprint, compute_file_fingerprint,
         BoxEditDelta, BoxSnapshotReplaceDelta, BoxStructuralDelta, BulkFileDelta, DocumentRecordsDelta, MetadataDelta, LogEntry, MasterUndoJournal, MisoraLogger,
         PlainTextDelta, ProjectSearchEngine, Record, SearchOptions, SearchResult,
         StoryDocument, UndoOperation, XUnitySyncManager, load_bundle_story,
@@ -102,6 +103,7 @@ except ImportError:
     from assets.splash import MisoraSplashScreen
     from core import (
         ALWAYS_ON_CATEGORY, LOG_CATEGORIES, LOG_LEVELS, Box, BoxSnapshot, BundleIOError,
+        ExternalBundleModifiedError, FileFingerprint, compute_file_fingerprint,
         BoxEditDelta, BoxSnapshotReplaceDelta, BoxStructuralDelta, BulkFileDelta, DocumentRecordsDelta, MetadataDelta, LogEntry, MasterUndoJournal, MisoraLogger,
         PlainTextDelta, ProjectSearchEngine, Record, SearchOptions, SearchResult,
         StoryDocument, UndoOperation, XUnitySyncManager, load_bundle_story,
@@ -2226,6 +2228,7 @@ class MisoraApp(tk.Tk):
         self._xuat_cleanup_settings_dialog: Optional[Any] = None
         self._progress_mgr: _ProgressTaskManager = _ProgressTaskManager(self)
         self._ui_ready: bool = False
+        self._exit_in_progress: bool = False
         self.selected_search_folder: Optional[Path] = None
 
         # Steps 3-4: Undo journal & opened-files cache
@@ -2600,59 +2603,68 @@ class MisoraApp(tk.Tk):
         Prompts Save/Discard/Cancel per dirty document.
         Aborts exit if Cancel is chosen or if any save fails.
         """
-        if not self._flush_active_widget():
-            if getattr(self, "logger", None):
-                self.logger.warning("UI / Theme / Config", "Exit aborted: failed to flush active editor widget.")
+        if getattr(self, "_exit_in_progress", False):
             return
-
-        dirty_paths = [
-            p for p, d in list(self.open_documents.items())
-            if (p == self.current_file_path and self.is_dirty) or d.get("dirty")
-        ]
-        if self.current_file_path and self.is_dirty:
-            cur_p = Path(self.current_file_path).resolve()
-            if cur_p not in [p.resolve() for p in dirty_paths]:
-                dirty_paths.append(cur_p)
-
-        for p in dirty_paths:
-            ans = messagebox.askyesnocancel(
-                "Unsaved Changes",
-                f"'{p.name}' has unsaved changes.\nSave before exiting?",
-                parent=self,
-            )
-            if ans is None:
-                return
-            if ans:
-                if not self._save_document_entry(p):
-                    return
-
-        # Sweep pending after jobs first (BUG-32)
+        self._exit_in_progress = True
+        completed_destroy = False
         try:
-            for job_id in self.tk.call("after", "info"):
-                try:
-                    self.after_cancel(job_id)
-                except Exception:
-                    pass
-        except Exception:
-            pass
+            if not self._flush_active_widget():
+                if getattr(self, "logger", None):
+                    self.logger.warning("UI / Theme / Config", "Exit aborted: failed to flush active editor widget.")
+                return
 
-        self.logger.info("UI / Theme / Config", "Saving configuration on exit...")
-        if not self._save_user_prefs(silent=True):
-            if getattr(self, "logger", None):
-                self.logger.warning(
-                    "UI / Theme / Config",
-                    f"Preferences could not be saved on exit ('{CONFIG_PATH}'); continuing exit.",
+            dirty_paths = [
+                p for p, d in list(self.open_documents.items())
+                if (p == self.current_file_path and self.is_dirty) or d.get("dirty")
+            ]
+            if self.current_file_path and self.is_dirty:
+                cur_p = Path(self.current_file_path).resolve()
+                if cur_p not in [p.resolve() for p in dirty_paths]:
+                    dirty_paths.append(cur_p)
+
+            for p in dirty_paths:
+                ans = messagebox.askyesnocancel(
+                    "Unsaved Changes",
+                    f"'{p.name}' has unsaved changes.\nSave before exiting?",
+                    parent=self,
                 )
+                if ans is None:
+                    return
+                if ans:
+                    if not self._save_document_entry(p):
+                        return
+
+            # Sweep pending after jobs first (BUG-32)
             try:
-                if hasattr(self, "winfo_exists") and self.winfo_exists():
-                    if hasattr(self, "set_status"):
-                        self.set_status("Warning: Failed to save preferences on exit.", is_error=True)
-                    elif hasattr(self, "lbl_status") and self.lbl_status is not None and self.lbl_status.winfo_exists():
-                        self.lbl_status.config(text="Warning: Failed to save preferences on exit.")
-            except tk.TclError:
+                for job_id in self.tk.call("after", "info"):
+                    try:
+                        self.after_cancel(job_id)
+                    except Exception:
+                        pass
+            except Exception:
                 pass
-        self._cleanup_drag_and_drop()
-        self.destroy()
+
+            self.logger.info("UI / Theme / Config", "Saving configuration on exit...")
+            if not self._save_user_prefs(silent=True):
+                if getattr(self, "logger", None):
+                    self.logger.warning(
+                        "UI / Theme / Config",
+                        f"Preferences could not be saved on exit ('{CONFIG_PATH}'); continuing exit.",
+                    )
+                try:
+                    if hasattr(self, "winfo_exists") and self.winfo_exists():
+                        if hasattr(self, "set_status"):
+                            self.set_status("Warning: Failed to save preferences on exit.", is_error=True)
+                        elif hasattr(self, "lbl_status") and self.lbl_status is not None and self.lbl_status.winfo_exists():
+                            self.lbl_status.config(text="Warning: Failed to save preferences on exit.")
+                except tk.TclError:
+                    pass
+            self._cleanup_drag_and_drop()
+            completed_destroy = True
+            self.destroy()
+        finally:
+            if not completed_destroy:
+                self._exit_in_progress = False
 
     _TK_VAR_ATTRS = (
         "var_log_to_file", "var_xuat_safety_backup", "var_log_level",
@@ -9687,6 +9699,45 @@ class MisoraApp(tk.Tk):
         except Exception:
             return os.path.normcase(os.path.abspath(str(fp)))
 
+    def _extract_or_compute_bundle_fingerprint(
+        self, doc: Any, file_path: Path
+    ) -> Optional[FileFingerprint]:
+        """Return stamped FileFingerprint from doc or safely compute from disk if available."""
+        stamped = getattr(doc, "_source_fingerprint", None)
+        if isinstance(stamped, FileFingerprint):
+            return stamped
+        try:
+            p = Path(file_path)
+            if p.is_file():
+                return compute_file_fingerprint(p)
+        except Exception as exc:
+            if getattr(self, "logger", None):
+                self.logger.warning(
+                    "File I/O",
+                    f"Could not compute bundle fingerprint for '{file_path}': {exc}",
+                )
+        return None
+
+    def _refresh_entry_source_fingerprint(
+        self, entry: Optional[Dict[str, Any]], file_path: Path
+    ) -> Optional[FileFingerprint]:
+        """Refresh entry['source_fingerprint'] after bundle write/reload without failing save."""
+        fp: Optional[FileFingerprint] = None
+        try:
+            p = Path(file_path)
+            if p.is_file():
+                fp = compute_file_fingerprint(p)
+        except Exception as exc:
+            if getattr(self, "logger", None):
+                self.logger.warning(
+                    "File I/O",
+                    f"Could not refresh bundle fingerprint for '{file_path}': {exc}",
+                )
+            fp = None
+        if isinstance(entry, dict):
+            entry["source_fingerprint"] = fp
+        return fp
+
     def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:
         """Open and display a .unity3d bundle or plain-text script file."""
         file_path = Path(file_path).resolve()
@@ -9721,6 +9772,7 @@ class MisoraApp(tk.Tk):
         elif ext in (".unity3d", ".asset"):
             try:
                 doc, env, obj, asset_name = load_bundle_story(file_path)
+                fp = self._extract_or_compute_bundle_fingerprint(doc, file_path)
                 staged = {
                     "kind": "bundle",
                     "doc": doc,
@@ -9743,6 +9795,7 @@ class MisoraApp(tk.Tk):
                         "dirty": False,
                         "plain_text": "",
                         "boxes_count": len(doc.boxes),
+                        "source_fingerprint": fp,
                     },
                 }
             except Exception as e:
@@ -14686,6 +14739,7 @@ class MisoraApp(tk.Tk):
 
             if entry.get("is_bundle", False):
                 b_doc, new_env, b_obj, _ = load_bundle_story(file_path)
+                new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, file_path)
                 new_jp = {
                     _get_box_uid(b): b.clean_text
                     for b in (getattr(b_doc, "boxes", None) or [])
@@ -14715,6 +14769,7 @@ class MisoraApp(tk.Tk):
                 entry["plain_text"] = ""
                 entry["dirty"] = False
                 entry["stale_disk_diverged"] = False
+                entry["source_fingerprint"] = new_fp
                 entry["boxes_count"] = len(b_doc.boxes)
                 entry["locked_box_uids"] = set()
                 entry["modified_box_uids"] = set()
@@ -14792,6 +14847,133 @@ class MisoraApp(tk.Tk):
             messagebox.showerror("Reload Failed", f"Failed to reload '{file_path.name}' from disk:\n{ex_reload}")
         return False
 
+    def _prompt_external_bundle_conflict(
+        self,
+        file_path: Path,
+        entry: Optional[Dict[str, Any]],
+        is_active: bool,
+        is_missing: bool = False,
+    ) -> bool:
+        """Prompt user on external .unity3d modification/deletion before save (DEC-18).
+
+        Returns True ONLY when user explicitly chooses Overwrite Anyway (No).
+        Returns False on Reload (Yes) or Cancel (None).
+        """
+        if is_missing:
+            title = "Bundle Missing on Disk"
+            prompt_msg = (
+                f"'{file_path.name}' no longer exists on disk (deleted or moved externally).\n\n"
+                "Yes = Reload from Disk (unavailable while missing; keeps edits in memory)\n"
+                "No = Overwrite Anyway (recreates bundle from current in-memory edits)\n"
+                "Cancel = Cancel Save"
+            )
+        else:
+            title = "External Bundle Modified"
+            prompt_msg = (
+                f"'{file_path.name}' was modified externally on disk since it was loaded.\n\n"
+                "Yes = Reload from Disk (discards unsaved edits)\n"
+                "No = Overwrite Anyway (overwrites external changes on disk)\n"
+                "Cancel = Cancel Save"
+            )
+        ans = messagebox.askyesnocancel(
+            title,
+            prompt_msg,
+            default=messagebox.CANCEL,
+            icon=messagebox.WARNING,
+            parent=self,
+        )
+        if ans is None:
+            return False
+        if ans:
+            if is_missing or not Path(file_path).is_file():
+                if isinstance(entry, dict):
+                    entry["dirty"] = True
+                    entry["stale_disk_diverged"] = True
+                if is_active:
+                    self.is_dirty = True
+                err_msg = (
+                    f"Cannot reload '{file_path.name}' because the file is missing on disk. "
+                    "Unsaved edits in memory have been preserved."
+                )
+                if getattr(self, "logger", None):
+                    self.logger.warning("File I/O", err_msg)
+                messagebox.showerror("Reload Failed", err_msg, parent=self)
+                return False
+            if is_active:
+                old_doc = entry.get("doc") if isinstance(entry, dict) else None
+                reloaded = self.open_file(file_path, reload_from_disk=True)
+                if reloaded:
+                    matched_k = self._find_open_doc_key(file_path) if hasattr(self, "_find_open_doc_key") else None
+                    if matched_k and matched_k in self.open_documents:
+                        reloaded_entry = self.open_documents[matched_k]
+                        if reloaded_entry is not entry or reloaded_entry.get("doc") is not old_doc:
+                            reloaded_entry["stale_disk_diverged"] = False
+            elif isinstance(entry, dict):
+                self._reload_diverged_entry_from_disk(file_path, entry)
+            return False
+        return True
+
+    def _check_external_bundle_conflict_before_save(
+        self,
+        file_path: Path,
+        entry: Optional[Dict[str, Any]],
+        is_active: bool,
+    ) -> Tuple[bool, Optional[str]]:
+        """Run Layer 1 DEC-18 external modification preflight for .unity3d bundles.
+
+        Returns (proceed_with_save, expected_source_sha256).
+        """
+        stored = entry.get("source_fingerprint") if isinstance(entry, dict) else None
+        if not isinstance(stored, FileFingerprint):
+            return True, None
+
+        try:
+            st = file_path.stat()
+        except FileNotFoundError:
+            overwrite = self._prompt_external_bundle_conflict(
+                file_path, entry, is_active=is_active, is_missing=True
+            )
+            return (True, None) if overwrite else (False, None)
+        except OSError as exc:
+            if getattr(self, "logger", None):
+                self.logger.error("File I/O", f"Failed inspecting bundle '{file_path}': {exc}")
+            messagebox.showerror(
+                "Save Failed",
+                f"Cannot inspect bundle '{file_path.name}' on disk:\n{exc}",
+                parent=self,
+            )
+            return False, None
+
+        if (st.st_size, st.st_mtime_ns) == (stored.size, stored.mtime_ns):
+            return True, stored.sha256
+
+        try:
+            live = compute_file_fingerprint(file_path)
+        except FileNotFoundError:
+            overwrite = self._prompt_external_bundle_conflict(
+                file_path, entry, is_active=is_active, is_missing=True
+            )
+            return (True, None) if overwrite else (False, None)
+        except (OSError, BundleIOError) as exc:
+            if getattr(self, "logger", None):
+                self.logger.error("File I/O", f"Failed hashing bundle '{file_path}': {exc}")
+            messagebox.showerror(
+                "Save Failed",
+                f"Cannot read bundle '{file_path.name}' on disk:\n{exc}",
+                parent=self,
+            )
+            return False, None
+
+        if live.sha256 == stored.sha256:
+            if isinstance(entry, dict):
+                entry["source_fingerprint"] = live
+            return True, live.sha256
+
+        overwrite = self._prompt_external_bundle_conflict(
+            file_path, entry, is_active=is_active, is_missing=False
+        )
+        return (True, None) if overwrite else (False, None)
+
     def _handle_stale_disk_diverged_before_save(
         self,
         file_path: Path,
@@ -14852,6 +15034,15 @@ class MisoraApp(tk.Tk):
         if not proceed_save:
             return False
 
+        bypass_dec18 = bool(restore_stale_on_fail)
+        expected_bundle_sha256: Optional[str] = None
+        if self.is_bundle_file and not bypass_dec18:
+            proceed_dec18, expected_bundle_sha256 = self._check_external_bundle_conflict_before_save(
+                cur_p, active_entry, is_active=True
+            )
+            if not proceed_dec18:
+                return False
+
         try:
             backup_dir = self._get_backup_dir()
 
@@ -14917,14 +15108,34 @@ class MisoraApp(tk.Tk):
                 if self.current_file_path.is_file() and backup_dir:
                     bak_path = make_collision_resistant_backup_path(self.current_file_path, backup_dir, tag="bak")
                     shutil.copy2(self.current_file_path, bak_path)
-                written_size = save_bundle_story(
-                    self.current_unity_env,
-                    self.current_text_obj,
-                    self.current_doc,
-                    self.current_file_path,
-                    backup_dir=None
-                )
-                if cur_p in self.open_documents:
+                try:
+                    written_size = save_bundle_story(
+                        self.current_unity_env,
+                        self.current_text_obj,
+                        self.current_doc,
+                        self.current_file_path,
+                        backup_dir=None,
+                        expected_source_sha256=expected_bundle_sha256,
+                    )
+                except ExternalBundleModifiedError:
+                    if not self._prompt_external_bundle_conflict(
+                        cur_p, active_entry, is_active=True, is_missing=not cur_p.is_file()
+                    ):
+                        if restore_stale_on_fail and isinstance(active_entry, dict):
+                            active_entry["stale_disk_diverged"] = True
+                        return False
+                    written_size = save_bundle_story(
+                        self.current_unity_env,
+                        self.current_text_obj,
+                        self.current_doc,
+                        self.current_file_path,
+                        backup_dir=None,
+                        expected_source_sha256=None,
+                    )
+                self._refresh_entry_source_fingerprint(active_entry, cur_p)
+                if isinstance(active_entry, dict):
+                    active_entry["dirty"] = False
+                elif cur_p in self.open_documents:
                     self.open_documents[cur_p]["dirty"] = False
                 self.is_dirty = False
                 self._record_saved_checkpoint(self.current_file_path, self.current_doc, "")
@@ -15091,6 +15302,15 @@ class MisoraApp(tk.Tk):
         if not proceed_save:
             return False
 
+        bypass_dec18 = bool(restore_stale_on_fail)
+        expected_bundle_sha256: Optional[str] = None
+        if entry.get("is_bundle", False) and not bypass_dec18:
+            proceed_dec18, expected_bundle_sha256 = self._check_external_bundle_conflict_before_save(
+                cur_p, entry, is_active=False
+            )
+            if not proceed_dec18:
+                return False
+
         backup_dir = self._get_backup_dir()
         modified_uids = set(entry.get("modified_box_uids", set()))
 
@@ -15106,9 +15326,31 @@ class MisoraApp(tk.Tk):
                 if cur_p.is_file() and backup_dir:
                     bak_path = make_collision_resistant_backup_path(cur_p, backup_dir, tag="bak")
                     shutil.copy2(cur_p, bak_path)
-                written_size = save_bundle_story(
-                    env, obj, doc, cur_p, backup_dir=None
-                )
+                try:
+                    written_size = save_bundle_story(
+                        env,
+                        obj,
+                        doc,
+                        cur_p,
+                        backup_dir=None,
+                        expected_source_sha256=expected_bundle_sha256,
+                    )
+                except ExternalBundleModifiedError:
+                    if not self._prompt_external_bundle_conflict(
+                        cur_p, entry, is_active=False, is_missing=not cur_p.is_file()
+                    ):
+                        if restore_stale_on_fail and isinstance(entry, dict):
+                            entry["stale_disk_diverged"] = True
+                        return False
+                    written_size = save_bundle_story(
+                        env,
+                        obj,
+                        doc,
+                        cur_p,
+                        backup_dir=None,
+                        expected_source_sha256=None,
+                    )
+                self._refresh_entry_source_fingerprint(entry, cur_p)
                 entry["dirty"] = False
                 self._record_saved_checkpoint(cur_p, doc, "")
                 self.undo_journal.mark_saved(str(cur_p))
@@ -16601,6 +16843,7 @@ class MisoraApp(tk.Tk):
                         bundle_env = None
                         try:
                             doc, bundle_env, obj, _ = load_bundle_story(fpath)
+                            rep_fp = self._extract_or_compute_bundle_fingerprint(doc, fpath)
                             open_k = self._find_open_doc_key(fpath)
                             locked_uids = set()
                             if open_k and open_k in self.open_documents:
@@ -16657,7 +16900,14 @@ class MisoraApp(tk.Tk):
                                 orig_bak_path = make_collision_resistant_backup_path(fpath, bak_dir, tag="orig")
                                 shutil.copy2(fpath, orig_bak_path)
 
-                                save_bundle_story(bundle_env, obj, doc, fpath, backup_dir=None)
+                                save_bundle_story(
+                                    bundle_env,
+                                    obj,
+                                    doc,
+                                    fpath,
+                                    backup_dir=None,
+                                    expected_source_sha256=(rep_fp.sha256 if rep_fp is not None else None),
+                                )
 
                                 mod_bak_path = make_collision_resistant_backup_path(fpath, bak_dir, tag="mod")
                                 shutil.copy2(fpath, mod_bak_path)
@@ -16708,6 +16958,7 @@ class MisoraApp(tk.Tk):
                     if is_bdl:
                         try:
                             b_doc, b_env, b_obj, _ = load_bundle_story(fp)
+                            new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, fp)
                             snap = pre_replace_snapshots.get(open_k)
                             old_doc = snap["doc"] if snap else entry.get("doc")
                             old_env = entry.get("env")
@@ -16768,6 +17019,7 @@ class MisoraApp(tk.Tk):
                             entry["obj"] = b_obj
                             entry["dirty"] = False
                             entry["stale_disk_diverged"] = False
+                            entry["source_fingerprint"] = new_fp
                             entry["boxes_count"] = len(b_doc.boxes)
                             entry["locked_box_uids"] = set(new_locked_uids)
                             entry["original_jp_by_uid"] = dict(new_jp_by_uid)
@@ -17044,6 +17296,7 @@ class MisoraApp(tk.Tk):
         entry = self.open_documents[open_k]
         try:
             b_doc, b_env, b_obj, _ = load_bundle_story(fp)
+            new_fp = self._extract_or_compute_bundle_fingerprint(b_doc, fp)
             old_doc = entry.get("doc")
             old_env = entry.get("env")
             old_jp_map = entry.get("original_jp_by_uid", {})
@@ -17081,6 +17334,7 @@ class MisoraApp(tk.Tk):
             entry["obj"] = b_obj
             entry["dirty"] = False
             entry["stale_disk_diverged"] = False
+            entry["source_fingerprint"] = new_fp
             entry["boxes_count"] = len(b_doc.boxes)
             entry["locked_box_uids"] = set(new_locked_uids)
             entry["original_jp_by_uid"] = dict(new_jp_by_uid)
diff --git a/tests/test_s2_dirty_contract.py b/tests/test_s2_dirty_contract.py
index ca4dde2..4b162f3 100644
--- a/tests/test_s2_dirty_contract.py
+++ b/tests/test_s2_dirty_contract.py
@@ -353,6 +353,13 @@ class TestS2DirtyContract(unittest.TestCase):
         # Give it a story doc for XUAT path
         doc = self._make_story_doc()
         self.app.current_doc = doc
+        self.app._original_jp_by_uid = {
+            misora._get_box_uid(b): b.clean_text
+            for b in doc.boxes
+            if misora._get_box_uid(b) is not None
+        }
+        for b_uid, jp_txt in self.app._original_jp_by_uid.items():
+            self.app.sync_manager.register_jp_key(b_uid, jp_txt)
         self.app.is_bundle_file = False
         self.app.is_dirty = True
         if path in self.app.open_documents:
@@ -367,9 +374,11 @@ class TestS2DirtyContract(unittest.TestCase):
         self.app.xuat_search_roots = [self.tmp_dir]  # so the XUAT block is active
 
         # Mock sync_manager.batch_sync to raise
-        with patch.object(self.app.sync_manager, "batch_sync", side_effect=RuntimeError("XUAT fail")):
+        with patch.object(self.app.sync_manager, "batch_sync", side_effect=RuntimeError("XUAT fail")) as mock_batch_sync:
             res = self.app.on_save()
 
+        mock_batch_sync.assert_called_once()
+
         # Primary save succeeded → True
         self.assertIs(type(res), bool, "on_save() must return strict bool even on XUAT failure")
         self.assertIs(res, True, "on_save() must return True when only secondary XUAT sync fails")
diff --git a/tests/test_stab_w1_11_bundle_external_fingerprint.py b/tests/test_stab_w1_11_bundle_external_fingerprint.py
new file mode 100644
index 0000000..7ea0b2d
--- /dev/null
+++ b/tests/test_stab_w1_11_bundle_external_fingerprint.py
@@ -0,0 +1,850 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+tests/test_stab_w1_11_bundle_external_fingerprint.py
+====================================================
+Zero-GDI (0 Tk roots / 0 GDI handles) regression suite for STAB-W1-11:
+  - MAP-020 / DEC-18 Option B1: FileFingerprint, ExternalBundleModifiedError,
+    single-FD compute_file_fingerprint, zero-TOCTOU load_bundle_story_with_fingerprint,
+    authoritative save_bundle_story(..., expected_source_sha256=...),
+    Layer 1 UI preflight + Layer 2 catch, DEC-21 precedence, all 6 refresh paths,
+    and multi-document _on_app_exit() / close_file() conflict safety.
+"""
+
+import hashlib
+import os
+import shutil
+import tempfile
+import unittest
+from pathlib import Path
+from types import SimpleNamespace
+from unittest.mock import MagicMock, patch
+
+import misora
+from core import bundle_io
+from core.bundle_io import (
+    BundleIOError,
+    ExternalBundleModifiedError,
+    FileFingerprint,
+    compute_file_fingerprint,
+    load_bundle_story,
+    load_bundle_story_with_fingerprint,
+    save_bundle_story,
+)
+from core.story_ast import Record, StoryDocument
+from core.undo_journal import BulkFileDelta, MasterUndoJournal
+from core.xunity_sync import XUnitySyncManager
+
+
+class _DummyVar:
+    def __init__(self, value=False):
+        self._val = value
+
+    def get(self):
+        return self._val
+
+    def set(self, value):
+        self._val = value
+
+
+class _DummyLabel:
+    def __init__(self, text=""):
+        self._text = text
+
+    def winfo_exists(self):
+        return True
+
+    def cget(self, key):
+        return self._text if key == "text" else ""
+
+    def config(self, **kwargs):
+        if "text" in kwargs:
+            self._text = kwargs["text"]
+
+
+class _DummyText:
+    def __init__(self, text=""):
+        self._text = text
+
+    def winfo_exists(self):
+        return True
+
+    def get(self, *_args):
+        return self._text
+
+    def index(self, _pos):
+        return "1.0"
+
+
+class _DummyLogger:
+    def __init__(self):
+        self.infos = []
+        self.warnings = []
+        self.errors = []
+
+    def info(self, cat, msg):
+        self.infos.append((cat, msg))
+
+    def warning(self, cat, msg):
+        self.warnings.append((cat, msg))
+
+    def error(self, cat, msg):
+        self.errors.append((cat, msg))
+
+    def exception(self, msg, exc=None):
+        self.errors.append(("Exception", f"{msg} {exc}"))
+
+
+def _make_doc(text: str = "Hello line", speaker: str = "Hero") -> StoryDocument:
+    return StoryDocument([Record(cmd_id=6, cmd_name="print", args=[speaker, text])])
+
+
+def _make_fake_unity_bundle_factory(doc_bytes: bytes, *, extra_obj_raw: bytes = b"EXTRA_RAW"):
+    """Build minimal fake UnityPy environment/object mimicking save_bundle_story invariants."""
+    state = {"saved_bytes": doc_bytes}
+
+    class _FakeTextData:
+        def __init__(self):
+            self.m_Name = "storydata_100"
+            self.m_Script = state["saved_bytes"]
+
+        def save(self):
+            val = self.m_Script
+            state["saved_bytes"] = val.encode("utf-8", "surrogateescape") if isinstance(val, str) else bytes(val)
+
+    text_obj = SimpleNamespace(
+        type=SimpleNamespace(name="TextAsset"),
+        path_id=101,
+        read=lambda: _FakeTextData(),
+    )
+    extra_obj = SimpleNamespace(
+        type=SimpleNamespace(name="MonoBehaviour"),
+        path_id=202,
+        get_raw_data=lambda: extra_obj_raw,
+    )
+
+    class _FakeEnvFile:
+        def save(self, packer="original"):
+            return b"PACKED:" + state["saved_bytes"]
+
+    class _FakeEnv:
+        def __init__(self):
+            self.objects = [text_obj, extra_obj]
+            self.file = _FakeEnvFile()
+            self.files = {}
+            self.assets = []
+            self.cabs = {}
+            self.container = {}
+
+    return _FakeEnv(), text_obj, state
+
+
+class TestStabW111BundleExternalFingerprint(unittest.TestCase):
+    """Zero-GDI tests for STAB-W1-11 (MAP-020 / DEC-18 / DEC-21)."""
+
+    def setUp(self) -> None:
+        self.tmp = tempfile.TemporaryDirectory(prefix="misora_w1_11_")
+        self.tmp_dir = Path(self.tmp.name)
+
+    def tearDown(self) -> None:
+        self.tmp.cleanup()
+
+    def _make_app(self) -> misora.MisoraApp:
+        app = misora.MisoraApp.__new__(misora.MisoraApp)
+        app.tk = SimpleNamespace(call=lambda *_a, **_kw: ())
+        app._w = "."
+        app.children = {}
+        app._tclCommands = set()
+        app.logger = _DummyLogger()
+        app.sync_manager = XUnitySyncManager()
+        app.undo_journal = MasterUndoJournal()
+        app.open_documents = {}
+        app.recent_files = []
+        app.current_file_path = None
+        app.current_doc = None
+        app.current_unity_env = None
+        app.current_text_obj = None
+        app.is_bundle_file = False
+        app.is_dirty = False
+        app.current_box_idx = 0
+        app.is_box0_active = False
+        app._plain_text_content = ""
+        app._locked_boxes = set()
+        app._locked_box_uids = set()
+        app._modified_boxes = set()
+        app._modified_box_uids = set()
+        app._selected_boxes = set()
+        app._original_box_texts = {}
+        app._original_jp_by_uid = {}
+        app._original_metadata_by_path = {}
+        app._saved_state_checkpoints = {}
+        app._exit_in_progress = False
+        app.var_sync_xuat = _DummyVar(False)
+        app.var_continuous_view = _DummyVar(False)
+        app.var_preview_compiled = _DummyVar(False)
+        app.var_inc_bundles = _DummyVar(True)
+        app.var_inc_text = _DummyVar(False)
+        app.var_case = _DummyVar(False)
+        app.var_regex = _DummyVar(False)
+        app.var_ignore_ws = _DummyVar(False)
+        app.scope_var = _DummyVar("folder")
+        app.folder_path_var = _DummyVar(str(self.tmp_dir))
+        app.search_var = _DummyVar("")
+        app.replace_var = _DummyVar("")
+        app.speaker_var = _DummyVar("")
+        app.xuat_search_roots = []
+        app.selected_search_folder = None
+        app.lbl_status = _DummyLabel("Ready")
+        app.txt_dialogue = _DummyText("")
+        app.txt_continuous = _DummyText("")
+        app.txt_raw = _DummyText("")
+        app.backup_dir_path = self.tmp_dir / "backups"
+        app.winfo_exists = lambda: True
+        app.after_cancel = lambda *_a, **_kw: None
+        app._cleanup_drag_and_drop = lambda: None
+        app._save_user_prefs = lambda **_kw: True
+        app.destroy = MagicMock(name="destroy")
+        app.title = lambda *_a, **_kw: None
+        app.show_toast = lambda *_a, **_kw: None
+        app.set_status = lambda msg, **_kw: app.lbl_status.config(text=msg)
+        app._build_window_title = lambda: "Misora"
+        app._flush_active_widget = lambda: True
+        app._flush_quick_edit_session = lambda: None
+        app._commit_widget_edit = lambda: None
+        app._exit_raw_edit_mode = lambda **_kw: None
+        app._cancel_mtl_all_batch = lambda: None
+        app._reset_speaker_pin = lambda **_kw: None
+        app._update_views = MagicMock(name="_update_views")
+        app._sync_clean_view_to_current_box = lambda: None
+        app._dirty_state_changed = lambda: None
+        app._refresh_opened_files_list = lambda: None
+        app._get_backup_dir = lambda: app.backup_dir_path
+        app._record_saved_checkpoint = lambda *_a, **_kw: None
+        app._reset_editor_to_empty_state = lambda: setattr(app, "current_file_path", None)
+        return app
+
+    def test_01_fingerprint_compute_and_zero_toctou_load(self) -> None:
+        """FileFingerprint, 64 KiB streaming compute, zero-TOCTOU load, thin wrapper & BUG-04 disposal."""
+        large_file = self.tmp_dir / "large.unity3d"
+        payload = (b"0123456789ABCDEF" * 9600)  # 153,600 bytes (> 2 * 64 KiB chunks)
+        large_file.write_bytes(payload)
+
+        fp = compute_file_fingerprint(large_file)
+        self.assertIsInstance(fp, FileFingerprint)
+        self.assertEqual(fp.size, len(payload))
+        self.assertGreater(fp.mtime_ns, 0)
+        self.assertEqual(fp.sha256, hashlib.sha256(payload).hexdigest())
+
+        with self.assertRaises(FileNotFoundError):
+            compute_file_fingerprint(self.tmp_dir / "missing.unity3d")
+
+        # Zero-TOCTOU load_bundle_story_with_fingerprint + thin wrapper load_bundle_story
+        doc_bin = _make_doc("Box 0").to_binary()
+        good_data = SimpleNamespace(m_Name="storydata_1", m_Script=doc_bin)
+        good_obj = SimpleNamespace(type=SimpleNamespace(name="TextAsset"), read=lambda: good_data)
+        good_env = SimpleNamespace(objects=[good_obj])
+        fake_unitypy = MagicMock()
+        fake_unitypy.load.return_value = good_env
+
+        with patch.object(bundle_io, "get_unitypy", return_value=fake_unitypy), \
+             patch.object(bundle_io, "dispose_unity_env") as mock_dispose:
+            d5, e5, o5, nm5, fp5 = load_bundle_story_with_fingerprint(large_file)
+            self.assertEqual(fp5, fp)
+            self.assertEqual(getattr(d5, "_source_fingerprint", None), fp)
+            self.assertIs(e5, good_env)
+            self.assertIs(o5, good_obj)
+            self.assertEqual(nm5, "storydata_1")
+            mock_dispose.assert_not_called()
+
+            d4, e4, o4, nm4 = load_bundle_story(large_file)
+            self.assertEqual(getattr(d4, "_source_fingerprint", None), fp)
+            self.assertIs(e4, good_env)
+            self.assertIs(o4, good_obj)
+            self.assertEqual(nm4, "storydata_1")
+
+        # BUG-04: post-load failure disposes env; UnityPy.load failure never disposes None
+        bad_env = SimpleNamespace(objects=[])
+        fake_unitypy.load.return_value = bad_env
+        with patch.object(bundle_io, "get_unitypy", return_value=fake_unitypy), \
+             patch.object(bundle_io, "dispose_unity_env") as mock_dispose:
+            with self.assertRaises(BundleIOError):
+                load_bundle_story_with_fingerprint(large_file)
+            mock_dispose.assert_called_once_with(bad_env)
+
+        fake_unitypy.load.side_effect = RuntimeError("corrupt header")
+        with patch.object(bundle_io, "get_unitypy", return_value=fake_unitypy), \
+             patch.object(bundle_io, "dispose_unity_env") as mock_dispose:
+            with self.assertRaises(BundleIOError):
+                load_bundle_story_with_fingerprint(large_file)
+            mock_dispose.assert_not_called()
+
+    def test_02_layer2_save_bundle_story_expected_sha256(self) -> None:
+        """save_bundle_story verifies expected_source_sha256 before d.save()/repack and resets _is_saving."""
+        bundle_p = self.tmp_dir / "target.unity3d"
+        initial_bytes = b"ORIGINAL_ON_DISK"
+        bundle_p.write_bytes(initial_bytes)
+        expected_sha = hashlib.sha256(initial_bytes).hexdigest()
+
+        doc = _make_doc("Updated text")
+        doc_bin = doc.to_binary()
+        fake_env, text_obj, _state = _make_fake_unity_bundle_factory(doc_bin)
+        fake_unitypy = MagicMock()
+        fake_unitypy.load.side_effect = lambda b: _make_fake_unity_bundle_factory(b.removeprefix(b"PACKED:"))[0]
+
+        # 1) Mismatched disk content raises ExternalBundleModifiedError BEFORE touching d.save() or env.file.save()
+        bundle_p.write_bytes(b"EXTERNAL_EDIT_BYTES")
+        spy_d = MagicMock()
+        spy_obj = SimpleNamespace(type=SimpleNamespace(name="TextAsset"), path_id=101, read=lambda: spy_d)
+        spy_env = MagicMock()
+        with self.assertRaises(ExternalBundleModifiedError) as ctx:
+            save_bundle_story(spy_env, spy_obj, doc, bundle_p, expected_source_sha256=expected_sha)
+        self.assertIsInstance(ctx.exception, BundleIOError)
+        self.assertEqual(ctx.exception.path, bundle_p)
+        self.assertEqual(ctx.exception.expected_sha256, expected_sha)
+        self.assertEqual(ctx.exception.actual_sha256, hashlib.sha256(b"EXTERNAL_EDIT_BYTES").hexdigest())
+        self.assertFalse(bundle_io._is_saving)
+        spy_d.save.assert_not_called()
+        spy_env.file.save.assert_not_called()
+        self.assertEqual(bundle_p.read_bytes(), b"EXTERNAL_EDIT_BYTES")
+
+        # 2) Missing file with expected_source_sha256 raises ExternalBundleModifiedError (actual_sha256=None)
+        missing_p = self.tmp_dir / "deleted.unity3d"
+        with self.assertRaises(ExternalBundleModifiedError) as ctx_miss:
+            save_bundle_story(spy_env, spy_obj, doc, missing_p, expected_source_sha256=expected_sha)
+        self.assertIsNone(ctx_miss.exception.actual_sha256)
+        self.assertFalse(bundle_io._is_saving)
+
+        # 3) Matching hash succeeds
+        bundle_p.write_bytes(initial_bytes)
+        with patch.object(bundle_io, "get_unitypy", return_value=fake_unitypy):
+            written = save_bundle_story(fake_env, text_obj, doc, bundle_p, expected_source_sha256=expected_sha)
+        self.assertGreater(written, 0)
+        self.assertEqual(bundle_p.read_bytes(), b"PACKED:" + doc_bin)
+        self.assertFalse(bundle_io._is_saving)
+
+        # 4) expected_source_sha256=None overwrites cleanly while preserving Gate 7 intra-save check
+        bundle_p.write_bytes(b"DIFFERENT_BYTES")
+        fake_env2, text_obj2, _ = _make_fake_unity_bundle_factory(doc_bin)
+        with patch.object(bundle_io, "get_unitypy", return_value=fake_unitypy):
+            written2 = save_bundle_story(fake_env2, text_obj2, doc, bundle_p, expected_source_sha256=None)
+        self.assertGreater(written2, 0)
+        self.assertEqual(bundle_p.read_bytes(), b"PACKED:" + doc_bin)
+
+    def test_03_layer1_preflight_fast_path_mtime_nonconflict_and_cache_hit(self) -> None:
+        """Unchanged stat skips hashing; mtime-only non-conflict refreshes; tab-switch cache hit keeps fp."""
+        bundle_a = (self.tmp_dir / "bundle_a.unity3d").resolve()
+        bundle_a.write_bytes(b"BUNDLE_A_V1")
+        doc_b = (self.tmp_dir / "doc_b.txt").resolve()
+        doc_b.write_text("Plain B", encoding="utf-8")
+
+        doc_a = _make_doc("Line A")
+        fp_a = compute_file_fingerprint(bundle_a)
+        doc_a._source_fingerprint = fp_a
+
+        app = self._make_app()
+        with patch("misora.load_bundle_story", return_value=(doc_a, MagicMock(), MagicMock(), "story")):
+            self.assertTrue(app.open_file(bundle_a))
+        self.assertEqual(app.open_documents[bundle_a]["source_fingerprint"], fp_a)
+
+        # Tab switch Bundle A -> Doc B -> Bundle A (cache hit) preserves source_fingerprint
+        self.assertTrue(app.open_file(doc_b))
+        self.assertTrue(app.open_file(bundle_a))
+        self.assertEqual(app.open_documents[bundle_a]["source_fingerprint"], fp_a)
+
+        # Sync widgets so on_save doesn't mutate text
+        app.txt_dialogue._text = "Line A"
+        app.speaker_var.set("Hero")
+
+        # (a) Unchanged (size, mtime_ns) fast-path skips compute_file_fingerprint during preflight
+        #     (only post-save refresh computes the newly saved fingerprint)
+        call_order = []
+
+        def _track_fp(path_arg):
+            call_order.append("fp")
+            return compute_file_fingerprint(path_arg)
+
+        def _track_save(*_a, **kwargs):
+            call_order.append(("save", kwargs.get("expected_source_sha256")))
+            return 11
+
+        with patch("misora.compute_file_fingerprint", side_effect=_track_fp), \
+             patch("misora.save_bundle_story", side_effect=_track_save), \
+             patch("misora.messagebox.askyesnocancel") as mock_ask:
+            self.assertTrue(app.on_save())
+            mock_ask.assert_not_called()
+        self.assertEqual(call_order, [("save", fp_a.sha256), "fp"])
+
+        # Restore stored fp_a and touch mtime_ns ONLY (identical bytes) -> zero prompt & silent refresh
+        app.open_documents[bundle_a]["source_fingerprint"] = fp_a
+        st = bundle_a.stat()
+        os.utime(bundle_a, ns=(st.st_atime_ns, st.st_mtime_ns + 5_000_000_000))
+        expected_refreshed = compute_file_fingerprint(bundle_a)
+        self.assertNotEqual(expected_refreshed.mtime_ns, fp_a.mtime_ns)
+        self.assertEqual(expected_refreshed.sha256, fp_a.sha256)
+
+        with patch("misora.save_bundle_story", return_value=11) as mock_save, \
+             patch("misora.messagebox.askyesnocancel") as mock_ask:
+            self.assertTrue(app.on_save())
+            mock_ask.assert_not_called()
+            self.assertEqual(mock_save.call_args.kwargs["expected_source_sha256"], fp_a.sha256)
+        self.assertEqual(app.open_documents[bundle_a]["source_fingerprint"], expected_refreshed)
+
+        # Subsequent external edit after cache-hit tab switch is detected
+        bundle_a.write_bytes(b"BUNDLE_A_EXTERNAL_EDIT")
+        with patch("misora.messagebox.askyesnocancel", return_value=None) as mock_ask, \
+             patch("misora.save_bundle_story") as mock_save:
+            self.assertFalse(app.on_save())
+            mock_ask.assert_called_once()
+            mock_save.assert_not_called()
+
+    def test_04_ui_conflict_resolution_matrix_active_and_inactive(self) -> None:
+        """Conflict resolution matrix (Cancel/Reload/Overwrite + Deleted) on active & inactive save."""
+        for mode in ("active", "inactive"):
+            with self.subTest(mode=mode):
+                bundle_p = (self.tmp_dir / f"{mode}_bundle.unity3d").resolve()
+                other_p = (self.tmp_dir / f"{mode}_other.txt").resolve()
+                other_p.write_text("Other tab", encoding="utf-8")
+
+                bundle_p.write_bytes(b"INIT_BYTES")
+                orig_fp = compute_file_fingerprint(bundle_p)
+                mem_doc = _make_doc("Unsaved memory edit")
+                mem_doc.inject_box = MagicMock(wraps=mem_doc.inject_box)
+
+                app = self._make_app()
+                app.backup_dir_path = self.tmp_dir / f"backups_{mode}"
+                app.open_documents[bundle_p] = {
+                    "doc": mem_doc,
+                    "env": MagicMock(name="old_env"),
+                    "obj": MagicMock(name="old_obj"),
+                    "is_bundle": True,
+                    "dirty": True,
+                    "plain_text": "",
+                    "boxes_count": 1,
+                    "current_box_idx": 0,
+                    "is_box0_active": False,
+                    "locked_box_uids": set(),
+                    "modified_box_uids": set(),
+                    "original_jp_by_uid": {},
+                    "source_fingerprint": orig_fp,
+                }
+                if mode == "active":
+                    app.current_file_path = bundle_p
+                    app.current_doc = mem_doc
+                    app.current_unity_env = app.open_documents[bundle_p]["env"]
+                    app.current_text_obj = app.open_documents[bundle_p]["obj"]
+                    app.is_bundle_file = True
+                    app.is_dirty = True
+                    app.txt_dialogue._text = "Unsaved memory edit"
+                    app.speaker_var.set("Hero")
+                else:
+                    other_doc = _make_doc("Other active")
+                    app.current_file_path = other_p
+                    app.current_doc = other_doc
+                    app.is_bundle_file = False
+                    app.is_dirty = False
+                    app.open_documents[other_p] = {
+                        "doc": other_doc, "env": None, "obj": None,
+                        "is_bundle": False, "dirty": False, "plain_text": "",
+                    }
+
+                save_fn = app.on_save if mode == "active" else (lambda: app._save_document_entry(bundle_p))
+
+                # 1) Modified externally -> Cancel: False, zero .bak, zero inject_box, zero save_bundle_story
+                bundle_p.write_bytes(b"EXT_MODIFIED")
+                with patch("misora.messagebox.askyesnocancel", return_value=None) as mock_ask, \
+                     patch("misora.save_bundle_story") as mock_save:
+                    self.assertFalse(save_fn())
+                    mock_ask.assert_called_once()
+                    mock_save.assert_not_called()
+                if mode == "active":
+                    mem_doc.inject_box.assert_not_called()
+                self.assertFalse(app.backup_dir_path.exists() and any(app.backup_dir_path.iterdir()))
+                self.assertTrue(app.open_documents[bundle_p]["dirty"])
+
+                # 2) Modified externally -> Reload: False, refreshes fp, inactive does not steal active tab
+                reloaded_doc = _make_doc("Reloaded from disk")
+                ext_fp = compute_file_fingerprint(bundle_p)
+                reloaded_doc._source_fingerprint = ext_fp
+                app._update_views.reset_mock()
+                with patch("misora.messagebox.askyesnocancel", return_value=True), \
+                     patch("misora.load_bundle_story", return_value=(reloaded_doc, MagicMock(), MagicMock(), "story")), \
+                     patch("misora.dispose_unity_env"), \
+                     patch("misora.save_bundle_story") as mock_save:
+                    self.assertFalse(save_fn())
+                    mock_save.assert_not_called()
+                self.assertFalse(app.open_documents[bundle_p]["dirty"])
+                self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], ext_fp)
+                if mode == "inactive":
+                    self.assertEqual(app.current_file_path, other_p)
+                    app._update_views.assert_not_called()
+
+                # 3) Modified externally -> Overwrite Anyway: True, expected_source_sha256=None, refreshes fp
+                app.open_documents[bundle_p]["dirty"] = True
+                app.open_documents[bundle_p]["source_fingerprint"] = orig_fp
+                if mode == "active":
+                    app.is_dirty = True
+
+                def _fake_write(_env, _obj, _doc, out_p, **_kw):
+                    Path(out_p).write_bytes(b"OVERWRITTEN_BY_MISORA")
+                    return 21
+
+                with patch("misora.messagebox.askyesnocancel", return_value=False), \
+                     patch("misora.save_bundle_story", side_effect=_fake_write) as mock_save:
+                    self.assertTrue(save_fn())
+                    self.assertIsNone(mock_save.call_args.kwargs["expected_source_sha256"])
+                self.assertFalse(app.open_documents[bundle_p]["dirty"])
+                self.assertEqual(
+                    app.open_documents[bundle_p]["source_fingerprint"],
+                    compute_file_fingerprint(bundle_p),
+                )
+
+                # 4) Externally deleted on disk: Cancel / Reload (keeps edits + stale_disk_diverged) / Overwrite
+                stale_fp = app.open_documents[bundle_p]["source_fingerprint"]
+                bundle_p.unlink()
+                app.open_documents[bundle_p]["dirty"] = True
+                if mode == "active":
+                    app.is_dirty = True
+
+                baks_before = len(list(app.backup_dir_path.glob("*"))) if app.backup_dir_path.exists() else 0
+                with patch("misora.messagebox.askyesnocancel", return_value=None), \
+                     patch("misora.save_bundle_story") as mock_save:
+                    self.assertFalse(save_fn())
+                    mock_save.assert_not_called()
+                self.assertFalse(bundle_p.exists())
+                self.assertEqual(len(list(app.backup_dir_path.glob("*"))), baks_before)
+
+                with patch("misora.messagebox.askyesnocancel", return_value=True), \
+                     patch("misora.messagebox.showerror") as mock_err:
+                    self.assertFalse(save_fn())
+                    mock_err.assert_called_once()
+                self.assertTrue(app.open_documents[bundle_p]["dirty"])
+                self.assertTrue(app.open_documents[bundle_p].get("stale_disk_diverged"))
+                app.open_documents[bundle_p]["stale_disk_diverged"] = False
+                app.open_documents[bundle_p]["source_fingerprint"] = stale_fp
+
+                with patch("misora.messagebox.askyesnocancel", return_value=False), \
+                     patch("misora.save_bundle_story", side_effect=_fake_write) as mock_save:
+                    self.assertTrue(save_fn())
+                    self.assertIsNone(mock_save.call_args.kwargs["expected_source_sha256"])
+                self.assertTrue(bundle_p.is_file())
+                self.assertFalse(app.open_documents[bundle_p]["dirty"])
+
+    def test_05_layer2_toctou_catch_single_retry_no_dup_bak_no_showerror(self) -> None:
+        """Layer 2 ExternalBundleModifiedError catch prompts without showerror and retries once with 1 .bak."""
+        for mode in ("active", "inactive"):
+            with self.subTest(mode=mode):
+                bundle_p = (self.tmp_dir / f"toctou_{mode}.unity3d").resolve()
+                bundle_p.write_bytes(b"LAYER1_MATCH")
+                fp_init = compute_file_fingerprint(bundle_p)
+                doc = _make_doc("TOCTOU edit")
+
+                app = self._make_app()
+                app.backup_dir_path = self.tmp_dir / f"baks_toctou_{mode}"
+                app.open_documents[bundle_p] = {
+                    "doc": doc,
+                    "env": MagicMock(),
+                    "obj": MagicMock(),
+                    "is_bundle": True,
+                    "dirty": True,
+                    "plain_text": "",
+                    "boxes_count": 1,
+                    "current_box_idx": 0,
+                    "is_box0_active": False,
+                    "locked_box_uids": set(),
+                    "modified_box_uids": set(),
+                    "original_jp_by_uid": {},
+                    "source_fingerprint": fp_init,
+                }
+                if mode == "active":
+                    app.current_file_path = bundle_p
+                    app.current_doc = doc
+                    app.current_unity_env = app.open_documents[bundle_p]["env"]
+                    app.current_text_obj = app.open_documents[bundle_p]["obj"]
+                    app.is_bundle_file = True
+                    app.is_dirty = True
+                    app.txt_dialogue._text = "TOCTOU edit"
+                    app.speaker_var.set("Hero")
+                else:
+                    app.current_file_path = (self.tmp_dir / f"other_{mode}.txt").resolve()
+
+                save_fn = app.on_save if mode == "active" else (lambda: app._save_document_entry(bundle_p))
+
+                # (a) Cancel on Layer 2 conflict -> returns False, ZERO showerror("Save Failed", ...)
+                with patch("misora.save_bundle_story", side_effect=ExternalBundleModifiedError("race", path=bundle_p)), \
+                     patch("misora.messagebox.askyesnocancel", return_value=None), \
+                     patch("misora.messagebox.showerror") as mock_err:
+                    self.assertFalse(save_fn())
+                    mock_err.assert_not_called()
+
+                # (b) Overwrite Anyway on Layer 2 conflict -> ONE retry with expected_source_sha256=None & 1 .bak total
+                shutil.rmtree(app.backup_dir_path, ignore_errors=True)
+                calls = []
+
+                def _race_then_succeed(_env, _obj, _doc, out_p, **kwargs):
+                    calls.append(kwargs.get("expected_source_sha256"))
+                    if len(calls) == 1:
+                        raise ExternalBundleModifiedError("race", path=out_p)
+                    Path(out_p).write_bytes(b"RETRY_SAVED")
+                    return 11
+
+                with patch("misora.save_bundle_story", side_effect=_race_then_succeed), \
+                     patch("misora.messagebox.askyesnocancel", return_value=False), \
+                     patch("misora.messagebox.showerror") as mock_err:
+                    self.assertTrue(save_fn())
+                    mock_err.assert_not_called()
+
+                self.assertEqual(calls, [fp_init.sha256, None])
+                baks = list(app.backup_dir_path.glob("*"))
+                self.assertEqual(len(baks), 1, f"Expected exactly 1 .bak file, got {baks}")
+                self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], compute_file_fingerprint(bundle_p))
+
+    def test_06_dec21_precedence_over_dec18_and_non_sticky_bypass(self) -> None:
+        """DEC-21 evaluates before DEC-18; Overwrite skips DEC-18 once; failed Overwrite does not stick."""
+        bundle_p = (self.tmp_dir / "diverged.unity3d").resolve()
+        bundle_p.write_bytes(b"DISK_NEWER")
+        old_fp = FileFingerprint(size=5, mtime_ns=12345, sha256="0" * 64)
+        doc = _make_doc("Stale mem")
+
+        app = self._make_app()
+        app.open_documents[bundle_p] = {
+            "doc": doc,
+            "env": MagicMock(),
+            "obj": MagicMock(),
+            "is_bundle": True,
+            "dirty": True,
+            "stale_disk_diverged": True,
+            "plain_text": "",
+            "boxes_count": 1,
+            "current_box_idx": 0,
+            "is_box0_active": False,
+            "locked_box_uids": set(),
+            "modified_box_uids": set(),
+            "original_jp_by_uid": {},
+            "source_fingerprint": old_fp,
+        }
+        app.current_file_path = bundle_p
+        app.current_doc = doc
+        app.current_unity_env = app.open_documents[bundle_p]["env"]
+        app.current_text_obj = app.open_documents[bundle_p]["obj"]
+        app.is_bundle_file = True
+        app.is_dirty = True
+        app.txt_dialogue._text = "Stale mem"
+        app.speaker_var.set("Hero")
+
+        # (a) Failed DEC-21 Overwrite restores stale_disk_diverged=True and does NOT stick bypass_dec18
+        with patch("misora.messagebox.askyesnocancel", return_value=False) as mock_ask, \
+             patch("misora.save_bundle_story", side_effect=OSError("disk error")), \
+             patch("misora.messagebox.showerror"):
+            self.assertFalse(app.on_save())
+            self.assertEqual(mock_ask.call_count, 1)
+            self.assertIn("Disk Copy Diverged", mock_ask.call_args[0][0])
+        self.assertTrue(app.open_documents[bundle_p]["stale_disk_diverged"])
+
+        # Next Save still prompts DEC-21 first; Cancel aborts cleanly
+        with patch("misora.messagebox.askyesnocancel", return_value=None) as mock_ask, \
+             patch("misora.save_bundle_story") as mock_save:
+            self.assertFalse(app.on_save())
+            self.assertEqual(mock_ask.call_count, 1)
+            self.assertIn("Disk Copy Diverged", mock_ask.call_args[0][0])
+            mock_save.assert_not_called()
+
+        # (b) Confirmed DEC-21 Overwrite fires ONLY 1 prompt, passes expected_source_sha256=None, refreshes fp
+        def _write_ok(_env, _obj, _doc, out_p, **_kw):
+            Path(out_p).write_bytes(b"DEC21_OVERWRITE_OK")
+            return 18
+
+        with patch("misora.messagebox.askyesnocancel", return_value=False) as mock_ask, \
+             patch("misora.save_bundle_story", side_effect=_write_ok) as mock_save:
+            self.assertTrue(app.on_save())
+            self.assertEqual(mock_ask.call_count, 1)
+            self.assertIsNone(mock_save.call_args.kwargs["expected_source_sha256"])
+        self.assertFalse(app.open_documents[bundle_p]["stale_disk_diverged"])
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], compute_file_fingerprint(bundle_p))
+
+    def test_07_all_six_refresh_paths_update_fingerprint(self) -> None:
+        """All 6 .unity3d write/reload paths refresh entry['source_fingerprint']."""
+        bundle_dir = self.tmp_dir / "bundles"
+        bundle_dir.mkdir(parents=True, exist_ok=True)
+        bundle_p = (bundle_dir / "six_paths.unity3d").resolve()
+        app = self._make_app()
+        app.folder_path_var.set(str(bundle_dir))
+
+        # Path 1: open_file()
+        bundle_p.write_bytes(b"V1")
+        doc1 = _make_doc("Target V1")
+        doc1._source_fingerprint = compute_file_fingerprint(bundle_p)
+        with patch("misora.load_bundle_story", return_value=(doc1, MagicMock(), MagicMock(), "story")):
+            self.assertTrue(app.open_file(bundle_p))
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], doc1._source_fingerprint)
+
+        # Path 2: on_save()
+        app.txt_dialogue._text = "Target V1"
+        app.speaker_var.set("Hero")
+
+        def _write_v2(_env, _obj, _doc, out_p, **_kw):
+            Path(out_p).write_bytes(b"V2_ONSAVE")
+            return 9
+
+        with patch("misora.save_bundle_story", side_effect=_write_v2):
+            self.assertTrue(app.on_save())
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], compute_file_fingerprint(bundle_p))
+
+        # Path 3: _save_document_entry() (inactive)
+        other_p = (self.tmp_dir / "other_active.txt").resolve()
+        other_p.write_text("Other", encoding="utf-8")
+        self.assertTrue(app.open_file(other_p))
+
+        def _write_v3(_env, _obj, _doc, out_p, **_kw):
+            Path(out_p).write_bytes(b"V3_ENTRY_SAVE")
+            return 13
+
+        with patch("misora.save_bundle_story", side_effect=_write_v3):
+            self.assertTrue(app._save_document_entry(bundle_p))
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], compute_file_fingerprint(bundle_p))
+
+        # Path 4a & 4b: reload_from_disk=True and _reload_diverged_entry_from_disk()
+        bundle_p.write_bytes(b"V4A_RELOAD")
+        doc4a = _make_doc("Target V4A")
+        doc4a._source_fingerprint = compute_file_fingerprint(bundle_p)
+        with patch("misora.load_bundle_story", return_value=(doc4a, MagicMock(), MagicMock(), "story")), \
+             patch("misora.dispose_unity_env"):
+            self.assertTrue(app.open_file(bundle_p, reload_from_disk=True))
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], doc4a._source_fingerprint)
+
+        # Switch to other_p so bundle_p is genuinely inactive when _reload_diverged_entry_from_disk runs
+        self.assertTrue(app.open_file(other_p))
+        bundle_p.write_bytes(b"V4B_DIVERGED_RELOAD")
+        doc4b = _make_doc("Target V4B")
+        doc4b._source_fingerprint = compute_file_fingerprint(bundle_p)
+        with patch("misora.load_bundle_story", return_value=(doc4b, MagicMock(), MagicMock(), "story")), \
+             patch("misora.dispose_unity_env"):
+            self.assertTrue(app._reload_diverged_entry_from_disk(bundle_p, app.open_documents[bundle_p]))
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], doc4b._source_fingerprint)
+
+        # Path 5: on_replace_all() (passes rep_fp.sha256 to save_bundle_story & refreshes on post-write reload)
+        app.search_var.set("Target")
+        app.replace_var.set("Replaced")
+        doc5_scan = _make_doc("Target V4B")
+        doc5_rep = _make_doc("Target V4B")
+        doc5_rep._source_fingerprint = doc4b._source_fingerprint
+        doc5_rel = _make_doc("Replaced V4B")
+
+        def _write_v5(_env, _obj, _doc, out_p, **_kw):
+            Path(out_p).write_bytes(b"V5_REPLACE_ALL")
+            return 14
+
+        with patch("misora.load_bundle_story", side_effect=[
+            (doc5_scan, MagicMock(), MagicMock(), "story"),
+            (doc5_rep, MagicMock(), MagicMock(), "story"),
+            (doc5_rel, MagicMock(), MagicMock(), "story"),
+        ]), patch("misora.save_bundle_story", side_effect=_write_v5) as mock_save, \
+             patch("misora.dispose_unity_env"), \
+             patch("misora.messagebox.askyesno", return_value=True), \
+             patch("misora.messagebox.showinfo"):
+            app.on_replace_all()
+        self.assertEqual(mock_save.call_args.kwargs["expected_source_sha256"], doc4b._source_fingerprint.sha256)
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], compute_file_fingerprint(bundle_p))
+
+        # Path 6: _sync_open_bundle_after_disk_restore() (BulkFileDelta Undo/Redo, single load call)
+        orig_bak = self.tmp_dir / "orig_v6.unity3d"
+        mod_bak = self.tmp_dir / "mod_v6.unity3d"
+        orig_bak.write_bytes(b"V6_RESTORED")
+        mod_bak.write_bytes(b"V5_REPLACE_ALL")
+        app._restore_bundle_atomic = lambda src, dst: Path(dst).write_bytes(Path(src).read_bytes())
+        doc6 = _make_doc("Restored V6")
+        delta = BulkFileDelta("Bulk restore", [(str(bundle_p), str(orig_bak), str(mod_bak), True)])
+        with patch("misora.load_bundle_story", return_value=(doc6, MagicMock(), MagicMock(), "story")) as mock_load, \
+             patch("misora.dispose_unity_env"):
+            self.assertTrue(app._apply_delta(delta, reverse=True, refresh_ui=False))
+        self.assertEqual(mock_load.call_count, 1)
+        self.assertEqual(app.open_documents[bundle_p]["source_fingerprint"], compute_file_fingerprint(bundle_p))
+
+    def test_08_multi_doc_exit_reentrancy_and_close_file_conflict_safety(self) -> None:
+        """Multi-doc _on_app_exit() conflict abort + re-entrancy guard + close_file() conflict abort."""
+        b_a = (self.tmp_dir / "doc_a.unity3d").resolve()
+        b_b = (self.tmp_dir / "doc_b.unity3d").resolve()
+        b_a.write_bytes(b"DOC_A_INIT")
+        b_b.write_bytes(b"DOC_B_INIT")
+        fp_a = compute_file_fingerprint(b_a)
+        fp_b = compute_file_fingerprint(b_b)
+
+        doc_a = _make_doc("A text")
+        doc_b = _make_doc("B text")
+
+        app = self._make_app()
+        app.open_documents[b_a] = {
+            "doc": doc_a, "env": MagicMock(), "obj": MagicMock(),
+            "is_bundle": True, "dirty": True, "plain_text": "",
+            "boxes_count": 1, "current_box_idx": 0, "is_box0_active": False,
+            "locked_box_uids": set(), "modified_box_uids": set(), "original_jp_by_uid": {},
+            "source_fingerprint": fp_a,
+        }
+        app.open_documents[b_b] = {
+            "doc": doc_b, "env": MagicMock(), "obj": MagicMock(),
+            "is_bundle": True, "dirty": True, "plain_text": "",
+            "boxes_count": 1, "current_box_idx": 0, "is_box0_active": False,
+            "locked_box_uids": set(), "modified_box_uids": set(), "original_jp_by_uid": {},
+            "source_fingerprint": fp_b,
+        }
+        app.current_file_path = b_b
+        app.current_doc = doc_b
+        app.current_unity_env = app.open_documents[b_b]["env"]
+        app.current_text_obj = app.open_documents[b_b]["obj"]
+        app.is_bundle_file = True
+        app.is_dirty = True
+        app.txt_dialogue._text = "B text"
+        app.speaker_var.set("Hero")
+
+        # External edit on Doc B only
+        b_b.write_bytes(b"DOC_B_EXTERNAL_CHANGE")
+
+        def _save_a(_env, _obj, _doc, out_p, **_kw):
+            Path(out_p).write_bytes(b"DOC_A_SAVED")
+            return 11
+
+        # (a) _on_app_exit(): Doc A saves cleanly; Doc B conflict -> Cancel aborts exit, resets _exit_in_progress,
+        #     and re-entrancy call during prompt is blocked.
+        reentrant_attempted = []
+
+        def _prompt_with_reentrancy(title, *_args, **_kw):
+            if len(reentrant_attempted) == 0:
+                reentrant_attempted.append(True)
+                app._on_app_exit()  # must be blocked by _exit_in_progress!
+            if "External Bundle Modified" in title:
+                return None  # Cancel on Doc B conflict
+            return True  # Save on exit prompt
+
+        with patch("misora.messagebox.askyesnocancel", side_effect=_prompt_with_reentrancy) as mock_ask, \
+             patch("misora.save_bundle_story", side_effect=_save_a):
+            app._on_app_exit()
+
+        app.destroy.assert_not_called()
+        self.assertFalse(app._exit_in_progress)
+        self.assertFalse(app.open_documents[b_a]["dirty"])
+        self.assertEqual(app.open_documents[b_a]["source_fingerprint"], compute_file_fingerprint(b_a))
+        self.assertTrue(app.open_documents[b_b]["dirty"])
+        self.assertEqual(mock_ask.call_count, 3)  # Save A? -> Save B? -> Conflict B (re-entrant call added 0)
+
+        # (b) _on_app_exit() with Reload on Doc B conflict also aborts exit cleanly
+        reloaded_b = _make_doc("B reloaded")
+        reloaded_b._source_fingerprint = compute_file_fingerprint(b_b)
+        with patch("misora.messagebox.askyesnocancel", side_effect=[True, True]), \
+             patch("misora.load_bundle_story", return_value=(reloaded_b, MagicMock(), MagicMock(), "story")), \
+             patch("misora.dispose_unity_env"):
+            app._on_app_exit()
+        app.destroy.assert_not_called()
+        self.assertFalse(app._exit_in_progress)
+        self.assertIs(app.current_doc, reloaded_b)
+        self.assertFalse(app.is_dirty)
+
+        # (c) close_file() on dirty conflicting bundle with Save -> Cancel keeps tab open
+        app.is_dirty = True
+        app.open_documents[b_b]["dirty"] = True
+        b_b.write_bytes(b"DOC_B_EXTERNAL_CHANGE_2")
+        with patch("misora.messagebox.askyesnocancel", side_effect=[True, None]):
+            self.assertFalse(app.close_file(b_b))
+        self.assertIn(b_b, app.open_documents)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

---

## 5. Sandbox Pre-Validation & Post-Proceed Execution Gates

### Sandbox Pre-Validation Results (`%TEMP%\misora_w1_11_sandbox`, cleaned up after verification)
- `git -C D:\Misora-Editor apply --check`: **EXIT 0**
- BOM-safe `utf-8-sig` `compile(..., 'exec')` with `-W error::SyntaxWarning` across `__init__.py`, `core/bundle_io.py`, `core/__init__.py`, `misora.py`, `tests/test_s2_dirty_contract.py`, `tests/test_stab_w1_11_bundle_external_fingerprint.py`: **COMPILE_OK**
- Sandbox `countTestCases()`: **`616`** (`608 + 8`)
- New zero-GDI suite (`tests.test_stab_w1_11_bundle_external_fingerprint`, 0 Tk roots / 0 GDI handles): **Ran 8 tests in 0.112s — OK**
- Targeted Batch 1 (`test_stab_w1_11_bundle_external_fingerprint` + `test_s2_dirty_contract` + `test_s3_document_close` + `test_s1_open_file_safety` + `test_p3_s03_binary_v2` + `test_p3_s06_doc_state_save` + `test_p3_s09_replace_all_backups` + `test_s9b_replace_all_bundle_safety`): `test_s2_dirty_contract` **Ran 12 tests — OK (skipped=3)** (`test_07` **PASS**); remaining 7 suites **59 PASS + 10 SKIP + 0 FAIL** (`test_stab_w1_11` verified `8/8 OK` immediately after `test_07` folder isolation fix).
- Targeted Batch 2 (`test_v15_s01_stability_remediation` + `test_stab_w1_01_multifile_replace_safety` + `test_stab_w1_02_singlefile_replace_undo` + `test_stab_w1_08_state_undo_lifecycle_safety` + `test_stab_w1_09_jpkey_provenance_xuat_clear` + `test_stab_w1_10_batch_rawbytes_mock_deepcopy`): **Ran 49 tests in 41.335s — OK**
- Sandbox N-4 (`tools/generate_symbol_index.py` + `--check`): **CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md**

### Post-Proceed Execution Gates (On `D:\Misora-Editor`)
1. Apply Commit 1 allowlist edits (`10` files) preserving native EOLs (`bare_CR == 0`, `AGENTS.md <= 6,144` bytes, `PROJECT_STATE.md <= 15,360` bytes).
2. Run BOM-safe `utf-8-sig` `compile(..., 'exec')` with `-W error::SyntaxWarning` across all 6 touched/created Python files.
3. Run targeted 14-suite regression gate via `py -3.12 -B -m unittest -v`:
   - `tests.test_stab_w1_11_bundle_external_fingerprint`
   - `tests.test_s1_open_file_safety`
   - `tests.test_s2_dirty_contract`
   - `tests.test_s3_document_close`
   - `tests.test_p3_s03_binary_v2`
   - `tests.test_p3_s06_doc_state_save`
   - `tests.test_p3_s09_replace_all_backups`
   - `tests.test_s9b_replace_all_bundle_safety`
   - `tests.test_v15_s01_stability_remediation`
   - `tests.test_stab_w1_01_multifile_replace_safety`
   - `tests.test_stab_w1_02_singlefile_replace_undo`
   - `tests.test_stab_w1_08_state_undo_lifecycle_safety`
   - `tests.test_stab_w1_09_jpkey_provenance_xuat_clear`
   - `tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy`
4. Run `1x` verbose monolithic `py -3.12 -B -m unittest discover -s tests -v` redirected to `%TEMP%\w1_11_discover.log` (`TCL_ASYNC_DELETE=0`), printing verbatim `FAIL`/`ERROR` list confirming ZERO non-fixture failures (and run standalone `tests.test_v15_s11e_polish_splash_menu_tooltips` if Windows GDI ceiling hits).
5. Resolve all `<PENDING_*>` placeholders in `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, and `CHANGELOG.md` with exact observed counts, then commit Commit 1 (`1.4.15.14`).
6. Step 2 (NO version bump): Run `py -3.12 -B tools/generate_symbol_index.py` and `py -3.12 -B tools/generate_symbol_index.py --check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## 6. Hash-Verified File-Scoped Rollback

Pinned strictly to baseline SHA `70c6f7dd59464d7d2b7cf9f4b3545342d222fa6c` (NO `HEAD`, NO `git reset --hard`, NO `git clean`):

```powershell
$ErrorActionPreference = 'Stop'
cd D:\Misora-Editor
$BASE_SHA = "70c6f7dd59464d7d2b7cf9f4b3545342d222fa6c"
$CREATED_BY_STAB_W1_11 = "tests\test_stab_w1_11_bundle_external_fingerprint.py"
$EXPECTED_NEW_TEST_SHA256 = "<RECORD_SHA256_AFTER_CREATION>"

$MODIFIED_FILES = @(
    "__init__.py",
    "core/bundle_io.py",
    "core/__init__.py",
    "misora.py",
    "tests/test_s2_dirty_contract.py",
    "AGENTS.md",
    "PROJECT_STATE.md",
    "docs/project/OPEN_ISSUES.md",
    "CHANGELOG.md",
    "docs/architecture/MISORA_SYMBOL_INDEX.md"
)

if (Test-Path $CREATED_BY_STAB_W1_11 -PathType Leaf) {
    $actualSha = (Get-FileHash -Algorithm SHA256 -Path $CREATED_BY_STAB_W1_11).Hash.ToLowerInvariant()
    if ($actualSha -ne $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        throw "Refusing to remove $CREATED_BY_STAB_W1_11: SHA-256 mismatch ($actualSha != $EXPECTED_NEW_TEST_SHA256)"
    }
    Remove-Item -LiteralPath $CREATED_BY_STAB_W1_11 -Force
}

git checkout $BASE_SHA -- @MODIFIED_FILES
git status --short --untracked-files=all
```

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
