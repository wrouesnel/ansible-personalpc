# Ansible Personal PC

This is my personal PC setup and homogenization library.

## New Workstation Deployment Process

New Workstations consist of a bare Ubuntu Install running Cinnamon.

Before the first run, copy `inventory/group_vars/all/local.yml.example` to
`local.yml` in the same directory and fill in the settings for this machine
(GitHub token, desktop environment, network domain...). `local.yml` is
git-ignored; keep secrets and internal names there.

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

## Commit hooks

Run `./autogen.sh` to install the git hooks. The pre-commit hook scans staged
changes with [gitleaks](https://github.com/gitleaks/gitleaks), which
`gitleaks.yml` installs.

## Usage

This library is now based on `uv`.