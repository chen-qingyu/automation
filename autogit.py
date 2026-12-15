# FileName: autogit.py
# Brief: Python script for automating batch manage git repositories.
# Author: 青羽 (chen_qingyu@qq.com, https://chen-qingyu.github.io/)
# CreateDate: 2022.02.11
# Copyright (C) 2022-2026

import argparse
import shlex
import subprocess
import sys
import tomllib
from pathlib import Path

from common import COLOR_START, COLOR_INFO, COLOR_FINISH, COLOR_ERROR

CONFIG = Path(__file__).with_name('autogit.toml')
GIT_OPTIONS = {
    'status': [],
    'push': [],
    'pull': [],
    'clean': ['-d', '-f', '-x'],
    'remote': ['--verbose'],
    'gc': ['--aggressive'],
}
HELP_TEXT = """\
Batch manage the Git repositories listed in autogit.toml (next to this script).

Commands:
  status  show the working tree status of each repository
  clone   clone missing repositories and configure their push URLs
  push    push each repository to its remotes
  pull    pull each repository
  clean   remove untracked and ignored files
  remote  show the remotes of each repository
  gc      run aggressive garbage collection

Examples:
  autogit status
  autogit push -r pyinrs -r hellods
  autogit push --dry-run
"""


def git(args, cwd=None, dry_run=False):
    """Run a git command and return whether it succeeded."""
    cmd = ['git', *args]

    if dry_run:
        print(COLOR_INFO + shlex.join(cmd))
        return True

    return subprocess.run(cmd, cwd=cwd).returncode == 0


def main():
    parser = argparse.ArgumentParser(
        prog='autogit',
        description=HELP_TEXT,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument('command', choices=['status', 'clone', 'push', 'pull', 'clean', 'remote', 'gc'])
    parser.add_argument('-r', '--repo', action='append', default=[], metavar='NAME', help='only process repositories with this name (repeatable)')
    parser.add_argument('--dry-run', action='store_true', help='print commands without executing them')
    args = parser.parse_args()

    repos = tomllib.loads(CONFIG.read_text(encoding='utf-8'))['repos']

    if args.repo:
        names = {name.lower() for name in args.repo}
        repos = [repo for repo in repos if Path(repo['path']).name.lower() in names]

        if not repos:
            print(COLOR_ERROR + f'No repository named: {", ".join(args.repo)}')
            return 1

    return process_command(repos, args.command, args.dry_run)


def process_command(repos, command, dry_run=False):
    print(COLOR_START + f'Start {command}.')
    failed = []

    for i, repo in enumerate(repos, 1):
        path = Path(repo['path'])
        print(COLOR_INFO + f'({i}/{len(repos)}) {command} {path}:')

        if command == 'clone':
            if path.exists():
                print(f'{path} already exists.')
                continue

            upstream = repo['remote'][repo['upstream']]

            if not git(['clone', upstream, str(path)], dry_run=dry_run):
                failed.append(path)
                continue

            for url in repo['remote'].values():
                if not git(['remote', 'set-url', '--add', '--push', 'origin', url], cwd=path, dry_run=dry_run):
                    failed.append(path)
                    break
            continue

        if not path.exists():
            print(COLOR_ERROR + f'{path} does not exist.')
            failed.append(path)
            continue

        if not git([command, *GIT_OPTIONS[command]], cwd=path, dry_run=dry_run):
            failed.append(path)

    print(COLOR_FINISH + f'Finish {command}.')

    if failed:
        print(COLOR_ERROR + f'Failed ({len(failed)}): ' + ', '.join(map(str, failed)))
        return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())
