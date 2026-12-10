# Paket 1: Packaging and README LF SHA Alignment — Verification Report

- **Timestamp:** 2026-12-11 03:18 WIB / 2026-12-10 20:18 UTC
- **Agent/Model:** Codex / GPT-6
- **Target repo:** `ImaterialC/Riri-the-splitter`
- **Branch:** `chore/packaging-readme-lf-sha-and-ci`
- **Base SHA:** `d9416639462becdfc20de4ba417e9a13b2dac721` (`v4.0.68`)
- **Head SHA:** `04d338434eafdbaebe02a0edefc59ba4e5856529`
- **Related Issue/PR:** Issue #75 / draft PR #84 — https://github.com/ImaterialC/Riri-the-splitter/pull/84
- **Status:** `READY_FOR_REVIEW`

## Summary

- Added PEP 621/setuptools metadata with zero runtime dependencies, dynamic version sourcing, and `riri` / `riri-gui` console scripts.
- Added `cli.main()` delegating to `engine.main()` because the requested `cli:main` entry point did not exist. The user explicitly approved this one-file extension beyond the initial three-file allowlist.
- Clarified default LF-normalized map digest prefixes, raw-byte fallback, 64-hex `--map-hashes`, and full-integrity manifests. Added concise editable-install instructions.
- Added stdlib-only metadata, source-layout, importability, and README regression tests with a Python 3.10 structural fallback.

## Exact Files Touched

- `pyproject.toml` (new)
- `README.md`
- `tests/test_packaging_and_docs.py` (new)
- `src/riri_splitter/cli.py` (user-approved scope extension)

## Verification

- `$env:PYTHONUTF8='1'; $env:PYTHONPATH='src'; python -m compileall -q src/riri_splitter tests` — passed, exit 0.
- `python -m unittest discover -s tests -v` with `PYTHONUTF8=1`, `PYTHONPATH=src`, and `LOCALAPPDATA` redirected to a new task-specific temp directory — 522 tests run, 43 skipped, 0 failures, 0 errors. `LOCALAPPDATA` was isolated because the sandbox denied inspection of the real user ledger directory.
- Initial unredirected full-suite run — 522 tests run, 43 skipped, 60 errors, all caused by permission errors inspecting `C:\Users\Cornelia\AppData\Local\RiriSplitter\ledgers`; the isolated rerun passed.
- `git diff --check` — passed, exit 0.
- GitHub Actions PR run #660 — 8/12 jobs passed (all Ubuntu and Windows jobs across Python 3.10, 3.12, 3.13, 3.15); 0 failures. The four `macos-latest` jobs remained queued at report time.

## Blockers / Next Step

Implementation is ready for review in draft PR #84. Keep the PR unmerged. Four macOS CI jobs were still queued at report time; check their eventual result before merge.
