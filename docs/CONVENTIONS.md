# Conventions

## Tools: Python, on Windows, macOS, and Linux (Rob, 2026-11-30)

The rule:

- **Tooling is Python, standard library only:** the generator, the checks, the new-project
  tool, and any tool a template or an example ships. Builds are CMake. There aren't any shell
  scripts or Makefiles.
- **Every tool works on Windows, macOS, and Linux.** A tool doesn't hard-code path separators,
  reads and writes text as UTF-8, and doesn't assume tools beyond Python and the build's own
  (zc, CMake, the C compilers).

### Why not Zen C

libwgf's rule for its bindings is that a binding's tools are written in the binding's own
language, with Python as the fallback. That rule is relaxed here, as it is for libwgf-daslang,
and for two reasons:

- **CI.** This repo doesn't have CI yet. Its first job would be the quick check, `tools/gen_binding.py
  --check` (the pinned API and `wgf.zc` match), which requires only Python. With tools in Zen C,
  CI would have to build zc (Rob's fork) just to run them.
- **Zen C can't do the job yet:**
  - `zc run` doesn't pass the tool its arguments; it reads them as more source files.
  - `std/process.zc` passes one unquoted command line to the shell. It can't capture stderr, set
    a timeout or an environment, or start a process in the background.

We revisit the rule when CI requires zc anyway, that is, when it starts building and running
applications. By then, `zc run` has to pass arguments and `std/process` has to run processes portably.
Both are changes to Rob's fork. `tools/new.py` would move first, since everyone starting an
application runs it.

### Cross-platform

- **Paths:** build them with `os.path.join` or `pathlib`, never with a `/` in a string. Write a
  path into CMake or a generated file with `Path.as_posix()`.
- **Processes:** run them with an argument list, never with `shell=True`. Find them with
  `shutil.which`. A built application, test, or tool has `.exe` on Windows.
- **Files:** open text files with `encoding='utf-8'`. Write generated files with `newline=''` (or
  as bytes) so they come out the same on every platform.
- **Linking:** a tool that links an application or a test builds it with CMake through `cmake/wgf_zenc.cmake`,
  so libwgf's staged `wgf_app.cmake` supplies each platform's system libraries. A tool never
  spells out a link line itself.

## Writing (Rob, 2026-11-30, as libwgf's docs/CONVENTIONS.md; passive voice added 2026-12-06)

These apply to all prose here: READMEs, docs, comments, tool messages, and the binding's
hand-written docs. `wgf.zc`'s doc comments come from libwgf's headers, and follow libwgf's
wording with each re-pin.

1. **"Application", never "program",** for what a developer builds on libwgf and runs: a game,
   an example, a benchmark, in any language. "Program" means only a GPU program, a shader
   program, which is a real program and keeps the word. A test is a "test", and a tool a "tool".
2. **Not-negation, never no-negation:** negate the verb, not a noun: "doesn't emit anything", not "emits nothing"; "doesn't
   require a checkout", not "needs no checkout"; "doesn't have CI", not "has no CI". A bare noun
   phrase isn't a negated verb, and stays: "no window or GPU", "with no shell between".
3. **Latinate, not Germanic: the precise verb for what a call or a tool does,** not a general Germanic verb
   used as if the API were a person: "accepts `0`", not "takes `0`"; "returns 0", not "gives 0
   back"; "requires the fork", not "needs the fork"; also refuses, expects, provides, preserves,
   passes. A Germanic verb stays where it's literal: "takes a second", "draws", "loads".
4. **Passive voice, the engineering register:** what is done is stated, not who does it: "the
   binding is regenerated from the pinned API", not "gen_binding.py regenerates the binding";
   "the module is compiled by zc's tcc", not "we compile the module". Not "you" or "we". A
   call's or a tool's own description still opens with its verb ("Returns the C of one .zc
   source.", "Builds the binding's test."), its subject the call or the tool. A command for the
   reader to type stays a command.
