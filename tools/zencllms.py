"""Writes bindings/zenc/llms.txt, the binding's index for agents (llmstxt.org), from libwgf's API
(libwgf-api.json's `index` and each header's `group` and `purpose`, as libwgf's docs/BINDINGS.md
states them) and the wgf.zc written from it in the same step.

It is read whole, at the start, so what libwgf has is found before it is written by hand:
- what is Zen C's alone first (the binding's import, its callbacks, its handles and their cast,
  where hot reload is described), which libwgf's data can't state;
- libwgf's worked lines ("How do I..."), each call followed by its line in wgf.zc;
- a line a header, under what a game does with it, its purpose and its lines in wgf.zc, so a
  header's calls, each with its doc comment above it, are read as one slice of the file.
An example is linked only where it is this repo's, in Zen C (EXAMPLES): a user is sent to the
binding's files alone, never to libwgf's. A worked line's libwgf example (index.how's `example`)
names the one to port for it.
Line numbers are wgf.zc's as written in the same step, and check.py fails on either when stale.

Standard library only.
"""

import re
from pathlib import Path

ROOT_ZENC = Path(__file__).resolve().parents[1] / 'bindings' / 'zenc'  # where llms.txt is, its links' base

# libwgf's example for a worked line (index.how's `example`) -> this repo's Zen C example of the
# same, relative to bindings/zenc/. A worked line without one here shows no example.
EXAMPLES = {name: f'../../examples/{name}/src/main.zc'
            for name in ('ui-pinned', 'gfx-model', 'ecs-scene-from-file', 'ecs-scenes')}
EXAMPLES['ui-widgets'] = '../../examples/ui-pause/src/main.zc'  # the pause menu: ours, not a port of the gallery

