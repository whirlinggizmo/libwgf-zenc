# Asteroids

libwgf's Asteroids in Zen C, its game code hot reloaded while it plays. When a file in
`src/game/` is saved, the running game is switched to it between two frames. Its state is
preserved, even when an edit changes the state's layout.

```sh
export WGF_HOME=<libwgf>/dist     # a libwgf: a checkout's dist/, or an unpacked release
cmake -B build && cmake --build build
./build/asteroids-dev          # the game in a window; edit and save src/game/*.zc
./build/asteroids              # the release application: the game with its own main
```

It is built with this repo's `cmake/wgf_zenc.cmake`, against the libwgf `WGF_HOME` names (an
environment variable read at the first configure). The variant
(`lib/<platform>/<debug|release>[-headless]`) is selected by libwgf's `cmake/wgf_app.cmake`.
It requires the zc named in this repo's README. The headless, web, and Android builds are also
defined in `CMakeLists.txt`.

- `src/game/`: the game, what is reloaded. In `controls.zc`, libwgf's actions (steer, thrust,
  fire) are bound to keys, a pad, and touch. On a touch screen the left half is a stick, the
  right half fire.
- `src/main_dev.zc`: the development application. It owns the window and libwgf, and the game
  is reloaded by it (zc's `std/reload.zc`). With this folder open in VS Code, it is debugged
  with `.vscode/launch.json`'s "Asteroids: dev host" configurations. A breakpoint in
  `src/game/*.zc` is bound in each version as it loads.
- `src/main_release.zc`: the release application, for the desktop, the web, and Android.
- `reload_playthrough.py`: the game's autopilot playthrough, edited three times while it
  plays (a callback libwgf holds, a field added at the front of the state, the explosion),
  on the headless `asteroids-dev`. Its expectations must all hold, as without the edits.
- `assets/`, `autopilot/`: libwgf's Asteroids' (its `games/asteroids`).
- `FRICTION.md`: what was hard in Zen C while it was written.
