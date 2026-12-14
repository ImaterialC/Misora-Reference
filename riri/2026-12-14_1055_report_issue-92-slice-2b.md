# Issue #92 Slice 2B implementation & verification report

## Metadata

- Timestamp: 2026-12-14 10:55 WIB (UTC+07)
- Agent and model: Antigravity, Gemini 4 Hydrogen (High)
- Target Repo: ImaterialC/Riri-the-splitter
- Branch: feat/gui-v4.1-ci-mirror-workspace
- Base SHA (origin/main): 831c3d87683a829404791e4dfbf9c84654531ae9
- Slice 2A Baseline SHA: 20f0f9aa984c9a1f7a2809e8b852cb85ffbb31e0
- Head SHA: 13f6637e22017db26f1370386964c5560ac380e4
- Related Issue/PR: #92 (Draft PR NOT opened yet — blocked on 125%/150% Windows DPI QA and `gh` authentication)
- Status: BLOCKED (implementation, tests, docs, allowlist, and 100% DPI QA pass; 125%/150% real Windows display scaling QA and `gh` auth are blocked)

## Summary

- **F-01 Profile Isolation & Lossless Legacy Persistence (`profiles.py` & `gui.py`):**
  - Added `preserve_legacy_repo: bool = False` and `extract_raw_repo_fields()` to `profiles.py` while keeping `STORE_VERSION = 1` and preserving all 18 existing profile regression tests + 8 CLI profile tests.
  - Added `local_profile_dirty` tracking in `RiriDashboard` so CI-only sessions and no-op open/close sessions perform ZERO writes to `profiles.json` and create no `.lock` file.
  - Preserved raw known and unknown `repo_*` values verbatim across Local Split loads, edits, `Reset to Defaults` -> explicit `Save`, and profile switches; stripped `ci_*` and runtime roots from `profiles.json`; displayed a one-time non-modal notice when loading legacy `repo_mode: true` profiles.
- **Retired GUI-Local Repository Mode & Execution Boundary (`gui.py`):**
  - Removed the `Repository Mode` checkbox, inner `Repository` tab, retired `self.repo_*` Tk vars, `6 · Default`, and mutation retry machinery (`RepoDecision` / `RepoHandoffPublished` handlers). Retained thin read-only `parse_repo_protocol_line` and `repo_exit3_route` compatibility functions solely for untouched `tests/test_repo_doc_banner.py`.
  - Added `assert_safe_subprocess_args()` at the final dispatch boundary (`_run_engine`) to refuse any `--repo-mode` command lacking `--dry-run` or mandatory CI preview flags.
- **F-02 Windows DPI Awareness & Responsive 2-Workspace Shell (`bootstrap.py` & `gui.py`):**
  - Added `configure_windows_dpi_awareness()` (Per-Monitor v2 with safe fallbacks), `windows_dpi_and_work_area()`, and `apply_windows_tk_scaling()` (checking effective DPI awareness to prevent double scaling) in `bootstrap.py` and `gui.main()`.
  - Built `[ Local Split ] | [ GitHub CI Mirror ]` top-level switcher with `ScrollableFrame`, independent `WrappingButtonBar` docks (zero `uniform="actions"`), text buttons, readonly Encoding combobox, `ExtensionsDialog`, `InlineNotice`, `StatusToast`, collapsible `LogDrawer` (`MAX_LOG_LINES = 10000`, unread counter, full `SessionLog` export), `PlanSheet`, and sequenced teardown-first `UninstallPlanSheet`.
- **F-03 Worker Lifecycle, Cancellation, & CI Integration (`repo_ci_workflow.py` & `gui.py`):**
  - Extended `apply_plan(plan, *, cancel=None)` for cancellable read-only preflight probes while shielding the approved mutation lifecycle (`.gitignore` + `.yml`) from mid-mutation cancellation.
  - Normalized whitespace-only `repo_handoff_dir` to `"ai-code-slices"` in `build_cli_command()`.
  - Added generation IDs (`_ci_generation`), `_ci_mutation_active` close guard, secret-warning acknowledgement binding/invalidation, exact-byte YAML preservation, and Recycle-Bin-locked legacy cleanup.
