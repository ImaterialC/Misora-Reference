# PR #79 macOS CI and audit fix plan

- Timestamp: 2026-12-10 12:23 Asia/Bangkok / 05:23 UTC
- Agent/model: Codex, GPT-6
- Target repo: `ImaterialC/Riri-the-splitter`
- Branch: `fix/p0-stability-macos-staging-recovery-ledger`
- Base SHA: `adb48a27f6c968a87f08c7cc90cc55f25541a5ca`
- Current head SHA: `b466c6a9f60c7d769cf1c68cda92d0dcb47a3d59`
- Related: Issue #78; PR #79
- Status: `PLANNING`

## Summary

- `gh run view 48478378619 --log-failed` was attempted, but GitHub CLI is not authenticated. Retrieved the failed job list and decoded logs using the connected GitHub integration instead.
- The macOS 3.10, 3.12, 3.13, and 3.15 jobs all fail on path validation rejecting `/var` as a symlink and/or non-directory. Log evidence also points to the macOS ancestor checks in `repo_inventory.py`.
- Apply the four verified macOS alias bypasses, update Trash ancestor validation, include the audit's crash rollback and stage reservation cleanup changes, and inspect remaining non-path macOS failures before editing. Add focused regressions within the Issue #78 scope; if an additional file is necessary because of the logs, name and justify it in the final report.

## Exact initial files to inspect / expected touched files

- `src/riri_splitter/repo_publish.py`
- `src/riri_splitter/repo_ledger.py`
- `src/riri_splitter/repo_doc_banner.py`
- `src/riri_splitter/trash.py`
- `src/riri_splitter/repo_inventory.py` (macOS CI logs show its path checks reject `/var`)
- `tests/test_repo_publish.py`
- `tests/test_repo_ledger.py`
- `tests/test_repo_doc_banner.py`
- `tests/test_trash.py`
- `tests/test_repo_inventory.py` (only if needed to verify the log-confirmed inventory fix)

## Verification

No code changes or tests have been run for this follow-up yet. The prior run's failed macOS logs are the source evidence; all four macOS Python jobs failed, while Ubuntu and Windows matrix jobs passed.

## Blockers / next step

`gh` authentication is unavailable. Proceed using the authenticated GitHub integration's run-job and log endpoints, then patch, run the requested full local verification, commit and push the feature branch without merging, and publish a final report for Lead Gemini.
