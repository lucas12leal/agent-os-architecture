# How the numbers were counted

Unless a row says otherwise, counts were taken on 2026-12-17 on my Mac (the first version of this repo used counts from 2026-12-15). Paths are shortened: `$VAULT` is the second-brain folder and `$AGENTOS` is the Agent OS folder.

| Number | Command |
|---|---|
| 1,168 vault pages | `find $VAULT/wiki -name "*.md" \| wc -l` |
| 313 decisions, 270 learnings, 349 sources, 172 resources, 51 projects | same `find`, per subfolder of `wiki/` |
| 256 vault commits (the first one is from 2026-06-19) | `git -C $VAULT log --oneline \| wc -l`, split by the prefix of each commit message (`poscall`, `wa-digest`, `feeder`) |
| 210 memory folders, 1,780 memory files | `find ~/.claude/projects -maxdepth 2 -type d -name memory \| wc -l` and `find ~/.claude/projects -path "*/memory/*.md" -not -path "*/.git/*" \| wc -l` |
| 4,305 session transcripts | `find ~/.claude/projects -maxdepth 2 -name "*.jsonl" \| wc -l`. Claude Code prunes old transcripts, so this number can go down (it was 4,370 two days earlier) |
| 42 personal skills | `find -L ~/.claude/skills -maxdepth 2 -name SKILL.md \| wc -l` (some skills are symlinks, hence `-L`) |
| 14 hooks, 5 events, 10 scripts | entries under `hooks` in `~/.claude/settings.json` |
| 158 Codex delegations, 148 clean | lines in the delegation log of the `delega-codex` wrapper, grouped by type and by exit code |
| 56 background jobs | `launchctl list`, filtered to my own job labels |
| 73 agent roles (34 + 39) | entries in each company's team file in `$AGENTOS` |
| 89 agent skills (32 + 57) | folders with a `SKILL.md` in each company's skills folder |
| 24 permission policy files | `$AGENTOS/policy/claude-agent*.json` |
| 22 Paperclip patches | lines in `$AGENTOS/patches/ORDEM.txt` |
| 11 health sensors plus 1 content-lint line | numbered checks in the vault health script (the lint line only informs) |
| 36 written and 79 real search questions | the search test set in `$AGENTOS` (written) and the question and page-opened pairs mined from session transcripts (real, kept out of git) |
| 518 rules, 548 paths, 564 to 171 | the macOS sandbox profile limit found by bisecting a real profile; the paths that profile denied before the fix; its total rules before and after |
| 5,536 calls, 69%, 332,000 tokens, 62%, 44% | token usage fields in my session transcripts of 2026-11-12, priced at API rates |
| 237 checks and 21 routine; 752 launches, 112 held, 60 to Codex | logs written by the compaction and subagent hooks, 2026-11-27 to 2026-12-18 |
| 0, 14 and 29 of 30 | memory test set in `$AGENTOS`, run with `claude -p` on Sonnet on 2026-12-17 |
| 59 facts: 42%, 54%, 3% | a sample of 10 of the 32 digests from the import of 2026-12-13, compared with the pages it wrote (rounded, so they add up to 99%) |
| 488 to 494 tools, now 52 to 60 | tool list at the start of agent runs, 2026-12-17 and 2026-12-18 |

These are snapshots. The vault and the memory grow every day.
