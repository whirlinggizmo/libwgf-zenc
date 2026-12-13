# Wardens in Zen C, by fresh agents (2026-12-11)

Two rounds: the first with the brief as it was, the second (below, ["Spec met"](#second-round-spec-met))
with the spec met as the end, Rob's choice after the first.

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
turn re-reads the conversation, so the more turns, the dearer each: 31.9M tokens read from the
cache against 153k written.

**What was graded wrong:** one item, in one run.

| run | items wrong |
|---|---|
| zenc.002 | 14: the attack layer fades in and out over 0.1 s, not 0.2 (as c.001 to .003 and zenc.001 in November) |

**What the agents met** (their notes, read after grading):

- **The material parameters' names.** `wgf.zc`'s doc comments say "from the table above", and the
  binding had no table: it is in `wgf_material_t`'s own doc comment in libwgf, and the generator
  carried no header's overview or type's comment into `wgf.zc`. zenc.001 took the names from the
  examples; zenc.003 grepped libwgf's `include/` for them (outside its brief; its notes say so).
- **A screenshot lands in the application's data directory** (`user:`), not beside the binary
  (zenc.001's notes).
- **A model's animation started the frame it was made** fails: its file tree exists from the frame
  after, and zenc.001 retried each frame.
- **An autopilot waiting for a death never ends** when a level up suspends the game first (zenc.001
  and .002).
- **The template's hot reload host** still sets the template's 800 x 600 presentation, which the
  game doesn't expect (zenc.001; none built it).

## What changes for it

- **Done:** each header's overview and its types' doc comments are now in `wgf.zc`, under the
  header's `// ---- wgf_x.h ----` line, and so in the slice `llms.txt` names for it (the material
  table among them, 336 lines of types' comments and 1,342 of overviews). The runs here had the
  binding without them.
- **Rob's choice:** the spec met is the end; the template's autopilot files aren't required
  (the brief, 6828f97). The second round, below, ran so.

## Second round: spec met

The same, but for two things: the brief's new line (`AGENTS.md`'s autopilot files and probes
aren't required: the spec met is the end), and the binding with its headers' overviews and types'
comments (libwgf-zenc `6828f97`; libwgf and zc as the first round's). The three ran one after
another as trial builds (22:45 to 00:07 EST), each beside up to two other bindings' entrants, so
their times aren't comparable; each had only the six tools.

| run | cost | time | turns | lines | builds | failed | runs | input | cache write | cache read | output | items met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| zenc.001 | $4.75 | 23.8 min | 87 | 1,895 | 16 | 0 | 21 | 148 | 316k | 23.5M | 113k | 36 |
| zenc.002 | $5.28 | 26.2 min | 105 | 2,317 | 22 | 0 | 33 | 150 | 344k | 26.1M | 129k | 37 |
| zenc.003 | $5.20 | 24.9 min | 100 | 2,119 | 24 | 1 | 34 | 158 | 329k | 26.7M | 122k | 35 |

Grades: [zenc.001](specmet/grades-zenc.001.md), [.002](specmet/grades-zenc.002.md),
[.003](specmet/grades-zenc.003.md).

| | cost | turns | cache read | output | failed builds | items met |
|---|---:|---:|---:|---:|---:|---:|
| libwgf in C (2026-11-28) | $3.01 | 73 | 11.6M | 88k | 0 to 2 | 35.0 |
| libwgf in Zen C (2026-11-28) | $3.91 | 96 | 16.5M | 110k | 1 to 2 | 35.0 |
| libwgf-zenc, first round | $6.55 | 118 | 31.9M | 153k | 0 to 1 | 36.7 |
| libwgf-zenc, spec met | $5.08 | 97 | 25.4M | 121k | 0 to 1 | 36.0 |

**What was graded wrong:**

| run | items wrong |
|---|---|
| zenc.001 | 37: one generator for the enemies' spawns and the gems' spin, animation offsets and cards, so a seed's enemies drift with play |
| zenc.003 | 14: the attack layer and the enemies' hit and death blend over 0.1 s; 17: the sword reaches 2.3 m, not 2 |

### What it found

**The brief's end cut a fifth of the cost; November's is still a fifth below.** $5.08 against
the first round's $6.55, in November's number of turns (97 against 96), with 3 to 7 autopilot files a
run left (they were how each checked its game headless). The rest is reading: 25.4M tokens of cache
read against November's 16.5M in as many turns, so each turn carries more.

**What each turn carries.** Each run read about 250,000 characters of the binding (`wgf.zc`'s
header slices whole, and the index, 21 KB), three quarters of all it read as text, and looked at 24 or 25 screenshots. Both stay in the
conversation and are read again each turn after. A header's slice is every call in it with its doc
comment, and now its overview too, where a run needs a few calls of it.

**The language:** each run hit `Cannot assign to const variable` for `let p: const char*` reassigned
(zc takes the `const` as the variable's, where C takes it as what it points to), as zenc.001 of the
first round did. A zc bug, the zenc session found: zc writes the C as a pointer to const chars, but
its assignment check holds the pointer itself const. Reported as zenc-lang-ce/zenc#644 and fixed by #645, in zc `hotreload-v0.5.2-7`; with an earlier zc, `char*` with a cast. No other Zen C error was reported twice.

**Open:** whether the index should name each call's own lines, so a run reads the calls it needs
rather than a header's whole slice. That is the binding's, and Rob's to choose.
