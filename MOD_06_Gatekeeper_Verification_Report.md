# MOD-06 Gatekeeper Fix & Windows Verification Report

- **Date:** 2026-12-04
- **Target Repo:** `D:\Misora-Editor`
- **PR / Branch:** PR #10 (`refactor/mod-06-ui-mixins-chrome`, `MOD-06` / `v1.4.15.25`)
- **Outcome:** **STOP GATE TRIGGERED** — halted during Sub-batch 1 (`30 ok / 1 FAIL` out of `31` tests run). Sub-batches 2–4, doc updates, symbol index regeneration, and commits were NOT executed.

---

## 1. Preflight & Checkout

- **Initial branch / HEAD:** `main` @ `39d7b128c8680fbae54bff5c9969e93deb7f0a64`
- **Initial working tree (`git status --short --untracked-files=all`):** clean (empty)
- **`pre_pyc_count`:** `139` (note: prompt expected `131`, actual preflight count on disk was `139`)
- **Fetched & checked out:** `refactor/mod-06-ui-mixins-chrome` @ `f8577281b74e4798f2d0a09af49331e4b2bd6a4d`
- **Post-checkout working tree:** clean (empty)
- **`post_pyc_count`:** `139` (`0` new `.pyc` files created)

---

## 2. Single Authorized Surgical Fix (`ui/mixins/chrome.py`)

In `D:\Misora-Editor\ui\mixins\chrome.py` (`ChromeMixin._display_toast`, lines 128–138), moved:

```python
_legacy_best_contrast_fg = resolve_legacy_callable("best_contrast_fg", best_contrast_fg)
```

from the method parameter list into the method body immediately after the docstring and before `try:`:

```python
    def _display_toast(
        self,
        message: str,
        duration_ms: int,
        is_accent: bool,
        is_error: bool,
    ) -> None:
        """Render and place the toast widget with appropriate theme styling and auto-dismiss timer."""
        _legacy_best_contrast_fg = resolve_legacy_callable("best_contrast_fg", best_contrast_fg)
        try:
```

- **EOL metrics (`ui/mixins/chrome.py`):** `bytes=45801`, `crlf=938`, `bare_cr=0`, `bare_lf=0`, `bom=False`

---

## 3. Static Audit & Test Discovery (`py -3.12 -B -W error::SyntaxWarning`)

1. **BOM-safe in-memory `compile()` (`encoding="utf-8-sig"`):**
   - `__init__.py`: `OK`
   - `ui/legacy_seam.py`: `OK`
   - `ui/mixins/__init__.py`: `OK`
   - `ui/mixins/chrome.py`: `OK`
   - `misora.py`: `OK`
   - `tests/test_mod_06_ui_mixins_chrome_extract.py`: `OK`
2. **In-memory AST & `symtable` audit:**
   - `ui/legacy_seam.py`: `top_misora=[]`, `unused_imports=[]`, `Undefined names: []`
   - `ui/mixins/chrome.py`: `top_misora=[]`, `unused_imports=[]`, `Undefined names: []`
3. **`unittest` discovery (`unittest.defaultTestLoader.discover('tests').countTestCases()`):**
   - `countTestCases: 678`

---

## 4. Targeted Gate Execution — Sub-batch 1 (STOP GATE)

Command:

```powershell
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_mod_06_ui_mixins_chrome_extract tests.test_mod_05_ui_dialogs_xuat_extract tests.test_mod_04_ui_dialogs_mtl_extract tests.test_mod_03_ui_dialogs_common_extract tests.test_mod_02_ui_widgets_extract tests.test_mod_01_ui_foundation_extract
```

Verbatim output (exit code `1`):

