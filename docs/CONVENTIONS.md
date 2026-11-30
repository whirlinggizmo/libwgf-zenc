# Conventions

## Tools (Rob, 2026-11-30)

The rule:

- **A tool is written in Zen C** where Zen C can do the job: the generator, the checks, the
  new-project tool, and any tool a template or an example ships. Everyone who uses the binding
  already has Zen C, so a tool in Zen C needs nothing more.
- **Python is the fallback**, only where Zen C can't do the job, as the common mainstream tooling
  language. Such a tool's header says why it isn't in Zen C.
- **Every tool works on Windows, macOS, and Linux.** No shell scripts, no hard-coded path
  separators, and no programs assumed beyond the language's own and the build's (zc, CMake,
  the C compilers).

### What that means for Zen C today

A tool in Zen C needs compiling before it runs. That isn't the obstacle, because `zc run`
compiles and runs a file in one step, and anyone using the binding has zc and a C compiler.
These are the obstacles today:

- **`zc run` passes the program no arguments.** It reads them as more source files. Until it
  passes them, a tool that takes arguments has to be built into a program first, one per
  platform.
- **`std/process.zc` can't run programs portably.** It hands one unquoted command line to the
  shell, captures neither stderr nor a timeout, and can't set a program's environment or start
  one in the background.

### Each tool, and why

| Tool | Language | Why |
|---|---|---|
| `tools/gen_binding.py`, `tools/zencbinding.py` | Python for now | Takes arguments (`--wgf`, `--check`). Moves to Zen C once `zc run` passes them. |
| `tools/new.py` | Python for now | Takes arguments, as above. It is the tool most worth moving, since every new program runs it. |
| `tools/check.py` | Python | Runs zc, CMake, the compilers and the test, and reads what they print. |
| `examples/asteroids/reload_playthrough.py` | Python | Runs the host in the background with its own environment, and watches its log while it edits the game. |
| `templates/zen-c/tools/serve_web.py` | Python | A web build needs Emscripten, which brings its own Python, so this adds nothing to install. |

Each tool's header gives the same reason.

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
