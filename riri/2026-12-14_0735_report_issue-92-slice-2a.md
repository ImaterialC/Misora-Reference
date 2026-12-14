# Issue #92 Slice 2A verification report

## Metadata

- Timestamp: 2026-12-14 07:35 WIB (UTC+07).
- Agent and model: Codex, GPT-6.1-terra.
- Repository: ImaterialC/Riri-the-splitter.
- Branch: feat/gui-v4.1-ci-mirror-workspace.
- Base SHA: 831c3d87683a829404791e4dfbf9c84654531ae9.
- Head SHA: 20f0f9aa984c9a1f7a2809e8b852cb85ffbb31e0.
- Issue: #92. PR: none, per Slice 2A scope.
- Status: READY_FOR_REVIEW for Slice 2A. Slice 2B integration remains pending.

## Summary

- Added the GUI-independent v1.1/v1.2 caller parser, validated settings, line-range previews and atomic application, read-only Git probes, ignore provenance, safe guidance and isolated MRU persistence.
- Preserved manual PR teardown when disabling automatic PR triggers. Enabling PR mirrors on an unknown SHA requires explicitly switching to the bundled v4.0.74 pin.
- Remote feature branch matches the head SHA. No PR was opened. GitHub returned no push workflow runs for this branch. Its tests workflow only targets main, v4/** and pull requests.

## Exact Riri files changed

- src/riri_splitter/repo_ci_workflow.py
- tests/test_repo_ci_workflow.py

Reference report files: riri/2026-12-14_0735_report_issue-92-slice-2a.md and riri/LATEST.md.

## Verification

Commands run in PowerShell from D:\Riri-the-Splitter:

```powershell
$env:PYTHONPATH = "src"
py -3 -m compileall -q src/riri_splitter tests
py -3 -m compileall -q src/riri_splitter tests .github/scripts
py -3 -m unittest discover -s tests -p test_repo_ci_workflow.py -v
py -3.12 -m unittest discover -s tests -p test_repo_ci_workflow.py -v
py -3 -m unittest discover -s tests -v
git diff --cached --check
git diff --check
git diff --name-only origin/main...HEAD
git ls-remote origin refs/heads/feat/gui-v4.1-ci-mirror-workspace
```

Both compile commands passed. The focused suites ran 37 tests each, with 36 passed, zero failures, zero errors and one skip per run. The final full suite ran 599 tests with 555 passed, zero failures, zero errors and 44 skips. Full discovery ran with LOCALAPPDATA set to a fresh temporary directory to isolate test ledger state. An earlier full run before the final preview flag guard produced the same 599/555/44 result.

Windows lacks symlink creation privilege. The new real-symlink test was skipped. Hardlink and simulated reparse tests passed, and a separate manual check using a real Windows directory junction passed. Other full-suite skips include platform and symlink availability skips. Python 3.10 was unavailable locally. Python 3.10 grammar parsing passed under Python 3.12, while the focused suite ran under Python 3.12 and the default Python 3.15.

The real CLI preview smoke check returned exit 0, emitted RepositoryPlan and confirmed no files were written. Both diff checks passed. The changed-file list contained exactly the two allowed files and the pushed SHA matched the local head.

## Remaining work

Slice 2B must integrate the API into gui.py and profiles.py and complete its GUI and desktop verification. No PR or 12-job PR CI matrix is available yet. The local suite did not exercise real symlink creation.