```text
test_01_standalone_imports_do_not_import_misora (tests.test_mod_06_ui_mixins_chrome_extract.TestMod06UIMixinsChromeExtract.test_01_standalone_imports_do_not_import_misora) ... ok
test_02_misora_reexports_mro_and_mixin_hygiene (tests.test_mod_06_ui_mixins_chrome_extract.TestMod06UIMixinsChromeExtract.test_02_misora_reexports_mro_and_mixin_hygiene) ... ok
test_03_legacy_seam_and_consumer_interception (tests.test_mod_06_ui_mixins_chrome_extract.TestMod06UIMixinsChromeExtract.test_03_legacy_seam_and_consumer_interception) ... ok
test_04_tk_vars_master_and_teardown_parity (tests.test_mod_06_ui_mixins_chrome_extract.TestMod06UIMixinsChromeExtract.test_04_tk_vars_master_and_teardown_parity) ... FAIL
test_05_symbol_indexer_includes_legacy_seam_and_mixins (tests.test_mod_06_ui_mixins_chrome_extract.TestMod06UIMixinsChromeExtract.test_05_symbol_indexer_includes_legacy_seam_and_mixins) ... ok
test_01_standalone_import_does_not_import_misora (tests.test_mod_05_ui_dialogs_xuat_extract.TestMod05UIDialogsXuatExtract.test_01_standalone_import_does_not_import_misora) ... ok
test_02_legacy_reexports_preserve_object_identity (tests.test_mod_05_ui_dialogs_xuat_extract.TestMod05UIDialogsXuatExtract.test_02_legacy_reexports_preserve_object_identity) ... ok
test_03_legacy_dynamic_helper_and_cross_dialog_seams (tests.test_mod_05_ui_dialogs_xuat_extract.TestMod05UIDialogsXuatExtract.test_03_legacy_dynamic_helper_and_cross_dialog_seams) ... ok
test_04_static_helper_parity (tests.test_mod_05_ui_dialogs_xuat_extract.TestMod05UIDialogsXuatExtract.test_04_static_helper_parity) ... ok
test_05_symbol_indexer_recursively_includes_xuat_module (tests.test_mod_05_ui_dialogs_xuat_extract.TestMod05UIDialogsXuatExtract.test_05_symbol_indexer_recursively_includes_xuat_module) ... ok
test_01_standalone_import_does_not_import_misora (tests.test_mod_04_ui_dialogs_mtl_extract.TestMod04UIDialogsMtlExtract.test_01_standalone_import_does_not_import_misora) ... ok
test_02_misora_reexports_preserve_object_identity (tests.test_mod_04_ui_dialogs_mtl_extract.TestMod04UIDialogsMtlExtract.test_02_misora_reexports_preserve_object_identity) ... ok
test_03_legacy_worker_helpers_remain_patchable (tests.test_mod_04_ui_dialogs_mtl_extract.TestMod04UIDialogsMtlExtract.test_03_legacy_worker_helpers_remain_patchable) ... ok
test_04_symbol_indexer_recursively_includes_mtl_module (tests.test_mod_04_ui_dialogs_mtl_extract.TestMod04UIDialogsMtlExtract.test_04_symbol_indexer_recursively_includes_mtl_module) ... ok
test_05_hyg08_dialog_contracts_remain_intact (tests.test_mod_04_ui_dialogs_mtl_extract.TestMod04UIDialogsMtlExtract.test_05_hyg08_dialog_contracts_remain_intact) ... ok
test_01_standalone_import_does_not_import_misora (tests.test_mod_03_ui_dialogs_common_extract.TestMod03UIDialogsCommonExtract.test_01_standalone_import_does_not_import_misora) ... ok
test_02_misora_reexports_preserve_object_identity (tests.test_mod_03_ui_dialogs_common_extract.TestMod03UIDialogsCommonExtract.test_02_misora_reexports_preserve_object_identity) ... ok
test_03_support_dialog_honors_legacy_paypal_toggle (tests.test_mod_03_ui_dialogs_common_extract.TestMod03UIDialogsCommonExtract.test_03_support_dialog_honors_legacy_paypal_toggle) ... ok
test_04_safe_grab_release_accepts_none (tests.test_mod_03_ui_dialogs_common_extract.TestMod03UIDialogsCommonExtract.test_04_safe_grab_release_accepts_none) ... ok
test_05_symbol_indexer_recursively_includes_dialog_package (tests.test_mod_03_ui_dialogs_common_extract.TestMod03UIDialogsCommonExtract.test_05_symbol_indexer_recursively_includes_dialog_package) ... ok
test_01_standalone_import_does_not_import_misora (tests.test_mod_02_ui_widgets_extract.TestMod02UIWidgetsExtract.test_01_standalone_import_does_not_import_misora) ... ok
test_02_misora_reexports_preserve_object_identity (tests.test_mod_02_ui_widgets_extract.TestMod02UIWidgetsExtract.test_02_misora_reexports_preserve_object_identity) ... ok
test_03_tooltip_work_area_resolution_honors_legacy_mock_patch (tests.test_mod_02_ui_widgets_extract.TestMod02UIWidgetsExtract.test_03_tooltip_work_area_resolution_honors_legacy_mock_patch) ... ok
test_04_symbol_indexer_includes_ui_widgets (tests.test_mod_02_ui_widgets_extract.TestMod02UIWidgetsExtract.test_04_symbol_indexer_includes_ui_widgets) ... ok
test_05_progress_task_dataclass_contract (tests.test_mod_02_ui_widgets_extract.TestMod02UIWidgetsExtract.test_05_progress_task_dataclass_contract) ... ok
test_geometry_helpers_keep_existing_contract (tests.test_mod_01_ui_foundation_extract.TestMod01UIFoundationExtract.test_geometry_helpers_keep_existing_contract) ... ok
test_legacy_mock_patches_reach_geometry_module (tests.test_mod_01_ui_foundation_extract.TestMod01UIFoundationExtract.test_legacy_mock_patches_reach_geometry_module) ... ok
test_misora_reexports_preserve_object_identity (tests.test_mod_01_ui_foundation_extract.TestMod01UIFoundationExtract.test_misora_reexports_preserve_object_identity) ... ok
test_symbol_indexer_recursively_includes_ui_package (tests.test_mod_01_ui_foundation_extract.TestMod01UIFoundationExtract.test_symbol_indexer_recursively_includes_ui_package) ... ok
test_ui_modules_import_without_importing_misora (tests.test_mod_01_ui_foundation_extract.TestMod01UIFoundationExtract.test_ui_modules_import_without_importing_misora) ... ok
test_wcag_color_helpers_keep_existing_contract (tests.test_mod_01_ui_foundation_extract.TestMod01UIFoundationExtract.test_wcag_color_helpers_keep_existing_contract) ... ok

======================================================================
FAIL: test_04_tk_vars_master_and_teardown_parity (tests.test_mod_06_ui_mixins_chrome_extract.TestMod06UIMixinsChromeExtract.test_04_tk_vars_master_and_teardown_parity)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "D:\Misora-Editor\tests\test_mod_06_ui_mixins_chrome_extract.py", line 237, in test_04_tk_vars_master_and_teardown_parity
    self.assertIn(name, attrs)
AssertionError: '_status_after_id' not found in {'_destroyed', 'Font', 'tk', 'Image', 'TclError', 'call', 'is_alive', '_on_close', 'destroy', 'winfo_children', 'PhotoImage', '_close_splash_safely', 'signature', '_teardown_done', 'after_cancel', 'parameters', '_cancel_mtl_all_batch', 'search_cancel_flag', '_search_cancel_event', 'set', '_toast_queue', '_TK_VAR_ATTRS', '_xuat_index_cancel', '_xuat_index_thread', '_close_speaker_autocomplete', 'items', 'shutdown', '__dict__', 'Variable', 'join', '_toast_active', '_toast_widget', 'Toplevel', 'close', 'winfo_exists', '_progress_mgr', '_cleanup_drag_and_drop', 'excepthook', 'clear'}

----------------------------------------------------------------------
Ran 31 tests in 2.379s

FAILED (failures=1)
```

