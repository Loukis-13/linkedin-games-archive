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
## Today's games (2026-12-21)

### pinpoint
```
  1. Point
  2. Wave
  3. Salute
  4. Clap
  5. Thumbs up: 👍

  answer: Hand gestures!
```

### crossclimb
```
game      : crossclimb
number    : 965
date      : 2026-12-21
difficulty: None

Ladder (word : clue, top -> bottom):
  back : The top + bottom rows = A compound word for the spine. Keep in mind: The first word may be at the bottom.
  rack : Kitchen object that stores spices
  race : Competition that often tests speed
  lace : String used to tie a shoe
  lane : Part of a road with lines on either side
  lone : Unaccompanied or secluded
  bone : The top + bottom rows = A compound word for the spine. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   .. |
+     ---- ----               +
| ..    1   .. | ..   .. | .. |
+              +         +    +
| ..   ..    2 | ..   .. |  5 |
+     ---- ----+         +    +
|  6 | ..   ..    3   .. | .. |
+    +                   +    +
| .. | ..   ..   ..    4 | .. |
+    +---- ----          +    +
| ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+-x-+---+---+-x-+---+
| . | . | . | . | . | . |
+---+-x-+---+---+-=-+---+
| . | . | . = . | . | . |
+---+---+---+---+---+---+
| . | M | S | M | M | . |
+---+---+---+---+---+---+
| . | M | . | . | M | . |
+---+---+---+---+---+---+
| . | S | . | . | S | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟧🟧🟥🟥🟥
🟥🟥🟥🟥🟥🟨🟥🟥
🟥🟥🟥🟥🟥🟨🟥🟩
🟦🟥🟥🟥🟥🟨🟥🟩
🟦🟥🟪🟪🟥🟥🟥🟥
🟥🟥🟥🟥🟥🟫🟫🟫
⬛🟥⬛🟥🟥🟫🟥🟫
⬛⬛⬛🟥🟥🟥🟥🟥
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │ 3 │   ┃   │ 4 │ 5 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │ 1 │   ┃ 2 │ 6 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 6 │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 5 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 2 │ 6 ┃   │ 3 │ 4 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │ 5 │   ┃   │ 1 │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | .. | -3 | -6 | .. | .. |
+----+----+----+----+----+----+
| .. | +  | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | +  | .. |
+----+----+----+----+----+----+
| .. | .. | =9 | |4 | .. | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| G | O | # | T | O |
+---+---+---+---+---+
| R | R | P | R | U |
+---+---+---+---+---+
| A | # | # | # | O |
+---+---+---+---+---+
| M | N | D | E | A |
+---+---+---+---+---+
| W | O | # | R | K |
+---+---+---+---+---+

Words:
  OAK
  TOUR
  WONDER
  PROGRAM
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  |    |    |
+----+----+----+----+
| 1  | 2  | 16 | 1  |
+----+----+----+----+
| 1  | 2  | 4  | 1  |
+----+----+----+----+
|    |    | 1  | 1  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
