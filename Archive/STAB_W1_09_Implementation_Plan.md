# STAB-W1-09 Implementation Plan — JP-Key Provenance (Structural Signature Guard), Unregister Hygiene & `MAP-060` XUAT Clear UX

**Target Version:** `1.4.15.12` (project-specific 4-part internal stabilization sequence — NOT SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)
**Canonical Scope:** `MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060` (`DEC-19` Option C1)
**Scope Reconciliation Note:** `PROJECT_STATE.md §5` from `STAB-W1-08` listed `MAP-020, MAP-021` as `STAB-W1-09` in error. Per authoritative Blueprint v2.2 (`04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md`) and `DEC-19`: `STAB-W1-09` = `MAP-025/026/028/029/030/031/060`, `STAB-W1-10` = `MAP-017/021/027/035`, `STAB-W1-11` = `MAP-020`.
**Authoritative Grounding:** `04_BLUEPRINT_WAVE1_DATA_SAFETY_PART2_XUAT_STATE_BUNDLE.md`, `AGENTS.md` (§1–§8), `PROJECT_STATE.md`, `docs/project/DECISIONS.md` (`DEC-18`, `DEC-19`, `DEC-20`), `docs/project/OPEN_ISSUES.md`, and live source at `HEAD` `fd1d34d23f37bf05682d20574bf1c0a0dccbd0e3`.

---

## 1. Mandatory Read-Only Preflight & Baseline

All checks below were executed read-only on `D:\Misora-Editor` (`py -3.12 -B`, zero `.pyc` creation):

- **Branch:** `main`
- **HEAD:** `fd1d34d23f37bf05682d20574bf1c0a0dccbd0e3`
- **Working Tree (`git status --short --untracked-files=all`):** Empty (`STATUS_LEN: 0`)
- **`CREATE ONLY` Target Check (`Test-Path D:\Misora-Editor\tests\test_stab_w1_09_jpkey_provenance_xuat_clear.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **Symbol Index Check (`py -3.12 -B tools/generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **Discovered Test Count (`countTestCases()`):** `596`

### Baseline File Metrics & SHA-256

| File | Bytes | CRLF | LF-only | Bare CR | SHA-256 |
|---|---:|---:|---:|---:|---|
| `__init__.py` | 56 | 2 | 0 | 0 | `6143f3ec83c0dab66b58c10386f87cf0dbc5c2354260d07f3b4776c3a85a34ed` |
| `core/undo_journal.py` | 15,496 | 0 | 410 | 0 | `04473445e536ecccf19d27b6170283a6e8ac4ec77ba922d330774fa6cda51648` |
| `misora.py` | 1,177,682 | 25,468 | 0 | 0 | `98ba9cf887d2934acf1af7c0308b1baaec098d86ee73dcf3088230e32edacdde` |
| `AGENTS.md` | 5,326 | 0 | 46 | 0 | `a30ec329dd50ac2b26b64c67a6dabbbb60f14941e1ba06441d0fe21c2240f855` |
| `PROJECT_STATE.md` | 6,193 | 59 | 0 | 0 | `9c511a8ae5f4eaa42e721e136a321e2f3b3ba72efd995171661862f832c9aff1` |
| `docs/project/OPEN_ISSUES.md` | 47,268 | 227 | 0 | 0 | `34e7f9ff4356a75dc0eb6d206164e5a97c029125dd950a3924440acb658e28b5` |
| `CHANGELOG.md` | 168,509 | 0 | 889 | 0 | `d40cdd5b9aac21b1370b1929a75c8855abdaff4d13f6ce64fba92c23c7fc7603` |
| `docs/architecture/MISORA_SYMBOL_INDEX.md` | 112,494 | 0 | 1,011 | 0 | `b25d325f0157b1ae73a02194b6a25d0d1ac91667587c8188f85b914edf0b518d` |

---

## 2. Scope, Version Lock & Allowlist

### Commit 1 Allowlist (EXACTLY 8 Files — `core/story_ast.py` STRICTLY UNTOUCHED)

1. `__init__.py` (`__version__ = "1.4.15.12"`, pure `CRLF`)
2. `core/undo_journal.py` (optional backward-compatible `jp_keys: Optional[List[Optional[str]]] = None` on `BoxStructuralDelta`, pure `LF_only`)
3. `misora.py` (`MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060`, pure `CRLF`, `bare_CR == 0`)
4. `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py` (`CREATE ONLY`, pure `CRLF`, **0 Tk roots / 0 GDI handles**, 7 focused isolated test methods via `MisoraApp.__new__(MisoraApp)`)
5. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
6. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; explicit `base HEAD fd1d34d23f37bf05682d20574bf1c0a0dccbd0e3; post-STAB-W1-09`; next planned work -> `STAB-W1-10` `MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`)
7. `docs/project/OPEN_ISSUES.md` (close `MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060`, pure `CRLF`)
8. `CHANGELOG.md` (`[1.4.15.12]` — `STAB-W1-09 — Internal Stabilization Patch, NOT a Public Release`, pure `LF_only`)

