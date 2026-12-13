# Issue #92 · GitHub CI Mirror core, Slice 2A

## Metadata

- Time — 2026-12-13 23:15 WIB (UTC+07). Agent — Codex (GPT-6).
- Repository — ImaterialC/Riri-the-splitter. Status — PLANNING.
- Current branch — main. Planned branch — feat/gui-v4.1-ci-mirror-workspace (absent locally and on origin at inspection).
- Base origin/main and current HEAD — 831c3d87683a829404791e4dfbf9c84654531ae9 (4.0.74).
- [Issue #92](https://github.com/ImaterialC/Riri-the-splitter/issues/92). No PR for this slice.

## Summary and proposed approach

1. Define immutable settings, snapshots and preview results suitable for worker threads. Separate typed equality from raw YAML spans. Mirror the ten inputs, pattern limits and six budget checks in the publisher, including its plain Decimal format and effective one-byte floor. Omit defaults when generating numeric fields.
2. Recognize only the supported caller grammar and verified legacy recipe. Preserve unchanged bytes, arbitrary pin comments, exact byte values, BOM, CRLF and missing final newline. Test pause, reload, update and resume with and without PR triggers. Refuse ambiguous YAML, unsupported triggers and excess permissions. Keep pin changes explicit.
3. Probe repository identity, ownership, tracking and local slices independently. Use bounded read-only Git with global options before the subcommand. Resolve origin/HEAD then remote HEAD, else unknown. Separate ignore verdict and provenance. Offer reviewed exceptions only for repository ignore rules and recheck after writing.
4. Bind proposed diffs to the observed files. Refuse links, reparse points, hardlinks and stale previews before same-directory atomic replacement. Keep MRU state in ci_state.json. Leave profiles.json untouched.
5. Test dry-run argv, copy-only CLI and scoped Git guidance, teardown before removal, AI prompt and URL validation. No application Git mutations or unconditional branch deletion. GUI and profile integration stay in Slice 2B.

## Decision on enabling PR mirrors

**Require an explicit switch to v4.0.74.** If a caller has an unfamiliar SHA and no PR inputs, block enabling PR mirrors until the user explicitly selects `ImaterialC/Riri-the-splitter/.github/workflows/publish-ai-slices.yml@0e9d5ddae0be3a6f3593662541012903f1f507dc`. Show the SHA change in the preview. Cancellation leaves the original file intact.

Install new callers with PR mirrors enabled by default. Ordinary edits, pause and resume preserve existing pins and comments. Test that even a v4.0.74 comment cannot override the SHA check. On an approved switch, verify all four PR events and both pr_number declarations.

## Decision on automatic PR mirrors

Disabling automatic PR mirrors removes only the pull_request trigger. Preserve workflow_dispatch.inputs.pr_number and with.pr_number for manual teardown. Test that after this change, save, reopen, pause and resume keep automatic PR events off while allowing mode=teardown with pr_number=42 for pr42-ai-slices. Leave legacy callers without PR inputs unchanged on ordinary edits.

## Live edge cases

- The pinned v4.0.74 commit is 0e9d5ddae0be3a6f3593662541012903f1f507dc. The current caller is on main at 831c3d8. The earlier caller at e97485f uses the nine-input v4.0.73 workflow. PR #89 head 6ef1e8c accepts only mode, banner and ignores. Check capabilities by known SHA, never by comment. Require explicit upgrade before adding unsupported inputs.
- The documented standalone recipe uses actions/checkout at step level. Distinguish job-level reusable calls and compare the complete legacy recipe before offering migration. Exclude the reusable definition itself from duplicate caller detection.
- The publisher probes the pointer when no selected banner document qualifies. For readme with only AGENTS.md present, include the fifth probe. Test this against the live publisher.

## Acceptance checks

- **Pin changes.** Test refusal on an unfamiliar SHA with no PR inputs, even with a `# v4.0.74` comment. With explicit approval, check the new pin, all four PR events and both `pr_number` fields. An unrelated edit must preserve the original SHA and comment, including Dependabot updates.
- **Caller fidelity.** Exercise the live v1.2 caller and historical v1.1 and PR #89 callers. Check BOM, CRLF, final newline, branch list forms and `50000` bytes. Reject duplicate keys, anchors, aliases, folded scalars, `pull_request_target`, unsafe permissions and extra jobs. Test numeric limits and the one-byte minimum for `max_file_mb`.
- **Git probes.** Use separate quiet and verbose `check-ignore` calls with global options first. Offer a reviewed `.gitignore` exception only for repository rules and probe again after writing. Never edit for `.git/info/exclude`. If both remote HEAD probes fail, report an unknown default branch.
- **File safety.** Compare the preview SHA-256 or expected absence again before writing. Reject changed targets, symlinks, reparse points and hardlinks. Test atomic replacement, mode preservation, and isolation of recent repositories from `profiles.json`.
- **Guidance.** Test dry-run flags, safe quoting, untracked, tracked and deleted workflow guidance, and teardown before uninstall. Verify that runtime code executes no Git mutations and offers no unconditional mirror deletion.
- **Delivery.** Run compile checks, focused and full unittest discovery, whitespace checks and the two-file allowlist check. Push only the feature branch and report observed results. No PR in this slice.

## Exact files

No Riri files changed. Implementation allowlist only:
- `src/riri_splitter/repo_ci_workflow.py`
- `tests/test_repo_ci_workflow.py`

Reporting changes in Misora-Reference only: `riri/2026-12-13_2315_plan_issue-92-slice-2a-pin-policy.md` and `riri/LATEST.md`.

## Verification

Read-only baseline checks included `git status --short --branch`, `git fetch origin main`, `git rev-parse HEAD origin/main`, `git show origin/main:src/riri_splitter/version.py`, `git ls-remote origin HEAD refs/heads/main refs/heads/feat/gui-v4.1-ci-mirror-workspace` and `git ls-remote origin 'refs/tags/v4.0.74*'`. GitHub reported zero open PRs and two successful push workflows at the base. Reviewed Issue #92 sections 1, 2 and 4, both workflows and the publisher script.

Planned checks below have not run. There are no local pass, failure or skip results for this slice yet.

```powershell
$env:PYTHONPATH = "src"
py -3 -m compileall -q src/riri_splitter tests
py -3 -m compileall -q src/riri_splitter tests .github/scripts
py -3 -m unittest discover -s tests -p test_repo_ci_workflow.py -v
py -3 -m unittest discover -s tests -v
git diff --check
git diff --cached --name-only
git diff --name-only origin/main...HEAD
```

## Next step

No open design decisions. Await explicit implementation request under the plan skill. Then create the requested feature branch from the verified base. No PR during Slice 2A.
