# Asteroids

libwgf's Asteroids in Zen C, its game code hot reloaded while it plays: save a file in
`src/game/` and the running game switches to it between two frames, its state kept, even
when an edit changes the state's layout.

```sh
export WGF_HOME=<libwgf>/dist     # a libwgf: a checkout's dist/, or an unpacked release
cmake -B build && cmake --build build
./build/asteroids-dev          # the game in a window; edit and save src/game/*.zc
./build/asteroids              # the release application: the game with its own main
```

It builds against the libwgf `WGF_HOME` names, an environment variable read at the first
configure, with this repo's `cmake/wgf_zenc.cmake`; libwgf's `cmake/wgf_app.cmake` picks the
variant (`lib/<platform>/<debug|release>[-headless]`). It requires the zc this repo's README names. `CMakeLists.txt` also has the headless, web, and Android builds.

- `src/game/`: the game, what reloads. `controls.zc` binds libwgf's actions (steer, thrust,
  fire) to keys, a pad, and touch: on a touch screen the left half is a stick, the right half fire.
- `src/main_dev.zc`: the development application. It owns the window and libwgf and reloads
  the game (zc's `std/reload.zc`). In VS Code, open this folder: `.vscode/launch.json`'s
  "Asteroids: dev host" configurations debug it, a breakpoint in `src/game/*.zc` binding in
  each version as it loads.
- `src/main_release.zc`: the release application, for the desktop, the web, and Android.
- `reload_playthrough.py`: the game's autopilot playthrough, edited three times while it
  plays (a callback libwgf holds, a field added at the front of the state, the explosion),
  on the headless `asteroids-dev`. Its expectations must all hold, as without the edits.
- `assets/`, `autopilot/`: libwgf's Asteroids' (its `games/asteroids`).
- `FRICTION.md`: what was hard in Zen C while writing it.
