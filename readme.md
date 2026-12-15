# Automation

Some convenient automation scripts written in Python (Python >= 3.12).

The `auto*.py` scripts read their TOML file from the same directory, so they can be run from anywhere. Run any script with `--help` for command details. `colorama` is installed automatically if missing.

## AutoApp

- `autoapp.py`: install, update, or check applications listed in `autoapp.toml` (Windows only).
- Usage: `python autoapp.py <install|update|check>`.
- `check` exits non-zero if any application is not available via winget.
- Manual entries open their URL and wait for the user.

## AutoGit

- `autogit.py`: batch manage the Git repositories listed in `autogit.toml`.
- Usage: `python autogit.py <status|clone|push|pull|clean|remote|gc> [-r NAME] [--dry-run]`.
- `-r/--repo` can be repeated; `--dry-run` only prints commands.

## AutoPip

- `autopip.py`: install/upgrade packages listed in `autopip.toml`, or uninstall all installed packages.
- Usage: `python autopip.py <install|clean>`.
- Uses the current Python interpreter (`sys.executable`) and the Aliyun PyPI mirror.
- `clean` uninstalls all packages in the current Python environment; use with care.

## Update

- `update.py`: update pip, uv, ruff, xmake, and rustup.
- Usage: `python update.py`.
