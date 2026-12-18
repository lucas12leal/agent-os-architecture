# How I run my work with AI: second brain + Agent OS

I'm Lucas Leal. I run a consulting business and I'm building a healthtech startup. Since June 2026, most of the work in both runs through a system I built on my Mac. A markdown "second brain" updates itself from my calls, chats and work sessions. Claude Code orchestrates. A team of AI agents takes tasks and asks for my approval on my phone.

I built it with Claude Code and Codex. I write the specs and make the calls; they write most of the code, and Codex reviews what Claude writes.

This repo explains the architecture. It contains no production code, client data or credentials. The code in `examples/` was written for this repo, to show the patterns.

Last updated on 2026-12-18. What changed since the first version: [CHANGELOG.md](CHANGELOG.md). What broke and what it taught me: [docs/lessons.md](docs/lessons.md).

## The layers

```mermaid
flowchart LR
  subgraph INP["Layer 1: Inputs"]
    direction TB
    I1["Claude Code and Codex sessions"]
    I2["Recorded calls (tl;dv)"]
    I3["WhatsApp groups (Evolution API + n8n)"]
    I4["Gmail, Calendar, ClickUp, Notion, Drive"]
    I5["My phone: WhatsApp, Telegram, voice"]
  end
  subgraph BRN["Layer 2: Second brain"]
    direction TB
    B1["Project memory (markdown + git)"]
    B2["Vault (Obsidian wiki, 1,168 pages)"]
    B3["hot.md + hybrid search service (local embeddings + keywords)"]
  end
  subgraph ORC["Layer 3: Orchestration"]
    direction TB
    O1["Claude Code: rules, 42 skills, 14 hooks"]
    O2["Codex: delegated reviews and builds"]
    O3["launchd: 56 background jobs"]
  end
  subgraph AGT["Layer 4: Agents"]
    direction TB
    A1["Agent OS (Paperclip + local patches): 73 agent roles"]
    A2["Approvals on Telegram"]
  end
  subgraph OUTP["Layer 5: Outputs"]
    direction TB
    U1["Pages and apps (Vercel, Lovable, Supabase)"]
    U2["WhatsApp briefing and digests"]
    U3["Minutes, memory, tasks, drafts"]
  end
  INP --> BRN --> ORC --> AGT --> OUTP
  ORC --> OUTP
```

| Layer | What it does | Details |
|---|---|---|
| Inputs | Captures work where it happens, with no extra step for me | [docs/1-inputs.md](docs/1-inputs.md) |
| Second brain | Keeps what matters as linked markdown, fed by scheduled pipelines | [docs/2-second-brain.md](docs/2-second-brain.md) |
| Orchestration | Claude Code with my rules, skills and hooks; Codex for reviews; launchd for schedules | [docs/3-orchestration.md](docs/3-orchestration.md) |
| Agents | A team of agents with roles, sandboxes and an approval flow | [docs/4-agents.md](docs/4-agents.md) |
| Outputs | Pages, briefings, minutes, tasks, drafts | [docs/5-outputs.md](docs/5-outputs.md) |

Also: [context window](docs/context-window.md), [guardrails](docs/guardrails.md), [lessons from failures](docs/lessons.md), [tools and what each one does](docs/tools.md), [how the numbers were counted](docs/numbers.md), [changelog](CHANGELOG.md).

## Real flows (described without client data)

### A call becomes minutes and memory

I record the call with tl;dv. A daily job moves it to a calls database in Notion. At 21:45 a headless Claude run (Sonnet) reads the day's calls and writes a dated outcome note on the page of that person or company in the vault, then commits to git and reindexes search. The next session I open in that client's folder starts with the top of that page in context.

### WhatsApp groups become a daily digest

A dedicated WhatsApp number sits in the work groups. Every 15 minutes a job copies new messages into a local SQLite file that never deletes anything, and transcribes voice notes. After 21:00 another run writes a dated section on the right client page plus a monthly source note. Code decides which page a group goes to. The model only writes. Strategic decisions are proposed for my review instead of written.

### Work sessions become knowledge

Every Claude Code and Codex session leaves a transcript. A daily check starts an import when the last one is 6+ days old. A deterministic script (no LLM) pulls digests from new transcripts and drops automation noise. Then Claude (Opus) files them into the vault under written rules: one page per idea, no orphans, decisions and learnings in their own folders. A secrets check runs before every commit.

### A question pulls the right page

When I ask something that looks like a lookup ("what did we agree with...", "where is..."), a hook sends the question to a search service that runs on the Mac. It mixes local embeddings with keyword search and gives extra weight to the person or company named in the question. The top pages land in the session before Claude answers. The same search is a tool for the agents, filtered by each agent's own read permissions. I picked the recipe on 79 real questions from my own sessions, after a test set I wrote had pointed the other way. Details in [docs/2-second-brain.md](docs/2-second-brain.md#search).

### A proposal becomes a page

I give scope and price. A skill turns it into a landing page in the right brand, after picking an outside reference page and planning the visuals before writing copy. A review gate runs a UI robot and a reviewer that did not build the page, until there are zero blockers. The copy also goes through a humanizer pass, a brand check and a second review by Codex. It ships on Vercel behind a link with an access key.

### My morning starts on WhatsApp

A local assistant service runs a read-only Claude session: today's calendar, inbox, priority tasks and the current business context from the vault. It sends me the briefing on WhatsApp. I reply there and it acts. Anything that sends, publishes, spends or deletes waits for my yes.

### A task goes to the agent team

I talk to an "Architect" Claude Code project from my Mac or phone. It reads a map of all project memories and the vault, writes a brief and opens a task for the head agent. The head agent splits the work among specialists. When something needs me, a card arrives on Telegram and I approve with two taps.

## Numbers

Counted on 2026-12-17 from the files on my Mac. Commands in [docs/numbers.md](docs/numbers.md).

| What | Count | Source |
|---|---|---|
| Pages in the vault | 1,168 | markdown files in `wiki/` |
| ...decision notes / learning notes / source notes | 313 / 270 / 349 | `wiki/decisions`, `wiki/learnings`, `wiki/sources` |
| Commits to the vault since 2026-06-19 | 256 (134 post-call, 69 WhatsApp digest, 23 session feeder) | vault git log |
| Project memory | 210 folders, 1,780 files | `~/.claude/projects/*/memory` |
| Claude Code session transcripts | 4,305 (old ones get pruned) | `.jsonl` files in `~/.claude/projects` |
| Personal Claude Code skills | 42 | folders with `SKILL.md` in `~/.claude/skills` |
| Hooks | 14 registrations on 5 events, 10 scripts | `~/.claude/settings.json` |
| Tasks delegated to Codex | 158 between 2026-11-28 and 2026-12-17, 148 exited clean | delegation log |
| Background jobs | 56 loaded | `launchctl list` |
| Agent roles in the Agent OS | 73 (34 in one company, 39 in the other) | team files |
| Agent skills | 89 (32 + 57) | Agent OS skill folders |
| Local patches on top of Paperclip | 22 | patch order file |
| Real questions used to pick the search recipe | 79 | question and page-opened pairs from my sessions |

## Built with

Claude Code, Codex, Paperclip, Obsidian, MCP, macOS launchd, Node.js, Python, SQLite, Lovable, Vercel, GitHub, Supabase, n8n, Evolution API, bge-m3, tl;dv, Notion, ClickUp, Gmail, Google Calendar, Google Drive, WhatsApp, Telegram, ElevenLabs Scribe. Role of each one: [docs/tools.md](docs/tools.md).
