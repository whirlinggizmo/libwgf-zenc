# Conventions

## Tools: Python, on Windows, macOS, and Linux (Rob, 2026-11-30)

The rule:

- **Tooling is Python, standard library only:** the generator, the checks, the new-project
  tool, and any tool a template or an example ships. Builds are CMake. There are no shell
  scripts and no Makefiles.
- **Every tool works on Windows, macOS, and Linux.** No hard-coded path separators, text read
  and written as UTF-8, and no programs assumed beyond Python and the build's own (zc, CMake,
  the C compilers).

### Why not Zen C

libwgf's rule for its bindings is that a binding's tools are written in the binding's own
language, with Python as the fallback. That rule is relaxed here, as it is for libwgf-daslang,
and for two reasons:

- **CI.** This repo has no CI yet. Its first job would be the quick check, `tools/gen_binding.py
  --check` (the pinned API and `wgf.zc` match), which needs only Python. With tools in Zen C,
  CI would have to build zc (Rob's fork) just to run them.
- **Zen C can't do the job yet:**
  - `zc run` passes the program no arguments; it reads them as more source files.
  - `std/process.zc` hands one unquoted command line to the shell. It can't capture stderr, set
    a timeout or an environment, or start a program in the background.

We revisit the rule when CI needs zc anyway, that is, when it starts building and running
apps. By then, `zc run` has to pass arguments and `std/process` has to run programs portably.
Both are changes to Rob's fork. `tools/new.py` would move first, since everyone starting a
program runs it.

### Cross-platform

- **Paths:** build them with `os.path.join` or `pathlib`, never with a `/` in a string. Write a
  path into CMake or a generated file with `Path.as_posix()`.
- **Programs:** run them with an argument list, never with `shell=True`. Find them with
  `shutil.which`. A built program gets `.exe` on Windows.
- **Files:** open text files with `encoding='utf-8'`. Write generated files with `newline=''` (or
  as bytes) so they come out the same on every platform.
- **Linking:** a tool that links a program builds it with CMake through `cmake/wgf_zenc.cmake`,
  so libwgf's staged `wgf_app.cmake` supplies each platform's system libraries. A tool never
  spells out a link line itself.
