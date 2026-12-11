#!/usr/bin/env python3
"""Set one key in ~/.claude/settings.json: claude-setting.py KEY JSON-VALUE.
A dotted KEY (permissions.defaultMode) sets a key inside an object.

Writes nothing if it already has that value, so a run never touches the file
under a running session. Other keys are kept. Prints "changed" if it wrote.
"""
import json
import os
import sys
import tempfile

key, value = sys.argv[1], json.loads(sys.argv[2])
path = os.path.realpath(os.path.expanduser("~/.claude/settings.json"))

try:
    with open(path) as f:
        settings = json.load(f)
except FileNotFoundError:
    settings = {}

*parents, last = key.split(".")
obj = settings
for k in parents:
    if not isinstance(obj.get(k), dict):
        obj[k] = {}
    obj = obj[k]
if last in obj and obj[last] == value:
    sys.exit(0)
obj[last] = value

os.makedirs(os.path.dirname(path), mode=0o700, exist_ok=True)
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
