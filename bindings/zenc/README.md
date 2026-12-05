# libwgf's Zen-C binding

libwgf from [Zen C](https://github.com/zenc-lang-ce/zenc): one file, `wgf.zc`, that declares libwgf's whole C API to `zc`. It's generated from libwgf's API, `libwgf-api.json` beside it: a copy of the `libwgf-api.json` at the top of the libwgf the binding is pinned to (`tools/gen_binding.py`, written by `tools/zencbinding.py`; `--wgf <libwgf>` moves the pin). So a new or changed call reaches Zen C with the next regeneration.

Zen C compiles to C, so the binding calls libwgf's C directly: no boundary, nothing copied. On the web the same application builds with Emscripten into one wasm with libwgf.

## What it declares

- **Every exported call,** as `extern fn`, with its header comment above it (`///`). The C compiler checks each prototype `zc` emits against the header's, so a call's types can't drift.
- **Each kind of handle as a type of its own:** `wgf_actor_t`, `wgf_texture_t`, and the rest are `opaque alias`es of `u32`. zc refuses a texture where an actor goes, and accepts `0` for "none" (`wgf_sprite_create(0)`, `if a != 0`). A call taking any handle (`wgf_resource_release`) takes every kind, and `(u32)a` gives the number. `wgf_handle_t` and `wgf_color_t` are plain aliases of `u32`.
- **The math values** (`wgf_vec3_t`, `wgf_quat_t`, `wgf_mat4_t`, ...), opaque to `zc`. Their fields work, and the C compiler checks them.
- **Every enum and its values,** and the `#define`s of numbers and colors (`WGF_COLOR_RED`), each typed.
- **The math helpers** (`wgf_vec3_add`, `wgf_mat4_mul`, ...), which the headers define `static inline`, and the log macros (`wgf_log_info`), declared by name: callable as C defines them.

Nothing in it is emitted twice: the file includes libwgf's headers for the C compiler, and declares to `zc` only in forms that don't emit C of their own.

## Use

```
import "wgf.zc";

fn frame(_user: void*) {
    let sprite: wgf_actor_t = wgf_sprite_create(0);
    wgf_actor_set_position(sprite, 10.0, 20.0, 0.0);
    wgf_sprite_set_tint(sprite, WGF_COLOR_RED);
}

fn main() -> i32 {
    wgf_app_run(NULL, NULL, frame, NULL, NULL);
    return 0;
}
```

An application builds with CMake, through libwgf-zenc's `cmake/wgf_zenc.cmake` (the repo's README says how), which obtains each platform's link line from libwgf's `cmake/wgf_app.cmake`. By hand on Linux, against `WGF_HOME`'s headers and its debug variant:

```
zc transpile -I $WGF_HOME/include main.zc -o main.c
cc -I $WGF_HOME/include main.c $WGF_HOME/lib/linux-x64/debug/libwgf.a -lstdc++ -lpthread -ldl -lm \
   -lX11 -lXi -lXcursor -lXrandr -lGL -lasound -o main
```

A headless variant (`lib/linux-x64/debug-headless`) requires only `-lstdc++ -lpthread -ldl -lm` (the archive holds C++: RmlUi and Jolt).

## What zc checks, and what the C compiler does

The binding requires the zc of [zenc-hotreload](https://github.com/robknopf/zenc-hotreload) at tag `hotreload-v0.5.2-rc3-2` or later: an older zc refuses `0` as a handle. That zc reads the C headers an application includes and knows every name and type they declare. So a misspelled `wgf_` call or `WGF_` constant, a field that isn't there, a wrong number of arguments, another enum's value, and one kind of handle for another are zc errors at their `.zc` line, the first with a suggestion:

```
error: Undefined function 'wgf_actor_set_postion'; did you mean 'wgf_actor_set_position'?
error: Undefined name 'WGF_ACTOR_DESTORY_CHILDREN'; did you mean 'WGF_ACTOR_DESTROY_CHILDREN'?
```

```
error: Type validation failed. Expected 'wgf_actor_t', but got 'wgf_texture_t'
error: Argument 1 of 'wgf_draw_set_blend_mode' is a 'enum wgf_easing_t', but the parameter is a 'enum wgf_alpha_mode_t'
```

What zc still lets through, the C compiler catches at the `.zc` line: a string where a number goes, and a struct put into a number (Zen C's task 35).

## Checks

`tools/check.py --wgf <a staged headless variant>`: the binding isn't stale, and its pinned API is that variant's `libwgf-api.json`, and its test (`test/main.zc`) is transpiled by `zc`, then built against the variant and run, by the C compiler and by tcc when there is one. The test is skipped, and says so, without `zc` on PATH (or `ZC`).
