# libwgf-zenc

libwgf's [Zen C](https://github.com/zenc-lang-ce/zenc) binding: [libwgf](https://github.com/whirlinggizmo/libwgf)
from Zen C, in a repo of its own (libwgf doesn't know of it).

- **The binding** ([`bindings/zenc/wgf.zc`](bindings/zenc/README.md)): libwgf's whole C API
  declared to `zc`. libwgf's C is called directly from a Zen C application, and names, handle
  kinds and enums are checked by zc at the `.zc` line.
- **The index for agents** ([`bindings/zenc/llms.txt`](bindings/zenc/llms.txt)): what libwgf
  has, a line a header by what a game does with it, and what is Zen C's alone; with
  [`calls.txt`](bindings/zenc/calls.txt), a line a call, its lines in `wgf.zc` and its doc
  comment's first sentence, so a call's own lines are read, not a header's. A new application's `AGENTS.md` names it.
- **The template** ([`templates/zen-c`](templates/zen-c/README.md)): an application to start from,
  built with CMake for the desktop and the web. With its desktop host, its game code
  (`src/app.zc`) is hot reloaded on each save, and its globals are preserved.
- **Examples** ([`examples/`](examples)): Asteroids, its game code hot reloaded as it plays
  (from Rob's Zen C notes, with its history); and libwgf's examples for the index's worked
  lines, ported to Zen C: `ui-pinned` (UI over actors, skinned), `gfx-model` (a glTF model's
  parts), `gfx-scroll` (clips on a 2D layer: a list scrolled under one), `gfx-layers` (two 3D
  layers: a weapon's drawn over a world's), `gfx-placeholder` (what a texture that failed to load
  is drawn as), `gfx-blend-space` (a character's runs blended by its way and speed, and
  animation events), `ecs-scene-from-file` (scenes as files), `ecs-scenes` (the stage and its
  transitions); and `ui-pause` (a pause menu and a health bar over a 2D actor, with an
  autopilot). Each is built as the template is: `cmake -B build && cmake --build build` in
  its folder.
- **The generator** (`tools/gen_binding.py`, with `tools/zencbinding.py` and
  `tools/zencllms.py`): writes `wgf.zc`, and `llms.txt` and `calls.txt` from it, from `bindings/zenc/libwgf-api.json`, a copy of the `libwgf-api.json` at the top of the
  libwgf it's pinned to. The pin is moved with `--wgf <libwgf>`. All are checked by
  `tools/check.py`: the binding's test is built and run, its network test against libwgf's
  test server, and every Zen C entry point here is
  checked by `zc check`, as zc 0.6 will check it.

Contributing: [docs/CONVENTIONS.md](docs/CONVENTIONS.md) holds the rules for tools and for
writing, and they are summarized for coding agents in [AGENTS.md](AGENTS.md).

## Start an application

```sh
export WGF_HOME=<libwgf>/dist                            # a libwgf: a checkout's dist/, or an unpacked release
tools/new.py ~/games/mygame                             # from templates/zen-c
cd ~/games/mygame
cmake -B build -DHOT_RELOAD=ON && cmake --build build
./build/mygame-hotreload                                # edit and save src/app.zc
```

`WGF_HOME`, an environment variable, names the libwgf an application is built against. It is
read at the first configure and kept in the build folder's cache. The variant there
(`lib/<platform>/<debug|release>[-headless]`) is selected by libwgf's `cmake/wgf_app.cmake`,
from the compiler, the build type, and `-DWGF_HEADLESS=ON`. The build is defined by
`cmake/wgf_zenc.cmake`: `.zc` sources are transpiled by zc, then built by libwgf's
`wgf_app.cmake`, and the hot reload host is built by zc's `ZcReload.cmake`. With each build,
libwgf's `THIRD_PARTY_NOTICES.md` is copied beside the application as
`libwgf-THIRD_PARTY_NOTICES.md`, to be shipped with it.

This repo doesn't require a libwgf checkout. An unpacked libwgf release suffices, for building
and for regenerating the binding. Everything is Python and CMake, for Linux, Windows and macOS alike.

## History

Split from libwgf at a60a5ef (`git log` here is libwgf's for these files), with Asteroids from
Rob's Zen C notes, both with their history.

## What it requires

### zc: zenc-hotreload, not upstream

Upstream Zen C, the community edition ([zenc-lang-ce/zenc](https://github.com/zenc-lang-ce/zenc)),
doesn't have hot reload (`--reload`, `std/reload.zc`, `ZcReload.cmake`) or the conversion of the
literal `0` to a C handle, on which the binding relies.
[robknopf/zenc-hotreload](https://github.com/robknopf/zenc-hotreload), the community edition
with both, is required instead:

- **Tag `hotreload-v0.5.2-10` or later**, for the binding and the template alike: the tag they are
  checked with. `zc transpile --depfile` is required (by it, a source is transpiled again when a
  file it imports changes), as is zc's `llms.txt`, what differs from C in Zen C. The
  repository's `main` is the latest, and the community edition is merged into it as it moves.

It is built and installed with the same `PREFIX` on both steps, so that zc's share directory
(`std/`, and `ZcReload.cmake` in `$PREFIX/share/zenc/cmake`) is found:

```
git clone -b hotreload-v0.5.2-10 https://github.com/robknopf/zenc-hotreload.git && cd zenc-hotreload
make -j8 PREFIX=$HOME/.local
make install PREFIX=$HOME/.local
```

In the template, `ZcReload.cmake` is found beside the zc it uses
(`<zc's bin>/../share/zenc/cmake`). Another is named with `-DZENC_CMAKE_DIR=`.

### libwgf

A libwgf, named by `WGF_HOME`: an unpacked release, or a checkout's `dist/` with the variants
staged (`tools/stage_variant.py` in libwgf). `bindings/zenc/libwgf-api.json` is the API of the
libwgf the binding is pinned to, a copy of that libwgf's `libwgf-api.json`. That libwgf is
identified by its `version` and `api_digest`. For a libwgf with other calls, the pin is moved
with `tools/gen_binding.py --wgf <libwgf>`.

### CMake, and Python 3 for the tools

Applications are built with CMake 3.21 or later. The tools (`tools/*.py`, the template's
`tools/serve_web.py`, and Asteroids' `reload_playthrough.py`) are Python 3, on Windows, macOS,
and Linux. Why they aren't in Zen C, and when that is revisited, is explained in
[docs/CONVENTIONS.md](docs/CONVENTIONS.md).

## Hot reload

What a reload preserves, what it refuses, and why: zenc-hotreload's
[HOT_RELOAD.md](https://github.com/robknopf/zenc-hotreload/blob/main/HOT_RELOAD.md).

- **Linux x86-64** is what the template's `-DHOT_RELOAD=ON` target is built and tested on.
- **Windows**: zc's hot reload requires an msvcrt MinGW-w64 gcc, such as MSYS2's **MINGW64**, not
  UCRT64. A module's code uses msvcrt (tcc's C library there). A UCRT application refuses to
  load such a module, and says so. The template's hot reload target isn't tested on Windows yet.
- **macOS**: not supported yet.

The web build and the plain desktop build don't use hot reload, and don't require more than the
binding.

## License

[zlib](LICENSE), as libwgf is. libwgf's `THIRD_PARTY_NOTICES.md` is also shipped with an
application built with libwgf. With each build, it is copied beside the application as
`libwgf-THIRD_PARTY_NOTICES.md`.
