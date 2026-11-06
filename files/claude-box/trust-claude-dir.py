#!/usr/bin/env python3
"""Mark a directory as trusted in ~/.claude.json, so an unattended Claude session
started there doesn't wait at the trust prompt.

Writes nothing if it's already set, so a run never touches the file under a
running session. Prints "changed" if it wrote.
"""
import json
import os
import sys
import tempfile

path = os.path.realpath(os.path.expanduser("~/.claude.json"))
directory = sys.argv[1]

try:
    with open(path) as f:
        config = json.load(f)
except FileNotFoundError:
    config = {}

project = config.setdefault("projects", {}).setdefault(directory, {})
if project.get("hasTrustDialogAccepted") is True:
    sys.exit(0)
project["hasTrustDialogAccepted"] = True

fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".claude.json.")
try:
    with os.fdopen(fd, "w") as f:
        json.dump(config, f, indent=2)
    os.chmod(tmp, 0o600)
    os.replace(tmp, path)
except BaseException:
    os.unlink(tmp)
    raise
print("changed")
