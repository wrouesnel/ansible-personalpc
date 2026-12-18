#!/usr/bin/env python3
"""Add a command hook to ~/.claude/settings.json, keeping the others:

  claude-hook.py EVENT COMMAND          add it unless it's there
  claude-hook.py --remove EVENT COMMAND take it out again

A hook counts as there if a hook of EVENT runs exactly COMMAND. Writes
nothing if there's nothing to change, so a run never touches the file under a
running session. Prints "changed" if it wrote.
"""
import json
import os
import sys
import tempfile

args = sys.argv[1:]
remove = bool(args) and args[0] == "--remove"
if remove:
    args = args[1:]
if len(args) != 2:
    sys.exit(__doc__)
event, command = args
path = os.path.realpath(os.path.expanduser("~/.claude/settings.json"))

try:
    with open(path) as f:
        settings = json.load(f)
except FileNotFoundError:
    settings = {}

groups = settings.setdefault("hooks", {}).setdefault(event, [])
present = any(h.get("command") == command
              for g in groups for h in g.get("hooks", []))
if present != remove:
    sys.exit(0)
if remove:
    for g in groups:
        g["hooks"] = [h for h in g.get("hooks", []) if h.get("command") != command]
    groups[:] = [g for g in groups if g.get("hooks")]
    if not groups:
        del settings["hooks"][event]
else:
    groups.append({"hooks": [{"type": "command", "command": command}]})

fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".settings.json.")
try:
    with os.fdopen(fd, "w") as f:
        json.dump(settings, f, indent=2)
        f.write("\n")
    os.chmod(tmp, 0o600)
    os.replace(tmp, path)
except BaseException:
    os.unlink(tmp)
    raise
print("changed")
