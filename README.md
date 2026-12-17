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
## Today's games (2026-12-17)

### pinpoint
```
  1. Doomsday
  2. Dream
  3. Baseline (= business-as-usual)
  4. Best-case
  5. Worst-case ("a nightmare ___”)

  answer: Words that come before “scenario”!
```

### crossclimb
```
game      : crossclimb
number    : 961
date      : 2026-12-17
difficulty: None

Ladder (word : clue, top -> bottom):
  port : The top + bottom rows = A nation's seafaring force, and where its ships may be when not in use. Keep in mind: The first word may be at the bottom.
  part : Piece of a whole
  mart : Market (also the word "market" with two letters removed)
  mary : ___ Poppins (nanny in a Disney film)
  wary : On the lookout for danger
  wavy : Undulating, like a sine graph
  navy : The top + bottom rows = A nation's seafaring force, and where its ships may be when not in use. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..   ..    3   .. |
+                             +
|  2   ..    1   ..   ..   .. |
+                             +
| ..   ..   ..   ..    8   .. |
+                             +
| ..    6   ..   ..   ..   .. |
+                             +
| ..   ..   ..    5   ..    7 |
+                             +
| ..    4   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | S | . | . | . |
+---+---+---+---+---+---+
| . | S | . | S | . | . |
+---+---+---+---+---+---+
| S | . | . x . | S | . |
+---+---+---+---+---+---+
| . | M | . x . | . | S |
+---+---+---+---+---+---+
| . | . | S | . | M | . |
+---+---+---+---+---+---+
| . | . | . | M | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟥🟥🟥🟥🟥
🟥🟧🟧🟥🟥🟨🟨🟥
🟥🟧🟧🟩🟥🟨🟨🟥
🟥🟥🟩🟩🟦🟦🟥🟥
🟥🟥🟥🟥🟦🟦🟪🟥
🟥🟥🟫🟫🟥🟪🟪🟥
⬛⬛🟫🟫🟥🟥🟥🟥
⬛⬛🟥🟥🟥🟥🟥🟥
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ 2 │   │ 6 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 2 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 1 │   ┃   │ 5 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 4 │   ┃   │ 2 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 4 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 3 │   │ 6 ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| .. | +  | |  | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| -  | .. | .. | -  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| |6 | .. | .. | .. | -  | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | |  | |  | |  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | |  | |  | =4 | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | |6 | .. | .. | .. | -  |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | =4 | .. | .. | |  |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | -5 | +  | .. |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| A | T | I | O | R | B |
+---+---+---+---+---+---+
| X | # | # | N | E | E |
+---+---+---+---+---+---+
| A | # | R | K | A | T |
+---+---+---+---+---+---+
| L | # | E | # | # | I |
+---+---+---+---+---+---+
| E | T | S | # | S | P |
+---+---+---+---+---+---+
| R | E | D | # | E | R |
+---+---+---+---+---+---+

Words:
  BREAK
  RESTED
  RESPITE
  RELAXATION
```

### sumbreak
```
+----+----+----+----+
| 1  | 2  | 4  |    |
+----+----+----+----+
| 1  | *4 | 16 |    |
+----+----+----+----+
|    | 1  | *4 | 4  |
+----+----+----+----+
|    | 2  | 2  | 4  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
