#!/usr/bin/env python3
"""Runs libwgf-zenc's checks against a libwgf (a WGF_HOME, with a headless variant staged):

  generated  bindings/zenc/libwgf-api.json is the libwgf's libwgf-api.json, and wgf.zc,
             llms.txt (the index for agents) and calls.txt (each call's lines) are as generated from it by tools/gen_binding.py.
  binding    the binding's test (bindings/zenc/test/main.zc) is built with CMake, as any Zen C
             application on libwgf is (its CMakeLists.txt), against the debug-headless variant,
             and run. It is also transpiled for tcc (zc --cc tcc) and compiled by zc's own tcc,
             the one a module is compiled with for hot reload. Every prototype zc emits is
             checked by the C compiler against the header's. The network test
             (bindings/zenc/test/net.zc), built beside it, is run against wgf-echo, libwgf's
             test server (the WGF_HOME's bin/<os>-<cpu>/), started for it: libwgf's WebSocket and
             WebTransport clients, and a listener of the test's own. Skipped where a WGF_HOME
             doesn't stage wgf-echo for this system.
  zc-check   `zc check` of every Zen C entry point here that imports the binding (the
             binding's test, the template, the examples): a type zc refuses (one kind of handle for
             another, a function for a callback), what zc 0.6 refuses to build, at its .zc line.
             zc 0.5 builds these with a warning; zc check refuses them. An undefined name isn't
             reported by zc check in a file that includes a C header (it may be C's), so it is
             left to the C compiler.

    tools/check.py [--wgf <libwgf>] [--only generated,binding,zc-check]   (--wgf: default WGF_HOME)

zc is the one on PATH, or ZC. cmake is the one on PATH. tcc is zc's own (in `zc --tcc-dir`),
or the one on PATH for a zc that doesn't provide one. ZC_ROOT and ZC_TCC_DIR, when set, are
preferred by zc to its own standard library and tcc: a warning is printed when either names
another zc's, since that zc's std and tcc are then checked instead. Exits 1 when a check fails.

Python, as all of libwgf-zenc's tooling is (docs/CONVENTIONS.md says why). Windows, macOS, and Linux.
"""

import argparse
import os
import platform
import queue
import shutil
import subprocess
import sys
import tempfile
import threading

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
STEPS = ('generated', 'binding', 'zc-check')

# Zen C entry points checked by zc-check, each from its own directory, as it is built
ZC_CHECKED = ('bindings/zenc/test/main.zc', 'bindings/zenc/test/net.zc',
              'templates/zen-c/src/main.zc', 'templates/zen-c/src/main-hotreload.zc',
              'examples/asteroids/src/main_release.zc', 'examples/asteroids/src/main_dev.zc',
              'examples/ui-pinned/src/main.zc', 'examples/gfx-model/src/main.zc',
              'examples/gfx-scroll/src/main.zc', 'examples/gfx-layers/src/main.zc',
              'examples/gfx-placeholder/src/main.zc', 'examples/gfx-blend-space/src/main.zc',
              'examples/ecs-scene-from-file/src/main.zc', 'examples/ecs-scenes/src/main.zc',
              'examples/ui-pause/src/main.zc')


def report(what, ok, output=''):
    print(f"  [{'PASS' if ok else 'FAIL'}] {what}")
    if not ok and output:
        print(''.join(f'      {line}\n' for line in output.splitlines()[-30:]), end='')
    return ok


def step_generated(wgf):
    r = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'gen_binding.py'), '--wgf', wgf, '--check'],
                       capture_output=True, text=True)
    return report('generated: ' + r.stdout.strip(), r.returncode == 0, r.stderr)


