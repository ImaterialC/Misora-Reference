VERDICT: HOLD — FIXES NEEDED

HOLD CLASS: EVIDENCE-BLOCKED — AUDIT NOT PERFORMED.
This is NOT a finding of defects in the PA-02 charter, the split plan, or the code.
The "fixes needed" are fixes to the AUDIT INPUTS, not to the implementation.

====================================================================
PRE-AUDIT REPORT — ISSUE #31 (PA-02 CHARTER: PA-02a & PA-02b)
====================================================================
Reviewer      : ChatGPT (independent technical reviewer / auditor role)
Mode          : Read-only pre-audit (no writes, no execution)
Target        : ImaterialC/Misora-Editor @ main
Commit        : 7381d12df0daa25cc6d9737675600c3921a655bb
Version       : 1.4.15.38 (post-merge PR #30)
Date          : 2026-12-07
Requested by  : Project Lead (Cornelia) via Moderator Neon

--------------------------------------------------------------------
0. INTEGRITY DECLARATION (READ FIRST)
--------------------------------------------------------------------
0.1 In this session the reviewer had NO repository access: no GitHub
    read, no filesystem, no shell, no test runner. Issue #31, its
    comments, and every file listed in the request were NOT opened.
0.2 Therefore this report contains ZERO empirical findings. No claim
    is made about the actual contents of misora.py, core/logger.py,
    ui/legacy_seam.py, the mixins, ui/pa01_layout.py, misora.bat, or
    any of the 16 named test suites. No line numbers, symbol names,
    pass/fail results, or code quotations are asserted.
0.3 Sections 3–5 below are ACCEPTANCE CRITERIA and UNVERIFIED RISK
    HYPOTHESES derived solely from the checklist text supplied in the
    request. They are a review plan, not review results. Moderator
    Neon must relay them as such; they must not be pasted into Issue
    #31 as "audit findings".
0.4 A READY verdict cannot be issued from a checklist alone. Under the
    project workflow (Gemini drafts -> reviewer audits -> Project Lead
    explicit approval -> Antigravity implements), an unperformed audit
    defaults to HOLD. Signing off here would be a fabricated gate.
0.5 Formatting note: the requested verdict token arrived malformed
    ("HOLD — FIXES NEEDED`.XES NEEDED`"). The canonical token
    "VERDICT: HOLD — FIXES NEEDED" is used above.

--------------------------------------------------------------------
1. BLOCKERS — WHAT MUST BE SUPPLIED TO UNBLOCK
--------------------------------------------------------------------
B1  Issue #31 full body + all comments, verbatim, including the PA-02a
    / PA-02b scope split and the 6 checklist points as written.
B2  docs/specs/PACKAGE_A_PROPOSAL.md — full text, or at minimum every
    section governing module boundaries, Tier 1 Raw Text, bottom-tab
    adaptivity, Debug Console, and Right-Drawer retirement.
B3  docs/project/DECISIONS.md — full DEC-05, DEC-20, DEC-24 entries
    (rationale + scope, not just titles), plus any DEC that PA-02
    supersedes or amends.
B4  Source at the pinned commit: misora.py, ui/legacy_seam.py,
    core/logger.py, ui/mixins/panels.py, ui/mixins/all_script_view.py,
    ui/mixins/side_drawer.py, ui/mixins/chrome.py, ui/pa01_layout.py,
    misora.bat.
B5  Full text (not excerpts) of: test_mod_07, test_mod_08, test_mod_10,
    test_s8b4, test_t04, test_v15_s02, test_v15_s04, test_v15_s10,
    test_v15_s11c, test_v15_s11e, test_p3_s13, test_p3_s14, test_p3_s13,
    test_p3_s23, test_stab_w0_02, test_stab_w0_03, test_stab_w2_03.
B6  Baseline test run log at 7381d12 for exactly those suites (green
    baseline is a precondition for attributing any later failure).
B7  Confirmation of the GUI toolkit + Python version and whether the
    test suites run headless, since several criteria in §3 depend on
    widget-destruction and timer semantics.

DELIVERY / TOKEN BUDGET
  misora.py plus 16 suites will not fit one message. Recommended:
  Riri-the-splitter structure-aware packs with SHA-256 manifest, each
  part header pinned to 7381d12 so the audit is bound to one tree.
  Batch order: (A) B1+B2+B3  (B) B4 core: misora.py, legacy_seam,
  logger  (C) B4 UI mixins + pa01_layout + misora.bat  (D) B5 in three
  sub-batches  (E) B6+B7.
  Partial delivery yields partial criteria evaluation only; the
  verdict stays HOLD until all six points have evidence.

--------------------------------------------------------------------
2. SCOPE OF THE EVENTUAL AUDIT
--------------------------------------------------------------------
All 6 checklist points, read-only, at the pinned commit. Structural
 judgement on whether the PA-02a / PA-02b cut is itself sound is in
 scope and is currently UNASSESSED. No release/version sign-off is
 implied by any future READY verdict; that remains an explicit
 Project Lead action.

--------------------------------------------------------------------
3. ACCEPTANCE CRITERIA PER CHECKLIST POINT (TO BE VERIFIED)
--------------------------------------------------------------------
CP1 — MODULE BOUNDARIES / SEAMS
  A1 Symbol-level move table required: symbol -> current owner ->
     PA-02a destination -> public/private -> re-export path.
  A2 ui/legacy_seam.py remains the single compatibility surface; no
     second ad-hoc shim, no new import cycle (extracted module must
     not import misora.py at module scope).
  A3 Every mock.patch.object / patch("misora.X") call site in the 16
     suites must still resolve post-move. Required triage column:
     "still valid via seam" | "target must change" | "test authorized
     to change under CP6".
  A4 Import-time binding hazard: `from mod import name` snapshots the
     reference; patching the new source module will NOT affect an
     already-bound alias. Each affected call site needs an explicit
     decision, not a blanket "seam handles it".
  A5 No behavioural change smuggled into a "pure move" commit; moves
     and edits must be separable in the diff.

CP2 — TIER 1 RAW TEXT SNAPSHOT LIFECYCLE
  A6 One declared source of truth + exact snapshot key (file, box
     index, script id, session?) documented in the charter.
  A7 Event x state table covering, at minimum: open_file (cold, and
     re-open of the already-open file), reload (manual + external
     change), close/prune, Raw Apply, Box 0 special case, locked-box
     Restore, and undo/redo delta application.
  A8 Dirty-flag semantics defined for each transition; snapshot
     invalidation vs rebase on Raw Apply must be explicit.
  A9 Dangling-snapshot check: prune must not drop a snapshot still
     referenced by the undo stack; undo must not resurrect a snapshot
     for a closed/pruned file.
  A10 Locked-box Restore must not silently bypass the lock or leak an
      editable snapshot; Box 0 must have a stated reason for being
      special, not an implicit branch.
  A11 Coverage map: each transition -> covering test ID, with gaps
      listed as required new tests (new tests need CP6 authorization).

CP3 — ADAPTIVE QUICK EDIT VISIBILITY
  A12 Contract decision required: is _switch_bottom_tab("quick_edit")
      still legal when Quick Edit is hidden in All Script mode?
      "Hidden" must not mean "unaddressable" unless every existing
      caller is on the authorized-change list.
  A13 Enumerate every existing call site in the 16 suites and classify
      it: unaffected / needs mode precondition / authorized rewrite.
  A14 Fallback behaviour when the active tab becomes hidden on a
      Dialogue <-> All Script switch; persisted last-tab restore must
      not restore an invisible tab.
  A15 No ordinal/tab-index assumptions; shortcuts and focus paths must
      respect the same visibility rule as the tab bar.

CP4 — DEBUG CONSOLE + pyw (DEC-05)
  A16 Full consumer inventory of core.logger (importers, handler
      registrations, widget sinks) before any relocation.
  A17 Pop-out / Re-dock invariants: single instance; no duplicate
      handler registration (double-emitted lines); no retained
      reference to a destroyed widget; no write into a torn-down sink.
  A18 Timer hygiene: every timer/poll started by the console must be
      cancelled on pop-out, re-dock, panel close, and file close; stop
      must be idempotent; zero orphan timers after a full cycle.
  A19 pyw path: under a windowed launcher stdout/stderr may be absent.
      Any unguarded print/flush/stream-handler write is a startup
      crash candidate. Require an explicit guard or a null-safe sink.
  A20 Startup ordering: logger must be usable before the UI exists,
      and an early exception must land somewhere observable (file or
      dialog) since there is no console. Verify what misora.bat
      actually launches and how failures surface under DEC-05.
  A21 Any subprocess spawn must be checked for console-window
      suppression consistency with DEC-05.

CP5 — CUSTOMIZE RETIREMENT + ALL SCRIPT / DUAL (PA-02b)
  A22 Retirement must be total: widget, menu entry, shortcut, config
      key, persisted-settings migration, theme hook, doc string, and
      test reference. A repo-wide search term list is required in the
      charter so "zero dead code" is provable, not asserted.
  A23 Clean removal vs redirect shim is a binary decision with an
      owner. If a shim survives, it needs an expiry milestone and a
      test; an unowned permanent shim is a HOLD condition.
  A24 Theme application must not iterate over retired widgets; guards
      added purely to silence a dead hook count as stale-hook debt.
  A25 Virtualized pool (PA-02b): recycled rows must fully reset
      per-row state (selection, dirty/lock highlight, wrap, cached
      height); Dual mode must not share one pool across two views.
  A26 Narrow-width behaviour: clipping/elision rule, variable row
      height invalidation on resize, scrollbar/filter stability, and
      selection-index stability across recycling.
  A27 A stated performance budget and a measurement method, otherwise
      "virtualization improved things" is unfalsifiable.

CP6 — AUTHORIZED STRUCTURAL TEST-GATE LIST
  A28 An explicit, enumerated list of test IDs permitted to change,
      each tagged: seam-target rename only | behaviour change
      authorized by DEC-20/DEC-24 | new test.
  A29 Default rule: any suite NOT on the list must pass unmodified
      against the green baseline (B6).
  A30 Assertion weakening (skip, xfail, relaxed assert, removed
      assert, broadened tolerance) is a red flag requiring separate
      explicit Project Lead approval; DEC-20/DEC-24 must be quoted to
      show it actually authorizes the specific edit.
  A31 Triage notes must map each authorized edit to the DEC clause
      that authorizes it. "Structural" must not become a blanket
      licence for behavioural test rewrites.

--------------------------------------------------------------------
4. UNVERIFIED RISK HYPOTHESES (NOT FINDINGS)
--------------------------------------------------------------------
H1 (CP1/CP3) Highest-probability breakage is a patch-target alias, not
   a runtime bug: suites keep passing locally while the seam silently
   stops intercepting. Needs A3/A4 evidence.
H2 (CP2) Prune-vs-undo ordering is the classic defect site for
   snapshot lifecycles; Box 0 and locked-box Restore are the two
   branches most likely to be underspecified in the charter.
H3 (CP3) Making Quick Edit adaptive risks converting a visibility
   change into an API change for _switch_bottom_tab, which would
   quietly expand the CP6 authorized-edit list.
H4 (CP4) Pop-out/re-dock plus pyw is a compound risk: a duplicated
   handler or an orphan timer that is merely noisy under a console
   can become a hard crash with no visible stderr.
H5 (CP5) "Retirement" typically leaves persisted config keys and one
   theme hook behind; and Dual + virtualization is where recycled
   row state leaks between panes.
H6 (Process) Splitting into PA-02a/PA-02b is only safe if PA-02a is
   independently green. If PA-02a leaves the tree depending on
   PA-02b-only code, the split is not a valid incremental gate.
   This must be checked against the charter, not assumed.

--------------------------------------------------------------------
5. RE-AUDIT PROTOCOL
--------------------------------------------------------------------
5.1 Supply B1–B7 (packs + SHA-256 manifest, pinned to 7381d12).
5.2 Reviewer evaluates A1–A31 against actual content and issues a
    findings table: ID | severity (BLOCKER / MAJOR / MINOR / NIT) |
    file:line evidence | required remedy | affected test IDs.
5.3 Verdict flips to "READY FOR PA-02a" only when every BLOCKER is
    closed and all six checklist points have positive evidence.
    Anything less remains HOLD.
5.4 Implementation by Antigravity may not start on this report.
    Version tagging/release remains blocked pending explicit Project
    Lead sign-off, independent of the reviewer verdict.

--------------------------------------------------------------------
6. STATEMENT FOR THE RECORD
--------------------------------------------------------------------
No sign-off is granted. No part of this document may be cited as
evidence that Issue #31, the PA-02 charter, or commit 7381d12 was
reviewed. The sole actionable content is the blocker list in §1 and
the acceptance criteria in §3.
                                              — ChatGPT, reviewer
====================================================================