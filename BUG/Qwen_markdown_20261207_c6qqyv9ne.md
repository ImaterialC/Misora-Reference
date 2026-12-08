VERDICT: HOLD — FIXES NEEDED

# Pre-Audit Report — Issue #31: [PA-02 Charter] Split Execution Plan (PA-02a / PA-02b)
Target: ImaterialC/Misora-Editor @ main 7381d12df0daa25cc6d9737675600c3921a655bb
Version: 1.4.15.38 (post-PR #30) — commit/version/merge status as stated in the audit request; NOT independently verified.
Reviewer: ChatGPT (independent technical reviewer)
Mode: Read-only pre-audit — ATTEMPTED, BLOCKED ON EVIDENCE

## 0. Evidence Status — material limitation, read first
This reviewer session has no GitHub, network, or local-filesystem access. Zero of the
listed artifacts were inspected: Issue #31 body, PACKAGE_A_PROPOSAL.md, DECISIONS.md,
misora.py, core/logger.py, ui/mixins/{panels,all_script_view,side_drawer,chrome}.py,
ui/pa01_layout.py, misora.bat, and all 16 named test suites.

Consequences, stated explicitly so this relay cannot be misread:
- This HOLD is an EVIDENCE GATE, not a defect finding. No code-level defect is asserted.
- Equally, no readiness is confirmed. All six checkpoints are dispositioned NOT VERIFIED.
- Per the project's audit → Project Lead approval → implementation gate, sign-off cannot
  be granted on unverified evidence. Antigravity must NOT start PA-02a on this document.
- The "fix needed" to clear this HOLD is provision of the audit packet in Section 1.

## 1. Blocking Items (what unblocks the re-audit)
B-1. Supply the audit packet pinned to 7381d12df0daa25cc6d9737675600c3921a655bb,
     via the established Misora-Reference pack channel (Riri-the-splitter parts with
     SHA-256 manifest) or verbatim file exports in-session:
     a) Issue #31 full body, including the 6 checklist points and the PA-02a/PA-02b split definition.
     b) docs/specs/PACKAGE_A_PROPOSAL.md (full text).
     c) docs/project/DECISIONS.md — at minimum DEC-05, DEC-20, DEC-24 verbatim, plus any
        other DEC referenced by the charter. Authorizations will not be inferred.
     d) misora.py; core/logger.py; ui/mixins/panels.py; ui/mixins/all_script_view.py;
        ui/mixins/side_drawer.py; ui/mixins/chrome.py; ui/pa01_layout.py; misora.bat.
     e) ui/legacy_seam.py — NOTE: checkpoint 1 names this file, but it is absent from the
        request's inspection list. It is mandatory evidence for CP-1; include it.
     f) All 16 suites: test_mod_07, test_mod_08, test_mod_10, test_s8b4, test_t04,
        test_v15_s02, test_v15_s04, test_v15_s10, test_v15_s11c, test_v15_s11e,
        test_p3_s13, test_p3_s14, test_p3_s23, test_stab_w0_02, test_stab_w0_03, test_stab_w2_03.
B-2. Recommended (accelerates CP-1/CP-3): grep index at the pinned commit of
     `mock.patch.object(`, `patch("misora.`, and `_switch_bottom_tab(` across tests/,
     plus a baseline pass/fail test-run log. Optional, not a substitute for source.
B-3. Confirm the packet manifest hashes match the pinned commit so findings can cite
     file+line against auditable evidence.

## 2. Checkpoint Dispositions and Acceptance Criteria
Criteria below are the checks the reviewer WILL apply on re-audit. They are not findings.

### CP-1 — Module boundaries outside misora.py; legacy_seam / mock.patch.object seams
Status: NOT VERIFIED (misora.py, ui/legacy_seam.py, seam inventory not supplied).
Criteria:
- Every symbol relocated out of misora.py must remain reachable at its historical
  import/patch path via ui/legacy_seam.py, with object identity preserved wherever tests
  use mock.patch.object(misora, "name"): patch-by-attribute silently no-ops if the seam
  attribute is not the same object the production call path resolves at call time.
- No new import cycles; seam must be import-order-safe under both `python misora.py`
  and pytest collection.
- PA-02a moves must be transport-only: any logic delta smuggled into a relocation is a
  finding. Diff will be read as move-vs-change, not skimmed.

### CP-2 — Tier 1 Raw Text snapshot lifecycle
Status: NOT VERIFIED (lifecycle code and charter semantics not supplied).
Criteria:
- Snapshot taken at open_file; reload must invalidate/replace the snapshot, never merge
  stale content; close/prune must drop snapshots keyed per file so a reopened file cannot
  resurrect stale state (check keying: full path vs basename collisions).
