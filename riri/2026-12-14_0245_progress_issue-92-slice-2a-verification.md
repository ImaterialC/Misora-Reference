# Slice 2A · CI Mirror core

## Metadata

- 2026-12-14 02:45 WIB (UTC+07), Codex (GPT-6)
- ImaterialC/Riri-the-splitter · feat/gui-v4.1-ci-mirror-workspace
- Base 831c3d87683a829404791e4dfbf9c84654531ae9 · Head 831c3d87683a829404791e4dfbf9c84654531ae9
- [Issue #92](https://github.com/ImaterialC/Riri-the-splitter/issues/92) · No PR · IN_PROGRESS
- Reference files — riri/2026-12-14_0245_progress_issue-92-slice-2a-verification.md and riri/LATEST.md

## Summary and exact files

Implemented and staged only src/riri_splitter/repo_ci_workflow.py and tests/test_repo_ci_workflow.py. No Riri commit yet. The approved pin and teardown policies are covered. A live repository probe exposed a false duplicate match for the reusable definition. The correction and regression fixture are in place.

## Verification

```powershell
$env:PYTHONPATH = "src"
py -3 -m compileall -q src/riri_splitter tests
py -3 -m compileall -q src/riri_splitter tests .github/scripts
py -3 -m unittest discover -s tests -p test_repo_ci_workflow.py -v
py -3.12 -m unittest discover -s tests -p test_repo_ci_workflow.py -v
git diff --cached --name-only
git diff --cached --check
git diff --check
```

Both compile commands succeeded. Both focused suites ran 37 tests each with 36 passed, 0 failures, 0 errors and 1 skipped per run (Windows lacks symlink creation privilege). The first staged whitespace check found a blank line at EOF in each file. Both checks now pass. Only the two allowed files are staged. Python 3.10 syntax was checked with the Python 3.12 AST parser.

Additional Windows junction and live dry-run checks succeeded. The CLI emitted RepositoryPlan and confirmed there were no writes.

```powershell
$ErrorActionPreference='Stop'
$env:PYTHONPATH="src"
$temp = Join-Path ([IO.Path]::GetTempPath()) ("riri-ci-guard-" + [guid]::NewGuid().ToString("N"))
$folder = Join-Path $temp "outside"
$link = Join-Path $temp ".github"
New-Item -ItemType Directory -Path $folder | Out-Null
try {
  New-Item -ItemType Junction -Path $link -Target $folder | Out-Null
  py -3 -c "from riri_splitter.repo_ci_workflow import _read, WORKFLOW_PATH, WorkflowError; from pathlib import Path; import sys
try:
    _read(Path(sys.argv[1]) / WORKFLOW_PATH)
except WorkflowError as exc:
    assert 'Unsafe directory' in str(exc)
    print('PASS: refused real Windows parent junction')
else:
    raise RuntimeError('Unsafe junction accepted')" $temp
  if ($LASTEXITCODE) {throw "Junction check failed"}
} finally {
  if ((Get-Item -LiteralPath $link -ErrorAction SilentlyContinue).LinkType -eq 'Junction') { Remove-Item -LiteralPath $link }
  [IO.Directory]::Delete($folder)
  [IO.Directory]::Delete($temp)
}
$env:PYTHONPATH="src"
py -3 -c "import subprocess, sys; from pathlib import Path; from riri_splitter.repo_ci_workflow import build_ci_preview_argv, CISettings; a=build_ci_preview_argv(Path.cwd(), CISettings(max_bytes=50000)); assert '--dry-run' in a; r=subprocess.run([sys.executable,'-m','riri_splitter.cli',*a],capture_output=True,timeout=90); print(r.returncode, b'RepositoryPlan: ' in r.stdout, b'no files were written' in r.stdout); assert r.returncode==0 and b'RepositoryPlan: ' in r.stdout and b'no files were written' in r.stdout"
if ($LASTEXITCODE) {throw "Dry run failed"}
git status --short
```

## Next steps

Full suite still running. Wait for the final results before pushing the feature branch. No PR.
