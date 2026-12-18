# Agent instructions

@NAME@ is a game on libwgf, in Zen C. The README states how it is built, run, and hot reloaded.

## Before writing Zen C

Zen C isn't C, and isn't Rust: read zc's `llms.txt` whole, what differs from C, in 8 KB. It is in zc's share directory (the last line `zc --paths` prints), or, where the installed zc doesn't have it, at https://raw.githubusercontent.com/robknopf/zenc-hotreload/hotreload-v0.5.2-10/llms.txt. It suffices: zc's README and `std/` needn't be read.

## Before writing something a game usually requires

Read libwgf's index for Zen C, `@WGF_ZENC@/bindings/zenc/llms.txt`, whole: what libwgf has, a line a header, by what a game does with it, and what is Zen C's alone (the import, the callbacks, the handles and their cast). A health bar over a character, a menu drawn from the game's art, a pause menu, a level in a file, a camera that follows, a timer's ease: each is a call. Write it yourself only when the index doesn't have it.

- Each header's line names its lines in `@WGF_ZENC@/bindings/zenc/calls.txt`: a line a call, with its lines in the binding, `@WGF_ZENC@/bindings/zenc/wgf.zc`, and its doc comment's first sentence. Read a header's lines there, then only the calls' lines needed in `wgf.zc` (each call's doc comment and declaration). Neither file is read whole; both are large.
- How the calls fit together: the examples in `@WGF_ZENC@/examples/` (each linked from the index where it shows a worked line), and a whole game, Asteroids (`examples/asteroids/src/`).

## How this game is checked

- `zc check main.zc`, run in `src/` with `-I @WGF_HOME@/include -I @WGF_ZENC@/bindings/zenc`, refuses a wrong kind of handle, a wrong number of arguments, and another enum's value, at the `.zc` line. A misspelled name is reported by the C compiler when built.
- `cmake --build build` builds it, in a window. Without a display, a headless build is flown by an autopilot file, which reports PASS or FAIL: `cmake -B build-headless -DWGF_HEADLESS=ON && cmake --build build-headless`, then `LIBWGF_AUTOPILOT=autopilot/smoke.autopilot ./build-headless/@NAME@`. The result is its last `wgf_autopilot:` line, PASS or FAIL, each failed expectation logged as an error with the probe's value; a FAIL also exits with status 1. An autopilot gives inputs at frames and expects on probes, the values the game publishes (`wgf_probe_set_value` in `src/app.zc`); its format is `@WGF_ZENC@/bindings/zenc/docs/autopilot-files.md`. Publish what a change does as a probe, and expect on it in an autopilot file.
- A change isn't done until it builds without a warning and its autopilot passes.