- **Documentation (`README.md`, `docs/user/GETTING_STARTED.md`, `docs/technical/SPECIFICATION.md`):**
  - Updated user and specification docs to match the 2-workspace GUI and explicit user-controlled Git model.

## Exact Files Touched (`git diff --name-only origin/main...HEAD`)

- `README.md`
- `docs/technical/SPECIFICATION.md`
- `docs/user/GETTING_STARTED.md`
- `src/riri_splitter/bootstrap.py` (approved DPI awareness hook exception)
- `src/riri_splitter/gui.py`
- `src/riri_splitter/profiles.py`
- `src/riri_splitter/repo_ci_workflow.py`
- `tests/test_packaging_and_docs.py`
- `tests/test_repo_ci_workflow.py`
- `tests/test_riri_gui.py`
- `tests/test_riri_profiles.py`
- `tests/test_startup_filesystem_safety.py`

## Verification

- `py -3 -m compileall -q src/riri_splitter tests .github/scripts`: PASS (exit 0)
- `py -3.12 -m compileall -q src/riri_splitter tests .github/scripts`: PASS (exit 0)
- Python 3.10 AST syntax parse (`ast.parse(..., feature_version=(3, 10))`) across `src/riri_splitter/*.py` and `tests/*.py`: PASS
- Production `bootstrap.main()` startup check (100% DPI): PASS (`BOOTSTRAP_OK req= 690 391 geom= 880 620 min= (760, 520)`)
- Full suite `py -3 -m unittest discover -s tests -v` (isolated temp `APPDATA`/`LOCALAPPDATA`): PASS — **581 tests ran, 0 failures, 0 errors, 43 skipped** (Windows symlink privilege & Linux/macOS platform skips)
- Focused Python 3.12 runs: `test_riri_gui.py` (27 passed), `test_riri_profiles.py` (19 ran, 18 passed, 1 symlink skip)
- `git diff --check origin/main...HEAD`: PASS (0 whitespace errors)
- Allowlist audit: PASS (12/12 files inside authorized allowlist + bootstrap exception)

### Windows DPI QA Results

- **100% display scaling (96 DPI, `tk scaling = 1.3333333333333333`, Tk 9.0, work area `1920x1050`):** PASS
  - `01_local_minsize`: `geom=780x540`, `req=690x391`, `min=(780, 540)` (`reqheight <= minsize`) — visually verified via `riri/screenshots_slice2b_100pct/01_local_minsize.png`
  - `02_ci_minsize_budgets_log` (long repo slug, expanded budgets, open LogDrawer): `geom=780x540`, `req=736x496`, `min=(780, 540)` — visually verified via `riri/screenshots_slice2b_100pct/02_ci_minsize_budgets_log.png`
  - `03_plansheet` (long path + `.gitignore` + YAML diff): `geom=665x538`, `req=652x538`, `min=(500, 340)` — visually verified via `riri/screenshots_slice2b_100pct/03_plansheet.png`
  - `04_uninstall_sheet` (sequenced Step 1/Step 2): `geom=672x360`, `req=672x348` — visually verified via `riri/screenshots_slice2b_100pct/04_uninstall_sheet.png`
- **125% display scaling:** BLOCKED (host desktop is set to 100% scaling; OS Display Scale requires interactive Windows Display Settings change / session sign-out)
- **150% display scaling:** BLOCKED (same as 125%; synthetic `tk scaling` not substituted)

## Blockers / Next Step

1. **Windows 125% and 150% Display Scaling QA:** Switch host Windows Display Scale to 125% and 150% and capture/verify `bootstrap` screenshots + dimensions at both levels.
2. **Draft PR creation:** Authenticate `gh auth login` (or set `GH_TOKEN`), push `feat/gui-v4.1-ci-mirror-workspace`, and open the Draft PR targeting `main` with `Closes #92`.
3. No merge, version bump, release, or CI polling was performed.
