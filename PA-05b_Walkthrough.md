# PA-05b Windows QA Summary

- **Editor workspace:** `D:\Misora-Editor`, branch `feat/pa-05b-offline-mtl-plugins`, user-specified base `7572f21a`; no editor commit or push.
- **QA host:** Windows 11 build `26100`, CPython `3.12.10` (64-bit test runner), Tk `8.6`; configured 32-bit worker `C:\Users\Cornelia\AppData\Local\Python\pythoncore-3.12-32\python.exe`; ATLAS V14 directory `C:\Program Files (x86)\ATLAS V14`.
- **Display:** Tk scaling set to `120/72` (requested 125% logical scale); observed Tk scaling `1.668309`, native Win32 DPI `96`. Native Windows display scaling itself was not changed or verified as 125%.
- **Reference state:** report written against `Misora-Reference@ee34314`. The existing `PA-05b_Production_Defect_Fix_Report.md` was left untouched; it is a historical snapshot whose section saying two test-side failures remain predates this QA run and is now stale for those assertions.

## Test and compile results

| Check | Result |
|---|---|
| Focused PA-05b headless contract | 27 pass, 0 fail, 0 error, 1 skip (28 tests run) |
| Step D headless sweep (35 modules) | 314 pass, 0 fail, 0 error, 1 skip (315 tests run) |
| Live Tk gates (`test_pa02b_live_tk` + `test_pa05a_live_tk`) | 9 pass, 1 fail, 0 error, 1 skip (11 total) |
| Additional verbose `test_pa05a_live_tk` run | 3 pass, 0 fail, 0 error, 1 skip (4 total) |
| Live ATLAS V14 through `OfflinePluginRuntime` + `MTLEngine` | 9 pass, 0 fail, 0 skip |
| In-memory UTF-8-SIG compile | 194 Python files compiled |
| Final `.pyc` hygiene | 0 `.pyc` files |

Exact focused command:

```powershell
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_pa05b_headless_contract
```

Skip: `tests.test_pa05b_headless_contract.TestConsentAndPersistence.test_non_windows_token_is_not_persisted` — `non-Windows persistence is session-only`. The Windows-only `test_real_launcher_job_object_terminates_grandchild` ran and passed; no core PA-05b test was skipped.

Exact 35-module Step D command (module list copied from `.github/workflows/ci-headless.yml`):

```powershell
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_bugfix_w1a_core_data_safety tests.test_bugfix_w1b_replace_undo_save_kernel tests.test_bugfix_w2a_search_engine_mixin tests.test_bugfix_w2b_mtl_concurrency_drawer tests.test_bugfix_w3a_ui_shell_codec tests.test_mod_01_ui_foundation_extract tests.test_mod_02_ui_widgets_extract tests.test_mod_03_ui_dialogs_common_extract tests.test_mod_04_ui_dialogs_mtl_extract tests.test_mod_05_ui_dialogs_xuat_extract tests.test_mod_06_ui_mixins_chrome_extract tests.test_mod_07_ui_mixins_panels_extract tests.test_mod_08_ui_mixins_side_drawer_extract tests.test_mod_09_ui_mixins_speaker_autocomplete_extract tests.test_mod_10_ui_mixins_all_script_view_extract tests.test_mod_11_ui_mixins_shell_integration_extract tests.test_mod_12_ui_mixins_mtl_drawer_extract tests.test_mod_13_ui_mixins_search_replace_extract tests.test_script_codec tests.test_s9a_search_unicode tests.test_stab_w1_04_v2_empty_and_inject_contract tests.test_stab_w1_05_ast_voice_span tests.test_stab_w1_06_xuat_mixed_eol_safety tests.test_stab_w1_07_xuat_norm_escape_index tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy tests.test_stab_w1_11_bundle_external_fingerprint tests.test_bugfix_w3b_audit_hardening tests.test_pa01_layout_helpers tests.test_pa01_layout_contract tests.test_pa02a_headless_contract tests.test_pa02b_headless_contract tests.test_pa03_headless_contract tests.test_pa04_headless_contract tests.test_pa05a_headless_contract tests.test_pa05b_headless_contract
```

Sweep skip: `tests.test_pa05b_headless_contract.TestConsentAndPersistence.test_non_windows_token_is_not_persisted` — same platform-only reason above.

The BOM-safe check compiled each `.py` under the editor checkout in memory using `codecs.decode(bytes, "utf-8-sig")` then `compile(...)`; it found 163 existing bytecode files, which were removed as individual generated `.pyc` files. The final recursive check returned zero.

