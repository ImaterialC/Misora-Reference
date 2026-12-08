# Account Migration Backup — Personal Gemini Skills & Gemini Notebook Sources (2026-12-07)

> **Purpose:** Preserve all 3 custom user skills verbatim and list canonical source URLs to recreate the **Misora** Gemini Notebook on the new Google account.

---

## Part 1 — Recommended Sources to Import Into the New `Misora` Gemini Notebook

Import these public URLs into a new Gemini Notebook named **`Misora`**:

### Core Handover & Migration Files (`ImaterialC/Misora-Reference`)
- `https://raw.githubusercontent.com/ImaterialC/Misora-Reference/main/handover/2026-12-07_Misora_Master_Handover.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Reference/main/handover/2026-12-07_Personal_Skills_and_Notebooks_Backup.md`

### Live Canonical Repo Docs (`ImaterialC/Misora-Editor@main`)
- `https://github.com/ImaterialC/Misora-Editor`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Editor/main/AGENTS.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Editor/main/PROJECT_STATE.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Editor/main/docs/project/DECISIONS.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Editor/main/docs/project/FEATURES.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Editor/main/docs/specs/PACKAGE_A_PROPOSAL.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Editor/main/docs/specs/TECHNICAL_SPEC.md`

### Historical Protocols & Antigravity Guides (`ImaterialC/Misora-Reference`)
- `https://github.com/ImaterialC/Misora-Reference`
- `https://antigravity.google/docs/`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Reference/main/ANTIGRAVITY_GUIDE.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Reference/main/templates/ANTIGRAVITY_PROMPT_TEMPLATE.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Reference/main/google_antigravity_ai_prompting_reference.md`
- `https://raw.githubusercontent.com/ImaterialC/Misora-Reference/main/Phase_2.5_Canonical_Ledger_LOCKED.md`

### Full Inventory of Previous Account's 8 Gemini Notebooks
1. **Misora** — Primary Misora-Editor engineering notebook (main archive; web sources & key decisions captured above).
2. **Priconne** — Priconne manga/character skill translation chats (`A God's Sigh and Winter Cold`, `Ilya Manga Translation`, `Kokkoro and Dog`, `Priconne Manga Translation`, `[PCR] Character Skill Description`, `[PCR] Revamp Priconne`).
3. **Kyouka** — `ImaterialC/Kyouka-Asset-Explorer-Beta` architecture & documentation chats.
4. **Riri** — `ImaterialC/Riri-the-splitter` pooling & proposal audit chats.
5. **KDTU** — Personal schedule confirmation chat (`Konfirmasi Jadwal Gerai KDTU`).
6. **PAE** — `ImaterialC/PriconneAssetExtractor` CLI refactor chats.
7. **Muimi DB** — Priconne Re-TL translation workflow notes (`Alur Kerja Terjemahan Priconne Re-TL`).
8. **DnB** — Dungeon Bride English patch plan (`Rencana Patch Inggris Dungeon Bride`).

*(Note: Chat-based sources stored inside old Gemini Notebooks belong to the old Google account and cannot be read remotely via URL; all critical engineering decisions, governance rules, and active Misora state from those chats have been distilled into `2026-12-07_Misora_Master_Handover.md`.)*

---

## Part 2 — Verbatim Backup of 3 Personal Gemini Skills

Recreate these 3 skills on the new Google account so `@handover`, `@invite`, and `@critique` work identically:

### Skill 1: `context-handover`
- **Description:** Generate a self-contained, copy-pasteable handover block to transfer conversation context, decisions, and relevant memories to a new chat or another AI instance. Use when the user says "handover", asks to transfer context to another AI, or wants to continue the current session in a new chat.
- **Instructions:**
  1. Gather all relevant context from the current conversation and known user background: overall goal and active project(s); key decisions, constraints, preferences, and conventions; completed work, current status, and verified facts (file paths, versions, tool setups, exact names); unresolved issues, open questions, and immediate next steps.
  2. Write the handover as a self-contained prompt addressed to the receiving AI (e.g., starting with "Resume this session using the context below.").
  3. Organize clearly using plain headers (`## Section`) and concise bullet points, prioritizing concrete specifics.
  4. Output the entire handover inside a single top-level fenced code block (`text`) so the user can copy it in one click.
  5. **Gotchas:** Never nest triple backticks inside the handover block (use single backticks or 4-space indentation); avoid filler outside the code block unless a critical caveat must be noted; omit sensitive personal data unless requested; keep dense and high-signal.

### Skill 2: `ai-meeting-invite`
- **Description:** Generate a concise, copy-pasteable prompt to invite another AI into a meeting for critiques, second opinions, or brainstorming on current answers, context, or projects. Trigger when the user writes "@invite" or asks to invite another AI to a meeting, review, or discussion.
- **Instructions:**
  1. Identify the active context: topic/project, specific answer/problem under review, type of input needed (critique, ideas, trade-offs), and any GitHub links.
  2. Draft a concise invitation prompt inside a single, non-nested `text` code block.
  3. Keep the prompt brief and open-ended (2–4 sentences of context + clear goal) to preserve token budget.
  4. Ask the invited AI to wrap its entire report/response inside a single copy-pasteable code block without nested triple backticks.
  5. When discussing a project/codebase, include the GitHub repo link and Google Drive backup path `My Drive > GitHub-Backup`. When discussing Misora (`misora.py`), include the split index link `https://github.com/ImaterialC/Misora-Reference/tree/main/misora_part`, plus a line asking the AI to reply immediately if it cannot access GitHub.
  6. Output the block directly without extra preamble.

### Skill 3: `ai-self-critique`
- **Description:** Generate a concise, copy-pasteable prompt block to invite a fresh Gemini instance to critically audit Gemini's own previous output, decision, or plan, with @GitHub MCP Server tagged when repository access is needed. Trigger when the user writes "@critique", "@self-critique", or asks to create a self-critique prompt to review Gemini's own answer or decision in a new chat.
- **Instructions:**
  1. Identify the target of the critique: specific output/decision/proposal, core reasoning, uncertainties/trade-offs, and GitHub repositories involved.
  2. Draft a concise, neutral, adversarial prompt inside a single non-nested `text` code block. Instruct the fresh Gemini instance not to assume prior reasoning is correct and to hunt for blind spots, hidden assumptions, technical/factual errors, over-engineering, and stronger alternatives.
  3. When a GitHub repo is involved, tag `@GitHub MCP Server @Google Drive` at the very top of the prompt block, include the repo link + `My Drive > GitHub-Backup`, and ask it to report immediately if access fails.
  4. Ask the fresh instance to wrap its entire report inside a single code block. Output directly without extra preamble.
