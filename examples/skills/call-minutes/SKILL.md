---
name: call-minutes
description: Illustrative example written for this repo. Turns a call transcript into short minutes and a project memory entry. Use when I say "minutes of the call", "what did we agree", or drop a transcript file.
---

# Call minutes (example skill)

## Inputs
- A transcript file, or the call record from the calls database.
- The project folder the call belongs to.

## Steps
1. Read the whole transcript before writing anything.
2. Write the minutes in this order: decisions, next steps (owner and date), open questions, numbers mentioned (with who said them).
3. Mark anything about the other side's internal situation as a hypothesis unless they stated it as fact.
4. Add one memory file to the project's memory folder: what was decided, the date, the source (call date and title). Update the one-line entry in `MEMORY.md`. If an earlier memory says something different, write the new fact and point to the old file. Don't overwrite it.
5. Show me the minutes in the chat first. Save them as a file only if I ask.

## Never
- Send the minutes to anyone. I do that.
- Copy health data, documents or personal details of other people into memory.
- Invent a date, a number or a commitment that is not in the transcript.
