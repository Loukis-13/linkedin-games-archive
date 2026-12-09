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
## Today's games (2026-12-09)

### pinpoint
```
  1. Crab legs
  2. Lords a-leaping
  3. Bowling pins
  4. Digits in the decimal system
  5. Fingers (use them to count to)

  answer: Things that come in groups of 10!
```

### crossclimb
```
game      : crossclimb
number    : 953
date      : 2026-12-09
difficulty: None

Ladder (word : clue, top -> bottom):
  moon : The top + bottom rows = A two-word phrase for a celestial phase also known as "first quarter" or "last quarter." Keep in mind: The first word may be at the bottom.
  toon : Short word for an animation
  tool : Item that helps with a task
  toll : Fee paid to drive on a bridge or a road
  tall : "That's a ___ order" (response to a difficult request)
  hall : ___ of Fame (place for the greatest)
  half : The top + bottom rows = A two-word phrase for a celestial phase also known as "first quarter" or "last quarter." Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..    8    1   .. |
+                             +
| ..   ..   ..   ..   ..   .. |
+                             +
|  7    2   ..   ..   ..   .. |
+                             +
| ..   ..   ..   ..    5    3 |
+                             +
| ..   ..   ..   ..   ..   .. |
+                             +
| ..    6    4   ..   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | M | S | M | S | S |
+---+---+---+---+---+---+
| . = . | . = . | . x . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . = . | . x . | . = . |
+---+---+---+---+---+---+
| S | M | M | S | M | S |
+---+---+---+---+---+---+
```

### queens
```
🟪🟪🟪🟪🟧🟧🟧🟧🟨
🟩🟩🟩🟩🟩🟩🟩🟧🟨
🟩🟩🟩⬜⬜⬜🟩🟩🟨
🟩🟥⬜⬜⬜⬜⬜🟩🟨
🟥🟥⬜⬜⬜⬜⬜🟩🟩
🟫🟥⬜⬜⬜⬜⬜🟩🟥
🟫🟥🟥⬜⬜⬜🟥🟥🟥
🟫⬛🟥🟥🟥🟥🟥🟥🟥
🟫⬛⬛⬛⬛🟦🟦🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 3 ┃   │ 4 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 1 │   ┃ 2 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 1 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 3 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 4 ┃   │ 3 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │   ┃ 5 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | .. | +3 | |  | .. | .. |
+----+----+----+----+----+----+
| .. | +3 | .. | .. | =  | .. |
+----+----+----+----+----+----+
| .. | +4 | .. | .. | -  | .. |
+----+----+----+----+----+----+
| .. | +3 | .. | .. | -  | .. |
+----+----+----+----+----+----+
| .. | +4 | .. | .. | -  | .. |
+----+----+----+----+----+----+
| .. | .. | +3 | -  | .. | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| F | E | # | E | C |
+---+---+---+---+---+
| F | E | S | E | C |
+---+---+---+---+---+
| O | Y | S | D | U |
+---+---+---+---+---+
| C | R | E | M | S |
+---+---+---+---+---+
| # | R | E | M | # |
+---+---+---+---+---+

Words:
  MESS
  MERRY
  COFFEE
  SUCCEED
```

### sumbreak
```
+---+---+---+
| 1 | 2 | 1 |
+---+---+---+
| 1 | 2 | 1 |
+---+---+---+
| 2 | 2 | 4 |
+---+---+---+
```
<!-- DAILY-GAMES-END -->
