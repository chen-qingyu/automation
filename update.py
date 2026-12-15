# FileName: update.py
# Brief: Python script for updating local development tools.
# Author: 青羽 (chen_qingyu@qq.com, https://chen-qingyu.github.io/)
# CreateDate: 2025.06.08
# Copyright (C) 2025-2026

import argparse
import subprocess
import sys

from common import COLOR_START, COLOR_INFO, COLOR_FINISH, COLOR_ERROR, MIRROR

HELP_TEXT = """\
Update the local development toolchain: pip, uv, ruff, xmake, and rustup.

Uses the Aliyun PyPI mirror for pip packages.
"""


def run(args):
    print(COLOR_INFO + ' '.join(args))
    try:
        return subprocess.run(args).returncode == 0
    except FileNotFoundError:
        print(COLOR_ERROR + f'{args[0]} is not installed.')
        return False


def main():
    parser = argparse.ArgumentParser(prog='update', description=HELP_TEXT, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.parse_args()

    print(COLOR_START + 'Start update.')

    commands = (
        [sys.executable, '-m', 'pip', 'install', '--upgrade', '-i', MIRROR, 'pip'],
        [sys.executable, '-m', 'pip', 'install', '--upgrade', '-i', MIRROR, 'uv', 'ruff'],
        ['xmake', 'update'],
        ['rustup', 'update'],
    )

    failed = [cmd for cmd in commands if not run(cmd)]

    if failed:
        print(COLOR_ERROR + f'Failed ({len(failed)}): ' + ', '.join(' '.join(cmd) for cmd in failed))
        return 1

    print(COLOR_FINISH + 'Finish update.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