## Live Tk

Command:

```powershell
py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_pa02b_live_tk tests.test_pa05a_live_tk
```

The one failure was `tests.test_pa02b_live_tk.TestPA02bLiveTk.test_04_options_modal_preview_font_stability_grid_layout_and_zero_teardown_leaks`: the legacy test expects a three-button grid under category `mtl`, while the current Options modal has a separate `ai_quick_launch` category and routes `mtl` to MTL/XUAT settings. This failure is isolated to the test's outdated category assumption; no production files were changed in this task. The one skip was `tests.test_pa05a_live_tk.TestCacheTk.test_ntfs_symlink` — Windows `winerror=1314`, required symlink privilege unavailable. A separate verbose PA-05a run confirmed the exact skip and 3 passes.

A temporary `%TEMP%` script was removed after execution. Direct live checks passed for `OptionsSettingsModal(category="mtl")` at `760x520` and `MTLSettingsDialog` at `580x520`, Light and Dark themes: scroll regions exceeded viewport height, Apply/Save & Close/Test Connection were mapped and unclipped, the ATLAS combobox showed `ATLAS V14 (32-bit Bridge)` at its full configured width, prior grabs were restored on close, app weakrefs cleared after teardown, and no visible popup remained. The four captures were produced by Win32 `PrintWindow`:

- `D:\Reference\Misora-Reference\pa05b_qa_screenshots\pa05b_options_mtl_light.png`
- `D:\Reference\Misora-Reference\pa05b_qa_screenshots\pa05b_mtl_settings_light.png`
- `D:\Reference\Misora-Reference\pa05b_qa_screenshots\pa05b_options_mtl_dark.png`
- `D:\Reference\Misora-Reference\pa05b_qa_screenshots\pa05b_mtl_settings_dark.png`

## Live ATLAS V14

Used the configured 32-bit Python and installed `AtleCont.dll` through `OfflinePluginRuntime` + `MTLEngine`, with XUAT disabled for direct provider calls. The real outputs were:

| Input | Output | Time |
|---|---|---:|
| `こんにちは、世界！` | `Hello the world` | 513.3 ms cold |
| `おはようございます。\n今日はいい天気ですね。` | `Good morning. \nIt is fine today. ` | 62.3 ms |
| `[b]ありがとう[/b]！` | `[b]Thank you. [/b]！` | 28.6 ms |
| `おはよ〜！` | `[Ohayo]-. ` | 16.1 ms |
| warm repeat `こんにちは、世界！` | successful, same worker | 14.2 ms |

Warm worker PID was `37880` on the final ATLAS run; it remained constant across calls. `テスト😀` was rejected before translation with `Character '\U0001f600' (U+1F600) cannot be encoded in CP932 for ATLAS.` A cancellation was triggered during a real worker request; Tier-2 cancellation discarded the generation and the Job Object terminated PID `37880`. `runtime.shutdown()` cleared the worker and revoked consent. The final process inventory found zero configured 32-bit `python.exe` processes. An earlier harness run used PID `23648`, also exited cleanly; its console-output error was in the QA harness, not the application.

## Test-side edits and scope

`tests/test_pa05b_headless_contract.py` now acquires `sup._cond` around `_busy` mutation and notification, matches the exact `Exactly one `tk.Tk()` root` spec wording, and checks the feature ledger's current PA-05b authorization phrasing (the first focused run exposed this additional stale assertion). The requested test file was the only path edited in `D:\Misora-Editor` during this task. Protected production paths were not changed by this task; the pre-existing dirty `misora.py`, `core/mtl_engine.py`, `ui/` and other worktree changes were preserved.

`tests.test_v15_s01_stability_remediation::test_probe_2_mtl_translate_all_bounded_workers_backpressure_and_shared_ssl` was not run or changed. It is the existing, unrelated PA-05a interaction called out for separate tracking; no result is claimed here.

## Commands also run

```powershell
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_pa05b_headless_contract
py -3.12 -B -W error::SyntaxWarning -m unittest tests.test_pa02b_live_tk tests.test_pa05a_live_tk
py -3.12 -B -W error::SyntaxWarning -m unittest -v tests.test_pa05a_live_tk
```

The live ATLAS verifier was run as a temporary script under `%TEMP%` with `py -3.12 -B -W error::SyntaxWarning`; it was deleted after the run. Final source compilation and zero-bytecode checks were repeated after GUI/ATLAS validation.


