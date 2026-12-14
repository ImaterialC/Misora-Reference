# PA-05a · Read-only XUAT cache provenance

## PA-05a-R3 · F8 queue provenance rejection & settings-save sequence invalidation

Verified locally on 2026-12-15 against the uncommitted working tree of [PR #42](https://github.com/ImaterialC/Misora-Editor/pull/42), `codex/pa-05a-xuat-provenance` on top of `168aaca` (`168aacab8beb823ede1eb13e410ff1d6622cf2ab`), internal version `1.4.15.38`. The Reference checkout is on `main` at `c9f0f49`. The Project Lead owns editor commits, N-4 regeneration, and its check.

### What changed in PA-05a-R3 (`NEW-MAJOR-01` resolution)

1. **Reject ungated F8 queue results when XUAT gating is active (`misora.py`)**:
   - In `MisoraApp._poll_mtl_queue()`, replaced the `elif external_gated(self) and engine_name != "XUAT Cache": if external_miss_decision(...) is None: continue` fallback with `elif external_gated(self): continue` so any F8 queue result lacking originating XUAT provenance (`len(req_meta) <= 5`) is rejected whenever XUAT cache gating is active, even if an already-usable snapshot currently has a miss for the target box.
   - Added `self._mtl_min_request_seq: int = 0` on `MisoraApp` (read via `vars(self).get("_mtl_min_request_seq", 0)` to preserve uninitialized `tk.Tk` stub hosts) and enforced `req_seq >= min_seq` in `box_success` Identity guard 5 and `box_error` handling (alongside rejecting `len(req_meta) <= 5 and external_gated(self)` in `box_error`).
   - Preserved `use_xuat_cache=False` F8 delivery and isolated stub-host tests without `_xuat_index_seq`.
2. **Invalidate outstanding F8 sequences on `False -> True` settings save (`ui/dialogs/mtl.py`)**:
   - In `MTLSettingsDialog._on_save()`, when `use_xuat_cache` transitions `False -> True`, incremented `self.app._mtl_request_seq` (when `int` and not `bool`, inspected via `vars(self.app)` to avoid `tk.Tk.__getattr__` recursion on stub hosts) and set `self.app._mtl_min_request_seq = self.app._mtl_request_seq` before calling `xuat_cache.invalidate_external(self.app)`.
3. **Headless regression coverage (`tests/test_pa05a_headless_contract.py`)**:
   - Added `test_f8_pre_toggle_response_rejected_after_xuat_enable_and_settings_save` verifying a delayed F8 response dispatched under `use_xuat_cache=False` against an already-usable miss snapshot is rejected both via `_poll_mtl_queue()` guard and via `MTLSettingsDialog._on_save()` sequence invalidation (including after reverting `use_xuat_cache` back to `False`), while subsequent gated and ungated F8 requests still apply.

### PA-05a-R3 verification

Environment: `Windows-11-10.0.26100-SP0`, CPython `3.12.10`, Tk `8.6`. All runs below executed after the final edit with `-B -W error::SyntaxWarning`.

| PA-05a-R3 local run | Pass | Skip | Fail | Error | Notes |
|---|---:|---:|---:|---:|---|
| `tests.test_pa05a_headless_contract` | 31 | 0 | 0 | 0 | `Ran 31 tests in 0.412s` (includes new F8 pre-toggle regression) |
| Step D, 34 headless suites | 287 | 0 | 0 | 0 | `Ran 287 tests in 7.602s` |
| Focused MTL/W1B/W2B/Import/drawer/security/scanner (12 suites) | 63 | 0 | 0 | 0 | `Ran 63 tests in 55.085s` |

Exact commands run from `D:\Misora-Editor`:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHONUTF8='1'
python -B -W error::SyntaxWarning -m unittest -v tests.test_pa05a_headless_contract
$taskSuites = @(Get-Content .github/workflows/ci-headless.yml | ForEach-Object { if ($_ -match '^\s+(tests\.test_\w+)') { $Matches[1] } })
python -B -W error::SyntaxWarning -m unittest -v @taskSuites
python -B -W error::SyntaxWarning -m unittest -v tests.test_p3_s11_mtl_threading tests.test_p3_s20_mtl_drawer_dialogue tests.test_p3_s21_mtl_drawer_all_script tests.test_p3_s22_import_xuat tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy tests.test_mod_04_ui_dialogs_mtl_extract tests.test_bugfix_w2b_mtl_concurrency_drawer tests.test_stab_w0_03_timer_dialog_hygiene.TestMAP006XuatCallbackRace tests.test_phase5_mtl_security_preview tests.test_v15_s11b_scanner_save_preview.TestV15S11bScannerSavePreview.test_probe_1_xuat_strict_en_text_roots_exclusions_and_canonical_metrics tests.test_mod_12_ui_mixins_mtl_drawer_extract tests.test_bugfix_w1b_replace_undo_save_kernel
```

Invariants & static hygiene on top of `168aacab`:
- `__init__.py` remains `__version__ = "1.4.15.38"`; `git diff --exit-code HEAD -- __init__.py assets/icons core/xunity_sync.py core/xuat_cleanup.py` returned `0`.
- AST comparison confirmed `core/xuat_index.py:resolve_xuat_text_roots` and `misora.py:_clearable_xuat_sets` unchanged vs `HEAD`.
- All 3 modified `.py` files (`misora.py`, `ui/dialogs/mtl.py`, `tests/test_pa05a_headless_contract.py`) compiled via `utf-8-sig` with `-B -W error::SyntaxWarning`.
- `ruff check --no-cache --select F,E9 ui/dialogs/mtl.py tests/test_pa05a_headless_contract.py misora.py --output-format concise` reported `0` findings in `ui/dialogs/mtl.py` and `tests/test_pa05a_headless_contract.py`, and `67` pre-existing findings in `misora.py` (`0` new findings).
- `git -c core.safecrlf=false diff --check` exited `0`; `.pyc` count stayed `163` (`0` new bytecode files).
- `python -B -W error::SyntaxWarning tools/generate_symbol_index.py --check` exited `2` because `D:\Misora-Editor` remains uncommitted per delivery rules (`misora.py`, `ui/dialogs/mtl.py`).

### PA-05a-R3 changed paths and rollback

- `misora.py`, `ui/dialogs/mtl.py`, `tests/test_pa05a_headless_contract.py`
- Rollback (Editor): reverse uncommitted R3 hunks against `168aacab` (preserving untracked `PA-05a_Walkthrough.md`).

---

## PA-05a-R2 · External-result provenance gating, Fetch All cancellation, and coverage hardening

Verified locally on 2026-12-14 against the uncommitted working tree of [PR #42](https://github.com/ImaterialC/Misora-Editor/pull/42), `codex/pa-05a-xuat-provenance` on top of `cac296b` (`cac296b9`), internal version `1.4.15.38`. The Reference checkout is on `main` at `406c3de`. The Project Lead owns editor commits, N-4 regeneration, and its check.

### What changed in PA-05a-R2

1. **External-result provenance binding & invalidation (`ui/xuat_cache.py`, `ui/mixins/mtl_drawer.py`, `misora.py`, `ui/dialogs/mtl.py`)**:
   - Cache-gated external provider results (`Google`, `DeepL`, `Local / Sugoi`, `LLM / OpenAI` when `mtl_config.use_xuat_cache=True` on a XUAT-enabled host) are bound to `(xuat_revision, verified_miss_match)` in `_mtl_drawer_cache_provenance`, `_mtl_all_provenance`, and `card["provenance"]` (plus `(_xuat_index_seq, miss_decision)` on in-flight requests).
   - `_publish_xuat` calls `xuat_cache.invalidate_external(self)` whenever `snapshot != self.xuat_entries` or `not xuat_cache.usable(self)`, clearing stale external entries from `_mtl_drawer_cache`, `_mtl_all_results` / `_mtl_all_statuses` / `_mtl_all_errors`, Dialogue external card scratchpads, and `txt_mtl_all_scratchpad`, and refreshing All Script mode even when `var_mtl_all_engine` is an external engine.
   - `xuat_cache.cached_external`, `all_result_valid`, and `external_card_valid` revalidate current `usable(self)` + verified miss (`not match.problem and not match.rows`) + matching provenance before cache reuse, scratchpad flush, `_on_mtl_drawer_apply_engine`, `_on_mtl_all_script_apply_selected`, and `_on_mtl_all_script_apply_all`.
   - `MTLConfig.use_xuat_cache=False` preserves existing non-XUAT behavior unchanged; toggling `use_xuat_cache` from `False` to `True` immediately gates prior unverified entries.
2. **Fetch All cancellation & stale UI cleanup (`ui/dialogs/mtl.py`)**:
   - `TranslatorAssistantDialog._on_fetch_all` workers emit `("fetch_all_cancelled", ...)` when `cancelled.is_set()` instead of returning silently.
   - `_poll_worker_queue()`, `_prepare_sources()`, and `refresh_box()` transition affected comparison rows out of `"Fetching..."` (`"Cancelled — refresh required"` or `"Refresh required (XUAT changed)"`) with `Use` kept disabled, guarded by `_comp_seq` and `.winfo_exists()` checks.
3. **Dynamic coverage & metadata hygiene (`tests/test_pa05a_headless_contract.py`, `tests/test_pa05a_live_tk.py`, `docs/specs/TIER2_BACKUP_CONTRACT.md`)**:
   - Added `test_same_file_final_handle_path_substitution_rejected` directly exercising the Windows `GetFinalPathNameByHandleW` rejection branch on the same open file handle (passing `os.path.samestat`).
   - Added `test_ntfs_symlink` testing real Windows NTFS file + directory symlink containment (honestly calling `skipTest` with exact `winerror` if symlink privilege `5`/`1314` is unavailable).
   - Added `test_stale_external_results_invalidated_and_blocked_across_apply_paths` and `test_fetch_all_cancellation_and_supersession_clears_fetching_rows`.
   - Updated `docs/specs/TIER2_BACKUP_CONTRACT.md` line 3 baseline to `cac296b9` and `PA-05a-R2` scope.

### PA-05a-R2 verification

Environment: Windows 11 (`Windows-11-10.0.26100-SP0`), NTFS, CPython `3.12.10` x64, Tcl/Tk `8.6.15` (Tk `120.118` DPI under test scaling override, Win32 native `96` DPI). All runs below executed after the final edit with `-B -W error::SyntaxWarning`.

| PA-05a-R2 local run | Pass | Skip | Fail | Error | Notes |
|---|---:|---:|---:|---:|---|
| Step D, 34 suites (286 tests incl. 30 PA-05a headless cases) | 286 | 0 | 0 | 0 | `Ran 286 tests in 8.733s`, `.pyc` count `163 -> 163` |
| Focused MTL/drawer/Import/security/scanner + MOD-12/W1B (12 suites) | 63 | 0 | 0 | 0 | `Ran 63 tests in 62.492s` |
| Focused R1 10-suite MTL/Import/callback/security/scanner run | 51 | 0 | 0 | 0 | `Ran 51 tests in 61.427s` |
| Windows live Tk, NTFS & shutdown (`tests.test_pa05a_live_tk`) | 3 | 1 | 0 | 0 | `test_ntfs_symlink` skipped with `winerror=1314` (client lacks SeCreateSymbolicLinkPrivilege); `test_ntfs_junction`, `test_cache`, `test_review_shutdown` (`weakref.ref(app)() is None`) passed (`Ran 4 tests in 25.652s`) |

Exact commands run from `D:\Misora-Editor`:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHONUTF8='1'
$taskSuites = @(Get-Content .github/workflows/ci-headless.yml | ForEach-Object { if ($_ -match '^\s+(tests\.test_\w+)') { $Matches[1] } })
if ($taskSuites.Count -ne 34) { throw $taskSuites.Count }
python -B -W error::SyntaxWarning -m unittest -v @taskSuites

python -B -W error::SyntaxWarning -m unittest -v tests.test_p3_s11_mtl_threading tests.test_p3_s20_mtl_drawer_dialogue tests.test_p3_s21_mtl_drawer_all_script tests.test_p3_s22_import_xuat tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy tests.test_mod_04_ui_dialogs_mtl_extract tests.test_bugfix_w2b_mtl_concurrency_drawer tests.test_stab_w0_03_timer_dialog_hygiene.TestMAP006XuatCallbackRace tests.test_phase5_mtl_security_preview tests.test_v15_s11b_scanner_save_preview.TestV15S11bScannerSavePreview.test_probe_1_xuat_strict_en_text_roots_exclusions_and_canonical_metrics tests.test_mod_12_ui_mixins_mtl_drawer_extract tests.test_bugfix_w1b_replace_undo_save_kernel

python -B -W error::SyntaxWarning -m unittest -v tests.test_pa05a_live_tk
```

Invariants & static hygiene on top of `cac296b9`:
- `__init__.py` remains `__version__ = "1.4.15.38"`; `git diff --exit-code HEAD -- __init__.py assets/icons core/xunity_sync.py core/xuat_cleanup.py` returned `0`.
- AST comparison confirmed `core/xuat_index.py:resolve_xuat_text_roots` and `misora.py:_clearable_xuat_sets` unchanged vs `HEAD`.
- All 6 modified `.py` files (`misora.py`, `tests/test_pa05a_headless_contract.py`, `tests/test_pa05a_live_tk.py`, `ui/dialogs/mtl.py`, `ui/mixins/mtl_drawer.py`, `ui/xuat_cache.py`) compiled via `utf-8-sig` / raw bytes with `-W error::SyntaxWarning`.
- `ruff check --no-cache --select F,E9` reported `67` baseline findings on `cac296b9` and `67` in the working tree (`0` new findings; all 67 are pre-existing in `misora.py`).
- `git -c core.safecrlf=false diff --check` exited `0`; `.pyc` count stayed `163` (`0` new bytecode files).
- `python -B -W error::SyntaxWarning tools/generate_symbol_index.py --check` exited `2` because `D:\Misora-Editor` remains uncommitted per delivery rules (regenerate and recheck after editor commit).

### PA-05a-R2 changed paths and rollback

- `ui/xuat_cache.py`, `ui/mixins/mtl_drawer.py`, `misora.py`, `ui/dialogs/mtl.py`
- `docs/specs/TIER2_BACKUP_CONTRACT.md`
- `tests/test_pa05a_headless_contract.py`, `tests/test_pa05a_live_tk.py`
- Rollback (Editor): reverse uncommitted R2 hunks against `cac296b9` (preserving untracked `PA-05a_Walkthrough.md`).

---

## Historical PA-05a-R1 pre-commit local verification · df32d46e (prior to cac296b9)

The section below preserves the earlier pre-commit PA-05a-R1 local verification recorded against the working tree on `df32d46e` before the `095db71` / `cac296b9` commits. Its test counts (e.g., 283 Step D / 27 PA-05a cases) reflect that historical snapshot.

### What to expect

With XUAT enabled, F8, Translate, Fetch All, Batch and the drawer check enabled dictionaries in a worker before contacting a provider. The UI binds each request to its document, box, text and refresh generation. The request finishes once, including after cancellation, failure or supersession. A newer request retains control of its buttons.

| Scan result | Available action | Provider calls |
|---|---|---|
| Uninitialized or loading | Wait for discovery. | Blocked |
| Agreed match | Use the preferred row. | Blocked |
| Conflict | Choose in Review or skip. | Blocked |
| Failed enabled category | Inspect the surviving rows. Fix or disable the source and refresh. | Blocked |
| Cancelled or superseded | Retry or wait for the newer request. | Blocked |
| Successful current miss, including an empty scan | Use the selected external engine. | Allowed |

**Try a sharing violation.** Lock an indexed backup export against reads while Active Game still contains a match. Refresh. The pill names the incomplete scan and the tooltip identifies BackUp Translation. Review still shows the active row. Both choice buttons, Open File and Apply are disabled. Config and Refresh remain available. Release the lock and refresh again to restore the eligible match. The live test reproduced this on NTFS with a Win32 handle that denied sharing.

**Path policy.** Normalize ordinary drive and UNC spellings, including extended Windows prefixes. Case variants share one Windows identity. Reject links, junctions, other reparse ancestors, redirected aliases, hard-linked files and unsafe category crossings. An absent optional directory and a deliberate unsafe exclusion are distinct from a failed read or traversal. Recheck the opened file identity, root containment and final Windows handle path before consuming bytes. The viewer verifies the indexed digest in a worker. A real NTFS junction redirected the original folder to a different directory containing identical bytes. The viewer refused the old row and discovery excluded the junction.

**Freshness.** Every request rediscovers files and checks access. The file stamp includes device, file ID, size, write time and change time. A test exposed two writes sharing a clock tick. The index now retains bytes for recent writes to compare when stamps coincide. Unchanged rows can reuse the existing SHA-256. This is a request-time check. A subsequent external edit requires a new refresh.

**Compatibility.** The progress summary reports enabled category totals. The legacy Import callback still receives the active index. Synchronous Import does not scan auxiliary sources. The five settings categories, PNG assets, root resolver, sync tiers and clearable-set rules remain in place. The [Tier-2 specification](https://github.com/ImaterialC/Misora-Editor/blob/codex/pa-05a-xuat-provenance/docs/specs/TIER2_BACKUP_CONTRACT.md) changes are local pending commit. The three golden vectors cover an actual LF, a literal backslash followed by n and an empty member. This correction adds no backup writes, Restore implementation, runtime JSON reader, offline plugins or subprocess launchers.

### Verification

Windows 11 build 26100, NTFS, PowerShell 7.7.0, CPython 3.12.10 x64 and Tcl/Tk 8.6.15. Native DPI was 96. Tk measured 120.12 DPI under the test scaling override. All stories and dictionaries were temporary test data. Provider spies verified dispatch without sending story text to paid services.

| Local run | Pass | Skip | Fail | Error |
|---|---:|---:|---:|---:|
| Step D, 34 suites including 27 PA-05a headless cases | 283 | 0 | 0 | 0 |
| Focused MTL, drawer, Import, callback, security and scanner checks | 51 | 0 | 0 | 0 |
| Windows Tk, NTFS and shutdown | 3 | 0 | 0 | 0 |

The runs overlap. These are separate counts. Both themes exercised the 20-conflict review and its individual override, 23 applied boxes, legacy previews, batch completion, read-only inspection, settings and tooltip behavior. Closing Review, its parent or the app during the modal wait caused no callback errors. After teardown and garbage collection the weak reference returned `None`. The four pill contrast ratios were 6.492, 7.149, 6.367 and 4.524 to 1 for Active Game, backup, archive and no match respectively.

The first Step D run caught a mismatch in the fixed drawer mixin method list. The shared helper now lives in `ui/xuat_cache.py`. The initial focused run inherited a real game path and failed during teardown. The revised tests isolate discovery in temporary folders and wait for the async callback. The table reports the final runs. No hosted CI or full repository suite was run.

Run from `D:\Misora-Editor` in PowerShell. Logs go to the current user's temporary directory.

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
$env:PYTHONUTF8='1'
$taskSuites = @(Get-Content .github/workflows/ci-headless.yml | ForEach-Object { if ($_ -match '^\s+(tests\.test_\w+)') { $Matches[1] } })
if ($taskSuites.Count -ne 34) { throw $taskSuites.Count }
python -B -W error::SyntaxWarning -m unittest -v @taskSuites *> "$env:TEMP\pa05ar1-stepd.log"

python -B -W error::SyntaxWarning -m unittest -v tests.test_p3_s11_mtl_threading tests.test_p3_s20_mtl_drawer_dialogue tests.test_p3_s21_mtl_drawer_all_script tests.test_p3_s22_import_xuat tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy tests.test_mod_04_ui_dialogs_mtl_extract tests.test_bugfix_w2b_mtl_concurrency_drawer tests.test_stab_w0_03_timer_dialog_hygiene.TestMAP006XuatCallbackRace tests.test_phase5_mtl_security_preview tests.test_v15_s11b_scanner_save_preview.TestV15S11bScannerSavePreview.test_probe_1_xuat_strict_en_text_roots_exclusions_and_canonical_metrics *> "$env:TEMP\pa05ar1-focused.log"

$env:PA05A_CAPTURE_DIR='D:\Reference\Misora-Reference\pa05a_qa_screenshots'
python -B -W error::SyntaxWarning -m unittest -v tests.test_pa05a_live_tk *> "$env:TEMP\pa05ar1-live.log"
```

All 14 modified Python files compiled with syntax warnings treated as errors. Ruff 0.17.6 reported 85 findings both at the baseline and in the working tree with zero differences by file, code and message. The findings remain open. The editor whitespace check passed.

```powershell
$changed = @(git -c core.safecrlf=false diff --name-only -- '*.py')
$before = foreach ($file in $changed) {
    git show "df32d46e:$file" | ruff check --no-cache --select F,E9 --output-format json --stdin-filename $file - | ConvertFrom-Json | ForEach-Object { "$file $($_.code) $($_.message)" }
}
$after = foreach ($file in $changed) {
    ruff check --no-cache --select F,E9 --output-format json $file | ConvertFrom-Json | ForEach-Object { "$file $($_.code) $($_.message)" }
}
"$($before.Count) baseline findings, $($after.Count) working tree"
Compare-Object $before $after
python -B -W error::SyntaxWarning -c "import sys,pathlib; [compile(pathlib.Path(f).read_bytes(), f, 'exec') for f in sys.argv[1:]]; print('Compiled', len(sys.argv)-1)" @changed
git -c core.safecrlf=false diff --check
```

### Win32 PrintWindow evidence

The 20 R1 captures below use separate names so the earlier eight captures remain available.

| View | Light | Dark |
|---|---|---|
| Conflict Review | [Light](pa05a_qa_screenshots/r1-light-conflict.png) | [Dark](pa05a_qa_screenshots/r1-dark-conflict.png) |
| Read-only Review after sharing failure | [Light](pa05a_qa_screenshots/r1-light-incomplete.png) | [Dark](pa05a_qa_screenshots/r1-dark-incomplete.png) |
| Read-only archive viewer | [Light](pa05a_qa_screenshots/r1-light-viewer.png) | [Dark](pa05a_qa_screenshots/r1-dark-viewer.png) |
| Active Game | [Light](pa05a_qa_screenshots/r1-light-pill-0.png) | [Dark](pa05a_qa_screenshots/r1-dark-pill-0.png) |
| Backup | [Light](pa05a_qa_screenshots/r1-light-pill-1.png) | [Dark](pa05a_qa_screenshots/r1-dark-pill-1.png) |
| Archive | [Light](pa05a_qa_screenshots/r1-light-pill-2.png) | [Dark](pa05a_qa_screenshots/r1-dark-pill-2.png) |
| No match | [Light](pa05a_qa_screenshots/r1-light-pill-3.png) | [Dark](pa05a_qa_screenshots/r1-dark-pill-3.png) |
| Source tooltip | [Light](pa05a_qa_screenshots/r1-light-tooltip-0.png) | [Dark](pa05a_qa_screenshots/r1-dark-tooltip-0.png) |
| Open File tooltip | [Light](pa05a_qa_screenshots/r1-light-tooltip-1.png) | [Dark](pa05a_qa_screenshots/r1-dark-tooltip-1.png) |
| Settings | [Light](pa05a_qa_screenshots/r1-light-settings.png) | [Dark](pa05a_qa_screenshots/r1-dark-settings.png) |

### Changed paths and rollback

- Index and engine changes are in `core/xuat_index.py` and `core/mtl_engine.py`.
- Request and UI changes are in `misora.py`, `ui/xuat_cache.py`, `ui/dialogs/mtl.py`, `ui/dialogs/xuat.py` and `ui/mixins/mtl_drawer.py`.
- The specification is `docs/specs/TIER2_BACKUP_CONTRACT.md`.
- Under `tests/`, the changed suites are `test_pa05a_headless_contract.py`, `test_pa05a_live_tk.py`, `test_bugfix_w2b_mtl_concurrency_drawer.py`, `test_p3_s11_mtl_threading.py`, `test_p3_s20_mtl_drawer_dialogue.py`, `test_p3_s21_mtl_drawer_all_script.py` and `test_stab_w1_10_batch_rawbytes_mock_deepcopy.py`. The isolated MAP-017 harness explicitly disables cache discovery for its provider and undo tests. The PA-05a tests exercise that same harness with discovery enabled.

Before commit, reverse only the R1 hunks in these 15 editor files against `df32d46e`. Preserve unrelated edits and the untracked editor walkthrough. For Reference, reverse this addition against `0cf7cc0` and remove only the linked R1 images if unchanged. After commit, revert the corresponding commits in reverse order.

---

## Earlier PA-05a evidence · 04e46c8b

The remainder records the original review. Its version, test counts, limitations and rollback apply to that earlier snapshot.

Reviewed 2026-12-14 on Windows 11 build 26100, Python 3.12.10, Tk 8.6, PowerShell. The editor working tree is on `codex/pa-05a-xuat-provenance` at `04e46c8b6f58e0712bec577249050f385821b808`, internal version `1.4.15.38`. [Issue #40, contract lock](https://github.com/ImaterialC/Misora-Editor/issues/40#issuecomment-7582739626) authorizes PA-05a. The editor changes are local, unstaged and unmerged. Publication covers only the walkthrough and eight captures in `Misora-Reference` on `main`.

## What changed

The MTL cache searches every enabled source across exact, normalized and tag-stripped matches. It preserves independent physical rows even if translations agree. Only a single distinct value allows automatic selection in Active Game, BackUp Translation, XUAT Cleanup Archive order. Existing sync and import rules still use the active-game index.

The backup reader accepts existing managed `JP=EN` text exports. Cleanup archives use their own block parser, with the physical `.xuat.old` line and header source label. The viewer opens a read-only window and verifies the indexed digest. No backup writer, JSON reader, Restore implementation, offline plugin or subprocess launcher was added. The Tier-2 document specifies future fail-closed matching, primary-save isolation and separation from session Undo.

The drawer and legacy dialogs prefer the registered Japanese key. A cue identifies fallback to current text. One paginated review supports individual choices and optional reuse for the identical registered key and candidate rows in this batch. Individual choices win regardless of pick order. Unresolved conflicts are skipped. Apply All checks the document, UID, batch, source revision and current text instead of substituting another box's result by text.

The live assistant class is `TranslatorAssistantDialog`. Single translation, Fetch All, Use, Apply and `BatchTranslateDialog` now validate the cache decision across modal events and queued replies. The UI thread reviews conflicts before batch mutation. Stale replies and choices are discarded. The scan discovers added and removed files and compares mtime in nanoseconds and byte size before hashing. Changes preserving both fields are outside this stat gate.

## Editor inventory

The 14 modified and 5 new paths below are relative to `D:\Misora-Editor`. The generated symbol index was left untouched.

| Path | State | Purpose |
|---|---|---|
| `.github/workflows/ci-headless.yml` | Modified | Register PA-05a in Step D with read-only contents permission. |
| `PROJECT_STATE.md` | Modified | Point to the approved slice and retain later freeze gates. |
| `core/mtl_engine.py` | Modified | Reject conflicts before choosing a translation or contacting a provider. |
| `core/xuat_index.py` | Modified | Separate provenance queries, archive parsing, source isolation, incremental scanning and review choices. |
| `docs/project/FEATURES.md` | Modified | Record PA-05a GO and remove the interim PA-04 pointer. |
| `docs/project/MILESTONES.md` | Modified | Attach the historical authorization to PA-04, the latest merged slice. |
| `docs/specs/TECHNICAL_SPEC.md` | Modified | Link cache behavior and the future sidecar contract. |
| `misora.py` | Modified | Own the refresh sequence, host publication, F8 and Apply All checks. |
| `tests/test_p3_s22_import_xuat.py` | Modified | Keep scalar, unique and escaped-result checks while explicitly rejecting ambiguous engine output. |
| `tests/test_pa04_headless_contract.py` | Modified | Check shipped authorization in Milestones and deferred client verification in Manual QA. |
| `ui/dialogs/mtl.py` | Modified | Close legacy translation and batch bypasses and keep worker inputs free of Tk access. |
| `ui/dialogs/options_modal.py` | Modified | Add source controls to the existing MTL category and release traces and tooltips. |
| `ui/dialogs/xuat.py` | Modified | Keep cleanup previews local and release Import controls on supersession. |
| `ui/mixins/mtl_drawer.py` | Modified | Route card and script actions through provenance review. |
| `PA-05a_Walkthrough.md` | New | Local copy of this verification record. |
| `docs/specs/TIER2_BACKUP_CONTRACT.md` | New | Versioned JSON schema and content anchors surviving repacks and ordinal changes, specification only. |
| `tests/test_pa05a_headless_contract.py` | New | 13 behavioral and governance checks, including stale legacy replies and overrides. |
| `tests/test_pa05a_live_tk.py` | New | Windows Tk interaction, PrintWindow capture and weak-reference teardown. |
| `ui/xuat_cache.py` | New | Share the pill, viewer, source review and UI validation across entry points. |

The older MTL regression still checks duplicate ordering and the legacy scalar lookup. The tagged greeting and its escaped newline and literal slash output are tested on the same unique source. The mixed index must now raise a conflict. A separate unique Kanji lookup remains successful. PA-04 retains PROJECT-LEAD-GO, T-09, PR #39 and the EXPERIMENTAL client gate. The governance checks also exclude both obsolete feature pointers and enforce the 15 KiB state limit. No PA-05a merge is claimed.

## Verification results

These are local runs against the working tree. The two rows are separate invocations and may overlap. Neither is a full repository run or a hosted CI result.

| Final run | Passed | Skipped | Failed | Errors |
|---|---:|---:|---:|---:|
| Step D, 34 registered suites including 13 PA-05a tests | 269 | 0 | 0 | 0 |
| Focused MTL, import, callback and live Tk runs together | 38 | 0 | 0 | 0 |

An earlier Step D run had 268 passes and one failure. On Windows, CRLF made the original and replacement fixtures both 18 bytes. A same-tick rewrite could therefore leave both stat fields unchanged. The test now fixes mtime, changes size, verifies the new value and retains the exact hash-call assertions. A separate same-size change advances mtime. The final run passed. A focused Ruff pass initially reported four undefined forward annotations for MisoraApp. A type-checking-only import resolves these without a runtime host import. Final focused lint and tracked diff whitespace checks passed.

The pre-run and post-run counts of `.pyc` files were **163 and 163**. Existing caches were preserved. The count was unchanged. A clean-checkout zero count remains unverified. `PROJECT_STATE.md` measured **4,779 bytes** against 15,360. AST comparisons of `resolve_xuat_text_roots` and `_clearable_xuat_sets` matched HEAD. The version file, legacy icon tree, sync and cleanup implementations had no diff.

**Index blocker.** Both generator commands exited 2. The clean-source guard lists seven modified indexed Python files and the new `ui/xuat_cache.py`. The editor must remain uncommitted under this delivery instruction. Regenerate against the eventual committed editor source and run the same check before claiming parity. No manual index edits were made.

### Verbatim PowerShell commands

Run from `D:\Misora-Editor`. Each test block ran in a separate shell. The bytecode count command in the last block also ran before verification.

#### Step D

```powershell
$env:PYTHONUTF8="1"
$taskSuites = @(Get-Content .github/workflows/ci-headless.yml | ForEach-Object { if ($_ -match '^\s+(tests\.test_\w+)') { $Matches[1] } })
$taskSuites.Count
python -B -W error::SyntaxWarning -m unittest -v @taskSuites *> "$env:TEMP\pa05a-stepd.log"
$resultCode=$LASTEXITCODE
Get-Content "$env:TEMP\pa05a-stepd.log" -Tail 16
exit $resultCode
```

#### Focused regressions and Windows Tk

```powershell
$env:PYTHONUTF8="1"
$env:PA05A_CAPTURE_DIR="D:\Temp\PA-05a-QA-review-04e46c8b"
python -B -W error::SyntaxWarning -m unittest -v tests.test_p3_s11_mtl_threading tests.test_p3_s22_import_xuat tests.test_stab_w1_10_batch_rawbytes_mock_deepcopy tests.test_mod_04_ui_dialogs_mtl_extract tests.test_bugfix_w2b_mtl_concurrency_drawer tests.test_stab_w0_03_timer_dialog_hygiene.TestMAP006XuatCallbackRace tests.test_pa05a_live_tk *> "$env:TEMP\pa05a-focused.log"
$resultCode=$LASTEXITCODE
Get-Content "$env:TEMP\pa05a-focused.log" -Tail 16
exit $resultCode
```

#### Host invariants, environment and contrast

```powershell
$env:PYTHONUTF8="1"
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
foreach ($pair in @("core/xuat_index.py resolve_xuat_text_roots","misora.py _clearable_xuat_sets")) {
    $file,$method = $pair.Split(" ")
    git show "HEAD:$file" | python -B -X utf8 -c "import ast,sys,pathlib; get=lambda s: next(ast.dump(n) for n in ast.walk(ast.parse(s)) if isinstance(n,ast.FunctionDef) and n.name==sys.argv[2]); assert get(sys.stdin.read())==get(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8-sig')); print(sys.argv[2], 'unchanged')" $file $method
}
python -B -c "import platform,tkinter; print(platform.platform(), platform.python_version(), tkinter.TkVersion)"
python -B -c "from ui.theme_utils import wcag_contrast_ratio as ratio; print([ratio('#F1F5F9', c) for c in ('#64748B','#627188')])"
```

#### Lint, generator, hygiene and inventory

```powershell
$env:PYTHONUTF8="1"
git diff --check 2>$null
"diff check $LASTEXITCODE"
git diff --exit-code HEAD -- __init__.py assets/icons core/xunity_sync.py core/xuat_cleanup.py
"unchanged $LASTEXITCODE"
rg -n '__version__ =' __init__.py
ruff check --no-cache --select F,E9 ui/dialogs/mtl.py core/xuat_index.py ui/xuat_cache.py tests/test_pa05a_live_tk.py tests/test_pa05a_headless_contract.py --output-format concise
"lint $LASTEXITCODE"
python -B -W error::SyntaxWarning tools/generate_symbol_index.py
"gen $LASTEXITCODE"
python -B -W error::SyntaxWarning tools/generate_symbol_index.py --check
"check $LASTEXITCODE"
(Get-ChildItem -Recurse -Force -File -Filter *.pyc | Measure-Object).Count
(Get-Item PROJECT_STATE.md).Length
git status --porcelain=v1 --untracked-files=all
```

## Reference evidence

The Reference change consists of `PA-05a_Walkthrough.md` and the eight files linked below in `pa05a_qa_screenshots/`. All eight originals from `D:\Temp\PA-05a-QA-04e46c8b` were visually reviewed and copied byte for byte with matching SHA-256 hashes. The expanded dialog test wrote fresh captures separately under `D:\Temp\PA-05a-QA-review-04e46c8b`.

**Display limitation.** Win32 GetDpiForWindow reported 96 DPI. Tk measured 120.1182 DPI with scaling set to 120/72. These are Win32 PrintWindow captures with Tk scaled to approximately 125%. Native Windows 125% display scaling remains unverified.

| Capture | Observation |
|---|---|
| [pill-0.png](pa05a_qa_screenshots/pill-0.png) | Green active filename `story_0000011.txt`. |
| [pill-1.png](pa05a_qa_screenshots/pill-1.png) | Blue Misora Backup. |
| [pill-2.png](pa05a_qa_screenshots/pill-2.png) | Amber XUAT Archive. |
| [pill-3.png](pa05a_qa_screenshots/pill-3.png) | Gray No match with Open File disabled. |
| [conflict.png](pa05a_qa_screenshots/conflict.png) | First of 20 conflicts, with independent source rows and group and individual actions. |
| [tooltip-0.png](pa05a_qa_screenshots/tooltip-0.png) | Pill tooltip with archive category, path, physical line 2 and header source `story.txt`. |
| [tooltip-1.png](pa05a_qa_screenshots/tooltip-1.png) | Open File tooltip for that same row. Identical image content is expected. |
| [settings.png](pa05a_qa_screenshots/settings.png) | Config selects MTL & XUAT Settings with XUAT Cache Source and all five categories. |

Neutral foreground `#627188` on `#F1F5F9` measures 4.5243:1. The original `#64748B` measured 4.3439:1. All four pairs clear 4.5:1. The live test checked two distinct tooltip objects, each configured for 350 ms, absent at the 250 ms probe and present after another 140 ms. It exercised the viewer, category trace teardown and modal grab restoration.

In the 24-box fixture the drawer applied 23 results. Nineteen repeated boxes received Morning, one override received Dawn, and the unmatched box stayed unchanged. Fetch All recovered Sky after an edit and rejected stale Use and Apply after a rebuild. The legacy batch reviewed 20 conflicts together and applied 23 translations. The test destroyed the app in a finally block, collected garbage outside the exercise function and asserted `weakref.ref(app)() is None` through the saved weak reference.

### Evidence copy and SHA-256 verification

```powershell
$ErrorActionPreference = "Stop"
$src = "D:\Temp\PA-05a-QA-04e46c8b"
$dest = "D:\Reference\Misora-Reference\pa05a_qa_screenshots"
$names = "conflict.png","pill-0.png","pill-1.png","pill-2.png","pill-3.png","settings.png","tooltip-0.png","tooltip-1.png"
if (!(Test-Path -LiteralPath $dest)) { New-Item -ItemType Directory -Path $dest | Out-Null }
foreach ($name in $names) {
    $source = Join-Path $src $name
    $target = Join-Path $dest $name
    if (!(Test-Path -LiteralPath $target)) { Copy-Item -LiteralPath $source -Destination $target }
    if ((Get-FileHash $source).Hash -ne (Get-FileHash $target).Hash) { throw $name }
    Write-Output "$name SHA256 OK"
}
```

## Rollback

- **Editor** — No editor commit, push or PR was made. Preserve any subsequent work first. Use the inventory to reverse only PA-05a hunks against `04e46c8b` and remove only the five new files if still owned solely by this slice. Keep pre-existing caches, user files and backups intact. If the slice later lands, revert its editor commit separately.
- **Reference** — On `main`, identify the commit titled “Document PA-05a XUAT verification and archive Windows Tk captures” with `git log --oneline -- PA-05a_Walkthrough.md`. Revert that specific commit and push the revert through the normal Reference workflow. This removes the nine published evidence files without altering the editor or the source captures.
