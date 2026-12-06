# Conventions

## Tools: Python, on Windows, macOS, and Linux (Rob, 2026-11-30)

The rule:

- **Tooling is Python, standard library only:** the generator, the checks, the new-project
  tool, and any tool a template or an example ships. Builds are CMake. There aren't any shell
  scripts or Makefiles.
- **Every tool works on Windows, macOS, and Linux.** In a tool, path separators aren't
  hard-coded, and text is read and written as UTF-8. Tools beyond Python and the build's own
  (zc, CMake, the C compilers) aren't assumed.

### Why not Zen C

libwgf's rule for its bindings is that a binding's tools are written in the binding's own
language, with Python as the fallback. That rule is relaxed here, as it is for libwgf-daslang,
and for two reasons:

- **CI.** This repo doesn't have CI yet. Its first job would be the quick check, `tools/gen_binding.py
  --check` (the pinned API and `wgf.zc` match), which requires only Python. With tools in Zen C,
  zc (Rob's fork) would have to be built by CI just to run them.
- **Zen C can't do the job yet:**
  - `zc run` doesn't pass the tool its arguments. They are read as more source files.
  - `std/process.zc` passes one unquoted command line to the shell. It can't capture stderr, set
    a timeout or an environment, or start a process in the background.

The rule is revisited when CI requires zc anyway, that is, once applications are built and run
in CI. By then, `zc run` has to pass arguments, and `std/process` has to run processes
portably. Both are changes to Rob's fork. `tools/new.py` would be moved first, since it is run
by everyone starting an application.

### Cross-platform

- **Paths:** they are built with `os.path.join` or `pathlib`, never with a `/` in a string. A
  path is written into CMake or a generated file with `Path.as_posix()`.
- **Processes:** they are run with an argument list, never with `shell=True`, and found with
  `shutil.which`. A built application, test, or tool has `.exe` on Windows.
- **Files:** text files are opened with `encoding='utf-8'`. Generated files are written with
  `newline=''` (or as bytes), so they come out the same on every platform.
- **Linking:** an application or a test that a tool links is built with CMake, through
  `cmake/wgf_zenc.cmake`. Each platform's system libraries are then supplied by libwgf's staged
  `wgf_app.cmake`. A link line is never spelled out by a tool itself.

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
