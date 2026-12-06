#!/usr/bin/env python3
"""Creates a new Zen C application on libwgf from templates/zen-c: CMake for the desktop and the
web, and a desktop host that hot reloads its game code (-DHOT_RELOAD=ON).

    tools/new.py <dir> [--wgf-home <libwgf>] [--name NAME]

The application is built against the libwgf WGF_HOME names, an environment variable: an
unpacked release of libwgf, or a libwgf checkout's dist/. --wgf-home (default: WGF_HOME) names
the libwgf whose headers are read by zc's language server (zenc.server.json).

Python, as all of libwgf-zenc's tooling is (docs/CONVENTIONS.md says why). Windows, macOS, and Linux.
"""

import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / 'templates' / 'zen-c'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('dir', help='the new application\'s directory (new, or empty)')
    ap.add_argument('--name', help='its name (default: the directory\'s)')
    ap.add_argument('--wgf-home', default=os.environ.get('WGF_HOME'),
                    help='a libwgf, for zc\'s language server (default: WGF_HOME)')
    args = ap.parse_args()
    if not args.wgf_home:
        ap.error('--wgf-home (or WGF_HOME): a libwgf, an unpacked release or a checkout\'s dist/')
    dest = Path(args.dir).resolve()
    name = args.name or dest.name
    if not name.replace('-', '').replace('_', '').isalnum():
        ap.error(f'"{name}" isn\'t a name of letters, digits, - and _ (--name)')
    if dest.exists() and any(dest.iterdir()):
        ap.error(f'{dest} isn\'t empty: an application is created in a new directory')
    home = Path(args.wgf_home).resolve()
    if not (home / 'cmake' / 'wgf_app.cmake').exists():
        ap.error(f'{home} isn\'t a libwgf: it doesn\'t have cmake/wgf_app.cmake (--wgf-home)')
    values = {
        '@NAME@': name,
        '@WGF_ZENC@': ROOT.as_posix(),
        '@WGF_HOME@': home.as_posix(),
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
    print(f'new.py: {name} created in {dest}. To build it there, with WGF_HOME set: `cmake -B build`, '
          f'then `cmake --build build` (-DHOT_RELOAD=ON adds its hot reload host; its README has more)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
