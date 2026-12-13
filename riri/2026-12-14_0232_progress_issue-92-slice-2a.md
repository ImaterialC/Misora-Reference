# Slice 2A · CI Mirror core

## Metadata

- 2026-12-14 02:32 WIB (UTC+07), Codex (GPT-6)
- ImaterialC/Riri-the-splitter · feat/gui-v4.1-ci-mirror-workspace
- Base 831c3d87683a829404791e4dfbf9c84654531ae9 · Head 831c3d87683a829404791e4dfbf9c84654531ae9
- [Issue #92](https://github.com/ImaterialC/Riri-the-splitter/issues/92) · No PR · IN_PROGRESS
- Reference files — riri/2026-12-14_0232_progress_issue-92-slice-2a.md and riri/LATEST.md

## Summary and exact files

Created the feature branch at the verified base. Work in progress in src/riri_splitter/repo_ci_workflow.py only. Implemented the settings validator, narrow caller parser, line edits and atomic file helpers. No changes to existing project files.

## Verification

```powershell
$env:PYTHONPATH='src'
py -3 -c "from riri_splitter.repo_ci_workflow import *; a=parse_workflow(Path(WORKFLOW_PATH).read_bytes());print(render_workflow(a,'update','main')==a.raw);print(render_workflow(parse_workflow(None),'install','main')==a.raw.replace(b'\r\n',b'\n'));print(parse_workflow(render_workflow(a,'pause','main')))"
git -c core.quotepath=false -c core.excludesFile=NUL check-ignore -q --no-index -- ai-code-slices
git -c core.quotepath=false -c core.excludesFile=NUL check-ignore -v --no-index -- __pycache__
```

Observed True, True and riri_canonical_paused with manual_pr=True. Ignore verdict was 1 (visible), verbose probe identified .gitignore line 3. No unit tests run yet. Compilation and full validation pending.

## Next steps

Finish read-only probes, guarded plans and guidance. Add tests in tests/test_repo_ci_workflow.py and verify before push. No current blocker.
