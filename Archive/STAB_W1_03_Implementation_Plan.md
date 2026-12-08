# Misora Stabilization — `STAB-W1-03` Implementation Plan (v3 FINAL, Target `v1.4.15.6`)

**Task ID:** `STAB-W1-03` (`MAP-016`: apply-path multi-segment flattening in `_commit_speaker_edit` and `_show_paste_preview_and_apply`; `MAP-065`: undo-path missing `old_seg_texts`/`new_seg_texts` & pre-mutation recording in `_commit_speaker_edit`)  
**Prerequisite Ordering Lock:** Must complete **BEFORE** `STAB-W1-04` (`MAP-064` / `CQ-01` / `DEC-17` Option A1).  
**Mode:** `/plan` (STRICT READ-ONLY on `D:\Misora-Editor`; zero source, test, `.pyc`, or git changes performed).  
**Target Internal Stabilization Version:** `1.4.15.6` (project-specific 4-part stabilization sequence; **NOT** SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`).

---

## 1. Mandatory Read-Only Preflight (HEAD `7137846c4b71b3146328dfe66522bc2de5867cc1`)

### 1.1 Repository, Environment & Baseline Parity
- **Repo A (`D:\Misora-Editor`) Branch:** `main`
- **Exact `HEAD`:** `7137846c4b71b3146328dfe66522bc2de5867cc1`
- **`git status --short --untracked-files=all`:** Clean tracked tree (only pre-existing untracked files `?? .github/FUNDING.yml`, `?? Storydata.lnk`, `?? roomthumb.lnk`).
- **`CREATE ONLY` check (`Test-Path D:\Misora-Editor\tests\test_stab_w1_03_speaker_paste_undo.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **`py -3.12 -B tools/generate_symbol_index.py --check`:** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **`unittest.defaultTestLoader.discover('tests').countTestCases()`:** `552`

| File | Bytes | Native EOL Profile | SHA-256 (`HEAD` `7137846c4b71b3146328dfe66522bc2de5867cc1`) |
|---|---:|---|---|
| `__init__.py` | `55` | `CRLF` | `a1f6fa1937dad3fcee867a71dee32ee11c3edb4b315726c0d3436784672e0b91` |
| `misora.py` | `1144980` | `CRLF` | `dcc7cb5b91ed3b930f9b79e3eca8c44af9e0d1e7cb39a4546eb2637d72177695` |
| `AGENTS.md` | `5251` | `LF_only` | `2c5577e0e8090da3c3351c09c6782ef0050f09bc7f9da143ab1426aafbcdcac5` |
| `PROJECT_STATE.md` | `6057` | `CRLF` | `9f8d2b6c9211f6f736e7dea163b1756aa5c906bf2f9f9bc4a0c2f2d766d5dd55` |
| `docs/project/OPEN_ISSUES.md` | `40965` | `CRLF` | `123f40a30e5be8f2d764c1b3c3010cf2031ad47c54e1dfbf3fe19a62b96cc8d4` |
| `CHANGELOG.md` | `150348` | `LF_only` | `0931f0b4f84db4bc18532d6eb4a51f461c3aa7d79fb505b40bfd3cec414d7b25` |

### 1.2 Re-Pinned Live Symbols & Verified Contracts
- **`misora.py` top imports (`L91` in `try:`, `L130` in `except ImportError:`):** `from misora.core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, norm_search, unescape_arg as _ast_unescape_arg` / `from core.story_ast import ...`. Confirmed `PLAYER_PLACEHOLDER_RE` is **not** yet imported in `misora.py` and **not** re-exported in `core/__init__.py` (`L1-76`). Importing `PLAYER_PLACEHOLDER_RE` directly in both `try:` and `except ImportError:` blocks requires **zero** `core/**` edits.
- **`misora.py:_commit_speaker_edit` (`L12968-13063`):**
  - Currently checks `if old_sp == new_sp: return False` (`L13001`) before lock check (`L13004`), releases Speaker Pin (`L13010-13013`) and records `BoxEditDelta` *without* `old_seg_texts`/`new_seg_texts` (`L13015-13027`) **before** calling `self.current_doc.inject_box(idx, new_sp, cur_tx)` (`L13030`) without `seg_texts`.
  - Uses `self.current_doc.boxes[idx]` (`L13035`, `L13047`) without UID re-resolution or merge detection, omits `_modified_box_uids`, and never syncs `txt_dialogue` if `cur_tx != updated_box.clean_text`.
- **`misora.py:_on_dialogue_edited` (`L13212-13299`):** Confirmed no separate text-normalization boundary helper exists; uses `old_tx == new_tx` directly against `box.clean_text` (`game_to_xuat(box.text)`).
- **`misora.py:on_save` (`L14279-14446`, fallback at `L14332-14358`):** Calls `inject_box` without `seg_texts` when `new_sp != box.speaker` (`L14337`, `L14344`, `L14351`) or `new_tx != box.clean_text` (`L14351`). Strictly out of scope here; recorded in Section 7 for `STAB-W1-04`.
- **`misora.py:on_undo` / `on_redo` / `_apply_delta` (`L16273-16718`):**
  - `on_undo` (`L16273`) and `on_redo` (`L16302`) flush Quick Edit and call `self._commit_widget_edit()` (`L16276`, `L16305`) before `pop_undo()` / `pop_redo()`.
  - `_apply_delta` supports `BoxEditDelta` (`L16372-16394`, forwarding `seg_texts=target_segs` to `inject_box`), `MetadataDelta` (`L16395-16408`), and `DocumentRecordsDelta` (`L16409-16443`, deep-copying `records`, restoring `removed_records`, calling `_rebuild_boxes()`, restoring `_locked_box_uids`/`_original_jp_by_uid`, and calling `_resync_box_indices_from_uids()`).
- **`misora.py:_show_paste_preview_and_apply` (`L19553-19778`) & `ScriptPastePreviewDialog` (`L20786-21058`):**
  - `@@!`-only metadata early return (`L19572-19598`) calls `begin_batch("Paste Metadata (Box 0)")` without `file_path`, omits `saved_records` rollback, skips `post_meta` comparison, and passes `result.metadata.title/subtitle/summary or ""` into `MetadataDelta` (wiping untouched fields on Redo).
  - Sparse out-of-range `IndexError` pre-validation (`L19605-19612`) runs before confirmation and `try...except`.
  - `apply_speakers` (`L19623`) and `ScriptPastePreviewDialog.__init__` (`L20818-20823`) only check `bool(b.speaker.strip())`, ignoring pure CSIF narration (`@@_`, `@@`, `@@#N|_`).
  - `_commit_widget_edit()` (`L19667`) runs before batch apply.
  - Pre-apply loop records `MetadataDelta` (`L19707-19724`) + `BoxEditDelta` with corrupt `new_segs = [new_blk.text] if len(old_box.segs) > 1 else None` (`L19735`) **before** `apply_to_document()` (`L19753-19761`, which runs `set_metadata` a second time and uses default `overflow="create"`), and marks `self._modified_boxes.add(b_idx)` without `_modified_box_uids` or journal-failure rollback.
- **`core/story_ast.py`:** `PLAYER_PLACEHOLDER_RE` (`L23`), `game_to_xuat` (`L111-117`), `xuat_to_game` (`L120-127`), `_rebuild_boxes` (`L341-382`, merges adjacent same-speaker `print -> print` or `tag -> tag` records unless separated by `DEFAULT_BREAKER_IDS`), `set_box_kind` (`L500-594`, inserts `touch#10` breakers if needed to keep adjacent boxes separate), `inject_box` (`L596-674`, runs `xuat_to_game` on `seg_texts[k]`).
- **`core/script_codec.py`:** `apply_to_document` (`L448-584`, `overflow="create"` default at `L454` vs `overflow="ignore"` branch at `L574-575`; internal `saved_records`/`saved_removed` rollback at `L482-483, L580-584`; `apply_metadata` at `L487-492`).
- **`core/undo_journal.py`:** `BoxEditDelta` (`L37-48`), `MetadataDelta` (`L89-97`), `DocumentRecordsDelta` (`L101-115`), `begin_batch` (`L182-187`), `end_batch` (`L189-207`, pushes `self._batch` only if `self._batch.deltas` is non-empty; no `abort_batch()` method), `record` (`L221-268`, `COALESCE_WINDOW_SECS = 2.0` at `L21, L254` for same box/source/file outside batches).
- **Existing Test Suite Contract Inspection:** Inspected `test_s7_undo_speaker_safety.py`, `test_v15_s03_all_script_preview_paste.py`, `test_p3_s07_undo_locks_raw.py`, `test_p3_s05_treeview_csif.py`, `test_v15_s05_speaker_console_about.py`, `test_v15_s06_tools_word_wrap.py`, `test_v15_s09_core_fixes_54d.py`, `test_v15_s10_all_script_quick_edit.py`, `test_v15_s11c_quick_edit_unified.py`, `test_phase5_mtl_security_preview.py`, `test_stab_w1_02_singlefile_replace_undo.py`, plus `test_phase4_import_export_preview.py`, `test_s2_dirty_contract.py`, `test_misora_ui_integration.py`, and `test_script_codec.py`.
  - Confirmed **zero** existing paste tests rely on silent `overflow="create"` in `_show_paste_preview_and_apply()` or all-locked `return True/False`.
  - Confirmed `test_s7_undo_speaker_safety.py::test_07` and `test_10` call `_commit_speaker_edit()` with `txt_dialogue` unsynced (`""`), where `norm_cur_tx != old_text` takes `seg_texts_arg = None` and continues to pass unchanged.

---

## 2. Version, Allowlist & Scope Lock

- **Target Stabilization Version:** `1.4.15.6` (`__init__.py:__version__`).
- **Commit 1 Allowlist (EXACTLY 7 files):**
  1. `__init__.py` (`__version__ = "1.4.15.6"`)
  2. `misora.py` (`MAP-016`, `MAP-065` in imports, `_commit_speaker_edit`, `_show_paste_preview_and_apply`, `ScriptPastePreviewDialog`)
  3. `tests/test_stab_w1_03_speaker_paste_undo.py` (`CREATE ONLY`)
  4. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes, pure `LF_only`)
  5. `PROJECT_STATE.md` (`<= 15,360` bytes, pure `CRLF`, preserving trailing `<br>` tags; next planned work -> `STAB-W1-04` `MAP-064`/`CQ-01`; `base HEAD 7137846c4b71b3146328dfe66522bc2de5867cc1; post-STAB-W1-03`)
  6. `docs/project/OPEN_ISSUES.md` (close `MAP-016` and `MAP-065` with symbol-based targets and actual observed test counts before Commit 1)
  7. `CHANGELOG.md` (`[1.4.15.6]` — `STAB-W1-03 — Internal Stabilization Patch, NOT a Public Release`)
