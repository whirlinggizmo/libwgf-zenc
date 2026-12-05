# libwgf-zenc

libwgf's [Zen C](https://github.com/zenc-lang-ce/zenc) binding: [libwgf](https://github.com/whirlinggizmo/libwgf)
from Zen C, in a repo of its own (libwgf doesn't know of it).

- **The binding** ([`bindings/zenc/wgf.zc`](bindings/zenc/README.md)): libwgf's whole C API
  declared to `zc`, so a Zen C application calls libwgf's C directly, with zc checking names, handle
  kinds and enums at the `.zc` line.
- **The template** ([`templates/zen-c`](templates/zen-c/README.md)): an application to start from,
  built with CMake for the desktop and the web, and a desktop host that hot reloads its game
  code (`src/app.zc`) on each save, keeping its globals.
- **Examples** ([`examples/asteroids`](examples/asteroids)): Asteroids, its game code hot
  reloaded as it plays (from Rob's Zen C notes, with its history).
- **The generator** (`tools/gen_binding.py`, with `tools/zencbinding.py`): writes `wgf.zc`
  from `bindings/zenc/libwgf-api.json`, a copy of the `libwgf-api.json` at the top of the
  libwgf it's pinned to; `--wgf <libwgf>` moves the pin. `tools/check.py` checks
  both, and builds and runs the binding's test.

Contributing: [docs/CONVENTIONS.md](docs/CONVENTIONS.md) holds the rules for tools and for
writing, and [AGENTS.md](AGENTS.md) summarizes them for coding agents.

## Start an application

```sh
export WGF_HOME=<libwgf>/dist                            # a libwgf: a checkout's dist/, or an unpacked release
tools/new.py ~/games/mygame                             # from templates/zen-c
cd ~/games/mygame
cmake -B build -DHOT_RELOAD=ON && cmake --build build
./build/mygame-hotreload                                # edit and save src/app.zc
```

`WGF_HOME`, an environment variable, names the libwgf an application builds against, read at the
first configure and kept in the build folder's cache; libwgf's `cmake/wgf_app.cmake` picks
the variant there (`lib/<platform>/<debug|release>[-headless]`) from the compiler, the build
type, and `-DWGF_HEADLESS=ON`. `cmake/wgf_zenc.cmake` is how: `.zc` sources transpiled by zc,
then built by libwgf's `wgf_app.cmake`, and the hot reload host by zc's `ZcReload.cmake`. Each
build copies libwgf's `THIRD_PARTY_NOTICES.md` beside the application as
`libwgf-THIRD_PARTY_NOTICES.md`, to ship with it.

This repo doesn't require a libwgf checkout: an unpacked libwgf release is enough, for building and
for regenerating the binding. Everything is Python and CMake, for Linux, Windows and macOS alike.

## History

Split from libwgf at a60a5ef (`git log` here is libwgf's for these files), with Asteroids from
Rob's Zen C notes, both with their history.

## What it requires

### zc: zenc-hotreload, not upstream

Upstream Zen C, the community edition ([zenc-lang-ce/zenc](https://github.com/zenc-lang-ce/zenc)),
doesn't have hot reload (`--reload`, `std/reload.zc`, `ZcReload.cmake`) or the conversion of the
literal `0` to a C handle, which the binding relies on. Use
[robknopf/zenc-hotreload](https://github.com/robknopf/zenc-hotreload), the community edition
with both:

- **Tag `hotreload-v0.5.2-rc3-2` or later**, for the binding and the template alike: an older zc
  refuses `0` as a handle. Its `main` is the latest, with the community edition merged in as it
  moves.

Build and install it with the same `PREFIX` on both steps, so zc finds its share directory
(`std/`, and `ZcReload.cmake` in `$PREFIX/share/zenc/cmake`):

```
git clone -b hotreload-v0.5.2-rc3-2 https://github.com/robknopf/zenc-hotreload.git && cd zenc-hotreload
make -j8 PREFIX=$HOME/.local
make install PREFIX=$HOME/.local
```

The template finds `ZcReload.cmake` beside the zc it uses (`<zc's bin>/../share/zenc/cmake`);
`-DZENC_CMAKE_DIR=` names another.

### libwgf

A libwgf, named by `WGF_HOME`: an unpacked release, or a checkout's `dist/` with the variants
staged (`tools/stage_variant.py` in libwgf). `bindings/zenc/libwgf-api.json` is the API of the
libwgf the binding is pinned to (its `version` and `api_digest` say which), a copy of that
libwgf's `libwgf-api.json`. For a libwgf with other calls, move the pin:
`tools/gen_binding.py --wgf <libwgf>`.

### CMake, and Python 3 for the tools

Applications build with CMake 3.21 or later. The tools (`tools/*.py`, the template's
`tools/serve_web.py`, and Asteroids' `reload_playthrough.py`) are Python 3, on Windows, macOS,
and Linux. [docs/CONVENTIONS.md](docs/CONVENTIONS.md) says why they aren't in Zen C, and when
that's revisited.

## Hot reload

What a reload preserves, what it refuses, and why: zenc-hotreload's
[HOT_RELOAD.md](https://github.com/robknopf/zenc-hotreload/blob/main/HOT_RELOAD.md).

- **Linux x86-64** is what the template's `-DHOT_RELOAD=ON` target is built and tested on.
- **Windows**: zc's hot reload requires an msvcrt MinGW-w64 gcc, such as MSYS2's **MINGW64**, not
  UCRT64. A module's code uses msvcrt (tcc's C library there), and a UCRT application refuses to load
  one, saying so. The template's hot reload target isn't tested on Windows yet.
- **macOS**: not supported yet.

The web build and the plain desktop build don't use hot reload, and don't require more than the
binding.

## License

[zlib](LICENSE), as libwgf is. An application built with libwgf also ships libwgf's
`THIRD_PARTY_NOTICES.md`; each build copies it beside the application as
`libwgf-THIRD_PARTY_NOTICES.md`.
