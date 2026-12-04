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
## Today's games (2026-12-04)

### pinpoint
```
  1. Starting
  2. Turning
  3. Data
  4. Decimal
  5. Get to the (say your main idea)

  answer: Words that come before “point”!
```

### crossclimb
```
game      : crossclimb
number    : 948
date      : 2026-12-04
difficulty: None

Ladder (word : clue, top -> bottom):
  hard : The top + bottom rows = A two-word phrase for a printed version of an electronic file. Keep in mind: The first word may be at the bottom.
  hare : Tortoise's fabled opponent
  have : Possess
  cave : Earth feature that's also a synonym for "relent"
  cape : Garment fastened to a superhero's neck
  cope : Successfully deal with difficulties
  copy : The top + bottom rows = A two-word phrase for a printed version of an electronic file. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..    7   ..   ..   ..   ..    1 |
+                                  +
| ..   ..   ..    3   ..   ..   .. |
+                                  +
| ..   ..   ..   ..   ..    5   .. |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
| ..    6   ..   ..   ..   ..   .. |
+                                  +
| ..   ..   ..    2   ..   ..   .. |
+                                  +
|  8   ..   ..   ..   ..    4   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | . | . | . | . | S |
+---+---+---+---+---+---+
| M | . | . | . | . | M |
+---+---+-=-+-x-+---+---+
| . | . x . | . x . | . |
+---+---+---+---+---+---+
| . | . x . | . = . | . |
+---+---+-x-+-x-+---+---+
| M | . | . | . | . | S |
+---+---+---+---+---+---+
| S | . | . | . | . | M |
+---+---+---+---+---+---+
```

### queens
```
🟥🟧🟧🟧🟨🟨🟨🟩
🟥🟥🟧🟧🟨🟨🟩🟩
🟥🟥🟦🟦🟦🟩🟩🟩
🟪🟪🟪🟦🟦🟩🟩🟩
🟪🟪🟦🟦🟦🟩🟩🟩
🟫🟦🟦🟦🟦🟦🟩🟩
🟫🟫🟦⬛⬛🟦🟦🟦
🟫🟫⬛⬛⬛🟦🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 4 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 1 │   ┃ 4 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 5 │   │ 1 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 6 │   ┃ 3 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 5 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │ 2 ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| +2 | .. | +3 | .. | +2 | .. | |2 |
+----+----+----+----+----+----+----+
| .. | |3 | .. | .. | .. | +3 | .. |
+----+----+----+----+----+----+----+
| +2 | .. | +2 | .. | =4 | .. | +2 |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| +2 | .. | =4 | .. | +2 | .. | +2 |
+----+----+----+----+----+----+----+
| .. | +3 | .. | .. | .. | -3 | .. |
+----+----+----+----+----+----+----+
| -2 | .. | +2 | .. | +2 | .. | +2 |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| A | E | # | # | I | O |
+---+---+---+---+---+---+
| R | R | U | T | S | M |
+---+---+---+---+---+---+
| E | M | # | # | T | E |
+---+---+---+---+---+---+
| T | A | C | E | R | M |
+---+---+---+---+---+---+
| N | L | I | S | G | R |
+---+---+---+---+---+---+
| E | I | # | # | O | U |
+---+---+---+---+---+---+

Words:
  CAMERA
  GOURMET
  MOISTURE
  RESILIENT
```

### sumbreak
```
+-------+-------+-------+
| 1     | Add 2 | 3     |
+-------+-------+-------+
| 1     | 4     | Add 2 |
+-------+-------+-------+
|       | Add 2 | 5     |
+-------+-------+-------+
```
<!-- DAILY-GAMES-END -->
