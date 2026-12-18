# 1. Inputs

The rule for every input: capture it where it is born, with no extra step for me. If the system depends on me remembering to log something, it goes stale.

## Work sessions

I work in Claude Code all day, in several sessions at once, one per project folder. Each session leaves a transcript on disk, and so does each Codex session. These transcripts are the main raw material for the second brain. On 2026-12-17 there were 4,305 Claude Code transcripts (Claude Code prunes the oldest ones).

## Calls

Calls are recorded with tl;dv. A daily job moves new recordings into a calls database in Notion, with summary, decisions and next steps. The same job exists twice on purpose: as a Claude Code scheduled task and as a local launchd job.

## WhatsApp groups

A dedicated WhatsApp number sits in the work groups.

1. Evolution API holds the messages. An n8n workflow exposes them for reading.
2. Every 15 minutes a Python job copies new messages into a local SQLite file that never deletes anything.
3. It downloads voice notes from mapped groups and transcribes them with ElevenLabs Scribe.
4. A mapping file links each group to a client or project page in the vault. A new group enters as "pending" until I map it.

## Connected accounts

Gmail, Google Calendar, ClickUp, Notion, Google Drive and other services are reached through MCP connectors. Automated runs get read-only tool lists.

## My phone

I talk to the system from my phone in three ways:

- I reply on WhatsApp to the morning briefing, and the assistant acts on it.
- Telegram, for agent approvals, decisions and quick notes to the agent team.
- The Claude app (Remote Control), for long conversations with the "Architect" project that runs on the Mac.

Voice notes are transcribed before anything else reads them.

## Screen time (stays on the Mac)

A capture job records, per minute, the app, the site and the on-screen text. A local model (Ollama, sandboxed so it can only reach itself) labels each 5-minute block from a fixed list of categories. Only the aggregate is kept: minutes, app, site, category. The raw screen text is deleted once a block is labeled. It feeds daily and weekly time reports.
