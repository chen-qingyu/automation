# FileName: autoapp.py
# Brief: Python script for automating install applications.
# Author: 青羽 (chen_qingyu@qq.com, https://chen-qingyu.github.io/)
# CreateDate: 2023.09.27
# Copyright (C) 2023-2026

import argparse
import platform
import subprocess
import sys
import tomllib
import webbrowser
from pathlib import Path

from common import COLOR_START, COLOR_INFO, COLOR_FINISH, COLOR_ERROR

CONFIG = Path(__file__).with_name('autoapp.toml')
NO_UPDATE = 0x8A15002B  # winget: no applicable update found
HELP_TEXT = """\
Install, update, or check applications listed in autoapp.toml (next to this script).

Commands:
  install  install via winget, or open the manual URL
  update   update via winget, or open the manual URL
  check    check availability via winget; exits non-zero if unavailable

Windows only.
"""


def winget(args, capture=False):
    try:
        if capture:
            return subprocess.run(['winget', *args], capture_output=True, text=True, encoding='utf-8', errors='replace')
        return subprocess.run(['winget', *args])
    except FileNotFoundError:
        print(COLOR_ERROR + 'winget is not installed.')
        sys.exit(1)


def process_command(command, apps):
    failed = []

    for i, app in enumerate(apps, 1):
        name, method = app['name'], app['method']
        print(COLOR_START + f'({i}/{len(apps)}) Start {command} {name}...')

        match (command, method):
            case ('install', 'winget'):
                if winget(['list', '--exact', '--id', app['id']], capture=True).returncode == 0:
                    print(COLOR_INFO + f'{name} is already installed.')
                elif winget(['install', '--exact', '--id', app['id'], '--source', 'winget']).returncode != 0:
                    failed.append(name)

            case ('update', 'winget'):
                if winget(['upgrade', '--exact', '--id', app['id']]).returncode not in (0, NO_UPDATE):
                    failed.append(name)

            case ('install' | 'update', 'manual'):
                webbrowser.open(app['url'])
                input(COLOR_INFO + f'Please {command} {name} manually.')

            case ('check', 'winget'):
                if winget(['show', '--exact', '--id', app['id'], '--source', 'winget'], capture=True).returncode == 0:
                    print(COLOR_INFO + f'{name} is available via winget.')
                else:
                    print(COLOR_ERROR + f'{name} was not found in winget.')
                    failed.append(name)

            case ('check', 'manual'):
                if winget(['search', name, '--source', 'winget']).returncode == 0:
                    print(COLOR_INFO + f'{name} is available via winget.')
                else:
                    print(COLOR_ERROR + f'{name} was not found in winget.')
                    failed.append(name)

            case _:
                print(COLOR_ERROR + 'Error: Wrong method.')
                failed.append(name)

        print(COLOR_FINISH + f'Finish {command} {name}.\n')

    if failed:
        label = 'Not available' if command == 'check' else 'Failed'
        print(COLOR_ERROR + f'{label} ({len(failed)}): ' + ', '.join(failed))
        return 1

    return 0


def main():
    if platform.system() != 'Windows':
        print(COLOR_ERROR + 'This script only supports Windows.\n')
        return 1

    parser = argparse.ArgumentParser(prog='autoapp', description=HELP_TEXT, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=['install', 'update', 'check'])
    args = parser.parse_args()

    apps = tomllib.loads(CONFIG.read_text(encoding='utf-8'))['apps']

    return process_command(args.command, apps)


if __name__ == '__main__':
    sys.exit(main())