- **Step 2 (Post-Commit N-4, NO version bump):** `py -3.12 -B tools/generate_symbol_index.py` + `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
- **Strictly Out of Scope:** `on_save()` fallback flattening, `_on_dialogue_edited()` / `on_replace_next()` / MTL apply raw-`s.text` sites (Section 7 handoff only), `MAP-064`/`CQ-01` (`STAB-W1-04`), `MAP-036` (`STAB-W1-05`), `core/**`, `assets/**`, `tools/**`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Fix Design (`misora.py` ONLY — ZERO `core/**` Edits)

### 3.1 Imports & Clean/XUAT Coordinate Parity
1. Import `PLAYER_PLACEHOLDER_RE` from `misora.core.story_ast` (`L91`) and `core.story_ast` (`L130`).
2. In both `_commit_speaker_edit()` and `_show_paste_preview_and_apply()`, compute `old_seg_texts` and `new_seg_texts` strictly in clean/XUAT coordinates:
   `[game_to_xuat(s.text) for s in box.segs] if len(box.segs) > 1 else None`.
3. Snapshot `saved_records = copy.deepcopy(self.current_doc.records)` and `saved_removed = set(self.current_doc.removed_records)` before mutation in both methods (preserving exact `Record.uid`s; `Box.__deepcopy__` is never called). On any mutation or journal failure, restore `records`, `removed_records`, and `_rebuild_boxes()`.

### 3.2 `_commit_speaker_edit()` Exact Sequence & Merge Handling
1. **No-op check FIRST:** Compute `norm_new_sp = PLAYER_PLACEHOLDER_RE.sub("{0}", new_sp)` and `norm_cur_tx = game_to_xuat(cur_tx)`. If `norm_new_sp == old_sp and norm_cur_tx == old_text`: sync `self.speaker_var.set(old_sp)` if `new_sp != old_sp` (preventing `on_save()` fallback flattening) and `return False`.
2. **Lock check SECOND (`U-02` Lock-Before-Unpin):** If `self.is_box_locked(idx)`: revert `self.speaker_var.set(old_sp)`, show toast, `return False` (preserving Speaker Pin and preventing spurious `<FocusOut>` lock toasts on unmodified locked boxes).
3. **Pre-mutation snapshot:** Capture `box_uid = _get_box_uid(box)`, `pre_box_count`, `orig_seg_count`, `old_seg_texts`, `saved_records`, `saved_removed`, `saved_locked_uids`, `saved_jp_by_uid`. Pass `seg_texts=old_seg_texts` when `norm_cur_tx == old_text`, else `seg_texts=None`.
4. **Mutate FIRST:** Call `self.current_doc.inject_box(idx, new_sp, cur_tx, seg_texts=seg_texts_arg)`. On exception, restore `saved_records`/`saved_removed`/`_rebuild_boxes()`, revert `speaker_var`, log error, `return False`.
5. **Re-resolve & Merge Detection:** Re-resolve `updated_box` by `_get_box_uid(b) == box_uid`. If `len(boxes) != pre_box_count` or `updated_box is None` or `len(updated_box.segs) != orig_seg_count`, resolve the merged box containing `box_uid` and record `DocumentRecordsDelta` (enabling clean un-merge without tripping `CQ-01`/`DEC-17`); otherwise record `BoxEditDelta` with clean/XUAT `old_seg_texts`/`new_seg_texts`.
6. **Transactional Journal Commit:** Wrap `self.undo_journal.record(delta_obj, ...)` in `try...except Exception:`; on failure, restore `saved_records`/`saved_removed`/`_rebuild_boxes()`, revert `speaker_var`, log error, and `return False` with Speaker Pin untouched.
7. **Post-Commit Pin Release & Widget Sync:** Only after both `inject_box()` and `undo_journal.record()` succeed: release Speaker Pin (`_reset_speaker_pin`), update `current_box_idx`, `_modified_boxes`, `_modified_box_uids`, `speaker_var`, and sync `txt_dialogue` (in Page View, or card `txt` in Continuous View) to `resolved_box.clean_text` under `_suppress_continuous_events = True` + `edit_modified(False)` when `cur_tx != resolved_box.clean_text` (plus `_sync_clean_view_to_current_box()` / `_render_continuous_view()` on merge).

### 3.3 `_show_paste_preview_and_apply()` & `ScriptPastePreviewDialog`
1. **Metadata-Only Early Return (`@@!`):** Call `_commit_widget_edit()`, snapshot `old_meta`, `saved_records`/`saved_removed`, open `begin_batch(..., file_path=self.current_file_path)` with `batch_start_len` captured under `self.undo_journal._lock`, mutate via `set_metadata()`, compute `post_meta = self.current_doc.get_metadata()`, skip no-ops (`post_meta == old_meta`), record `MetadataDelta` using `post_meta` values (preserving untouched fields across Undo/Redo), and on error restore `saved_records`/`saved_removed`/`_rebuild_boxes()` and trim `self.undo_journal._batch.deltas[batch_start_len:]` before `finally: end_batch()`.
2. **Pure `@@_` Narration Paste:** Set `apply_speakers = any(bool(b.speaker.strip()) or (result.format == "csif" and b.is_narration and bool(b.raw_header)) for _, b in targets)` in `_show_paste_preview_and_apply()` and align `ScriptPastePreviewDialog.__init__` identically (preserving `False` default for plain-text/paragraph formats where `raw_header == ""`).
3. **Pre-Validation & No Silent Overflow:** Keep sparse `IndexError` pre-validation before `try...except`. Pass `overflow="ignore"` to `apply_to_document(..., mode="replace", overflow="ignore", ...)`.
4. **Single-Pass Apply & Post-Apply Journal Batch:** Remove duplicate pre-apply `set_metadata()` and early `MetadataDelta` / corrupt 1-element `new_segs = [new_blk.text]`. Snapshot `old_meta`, `pre_box_count`, `saved_records`, `saved_removed`, lock/JP snapshots, and every unlocked target box before `apply_to_document()`. After `apply_to_document()` succeeds:
   - Detect structural merge (`len(boxes) != pre_box_count` or any target box missing/segment count changed) -> emit `DocumentRecordsDelta`; otherwise emit `MetadataDelta` (if `meta_applied`) + `BoxEditDelta`s from actual post-apply `updated_box.speaker`, `updated_box.clean_text`, and `N`-element clean/XUAT `new_seg_texts`, skipping per-box no-ops.
   - Record all `pending_deltas` inside `begin_batch(..., file_path=self.current_file_path)`; on any failure, restore `saved_records`/`saved_removed`/`_rebuild_boxes()`, trim partial deltas from `batch_start_len`, log via `logger.exception`, `set_status(..., is_error=True)`, `messagebox.showerror`, and `return False`.
   - Defer `_modified_boxes`, `_modified_box_uids`, and `_mark_document_dirty()` (guarded on real changes) until all `record()` calls succeed.

### 3.4 Locked 6-Step Isolated Probe for `MAP-065`
- **Pre-patch Diagnostic Contract (historical proof):** (1) Capture `orig_seg_texts`; (2) wrap only the initial `inject_box()` during `_commit_speaker_edit()` inside `try...finally` forwarding `orig_seg_texts`; (3) confirm initial mutation preserves both segments (isolating out `MAP-016`); (4) confirm recorded `BoxEditDelta` pre-patch had `old_seg_texts=None, new_seg_texts=None`; (5) restore original `inject_box()` in `finally`; (6) execute `on_undo()`/`on_redo()` and observe segment-snapshot loss.
- **Permanent Post-Patch Probe (`test_03_map065_permanent_post_patch_probe`):** Uses a transparent spy on `doc.inject_box` inside `try...finally` (without overriding `seg_texts`) and asserts `observed_caller_seg_texts == [orig_seg_texts]`, `delta.old_seg_texts == orig_seg_texts`, `delta.new_seg_texts == orig_seg_texts`, and full segment preservation across `on_undo()` / `on_redo()` — never masking future `MAP-016` regressions.

---

## 4. Test Suite Design (`tests/test_stab_w1_03_speaker_paste_undo.py` — `CREATE ONLY`)

- **GDI Discipline:** 1 `unittest.TestCase` class (`TestStabW103SpeakerPasteUndo`) with 1 shared `MisoraApp(restore_session=False, show_splash=False)` root (`setUpClass` / `tearDownClass` with `app_ref` check before `cls.app = None`, `tk._default_root` cleanup, `gc.collect()`). `tearDown` asserts `_batch_depth == 0` and `_batch is None` **before** `_reset_app_state()` calls `undo_journal.clear()`.
- **Full State Reset:** Resets `current_doc`, `current_file_path`, `open_documents`, `is_dirty`, `is_bundle_file`, `current_box_idx`, `is_box0_active`, `current_unity_env`, `current_text_obj`, `_plain_text_content`, `_qe_session`, `var_sync_xuat`, `xuat_search_roots`, `var_continuous_view`, `var_preview_compiled`, `_locked_boxes`, `_locked_box_uids`, `_modified_boxes`, `_modified_box_uids`, `_original_jp_by_uid`, `_original_box_texts`, `_selected_boxes`, `_original_metadata_by_path`, `_saved_state_checkpoints`, `undo_journal`, `sync_manager`, `_is_speaker_pinned`, `_pinned_speaker_name`, `_suppress_continuous_events`, `_suppress_qe_events`, `_current_edit_source`, `_close_speaker_autocomplete()`, `speaker_var`, `txt_dialogue` (`normal` + clear + `edit_modified(False)`), `_dismiss_toast()`, and search/replace vars.
- **Test Methods (6 tests, using non-trivial `{0}` and `\\n` inputs; no v2-save/reload after Paste-Script due to `MAP-064`):**
  1. `test_01_multiseg_speaker_rename_apply_undo_redo_save_reload_and_noop_focusout`
  2. `test_02_real_widget_pure_rename_vs_pre_rename_text_edit_and_pin_safety`
  3. `test_03_map065_permanent_post_patch_probe`
  4. `test_04_pure_narration_paste_and_partial_metadata_only_paste`
  5. `test_05_paste_partial_apply_and_mid_batch_journal_rollback`
  6. `test_06_multiseg_paste_script_and_adjacent_same_speaker_merge`

---

## 5. Complete Pre-Validated Unified Diffs & Validation Evidence

### 5.1 Pre-Validation Summary (Isolated Temp Git Sandbox — `D:\Misora-Editor` Untouched)
- **`git apply --check`:** `exit 0`
- **BOM-safe `utf-8-sig` `compile()` (`__init__.py`, `misora.py`, `tests/test_stab_w1_03_speaker_paste_undo.py`):** `PASS`
- **Per-file EOL Parity & Size Caps:**
  - `__init__.py`: `55` bytes, `CRLF`
  - `misora.py`: `1,158,539` bytes, `CRLF`
  - `tests/test_stab_w1_03_speaker_paste_undo.py`: `26,516` bytes, `CRLF`
  - `AGENTS.md`: `5,263` bytes (`<= 6,144`), `LF_only`
  - `PROJECT_STATE.md`: `5,922` bytes (`<= 15,360`), `CRLF` (trailing `<br>` preserved)
  - `docs/project/OPEN_ISSUES.md`: `41,204` bytes, `CRLF`
  - `CHANGELOG.md`: `153,466` bytes, `LF_only`

### 5.2 Complete Unified Diff (All 7 Commit-1 Files)

```diff
diff --git a/AGENTS.md b/AGENTS.md
index b0fff56..b1bd00e 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.5` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.6` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 2286ac1..6e40171 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,20 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.6] — <TBD_YYYY_MM_DD> (STAB-W1-03 — Internal Stabilization Patch, NOT a Public Release)
+- **Speaker Rename Multi-Segment & Transactional Undo (`MAP-016`, `MAP-065` — `misora.py:_commit_speaker_edit`):**
+  - Imported `PLAYER_PLACEHOLDER_RE` from `misora.core.story_ast` / `core.story_ast` and enforced normalized no-op check (`norm_new_sp == old_sp and norm_cur_tx == old_text`) BEFORE lock check (preventing spurious `<FocusOut>` lock toasts while syncing `{playername}` -> `{0}` in `speaker_var`), followed by Lock-Before-Unpin (`U-02`).
+  - Captures clean/XUAT `old_seg_texts` (`[game_to_xuat(s.text) for s in box.segs]` for multi-segment boxes), `saved_records`/`saved_removed` AST snapshot, and lock/JP snapshots before calling `inject_box(idx, new_sp, cur_tx, seg_texts=...)` FIRST; rolls back AST + `speaker_var` on `inject_box` or `undo_journal.record` failure without releasing Speaker Pin.
+  - Re-resolves target box by `_get_box_uid()`, records `BoxEditDelta` with clean/XUAT `old_seg_texts`/`new_seg_texts` (or `DocumentRecordsDelta` if adjacent same-speaker boxes merged), updates `_modified_box_uids`, releases Speaker Pin only after both mutation and journal commit succeed, and syncs `txt_dialogue` to `resolved_box.clean_text` under `_suppress_continuous_events = True` + `edit_modified(False)` when needed.
+- **Script Paste Preview & Transactional Multi-Box Apply (`MAP-016` — `misora.py:_show_paste_preview_and_apply, ScriptPastePreviewDialog`):**
+  - Removed corrupt 1-element `new_segs = [new_blk.text]` delta assignment and duplicate pre-apply `set_metadata()` / early `MetadataDelta` push; passes `overflow="ignore"` to `apply_to_document(..., mode="replace")` after pre-apply `saved_records` + target-box snapshot.
+  - Aligns `@@!`-only metadata early return (`file_path`, `post_meta` preservation of untouched fields, no-op skip, AST/batch rollback) and supports pure CSIF `@@_` narration speaker application in both `confirm=False` and `ScriptPastePreviewDialog`.
+  - Records post-apply `MetadataDelta` + `BoxEditDelta`s (with clean/XUAT `old_seg_texts`/`new_seg_texts`, or `DocumentRecordsDelta` on merge) in a single `begin_batch()` transaction, rolling back `saved_records` and trimming partial batch deltas on error before `end_batch()`, and deferring `_modified_boxes`/`_modified_box_uids`/`_mark_document_dirty` until journal commit succeeds.
+- **Regression Tests & Governance (`tests/test_stab_w1_03_speaker_paste_undo.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_03_speaker_paste_undo.py` (`<TBD_NEW_TESTS>` tests in 1 `TestCase` class with shared `MisoraApp` root, including permanent `MAP-065` probe).
+  - Updated `__init__.__version__` (`1.4.15.6`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-04` `MAP-064`/`CQ-01`), and `docs/project/OPEN_ISSUES.md` (`MAP-016`, `MAP-065` resolved).
+- **Verification:** `countTestCases() == <TBD_TOTAL_DISCOVERED>`; targeted 12-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK`; monolithic `unittest discover -s tests`: `<TBD_MONOLITHIC_SUMMARY>`.
+
 ## [1.4.15.5] — 2026-11-30 (STAB-W1-02 — Internal Stabilization Patch, NOT a Public Release)
 - **Single-File Replace All Hardening (`STAB-EXTRA-01` — `misora.py:on_replace_all`):**
   - Batch exception safety: `begin_batch(file_path=...)` with `try/except/finally end_batch()`, error catch-and-surface via `logger.exception` + `set_status(is_error=True)` + `messagebox.showerror` (clean Tk callback return, no unhandled propagation).
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index 7e00608..03fd814 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-11-30 `STAB-W1-02` (`STAB-EXTRA-01`) on `v1.4.15.5` (base HEAD `5fc545ac5b37fe78b3c8c77206967b81edc87205`; post-STAB-W1-02)<br>
+**Last reconciled:** <TBD_YYYY_MM_DD> `STAB-W1-03` (`MAP-016`/`MAP-065`) on `v1.4.15.6` (base HEAD `7137846c4b71b3146328dfe66522bc2de5867cc1`; post-STAB-W1-03)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.5` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.6` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-02 on `v1.4.15.5`)
+## 2. Verification baseline (STAB-W1-03 on `v1.4.15.6`)
 
-`552` discovered test methods (`countTestCases() == 552`, `+7` in `test_stab_w1_02_singlefile_replace_undo`): targeted 9-suite gate `72/72 OK` (`7/7` in `10.363s` + `65/65` in `83.408s`); monolithic `unittest discover -s tests` cleared `549` tests (`508 PASS + 35 SKIP + 4 FAIL + 2 ERROR`, `0` `Tcl_AsyncDelete`, `0` `0x80000003` aborts) before hitting Windows GDI `Fail to create pixmap with Tk_GetPixmap` on trailing `test_v15_s11e_polish_splash_menu_tooltips` (which passed `100%` in the targeted gate). `STAB-EXTRA-01` resolved alongside `STAB-W1-01` micro-polish fixes (`_snapshot_and_remap_doc_metadata`, `_reload_diverged_entry_from_disk`).
+`<TBD_TOTAL_DISCOVERED>` discovered test methods (`countTestCases() == <TBD_TOTAL_DISCOVERED>`, `+<TBD_NEW_TESTS>` in `test_stab_w1_03_speaker_paste_undo`): targeted 12-suite gate `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS>` + `<TBD_REG_PASS>/<TBD_REG_TOTAL>`); monolithic `unittest discover -s tests`: `<TBD_MONOLITHIC_SUMMARY>`. `MAP-016` and `MAP-065` resolved in `_commit_speaker_edit`, `_show_paste_preview_and_apply`, and `ScriptPastePreviewDialog`.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 552 |
-| Targeted 9-suite gate | `72/72 OK` (`7/7` + `65/65`) |
-| Monolithic `discover` | `549` cleared (`Tk_GetPixmap` GDI ceiling on trailing `test_v15_s11e`) |
+| Total discovered (`countTestCases()`) | <TBD_TOTAL_DISCOVERED> |
+| Targeted 12-suite gate | `<TBD_GATE_PASS>/<TBD_GATE_TOTAL> OK` |
+| Monolithic `discover` | `<TBD_MONOLITHIC_TABLE>` |
 
-**552 is the total discovered count, not 552 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**<TBD_TOTAL_DISCOVERED> is the total discovered count, not <TBD_TOTAL_DISCOVERED> passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-03` (`MAP-016`/`MAP-065` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-04` (`MAP-064`/`CQ-01` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
diff --git a/__init__.py b/__init__.py
index bac25bd..741b4a8 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.5"
+__version__ = "1.4.15.6"
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 4de2a62..5e77d26 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -158,7 +158,7 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-013** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15985-16032` | `_apply_delta` rollback: failed bundle reload (`except pass` `15999`/`16032`) still reports `"safely rolled back"` (`DEC-21`). |
 | **MAP-014** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15691-15732, 16311-16318, 9608-9611` | `_apply_delta` / `close_file` fallback does not check `open_file(target)` return, risking delta application to wrong doc or dangling active state. |
 | **MAP-015** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10963-10980` | `_record_saved_checkpoint` swallows `to_v2_text()` failure (`except pass` `10979`), leaving stale checkpoint baseline. |
-| **MAP-016** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13011, 18956-18995` | **Apply-path flattening (split from `MAP-065`):** `_commit_speaker_edit` (`13011`) and `_show_paste_preview_and_apply` call `inject_box()` without `seg_texts`, flattening multi-segment boxes on apply. |
+| **MAP-016** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-03` `<TBD_YYYY_MM_DD>`) | `misora.py:_commit_speaker_edit, _show_paste_preview_and_apply, ScriptPastePreviewDialog` | **RESOLVED:** `_commit_speaker_edit` preserves `[game_to_xuat(s.text) for s in box.segs]` via `seg_texts` on normalized pure speaker rename and syncs `txt_dialogue`; `_show_paste_preview_and_apply` removes corrupt 1-element `new_segs`, adds `saved_records` rollback + `overflow="ignore"`, handles pure `@@_` narration and `@@!`-only metadata deltas cleanly, and uses `DocumentRecordsDelta` on adjacent same-speaker merges. Verified by `test_stab_w1_03_speaker_paste_undo` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
 | **MAP-017** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:23718, 23802, 23919-23947` | `BatchTranslateDialog._poll_worker_queue` applies results by positional index to `current_doc` without document-identity guard (`grab_set` is only barrier). |
 | **MAP-018** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:3103-3104, 2626` | Failed preferences save on exit (`silent=True`) is invisible to user. |
 | **MAP-019** | P4 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:21800-21802` | `_on_apply_import` clears `_xuat_cleanup_dialog = None` even if `_on_close()` fails. |
@@ -186,7 +186,7 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-061** | P3 | `SOURCE-OBSERVED` | `misora.py:2585-2628` | `_on_app_exit` flush-failure abort is `AGENTS.md §6` compliant; optional UX log only. |
 | **MAP-063** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/xunity_sync.py:149-154, 424-430` | `escape_xuat_value` (`149-154`) and `batch_sync` (`424-430`) key normalization drift vs `XuatIndex` (escaped `\=` and NGUI tags). |
 | **MAP-064** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/story_ast.py:143-178, 1067-1077` | Empty-string dialogue roundtrip via `to_v2_text()` / `from_v2_text()` drops empty arg and emits spurious `(0, 'Other', [])` record. |
-| **MAP-065** | P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:12996-13008` | **Undo-path missing `old_seg_texts`/`new_seg_texts` (split from `MAP-016`):** `_commit_speaker_edit` records `BoxEditDelta` at `12996-13008` *before* `inject_box()` (`13011`) and omits `old_seg_texts`/`new_seg_texts`. **Locked 6-step isolated probe:** (1) capture original 2-segment snapshot; (2) temporarily wrap only the initial `inject_box()` during `_commit_speaker_edit()`, forwarding captured `seg_texts`; (3) confirm initial mutation preserves both segments; (4) confirm recorded `BoxEditDelta` still has `old_seg_texts=None` and `new_seg_texts=None`; (5) restore original `inject_box()`; (6) execute real `on_undo()` and `on_redo()` and compare exact segment snapshots. |
+| **MAP-065** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-03` `<TBD_YYYY_MM_DD>`) | `misora.py:_commit_speaker_edit` | **RESOLVED:** `_commit_speaker_edit` mutates first via `inject_box(..., seg_texts=...)`, re-resolves box by `_get_box_uid`, records `BoxEditDelta` with clean/XUAT `old_seg_texts`/`new_seg_texts` (or `DocumentRecordsDelta` on merge) ONLY after mutation succeeds, rolls back `saved_records` on failure, and releases Speaker Pin only after both mutation and journal record succeed. Verified by `test_stab_w1_03_speaker_paste_undo` (`<TBD_NEW_TESTS>/<TBD_NEW_TESTS> PASS`). |
 
 ### K.3 Wave 2 — UI & Lifecycle (`MAP-040..046`, 7 entries)
 
diff --git a/misora.py b/misora.py
index 88cc7d4..7429f40 100644
--- a/misora.py
+++ b/misora.py
@@ -88,7 +88,7 @@ try:
         FontManager, PRESET_GLOBAL, PRESET_JP, BUILTIN_FONT_PRESETS,
         game_to_xuat, WrapResult, wrap_text,
     )
-    from misora.core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, norm_search, unescape_arg as _ast_unescape_arg
+    from misora.core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, PLAYER_PLACEHOLDER_RE, norm_search, unescape_arg as _ast_unescape_arg
     from misora.core.xuat_index import _is_excluded_xuat_file
     from misora.core.xunity_sync import BatchConflictItem, BatchSyncResult, BatchSyncTarget
 except ImportError:
@@ -127,7 +127,7 @@ except ImportError:
         FontManager, PRESET_GLOBAL, PRESET_JP, BUILTIN_FONT_PRESETS,
         game_to_xuat, WrapResult, wrap_text,
     )
-    from core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, norm_search, unescape_arg as _ast_unescape_arg
+    from core.story_ast import _INV_CMD_MAP as _AST_INV_CMD_MAP, PLAYER_PLACEHOLDER_RE, norm_search, unescape_arg as _ast_unescape_arg
     from core.xuat_index import _is_excluded_xuat_file
     from core.xunity_sync import BatchConflictItem, BatchSyncResult, BatchSyncTarget
 
@@ -12998,60 +12998,197 @@ class MisoraApp(tk.Tk):
             else:
                 cur_tx = box.clean_text
 
-        if old_sp == new_sp:
+        old_text = box.clean_text
+        norm_new_sp = PLAYER_PLACEHOLDER_RE.sub("{0}", new_sp)
+        norm_cur_tx = game_to_xuat(cur_tx)
+
+        # No-op check FIRST (prevents spurious FocusOut lock toasts on unmodified locked boxes)
+        if norm_new_sp == old_sp and norm_cur_tx == old_text:
+            if new_sp != old_sp:
+                self.speaker_var.set(old_sp)
             return False
 
+        # Lock check SECOND (U-02 Lock-Before-Unpin: preserve Speaker Pin when blocked)
         if self.is_box_locked(idx):
             self.speaker_var.set(old_sp)
             self.show_toast(f"Box #{idx + 1} is locked; speaker rename blocked.")
             return False
 
-        # Lock-Before-Unpin (U-02): only release Speaker Pin after lock check passes
-        pin_released = False
-        if getattr(self, "_is_speaker_pinned", False):
-            self._reset_speaker_pin(notify=False)
-            pin_released = True
+        box_uid = _get_box_uid(box)
+        pre_box_count = len(self.current_doc.boxes)
+        orig_seg_count = len(box.segs)
+        old_seg_texts = [game_to_xuat(s.text) for s in box.segs] if orig_seg_count > 1 else None
+        saved_records = copy.deepcopy(self.current_doc.records)
+        saved_removed = set(self.current_doc.removed_records)
+        saved_locked_uids = set(getattr(self, "_locked_box_uids", set()))
+        saved_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))
+        seg_texts_arg = old_seg_texts if norm_cur_tx == old_text else None
 
-        self.undo_journal.record(
-            BoxEditDelta(
-                box_index=idx,
+        try:
+            self.current_doc.inject_box(idx, new_sp, cur_tx, seg_texts=seg_texts_arg)
+        except Exception as ex:
+            self.current_doc.records = saved_records
+            self.current_doc.removed_records = saved_removed
+            self.current_doc._rebuild_boxes()
+            self.speaker_var.set(old_sp)
+            self.logger.error("AST", f"Failed to inject speaker rename: {ex}")
+            return False
+
+        updated_idx = None
+        updated_box = None
+        if box_uid is not None:
+            for b_i, b_obj in enumerate(self.current_doc.boxes):
+                if _get_box_uid(b_obj) == box_uid:
+                    updated_idx = b_i
+                    updated_box = b_obj
+                    break
+        if updated_box is None and len(self.current_doc.boxes) == pre_box_count and 0 <= idx < len(self.current_doc.boxes):
+            updated_idx = idx
+            updated_box = self.current_doc.boxes[idx]
+
+        merged = (
+            len(self.current_doc.boxes) != pre_box_count
+            or updated_box is None
+            or len(updated_box.segs) != orig_seg_count
+        )
+
+        resolved_idx = updated_idx
+        resolved_box = updated_box
+        if resolved_box is None and box_uid is not None:
+            for b_i, b_obj in enumerate(self.current_doc.boxes):
+                if any(getattr(s.record, "uid", None) == box_uid for s in b_obj.segs):
+                    resolved_idx = b_i
+                    resolved_box = b_obj
+                    break
+        if resolved_box is None and self.current_doc.boxes:
+            resolved_idx = max(0, min(idx, len(self.current_doc.boxes) - 1))
+            resolved_box = self.current_doc.boxes[resolved_idx]
+
+        target_idx = resolved_idx if resolved_idx is not None else 0
+        if merged:
+            delta_obj: Any = DocumentRecordsDelta(
+                file_path=str(self.current_file_path or ""),
+                old_records=saved_records,
+                new_records=copy.deepcopy(self.current_doc.records),
+                old_removed_records=saved_removed,
+                new_removed_records=set(self.current_doc.removed_records),
+                old_box_idx=idx,
+                new_box_idx=target_idx,
+                old_is_box0=False,
+                new_is_box0=False,
+                old_locked_uids=saved_locked_uids,
+                new_locked_uids=set(getattr(self, "_locked_box_uids", saved_locked_uids)),
+                old_jp_by_uid=saved_jp_by_uid,
+                new_jp_by_uid=dict(getattr(self, "_original_jp_by_uid", saved_jp_by_uid)),
+            )
+        else:
+            new_speaker = resolved_box.speaker if resolved_box is not None else norm_new_sp
+            new_text = resolved_box.clean_text if resolved_box is not None else norm_cur_tx
+            new_seg_texts = (
+                [game_to_xuat(s.text) for s in resolved_box.segs]
+                if resolved_box is not None and len(resolved_box.segs) > 1
+                else None
+            )
+            delta_obj = BoxEditDelta(
+                box_index=target_idx,
                 old_speaker=old_sp,
-                new_speaker=new_sp,
-                old_text=box.clean_text,
-                new_text=cur_tx,
+                new_speaker=new_speaker,
+                old_text=old_text,
+                new_text=new_text,
                 file_path=str(self.current_file_path or ""),
-                box_uid=box.uid,
+                box_uid=box_uid,
                 source=source,
-            ),
-            label=f"Rename speaker #{idx + 1}"
-        )
+                old_seg_texts=old_seg_texts,
+                new_seg_texts=new_seg_texts,
+            )
 
         try:
-            self.current_doc.inject_box(idx, new_sp, cur_tx)
+            self.undo_journal.record(delta_obj, label=f"Rename speaker #{idx + 1}")
         except Exception as ex:
-            self.logger.error("AST", f"Failed to inject speaker rename: {ex}")
+            self.current_doc.records = saved_records
+            self.current_doc.removed_records = saved_removed
+            self.current_doc._rebuild_boxes()
+            self.speaker_var.set(old_sp)
+            self.logger.error("AST", f"Failed to record speaker rename undo delta: {ex}")
             return False
 
-        updated_sp = self.current_doc.boxes[idx].speaker
-        if self.speaker_var.get() != updated_sp:
-            self.speaker_var.set(updated_sp)
+        # Release Speaker Pin ONLY after both inject_box() and undo_journal.record() succeed
+        pin_released = False
+        if getattr(self, "_is_speaker_pinned", False):
+            self._reset_speaker_pin(notify=False)
+            pin_released = True
 
-        self._modified_boxes.add(idx)
+        self.current_box_idx = target_idx
+        self._modified_boxes.add(target_idx)
+        target_uid = _get_box_uid(resolved_box) if resolved_box is not None else box_uid
+        if target_uid is not None:
+            if not hasattr(self, "_modified_box_uids"):
+                self._modified_box_uids = set()
+            self._modified_box_uids.add(target_uid)
         self._mark_document_dirty(self.current_file_path)
 
+        updated_sp = resolved_box.speaker if resolved_box is not None else ""
+        if self.speaker_var.get() != updated_sp:
+            self.speaker_var.set(updated_sp)
+
         if getattr(self, "var_continuous_view", None) and self.var_continuous_view.get():
-            self._patch_as_visible_card_header(idx)
-            self._set_as_active_card(None, idx)
+            if merged:
+                self._render_continuous_view()
+            else:
+                if (
+                    resolved_box is not None
+                    and hasattr(self, "_card_widgets")
+                    and target_idx in self._card_widgets
+                    and cur_tx != resolved_box.clean_text
+                ):
+                    card_txt = self._card_widgets[target_idx].get("txt")
+                    if card_txt and card_txt.winfo_exists():
+                        prev_sup = getattr(self, "_suppress_continuous_events", False)
+                        self._suppress_continuous_events = True
+                        try:
+                            card_txt.config(state="normal")
+                            card_txt.delete("1.0", tk.END)
+                            card_txt.insert("1.0", resolved_box.clean_text)
+                            card_txt.edit_modified(False)
+                        finally:
+                            self._suppress_continuous_events = prev_sup
+                self._patch_as_visible_card_header(target_idx)
+                self._set_as_active_card(None, target_idx)
             self._refresh_quick_edit_pane()
         elif getattr(self, "var_preview_compiled", None) and self.var_preview_compiled.get():
-            self._render_dialogue_preview_frame(updated_sp, self.current_doc.boxes[idx].clean_text)
+            if resolved_box is not None:
+                self._render_dialogue_preview_frame(updated_sp, resolved_box.clean_text)
+        else:
+            if (
+                resolved_box is not None
+                and hasattr(self, "txt_dialogue")
+                and self.txt_dialogue.winfo_exists()
+                and cur_tx != resolved_box.clean_text
+            ):
+                prev_sup = getattr(self, "_suppress_continuous_events", False)
+                self._suppress_continuous_events = True
+                try:
+                    self.txt_dialogue.config(state="normal")
+                    self.txt_dialogue.delete("1.0", tk.END)
+                    self.txt_dialogue.insert("1.0", resolved_box.clean_text)
+                    self.txt_dialogue.edit_modified(False)
+                    self._highlight_ngui_tags()
+                    self._highlight_dialogue_matches()
+                    self._auto_resize_dialogue_box()
+                    self._update_gutter_clean()
+                    self._update_char_overflow_indicator(resolved_box.clean_text)
+                finally:
+                    self._suppress_continuous_events = prev_sup
+            if merged:
+                self._sync_clean_view_to_current_box()
 
-        if hasattr(self, "_refresh_continuous_box_header"):
-            self._refresh_continuous_box_header(idx)
-        elif hasattr(self, "_card_widgets") and idx in self._card_widgets:
-            lbl_sp = self._card_widgets[idx].get("lbl_sp")
-            if lbl_sp and lbl_sp.winfo_exists():
-                lbl_sp.config(text=updated_sp if updated_sp else "(Narration)")
+        if not merged:
+            if hasattr(self, "_refresh_continuous_box_header"):
+                self._refresh_continuous_box_header(target_idx)
+            elif hasattr(self, "_card_widgets") and target_idx in self._card_widgets:
+                lbl_sp = self._card_widgets[target_idx].get("lbl_sp")
+                if lbl_sp and lbl_sp.winfo_exists():
+                    lbl_sp.config(text=updated_sp if updated_sp else "(Narration)")
 
         self._update_raw_view()
         self._dirty_state_changed()
@@ -19570,25 +19707,45 @@ class MisoraApp(tk.Tk):
 
         # Route @@! metadata-only payloads to Box 0 (AGENTS.md Rule 20 D4)
         if not result.blocks and not result.metadata.is_empty():
+            self._commit_widget_edit()
             old_meta = self.current_doc.get_metadata()
-            self.undo_journal.begin_batch("Paste Metadata (Box 0)")
+            saved_records = copy.deepcopy(self.current_doc.records)
+            saved_removed = set(self.current_doc.removed_records)
+            self.undo_journal.begin_batch("Paste Metadata (Box 0)", file_path=self.current_file_path)
+            with self.undo_journal._lock:
+                batch_start_len = len(self.undo_journal._batch.deltas) if self.undo_journal._batch else 0
             try:
                 self.current_doc.set_metadata(
                     title=result.metadata.title,
                     subtitle=result.metadata.subtitle,
                     summary=result.metadata.summary,
                 )
+                post_meta = self.current_doc.get_metadata()
+                if post_meta == old_meta:
+                    self.show_toast("Metadata unchanged")
+                    return False
                 self.undo_journal.record(
                     MetadataDelta(
                         file_path=str(self.current_file_path or ""),
                         old_title=old_meta.get("title", ""),
                         old_subtitle=old_meta.get("subtitle", ""),
                         old_summary=old_meta.get("summary", ""),
-                        new_title=result.metadata.title or "",
-                        new_subtitle=result.metadata.subtitle or "",
-                        new_summary=result.metadata.summary or "",
+                        new_title=post_meta.get("title", ""),
+                        new_subtitle=post_meta.get("subtitle", ""),
+                        new_summary=post_meta.get("summary", ""),
                     )
                 )
+            except Exception as ex:
+                self.current_doc.records = saved_records
+                self.current_doc.removed_records = saved_removed
+                self.current_doc._rebuild_boxes()
+                with self.undo_journal._lock:
+                    if self.undo_journal._batch is not None:
+                        del self.undo_journal._batch.deltas[batch_start_len:]
+                self.logger.exception("Failed applying metadata paste:", ex)
+                self.set_status(f"Failed applying metadata paste: {ex}", is_error=True)
+                messagebox.showerror("Paste Failed", f"Failed to apply metadata:\n{ex}")
+                return False
             finally:
                 self.undo_journal.end_batch()
             self._mark_document_dirty(self.current_file_path)
@@ -19620,7 +19777,11 @@ class MisoraApp(tk.Tk):
                 return False
             targets = [(start_idx + k, result.blocks[k]) for k in range(count)]
 
-        apply_speakers = any(bool(b.speaker.strip()) for _, b in targets)
+        apply_speakers = any(
+            bool(b.speaker.strip())
+            or (result.format == "csif" and b.is_narration and bool(b.raw_header))
+            for _, b in targets
+        )
         apply_meta = not result.metadata.is_empty()
         wrap_enabled = bool(auto_word_wrap)
 
@@ -19701,73 +19862,163 @@ class MisoraApp(tk.Tk):
             else:
                 effective_targets = [(start_idx + k, wrapped_blocks[k]) for k in range(count)]
 
-        self.undo_journal.begin_batch(f"Apply Script ({source_label})")
+        old_meta = self.current_doc.get_metadata()
+        pre_box_count = len(self.current_doc.boxes)
+        saved_records = copy.deepcopy(self.current_doc.records)
+        saved_removed = set(self.current_doc.removed_records)
+        saved_locked_uids = set(getattr(self, "_locked_box_uids", set()))
+        saved_jp_by_uid = dict(getattr(self, "_original_jp_by_uid", {}))
+        saved_box_idx = self.current_box_idx
+        saved_is_box0 = getattr(self, "is_box0_active", False)
+
+        target_snapshots = []
+        for b_idx, new_blk in effective_targets:
+            if b_idx in locked_set:
+                skipped_locked += 1
+                continue
+            old_box = self.current_doc.boxes[b_idx]
+            old_uid = _get_box_uid(old_box)
+            old_seg_texts = [game_to_xuat(s.text) for s in old_box.segs] if len(old_box.segs) > 1 else None
+            if wrap_enabled and self._measure_dialogue_metrics(new_blk.text)["has_line_overflow"]:
+                still_over_3 += 1
+            target_snapshots.append(
+                (b_idx, old_uid, old_box.speaker, old_box.clean_text, old_seg_texts, len(old_box.segs), new_blk)
+            )
+
+        self.undo_journal.begin_batch(f"Apply Script ({source_label})", file_path=self.current_file_path)
+        with self.undo_journal._lock:
+            batch_start_len = len(self.undo_journal._batch.deltas) if self.undo_journal._batch else 0
+        applied_count = 0
+        meta_applied = False
+        has_changes = False
         try:
-            # Apply metadata if requested and present
-            if apply_meta and not effective_result.metadata.is_empty():
-                old_meta = self.current_doc.get_metadata()
-                self.current_doc.set_metadata(
-                    title=effective_result.metadata.title,
-                    subtitle=effective_result.metadata.subtitle,
-                    summary=effective_result.metadata.summary,
-                )
-                self.undo_journal.record(
+            applied_count = apply_to_document(
+                self.current_doc,
+                effective_result,
+                mode="replace",
+                overflow="ignore",
+                start_box_index=start_idx if not effective_result.is_sparse else 0,
+                apply_speakers=apply_speakers,
+                apply_metadata=apply_meta,
+                locked_indices=locked_set,
+            )
+
+            post_meta = self.current_doc.get_metadata()
+            meta_applied = bool(apply_meta and not effective_result.metadata.is_empty() and post_meta != old_meta)
+
+            resolved_targets = []
+            merged = (len(self.current_doc.boxes) != pre_box_count)
+            for b_idx, old_uid, old_sp, old_tx, old_seg_texts, orig_seg_count, _new_blk in target_snapshots:
+                updated_idx = None
+                updated_box = None
+                if old_uid is not None:
+                    for cur_i, cur_b in enumerate(self.current_doc.boxes):
+                        if _get_box_uid(cur_b) == old_uid:
+                            updated_idx = cur_i
+                            updated_box = cur_b
+                            break
+                if updated_box is None and not merged and 0 <= b_idx < len(self.current_doc.boxes):
+                    updated_idx = b_idx
+                    updated_box = self.current_doc.boxes[b_idx]
+                if updated_box is None or len(updated_box.segs) != orig_seg_count:
+                    merged = True
+                    break
+                resolved_targets.append((updated_idx, old_uid, old_sp, old_tx, old_seg_texts, updated_box))
+
+            pending_deltas: List[Any] = []
+            mutated_box_uids: List[Tuple[int, Optional[int]]] = []
+            if meta_applied:
+                pending_deltas.append(
                     MetadataDelta(
                         file_path=str(self.current_file_path or ""),
                         old_title=old_meta.get("title", ""),
                         old_subtitle=old_meta.get("subtitle", ""),
                         old_summary=old_meta.get("summary", ""),
-                        new_title=effective_result.metadata.title or "",
-                        new_subtitle=effective_result.metadata.subtitle or "",
-                        new_summary=effective_result.metadata.summary or "",
+                        new_title=post_meta.get("title", ""),
+                        new_subtitle=post_meta.get("subtitle", ""),
+                        new_summary=post_meta.get("summary", ""),
                     )
                 )
 
-            # Record box-level deltas in undo journal
-            for b_idx, new_blk in effective_targets:
-                if b_idx in locked_set:
-                    skipped_locked += 1
-                    continue
-                old_box = self.current_doc.boxes[b_idx]
-                new_sp = new_blk.speaker if (apply_speakers and new_blk.speaker) else old_box.speaker
-                old_uid = old_box.segs[0].record.uid if old_box.segs and old_box.segs[0].record else old_box.uid
-                old_segs = [s.text for s in old_box.segs] if len(old_box.segs) > 1 else None
-                new_segs = [new_blk.text] if len(old_box.segs) > 1 else None
-                if wrap_enabled and self._measure_dialogue_metrics(new_blk.text)["has_line_overflow"]:
-                    still_over_3 += 1
-                self.undo_journal.record(
-                    BoxEditDelta(
-                        box_index=b_idx,
-                        old_speaker=old_box.speaker,
-                        new_speaker=new_sp,
-                        old_text=old_box.clean_text,
-                        new_text=new_blk.text,
+            if merged:
+                new_box_idx = max(0, min(saved_box_idx, len(self.current_doc.boxes) - 1)) if self.current_doc.boxes else 0
+                pending_deltas.append(
+                    DocumentRecordsDelta(
                         file_path=str(self.current_file_path or ""),
-                        box_uid=old_uid,
-                        old_seg_texts=old_segs,
-                        new_seg_texts=new_segs,
-                        source="paste_script",
+                        old_records=saved_records,
+                        new_records=copy.deepcopy(self.current_doc.records),
+                        old_removed_records=saved_removed,
+                        new_removed_records=set(self.current_doc.removed_records),
+                        old_box_idx=saved_box_idx,
+                        new_box_idx=new_box_idx,
+                        old_is_box0=saved_is_box0,
+                        new_is_box0=saved_is_box0,
+                        old_locked_uids=saved_locked_uids,
+                        new_locked_uids=set(getattr(self, "_locked_box_uids", saved_locked_uids)),
+                        old_jp_by_uid=saved_jp_by_uid,
+                        new_jp_by_uid=dict(getattr(self, "_original_jp_by_uid", saved_jp_by_uid)),
                     )
                 )
+                for _b_idx, old_uid, _osp, _otx, _osegs, _osc, _nblk in target_snapshots:
+                    if old_uid is None:
+                        continue
+                    for cur_i, cur_b in enumerate(self.current_doc.boxes):
+                        if any(getattr(s.record, "uid", None) == old_uid for s in cur_b.segs):
+                            mutated_box_uids.append((cur_i, _get_box_uid(cur_b)))
+                            break
+            else:
+                for updated_idx, old_uid, old_sp, old_tx, old_seg_texts, updated_box in resolved_targets:
+                    new_sp = updated_box.speaker
+                    new_tx = updated_box.clean_text
+                    new_seg_texts = [game_to_xuat(s.text) for s in updated_box.segs] if len(updated_box.segs) > 1 else None
+                    if new_sp == old_sp and new_tx == old_tx and new_seg_texts == old_seg_texts:
+                        continue
+                    pending_deltas.append(
+                        BoxEditDelta(
+                            box_index=updated_idx,
+                            old_speaker=old_sp,
+                            new_speaker=new_sp,
+                            old_text=old_tx,
+                            new_text=new_tx,
+                            file_path=str(self.current_file_path or ""),
+                            box_uid=old_uid,
+                            old_seg_texts=old_seg_texts,
+                            new_seg_texts=new_seg_texts,
+                            source="paste_script",
+                        )
+                    )
+                    mutated_box_uids.append((updated_idx, _get_box_uid(updated_box)))
 
-            applied_count = apply_to_document(
-                self.current_doc,
-                effective_result,
-                mode="replace",
-                start_box_index=start_idx if not effective_result.is_sparse else 0,
-                apply_speakers=apply_speakers,
-                apply_metadata=apply_meta,
-                locked_indices=locked_set,
-            )
-            for b_idx, _ in effective_targets:
-                if b_idx not in locked_set:
-                    self._modified_boxes.add(b_idx)
+            for d_obj in pending_deltas:
+                self.undo_journal.record(d_obj)
+
+            has_changes = bool(pending_deltas)
+            if mutated_box_uids:
+                if not hasattr(self, "_modified_box_uids"):
+                    self._modified_box_uids = set()
+                for m_idx, m_uid in mutated_box_uids:
+                    self._modified_boxes.add(m_idx)
+                    if m_uid is not None:
+                        self._modified_box_uids.add(m_uid)
+        except Exception as ex:
+            self.current_doc.records = saved_records
+            self.current_doc.removed_records = saved_removed
+            self.current_doc._rebuild_boxes()
+            with self.undo_journal._lock:
+                if self.undo_journal._batch is not None:
+                    del self.undo_journal._batch.deltas[batch_start_len:]
+            self.logger.exception("Failed applying script paste:", ex)
+            self.set_status(f"Failed applying script paste: {ex}", is_error=True)
+            messagebox.showerror("Paste Failed", f"Failed to apply script:\n{ex}")
+            return False
         finally:
             self.undo_journal.end_batch()
 
-        self._mark_document_dirty(self.current_file_path)
-        self._dirty_state_changed()
-        self._update_views()
+        if applied_count > 0 or meta_applied:
+            if has_changes:
+                self._mark_document_dirty(self.current_file_path)
+            self._dirty_state_changed()
+            self._update_views()
         msg = f"✓ Applied script across {applied_count} boxes"
         if skipped_locked > 0:
             msg += f" ({skipped_locked} locked boxes preserved)"
@@ -20817,10 +21068,18 @@ class ScriptPastePreviewDialog(tk.Toplevel):
         blocks = self.result.blocks
         if self.result.is_sparse:
             self.count = len(blocks)
-            has_speakers = any(bool(b.speaker.strip()) for b in blocks)
+            has_speakers = any(
+                bool(b.speaker.strip())
+                or (self.result.format == "csif" and b.is_narration and bool(b.raw_header))
+                for b in blocks
+            )
         else:
             self.count = min(len(blocks), max(0, total_doc_boxes - start_idx))
-            has_speakers = any(bool(b.speaker.strip()) for b in blocks[:self.count])
+            has_speakers = any(
+                bool(b.speaker.strip())
+                or (self.result.format == "csif" and b.is_narration and bool(b.raw_header))
+                for b in blocks[:self.count]
+            )
         has_meta = not self.result.metadata.is_empty()
 
         self.var_apply_speakers = tk.BooleanVar(master=self, value=has_speakers)
diff --git a/tests/test_stab_w1_03_speaker_paste_undo.py b/tests/test_stab_w1_03_speaker_paste_undo.py
new file mode 100644
index 0000000..c75b2cf
--- /dev/null
+++ b/tests/test_stab_w1_03_speaker_paste_undo.py
@@ -0,0 +1,571 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+tests/test_stab_w1_03_speaker_paste_undo.py
+===================================================
+STAB-W1-03 regression suite covering MAP-016 (apply-path multi-segment
+flattening in _commit_speaker_edit and _show_paste_preview_and_apply) and
+MAP-065 (undo-path missing old_seg_texts/new_seg_texts & pre-mutation recording
+in _commit_speaker_edit).
+
+Windows GDI Budget: 1 shared MisoraApp root (setUpClass/tearDownClass).
+"""
+
+import gc
+import shutil
+import sys
+import tempfile
+import tkinter as tk
+import unittest
+from pathlib import Path
+from typing import Optional
+from unittest.mock import patch
+
+_REPO = Path(__file__).resolve().parent.parent
+if str(_REPO) not in sys.path:
+    sys.path.insert(0, str(_REPO))
+
+import misora  # noqa: E402
+from core.script_codec import parse  # noqa: E402
+from core.story_ast import Record, StoryDocument, game_to_xuat  # noqa: E402
+from core.undo_journal import BoxEditDelta, DocumentRecordsDelta  # noqa: E402
+
+
+def _get_box_uid(box):
+    """Mirror misora._get_box_uid for test assertions."""
+    if box and hasattr(box, "segs") and box.segs and hasattr(box.segs[0], "record"):
+        return box.segs[0].record.uid
+    return None
+
+
+def _make_multiseg_doc(seg0_text: str, seg1_text: str, speaker: str = "Pecorine") -> StoryDocument:
+    """Build a 1-box, 2-segment StoryDocument."""
+    return StoryDocument([
+        Record(cmd_id=6, cmd_name="print", args=[speaker, seg0_text]),
+        Record(cmd_id=6, cmd_name="print", args=[speaker, seg1_text]),
+    ])
+
+
+class TestStabW103SpeakerPasteUndo(unittest.TestCase):
+    """STAB-W1-03 regression suite: speaker rename & paste-script multi-seg + transactional undo."""
+
+    app: Optional[misora.MisoraApp] = None
+    _orig_config_path = None
+    _tmp_dir: Optional[Path] = None
+
+    @classmethod
+    def setUpClass(cls) -> None:
+        cls._tmp_dir = Path(tempfile.mkdtemp(prefix="misora_stab_w1_03_"))
+        cls._orig_config_path = misora.CONFIG_PATH
+        tmp_config = cls._tmp_dir / "misora_config.json"
+        tmp_config.write_text("{}", encoding="utf-8")
+        misora.CONFIG_PATH = tmp_config
+        try:
+            cls.app = misora.MisoraApp(restore_session=False, show_splash=False)
+            cls.app.withdraw()
+            cls.app.backup_folder = str(cls._tmp_dir / "backups")
+        except Exception:
+            if cls.app is not None:
+                try:
+                    cls.app.destroy()
+                except Exception:
+                    pass
+                cls.app = None
+            raise
+
+    @classmethod
+    def tearDownClass(cls) -> None:
+        try:
+            app_ref = cls.app
+            if app_ref is not None:
+                cls.app = None
+                try:
+                    app_ref.destroy()
+                except Exception:
+                    pass
+            if getattr(tk, "_default_root", None) is app_ref:
+                tk._default_root = None
+        finally:
+            misora.CONFIG_PATH = cls._orig_config_path
+            if cls._tmp_dir is not None and cls._tmp_dir.exists():
+                shutil.rmtree(cls._tmp_dir, ignore_errors=True)
+            gc.collect()
+
+    @staticmethod
+    def _reset_app_state(app: misora.MisoraApp) -> None:
+        app.current_doc = None
+        app.current_file_path = None
+        app.open_documents.clear()
+        app.is_dirty = False
+        app.is_bundle_file = False
+        app.current_box_idx = 0
+        app.is_box0_active = False
+        app.current_unity_env = None
+        app.current_text_obj = None
+        app._plain_text_content = ""
+        app._qe_session = None
+        app.var_sync_xuat.set(False)
+        app.xuat_search_roots = []
+        app.var_continuous_view.set(False)
+        app.var_preview_compiled.set(False)
+        app._locked_boxes.clear()
+        app._locked_box_uids.clear()
+        app._modified_boxes.clear()
+        app._modified_box_uids.clear()
+        app._original_jp_by_uid.clear()
+        app._original_box_texts.clear()
+        app._selected_boxes.clear()
+        app._original_metadata_by_path.clear()
+        app._saved_state_checkpoints.clear()
+        app.undo_journal.clear()
+        app.sync_manager.clear_jp_keys()
+        app._is_speaker_pinned = False
+        app._pinned_speaker_name = None
+        app._suppress_continuous_events = False
+        app._suppress_qe_events = False
+        app._current_edit_source = "keyboard"
+        if hasattr(app, "_close_speaker_autocomplete"):
+            app._close_speaker_autocomplete()
+        if getattr(app, "speaker_var", None) is not None:
+            app.speaker_var.set("")
+        if getattr(app, "txt_dialogue", None) is not None and app.txt_dialogue.winfo_exists():
+            app.txt_dialogue.config(state="normal")
+            app.txt_dialogue.delete("1.0", tk.END)
+            app.txt_dialogue.edit_modified(False)
+        if hasattr(app, "_dismiss_toast"):
+            app._dismiss_toast()
+        app.var_case.set(False)
+        app.var_regex.set(False)
+        app.var_ignore_ws.set(False)
+        app.scope_var.set("current")
+        app.search_var.set("")
+        app.replace_var.set("")
+
+    def setUp(self) -> None:
+        app = self.__class__.app
+        assert app is not None, "MisoraApp not initialized"
+        self._reset_app_state(app)
+        self.assertEqual(app.undo_journal._batch_depth, 0)
+        self.assertIsNone(app.undo_journal._batch)
+
+    def tearDown(self) -> None:
+        app = self.__class__.app
+        if app is not None:
+            try:
+                self.assertEqual(app.undo_journal._batch_depth, 0)
+                self.assertIsNone(app.undo_journal._batch)
+            finally:
+                self._reset_app_state(app)
+
+    # ------------------------------------------------------------------
+    # Test 01: Full pipeline (Speaker Rename -> Apply -> Undo -> Redo -> Save -> Reload)
+    # ------------------------------------------------------------------
+    def test_01_multiseg_speaker_rename_apply_undo_redo_save_reload_and_noop_focusout(self) -> None:
+        """Multi-seg Speaker Rename -> Undo -> Redo -> Save -> Reload + {playername}/{0} & FocusOut."""
+        app = self.__class__.app
+        doc_init = StoryDocument([
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Hello {0}\\nseg0 "]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "World {0}\\nseg1"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["{0}", "Second box {0}"]),
+        ])
+        doc_init.break_char = "\\n"
+        v2_path = self.__class__._tmp_dir / "speaker_pipeline.txt"
+        v2_path.write_text(doc_init.to_v2_text(), encoding="utf-8")
+
+        app.open_file(v2_path)
+        self.assertIsNotNone(app.current_doc)
+        self.assertEqual(len(app.current_doc.boxes), 2)
+        self.assertEqual(len(app.current_doc.boxes[0].segs), 2)
+
+        # Verify non-trivial s.text != game_to_xuat(s.text)
+        for seg in app.current_doc.boxes[0].segs:
+            self.assertNotEqual(seg.text, game_to_xuat(seg.text))
+        orig_seg_texts = [game_to_xuat(s.text) for s in app.current_doc.boxes[0].segs]
+
+        # {playername}/{0} no-op syncs speaker_var to old_sp, and FocusOut on unmodified locked box emits no toast
+        app.current_box_idx = 1
+        app._update_views()
+        self.assertEqual(app.current_doc.boxes[1].speaker, "{0}")
+        app.speaker_var.set("{playername}")
+        self.assertFalse(app._commit_speaker_edit(source="keyboard"))
+        self.assertEqual(app.speaker_var.get(), "{0}")
+        self.assertFalse(app.undo_journal.can_undo(v2_path))
+
+        app.on_toggle_lock_current_box()
+        self.assertTrue(app.is_box_locked(1))
+        with patch.object(app, "show_toast", wraps=app.show_toast) as spy_toast:
+            self.assertFalse(app._commit_speaker_edit(source="focusout"))
+        spy_toast.assert_not_called()
+        app.on_toggle_lock_current_box()
+
+        # Navigate back to Box 0 and rename speaker
+        app.current_box_idx = 0
+        app._update_views()
+        box0_uid = _get_box_uid(app.current_doc.boxes[0])
+        app.speaker_var.set("Kokkoro")
+        committed = app._commit_speaker_edit(source="keyboard")
+        self.assertTrue(committed)
+        self.assertEqual(app.current_doc.boxes[0].speaker, "Kokkoro")
+        self.assertEqual(len(app.current_doc.boxes[0].segs), 2)
+        self.assertEqual([game_to_xuat(s.text) for s in app.current_doc.boxes[0].segs], orig_seg_texts)
+        self.assertIn(box0_uid, app._modified_box_uids)
+
+        # Undo -> restores Pecorine and both segments
+        app.on_undo()
+        self.assertEqual(app.current_doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual(len(app.current_doc.boxes[0].segs), 2)
+        self.assertEqual([game_to_xuat(s.text) for s in app.current_doc.boxes[0].segs], orig_seg_texts)
+
+        # Redo -> restores Kokkoro and both segments
+        app.on_redo()
+        self.assertEqual(app.current_doc.boxes[0].speaker, "Kokkoro")
+        self.assertEqual(len(app.current_doc.boxes[0].segs), 2)
+        self.assertEqual([game_to_xuat(s.text) for s in app.current_doc.boxes[0].segs], orig_seg_texts)
+
+        # Verify speaker_var == box.speaker before on_save()
+        self.assertEqual(app.speaker_var.get(), app.current_doc.boxes[0].speaker)
+        self.assertTrue(app.on_save())
+
+        reloaded = StoryDocument.from_v2_text(v2_path.read_text(encoding="utf-8"))
+        self.assertEqual(reloaded.boxes[0].speaker, "Kokkoro")
+        self.assertEqual(len(reloaded.boxes[0].segs), 2)
+        self.assertEqual([game_to_xuat(s.text) for s in reloaded.boxes[0].segs], orig_seg_texts)
+
+    # ------------------------------------------------------------------
+    # Test 02: Real-widget pure rename vs pre-rename text edit & pin safety
+    # ------------------------------------------------------------------
+    def test_02_real_widget_pure_rename_vs_pre_rename_text_edit_and_pin_safety(self) -> None:
+        """Pure rename syncs txt_dialogue (no phantom Undo); failure preserves Speaker Pin; text edit preserved."""
+        app = self.__class__.app
+        doc = _make_multiseg_doc("Seg0 {0}\\nfirst", "Seg1 {0}\\nsecond", speaker="Pecorine")
+        doc.break_char = "\\n"
+        fp = (self.__class__._tmp_dir / "widget_sync.unity3d").resolve()
+        app.current_doc = doc
+        app.current_file_path = fp
+        app.undo_journal.set_active_file(fp)
+        app.current_box_idx = 0
+        app._update_views()
+
+        orig_seg_texts = [game_to_xuat(s.text) for s in doc.boxes[0].segs]
+
+        # Part A: Pure rename with {0} normalized form in txt_dialogue -> synced to clean_text, no phantom Undo
+        app._on_toggle_pin_speaker()
+        self.assertTrue(app._is_speaker_pinned)
+        app.txt_dialogue.delete("1.0", tk.END)
+        app.txt_dialogue.insert("1.0", "Seg0 {0}\nfirstSeg1 {0}\nsecond")
+        app.speaker_var.set("Kyaru")
+
+        self.assertTrue(app._commit_speaker_edit(source="keyboard"))
+        self.assertFalse(app._is_speaker_pinned)
+        self.assertEqual(doc.boxes[0].speaker, "Kyaru")
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+        self.assertEqual(app.txt_dialogue.get("1.0", "end-1c"), doc.boxes[0].clean_text)
+        self.assertFalse(bool(app.txt_dialogue.edit_modified()))
+
+        app.on_undo()
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+        self.assertFalse(app.undo_journal.can_undo(fp))
+
+        # Part B: Journal failure rolls back AST and keeps Speaker Pin intact
+        app._on_toggle_pin_speaker()
+        self.assertTrue(app._is_speaker_pinned)
+        app.speaker_var.set("Kokkoro")
+        with patch.object(app.undo_journal, "record", side_effect=RuntimeError("journal fail")):
+            res = app._commit_speaker_edit(source="keyboard")
+        self.assertFalse(res)
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual(app.speaker_var.get(), "Pecorine")
+        self.assertTrue(app._is_speaker_pinned)
+        self.assertEqual(app._pinned_speaker_name, "Pecorine")
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+        app._reset_speaker_pin(notify=False)
+
+        # Part C: Genuine pre-rename widget text edit -> preserves typed text & restores both segments on Undo
+        app.txt_dialogue.delete("1.0", tk.END)
+        app.txt_dialogue.insert("1.0", "Edited widget text before rename")
+        app.speaker_var.set("Kokkoro")
+        self.assertTrue(app._commit_speaker_edit(source="edit_then_rename"))
+        self.assertEqual(doc.boxes[0].speaker, "Kokkoro")
+        self.assertEqual(doc.boxes[0].clean_text, "Edited widget text before rename")
+
+        app.on_undo()
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual(len(doc.boxes[0].segs), 2)
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+
+    # ------------------------------------------------------------------
+    # Test 03: MAP-065 permanent post-patch probe
+    # ------------------------------------------------------------------
+    def test_03_map065_permanent_post_patch_probe(self) -> None:
+        """Permanent MAP-065 probe: caller passes orig_seg_texts, delta carries clean/XUAT seg_texts."""
+        app = self.__class__.app
+        doc = _make_multiseg_doc("Alpha {0}\\nseg0", "Beta {0}\\nseg1", speaker="Pecorine")
+        doc.break_char = "\\n"
+        fp = (self.__class__._tmp_dir / "map065_probe.unity3d").resolve()
+        app.current_doc = doc
+        app.current_file_path = fp
+        app.undo_journal.set_active_file(fp)
+        app.current_box_idx = 0
+        app._update_views()
+
+        orig_seg_texts = [game_to_xuat(s.text) for s in doc.boxes[0].segs]
+        observed_caller_seg_texts = []
+        orig_inject = doc.inject_box
+
+        def spy_inject(box_index, new_speaker, new_text, fill="", seg_texts=None):
+            observed_caller_seg_texts.append(seg_texts)
+            return orig_inject(box_index, new_speaker, new_text, fill=fill, seg_texts=seg_texts)
+
+        app.speaker_var.set("Kokkoro")
+        doc.inject_box = spy_inject
+        try:
+            committed = app._commit_speaker_edit(source="keyboard")
+        finally:
+            doc.inject_box = orig_inject
+
+        self.assertTrue(committed)
+        self.assertEqual(observed_caller_seg_texts, [orig_seg_texts])
+        self.assertEqual(len(doc.boxes[0].segs), 2)
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+
+        with app.undo_journal._lock:
+            state = app.undo_journal._get_state(fp)
+            self.assertEqual(len(state.undo_stack), 1)
+            delta = state.undo_stack[-1].deltas[0]
+        self.assertIsInstance(delta, BoxEditDelta)
+        self.assertEqual(delta.old_seg_texts, orig_seg_texts)
+        self.assertEqual(delta.new_seg_texts, orig_seg_texts)
+
+        app.on_undo()
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+
+        app.on_redo()
+        self.assertEqual(doc.boxes[0].speaker, "Kokkoro")
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+
+    # ------------------------------------------------------------------
+    # Test 04: Pure @@_ narration paste & @@!title-only metadata paste
+    # ------------------------------------------------------------------
+    def test_04_pure_narration_paste_and_partial_metadata_only_paste(self) -> None:
+        """Pure @@_ narration converts speaker to '' (and dialog default); @@!title preserves subtitle/summary."""
+        app = self.__class__.app
+        doc = StoryDocument([
+            Record(cmd_id=0, cmd_name="fade", args=["OrigTitle"]),
+            Record(cmd_id=1, cmd_name="log", args=["OrigSum"]),
+            Record(cmd_id=32, cmd_name="cmd_32", args=["OrigSub"]),
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "Spoken line"]),
+        ])
+        fp = (self.__class__._tmp_dir / "narr_meta.unity3d").resolve()
+        app.current_doc = doc
+        app.current_file_path = fp
+        app.undo_journal.set_active_file(fp)
+        app.current_box_idx = 0
+        app._update_views()
+
+        # ScriptPastePreviewDialog defaults: True for @@_ CSIF narration, False for plain text
+        dlg_csif = misora.ScriptPastePreviewDialog(app, parse("@@_\nNarrated line\n"), start_idx=0)
+        try:
+            self.assertTrue(dlg_csif.apply_speakers)
+        finally:
+            dlg_csif.destroy()
+        dlg_plain = misora.ScriptPastePreviewDialog(app, parse("Plain line"), start_idx=0)
+        try:
+            self.assertFalse(dlg_plain.apply_speakers)
+        finally:
+            dlg_plain.destroy()
+
+        # Pure @@_ narration paste (confirm=False)
+        self.assertTrue(app._show_paste_preview_and_apply("@@_\nNarrated line\n", confirm=False))
+        self.assertEqual(doc.boxes[0].speaker, "")
+        self.assertEqual(doc.boxes[0].kind, "tag")
+        self.assertEqual(doc.boxes[0].clean_text, "Narrated line")
+
+        app.on_undo()
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual(doc.boxes[0].kind, "print")
+        self.assertEqual(doc.boxes[0].clean_text, "Spoken line")
+
+        app.on_redo()
+        self.assertEqual(doc.boxes[0].speaker, "")
+        self.assertEqual(doc.boxes[0].kind, "tag")
+        self.assertEqual(doc.boxes[0].clean_text, "Narrated line")
+
+        # Partial @@!title-only metadata paste preserves untouched subtitle & summary across Undo/Redo
+        self.assertTrue(app._show_paste_preview_and_apply("@@!title\nNewTitle\n", confirm=False))
+        self.assertEqual(doc.get_metadata(), {"title": "NewTitle", "subtitle": "OrigSub", "summary": "OrigSum"})
+
+        app.on_undo()
+        self.assertEqual(doc.get_metadata(), {"title": "OrigTitle", "subtitle": "OrigSub", "summary": "OrigSum"})
+
+        app.on_redo()
+        self.assertEqual(doc.get_metadata(), {"title": "NewTitle", "subtitle": "OrigSub", "summary": "OrigSum"})
+
+    # ------------------------------------------------------------------
+    # Test 05: Partial multi-box apply failure & mid-batch journal rollback
+    # ------------------------------------------------------------------
+    def test_05_paste_partial_apply_and_mid_batch_journal_rollback(self) -> None:
+        """Both apply_to_document() failure and mid-batch record() failure roll back losslessly."""
+        app = self.__class__.app
+        doc = StoryDocument([
+            Record(cmd_id=0, cmd_name="fade", args=["SafeTitle"]),
+            Record(cmd_id=6, cmd_name="print", args=["S0", "Orig box 0"]),
+            Record(cmd_id=10, cmd_name="touch", args=[]),
+            Record(cmd_id=6, cmd_name="print", args=["S1", "Seg0 {0}"]),
+            Record(cmd_id=6, cmd_name="print", args=["S1", "Seg1"]),
+        ])
+        fp = (self.__class__._tmp_dir / "rollback.unity3d").resolve()
+        app.current_doc = doc
+        app.current_file_path = fp
+        app.undo_journal.set_active_file(fp)
+        app.current_box_idx = 0
+        app._update_views()
+
+        orig_rec_count = len(doc.records)
+        orig_b0 = (doc.boxes[0].speaker, doc.boxes[0].clean_text)
+        orig_b1_segs = [game_to_xuat(s.text) for s in doc.boxes[1].segs]
+        payload = "@@!title\nHacked\n@@New0\nChanged 0\n@@New1\nChanged 1\n"
+
+        # (a) Partial multi-box failure inside apply_to_document() (call 2 raises)
+        call_cnt = [0]
+        orig_inject = doc.inject_box
+
+        def fail_second_inject(idx, *a, **kw):
+            call_cnt[0] += 1
+            if call_cnt[0] == 2:
+                raise RuntimeError("Simulated partial apply error")
+            return orig_inject(idx, *a, **kw)
+
+        with (
+            patch.object(doc, "inject_box", side_effect=fail_second_inject),
+            patch("misora.messagebox.showerror") as mock_err,
+        ):
+            ok = app._show_paste_preview_and_apply(payload, confirm=False)
+
+        self.assertFalse(ok)
+        mock_err.assert_called_once()
+        self.assertEqual(app.undo_journal._batch_depth, 0)
+        self.assertFalse(app.undo_journal.can_undo(fp))
+        self.assertEqual(len(doc.records), orig_rec_count)
+        self.assertEqual(doc.get_metadata()["title"], "SafeTitle")
+        self.assertEqual((doc.boxes[0].speaker, doc.boxes[0].clean_text), orig_b0)
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[1].segs], orig_b1_segs)
+        self.assertEqual(len(app._modified_box_uids), 0)
+        self.assertFalse(app.is_dirty)
+
+        # (b) Mid-batch undo_journal.record() failure (delta 2 raises)
+        rec_cnt = [0]
+        orig_record = app.undo_journal.record
+
+        def fail_second_record(delta, **kw):
+            rec_cnt[0] += 1
+            if rec_cnt[0] == 2:
+                raise RuntimeError("Simulated journal error")
+            return orig_record(delta, **kw)
+
+        with (
+            patch.object(app.undo_journal, "record", side_effect=fail_second_record),
+            patch("misora.messagebox.showerror") as mock_err2,
+        ):
+            ok2 = app._show_paste_preview_and_apply(payload, confirm=False)
+
+        self.assertFalse(ok2)
+        mock_err2.assert_called_once()
+        self.assertEqual(app.undo_journal._batch_depth, 0)
+        self.assertFalse(app.undo_journal.can_undo(fp))
+        self.assertEqual(len(doc.records), orig_rec_count)
+        self.assertEqual(doc.get_metadata()["title"], "SafeTitle")
+        self.assertEqual((doc.boxes[0].speaker, doc.boxes[0].clean_text), orig_b0)
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[1].segs], orig_b1_segs)
+        self.assertEqual(len(app._modified_box_uids), 0)
+        self.assertFalse(app.is_dirty)
+
+    # ------------------------------------------------------------------
+    # Test 06: Multi-segment Paste-Script & adjacent same-speaker merge
+    # ------------------------------------------------------------------
+    def test_06_multiseg_paste_script_and_adjacent_same_speaker_merge(self) -> None:
+        """Multi-seg Paste-Script preserves N-seg delta parity; adjacent print->print merge uses DocumentRecordsDelta."""
+        app = self.__class__.app
+        doc = _make_multiseg_doc("Orig {0}\\nA", "Orig {0}\\nB", speaker="Pecorine")
+        doc.break_char = "\\n"
+        fp = (self.__class__._tmp_dir / "paste_multiseg.unity3d").resolve()
+        app.current_doc = doc
+        app.current_file_path = fp
+        app.undo_journal.set_active_file(fp)
+        app.current_box_idx = 0
+        app._update_views()
+
+        orig_seg_texts = [game_to_xuat(s.text) for s in doc.boxes[0].segs]
+        self.assertTrue(app._show_paste_preview_and_apply("@@Kokkoro\nPasted {0}\nLine\n", confirm=False))
+
+        self.assertEqual(doc.boxes[0].speaker, "Kokkoro")
+        self.assertEqual(len(doc.boxes[0].segs), 2)
+        with app.undo_journal._lock:
+            state = app.undo_journal._get_state(fp)
+            delta = state.undo_stack[-1].deltas[0]
+        self.assertIsInstance(delta, BoxEditDelta)
+        self.assertEqual(delta.old_seg_texts, orig_seg_texts)
+        self.assertEqual(len(delta.new_seg_texts), len(doc.boxes[0].segs))
+        self.assertEqual(delta.new_seg_texts, [game_to_xuat(s.text) for s in doc.boxes[0].segs])
+
+        app.on_undo()
+        self.assertEqual(doc.boxes[0].speaker, "Pecorine")
+        self.assertEqual(len(doc.boxes[0].segs), 2)
+        self.assertEqual([game_to_xuat(s.text) for s in doc.boxes[0].segs], orig_seg_texts)
+
+        app.on_redo()
+        self.assertEqual(doc.boxes[0].speaker, "Kokkoro")
+        self.assertEqual(delta.new_seg_texts, [game_to_xuat(s.text) for s in doc.boxes[0].segs])
+
+        # Adjacent print->print same-speaker merge (no touch#10 breaker) -> DocumentRecordsDelta
+        doc_merge = StoryDocument([
+            Record(cmd_id=6, cmd_name="print", args=["Pecorine", "First {0}"]),
+            Record(cmd_id=6, cmd_name="print", args=["Kokkoro", "Second {0}"]),
+        ])
+        fp2 = (self.__class__._tmp_dir / "merge.unity3d").resolve()
+        app.current_doc = doc_merge
+        app.current_file_path = fp2
+        app.undo_journal.clear()
+        app.undo_journal.set_active_file(fp2)
+        app.current_box_idx = 1
+        app._update_views()
+
+        # (a) Merge via _commit_speaker_edit()
+        app.speaker_var.set("Pecorine")
+        self.assertTrue(app._commit_speaker_edit(source="keyboard"))
+        self.assertEqual(len(doc_merge.boxes), 1)
+        with app.undo_journal._lock:
+            m_delta = app.undo_journal._get_state(fp2).undo_stack[-1].deltas[0]
+        self.assertIsInstance(m_delta, DocumentRecordsDelta)
+
+        app.on_undo()
+        self.assertEqual(len(doc_merge.boxes), 2)
+        self.assertEqual(doc_merge.boxes[0].speaker, "Pecorine")
+        self.assertEqual(doc_merge.boxes[1].speaker, "Kokkoro")
+
+        app.on_redo()
+        self.assertEqual(len(doc_merge.boxes), 1)
+
+        # (b) Merge via _show_paste_preview_and_apply()
+        app.on_undo()
+        app.current_box_idx = 1
+        app._update_views()
+        self.assertTrue(app._show_paste_preview_and_apply("@@Pecorine\nMerged {0}\n", confirm=False))
+        self.assertEqual(len(doc_merge.boxes), 1)
+        with app.undo_journal._lock:
+            p_delta = app.undo_journal._get_state(fp2).undo_stack[-1].deltas[0]
+        self.assertIsInstance(p_delta, DocumentRecordsDelta)
+
+        app.on_undo()
+        self.assertEqual(len(doc_merge.boxes), 2)
+        self.assertEqual(doc_merge.boxes[1].speaker, "Kokkoro")
+        self.assertEqual(doc_merge.boxes[1].clean_text, "Second {playername}")
+
+        app.on_redo()
+        self.assertEqual(len(doc_merge.boxes), 1)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

---

## 6. Placeholder Resolution Checklist (MUST Resolve Before Commit 1)

| Placeholder | File(s) | Resolution Rule |
|---|---|---|
| `<TBD_YYYY_MM_DD>` | `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, `CHANGELOG.md` | Replace with exact execution UTC/local reconciliation date (`YYYY-MM-DD`). |
| `<TBD_NEW_TESTS>` | `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, `CHANGELOG.md` | Replace with actual executed count from `test_stab_w1_03_speaker_paste_undo` (`6` expected). |
| `<TBD_TOTAL_DISCOVERED>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual `countTestCases()` observed post-patch (`558` expected). |
| `<TBD_GATE_PASS>` / `<TBD_GATE_TOTAL>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace with actual targeted 12-suite pass/total counts observed post-patch. |
| `<TBD_REG_PASS>` / `<TBD_REG_TOTAL>` | `PROJECT_STATE.md` | Replace with actual 11-suite regression subset pass/total counts observed post-patch. |
| `<TBD_MONOLITHIC_SUMMARY>` / `<TBD_MONOLITHIC_TABLE>` | `PROJECT_STATE.md`, `CHANGELOG.md` | Replace verbatim with the observed `1x` monolithic `unittest discover -s tests` result (including any pre-existing missing-fixture debt or Windows GDI ceiling). |

---

## 7. Explicit `STAB-W1-04` Handoff Notes (Out of Scope for `STAB-W1-03`)

1. **`on_save()` Fallback Flattening (`misora.py:14332-14358`):**
   - `L14337` (Preview ON), `L14344` (Continuous View), and `L14351` (Dialogue View) call `self.current_doc.inject_box(...)` without `seg_texts`, and `L14336`/`L14343`/`L14350` compare `new_sp != box.speaker` without `PLAYER_PLACEHOLDER_RE` and `new_tx != box.clean_text` without `game_to_xuat`. Handoff to `STAB-W1-04` (`CQ-01` / `DEC-17` caller audit).
2. **Remaining Raw `s.text` Delta/Apply Sites in `misora.py` (vs `game_to_xuat(s.text)`):**
   - `_sync_continuous_box_from_widget`: `L10427`, `L10439`
   - `_on_card_text_edited`: `L10472`, `L10484`
   - `_on_dialogue_edited`: `L13235`, `L13247`
   - `on_replace_next`: `L15571`, `L15586`
   - MTL apply sites: `L18697`/`18706`, `L19054`/`19063`, `L19322`/`19328`, `L19466`/`19469`
   - `ImportFromXUATDialog._on_apply_import`: `L22458`, `L22478`, `L22505`
   - *(Already normalized sites for reference: `_replace_box_preserving_segments` `L15463`, `on_replace_all` `L15701`/`15721`, `_flush_quick_edit_session` `L20177`/`20194`.)*
3. **`MAP-064` Multi-Segment Paste-Script v2 Round-Trip Caveat:**
   - Secondary segments cleared to `""` on Paste-Script cannot round-trip through `to_v2_text()` / `from_v2_text()` until `STAB-W1-04` lands `\e` empty-arg sentinel support in `core/story_ast.py`.

---

## 8. Execution Verification Gates, Step 2 N-4 & Pinned Rollback

1. **Syntax & Byte/EOL Verification (post-edit):**
   - BOM-safe `utf-8-sig` `compile()` across `__init__.py`, `misora.py`, and `tests/test_stab_w1_03_speaker_paste_undo.py` (`py -3.12 -B`).
   - Verify `AGENTS.md <= 6,144` bytes (`LF_only`), `PROJECT_STATE.md <= 15,360` bytes (`CRLF`, `<br>` preserved), `OPEN_ISSUES.md` (`CRLF`), `CHANGELOG.md` (`LF_only`).
   - Verify `countTestCases()` and zero unexpected `core/**` / `assets/**` / `tools/**` edits.
2. **Targeted 12-Suite Regression Gate (`py -3.12 -B -m unittest ... -v`):**
   - New suite:
     `tests.test_stab_w1_03_speaker_paste_undo`
   - Existing regression suites (all 11):
     `tests.test_s7_undo_speaker_safety`, `tests.test_v15_s03_all_script_preview_paste`, `tests.test_p3_s07_undo_locks_raw`, `tests.test_p3_s05_treeview_csif`, `tests.test_v15_s05_speaker_console_about`, `tests.test_v15_s06_tools_word_wrap`, `tests.test_v15_s09_core_fixes_54d`, `tests.test_v15_s10_all_script_quick_edit`, `tests.test_v15_s11c_quick_edit_unified`, `tests.test_phase5_mtl_security_preview`, `tests.test_stab_w1_02_singlefile_replace_undo`
3. **Full Monolithic Discovery (`1x`):**
   - `py -3.12 -B -m unittest discover -s tests -v` (record exact totals + any `storydata_1001005.unity3d` fixture debt or Windows GDI ceiling).
4. **Commit 1 (7 allowlisted files ONLY)** after filling Section 6 placeholders with actual observed counts.
5. **Step 2 (Post-Commit N-4, NO version bump):**
   - Run `py -3.12 -B tools/generate_symbol_index.py`
   - Run `py -3.12 -B tools/generate_symbol_index.py --check` -> require `CHECK PASS`
   - Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
6. **Pinned Rollback Target:**
   - Rollback to exact pre-session baseline `HEAD` `7137846c4b71b3146328dfe66522bc2de5867cc1` (preserving untracked local files).

---

STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED
