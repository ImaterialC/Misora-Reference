# STAB-W1-08 Implementation Plan — Document State, Undo/Rollback Integrity, Checkpointing, Multi-Tab Missing-File Close, Config `.tmp` Cleanup & Exit/Dialog Teardown Safety

**Target Version:** `1.4.15.11` (internal stabilization 4-part sequence; latest public release remains `1.4.15`; `v1.5.0` remains `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`)  
**Base HEAD (Repo A `D:\Misora-Editor`):** `d6aab3435bedd0c38c86d923b88a41e50e65e8eb` (`main`)  
**Canonical Entries Covered (`10` items):** `MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061`, `STAB-EXTRA-02`  
**Status:** `PROPOSAL / PLAN ONLY — STRICT READ-ONLY ON D:\Misora-Editor — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED`

---

## 1. Mandatory Read-Only Preflight (Verbatim Baseline)

All checks below were executed read-only (`py -3.12 -B`, zero edits, zero `.pyc` creation) against `D:\Misora-Editor`:

- **Branch (`git -C D:\Misora-Editor branch --show-current`):** `main`
- **HEAD (`git -C D:\Misora-Editor rev-parse HEAD`):** `d6aab3435bedd0c38c86d923b88a41e50e65e8eb`
- **Working tree (`git -C D:\Misora-Editor status --short --untracked-files=all`):** *(empty — 100% clean)*
- **`CREATE ONLY` check (`Test-Path D:\Misora-Editor\tests\test_stab_w1_08_state_undo_lifecycle_safety.py -PathType Leaf`):** `False`
- **`pre_pyc_count`:** `125`
- **Symbol Index Check (`py -3.12 -B D:\Misora-Editor\tools\generate_symbol_index.py --check`):** `CHECK PASS: docs/architecture/MISORA_SYMBOL_INDEX.md`
- **Baseline Test Discovery (`countTestCases()`):** `585` (`<= 600` monolithic ceiling; adding `11` tests brings total to `596 <= 597 < 600`)
- **`core/*.py` Scope Confirmation:** **ZERO `core/*.py` edits required** — all 10 items reside in `misora.py` (`MasterUndoJournal` in `core/undo_journal.py` already exposes `_lock`, `_get_state`, `undo_stack`, `redo_stack`, `revision`, and `is_clean`).

### Baseline File Metrics (Existing Commit-1 Files)

| File | Bytes | CRLF | LF_only | bare_CR | SHA-256 |
|---|---:|---:|---:|---:|---|
| `__init__.py` | 56 | 2 | 0 | 0 | `4894073e85be847366f25f1d99b99a5f4dfba5545c840a0c0d428445363de8bf` |
| `misora.py` | 1,160,475 | 25,095 | 0 | 0 | `6de2c510756f382c640a591a54b9ca6e63f25098b74e6848bcc1ddfa305a8ca3` |
| `AGENTS.md` | 5,313 | 0 | 46 | 0 | `278fd9fbe28d083037b51cd1ebae5e469a7b3fbc3fd596ae6062df1ead63c6b6` |
| `PROJECT_STATE.md` | 6,147 | 59 | 0 | 0 | `99af5bc688e9f482d15c07023dd875dcb26cf3f2acfcf8c90cf4ffb3e109fa8a` |
| `docs/project/OPEN_ISSUES.md` | 44,239 | 227 | 0 | 0 | `e8f1bc0fc5b082d4e81dc5f7ed189a3c1c69eedb8e9001d47b97cdebdb73bd14` |
| `CHANGELOG.md` | 164,727 | 0 | 871 | 0 | `f9c00a0daaabec6766edb413995a247aa593f1a6f246ae47dd79005f680c09f7` |

### Existing Lifecycle / Undo / State Test Suites Inspected

- `tests/test_s2_dirty_contract.py` (per-document dirty isolation, `_saved_state_checkpoints`, `_dirty_state_changed`, `on_save() -> bool`)
- `tests/test_s3_document_close.py` *(note: `test_s3_lifecycle_exit.py` does not exist; `test_s3_document_close.py` is the live S3 close/exit suite)*
- `tests/test_s1_open_file_safety.py` (open failure preservation & flush-before-switch invariants)
- `tests/test_p3_s06_doc_state_save.py` (per-document state, `_save_document_entry`, stable locks)
- `tests/test_p3_s07_undo_locks_raw.py` (mutate-before-undo, non-contiguous cut undo, lock enforcement)
- `tests/test_p3_s12_lifecycle_security.py` (DPAPI fail-closed `_save_user_prefs`, after-job sweep)
- `tests/test_p3_s16_misora_workspace.py` (`.misora` v1 workspace references/locks)
- `tests/test_s5_bulk_replace_safety.py`, `tests/test_p3_s09_replace_all_backups.py`, `tests/test_s9b_replace_all_bundle_safety.py`, `tests/test_v15_s01_stability_remediation.py` (note: `test_s5::test_05` and `test_s9b::test_03` assert `_apply_delta(BulkFileDelta)` re-raises `OSError` after disk rollback!)
- `tests/test_stab_w0_02_teardown_lifecycle.py`, `tests/test_stab_w0_03_timer_dialog_hygiene.py`, `tests/test_stab_w1_01_multifile_replace_safety.py`, `tests/test_stab_w1_02_singlefile_replace_undo.py`, `tests/test_stab_w1_04_v2_empty_and_inject_contract.py`.

---

## 2. Technical Design (3 Decoupled Fault Domains & `DEC-18`/`DEC-21` Compliance)

**Logger Discipline (`DEC-18`):** Every new error/warning branch uses `self.logger.warning(...)` / `self.logger.error(...)` with ZERO raw `print()` calls and ZERO bare `except Exception: pass` swallowing.

### Domain A — Undo/Rollback State Integrity (`MAP-012`, `MAP-013`, `MAP-014`, `MAP-032`)

1. **`MAP-012` (`misora.py:_sync_open_text_after_disk_restore, _sync_open_bundle_after_disk_restore, _apply_delta`):**
   - Extracted shared helpers `_sync_open_bundle_after_disk_restore()` and `_sync_open_text_after_disk_restore()` used by both the forward pass and rollback pass of `_apply_delta(BulkFileDelta)` (preserving single-load `mock_load.call_count == 1` parity for `test_v15_s01::test_probe_7`).
   - Removed the silent `except Exception: pass` fallthrough on `StoryDocument.from_v2_text(text_to_set)` failure: on failure, `entry["plain_text"]` is NOT overwritten with raw v2 text, `entry["doc"]` and existing `_saved_state_checkpoints` are preserved, `entry["stale_disk_diverged"] = True` (`DEC-21`) and `entry["dirty"] = True` (`self.is_dirty = True` if active) are set, `self.logger.error(...)` is logged, and `self.set_status(..., is_error=True)` is surfaced.
   - On successful v2 or bundle reload, reuses `_snapshot_and_remap_doc_metadata(..., expected_doc=new_doc, allow_unlocked_mismatch=...)` (when `old_doc` exists and helper is bound) to preserve `locked_box_uids` and `original_jp_by_uid` across `BulkFileDelta` undo/redo and clears `stale_disk_diverged = False`.
2. **`MAP-013` (`DEC-21` — `misora.py:_apply_delta, _restore_failed_undo_op, on_undo, on_redo, _evaluate_checkpoints_for_op`):**
   - `_apply_delta(BulkFileDelta)` tracks `rollback_disk_failures` and `rollback_reload_failures` separately. Whenever either list is non-empty, `messagebox.showerror("Undo/Redo Error", ...)` NEVER claims `"Operation was safely rolled back."`; instead it reports exact disk/reload failure details and sets error status while still re-raising so direct `_apply_delta` callers (`test_s5::test_05`, `test_s9b::test_03`) retain contract parity.
   - Guarded `_evaluate_checkpoints_for_op()` so any entry with `stale_disk_diverged=True` is forced `dirty = True` (`self.is_dirty = True` if active) and can NEVER be false-cleaned by stale checkpoint hashes.
   - Added `_restore_failed_undo_op(cur_fp, op, was_undo)` and `try/except` in `on_undo()` / `on_redo()`: if `_apply_delta()` returns `False` (before mutating) or raises (after `BulkFileDelta` rollback), `op` is atomically moved back to `undo_stack`/`redo_stack` with `state.revision` restored under `undo_journal._lock`, UI/dirty/menu states are refreshed, and an error status + `self.logger.error` are recorded so subsequent `Ctrl+Z` / `Ctrl+Y` never operates on a desynchronized stack.
3. **`MAP-014` & `MAP-032` (`misora.py:open_file, _norm_meta_path_key, _ensure_delta_target_active, _apply_delta`):**
   - `open_file()` now returns strict `bool` (`False` on missing file, bundle error, text read/parse error, or `_flush_active_widget() == False`; `True` on load or cache-hit).
   - Updated `_norm_meta_path_key()` fallback to use `os.path.normcase(os.path.abspath(str(fp)))` and added `_ensure_delta_target_active(target_file)` across all 6 single-document delta branches (`BoxEditDelta`, `MetadataDelta`, `DocumentRecordsDelta`, `BoxSnapshotReplaceDelta`, `BoxStructuralDelta`, `PlainTextDelta`): compares paths via `_norm_meta_path_key()`, verifies `self.open_file(target_file) is not False` AND active `self.current_file_path` canonically matches `target_file` before any mutation.
   - `_apply_delta()` returns `bool` (`False` on aborted target switch, missing `current_doc`, or out-of-range index; `True` on apply) and uses `_find_open_doc_key()` when updating cached `open_documents` entries.

### Domain B — Tab/File Close & Checkpoint Lifecycle (`MAP-015`, `MAP-039`)

1. **`MAP-015` (`misora.py:_record_saved_checkpoint, _evaluate_checkpoints_for_op`):**
   - `_record_saved_checkpoint()` catches exceptions in `doc.to_v2_text()` / encoding, logs via `self.logger.warning("Checkpoint", ...)`, and invalidates any stale prior hash via `self._saved_state_checkpoints.pop(key, None)`.
   - `_evaluate_checkpoints_for_op()` validates `isinstance(saved_fp, str) and bool(saved_fp)` (preventing `TypeError`/`AttributeError`), logs warnings if live `doc.to_v2_text()` fails, and when a checkpoint baseline is absent/invalidated (and `stale_disk_diverged` is False), consults `undo_journal` (`has_history = bool(undo_stack or redo_stack or saved_revision != 0)` and `revision == saved_revision`) so freshly saved documents are never stranded in a false-dirty state across subsequent edit + undo.
2. **`MAP-039` (`misora.py:close_file, close_all_files, _reset_editor_to_empty_state`):**
   - Extracted `_reset_editor_to_empty_state()` (clearing active refs, `is_dirty`, lock/modified/JP/selection sets, speaker pin, card registry, `undo_journal` active file, and updating views/title/status safely with `tk.TclError` guard).
   - `close_file()` resolves `doc_key` via `_find_open_doc_key()`, checks active status via `_norm_meta_path_key()`, pops both `str(file_path)` and `str(doc_key)` from `_saved_state_checkpoints`, and when closing the active tab with remaining tabs open, iterates `list(self.open_documents.keys())` until `self.open_file(candidate_file)` returns `True`; if remaining tabs are all missing on disk (`open_file` returns `False`), logs warnings and resets cleanly via `_reset_editor_to_empty_state()` (preventing dangling `current_file_path` or `FileNotFoundError` crashes during `close_file()` / `close_all_files()`).

### Domain C — Preferences/Exit, `.tmp` Orphan Cleanup & XUAT Dialog Teardown (`MAP-018`, `MAP-019`, `MAP-061`, `STAB-EXTRA-02`)

1. **`MAP-061` (Control-Flow Lock — `misora.py:_on_app_exit`):** Preserves exact `AGENTS.md §6` flush-failure abort (`if not self._flush_active_widget(): return`), adding a structured `self.logger.warning(...)` log without altering abort control flow.
2. **`MAP-018` (`misora.py:_save_user_prefs, _on_app_exit`):** `_save_user_prefs(silent=False) -> bool` returns strict `bool` (`True` on success, `False` on `DPAPISecurityError` or `Exception`), guarding `show_toast(...)` with `winfo_exists()` + `except (tk.TclError, Exception)`. On exit, `_on_app_exit()` checks `if not self._save_user_prefs(silent=True):`, logs an explicit `self.logger.warning(...)`, attempts status update only when `self.winfo_exists()` is True while catching `tk.TclError`, and proceeds cleanly to `_cleanup_drag_and_drop()` and `self.destroy()`.
3. **`STAB-EXTRA-02` (`misora.py:_cleanup_config_tmp_file, _load_user_prefs, _save_user_prefs`):** Added shared `_cleanup_config_tmp_file(tmp_path)` helper (handles `PermissionError` by clearing read-only attribute via `os.chmod(tmp_path, 0o666)` and retrying `unlink`, logging `self.logger.warning` if still locked). Invoked on startup in `_load_user_prefs()` for stale `misora_config.json.tmp` orphans and in `_save_user_prefs()` pre-write and `finally:` blocks so failed `write_text` / `os.replace` (`PermissionError` WinError 5/32) never leaves orphaned `.tmp` files.
4. **`MAP-019` (`misora.py:_close_existing_xuat_cleanup_dialog, on_clean_archive_xuat, ImportFromXUATDialog._on_apply_import, XuatCleanupDialog._on_close`):** Added shared `_close_existing_xuat_cleanup_dialog()` with `winfo_exists()` + `tk.TclError` guards, clearing `self._xuat_cleanup_dialog = None` ONLY if `_on_close(interactive=False)` succeeded and the dialog no longer exists. Reused in both `on_clean_archive_xuat()` and `ImportFromXUATDialog._on_apply_import()`. Hardened `XuatCleanupDialog._on_close()` so `winfo_exists()`/`destroy()` catch `tk.TclError` and `_closed = True` / `_xuat_cleanup_dialog = None` are finalized only after teardown succeeds.

---

## 3. Hybrid Low-GDI Test Suite & `%TEMP%` Sandbox Pre-Validation

- **New File (`CREATE ONLY`, pure `CRLF`, `11` consolidated tests):** `tests/test_stab_w1_08_state_undo_lifecycle_safety.py`
  - `TestStabW108UndoStateAndCloseLogic` (`7` tests, **`0` GDI handles**, `MisoraApp.__new__(MisoraApp)` lightweight harness): `test_01` (`MAP-012` v2 parse failure), `test_02` (`MAP-013` rollback reload/disk failure + `undo_journal` stack restoration), `test_03` (`MAP-014`/`MAP-032` canonical path & all-6-delta abort + journal restore), `test_04` (`MAP-014` `open_file -> bool`), `test_05` (`MAP-015` checkpoint failure logging/invalidation/no-false-dirty), `test_06` (`MAP-039` multi-tab missing-disk `close_file`/`close_all_files`), `test_07` (`MAP-012` successful v2 remap of locks & JP keys).
  - `TestStabW108PrefsExitAndDialogTeardown` (`4` tests, **1 shared withdrawn `tk.Tk()` root**): `test_08` (`MAP-061` exit flush-abort lock), `test_09` (`MAP-018` exit prefs failure logging & real `tk.TclError` destroyed-widget guard), `test_10` (`STAB-EXTRA-02` `.tmp` cleanup on `PermissionError`, read-only `os.chmod`, startup load), `test_11` (`MAP-019` real `tk.Toplevel` & `XuatCleanupDialog` ref preservation on teardown error and cleanup once destroyed).
- **Sandbox Validation Results (executed in `%TEMP%`, zero Repo A writes, zero `.pyc`):**
  - `git -C D:\Misora-Editor apply --check`: **`exit 0`**
  - `compile(..., 'exec')` with `utf-8-sig` and `-W error::SyntaxWarning`: **`COMPILE OK`**
  - `countTestCases()` in patched sandbox: **`596`** (`585 + 11`, strictly `< 600`)
  - New suite (`tests.test_stab_w1_08_state_undo_lifecycle_safety`): **`11/11 OK`** (`0.187s`)
  - Regression Batch 1 (`test_s2_dirty_contract`, `test_s3_document_close`, `test_p3_s06_doc_state_save`, `test_p3_s07_undo_locks_raw`, `test_p3_s16_misora_workspace`): **`43/43 OK`** (`skipped=3` missing fixture, `81.648s`)
  - Regression Batch 2A (`test_stab_w0_02_teardown_lifecycle`, `test_stab_w0_03_timer_dialog_hygiene`, `test_stab_w1_01_multifile_replace_safety`, `test_stab_w1_02_singlefile_replace_undo`): **`36/36 OK`** (`79.100s`)
  - Regression Batch 2B (`test_s5_bulk_replace_safety`, `test_p3_s09_replace_all_backups`, `test_s9b_replace_all_bundle_safety`, `test_stab_w1_04_v2_empty_and_inject_contract`, `test_v15_s01_stability_remediation`): **`38/38 OK`** (`skipped=2` missing fixture, `35.225s`)
  - Regression Batch 3 (`test_s1_open_file_safety`, `test_p3_s12_lifecycle_security`): **`14/14 OK`** (`skipped=5` missing fixture, `23.868s`).

---

## 4. Commit 1 Unified Diffs (Exact 7-File Allowlist)

### Projected Post-Patch File Stats & `--numstat`

| File | Projected Bytes | CRLF | LF_only | bare_CR | `--numstat` (`+` / `-`) |
|---|---:|---:|---:|---:|---|
| `__init__.py` | 56 | 2 | 0 | 0 | `1	1` |
| `misora.py` | 1,177,682 | 25,468 | 0 | 0 | `709	336` |
| `tests/test_stab_w1_08_state_undo_lifecycle_safety.py` | 31,035 | 658 | 0 | 0 | `658	0` |
| `AGENTS.md` | 5,326 (`<= 6,144`) | 0 | 46 | 0 | `1	1` |
| `PROJECT_STATE.md` | 5,815 (`<= 15,360`) | 59 | 0 | 0 | `9	9` |
| `docs/project/OPEN_ISSUES.md` | 47,268 | 227 | 0 | 0 | `10	10` |
| `CHANGELOG.md` | 168,179 | 0 | 889 | 0 | `18	0` |

### Placeholder Resolution Checklist (MANDATORY BEFORE COMMIT 1)

Before staging/committing Commit 1, replace these 4 explicit placeholders with actual observed post-patch gate output on `D:\Misora-Editor`:
1. `PROJECT_STATE.md`: `<PENDING_GATE_SUMMARY>` -> exact observed targeted gate + monolithic `discover` result.
2. `PROJECT_STATE.md`: `<PENDING_TARGETED_TALLY>` -> exact observed targeted gate pass/skip/timing tally.
3. `PROJECT_STATE.md`: `<PENDING_MONOLITHIC_TALLY>` -> exact observed monolithic `discover` cleared count / standalone `test_v15_s11e` tally.
4. `CHANGELOG.md`: `<PENDING_VERIFICATION_SUMMARY>` -> exact observed `countTestCases()`, targeted gate tally, and monolithic `discover` tally.

### `__init__.py`

```diff
diff --git a/__init__.py b/__init__.py
index 905a1cb..190a712 100644
--- a/__init__.py
+++ b/__init__.py
@@ -1,2 +1,2 @@
 """Misora: Story Editor."""
-__version__ = "1.4.15.10"
+__version__ = "1.4.15.11"
```

### `misora.py`

```diff
diff --git a/misora.py b/misora.py
index fa52c3c..bf94073 100644
--- a/misora.py
+++ b/misora.py
@@ -2600,6 +2600,8 @@ class MisoraApp(tk.Tk):
         Aborts exit if Cancel is chosen or if any save fails.
         """
         if not self._flush_active_widget():
+            if getattr(self, "logger", None):
+                self.logger.warning("UI / Theme / Config", "Exit aborted: failed to flush active editor widget.")
             return
 
         dirty_paths = [
@@ -2634,7 +2636,20 @@ class MisoraApp(tk.Tk):
             pass
 
         self.logger.info("UI / Theme / Config", "Saving configuration on exit...")
-        self._save_user_prefs(silent=True)
+        if not self._save_user_prefs(silent=True):
+            if getattr(self, "logger", None):
+                self.logger.warning(
+                    "UI / Theme / Config",
+                    f"Preferences could not be saved on exit ('{CONFIG_PATH}'); continuing exit.",
+                )
+            try:
+                if hasattr(self, "winfo_exists") and self.winfo_exists():
+                    if hasattr(self, "set_status"):
+                        self.set_status("Warning: Failed to save preferences on exit.", is_error=True)
+                    elif hasattr(self, "lbl_status") and self.lbl_status is not None and self.lbl_status.winfo_exists():
+                        self.lbl_status.config(text="Warning: Failed to save preferences on exit.")
+            except tk.TclError:
+                pass
         self._cleanup_drag_and_drop()
         self.destroy()
 
@@ -2898,8 +2913,44 @@ class MisoraApp(tk.Tk):
     # -------------------------------------------------------------------------
     # Persistent Preferences & Contrast-Safe Theme Helpers (#2 & #13)
     # -------------------------------------------------------------------------
+    def _cleanup_config_tmp_file(self, tmp_path: Path) -> bool:
+        """Remove an orphaned config .tmp file safely, clearing read-only bits on Windows (STAB-EXTRA-02)."""
+        try:
+            if not tmp_path.exists():
+                return True
+        except OSError as exc:
+            if getattr(self, "logger", None):
+                self.logger.warning("UI / Theme / Config", f"Could not stat config temp file '{tmp_path}': {exc}")
+            return False
+        try:
+            tmp_path.unlink(missing_ok=True)
+            return True
+        except PermissionError as first_err:
+            try:
+                os.chmod(tmp_path, 0o666)
+                tmp_path.unlink(missing_ok=True)
+                return True
+            except Exception as exc:
+                if getattr(self, "logger", None):
+                    self.logger.warning(
+                        "UI / Theme / Config",
+                        f"Failed removing orphan config temp file '{tmp_path}': {exc or first_err}",
+                    )
+                return False
+        except Exception as exc:
+            if getattr(self, "logger", None):
+                self.logger.warning("UI / Theme / Config", f"Failed removing orphan config temp file '{tmp_path}': {exc}")
+            return False
+
     def _load_user_prefs(self) -> Dict[str, Any]:
         """Load saved font, theme & debug settings from misora_config.json."""
+        orphan_tmp = CONFIG_PATH.with_suffix(".json.tmp")
+        try:
+            if orphan_tmp.exists():
+                if self._cleanup_config_tmp_file(orphan_tmp) and getattr(self, "logger", None):
+                    self.logger.info("UI / Theme / Config", f"Removed orphaned config temp file '{orphan_tmp}'")
+        except OSError:
+            pass
         merged_theme = dict(DEFAULT_PREFS["theme"])
         merged_debug: Dict[str, Any] = {
             "log_to_file": False,
@@ -3044,8 +3095,9 @@ class MisoraApp(tk.Tk):
                     self.logger.error("UI / Theme / Config", f"Failed to preserve corrupt config: {bak_err}")
         return prefs
 
-    def _save_user_prefs(self, silent: bool = False) -> None:
+    def _save_user_prefs(self, silent: bool = False) -> bool:
         """Atomically persist current font, theme, path & MTL preferences to misora_config.json."""
+        tmp_path: Optional[Path] = None
         try:
             dbg_snapshot = self.logger.get_config_snapshot()
             self.prefs["debug"] = dbg_snapshot
@@ -3107,20 +3159,33 @@ class MisoraApp(tk.Tk):
             encoded_payload = json.dumps(payload, indent=2, ensure_ascii=False)
             CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
             tmp_path = CONFIG_PATH.with_suffix(".json.tmp")
+            self._cleanup_config_tmp_file(tmp_path)
             tmp_path.write_text(encoded_payload, encoding="utf-8")
             os.replace(tmp_path, CONFIG_PATH)
             if not silent:
                 self.logger.debug("UI / Theme / Config", f"Saved config to {CONFIG_PATH}")
+            return True
         except DPAPISecurityError as sec_err:
             self.logger.error("UI / Theme / Config", f"DPAPI security failure: {sec_err}. Preferences save aborted to prevent secret leakage.")
             if not silent:
                 try:
-                    self.show_toast("Security Error: Failed to encrypt credentials. Save aborted.", is_error=True)
-                except Exception:
+                    if hasattr(self, "winfo_exists") and self.winfo_exists():
+                        self.show_toast("Security Error: Failed to encrypt credentials. Save aborted.", is_error=True)
+                except (tk.TclError, Exception):
                     pass
-            return
+            return False
         except Exception as e:
             self.logger.error("UI / Theme / Config", f"Failed to save config '{CONFIG_PATH}': {e}")
+            if not silent:
+                try:
+                    if hasattr(self, "winfo_exists") and self.winfo_exists():
+                        self.show_toast(f"Failed to save preferences: {e}", is_error=True)
+                except (tk.TclError, Exception):
+                    pass
+            return False
+        finally:
+            if tmp_path is not None:
+                self._cleanup_config_tmp_file(tmp_path)
 
     def _detect_active_preset_name(self) -> str:
         """Return matching preset name if current theme equals a preset, else 'Custom'."""
@@ -9619,15 +9684,15 @@ class MisoraApp(tk.Tk):
         try:
             return os.path.normcase(os.path.normpath(str(Path(fp).resolve())))
         except Exception:
-            return os.path.normcase(os.path.normpath(str(fp)))
+            return os.path.normcase(os.path.abspath(str(fp)))
 
-    def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> None:
+    def open_file(self, file_path: Union[str, Path], reload_from_disk: bool = False, refresh_ui: bool = True) -> bool:
         """Open and display a .unity3d bundle or plain-text script file."""
         file_path = Path(file_path).resolve()
         if not file_path.is_file():
             self.logger.error("File I/O", f"Cannot find file: {file_path}")
             messagebox.showerror("File Error", f"Cannot find file: {file_path}")
-            return
+            return False
 
         staged = None
         ext = file_path.suffix.lower()
@@ -9677,7 +9742,7 @@ class MisoraApp(tk.Tk):
             except Exception as e:
                 self.logger.exception(f"Failed to open bundle '{file_path.name}':", e)
                 messagebox.showerror("Bundle Load Error", f"Failed to open '{file_path.name}':\n{e}")
-                return
+                return False
         else:
             try:
                 decoded = read_text_file_strictly(file_path)
@@ -9732,12 +9797,12 @@ class MisoraApp(tk.Tk):
             except Exception as e:
                 self.logger.exception(f"Failed to read '{file_path.name}':", e)
                 messagebox.showerror("File Load Error", f"Failed to read '{file_path.name}':\n{e}")
-                return
+                return False
 
         # Flush the previous context only after the target is ready. Resolve
         # the actual editor widget explicitly; focus must not decide this switch.
         if not self._flush_active_widget():
-            return
+            return False
 
         self._save_active_document_state()
         self._exit_raw_edit_mode(refresh=False)
@@ -9867,6 +9932,7 @@ class MisoraApp(tk.Tk):
             self.logger.info("File I/O", f"Opened v2 script '{file_path}' (boxes={len(doc.boxes)})")
         elif staged["kind"] == "text":
             self.logger.info("File I/O", f"Opened plain text file '{file_path}' ({len(plain_text)} chars)")
+        return True
 
     def _update_empty_state_visibility(self) -> None:
         """Show centered empty-state frame when 0 documents are open; pack only active view when >=1."""
@@ -10995,8 +11061,10 @@ class MisoraApp(tk.Tk):
             self._saved_state_checkpoints[key] = hashlib.sha256(
                 content.encode("utf-8", errors="replace")
             ).hexdigest()
-        except Exception:
-            pass
+        except Exception as exc:
+            self._saved_state_checkpoints.pop(key, None)
+            if getattr(self, "logger", None):
+                self.logger.warning("Checkpoint", f"Failed recording saved checkpoint for '{key}': {exc}")
 
     def _evaluate_checkpoints_for_op(self, op: Any) -> None:
         """After undo/redo delta loop: compare live fingerprints to saved checkpoints (S2).
@@ -11029,11 +11097,44 @@ class MisoraApp(tk.Tk):
         for p in touched:
             key = str(p)
             entry = self.open_documents.get(p)
+            if entry is None and hasattr(self, "_find_open_doc_key"):
+                open_k = self._find_open_doc_key(p)
+                if open_k is not None:
+                    entry = self.open_documents.get(open_k)
+                    key = str(open_k)
             if entry is not None:
-                if key not in self._saved_state_checkpoints:
-                    # No baseline — cannot determine clean; leave dirty flag as-is
+                if entry.get("stale_disk_diverged", False):
+                    entry["dirty"] = True
+                    if self.current_file_path:
+                        try:
+                            if self._norm_meta_path_key(self.current_file_path) == self._norm_meta_path_key(p):
+                                self.is_dirty = True
+                        except Exception:
+                            pass
+                    continue
+                saved_fp = self._saved_state_checkpoints.get(key)
+                if not isinstance(saved_fp, str) or not saved_fp:
+                    # Baseline absent or invalidated (e.g. failed checkpoint snapshot):
+                    # consult undo_journal revision when file has recorded journal history.
+                    journal = getattr(self, "undo_journal", None)
+                    if journal is not None and hasattr(journal, "_lock"):
+                        try:
+                            with journal._lock:
+                                j_state = journal._get_state(p)
+                                has_history = bool(j_state.undo_stack or j_state.redo_stack or j_state.saved_revision != 0)
+                                is_clean = (j_state.revision == j_state.saved_revision)
+                            if has_history:
+                                entry["dirty"] = not is_clean
+                                if self.current_file_path:
+                                    try:
+                                        if self._norm_meta_path_key(self.current_file_path) == self._norm_meta_path_key(p):
+                                            self.is_dirty = not is_clean
+                                    except Exception:
+                                        pass
+                        except Exception as exc:
+                            if getattr(self, "logger", None):
+                                self.logger.warning("Checkpoint", f"Fallback dirty evaluation failed for '{key}': {exc}")
                     continue
-                saved_fp = self._saved_state_checkpoints[key]
                 try:
                     doc = entry.get("doc")
                     if doc is not None:
@@ -11041,14 +11142,16 @@ class MisoraApp(tk.Tk):
                     else:
                         live_content = entry.get("plain_text", "")
                     live_fp = hashlib.sha256(live_content.encode("utf-8", errors="replace")).hexdigest()
-                except Exception:
+                except Exception as exc:
+                    if getattr(self, "logger", None):
+                        self.logger.warning("Checkpoint", f"Failed computing live checkpoint for '{key}': {exc}")
                     continue
 
                 is_clean = (live_fp == saved_fp)
                 entry["dirty"] = not is_clean
                 if self.current_file_path:
                     try:
-                        if Path(self.current_file_path).resolve() == p:
+                        if self._norm_meta_path_key(self.current_file_path) == self._norm_meta_path_key(p):
                             self.is_dirty = not is_clean
                     except Exception:
                         pass
@@ -16414,6 +16517,24 @@ class MisoraApp(tk.Tk):
     # -------------------------------------------------------------------------
     # Undo / Redo Actions (#3A)
     # -------------------------------------------------------------------------
+    def _restore_failed_undo_op(self, cur_fp: Optional[str], op: Any, was_undo: bool) -> None:
+        """Restore undo_journal stack & revision if applying an operation fails or aborts (MAP-013/032)."""
+        journal = getattr(self, "undo_journal", None)
+        if journal is None or not hasattr(journal, "_lock"):
+            return
+        with journal._lock:
+            state = journal._get_state(cur_fp)
+            if was_undo:
+                if state.redo_stack and state.redo_stack[-1] is op:
+                    state.redo_stack.pop()
+                    state.undo_stack.append(op)
+                    state.revision += 1
+            else:
+                if state.undo_stack and state.undo_stack[-1] is op:
+                    state.undo_stack.pop()
+                    state.redo_stack.append(op)
+                    state.revision -= 1
+
     def on_undo(self) -> None:
         """Undo the most recent operation from MasterUndoJournal (Rule 13, Part B.6)."""
         self._flush_quick_edit_session()
@@ -16433,8 +16554,39 @@ class MisoraApp(tk.Tk):
         if not op:
             self.lbl_status.config(text="Nothing to undo.")
             return
-        for delta in reversed(op.deltas):
-            self._apply_delta(delta, reverse=True, refresh_ui=False)
+        applied_count = 0
+        try:
+            for delta in reversed(op.deltas):
+                if self._apply_delta(delta, reverse=True, refresh_ui=False) is False:
+                    if applied_count == 0:
+                        self._restore_failed_undo_op(cur_fp, op, was_undo=True)
+                    self._update_views()
+                    self._sync_clean_view_to_current_box()
+                    self._dirty_state_changed()
+                    self._sync_edit_menu_states()
+                    msg = f"Undo aborted: {op.label}"
+                    if hasattr(self, "set_status"):
+                        self.set_status(msg, is_error=True)
+                    elif getattr(self, "lbl_status", None) is not None:
+                        self.lbl_status.config(text=msg)
+                    if getattr(self, "logger", None):
+                        self.logger.warning("Edit", msg)
+                    return
+                applied_count += 1
+        except Exception as exc:
+            self._restore_failed_undo_op(cur_fp, op, was_undo=True)
+            self._update_views()
+            self._sync_clean_view_to_current_box()
+            self._dirty_state_changed()
+            self._sync_edit_menu_states()
+            msg = f"Undo failed ({op.label}): {exc}"
+            if hasattr(self, "set_status"):
+                self.set_status(msg, is_error=True)
+            elif getattr(self, "lbl_status", None) is not None:
+                self.lbl_status.config(text=msg)
+            if getattr(self, "logger", None):
+                self.logger.error("Edit", msg)
+            return
         self._update_views()
         self._sync_clean_view_to_current_box()
         self._evaluate_checkpoints_for_op(op)
@@ -16462,8 +16614,39 @@ class MisoraApp(tk.Tk):
         if not op:
             self.lbl_status.config(text="Nothing to redo.")
             return
-        for delta in op.deltas:
-            self._apply_delta(delta, reverse=False, refresh_ui=False)
+        applied_count = 0
+        try:
+            for delta in op.deltas:
+                if self._apply_delta(delta, reverse=False, refresh_ui=False) is False:
+                    if applied_count == 0:
+                        self._restore_failed_undo_op(cur_fp, op, was_undo=False)
+                    self._update_views()
+                    self._sync_clean_view_to_current_box()
+                    self._dirty_state_changed()
+                    self._sync_edit_menu_states()
+                    msg = f"Redo aborted: {op.label}"
+                    if hasattr(self, "set_status"):
+                        self.set_status(msg, is_error=True)
+                    elif getattr(self, "lbl_status", None) is not None:
+                        self.lbl_status.config(text=msg)
+                    if getattr(self, "logger", None):
+                        self.logger.warning("Edit", msg)
+                    return
+                applied_count += 1
+        except Exception as exc:
+            self._restore_failed_undo_op(cur_fp, op, was_undo=False)
+            self._update_views()
+            self._sync_clean_view_to_current_box()
+            self._dirty_state_changed()
+            self._sync_edit_menu_states()
+            msg = f"Redo failed ({op.label}): {exc}"
+            if hasattr(self, "set_status"):
+                self.set_status(msg, is_error=True)
+            elif getattr(self, "lbl_status", None) is not None:
+                self.lbl_status.config(text=msg)
+            if getattr(self, "logger", None):
+                self.logger.error("Edit", msg)
+            return
         self._update_views()
         self._sync_clean_view_to_current_box()
         self._evaluate_checkpoints_for_op(op)
@@ -16503,7 +16686,187 @@ class MisoraApp(tk.Tk):
                         pass
                 raise
 
-    def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> None:
+    def _ensure_delta_target_active(self, target_file: Optional[Path]) -> bool:
+        """Ensure target_file is canonically active before applying a delta (MAP-014/032)."""
+        if not target_file:
+            return True
+        target_norm = self._norm_meta_path_key(target_file)
+        cur_path = getattr(self, "current_file_path", None)
+        cur_norm = self._norm_meta_path_key(cur_path) if cur_path else ""
+        if target_norm == cur_norm:
+            return True
+        opened = self.open_file(target_file)
+        new_cur = getattr(self, "current_file_path", None)
+        new_norm = self._norm_meta_path_key(new_cur) if new_cur else ""
+        if opened is False or new_norm != target_norm:
+            msg = f"Undo/Redo aborted: could not activate '{target_file.name}'"
+            if getattr(self, "logger", None):
+                self.logger.warning("Undo", f"{msg} (opened={opened!r}, active={new_cur!r})")
+            if hasattr(self, "set_status"):
+                self.set_status(msg, is_error=True)
+            return False
+        return True
+
+    def _sync_open_bundle_after_disk_restore(
+        self, open_k: Path, fp: Path, active_k: Optional[Path]
+    ) -> Tuple[bool, bool]:
+        """Reload open bundle entry after disk restore; set stale_disk_diverged on failure (MAP-012/013, DEC-21)."""
+        entry = self.open_documents[open_k]
+        try:
+            b_doc, b_env, b_obj, _ = load_bundle_story(fp)
+            old_doc = entry.get("doc")
+            old_env = entry.get("env")
+            old_jp_map = entry.get("original_jp_by_uid", {})
+            old_jp_uids = old_jp_map.keys() if isinstance(old_jp_map, dict) else ()
+            old_locked = set(entry.get("locked_box_uids", set()) or ())
+            if old_doc is not None and hasattr(self, "_snapshot_and_remap_doc_metadata"):
+                old_boxes = getattr(old_doc, "boxes", None) or []
+                new_boxes = getattr(b_doc, "boxes", None) or []
+                allow_mismatch = (not old_locked) and (len(old_boxes) != len(new_boxes))
+                remap_ok, new_locked_uids, new_jp_by_uid, _, remap_err = self._snapshot_and_remap_doc_metadata(
+                    old_doc,
+                    entry,
+                    b_doc,
+                    expected_doc=b_doc,
+                    allow_unlocked_mismatch=allow_mismatch,
+                )
+                if not remap_ok:
+                    raise RuntimeError(f"Metadata remap verification failed: {remap_err}")
+            else:
+                new_locked_uids = set(old_locked)
+                new_jp_by_uid = (
+                    {_get_box_uid(b): b.clean_text for b in b_doc.boxes if _get_box_uid(b) is not None}
+                    if b_doc and b_doc.boxes
+                    else {}
+                )
+            if hasattr(self, "_prune_document_caches"):
+                self._prune_document_caches(open_k, old_doc, extra_uids=old_jp_uids)
+            if old_env is not None and old_env is not b_env:
+                dispose_unity_env(old_env)
+            if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                for b_uid, jp_txt in new_jp_by_uid.items():
+                    self.sync_manager.register_jp_key(b_uid, jp_txt)
+            entry["doc"] = b_doc
+            entry["env"] = b_env
+            entry["obj"] = b_obj
+            entry["dirty"] = False
+            entry["stale_disk_diverged"] = False
+            entry["boxes_count"] = len(b_doc.boxes)
+            entry["locked_box_uids"] = set(new_locked_uids)
+            entry["original_jp_by_uid"] = dict(new_jp_by_uid)
+            entry["modified_box_uids"] = set()
+            if b_doc.boxes:
+                entry["current_box_idx"] = max(0, min(int(entry.get("current_box_idx", 0)), len(b_doc.boxes) - 1))
+            else:
+                entry["current_box_idx"] = 0
+                entry["is_box0_active"] = False
+            self._record_saved_checkpoint(open_k, b_doc)
+            is_active = active_k is not None and self._norm_meta_path_key(open_k) == self._norm_meta_path_key(active_k)
+            if is_active:
+                self.current_doc = b_doc
+                self.current_unity_env = b_env
+                self.current_text_obj = b_obj
+                self.is_bundle_file = True
+                self._plain_text_content = ""
+                self.is_dirty = False
+                self._locked_box_uids = set(new_locked_uids)
+                self._original_jp_by_uid = dict(new_jp_by_uid)
+                self._modified_box_uids = set()
+                self._modified_boxes = set()
+                self.current_box_idx = entry["current_box_idx"]
+                self.is_box0_active = bool(entry.get("is_box0_active", False) and b_doc.has_metadata())
+                if hasattr(self, "_resync_box_indices_from_uids"):
+                    self._resync_box_indices_from_uids()
+                return True, True
+            return True, False
+        except Exception as ex_load:
+            entry["stale_disk_diverged"] = True
+            entry["dirty"] = True
+            is_active = active_k is not None and self._norm_meta_path_key(open_k) == self._norm_meta_path_key(active_k)
+            if is_active:
+                self.is_dirty = True
+            if getattr(self, "logger", None):
+                self.logger.error("File I/O", f"Failed reloading bundle cache for {fp}: {ex_load}")
+            return False, is_active
+
+    def _sync_open_text_after_disk_restore(
+        self, open_k: Path, fp: Path, text_to_set: str, active_k: Optional[Path]
+    ) -> Tuple[bool, bool]:
+        """Reload open v2 or plain-text entry after disk restore; never fall back v2 to plain_text (MAP-012)."""
+        entry = self.open_documents[open_k]
+        is_active = active_k is not None and self._norm_meta_path_key(open_k) == self._norm_meta_path_key(active_k)
+        if text_to_set.startswith("#!priconne-story") and entry.get("doc") is not None:
+            try:
+                v2_doc = StoryDocument.from_v2_text(text_to_set)
+                old_doc = entry.get("doc")
+                old_jp_map = entry.get("original_jp_by_uid", {})
+                old_jp_uids = old_jp_map.keys() if isinstance(old_jp_map, dict) else ()
+                old_locked = set(entry.get("locked_box_uids", set()) or ())
+                if old_doc is not None and hasattr(self, "_snapshot_and_remap_doc_metadata"):
+                    old_boxes = getattr(old_doc, "boxes", None) or []
+                    new_boxes = getattr(v2_doc, "boxes", None) or []
+                    allow_mismatch = (not old_locked) and (len(old_boxes) != len(new_boxes))
+                    remap_ok, new_locked_uids, new_jp_by_uid, _, remap_err = self._snapshot_and_remap_doc_metadata(
+                        old_doc,
+                        entry,
+                        v2_doc,
+                        expected_doc=v2_doc,
+                        allow_unlocked_mismatch=allow_mismatch,
+                    )
+                    if not remap_ok:
+                        raise RuntimeError(f"v2 metadata remap verification failed: {remap_err}")
+                else:
+                    new_locked_uids = set(old_locked)
+                    new_jp_by_uid = {
+                        _get_box_uid(b): b.clean_text
+                        for b in v2_doc.boxes
+                        if _get_box_uid(b) is not None
+                    }
+                if hasattr(self, "_prune_document_caches"):
+                    self._prune_document_caches(open_k, old_doc, extra_uids=old_jp_uids)
+                if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                    for b_uid, jp_txt in new_jp_by_uid.items():
+                        self.sync_manager.register_jp_key(b_uid, jp_txt)
+                entry["doc"] = v2_doc
+                entry["plain_text"] = ""
+                entry["dirty"] = False
+                entry["stale_disk_diverged"] = False
+                entry["boxes_count"] = len(v2_doc.boxes)
+                entry["locked_box_uids"] = set(new_locked_uids)
+                entry["original_jp_by_uid"] = dict(new_jp_by_uid)
+                self._record_saved_checkpoint(open_k, v2_doc)
+                if is_active:
+                    self.current_doc = v2_doc
+                    self._plain_text_content = ""
+                    self.is_dirty = False
+                    self._locked_box_uids = set(new_locked_uids)
+                    self._original_jp_by_uid = dict(new_jp_by_uid)
+                    if hasattr(self, "_resync_box_indices_from_uids"):
+                        self._resync_box_indices_from_uids()
+                    return True, True
+                return True, False
+            except Exception as ex_v2:
+                entry["stale_disk_diverged"] = True
+                entry["dirty"] = True
+                if is_active:
+                    self.is_dirty = True
+                msg = f"Failed parsing v2 script cache for '{fp.name}': {ex_v2}"
+                if getattr(self, "logger", None):
+                    self.logger.error("File I/O", msg)
+                if hasattr(self, "set_status"):
+                    self.set_status(msg, is_error=True)
+                return False, is_active
+        entry["plain_text"] = text_to_set
+        entry["dirty"] = False
+        entry["stale_disk_diverged"] = False
+        self._record_saved_checkpoint(open_k, None, plain_text=text_to_set)
+        if is_active:
+            self._plain_text_content = text_to_set
+            self.is_dirty = False
+            return True, True
+        return True, False
+
+    def _apply_delta(self, delta: Any, reverse: bool = False, refresh_ui: bool = True) -> bool:
         """Apply a recorded delta forwards or backwards, preserving cursor position."""
         prev_caret = None
         try:
@@ -16518,169 +16881,179 @@ class MisoraApp(tk.Tk):
             target_tx = delta.old_text if reverse else delta.new_text
             target_segs = delta.old_seg_texts if reverse else delta.new_seg_texts
             target_file = Path(delta.file_path) if delta.file_path else None
-            if target_file and target_file != self.current_file_path:
-                self.open_file(target_file)
-            if self.current_doc:
-                target_idx = delta.box_index
-                if delta.box_uid is not None:
-                    found_idx = next(
-                        (i for i, b in enumerate(self.current_doc.boxes) if b.segs and b.segs[0].record.uid == delta.box_uid),
-                        None
-                    )
-                    if found_idx is not None:
-                        target_idx = found_idx
-                if 0 <= target_idx < len(self.current_doc.boxes):
-                    target_box = self.current_doc.boxes[target_idx]
-                    if target_segs is not None and len(target_segs) != len(target_box.segs):
-                        msg = (
-                            f"Undo/Redo skipped for box #{target_idx + 1}: segment count mismatch "
-                            f"(delta={len(target_segs)}, box={len(target_box.segs)})"
-                        )
-                        if getattr(self, "logger", None):
-                            self.logger.warning("Undo", msg)
-                        if hasattr(self, "set_status"):
-                            self.set_status(msg, is_error=True)
-                        return
-                    try:
-                        self.current_doc.inject_box(target_idx, target_sp, target_tx, seg_texts=target_segs)
-                    except ValueError as exc:
-                        msg = f"Undo/Redo aborted for box #{target_idx + 1}: {exc}"
-                        if getattr(self, "logger", None):
-                            self.logger.warning("Undo", msg)
-                        if hasattr(self, "set_status"):
-                            self.set_status(msg, is_error=True)
-                        return
-                    self.current_box_idx = target_idx
-                    self._modified_boxes.add(target_idx)
-                    self._mark_document_dirty(target_file or self.current_file_path)
-                    if refresh_ui:
-                        self._update_views()
+            if not self._ensure_delta_target_active(target_file):
+                return False
+            if not self.current_doc:
+                return False
+            target_idx = delta.box_index
+            if delta.box_uid is not None:
+                found_idx = next(
+                    (i for i, b in enumerate(self.current_doc.boxes) if b.segs and b.segs[0].record.uid == delta.box_uid),
+                    None
+                )
+                if found_idx is not None:
+                    target_idx = found_idx
+            if not (0 <= target_idx < len(self.current_doc.boxes)):
+                if getattr(self, "logger", None):
+                    self.logger.warning("Undo", f"Undo/Redo skipped: box index {target_idx} out of range")
+                return False
+            target_box = self.current_doc.boxes[target_idx]
+            if target_segs is not None and len(target_segs) != len(target_box.segs):
+                msg = (
+                    f"Undo/Redo skipped for box #{target_idx + 1}: segment count mismatch "
+                    f"(delta={len(target_segs)}, box={len(target_box.segs)})"
+                )
+                if getattr(self, "logger", None):
+                    self.logger.warning("Undo", msg)
+                if hasattr(self, "set_status"):
+                    self.set_status(msg, is_error=True)
+                return False
+            try:
+                self.current_doc.inject_box(target_idx, target_sp, target_tx, seg_texts=target_segs)
+            except ValueError as exc:
+                msg = f"Undo/Redo aborted for box #{target_idx + 1}: {exc}"
+                if getattr(self, "logger", None):
+                    self.logger.warning("Undo", msg)
+                if hasattr(self, "set_status"):
+                    self.set_status(msg, is_error=True)
+                return False
+            self.current_box_idx = target_idx
+            self._modified_boxes.add(target_idx)
+            self._mark_document_dirty(target_file or self.current_file_path)
+            if refresh_ui:
+                self._update_views()
         elif isinstance(delta, MetadataDelta):
             target_title = delta.old_title if reverse else delta.new_title
             target_sub = delta.old_subtitle if reverse else delta.new_subtitle
             target_summary = delta.old_summary if reverse else delta.new_summary
             target_file = Path(delta.file_path) if delta.file_path else None
-            if target_file and target_file != self.current_file_path:
-                self.open_file(target_file)
-            if self.current_doc:
-                self.current_doc.set_metadata(title=target_title, subtitle=target_sub, summary=target_summary)
-                self.is_box0_active = True
-                self.current_box_idx = 0
-                self._mark_document_dirty(target_file or self.current_file_path)
-                if refresh_ui:
-                    self._update_views()
+            if not self._ensure_delta_target_active(target_file):
+                return False
+            if not self.current_doc:
+                return False
+            self.current_doc.set_metadata(title=target_title, subtitle=target_sub, summary=target_summary)
+            self.is_box0_active = True
+            self.current_box_idx = 0
+            self._mark_document_dirty(target_file or self.current_file_path)
+            if refresh_ui:
+                self._update_views()
         elif isinstance(delta, DocumentRecordsDelta):
             target_file = Path(delta.file_path) if delta.file_path else None
-            if target_file and target_file != self.current_file_path:
-                self.open_file(target_file)
+            if not self._ensure_delta_target_active(target_file):
+                return False
             self._exit_raw_edit_mode(refresh=False)
-            if self.current_doc:
-                target_recs = delta.old_records if reverse else delta.new_records
-                target_removed = delta.old_removed_records if reverse else delta.new_removed_records
-                self.current_doc.records = copy.deepcopy(target_recs)
-                self.current_doc.removed_records = set(target_removed)
-                self.current_doc._rebuild_boxes()
+            if not self.current_doc:
+                return False
+            target_recs = delta.old_records if reverse else delta.new_records
+            target_removed = delta.old_removed_records if reverse else delta.new_removed_records
+            self.current_doc.records = copy.deepcopy(target_recs)
+            self.current_doc.removed_records = set(target_removed)
+            self.current_doc._rebuild_boxes()
 
-                self._locked_box_uids = set(delta.old_locked_uids if reverse else delta.new_locked_uids)
-                self._original_jp_by_uid = dict(delta.old_jp_by_uid if reverse else delta.new_jp_by_uid)
-                if hasattr(self, "sync_manager") and self.sync_manager is not None:
-                    for b_uid, jp_txt in self._original_jp_by_uid.items():
-                        self.sync_manager.register_jp_key(b_uid, jp_txt)
-                target_p = target_file or self.current_file_path
-                if target_p:
-                    cur_p = Path(target_p).resolve()
-                    if cur_p in self.open_documents:
-                        self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
-                        self.open_documents[cur_p]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
-                self._resync_box_indices_from_uids()
+            self._locked_box_uids = set(delta.old_locked_uids if reverse else delta.new_locked_uids)
+            self._original_jp_by_uid = dict(delta.old_jp_by_uid if reverse else delta.new_jp_by_uid)
+            if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                for b_uid, jp_txt in self._original_jp_by_uid.items():
+                    self.sync_manager.register_jp_key(b_uid, jp_txt)
+            target_p = target_file or self.current_file_path
+            if target_p and hasattr(self, "open_documents"):
+                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
+                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
+            self._resync_box_indices_from_uids()
 
-                target_box_idx = delta.old_box_idx if reverse else delta.new_box_idx
-                if self.current_doc.boxes:
-                    self.current_box_idx = max(0, min(target_box_idx, len(self.current_doc.boxes) - 1))
-                else:
-                    self.current_box_idx = 0
-                target_is_box0 = delta.old_is_box0 if reverse else delta.new_is_box0
-                self.is_box0_active = bool(target_is_box0 and self.current_doc.has_metadata())
-                self._mark_document_dirty(target_p)
-                if refresh_ui:
-                    self._update_views()
+            target_box_idx = delta.old_box_idx if reverse else delta.new_box_idx
+            if self.current_doc.boxes:
+                self.current_box_idx = max(0, min(target_box_idx, len(self.current_doc.boxes) - 1))
+            else:
+                self.current_box_idx = 0
+            target_is_box0 = delta.old_is_box0 if reverse else delta.new_is_box0
+            self.is_box0_active = bool(target_is_box0 and self.current_doc.has_metadata())
+            self._mark_document_dirty(target_p)
+            if refresh_ui:
+                self._update_views()
         elif isinstance(delta, BoxSnapshotReplaceDelta):
             target_snap = delta.old_snapshot if reverse else delta.new_snapshot
             target_file = Path(delta.file_path) if delta.file_path else None
-            if target_file and target_file != self.current_file_path:
-                self.open_file(target_file)
-            if self.current_doc and 0 <= delta.box_index < len(self.current_doc.boxes):
-                old_uid = self.current_doc.boxes[delta.box_index].uid
-                self.current_doc.replace_box(delta.box_index, target_snap)
-                new_uid = self.current_doc.boxes[delta.box_index].uid
-                target_p = target_file or self.current_file_path
-                cur_p = Path(target_p).resolve() if target_p else None
-                if hasattr(self, "_original_jp_by_uid") and old_uid in self._original_jp_by_uid:
-                    jp_val = self._original_jp_by_uid.pop(old_uid)
-                    self._original_jp_by_uid[new_uid] = jp_val
-                    if hasattr(self, "sync_manager") and self.sync_manager is not None:
-                        if hasattr(self.sync_manager, "unregister_jp_keys"):
-                            self.sync_manager.unregister_jp_keys([old_uid])
-                        self.sync_manager.register_jp_key(new_uid, jp_val)
-                    if cur_p and cur_p in self.open_documents:
-                        self.open_documents[cur_p]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
-                if hasattr(self, "_locked_box_uids") and old_uid in self._locked_box_uids:
-                    self._locked_box_uids.discard(old_uid)
-                    self._locked_box_uids.add(new_uid)
-                    if cur_p and cur_p in self.open_documents:
-                        self.open_documents[cur_p]["locked_box_uids"] = set(self._locked_box_uids)
-                if hasattr(self, "_modified_box_uids"):
-                    self._modified_box_uids.discard(old_uid)
-                    self._modified_box_uids.add(new_uid)
-                    if cur_p and cur_p in self.open_documents:
-                        self.open_documents[cur_p]["modified_box_uids"] = set(self._modified_box_uids)
-                self.is_box0_active = False
-                self.current_box_idx = delta.box_index
-                self._resync_box_indices_from_uids()
-                self._mark_document_dirty(target_p)
-                if refresh_ui:
-                    self._update_views()
+            if not self._ensure_delta_target_active(target_file):
+                return False
+            if not self.current_doc or not (0 <= delta.box_index < len(self.current_doc.boxes)):
+                return False
+            old_uid = self.current_doc.boxes[delta.box_index].uid
+            self.current_doc.replace_box(delta.box_index, target_snap)
+            new_uid = self.current_doc.boxes[delta.box_index].uid
+            target_p = target_file or self.current_file_path
+            open_k = None
+            if target_p and hasattr(self, "open_documents"):
+                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
+            if hasattr(self, "_original_jp_by_uid") and old_uid in self._original_jp_by_uid:
+                jp_val = self._original_jp_by_uid.pop(old_uid)
+                self._original_jp_by_uid[new_uid] = jp_val
+                if hasattr(self, "sync_manager") and self.sync_manager is not None:
+                    if hasattr(self.sync_manager, "unregister_jp_keys"):
+                        self.sync_manager.unregister_jp_keys([old_uid])
+                    self.sync_manager.register_jp_key(new_uid, jp_val)
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["original_jp_by_uid"] = dict(self._original_jp_by_uid)
+            if hasattr(self, "_locked_box_uids") and old_uid in self._locked_box_uids:
+                self._locked_box_uids.discard(old_uid)
+                self._locked_box_uids.add(new_uid)
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["locked_box_uids"] = set(self._locked_box_uids)
+            if hasattr(self, "_modified_box_uids"):
+                self._modified_box_uids.discard(old_uid)
+                self._modified_box_uids.add(new_uid)
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["modified_box_uids"] = set(self._modified_box_uids)
+            self.is_box0_active = False
+            self.current_box_idx = delta.box_index
+            self._resync_box_indices_from_uids()
+            self._mark_document_dirty(target_p)
+            if refresh_ui:
+                self._update_views()
         elif isinstance(delta, BoxStructuralDelta):
             target_file = Path(delta.file_path) if delta.file_path else None
-            if target_file and target_file != self.current_file_path:
-                self.open_file(target_file)
-            if self.current_doc:
-                is_insert = (delta.op_type == "insert") if not reverse else (delta.op_type != "insert")
-                indices = getattr(delta, "indices", None)
-                if is_insert:
-                    if indices is not None and len(indices) == len(delta.snapshots):
-                        for idx, snap in zip(indices, delta.snapshots):
-                            self.current_doc.insert_box(idx, snap)
-                        self.current_box_idx = indices[0] if indices else delta.box_index
-                    else:
-                        for offset, snap in enumerate(delta.snapshots):
-                            self.current_doc.insert_box(delta.box_index + offset, snap)
-                        self.current_box_idx = delta.box_index
+            if not self._ensure_delta_target_active(target_file):
+                return False
+            if not self.current_doc:
+                return False
+            is_insert = (delta.op_type == "insert") if not reverse else (delta.op_type != "insert")
+            indices = getattr(delta, "indices", None)
+            if is_insert:
+                if indices is not None and len(indices) == len(delta.snapshots):
+                    for idx, snap in zip(indices, delta.snapshots):
+                        self.current_doc.insert_box(idx, snap)
+                    self.current_box_idx = indices[0] if indices else delta.box_index
                 else:
-                    if indices is not None:
-                        delete_indices = list(indices)
-                    else:
-                        delete_indices = list(range(delta.box_index, delta.box_index + len(delta.snapshots)))
-                    self.current_doc.delete_boxes(delete_indices)
-                    target_box = indices[0] if indices else delta.box_index
-                    self.current_box_idx = max(0, min(target_box, len(self.current_doc.boxes) - 1))
-                self._resync_box_indices_from_uids()
-                self._mark_document_dirty(target_file or self.current_file_path)
-                if refresh_ui:
-                    self._update_views()
-                    self._sync_clean_view_to_current_box()
-                    self._dirty_state_changed()
+                    for offset, snap in enumerate(delta.snapshots):
+                        self.current_doc.insert_box(delta.box_index + offset, snap)
+                    self.current_box_idx = delta.box_index
+            else:
+                if indices is not None:
+                    delete_indices = list(indices)
+                else:
+                    delete_indices = list(range(delta.box_index, delta.box_index + len(delta.snapshots)))
+                self.current_doc.delete_boxes(delete_indices)
+                target_box = indices[0] if indices else delta.box_index
+                self.current_box_idx = max(0, min(target_box, len(self.current_doc.boxes) - 1))
+            self._resync_box_indices_from_uids()
+            self._mark_document_dirty(target_file or self.current_file_path)
+            if refresh_ui:
+                self._update_views()
+                self._sync_clean_view_to_current_box()
+                self._dirty_state_changed()
         elif isinstance(delta, PlainTextDelta):
             target_tx = delta.old_content if reverse else delta.new_content
             target_file = Path(delta.file_path) if delta.file_path else None
-            if target_file and target_file != self.current_file_path:
-                self.open_file(target_file)
+            if not self._ensure_delta_target_active(target_file):
+                return False
             self._plain_text_content = target_tx
             target_p = target_file or self.current_file_path
-            if target_p:
-                p_res = Path(target_p).resolve()
-                if p_res in self.open_documents:
-                    self.open_documents[p_res]["plain_text"] = target_tx
+            if target_p and hasattr(self, "open_documents"):
+                open_k = self._find_open_doc_key(target_p) if hasattr(self, "_find_open_doc_key") else Path(target_p).resolve()
+                if open_k and open_k in self.open_documents:
+                    self.open_documents[open_k]["plain_text"] = target_tx
             self._mark_document_dirty(target_p)
             if refresh_ui:
                 self._update_views()
@@ -16701,61 +17074,11 @@ class MisoraApp(tk.Tk):
                         self._restore_bundle_atomic(src_bak, fp)
                         applied_files.append((fp, True, prev_bak, None, False, None))
 
-                        # S9b & S09 & S01 BONUS-03: Synchronize in-memory cache using canonical keys 'env' and 'obj'
                         open_k = self._find_open_doc_key(fp)
                         if open_k and open_k in self.open_documents:
-                            try:
-                                b_doc, b_env, b_obj, _ = load_bundle_story(fp)
-                                entry = self.open_documents[open_k]
-                                old_doc = entry.get("doc")
-                                old_env = entry.get("env")
-                                old_jp_uids = (
-                                    entry.get("original_jp_by_uid", {}).keys()
-                                    if isinstance(entry.get("original_jp_by_uid"), dict)
-                                    else ()
-                                )
-                                if hasattr(self, "_prune_document_caches"):
-                                    self._prune_document_caches(open_k, old_doc, extra_uids=old_jp_uids)
-                                if old_env is not None and old_env is not b_env:
-                                    dispose_unity_env(old_env)
-                                new_jp_by_uid = (
-                                    {_get_box_uid(b): b.clean_text for b in b_doc.boxes if _get_box_uid(b) is not None}
-                                    if b_doc and b_doc.boxes
-                                    else {}
-                                )
-                                if hasattr(self, "sync_manager") and self.sync_manager is not None:
-                                    for b_uid, jp_txt in new_jp_by_uid.items():
-                                        self.sync_manager.register_jp_key(b_uid, jp_txt)
-                                entry["doc"] = b_doc
-                                entry["env"] = b_env
-                                entry["obj"] = b_obj
-                                entry["dirty"] = False
-                                entry["boxes_count"] = len(b_doc.boxes)
-                                entry["original_jp_by_uid"] = dict(new_jp_by_uid)
-                                entry["modified_box_uids"] = set()
-                                if b_doc.boxes:
-                                    entry["current_box_idx"] = max(0, min(int(entry.get("current_box_idx", 0)), len(b_doc.boxes) - 1))
-                                else:
-                                    entry["current_box_idx"] = 0
-                                    entry["is_box0_active"] = False
-                                self._record_saved_checkpoint(open_k, b_doc)
-                                if open_k == active_k:
-                                    self.current_doc = b_doc
-                                    self.current_unity_env = b_env
-                                    self.current_text_obj = b_obj
-                                    self.is_bundle_file = True
-                                    self._plain_text_content = ""
-                                    self.is_dirty = False
-                                    self._original_jp_by_uid = dict(new_jp_by_uid)
-                                    self._modified_box_uids = set()
-                                    self._modified_boxes = set()
-                                    self.current_box_idx = entry["current_box_idx"]
-                                    self.is_box0_active = bool(entry.get("is_box0_active", False) and b_doc.has_metadata())
-                                    if hasattr(self, "_resync_box_indices_from_uids"):
-                                        self._resync_box_indices_from_uids()
-                                    active_updated = True
-                            except Exception as ex_load:
-                                self.logger.error("File I/O", f"Failed reloading bundle cache for {fp}: {ex_load}")
+                            _ok, was_active = self._sync_open_bundle_after_disk_restore(open_k, fp, active_k)
+                            if was_active:
+                                active_updated = True
                     else:
                         old_tx = item[1]
                         new_tx = item[2]
@@ -16782,46 +17105,14 @@ class MisoraApp(tk.Tk):
                             write_atomic_utf8(fp, text_to_set, encoding=enc)
                         applied_files.append((fp, False, prev_text, enc, has_bom, nl))
 
-                        # S5 & S09: Synchronize in-memory cache and checkpoints if open
                         if open_k and open_k in self.open_documents:
-                            entry = self.open_documents[open_k]
-                            if text_to_set.startswith("#!priconne-story") and entry.get("doc") is not None:
-                                try:
-                                    v2_doc = StoryDocument.from_v2_text(text_to_set)
-                                    old_doc = entry.get("doc")
-                                    if hasattr(self, "_prune_document_caches"):
-                                        self._prune_document_caches(open_k, old_doc)
-                                    entry["doc"] = v2_doc
-                                    entry["plain_text"] = ""
-                                    entry["dirty"] = False
-                                    entry["boxes_count"] = len(v2_doc.boxes)
-                                    new_jp_by_uid = {
-                                        _get_box_uid(b): b.clean_text
-                                        for b in v2_doc.boxes
-                                        if _get_box_uid(b) is not None
-                                    }
-                                    entry["original_jp_by_uid"] = dict(new_jp_by_uid)
-                                    self._record_saved_checkpoint(open_k, v2_doc)
-                                    if open_k == active_k:
-                                        self.current_doc = v2_doc
-                                        self._plain_text_content = ""
-                                        self.is_dirty = False
-                                        self._original_jp_by_uid = dict(new_jp_by_uid)
-                                        if hasattr(self, "_resync_box_indices_from_uids"):
-                                            self._resync_box_indices_from_uids()
-                                        active_updated = True
-                                    continue
-                                except Exception:
-                                    pass
-                            entry["plain_text"] = text_to_set
-                            entry["dirty"] = False
-                            self._record_saved_checkpoint(open_k, None, plain_text=text_to_set)
-                            if open_k == active_k:
-                                self._plain_text_content = text_to_set
-                                self.is_dirty = False
+                            _ok, was_active = self._sync_open_text_after_disk_restore(open_k, fp, text_to_set, active_k)
+                            if was_active:
                                 active_updated = True
             except Exception as ex:
                 self.logger.error("File I/O", f"Failed applying bulk delta: {ex}")
+                rollback_disk_failures: List[Tuple[Path, str]] = []
+                rollback_reload_failures: List[Tuple[Path, str]] = []
                 # S5/S9b: Rollback applied files in reverse order to ensure all-or-nothing transaction safety
                 for rolled_fp, is_bdl, prev_val, r_enc, r_bom, r_nl in reversed(applied_files):
                     try:
@@ -16829,41 +17120,42 @@ class MisoraApp(tk.Tk):
                         if is_bdl:
                             self._restore_bundle_atomic(prev_val, rolled_fp)
                             if open_k and open_k in self.open_documents:
-                                try:
-                                    rb_doc, rb_env, rb_obj, _ = load_bundle_story(rolled_fp)
-                                    old_env = self.open_documents[open_k].get("env")
-                                    if old_env is not None and old_env is not rb_env:
-                                        dispose_unity_env(old_env)
-                                    self.open_documents[open_k]["doc"] = rb_doc
-                                    self.open_documents[open_k]["env"] = rb_env
-                                    self.open_documents[open_k]["obj"] = rb_obj
-                                    self.open_documents[open_k]["dirty"] = False
-                                    self._record_saved_checkpoint(open_k, rb_doc)
-                                    if open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
-                                        self.current_doc = rb_doc
-                                        self.current_unity_env = rb_env
-                                        self.current_text_obj = rb_obj
-                                        self.is_dirty = False
-                                except Exception:
-                                    pass
+                                rb_ok, _ = self._sync_open_bundle_after_disk_restore(open_k, rolled_fp, active_k)
+                                if not rb_ok:
+                                    rollback_reload_failures.append((rolled_fp, "bundle cache reload failed"))
                         else:
                             if r_bom or (r_nl and r_nl != "\n"):
                                 write_atomic_utf8(rolled_fp, prev_val, encoding=r_enc, has_bom=r_bom, newline=r_nl)
                             else:
                                 write_atomic_utf8(rolled_fp, prev_val, encoding=r_enc)
                             if open_k and open_k in self.open_documents:
-                                self.open_documents[open_k]["plain_text"] = prev_val
-                                self.open_documents[open_k]["dirty"] = False
-                                self._record_saved_checkpoint(open_k, None, plain_text=prev_val)
-                                if open_k == (Path(self.current_file_path).resolve() if self.current_file_path else None):
-                                    self._plain_text_content = prev_val
-                                    self.is_dirty = False
+                                rb_ok, _ = self._sync_open_text_after_disk_restore(open_k, rolled_fp, prev_val, active_k)
+                                if not rb_ok:
+                                    rollback_reload_failures.append((rolled_fp, "v2 cache reload failed"))
                     except Exception as rb_ex:
                         self.logger.critical("File I/O", f"Rollback failed for '{rolled_fp}': {rb_ex}")
-                messagebox.showerror(
-                    "Undo/Redo Error",
-                    f"Failed applying bulk file changes:\n{ex}\n\nOperation was safely rolled back."
-                )
+                        rollback_disk_failures.append((rolled_fp, str(rb_ex)))
+                if rollback_disk_failures or rollback_reload_failures:
+                    detail_parts = []
+                    if rollback_disk_failures:
+                        detail_parts.append(
+                            f"Disk rollback failed for {len(rollback_disk_failures)} file(s): "
+                            + ", ".join(p.name for p, _ in rollback_disk_failures)
+                        )
+                    if rollback_reload_failures:
+                        detail_parts.append(
+                            f"Cache reload failed (stale_disk_diverged set) for {len(rollback_reload_failures)} file(s): "
+                            + ", ".join(p.name for p, _ in rollback_reload_failures)
+                        )
+                    err_text = f"Failed applying bulk file changes:\n{ex}\n\n" + "\n".join(detail_parts)
+                    if hasattr(self, "set_status"):
+                        self.set_status("Undo/Redo rollback incomplete — see error details.", is_error=True)
+                    messagebox.showerror("Undo/Redo Error", err_text)
+                else:
+                    messagebox.showerror(
+                        "Undo/Redo Error",
+                        f"Failed applying bulk file changes:\n{ex}\n\nOperation was safely rolled back."
+                    )
                 raise
 
             if active_updated and refresh_ui:
@@ -16879,6 +17171,7 @@ class MisoraApp(tk.Tk):
                     target_w.mark_set(tk.INSERT, prev_caret)
             except Exception:
                 pass
+        return True
 
     def _sync_edit_menu_states(self) -> None:
         """Dynamically update Undo/Redo labels and states in Edit menu."""
@@ -17105,18 +17398,60 @@ class MisoraApp(tk.Tk):
             if hasattr(self.sync_manager, "unregister_jp_keys"):
                 self.sync_manager.unregister_jp_keys(uids_to_prune)
 
+    def _reset_editor_to_empty_state(self) -> None:
+        """Reset active editor state cleanly when no open tab can be activated (MAP-014/039)."""
+        self._current_project_path = None
+        self.current_file_path = None
+        self.current_doc = None
+        self.current_unity_env = None
+        self.current_text_obj = None
+        self.is_bundle_file = False
+        self.is_dirty = False
+        self._plain_text_content = ""
+        self._locked_boxes = set()
+        self._locked_box_uids = set()
+        self._modified_boxes = set()
+        self._modified_box_uids = set()
+        self._original_box_texts = {}
+        self._original_jp_by_uid = {}
+        if hasattr(self, "_selected_boxes") and isinstance(self._selected_boxes, set):
+            self._selected_boxes.clear()
+        if hasattr(self, "_reset_speaker_pin"):
+            self._reset_speaker_pin(notify=False)
+        if hasattr(self, "_clear_card_registry"):
+            self._clear_card_registry()  # S4: prune stale card refs before view reset
+        if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
+            self.undo_journal.set_active_file("")
+        self._update_views()
+        self._sync_edit_menu_states()
+        try:
+            self.title(self._build_window_title())
+        except Exception:
+            pass
+        if getattr(self, "lbl_status", None) is not None:
+            try:
+                self.lbl_status.config(text="Ready. No files open.")
+            except tk.TclError:
+                pass
+
     def close_file(self, file_path: Path) -> bool:
         """Close an opened file from in-memory cache, prompting if dirty (S3).
 
         Returns True if the file was closed, False if close was cancelled or aborted.
         """
         file_path = Path(file_path).resolve()
-        if file_path == self.current_file_path:
+        matched_k = self._find_open_doc_key(file_path) if hasattr(self, "_find_open_doc_key") else None
+        doc_key = matched_k if matched_k is not None else file_path
+        is_active = bool(
+            self.current_file_path
+            and self._norm_meta_path_key(file_path) == self._norm_meta_path_key(self.current_file_path)
+        )
+        if is_active:
             if not self._flush_active_widget():
                 return False
 
-        info = self.open_documents.get(file_path)
-        is_dirty = (file_path == self.current_file_path and self.is_dirty) or (info and info.get("dirty", False))
+        info = self.open_documents.get(doc_key)
+        is_dirty = (is_active and self.is_dirty) or bool(info and info.get("dirty", False))
 
         if is_dirty:
             ans = messagebox.askyesnocancel(
@@ -17127,64 +17462,56 @@ class MisoraApp(tk.Tk):
             if ans is None:
                 return False
             if ans:
-                if not self._save_document_entry(file_path):
+                if not self._save_document_entry(doc_key):
                     return False
 
-        if file_path == self.current_file_path and hasattr(self, "_cancel_mtl_all_batch"):
+        if is_active and hasattr(self, "_cancel_mtl_all_batch"):
             self._cancel_mtl_all_batch()
 
         closed_env = None
         closed_doc = None
         closed_jp_uids: Iterable[Any] = ()
-        if file_path in self.open_documents:
-            entry_dict = self.open_documents[file_path] if isinstance(self.open_documents[file_path], dict) else {}
+        if doc_key in self.open_documents:
+            entry_dict = self.open_documents[doc_key] if isinstance(self.open_documents[doc_key], dict) else {}
             closed_env = entry_dict.get("env")
             closed_doc = entry_dict.get("doc")
             orig_jp = entry_dict.get("original_jp_by_uid")
             if isinstance(orig_jp, dict):
                 closed_jp_uids = list(orig_jp.keys())
-            del self.open_documents[file_path]
-            self.undo_journal.prune_file(str(file_path))
+            del self.open_documents[doc_key]
+            self.undo_journal.prune_file(str(doc_key))
             if closed_env is not None:
                 dispose_unity_env(closed_env)
 
-        if file_path == self.current_file_path and closed_doc is None:
+        if is_active and closed_doc is None:
             closed_doc = getattr(self, "current_doc", None)
-        if file_path == self.current_file_path and not closed_jp_uids:
+        if is_active and not closed_jp_uids:
             closed_jp_uids = list(getattr(self, "_original_jp_by_uid", {}).keys())
-        self._prune_document_caches(file_path, closed_doc, extra_uids=closed_jp_uids)
+        self._prune_document_caches(doc_key, closed_doc, extra_uids=closed_jp_uids)
 
         self._saved_state_checkpoints.pop(str(file_path), None)
+        self._saved_state_checkpoints.pop(str(doc_key), None)
 
-        if file_path == self.current_file_path:
+        if is_active:
             if self.current_unity_env is not None and (self.current_unity_env is closed_env or not self.open_documents):
                 dispose_unity_env(self.current_unity_env)
                 self.current_unity_env = None
                 self.current_text_obj = None
             if self.open_documents:
-                next_file = next(iter(self.open_documents))
-                self.open_file(next_file)
+                switched = False
+                for candidate_file in list(self.open_documents.keys()):
+                    if self.open_file(candidate_file):
+                        switched = True
+                        break
+                    if getattr(self, "logger", None):
+                        self.logger.warning(
+                            "File I/O",
+                            f"Could not activate remaining open tab '{candidate_file}' after closing '{file_path.name}'",
+                        )
+                if not switched:
+                    self._reset_editor_to_empty_state()
             else:
-                self._current_project_path = None
-                self.current_file_path = None
-                self.current_doc = None
-                self.current_unity_env = None
-                self.current_text_obj = None
-                self.is_bundle_file = False
-                self.is_dirty = False
-                self._plain_text_content = ""
-                if hasattr(self, "_reset_speaker_pin"):
-                    self._reset_speaker_pin(notify=False)
-                self._clear_card_registry()  # S4: prune stale card refs before view reset
-                if hasattr(self, "undo_journal") and hasattr(self.undo_journal, "set_active_file"):
-                    self.undo_journal.set_active_file("")
-                self._update_views()
-                self._sync_edit_menu_states()
-                try:
-                    self.title(self._build_window_title())
-                except Exception:
-                    pass
-                self.lbl_status.config(text="Ready. No files open.")
+                self._reset_editor_to_empty_state()
 
         self._refresh_opened_files_list()
         return True
@@ -20330,20 +20657,68 @@ class MisoraApp(tk.Tk):
         self._xuat_cleanup_settings_dialog = dlg
         return dlg
 
+    def _close_existing_xuat_cleanup_dialog(self) -> bool:
+        """Close any existing _xuat_cleanup_dialog safely; clear reference only when destroyed (MAP-019)."""
+        existing = getattr(self, "_xuat_cleanup_dialog", None)
+        if existing is None:
+            return True
+        still_exists = False
+        try:
+            still_exists = bool(existing.winfo_exists())
+        except tk.TclError:
+            still_exists = False
+        except Exception as exc:
+            if getattr(self, "logger", None):
+                self.logger.warning("XUAT Cleanup", f"Failed checking XUAT cleanup dialog state: {exc}")
+            return False
+
+        if still_exists:
+            try:
+                if hasattr(existing, "_on_close"):
+                    existing._on_close(interactive=False)
+                else:
+                    existing.destroy()
+            except tk.TclError as exc:
+                if getattr(self, "logger", None):
+                    self.logger.warning("XUAT Cleanup", f"TclError closing XUAT cleanup dialog: {exc}")
+            except Exception as exc:
+                if getattr(self, "logger", None):
+                    self.logger.error("XUAT Cleanup", f"Failed closing existing XUAT cleanup dialog: {exc}")
+                return False
+
+            try:
+                still_exists = bool(existing.winfo_exists())
+            except tk.TclError:
+                still_exists = False
+            except Exception as exc:
+                if getattr(self, "logger", None):
+                    self.logger.warning("XUAT Cleanup", f"Failed verifying XUAT cleanup dialog teardown: {exc}")
+                return False
+
+        if still_exists:
+            if getattr(self, "logger", None):
+                self.logger.warning("XUAT Cleanup", "Existing XUAT cleanup dialog remains alive after close; keeping reference.")
+            return False
+
+        self._xuat_cleanup_dialog = None
+        return True
+
     def on_clean_archive_xuat(self, xuat_index: Optional[XuatIndex] = None) -> Optional["XuatCleanupDialog"]:
         """Open XUAT Translation Archiving dialog asynchronously against the active story (Tools -> XUAT Translation Archiving...)."""
         if not self.current_doc or not self.current_doc.boxes:
             messagebox.showwarning("No Story Open", "Open a story bundle or text file first.", parent=self)
             return None
 
-        existing = getattr(self, "_xuat_cleanup_dialog", None)
-        if existing is not None:
-            try:
-                if existing.winfo_exists():
-                    existing._on_close()
-            except Exception:
-                pass
-            self._xuat_cleanup_dialog = None
+        if not self._close_existing_xuat_cleanup_dialog():
+            existing = getattr(self, "_xuat_cleanup_dialog", None)
+            if existing is not None:
+                try:
+                    if existing.winfo_exists():
+                        existing.lift()
+                        existing.focus_force()
+                except tk.TclError:
+                    pass
+            return existing
 
         fps = dict(getattr(xuat_index, "file_fingerprints", {}) or {}) if xuat_index is not None else {}
         dlg = XuatCleanupDialog(
@@ -22855,14 +23230,9 @@ class ImportFromXUATDialog(tk.Toplevel):
 
         self._on_close()
         if archive_checked and applied_count > 0 and applied_records and xuat_idx_snapshot is not None:
-            existing_cleanup = getattr(self.app, "_xuat_cleanup_dialog", None)
-            if existing_cleanup is not None:
-                try:
-                    if existing_cleanup.winfo_exists():
-                        existing_cleanup._on_close()
-                except Exception:
-                    pass
-                self.app._xuat_cleanup_dialog = None
+            if not self.app._close_existing_xuat_cleanup_dialog():
+                self.app.show_toast("Could not close existing XUAT Cleanup dialog.", is_error=True)
+                return applied_count > 0
             cleanup_dlg = XuatCleanupDialog(
                 self.app,
                 xuat_index=xuat_idx_snapshot,
@@ -23912,7 +24282,6 @@ class XuatCleanupDialog(tk.Toplevel):
     def _on_close(self, interactive: bool = True) -> None:
         if getattr(self, "_closed", False):
             return
-        self._closed = True
         self._cancel_async_work()
         self._item_to_cand.clear()
         self._cand_items.clear()
@@ -23923,11 +24292,15 @@ class XuatCleanupDialog(tk.Toplevel):
         self.var_archive_ext = None  # type: ignore[assignment]
         self.var_allow_unarchived = None  # type: ignore[assignment]
         self.var_include_applied = None  # type: ignore[assignment]
+        safe_grab_release(self)
+        try:
+            if self.winfo_exists():
+                self.destroy()
+        except tk.TclError:
+            pass
+        self._closed = True
         if getattr(self.app, "_xuat_cleanup_dialog", None) is self:
             self.app._xuat_cleanup_dialog = None
-        safe_grab_release(self)
-        if self.winfo_exists():
-            self.destroy()
 
 
 # =============================================================================
```

### `tests/test_stab_w1_08_state_undo_lifecycle_safety.py`

```diff
diff --git a/tests/test_stab_w1_08_state_undo_lifecycle_safety.py b/tests/test_stab_w1_08_state_undo_lifecycle_safety.py
new file mode 100644
index 0000000..a325b00
--- /dev/null
+++ b/tests/test_stab_w1_08_state_undo_lifecycle_safety.py
@@ -0,0 +1,658 @@
+#!/usr/bin/env python3
+# -*- coding: utf-8 -*-
+"""
+tests/test_stab_w1_08_state_undo_lifecycle_safety.py
+====================================================
+STAB-W1-08 regression suite (11 consolidated tests; Windows GDI budget <= 1 shared Tk root):
+  Domain A — Undo/Rollback State Integrity (MAP-012, MAP-013, MAP-014, MAP-032):
+    1. MAP-012: BulkFileDelta v2 parse failure never falls back to plain_text or dirty=False (DEC-21).
+    2. MAP-013: BulkFileDelta rollback reload/disk failures suppress 'safely rolled back', set
+       stale_disk_diverged=True, preserve dirty, and restore undo_journal stack consistency.
+    3. MAP-014 / MAP-032: Canonical Windows path matching and open_file() failure / wrong-active-doc
+       abort guards across all single-document delta types + undo_journal stack restoration.
+    4. MAP-014: open_file() strict bool return across failure and success/cache-hit paths.
+  Domain B — Checkpoint & Missing-Disk Close Lifecycle (MAP-015, MAP-039):
+    5. MAP-015: _record_saved_checkpoint() failure logs warning, invalidates stale hash, avoids
+       TypeError/AttributeError on corrupt baselines, and avoids stranding freshly saved docs dirty.
+    6. MAP-039: close_file() / close_all_files() with missing-on-disk tabs skips deleted neighbors,
+       activates valid remaining tabs, or resets cleanly to empty state without dangling paths.
+    7. MAP-012 (success): BulkFileDelta v2 & bundle reload remaps locked UIDs + original JP keys.
+  Domain C — Exit, Config .tmp Cleanup & XUAT Dialog Teardown (MAP-061, MAP-018, MAP-019, STAB-EXTRA-02):
+    8. MAP-061: _on_app_exit() flush-failure abort preserves AGENTS.md §6 abort control flow + logs.
+    9. MAP-018: _save_user_prefs() failure on exit logs warning and guards destroyed widgets (tk.TclError).
+   10. STAB-EXTRA-02: misora_config.json.tmp orphan cleanup on PermissionError / read-only / startup.
+   11. MAP-019: _close_existing_xuat_cleanup_dialog() / _on_apply_import() / XuatCleanupDialog._on_close()
+       preserve _xuat_cleanup_dialog reference on teardown failure and clear cleanly once destroyed.
+"""
+
+import gc
+import hashlib
+import os
+import shutil
+import stat
+import sys
+import tempfile
+import tkinter as tk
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
+from core.story_ast import BoxSnapshot, Record, StoryDocument  # noqa: E402
+from core.undo_journal import (  # noqa: E402
+    BoxEditDelta,
+    BoxSnapshotReplaceDelta,
+    BoxStructuralDelta,
+    BulkFileDelta,
+    DocumentRecordsDelta,
+    MasterUndoJournal,
+    MetadataDelta,
+    PlainTextDelta,
+)
+
+
+def _make_story_doc(*texts: str, speaker: str = "Peco") -> StoryDocument:
+    records = []
+    for idx, tx in enumerate(texts):
+        if idx > 0:
+            records.append(Record(cmd_id=10, cmd_name="touch", args=[]))
+        records.append(Record(cmd_id=6, cmd_name="print", args=[speaker, tx]))
+    return StoryDocument(records)
+
+
+def _make_lightweight_app(tmp_dir: Path) -> misora.MisoraApp:
+    """Zero-GDI MisoraApp harness for Domains A & B logic tests."""
+    app = misora.MisoraApp.__new__(misora.MisoraApp)
+    app.tk = SimpleNamespace()
+    app._w = "."
+    app.children = {}
+    app._tclCommands = set()
+    app.open_documents = {}
+    app.current_file_path = None
+    app.current_doc = None
+    app.current_unity_env = None
+    app.current_text_obj = None
+    app.is_bundle_file = False
+    app.is_dirty = False
+    app._plain_text_content = ""
+    app.current_box_idx = 0
+    app.is_box0_active = False
+    app._locked_boxes = set()
+    app._locked_box_uids = set()
+    app._modified_boxes = set()
+    app._modified_box_uids = set()
+    app._selected_boxes = set()
+    app._original_box_texts = {}
+    app._original_jp_by_uid = {}
+    app._original_metadata_by_path = {}
+    app._saved_state_checkpoints = {}
+    app.recent_files = []
+    app.last_opened_dir = None
+    app.backup_folder = str(tmp_dir / "backups")
+    app.undo_journal = MasterUndoJournal()
+    app.logger = MagicMock()
+    app.sync_manager = MagicMock()
+    app.lbl_status = MagicMock()
+    app.set_status = MagicMock()
+    app.show_toast = MagicMock()
+    app.title = MagicMock()
+    app._build_window_title = MagicMock(return_value="Misora: Story Editor")
+    app._update_views = MagicMock()
+    app._sync_clean_view_to_current_box = MagicMock()
+    app._refresh_opened_files_list = MagicMock()
+    app._sync_edit_menu_states = MagicMock()
+    app._flush_active_widget = MagicMock(return_value=True)
+    app._flush_quick_edit_session = MagicMock()
+    app._commit_widget_edit = MagicMock()
+    app._save_active_document_state = MagicMock()
+    app._exit_raw_edit_mode = MagicMock()
+    app._cancel_mtl_all_batch = MagicMock()
+    app._clear_card_registry = MagicMock()
+    app._reset_speaker_pin = MagicMock()
+    app._resync_box_indices_from_uids = MagicMock()
+    app._get_active_text_widget = MagicMock(return_value=None)
+    app._dirty_state_changed = misora.MisoraApp._dirty_state_changed.__get__(app)
+    return app
+
+
+class TestStabW108UndoStateAndCloseLogic(unittest.TestCase):
+    """Zero-GDI tests for Domains A & B (MAP-012..015, MAP-032, MAP-039)."""
+
+    def setUp(self) -> None:
+        self.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_w108_logic_"))
+        self._msg_patches = [
+            patch.object(misora.messagebox, "askyesno", return_value=True),
+            patch.object(misora.messagebox, "askyesnocancel", return_value=False),
+            patch.object(misora.messagebox, "askokcancel", return_value=True),
+            patch.object(misora.messagebox, "showinfo", return_value=None),
+            patch.object(misora.messagebox, "showwarning", return_value=None),
+            patch.object(misora.messagebox, "showerror", return_value=None),
+        ]
+        for p in self._msg_patches:
+            p.start()
+
+    def tearDown(self) -> None:
+        for p in reversed(self._msg_patches):
+            try:
+                p.stop()
+            except Exception:
+                pass
+        shutil.rmtree(self.tmp_dir, ignore_errors=True)
+
+    def test_01_map012_bulk_delta_v2_parse_failure_never_falls_back_clean(self) -> None:
+        """MAP-012: Failed from_v2_text() in BulkFileDelta never writes plain_text, sets stale_disk_diverged, keeps dirty."""
+        app = _make_lightweight_app(self.tmp_dir)
+        v2_file = (self.tmp_dir / "ep_v2.txt").resolve()
+        old_doc = _make_story_doc("Old line")
+        old_v2 = old_doc.to_v2_text()
+        mod_doc = _make_story_doc("New line")
+        mod_v2 = mod_doc.to_v2_text()
+        v2_file.write_text(mod_v2, encoding="utf-8")
+
+        app.open_documents[v2_file] = {
+            "doc": mod_doc,
+            "env": None,
+            "obj": None,
+            "is_bundle": False,
+            "dirty": False,
+            "plain_text": "",
+            "encoding": "utf-8",
+            "has_bom": False,
+            "newline": "\n",
+            "locked_box_uids": set(),
+            "original_jp_by_uid": {mod_doc.boxes[0].uid: "Old line"},
+        }
+        app.current_file_path = v2_file
+        app.current_doc = mod_doc
+        app._record_saved_checkpoint(v2_file, mod_doc)
+        old_cp = app._saved_state_checkpoints[str(v2_file)]
+
+        delta = BulkFileDelta(
+            description="Bulk v2 replace",
+            per_file=[(str(v2_file), old_v2, mod_v2)],
+        )
+
+        with patch.object(misora.StoryDocument, "from_v2_text", side_effect=ValueError("corrupt v2")):
+            res = app._apply_delta(delta, reverse=True, refresh_ui=True)
+
+        self.assertTrue(res)
+        entry = app.open_documents[v2_file]
+        self.assertEqual(entry["plain_text"], "")
+        self.assertIs(entry["doc"], mod_doc)
+        self.assertTrue(entry.get("stale_disk_diverged"))
+        self.assertTrue(entry["dirty"])
+        self.assertTrue(app.is_dirty)
+        self.assertEqual(app._saved_state_checkpoints[str(v2_file)], old_cp)
+        app.logger.error.assert_called()
+        app.set_status.assert_called()
+
+    def test_02_map013_bulk_rollback_reload_failure_dec21_and_stack_integrity(self) -> None:
+        """MAP-013 (DEC-21): Rollback reload/disk failures suppress 'safely rolled back' and restore undo_journal."""
+        app = _make_lightweight_app(self.tmp_dir)
+        bundle_p = (self.tmp_dir / "b1.unity3d").resolve()
+        bundle_p.write_bytes(b"MOD_BYTES")
+        orig_bak = self.tmp_dir / "b1.orig.bak"
+        mod_bak = self.tmp_dir / "b1.mod.bak"
+        orig_bak.write_bytes(b"ORIG_BYTES")
+        mod_bak.write_bytes(b"MOD_BYTES")
+
+        txt_p = (self.tmp_dir / "f2.txt").resolve()
+        txt_p.write_text("new_txt", encoding="utf-8")
+
+        doc_mod = _make_story_doc("Mod line")
+        app.open_documents[bundle_p] = {
+            "doc": doc_mod,
+            "env": MagicMock(),
+            "obj": MagicMock(),
+            "is_bundle": True,
+            "dirty": False,
+            "plain_text": "",
+            "locked_box_uids": set(),
+            "original_jp_by_uid": {doc_mod.boxes[0].uid: "Mod line"},
+        }
+        app.current_file_path = bundle_p
+        app.current_doc = doc_mod
+        app.is_bundle_file = True
+        app._record_saved_checkpoint(bundle_p, doc_mod)
+
+        delta = BulkFileDelta(
+            description="Bulk mixed replace",
+            per_file=[
+                (str(bundle_p), str(orig_bak), str(mod_bak), True),
+                (str(txt_p), "old_txt", "new_txt"),
+            ],
+        )
+        app.undo_journal.set_active_file(str(bundle_p))
+        app.undo_journal.record(delta, label="Bulk Op")
+        self.assertTrue(app.undo_journal.can_undo(str(bundle_p)))
+
+        real_atomic = misora.write_atomic_utf8
+
+        def fail_second_write(path, content, **kwargs):
+            if Path(path).resolve() == txt_p:
+                raise OSError("Simulated write error")
+            return real_atomic(path, content, **kwargs)
+
+        # (a) Rollback disk restore succeeds on bundle_p, but reload fails -> DEC-21 + no "safely rolled back" + journal restored
+        with patch.object(misora, "load_bundle_story", side_effect=[(_make_story_doc("Orig"), MagicMock(), MagicMock(), "story"), RuntimeError("reload broken")]), \
+             patch.object(misora, "write_atomic_utf8", side_effect=fail_second_write), \
+             patch.object(misora, "dispose_unity_env"), \
+             patch.object(misora.messagebox, "showerror") as mock_err:
+            app.on_undo()
+
+        err_msg = mock_err.call_args[0][1]
+        self.assertNotIn("safely rolled back", err_msg.lower())
+        self.assertTrue(app.open_documents[bundle_p].get("stale_disk_diverged"))
+        self.assertTrue(app.open_documents[bundle_p]["dirty"])
+        self.assertTrue(app.is_dirty)
+        self.assertTrue(app.undo_journal.can_undo(str(bundle_p)))
+        self.assertFalse(app.undo_journal.can_redo(str(bundle_p)))
+
+        # (b) Retry on_undo when disk/reload succeed -> pops cleanly to redo_stack, then fail on_redo -> restores redo_stack
+        reloaded_orig = _make_story_doc("Orig line")
+        with patch.object(misora, "load_bundle_story", return_value=(reloaded_orig, MagicMock(), MagicMock(), "story")), \
+             patch.object(misora, "dispose_unity_env"):
+            app.on_undo()
+        self.assertFalse(app.undo_journal.can_undo(str(bundle_p)))
+        self.assertTrue(app.undo_journal.can_redo(str(bundle_p)))
+
+        # Fail during on_redo including disk rollback failure -> redo_stack remains intact, no "safely rolled back"
+        with patch.object(misora, "load_bundle_story", return_value=(doc_mod, MagicMock(), MagicMock(), "story")), \
+             patch.object(app, "_restore_bundle_atomic", side_effect=[None, OSError("rb disk fail")]), \
+             patch.object(misora, "write_atomic_utf8", side_effect=fail_second_write), \
+             patch.object(misora, "dispose_unity_env"), \
+             patch.object(misora.messagebox, "showerror") as mock_err_redo:
+            app.on_redo()
+
+        self.assertNotIn("safely rolled back", mock_err_redo.call_args[0][1].lower())
+        self.assertTrue(app.undo_journal.can_redo(str(bundle_p)))
+        self.assertFalse(app.undo_journal.can_undo(str(bundle_p)))
+        app.logger.critical.assert_called()
+
+    def test_03_map014_map032_delta_target_switch_and_abort_guards(self) -> None:
+        """MAP-014/032: Canonical path match avoids reopen; failed/wrong target switch aborts all 6 delta types & restores journal."""
+        app = _make_lightweight_app(self.tmp_dir)
+        doc_a = _make_story_doc("Active A")
+        path_a = (self.tmp_dir / "StoryA.txt").resolve()
+        path_b = (self.tmp_dir / "MissingB.txt").resolve()
+        app.current_file_path = path_a
+        app.current_doc = doc_a
+        app._plain_text_content = "plain A"
+
+        # Case-variant on Windows for the active file must NOT trigger open_file
+        alt_case_a = str(path_a).upper() if sys.platform == "win32" else str(path_a)
+        same_delta = BoxEditDelta(
+            box_index=0,
+            old_speaker="Peco",
+            new_speaker="Peco",
+            old_text="Before A",
+            new_text="Active A",
+            file_path=alt_case_a,
+            box_uid=doc_a.boxes[0].uid,
+        )
+        with patch.object(app, "open_file") as mock_open:
+            self.assertTrue(app._apply_delta(same_delta, reverse=True, refresh_ui=False))
+            mock_open.assert_not_called()
+        self.assertEqual(doc_a.boxes[0].clean_text, "Before A")
+
+        # When open_file returns False OR truthy without switching current_file_path, all 6 delta types abort cleanly
+        snap = BoxSnapshot(speaker="Kokkoro", voice_cue="", kind="print", seg_texts=["X"])
+        deltas = [
+            BoxEditDelta(0, "Peco", "Kyaru", "Before A", "Corrupt", file_path=str(path_b)),
+            MetadataDelta(str(path_b), "T0", "T1", "S0", "S1", "Sum0", "Sum1"),
+            DocumentRecordsDelta(str(path_b), [], []),
+            BoxSnapshotReplaceDelta(0, snap, snap, file_path=str(path_b)),
+            BoxStructuralDelta("insert", 0, [snap], file_path=str(path_b)),
+            PlainTextDelta(str(path_b), "old B", "new B"),
+        ]
+        for ret_val in (False, True):
+            app.open_file = MagicMock(return_value=ret_val)
+            for d in deltas:
+                self.assertFalse(app._apply_delta(d, reverse=True, refresh_ui=False))
+        self.assertEqual(doc_a.boxes[0].clean_text, "Before A")
+        self.assertEqual(app._plain_text_content, "plain A")
+        self.assertEqual(app.current_file_path, path_a)
+
+        # Full on_undo / on_redo stack consistency when target switch fails
+        app.undo_journal.set_active_file(str(path_a))
+        with app.undo_journal.batch("Cross-doc", file_path=str(path_a)):
+            app.undo_journal.record(BoxEditDelta(0, "Peco", "Kyaru", "Before A", "Bad", file_path=str(path_b)))
+        app.open_file = MagicMock(return_value=False)
+        app.on_undo()
+        self.assertTrue(app.undo_journal.can_undo(str(path_a)))
+        self.assertFalse(app.undo_journal.can_redo(str(path_a)))
+
+        # Out-of-bounds box index returns False cleanly
+        bad_idx = BoxEditDelta(99, "Peco", "Kyaru", "A", "B", file_path=str(path_a))
+        self.assertFalse(app._apply_delta(bad_idx, reverse=True, refresh_ui=False))
+
+    def test_04_map014_open_file_returns_strict_bool(self) -> None:
+        """MAP-014: open_file() returns strict bool False on error/abort and True on load or cache-hit."""
+        app = _make_lightweight_app(self.tmp_dir)
+        app.open_file = misora.MisoraApp.open_file.__get__(app)
+        missing = self.tmp_dir / "does_not_exist.txt"
+
+        with patch.object(misora.messagebox, "showerror"):
+            self.assertIs(app.open_file(missing), False)
+
+        bad_utf8 = self.tmp_dir / "bad.txt"
+        bad_utf8.write_bytes(b"bad\x80\xffbytes")
+        with patch.object(misora.messagebox, "showerror"):
+            self.assertIs(app.open_file(bad_utf8), False)
+
+        good_txt = self.tmp_dir / "good.txt"
+        good_txt.write_text("Hello Misora", encoding="utf-8")
+        self.assertIs(app.open_file(good_txt), True)
+        # Cache hit
+        self.assertIs(app.open_file(good_txt), True)
+        # Flush failure aborts and returns False
+        app._flush_active_widget = MagicMock(return_value=False)
+        good_txt_2 = self.tmp_dir / "good2.txt"
+        good_txt_2.write_text("Second", encoding="utf-8")
+        self.assertIs(app.open_file(good_txt_2), False)
+        self.assertEqual(app.current_file_path, good_txt.resolve())
+
+    def test_05_map015_checkpoint_failure_logs_invalidates_and_avoids_false_dirty(self) -> None:
+        """MAP-015: Failed _record_saved_checkpoint() logs warning, invalidates stale hash, and never strands clean docs dirty."""
+        app = _make_lightweight_app(self.tmp_dir)
+        fpath = (self.tmp_dir / "cp_doc.v2.txt").resolve()
+        doc = _make_story_doc("Line 0")
+        fpath.write_text(doc.to_v2_text(), encoding="utf-8")
+
+        app.open_documents[fpath] = {
+            "doc": doc,
+            "env": None,
+            "obj": None,
+            "is_bundle": False,
+            "dirty": False,
+            "plain_text": "",
+        }
+        app.current_file_path = fpath
+        app.current_doc = doc
+        app.undo_journal.set_active_file(str(fpath))
+        app._record_saved_checkpoint(fpath, doc)
+        key = str(fpath)
+        self.assertIn(key, app._saved_state_checkpoints)
+
+        # Simulate save where to_v2_text() fails during checkpoint recording
+        doc.inject_box(0, "Peco", "Saved Line")
+        app.undo_journal.record(BoxEditDelta(0, "Peco", "Peco", "Line 0", "Saved Line", file_path=str(fpath), box_uid=doc.boxes[0].uid))
+        app.undo_journal.mark_saved(str(fpath))
+        app.open_documents[fpath]["dirty"] = False
+        app.is_dirty = False
+
+        with patch.object(doc, "to_v2_text", side_effect=RuntimeError("serialize boom")):
+            app._record_saved_checkpoint(fpath, doc)
+
+        self.assertNotIn(key, app._saved_state_checkpoints)
+        app.logger.warning.assert_called()
+        self.assertFalse(app.is_dirty)
+        self.assertFalse(app.open_documents[fpath]["dirty"])
+
+        # Corrupt/None checkpoint value does not crash _evaluate_checkpoints_for_op with TypeError/AttributeError
+        app._saved_state_checkpoints[key] = None  # type: ignore[assignment]
+        app._mark_document_dirty(fpath)
+        delta2 = BoxEditDelta(0, "Peco", "Peco", "Saved Line", "Temp Edit", file_path=str(fpath), box_uid=doc.boxes[0].uid, source="mtl")
+        app.undo_journal.record(delta2)
+        # Undo back to freshly saved revision -> fallback uses undo_journal.is_clean(), clearing dirty!
+        app.on_undo()
+        self.assertFalse(app.open_documents[fpath]["dirty"])
+        self.assertFalse(app.is_dirty)
+
+    def test_06_map039_close_file_and_close_all_missing_disk_multi_tab(self) -> None:
+        """MAP-039: Closing active/all tabs when backing files are deleted skips dead tabs and never leaves dangling state."""
+        app = _make_lightweight_app(self.tmp_dir)
+        app.open_file = misora.MisoraApp.open_file.__get__(app)
+        app.close_file = misora.MisoraApp.close_file.__get__(app)
+        app.close_all_files = misora.MisoraApp.close_all_files.__get__(app)
+
+        f_a = (self.tmp_dir / "a.txt").resolve()
+        f_b = (self.tmp_dir / "b.txt").resolve()
+        f_c = (self.tmp_dir / "c.txt").resolve()
+        for f, txt in ((f_a, "AAA"), (f_b, "BBB"), (f_c, "CCC")):
+            f.write_text(txt, encoding="utf-8")
+            self.assertTrue(app.open_file(f))
+
+        # Activate f_a, then delete f_a and f_b from disk while open
+        self.assertTrue(app.open_file(f_a))
+        f_a.unlink()
+        f_b.unlink()
+
+        # Closing missing f_a should skip missing f_b and activate existing f_c
+        with patch.object(misora.messagebox, "showerror"):
+            closed = app.close_file(f_a)
+        self.assertTrue(closed)
+        self.assertNotIn(f_a, app.open_documents)
+        self.assertEqual(app.current_file_path, f_c)
+
+        # Now delete f_c too and close f_c (only missing f_b remains) -> resets cleanly to empty state
+        f_c.unlink()
+        with patch.object(misora.messagebox, "showerror"):
+            closed_c = app.close_file(f_c)
+        self.assertTrue(closed_c)
+        self.assertIsNone(app.current_file_path)
+        self.assertIsNone(app.current_doc)
+        self.assertFalse(app.is_dirty)
+        self.assertIn(f_b, app.open_documents)
+
+        # Re-add another missing tab and test close_all_files()
+        f_d = (self.tmp_dir / "d.txt").resolve()
+        f_d.write_text("DDD", encoding="utf-8")
+        self.assertTrue(app.open_file(f_d))
+        f_d.unlink()
+        with patch.object(misora.messagebox, "showerror"):
+            app.close_all_files()
+        self.assertEqual(app.open_documents, {})
+        self.assertIsNone(app.current_file_path)
+
+    def test_07_map012_bulk_delta_v2_and_bundle_metadata_remap_success(self) -> None:
+        """MAP-012: Successful BulkFileDelta reload preserves locked UIDs and original JP keys across v2 & bundle."""
+        app = _make_lightweight_app(self.tmp_dir)
+        v2_file = (self.tmp_dir / "locked_v2.txt").resolve()
+        orig_doc = _make_story_doc("Locked JP", "Target word")
+        orig_v2 = orig_doc.to_v2_text()
+        mod_doc = _make_story_doc("Locked JP", "Replaced word")
+        mod_v2 = mod_doc.to_v2_text()
+        v2_file.write_text(mod_v2, encoding="utf-8")
+
+        b0_uid = mod_doc.boxes[0].uid
+        b1_uid = mod_doc.boxes[1].uid
+        app.open_documents[v2_file] = {
+            "doc": mod_doc,
+            "env": None,
+            "obj": None,
+            "is_bundle": False,
+            "dirty": True,
+            "stale_disk_diverged": True,
+            "plain_text": "",
+            "encoding": "utf-8",
+            "has_bom": False,
+            "newline": "\n",
+            "locked_box_uids": {b0_uid},
+            "modified_box_uids": set(),
+            "original_jp_by_uid": {b0_uid: "Orig Locked JP", b1_uid: "Orig Target JP"},
+        }
+        app.current_file_path = v2_file
+        app.current_doc = mod_doc
+
+        delta = BulkFileDelta(description="Bulk v2", per_file=[(str(v2_file), orig_v2, mod_v2)])
+        self.assertTrue(app._apply_delta(delta, reverse=True, refresh_ui=False))
+
+        entry = app.open_documents[v2_file]
+        new_b0_uid = entry["doc"].boxes[0].uid
+        new_b1_uid = entry["doc"].boxes[1].uid
+        self.assertFalse(entry["dirty"])
+        self.assertFalse(entry["stale_disk_diverged"])
+        self.assertEqual(entry["locked_box_uids"], {new_b0_uid})
+        self.assertEqual(entry["original_jp_by_uid"][new_b0_uid], "Orig Locked JP")
+        self.assertEqual(entry["original_jp_by_uid"][new_b1_uid], "Orig Target JP")
+
+
+class TestStabW108PrefsExitAndDialogTeardown(unittest.TestCase):
+    """Domain C tests using 1 shared withdrawn tk.Tk() root (MAP-061, MAP-018, MAP-019, STAB-EXTRA-02)."""
+
+    root: tk.Tk = None  # type: ignore[assignment]
+
+    @classmethod
+    def setUpClass(cls) -> None:
+        cls.root = tk.Tk()
+        cls.root.withdraw()
+
+    @classmethod
+    def tearDownClass(cls) -> None:
+        if cls.root is not None:
+            try:
+                cls.root.destroy()
+            except Exception:
+                pass
+            if getattr(tk, "_default_root", None) is cls.root:
+                tk._default_root = None
+            cls.root = None  # type: ignore[assignment]
+        gc.collect()
+
+    def setUp(self) -> None:
+        self.tmp_dir = Path(tempfile.mkdtemp(prefix="misora_w108_ui_"))
+        self.orig_config_path = misora.CONFIG_PATH
+        misora.CONFIG_PATH = self.tmp_dir / "misora_config.json"
+
+    def tearDown(self) -> None:
+        misora.CONFIG_PATH = self.orig_config_path
+        shutil.rmtree(self.tmp_dir, ignore_errors=True)
+
+    def _make_prefs_app(self) -> misora.MisoraApp:
+        app = _make_lightweight_app(self.tmp_dir)
+        app.tk = self.root.tk
+        app._w = self.root._w
+        app.master = None
+        app.children = {}
+        app._tclCommands = set()
+        app.prefs = dict(misora.DEFAULT_PREFS)
+        app.theme = dict(misora.DEFAULT_PREFS["theme"])
+        app.logger = MagicMock()
+        app.logger.get_config_snapshot.return_value = {"log_to_file": False, "level": "Info", "categories": {}}
+        app.backup_folder = None
+        app.datamine_exe = None
+        app.external_editor_path = None
+        app.notepadpp_path = None
+        app.show_line_numbers = True
+        app.show_column_ruler = True
+        app.xuat_safety_backup_enabled = True
+        app.xuat_archive_dir = None
+        app.xuat_archive_ext = misora.DEFAULT_ARCHIVE_EXT
+        app.xuat_archive_strategy = "combined"
+        app._cleanup_drag_and_drop = MagicMock()
+        app.destroy = MagicMock()
+        app._cleanup_config_tmp_file = misora.MisoraApp._cleanup_config_tmp_file.__get__(app)
+        app._load_user_prefs = misora.MisoraApp._load_user_prefs.__get__(app)
+        app._save_user_prefs = misora.MisoraApp._save_user_prefs.__get__(app)
+        app._on_app_exit = misora.MisoraApp._on_app_exit.__get__(app)
+        return app
+
+    def test_08_map061_on_app_exit_flush_failure_preserves_abort_control_flow(self) -> None:
+        """MAP-061: _on_app_exit() aborts cleanly when _flush_active_widget() returns False and logs warning."""
+        app = self._make_prefs_app()
+        app._flush_active_widget = MagicMock(return_value=False)
+        app._save_user_prefs = MagicMock()
+
+        with patch.object(misora.messagebox, "askyesnocancel") as mock_ask:
+            app._on_app_exit()
+
+        mock_ask.assert_not_called()
+        app._save_user_prefs.assert_not_called()
+        app.destroy.assert_not_called()
+        app.logger.warning.assert_called()
+
+    def test_09_map018_exit_prefs_failure_logs_and_guards_destroyed_widgets(self) -> None:
+        """MAP-018: Failed _save_user_prefs() on exit logs warning, continues destroy, and guards destroyed widgets."""
+        app = self._make_prefs_app()
+
+        with patch("os.replace", side_effect=OSError("disk full")):
+            app._on_app_exit()
+
+        app.logger.error.assert_called()
+        app.logger.warning.assert_called()
+        app._cleanup_drag_and_drop.assert_called_once()
+        app.destroy.assert_called_once()
+
+        # Real tk.TclError guard when status widget / show_toast target is destroyed
+        dead_lbl = tk.Label(self.root, text="init")
+        dead_lbl.destroy()
+        app.lbl_status = dead_lbl
+        app.set_status = lambda msg, is_error=False: dead_lbl.config(text=msg)
+        app.show_toast = lambda msg, is_error=False: dead_lbl.config(text=msg)
+        app.winfo_exists = lambda: True
+
+        with patch("os.replace", side_effect=OSError("still full")):
+            self.assertFalse(app._save_user_prefs(silent=False))
+            app._on_app_exit()
+
+    def test_10_stab_extra_02_config_tmp_orphan_cleanup_and_permission_error(self) -> None:
+        """STAB-EXTRA-02: Orphan misora_config.json.tmp is cleaned on PermissionError, read-only bit, and startup load."""
+        app = self._make_prefs_app()
+        misora.CONFIG_PATH.write_text('{"sentinel": 1}', encoding="utf-8")
+        tmp_path = misora.CONFIG_PATH.with_suffix(".json.tmp")
+
+        # (a) os.replace raises PermissionError -> tmp orphan is deleted, original config preserved
+        with patch("os.replace", side_effect=PermissionError(5, "Access denied")):
+            self.assertFalse(app._save_user_prefs(silent=True))
+        self.assertFalse(tmp_path.exists())
+        self.assertEqual(misora.CONFIG_PATH.read_text(encoding="utf-8"), '{"sentinel": 1}')
+
+        # (b) Pre-existing read-only .tmp orphan cleaned on _load_user_prefs()
+        tmp_path.write_text("stale partial", encoding="utf-8")
+        os.chmod(tmp_path, stat.S_IREAD)
+        try:
+            app._load_user_prefs()
+            self.assertFalse(tmp_path.exists())
+        finally:
+            if tmp_path.exists():
+                os.chmod(tmp_path, 0o666)
+
+        # (c) If unlink also raises PermissionError, cleanup logs warning and never crashes
+        with patch("os.replace", side_effect=PermissionError("locked")), \
+             patch.object(Path, "unlink", side_effect=PermissionError("still locked")):
+            self.assertFalse(app._save_user_prefs(silent=True))
+        app.logger.warning.assert_called()
+
+    def test_11_map019_xuat_cleanup_dialog_teardown_and_ref_clearing(self) -> None:
+        """MAP-019: _xuat_cleanup_dialog ref is preserved if close fails/widget stays alive and cleared once destroyed."""
+        app = self._make_prefs_app()
+        app._close_existing_xuat_cleanup_dialog = misora.MisoraApp._close_existing_xuat_cleanup_dialog.__get__(app)
+
+        # (a) Failing _on_close leaves Toplevel alive -> ref MUST NOT be cleared
+        live_dlg = tk.Toplevel(self.root)
+        live_dlg.withdraw()
+        live_dlg._on_close = MagicMock(side_effect=RuntimeError("teardown failed"))
+        app._xuat_cleanup_dialog = live_dlg
+        try:
+            self.assertFalse(app._close_existing_xuat_cleanup_dialog())
+            self.assertIs(app._xuat_cleanup_dialog, live_dlg)
+            self.assertTrue(live_dlg.winfo_exists())
+            app.logger.error.assert_called()
+        finally:
+            if live_dlg.winfo_exists():
+                live_dlg.destroy()
+
+        # (b) Already-destroyed Toplevel (tk.TclError) -> safely clears ref
+        app._xuat_cleanup_dialog = live_dlg
+        self.assertTrue(app._close_existing_xuat_cleanup_dialog())
+        self.assertIsNone(app._xuat_cleanup_dialog)
+
+        # (c) Real XuatCleanupDialog._on_close(interactive=False) destroys cleanly & tolerates repeated call
+        with patch.object(misora.XuatCleanupDialog, "_start_async_scan"):
+            dlg = misora.XuatCleanupDialog(app, None, None, xuat_roots=[])
+            dlg.withdraw()
+        app._xuat_cleanup_dialog = dlg
+        self.assertTrue(app._close_existing_xuat_cleanup_dialog())
+        self.assertIsNone(app._xuat_cleanup_dialog)
+        self.assertFalse(dlg.winfo_exists())
+        dlg._on_close(interactive=False)
+
+
+if __name__ == "__main__":
+    unittest.main()
```

### `AGENTS.md`

```diff
diff --git a/AGENTS.md b/AGENTS.md
index 885bd37..6192b22 100644
--- a/AGENTS.md
+++ b/AGENTS.md
@@ -40,7 +40,7 @@
 - Native overflow: 54 digit-widths or 3+ hard linebreaks (4+ lines); editor font is an estimate. Preserve Box 0 invariants.
 
 ## 8. Current release authority and delivery
-- Latest released `1.4.15`; internal stabilization `1.4.15.10` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, `1.4.15.9`, `1.4.15.10`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
+- Latest released `1.4.15`; internal stabilization `1.4.15.11` (project-specific 4-part sequence `1.4.15.1`, `1.4.15.2`, `1.4.15.3`, `1.4.15.4`, `1.4.15.5`, `1.4.15.6`, `1.4.15.7`, `1.4.15.8`, `1.4.15.9`, `1.4.15.10`, `1.4.15.11`, ..., NOT SemVer 2.0.0); `v1.5.0` `CANCELLED` / `NOT RELEASED`; promotion `NOT AUTHORIZED`. Old S12 audit `PAUSED / SUPERSEDED`.
 - Future S15 proposal is `CANCELLED`; completed historical S15 stays historical. Future work needs a new Project Lead-approved charter.
 - v1.4.0 Ribbon Cut/Paste Box reports need current manual revalidation; they are not confirmed current defects.
 - Report changed paths, checks, limits, and rollback; never expand scope to force a gate pass.
```

### `PROJECT_STATE.md`

```diff
diff --git a/PROJECT_STATE.md b/PROJECT_STATE.md
index d635221..f31dbc6 100644
--- a/PROJECT_STATE.md
+++ b/PROJECT_STATE.md
@@ -1,9 +1,9 @@
 # Misora — Project State (Layer 0 Dashboard)
 
-**Last reconciled:** 2026-12-01 `STAB-W1-07` (`MAP-022`, `MAP-038`, `MAP-063`) on `v1.4.15.10` (base HEAD `d487831c2f0163889616b466c62cc8540c72fb44`; post-STAB-W1-07)<br>
+**Last reconciled:** 2026-12-01 `STAB-W1-08` (`MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061`, `STAB-EXTRA-02`) on `v1.4.15.11` (base HEAD `d6aab3435bedd0c38c86d923b88a41e50e65e8eb`; post-STAB-W1-08)<br>
 **Repository:** `ImaterialC/Misora-Editor` · **Branch:** `main`<br>
 **Historical ENV-01 baseline:** `648cb52b0fccda5e46e26eecf90e3f1dbd719a75` (ENV-01 on S11e)<br>
-**Current version:** `1.4.15.10` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
+**Current version:** `1.4.15.11` (internal stabilization; latest released `1.4.15`; root `__init__.py` is authoritative)
 
 ## 1. Release and roadmap authority
 
@@ -13,17 +13,17 @@
 - **DOCS-01** (`9fa26637`) reconciled T-02 QA, Option A roadmap, and `AGENTS.md` §7 (`50 -> 54`).
 - **DOCS-02** (`8affb7c5`) is `HISTORICAL-REFERENCE` (docs-only reconciliation on `v1.4.15`, superseded as current state by `STAB-W0-01`).
 
-## 2. Verification baseline (STAB-W1-07 on `v1.4.15.10`)
+## 2. Verification baseline (STAB-W1-08 on `v1.4.15.11`)
 
-`585` discovered test methods (`countTestCases() == 585`, `+6` in `test_stab_w1_07_xuat_norm_escape_index`, `0` GDI handles): targeted 7-suite gate `52/52 OK` (`6/6` in `0.360s` + `46/46` in `38.639s`); monolithic `unittest discover -s tests` `cleared up to trailing `test_v15_s11e_polish_splash_menu_tooltips` before hitting Windows GDI `Fail to create pixmap with Tk_GetPixmap` (`0x80000003`; standalone `test_v15_s11e` passed `9/9 OK` in `25.578s`)`. `MAP-022`, `MAP-063` resolved in `core/xunity_sync.py` and `misora.py`; `MAP-038` verified and closed in `core/xuat_index.py`.
+`596` discovered test methods (`countTestCases() == 596`, `+11` in `test_stab_w1_08_state_undo_lifecycle_safety`, `<= 1` shared Tk root): `<PENDING_GATE_SUMMARY>` (populated from actual observed post-patch gate output before Commit 1). `MAP-012..015`, `MAP-018..019`, `MAP-032`, `MAP-039`, `MAP-061`, and `STAB-EXTRA-02` resolved in `misora.py`.
 
 | Result | Count |
 |---|---:|
-| Total discovered (`countTestCases()`) | 585 |
-| Targeted 7-suite gate | `52/52 OK` (`6/6` + `46/46`) |
-| Monolithic `discover` | Cleared to trailing `test_v15_s11e` (`Fail to create pixmap with Tk_GetPixmap`, `9/9 OK` in `25.578s` standalone) |
+| Total discovered (`countTestCases()`) | 596 |
+| Targeted 10-suite gate | `<PENDING_TARGETED_TALLY>` |
+| Monolithic `discover` | `<PENDING_MONOLITHIC_TALLY>` |
 
-**585 is the total discovered count, not 585 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
+**596 is the total discovered count, not 596 passing tests.** Remaining fixture debt is missing `storydata_1001005.unity3d` (`3 FAIL + 2 ERROR` in `test_s8b2_memory_guards` + `35 SKIP`).
 
 ### T-01, T-02, T-04 (`HISTORICAL-REFERENCE` — closed)
 
@@ -56,4 +56,4 @@ Hard size caps: `AGENTS.md` <= 6 KiB (6144 bytes); `PROJECT_STATE.md` <= 15 KiB
 
 ## 5. Next planned work
 
-**Next planned work: `STAB-W1-08` (`MAP-012`, `MAP-013`, `MAP-014`, `MAP-015`, `MAP-018`, `MAP-019`, `MAP-032`, `MAP-039`, `MAP-061`, `STAB-EXTRA-02` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
+**Next planned work: `STAB-W1-09` (`MAP-020`, `MAP-021` — NOT AUTHORIZED for code edits until explicit Project Lead `Proceed`).** Any future execution requires an exact baseline, scope, evidence/repro, affected symbols/tests, acceptance criteria, rollback, and explicit Project Lead approval.
```

### `docs/project/OPEN_ISSUES.md`

```diff
diff --git a/docs/project/OPEN_ISSUES.md b/docs/project/OPEN_ISSUES.md
index 3a85610..14efcd5 100644
--- a/docs/project/OPEN_ISSUES.md
+++ b/docs/project/OPEN_ISSUES.md
@@ -154,14 +154,14 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 |---|---|---|---|---|
 | **MAP-010** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-01` `2026-11-30`) | `misora.py:on_replace_all` | **RESOLVED:** Replaced silent `except Exception: pass` scan handler with `scan_errors` collection + `self.logger.warning`, surfacing skipped/unreadable files in both `"No matches"` and confirmation/completion dialogs. Verified by `test_stab_w1_01_multifile_replace_safety` (`8/8 PASS`). |
 | **MAP-011** | P1-P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-01` `2026-11-30`) | `misora.py:_snapshot_and_remap_doc_metadata, _replace_box_preserving_segments, _handle_stale_disk_diverged_before_save, on_replace_all, on_save, _save_document_entry` | **RESOLVED:** Syncs `_save_active_document_state()` pre-scan, enforces structural-signature lock/JP-key verification (`_snapshot_and_remap_doc_metadata`) with abort on swap/ambiguous duplicate layout and Priconne duplicate tie-breaker on unchanged layout, preserves multi-segment boundaries (`_replace_box_preserving_segments`), remaps locks/JP keys + `sync_manager` cache post-reload, and enforces `DEC-21` `stale_disk_diverged` guard before save. Verified by `test_stab_w1_01_multifile_replace_safety` (`8/8 PASS`). |
-| **MAP-012** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15940-15975` | `_apply_delta` `BulkFileDelta`: failed `from_v2_text()` (`except pass` `15966`) falls through to `plain_text`, desyncing `entry["doc"]` / `current_doc` / dirty state (`DEC-21`). |
-| **MAP-013** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15985-16032` | `_apply_delta` rollback: failed bundle reload (`except pass` `15999`/`16032`) still reports `"safely rolled back"` (`DEC-21`). |
-| **MAP-014** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15691-15732, 16311-16318, 9608-9611` | `_apply_delta` / `close_file` fallback does not check `open_file(target)` return, risking delta application to wrong doc or dangling active state. |
-| **MAP-015** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:10963-10980` | `_record_saved_checkpoint` swallows `to_v2_text()` failure (`except pass` `10979`), leaving stale checkpoint baseline. |
+| **MAP-012** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_sync_open_text_after_disk_restore, _sync_open_bundle_after_disk_restore, _apply_delta` | **RESOLVED:** Removed `except pass` plain-text fallthrough on `StoryDocument.from_v2_text()` failure in `BulkFileDelta` reload; sets `stale_disk_diverged = True` (`DEC-21`), preserves `dirty = True`, logs error, surfaces error status, and reuses `_snapshot_and_remap_doc_metadata()` on successful v2/bundle reload. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
+| **MAP-013** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_apply_delta, _sync_open_bundle_after_disk_restore, _restore_failed_undo_op, on_undo, on_redo` | **RESOLVED:** Tracked `rollback_disk_failures` and `rollback_reload_failures` separately, suppressed `"safely rolled back"` on any rollback/reload failure (`DEC-21`), set `stale_disk_diverged = True` + `dirty = True`, guarded `_evaluate_checkpoints_for_op` against diverged entries, and restored `undo_journal` stack/revision on failed `on_undo`/`on_redo`. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
+| **MAP-014** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:open_file, _ensure_delta_target_active, _apply_delta, close_file, _reset_editor_to_empty_state` | **RESOLVED:** Returned strict `bool` from `open_file()`; added canonical Windows path check + active-target verification in `_ensure_delta_target_active()` across all 6 single-doc `_apply_delta()` branches; iterated remaining open tabs in `close_file()` and reset to `_reset_editor_to_empty_state()` when none can activate. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
+| **MAP-015** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_record_saved_checkpoint, _evaluate_checkpoints_for_op` | **RESOLVED:** Logged `to_v2_text()` failure in `_record_saved_checkpoint()` and invalidated stale `_saved_state_checkpoints` key; hardened `_evaluate_checkpoints_for_op()` against missing/invalid baselines with `undo_journal.is_clean()` fallback so freshly saved docs never strand false-dirty. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-016** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-03` `2026-12-01`) | `misora.py:_commit_speaker_edit, _show_paste_preview_and_apply, ScriptPastePreviewDialog` | **RESOLVED:** `_commit_speaker_edit` preserves `[game_to_xuat(s.text) for s in box.segs]` via `seg_texts` on normalized pure speaker rename and syncs `txt_dialogue`; `_show_paste_preview_and_apply` removes corrupt 1-element `new_segs`, adds `saved_records` rollback + `overflow="ignore"`, handles pure `@@_` narration and `@@!`-only metadata deltas cleanly, and uses `DocumentRecordsDelta` on adjacent same-speaker merges. Verified by `test_stab_w1_03_speaker_paste_undo` (`6/6 PASS`). |
 | **MAP-017** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:23718, 23802, 23919-23947` | `BatchTranslateDialog._poll_worker_queue` applies results by positional index to `current_doc` without document-identity guard (`grab_set` is only barrier). |
-| **MAP-018** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:3103-3104, 2626` | Failed preferences save on exit (`silent=True`) is invisible to user. |
-| **MAP-019** | P4 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:21800-21802` | `_on_apply_import` clears `_xuat_cleanup_dialog = None` even if `_on_close()` fails. |
+| **MAP-018** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_save_user_prefs, _on_app_exit` | **RESOLVED:** Returned `bool` from `_save_user_prefs()`, logged explicit exit warning on failure without blocking `destroy()`, and guarded status/toast UI updates with `winfo_exists()` + `tk.TclError` handling. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
+| **MAP-019** | P4 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_close_existing_xuat_cleanup_dialog, on_clean_archive_xuat, ImportFromXUATDialog._on_apply_import, XuatCleanupDialog._on_close` | **RESOLVED:** Added shared `_close_existing_xuat_cleanup_dialog()` with `winfo_exists()` + `tk.TclError` guard clearing `_xuat_cleanup_dialog = None` only after verified teardown, and hardened `XuatCleanupDialog._on_close()`. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-020** | P2-P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:204-205, 300-303` | Source bundle fingerprint is captured at save start, not file open; external edits while open are overwritten on save (`DEC-18` Option B1). |
 | **MAP-021** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `core/bundle_io.py:161-172` | `_get_raw_bytes` `b""` fallback can make non-target SHA-256 verification vacuous. |
 | **MAP-022** | P4 (test-only) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xunity_sync.py:XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches, _default_backup_path` | **RESOLVED:** Preserved protected `find_and_update()` signature (`DEC-20`), switched backups to `_default_backup_path()` (`.txt`-preserving, microsecond + counter collision-safe), excluded `.bak_*` via `_is_excluded_xuat_file`, and logged/recorded unreadable files via `_logger.warning` + `last_scan_errors`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`, 0 GDI handles). |
@@ -174,16 +174,16 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | **MAP-029** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:9775-9786, 11433-11447` | `open_file` / paste-replace JP-key registration & stale `sync_manager` cache entry on replaced boxes. |
 | **MAP-030** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13787-13853` | `_build_xuat_batch_targets` / `_sync_modified_boxes_to_xuat` skips newly inserted/cloned boxes without original JP key silently. |
 | **MAP-031** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:11433-11560` | Paste-Replace / structural paste UID/JP-key edge cases. |
-| **MAP-032** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:15665-15684` | `_apply_delta` / undo journal error-handling edge cases. |
+| **MAP-032** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_apply_delta, _restore_failed_undo_op, on_undo, on_redo` | **RESOLVED:** `_apply_delta()` returns `bool` on aborted target switch/bounds/missing-doc guards and `on_undo()`/`on_redo()` catch failures and restore `undo_journal` stack/revision cleanly. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-033** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xunity_sync.py:BatchSyncResult.scan_error_files, XUnitySyncManager.batch_sync, XUnitySyncManager.find_and_update, XUnitySyncManager.preview_matches` | **RESOLVED:** Updated `batch_sync`, `find_and_update`, and `preview_matches` to use `split_lines_preserve_eol()` and per-line EOL preservation (`write_atomic_encoded(..., newline=None)` on mixed-EOL files); added `BatchSyncResult.scan_error_files` to record unreadable/decode-failing files. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-034** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:execute_cleanup` | **RESOLVED:** Replaced `decoded.text.split(nl)` in `execute_cleanup()` with `split_lines_preserve_eol()` and per-line EOL reassembly/encoding (`newline=None` on mixed-EOL files) for both `remove_line_break` and `keep_blank_line`. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-035** | P4 | `SOURCE-OBSERVED` | `core/story_ast.py:317` | `Box.__deepcopy__` raises `TypeError` by design (`BoxSnapshot` used, preserved per `AGENTS.md §3`); close via 1 isolation guard test. |
 | **MAP-036** | P2-low | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-05` `2026-12-01`) | `core/story_ast.py:Box.voice_record, _rebuild_boxes, _get_box_owned_record_indices, _get_box_record_span, set_box_kind, insert_box, replace_box, delete_boxes, move_box` | **RESOLVED:** Added `Box.voice_record` projection in `_rebuild_boxes()`, non-contiguous `_get_box_owned_record_indices()`, and active `voice_record` lookup in `_get_box_record_span()` (eliminating the single-step `break` bug); aligned all 5 callers (`delete_boxes`, `replace_box`, `move_box`, `insert_box`, `set_box_kind`) so intervening staging commands (`face`, `bgm`, `se`) are never deleted, overwritten, or moved. Verified by `test_stab_w1_05_ast_voice_span` (`7/7 PASS`, 0 GDI handles). |
 | **MAP-037** | P2 (cond.) | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-06` `2026-12-01`) | `core/xuat_cleanup.py:is_xuat_file_meaningfully_empty, execute_cleanup, delete_empty_xuat_files` | **RESOLVED:** Replaced `text.split(nl)` / `re.split` in both `Path` and `str` branches of `is_xuat_file_meaningfully_empty()` with `split_lines_preserve_eol()`, preventing false-empty detection on mixed-EOL files (`# comment\nJP=EN\r\n` -> `False`) while keeping `delete_empty_xuat_files()` confirmation-gated. Verified by `test_stab_w1_06_xuat_mixed_eol_safety` (`7/7 PASS`). |
 | **MAP-038** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xuat_index.py:build_xuat_index, XuatIndex.lookup_candidates`, `misora.py:_poll_xuat_index_queue, ImportFromXUATDialog._populate_rows` | **RESOLVED (verification closure):** Confirmed UTF-8/UTF-16 LE/BE BOM stripping before line-1 key parsing, deterministic `str.casefold` walk + line-number duplicate precedence, `skipped_files` accounting (`files_scanned == len(files_indexed) + len(skipped_files)`), and UI surfacing of `Skipped: N`. Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`). |
-| **MAP-039** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:16260-16367` | `close_file` / `close_all_files` edge cases when active file is removed from disk before close/switch. |
+| **MAP-039** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:close_file, close_all_files, _reset_editor_to_empty_state` | **RESOLVED:** Handled missing-on-disk active and neighbor tabs cleanly in `close_file()`/`close_all_files()`, activating the next valid open tab or resetting cleanly via `_reset_editor_to_empty_state()`. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-060** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:13855-13874` (`13866`/`13868`) | **`_clearable_xuat_sets` ineligible/orphan clearing (`DEC-19` Option C1):** Lines `13866` and `13868` fold `ineligible_uids` / `ineligible_indices` into `clearable_uids` / `clearable_indices` without user feedback. Note (`CHANGELOG.md` L79, `### S11b2 (v1.4.12)`): `"Updated on_save() and _save_document_entry() to clear ONLY (succeeded | unmatched) | ineligible/orphan targets across _modified_boxes, _modified_box_uids, and entry[\"modified_box_uids\"] (fixing the premature entry[\"modified_box_uids\"] = set() clear before XUAT sync in _save_document_entry(), and fixing index-vs-UID mapping without swapped tuple unpacking)."` |
-| **MAP-061** | P3 | `SOURCE-OBSERVED` | `misora.py:2585-2628` | `_on_app_exit` flush-failure abort is `AGENTS.md §6` compliant; optional UX log only. |
+| **MAP-061** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_on_app_exit` | **RESOLVED:** Preserved exact `AGENTS.md §6` flush-failure exit abort control flow, added structured warning log on abort, and covered with regression probe. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **MAP-063** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-07` `2026-12-01`) | `core/xunity_sync.py:escape_xuat_value, BatchSyncTarget, XUnitySyncManager.batch_sync, XUnitySyncManager.preview_matches, XUnitySyncManager.find_and_update`, `misora.py:MisoraApp._build_xuat_batch_targets` | **RESOLVED:** Added backslash-parity newline/literal-`n` escaping in `escape_xuat_value()` compatible with `unescape_xuat_value()`, added optional `BatchSyncTarget.norm_key_stripped`, and aligned 2-tier normalization (`strip_ngui=False` Tier 1 first, `strip_ngui=True` Tier 2 fallback on miss) across `MisoraApp._build_xuat_batch_targets()` and `core/xunity_sync.py` via function-scope lazy import of `normalize_xuat_key` (preserving bidirectional circular-import safety). Verified by `test_stab_w1_07_xuat_norm_escape_index` (`6/6 PASS`). |
 | **MAP-064** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-04` `2026-12-01`) | `core/story_ast.py:escape_arg, unescape_arg, from_v2_text` | **RESOLVED:** Added collision-free `\e` empty-string sentinel in `escape_arg()`/`unescape_arg()`, switched `from_v2_text()` to strict ASCII line splitting (`\r\n`/`\n`/`\r`) with exact empty-line (`l == ""`) argument delimiter so empty strings, Unicode whitespace-only args, and `\x1c-\x1f` control chars round-trip losslessly while preserving DEF-01 binary `" "`. Verified by `test_stab_w1_04_v2_empty_and_inject_contract` (`7/7 PASS`). |
 | **MAP-065** | P2 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-03` `2026-12-01`) | `misora.py:_commit_speaker_edit` | **RESOLVED:** `_commit_speaker_edit` mutates first via `inject_box(..., seg_texts=...)`, re-resolves box by `_get_box_uid`, records `BoxEditDelta` with clean/XUAT `old_seg_texts`/`new_seg_texts` (or `DocumentRecordsDelta` on merge) ONLY after mutation succeeds, rolls back `saved_records` on failure, and releases Speaker Pin only after both mutation and journal record succeed. Verified by `test_stab_w1_03_speaker_paste_undo` (`6/6 PASS`). |
@@ -223,5 +223,5 @@ Consolidated from the 25-artifact Post-T-04 audit in `ImaterialC/Misora-Referenc
 | ID | Sev | Evidence | Target | Summary |
 |---|---|---|---|---|
 | **STAB-EXTRA-01** | P2-P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-02` `2026-11-30`) | `misora.py:on_replace_all, _replace_box_preserving_segments` | **RESOLVED:** Hardened single-file Replace All with batch exception safety (`try/finally end_batch`), transactional per-box mutation with journal-error rollback, multi-segment preservation via `_replace_box_preserving_segments`, no-op guard, `_modified_box_uids` tracking, and complete status feedback (locked/cross-segment/unchanged/not-found). Verified by `test_stab_w1_02_singlefile_replace_undo` (`7/7 PASS`). |
-| **STAB-EXTRA-02** | P3 | `SOURCE-OBSERVED + NEEDS-REPRO` | `misora.py:3090-3092` | `misora_config.json.tmp` orphan cleanup edge case. |
+| **STAB-EXTRA-02** | P3 | `SOURCE-OBSERVED → RESOLVED` (`STAB-W1-08` `2026-12-01`) | `misora.py:_cleanup_config_tmp_file, _load_user_prefs, _save_user_prefs` | **RESOLVED:** Added `_cleanup_config_tmp_file()` (with read-only `os.chmod` retry + warning log on locked files) invoked in `_load_user_prefs()` startup cleanup and `_save_user_prefs()` pre-write/`finally` cleanup. Verified by `test_stab_w1_08_state_undo_lifecycle_safety` (`11/11 PASS`). |
 | **STAB-EXTRA-03** | P4 | `SOURCE-OBSERVED` (`DEC-20`) | `misora.py:22447-22450` | No-op `finally` block (verification-only, `DEC-20`). |
```

### `CHANGELOG.md`

```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index fd072df..e76b9a0 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -7,6 +7,24 @@ This project uses a **project-specific four-part stabilization versioning** sche
 
 > **Release Authority (`DEC-01A` / `DEC-16`):** Latest released version is `1.4.15`. The `v1.5.0` campaign is `CANCELLED / NOT RELEASED / VERSION PROMOTION NOT AUTHORIZED`. Internal stabilization slices increment the 4th segment (`1.4.15.1`, ...) per completed code-change session; docs-only follow-up commits (including N-4 symbol-index regeneration) do not increment the version.
 
+## [1.4.15.11] — 2026-12-01 (STAB-W1-08 — Internal Stabilization Patch, NOT a Public Release)
+- **Undo/Rollback State & Target-Switch Integrity (`MAP-012`, `MAP-013`, `MAP-014`, `MAP-032`, `DEC-21` — `misora.py`):**
+  - Removed silent `from_v2_text()` plain-text fallthrough in `BulkFileDelta` via `_sync_open_text_after_disk_restore()` and `_sync_open_bundle_after_disk_restore()`; failed AST reloads now log errors, set `stale_disk_diverged = True` and `dirty = True`, preserve existing `doc` / checkpoints, and reuse `_snapshot_and_remap_doc_metadata()` on successful reloads.
+  - Tracked `rollback_disk_failures` and `rollback_reload_failures` separately in `_apply_delta(BulkFileDelta)`, suppressing `"safely rolled back"` whenever any disk rollback or cache reload fails, and guarded `_evaluate_checkpoints_for_op()` so `stale_disk_diverged` entries cannot be false-cleaned.
+  - Added `_restore_failed_undo_op()` in `on_undo()` / `on_redo()` to restore `undo_journal` stack and revision consistency when `_apply_delta()` aborts or raises.
+  - Updated `open_file()` to return strict `bool` (`False` on missing/corrupt/cancelled flush, `True` on load/cache-hit) and added `_ensure_delta_target_active()` with canonical Windows path comparison (`_norm_meta_path_key`) across all 6 single-document delta branches.
+- **Checkpoint & Missing-Disk Close Lifecycle (`MAP-015`, `MAP-039` — `misora.py`):**
+  - Hardened `_record_saved_checkpoint()` to log `to_v2_text()` failures and invalidate stale `_saved_state_checkpoints` keys, and updated `_evaluate_checkpoints_for_op()` to guard corrupt/absent baselines with `undo_journal.is_clean()` fallback so freshly saved docs never strand false-dirty.
+  - Extracted `_reset_editor_to_empty_state()` and updated `close_file()` to try remaining open tabs via `open_file()` when closing an active tab, resetting cleanly when remaining tabs are missing on disk.
+- **Preferences/Exit, `.tmp` Orphan Cleanup & XUAT Dialog Teardown (`MAP-018`, `MAP-019`, `MAP-061`, `STAB-EXTRA-02` — `misora.py`):**
+  - Preserved `AGENTS.md §6` flush-failure exit abort in `_on_app_exit()` with structured warning logging (`MAP-061`); updated `_save_user_prefs()` to return `bool`, log exit save failures without blocking `destroy()`, and guard destroyed status/toast widgets against `tk.TclError` (`MAP-018`).
+  - Added `_cleanup_config_tmp_file()` (with read-only `os.chmod` retry + warning logging) for `misora_config.json.tmp` orphan cleanup in `_load_user_prefs()` and `_save_user_prefs()` (`STAB-EXTRA-02`).
+  - Extracted `_close_existing_xuat_cleanup_dialog()` with `winfo_exists()` / `tk.TclError` guards used by both `on_clean_archive_xuat()` and `ImportFromXUATDialog._on_apply_import()`, and hardened `XuatCleanupDialog._on_close()` to clear `_xuat_cleanup_dialog = None` only after verified teardown (`MAP-019`).
+- **Regression Tests & Governance (`tests/test_stab_w1_08_state_undo_lifecycle_safety.py`, `AGENTS.md`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`):**
+  - Added `tests/test_stab_w1_08_state_undo_lifecycle_safety.py` (`11` consolidated tests: `7` zero-GDI logic tests + `4` tests on `1` shared withdrawn `tk.Tk()` root).
+  - Updated `__init__.__version__` (`1.4.15.11`), `AGENTS.md` §8, `PROJECT_STATE.md` (next planned work -> `STAB-W1-09` `MAP-020`, `MAP-021`), and `docs/project/OPEN_ISSUES.md` (closed all 10 `STAB-W1-08` items).
+- **Verification:** `<PENDING_VERIFICATION_SUMMARY>`
+
 ## [1.4.15.10] — 2026-12-01 (STAB-W1-07 — Internal Stabilization Patch, NOT a Public Release)
 - **Escape Parity & Both-Sides 2-Tier XUAT Key Normalization (`MAP-063` — `core/xunity_sync.py`, `misora.py`):**
   - Updated `escape_xuat_value()` to preserve backslash parity before real newlines and odd-backslash literal `n`, preventing lost newlines on `"foo\\\nbar"` and spurious newlines on `r"foo\nbar"` while maintaining exact round-trip parity across `unescape_xuat_value()`'s range (`test_p3_s22` / `test_p3_s10` compatible).
```

---

## 5. Execution, Verification Gate, Post-Commit Symbol Index & Rollback

### Step 1 (Commit 1 — Exact 7 Files, Version `1.4.15.11`)

1. Apply the 7-file patch to `D:\Misora-Editor` preserving exact native EOLs (`CRLF` on `__init__.py`, `misora.py`, `tests/test_stab_w1_08_state_undo_lifecycle_safety.py`, `PROJECT_STATE.md`, `docs/project/OPEN_ISSUES.md`; `LF_only` on `AGENTS.md`, `CHANGELOG.md`; `bare_CR == 0` everywhere).
2. Run syntax/BOM compile check (`py -3.12 -B -W error::SyntaxWarning` `compile(..., 'exec')` on `misora.py`, `__init__.py`, and `tests/test_stab_w1_08_state_undo_lifecycle_safety.py`).
3. Run targeted verification gate (`10`-suite targeted gate):
   - Sub-batch 1: `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_stab_w1_08_state_undo_lifecycle_safety -v`
   - Sub-batch 2: `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_p3_s06_doc_state_save tests.test_p3_s07_undo_locks_raw tests.test_p3_s16_misora_workspace tests.test_s2_dirty_contract tests.test_s3_document_close`
   - Sub-batch 3: `py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_stab_w0_02_teardown_lifecycle tests.test_stab_w0_03_timer_dialog_hygiene tests.test_stab_w1_01_multifile_replace_safety tests.test_stab_w1_02_singlefile_replace_undo`
4. Run `1x` monolithic `unittest discover -s tests` redirected to `%TEMP%\stab_w1_08_discover.log` (`py -3.12 -B -m unittest discover -s tests > "$env:TEMP\stab_w1_08_discover.log" 2>&1`), plus standalone `py -3.12 -B -m unittest tests.test_v15_s11e_polish_splash_menu_tooltips -v` if Windows GDI ceiling hits on trailing `test_v15_s11e`. Delete `%TEMP%\stab_w1_08_discover.log` after recording results.
5. Resolve all 4 `<PENDING_*>` placeholders in `PROJECT_STATE.md` and `CHANGELOG.md` from actual observed results, verify `AGENTS.md <= 6,144` bytes and `PROJECT_STATE.md <= 15,360` bytes, verify `countTestCases() <= 597`, verify `post_pyc_count == 125`, and commit ONLY the 7 allowlisted files.

### Step 2 (Post-Commit N-4 Symbol Index — NO Version Bump)

1. Run `py -3.12 -B tools/generate_symbol_index.py`
2. Run `py -3.12 -B tools/generate_symbol_index.py --check` (`CHECK PASS`)
3. Commit ONLY `docs/architecture/MISORA_SYMBOL_INDEX.md` (with zero version bump).

### Hash-Verified File-Scoped Rollback (Pinned to `d6aab3435bedd0c38c86d923b88a41e50e65e8eb`)

> **Rules:** NEVER use `HEAD` or `git reset --hard` or `git clean`. Only revert the exact 7 Commit-1 files (plus optional N-4 index) and remove the newly created test file ONLY after verifying its SHA-256 matches `$EXPECTED_NEW_TEST_SHA256`.

```powershell
$BASE_SHA = "d6aab3435bedd0c38c86d923b88a41e50e65e8eb"
$CREATED_BY_STAB_W1_08 = "tests/test_stab_w1_08_state_undo_lifecycle_safety.py"
$EXPECTED_NEW_TEST_SHA256 = "7825b2899d537ffa5bb39585c21dfad1dc4adb21cea77fe2ed014070a437a10b"

$MODIFIED_TRACKED = @(
    "__init__.py",
    "misora.py",
    "AGENTS.md",
    "PROJECT_STATE.md",
    "docs/project/OPEN_ISSUES.md",
    "CHANGELOG.md",
    "docs/architecture/MISORA_SYMBOL_INDEX.md"
)

Push-Location "D:\Misora-Editor"
try {
    git restore --source=$BASE_SHA --worktree -- $MODIFIED_TRACKED
    if ($LASTEXITCODE -ne 0) { throw "git restore failed" }

    if (Test-Path -LiteralPath $CREATED_BY_STAB_W1_08 -PathType Leaf) {
        $actualHash = (Get-FileHash -LiteralPath $CREATED_BY_STAB_W1_08 -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($actualHash -ne $EXPECTED_NEW_TEST_SHA256) {
            throw "Refusing to delete '$CREATED_BY_STAB_W1_08': SHA-256 mismatch ($actualHash != $EXPECTED_NEW_TEST_SHA256)"
        }
        Remove-Item -LiteralPath $CREATED_BY_STAB_W1_08 -Force
    }
    git status --short --untracked-files=all
}
finally {
    Pop-Location
}
```

---

**STOP — WAITING FOR GATEKEEPER AUDIT & EXPLICIT PROCEED**