- Raw Apply must push exactly one undo delta whose inverse restores byte-exact prior
  state, with redo symmetry and defined ordering against per-box undo stacks.
- Box 0 and locked-box Restore: lock semantics must be explicitly governed by the charter
  (are locked boxes excluded from Raw Apply, or force-restorable?). Charter text required;
  reviewer will not assume either behavior.
- No snapshot retention across file switches beyond the documented prune policy.

### CP-3 — Adaptive Quick Edit visibility (Dialogue vs All Script)
Status: NOT VERIFIED (visibility logic and caller inventory not supplied).
Criteria:
- Enumerate every test calling _switch_bottom_tab("quick_edit") across the 16 suites and
  confirm the adaptive rule keeps that entry point valid in BOTH contexts, or that any
  behavior change is covered by a DEC-20/DEC-24-authorized test update (see CP-6).
- Distinguish hidden-but-switchable vs removed: a programmatic switch to a hidden tab must
  not raise, must not leave the bottom stack at an inconsistent index, and must not strand
  focus. Mode-switch round-trips (Dialogue → All Script → Dialogue) must be idempotent.

### CP-4 — Debug Console (logger consumers, Pop-out/Re-dock, timers) and pyw / DEC-05
Status: NOT VERIFIED (core/logger.py, console lifecycle code, misora.bat, DEC-05 text not supplied).
Criteria:
- Full consumer inventory of core/logger.py: handlers, emit paths, and any module holding
  a direct stream reference.
- Pop-out/Re-dock must reparent without duplicating handlers or dropping backlog; dock
  state must round-trip cleanly.
- Timer hygiene: every QTimer/single-shot/thread timer owned by the console must be stopped
  on close/re-dock; no callbacks into destroyed widgets (deleteLater vs pending events).
- pyw startup/crash safety per DEC-05: under pythonw, sys.stdout/sys.stderr may be None —
  every print/stream-handler/faulthandler path must be guarded; startup must not depend on
  console presence; crash reporting must not recursively write into a dead stream.
  DEC-05 verbatim text is required to confirm the intended launch contract.

### CP-5 — Right-Drawer Customize retirement; All Script + Dual pool (PA-02b)
Status: NOT VERIFIED (drawer/theme code and pool implementation not supplied).
Criteria:
- Retirement completeness: zero residual references to Customize — actions, menu entries,
  callbacks, QSS selectors, theme keys, persisted settings (QSettings/JSON), and any
  getattr/string-based dynamic dispatch that plain grep will miss (runtime drawer-open
  smoke evidence required).
- Clean removal vs redirect shim must be decided per charter. A shim counts as LIVE code
  with an owner and a removal milestone — it may not be reported as "retired."
- Stale theme hooks: pruned, or explicitly retained under a cited DEC.
- PA-02b virtualized pool: recycled rows must fully reset model-bound state (selection,
  dirty markers, delegates, cached heights) — no cross-row bleed; sizeHint caches
  invalidated on mode switch.
- Dual at narrow widths: defined minimum/elision or stacking fallback; no pool thrash on
  resize; scrollbar/anchor stability across mode switches.

### CP-6 — Authorized structural test-gate list (DEC-20 / DEC-24 triage)
Status: NOT VERIFIED (DECISIONS.md and triage notes not supplied).
Criteria:
- A per-suite table for all 16 suites is required, each marked:
  UNCHANGED | MODIFIED under DEC-20/DEC-24 (quote the authorization) |
  MODIFICATION PROPOSED → requires Project Lead authorization.
- Any suite change outside the authorized list is an automatic HOLD at implementation audit.
- Triage notes must map each authorized change to the charter clause that necessitates it;
  blanket "structural update" justifications will be rejected.

## 3. Re-Audit Procedure
1. Project Lead publishes the B-1 packet (Misora-Reference pack with SHA-256 manifest, or
   in-session exports) pinned to 7381d12df0daa25cc6d9737675600c3921a655bb.
2. Reviewer executes CP-1..CP-6 against primary evidence; all findings will cite file+line
   from the supplied packet. No finding will be issued without a citation.
3. Outcome: VERDICT: READY FOR PA-02a, or an itemized defect HOLD. Implementation
   authorization remains exclusively with the Project Lead in either case.

## 4. Sign-Off
No sign-off granted. This document is an evidence-gate HOLD only: it asserts neither
defects nor readiness, and must be relayed with Section 0 intact.
— ChatGPT, independent technical reviewer