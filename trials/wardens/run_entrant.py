#!/usr/bin/env python3
"""Runs one entrant of helix's Wardens trial in Zen C on libwgf: a fresh `claude -p` building the
game from helix's spec alone, with what a user of libwgf-zenc is given (an application made by
tools/new.py, the binding's docs, zc's llms.txt), under the conditions of the trial's earlier
entrants (libwgf's tools/run_entrant.py, whose zenc engine, removed at libwgf a255def4, this
replaces), so its cost and grade read beside theirs.

    python3 trials/wardens/run_entrant.py <entrant> --inputs <dir> [--helix <checkout>]
        [--model sonnet] [--hours 3] [--command CMD] [--who NAME] [--expect 60]

--inputs names what the trial's entrants share, read-only, made at the first run if it isn't
there yet:
- libwgf-zenc/: this repository's HEAD (git archive: without its history, which the entrant
  would read), less trials/;
- libwgf/: the libwgf WGF_HOME names, its parts a native build reads (bin/, cmake/, include/,
  shaders/, lib/linux-x64/, and the files at its root), copied, so a restaging of WGF_HOME
  doesn't change it under the entrant;
- pins.txt: libwgf-zenc's commit, libwgf's VERSION and api_digest, zc's version.

The entrant's directory is created (it must not be there yet unless --command is given) by
libwgf-zenc's tools/new.py, named wardens, with helix's spec.md and assets/
(docs/trials/templates/wardens/, unchanged) and brief.md, this directory's, its {DIR} the
directory, {NAME} the game's name, {HOME} the copied libwgf, {ZENC} the copied libwgf-zenc and
{ZCSHARE} zc's share directory. A directory inside a git repository is refused, as the entrant
would read its commits.

The entrant runs in a bubblewrap sandbox, as libwgf's ran: an empty home with the Claude Code
binary and the toolchains (zc among them) read-only, the inputs read-only, and only ~/.claude
(its session), its directory and its saves (.home/<name> beside it) writable; ~/.claude.json
copied in. /dev's devices, the user's /run sockets and /tmp are hidden but for a private
display's socket (helix's private_display, Xvfb drawn by Mesa on the CPU), without sound. The
JSON result (usage, cost, turns, duration) goes to result.json, as claude writes it, and the
session's totals from its transcript to transcript.json, stderr to stderr.log, the start
and end to run.log.

The runs go in ~/projects/local/trials/libwgf-zenc/<date>-wardens/ on coinspinner (each binding's
trials in ~/projects/local/trials/<binding>/), the inputs in its inputs/.

A run is a trial build of this machine's shared queue (`quiet-turn build --trial`, ~/.local/bin;
--who names the run's session, libwgf-zenc by default): it runs beside ordinary builds and up to
two other trials, never during a quiet turn (Rob's, 2026-12-11). So its wall-clock time isn't
comparable; its cost, turns and grade are. An entrant stopped at its deadline writes no result:
result.json is then made from its session's transcript, its tokens, without a cost or turns. Where quiet-turn isn't installed, or the caller holds
the machine's turn already (QUIET_TURN_HELD), it runs at once.

--command runs a shell command in the entrant's environment in place of claude, to check the
harness, without waiting for a turn. Linux only (bubblewrap, Xvfb). Python, standard library only.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
NAME = 'wardens'
FREE_GB = 20  # the disk a run requires free: its builds
ZC = Path(shutil.which('zc') or Path.home() / 'toolchains' / 'zenc' / 'bin' / 'zc')
LIBWGF_PARTS = ('bin', 'cmake', 'include', 'shaders', 'lib/linux-x64')
# Dropped from the entrant's environment, with every CLAUDE* variable: Claude Code's own session's, by
# their prefix rather than a list, so the entrant starts as a session of its own (a list missed
# CLAUDE_CODE_CHILD_NOTES_DIR).
# The entrant's tools, the only ones it has (--tools; --allowedTools only approves them): a tool
# such as Monitor woke a session after its answer, and claude's result then held that last turn alone.
TOOLS = 'Bash,Read,Write,Edit,Glob,Grep'
DROPPED = ('XAUTHORITY', 'WAYLAND_DISPLAY', 'DBUS_SESSION_BUS_ADDRESS', 'ZC_ROOT')


def log(entrant, line):
    with open(entrant / 'run.log', 'a', encoding='utf-8') as f:
        f.write(datetime.now().astimezone().isoformat(timespec='seconds') + ' ' + line + '\n')


def zc_share():
    return Path(subprocess.run([str(ZC), '--paths'], capture_output=True, text=True, check=True).stdout.split()[-1])


def make_inputs(inputs):
    """The inputs the entrants share: libwgf-zenc's HEAD, a copy of WGF_HOME's native parts, and the pins."""
    home = Path(os.environ.get('WGF_HOME', ''))
    if not (home / 'cmake' / 'wgf_app.cmake').exists():
        sys.exit('run_entrant: WGF_HOME names the libwgf the inputs are copied from')
    if subprocess.run(['git', '-C', str(ROOT), 'status', '--porcelain'], capture_output=True, text=True).stdout.strip():
        sys.exit('run_entrant: libwgf-zenc has uncommitted changes; the inputs are its HEAD')
    (inputs / 'libwgf-zenc').mkdir(parents=True)
    archive = subprocess.run(['git', '-C', str(ROOT), 'archive', 'HEAD'], capture_output=True, check=True).stdout
    subprocess.run(['tar', '-x', '-C', str(inputs / 'libwgf-zenc')], input=archive, check=True)
    shutil.rmtree(inputs / 'libwgf-zenc' / 'trials')  # the trial's own, which a user doesn't have
    for part in LIBWGF_PARTS:
        shutil.copytree(home / part, inputs / 'libwgf' / part)
    for f in home.iterdir():
        if f.is_file():
            shutil.copy(f, inputs / 'libwgf' / f.name)
    digest = json.loads((home / 'libwgf-api.json').read_text(encoding='utf-8')).get('api_digest', '?')
    head = subprocess.run(['git', '-C', str(ROOT), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout
    zc = subprocess.run([str(ZC), '--version'], capture_output=True, text=True).stdout
    (inputs / 'pins.txt').write_text(f'libwgf-zenc {head.strip()}\nlibwgf {(home / "VERSION").read_text().strip()} '
                                     f'api_digest {digest}\n{zc.strip()}\n', encoding='utf-8')


def make(entrant, inputs, helix):
    """The entrant's directory: an application by tools/new.py, helix's spec and assets, the brief."""
    zenc, home = inputs / 'libwgf-zenc', inputs / 'libwgf'
    wardens = helix / 'docs' / 'trials' / 'templates' / 'wardens'
    subprocess.run([sys.executable, str(zenc / 'tools' / 'new.py'), str(entrant), '--name', NAME, '--wgf-home', str(home)],
                   check=True, stdout=subprocess.DEVNULL)
    shutil.copytree(wardens / 'assets', entrant / 'assets', dirs_exist_ok=True)
    shutil.copy(wardens / 'spec.md', entrant / 'spec.md')
    brief = (HERE / 'brief.md').read_text(encoding='utf-8')
    for key, value in (('{DIR}', entrant), ('{NAME}', NAME), ('{HOME}', home), ('{ZENC}', zenc), ('{ZCSHARE}', zc_share())):
        brief = brief.replace(key, str(value))
    (entrant / 'brief.md').write_text(brief, encoding='utf-8')


def sandbox(entrant, inputs, claude_json):
    """bubblewrap's arguments: libwgf's entrant's walls, the inputs read-only."""
    home = Path.home()
    args = ['bwrap', '--ro-bind', '/', '/', '--dev', '/dev', '--proc', '/proc', '--tmpfs', '/tmp', '--ro-bind', '/tmp/.X11-unix',
            '/tmp/.X11-unix', '--tmpfs', f'/run/user/{os.getuid()}', '--tmpfs', str(home)]
    for path in (home / '.local/bin', home / '.local/share/claude', home / 'toolchains', inputs):
        if path.exists():
            args += ['--ro-bind', str(path), str(path)]
    for path in (home / '.claude', entrant, entrant.parent / '.home' / entrant.name):
        args += ['--bind', str(path), str(path)]
    return args + ['--file', str(claude_json.fileno()), str(home / '.claude.json'), '--unshare-pid', '--die-with-parent',
                   '--chdir', str(entrant), '--']


