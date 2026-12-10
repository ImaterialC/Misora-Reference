# Paket 1: Packaging and README LF SHA Alignment — Progress

- **Timestamp:** 2026-12-11 03:02 WIB / 2026-12-10 20:02 UTC
- **Agent/Model:** Codex / GPT-6
- **Target repo:** `ImaterialC/Riri-the-splitter`
- **Branch:** `chore/packaging-readme-lf-sha-and-ci`
- **Base SHA:** `d9416639462becdfc20de4ba417e9a13b2dac721` (`v4.0.68`)
- **Head SHA:** `d9416639462becdfc20de4ba417e9a13b2dac721` (implementation not committed)
- **Related Issue/PR:** Issue #75 / PR not yet opened
- **Status:** `IN_PROGRESS`

## Summary

- Added the requested `pyproject.toml`, README hash/install updates, and stdlib regression tests.
- Regression execution exposed that `riri_splitter.cli` has no `main` callable even though Issue #75 requires `riri_splitter.cli:main` and a callable assertion.
- The user approved adding a minimal wrapper in `src/riri_splitter/cli.py`; this is the sole scope extension beyond the original three-file allowlist. It preserves the required entry-point target and delegates to `engine.main()`.

## Exact Files in Approved Scope

- `pyproject.toml` (new)
- `README.md` (edit)
- `tests/test_packaging_and_docs.py` (new)
- `src/riri_splitter/cli.py` (approved minimal wrapper edit; previously forbidden by the original allowlist)

## Verification So Far

- `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests` — passed (exit 0).
- `python -m unittest tests.test_packaging_and_docs -v` — 4 tests, 2 passed, 1 failure, 1 error. The docs assertion was due to checking for the exact `pip install -e .` wording and has since been fixed; the CLI callable error is the approved wrapper's purpose and is not yet re-run.
- `git diff --check` — passed (exit 0).
- Full suite and final verification remain pending until the wrapper is implemented.

## Blockers / Next Step

- No remaining scope blocker after the user's approval. Add the wrapper, run the required compile/full unittest/diff checks, then commit and push the feature branch and open a draft PR to `main`.
