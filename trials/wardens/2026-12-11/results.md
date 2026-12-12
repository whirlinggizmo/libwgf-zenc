# Wardens in Zen C, by fresh agents (2026-12-11)

What an agent pays to build helix's Wardens in Zen C with what a user of libwgf-zenc is given, beside
what libwgf's Zen C entrants paid on 2026-11-28 (libwgf's `games/wardens/trial/results-2026-11-28.md`).
The trial is run here since libwgf stopped running Zen C's (Rob's, 2026-12-11).

Three fresh Sonnet agents, 3 hours each at most, with [run_entrant.py](../run_entrant.py) and the brief
[brief.md](../brief.md): an application made by `tools/new.py` (its `AGENTS.md` read as the session's
`CLAUDE.md`), the binding's `llms.txt`, `wgf.zc` and examples, and zc's own `llms.txt`, where
November's had a Makefile project, libwgf's C headers and examples, and zc's README and `std/`. The
sandbox, the model, and helix's spec and assets are November's. Inputs: libwgf-zenc `ada2537`, libwgf
0.1.0 (api_digest `9a26b148f0c8ff9c`), zc `v0.5.2-182-g00533955` (`hotreload-v0.5.2-5`).

Graded as November's were: helix's `take_screenshots.py` on each application (in a quiet turn), then
a fresh agent with helix's `review-brief.md`, its source line naming the run's `.zc` files
([grade.py](../grade.py)), reading no notes.

## Runs

| run | cost | time | turns | lines | builds | failed | runs | input | cache write | cache read | output | items met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| zenc.001 | $5.53 | 38.0 min | 112 | 2,235 | 36 | 1 | 52 | 188 | 364k | 26.2M | 145k | 37 |
| zenc.002 | $4.77 | 29.0 min* | 100 | 2,048 | 20 | 0 | 39 | 188 | 317k | 22.9M | 121k | 36 |
| zenc.003 | $9.34 | 57.5 min* | 143 | 2,305 | 37 | 0 | 51 | 220 | 681k | 46.7M | 194k | 37 |

Lines are the application's own `.zc` and shaders. Builds are its `cmake --build` commands (headless
ones included), failed the ones whose output had an error, runs its runs of the application (an
autopilot's included). Tokens from `result.json`, which each run's transcript matches
(`transcript.json`). Grades: [zenc.001](grades-zenc.001.md), [.002](grades-zenc.002.md),
[.003](grades-zenc.003.md).

\* How the runs ran: zenc.001 alone, in a quiet turn of the machine (19:02 to 19:40 EST); zenc.002
(20:06 to 20:35) and zenc.003 (21:02 to 21:59) as trial builds, beside up to two other bindings'
entrants and ordinary builds, so their times aren't comparable. zenc.001 and .002 had Claude Code's
whole tool set (zenc.002 used Monitor once; its result is whole all the same), zenc.003 only Bash,
Read, Write, Edit, Glob and Grep (`--tools`, from 4bf021d).

Beside November's means:

| | cost | turns | cache read | output | failed builds | items met |
|---|---:|---:|---:|---:|---:|---:|
| libwgf in C (2026-11-28) | $3.01 | 73 | 11.6M | 88k | 0 to 2 | 35.0 |
| libwgf in Zen C (2026-11-28) | $3.91 | 96 | 16.5M | 110k | 1 to 2 | 35.0 |
| libwgf-zenc (this trial) | $6.55 | 118 | 31.9M | 153k | 0 to 1 | 36.7 |

## What it found

**The language's sheet did what it was for.** Each run read zc's `llms.txt` (8 KB) and the binding's
`llms.txt`, then only the slices of `wgf.zc` they named. None opened zc's README or `std/`, which
November's runs read first and re-read each turn after.

**Better games, at two thirds more cost.** 36.7 items met against November's 35.0, the best of any
entrant on libwgf so far, and almost no compile errors (one failed build in three runs; zenc.002's and
.003's notes report none). But $6.55 a run against $3.91, and zenc.003 alone $9.34.

**The cost is the template's checking, not the language.** Writing and running autopilot files was
each run's largest share of its tool calls (33, 28 and 47 of 111, 99 and 142), then reading the
binding (25, 19, 33) and looking at screenshots (19, 17, 26). The template's `AGENTS.md` says a change
isn't done until it builds without a warning and its autopilot passes, and asks for a probe and an
expectation for what a change does: each run wrote 8 to 11 autopilot files, and ran the application
39 to 52 times. November's entrants had no `AGENTS.md`, and stopped when the spec looked met. Each
turn re-reads the conversation, so the more turns, the dearer each: cache read is 2.7 times the
output's share of the cost (31.9M tokens read against 153k written).

**What was graded wrong:** one item, in one run.

| run | items wrong |
|---|---|
| zenc.002 | 14: the attack layer fades in and out over 0.1 s, not 0.2 (as c.001 to .003 and zenc.001 in November) |

**What the agents met** (their notes, read after grading):

- **The material parameters' names.** `wgf.zc`'s doc comments say "from the table above", and the
  binding had no table: it is in `wgf_material_t`'s own doc comment in libwgf, and the generator
  carried no header's overview or type's comment into `wgf.zc`. zenc.001 took the names from the
  examples; zenc.003 grepped libwgf's `include/` for them (outside its brief; its notes say so).
- **A screenshot lands in the application's data directory** (`user:`), not beside the binary: each
  run looked for it in `build/` first.
- **A model's animation started the frame it was made** fails: its file tree exists from the frame
  after, and two runs retried each frame.
- **An autopilot waiting for a death never ends** when a level up suspends the game first (zenc.001
  and .002).
- **The template's hot reload host** still sets the template's 800 x 600 presentation, which the
  game doesn't expect (zenc.001; none built it).

## What changes for it

- **Done:** each header's overview and its types' doc comments are now in `wgf.zc`, under the
  header's `// ---- wgf_x.h ----` line, and so in the slice `llms.txt` names for it (the material
  table among them, 336 lines of types' comments and 1,342 of overviews). The runs here had the
  binding without them.
- **For Rob: the trial's brief, or the template's `AGENTS.md`.** The brief could say the spec met is
  the end, as November's did, so the trial measures the binding and the language, not the
  template's checking; or the template's rule stays, as a user meets it, and this is its price.