def step_binding(wgf):
    zc = os.environ.get('ZC') or shutil.which('zc')
    if not zc:
        print("  [SKIP] binding: zc isn't on PATH, and ZC isn't set")
        return True
    cmake = shutil.which('cmake')
    if not cmake:
        print("  [SKIP] binding: cmake isn't on PATH")
        return True
    warn_zc_root(zc)
    work = tempfile.mkdtemp()
    try:
        build = os.path.join(work, 'build')
        # the test's CMakeLists.txt: built as any Zen C application on libwgf is, with the link
        # line provided by libwgf's staged wgf_app.cmake for this platform
        r = run([cmake, '-S', os.path.join(ROOT, 'bindings', 'zenc', 'test'), '-B', build,
                 f'-DWGF_ZC={zc}', '-DCMAKE_BUILD_TYPE=Debug', '-DWGF_HEADLESS=ON'],
                env=dict(os.environ, WGF_HOME=wgf))
        if r.returncode == 0:
            r = run([cmake, '--build', build, '--config', 'Debug'])
        if r.returncode != 0:
            return report('binding (cmake, built)', False, r.stdout)
        program = next((os.path.join(d, f) for d, _, files in os.walk(build) for f in files
                        if f in ('binding_test', 'binding_test.exe')), None)
        if not program:
            return report('binding (cmake, built)', False, f"binding_test isn't in {build}")
        test = run([program], cwd=os.path.dirname(program), timeout=120)
        ok = report('binding (cmake, run)', test.returncode == 0 and 'zenc binding test: PASS' in test.stdout,
                    test.stdout)
        ok = network_test(wgf, build) and ok
        # The binding is accepted by zc's own tcc, the one a module is compiled with for hot
        # reload. The test is transpiled for tcc (zc --cc tcc, as --reload implies), then only
        # compiled, as a module is. A module's calls are resolved by the host, so a link line
        # isn't required.
        tcc, whose = zc_tcc(zc), "zc's"
        if not tcc:
            tcc, whose = shutil.which('tcc'), "PATH's"
        if tcc:
            c = os.path.join(work, 'main_tcc.c')
            t = run([zc, 'transpile', '-q', '--cc', 'tcc', '-I', os.path.join(wgf, 'include'),
                     os.path.join(ROOT, 'bindings', 'zenc', 'test', 'main.zc'), '-o', c])
            if t.returncode == 0:
                t = run([tcc, '-c', '-I', os.path.join(wgf, 'include'), c, '-o', os.path.join(work, 'main.o')])
            ok = report(f'binding (tcc, compiled; {whose}: {tcc})', t.returncode == 0, t.stdout) and ok
        else:
            print("  [SKIP] binding (tcc): zc doesn't provide a tcc, and there isn't one on PATH")
        return ok
    finally:
        shutil.rmtree(work, ignore_errors=True)


def step_zc_check(wgf):
    zc = os.environ.get('ZC') or shutil.which('zc')
    if not zc:
        print("  [SKIP] zc-check: zc isn't on PATH, and ZC isn't set")
        return True
    ok = True
    for source in ZC_CHECKED:
        path = os.path.join(ROOT, *source.split('/'))
        r = run([zc, 'check', '-I', os.path.join(wgf, 'include'), '-I', os.path.join(ROOT, 'bindings', 'zenc'),
                 os.path.basename(path)], cwd=os.path.dirname(path))
        ok = report(f'zc-check: {source}', r.returncode == 0, r.stdout) and ok
    return ok


def warn_zc_root(zc):
    """Prints a warning when ZC_ROOT or ZC_TCC_DIR names a directory outside zc's own tree: zc
    then reads that directory's std and tcc, not its own."""
    path = shutil.which(zc) or zc
    own = os.path.dirname(os.path.realpath(path))   # a build tree: zc is at its top
    if os.path.basename(own).lower() == 'bin':      # installed: <prefix>/bin/zc -> <prefix>
        own = os.path.dirname(own)
    for name in ('ZC_ROOT', 'ZC_TCC_DIR'):
        value = os.environ.get(name)
        if not value:
            continue
        try:
            inside = os.path.commonpath([os.path.realpath(value), own]) == own
        except ValueError:   # Windows: another drive
            inside = False
        if not inside:
            print(f"  [WARN] {name}={value} is outside {path}'s tree ({own}): that directory's "
                  f"std and tcc are used by zc, not its own (unset {name} to check zc's own)")