PREAMBLE = """\
# libwgf, in Zen C

> libwgf is a C framework for games, natively, on the web, and on Android. In Zen C, an application \
imports the binding, `import "wgf.zc";`, and calls libwgf's C API by its C names (`wgf_actor_set_position`). \
The binding is one file, [wgf.zc](wgf.zc): every call, with its header's doc comment above it, in sections \
by header.

```
import "wgf.zc";

let layer: wgf_actor_t = 0; // a handle: 0 is none

fn init(_user: void*) {{
    layer = wgf_layer2d_create();
    let box: wgf_actor_t = wgf_shape2d_create();
    wgf_shape2d_set_rectangle(box, 40.0, 40.0);
    wgf_shape2d_set_color(box, WGF_COLOR_GOLD);
    wgf_actor_set_position(box, 100.0, 100.0, 0.0);
    wgf_actor_set_parent(box, layer);
}}

fn frame(_user: void*) {{
    wgf_layer2d_draw(layer);
    wgf_draw_text(0, "hello", 12.0, 12.0, 20.0, WGF_COLOR_WHITE);
}}

fn main() -> i32 {{
    wgf_app_run(init, NULL, frame, NULL, NULL);
    return 0;
}}
```

This is the index: what libwgf has, by what a game does with it. Look here before writing something a game \
usually needs; it is likely a call. Each header's line states what it is for and the lines of wgf.zc that \
declare its calls and enums: read that slice, not the whole file. A call's line is its declaration's, its doc \
comment directly above it.

## Zen C

- **The language:** what differs from C is in zc's own `llms.txt`, 8 KB: read it whole, before writing Zen C. \
It is in zc's share directory (the last line `zc --paths` prints), or, where the installed zc doesn't have it, \
[online](https://raw.githubusercontent.com/robknopf/zenc-hotreload/hotreload-v0.5.2-4/llms.txt). For what both it and libwgf have, use libwgf's: `wgf_rng_next_range` rather than \
`std/random.zc`, `wgf_loop_get_frame_delta_time` rather than `std/time.zc`.
- **A new application:** `python3 tools/new.py <dir>` in libwgf-zenc (CMake for the desktop, the web, and \
Android; [its README](../../templates/zen-c/README.md)). Its game code is `src/app.zc`.
- **Running:** `wgf_app_run(init, tick, frame, shutdown, user)`, each callback a `fn name(user: void*)` or \
`NULL`. `tick` runs at a fixed rate, for the simulation; `frame` once a frame, for drawing.
- **Handles:** each kind is a type of its own (`wgf_actor_t`, `wgf_texture_t`), and `0` is none \
(`if a != 0`). One kind isn't accepted where another goes. A call accepting any handle (\
`wgf_resource_release`, `wgf_resource_get_status`, `wgf_resource_get_path`, `wgf_handle_is_alive`, \
`wgf_handle_get_kind_name`) is passed a cast: `wgf_resource_release((wgf_handle_t)sound)`. A number is made \
a handle the same way: `(wgf_actor_t)events[i + 1]` (`wgf_world_pop_events`).
- **Values:** the math values are structs with their fields (`wgf_vec3_t`'s `x`, `y`, `z`); a color is a \
`u32`, 0xRRGGBBAA (`WGF_COLOR_RED`). The math helpers (`wgf_vec3_add`) and the log macros (`wgf_log_info`) \
are called as in C.
- **Types:** every handle type and math struct, [wgf.zc lines {types}](wgf.zc).
- **Checks:** `zc check -I $WGF_HOME/include -I <this directory> main.zc`, run in `src/`, refuses a wrong kind of handle, a wrong number of arguments, and \
another enum's value, at the `.zc` line. A misspelled name is reported by the C compiler, at the `.zc` \
line ([the binding's README](README.md)).
- **An autopilot** (a run checked without watching it): `wgf_app_enable_autopilot()` before \
`wgf_app_run` links libwgf's runner, and `LIBWGF_AUTOPILOT=<file> ./build/<name>` flies the file (a \
headless build: `-DWGF_HEADLESS=ON`), expecting on what the application publishes with `wgf_probe_set_value`: it logs `wgf_autopilot: PASS` or \
`FAIL`, and a FAIL exits with status 1. \
The template's `src/main.zc` enables it natively, and its `autopilot/smoke.autopilot` is one; \
[ui-pause's](../../examples/ui-pause/autopilot/pause.autopilot) another.
- **Optional parts** ({parts}) are off until enabled, before `wgf_app_run` or first in `init`: \
`wgf_app_enable_gltf()` for a glTF model, `wgf_app_enable_emitters()` for particles (wgf.zc line {enables}). \
Without it, the part's calls and scene-file lines are refused, with an error naming the call.
- **Hot reload:** `cmake -B build -DHOT_RELOAD=ON`; `src/app.zc` is reloaded when saved, its globals \
retained (the template's README, "Hot reload").
- **Examples in Zen C:** [Asteroids](../../examples/asteroids) (a whole game: 2D, scene files, sounds, \
touch controls, hot reload), [the template's app.zc](../../templates/zen-c/src/app.zc), and libwgf's \
examples for its worked lines, ported: [ui-pinned](../../examples/ui-pinned/src/main.zc) (UI over actors, \
skinned), [gfx-model](../../examples/gfx-model/src/main.zc) (a glTF model's parts), \
[ecs-scene-from-file](../../examples/ecs-scene-from-file/src/main.zc) (scenes as files), and \
[ecs-scenes](../../examples/ecs-scenes/src/main.zc) (the stage and its transitions); and one of its \
own, [ui-pause](../../examples/ui-pause/src/main.zc) (a pause menu, a health bar over a 2D actor, an autopilot).
"""


class LlmsError(Exception):
    pass


def sections(wgf_zc):
    """Each header's lines in wgf.zc, from its `// ---- wgf_x.h ----` line to the line before the
    next one's (the last: to the end), as {'wgf_x.h': (first, last)}, 1-based."""
    lines = wgf_zc.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    starts = [(i + 1, m.group(1)) for i, line in enumerate(lines)
              if (m := re.fullmatch(r'// ---- (\S+\.h) ----', line))]
    out = {}
    for at, (first, name) in enumerate(starts):
        last = starts[at + 1][0] - 2 if at + 1 < len(starts) else len(lines)  # the blank line before the next
        out[name] = (first, last)
    return out


