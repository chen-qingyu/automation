# Automation

Some convenient automation scripts written in Python.

## AutoApp

- autoapp.py: Python script for automating install/upgrade applications.
- autoapp.toml: List of applications that need to be installed/upgraded.
- Usage: `python autoapp.py <install|update|check>`.

## AutoGit

- autogit.py: Python script for automating batch manage git repositories.
- autogit.toml: List of git repositories.
- Usage: `python autogit.py <status|clone|push|pull|clean|remote|gc> [-r NAME] [--dry-run]`.
- `-r/--repo` filters by repository name and can be repeated; `--dry-run` only prints commands.

## AutoPip

- autopip.py: Python script for automating install/upgrade Python's packages.
- autopip.toml: List of Python's packages that need to be installed/upgraded.
- Usage: `python autopip.py <install|clean>`.
