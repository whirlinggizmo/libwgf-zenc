#!/usr/bin/env python3
"""libwgf-zenc's checks, against a staged headless libwgf variant:

  generated  bindings/zenc/libwgf-api.json is the variant's share/wgf/libwgf-api.json, and
             wgf.zc what tools/gen_binding.py writes from it
  binding    the binding's test (bindings/zenc/test/main.zc) transpiled by zc, then built by
             each C compiler there is (cc, and tcc, which is how hot reload compiles a
             module) against the variant, and run. The C compiler checks every prototype zc
             emits against the header's.

    tools/check.py --wgf <libwgf>/out/linux-x64/debug-headless [--only generated,binding]

zc is the one on PATH, or ZC. Exit 1 when a check fails.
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
    if not os.path.exists(os.path.join(wgf, 'lib', 'libwgf.a')):
        print(f'  [SKIP] binding: no lib/libwgf.a in {wgf}')
        return True
    work = tempfile.mkdtemp()
    try:
        include = os.path.join(wgf, 'include')
        c = os.path.join(work, 'main.c')
        r = subprocess.run([zc, 'transpile', '-I', include, '-I', os.path.join(ROOT, 'bindings', 'zenc'),
                            os.path.join(ROOT, 'bindings', 'zenc', 'test', 'main.zc'), '-o', c],
                           cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        if r.returncode != 0:
            return report('binding (zc)', False, r.stdout)
        # libwgf.a holds C++ (RmlUi, Jolt): its runtime, by path, as tcc doesn't search for it
        cxx = shutil.which('g++') or shutil.which('c++')
        runtime = subprocess.run([cxx, '-print-file-name=libstdc++.so'], capture_output=True,
                                 text=True).stdout.strip() if cxx else '-lstdc++'
        compilers = [x for x in (shutil.which('cc') or shutil.which('gcc'), shutil.which('tcc')) if x]
        ok = True
        for compiler in compilers:
            name = os.path.basename(compiler)
            program = os.path.join(work, 'test_' + name)
            b = subprocess.run([compiler, '-I', include, c, os.path.join(wgf, 'lib', 'libwgf.a'), runtime,
                                '-lpthread', '-ldl', '-lm', '-o', program],
                               stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            if b.returncode != 0:
                ok = report(f'binding ({name}, built)', False, b.stdout) and ok
                continue
            run = subprocess.run([program], cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True, timeout=120)
            ok = report(f'binding ({name}, run)', run.returncode == 0 and 'zenc binding test: PASS' in run.stdout,
                        run.stdout) and ok
        return ok
    finally:
        shutil.rmtree(work, ignore_errors=True)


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