def declared_at(wgf_zc):
    """The line each call is declared on in wgf.zc, {'wgf_x': n}."""
    at = {}
    for i, line in enumerate(wgf_zc.split('\n')):
        m = re.match(r'(?:extern fn|fn) (wgf_\w+)\(', line)
        if m:
            at.setdefault(m.group(1), i + 1)
    return at


def types_lines(wgf_zc):
    """The lines of the types' block: from its comment to the line before the first header's."""
    lines = wgf_zc.split('\n')
    first = next((i + 1 for i, line in enumerate(lines) if line.startswith('// Types:')), None)
    header = next((i + 1 for i, line in enumerate(lines) if line.startswith('// ---- ')), None)
    if not first or not header:
        raise LlmsError("wgf.zc's types or its first header's section aren't where llms.txt expects them")
    return first, header - 2


def write(api_json, wgf_zc, guides=None):
    """The index's text, from the parsed libwgf-api.json, the wgf.zc written from it, and libwgf's
    guides copied to docs/ ({file name: text}), each linked by its title."""
    index = api_json.get('index')
    if not index:
        raise LlmsError('libwgf-api.json has no index (a libwgf before 690517c7): llms.txt requires it')
    spans, at = sections(wgf_zc), declared_at(wgf_zc)
    first, last = types_lines(wgf_zc)
    if 'wgf_app_enable_gltf' not in at:
        raise LlmsError("wgf.zc doesn't declare wgf_app_enable_gltf, which llms.txt names")
    parts = {call[len('wgf_app_enable_'):]: n for call, n in at.items()
             if call.startswith('wgf_app_enable_') and call != 'wgf_app_enable_autopilot'}
    out = [PREAMBLE.format(types=f'{first}–{last}', parts=', '.join(sorted(parts)), enables=min(parts.values()))]
    if guides:
        links = []
        for name, text in sorted(guides.items()):
            title = next((line[2:].strip() for line in text.splitlines() if line.startswith('# ')), name)
            links.append(f'[{title}](docs/{name})')
        out[0] += '- **Guides to libwgf\'s file formats:** ' + '; '.join(links) + '.\n'
    out += ['## How do I...', '']
    for entry in index['how']:
        how = entry['how']
        for call in entry['calls']:
            if call not in at:
                raise LlmsError(f"libwgf-api.json's index names {call}, which wgf.zc doesn't declare")
            how = how.replace(f'`{call}`', f'`{call}` (line {at[call]})', 1)
        ours = EXAMPLES.get(entry['example'])
        if ours and not (ROOT_ZENC / ours).resolve().is_file():
            raise LlmsError(f'EXAMPLES names {ours}, which isn\'t there')
        shown = f' Example: [{ours.split("/")[3]}]({ours}).' if ours else ''
        out.append(f'- **{entry["task"]}**: {how}.{shown}')
    headers = api_json['headers']
    for group in index['groups']:
        out += ['', f'## {group}', '']
        for h in sorted((h for h in headers if h.get('group') == group), key=lambda h: h['path'].rsplit('/', 1)[-1]):
            name = h['path'].rsplit('/', 1)[-1]
            if name not in spans:
                raise LlmsError(f"wgf.zc doesn't have {name}'s section")
            a, b = spans[name]
            purpose = h.get('purpose') or ''
            out.append(f'- **{name}**, wgf.zc lines {a}–{b}' + (f': {purpose}' if purpose else ''))
    placed = {h['path'] for h in headers if h.get('group') in index['groups']}
    missing = [h['path'] for h in headers if h['path'] not in placed]
    if missing:
        raise LlmsError("libwgf-api.json's index doesn't place " + ', '.join(missing))
    return '\n'.join(out) + '\n'