### Step 2 (Post-Commit N-4, NO Version Bump)
- Run `py -3.12 -B tools/generate_symbol_index.py` and `py -3.12 -B tools/generate_symbol_index.py --check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

### Strictly Out of Scope
- `core/story_ast.py` (never add fields to `BoxSnapshot` — locked by `test_v15_s03::test_probe_4/6`; `clone_boxes` protected per `DEC-20`).
- `STAB-W1-10` (`MAP-017`, `MAP-021`, `MAP-027`, `MAP-035`), `STAB-W1-11` (`MAP-020`), `assets/**`, `tools/**`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Design

**Logger Discipline (`DEC-18`):** All diagnostics use `self.logger.info(...)` / `self.logger.warning(...)` — zero raw `print()` or bare `except Exception: pass`.

### Part A — Close Both Hidden JP-Key Poisoning Paths & Reload Ordering (`MAP-028`, `MAP-029`)
1. **`open_file()` cache-hit poisoning (`staged["kind"] == "cache"`):** Look up cache entry via `_find_open_doc_key(file_path)`. On a cache-hit tab switch, ONLY re-register UIDs already present in `self._original_jp_by_uid` (and non-empty); NEVER backfill missing UIDs from `b.clean_text`. Initial disk loads (`staged["kind"] != "cache"`) still populate `_original_jp_by_uid` from disk.
2. **`on_save()` empty-map re-poisoning:** Gate the `on_save()` fallback strictly on `getattr(self, "_original_jp_by_uid", None) is None` (uninitialized), NEVER on falsy `{}`, so legitimately empty maps are never poisoned with current English text.
3. **`open_file(reload_from_disk=True)` ordering & Windows casing:** Pop prior entry via `self._find_open_doc_key(file_path)` and call `self._prune_document_caches(...)` + `dispose_unity_env(...)` BEFORE registering the newly loaded document's JP keys into `sync_manager` or assigning `self.open_documents[file_path]`.

### Part B — Provenance Propagation, Paste-Replace Contract & `_modified_box_uids` Sync (`MAP-025`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`)
1. **Parallel Clipboard & Delta Provenance (NO `BoxSnapshot` edits):**
   - Store `self._box_clipboard_jp_keys: Optional[List[Optional[str]]]` alongside `self._box_clipboard` in `on_box_copy()`.
   - Clear `self._box_clipboard_jp_keys = None` in `on_box_paste()` whenever `clip_text != self._box_clipboard_text`.
   - Fall back safely to `[None] * len(snaps_to_apply)` whenever `_box_clipboard_jp_keys` is absent or length-mismatched (guarding `test_v15_s03` manual clipboard injection).
   - Add `jp_keys: Optional[List[Optional[str]]] = None` on `BoxStructuralDelta` (`core/undo_journal.py`).
   - External system clipboard pastes, `on_box_new()`, and `_on_card_paste_caret()` overflow boxes NEVER register English text as JP keys.
2. **`_modified_box_uids` sync before `_resync_box_indices_from_uids()`:**
   - `on_box_paste(mode="insert")`, `on_box_new()`, and `_on_card_paste_caret()` all record affected/newly inserted `new_uid`s into `self._modified_box_uids` and sync `open_documents[open_k]` BEFORE calling `self._resync_box_indices_from_uids()`.
3. **`on_box_paste(mode="replace")` Provenance & Rollback Safety:**
   - Preserve the **destination slot's** existing original JP key onto `new_uid` (matching `BoxSnapshotReplaceDelta`).
   - Collect `(old_uid, new_uid, jp_val)` during the `replace_box()` loop, discard `old_uid` from `_modified_box_uids` when adding `new_uid`, and apply `sync_manager.unregister_jp_keys` + `sync_manager.register_jp_key` ONLY AFTER the entire loop succeeds (preserving `test_v15_s03::test_probe_5` rollback safety), then sync `open_documents[open_k]`.
4. **Cut/Delete Unregister & Multi-Cycle Undo/Redo (`on_box_cut` + `_apply_delta(BoxStructuralDelta)`):**
   - Collect `deleted_uids` BEFORE `delete_boxes()`, remove them from `_original_jp_by_uid`, `_modified_box_uids`, `_locked_box_uids`, and `open_documents[open_k]`, and call `sync_manager.unregister_jp_keys(deleted_uids)`.
   - In `_apply_delta(BoxStructuralDelta)` insert branch, read `delta.jp_keys` non-destructively (never `.pop()`) so repeated Cut -> Undo -> Redo -> Undo cycles restore exact JP keys onto freshly allocated `Record.uid`s and sync `open_documents[open_k]`.

### Part C — Raw v2 Structural-Signature Remap Guard & S19 Compatibility (`MAP-026`, `MAP-028`)
1. **S19 Compatibility Lock (`test_p3_s19_raw_commands_edit.py::test_probe_1`):** `_box_structural_signature()` uses `(kind, speaker, seg_count, clean_text, cmd_ids)` without requiring `voice_cue` equality for unique matches (`voice_cue` is used ONLY as a secondary tie-breaker when duplicate bucket size > 1), so `vo_old_001 -> vo_new_999` preserves Lock + `"Original JP 1"`.
2. **Remove Pre-Edit & Post-Edit Poisoning:** `on_apply_raw_commands()` captures `old_jp_by_ordinal` with `old_jp_by_uid.get(_get_box_uid(b))` (preserving `None`, never fabricating `b.clean_text`); `_remap_locks_and_jp_keys()` never defaults unmatched/ambiguous boxes to `box.clean_text`.
3. **Two-Pass Matching Rule:**
   - **Pass 1 (Exact signature across any position):** Unique 1-to-1 signature matches follow swaps and survive insertions/deletions elsewhere. For duplicate buckets (>1), secondary `voice_cue` tie-breaking resolves unique sub-matches; remaining duplicates bind only if all `old_jp` candidates are identical, otherwise they stay unregistered with `self.logger.warning(...)` (and are marked handled so Pass 2 does not guess).
   - **Pass 2 (In-place text-only edit):** If `len(new_boxes) == len(old_boxes)` and unmatched ordinal `i` matches old box `i` on structural shell `(kind, speaker, seg_count, cmd_ids)`, preserve `old_jp` (if non-None). Preserves valid numeric/symbol/`{playername}` keys.
4. **Unregister Outgoing UIDs:** Call `sync_manager.unregister_jp_keys(outgoing_uids)` in BOTH `on_apply_raw_commands()` and `_apply_delta(DocumentRecordsDelta)`.

### Part D — `MAP-060` (`DEC-19` Option C1) Deduped Ineligible/Orphan UX Visibility
1. **S11b2 Contract Lock:** `_clearable_xuat_sets()` clearing logic remains 100% intact (`test_v15_s11b2::test_probe_3(e)`).
2. **Unified Token Deduplication (`_build_xuat_batch_targets`):** Deduplicate `meta["ineligible_box_count"]` via `ineligible_tokens: Set[str]` using `f"uid:{b_uid}" if b_uid is not None else (f"idx:{b_idx}" if b_idx >= 0 else f"pos:{seq}")` so both `on_save()` (`int` indices) and `_save_document_entry()` (`Box` objects without `.index`) count each skipped box once.
3. **Log Even When `targets == []` & Preserve `"s ("` Timing Format:** In `_sync_modified_boxes_to_xuat()`, emit structured `INFO` log when `ineligible_box_count > 0` and XUAT sync is enabled even if `targets == []`, keeping `"in {result.elapsed_seconds:.3f}s (scanned ...)"` intact (`test_v15_s11b2::test_probe_2`). Append concise status suffix in `on_save()` when `ineligible_box_count > 0`; inactive `_save_document_entry()` logs without mutating active `lbl_status`.
4. **Box 0 / Empty-Doc Guard (`on_save()`):** Tighten fallback so Box 0 (`is_box0_active`), empty docs, or out-of-bounds `current_box_idx` pass `boxes_to_sync = []` and never emit false `"1 skipped"` notices.

---

## 4. Complete Explicit Unified Diffs (Commit 1 — All 8 Files)

### Projected Post-Patch File Sizes, `--numstat` & Native EOL Profiles

| File | `--numstat` | Projected Bytes | CRLF | LF-only | Bare CR |
|---|---|---:|---:|---:|---:|
| `__init__.py` | `+1 / -1` | 56 | 2 | 0 | 0 |
| `core/undo_journal.py` | `+1 / -0` | 15,546 | 0 | 411 | 0 |
| `misora.py` | `+366 / -59` | 1,196,773 | 25,775 | 0 | 0 |
| `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py` | `+490 / -0` | 21,756 | 490 | 0 | 0 |
| `AGENTS.md` | `+1 / -1` | 5,212 (`<= 6,144`) | 0 | 46 | 0 |
| `PROJECT_STATE.md` | `+9 / -9` | 5,942 (`<= 15,360`) | 59 | 0 | 0 |
| `docs/project/OPEN_ISSUES.md` | `+7 / -7` | 49,493 | 227 | 0 | 0 |
| `CHANGELOG.md` | `+16 / -0` | 171,659 | 0 | 905 | 0 |

### `<PENDING_*>` Placeholder Resolution Checklist (Before Commit 1)
- `<PENDING_FINAL_COUNT>`: Replace with actual `countTestCases()` observed after adding `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py` (`PROJECT_STATE.md`, `CHANGELOG.md`).
- `<PENDING_GATE_PASS_COUNT>`: Replace with actual observed pass count from the targeted 8-suite gate (`PROJECT_STATE.md`, `CHANGELOG.md`).
- `<PENDING_NEW_SUITE_PASS>`: Replace with actual observed pass count for `test_stab_w1_09_jpkey_provenance_xuat_clear` (`docs/project/OPEN_ISSUES.md`).
- `<PENDING_DISCOVER_RESULT>` / `<PENDING_DISCOVER_SUMMARY>`: Replace with actual observed `unittest discover -s tests` outcome (`PROJECT_STATE.md`, `CHANGELOG.md`).

### Unified Diff (`git diff --no-ext-diff HEAD`)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index 6192b22..e29fff0 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.11` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, `1.4.15.9`, `1.4.15.10`, `1.4.15.11`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.12` (project-specific 4-part sequence `1.4.15.1`..`1.4.15.12`, NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 2117fc6..40580e2 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,22 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.12] — 2026-12-02 (STAB-W1-09 — Internal Stabilization Patch, NOT a Public Release)
+- **JP-Key Provenance & Anti-Poisoning (`MAP-025`, `MAP-029`, `MAP-030`, `MAP-031` — `core/undo_journal.py`, `misora.py`):**
+  - Added optional backward-compatible `jp_keys: Optional[List[Optional[str]]] = None` on `BoxStructuralDelta` (`core/undo_journal.py`) and parallel `self._box_clipboard_jp_keys` alongside `_box_clipboard` (without modifying `BoxSnapshot`).
+  - Propagated JP keys on internal Copy/Cut -> Paste-Insert and non-destructively across multi-cycle Cut/Undo/Redo in `_apply_delta(BoxStructuralDelta)`; external system clipboard pastes, `on_box_new()`, and `_on_card_paste_caret()` overflow boxes never register English text as JP keys.
+  - Synced `_modified_box_uids` and `open_documents[open_k]` before `_resync_box_indices_from_uids()` across Paste-Insert, `on_box_new()`, and `_on_card_paste_caret()`.
+  - Stopped `open_file()` cache-hit (`staged["kind"] == "cache"`) backfill from `b.clean_text`, gated `on_save()` fallback strictly on `_original_jp_by_uid is None`, and made `on_box_paste(mode="replace")` unregister `old_uid`, discard `old_uid` from `_modified_box_uids`, sync `open_documents`, and defer `sync_manager` updates until after `replace_box()` succeeds.
+- **Raw v2 Structural-Signature Remap & Unregister Hygiene (`MAP-026`, `MAP-028` — `misora.py`):**
+  - Updated `_remap_locks_and_jp_keys()` and `on_apply_raw_commands()` to use two-pass `_box_structural_signature` matching (Pass 1 across any position with `voice_cue` tie-breaker only on duplicates, leaving ambiguous buckets unregistered with warning; Pass 2 in-place structural-shell text edit; never fabricating `b.clean_text`).
+  - Enforced `sync_manager.unregister_jp_keys()` across `close_file()`, `open_file(reload_from_disk=True)` (via `_find_open_doc_key()` before new registration), `on_apply_raw_commands()`, `_apply_delta(DocumentRecordsDelta)`, `on_box_cut()`, `_apply_delta(BoxStructuralDelta)` delete branch, and `on_box_paste(mode="replace")`.
+- **`MAP-060` (`DEC-19` Option C1) Deduped Ineligible/Orphan UX Visibility (`misora.py`):**
+  - Preserved `_clearable_xuat_sets()`, added unified token-deduplicated `meta["ineligible_box_count"]` in `_build_xuat_batch_targets()`, emitted structured `INFO` log in `_sync_modified_boxes_to_xuat()` even when `targets == []`, appended concise `on_save()` status suffix, and guarded Box 0 / empty-doc fallback in `on_save()`.
+- **Regression Tests & Governance (`tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py`, `__init__.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py` (`7` zero-GDI tests, `0` Tk roots).
+  - Updated `__init__.__version__` (`1.4.15.12`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-10`), and `docs/project/OPEN_ISSUES.md` (closed `MAP-025`, `MAP-026`, `MAP-028..031`, `MAP-060`).
+- **Verification:** `countTestCases() == <PENDING_FINAL_COUNT>`; targeted 8-suite gate `<PENDING_GATE_PASS_COUNT>`; monolithic `unittest discover -s tests` `<PENDING_DISCOVER_SUMMARY>`.
+
 ## [1.4.15.11] — 2026-12-02 (STAB-W1-08 — Internal Stabilization Patch, NOT a Public Release)
 - **Undo/Rollback State & Target-Switch Integrity (`MAP-012`, `MAP-013`, `MAP-014`, `MAP-032`, `DEC-21` — `misora.py`):**
   - Removed silent `from_v2_text()` plain-text fallthrough in `BulkFileDelta` via `_sync_open_text_after_disk_restore()` and `_sync_open_bundle_after_disk_restore()`; failed AST reloads now log errors, set `stale_disk_diverged = True` and `dirty = True`, preserve existing `doc` / checkpoints, and reuse `_snapshot_and_remap_doc_metadata()` on successful reloads.
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index eb18ebb..377dd5f 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-02 `STAB-W1-08` (`MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061`, `STAB-EXTRA-02`) on `v1.4.15.11` (base HEAD `d6aab3435bedd0c38c86d923b88a41e50e65e8eb`; post-STAB-W1-08)<br>
+**Last reconciled:** 2026-12-02 `STAB-W1-09` (`MAP-025`, `MAP-026`, `MAP-028`, `MAP-029`, `MAP-030`, `MAP-031`, `MAP-060`) on `v1.4.15.12` (base HEAD `fd1d34d23f37bf05682d20574bf1c0a0dccbd0e3`; post-STAB-W1-09)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.11` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.12` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-08 on `v1.4.15.11`)
+## 2. Verification baseline (STAB-W1-09 on `v1.4.15.12`)
 
-`596` discovered test methods (`countTestCases() == 596`, `+11` in `test_stab_w1_08_state_undo_lifecycle_safety`, `<= 1` shared Tk root): targeted 10-suite gate `90/90 OK` (`11/11` in `0.589s` + `43/43` `skipped=3` in `102.208s` + `36/36` in `76.867s`); monolithic `unittest discover -s tests` cleared up to trailing `test_v15_s11e_polish_splash_menu_tooltips` before hitting Windows GDI `Fail to create pixmap with Tk_GetPixmap` (`0x80000003`; standalone `test_v15_s11e` passed `9/9 OK` in `29.308s`). `MAP-012..015`, `MAP-018..019`, `MAP-032`, `MAP-039`, `MAP-061`, and `STAB-EXTRA-02` resolved in `misora.py`.
+`<PENDING_FINAL_COUNT>` discovered test methods (`countTestCases() == <PENDING_FINAL_COUNT>`, `+7` in `test_stab_w1_09_jpkey_provenance_xuat_clear`, `0` Tk roots / `0` GDI handles): targeted 8-suite gate `<PENDING_GATE_PASS_COUNT>` OK; monolithic `unittest discover -s tests` `<PENDING_DISCOVER_RESULT>`. `MAP-025`, `MAP-026`, `MAP-028..031`, and `MAP-060` (`DEC-19` Option C1) resolved in `core/undo_journal.py` and `misora.py`.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 596 |
-| Targeted 10-suite gate | `90/90 OK` (`11/11` + `43/43` `skipped=3` + `36/36`) |
-| Monolithic `discover` | Cleared to trailing `test_v15_s11e` (`Fail to create pixmap with Tk_GetPixmap`, `9/9 OK` in `29.308s` standalone) |
+| Total discovered (`countTestCases()`) | `<PENDING_FINAL_COUNT>` |
+| Targeted 8-suite gate | `<PENDING_GATE_PASS_COUNT>` |
+| Monolithic `discover` | `<PENDING_DISCOVER_SUMMARY>` |
 
-**596 is the total discovered count, not 596 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**`<PENDING_FINAL_COUNT>` is the total discovered count, not `<PENDING_FINAL_COUNT>` passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-09` (`MAP-020`, `MAP-021` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-10` (`MAP-017`, `MAP-021`, `MAP-027`, `MAP-035` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index 190a712..3fcb7d8 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.11"
+__version__ = "1.4.15.12"
diff --git a/core/undo_journal.py b/core/undo_journal.py
index 236b25a..156252e 100644
--- a/core/undo_journal.py
+++ b/core/undo_journal.py
@@ -57,6 +57,7 @@ class BoxStructuralDelta:
     file_path: str = ""
     source: str = "user"
     indices: Optional[List[int]] = None
+    jp_keys: Optional[List[Optional[str]]] = None
 
 
 @dataclass
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 14efcd5..7a4f142 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -167,13 +167,13 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-022** | P4 (test-only) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xunity_sync.py:XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches, _default_backup_path` | **RESOLVED:** Preserved protected `find_and_update()` signature (`DEC-20`), switched backups to `_default_backup_path()` (`.txt`-preserving, microsecond + counter collision-safe), excluded `.bak_*` via `_is_excluded_xuat_file`, and logged/recorded unreadable files via `_logger.warning` + `last_scan_errors`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`, 0 GDI handles). |
 | **MAP-023** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Moved `report.rolled_back_files.append(src_path)` inside `try:` after rollback restore succeeds; failed restores append only to `report.errors`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`, 0 GDI handles). |
 | **MAP-024** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/text_encoding.py:split_lines_preserve_eol`, `core/xuat_index.py:build_xuat_index` | **RESOLVED:** Added strict ASCII CRLF/CR/LF `split_lines_preserve_eol()` helper (no U+2028/U+2029 split, zero spurious trailing pair) and replaced `decoded.text.split(nl)` in `build_xuat_index()`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
-| **MAP-025** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:679-710`, `misora.py:9783-9786, 11105, 11437, 11662` | `F-GPT-07` provenance gap: `clone_boxes` (`core/story_ast.py:942-963`) is test-only (zero production callers, protected per `DEC-20`); live provenance path is `insert_box` / `_records_from_snapshot` (`core/story_ast.py:679-710`) + `misora.py` callers where inserted boxes get fresh UIDs with current text registered as JP key. |
-| **MAP-026** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10250-10260, 15804-15831` | `_remap_locks_and_jp_keys` / `BoxStructuralDelta` undo/redo edge cases on lock and JP-key remapping. |
+| **MAP-025** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `core/undo_journal.py:BoxStructuralDelta.jp_keys`, `misora.py:MisoraApp.on_box_copy, on_box_paste, on_box_new, _apply_delta` | **RESOLVED:** Propagated immutable JP keys via parallel `_box_clipboard_jp_keys` and `BoxStructuralDelta.jp_keys` onto newly allocated `Record.uid`s on Paste-Insert and multi-cycle Cut/Undo/Redo without modifying `BoxSnapshot`; external clipboard, `on_box_new()`, and overflow caret pastes never register English text as JP keys. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`<PENDING_NEW_SUITE_PASS>`). |
+| **MAP-026** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp._remap_locks_and_jp_keys, on_apply_raw_commands, _apply_delta` | **RESOLVED:** Replaced ordinal-only remap with two-pass `_box_structural_signature` matching (Pass 1 exact signature across positions with `voice_cue` tie-breaker only on duplicates, leaving ambiguous buckets unregistered with warning; Pass 2 in-place structural-shell text edit; never fabricating `b.clean_text`), and non-destructive `BoxStructuralDelta.jp_keys` restoration across repeated Undo/Redo cycles. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`<PENDING_NEW_SUITE_PASS>`). |
 | **MAP-027** | P4 (test-only) | `SOURCE-OBSERVED` | `core/text_encoding.py:190-191` | **Test-only:** `write_atomic_encoded` branches on a test-mock attribute in production code (`Qwen4Max SCAN-010`). |
-| **MAP-028** | P3 | `SOURCE-OBSERVED` | `core/xunity_sync.py:168-182` | Cross-doc UID collision dismissed (monotonic UIDs); unregister-on-close/reload cache hygiene only. |
-| **MAP-029** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:9775-9786, 11433-11447` | `open_file` / paste-replace JP-key registration & stale `sync_manager` cache entry on replaced boxes. |
-| **MAP-030** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13787-13853` | `_build_xuat_batch_targets` / `_sync_modified_boxes_to_xuat` skips newly inserted/cloned boxes without original JP key silently. |
-| **MAP-031** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:11433-11560` | Paste-Replace / structural paste UID/JP-key edge cases. |
+| **MAP-028** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp.open_file, close_file, on_apply_raw_commands, on_box_cut, on_box_paste, _apply_delta` | **RESOLVED:** Enforced `sync_manager.unregister_jp_keys()` across `close_file()`, `open_file(reload_from_disk=True)` (via `_find_open_doc_key()` before new registration), `on_apply_raw_commands()`, `_apply_delta(DocumentRecordsDelta)`, `on_box_cut()`, `_apply_delta(BoxStructuralDelta)` delete branch, and `on_box_paste(mode="replace")`. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`<PENDING_NEW_SUITE_PASS>`). |
+| **MAP-029** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp.open_file, on_save, on_box_paste` | **RESOLVED:** Stopped `open_file()` cache-hit backfill from `b.clean_text`, gated `on_save()` fallback strictly on `_original_jp_by_uid is None`, and updated `on_box_paste(mode="replace")` to unregister `old_uid`, discard `old_uid` from `_modified_box_uids`, sync `open_documents`, and defer `sync_manager` writes until after `replace_box()` succeeds. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`<PENDING_NEW_SUITE_PASS>`). |
+| **MAP-030** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp.on_box_paste, on_box_new, _on_card_paste_caret, _build_xuat_batch_targets, _sync_modified_boxes_to_xuat, on_save` | **RESOLVED:** Synced `_modified_box_uids` (and `open_documents[open_k]["modified_box_uids"]`) before `_resync_box_indices_from_uids()` across Paste-Insert, `on_box_new()`, and `_on_card_paste_caret()`, and surfaced deduplicated `meta["ineligible_box_count"]` via `INFO` log and `on_save()` status suffix (`DEC-19` Option C1). Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`<PENDING_NEW_SUITE_PASS>`). |
+| **MAP-031** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp.on_box_paste, _apply_delta` | **RESOLVED:** Fixed `on_box_paste(mode="replace")` `old_uid` unregistration, `_modified_box_uids` cleanup, transactional rollback safety (`test_v15_s03::test_probe_5`), and Paste-Insert `open_documents` / `_modified_box_uids` sync. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`<PENDING_NEW_SUITE_PASS>`). |
 | **MAP-032** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_apply_delta, _restore_failed_undo_op, on_undo, on_redo` | **RESOLVED:** `_apply_delta()` returns `bool` on aborted target switch/bounds/missing-doc guards and `on_undo()`/`on_redo()` catch failures and restore `undo_journal` stack/revision cleanly. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-033** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xunity_sync.py:BatchSyncResult.scan_error_files, XUnitySyncManager.batch_sync, XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches` | **RESOLVED:** Updated `batch_sync`, `find_and_update`, and `preview_matches` to use `split_lines_preserve_eol()` and per-line EOL preservation (`write_atomic_encoded(..., newline=None)` on mixed-EOL files); added `BatchSyncResult.scan_error_files` to record unreadable/decode-failing files. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-034** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Replaced `decoded.text.split(nl)` in `execute_cleanup()` with `split_lines_preserve_eol()` and per-line EOL reassembly/encoding (`newline=None` on mixed-EOL files) for both `remove_line_break` and `keep_blank_line`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
@@ -182,7 +182,7 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:is_xuat_file_meaningfully_empty, execute_cleanup, delete_empty_xuat_files` | **RESOLVED:** Replaced `text.split(nl)` / `re.split` in both `Path` and `str` branches of `is_xuat_file_meaningfully_empty()` with `split_lines_preserve_eol()`, preventing false-empty detection on mixed-EOL files (`# comment\nJP=EN\r\n` -> `False`) while keeping `delete_empty_xuat_files()` confirmation-gated. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-038** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xuat_index.py:build_xuat_index, XuatIndex.lookup_candidates`, `misora.py:_poll_xuat_index_queue, ImportFromXUATDialog._populate_rows` | **RESOLVED (verification closure):** Confirmed UTF-8/UTF-16 LE/BE BOM stripping before line-1 key parsing, deterministic `str.casefold` walk + line-number duplicate precedence, `skipped_files` accounting (`files_scanned == len(files_indexed) + len(skipped_files)`), and UI surfacing of `Skipped: N`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`). |
 | **MAP-039** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:close_file, close_all_files, _reset_editor_to_empty_state` | **RESOLVED:** Handled missing-on-disk active and neighbor tabs cleanly in `close_file()`/`close_all_files()`, activating the next valid open tab or resetting cleanly via `_reset_editor_to_empty_state()`. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
-| **MAP-060** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13855-13874` (`13866`/`13868`) | **`_clearable_xuat_sets` ineligible/orphan clearing (`DEC-19` Option C1):** Lines `13866` and `13868` fold `ineligible_uids` / `ineligible_indices` into `clearable_uids` / `clearable_indices` without user feedback. Note (`CHANGELOG.md` L79, `### S11b2 (v1.4.12)`): `"Updated on_save() and _save_document_entry() to clear ONLY (succeeded | unmatched) | ineligible/orphan targets across _modified_boxes, _modified_box_uids, and entry[\"modified_box_uids\"] (fixing the premature entry[\"modified_box_uids\"] = set() clear before XUAT sync in _save_document_entry(), and fixing index-vs-UID mapping without swapped tuple unpacking)."` |
+| **MAP-060** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-09` `2026-12-02`) | `misora.py:MisoraApp._build_xuat_batch_targets, _clearable_xuat_sets, _sync_modified_boxes_to_xuat, on_save` | **RESOLVED (`DEC-19` Option C1):** Preserved `_clearable_xuat_sets()` clearing contract (`test_v15_s11b2`), added unified token-deduplicated `meta["ineligible_box_count"]` in `_build_xuat_batch_targets()`, emitted structured `INFO` log (preserving `"s ("` timing format) even when `targets == []`, added concise `on_save()` status suffix without mutating active status on inactive `_save_document_entry()`, and tightened Box 0 / empty-doc fallback in `on_save()`. Verified by `test_stab_w1_09_jpkey_provenance_xuat_clear` (`<PENDING_NEW_SUITE_PASS>`). |
 | **MAP-061** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_on_app_exit` | **RESOLVED:** Preserved exact `AGENTS.md §6` flush-failure exit abort control flow, added structured warning log on abort, and covered with regression probe. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-063** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xunity_sync.py:escape_xuat_value, BatchSyncTarget, XUnitySyncManager.batch_sync, XUnitySyncManager.preview_matches, XUnitySyncManager.find_and_update`, `misora.py:MisoraApp._build_xuat_batch_targets` | **RESOLVED:** Added backslash-parity newline/literal-`n` escaping in `escape_xuat_value()` compatible with `unescape_xuat_value()`, added optional `BatchSyncTarget.norm_key_stripped`, and aligned 2-tier normalization (`strip_ngui=False` Tier 1 first, `strip_ngui=True` Tier 2 fallback on miss) across `MisoraApp._build_xuat_batch_targets()` and `core/xunity_sync.py` via function-scope lazy import of `normalize_xuat_key` (preserving bidirectional circular-import safety). Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`). |
 | **MAP-064** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-04` `2026-12-01`) | `core/story_ast.py:escape_arg, unescape_arg, from_v2_text` | **RESOLVED:** Added collision-free `\e` empty-string sentinel in `escape_arg()`/`unescape_arg()`, switched `from_v2_text()` to strict ASCII line splitting (`\r\n`/`\n`/`\r`) with exact empty-line (`l == ""`) argument delimiter so empty strings, Unicode whitespace-only args, and `\x1c-\x1f` control chars round-trip losslessly while preserving DEF-01 binary `" "`. Verified by `test_stab_w1_04_v2_empty_and_inject_contract` (`7/7 PASS`). |
diff --git a/misora.py b/misora.py
index bf94073..599aaa6 100644
--- a/misora.py
+++ b/misora.py
@@ -9699,8 +9699,13 @@ class MisoraApp(tk.Tk):
 
         # Cache-hit switches do not need a disk load, but still flush the old
         # editor context after staging/target resolution succeeds.
-        if not reload_from_disk and file_path in self.open_documents:
-            entry = self.open_documents[file_path]
+        cache_k = (
+            self._find_open_doc_key(file_path)
+            if hasattr(self, "_find_open_doc_key")
+            else (file_path if file_path in self.open_documents else None)
+        )
+        if not reload_from_disk and cache_k is not None and cache_k in self.open_documents:
+            entry = self.open_documents[cache_k]
             staged = {
                 "kind": "cache",
                 "entry": entry,
@@ -9856,18 +9861,50 @@ class MisoraApp(tk.Tk):
                 staged_cache["modified_box_uids"] = set()
                 staged_cache["original_jp_by_uid"] = dict(self._original_jp_by_uid)
 
+        if staged["kind"] != "cache":
+            # Dispose prior UnityPy environment and prune prior caches BEFORE registering new JP keys (MAP-028 / MAP-029)
+            prior_k = (
+                self._find_open_doc_key(file_path)
+                if hasattr(self, "_find_open_doc_key")
+                else (file_path if file_path in self.open_documents else None)
+            )
+            if reload_from_disk and prior_k is not None and prior_k in self.open_documents:
+                prior_entry = self.open_documents.pop(prior_k)
+                if isinstance(prior_entry, dict):
+                    prior_doc = prior_entry.get("doc")
+                    prior_jp_uids = (
+                        list(prior_entry.get("original_jp_by_uid", {}).keys())
+                        if isinstance(prior_entry.get("original_jp_by_uid"), dict)
+                        else ()
+                    )
+                    if hasattr(self, "_prune_document_caches"):
+                        self._prune_document_caches(prior_k, prior_doc, extra_uids=prior_jp_uids)
+                    if prior_entry.get("env"):
+                        dispose_unity_env(prior_entry["env"])
+                    prior_entry.clear()
+
         if doc is not None and doc.boxes:
             self.current_box_idx = max(0, min(self.current_box_idx, len(doc.boxes) - 1))
             self._locked_boxes = {i for i, b in enumerate(doc.boxes) if _get_box_uid(b) in self._locked_box_uids}
             self._modified_boxes = {i for i, b in enumerate(doc.boxes) if _get_box_uid(b) in self._modified_box_uids}
             self._original_box_texts = {i: self._original_jp_by_uid.get(_get_box_uid(b), "") for i, b in enumerate(doc.boxes)}
-            for b in doc.boxes:
-                b_uid = _get_box_uid(b)
-                if b_uid is not None:
-                    if b_uid not in self._original_jp_by_uid:
-                        self._original_jp_by_uid[b_uid] = b.clean_text
-                    if hasattr(self, "sync_manager"):
-                        self.sync_manager.register_jp_key(b_uid, self._original_jp_by_uid[b_uid])
+            if staged["kind"] == "cache":
+                # Never backfill missing UIDs from b.clean_text on cache-hit tab switch (MAP-029)
+                if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                    for b in doc.boxes:
+                        b_uid = _get_box_uid(b)
+                        if b_uid is not None and b_uid in self._original_jp_by_uid:
+                            jp_txt = self._original_jp_by_uid[b_uid]
+                            if jp_txt:
+                                self.sync_manager.register_jp_key(b_uid, jp_txt)
+            else:
+                for b in doc.boxes:
+                    b_uid = _get_box_uid(b)
+                    if b_uid is not None:
+                        if b_uid not in self._original_jp_by_uid:
+                            self._original_jp_by_uid[b_uid] = b.clean_text
+                        if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                            self.sync_manager.register_jp_key(b_uid, self._original_jp_by_uid[b_uid])
         else:
             self.current_box_idx = 0
             self._locked_boxes = set()
@@ -9888,21 +9925,6 @@ class MisoraApp(tk.Tk):
             entry = staged["entry"]
             self.is_dirty = bool(entry.get("dirty", False))
         else:
-            # Dispose prior UnityPy environment and clear prior entry on reload (BUG-34 / BUG-03)
-            if reload_from_disk and file_path in self.open_documents:
-                prior_entry = self.open_documents.get(file_path)
-                if isinstance(prior_entry, dict):
-                    prior_doc = prior_entry.get("doc")
-                    prior_jp_uids = (
-                        prior_entry.get("original_jp_by_uid", {}).keys()
-                        if isinstance(prior_entry.get("original_jp_by_uid"), dict)
-                        else ()
-                    )
-                    if hasattr(self, "_prune_document_caches"):
-                        self._prune_document_caches(file_path, prior_doc, extra_uids=prior_jp_uids)
-                    if prior_entry.get("env"):
-                        dispose_unity_env(prior_entry["env"])
-                    prior_entry.clear()
             self.open_documents[file_path] = staged["cache"]
             # Q-08: Record immutable original Box 0 metadata snapshot after cache pruning
             meta_key = self._norm_meta_path_key(file_path)
@@ -10327,20 +10349,115 @@ class MisoraApp(tk.Tk):
     def _remap_locks_and_jp_keys(
         self,
         stable_locks: List[Tuple[int, str]],
-        old_jp_by_ordinal: Dict[int, str],
+        old_jp_by_ordinal: Dict[int, Optional[str]],
         old_clean_by_ordinal: Dict[int, str],
+        old_boxes: Optional[List[Any]] = None,
     ) -> None:
-        """Remap _original_jp_by_uid and _locked_box_uids via stable composite keys (CLAUDE-N02)."""
+        """Remap _original_jp_by_uid and _locked_box_uids via structural signature + stable keys (MAP-026)."""
         new_jp_by_uid: Dict[int, str] = {}
-        if self.current_doc and self.current_doc.boxes:
-            for i, box in enumerate(self.current_doc.boxes):
-                new_uid = _get_box_uid(box)
-                if new_uid is None:
-                    continue
-                if i in old_jp_by_ordinal and box.clean_text == old_clean_by_ordinal.get(i):
-                    new_jp_by_uid[new_uid] = old_jp_by_ordinal[i]
-                else:
-                    new_jp_by_uid[new_uid] = box.clean_text
+        new_boxes = list(self.current_doc.boxes) if (self.current_doc and self.current_doc.boxes) else []
+        prev_boxes = list(old_boxes) if old_boxes is not None else []
+
+        if new_boxes:
+            matched_old: Set[int] = set()
+            matched_new: Set[int] = set()
+            handled_new: Set[int] = set()
+
+            if prev_boxes:
+                old_buckets: Dict[Tuple[Any, ...], List[int]] = {}
+                for oi, ob in enumerate(prev_boxes):
+                    sig = self._box_structural_signature(ob)
+                    old_buckets.setdefault(sig, []).append(oi)
+
+                new_buckets: Dict[Tuple[Any, ...], List[int]] = {}
+                for ni, nb in enumerate(new_boxes):
+                    sig = self._box_structural_signature(nb)
+                    new_buckets.setdefault(sig, []).append(ni)
+
+                # Pass 1: Exact structural signature across any position (follows swaps, ignores voice_cue unless tie-breaking)
+                for sig, new_idxs in new_buckets.items():
+                    old_idxs = old_buckets.get(sig, [])
+                    if not old_idxs:
+                        continue
+                    if len(old_idxs) == 1 and len(new_idxs) == 1:
+                        oi = old_idxs[0]
+                        ni = new_idxs[0]
+                        matched_old.add(oi)
+                        matched_new.add(ni)
+                        handled_new.add(ni)
+                        n_uid = _get_box_uid(new_boxes[ni])
+                        jp_val = old_jp_by_ordinal.get(oi)
+                        if n_uid is not None and jp_val is not None:
+                            new_jp_by_uid[n_uid] = jp_val
+                    else:
+                        # Secondary voice_cue tie-breaker only when duplicate bucket size > 1
+                        vo_old: Dict[str, List[int]] = {}
+                        vo_new: Dict[str, List[int]] = {}
+                        for oi in old_idxs:
+                            vo_old.setdefault(str(getattr(prev_boxes[oi], "voice_cue", "") or ""), []).append(oi)
+                        for ni in new_idxs:
+                            vo_new.setdefault(str(getattr(new_boxes[ni], "voice_cue", "") or ""), []).append(ni)
+                        rem_old: List[int] = []
+                        rem_new: List[int] = []
+                        for ni in new_idxs:
+                            vc = str(getattr(new_boxes[ni], "voice_cue", "") or "")
+                            o_cand = vo_old.get(vc, [])
+                            n_cand = vo_new.get(vc, [])
+                            if len(o_cand) == 1 and len(n_cand) == 1:
+                                oi = o_cand[0]
+                                matched_old.add(oi)
+                                matched_new.add(ni)
+                                handled_new.add(ni)
+                                n_uid = _get_box_uid(new_boxes[ni])
+                                jp_val = old_jp_by_ordinal.get(oi)
+                                if n_uid is not None and jp_val is not None:
+                                    new_jp_by_uid[n_uid] = jp_val
+                            else:
+                                rem_new.append(ni)
+                        for oi in old_idxs:
+                            if oi not in matched_old:
+                                rem_old.append(oi)
+                        if rem_new and rem_old:
+                            cand_jps = {old_jp_by_ordinal.get(oi) for oi in rem_old}
+                            if len(cand_jps) == 1:
+                                only_jp = next(iter(cand_jps))
+                                for ni in rem_new:
+                                    n_uid = _get_box_uid(new_boxes[ni])
+                                    if n_uid is not None and only_jp is not None:
+                                        new_jp_by_uid[n_uid] = only_jp
+                            else:
+                                if getattr(self, "logger", None):
+                                    self.logger.warning(
+                                        "Raw Commands",
+                                        f"Left {len(rem_new)} ambiguous duplicate box(es) unregistered after Raw v2 remap.",
+                                    )
+                            matched_old.update(rem_old)
+                            handled_new.update(rem_new)
+
+                # Pass 2: In-place text-only edit when box count unchanged and structural shell matches
+                if len(new_boxes) == len(prev_boxes):
+                    def _box_shell(b: Any) -> Tuple[str, str, int, Tuple[int, ...]]:
+                        s = self._box_structural_signature(b)
+                        return (s[0], s[1], s[2], s[4])
+
+                    for ni, nb in enumerate(new_boxes):
+                        if ni in handled_new or ni in matched_old:
+                            continue
+                        ob = prev_boxes[ni]
+                        if _box_shell(nb) == _box_shell(ob):
+                            n_uid = _get_box_uid(nb)
+                            jp_val = old_jp_by_ordinal.get(ni)
+                            if n_uid is not None and jp_val is not None:
+                                new_jp_by_uid[n_uid] = jp_val
+            else:
+                for i, box in enumerate(new_boxes):
+                    n_uid = _get_box_uid(box)
+                    if n_uid is None:
+                        continue
+                    if i in old_jp_by_ordinal and box.clean_text == old_clean_by_ordinal.get(i):
+                        jp_val = old_jp_by_ordinal[i]
+                        if jp_val is not None:
+                            new_jp_by_uid[n_uid] = jp_val
 
         matched_uids, _unresolved = restore_stable_locks(self.current_doc, stable_locks, new_jp_by_uid)
         self._locked_box_uids = set(matched_uids)
@@ -10348,13 +10465,18 @@ class MisoraApp(tk.Tk):
 
         if hasattr(self, "sync_manager") and self.sync_manager is not None:
             for b_uid, jp_txt in new_jp_by_uid.items():
-                self.sync_manager.register_jp_key(b_uid, jp_txt)
+                if jp_txt:
+                    self.sync_manager.register_jp_key(b_uid, jp_txt)
 
         if self.current_file_path:
-            cur_p = Path(self.current_file_path).resolve()
-            if cur_p in self.open_documents:
-                self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
-                self.open_documents[cur_p]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
+            open_k = (
+                self._find_open_doc_key(self.current_file_path)
+                if hasattr(self, "_find_open_doc_key")
+                else Path(self.current_file_path).resolve()
+            )
+            if open_k and open_k in self.open_documents:
+                self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
+                self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
         self._resync_box_indices_from_uids()
 
     def on_apply_raw_commands(self) -> None:
@@ -10394,20 +10516,27 @@ class MisoraApp(tk.Tk):
         old_locked_uids = set(getattr(self, "_locked_box_uids", set()))
         old_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))
 
+        old_boxes_snap = list(self.current_doc.boxes)
+        old_box_uids = {_get_box_uid(b) for b in old_boxes_snap if _get_box_uid(b) is not None}
         stable_locks = get_document_stable_locks(self.current_doc, old_locked_uids, old_jp_by_uid)
         old_jp_by_ordinal = {
-            i: old_jp_by_uid.get(_get_box_uid(b), b.clean_text)
-            for i, b in enumerate(self.current_doc.boxes)
+            i: old_jp_by_uid.get(_get_box_uid(b))
+            for i, b in enumerate(old_boxes_snap)
         }
-        old_clean_by_ordinal = {i: b.clean_text for i, b in enumerate(self.current_doc.boxes)}
+        old_clean_by_ordinal = {i: b.clean_text for i, b in enumerate(old_boxes_snap)}
 
         # Mutate AST & rebuild Box projection
         self.current_doc.records = copy.deepcopy(candidate.records)
         self.current_doc.removed_records = set()
         self.current_doc._rebuild_boxes()
 
-        # Remap stable locks & immutable JP keys
-        self._remap_locks_and_jp_keys(stable_locks, old_jp_by_ordinal, old_clean_by_ordinal)
+        # Unregister outgoing UIDs and remap stable locks & immutable JP keys
+        new_box_uids = {_get_box_uid(b) for b in (self.current_doc.boxes or ()) if _get_box_uid(b) is not None}
+        outgoing_uids = (old_box_uids | set(old_jp_by_uid.keys())) - new_box_uids
+        if outgoing_uids and hasattr(self, "sync_manager") and self.sync_manager is not None:
+            if hasattr(self.sync_manager, "unregister_jp_keys"):
+                self.sync_manager.unregister_jp_keys(outgoing_uids)
+        self._remap_locks_and_jp_keys(stable_locks, old_jp_by_ordinal, old_clean_by_ordinal, old_boxes=old_boxes_snap)
 
         # Clamp cursor bounds safely
         if self.current_doc.boxes:
@@ -11224,13 +11353,23 @@ class MisoraApp(tk.Tk):
             kind="print" if cur_sp else "tag",
             seg_texts=[""],
         )
-        self.current_doc.insert_box(ins_idx, new_snap)
+        inserted_box = self.current_doc.insert_box(ins_idx, new_snap)
+        new_uid = _get_box_uid(inserted_box)
+        if not hasattr(self, "_modified_box_uids"):
+            self._modified_box_uids = set()
+        if new_uid is not None:
+            self._modified_box_uids.add(new_uid)
+        if self.current_file_path and hasattr(self, "open_documents"):
+            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
+            if open_k and open_k in self.open_documents:
+                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
         self.undo_journal.record(
             BoxStructuralDelta(
                 op_type="insert",
                 box_index=ins_idx,
                 snapshots=[new_snap],
                 file_path=str(self.current_file_path or ""),
+                jp_keys=[None],
             ),
             label="New Box"
         )
@@ -11266,6 +11405,11 @@ class MisoraApp(tk.Tk):
         )
 
         self._box_clipboard = [BoxSnapshot.from_box(self.current_doc.boxes[idx]) for idx in targets]
+        orig_jp_map = getattr(self, "_original_jp_by_uid", {}) or {}
+        self._box_clipboard_jp_keys = [
+            orig_jp_map.get(_get_box_uid(self.current_doc.boxes[idx]))
+            for idx in targets
+        ]
         self._box_clipboard_text = csif_str
         self.safe_clipboard_set(csif_str)
         self.show_toast(f"📋📦 Copied {len(targets)} box(es) (CSIF)")
@@ -11292,7 +11436,30 @@ class MisoraApp(tk.Tk):
         targets = unlocked_targets
         self._selected_boxes = set(targets)
         self.on_box_copy()
+        orig_jp_map = getattr(self, "_original_jp_by_uid", None)
+        deleted_uids = [_get_box_uid(self.current_doc.boxes[idx]) for idx in targets]
+        deleted_jp_keys = [
+            (orig_jp_map.get(uid) if isinstance(orig_jp_map, dict) else None)
+            for uid in deleted_uids
+        ]
         deleted_snapshots = self.current_doc.delete_boxes(targets)
+        for duid in deleted_uids:
+            if duid is not None:
+                if isinstance(orig_jp_map, dict):
+                    orig_jp_map.pop(duid, None)
+                if hasattr(self, "_modified_box_uids"):
+                    self._modified_box_uids.discard(duid)
+                if hasattr(self, "_locked_box_uids"):
+                    self._locked_box_uids.discard(duid)
+        if hasattr(self, "sync_manager") and self.sync_manager is not None and hasattr(self.sync_manager, "unregister_jp_keys"):
+            self.sync_manager.unregister_jp_keys(deleted_uids)
+        if self.current_file_path and hasattr(self, "open_documents"):
+            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
+            if open_k and open_k in self.open_documents:
+                if isinstance(orig_jp_map, dict):
+                    self.open_documents[open_k]["original_jp_by_uid"] = dict(orig_jp_map)
+                if hasattr(self, "_modified_box_uids"):
+                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
         self.undo_journal.record(
             BoxStructuralDelta(
                 op_type="delete",
@@ -11300,6 +11467,7 @@ class MisoraApp(tk.Tk):
                 snapshots=deleted_snapshots,
                 indices=list(targets),
                 file_path=str(self.current_file_path or ""),
+                jp_keys=deleted_jp_keys,
             ),
             label="Cut Box(es)"
         )
@@ -11495,10 +11663,17 @@ class MisoraApp(tk.Tk):
         if getattr(self, "_box_clipboard_text", None) != clip_text:
             self._box_clipboard = None
             self._box_clipboard_text = None
+            self._box_clipboard_jp_keys = None
 
         snaps_to_apply: List[BoxSnapshot] = []
+        clip_jp_keys: List[Optional[str]] = []
         if getattr(self, "_box_clipboard", None):
             snaps_to_apply = [self._clone_box_snapshot(snap) for snap in self._box_clipboard]
+            raw_clip_jp = getattr(self, "_box_clipboard_jp_keys", None)
+            if isinstance(raw_clip_jp, list) and len(raw_clip_jp) == len(snaps_to_apply):
+                clip_jp_keys = list(raw_clip_jp)
+            else:
+                clip_jp_keys = [None] * len(snaps_to_apply)
         elif clip_text.strip():
             try:
                 result = parse(clip_text)
@@ -11517,6 +11692,7 @@ class MisoraApp(tk.Tk):
                     )
                     for b in parsed_blocks
                 ]
+                clip_jp_keys = [None] * len(snaps_to_apply)
 
         if not snaps_to_apply:
             self.show_toast("Box clipboard is empty")
@@ -11552,11 +11728,25 @@ class MisoraApp(tk.Tk):
                 ins_idx = 0
             else:
                 ins_idx = self.current_box_idx + 1
+            if not hasattr(self, "_original_jp_by_uid") or self._original_jp_by_uid is None:
+                self._original_jp_by_uid = {}
+            if not hasattr(self, "_modified_box_uids"):
+                self._modified_box_uids = set()
+            inserted_jp_keys: List[Optional[str]] = []
             self.undo_journal.begin_batch(f"Paste {block_count} Box(es)")
             try:
                 for offset, snap in enumerate(snaps_to_apply):
                     target_idx = ins_idx + offset
-                    self.current_doc.insert_box(target_idx, snap)
+                    inserted_box = self.current_doc.insert_box(target_idx, snap)
+                    new_uid = _get_box_uid(inserted_box)
+                    jp_val = clip_jp_keys[offset] if offset < len(clip_jp_keys) else None
+                    inserted_jp_keys.append(jp_val)
+                    if new_uid is not None:
+                        self._modified_box_uids.add(new_uid)
+                        if jp_val:
+                            self._original_jp_by_uid[new_uid] = jp_val
+                            if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                                self.sync_manager.register_jp_key(new_uid, jp_val)
                     self._modified_boxes.add(target_idx)
 
                 self.undo_journal.record(
@@ -11565,11 +11755,17 @@ class MisoraApp(tk.Tk):
                         box_index=ins_idx,
                         snapshots=snaps_to_apply,
                         file_path=str(self.current_file_path or ""),
+                        jp_keys=inserted_jp_keys,
                     )
                 )
             finally:
                 self.undo_journal.end_batch()
 
+            if self.current_file_path and hasattr(self, "open_documents"):
+                open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
+                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
             self.is_box0_active = False
             self.current_box_idx = ins_idx + len(snaps_to_apply) - 1
             self._resync_box_indices_from_uids()
@@ -11629,6 +11825,7 @@ class MisoraApp(tk.Tk):
         backup_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))
         file_str = str(self.current_file_path or "")
         recorded_deltas: List[BoxSnapshotReplaceDelta] = []
+        pending_jp_ops: List[Tuple[Optional[int], Optional[int], str]] = []
 
         try:
             for t_idx, new_snap in staged_ops:
@@ -11638,10 +11835,10 @@ class MisoraApp(tk.Tk):
                 if old_uid in self._original_jp_by_uid:
                     jp_val = self._original_jp_by_uid.pop(old_uid)
                     self._original_jp_by_uid[new_uid] = jp_val
-                    if hasattr(self, "sync_manager") and self.sync_manager is not None:
-                        self.sync_manager.register_jp_key(new_uid, jp_val)
+                    pending_jp_ops.append((old_uid, new_uid, jp_val))
                 if not hasattr(self, "_modified_box_uids"):
                     self._modified_box_uids = set()
+                self._modified_box_uids.discard(old_uid)
                 self._modified_box_uids.add(new_uid)
                 recorded_deltas.append(
                     BoxSnapshotReplaceDelta(
@@ -11665,6 +11862,20 @@ class MisoraApp(tk.Tk):
             self.show_toast("Replace paste failed; document unchanged")
             return
 
+        if hasattr(self, "sync_manager") and self.sync_manager is not None and pending_jp_ops:
+            old_uids_to_unreg = [o for o, _n, _jp in pending_jp_ops if o is not None]
+            if old_uids_to_unreg and hasattr(self.sync_manager, "unregister_jp_keys"):
+                self.sync_manager.unregister_jp_keys(old_uids_to_unreg)
+            for _o, n_uid, jp_val in pending_jp_ops:
+                if n_uid is not None and jp_val:
+                    self.sync_manager.register_jp_key(n_uid, jp_val)
+
+        if self.current_file_path and hasattr(self, "open_documents"):
+            open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
+            if open_k and open_k in self.open_documents:
+                self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
+                self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
+
         self.undo_journal.begin_batch(f"Replace {len(recorded_deltas)} Box(es)")
         try:
             for delta in recorded_deltas:
@@ -11752,6 +11963,11 @@ class MisoraApp(tk.Tk):
                     )
                 )
                 self._modified_boxes.add(box_idx)
+                if not hasattr(self, "_modified_box_uids"):
+                    self._modified_box_uids = set()
+                b0_uid = _get_box_uid(self.current_doc.boxes[box_idx])
+                if b0_uid is not None:
+                    self._modified_box_uids.add(b0_uid)
                 mutated_count += 1
 
             for offset, chunk in enumerate(chunks[1:], start=1):
@@ -11777,17 +11993,28 @@ class MisoraApp(tk.Tk):
                         )
                     )
                     self._modified_boxes.add(target_idx)
+                    if not hasattr(self, "_modified_box_uids"):
+                        self._modified_box_uids = set()
+                    ob_uid = _get_box_uid(self.current_doc.boxes[target_idx])
+                    if ob_uid is not None:
+                        self._modified_box_uids.add(ob_uid)
                     mutated_count += 1
                 else:
                     new_text = (chunk + tail) if is_last else chunk
                     snap = BoxSnapshot(speaker="", voice_cue="", kind="tag", seg_texts=[new_text])
-                    self.current_doc.insert_box(target_idx, snap)
+                    inserted_box = self.current_doc.insert_box(target_idx, snap)
+                    ins_uid = _get_box_uid(inserted_box)
+                    if not hasattr(self, "_modified_box_uids"):
+                        self._modified_box_uids = set()
+                    if ins_uid is not None:
+                        self._modified_box_uids.add(ins_uid)
                     self.undo_journal.record(
                         BoxStructuralDelta(
                             op_type="insert",
                             box_index=target_idx,
                             snapshots=[snap],
                             file_path=str(self.current_file_path or ""),
+                            jp_keys=[None],
                         )
                     )
                     self._modified_boxes.add(target_idx)
@@ -11796,6 +12023,10 @@ class MisoraApp(tk.Tk):
             self.undo_journal.end_batch()
 
         if mutated_count > 0:
+            if self.current_file_path and hasattr(self, "open_documents") and hasattr(self, "_modified_box_uids"):
+                open_k = self._find_open_doc_key(self.current_file_path) if hasattr(self, "_find_open_doc_key") else Path(self.current_file_path).resolve()
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
             self._resync_box_indices_from_uids()
             self._mark_document_dirty(self.current_file_path)
             self._dirty_state_changed()
@@ -14062,13 +14293,16 @@ class MisoraApp(tk.Tk):
             "token_to_uid": {},
             "ineligible_indices": set(),
             "ineligible_uids": set(),
+            "ineligible_box_count": 0,
         }
+        ineligible_tokens: Set[str] = set()
         boxes = getattr(doc, "boxes", None) if doc else None
         for seq, item in enumerate(boxes_or_indices):
             if isinstance(item, int):
                 b_idx = item
                 if not boxes or not (0 <= b_idx < len(boxes)):
                     meta["ineligible_indices"].add(b_idx)
+                    ineligible_tokens.add(f"idx:{b_idx}")
                     continue
                 box_obj = boxes[b_idx]
             else:
@@ -14095,6 +14329,7 @@ class MisoraApp(tk.Tk):
                     meta["ineligible_indices"].add(b_idx)
                 if b_uid is not None:
                     meta["ineligible_uids"].add(b_uid)
+                ineligible_tokens.add(f"uid:{b_uid}" if b_uid is not None else (f"idx:{b_idx}" if b_idx >= 0 else f"pos:{seq}"))
                 continue
 
             token = f"uid:{b_uid}" if b_uid is not None else (f"idx:{b_idx}" if b_idx >= 0 else f"pos:{seq}")
@@ -14115,6 +14350,7 @@ class MisoraApp(tk.Tk):
                     norm_key_stripped=norm_stripped,
                 )
             )
+        meta["ineligible_box_count"] = len(ineligible_tokens)
         return targets, meta
 
     @staticmethod
@@ -14152,7 +14388,16 @@ class MisoraApp(tk.Tk):
         pre-write freshness check, and granular outcome reporting.
         """
         targets, meta = self._build_xuat_batch_targets(doc, boxes_or_indices, orig_jp_map)
-        if not self.var_sync_xuat.get() or not self.xuat_search_roots or not doc or not getattr(doc, "boxes", None) or not targets:
+        ineligible_count = int(meta.get("ineligible_box_count", 0) or 0)
+        if not self.var_sync_xuat.get() or not self.xuat_search_roots or not doc or not getattr(doc, "boxes", None):
+            return BatchSyncResult(), meta
+        if not targets:
+            if ineligible_count > 0:
+                self.logger.info(
+                    "XUAT Sync",
+                    f"Synced 0/0 box(es) across 0 XUAT file(s) in 0.000s (scanned 0 files, 0 lines); "
+                    f"skipped {ineligible_count} ineligible box(es) without JP key",
+                )
             return BatchSyncResult(), meta
 
         def _prompt_c1_batch(conflicts: List[BatchConflictItem]) -> bool:
@@ -14212,10 +14457,11 @@ class MisoraApp(tk.Tk):
                 f"Failed atomic write on XUAT file(s) and retained boxes for retry: {', '.join(result.io_failed_files)}",
             )
 
+        ineligible_suffix = f"; skipped {ineligible_count} ineligible box(es) without JP key" if ineligible_count > 0 else ""
         self.logger.info(
             "XUAT Sync",
             f"Synced {len(result.succeeded_tokens)}/{len(targets)} box(es) across {len(result.synced_files)} XUAT file(s) "
-            f"in {result.elapsed_seconds:.3f}s (scanned {result.files_scanned} files, {result.total_lines_scanned} lines)",
+            f"in {result.elapsed_seconds:.3f}s (scanned {result.files_scanned} files, {result.total_lines_scanned} lines){ineligible_suffix}",
         )
         return result, meta
 
@@ -14644,14 +14890,24 @@ class MisoraApp(tk.Tk):
 
             if self.var_sync_xuat.get() and self.xuat_search_roots:
                 try:
-                    if self.current_doc and getattr(self.current_doc, "boxes", None) and not getattr(self, "_original_jp_by_uid", None):
+                    if self.current_doc and getattr(self.current_doc, "boxes", None) and getattr(self, "_original_jp_by_uid", None) is None:
                         self._original_jp_by_uid = {
                             _get_box_uid(b): b.clean_text for b in self.current_doc.boxes if _get_box_uid(b) is not None
                         }
                         for b_uid, jp in self._original_jp_by_uid.items():
                             self.sync_manager.register_jp_key(b_uid, jp)
 
-                    boxes_to_sync = sorted(self._modified_boxes) if self._modified_boxes else [self.current_box_idx]
+                    if self._modified_boxes:
+                        boxes_to_sync = sorted(self._modified_boxes)
+                    elif (
+                        self.current_doc
+                        and getattr(self.current_doc, "boxes", None)
+                        and not getattr(self, "is_box0_active", False)
+                        and 0 <= self.current_box_idx < len(self.current_doc.boxes)
+                    ):
+                        boxes_to_sync = [self.current_box_idx]
+                    else:
+                        boxes_to_sync = []
                     result, meta = self._sync_modified_boxes_to_xuat(
                         doc=self.current_doc,
                         boxes_or_indices=boxes_to_sync,
@@ -14666,6 +14922,11 @@ class MisoraApp(tk.Tk):
                     clearable_uids, clearable_indices, failed_tokens = self._clearable_xuat_sets(result, meta)
                     if failed_tokens:
                         self.lbl_status.config(text=self.lbl_status.cget("text") + f" | (XUAT retained {len(failed_tokens)} box(es))")
+                    ineligible_count = int(meta.get("ineligible_box_count", 0) or 0)
+                    if ineligible_count > 0 and hasattr(self, "lbl_status") and self.lbl_status.winfo_exists():
+                        self.lbl_status.config(
+                            text=self.lbl_status.cget("text") + f" | (XUAT skipped {ineligible_count} box(es) without JP key)"
+                        )
 
                     self._modified_boxes -= clearable_indices
                     if hasattr(self, "_modified_box_uids"):
@@ -16944,6 +17205,8 @@ class MisoraApp(tk.Tk):
             self._exit_raw_edit_mode(refresh=False)
             if not self.current_doc:
                 return False
+            prev_box_uids = {_get_box_uid(b) for b in (self.current_doc.boxes or ()) if _get_box_uid(b) is not None}
+            prev_jp_uids = set(getattr(self, "_original_jp_by_uid", {}) or ())
             target_recs = delta.old_records if reverse else delta.new_records
             target_removed = delta.old_removed_records if reverse else delta.new_removed_records
             self.current_doc.records = copy.deepcopy(target_recs)
@@ -16952,9 +17215,14 @@ class MisoraApp(tk.Tk):
 
             self._locked_box_uids = set(delta.old_locked_uids if reverse else delta.new_locked_uids)
             self._original_jp_by_uid = dict(delta.old_jp_by_uid if reverse else delta.new_jp_by_uid)
+            new_box_uids = {_get_box_uid(b) for b in (self.current_doc.boxes or ()) if _get_box_uid(b) is not None}
+            outgoing_uids = (prev_box_uids | prev_jp_uids) - (new_box_uids | set(self._original_jp_by_uid.keys()))
             if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                if outgoing_uids and hasattr(self.sync_manager, "unregister_jp_keys"):
+                    self.sync_manager.unregister_jp_keys(outgoing_uids)
                 for b_uid, jp_txt in self._original_jp_by_uid.items():
-                    self.sync_manager.register_jp_key(b_uid, jp_txt)
+                    if jp_txt:
+                        self.sync_manager.register_jp_key(b_uid, jp_txt)
             target_p = target_file or self.current_file_path
             if target_p and hasattr(self, "open_documents"):
                 open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
@@ -17020,23 +17288,62 @@ class MisoraApp(tk.Tk):
                 return False
             is_insert = (delta.op_type == "insert") if not reverse else (delta.op_type != "insert")
             indices = getattr(delta, "indices", None)
+            delta_jp_keys = getattr(delta, "jp_keys", None)
+            if not hasattr(self, "_original_jp_by_uid") or self._original_jp_by_uid is None:
+                self._original_jp_by_uid = {}
+            if not hasattr(self, "_modified_box_uids"):
+                self._modified_box_uids = set()
             if is_insert:
                 if indices is not None and len(indices) == len(delta.snapshots):
-                    for idx, snap in zip(indices, delta.snapshots):
-                        self.current_doc.insert_box(idx, snap)
+                    iter_pairs = list(zip(indices, delta.snapshots))
                     self.current_box_idx = indices[0] if indices else delta.box_index
                 else:
-                    for offset, snap in enumerate(delta.snapshots):
-                        self.current_doc.insert_box(delta.box_index + offset, snap)
+                    iter_pairs = [(delta.box_index + offset, snap) for offset, snap in enumerate(delta.snapshots)]
                     self.current_box_idx = delta.box_index
+                for offset, (idx, snap) in enumerate(iter_pairs):
+                    inserted_box = self.current_doc.insert_box(idx, snap)
+                    new_uid = _get_box_uid(inserted_box)
+                    jp_val = (
+                        delta_jp_keys[offset]
+                        if isinstance(delta_jp_keys, list) and offset < len(delta_jp_keys)
+                        else None
+                    )
+                    if new_uid is not None:
+                        self._modified_box_uids.add(new_uid)
+                        if jp_val:
+                            self._original_jp_by_uid[new_uid] = jp_val
+                            if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                                self.sync_manager.register_jp_key(new_uid, jp_val)
             else:
                 if indices is not None:
                     delete_indices = list(indices)
                 else:
                     delete_indices = list(range(delta.box_index, delta.box_index + len(delta.snapshots)))
+                deleted_uids = [
+                    _get_box_uid(self.current_doc.boxes[i])
+                    for i in delete_indices
+                    if 0 <= i < len(self.current_doc.boxes)
+                ]
                 self.current_doc.delete_boxes(delete_indices)
+                for duid in deleted_uids:
+                    if duid is not None:
+                        self._original_jp_by_uid.pop(duid, None)
+                        self._modified_box_uids.discard(duid)
+                        if hasattr(self, "_locked_box_uids"):
+                            self._locked_box_uids.discard(duid)
+                if deleted_uids and hasattr(self, "sync_manager") and self.sync_manager is not None:
+                    if hasattr(self.sync_manager, "unregister_jp_keys"):
+                        self.sync_manager.unregister_jp_keys(deleted_uids)
                 target_box = indices[0] if indices else delta.box_index
                 self.current_box_idx = max(0, min(target_box, len(self.current_doc.boxes) - 1))
+            target_p = target_file or self.current_file_path
+            if target_p and hasattr(self, "open_documents"):
+                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
+                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
+                    if hasattr(self, "_locked_box_uids"):
+                        self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
             self._resync_box_indices_from_uids()
             self._mark_document_dirty(target_file or self.current_file_path)
             if refresh_ui:
diff --git a/tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py b/tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py
new file mode 100644
index 0000000..4005f1e
--- /dev/null
+++ b/tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py
@@ -0,0 +1,490 @@
+import tempfile
+import unittest
+from pathlib import Path
+from types import SimpleNamespace
+from unittest.mock import patch
+
+import misora
+from core.story_ast import BoxSnapshot, Record, StoryDocument
+from core.undo_journal import BoxStructuralDelta, DocumentRecordsDelta, MasterUndoJournal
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
+        if key == "text":
+            return self._text
+        return ""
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
+    def cget(self, _key):
+        return "normal"
+
+    def tag_ranges(self, _tag):
+        return ()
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
+class TestStabW109JpKeyProvenanceXuatClear(unittest.TestCase):
+    """Zero-GDI tests for STAB-W1-09 (MAP-025/026/028/029/030/031/060)."""
+
+    def setUp(self):
+        self.tmp = tempfile.TemporaryDirectory()
+        self.tmp_dir = Path(self.tmp.name)
+
+    def tearDown(self):
+        self.tmp.cleanup()
+
+    def _make_app(self) -> misora.MisoraApp:
+        app = misora.MisoraApp.__new__(misora.MisoraApp)
+        app.tk = SimpleNamespace()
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
+        app._box_clipboard = None
+        app._box_clipboard_text = None
+        app._box_clipboard_jp_keys = None
+        app._clipboard_text = ""
+        app.var_sync_xuat = _DummyVar(False)
+        app.var_continuous_view = _DummyVar(False)
+        app.var_preview_compiled = _DummyVar(False)
+        app.speaker_var = _DummyVar("")
+        app.xuat_search_roots = []
+        app.lbl_status = _DummyLabel("Ready")
+        app.txt_dialogue = _DummyText("")
+        app.txt_continuous = _DummyText("")
+        app.txt_raw = _DummyText("")
+        app.title = lambda *_a, **_kw: None
+        app.show_toast = lambda *_a, **_kw: None
+        app.set_status = lambda msg, **_kw: app.lbl_status.config(text=msg)
+        app._flush_active_widget = lambda: True
+        app._flush_quick_edit_session = lambda: None
+        app._commit_widget_edit = lambda: None
+        app._exit_raw_edit_mode = lambda **_kw: None
+        app._cancel_mtl_all_batch = lambda: None
+        app._update_views = lambda: None
+        app._sync_clean_view_to_current_box = lambda: None
+        app._dirty_state_changed = lambda: None
+        app._refresh_opened_files_list = lambda: None
+        app._get_backup_dir = lambda: None
+        app._handle_stale_disk_diverged_before_save = lambda *_a, **_kw: (True, False)
+        app._record_saved_checkpoint = lambda *_a, **_kw: None
+        app.safe_clipboard_set = lambda text: setattr(app, "_clipboard_text", text)
+        app.safe_clipboard_get = lambda: app._clipboard_text
+        return app
+
+    def _write_v2(self, name: str, records) -> Path:
+        doc = StoryDocument(records)
+        p = self.tmp_dir / name
+        p.write_text(doc.to_v2_text(), encoding="utf-8")
+        return p
+
+    def test_01_internal_copy_paste_insert_provenance_and_caret_modified_uids(self):
+        app = self._make_app()
+        p = self._write_v2("s01.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "日本語A"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "日本語B"]),
+        ])
+        app.open_file(p)
+        u0 = misora._get_box_uid(app.current_doc.boxes[0])
+        app.current_doc.inject_box(0, "Pecorine", "English A")
+        app.current_box_idx = 0
+        app._selected_boxes = {0}
+        app.on_box_copy()
+
+        # Paste Insert after box 1
+        app._selected_boxes = set()
+        app.current_box_idx = 1
+        app.on_box_paste(confirm=False, mode="insert")
+        self.assertEqual(len(app.current_doc.boxes), 3)
+        pasted_uid = misora._get_box_uid(app.current_doc.boxes[2])
+        self.assertNotEqual(pasted_uid, u0)
+        self.assertEqual(app._original_jp_by_uid.get(pasted_uid), "日本語A")
+        self.assertEqual(app.sync_manager.get_jp_key(pasted_uid), "日本語A")
+        self.assertEqual(app.open_documents[p.resolve()]["original_jp_by_uid"].get(pasted_uid), "日本語A")
+        self.assertIn(pasted_uid, app._modified_box_uids)
+        self.assertIn(2, app._modified_boxes)
+
+        # on_box_new adds to _modified_box_uids without registering JP key
+        app.current_box_idx = 2
+        app.on_box_new()
+        new_uid = misora._get_box_uid(app.current_doc.boxes[3])
+        self.assertIn(new_uid, app._modified_box_uids)
+        self.assertNotIn(new_uid, app._original_jp_by_uid)
+        self.assertFalse(app.sync_manager.has_jp_key(new_uid))
+
+        # _on_card_paste_caret overflow adds both mutated & overflow UIDs without JP key
+        app._clipboard_text = "Part1\n\n\nOverflowPart"
+        txt = _DummyText("Base")
+        app._on_card_paste_caret(3, txt)
+        self.assertEqual(len(app.current_doc.boxes), 5)
+        ov_uid = misora._get_box_uid(app.current_doc.boxes[4])
+        self.assertIn(ov_uid, app._modified_box_uids)
+        self.assertFalse(app.sync_manager.has_jp_key(ov_uid))
+
+    def test_02_multicycle_cut_undo_redo_undo_provenance_and_unregister(self):
+        app = self._make_app()
+        p = self._write_v2("s02.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "元セリフ1"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "元セリフ2"]),
+        ])
+        app.open_file(p)
+        u0 = misora._get_box_uid(app.current_doc.boxes[0])
+        app.current_doc.inject_box(0, "Pecorine", "Translated 1")
+        app._modified_box_uids.add(u0)
+        app._selected_boxes = {0}
+        app.on_box_cut()
+
+        self.assertEqual(len(app.current_doc.boxes), 1)
+        self.assertNotIn(u0, app._original_jp_by_uid)
+        self.assertNotIn(u0, app._modified_box_uids)
+        self.assertFalse(app.sync_manager.has_jp_key(u0))
+
+        # Cycle 1 Undo
+        app.on_undo()
+        self.assertEqual(len(app.current_doc.boxes), 2)
+        u_undo1 = misora._get_box_uid(app.current_doc.boxes[0])
+        self.assertEqual(app._original_jp_by_uid.get(u_undo1), "元セリフ1")
+        self.assertEqual(app.sync_manager.get_jp_key(u_undo1), "元セリフ1")
+
+        # Cycle 1 Redo
+        app.on_redo()
+        self.assertEqual(len(app.current_doc.boxes), 1)
+        self.assertNotIn(u_undo1, app._original_jp_by_uid)
+        self.assertFalse(app.sync_manager.has_jp_key(u_undo1))
+
+        # Cycle 2 Undo
+        app.on_undo()
+        self.assertEqual(len(app.current_doc.boxes), 2)
+        u_undo2 = misora._get_box_uid(app.current_doc.boxes[0])
+        self.assertEqual(app._original_jp_by_uid.get(u_undo2), "元セリフ1")
+        self.assertEqual(app.sync_manager.get_jp_key(u_undo2), "元セリフ1")
+
+    def test_03_antipoisoning_external_clipboard_cache_hit_and_empty_save(self):
+        app = self._make_app()
+        p1 = self._write_v2("s03a.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "日本語1"]),
+        ])
+        p2 = self._write_v2("s03b.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "日本語2"]),
+        ])
+        app.open_file(p1)
+        app.on_box_new()
+        app.current_doc.inject_box(1, "Pecorine", "BrandNewEnglish")
+        new_uid = misora._get_box_uid(app.current_doc.boxes[1])
+
+        # External clipboard paste must NOT register English text as JP key
+        app._clipboard_text = "@@Pecorine\nExternalEnglish\n"
+        app.current_box_idx = 1
+        app.on_box_paste(confirm=False, mode="insert")
+        ext_uid = misora._get_box_uid(app.current_doc.boxes[2])
+        self.assertNotIn(ext_uid, app._original_jp_by_uid)
+        self.assertFalse(app.sync_manager.has_jp_key(ext_uid))
+
+        # Tab switch away & cache-hit back must NOT backfill missing UIDs
+        app.open_file(p2)
+        app.open_file(p1)
+        self.assertNotIn(new_uid, app._original_jp_by_uid)
+        self.assertNotIn(ext_uid, app._original_jp_by_uid)
+        self.assertFalse(app.sync_manager.has_jp_key(new_uid))
+        self.assertFalse(app.sync_manager.has_jp_key(ext_uid))
+
+        # on_save with intentionally empty _original_jp_by_uid == {} must NOT poison
+        xuat_dir = self.tmp_dir / "Translation" / "en" / "Text"
+        xuat_dir.mkdir(parents=True, exist_ok=True)
+        app.var_sync_xuat.set(True)
+        app.xuat_search_roots = [xuat_dir]
+        app._original_jp_by_uid = {}
+        app.sync_manager.clear_jp_keys()
+        self.assertTrue(app.on_save())
+        self.assertEqual(app._original_jp_by_uid, {})
+        self.assertEqual(app.sync_manager.jp_source_cache, {})
+
+    def test_04_paste_replace_provenance_unregister_and_rollback_safety(self):
+        app = self._make_app()
+        p = self._write_v2("s04.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "JP_SRC"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "JP_DEST1"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["Kyaru", "JP_DEST2"]),
+        ])
+        app.open_file(p)
+        dest1_old_uid = misora._get_box_uid(app.current_doc.boxes[1])
+        app._modified_box_uids.add(dest1_old_uid)
+        app._selected_boxes = {0}
+        app.on_box_copy()
+
+        # Replace box 1: must preserve destination slot's JP_DEST1, unregister old_uid, discard old_uid from _modified_box_uids
+        app._selected_boxes = {1}
+        app.on_box_paste(confirm=False, mode="replace")
+        dest1_new_uid = misora._get_box_uid(app.current_doc.boxes[1])
+        self.assertEqual(app._original_jp_by_uid.get(dest1_new_uid), "JP_DEST1")
+        self.assertNotIn(dest1_old_uid, app._original_jp_by_uid)
+        self.assertFalse(app.sync_manager.has_jp_key(dest1_old_uid))
+        self.assertEqual(app.sync_manager.get_jp_key(dest1_new_uid), "JP_DEST1")
+        self.assertNotIn(dest1_old_uid, app._modified_box_uids)
+        self.assertIn(dest1_new_uid, app._modified_box_uids)
+        self.assertEqual(app.open_documents[p.resolve()]["original_jp_by_uid"].get(dest1_new_uid), "JP_DEST1")
+
+        # Mid-batch failure must leave sync_manager untouched
+        dest2_uid = misora._get_box_uid(app.current_doc.boxes[2])
+        snap1 = BoxSnapshot(speaker="A", voice_cue="", kind="print", seg_texts=["R1"])
+        snap2 = BoxSnapshot(speaker="B", voice_cue="", kind="print", seg_texts=["R2"])
+        app._box_clipboard = [snap1, snap2]
+        app._box_clipboard_text = "MOCK"
+        app._clipboard_text = "MOCK"
+        app._selected_boxes = {1, 2}
+        orig_replace = app.current_doc.replace_box
+        calls = {"n": 0}
+
+        def _boom(idx, snap):
+            calls["n"] += 1
+            if calls["n"] == 2:
+                raise RuntimeError("boom")
+            return orig_replace(idx, snap)
+
+        with patch.object(app.current_doc, "replace_box", side_effect=_boom):
+            app.on_box_paste(confirm=False, mode="replace")
+
+        self.assertTrue(app.sync_manager.has_jp_key(dest1_new_uid))
+        self.assertTrue(app.sync_manager.has_jp_key(dest2_uid))
+        self.assertEqual(app._original_jp_by_uid.get(dest1_new_uid), "JP_DEST1")
+        self.assertEqual(app._original_jp_by_uid.get(dest2_uid), "JP_DEST2")
+
+    def test_05_raw_v2_structural_signature_remap_and_s19_compat(self):
+        app = self._make_app()
+        p = self._write_v2("s05.v2.txt", [
+            Record(cmd_id=9, cmd_name="voice", args=["vo_old_001"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "{playername}さん、100点！"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "JP_B"]),
+        ])
+        app.open_file(p)
+        u0 = misora._get_box_uid(app.current_doc.boxes[0])
+        u1 = misora._get_box_uid(app.current_doc.boxes[1])
+        app._locked_box_uids.add(u0)
+        app.current_doc.inject_box(0, "Pecorine", "Translated A")
+        app._resync_box_indices_from_uids()
+
+        # Swap [Box A, Box B] -> [Box B, Box A] and edit vo_old_001 -> vo_new_999
+        swapped_doc = StoryDocument([
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "JP_B"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=9, cmd_name="voice", args=["vo_new_999"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Translated A"]),
+        ])
+        app.txt_raw = _DummyText(swapped_doc.to_v2_text())
+        with patch.object(misora.messagebox, "askyesno", return_value=True):
+            app.on_apply_raw_commands()
+
+        new_b0_uid = misora._get_box_uid(app.current_doc.boxes[0])
+        new_b1_uid = misora._get_box_uid(app.current_doc.boxes[1])
+        self.assertEqual(app._original_jp_by_uid.get(new_b0_uid), "JP_B")
+        self.assertEqual(app._original_jp_by_uid.get(new_b1_uid), "{playername}さん、100点！")
+        self.assertFalse(app.sync_manager.has_jp_key(u0))
+        self.assertFalse(app.sync_manager.has_jp_key(u1))
+
+        # S19 compat: voice-cue edit at same ordinal preserves Lock + JP key; in-place text edit preserves JP key
+        app._locked_box_uids.add(new_b0_uid)
+        s19_doc = StoryDocument([
+            Record(cmd_id=9, cmd_name="voice", args=["vo_s19_new"]),
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "JP_B"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=9, cmd_name="voice", args=["vo_new_999"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Edited In-Place A"]),
+        ])
+        app.txt_raw = _DummyText(s19_doc.to_v2_text())
+        with patch.object(misora.messagebox, "askyesno", return_value=True):
+            app.on_apply_raw_commands()
+        s19_b0_uid = misora._get_box_uid(app.current_doc.boxes[0])
+        s19_b1_uid = misora._get_box_uid(app.current_doc.boxes[1])
+        self.assertIn(s19_b0_uid, app._locked_box_uids)
+        self.assertEqual(app._original_jp_by_uid.get(s19_b0_uid), "JP_B")
+        self.assertEqual(app._original_jp_by_uid.get(s19_b1_uid), "{playername}さん、100点！")
+
+        # Ambiguous duplicate swap: two identical signatures with different old_jp must stay unregistered + warn
+        app2 = self._make_app()
+        p2 = self._write_v2("s05_dup.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "SameEN"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "SameEN"]),
+        ])
+        app2.open_file(p2)
+        du0 = misora._get_box_uid(app2.current_doc.boxes[0])
+        du1 = misora._get_box_uid(app2.current_doc.boxes[1])
+        app2._original_jp_by_uid = {du0: "JP_DUP_1", du1: "JP_DUP_2"}
+        app2.txt_raw = _DummyText(app2.current_doc.to_v2_text())
+        with patch.object(misora.messagebox, "askyesno", return_value=True):
+            app2.on_apply_raw_commands()
+        self.assertEqual(app2._original_jp_by_uid, {})
+        self.assertTrue(any("ambiguous duplicate" in msg for _c, msg in app2.logger.warnings))
+
+    def test_06_unregister_hygiene_all_paths(self):
+        app = self._make_app()
+        p1 = self._write_v2("s06a.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "DOC1_JP"]),
+        ])
+        p2 = self._write_v2("s06b.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "DOC2_JP"]),
+        ])
+        app.open_file(p1)
+        u1 = misora._get_box_uid(app.current_doc.boxes[0])
+        app.open_file(p2)
+        u2 = misora._get_box_uid(app.current_doc.boxes[0])
+
+        # close_file unregisters p1's UID without touching p2's UID
+        self.assertTrue(app.close_file(p1))
+        self.assertFalse(app.sync_manager.has_jp_key(u1))
+        self.assertTrue(app.sync_manager.has_jp_key(u2))
+
+        # reload_from_disk with Windows case-variant key prunes old UID and avoids duplicate key
+        alt_p2 = Path(str(p2).upper())
+        app.open_file(alt_p2, reload_from_disk=True)
+        u2_reloaded = misora._get_box_uid(app.current_doc.boxes[0])
+        self.assertFalse(app.sync_manager.has_jp_key(u2))
+        self.assertTrue(app.sync_manager.has_jp_key(u2_reloaded))
+        self.assertEqual(len(app.open_documents), 1)
+
+        # DocumentRecordsDelta undo unregisters outgoing UID
+        old_recs = list(app.current_doc.records)
+        new_doc = StoryDocument([Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "NEW_JP"])])
+        new_uid = misora._get_box_uid(new_doc.boxes[0])
+        delta = DocumentRecordsDelta(
+            file_path=str(app.current_file_path),
+            old_records=old_recs,
+            new_records=list(new_doc.records),
+            old_removed_records=set(),
+            new_removed_records=set(),
+            old_box_idx=0,
+            new_box_idx=0,
+            old_is_box0=False,
+            new_is_box0=False,
+            old_locked_uids=set(),
+            new_locked_uids=set(),
+            old_jp_by_uid={u2_reloaded: "DOC2_JP"},
+            new_jp_by_uid={new_uid: "NEW_JP"},
+        )
+        app._apply_delta(delta, reverse=False, refresh_ui=False)
+        self.assertFalse(app.sync_manager.has_jp_key(u2_reloaded))
+        self.assertTrue(app.sync_manager.has_jp_key(new_uid))
+
+    def test_07_map060_deduped_ineligible_notice_and_box0_guard(self):
+        app = self._make_app()
+        xuat_dir = self.tmp_dir / "Translation" / "en" / "Text"
+        xuat_dir.mkdir(parents=True, exist_ok=True)
+        p = self._write_v2("s07.v2.txt", [
+            Record(cmd_id=0, cmd_name="title", args=["Ep 1"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "JP_1"]),
+        ])
+        app.open_file(p)
+        app.var_sync_xuat.set(True)
+        app.xuat_search_roots = [xuat_dir]
+
+        # Box 0 active with no _modified_boxes must NOT emit false "skipped" notice
+        app.is_box0_active = True
+        app._modified_boxes = set()
+        app._on_box0_metadata_edited = lambda: None
+        self.assertTrue(app.on_save())
+        self.assertNotIn("skipped", app.lbl_status.cget("text"))
+
+        # Ineligible newly created box (no JP key) -> targets==[] but INFO log + status suffix emitted
+        app.is_box0_active = False
+        app.on_box_new()
+        app.logger.infos.clear()
+        self.assertTrue(app.on_save())
+        self.assertIn("XUAT skipped 1 box(es) without JP key", app.lbl_status.cget("text"))
+        self.assertTrue(any("in 0.000s (scanned" in msg and "skipped 1 ineligible box(es)" in msg for _c, msg in app.logger.infos))
+
+        # Inactive doc save logs INFO without overwriting active lbl_status
+        p2 = self._write_v2("s07b.v2.txt", [
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "JP_2"]),
+        ])
+        app.open_file(p2)
+        app.on_box_new()
+        p2_new_uid = misora._get_box_uid(app.current_doc.boxes[1])
+        app.open_file(p)  # switch away so p2 is inactive
+        app.lbl_status.config(text="ActiveTabStatus")
+        app.logger.infos.clear()
+        p2_entry = app.open_documents[app._find_open_doc_key(p2)]
+        p2_entry["modified_box_uids"] = {p2_new_uid}
+        self.assertTrue(app._save_document_entry(p2))
+        self.assertEqual(app.lbl_status.cget("text"), "ActiveTabStatus")
+        self.assertTrue(any("skipped 1 ineligible box(es)" in msg for _c, msg in app.logger.infos))
```

---

## 5. Sandbox Pre-Validation & Post-Proceed Execution Gate

### Sandbox Pre-Validation Results (`%TEMP%\misora_w1_09_sandbox`, cleaned up after verification)
- `git -C D:\Misora-Editor apply --check`: **EXIT 0**
- BOM-safe `utf-8-sig` `compile(..., 'exec')` with `-W error::SyntaxWarning` on `__init__.py`, `core/undo_journal.py`, `misora.py`, `tests/test_stab_w1_09_jpkey_provenance_xuat_clear.py`: **COMPILE_OK**
- New zero-GDI suite (`tests.test_stab_w1_09_jpkey_provenance_xuat_clear`, 0 Tk roots / 0 GDI handles): **Ran 7 tests in 0.038s — OK**
- Full 8-suite targeted regression gate (`test_stab_w1_09_jpkey_provenance_xuat_clear`, `test_p3_s07_undo_locks_raw`, `test_p3_s10_xuat_integrity`, `test_p3_s19_raw_commands_edit`, `test_v15_s03_all_script_preview_paste`, `test_v15_s09_core_fixes_54d`, `test_v15_s11b_scanner_save_preview`, `test_v15_s11b2_xuat_batch_sync`): **Ran 55 tests in 92.933s — OK**

### Post-Proceed Execution Gates (On `D:\Misora-Editor`)
1. Apply Commit 1 allowlist edits (`8` files) preserving native EOLs (`bare_CR == 0`).
2. Run targeted 8-suite regression gate via `py -3.12 -B -m unittest ...`.
3. Run `1x` monolithic `py -3.12 -B -m unittest discover -s tests` redirected to `%TEMP%\w1_09_discover.log` (and standalone `tests.test_v15_s11e_polish_splash_menu_tooltips` if Windows GDI ceiling hits).
4. Resolve all `<PENDING_*>` placeholders in `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, and `CHANGELOG.md` with exact observed counts, then commit Commit 1 (`1.4.15.12`).
5. Step 2 (NO version bump): Run `py -3.12 -B tools/generate_symbol_index.py` and `py -3.12 -B tools/generate_symbol_index.py --check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.

---

## 6. Hash-Verified File-Scoped Rollback

Pinned strictly to baseline SHA `fd1d34d23f37bf05682d20574bf1c0a0dccbd0e3` (NO `HEAD`, NO `git reset --hard`, NO `git clean`):

```powershell
$ErrorActionPreference = 'Stop'
cd D:\Misora-Editor
$BASE_SHA = "fd1d34d23f37bf05682d20574bf1c0a0dccbd0e3"
$CREATED_BY_STAB_W1_09 = "tests\test_stab_w1_09_jpkey_provenance_xuat_clear.py"
$EXPECTED_NEW_TEST_SHA256 = "<RECORD_SHA256_AFTER_CREATION>"

$MODIFIED_FILES = @(
    "__init__.py",
    "core/undo_journal.py",
    "misora.py",
    "AGENTS.md",
    "PROJECT_STATE.md",
    "docs/project/OPEN_ISSUES.md",
    "CHANGELOG.md",
    "docs/architecture/MISORA_SYMBOL_INDEX.md"
)

if (Test-Path $CREATED_BY_STAB_W1_09 -PathType Leaf) {
    $actualSha = (Get-FileHash -Algorithm SHA256 -Path $CREATED_BY_STAB_W1_09).Hash.ToLowerInvariant()
    if ($actualSha -ne $EXPECTED_NEW_TEST_SHA256.ToLowerInvariant()) {
        throw "Refusing to remove $CREATED_BY_STAB_W1_09: SHA-256 mismatch ($actualSha != $EXPECTED_NEW_TEST_SHA256)"
    }
    Remove-Item -LiteralPath $CREATED_BY_STAB_W1_09 -Force
}

git checkout $BASE_SHA -- @MODIFIED_FILES
git status --short --untracked-files=all
```

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
