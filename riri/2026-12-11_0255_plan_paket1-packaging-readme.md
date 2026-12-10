# Paket 1: Packaging and README LF SHA Alignment — Plan

- **Timestamp:** 2026-12-11 02:55 WIB / 2026-12-10 19:55 UTC
- **Agent/Model:** Codex / GPT-6
- **Target repo:** `ImaterialC/Riri-the-splitter`
- **Branch:** `chore/packaging-readme-lf-sha-and-ci`
- **Base SHA:** `d9416639462becdfc20de4ba417e9a13b2dac721` (`v4.0.68`)
- **Head SHA:** `d9416639462becdfc20de4ba417e9a13b2dac721` (planning; no implementation commit)
- **Related Issue/PR:** Issue #75 / PR not yet opened
- **Status:** `PLANNING`

## Summary

- Add minimal PEP 621 packaging metadata with setuptools, a dynamic package version, and `riri` / `riri-gui` entry points.
- Correct the README's map-hash description and add a short editable-install note.
- Add stdlib-only regression tests with a Python 3.10 fallback and importable entry-point checks.
- Keep implementation changes to `pyproject.toml`, `README.md`, and `tests/test_packaging_and_docs.py` only. No runtime, workflow, or version-file edits.

## Exact Files Planned

- `pyproject.toml` (new)
- `README.md` (edit)
- `tests/test_packaging_and_docs.py` (new)

## Verification Plan

- `PYTHONUTF8=1 PYTHONPATH=src python -m compileall -q src/riri_splitter tests`
- `PYTHONUTF8=1 PYTHONPATH=src python -m unittest discover -s tests -v`
- `git diff --check`
- Record observed counts and CI state in the final report; no checks are claimed as run at planning time.

## Blockers / Next Step

- No implementation blockers identified. Proceed on the dedicated branch after publishing this plan. Open a draft PR to `main` after verification; do not merge.
