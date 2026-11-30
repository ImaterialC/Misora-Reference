# STAB-W1-01 Implementation Plan — Multi-File Replace All Lock Safety, Scan Errors & Cache Refresh

**Status:** `/plan` (STRICT READ-ONLY — awaiting Gatekeeper Audit & explicit Project Lead `Proceed`)  
**Target Internal Stabilization Version:** `1.4.15.4` *(project-specific four-part stabilization versioning — NOT SemVer 2.0.0; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)*  
**Grounded In:** `Misora_Stabilization_Blueprints_v2_2/03_BLUEPRINT_WAVE1_DATA_SAFETY_PART1_REPLACE_AST_SPEAKER.md` (`STAB-W1-01`: `MAP-010`, `MAP-011`, `DEC-21`)  
**Repo A (`D:\Misora-Editor`) Pinned Baseline:** branch `main`, HEAD `0bf13422f32b02ac9cabb0d5b10b491050bf3ec1` (`v1.4.15.3`, post-`STAB-W0-03` + `PRE-W1-DOCS`)  
**Audit Map Provenance (`MASTER_AUDIT_MAP.md`):** `63035967a5d1ab11c4a42c3fd1d8e4c248e98eee` (short `63035967`)

---

## 1. Mandatory Preflight Record (Observed Verbatim at `0bf13422`)

| Check | Observed Result |
|---|---|
| Repo A branch & HEAD | `main` @ `0bf13422f32b02ac9cabb0d5b10b491050bf3ec1` |
| Repo A working tree (`git status --short --untracked-files=all`) | Empty (clean) |
| `__init__.__version__` | `"1.4.15.3"` |
| `unittest` discovery (`countTestCases()`) | `537` |
| `py -3.12 -B tools/generate_symbol_index.py --check` | `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md` |
| `Test-Path D:\Misora-Editor\tests\test_stab_w1_01_multifile_replace_safety.py -PathType Leaf` | `False` (`CREATE ONLY`) |
| `pre_pyc_count` (`*.pyc` across `D:\Misora-Editor`) | `125` |
| `DEC-21` in `docs/project/DECISIONS.md` (line 28) | `ACTIVE` (`stale_disk_diverged` save guard) |
| Unopened `.misora` lock store grep (`.py` excl. tests) | Confirmed `.misora` exists only as explicit user workspace session (`core/workspace.py`, `on_open_project`/`on_save_project`); zero implicit unopened `.misora` lock store in production code. |

### Baseline Byte Sizes & Native EOL Profiles (`0bf13422`)

| File | Bytes | CRLF | LF_only | bare_CR |
|---|---:|---:|---:|---:|
| `__init__.py` | 55 | 2 | 0 | 0 |
| `misora.py` | 1,109,899 | 24,137 | 0 | 0 |
| `AGENTS.md` | 5,227 | 0 | 46 | 0 |
| `PROJECT_STATE.md` | 5,864 | 62 | 0 | 0 |
| `docs/project/OPEN_ISSUES.md` | 39,852 | 227 | 0 | 0 |
| `CHANGELOG.md` | 143,565 | 0 | 772 | 0 |

### Live Code & Existing Regression Test Findings (`0bf13422`)

- **`misora.py` anchored symbols:**
  - `get_document_stable_locks()` (`L1563-1577`), `restore_stable_locks()` (`L1580-1603`), `_get_box_uid()` (`L1541-1550`)
  - `_resync_box_indices_from_uids()` (`L13494-13506`)
  - `on_save()` (`L13978-14135`), `_save_active_document_state()` (`L14137-14174`), `_find_open_doc_key()` (`L14176-14191`), `_save_document_entry()` (`L14193-14278`)
  - `_apply_compiled_replacement()` (`L15052-15097`), `on_replace_all()` (`L15256-15602`: scan loop `L15408-15440` with silent `except Exception: pass` at `L15439-15440`, `BUG-24` dirty guard `L15447-15467` with exact title `"Unsaved Changes in Open Files"`, bundle replace loop `L15490-15526` using flat `box.clean_text` + `doc.inject_box(idx, None, new_box_tx)`, post-write cache refresh `L15553-15586` dropping `locked_box_uids`/`original_jp_by_uid`/`sync_manager` cache and swallowing refresh errors at `L15576-15577`)
  - `_prune_document_caches()` (`L16190-16277`)
  - `core/xunity_sync.py`: `XUnitySyncManager.register_jp_key()`, `register_jp_keys()`, `unregister_jp_keys()` (`L168-199`)
- **Existing regression tests (`test_p3_s09_replace_all_backups.py`, `test_s5_bulk_replace_safety.py`, `test_s9b_replace_all_bundle_safety.py`):**
  - `test_p3_s09` (`test_probe_1c`, `test_probe_1e`) mocks `misora.load_bundle_story`, `misora.save_bundle_story`, `misora.dispose_unity_env`, `misora.messagebox.askyesno(return_value=True)`, and `misora.messagebox.showinfo`. In `test_probe_1c`, `load_bundle_story` returns the same `doc` instance stored in `open_documents[bundle_path]`. In `test_probe_1e`, `open_documents` contains an inactive bundle with no `locked_box_uids` key.
  - `test_s5` `_build_headless_app()` uses `MisoraApp.__new__(MisoraApp)` without `sync_manager` or `_locked_box_uids` initialized, and mocks `messagebox.askyesno(return_value=True)` / `showinfo`.
  - `test_s9b` uses `MisoraApp(show_splash=False)` with `storydata_1001005.unity3d` (skipped when absent) and tests `BulkFileDelta` rollback.

---

## 2. Scope & Strict Exclusions

- **IN SCOPE (Commit 1 — EXACTLY 7 files):**
  1. `__init__.py` (`__version__ = "1.4.15.4"`)
  2. `misora.py` (`MAP-010`, `MAP-011`, `DEC-21`)
  3. `tests/test_stab_w1_01_multifile_replace_safety.py` (`CREATE ONLY`, 8 regression tests)
  4. `AGENTS.md` (§8 ONLY, `<= 6,144` bytes)
  5. `PROJECT_STATE.md` (`<= 15,360` bytes; post-verification placeholders; next planned work -> `STAB-W1-02` `STAB-EXTRA-01`)
  6. `docs/project/OPEN_ISSUES.md` (close `MAP-010`, `MAP-011` with post-verification placeholders)
  7. `CHANGELOG.md` (`1.4.15.4` — Internal Stabilization Patch, NOT a Public Release)
- **IN SCOPE (Step 2 — Post-Commit N-4, NO version bump):**
  - `py -3.12 -B tools/generate_symbol_index.py` + `--check` (`CHECK PASS`), committing ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md`.
- **STRICTLY OUT OF SCOPE:**
  - Single-file Replace All (`STAB-EXTRA-01` -> `STAB-W1-02`)
  - `MAP-016` / `MAP-065` (`STAB-W1-03`)
  - `CQ-01` `inject_box()` `ValueError` (`STAB-W1-04`)
  - `MAP-020` `DEC-18` load-time fingerprint (`STAB-W1-11`)
  - `core/**`, `assets/**`, `tools/**`, missing `storydata_1001005.unity3d` fixture debt, and any feature work.

---

## 3. Technical Fix Design (`misora.py`)

1. **Pre-Scan Active State Sync & Canonical Path Matching (`MAP-011`):**
   - Call `self._save_active_document_state()` at the top of the Multi-File Replace All branch in `on_replace_all()` so `open_documents[active_k]` reflects live `self._locked_box_uids`, `self._original_jp_by_uid`, `self._modified_box_uids`, and `self.is_dirty`.
   - Normalize candidate file paths with `os.path.normcase(os.path.abspath(str(...)))` and resolve open documents via `self._find_open_doc_key(...)`.
2. **Dirty Open-Document Parity (`BUG-24`):**
   - Preserve exact `"Unsaved Changes in Open Files"` `messagebox.askyesno(..., default=messagebox.NO, icon=messagebox.WARNING)` prompt and cancellation status message.
   - During scan on a dirty open bundle, avoid prematurely rejecting the file before `BUG-24` can prompt the user; exclude unambiguously matched locked ordinals from scan counts, and re-verify in replace phase if the user explicitly confirms overwriting unsaved edits.
3. **Shared Structural-Signature Lock & JP-Key Remap Helper (`_snapshot_and_remap_doc_metadata`, reusable by `STAB-W1-08` & `STAB-W1-09`):**
   - Helper `_box_structural_signature(box, text_override=None)` builds `(box.kind, box.speaker, len(box.segs), box.clean_text, tuple(seg.record.cmd_id for seg in box.segs))` (always using `box.segs`, never `box.segments`).
   - `_snapshot_and_remap_doc_metadata(old_doc, old_entry, new_doc, expected_doc=None, allow_unlocked_mismatch=False)` enforces that `len(new_doc.boxes) == len(old_doc.boxes)` is ONLY a necessary pre-check, never sufficient proof of identity.
   - **Priconne Duplicate-Dialog Tie-Breaker Rule:** When `[sig(b) for b in new_doc.boxes] == [sig(b) for b in ref_doc.boxes]` 1:1 (and `restore_stable_locks(new_doc, get_document_stable_locks(...), new_jp_by_uid)` succeeds with 0 unresolved locks), ordinal tie-breaking is permitted so legitimate repeated short lines (e.g., `"……"`) preserve locks accurately. If box counts differ, boxes were reordered/swapped (`sorted(new_sigs) == sorted(ref_sigs)`), or duplicate locked boxes become ambiguous under a changed layout, replacement for that file **aborts** without migrating or dropping any lock.
   - On post-write bundle reload (`load_bundle_story`), validates reloaded `b_doc` against `expected_doc` (and locked boxes against pre-replace `old_doc`), prunes old caches, disposes `old_env` (when `old_env is not b_env`), calls `sync_manager.unregister_jp_keys(old_uids)` and `sync_manager.register_jp_keys(new_jp_by_uid)` (guarded for headless apps without `sync_manager`), updates `entry`, and refreshes `current_doc`, `current_unity_env`, `current_text_obj`, `_locked_box_uids`, `_original_jp_by_uid`, `_modified_box_uids`, and `_resync_box_indices_from_uids()` when active.
4. **Shared Multi-Segment Replacement Helper (`_replace_box_preserving_segments`, reusable by `STAB-W1-02`):**
   - When `len(box.segs) > 1`, matches and replaces independently per `seg` across `[game_to_xuat(s.text) for s in box.segs]` and commits via `doc.inject_box(box_index, None, new_flat_text, seg_texts=new_seg_texts)`.
   - When `matcher(box.clean_text)` matches across a segment/pause boundary (`total_seg_hits == 0` despite flat match), skips that boundary-spanning match without flattening and increments `cross_segment_skipped_count` (surfaced in status & completion summary).
5. **Cache Refresh Failure Guard (`DEC-21` `stale_disk_diverged`):**
   - Sets `entry["stale_disk_diverged"] = True` if `load_bundle_story()` or post-replace verification fails after `save_bundle_story()` succeeded, logging and reporting it in the completion summary.
   - `_handle_stale_disk_diverged_before_save()` is evaluated **FIRST** in BOTH `on_save()` and `_save_document_entry()` (before backups or any future `DEC-18` check) via `messagebox.askyesnocancel("Disk Copy Diverged", ..., default=messagebox.CANCEL, icon=messagebox.WARNING)`:
     - **Cancel (`None`)**: returns `False` immediately (no writes, flag preserved; `close_file()` / `_on_app_exit()` remain `AGENTS.md §6` compliant).
     - **Yes (Reload from Disk)**: calls `open_file(..., reload_from_disk=True)` (active) or `_reload_diverged_entry_from_disk()` (inactive), clears `stale_disk_diverged = False` on successful reload, and returns `False` (disk not overwritten).
     - **No (Overwrite Disk with Stale Memory)**: clears `entry["stale_disk_diverged"] = False` (restoring `True` if disk write throws) and proceeds with save.
6. **Per-File Scan Error Visibility (`MAP-010`):**
   - Replaces `except Exception: pass` in `on_replace_all()` scan loop with `scan_errors: List[Tuple[str, str]]` + `self.logger.warning(...)`.
   - Surfaces skipped/unreadable file counts and paths in `"No matches"` (`messagebox.showinfo("Replace All", ...)`) AND confirmation/completion dialogs (`"Confirm Multi-File Replace All"` / `"Replace All Complete"`).

---

## 4. Dedicated Regression Test Suite (`tests/test_stab_w1_01_multifile_replace_safety.py` — `CREATE ONLY`)

- Isolates `misora.CONFIG_PATH` in `setUp`/`tearDown`, uses real `MisoraApp(show_splash=False)` wrapped in `try...finally: app.destroy(); gc.collect()`, zero `except Exception: pass` around assertions, and deterministic synthetic `StoryDocument` + mocked `load_bundle_story`/`save_bundle_story`.
- **8 test methods covering all 7 mandatory scenarios:**
  1. `test_01_clean_active_bundle_lock_and_jp_key_survive_reload` (Scenario 1)
  2. `test_02_two_box_swap_aborts_without_migrating_lock` (Scenario 2)
  3. `test_03a_duplicate_content_reordered_aborts` (Scenario 3 — ambiguous reorder)
  4. `test_03b_duplicate_content_unchanged_sequence_tiebreaks_cleanly` (Scenario 3 — repeated `"……"` tie-breaker)
  5. `test_04_multi_segment_preserved_and_cross_segment_skipped` (Scenario 4)
  6. `test_05_dirty_open_bundle_respects_bug24_guard` (Scenario 5)
  7. `test_06_corrupt_scan_error_logged_and_reported_in_no_matches_and_summary` (Scenario 6)
  8. `test_07_refresh_failure_sets_stale_disk_diverged_and_triggers_dec21_guard` (Scenario 7 — active `on_save()` & inactive `_save_document_entry()` across Cancel / Reload / Overwrite)

---

## 5. Complete Explicit Unified Diffs (Commit 1 — All 7 Files)

### 5.1 `__init__.py`

```diff
diff --git a/__init__.py b/__init__.py
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.3"
+__version__ = "1.4.15.4"
```

### 5.2 `misora.py`

```diff
diff --git a/misora.py b/misora.py
--- a/misora.py
+++ b/misora.py
@@ -13975,6 +13975,227 @@
     # -------------------------------------------------------------------------
     # Save & Patch Actions (Byte-Exact In-Place Repack)
     # -------------------------------------------------------------------------
+    @staticmethod
+    def _box_structural_signature(
+        box: Any,
+        text_override: Optional[str] = None,
+    ) -> Tuple[str, str, int, str, Tuple[int, ...]]:
+        """Build per-box structural identity signature (MAP-011 / DEC-21)."""
+        kind = str(getattr(box, "kind", "") or "")
+        speaker = str(getattr(box, "speaker", "") or "")
+        segs = getattr(box, "segs", None) or []
+        seg_count = len(segs)
+        text_val = getattr(box, "clean_text", "") if text_override is None else text_override
+        cmd_ids = tuple(
+            int(seg.record.cmd_id)
+            for seg in segs
+            if getattr(seg, "record", None) is not None
+        )
+        return (kind, speaker, seg_count, text_val, cmd_ids)
+
+    @classmethod
+    def _build_doc_structural_signatures(
+        cls,
+        doc: Any,
+        text_overrides: Optional[Dict[int, str]] = None,
+    ) -> List[Tuple[str, str, int, str, Tuple[int, ...]]]:
+        """Return ordered per-box structural signatures for a StoryDocument (MAP-011)."""
+        if not doc or not getattr(doc, "boxes", None):
+            return []
+        overrides = text_overrides or {}
+        return [
+            cls._box_structural_signature(box, text_override=overrides.get(i))
+            for i, box in enumerate(doc.boxes)
+        ]
+
+    def _snapshot_and_remap_doc_metadata(
+        self,
+        old_doc: Any,
+        old_entry: Optional[Dict[str, Any]],
+        new_doc: Any,
+        expected_doc: Optional[Any] = None,
+        allow_unlocked_mismatch: bool = False,
+    ) -> Tuple[bool, Set[int], Dict[int, str], Set[int], str]:
+        """Verify structural box identity and remap locks, JP keys, and modified UIDs (MAP-011).
+
+        len(new_doc.boxes) == len(old_doc.boxes) is ONLY a necessary pre-check, never
+        sufficient proof of identity. Requires full ordered structural signature parity
+        (allowing ordinal tie-breaking only when the full box sequence is unchanged)
+        alongside get_document_stable_locks() / restore_stable_locks().
+        Returns (ok, new_locked_uids, new_jp_by_uid, new_modified_uids, error_reason).
+        """
+        entry = old_entry if isinstance(old_entry, dict) else {}
+        old_locked_uids = set(entry.get("locked_box_uids", set()) or ())
+        old_jp_by_uid = dict(entry.get("original_jp_by_uid", {}) or {})
+        old_modified_uids = set(entry.get("modified_box_uids", set()) or ())
+
+        new_boxes = getattr(new_doc, "boxes", None) or []
+        if old_doc is None:
+            new_jp = {
+                _get_box_uid(b): b.clean_text
+                for b in new_boxes
+                if _get_box_uid(b) is not None
+            }
+            return True, set(), new_jp, set(), ""
+
+        old_boxes = getattr(old_doc, "boxes", None) or []
+        ref_doc = expected_doc if expected_doc is not None else old_doc
+        ref_boxes = getattr(ref_doc, "boxes", None) or []
+
+        stable_locks = get_document_stable_locks(old_doc, old_locked_uids, old_jp_by_uid)
+
+        if len(new_boxes) != len(ref_boxes) or len(new_boxes) != len(old_boxes):
+            if old_locked_uids or expected_doc is not None or not allow_unlocked_mismatch:
+                return False, set(), {}, set(), f"box count mismatch ({len(new_boxes)} != {len(old_boxes)})"
+            new_jp = {
+                _get_box_uid(b): b.clean_text
+                for b in new_boxes
+                if _get_box_uid(b) is not None
+            }
+            return True, set(), new_jp, set(), ""
+
+        ref_sigs = self._build_doc_structural_signatures(ref_doc)
+        new_sigs = self._build_doc_structural_signatures(new_doc)
+
+        if new_sigs != ref_sigs:
+            if old_locked_uids or expected_doc is not None or not allow_unlocked_mismatch:
+                if sorted(new_sigs) == sorted(ref_sigs):
+                    reason = "boxes reordered or swapped on disk"
+                else:
+                    old_sigs = self._build_doc_structural_signatures(old_doc)
+                    locked_ambiguous = any(
+                        old_sigs.count(old_sigs[i]) > 1 or new_sigs.count(old_sigs[i]) > 1
+                        for i, b in enumerate(old_boxes)
+                        if _get_box_uid(b) in old_locked_uids
+                    )
+                    reason = (
+                        "ambiguous duplicate locked box under changed layout"
+                        if locked_ambiguous
+                        else "structural box signature mismatch"
+                    )
+                return False, set(), {}, set(), reason
+            new_jp = {
+                _get_box_uid(b): b.clean_text
+                for b in new_boxes
+                if _get_box_uid(b) is not None
+            }
+            return True, set(), new_jp, set(), ""
+
+        for i, old_box in enumerate(old_boxes):
+            old_uid = _get_box_uid(old_box)
+            if old_uid is not None and old_uid in old_locked_uids:
+                if self._box_structural_signature(new_boxes[i]) != self._box_structural_signature(old_box):
+                    return False, set(), {}, set(), f"locked box {i} changed content or structure"
+
+        new_locked_uids: Set[int] = set()
+        new_jp_by_uid: Dict[int, str] = {}
+        new_modified_uids: Set[int] = set()
+
+        for i, new_box in enumerate(new_boxes):
+            new_uid = _get_box_uid(new_box)
+            if new_uid is None:
+                continue
+            old_box = old_boxes[i]
+            old_uid = _get_box_uid(old_box)
+            if old_uid is not None and old_uid in old_locked_uids:
+                new_locked_uids.add(new_uid)
+            if old_uid is not None and old_uid in old_modified_uids:
+                new_modified_uids.add(new_uid)
+            if old_uid is not None and old_uid in old_jp_by_uid:
+                new_jp_by_uid[new_uid] = old_jp_by_uid[old_uid]
+            else:
+                new_jp_by_uid[new_uid] = new_box.clean_text
+
+        if stable_locks:
+            verified_uids, unresolved = restore_stable_locks(new_doc, stable_locks, new_jp_by_uid)
+            if unresolved or verified_uids != new_locked_uids:
+                return False, set(), {}, set(), "stable lock verification failed"
+
+        return True, new_locked_uids, new_jp_by_uid, new_modified_uids, ""
+
+    def _reload_diverged_entry_from_disk(self, file_path: Path, entry: Dict[str, Any]) -> bool:
+        """Reload an inactive diverged open_documents entry from disk without switching tabs (DEC-21)."""
+        try:
+            if entry.get("is_bundle", False):
+                b_doc, b_env, b_obj, _ = load_bundle_story(file_path)
+                old_doc = entry.get("doc")
+                old_env = entry.get("env")
+                old_jp = entry.get("original_jp_by_uid", {})
+                old_uids = list(old_jp.keys()) if isinstance(old_jp, dict) else []
+                if hasattr(self, "_prune_document_caches"):
+                    self._prune_document_caches(file_path, old_doc, extra_uids=old_uids)
+                if old_env is not None and old_env is not b_env:
+                    dispose_unity_env(old_env)
+                new_jp = {
+                    _get_box_uid(b): b.clean_text
+                    for b in (getattr(b_doc, "boxes", None) or [])
+                    if _get_box_uid(b) is not None
+                }
+                sync_mgr = getattr(self, "sync_manager", None)
+                if sync_mgr is not None:
+                    if hasattr(sync_mgr, "register_jp_keys"):
+                        sync_mgr.register_jp_keys(new_jp)
+                    elif hasattr(sync_mgr, "register_jp_key"):
+                        for b_uid, jp_txt in new_jp.items():
+                            sync_mgr.register_jp_key(b_uid, jp_txt)
+                entry["doc"] = b_doc
+                entry["env"] = b_env
+                entry["obj"] = b_obj
+                entry["dirty"] = False
+                entry["stale_disk_diverged"] = False
+                entry["boxes_count"] = len(b_doc.boxes)
+                entry["locked_box_uids"] = set()
+                entry["modified_box_uids"] = set()
+                entry["original_jp_by_uid"] = dict(new_jp)
+                entry["current_box_idx"] = 0
+                entry["is_box0_active"] = False
+                self._record_saved_checkpoint(file_path, b_doc, "")
+                self._refresh_opened_files_list()
+                return True
+        except Exception as ex_reload:
+            self.logger.exception(f"Failed reloading diverged file '{file_path.name}':", ex_reload)
+            messagebox.showerror("Reload Failed", f"Failed to reload '{file_path.name}' from disk:\n{ex_reload}")
+        return False
+
+    def _handle_stale_disk_diverged_before_save(
+        self,
+        file_path: Path,
+        entry: Optional[Dict[str, Any]],
+        is_active: bool,
+    ) -> Tuple[bool, bool]:
+        """Enforce DEC-21 save guard before DEC-18 or disk write when stale_disk_diverged is set.
+
+        Returns (proceed_with_save, restore_flag_if_save_fails).
+        """
+        if not isinstance(entry, dict) or not entry.get("stale_disk_diverged", False):
+            return True, False
+
+        ans = messagebox.askyesnocancel(
+            "Disk Copy Diverged",
+            f"'{file_path.name}' was updated on disk, but reloading its in-memory cache failed.\n\n"
+            "Yes: Reload from Disk (discard stale in-memory state)\n"
+            "No: Overwrite Disk with Stale Memory\n"
+            "Cancel: Abort Save",
+            default=messagebox.CANCEL,
+            icon=messagebox.WARNING,
+        )
+        if ans is None:
+            return False, False
+        if ans:
+            if is_active:
+                self.open_file(file_path, reload_from_disk=True)
+                matched_k = self._find_open_doc_key(file_path)
+                if matched_k and matched_k in self.open_documents:
+                    reloaded_entry = self.open_documents[matched_k]
+                    if reloaded_entry is not entry:
+                        reloaded_entry["stale_disk_diverged"] = False
+            else:
+                self._reload_diverged_entry_from_disk(file_path, entry)
+            return False, False
+
+        entry["stale_disk_diverged"] = False
+        return True, True
+
     def on_save(self) -> bool:
         """Repack and save the active file in-place, with optional XUAT dictionary sync.
 
@@ -13986,9 +14207,17 @@
             return False
 
         self._flush_quick_edit_session()
+        cur_p = Path(self.current_file_path).resolve()
+        matched_k = self._find_open_doc_key(cur_p)
+        active_entry = self.open_documents.get(matched_k) if matched_k else None
+        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
+            cur_p, active_entry, is_active=True
+        )
+        if not proceed_save:
+            return False
+
         try:
             backup_dir = self._get_backup_dir()
-            cur_p = Path(self.current_file_path).resolve()
 
             if not self.is_bundle_file and not self.current_doc:
                 if self.current_file_path.is_file() and backup_dir:
@@ -14130,6 +14359,8 @@
             return True
 
         except Exception as e:
+            if restore_stale_on_fail and isinstance(active_entry, dict):
+                active_entry["stale_disk_diverged"] = True
             self.logger.exception(f"Save/Patch failed for '{self.current_file_path}':", e)
             messagebox.showerror("Save Failed", f"Failed to repack or save:\n{e}")
             return False
@@ -14202,6 +14433,12 @@
             return False
 
         entry = self.open_documents[matched_k]
+        proceed_save, restore_stale_on_fail = self._handle_stale_disk_diverged_before_save(
+            cur_p, entry, is_active=False
+        )
+        if not proceed_save:
+            return False
+
         backup_dir = self._get_backup_dir()
         modified_uids = set(entry.get("modified_box_uids", set()))
 
@@ -14274,6 +14511,8 @@
             self._refresh_opened_files_list()
             return True
         except Exception as exc:
+            if restore_stale_on_fail and isinstance(entry, dict):
+                entry["stale_disk_diverged"] = True
             self.logger.exception(f"Failed saving document entry '{cur_p}':", exc)
             return False
 
@@ -15095,6 +15334,71 @@
             start, end = item[0], item[1]
             res = res[:start] + replacement + res[end:]
         return res, len(matches)
+
+    def _replace_box_preserving_segments(
+        self,
+        doc: Any,
+        box_index: int,
+        matcher: Callable[[str], List[Any]],
+        replace_text: str,
+        is_regex: bool = False,
+        ignore_ws: bool = False,
+        regex_pattern: Optional[re.Pattern] = None,
+    ) -> Tuple[bool, int, bool]:
+        """Replace matches in a box while preserving multi-segment pause boundaries (MAP-011 / STAB-W1-02).
+
+        When len(box.segs) > 1, applies replacement independently per segment and passes
+        seg_texts to doc.inject_box(). If matcher hits box.clean_text across a segment
+        boundary with 0 per-segment hits, skips that boundary-spanning match so pause
+        boundaries are never flattened.
+        Returns (modified, replacements_applied, skipped_cross_segment).
+        """
+        box = doc.boxes[box_index]
+        flat_matches = matcher(box.clean_text)
+        if not flat_matches:
+            return False, 0, False
+
+        segs = getattr(box, "segs", None) or []
+        if len(segs) <= 1:
+            new_tx, hits = self._apply_compiled_replacement(
+                box.clean_text,
+                matcher,
+                replace_text,
+                is_regex=is_regex,
+                ignore_ws=ignore_ws,
+                count=0,
+                regex_pattern=regex_pattern,
+            )
+            if hits <= 0:
+                return False, 0, False
+            doc.inject_box(box_index, None, new_tx)
+            return True, hits, False
+
+        new_seg_texts: List[str] = []
+        total_seg_hits = 0
+        for seg in segs:
+            seg_clean = game_to_xuat(seg.text)
+            new_seg_tx, seg_hits = self._apply_compiled_replacement(
+                seg_clean,
+                matcher,
+                replace_text,
+                is_regex=is_regex,
+                ignore_ws=ignore_ws,
+                count=0,
+                regex_pattern=regex_pattern,
+            )
+            if seg_hits > 0:
+                new_seg_texts.append(new_seg_tx)
+                total_seg_hits += seg_hits
+            else:
+                new_seg_texts.append(seg.text)
+
+        if total_seg_hits <= 0:
+            return False, 0, True
+
+        new_flat_text = game_to_xuat("".join(new_seg_texts))
+        doc.inject_box(box_index, None, new_flat_text, seg_texts=new_seg_texts)
+        return True, total_seg_hits, False
 
     def _confirm_closed_files_for_op(self, op: Any, is_undo: bool = True) -> bool:
         """Prompt before modifying closed files on disk during Undo/Redo (BUG-24 / AGENTS.md §16)."""
@@ -15358,7 +15662,8 @@
                 else:
                     messagebox.showinfo("Replace All", f"'{find_text}' not found in current file.")
         else:
-            # Multi-file Replace All
+            # Multi-file Replace All (MAP-010 / MAP-011 / DEC-21)
+            self._save_active_document_state()
             target_roots: List[Path] = []
             if scope == "folder":
                 fp = self.folder_path_var.get().strip() or (str(self.selected_search_folder) if self.selected_search_folder else "")
@@ -15379,31 +15684,36 @@
             inc_bdl = bool(getattr(self, "var_inc_bundles", None) and self.var_inc_bundles.get())
             inc_txt = bool(getattr(self, "var_inc_text", None) and self.var_inc_text.get()) if getattr(self, "var_inc_text", None) is not None else True
 
-            seen_paths: Set[Path] = set()
+            seen_paths: Set[str] = set()
             candidate_files: List[Path] = []
             for root in target_roots:
                 root_p = Path(root).resolve()
                 if root_p.is_file():
-                    if root_p not in seen_paths:
-                        seen_paths.add(root_p)
+                    norm_fp = os.path.normcase(os.path.abspath(str(root_p)))
+                    if norm_fp not in seen_paths:
+                        seen_paths.add(norm_fp)
                         candidate_files.append(root_p)
                 elif root_p.is_dir():
                     if inc_bdl:
                         for pat in ("*.unity3d", "*.asset"):
                             for f in root_p.rglob(pat):
                                 fp = f.resolve()
-                                if fp not in seen_paths and fp.is_file():
-                                    seen_paths.add(fp)
+                                norm_fp = os.path.normcase(os.path.abspath(str(fp)))
+                                if norm_fp not in seen_paths and fp.is_file():
+                                    seen_paths.add(norm_fp)
                                     candidate_files.append(fp)
                     if inc_txt:
                         for f in root_p.rglob("*.txt"):
                             fp = f.resolve()
-                            if fp not in seen_paths and fp.is_file():
-                                seen_paths.add(fp)
+                            norm_fp = os.path.normcase(os.path.abspath(str(fp)))
+                            if norm_fp not in seen_paths and fp.is_file():
+                                seen_paths.add(norm_fp)
                                 candidate_files.append(fp)
 
+            active_k = self._find_open_doc_key(self.current_file_path) if self.current_file_path else None
             matching_files: Dict[Path, int] = {}
             total_matches = 0
+            scan_errors: List[Tuple[str, str]] = []
 
             for cf in candidate_files:
                 try:
@@ -15414,9 +15724,40 @@
                             open_k = self._find_open_doc_key(cf)
                             locked_uids: Set[int] = set()
                             if open_k and open_k in self.open_documents:
-                                locked_uids = set(self.open_documents[open_k].get("locked_box_uids", set()))
-                            elif open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
-                                locked_uids = set(getattr(self, "_locked_box_uids", set()))
+                                entry = self.open_documents[open_k]
+                                old_doc = entry.get("doc")
+                                old_locked_uids = set(entry.get("locked_box_uids", set()) or ())
+                                is_entry_dirty = bool(entry.get("dirty", False)) or (
+                                    open_k == active_k and bool(getattr(self, "is_dirty", False))
+                                )
+                                if old_doc is not None and old_locked_uids:
+                                    if not is_entry_dirty:
+                                        ok, target_locked_uids, _, _, err_reason = self._snapshot_and_remap_doc_metadata(
+                                            old_doc, entry, b_doc
+                                        )
+                                        if not ok:
+                                            scan_errors.append((str(cf), f"Locked box verification failed: {err_reason}"))
+                                            self.logger.warning(
+                                                "Search",
+                                                f"Skipped '{cf}' during Replace All scan: {err_reason}",
+                                            )
+                                            continue
+                                        locked_uids = target_locked_uids
+                                    else:
+                                        old_boxes = getattr(old_doc, "boxes", None) or []
+                                        disk_boxes = getattr(b_doc, "boxes", None) or []
+                                        if len(old_boxes) == len(disk_boxes):
+                                            for i, ob in enumerate(old_boxes):
+                                                ouid = _get_box_uid(ob)
+                                                if ouid in old_locked_uids and (
+                                                    self._box_structural_signature(disk_boxes[i])
+                                                    == self._box_structural_signature(ob)
+                                                ):
+                                                    duid = _get_box_uid(disk_boxes[i])
+                                                    if duid is not None:
+                                                        locked_uids.add(duid)
+                            elif open_k is not None and open_k == active_k:
+                                locked_uids = set(getattr(self, "_locked_box_uids", set()) or ())
 
                             c = 0
                             for box in b_doc.boxes:
@@ -15436,11 +15777,21 @@
                         if c > 0:
                             matching_files[cf] = c
                             total_matches += c
-                except Exception:
-                    pass
+                except Exception as scan_ex:
+                    scan_errors.append((str(cf), str(scan_ex)))
+                    self.logger.warning("Search", f"Failed scanning '{cf}' during Replace All: {scan_ex}")
 
             if not matching_files:
-                messagebox.showinfo("Replace All", f"No matches for '{find_text}' found across {len(candidate_files)} files.")
+                no_match_msg = f"No matches for '{find_text}' found across {len(candidate_files)} files."
+                if scan_errors:
+                    err_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in scan_errors[:5])
+                    if len(scan_errors) > 5:
+                        err_lines += f"\n  ... and {len(scan_errors) - 5} more (see log)"
+                    no_match_msg += f"\n\nSkipped/unreadable file(s) ({len(scan_errors)}):\n{err_lines}"
+                    self.lbl_status.config(
+                        text=f"Replace All: 0 matches ({len(scan_errors)} file(s) skipped/failed)."
+                    )
+                messagebox.showinfo("Replace All", no_match_msg)
                 return
 
             # Refuse/prompt before overwriting dirty open documents (BUG-24)
@@ -15448,7 +15799,7 @@
             for fp in matching_files:
                 open_k = self._find_open_doc_key(fp)
                 if open_k and open_k in self.open_documents:
-                    is_active_dirty = (open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None) and getattr(self, "is_dirty", False))
+                    is_active_dirty = (open_k == active_k and getattr(self, "is_dirty", False))
                     if self.open_documents[open_k].get("dirty", False) or is_active_dirty:
                         dirty_open.append(open_k)
 
@@ -15470,9 +15821,17 @@
                 f"Replace All across multiple files:\n\n"
                 f"Search query: '{find_text}'\n"
                 f"Replacement:  '{replace_text}'\n\n"
-                f"Found ~{total_matches} match(es) across {len(matching_files)} file(s).\n\n"
-                f"Proceed with replacement?"
+                f"Found ~{total_matches} match(es) across {len(matching_files)} file(s)."
             )
+            if scan_errors:
+                err_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in scan_errors[:5])
+                if len(scan_errors) > 5:
+                    err_lines += f"\n  ... and {len(scan_errors) - 5} more (see log)"
+                confirm_msg += (
+                    f"\n\nWarning: {len(scan_errors)} file(s) failed scan/verification and will be skipped:\n"
+                    f"{err_lines}"
+                )
+            confirm_msg += "\n\nProceed with replacement?"
             ans = messagebox.askyesno(
                 "Confirm Multi-File Replace All",
                 confirm_msg,
@@ -15484,6 +15843,11 @@
 
             replaced_files_count = 0
             per_file_deltas: List[Any] = []
+            replace_errors: List[Tuple[str, str]] = []
+            refresh_errors: List[Tuple[str, str]] = []
+            cross_segment_skipped_count = 0
+            pre_replace_snapshots: Dict[Path, Dict[str, Any]] = {}
+            dirty_open_set = set(dirty_open)
 
             for fpath in matching_files:
                 try:
@@ -15494,21 +15858,53 @@
                             open_k = self._find_open_doc_key(fpath)
                             locked_uids = set()
                             if open_k and open_k in self.open_documents:
-                                locked_uids = set(self.open_documents[open_k].get("locked_box_uids", set()))
-                            elif open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
-                                locked_uids = set(getattr(self, "_locked_box_uids", set()))
+                                entry = self.open_documents[open_k]
+                                old_doc = entry.get("doc")
+                                old_locked_uids = set(entry.get("locked_box_uids", set()) or ())
+                                old_jp_by_uid = dict(entry.get("original_jp_by_uid", {}) or {})
+                                old_modified_uids = set(entry.get("modified_box_uids", set()) or {})
+                                was_dirty = open_k in dirty_open_set
+                                if old_doc is not None:
+                                    if old_locked_uids or not was_dirty:
+                                        ok, mapped_locked_uids, _, _, err_reason = self._snapshot_and_remap_doc_metadata(
+                                            old_doc, entry, doc, allow_unlocked_mismatch=was_dirty
+                                        )
+                                        if not ok:
+                                            replace_errors.append((str(fpath), f"Aborted ({err_reason})"))
+                                            self.logger.warning(
+                                                "Search",
+                                                f"Aborted Replace All for '{fpath}': {err_reason}",
+                                            )
+                                            continue
+                                        locked_uids = mapped_locked_uids
+                                    pre_replace_snapshots[open_k] = {
+                                        "doc": old_doc,
+                                        "locked_box_uids": old_locked_uids,
+                                        "original_jp_by_uid": old_jp_by_uid,
+                                        "modified_box_uids": old_modified_uids,
+                                        "was_dirty": was_dirty,
+                                    }
+                            elif open_k is not None and open_k == active_k:
+                                locked_uids = set(getattr(self, "_locked_box_uids", set()) or ())
 
                             modified = False
-                            for idx, box in enumerate(doc.boxes):
-                                b_uid = _get_box_uid(box)
+                            for idx, _box in enumerate(doc.boxes):
+                                b_uid = _get_box_uid(_box)
                                 if b_uid is not None and b_uid in locked_uids:
                                     continue
-                                if matcher(box.clean_text):
-                                    new_box_tx, _ = self._apply_compiled_replacement(
-                                        box.clean_text, matcher, replace_text, is_regex=use_regex, ignore_ws=ignore_ws, count=0
-                                    )
-                                    doc.inject_box(idx, None, new_box_tx)
+                                box_mod, _, skipped_cross = self._replace_box_preserving_segments(
+                                    doc,
+                                    idx,
+                                    matcher,
+                                    replace_text,
+                                    is_regex=use_regex,
+                                    ignore_ws=ignore_ws,
+                                )
+                                if skipped_cross:
+                                    cross_segment_skipped_count += 1
+                                if box_mod:
                                     modified = True
+
                             if modified:
                                 bak_dir = self._get_backup_dir()
                                 orig_bak_path = make_collision_resistant_backup_path(fpath, bak_dir, tag="orig")
@@ -15518,6 +15914,9 @@
 
                                 mod_bak_path = make_collision_resistant_backup_path(fpath, bak_dir, tag="mod")
                                 shutil.copy2(fpath, mod_bak_path)
+
+                                if open_k and open_k in pre_replace_snapshots:
+                                    pre_replace_snapshots[open_k]["expected_doc"] = doc
 
                                 per_file_deltas.append((str(fpath), str(orig_bak_path), str(mod_bak_path), True))
                                 replaced_files_count += 1
@@ -15547,6 +15946,7 @@
                             per_file_deltas.append((str(fpath), old_txt, new_txt))
                             replaced_files_count += 1
                 except Exception as ex:
+                    replace_errors.append((str(fpath), str(ex)))
                     self.logger.error("Search", f"Failed replacing in {fpath}: {ex}")
 
             # Refresh ALL affected open document caches (including inactive tabs) & do NOT mark disk-saved files dirty
@@ -15560,27 +15960,100 @@
                     if is_bdl:
                         try:
                             b_doc, b_env, b_obj, _ = load_bundle_story(fp)
+                            snap = pre_replace_snapshots.get(open_k)
+                            old_doc = snap["doc"] if snap else entry.get("doc")
                             old_env = entry.get("env")
+                            old_jp_map = snap["original_jp_by_uid"] if snap else entry.get("original_jp_by_uid", {})
+                            old_uids_set: Set[int] = set()
+                            if isinstance(old_jp_map, dict):
+                                for u in old_jp_map.keys():
+                                    if u is not None:
+                                        old_uids_set.add(u)
+                            if old_doc is not None and getattr(old_doc, "boxes", None):
+                                for ob in old_doc.boxes:
+                                    ou = _get_box_uid(ob)
+                                    if ou is not None:
+                                        old_uids_set.add(ou)
+                            old_uids = list(old_uids_set)
+
+                            expected_doc = snap.get("expected_doc") if snap else None
+                            was_dirty = bool(snap.get("was_dirty")) if snap else False
+                            if snap is not None and old_doc is not None:
+                                remap_ok, new_locked_uids, new_jp_by_uid, new_mod_uids, remap_err = (
+                                    self._snapshot_and_remap_doc_metadata(
+                                        old_doc,
+                                        snap,
+                                        b_doc,
+                                        expected_doc=expected_doc,
+                                        allow_unlocked_mismatch=was_dirty,
+                                    )
+                                )
+                                if not remap_ok:
+                                    raise RuntimeError(f"Post-replace reload verification failed: {remap_err}")
+                            else:
+                                new_locked_uids = set(entry.get("locked_box_uids", set()) or ())
+                                new_jp_by_uid = {
+                                    _get_box_uid(b): b.clean_text
+                                    for b in (getattr(b_doc, "boxes", None) or [])
+                                    if _get_box_uid(b) is not None
+                                }
+                                new_mod_uids = set()
+
+                            if hasattr(self, "_prune_document_caches"):
+                                self._prune_document_caches(open_k, old_doc, extra_uids=old_uids)
                             if old_env is not None and old_env is not b_env:
                                 dispose_unity_env(old_env)
+
+                            sync_mgr = getattr(self, "sync_manager", None)
+                            if sync_mgr is not None:
+                                if hasattr(sync_mgr, "unregister_jp_keys") and old_uids:
+                                    sync_mgr.unregister_jp_keys(old_uids)
+                                if hasattr(sync_mgr, "register_jp_keys"):
+                                    sync_mgr.register_jp_keys(new_jp_by_uid)
+                                elif hasattr(sync_mgr, "register_jp_key"):
+                                    for b_uid, jp_txt in new_jp_by_uid.items():
+                                        sync_mgr.register_jp_key(b_uid, jp_txt)
+
                             entry["doc"] = b_doc
                             entry["env"] = b_env
                             entry["obj"] = b_obj
                             entry["dirty"] = False
+                            entry["stale_disk_diverged"] = False
+                            entry["boxes_count"] = len(b_doc.boxes)
+                            entry["locked_box_uids"] = set(new_locked_uids)
+                            entry["original_jp_by_uid"] = dict(new_jp_by_uid)
+                            entry["modified_box_uids"] = set(new_mod_uids)
+                            if b_doc.boxes:
+                                entry["current_box_idx"] = max(0, min(int(entry.get("current_box_idx", 0)), len(b_doc.boxes) - 1))
+                            else:
+                                entry["current_box_idx"] = 0
+                                entry["is_box0_active"] = False
                             self._record_saved_checkpoint(open_k, b_doc)
-                            if open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
+                            if open_k == active_k:
                                 self.current_doc = b_doc
                                 self.current_unity_env = b_env
                                 self.current_text_obj = b_obj
                                 self.is_dirty = False
+                                self._locked_box_uids = set(new_locked_uids)
+                                self._original_jp_by_uid = dict(new_jp_by_uid)
+                                self._modified_box_uids = set(new_mod_uids)
+                                self.current_box_idx = entry["current_box_idx"]
+                                self.is_box0_active = bool(entry.get("is_box0_active", False) and b_doc.has_metadata())
+                                if hasattr(self, "_resync_box_indices_from_uids"):
+                                    self._resync_box_indices_from_uids()
                         except Exception as ex_refresh:
+                            entry["stale_disk_diverged"] = True
+                            refresh_errors.append(
+                                (str(fp), f"Cache refresh failed (stale_disk_diverged): {ex_refresh}")
+                            )
                             self.logger.error("Search", f"Failed refreshing bundle cache for {fp}: {ex_refresh}")
                     else:
                         new_txt = item[2]
                         entry["plain_text"] = new_txt
                         entry["dirty"] = False
+                        entry["stale_disk_diverged"] = False
                         self._record_saved_checkpoint(open_k, None, plain_text=new_txt)
-                        if open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
+                        if open_k == active_k:
                             self._plain_text_content = new_txt
                             self.is_dirty = False
 
@@ -15592,14 +16065,33 @@
                     )
                 )
 
-            active_k = self._find_open_doc_key(self.current_file_path) if self.current_file_path else None
             if active_k and any(Path(it[0]).resolve() == active_k for it in per_file_deltas):
                 self._update_views()
                 self._dirty_state_changed()
 
-            self.lbl_status.config(text=f"Bulk Replace Complete: Updated {replaced_files_count} file(s).")
-            self.logger.info("Search", f"Bulk replaced '{find_text}' -> '{replace_text}' in {replaced_files_count} file(s)")
-            messagebox.showinfo("Replace All Complete", f"Successfully replaced '{find_text}' across {replaced_files_count} file(s).")
+            all_issues = scan_errors + replace_errors + refresh_errors
+            status_msg = f"Bulk Replace Complete: Updated {replaced_files_count} file(s)."
+            summary_msg = f"Successfully replaced '{find_text}' across {replaced_files_count} file(s)."
+            if cross_segment_skipped_count > 0:
+                status_msg += f" ({cross_segment_skipped_count} cross-segment skipped)"
+                summary_msg += (
+                    f"\n\nSkipped {cross_segment_skipped_count} cross-segment match(es) "
+                    f"to preserve pause boundaries."
+                )
+            if all_issues:
+                issue_lines = "\n".join(f"  • {Path(p).name}: {err}" for p, err in all_issues[:8])
+                if len(all_issues) > 8:
+                    issue_lines += f"\n  ... and {len(all_issues) - 8} more (see log)"
+                status_msg += f" | {len(all_issues)} warning(s)/error(s)"
+                summary_msg += f"\n\nWarnings / Errors ({len(all_issues)}):\n{issue_lines}"
+
+            self.lbl_status.config(text=status_msg)
+            self.logger.info(
+                "Search",
+                f"Bulk replaced '{find_text}' -> '{replace_text}' in {replaced_files_count} file(s) "
+                f"(issues={len(all_issues)}, cross_seg_skipped={cross_segment_skipped_count})",
+            )
+            messagebox.showinfo("Replace All Complete", summary_msg)
 
     # -------------------------------------------------------------------------
     # Undo / Redo Actions (#3A)
```

### 5.3 `tests/test_stab_w1_01_multifile_replace_safety.py` (`CREATE ONLY`)

```diff
diff --git a/tests/test_stab_w1_01_multifile_replace_safety.py b/tests/test_stab_w1_01_multifile_replace_safety.py
new file mode 100644
--- /dev/null
+++ b/tests/test_stab_w1_01_multifile_replace_safety.py
@@ -0,0 +1,565 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+tests/test_stab_w1_01_multifile_replace_safety.py
+===================================================
+STAB-W1-01 regression suite covering MAP-010, MAP-011, and DEC-21:
+  1. Clean open .unity3d bundle (Box 0 locked, Box 1 unlocked): Box 0 preserved verbatim,
+     Box 1 updated, Box 0 lock + JP-key cache survive post-replace reload (including active tab).
+  2. 2-box swap ([Dialog B, Dialog A] on disk vs [Dialog A (locked), Dialog B] in memory,
+     same box count 2): aborts safely without migrating Lock A onto Dialog B.
+  3. Duplicate-content ambiguity on a reordered file aborts safely; legitimate repeated
+     interjections ("……") in an unchanged sequence tie-break cleanly and preserve locks.
+  4. Multi-segment box replaced via Multi-File Replace All preserves 2 segments (and
+     cross-segment match is skipped without flattening).
+  5. Dirty open .unity3d bundle respects BUG-24 guard (unsaved edits never silently overwritten).
+  6. Corrupt/unreadable file during scan is logged AND reported in both "No matches" and summary.
+  7. Failed post-replace cache refresh marks stale_disk_diverged = True and triggers DEC-21
+     prompt on on_save() / _save_document_entry() (Cancel returns False; Reload / Overwrite clears flag).
+"""
+
+import gc
+import shutil
+import sys
+import tempfile
+import unittest
+from pathlib import Path
+from unittest.mock import MagicMock, patch
+
+_REPO = Path(__file__).resolve().parent.parent
+if str(_REPO) not in sys.path:
+    sys.path.insert(0, str(_REPO))
+
+import misora  # noqa: E402
+from core.story_ast import Record, StoryDocument  # noqa: E402
+
+
+def _make_two_box_doc(text0: str, text1: str, speaker0: str = "Hero", speaker1: str = "Hero") -> StoryDocument:
+    return StoryDocument([
+        Record(cmd_id=6, cmd_name="print", args=[speaker0, text0]),
+        Record(cmd_id=10, cmd_name="touch", args=[]),
+        Record(cmd_id=6, cmd_name="print", args=[speaker1, text1]),
+    ])
+
+
+def _make_three_box_doc(text0: str, text1: str, text2: str, speaker: str = "Hero") -> StoryDocument:
+    return StoryDocument([
+        Record(cmd_id=6, cmd_name="print", args=[speaker, text0]),
+        Record(cmd_id=10, cmd_name="touch", args=[]),
+        Record(cmd_id=6, cmd_name="print", args=[speaker, text1]),
+        Record(cmd_id=10, cmd_name="touch", args=[]),
+        Record(cmd_id=6, cmd_name="print", args=[speaker, text2]),
+    ])
+
+
+class TestStabW101MultifileReplaceSafety(unittest.TestCase):
+    """Regression suite for STAB-W1-01 (MAP-010, MAP-011, DEC-21)."""
+
+    def setUp(self) -> None:
+        self.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_stab_w1_01_"))
+        self.orig_config_path = misora.CONFIG_PATH
+        self.tmp_config = self.tmp_dir / "misora_config.json"
+        self.tmp_config.write_text("{}", encoding="utf-8")
+        misora.CONFIG_PATH = self.tmp_config
+        self.app = None
+
+    def tearDown(self) -> None:
+        if self.app is not None:
+            try:
+                self.app.destroy()
+            finally:
+                self.app = None
+        misora.CONFIG_PATH = self.orig_config_path
+        if self.tmp_dir.exists():
+            shutil.rmtree(self.tmp_dir, ignore_errors=True)
+        gc.collect()
+
+    def _create_app(self) -> misora.MisoraApp:
+        app = misora.MisoraApp(show_splash=False)
+        app.withdraw()
+        app.backup_folder = str(self.tmp_dir / "backups")
+        app.var_sync_xuat.set(False)
+        app.var_inc_bundles.set(True)
+        app.var_inc_text.set(False)
+        app.scope_var.set("folder")
+        app.folder_path_var.set(str(self.tmp_dir))
+        self.app = app
+        return app
+
+    def test_01_clean_active_bundle_lock_and_jp_key_survive_reload(self) -> None:
+        """Scenario 1: Clean active .unity3d preserves locked Box 0, updates Box 1, remaps lock & JP key."""
+        bundle_path = (self.tmp_dir / "active_story.unity3d").resolve()
+        bundle_path.write_bytes(b"INITIAL_BUNDLE")
+
+        mem_doc = _make_two_box_doc("Target line 0", "Target line 1")
+        box0_uid = mem_doc.boxes[0].uid
+        box1_uid = mem_doc.boxes[1].uid
+
+        disk_scan_doc = _make_two_box_doc("Target line 0", "Target line 1")
+        disk_replace_doc = _make_two_box_doc("Target line 0", "Target line 1")
+        reloaded_doc = _make_two_box_doc("Target line 0", "Updated line 1")
+
+        old_env = MagicMock(name="old_env")
+        old_obj = MagicMock(name="old_obj")
+        new_env = MagicMock(name="new_env")
+        new_obj = MagicMock(name="new_obj")
+
+        app = self._create_app()
+        try:
+            app.open_documents[bundle_path] = {
+                "doc": mem_doc,
+                "env": old_env,
+                "obj": old_obj,
+                "is_bundle": True,
+                "dirty": False,
+                "plain_text": "",
+                "boxes_count": 2,
+                "current_box_idx": 0,
+                "is_box0_active": False,
+                "locked_box_uids": {box0_uid},
+                "modified_box_uids": set(),
+                "original_jp_by_uid": {box0_uid: "元のセリフ0", box1_uid: "元のセリフ1"},
+            }
+            app.current_file_path = bundle_path
+            app.current_doc = mem_doc
+            app.current_unity_env = old_env
+            app.current_text_obj = old_obj
+            app.is_bundle_file = True
+            app.is_dirty = False
+            app._locked_box_uids = {box0_uid}
+            app._original_jp_by_uid = {box0_uid: "元のセリフ0", box1_uid: "元のセリフ1"}
+            app._resync_box_indices_from_uids()
+            app.sync_manager.register_jp_keys(app._original_jp_by_uid)
+
+            app.search_var.set("Target")
+            app.replace_var.set("Updated")
+
+            with patch(
+                "misora.load_bundle_story",
+                side_effect=[
+                    (disk_scan_doc, MagicMock(), MagicMock(), "story"),
+                    (disk_replace_doc, MagicMock(), MagicMock(), "story"),
+                    (reloaded_doc, new_env, new_obj, "story"),
+                ],
+            ), patch("misora.save_bundle_story") as mock_save, patch("misora.dispose_unity_env") as mock_dispose, patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo"):
+                app.on_replace_all()
+
+            mock_save.assert_called_once()
+            mock_dispose.assert_any_call(old_env)
+
+            self.assertEqual(disk_replace_doc.boxes[0].clean_text, "Target line 0")
+            self.assertEqual(disk_replace_doc.boxes[1].clean_text, "Updated line 1")
+
+            new_b0_uid = reloaded_doc.boxes[0].uid
+            new_b1_uid = reloaded_doc.boxes[1].uid
+            entry = app.open_documents[bundle_path]
+            self.assertIs(app.current_doc, reloaded_doc)
+            self.assertIs(app.current_unity_env, new_env)
+            self.assertEqual(entry["locked_box_uids"], {new_b0_uid})
+            self.assertEqual(app._locked_box_uids, {new_b0_uid})
+            self.assertEqual(app._locked_boxes, {0})
+            self.assertEqual(entry["original_jp_by_uid"][new_b0_uid], "元のセリフ0")
+            self.assertEqual(entry["original_jp_by_uid"][new_b1_uid], "元のセリフ1")
+            self.assertFalse(app.sync_manager.has_jp_key(box0_uid))
+            self.assertFalse(app.sync_manager.has_jp_key(box1_uid))
+            self.assertEqual(app.sync_manager.get_jp_key(new_b0_uid), "元のセリフ0")
+            self.assertEqual(app.sync_manager.get_jp_key(new_b1_uid), "元のセリフ1")
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+    def test_02_two_box_swap_aborts_without_migrating_lock(self) -> None:
+        """Scenario 2: Swapped [Dialog B, Dialog A] on disk vs [Dialog A (locked), Dialog B] aborts safely."""
+        bundle_path = (self.tmp_dir / "swapped.unity3d").resolve()
+        bundle_path.write_bytes(b"SWAPPED_BUNDLE")
+
+        mem_doc = _make_two_box_doc("Dialog A Target", "Dialog B Target")
+        box_a_uid = mem_doc.boxes[0].uid
+        disk_swapped_doc = _make_two_box_doc("Dialog B Target", "Dialog A Target")
+
+        app = self._create_app()
+        try:
+            app.open_documents[bundle_path] = {
+                "doc": mem_doc,
+                "env": MagicMock(),
+                "obj": MagicMock(),
+                "is_bundle": True,
+                "dirty": False,
+                "locked_box_uids": {box_a_uid},
+                "original_jp_by_uid": {box_a_uid: "Dialog A Target"},
+            }
+            app.current_file_path = bundle_path
+            app.current_doc = mem_doc
+            app.is_bundle_file = True
+            app._locked_box_uids = {box_a_uid}
+            app._resync_box_indices_from_uids()
+
+            app.search_var.set("Target")
+            app.replace_var.set("Changed")
+
+            with patch(
+                "misora.load_bundle_story",
+                return_value=(disk_swapped_doc, MagicMock(), MagicMock(), "story"),
+            ), patch("misora.save_bundle_story") as mock_save, patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo") as mock_info:
+                app.on_replace_all()
+
+            mock_save.assert_not_called()
+            self.assertEqual(app._locked_box_uids, {box_a_uid})
+            self.assertEqual(mem_doc.boxes[0].clean_text, "Dialog A Target")
+            self.assertEqual(disk_swapped_doc.boxes[0].clean_text, "Dialog B Target")
+            mock_info.assert_called_once()
+            self.assertIn("swapped.unity3d", mock_info.call_args[0][1])
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+    def test_03a_duplicate_content_reordered_aborts(self) -> None:
+        """Scenario 3a: Duplicate locked content under changed/reordered layout aborts safely."""
+        bundle_path = (self.tmp_dir / "dup_reordered.unity3d").resolve()
+        bundle_path.write_bytes(b"DUP_REORDERED")
+
+        mem_doc = _make_three_box_doc("……", "Keyword line", "……")
+        box0_uid = mem_doc.boxes[0].uid
+        disk_reordered_doc = _make_three_box_doc("……", "……", "Keyword line")
+
+        app = self._create_app()
+        try:
+            app.open_documents[bundle_path] = {
+                "doc": mem_doc,
+                "env": MagicMock(),
+                "obj": MagicMock(),
+                "is_bundle": True,
+                "dirty": False,
+                "locked_box_uids": {box0_uid},
+                "original_jp_by_uid": {box0_uid: "……"},
+            }
+            app.search_var.set("Keyword")
+            app.replace_var.set("Edited")
+
+            with patch(
+                "misora.load_bundle_story",
+                return_value=(disk_reordered_doc, MagicMock(), MagicMock(), "story"),
+            ), patch("misora.save_bundle_story") as mock_save, patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo") as mock_info:
+                app.on_replace_all()
+
+            mock_save.assert_not_called()
+            self.assertEqual(app.open_documents[bundle_path]["locked_box_uids"], {box0_uid})
+            self.assertIn("dup_reordered.unity3d", mock_info.call_args[0][1])
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+    def test_03b_duplicate_content_unchanged_sequence_tiebreaks_cleanly(self) -> None:
+        """Scenario 3b: Repeated interjections ('……') in unchanged sequence tie-break cleanly."""
+        bundle_path = (self.tmp_dir / "dup_unchanged.unity3d").resolve()
+        bundle_path.write_bytes(b"DUP_UNCHANGED")
+
+        mem_doc = _make_three_box_doc("……", "Target line", "……")
+        box0_uid = mem_doc.boxes[0].uid
+        disk_scan_doc = _make_three_box_doc("……", "Target line", "……")
+        disk_replace_doc = _make_three_box_doc("……", "Target line", "……")
+        reloaded_doc = _make_three_box_doc("……", "Replaced line", "……")
+
+        app = self._create_app()
+        try:
+            app.open_documents[bundle_path] = {
+                "doc": mem_doc,
+                "env": MagicMock(),
+                "obj": MagicMock(),
+                "is_bundle": True,
+                "dirty": False,
+                "locked_box_uids": {box0_uid},
+                "original_jp_by_uid": {box0_uid: "……"},
+            }
+            app.search_var.set("Target")
+            app.replace_var.set("Replaced")
+
+            with patch(
+                "misora.load_bundle_story",
+                side_effect=[
+                    (disk_scan_doc, MagicMock(), MagicMock(), "story"),
+                    (disk_replace_doc, MagicMock(), MagicMock(), "story"),
+                    (reloaded_doc, MagicMock(), MagicMock(), "story"),
+                ],
+            ), patch("misora.save_bundle_story") as mock_save, patch("misora.dispose_unity_env"), patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo"):
+                app.on_replace_all()
+
+            mock_save.assert_called_once()
+            self.assertEqual(disk_replace_doc.boxes[1].clean_text, "Replaced line")
+            self.assertEqual(app.open_documents[bundle_path]["locked_box_uids"], {reloaded_doc.boxes[0].uid})
+            self.assertNotIn(reloaded_doc.boxes[2].uid, app.open_documents[bundle_path]["locked_box_uids"])
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+    def test_04_multi_segment_preserved_and_cross_segment_skipped(self) -> None:
+        """Scenario 4: 2-segment box preserves both segments; cross-segment match is skipped without flattening."""
+        bundle_path = (self.tmp_dir / "multiseg.unity3d").resolve()
+        bundle_path.write_bytes(b"MULTISEG")
+
+        def _make_multiseg_doc() -> StoryDocument:
+            return StoryDocument([
+                Record(cmd_id=6, cmd_name="print", args=["Hero", "Alpha seg0 "]),
+                Record(cmd_id=6, cmd_name="print", args=["Hero", "Beta seg1"]),
+            ])
+
+        scan_doc = _make_multiseg_doc()
+        replace_doc = _make_multiseg_doc()
+        reloaded_doc = StoryDocument([
+            Record(cmd_id=6, cmd_name="print", args=["Hero", "Alpha seg0 "]),
+            Record(cmd_id=6, cmd_name="print", args=["Hero", "Gamma seg1"]),
+        ])
+
+        app = self._create_app()
+        try:
+            app.search_var.set("Beta")
+            app.replace_var.set("Gamma")
+            with patch(
+                "misora.load_bundle_story",
+                side_effect=[
+                    (scan_doc, MagicMock(), MagicMock(), "story"),
+                    (replace_doc, MagicMock(), MagicMock(), "story"),
+                    (reloaded_doc, MagicMock(), MagicMock(), "story"),
+                ],
+            ), patch("misora.save_bundle_story") as mock_save, patch("misora.dispose_unity_env"), patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo"):
+                app.on_replace_all()
+
+            mock_save.assert_called_once()
+            self.assertEqual(len(replace_doc.boxes), 1)
+            self.assertEqual(len(replace_doc.boxes[0].segs), 2)
+            self.assertEqual([s.text for s in replace_doc.boxes[0].segs], ["Alpha seg0 ", "Gamma seg1"])
+
+            cross_scan = _make_multiseg_doc()
+            cross_replace = _make_multiseg_doc()
+            app.search_var.set("seg0 Beta")
+            app.replace_var.set("FLATTENED")
+            with patch(
+                "misora.load_bundle_story",
+                side_effect=[
+                    (cross_scan, MagicMock(), MagicMock(), "story"),
+                    (cross_replace, MagicMock(), MagicMock(), "story"),
+                ],
+            ), patch("misora.save_bundle_story") as mock_save_cross, patch("misora.dispose_unity_env"), patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo") as mock_info_cross:
+                app.on_replace_all()
+
+            mock_save_cross.assert_not_called()
+            self.assertEqual(len(cross_replace.boxes[0].segs), 2)
+            self.assertEqual([s.text for s in cross_replace.boxes[0].segs], ["Alpha seg0 ", "Beta seg1"])
+            self.assertIn("cross-segment", mock_info_cross.call_args[0][1].lower())
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+    def test_05_dirty_open_bundle_respects_bug24_guard(self) -> None:
+        """Scenario 5: Dirty open .unity3d triggers BUG-24 prompt and never silently overwrites unsaved edits."""
+        bundle_path = (self.tmp_dir / "dirty_story.unity3d").resolve()
+        bundle_path.write_bytes(b"DIRTY_BUNDLE")
+
+        mem_doc = _make_two_box_doc("Unsaved edit 0", "Target on disk")
+        disk_doc = _make_two_box_doc("Disk line 0", "Target on disk")
+
+        app = self._create_app()
+        try:
+            app.open_documents[bundle_path] = {
+                "doc": mem_doc,
+                "env": MagicMock(),
+                "obj": MagicMock(),
+                "is_bundle": True,
+                "dirty": True,
+                "locked_box_uids": set(),
+                "original_jp_by_uid": {},
+            }
+            app.current_file_path = bundle_path
+            app.current_doc = mem_doc
+            app.is_bundle_file = True
+            app.is_dirty = True
+
+            app.search_var.set("Target")
+            app.replace_var.set("Replaced")
+
+            with patch(
+                "misora.load_bundle_story",
+                return_value=(disk_doc, MagicMock(), MagicMock(), "story"),
+            ), patch("misora.save_bundle_story") as mock_save, patch(
+                "misora.messagebox.askyesno", return_value=False
+            ) as mock_ask, patch("misora.messagebox.showinfo"):
+                app.on_replace_all()
+
+            mock_ask.assert_called_once()
+            self.assertEqual(mock_ask.call_args[0][0], "Unsaved Changes in Open Files")
+            mock_save.assert_not_called()
+            self.assertTrue(app.open_documents[bundle_path]["dirty"])
+            self.assertEqual(app.current_doc.boxes[0].clean_text, "Unsaved edit 0")
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+    def test_06_corrupt_scan_error_logged_and_reported_in_no_matches_and_summary(self) -> None:
+        """Scenario 6: Corrupt/unreadable file during scan is logged and surfaced in both dialogs."""
+        corrupt_bundle = (self.tmp_dir / "corrupt.unity3d").resolve()
+        corrupt_bundle.write_bytes(b"NOT_A_VALID_BUNDLE")
+        good_bundle = (self.tmp_dir / "good.unity3d").resolve()
+
+        app = self._create_app()
+        try:
+            app.logger = MagicMock()
+            app.search_var.set("Target")
+            app.replace_var.set("Replaced")
+
+            with patch("misora.load_bundle_story", side_effect=OSError("Corrupt UnityFS header")), patch(
+                "misora.messagebox.showinfo"
+            ) as mock_info_no_match:
+                app.on_replace_all()
+
+            app.logger.warning.assert_called()
+            mock_info_no_match.assert_called_once()
+            self.assertEqual(mock_info_no_match.call_args[0][0], "Replace All")
+            self.assertIn("corrupt.unity3d", mock_info_no_match.call_args[0][1])
+            self.assertIn("Corrupt UnityFS header", mock_info_no_match.call_args[0][1])
+
+            good_bundle.write_bytes(b"GOOD_BUNDLE")
+            good_doc = _make_two_box_doc("Target line", "Other")
+
+            def _selective_load(path):
+                if Path(path).name == "corrupt.unity3d":
+                    raise OSError("Corrupt UnityFS header")
+                return (good_doc, MagicMock(), MagicMock(), "story")
+
+            with patch("misora.load_bundle_story", side_effect=_selective_load), patch(
+                "misora.save_bundle_story"
+            ), patch("misora.dispose_unity_env"), patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo") as mock_info_done:
+                app.on_replace_all()
+
+            mock_info_done.assert_called_once()
+            self.assertEqual(mock_info_done.call_args[0][0], "Replace All Complete")
+            self.assertIn("corrupt.unity3d", mock_info_done.call_args[0][1])
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+    def test_07_refresh_failure_sets_stale_disk_diverged_and_triggers_dec21_guard(self) -> None:
+        """Scenario 7: Post-replace reload failure sets stale_disk_diverged and enforces DEC-21 on save."""
+        active_bundle = (self.tmp_dir / "active_div.unity3d").resolve()
+        inactive_bundle = (self.tmp_dir / "inactive_div.unity3d").resolve()
+        active_bundle.write_bytes(b"ACTIVE_DIV")
+        inactive_bundle.write_bytes(b"INACTIVE_DIV")
+
+        active_doc = _make_two_box_doc("Target active", "Keep active")
+        inactive_doc = _make_two_box_doc("Target inactive", "Keep inactive")
+
+        app = self._create_app()
+        try:
+            app.open_documents[active_bundle] = {
+                "doc": active_doc,
+                "env": MagicMock(),
+                "obj": MagicMock(),
+                "is_bundle": True,
+                "dirty": False,
+                "locked_box_uids": set(),
+                "original_jp_by_uid": {},
+            }
+            app.open_documents[inactive_bundle] = {
+                "doc": inactive_doc,
+                "env": MagicMock(),
+                "obj": MagicMock(),
+                "is_bundle": True,
+                "dirty": False,
+                "locked_box_uids": set(),
+                "original_jp_by_uid": {},
+            }
+            app.current_file_path = active_bundle
+            app.current_doc = active_doc
+            app.current_unity_env = app.open_documents[active_bundle]["env"]
+            app.current_text_obj = app.open_documents[active_bundle]["obj"]
+            app.is_bundle_file = True
+            app.is_dirty = False
+
+            app.search_var.set("Target")
+            app.replace_var.set("Updated")
+
+            load_counts = {"active": 0, "inactive": 0}
+
+            def _fail_third_load(path):
+                name = Path(path).name
+                if "inactive" in name:
+                    load_counts["inactive"] += 1
+                    if load_counts["inactive"] >= 3:
+                        raise RuntimeError("Simulated reload failure on inactive")
+                    return (_make_two_box_doc("Target inactive", "Keep inactive"), MagicMock(), MagicMock(), "story")
+                load_counts["active"] += 1
+                if load_counts["active"] >= 3:
+                    raise RuntimeError("Simulated reload failure on active")
+                return (_make_two_box_doc("Target active", "Keep active"), MagicMock(), MagicMock(), "story")
+
+            with patch("misora.load_bundle_story", side_effect=_fail_third_load), patch(
+                "misora.save_bundle_story"
+            ), patch("misora.dispose_unity_env"), patch(
+                "misora.messagebox.askyesno", return_value=True
+            ), patch("misora.messagebox.showinfo") as mock_info:
+                app.on_replace_all()
+
+            self.assertTrue(app.open_documents[active_bundle].get("stale_disk_diverged"))
+            self.assertTrue(app.open_documents[inactive_bundle].get("stale_disk_diverged"))
+            self.assertIn("stale_disk_diverged", mock_info.call_args[0][1])
+
+            with patch("misora.messagebox.askyesnocancel", return_value=None) as mock_prompt, patch(
+                "misora.save_bundle_story"
+            ) as mock_save:
+                self.assertFalse(app.on_save())
+                mock_prompt.assert_called_once()
+                mock_save.assert_not_called()
+            self.assertTrue(app.open_documents[active_bundle].get("stale_disk_diverged"))
+
+            with patch("misora.messagebox.askyesnocancel", return_value=None) as mock_prompt, patch(
+                "misora.save_bundle_story"
+            ) as mock_save:
+                self.assertFalse(app._save_document_entry(inactive_bundle))
+                mock_prompt.assert_called_once()
+                mock_save.assert_not_called()
+            self.assertTrue(app.open_documents[inactive_bundle].get("stale_disk_diverged"))
+
+            reloaded_active = _make_two_box_doc("Updated active", "Keep active")
+            with patch("misora.messagebox.askyesnocancel", return_value=True), patch(
+                "misora.load_bundle_story",
+                return_value=(reloaded_active, MagicMock(), MagicMock(), "story"),
+            ), patch("misora.dispose_unity_env"), patch("misora.save_bundle_story") as mock_save:
+                self.assertFalse(app.on_save())
+                mock_save.assert_not_called()
+            self.assertFalse(app.open_documents[active_bundle].get("stale_disk_diverged"))
+            self.assertIs(app.current_doc, reloaded_active)
+
+            with patch("misora.messagebox.askyesnocancel", return_value=False), patch(
+                "misora.save_bundle_story", return_value=256
+            ) as mock_save:
+                self.assertTrue(app._save_document_entry(inactive_bundle))
+                mock_save.assert_called_once()
+            self.assertFalse(app.open_documents[inactive_bundle].get("stale_disk_diverged"))
+        finally:
+            app.destroy()
+            self.app = None
+            gc.collect()
+
+
+if __name__ == "__main__":
+    unittest.main()
```

### 5.4 `AGENTS.md` (§8 ONLY)

```diff
diff --git a/AGENTS.md b/AGENTS.md
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.3` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.4` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
```

### 5.5 `PROJECT_STATE.md`

```diff
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-11-30 `PRE-W1-DOCS` (`DEC-17..21`) on `v1.4.15.3` (`f8b8592b6f538b7d274a1dd342e787d32026dced`, post-`STAB-W0-03` + N-4)<br>
+**Last reconciled:** 2026-11-30 `STAB-W1-01` (`MAP-010`, `MAP-011`, `DEC-21`) on `v1.4.15.4` (`<COMMIT_HASH_AFTER_STEP_1>`, post-`STAB-W1-01`)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.3` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.4` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,20 +13,20 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W0-03 on `v1.4.15.3`)
+## 2. Verification baseline (STAB-W1-01 on `v1.4.15.4`)
 
-`537` discovered test methods (`countTestCases() == 537`, `+12` in `test_stab_w0_03_timer_dialog_hygiene`): targeted 8-suite gate `69/69 OK` (`12/12` + `57/57`); `1x` clean monolithic `unittest discover -s tests` run completed in `741.420s` (`497 PASS`, `35 SKIP`, `3 FAIL`, `2 ERROR`; `0` new regressions, `0` `Tcl_AsyncDelete`, `0` `Tk_GetPixmap`, `0` `0x80000003` aborts; `MAP-001..009` all resolved — **Wave 0 COMPLETE**).
+`545` discovered test methods (`countTestCases() == 545`, `+8` in `test_stab_w1_01_multifile_replace_safety`): targeted 8-suite gate `<TARGETED_PASS>/<TARGETED_TOTAL> OK`; `1x` clean monolithic `unittest discover -s tests` run completed in `<MONO_DURATION>s` (`<MONO_PASS> PASS`, `<MONO_SKIP> SKIP`, `<MONO_FAIL> FAIL`, `<MONO_ERROR> ERROR`; `0` new regressions, `0` `Tcl_AsyncDelete`, `0` `Tk_GetPixmap`, `0` `0x80000003` aborts; `MAP-010`, `MAP-011` resolved alongside Wave 0 `MAP-001..009`).
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 537 |
-| Monolithic PASS | 497 |
-| Monolithic SKIP | 35 |
-| Monolithic FAIL | 3 |
-| Monolithic ERROR | 2 |
+| Total discovered (`countTestCases()`) | 545 |
+| Monolithic PASS | <MONO_PASS> |
+| Monolithic SKIP | <MONO_SKIP> |
+| Monolithic FAIL | <MONO_FAIL> |
+| Monolithic ERROR | <MONO_ERROR> |
 | Monolithic `discover` | `1/1` clean (`0` aborts) |
 
-**537 is the total discovered count, not 537 passing tests.** Remaining failures/errors/skips are strictly missing-fixture debt (`storydata_1001005.unity3d`: 3 FAIL + 2 ERROR in `test_s8b2_memory_guards` + 35 SKIP).
+**545 is the total discovered count, not 545 passing tests.** Remaining failures/errors/skips are strictly missing-fixture debt (`storydata_1001005.unity3d`: 3 FAIL + 2 ERROR in `test_s8b2_memory_guards` + 35 SKIP).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -59,4 +59,4 @@
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-01` (`MAP-010`, `MAP-011` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-02` (`STAB-EXTRA-01` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
```

### 5.6 `docs/project/OPEN_ISSUES.md`

```diff
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -152,8 +152,8 @@
 
 | ID | Sev | Evidence | Target | Summary |
 |---|---|---|---|---|
-| **MAP-010** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15389-15424` | `on_replace_all` per-file `except Exception: pass` (`15420`) hides read/parse errors and can report `"No matches"` or partial replacement. |
-| **MAP-011** | P1-P2 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15455-15549` | `on_replace_all` on `.unity3d` reloads fresh `Record.uid`s (`load_bundle_story`), bypassing `locked_box_uids` and dropping locks/JP keys (`DEC-21` `stale_disk_diverged` guard). |
+| **MAP-010** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-01` `2026-11-30`) | `misora.py:on_replace_all` | **RESOLVED:** Replaced silent `except Exception: pass` scan handler with `scan_errors` collection + `self.logger.warning`, surfacing skipped/unreadable files in both `"No matches"` and confirmation/completion dialogs. Verified by `test_stab_w1_01_multifile_replace_safety` (`<W1_01_PASS>/<W1_01_TOTAL> PASS`). |
+| **MAP-011** | P1-P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-01` `2026-11-30`) | `misora.py:_snapshot_and_remap_doc_metadata, _replace_box_preserving_segments, _handle_stale_disk_diverged_before_save, on_replace_all, on_save, _save_document_entry` | **RESOLVED:** Syncs `_save_active_document_state()` pre-scan, enforces structural-signature lock/JP-key verification (`_snapshot_and_remap_doc_metadata`) with abort on swap/ambiguous duplicate layout and Priconne duplicate tie-breaker on unchanged layout, preserves multi-segment boundaries (`_replace_box_preserving_segments`), remaps locks/JP keys + `sync_manager` cache post-reload, and enforces `DEC-21` `stale_disk_diverged` guard before save. Verified by `test_stab_w1_01_multifile_replace_safety` (`<W1_01_PASS>/<W1_01_TOTAL> PASS`). |
 | **MAP-012** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15940-15975` | `_apply_delta` `BulkFileDelta`: failed `from_v2_text()` (`except pass` `15966`) falls through to `plain_text`, desyncing `entry["doc"]` / `current_doc` / dirty state (`DEC-21`). |
 | **MAP-013** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15985-16032` | `_apply_delta` rollback: failed bundle reload (`except pass` `15999`/`16032`) still reports `"safely rolled back"` (`DEC-21`). |
 | **MAP-014** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15691-15732, 16311-16318, 9608-9611` | `_apply_delta` / `close_file` fallback does not check `open_file(target)` return, risking delta application to wrong doc or dangling active state. |
```

### 5.7 `CHANGELOG.md`

```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -6,6 +6,22 @@
 This project uses a **project-specific four-part stabilization versioning** scheme (`1.4.15.1`, `1.4.15.2`, ...; NOT SemVer 2.0.0) on top of latest released `1.4.15` (`DEC-16`).
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
+
+## [1.4.15.4] — 2026-11-30 (STAB-W1-01 — Internal Stabilization Patch, NOT a Public Release)
+- **Multi-File Replace All Lock Safety & JP-Key Remap (`MAP-011` — `misora.py`):**
+  - Synchronizes active-tab state via `_save_active_document_state()` prior to scanning and normalizes open-document candidate matching (`os.path.normcase(os.path.abspath(...))`), while preserving the `BUG-24` `"Unsaved Changes in Open Files"` guard on dirty open documents.
+  - Extracted shared `_snapshot_and_remap_doc_metadata()` (with `_box_structural_signature()` / `_build_doc_structural_signatures()`) combining ordered per-box structural signatures `(kind, speaker, len(segs), clean_text, cmd_ids)` with `get_document_stable_locks()` / `restore_stable_locks()`: preserves ordinal tie-breaking when the full ordered signature sequence matches 1:1 (legitimate repeated short lines), and aborts replacement safely for any file with box-count mismatch, swapped/reordered layout, or ambiguous duplicate locked boxes.
+  - Extracted shared `_replace_box_preserving_segments()` helper replacing per segment across `box.segs` with `seg_texts=new_seg_texts` passed to `doc.inject_box()`, skipping cross-segment boundary matches (`cross_segment_skipped_count`) without flattening pause boundaries.
+  - Post-write `.unity3d` cache refresh verifies reloaded boxes, remaps `locked_box_uids` and `original_jp_by_uid` to fresh `Record.uid`s, updates `sync_manager` (`unregister_jp_keys` + `register_jp_keys`), and refreshes active tab state + `_resync_box_indices_from_uids()`.
+- **Cache Refresh Failure Guard (`DEC-21` — `misora.py`):**
+  - Sets `entry["stale_disk_diverged"] = True` if post-replace `load_bundle_story()` or verification fails after disk write, and surfaces the error in the completion summary.
+  - Added `_handle_stale_disk_diverged_before_save()` (with `_reload_diverged_entry_from_disk()`) evaluated FIRST in both `on_save()` and `_save_document_entry()` via `messagebox.askyesnocancel` (*Reload from Disk* / *Overwrite Disk with Stale Memory* / *Cancel*, defaulting to `CANCEL` and returning `False` on Cancel or Reload to preserve `AGENTS.md §6` close/exit invariants).
+- **Per-File Scan Error Visibility (`MAP-010` — `misora.py`):**
+  - Replaced silent `except Exception: pass` in `on_replace_all()` scan loop with `scan_errors` tracking + `self.logger.warning()`, surfacing skipped/unreadable file counts and details in both `"No matches"` and Replace All confirmation/completion dialogs.
+- **Regression Tests & Governance (`tests/test_stab_w1_01_multifile_replace_safety.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_01_multifile_replace_safety.py` (8 regression tests covering clean active bundle lock/JP-key reload, 2-box swap abort, duplicate-content ambiguity abort vs unchanged sequence tie-break, multi-segment preservation + cross-segment skip, dirty `BUG-24` guard, scan error visibility in `"No matches"` and summary, and `DEC-21` `stale_disk_diverged` guard across `on_save()` and `_save_document_entry()`).
+  - Updated `__init__.__version__` (`1.4.15.4`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-02` `STAB-EXTRA-01`), and `docs/project/OPEN_ISSUES.md` (`MAP-010`, `MAP-011` resolved).
+- **Verification:** `countTestCases() == 545`; targeted 8-suite gate `<TARGETED_PASS>/<TARGETED_TOTAL> OK` (`<W1_01_PASS>/<W1_01_TOTAL>` in `<W1_01_DURATION>s` + `<REGR_PASS>/<REGR_TOTAL>` in `<REGR_DURATION>s`); `1x` clean monolithic `unittest discover -s tests` run completed in `<MONO_DURATION>s` (`<MONO_PASS> PASS + <MONO_SKIP> SKIP + <MONO_FAIL> FAIL + <MONO_ERROR> ERROR`, `0` `Tcl_AsyncDelete`, `0` `Tk_GetPixmap`, `0` `0x80000003` aborts; remaining debt strictly missing `storydata_1001005.unity3d` fixture).
 
 ## [1.4.15.3] — 2026-11-30 (STAB-W0-03 — Internal Stabilization Patch, NOT a Public Release)
 - **MTL Poll Isolation (`MAP-003` — `misora.py`):**
```

---

## 6. Pre-Plan Diff Validation & Projected Metrics

- **`git -C D:\Misora-Editor apply --check` (all 7 diffs combined):** Exit code `0` (verified read-only via scratch patch).
- **BOM-safe in-memory `compile()`:** `PASS` on `__init__.py`, `misora.py`, and `tests/test_stab_w1_01_multifile_replace_safety.py`.
- **Byte Caps & Native EOL Invariance:**
  - `AGENTS.md`: `5,239` bytes (`<= 6,144` bytes cap; pure `LF_only=46`, `bare_CR=0`)
  - `PROJECT_STATE.md`: `5,960` bytes (`<= 15,360` bytes cap; pure `CRLF=62`, `bare_CR=0`)
  - `__init__.py`: `55` bytes (pure `CRLF=2`, `bare_CR=0`)
  - `misora.py`: `1,135,718` bytes (pure `CRLF=24629`, `bare_CR=0`)
  - `tests/test_stab_w1_01_multifile_replace_safety.py`: `26,188` bytes (pure `CRLF=565`, `bare_CR=0`)
  - `docs/project/OPEN_ISSUES.md`: `40,587` bytes (pure `CRLF=227`, `bare_CR=0`)
  - `CHANGELOG.md`: `147,368` bytes (pure `LF_only=788`, `bare_CR=0`)
- **Projected `git diff HEAD --numstat` (Commit 1):**

| Added | Deleted | File |
|---:|---:|---|
| 1 | 1 | `__init__.py` |
| 526 | 34 | `misora.py` |
| 565 | 0 | `tests/test_stab_w1_01_multifile_replace_safety.py` |
| 1 | 1 | `AGENTS.md` |
| 11 | 11 | `PROJECT_STATE.md` |
| 2 | 2 | `docs/project/OPEN_ISSUES.md` |
| 16 | 0 | `CHANGELOG.md` |

---

## 7. Execution Sequence, Verification Gate & Post-Commit N-4 (Step 2)

1. Apply Commit-1 changes to the 7 allowlisted files (preserving native EOLs), verify BOM-safe in-memory `compile()` on Python files, and verify byte caps (`AGENTS.md <= 6,144`, `PROJECT_STATE.md <= 15,360`).
2. Run targeted verification gate (`py -3.12 -B -m unittest ...`):
   - `tests.test_stab_w1_01_multifile_replace_safety` (8 tests)
   - `tests.test_p3_s09_replace_all_backups`
   - `tests.test_s5_bulk_replace_safety`
   - `tests.test_s9b_replace_all_bundle_safety`
   - `tests.test_p3_s06_doc_state_save`
   - `tests.test_s2_dirty_contract`
   - `tests.test_v15_s08_release_gate_stress`
   - `tests.test_v15_s11e_polish_splash_menu_tooltips`
3. Run `1x` clean monolithic suite:
   - `py -3.12 -B -m unittest discover -s tests`
   - Confirm `countTestCases() == 545` (`537 + 8`), `0` aborts (`Tcl_AsyncDelete` / `Tk_GetPixmap` / `0x80000003`), `0` new regressions (remaining failures/errors/skips strictly pre-existing missing `storydata_1001005.unity3d` fixture debt).
4. Reconcile post-verification placeholders in `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`, and `CHANGELOG.md` with exact observed counts/timings, then commit Commit 1 (7 files).
5. **Step 2 (Post-Commit N-4, NO version bump):**
   - Run `py -3.12 -B tools/generate_symbol_index.py`
   - Run `py -3.12 -B tools/generate_symbol_index.py --check` -> require `CHECK PASS`
   - Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md` (and reconcile `<COMMIT_HASH_AFTER_STEP_1>` if needed per project commit convention).

---

## 8. Hash-Verified File-Scoped Rollback (Pinned to `0bf13422`)

> Never use `HEAD` or `git reset --hard` / `git clean` for rollback. Record pre-patch SHA-256 of every modified file and track session ownership (`CREATED_BY_STAB_W1_01 = True`) for `tests/test_stab_w1_01_multifile_replace_safety.py`.

1. **Before patching (record pre-patch SHA-256 of the 6 existing Commit-1 files):**
   ```powershell
   $baselineFiles = @(
     "__init__.py",
     "misora.py",
     "AGENTS.md",
     "PROJECT_STATE.md",
     "docs/project/OPEN_ISSUES.md",
     "CHANGELOG.md"
   )
   foreach ($f in $baselineFiles) {
     Get-FileHash "D:\Misora-Editor\$f" -Algorithm SHA256
   }
   # Session-ownership flag: pre-flight confirmed Test-Path == False
   $CREATED_BY_STAB_W1_01 = -not (Test-Path "D:\Misora-Editor\tests\test_stab_w1_01_multifile_replace_safety.py" -PathType Leaf)
   ```
2. **File-scoped rollback to exact commit `0bf13422f32b02ac9cabb0d5b10b491050bf3ec1`:**
   ```powershell
   git -C D:\Misora-Editor checkout 0bf13422f32b02ac9cabb0d5b10b491050bf3ec1 -- `
     __init__.py misora.py AGENTS.md PROJECT_STATE.md docs/project/OPEN_ISSUES.md CHANGELOG.md
   if ($CREATED_BY_STAB_W1_01 -and (Test-Path "D:\Misora-Editor\tests\test_stab_w1_01_multifile_replace_safety.py" -PathType Leaf)) {
     Remove-Item "D:\Misora-Editor\tests\test_stab_w1_01_multifile_replace_safety.py"
   }
   # Verify post-rollback SHA-256 equality against pre-patch hashes and clean tree:
   foreach ($f in $baselineFiles) {
     Get-FileHash "D:\Misora-Editor\$f" -Algorithm SHA256
   }
   git -C D:\Misora-Editor status --short --untracked-files=all
   ```