---

## 5. Root Cause Diagnosis

- **Test assertion (`tests/test_mod_06_ui_mixins_chrome_extract.py:232-237`):**
  ```python
  src_path = REPO_ROOT / "misora.py"
  misora_tree = ast.parse(read_source(src_path), filename=str(src_path))
  teardown = get_method(misora_tree, "MisoraApp", "_teardown_app_resources")
  attrs = {n.attr for n in ast.walk(teardown) if isinstance(n, ast.Attribute)}
  for name in ("_status_after_id", "_toast_after_id", "_toast_queue", "_toast_widget", "_toast_active"):
      self.assertIn(name, attrs)
  ```
- **Actual implementation (`misora.py:1334-1352`):**
  ```python
  for job_attr in (
      "_search_poll_job",
      "_mtl_poll_job",
      "_mtl_drawer_poll_id",
      "_xuat_index_poll_id",
      "_toast_after_id",
      "_status_after_id",
      "_speaker_focus_out_after_id",
      "_cont_resize_job",
      "_eyedropper_after_id",
  ):
      if hasattr(self, job_attr):
          job_id = getattr(self, job_attr)
          if job_id:
              try:
                  self.after_cancel(job_id)
              except Exception:
                  pass
              setattr(self, job_attr, None)
  ```
- `_teardown_app_resources` **does** cancel and clear both `_toast_after_id` and `_status_after_id`, via a loop over string constants (`ast.Constant`) passed to `hasattr` / `getattr` / `setattr`. Because `test_04` only collects `ast.Attribute.attr` names, it misses both `"_status_after_id"` and `"_toast_after_id"` (failing immediately on `"_status_after_id"`).

---

## 6. Post-Stop Repository State

- **Sub-batches 2–4:** Not executed (stopped per STOP GATE).
- **Modified files (`git status --short --untracked-files=all`):**
  ```text
   M ui/mixins/chrome.py
  ```
- **Untouched files:** `tests/test_mod_06_ui_mixins_chrome_extract.py`, `misora.py`, `PROJECT_STATE.md`, `CHANGELOG.md`, `docs/architecture/MISORA_SYMBOL_INDEX.md`, and all other files.
- **Commits created:** `0` (stopped before Commit 1 and Commit 2).
- **`post_pyc_count`:** `139` (`== pre_pyc_count`).
