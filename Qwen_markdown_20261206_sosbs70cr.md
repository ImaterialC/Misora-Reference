# PA-01 Pre-Implementation Audit — ImaterialC/Misora-Editor
Baseline: `main@11c4530` (`1.4.15.38`, PR #29 merged) · read-only, no PR actions.
Inspected: `PACKAGE_A_PROPOSAL.md` (Rev 3), `ui/mixins/chrome.py`, `ui/mixins/panels.py`,
`ui/legacy_seam.py`, `misora.py`, DECISIONS/DEFERRALS/FEATURES/BUGS, `test_mod_06/07`,
`test_p3_s13/s17`, `test_bugfix_w2a`, `test_v15_s11e`, `test_stab_w2_03`.
Note: no separate PA-01 plan/brief file exists in-repo at this commit — Rev 3 §4.1 + §2 is
treated as the brief. Feature Freeze still active; PA-01 needs per-slice Project Lead sign-off.

## VERDICT: HOLD — FIXES NEEDED (brief locks below; the design itself is sound)

## 1) Menu & Ribbon wiring gaps
- **Incomplete command-migration matrix (biggest gap).** The 6-item menu maps Find/Replace,
  Preview, Kyouka, and 4 Options entries, but strands ~15 live commands with no stated home:
  Translator menu (`chrome.py:436-500`: Translator Assistant `Ctrl+T`, Translate Current Box `F8`,
  Batch Translate, Enabled Engines, Copy AI Prompt `Ctrl+Shift+T`, Apply Translation from
  Clipboard, Clear Dialogue Skeleton); Search menu (`:361-367`: Find in Files `Ctrl+Shift+F`,
  Clear Search Results); Customize menu (`:370-387`: font-size ±, Theme Presets, Reset Display);
  Folders & Files (`:389-433`: 6 Open-folder commands + Register .unity3d); Tools Auto Word Wrap
  (`:349-352`); Debug Drag&Drop/Safety (`:596-616`). Lock a full old→new mapping before coding
  ("zero dead commands" + Explicit Restatement rule).
- **Hardcoded menu indices will silently mis-target.** `_sync_edit_menu_states` configures Edit
  indices 0/1 as Undo/Redo (`chrome.py:955-958`) — Find/Replace inserted under Edit must keep
  Undo=0, Redo=1. `_idx_view_preview` (`:307`), `_idx_open_log/_idx_clear_log` (`:591-593`) are
  captured at build time and consumed by `panels.py:1645-1647` / `chrome.py:833-834` — recompute
  after final View/Debug layout. Register every new submenu in `_all_menus` (theme reapply).
- **hasattr-guarded attribute seams → silent regressions if renamed.** Keep `btn_pin_speaker`
  (pin highlight, `misora.py:5364/5388`; DEF-06), `cb_compiled` + `_sync_preview_toggle_availability`
  (`panels.py:1634-1647`, `misora.py:3000/4388`), and footer names `btn_save/btn_revert/cb_sync_xuat`
  (locked by `test_stab_w2_03`). Relabel Speaker→Actor visually, not the symbols.
- **Do not touch the key router:** `_on_misora_shortcut` Ctrl+Alt X/C/V/A (`misora.py:3610-3625`,
  binds `3921-3928`), Ctrl+N (`:3656`), Ctrl+T/Ctrl+Shift+T dispatch (`test_p3_s13::probe_02`).
  `on_select_whole_story` auto-enables `var_select_box_mode` (`misora.py:5397-5398`) — preserve.

## 2) UI/UX & T-08b overflow risks
- **Preview placement is still an open decision** (Rev 3 §4.1 Row 1: "optional… finalize at
  sign-off"). Decide before coding. Recommend keeping a compact `cb_compiled` on Row 1 (icon-only
  when narrow): satisfies `test_p3_s13::probe_03` tooltips and the All-Script auto-off guards
  (`misora.py:2829/3302`, `all_script_view.py:213-214`) with least gate churn; View-only is viable
  but requires authorized test updates.
- **Interim Edit bar is ambiguous.** Rev 3 says "10 buttons 4|4|2 **or** New Box + Paste Box parity"
  and "Replace Box per current working handlers" — but **no standalone Replace Box exists**:
  Insert/Replace are modes of `_show_box_paste_mode_dialog` (`misora.py:5899`), icons locked by
  `test_v15_s11e::probe_5` (`get_icon("BoxInsert"/"BoxReplace")`). Pin interim = the existing 10
  handlers (sel_story, cut, copy, paste, box_new, box_cut, box_copy, box_paste, undo, redo); no new
  Replace button; chooser preserved. Text-cluster "Select All" (in-widget Ctrl+A) is a NEW callable —
  define its widget routing and keep it distinct from `on_select_whole_story` (Ctrl+Alt+A).
- **Select Box fallback is the DEFAULT state, not an edge case.** `show_column_ruler` defaults
  False (`misora.py:448`) → the fallback header strip renders on first launch; include it in the
  768/960px @125% calibration. Specify `ruler_cont` (All Script) coverage too. Disambiguate the two
  same-labeled controls: ribbon `cb_sel_box` = mode toggle (`panels.py:402-423`) vs gd_header
  `cb_dialogue_select` = active-box selection (`panels.py:298-315`, single-pack idempotency locked
  by `test_stab_w2_03`). State which variable the gutter checkbox binds and what happens to
  `cb_dialogue_select` + All/None trio.

## 3) Invariant & test-gate risks
- **Structural-gate authorization list is incomplete** (Rev 3 §2 cites mod_07/w2a::test_14/s11e
  icons only). PA-01 also necessarily breaks: `test_v15_s11e::test_probe_6` (exact 11-cascade menu
  inventory, line 600), `test_p3_s13::test_probe_03` (cb_compiled/cb_cont/cb_sel_box ribbon tooltips,
  lines 295-297), and `test_mod_07` 13-callable count (new fallback/adaptive/Select-All helpers).
  Row 4 "[⌫ Clear]" must NOT map `btn_dash` (`test_mod_07::test_04` unmapped guard). Enumerate all
  gate updates in the PA-01 charter per DEC-20 — no ad-hoc test edits.
- **DEC-03/DEC-04:** new icon-only buttons use the seam tooltip factory (350 ms single-box);
  additive icons only; preserve chooser icons + "Some selected" semantics.
- **DEC-07/DEF-01:** untouched (UI-only; New Box retained interim) — OK. **DEF-06:** pin behavior
  untouched — OK if symbol names kept. **DEC-08:** 54d stays advisory; keep Preview guards.
- **AUDIT range correction:** ledgers define only AUDIT-002/003/004/007 (no 005/006;
  POST_T04_AUDIT uses MAP-IDs). PA-01's real audit surface is **AUDIT-007** — ribbon rebuild must
  not add per-file UI refreshes during batched startup restore.
- **Seams:** no module-scope `import misora`; keep PanelsMixin/ChromeMixin ownership disjoint
  (`test_mod_07::test_02/03`); `mock.patch.object(misora, ...)` interception preserved.

## Split
- **ChatGPT (headless PR):** migration matrix + ChromeMixin consolidation; index/name seam
  preservation; Options→existing handlers; authorized test updates (probe_6, p3_s13 probe_03,
  mod_07 count); router untouched; BOM-safe compile + N-4 symbol-index regen.
- **Antigravity (Windows 11 / 125% DPI):** 4-row ribbon fit at 768/960 incl. the DEFAULT fallback
  strip; Box 0 fallback; T-08b rails + footer reachability (`test_stab_w2_03` live); pin highlight
  and Preview-disable visuals; icon DPI crispness; 3-way screenshot sign-off.