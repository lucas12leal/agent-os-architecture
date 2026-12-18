# 2. Second brain

A business brain in plain markdown that feeds itself. What happens in sessions, calls and WhatsApp groups becomes linked, searchable knowledge, without me having to write it down.

Mapping your context once is the easy part. The hard part is the day after: how does daily work flow back in? Without feed pipelines, a wiki looks good for a month and then goes stale. So this is mostly the pipelines plus a simple structure.

## Three layers, one owner each

```mermaid
flowchart TB
  S["Sessions, calls, WhatsApp groups"] --> F
  M["Layer 1: project memory<br/>one memory folder per project<br/>written by the session itself"] --> F
  F["Layer 2: feed pipelines<br/>scheduled jobs, the only writers to the vault"] --> V
  V["Layer 3: vault<br/>Obsidian wiki in markdown"] --> C["Every new session<br/>(hot.md + related pages)"]
  V --> A["Assistant and agents<br/>(read only)"]
```

**Layer 1, project memory.** Each project folder has a memory folder: short markdown files plus an index (`MEMORY.md`, one line per file). Claude Code reads it when a session opens and writes to it while working: decisions with dates, runbooks, open items, my preferences. Because I run several sessions in parallel, a hook commits every memory write to a local git repo, so one session can't silently overwrite another. A nightly job also copies every memory folder into an encrypted archive (AES-256, key in the macOS Keychain, 14 days kept) in a synced folder. On 2026-12-17: 210 memory folders, 1,780 files.

**Layer 2, feed pipelines.** Scheduled jobs that promote business facts into the vault. Only this family of jobs, plus deliberate ingest sessions, writes to the vault. Operational runbooks stay in layer 1 and do not move up. Copying between layers counts as a bug.

**Layer 3, the vault.** An Obsidian vault organized by PARA plus people and companies: `projects/`, `areas/`, `resources/` (people, companies, concepts), `decisions/`, `learnings/`, `sources/`, `archives/`. Pages link with wikilinks and with frontmatter fields (`related`, `sources`, `people`), so it works as a relational database you can also browse as a graph. On 2026-12-17: 1,168 pages.

