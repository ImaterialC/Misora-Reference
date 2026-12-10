# Riri Splitter — Plan & Progress Reporting Rules (`ImaterialC/Misora-Reference` -> `riri/`)

This directory is the canonical online sync channel for all **implementation plans**, **progress checkpoints**, and **verification reports** produced by coding agents (Codex, Neon, Antigravity, etc.) working on `ImaterialC/Riri-the-splitter` (`D:\Riri-the-Splitter`).

- **Local path:** `D:\Reference\Misora-Reference\riri\`
- **Remote repository:** `ImaterialC/Misora-Reference` (branch `main`, folder `riri/`)

---

## Mandatory Reporting Protocol (MUST Follow on Every Plan & Progress Update)

1. **Sync Before Writing:**
   - Run `git -C D:\Reference\Misora-Reference pull --rebase origin main` before writing a new file so pushes do not conflict.
2. **Create a New Timestamped Markdown File per Milestone:**
   - Save every plan, progress checkpoint, or final verification report as a **new Markdown file** under `D:\Reference\Misora-Reference\riri\` using this naming convention:
     - **Plan:** `riri/YYYY-MM-DD_HHMM_plan_<short-slug>.md`
     - **Progress checkpoint:** `riri/YYYY-MM-DD_HHMM_progress_<short-slug>.md`
     - **Final verification / delivery report:** `riri/YYYY-MM-DD_HHMM_report_<short-slug>.md`
   - Use **UTF-8 LF** line endings and plain Markdown.
   - Never include host secrets, tokens, or unrelated files from outside `riri/`.
3. **Update `riri/LATEST.md`:**
   - Update `D:\Reference\Misora-Reference\riri\LATEST.md` with the latest filename, active branch on `Riri-the-splitter`, commit SHA, related Issue/PR number, and status (`PLANNING` / `IN_PROGRESS` / `READY_FOR_REVIEW` / `BLOCKED`).
4. **Required Sections Inside Every Report:**
   - **Metadata:** Date/time (WIB/UTC), Agent/Model name, Target Repo (`ImaterialC/Riri-the-splitter`), Branch, Base SHA, Head SHA, Related Issue/PR, Status.
   - **Summary:** Concise bullet list of planned scope or completed work.
   - **Exact Files Touched:** Full relative paths (verified against allowlist).
   - **Verification:** Exact commands run (`compileall`, `unittest`, `git diff --check`) and exact pass/fail/skip counts (never claim passing results not yet executed).
   - **Blockers / Next Step:** Remaining checks or explicit handoff note for Lead Gemini.
5. **Commit & Push ONLY `riri/` Immediately:**
   ```powershell
   git -C D:\Reference\Misora-Reference add riri/
   git -C D:\Reference\Misora-Reference commit -m "riri(<plan|progress|report>): <short-slug>"
   git -C D:\Reference\Misora-Reference push origin main
   ```
   - Never stage unrelated files outside `riri/` in `D:\Reference\Misora-Reference`.
   - Tell the user the pushed filename and commit SHA — no manual file upload is needed.

---

## Why New Timestamped Files Matter
Online AI reviewers using GitHub MCP read reports directly via `list_commits(owner="ImaterialC", repo="Misora-Reference", path="riri")` and `get_commit(detail="full_patch", sha=...)`. Creating a clean new Markdown file per milestone guarantees 100% of the report text is readable online with zero truncation.
