#!/usr/bin/env python3
"""Grades one Wardens run as helix grades (its docs/trials/README.md, "Recording"): helix's
take_screenshots.py on the run's application, then a fresh `claude -p` with helix's
review-brief.md, from the application's source and its screenshots, reading no notes.

    python3 trials/wardens/grade.py <run> [--helix <checkout>] [--model sonnet] [--who NAME]
        --title            only grading/title.png, to find the Play button on
        --click X,Y        every shot, Play clicked at X,Y; then the review

take_screenshots.py runs native/wardens, linked here to the run's build/wardens. The review
brief is helix's with one change: the source it names is the run's `.zc` files (the brief names
C's and Haxe's). It runs beside the run, not in it, so that the run's CLAUDE.md isn't read. Its JSON result goes to grading/review.json, the grades to grading/grades.md.

--click's shots, all of a run's timed ones (redos included), are one quiet turn of the machine
(quiet-turn run --expect 10: Rob's, one quiet run a run graded), as they are taken at set times.
--title's still, 4 s after start, isn't timed, and is taken on a private display without a turn;
the review doesn't take one either. Linux only. Python, standard library only.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE_OLD = 'its `.c` and `.h` files, or its `.hx` files'
SOURCE_NEW = 'its `.zc` files under `src/`'


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('run', type=Path)
    parser.add_argument('--helix', type=Path, default=ROOT.parent / 'helix')
    parser.add_argument('--model', default='sonnet')
    parser.add_argument('--who', default='libwgf-zenc')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--title', action='store_true')
    group.add_argument('--click')
    args = parser.parse_args()
    run, helix = args.run.resolve(), args.helix.resolve()
    wardens = helix / 'docs' / 'trials' / 'templates' / 'wardens'
    app = run / 'build' / 'wardens'
    if not app.exists():
        sys.exit(f'grade: {app} is not there (the run built nothing)')
    (run / 'native').mkdir(exist_ok=True)
    link = run / 'native' / 'wardens'
    if not link.exists():
        link.symlink_to(Path('..') / 'build' / 'wardens')

    shots = [sys.executable, str(helix / 'docs' / 'trials' / 'tools' / 'take_screenshots.py'), str(run), '--helix', str(helix)]
    if args.click:
        shots += ['--click', args.click]
    queue = shutil.which('quiet-turn')
    if args.click and queue and 'machine' not in os.environ.get('QUIET_TURN_HELD', '').split(','):
        shots = [queue, 'run', '--who', args.who, '--expect', '10', '--note', f'Wardens grading shots {run.name}', '--'] + shots
    code = subprocess.run(shots, cwd=run).returncode
    if code != 0 or args.title:
        return code

    brief = (wardens / 'review-brief.md').read_text(encoding='utf-8')
    if SOURCE_OLD not in brief:
        sys.exit("grade: helix's review-brief.md no longer names the source as expected; its change here is to be revised")
    brief = brief.replace(SOURCE_OLD, SOURCE_NEW).replace('{HELIX}', str(helix)).replace('{RUN}', str(run))
    env = {k: v for k, v in os.environ.items() if not k.startswith('CLAUDE')}
    with open(run / 'grading' / 'review.json', 'w') as out:
        code = subprocess.run(['claude', '-p', brief, '--model', args.model, '--output-format', 'json',
                               '--allowedTools', 'Read,Glob,Grep,Write'], cwd=run.parent, env=env, stdout=out).returncode
    print((run / 'grading' / 'grades.md').read_text(encoding='utf-8').strip().splitlines()[-1]
          if (run / 'grading' / 'grades.md').exists() else 'grade: no grades.md')
    return code


if __name__ == '__main__':
    sys.exit(main())
