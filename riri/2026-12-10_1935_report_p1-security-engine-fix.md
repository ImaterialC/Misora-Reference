# Issue #80 Verification Report

## Metadata
- Timestamp: 2026-12-10 19:35 WIB / 12:35 UTC
- Agent/Model: Codex / GPT-6
- Target: ImaterialC/Riri-the-splitter
- Branch: fix/p1-security-gitignore-pii-engine
- Base SHA: 8e83450ffd4ebd3530bb13f70d81065c1a03277f
- Head SHA: 27e04e0f965eb4e5549b5e2701c0b50c3715c458
- Related Issue/PR: #80 / #81
- Status: READY_FOR_REVIEW
- PR: https://github.com/ImaterialC/Riri-the-splitter/pull/81 (draft; CI queued at report time)

## Summary
- Fallback .gitignore now respects excluded parent directories during negation and scans re-included directories correctly.
- Host PII filtering rejects absolute host-local paths with path boundaries and no longer flags common usernames in repository paths or neutral text.
- --purge-existing validates existing generated artifacts before staging and finalizes safe source transitions to kept; modified outputs stay preserved.
- make_partition emits indivisible over-budget atoms in their own byte-exact parts with diagnostics and enables bounded DP search from 2,048 atoms.
- Normal Mode ignored directory matching is casefolded. Writable rmtree uses onexc on Python 3.12+ and onerror on Python 3.10–3.11.
- repo_publish.py contains no shutil.rmtree call; its guarded recursive deletion path is already stdlib-only and does not use the deprecated callback.

## Exact Files Touched
- src/riri_splitter/engine.py
- src/riri_splitter/repo_handoff.py
- src/riri_splitter/repo_inventory.py
- tests/test_repo_handoff.py
- tests/test_repo_inventory.py
- tests/test_riri_engine.py

## Verification
- $env:PYTHONUTF8='1'; $env:PYTHONPATH='src'; python -m compileall -q src/riri_splitter tests — PASS.
- $env:PYTHONUTF8='1'; $env:PYTHONPATH='src'; python -m unittest discover -s tests -v, with LOCALAPPDATA set to a unique temporary directory — 507 tests ran, 43 skipped, 0 failures, 0 errors.
- git diff --check — PASS.
- Python version: 3.12.10. The py -3 launcher reported no installed Python, so the available python interpreter was used.
- PR Actions run: Riri Splitter checks, queued (run 48547124700).

## Blockers / Next Step
- No implementation blockers. PR #81 is open as a draft and is not merged. CI is queued for GitHub Actions review.