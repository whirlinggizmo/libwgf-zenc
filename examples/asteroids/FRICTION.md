# Friction log: Asteroids in Zen C on libwgf

What got in the way while porting libwgf's `games/asteroids` (Haxe, 465 lines) to Zen C
on the C API (620 lines), with the tcc reload host. Each item says what happened and what
was done about it. Untriaged.

## libwgf

1. **Four public functions were built hidden** (fixed in libwgf, 2026-11-23).
   `wgf_presentation_set_bar_color`, `wgf_presentation_get_bar_color`,
   `wgf_draw_set_blend_mode` and `wgf_draw_get_blend_mode` were declared `WGF_API` but had
   hidden visibility in `libwgf.a`: a source file didn't include their headers. A
   statically linked application never noticed; code loaded at run time couldn't find them.
   The host handed them to tcc by hand until the fix; it no longer does.
2. **`wgf.h` is not an umbrella header.** It declares only the version calls. The game
   lists the 27 headers it uses (`src/game/state.zc`).
3. **An autopilot requires `wgf_app_enable_autopilot()`.** Without it the run fails with a
   clear message. The host calls it when `LIBWGF_AUTOPILOT` is set.
4. **No behavior objects on the C API.** The Haxe binding's runtime turns world events
   into calls on behavior classes. Here `take_events()` in `src/game/game.zc` does it: about 40
   lines, and per-behavior data needs a home (one `ShipData` in the state; a rock's size
   stays in its behavior parameter).

## Zen C

5. **It can't see C types.** `let at: wgf_vec3_t = ...` warns "Unknown type (assuming
   external C struct)". Leaving the type off works, but only compiles under tcc when the
   transpile is given `--cc tcc` (otherwise the C uses `__auto_type`, which tcc lacks).
   *Partly fixed (fork `main` a530a462, 2026-11-25):* zc now reads the headers an application
   includes, so a C type is known and doesn't warn. It still doesn't know C types' fields
   or functions' signatures, so the `__auto_type` issue stays (phase 2 in the task list).
   *Fixed (fork `feat/c-types` 64f3b744, 2026-11-26, merged into `feat/reload-harness`):* zc
   reads C declarations whole, so C values get their real types (`wgf_vec3_t at =
   wgf_vec3_make(...)`); the game's C doesn't have any `__auto_type` left and compiles with tcc
   without `--cc tcc`.
6. **It can't see C names either.** A misspelled `wgf_` function or constant passes
   `zc` and is caught by the C compiler. The error still points at the `.zc` line.
   *Fixed (fork `main` a530a462, 2026-11-25):* it is a zc error at the `.zc` line with
   the closest name ("Undefined function 'wgf_draw_rectt'; did you mean
   'wgf_draw_rect'?"), in builds and reloads (the Reloader passes its include
   directories to zc). Constants are checked when written in capitals, as C's are.
   `ZC_NO_C_NAMES=1` turns it off.
7. **Text for C calls is `snprintf` into a `char` buffer.** Whether an interpolated
   string can be passed as a `const char*` was not tried.
8. **Lookup tables became `if` chains** (`rock_radius`, `rock_speed`, `rock_points`).
   Constant arrays were not tried.
9. **Casts and `f` suffixes everywhere.** `(float)WIDTH / 2.0f`. Whether the suffix is
   required was not checked.
10. **Functions are visible application-wide.** `rock.zc` calls `ship_explode` and `add_score`
    without importing their files. Convenient; nothing says where they come from.

## Hot reload

11. **The game's globals reset on reload,** so all state was in `GameState`, passed to
    24 of the game's 32 functions as `game`. Once the fork kept globals across reloads,
    the state became one global, `let game: GameState;` (state.zc), and the parameter
    went: the functions take only what they work on, and the host doesn't hold any state.
12. **Changing `GameState`'s layout while running** used to read the old bytes as the
    new layout. Now the Reloader moves the global to the new layout on reload (fields by
    name, enums by variant name) and says what it did ("moved the globals:
    game.lives_bonus added"). Only a pointer to a type whose layout changed would stop a
    reload; the game doesn't have any (libwgf's objects are integer handles).

## Porting

13. **Argument evaluation order.** Haxe evaluates a call's arguments left to right; C
    leaves it open. Two random numbers drawn in one call's arguments had to be split into
    two statements for a seeded run to match.
14. **Random-call order is part of the game.** The playthrough's seed assumes the Haxe
    game's exact order of random draws; `next_wave` had to draw them the same way.
