# Examples

Small, generic examples written for this repo to show the patterns. They are not my production files, which contain paths, client rules and integrations that stay private.

| File | What it shows |
|---|---|
| [`hooks/block_em_dash.py`](hooks/block_em_dash.py) | A `PreToolUse` hook that refuses a write and tells Claude why, so it rewrites. Fails open. |
| [`hooks/memory_snapshot.py`](hooks/memory_snapshot.py) | A `PostToolUse` hook that commits every project memory write to a local git repo. |
| [`hooks/settings.example.json`](hooks/settings.example.json) | How the two hooks are registered in `~/.claude/settings.json`. |
| [`skills/call-minutes/SKILL.md`](skills/call-minutes/SKILL.md) | The shape of a skill: when to use it, steps, and what it must never do. |
| [`retrieval-eval/`](retrieval-eval) | How I test vault search, in miniature: BM25, a character-trigram stand-in for embeddings, and a hybrid (rank fusion, a boost for the named entity, a penalty for superseded pages unless the question asks for history), scored top 1 and top 3. Toy pages, no dependencies, no embedding model. |

Quick test of the first hook:

```bash
printf '%s\n' '{"tool_name":"Write","tool_input":{"file_path":"note.md","content":"one \u2014 two"}}' \
  | python3 examples/hooks/block_em_dash.py
```

It prints a `deny` decision. Without the dash it prints nothing.

Retrieval eval on the toy pages:

```bash
python3 examples/retrieval-eval/eval.py
```

On the 9 toy questions, keywords and trigrams each get 7 in first place and the hybrid gets 9. The two misses are the cases from my real data: a short "status of [name]" question, and a current decision competing with the one it replaced. The toy numbers say nothing about production search quality.
