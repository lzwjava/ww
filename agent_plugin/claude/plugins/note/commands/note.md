---
description: Queue the last (or Nth) assistant response to the ww note queue for the blog
argument-hint: "[N] [--title \"Title\"] [-p|--private]"
allowed-tools: Bash(python3:*)
---

!`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/note.py" --session "${CLAUDE_SESSION_ID}" $ARGUMENTS`

Report the output above to the user in one short line. Do nothing else.
