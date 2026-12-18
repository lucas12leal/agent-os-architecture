#!/usr/bin/env python3
"""Illustrative example, written for this repo. Not the production hook.

Claude Code PreToolUse hook: refuse to write an em dash or en dash into prose files.
Register it for the Write and Edit tools (see settings.example.json).

Claude Code sends the tool call as JSON on stdin. To refuse, the hook prints a JSON
decision; Claude sees the reason and rewrites the text. Any internal error lets the
call through, so a bug here never blocks work.
"""
import json
import os
import sys

DASHES = ("\u2014", "\u2013")  # em dash, en dash
PROSE = (".md", ".html", ".txt")


def deny(reason):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }))
    sys.exit(0)


try:
    event = json.load(sys.stdin)
    tool_input = event.get("tool_input") or {}
    path = tool_input.get("file_path") or ""
    if not path.lower().endswith(PROSE):
        sys.exit(0)
    text = tool_input.get("content") or tool_input.get("new_string") or ""
    if any(d in text for d in DASHES):
        deny(f"{os.path.basename(path)}: house style has no em or en dashes. "
             "Use a comma, a colon or parentheses, then write again.")
except Exception:
    pass
sys.exit(0)
