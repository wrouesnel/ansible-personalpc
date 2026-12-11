# Ansible Personal PC

This is my personal PC setup and homogenization library.

## New Workstation Deployment Process

New Workstations consist of a bare Ubuntu Install running Cinnamon.

Before the first run, give the machine its settings (GitHub token, desktop
environment, network domain...), starting from
`inventory/group_vars/all/local.yml.example`. They hold internal names, so
keep them out of this public repo in one of two ways:

- **A settings repo (preferred):** a private git repo laid out as an Ansible
  inventory, cloned or symlinked to `local/` in this checkout (git-ignored).
  `ansible.cfg` loads it as a second inventory source, so its
  `group_vars/all/*.yml` override `defaults.yml`:

      local/
        hosts.yml              # stub, "all: {}" - makes it an inventory source
        group_vars/all/local.yml

      git clone <your-settings-repo> local

  The settings stay versioned with the machine instead of only in this
  checkout. Without a `local/`, runs warn that it can't be parsed and use the
  defaults.
- **A local file:** copy the example to `local.yml` next to it. It's
  git-ignored, and a settings repo overrides it.

Each machine is one of three variants, chosen by the `machine_variant`
variable (set it in `local.yml` or with `-e machine_variant=console-only`):

- `desktop` (default) - a physical workstation with a desktop environment.
- `remote-desktop` - a desktop used over X2Go.
- `console-only` - command line tools only.

Each variant enables a set of features (`machine_variant_features` in
`defaults.yml`), which decide the playbooks `site.yml` runs. Adjust them per
machine with `machine_features_enabled` and `machine_features_disabled`.

The desktop environment is chosen by the `desktop_environment` variable
(default `cinnamon`, also `mate`) - set it in `local.yml` or with
`-e desktop_environment=mate`.

## Agent hosts

Set `claude_box: true` to run a Claude Code coordinator at boot, in a byobu-tmux
session named `<hostname>-agent-coordinator`, for the user running the playbook.
Its working directory is `~/claude`, so its files stay out of that user's home.
It resumes its last conversation at boot and brings back the other sessions that
were running, and the OOM killer picks it last.
Every Claude session that user runs starts with Remote Control on
(`remoteControlAtStartup`); set `claude_remote_control_at_startup: false` to
leave that to each session.
It runs with `--permission-mode bypassPermissions`, and that user gets
passwordless sudo for good, so only enable this on a machine meant to be run by
agents.
That user then runs `claude-box-login` once to sign in. The session starts by
itself after that. To stop it for good, disable both `claude-coordinator.service`
and `claude-coordinator.path` with `systemctl --user`.

`claude-box-sessions` starts, lists, finds and resumes sessions the way the
coordinator does: a new project or a git worktree under `~/src`, in detached
byobu-tmux, with each action logged. It's rate-limited, never stops a session,
and only resumes the ones it started. It comes with `claude_box`;
`claude_box_sessions: true` installs it without the coordinator, and
`claude_box_sessions_mcp: true` registers it as an MCP server for every
session. Its behaviour on a given machine (sessions table, trust prompt,
fresh groups, permission mode) is set by the `claude_box_sessions_*`
variables in `defaults.yml`. Run `claude-box-sessions --help` for details.

`passwordless_sudo: true` gives that user passwordless sudo on its own, for a
machine agents run without the coordinator.

## Commit hooks

Run `./autogen.sh` to install the git hooks. The pre-commit hook scans staged
changes with [gitleaks](https://github.com/gitleaks/gitleaks), which
`gitleaks.yml` installs.

## Usage

This library is now based on `uv`.