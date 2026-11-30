#!/usr/bin/env python3
"""A new Zen C program on libwgf, from templates/zen-c: CMake for the desktop and the web, and a
desktop host that hot reloads its game code (-DHOT_RELOAD=ON).

    tools/new.py <dir> --wgf-home <libwgf>/out [--name NAME]

--wgf-home is a libwgf's staged variants (its out/, which libwgf's tools/stage_variant.py
fills): the program builds against <wgf-home>/<platform>/<debug|release> by default
(-DWGF_OUT=<variant> names another). WGF_HOME, from the environment, when it isn't given.

Python for now, not Zen C: a tool in Zen C would run with `zc run`, and zc's `run` passes the
program no arguments yet (it reads them as more sources), so it would have to be built first,
into a program per platform. It moves to Zen C once zc's `run` passes them. Windows, macOS, and Linux.
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / 'templates' / 'zen-c'


def native_platform():
    if sys.platform == 'win32' or sys.platform in ('cygwin', 'msys'):
        return 'windows-x64-mingw'
    if sys.platform == 'darwin':
        return 'macos-arm64'  # libwgf's only macOS variant
    return 'linux-x64'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('dir', help='the new program\'s directory (new, or empty)')
    ap.add_argument('--name', help='its name (default: the directory\'s)')
    ap.add_argument('--wgf-home', default=os.environ.get('WGF_HOME'),
                    help='a libwgf\'s staged variants, its out/ (default: WGF_HOME)')
    args = ap.parse_args()
    if not args.wgf_home:
        ap.error('--wgf-home (or WGF_HOME): a libwgf\'s out/, where its variants are staged')
    dest = Path(args.dir).resolve()
    name = args.name or dest.name
    if not name.replace('-', '').replace('_', '').isalnum():
        ap.error(f'"{name}" isn\'t a name of letters, digits, - and _ (--name)')
    if dest.exists() and any(dest.iterdir()):
        ap.error(f'{dest} isn\'t empty: a program starts in a new directory')
    home = Path(args.wgf_home).resolve()
    if not home.is_dir():
        ap.error(f'{home}: no such directory (--wgf-home)')
    values = {
        '@NAME@': name,
        '@WGF_ZENC@': ROOT.as_posix(),
        '@WGF_HOME@': home.as_posix(),
        '@WGF_OUT@': (home / native_platform() / 'debug').as_posix(),  # zc's language server's
    }
    for path in sorted(TEMPLATE.rglob('*')):
        target = dest / path.relative_to(TEMPLATE)
        if path.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError:
            shutil.copyfile(path, target)
            continue
        for k, v in values.items():
            text = text.replace(k, v)
        target.write_text(text, encoding='utf-8', newline='')
    print(f'new.py: {name} made in {dest}. In it, `cmake -B build` and then `cmake --build build` build it '
          f'(-DHOT_RELOAD=ON for its hot reload host; its README says more)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
