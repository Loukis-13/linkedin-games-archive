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
## Today's games (2026-12-28)

### pinpoint
```
  1. Mystery
  2. Fantasy
  3. Drama
  4. Biography
  5. Science Fiction

  answer: Common book (and other media) genres!
```

### crossclimb
```
game      : crossclimb
number    : 972
date      : 2026-12-28
difficulty: None

Ladder (word : clue, top -> bottom):
  shut : The top + bottom rows = A two-word phrase meaning to safely turn off a computer. Keep in mind: The first word may be at the bottom.
  shot : Opportunity, or an attempt at goal
  soot : Residue found in chimneys
  soon : Imminently
  moon : Celestial body that may be "full" or "new"
  mown : Trimmed, as grass
  down : The top + bottom rows = A two-word phrase meaning to safely turn off a computer. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   .. |
+     ----                ----     +
| .. | ..   ..    9   ..   .. | .. |
+    +                        +    +
| .. |  3   ..    2   ..    8 | .. |
+    +                        +    +
| .. |  6   ..    1   ..   11 | .. |
+    +                        +    +
| .. |  5   ..    7   ..   10 | .. |
+    +                        +    +
| .. | ..   ..    4   ..   .. | .. |
+    +----                ----+    +
| ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | M | . | . | . |
+---+---+---+-x-+---+---+
| . | . | S | . | . | . |
+---+---+---+-x-+---+---+
| M | S | S | . x . x . |
+---+---+---+---+---+---+
| . x . x . | M | S | S |
+---+---+-x-+---+---+---+
| . | . | . | S | . | . |
+---+---+-x-+---+---+---+
| . | . | . | S | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟥🟥🟦🟦🟦🟨🟦
🟦🟥🟦🟦🟧🟦🟨🟨
🟦🟦🟦🟧🟧🟦🟦🟦
🟦🟦🟫🟦🟦🟦🟦🟦
🟦🟦🟫🟫🟦🟦🟩🟦
⬛🟦🟦🟪🟪🟦🟩🟩
⬛⬛🟦🟦🟪🟦🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ 1 │   │   ┃   │   │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 2 │   │   ┃ 5 │   │ 3 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 3 │   │   ┃ 2 │   │ 4 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │   │ 6 ┃   │   │ 5 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 5 │   │ 3 ┃   │   │ 6 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 6 │   │   ┃   │   │ 1 ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| +2 | .. | +4 | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| +8 | .. | +4 | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | |4 | .. | |6 |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | -4 | .. | =4 |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| S | O | P | E | L |
+---+---+---+---+---+
| T | # | # | # | F |
+---+---+---+---+---+
| N | A | # | Z | T |
+---+---+---+---+---+
| E | # | # | # | R |
+---+---+---+---+---+
| R | A | Q | U | A |
+---+---+---+---+---+

Words:
  ELF
  POST
  ARENA
  QUARTZ
```

### sumbreak
```
+---+---+---+
| 1 | 1 |   |
+---+---+---+
| 1 | 2 | 2 |
+---+---+---+
| 1 | 4 | 2 |
+---+---+---+
|   | 1 | 1 |
+---+---+---+
```
<!-- DAILY-GAMES-END -->
