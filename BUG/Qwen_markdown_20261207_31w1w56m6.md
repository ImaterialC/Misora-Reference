VERDICT: HOLD — FIXES NEEDED
(Hold is PROCEDURAL: required evidence unavailable in this review session — NOT a code-defect finding.)

# Pre-Audit Report — Issue #31: [PA-02 Charter] Split Execution Plan (PA-02a & PA-02b)

- Repository: ImaterialC/Misora-Editor
- Requested baseline: main@7381d12df0daa25cc6d9737675600c3921a655bb (1.4.15.38, PR #30 merged)
  — as stated in the audit request; NOT independently verified by this reviewer
- Mode: read-only pre-audit (no code changes proposed or made)
- Reviewer: GPT — independent technical reviewer
- Date: 2026-12-07

## 0. Nature of this HOLD — read first

This audit could not be executed. The review session has no repository access
(no checkout, no GitHub/API tooling) and no source exports were attached to the
request. None of the named artifacts were available for inspection: Issue #31
body, docs/specs/PACKAGE_A_PROPOSAL.md, docs/project/DECISIONS.md, misora.py,
core/logger.py, ui/mixins/panels.py, ui/mixins/all_script_view.py,
ui/mixins/side_drawer.py, ui/mixins/chrome.py, ui/pa01_layout.py, misora.bat,
or the 16 named test suites.

Consequences:
- No checklist point has been evaluated against actual code.
- Nothing in this report may be cited as a verified pass, finding, or defect.
- Under the project's sign-off gate, PA-02a must NOT proceed on this report.
- This report is superseded in full by a substantive pre-audit once the
  evidence pack (Section 3) is supplied at the pinned commit.

## 1. Checklist disposition (all six points, as stated in the request)

| # | Checklist point | Disposition |
|---|-----------------|-------------|
| 1 | Module boundaries outside misora.py; ui/legacy_seam.py / mock.patch.object seams | NOT EVALUATED — evidence unavailable |
| 2 | Tier 1 Raw Text snapshot lifecycle (open_file, reload, close/prune, Raw Apply, Box 0 / locked-box Restore + undo delta) | NOT EVALUATED — evidence unavailable |
| 3 | Adaptive Quick Edit visibility (Dialogue vs All Script) vs tests calling _switch_bottom_tab("quick_edit") | NOT EVALUATED — evidence unavailable |
| 4 | Debug Console (core/logger.py consumers, pop-out/re-dock, timer hygiene) + pyw (DEC-05) crash/startup safety | NOT EVALUATED — evidence unavailable |
| 5 | Right-Drawer Customize retirement (dead code / theme hooks / removal vs shim) + All Script + Dual pool / narrow width (PA-02b) | NOT EVALUATED — evidence unavailable |
| 6 | Authorized structural test-gate list (DEC-20 / DEC-24 triage notes) | NOT EVALUATED — evidence unavailable |

## 2. Scope observations derivable from the request itself (no code access needed)

These are gaps in the requested inspection set, not findings about the code:

- S1. ui/legacy_seam.py is central to checklist point 1 but is absent from the
  inspection list. It must be added to the pack.
- S2. Shared test infrastructure (conftest.py, Qt app/offscreen fixtures,
  helpers imported by the 16 suites) is not listed; seam and timer assertions
  cannot be judged without it.
- S3. DEC-05 pyw safety may involve more than misora.bat (e.g., a .pyw entry
  point or a pythonw invocation). The full launch chain must be included.
- S4. The PA-02a/PA-02b split boundary and acceptance criteria live in the
  Issue #31 body, which was not provided; the charter split itself cannot be
  validated without it.

## 3. Evidence pack required to unblock (pinned to 7381d12)

Preferred channel: the established splitter-pack workflow (SHA-256-verified
parts published to Misora-Reference) or equivalent full-file exports. Excerpts
are acceptable only if they contain the complete symbols/functions in scope.

A. Charter & decisions
   1. Issue #31 full body: all 6 checklist points, PA-02a/PA-02b split
      definition, acceptance criteria, authorized test-gate list.
   2. docs/specs/PACKAGE_A_PROPOSAL.md — full.
   3. docs/project/DECISIONS.md — at minimum DEC-05, DEC-20, DEC-24 in full,
      plus every decision cross-referenced by #31.

B. Source at the pinned commit
   4. misora.py — full (splitter parts + SHA-256 manifest if oversized).
   5. ui/legacy_seam.py — full (see S1).
   6. core/logger.py — full.
   7. ui/mixins/panels.py, ui/mixins/all_script_view.py,
      ui/mixins/side_drawer.py, ui/mixins/chrome.py — full.
   8. ui/pa01_layout.py — full.
   9. misora.bat plus any .pyw/pythonw launch path (see S3).

C. Tests
   10. All 16 suites in full: test_mod_07, test_mod_08, test_mod_10,
       test_s8b4, test_t04, test_v15_s02, test_v15_s04, test_v15_s10,
       test_v15_s11c, test_v15_s11e, test_p3_s13, test_p3_s14, test_p3_s23,
       test_stab_w0_02, test_stab_w0_03, test_stab_w2_03.
   11. conftest.py and shared fixtures/helpers (see S2).

D. Runtime baseline (strongly recommended)
   12. Full pytest output at the pinned commit: exact command, OS, Python
       version, Qt binding + version, offscreen flag — to separate
       pre-existing failures from PA-02-introduced risk.

## 4. Verification plan on receipt — planned checks, NOT findings

The items below are the questions this reviewer will test against the pack.
They assert nothing about the current code.

P1 — Boundaries & seams
- Map every symbol re-exported via ui/legacy_seam.py; confirm each
  mock.patch.object target used by the 16 suites still patches the object
  actually consumed at runtime (patch-where-used vs patch-where-defined).
- Check import direction and cycles across misora.py, ui/mixins/*, and
  ui/pa01_layout.py; confirm no residual duplicate definitions between the
  monolith and the extracted modules.

P2 — Raw Text snapshot lifecycle
- Trace ownership and invalidation of the Tier 1 snapshot across open_file,
  reload, close/prune, Raw Apply, and Box 0 / locked-box Restore; verify the
  undo delta restores text and snapshot coherently, and that prune actually
  releases memory on close.

P3 — Quick Edit adaptive visibility
- Enumerate every _switch_bottom_tab("quick_edit") call site in the suites;
  verify the Dialogue-vs-All-Script visibility rule cannot turn that call
  into a no-op or raise in All Script mode, and whether assertions check
  widget visibility or only tab index.

P4 — Debug Console & pyw
- Enumerate core/logger.py consumers; verify pop-out/re-dock reparenting
  preserves exactly one live sink (no duplicated or dropped lines) and that
  any timers are stopped on close/hide/reparent (no callbacks into deleted
  widgets).
- DEC-05: verify the pyw/pythonw path never depends on console stdout/stderr
  and that startup exceptions are captured (log/file) rather than silently
  lost.

P5 — Customize retirement & PA-02b pool
- Reference sweep for Customize remnants: theme hooks, settings keys, drawer
  tab indices, signal wiring, test references. Clean removal vs redirect shim
  must match the charter; any shim must be explicitly authorized, not
  accidental.
- All Script + Dual: verify virtualized pool sizing/recycling across mode
  switches and narrow widths (state bleed between recycled rows, min-width
  clipping, scroll-position restoration).

P6 — Test gates
- Reconcile the 16 suites against DEC-20/DEC-24 authorizations; flag any
  structural assertion changed without a triage note, and any
  authorized-to-change suite missing from the gate list.

## 5. Gate decision & next action

- PA-02a: HOLD (procedural — evidence unavailable). No implementation
  sign-off issued. No code defects asserted.
- PA-02b: not assessable in this session; same evidence dependency.
- Next action (Project Lead / Moderator Neon): supply the Section 3 pack at
  7381d12, or re-run this pre-audit in an environment with repository access.
  A full substantive pre-audit will then replace this report before any
  PA-02a implementation is authorized.

— End of procedural pre-audit report —