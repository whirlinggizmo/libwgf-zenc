# libwgf-zenc: notes for agents

libwgf's Zen C binding, in a repository of its own. What is here, and what it requires, is
described in [README.md](README.md). **[docs/CONVENTIONS.md](docs/CONVENTIONS.md) holds the
rules, and they apply to every change:**

- **Tools:** Python, standard library only; builds are CMake. There aren't any shell scripts or
  Makefiles. Every tool works on Windows, macOS, and Linux.
- **Writing:** "application", never "program" (a shader program keeps the word); not-negation,
  never no-negation; Latinate, not Germanic, for what a call or a tool does; passive voice, the
  engineering register (what is done, not who does it). These apply to READMEs, docs, comments,
  and tool messages.

## Words and boundaries

- It's libwgf's **binding**, never an "add-on".
- libwgf doesn't know of this repo: libwgf's docs don't name it, and a change here never
  requires one in libwgf. Ask libwgf for a change to libwgf, and don't edit its checkout.
- This repo holds everything that is both libwgf and Zen C: the binding, the template, the
  examples, the hot reload host's CMake. zc with hot reload (robknopf/zenc-hotreload, Rob's)
  holds only Zen C.

## libwgf, and the pin

- `WGF_HOME`, an environment variable, names the libwgf: an unpacked release, or a libwgf
  checkout's `dist/`.
- `bindings/zenc/libwgf-api.json` is a full copy of that libwgf's `libwgf-api.json`, and
  `wgf.zc`, `llms.txt` (the index for agents, `tools/zencllms.py`) and `calls.txt` (each call's
  lines in `wgf.zc`, with its doc comment's first sentence) are generated from it.
  When libwgf's API changes, re-pin: `python3 tools/gen_binding.py --wgf $WGF_HOME`, then
  commit the four files, and `bindings/zenc/docs/` (libwgf's guides to its file formats and tools, copied
  from that libwgf's `docs/`). `llms.txt` and `calls.txt` name lines of `wgf.zc`, so none is edited by hand.
- `wgf.zc`'s doc comments are libwgf's, from its headers: change them in libwgf, not here.

## Before a commit

- `python3 tools/check.py` (against `WGF_HOME`): the generated files, the binding's test
  built with CMake and run, its network test run against libwgf's wgf-echo, and `zc check`
  of the binding's tests, the template, and Asteroids.
- After a change to the hot reload host or the Asteroids example, run
  `examples/asteroids/reload_playthrough.py` on the headless build (how is described in its
  CMakeLists.txt).
- Commit messages don't carry attribution lines. Pushing to `main` is fine.
