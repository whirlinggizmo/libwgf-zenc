# Wardens in Zen C, by fresh agents: each call's lines (2026-12-12)

The third round of libwgf-zenc's Wardens trial, beside [2026-12-11's two](../2026-12-11/results.md).
What changed: the binding's index names each call's own lines, so a run reads the calls it needs,
not a header's whole slice of `wgf.zc` (Rob's choice after the second round). The brief's end is the
second round's: the spec met.

## What was given

As the second round, but for:

- **`bindings/zenc/calls.txt`** (8043cee): a line a call, enum and type, by header, its lines in
  `wgf.zc` and its doc comment's first sentence, the header's overview first. `llms.txt`'s line for
  a header names its lines in `calls.txt`, not in `wgf.zc`, and its worked lines each call's own
  lines (its doc comment and declaration). The template's `AGENTS.md` and the brief say to read a
  header's lines of `calls.txt`, then the calls' lines in `wgf.zc`.
- **libwgf** f0efa489 (eb448d45: `wgf_app_start`, `wgf_app_step`, `wgf_app_stop`; the second round
  had 9a26b148), and **zc** `hotreload-v0.5.2-7` (v0.5.2-188-g91ab8f09: the `const char*` fix; the
  second round had -5). So not all of the change is the index's.

Inputs: libwgf-zenc `8043cee`, libwgf 0.1.0 (api_digest `f0efa489c1b7e81d`), zc `v0.5.2-188-g91ab8f09`.
Three fresh Sonnet agents, one after another as trial builds (21:24 to 22:38 EST), each beside other
sessions' builds, so their times aren't comparable. Graded as before ([grade.py](../grade.py)).

## Runs

| run | cost | time | turns | lines | builds | failed | runs | input | cache write | cache read | output | items met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| zenc.001 | $5.24 | 27.5 min | 97 | 2,145 | 22 | 0 | 33 | 158 | 409k | 24.5M | 115k | 35 |
| zenc.002 | $3.61 | 21.3 min | 73 | 1,965 | 20 | 0 | 24 | 114 | 263k | 15.9M | 97k | 35 |
| zenc.003 | $4.28 | 17.7 min | 83 | 2,182 | 15 | 1 | 20 | 130 | 366k | 18.5M | 96k | 34 |

Builds are the Bash commands with `cmake --build`; failed, those whose output had a compiler or
linker error (a build's autopilot reporting FAIL isn't counted); runs, the times `./build/wardens`
appears in a command. Counted so, the second round's runs are 19, 32 and 24 (its table's 21, 33 and
34 were counted otherwise). Grades: [zenc.001](grades-zenc.001.md), [.002](grades-zenc.002.md),
[.003](grades-zenc.003.md).

| | cost | turns | cache read | output | failed builds | items met |
|---|---:|---:|---:|---:|---:|---:|
| libwgf in C (2026-11-28) | $3.01 | 73 | 11.6M | 88k | 0 to 2 | 35.0 |
| libwgf in Zen C (2026-11-28) | $3.91 | 96 | 16.5M | 110k | 1 to 2 | 35.0 |
| libwgf-zenc, first round | $6.55 | 118 | 31.9M | 153k | 0 to 1 | 36.7 |
| libwgf-zenc, spec met | $5.08 | 97 | 25.4M | 121k | 0 to 1 | 36.0 |
| libwgf-zenc, each call's lines | $4.38 | 84 | 19.6M | 103k | 0 to 1 | 34.7 |

**What was graded wrong:**

| run | items wrong |
|---|---|
| zenc.001 | 14: enemies blend hit and death over 0.1 s; 37: one generator for spawns, gem spin and outfits, so a seed's enemies drift with play |
| zenc.002 | 14: the attack layer starts over 0.1 s; 33: a gear card's outfit differs from the slot's, not from all she wears |
| zenc.003 | 14: the attack layer over 0.1 s in, 0.15 out; 17: the sword reaches 2.35 m; 23: contact damage 8/s however many enemies touch her |

## What it found

**The index did what it was for; a seventh of the cost went with it.** $4.38 a run against the
second round's $5.08, in 84 turns against 97, and 19.6M tokens read from the cache against 25.4M.
Each run read `calls.txt` first and then `wgf.zc` by line ranges (`sed -n 'a,b;c,d p'`), some of
them leaving out the comments. Of November's Zen C entrants' cost it is 12% above, from two thirds above in
the first round. 34.7 items met is November's 35.0 within a run's spread; item 14 (a blend of 0.1 s)
is wrong in every run, as in November's.

**What each turn carries.** Each tool result's tokens, times the turns after it (screenshots at
their image size):

| | `wgf.zc` | `calls.txt` | `llms.txt` | screenshots | the rest |
|---|---:|---:|---:|---:|---:|
| second round, a run | 56 to 61% | | 8 to 9% | 10 to 13% | 20 to 22% |
| this round, a run | 24 to 45% | 13 to 28% | 11 to 13% | 8 to 10% | 21 to 26% |

A run read 18k to 39k tokens of `wgf.zc`, against the second round's 53k to 60k, and 10k to 19k of
`calls.txt`. Screenshots (14k to 28k tokens, 12 to 23 of them, from the run's middle on) are a tenth
of what tool results carry, and tool results only a part of the cache read: the rest is the session's
own instructions and what the agent writes. `calls.txt` is now a quarter of what the binding costs a
run: its summaries, a whole first sentence each, could be shorter.

**What the agents met** (their notes, read after grading):

- **A custom shader has none of a material's lighting.** Each run's hit flash needed a surface shader
  of its own on a lit, skinned enemy, and so lit it by hand (copying each glTF material's base color,
  metallic and roughness into a custom material): close to the built-in look, not the same. As in
  the earlier rounds. A libwgf question: a custom shader that adds to the built-in shading.
- **A screenshot is two calls** (`wgf_render_read_screen`, then `wgf_texture_read_save` when the read
  is done, a frame later): zenc.001's first try saved nothing.
- **`wgf_ui_get_focus()` returns `""`, not NULL,** for no focus (zenc.003).
- **A skin's tint is the style's, not a widget's,** so two skinned bars share one tint (zenc.003).
- **The language:** no run reported the `const char*` error, which zc -7 fixes. zenc.003's only
  Zen C slip was a call's name (`wgf_time_get`, for `wgf_time_get_seconds`); zenc.002 had no compile
  error at all.
- **200 enemies at about 10 fps** on this machine's software rendering: the cost is libwgf's skinned
  drawing (zenc.002: 740,000 triangles, the game's own code under 1 ms), so "no stutter" is not shown.

**The harness:** zenc.001 called Monitor once (to wait for a background command), although each run
is given only Bash, Read, Write, Edit, Glob and Grep (`--tools`, `--allowedTools`); why it was
offered isn't known yet (perhaps beside a background Bash command). One call, not counted against the round.
