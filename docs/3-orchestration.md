# 3. Orchestration

Claude Code is the main runtime. I work in it all day, usually in several sessions at once, one per project folder. The same CLI also runs headless for the scheduled jobs and as one of the two engines of the agent team.

## Global rules (`CLAUDE.md`)

A short core file, loaded in every session, plus 6 topic files that Claude opens when the subject comes up ([why](context-window.md#a-smaller-start)). Together they hold the rules I would otherwise repeat:

- Language and tone, and the writing habits to avoid.
- Verification: "done" means checked where I can see it (page open, flow run, number matched to its source). A script that exits 0 is not done.
- Numbers only with a source, unit and date. Projections as ranges. Facts about a client that can't be verified are written as hypotheses.
- What runs without asking (read, research, run scripts, edit project files, test, fix, draft) and what needs my yes (messages on my behalf, publishing, spending, deleting data, credentials, permanent settings).
- Which model each subagent gets, when to hand work to Codex, and context hygiene for long sessions.
- A table of "excuses that don't count", taken from my own corrections over five months. One example: "the script ran, it should be fine" → open it where I see it and check.

Each project adds its own `CLAUDE.md` on top.

## Skills

42 personal skills on 2026-12-17, plus skills that live inside project folders and in plugins. Some examples:

- Proposal to landing page, and a page design standard used before any HTML is written.
- A delivery review gate: a UI robot plus a reviewer that did not build the page, repeated until zero blockers.
- A brand gate ("fiscal") and a claims check for ads in health and medicine (proof, platform policy, Brazilian rules).
- Monthly financial close, and filling out invoices on the government portal up to the review screen.
- Video editing in a specific talking-head style, traffic analysis for Meta Ads, an offer builder.
- Second-brain search, call prep, weekly review.

## Hooks

14 hook registrations on 5 lifecycle events, running 10 scripts (2026-12-17). The ones that add context or reminders fail open: a bug in one of them never blocks my session.

| Event | Hook | Why |
|---|---|---|
| `SessionStart` | Vault context | Injects `hot.md` and the 3 most related vault pages, so every session starts with the business context |
| `SessionStart`, `UserPromptSubmit` | Project state | Shows what is settled and what is still open for this project, and checks again before a session drafts a message to someone |
| `UserPromptSubmit` | Brain search | When a message looks like a lookup, injects up to 3 vault pages from the hybrid search ([details](2-second-brain.md#search)) |
| `SessionStart`, `UserPromptSubmit` | Language reminder | Keeps replies in Portuguese after context compaction |
| `PreToolUse` on Write/Edit and on MCP tools | Em dash block | A brand rule. Also checks text leaving through connectors (docs, email drafts, tasks) |
| `PreToolUse` and `PostToolUse` | Secrets guard | Blocks commands that would print a secret value. Warns if one shows up in a tool's output and logs only the variable name |
| `PreToolUse` on Agent | Subagent gate | Asks for an explicit model when the task is mechanical, suggests Codex for clear cases, asks me to regroup at every 8th subagent in a session |
| `PostToolUse` on Write/Edit | Memory snapshot | Commits every project memory write to a local git repo |
| `UserPromptSubmit` | Smart compaction | At 400k and 500k tokens of context, checks if the session is routine work and, if so, suggests compacting or starting fresh ([details](context-window.md#when-to-compact)) |
| `Stop` | Session record | A session that edited files but didn't update memory gets asked once to record what it did |

Minimal versions of two of these are in [`examples/hooks`](../examples/hooks).

## Subagents and model choice

The default is the strongest model. A cheaper model only gets tasks that execute something already decided: reading and summarizing, search, applying a closed list of fixes, building from an agreed spec, running a tool pipeline. Judgment stays on the strong model: architecture, final review, synthesis, copy that reaches clients. The subagent gate hook enforces this. One subagent per unit of work (one client, one deliverable), one final review per delivery.

## Delegation to Codex

A small wrapper, `delega-codex <type> <folder> <brief.md>`, hands a closed task to Codex with model and effort set by type:

| Type | Used for |
|---|---|
| `revisao-codigo` | Independent code or security review |
| `revisao-copy` | Second review of copy that goes to clients or the public |
| `codigo` | Code from a closed spec, only in a git repo, no commit |
| `imagem` | New static images |
| `coleta` | Collecting public facts, with sources |
| `qa-visual` | Checking screenshots against a list |

Claude writes the brief to a file, runs the wrapper in the background and reads only what it prints: summary, output file, diff. Claude then reviews the result. A budget check reads Codex usage and refuses to delegate when the weekly window is at 70% or more.

From 2026-11-28 to 2026-12-17: 158 delegations (68 copy reviews, 30 code reviews, 21 visual QA, 20 images, 15 fact collections, 4 code tasks). 148 exited clean.

## Schedules

macOS `launchd` runs the background work. 56 jobs were loaded on 2026-12-17:

- The vault pipelines, their health check and the weekly content lint.
- The brain search service and its index rebuild.
- WhatsApp work-group sync.
- The Agent OS server, its Telegram bot and its watchers (stuck tasks, failed runs, permissions, usage, learning loop, encrypted database backup).
- Reporting routines for client projects.
- Local time tracking.

Claude Code scheduled tasks cover smaller recurring checks.

## Aura, the local assistant

A Node server on the Mac, kept alive by `launchd`. It serves a small dashboard and spawns headless `claude -p` runs for:

- the morning briefing on WhatsApp (calendar, inbox, priority tasks, business context);
- a nightly brand check of files changed in the last 26 hours, with findings in the next briefing;
- a weekly health check and a daily sentinel that warns me when a paid tool is running out of credit;
- a command channel: I reply to the briefing on WhatsApp and it acts.

Every headless run gets a minimal environment with no API keys, a read-only tool list when nobody is there to approve, a time limit and a dollar cap as a brake on loops. Errors reach me in plain Portuguese, with the action to take.
