# libwgf-zenc

[Zen C](https://github.com/robknopf/zenc) for [libwgf](https://github.com/whirlinggizmo/libwgf):
an add-on, kept apart from libwgf itself.

- **The binding** ([`bindings/zenc/wgf.zc`](bindings/zenc/README.md)): libwgf's whole C API
  declared to `zc`, so a Zen C program calls libwgf's C directly, with zc checking names, handle
  kinds and enums at the `.zc` line.
- **The template** ([`templates/zen-c`](templates/zen-c/README.md)): a program to start from,
  built with CMake for the desktop and the web, and a desktop host that hot reloads its game
  code (`src/app.zc`) on each save, keeping its globals.
- **Examples** ([`examples/asteroids`](examples/asteroids)): Asteroids, its game code hot
  reloaded as it plays (from Rob's Zen C notes, with its history).
- **The generator** (`tools/gen_binding.py`, with `tools/zencbinding.py`): writes `wgf.zc`
  from a staged libwgf's `share/wgf/api.json`, and `bindings/zenc/libwgf.json`, the libwgf it
  was written from. `tools/check.py` checks both, and builds and runs the binding's test.

## Status

Split from libwgf at bca8033, with its history (`git log` here is libwgf's for these files).
The files are still at their libwgf paths, and still lean on a libwgf checkout:

- the template includes libwgf's `cmake/wgf_app.cmake`, which transpiles `.zc` sources;
- a project is made from it by libwgf's `wgf new --lang zen-c`;
- Asteroids builds with a Makefile, from a libwgf checkout (its staged variants, and its
  `games/asteroids/assets`), with tcc at `~/toolchains/tcc`.

Next, this repo gets CMake of its own for `.zc` sources, built against a staged variant
alone, and its own way to start a project. Then libwgf drops its Zen C support. (The binding
already needs only a staged libwgf: no clang, none of libwgf's tools.)

## What it needs

### zc: Rob's fork, not upstream

Upstream Zen C ([Zuhaitz-dev/zenc-lang](https://github.com/Zuhaitz-dev/zenc-lang), formerly
zenc-lang/zenc) has neither the C header checks the binding relies on nor hot reload. Use
[robknopf/zenc](https://github.com/robknopf/zenc), branch `feat/reload-harness`:

- **1310ea17 or later** for the template (hot reload's check of the host's types against the
  module's). The binding alone needs 6c2403aa or later: an older zc refuses `0` as a handle.

Build and install it with the same `PREFIX` on both steps, so zc finds its share directory
(`std/`, and `ZcReload.cmake` in `$PREFIX/share/zenc/cmake`):

```
git clone -b feat/reload-harness https://github.com/robknopf/zenc.git && cd zenc
make -j8 PREFIX=$HOME/.local
make install PREFIX=$HOME/.local
```

The template finds `ZcReload.cmake` beside the zc it uses (`<zc's bin>/../share/zenc/cmake`);
`-DZENC_CMAKE_DIR=` names another.

### libwgf

A staged libwgf variant (`tools/stage_variant.py` in libwgf). `bindings/zenc/libwgf.json`
names the libwgf `wgf.zc` was generated from (its version and `api_digest`); for a libwgf
with other calls, regenerate it: `tools/gen_binding.py --wgf <variant>`.

## Hot reload

What a reload keeps, what it refuses, and why: the fork's
[HOT_RELOAD.md](https://github.com/robknopf/zenc/blob/feat/reload-harness/HOT_RELOAD.md).

- **Linux x86-64** is what the template's `-DHOT_RELOAD=ON` target is built and tested on.
- **Windows**: zc's hot reload needs an msvcrt MinGW-w64 gcc, such as MSYS2's **MINGW64**, not
  UCRT64. A module's code uses msvcrt (tcc's C library there), and a UCRT program refuses to load
  one, saying so. The template's hot reload target isn't tested on Windows yet.
- **macOS**: not supported yet.

The web build and the plain desktop build don't use hot reload, and need no more than the
binding.
