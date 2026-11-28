# LinkedIn Games Extractor
Capture the daily **LinkedIn Games** puzzles into per-day JSON files so they
can be inspected or replicated offline. All **eight** games are implemented and
captured with **Playwright**.
- Games: `zip`, `tango`, `queens`, `minisudoku`, `patches`, `wend`,
  `pinpoint`, `crossclimb`
- Output: `outputs/<YYYY-MM-DD>/<game>.json`, one file per game per day.

## Developer docs
See [`AGENTS.md`](./AGENTS.md) for the full architecture, the CI pipeline, the
local Telegram-posting cron, conventions, how to use, and how to add a new game.

<!-- DAILY-GAMES-START -->
## Today's games (2026-11-28)

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..    4   ..   .. |
+                                  +
| .. | ..   .. | ..   ..    1   .. |
+    +         +                   +
| ..   .. |  6   .. |  7   ..   .. |
+         +         +              +
| .. | ..   ..   ..   ..   .. | .. |
+    +                        +    +
| ..   ..    8 | ..    2 | ..   .. |
+              +         +         +
| ..    5   ..   .. | ..   .. | .. |
+                   +         +    +
| ..   ..    3   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . = . |
+---+---+---+---+---+---+
| . = . | . | . | . = . |
+---+---+---+---+---+---+
| . = . | . | . | S | M |
+---+---+---+---+---+---+
| M | S | . | . | . x . |
+---+---+---+---+---+---+
| . x . | . | . | . x . |
+---+---+---+---+---+---+
| . = . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
⬛⬛⬛⬛⬛🟧🟧⬛
⬛⬛⬛⬛⬛🟧⬛⬛
🟥🟥🟥⬛⬛🟧🟧⬛
🟥🟨🟥🟨⬛⬛⬛⬛
🟪🟨🟨🟨🟩🟩🟫⬛
🟪🟪🟪🟦🟦🟩🟫⬛
🟪🟪🟪🟦🟩🟩🟫🟫
🟪🟪🟪🟦🟦🟫🟫🟫
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 1 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │   ┃   │   │ 1 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 3 │   ┃   │   │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │   │   ┃   │ 3 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 5 │   │   ┃   │ 2 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 3 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | -6 | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | -6 | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | |6 | .. | .. | .. | .. | +7 |
+----+----+----+----+----+----+----+
| .. | .. | .. | +3 | .. | .. | .. |
+----+----+----+----+----+----+----+
| +3 | .. | .. | .. | .. | |6 | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | |6 | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | -6 | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| # | # | S | A | T | # | # |
+---+---+---+---+---+---+---+
| # | A | F | N | F | I | # |
+---+---+---+---+---+---+---+
| T | N | # | D | # | W | S |
+---+---+---+---+---+---+---+
| A | H | S | I | E | T | A |
+---+---+---+---+---+---+---+
| S | Y | # | L | # | C | T |
+---+---+---+---+---+---+---+
| # | E | S | B | P | E | # |
+---+---+---+---+---+---+---+
| # | # | T | A | S | # | # |
+---+---+---+---+---+---+---+

Words:
  SAND
  SWIFT
  FANTASY
  SPECTATE
  ESTABLISH
```

### pinpoint
```
  1. Fin
  2. Airlock
  3. Ballast tanks
  4. Periscope
  5. Diving planes (to go underwater)

  answer: Parts of a submarine!
```

### crossclimb
```
game      : crossclimb
number    : 942
date      : 2026-11-28
difficulty: None

Ladder (word : clue, top -> bottom):
  gold : The top + bottom rows = A two-word phrase for a sudden migration to a place where precious resources are found, such as California in the mid-1800s. Keep in mind: The first word may be at the bottom.
  hold : Don't sell yet, as stocks
  hole : Damage in an old sock, often
  hose : Tube for spraying water
  rose : Red flower, or a past-tense verb
  ruse : Sly and deceptive tactic
  rush : The top + bottom rows = A two-word phrase for a sudden migration to a place where precious resources are found, such as California in the mid-1800s. Keep in mind: The first word may be at the bottom.
```
<!-- DAILY-GAMES-END -->
