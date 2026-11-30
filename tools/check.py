#!/usr/bin/env python3
"""libwgf-zenc's checks, against a staged headless libwgf variant:

  generated  bindings/zenc/libwgf-api.json is the variant's share/wgf/libwgf-api.json, and
             wgf.zc what tools/gen_binding.py writes from it
  binding    the binding's test (bindings/zenc/test/main.zc) built with CMake as any Zen C
             program on libwgf is (its CMakeLists.txt), against the variant, and run; and its
             C compiled by tcc too, which is how hot reload compiles a module. The C compiler
             checks every prototype zc emits against the header's.

    tools/check.py --wgf <libwgf>/out/linux-x64/debug-headless [--only generated,binding]

zc is the one on PATH, or ZC; cmake and tcc the ones on PATH. Exit 1 when a check fails.

Python, not Zen C: a check runs other programs (zc, cmake, the compilers, the test) and reads
what they print, and Zen C's std/process can't do that portably yet: it hands one command line
to the shell, unquoted, and captures neither stderr nor a timeout. Windows, macOS, and Linux.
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
    if not os.path.isdir(os.path.join(wgf, 'lib')):
        print(f'  [SKIP] binding: no lib/ in {wgf}')
        return True
    cmake = shutil.which('cmake')
    if not cmake:
        print('  [SKIP] binding: no cmake on PATH')
        return True
    work = tempfile.mkdtemp()
    try:
        build = os.path.join(work, 'build')
        # the test's CMakeLists.txt: built as any Zen C program on libwgf, with the link line
        # libwgf's staged wgf_app.cmake gives this platform
        r = run([cmake, '-S', os.path.join(ROOT, 'bindings', 'zenc', 'test'), '-B', build,
                 f'-DWGF_OUT={wgf}', f'-DWGF_ZC={zc}', '-DCMAKE_BUILD_TYPE=Debug'])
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
        # tcc, which hot reload compiles a module with, takes the same C: compiled only, as a
        # module is (the host resolves its calls), so no link line
        tcc = shutil.which('tcc')
        c = os.path.join(build, 'zc', 'binding_test', 'main.c')
        if tcc:
            t = run([tcc, '-c', '-I', os.path.join(wgf, 'include'), c, '-o', os.path.join(work, 'main.o')])
            ok = report('binding (tcc, compiled)', t.returncode == 0, t.stdout) and ok
        else:
            print('  [SKIP] binding (tcc): no tcc on PATH')
        return ok
    finally:
        shutil.rmtree(work, ignore_errors=True)


def run(command, **kwargs):
    """A command's exit and its output, stdout and stderr together."""
    return subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                          encoding='utf-8', errors='replace', **kwargs)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--wgf', required=True, help='a staged headless libwgf variant')
    ap.add_argument('--only', default=','.join(STEPS), help='the checks to run, comma separated')
    args = ap.parse_args()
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
