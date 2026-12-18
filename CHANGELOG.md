# Changelog

## 2026-12-18

- **New page:** [docs/context-window.md](docs/context-window.md): what a long session costs, when to compact, a smaller start, and four things to copy.
- **Keeping the brain true.** Consolidation with approval cards, a weekly revisit, canonical sources, a property dictionary and a 30-question memory test with its baseline. See [docs/2-second-brain.md](docs/2-second-brain.md#keeping-it-true).
- **Shorter instructions and fewer tools.** The global rules file became a core plus topic files, the agents' instructions are 21% shorter, and 17 agents run without account connectors.

## 2026-12-17

- **Search, rebuilt and measured.** The vault search moved from plain embeddings to a hybrid served by a background service on the Mac (bge-m3 plus BM25, boost for the named person or company, penalty for superseded pages). The recipe was picked on 79 real questions from my sessions after a written test set pointed the other way. A prompt hook now injects pages only when a message looks like a lookup. It still has misses and false positives, measured on a labeled sample. See [docs/2-second-brain.md](docs/2-second-brain.md#search) and the runnable [`examples/retrieval-eval`](examples/retrieval-eval).
- **Search for agents and the assistant.** Internal agents get brain search through their gate, filtered by each agent's own read rules. The morning assistant gets it through an MCP server.
- **Codex sandbox profiles.** Policy file-name patterns now go into the profiles as sandbox globs instead of lists of files, after a profile crossed the macOS rule limit. See [docs/4-agents.md](docs/4-agents.md#two-engines).
- **Content lint.** A weekly check of the vault's content (broken links, orphans, near duplicates, decisions without owner or status), reported next to the daily health sensors.
- **New page:** [docs/lessons.md](docs/lessons.md), six failures and what each one changed.
- Numbers recounted on 2026-12-17 ([docs/numbers.md](docs/numbers.md)).

## 2026-12-15

- First public version: the five layers, guardrails, tools, numbers, and examples of two hooks and one skill.