def environment(entrant, inputs, display):
    """The private display's environment, without sound, D-Bus, or a parent session; WGF_HOME the
    copied libwgf, zc on the PATH, and saves and a cache of the entrant's own."""
    env = dict(os.environ, DISPLAY=display['DISPLAY'], LIBGL_ALWAYS_SOFTWARE='1', XDG_SESSION_TYPE='x11',
               WGF_HOME=str(inputs / 'libwgf'))
    for k in [k for k in env if k in DROPPED or k.startswith('CLAUDE')]:
        env.pop(k)
    env['PATH'] = f'{ZC.parent}{os.pathsep}{env.get("PATH", "")}'
    home = entrant.parent / '.home' / entrant.name
    env.update(XDG_DATA_HOME=str(home / 'data'), XDG_CACHE_HOME=str(home / 'cache'))
    (home / 'data').mkdir(parents=True, exist_ok=True)
    (home / 'cache').mkdir(parents=True, exist_ok=True)
    alsa = home / 'alsa.conf'
    alsa.write_text('pcm.!default { type null }\n', encoding='utf-8')
    env.update(PULSE_SERVER='unix:/nonexistent', ALSA_CONFIG_PATH=str(alsa))
    return env


def transcript_totals(entrant):
    """The session's totals from its transcript, the newest under ~/.claude/projects for the
    entrant's directory (the path, each character but a letter or a digit a hyphen): its
    assistant messages (each id once), their summed usage, and its first and last timestamps.
    claude's own result.json can hold less than the session (a session woken after its answer
    reports that last turn alone, libwgf-beef found), so these are written beside it."""
    import re
    folder = Path.home() / '.claude' / 'projects' / re.sub(r'[^A-Za-z0-9]', '-', str(entrant))
    transcripts = sorted(folder.glob('*.jsonl'), key=lambda p: p.stat().st_mtime) if folder.is_dir() else []
    usage = {'input_tokens': 0, 'output_tokens': 0, 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': 0}
    seen, stamps = set(), []
    if transcripts:
        for line in transcripts[-1].read_text(encoding='utf-8', errors='replace').splitlines():
            try:
                entry = json.loads(line)
            except ValueError:
                continue
            if not isinstance(entry, dict):
                continue
            if entry.get('timestamp'):
                stamps.append(entry['timestamp'])
            message = entry.get('message')
            if entry.get('type') != 'assistant' or not isinstance(message, dict) or message.get('id') in seen:
                continue
            seen.add(message.get('id'))
            for key in usage:
                usage[key] += int((message.get('usage') or {}).get(key) or 0)
    return {'assistant_messages': len(seen), 'usage': usage, 'first': min(stamps) if stamps else None,
            'last': max(stamps) if stamps else None, 'transcript': str(transcripts[-1]) if transcripts else None}


def from_transcript(entrant, hours, totals):
    """result.json for an entrant stopped at its deadline, which wrote none (libwgf's, ba657276):
    the transcript's totals, without a cost or turns (no price is kept here, and claude's turns
    aren't its messages: libwgf-beef's beef.001, 54 against 64)."""
    result = {'type': 'result', 'subtype': 'error_timeout', 'is_error': True, 'duration_ms': int(hours * 3600 * 1000),
              'num_turns': None, 'total_cost_usd': None, **totals,
              'note': 'stopped at its deadline: made by run_entrant.py from the transcript'}
    (entrant / 'result.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')

def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('entrant', type=Path)
    parser.add_argument('--inputs', type=Path, required=True)
    parser.add_argument('--helix', type=Path, default=ROOT.parent / 'helix', help="helix's checkout (its Wardens template)")
    parser.add_argument('--model', default='sonnet')
    parser.add_argument('--hours', type=float, default=3)
    parser.add_argument('--command')
    parser.add_argument('--who', default='libwgf-zenc', help="the session the run is quiet-turn's")
    parser.add_argument('--expect', type=int, default=60,
                        help="the minutes quiet-turn is told the run takes (November's took 19 to 27; December's 29 to 53+)")
    args = parser.parse_args()
    queue = shutil.which('quiet-turn')
    if (queue and not args.command and not os.environ.get('WGF_ENTRANT_QUEUED')
            and 'machine' not in os.environ.get('QUIET_TURN_HELD', '').split(',')):
        os.environ['WGF_ENTRANT_QUEUED'] = '1'  # the run within the trial build doesn't queue again
        os.execv(queue, [queue, 'build', '--trial', '--who', args.who, '--expect', str(args.expect), '--note', f'Wardens entrant {args.entrant.name}', '--',
                         sys.executable, os.path.abspath(sys.argv[0]), *sys.argv[1:]])
    entrant, inputs, helix = args.entrant.resolve(), args.inputs.resolve(), args.helix.resolve()
    if not (helix / 'docs/trials/templates/wardens/spec.md').exists():
        sys.exit(f"run_entrant: {helix} doesn't have docs/trials/templates/wardens/spec.md (helix's checkout: --helix)")
    if not shutil.which('bwrap') or not shutil.which('Xvfb'):
        sys.exit('run_entrant: requires bubblewrap (bwrap) and Xvfb')
    for path in (entrant, inputs):
        probe = path if path.exists() else path.parent
        probe.mkdir(parents=True, exist_ok=True)
        if subprocess.run(['git', '-C', str(probe), 'rev-parse'], capture_output=True).returncode == 0:
            sys.exit(f'run_entrant: {path} is inside a git repository, whose commit messages the entrant would read')
    free = shutil.disk_usage(entrant.parent).free
    if free < FREE_GB * 2**30:
        sys.exit(f'run_entrant: {free / 2**30:.1f} GB free; an entrant requires {FREE_GB}')
    if not inputs.exists():
        make_inputs(inputs)
    if not entrant.exists():
        make(entrant, inputs, helix)
    elif not args.command:
        sys.exit(f'run_entrant: {entrant} is there already; an entrant starts from a directory of its own')

    sys.path.insert(0, str(helix / 'tools'))
    from private_display import private_display
    with private_display(1280, 720) as display:
        env = environment(entrant, inputs, display)
        with open(Path.home() / '.claude.json', 'rb') as claude_json:
            wrap = sandbox(entrant, inputs, claude_json)
            fds = (claude_json.fileno(),)
            if args.command:
                return subprocess.run(wrap + ['bash', '-c', args.command], env=env, pass_fds=fds).returncode
            log(entrant, 'start')
            brief = (entrant / 'brief.md').read_text(encoding='utf-8')
            command = ['claude', '-p', brief, '--model', args.model, '--output-format', 'json',
                       '--tools', TOOLS, '--allowedTools', TOOLS]
            with open(entrant / 'result.json', 'w') as out, open(entrant / 'stderr.log', 'w') as err:
                try:
                    code = subprocess.run(wrap + command, env=env, stdout=out, stderr=err, pass_fds=fds,
                                          timeout=args.hours * 3600).returncode
                except subprocess.TimeoutExpired:
                    code = 'timeout'
            totals = transcript_totals(entrant)
            (entrant / 'transcript.json').write_text(json.dumps(totals, indent=2) + '\n', encoding='utf-8')
            if code == 'timeout':  # result.json closed, empty: made from the transcript
                from_transcript(entrant, args.hours, totals)
            log(entrant, f'end exit {code}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