- `hot.md`: a short summary of what is current (target around 600 words). Every session reads it first.
- `index.md` and `log.md`: the catalog and an append-only log of operations.
- Local hybrid search: embeddings plus keywords, built and served on the Mac, no API calls. See [Search](#search) below.
- Git history kept outside iCloud, plus a private remote mirror pushed after each ingest.

The vault started from claude-obsidian, an MIT-licensed Claude + Obsidian kit based on Andrej Karpathy's "LLM wiki" idea. The pipelines, health checks and rules on top are mine.

## The pipelines

| Pipeline | When | Model | What it does |
|---|---|---|---|
| Session feeder | Checked daily at 09:00; runs when the last import is 6+ days old | Opus | A script with no LLM extracts digests from new Claude Code and Codex transcripts, drops automation noise and caps the size. Then a headless Claude files them into pages under written rules. Secrets check, commit, push, reindex. |
| Post-call | Daily at 21:45 | Sonnet | The day's calls from the Notion calls database become dated outcome notes on the person or company page. If `hot.md` is more than 7 days old, it rewrites it. |
| WhatsApp digest | Daily, first run after 21:00 | Sonnet | Group conversations become a dated section on the right client page plus a monthly source note. Strategic decisions only become proposals for me. Never touches `hot.md`. |
| Health | Daily at 06:50 | none | 11 sensors (freshness of `hot.md`, feeder marker, CLI login, iCloud eviction, backup sync, morning briefing sent, real use of the vault, index age, stuck digests, disk space, a client report), plus a line with the latest content lint that never turns red. macOS notification on any red. |
| Content lint | Weekly | none | Reads the vault and fixes nothing: broken links, orphan pages, near-duplicate titles, learnings with no source, decisions with no status or owner, "to confirm" notes older than 30 days, and a census of frontmatter fields. Reports only; it never raises an alarm. |

Two choices that came from failures:

- **Daily with a guard beats weekly.** The feeder used to run once a week. One failed Sunday meant two weeks of stale context. Now it checks every day and only imports when the last import is 6+ days old, so a failure retries the next morning.
- **Measure the truth.** An early health check watched the wrong log and reported green while the feeder was down. Now the feeder is measured by its marker file, which only moves forward when an import finishes clean.

## Keeping it true

Added on 2026-12-17 and 18. Feeding the vault is half of the job. The other half is finding what is wrong, outdated or duplicated. These jobs are new, so this section says what they do and leaves results for later.

- **A pointer to the origin.** Each page the feeder creates or changes now records the session or call it came from, so a doubtful fact can be traced back.
- **Consolidation, twice a week.** Code fixes mechanical problems on its own (a repeated paragraph, a page with no inbound link). Claude proposes content fixes: two pages that disagree, a value replaced by a newer one. Code checks that every quote in a proposal exists word for word. Each proposal is a Telegram card, up to 5 a day, and no content changes until I approve it.
- **Weekly revisit.** Five facts with a number or a date that the jobs wrote that week come to me as cards: right, wrong or outdated. The wrong ones go into the next consolidation.
- **A canonical source for facts that change.** A page keeps the history. Today's price, link or status is read from the file or site the page points to.
- **A property dictionary.** One list of the fields that describe a page (type, status, date) and the values each accepts. The weekly lint, an automated check, reports anything outside it.
- **Good answers become pages.** An analysis with sources can be saved from a session to an inbox, and the next consolidation files it.

**Does it remember?** A fixed set of 30 questions about facts that changed over time, run on 2026-12-17 with Sonnet:

| What the model had | Right answers |
|---|---|
| No brain | 0 of 30 |
| Only what loads at the start | 14 of 30, plus 2 old values given as current |
| The start plus search and reading | 29 of 30 |

Startup context alone got about half. Search and reading made the difference. Five of the questions now run every morning, and I get a message only if one fails.

**What gets lost on the way in.** I compared 59 facts from one import with the pages it wrote: 42% arrived complete, 54% partly, 3% were missing. The usual loss was detail: the number, the date, who decided. The feeder's rules now ask for the whole fact.

## Search

Every session already starts with the current context ([How the brain gets used](#how-the-brain-gets-used)). Specific questions need search, and search is where I measured the most.

**What runs.** A small background service keeps the bge-m3 embedding model loaded on the Mac and answers in about 25 ms. A job every 30 minutes rebuilds the keyword index and recomputes vectors only for the chunks that changed, only when the wiki changed. If the service is down, the hook falls back to keyword search alone, with a 5-second total deadline.

**The recipe.** Reciprocal rank fusion of embeddings and BM25 (keywords at weight 0.3), a boost for the page of the person or company named in the question, and a small penalty for pages marked as revised, superseded or archived. A boost for recent pages was tested and dropped: it cut top-1 hits from 23 to 11 out of 30.

**How I picked it.** Two rounds, and the second one reversed the first:

| Test | Pure embeddings | Keywords only | Hybrid (live) |
|---|---|---|---|
| 36 questions I wrote, top 1 / top 3 | 28 / 34 | 17 / 22 | 25 / 33 |
| 79 real questions from my sessions, top 1 / top 3 | 13 / 21 | | 18 / 33 |

The written questions favored pure embeddings. The real ones did not: in daily work I ask short things like "status of [client]" or "what did we agree with [person]", where the name matters more than the meaning. Each real pair is a question I asked plus the vault page the session opened next. Only that page counts as right, even when another page would also answer, and I used the same pairs to pick the recipe, so expect lower numbers on new questions. The written set stays in my private repo as a regression test; the real pairs stay out of git. A runnable toy version of this harness is in [`examples/retrieval-eval`](../examples/retrieval-eval).

**When it fires.** The first version of the hook fired on 11.8% of my messages in a month (680 of 5,753), mostly because they contained the word "link". In a labeled sample of 40 of those messages, only 9 were real lookups. The trigger now needs a request to find something, or a factual question with a name in it. On the same sample it catches 6 of the 9 lookups and still fires on 5 of the other 31; across my messages it fires on about 3%. The hook logs that it fired, never the text of the question.

**Who else uses it.** The morning assistant through an MCP server, and the internal agents of one company through a brain search tool on their gate. Each agent's results go through that agent's own read rules, so search can't hand an agent a page its policy denies. Web-facing agents don't get the tool.

## How a new source gets added

Same four steps each time. Sessions, calls and WhatsApp all went in this way.

1. **Capture** where the data is born (transcript, call recorder, message store).
2. **Digest** with plain code: cheap, auditable, can't hallucinate. Filter noise, cap the size.
3. **File** with an LLM under written rules (schema, no duplicates, no orphan pages, secrets check), then commit.
4. **Measure** with a health sensor for that source, and write the runbook for how it fails.

## How the brain gets used

- A `SessionStart` hook injects `hot.md` plus the top of the 3 pages most related to the current folder into every session I open in my documents. Reading the brain happens by default; I don't have to remember it.
- A `UserPromptSubmit` hook runs the search above when a message looks like a lookup and injects up to 3 pages.
- Skills: semantic brain search, a weekly review that crosses the vault with ClickUp, Gmail and the calendar, call prep, braindump, end-of-session.
- The local assistant (Aura) uses `hot.md` for the business context in the morning briefing.
- An MCP server gives the Claude desktop app the same access.
