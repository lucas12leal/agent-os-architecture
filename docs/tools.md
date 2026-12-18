# Tools and what each one does

## The core

| Tool | Role |
|---|---|
| **Claude Code** | Main runtime. Interactive sessions all day, headless runs (`claude -p`) for the scheduled pipelines and the assistant, one of the two engines of the agent team. Rules in `CLAUDE.md`, skills, hooks, subagents, per-project memory. |
| **Codex** | Second engine. Takes closed tasks from Claude through a wrapper (code review, second copy review, code from a spec, images, fact collection, visual QA). Also an alternate engine for agents. Its session transcripts feed the vault too. |
| **Paperclip** | Open-source (MIT) server that runs the agent team: org chart, tasks, approvals, decisions. Pinned version with 22 local patches. |
| **Obsidian** | The vault format and viewer. Plain markdown with wikilinks and frontmatter. |
| **MCP** | How Claude and the agents reach outside services, and how agents reach the Paperclip server through my gate. There are 5 custom MCP servers for the agents: the gate, design rendering, video, infrastructure health, and a git server limited to one repo. |
| **macOS launchd** | Scheduler for every background job (56 loaded on 2026-12-17). |

## Connected services

| Tool | Where it shows up |
|---|---|
| **Lovable** | Builds some sites and dashboards; commits straight to the site's GitHub repo. Agents have read-only access. |
| **Vercel** | Hosts landing pages, proposal pages and internal panels, opened by links with access keys. |
| **GitHub** | Private repos for the Agent OS configuration, the vault mirror (pushed after each ingest) and a status panel that a daily job republishes. The developer agent opens draft pull requests. |
| **Supabase** | Database, auth and Edge Functions when a product needs persistence (for example lead capture and post-purchase delivery). |
| **n8n** | Workflow that exposes WhatsApp group messages from Evolution API for the local sync job. Also configured as an MCP server in Claude Code. |
| **tl;dv** | Records calls. A daily job moves them into the calls database in Notion. |
| **Notion** | The calls database: the source of truth for what was said and agreed in calls. Agents with write permission can create pages and comments. |
| **ClickUp** | Tasks and plans. Read by the briefing and the weekly review; the second company's agent tasks mirror a ClickUp plan. Agents can create tasks and comments in allowed lists. |
| **Gmail** | Read by the morning briefing and the weekly review. Agents can only create drafts. |
| **Google Calendar** | Read by the morning briefing and the weekly review. Agents can't change it. |
| **WhatsApp** | A dedicated number sits in work groups (capture through Evolution API) and sends me the morning briefing. |

## Other pieces in use

| Tool | Role |
|---|---|
| **Telegram Bot API** | Approvals and decisions for the agent team, by outbound long polling. |
| **Evolution API** | Holds the messages of the dedicated WhatsApp number. |
| **Chatwoot** | Inbox on the dedicated number. The assistant sends the briefing through it and reads my replies. |
| **ElevenLabs Scribe** | Transcription of calls, voice notes and audio from WhatsApp and Telegram. |
| **AssemblyAI** | Transcription of clinical audio, under a BAA. |
| **bge-m3** (via sentence-transformers) | Local multilingual embedding model behind the vault search, kept loaded by a small background service on the Mac. Mixed with BM25 keyword search. |
| **Ollama** | Local model that labels screen-time blocks, sandboxed with no outside network. |
| **SQLite / Postgres** | Local append-only WhatsApp archive (SQLite); Paperclip's embedded database (Postgres). |
| **Google Drive** | Files and proposals, read through a connector. |
| **Apify** | Public Instagram data for the marketing dashboard. |
| **TypeSafe** | A small classifier that two of my hooks call to tell routine work from judgment work. |
