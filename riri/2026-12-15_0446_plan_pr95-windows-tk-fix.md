# PR #95 Windows Tk test fix plan

## Metadata

- Timestamp: 2026-12-15 04:46 WIB / 2026-12-14 21:46 UTC
- Agent/Model: Codex / GPT-6
- Target Repo: ImaterialC/Riri-the-splitter
- Branch: feat/gui-v4.1-ci-mirror-workspace
- Base SHA: 831c3d87683a829404791e4dfbf9c84654531ae9
- Head SHA: 20f651cc0e354c4769a71f971a6cb4d49c78ca7d
- Related Issue/PR: #92 / #95 (Draft)
- Status: PLANNING

## Summary

- Replace the platform-specific `winfo isabove` check in the visibility regression test with Tk sibling stacking order from `bar.winfo_children()`.
- Bind `InlineNotice` wraplength updates to the container Configure event and compute available label width after visible action buttons and exact horizontal chrome.
- Keep implementation changes limited to `src/riri_splitter/gui.py` and `tests/test_riri_gui.py`.
- Live PR CI at the baseline head: Ubuntu Python 3.10/3.12/3.13/3.15 and publish succeeded; Windows Python 3.10/3.12/3.13/3.15 jobs were cancelled.

## Exact Files Touched

Planned in target repo:
- `src/riri_splitter/gui.py`
- `tests/test_riri_gui.py`

## Verification

Planned commands:
- `py -3 -m compileall -q src/riri_splitter tests`
- `PYTHONPATH=src py -3 -m unittest tests/test_riri_gui.py tests/test_startup_filesystem_safety.py -v`
- `git diff --check`
- Confirm `git diff --name-only` lists only the two target files.

No local verification has run yet.

## Blockers / Next Step

- Inspect the InlineNotice container, label, and action horizontal chrome, apply the two scoped edits, and run the requested Windows checks.
- Stop before commit or push if a test fails, oscillates, or hangs; report the traceback or hanging test name.
