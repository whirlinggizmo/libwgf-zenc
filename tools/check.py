#!/usr/bin/env python3
"""libwgf-zenc's checks, against a libwgf (a WGF_HOME, with a headless variant staged):

  generated  bindings/zenc/libwgf-api.json is the libwgf's libwgf-api.json, and wgf.zc what
             tools/gen_binding.py writes from it
  binding    the binding's test (bindings/zenc/test/main.zc) built with CMake as any Zen C
             application on libwgf is (its CMakeLists.txt), against the debug-headless variant,
             and run; and transpiled for tcc (zc --cc tcc) and compiled by zc's own tcc too,
             the one hot reload compiles a module with. The C compiler checks every prototype
             zc emits against the header's.

    tools/check.py [--wgf <libwgf>] [--only generated,binding]   (--wgf: default WGF_HOME)

zc is the one on PATH, or ZC; cmake the one on PATH; tcc zc's own (in `zc --tcc-dir`), or
the one on PATH for a zc that doesn't provide one. Exit 1 when a check fails.

Python, as all of libwgf-zenc's tooling is (docs/CONVENTIONS.md says why). Windows, macOS, and Linux.
"""

import argparse
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
STEPS = ('generated', 'binding')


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
        print('  [SKIP] binding: no zc on PATH (or ZC)')
        return True
    cmake = shutil.which('cmake')
    if not cmake:
        print('  [SKIP] binding: no cmake on PATH')
        return True
    work = tempfile.mkdtemp()
    try:
        build = os.path.join(work, 'build')
        # the test's CMakeLists.txt: built as any Zen C application on libwgf, with the link line
        # libwgf's staged wgf_app.cmake provides for this platform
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
            return report('binding (cmake, built)', False, f'no binding_test in {build}')
        test = run([program], cwd=os.path.dirname(program), timeout=120)
        ok = report('binding (cmake, run)', test.returncode == 0 and 'zenc binding test: PASS' in test.stdout,
                    test.stdout)
        # zc's own tcc, which hot reload compiles a module with, accepts the binding: transpiled
        # for tcc (zc --cc tcc, as --reload implies), then compiled only, as a module is (the
        # host resolves its calls), so it doesn't need a link line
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


def zc_tcc(zc):
    """The tcc that ships with zc (its `zc --tcc-dir`), the one hot reload compiles a module
    with; None for a zc without one (upstream's)."""
    r = subprocess.run([zc, '--tcc-dir'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True,
                       encoding='utf-8', errors='replace')
    if r.returncode != 0:
        return None
    lines = r.stdout.strip().splitlines()
    if not lines:
        return None
    tcc = os.path.join(lines[-1].strip(), 'tcc.exe' if os.name == 'nt' else 'tcc')
    return tcc if os.path.isfile(tcc) else None


def run(command, **kwargs):
    """A command's exit and its output, stdout and stderr together."""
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
            raise SystemExit(f'check.py: no check {s!r} (there are {", ".join(STEPS)})')
    ok = True
    for s in steps:
        ok = globals()['step_' + s](wgf) and ok
    print('check.py: ' + ('PASS' if ok else 'FAIL'))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
