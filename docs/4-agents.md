# 4. Agents (Agent OS)

A team of AI agents with roles, an org chart, tasks and approvals, running on my Mac.

It is built on [Paperclip](https://github.com/paperclipai/paperclip), an open-source (MIT) server for running companies of AI agents. I pinned one version and keep 22 local patches on top. A script rebuilds Paperclip from a clean copy, applies the patches in a fixed order and flags any file a patch missed.

## Two companies, 73 roles

One workspace per company: 34 agent roles in the first, 39 in the second (team files, 2026-12-15).

The shape is the same in both:

- A head agent ("Maestro" in one, "AI manager" in the other) receives work and delegates it, one owner per subtask.
- A reviewer reports straight to me. It runs a lint on every deliverable, answers yes or no per checklist item and checks numbers against their source.
- Directors (marketing, revenue, technology, operations, creative) with specialists under them: market research, traffic analysis, prospect research, call analysis, offer design, proposals, copywriting, static design, web design, video editing, follow-up, outreach, development, infrastructure, skills maintenance, memory keeping, cross-review.

Each agent gets a role file, a shared rules file, an optional playbook and its skills (89 agent skills across both companies). Agents wake up only when they have a task.

## Two engines

Each agent runs on the Claude Code CLI or the Codex CLI, and I can switch from the panel. The server keeps a saved, hardened configuration per engine for each agent, so switching never falls back to the defaults (which skip permissions). The clinical operator role has no Codex configuration on purpose.

Each agent's Codex permissions come from the same policy file as its Claude permissions. A nightly job translates every policy into a Codex sandbox profile, then proves it: it runs a shell inside the new profile and checks that denied paths stay closed and allowed ones stay open. Policies deny files by name pattern (keys, ID documents, health records, credentials). The first translator expanded each pattern into the matching files it found that day. On 2026-12-16 the largest profile reached 548 denied paths, and macOS refused to compile it. The limit I measured for that profile was 518 rules; it counts rules, not bytes. Most profiles failed validation, and the log only said the test got no answer. A profile that doesn't compile doesn't run, so nothing was exposed, but those agents could not have moved to Codex until the fix. Now each pattern goes into the profile as a sandbox glob (two rules: the name, and everything under a folder with that name). That profile dropped from 564 rules to 171. A parity check passed before it went live: all 548 paths that were denied stay denied, and 60 random readable files stay readable. The glob also covers files created after the nightly run, and writes too. If validation fails, the last validated profile is restored.

When Claude hits its usage limit, eligible agents in the second company move to Codex instead of pausing, and move back when it clears. In a simulation with the 40 real agents at the time, 21 of them kept working on Codex. Before this rule, 37 would have paused.

## Hardening

Most of the work went here.

**Server.** Login required, sign-up closed, telemetry and update checks off, listening on localhost only, started with an empty environment so none of my API keys reach it. Dependencies installed from the lockfile with install scripts disabled.

**Agent process.** The official CLI with no permission bypass, project settings only (none of my personal hooks or plugins), and a strict MCP config. A macOS sandbox on the agent's shell: no network, writes only to its working folder, no reads of config folders, keys, the assistant's data or the instance database.

**Permissions by role.** 24 policy files. Internal agents read business documents minus a deny list and write only to `_agentes/` folders. "Frontier" agents (the ones that browse the web) get web access but no client folders and no vault, so web content and client data never meet in one agent. Health, finance, personal documents and patient data are denied to every agent.

**One gate to the server.** Agents reach Paperclip only through a small MCP server of mine with about 15 work operations: read, claim, comment, change status, create subtask, write a document, attach a file, request approval, propose a decision. Internal agents in the first company can also search the vault through this gate. Each result is checked against that agent's own read rules before it is returned, and the gate rejects the search when it can't find the agent's policy. It logs every call. It labels text written by frontier agents before an internal agent reads it. It requires a progress document before review. In the second company it refuses "done" without a written definition of done.

**Powers.** Hiring an agent needs my approval. A watcher runs every 10 minutes and removes the extra permissions the hiring flow grants by default.

**Fewer tools in view.** Since 2026-12-18, 17 of the agents in the first company run with account connectors off, because their logs showed no need for them. A session opens with 52 to 60 tools instead of 488 to 494 ([why it matters](context-window.md#a-smaller-start)).

**Limits.** Max turns, timeout and runs per day per agent. Agent runs use flat subscriptions, so dollar budgets never trigger. Turns, time and runs are the real limits.

## How work reaches the team, and how I approve

```mermaid
flowchart LR
  L["Me (Mac or phone)"] --> AR["Architect<br/>Claude Code project"]
  AR -->|brief + task| M["Head agent"]
  M --> S["Specialists"]
  S -->|deliverable| R["Reviewer"]
  R -->|approval card| T["Telegram"]
  T -->|two taps| L
```

- **Architect.** A Claude Code project I talk to from the Mac or, through Remote Control, from the Claude app on my phone. On open, a hook builds a map of all project memories and the agent queue. It writes the brief and opens the task.
- **Telegram bot.** Outbound long polling only, so nothing is exposed to the internet. Approve and reject need a second tap. Decisions come as cards with options and the recommended one marked. A reply becomes a comment on the task. Voice notes are transcribed. Anything from the clinical chain shows only an ID.
- **Approval screen.** Decision on the left, deliverable on the right. Agents fill structured fields: what it is, up to 5 points each with a source, what happens if I approve and if I don't.
- **Plan sync.** In the second company, tasks mirror a ClickUp plan. Deadlines and text flow down, status flows both ways, and a conflict is reported, never overwritten.

## Learning loop

- **Weekly.** A job collects my corrections, measures how often the reviewer agrees with me and drafts candidate rules. The skills agent proposes a playbook. I approve it, and it gets installed into the agents' instructions.
- **Daily and monthly memory tests.** A fixed set of facts that changed over time. It checks whether agents use the current value.
- **Principles.** Once a day a job mines my own messages for statements of what good work looks like. A validator throws out any quote that is not word for word in the source. Nothing goes live until I confirm it.

## Reliability

- A silence watcher ends any run with no model output for 15 minutes and retries it.
- Network errors count as transient and get retried with backoff.
- A watcher reports stuck tasks and expired decisions to Telegram, plus a daily summary.
- The database gets an encrypted backup every morning, and a script proves a restore works by comparing a restored copy with the live one.
