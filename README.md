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
## Today's games (2026-12-08)

### pinpoint
```
  1. Frame
  2. Post
  3. Headboard
  4. Mattress
  5. Blanket and pillows

  answer: Parts of a bed!
```

### crossclimb
```
game      : crossclimb
number    : 952
date      : 2026-12-08
difficulty: None

Ladder (word : clue, top -> bottom):
  bees : The top + bottom rows = Insects that make honey, and a place where a group of them lives. Keep in mind: The first word may be at the bottom.
  bets : Common actions at a casino
  bits : ___ and pieces (debris)
  bite : Take a mouthful of, as solid food
  bike : Tour de France vehicle, for short
  hike : Walk through nature
  hive : The top + bottom rows = Insects that make honey, and a place where a group of them lives. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..    2   ..   ..   ..   .. |
+                                  +
| ..    9   ..    4   ..   ..   .. |
+                                  +
|  8   ..   ..   ..   12   ..   .. |
+                                  +
| ..   10   ..   ..   ..    5   .. |
+                                  +
| ..   ..    3   ..   ..   ..    1 |
+                                  +
| ..   ..   ..   11   ..    6   .. |
+                                  +
| ..   ..   ..   ..    7   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | M | . | . | . | . |
+---+---+---+---+---+---+
| M | . | . | . | . x . |
+---+---+---+---+-=-+---+
| S | S | . | . | . | . |
+---+---+---+---+-x-+---+
| . | M | . | . | . x . |
+---+---+---+---+---+-=-+
| M | M | . | . | . | . |
+---+---+---+---+---+-x-+
| . | . | . | . | . = . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟧🟧🟨🟨🟧🟧🟧
🟥🟥🟧🟧🟧🟧🟧🟧
🟥🟥🟥🟩🟩🟧🟧🟧
🟥🟥🟥🟩🟩🟧🟪🟧
🟥🟥🟥🟩🟩🟪🟪🟪
🟥🟥🟥🟩🟩🟦🟪🟪
🟥🟥🟥🟩🟩🟦🟦🟫
⬛⬛⬛🟩🟩🟫🟫🟫
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 2 ┃ 1 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 6 │   ┃   │ 3 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 1 │   ┃   │ 4 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 2 │   │   ┃   │   │ 5 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 1 │   │   ┃   │   │ 6 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │ 3 ┃ 4 │ 5 │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | +4 | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | +2 | +2 | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | =  | |  | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | -  | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| O | Z | E | N | C |
+---+---+---+---+---+
| O | # | # | I | E |
+---+---+---+---+---+
| Z | Z | # | Z | Z |
+---+---+---+---+---+
| A | S | # | # | A |
+---+---+---+---+---+
| J | I | Z | E | M |
+---+---+---+---+---+

Words:
  OOZE
  ZINC
  SIZE
  JAZZ
  MAZE
```

### sumbreak
```
+----+----+----+
| 1  | 1  | 2  |
+----+----+----+
| 4  | *2 | 2  |
+----+----+----+
| 8  | 8  | 4  |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
