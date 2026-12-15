# FileName: autopip.py
# Brief: Python script for automating install/upgrade packages.
# Author: 青羽 (chen_qingyu@qq.com, https://chen-qingyu.github.io/)
# CreateDate: 2023.12.22
# Copyright (C) 2023-2026

import argparse
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

from common import COLOR_START, COLOR_FINISH, COLOR_ERROR, MIRROR

CONFIG = Path(__file__).with_name('autopip.toml')
HELP_TEXT = """\
Install, upgrade, or clean Python packages using the current interpreter.

Commands:
  install  upgrade pip, install/upgrade packages in autopip.toml, purge the pip cache
  clean    uninstall all packages in the current Python environment

Packages are read from autopip.toml next to this script.
"""


def pip(args, capture=False):
    cmd = [sys.executable, '-m', 'pip', *args]
    if capture:
        return subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    return subprocess.run(cmd)


def install_pkg(pkgs):
    """ Install or upgrade a list of packages using pip in Python. """
    print(COLOR_START + f"Start install/upgrade packages: {', '.join(pkgs)}")

    ok = True
    for args in (
        ['install', '--upgrade', '-i', MIRROR, 'pip'],
        ['install', '--upgrade', '-i', MIRROR, *pkgs],
        ['cache', 'purge'],
    ):
        if pip(args).returncode != 0:
            ok = False

    if not ok:
        print(COLOR_ERROR + 'Some pip commands failed.')
    print(COLOR_FINISH + f"Finish install/upgrade packages: {', '.join(pkgs)}")
    return ok


def clean_pkg():
    """ Clean up all installed Python packages. """
    print(COLOR_START + 'Start clean packages.')

    result = pip(['freeze'], capture=True)
    if result.returncode != 0:
        print(COLOR_ERROR + 'Error: pip freeze failed.')
        return False

    with tempfile.TemporaryDirectory() as tmp:
        freeze = Path(tmp) / 'pkgs.txt'
        freeze.write_text(result.stdout, encoding='utf-8')
        result = pip(['uninstall', '--requirement', str(freeze), '--yes'])

    if result.returncode != 0:
        print(COLOR_ERROR + 'Some packages failed to uninstall.')
    print(COLOR_FINISH + 'Finish clean packages.')
    return result.returncode == 0


def main():
    parser = argparse.ArgumentParser(prog='autopip', description=HELP_TEXT, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=['install', 'clean'])
    args = parser.parse_args()

    pkgs = tomllib.loads(CONFIG.read_text(encoding='utf-8'))['packages']

    match args.command:
        case 'install':
            return 0 if install_pkg(pkgs) else 1
        case 'clean':
            return 0 if clean_pkg() else 1


if __name__ == '__main__':
    sys.exit(main())
