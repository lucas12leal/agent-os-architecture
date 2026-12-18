# Context window

The context window is how much a model can work with at once, measured in tokens (pieces of words). Each time you send a message, the model reads the whole conversation again. So a long session uses more of your plan on every turn, and old material competes with what matters now. This page covers how I keep sessions light, with the measurements behind each rule.

## What I measured

I read one full day of my own transcripts (2026-11-12, 5,536 model calls) and estimated what they would cost at API rates (I pay a flat subscription, so this shows weight, not a bill):

- 69% of the cost was the model re-reading context it had already seen.
- The average call carried about 332,000 tokens.
- Calls above 300,000 tokens made up 62% of the cost.
- A new session started at about 146,000 tokens before I typed anything: system prompt, tool lists, skills, rules, memory.
- Subagents were 44% of the cost, and almost all of them ran on the strongest model.

Context the model had already seen was 69% of that estimate, so the size of each session became the thing to fix.

## When to compact

Compacting replaces the conversation with a summary. Do it too early and a complex discussion loses detail; too late and every turn is heavy. So the rule depends on the kind of work:

| Context size | What happens |
|---|---|
| Below 400k tokens | No check |
| At 400k and 500k | A hook (a script that runs on its own) sends the first request and the last 8 messages to a small model that classifies the work. If it is routine, Claude suggests compacting with a focus on what matters next, or a new session |
| At 600k | Automatic compaction, for any session |

These sizes are for a 1M-token window. With a smaller window, think in percentages: check at 40% and 50%, compact at 60%.

The hook only suggests. From 2026-11-27 to 2026-12-18 it ran 237 checks across 119 sessions, and 21 of those checks came back as routine work. Complex sessions run to 600k on purpose.

## Habits that keep a session light

- **One subject per session.** When a delivery is done and the session is past about 300k tokens, I start a new one.
- **A handoff note first.** Before closing, the session writes state, files and next step to the project memory. The new session reads that instead of the old conversation.
- **Images go to a subagent.** A subagent is a separate worker with its own context. It looks at the screenshots and returns text. An image enters the main session only when I need to see it to decide.
- **Long output goes to a file.** The session reads the part it needs.
- **A meter in the status line.** It shows the context size in zones, so I see it while I work.

## A smaller start

Everything loaded at the start is paid for on every turn.

**Rules file.** My global `CLAUDE.md` had grown to 16,562 bytes. On 2026-12-17 I cut it to 7,020: a core that always loads, plus 6 topic files that Claude opens when the subject comes up (messages, pages, subagents, tools, memory, folder map). I ran the same 30 memory questions before and after. With search available, both runs got 29 of 30, and the second cost 16% less. With only the startup context, the score went from 14 to 13.

**Memory index.** Claude Code loads only the first 200 lines or 25 KB of a memory index and leaves the rest out. The index now has one short line per note, and big topics get their own sub-index.

**Tools.** An agent can be shown hundreds of connector tools it is not allowed to use. Blocking them in the permission list does not remove them from the context. Turning connectors off for that agent does. On 2026-12-18 I did this for 17 agents, after checking which tools each one had really used: a session now opens with 52 to 60 tools instead of 488 to 494.

**Agent instructions.** I shortened the shared rules and rewrote two roles around a goal, required checks and success criteria. The team's instructions are now 21% shorter, in characters. The same 25 behavior tests, 48 runs each time, passed in full before and after.

## Subagents

A subagent has its own context, so it keeps the main session clean. It also starts from zero and pays its own startup cost.

- One subagent per unit of work, and one final review per delivery.
- The model is chosen per task: strongest for judgment, cheaper for work that is already decided.
- A hook checks every launch. From 2026-11-27 to 2026-12-18 it saw 752 launches, held 112 once to ask for an explicit model, and pointed 60 to Codex.

## If you copy only four things

1. One conversation per subject.
2. Before you close a long one, ask for a note with state, files and next step. Start the next one from that note.
3. Keep the rules file under 200 lines. Move what is only needed sometimes into separate files, and say in the rules when to open each one.
4. Write 5 questions you know the answers to. Ask them in a new conversation after every change to your setup.
