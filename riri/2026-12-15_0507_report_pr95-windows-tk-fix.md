# PR #95 Windows Tk fix verification report

## Metadata

- Timestamp: 2026-12-15 05:07 WIB / 2026-12-14 22:07 UTC
- Agent/Model: Codex / GPT-6
- Target Repo: ImaterialC/Riri-the-splitter
- Branch: feat/gui-v4.1-ci-mirror-workspace
- Base SHA: 831c3d87683a829404791e4dfbf9c84654531ae9
- Head SHA: 12a0fb4a9c2e89dd8680a378d9f17b3a28cd2b08
- Related Issue/PR: #92 / #95 (Draft)
- Status: BLOCKED

## Summary

- Replaced the `winfo isabove` test with bottom-to-top child stacking order.
- Bound InlineNotice wraplength updates to its container Configure event and accounted for action width and horizontal chrome.
- Pushed implementation commit `12a0fb4a9c2e89dd8680a378d9f17b3a28cd2b08` to the requested branch.
- PR CI has one failing Windows Python 3.10 job. Per the task mismatch rule, no follow-up implementation changes were made after that failure was discovered.

## Exact Files Touched

Implementation commit changes only:
- `src/riri_splitter/gui.py`
- `tests/test_riri_gui.py`

## Verification

- `py -3 -m compileall -q src/riri_splitter tests` — PASS (exit 0).
- `$env:PYTHONPATH = 'src'; py -3 -m unittest tests/test_riri_gui.py tests/test_startup_filesystem_safety.py -v` — PASS: 64 tests run, 59 passed, 0 failures, 0 errors, 5 skipped; completed in 14.773s.
- `git diff --check` — PASS (exit 0).
- `git diff --name-only` before commit — exactly `src/riri_splitter/gui.py` and `tests/test_riri_gui.py`.
- `py -3 -m unittest discover -s tests -v` — local run stopped after the PR CI mismatch was identified; no local full-suite result is claimed.
- GitHub Actions on the pushed head: 7/8 Python matrix jobs PASS; `python-tests (windows-latest, 3.10)` FAIL; `publish / publish` PASS. The failing job reports `Ran 597 tests in 204.986s`, `failures=1`, `skipped=13`.

Failing test and traceback:

```text
test_inline_notice_recomputes_text_width_when_actions_change_in_place
  tests/test_riri_gui.py, line 1586
    self.assertLess(action_width, no_action_width)
AssertionError: 643 not less than 643
```

## Blockers / Next Step

- The Windows Python 3.10 full-suite CI failure violates the task's mismatch rule. The pushed branch is blocked pending a follow-up fix to action-driven InlineNotice width recomputation and a passing Windows run.
- No interactive DPI scaling validation was run.
