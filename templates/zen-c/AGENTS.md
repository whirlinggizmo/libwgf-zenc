# Agent instructions

@NAME@ is a game on [libwgf](https://github.com/whirlinggizmo/libwgf), in Zen C. The README states how it is built, run, and hot reloaded.

## Before writing something a game usually requires

Read libwgf's index for Zen C, `@WGF_ZENC@/bindings/zenc/llms.txt`, whole: what libwgf has, a line a header, by what a game does with it, and what is Zen C's alone (the import, the callbacks, the handles and their cast). A health bar over a character, a menu drawn from the game's art, a pause menu, a level in a file, a camera that follows, a timer's ease: each is a call. Write it yourself only when the index doesn't have it.

- Each header's line names its lines in the binding, `@WGF_ZENC@/bindings/zenc/wgf.zc`: every call there with its doc comment above it. Read that slice; the file is large.
- How the calls fit together in a whole game: Asteroids, `@WGF_ZENC@/examples/asteroids/src/`.

## How this game is checked

- `zc check main.zc`, run in `src/` with `-I @WGF_HOME@/include -I @WGF_ZENC@/bindings/zenc`, refuses a wrong kind of handle, a wrong number of arguments, and another enum's value, at the `.zc` line. A misspelled name is reported by the C compiler when built.
- `cmake --build build` builds it; a change isn't done until it builds without a warning and runs.