def zc_tcc(zc):
    """Returns the tcc shipped with zc (in its `zc --tcc-dir`), the one a module is compiled
    with for hot reload. Returns None for a zc that doesn't provide one (upstream's)."""
    r = subprocess.run([zc, '--tcc-dir'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                       encoding='utf-8', errors='replace')
    if r.returncode != 0:
        return None
    lines = r.stdout.strip().splitlines()
    if not lines:
        return None
    tcc = os.path.join(lines[-1].strip(), 'tcc.exe' if os.name == 'nt' else 'tcc')
    return tcc if os.path.isfile(tcc) else None


def network_test(wgf, build):
    """Runs the network test (net_test, built beside the binding's test) against wgf-echo."""
    cpu = {'x86_64': 'x64', 'amd64': 'x64', 'aarch64': 'arm64', 'arm64': 'arm64'}.get(platform.machine().lower())
    system = {'linux': 'linux', 'win32': 'windows', 'darwin': 'macos'}.get(sys.platform)
    echo = os.path.join(wgf, 'bin', f'{system}-{cpu}', 'wgf-echo' + ('.exe' if system == 'windows' else ''))
    if not os.path.isfile(echo):
        print(f"  [SKIP] network: {echo} isn't staged")
        return True
    program = next((os.path.join(d, f) for d, _, files in os.walk(build) for f in files
                    if f in ('net_test', 'net_test.exe')), None)
    if not program:
        return report('network (cmake, built)', False, f"net_test isn't in {build}")
    # the test certificate, not one the environment names (WGF_ECHO_CERT, WGF_ECHO_KEY)
    env = {k: v for k, v in os.environ.items() if k not in ('WGF_ECHO_CERT', 'WGF_ECHO_KEY')}
    # until its standard input ends; a free port, its URLs and its certificate's SHA-256 printed
    server = subprocess.Popen([echo, '--stdin'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', env=env)
    lines = queue.Queue()
    threading.Thread(target=lambda: [lines.put(line) for line in server.stdout], daemon=True).start()
    printed, urls, sha256 = [], None, 'none'
    try:
        while urls is None or (urls[1] != 'none' and sha256 == 'none'):
            try:
                line = lines.get(timeout=15)
            except queue.Empty:
                return report('network (wgf-echo started)', False, ''.join(printed) or 'nothing printed')
            printed.append(line)
            words = line.split()
            if len(words) == 3 and words[0] == 'wgf-echo:' and words[1].startswith('ws://'):
                urls = words[1:]
            elif line.startswith('wgf-echo: certificate ') and 'SHA-256 ' in line:
                sha256 = line.split('SHA-256 ', 1)[1].strip()
        test = run([program] + urls + [sha256], cwd=os.path.dirname(program), timeout=120)
        return report('network (against wgf-echo)', test.returncode == 0 and 'zenc network test: PASS' in test.stdout,
                      test.stdout)
    finally:
        server.stdin.close()
        try:
            server.wait(timeout=10)
        except subprocess.TimeoutExpired:
            server.kill()


def run(command, **kwargs):
    """Runs a command, and returns its exit and its output, stdout and stderr together."""
    return subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                          encoding='utf-8', errors='replace', **kwargs)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--wgf', default=os.environ.get('WGF_HOME'),
                    help='a libwgf: an unpacked release, or a checkout\'s dist/ (default: WGF_HOME)')
    ap.add_argument('--only', default=','.join(STEPS), help='the checks to run, comma separated')
    args = ap.parse_args()
    if not args.wgf:
        ap.error('--wgf (or WGF_HOME): a libwgf, an unpacked release or a checkout\'s dist/')
    wgf = os.path.abspath(args.wgf)
    steps = [s for s in args.only.split(',') if s]
    for s in steps:
        if s not in STEPS:
            raise SystemExit(f'check.py: {s!r} isn\'t a check (the checks: {", ".join(STEPS)})')
    ok = True
    for s in steps:
        ok = globals()['step_' + s.replace('-', '_')](wgf) and ok
    print('check.py: ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
