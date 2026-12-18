#!/usr/bin/env python3
"""Illustrative example, written for this repo. Not the production hook.

Claude Code PostToolUse hook: every time a session writes a project memory file,
commit it to a local git repo inside that memory folder.

Why: several Claude Code sessions run in parallel and write to the same memory
folder. Without history, one session can overwrite another without anyone noticing.
With a commit per write, `git log -p` shows who changed what, and any change can be undone.

Local only: no remote, no push. Fails open on any error.
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.expanduser(os.environ.get("MEMORY_ROOT", "~/.claude/projects"))
PATTERN = re.compile("^(" + re.escape(ROOT.rstrip("/") + "/") + r"[^/]+/memory)/[^/]+\.md$")
IDENTITY = {
    "GIT_AUTHOR_NAME": "memory-snapshot", "GIT_AUTHOR_EMAIL": "memory@localhost",
    "GIT_COMMITTER_NAME": "memory-snapshot", "GIT_COMMITTER_EMAIL": "memory@localhost",
}


def git(folder, *args):
    return subprocess.run(["git", "-C", folder, *args], env={**os.environ, **IDENTITY},
                          capture_output=True, text=True, timeout=10, check=False)


try:
    event = json.load(sys.stdin)
    path = (event.get("tool_input") or {}).get("file_path") or ""
    match = PATTERN.match(path)
    if match:
        folder = match.group(1)
        if not os.path.isdir(os.path.join(folder, ".git")):
            git(folder, "init", "-q")
        git(folder, "add", "-A")
        if git(folder, "diff", "--cached", "--quiet").returncode != 0:
            git(folder, "commit", "-q", "-m", f"memory: {os.path.basename(path)}")
except Exception:
    pass
sys.exit(0)
