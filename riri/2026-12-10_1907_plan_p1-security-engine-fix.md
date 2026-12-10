# Issue #80 Implementation Plan

## Metadata
- Timestamp: 2026-12-10 19:07 WIB / 12:07 UTC
- Agent/Model: Codex / GPT-6
- Target: ImaterialC/Riri-the-splitter
- Branch: fix/p1-security-gitignore-pii-engine (to be created from origin/main)
- Base SHA: 8e83450ffd4ebd3530bb13f70d81065c1a03277f (v4.0.66)
- Head SHA: 8e83450ffd4ebd3530bb13f70d81065c1a03277f (planning baseline)
- Related Issue/PR: #80 / no PR yet
- Status: PLANNING

## Summary
- Correct fallback .gitignore parent-directory and negation traversal semantics while retaining fail-closed parsing and independent visibility checks.
- Restrict host-PII rejection to actual host-local absolute paths, preserving detection of genuine path leaks.
- Fix Normal Mode --purge-existing cleanup when a source transitions to kept; preserve modified output fail-closed.
- Make make_partition emit oversized indivisible atoms losslessly and bound DP lookahead for large atom counts.
- Casefold ignored directory names and use Python-version-compatible rmtree callbacks.

## Exact Files Planned
- src/riri_splitter/repo_inventory.py
- src/riri_splitter/repo_handoff.py
- src/riri_splitter/engine.py
- src/riri_splitter/repo_publish.py
- tests/test_repo_inventory.py
- tests/test_repo_handoff.py
- tests/test_riri_engine.py
- tests/test_repo_publish.py

## Baseline and Verification
- Live baseline requested by Issue: 8e83450f, v4.0.66; local HEAD and origin/main resolve to that SHA.
- Open PR search: none found.
- Base CI lookup: no status checks and no push workflow runs returned for the base SHA.
- Tests: not run at planning stage. Planned commands: PYTHONUTF8=1 PYTHONPATH=src py -3 -m compileall -q src/riri_splitter tests; PYTHONUTF8=1 PYTHONPATH=src py -3 -m unittest discover -s tests -v; git diff --check.

## Next Step
Create the requested feature branch from origin/main, implement focused regressions within the allowlist, run the full verification commands, and open a draft PR without merging.