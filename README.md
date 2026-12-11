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
## Today's games (2026-12-11)

### pinpoint
```
  1. Parallel
  2. Double
  3. Amusement
  4. Jurassic
  5. Walk in the (something easy)

  answer: Words that come before "park"!
```

### crossclimb
```
game      : crossclimb
number    : 955
date      : 2026-12-11
difficulty: None

Ladder (word : clue, top -> bottom):
  bill : The top + bottom rows = Two words for a prominent part of a bird's face.
  bell : Large item in many a church tower
  tell : Reveal, as a secret
  teal : Green-blue hue
  peal : Make a loud, resonant sound, like another answer in this puzzle might
  peak : The highest point, as of a mountain
  beak : The top + bottom rows = Two words for a prominent part of a bird's face.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..   ..   ..    6 |
+                             +
| ..    1   ..    5   ..   .. |
+                             +
| ..   ..   ..   ..   ..    3 |
+                             +
|  7   ..   ..   ..   ..   .. |
+                             +
| ..   ..    4   ..    2   .. |
+                             +
|  8   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | . | . | . | . | . |
+---+---+-=-+---+---+---+
| S | M | . | . | . | . |
+---+---+---+-=-+---+---+
| . | M | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | M | . | . |
+---+---+---+---+---+-x-+
| . | . | S | S | . | . |
+---+---+---+---+-=-+---+
| . | . | S | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟥🟧🟧🟨
🟥🟥🟥🟧🟧🟧🟧
🟥🟥🟥🟩🟩🟩🟩
🟥🟥🟦🟦🟩🟩🟪
🟥🟦🟦🟦🟦🟪🟪
🟥🟫🟫🟫🟫🟪🟪
🟥🟥🟫🟫🟪🟪🟪
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │ 4 │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 6 │   │ 5 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 1 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 5 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 5 │   │ 2 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 3 │ 1 │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | +10 | .. | .. | .. | =  | .. |
+----+----+----+----+----+----+----+
| .. | .. | |  | .. | -  | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | |  | .. | |  | .. | .. |
+----+----+----+----+----+----+----+
| .. | +10 | .. | .. | .. | +10 | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| S | S | C | I | W | # |
+---+---+---+---+---+---+
| S | # | T | H | A | T |
+---+---+---+---+---+---+
| E | C | E | # | R | E |
+---+---+---+---+---+---+
| R | O | # | O | F | A |
+---+---+---+---+---+---+
| P | I | F | F | # | L |
+---+---+---+---+---+---+
| # | C | I | A | L | L |
+---+---+---+---+---+---+

Words:
  ETHICS
  PROCESS
  OFFICIAL
  WATERFALL
```

### sumbreak
```
+----+----+----+
| 1  | 1  | 16 |
+----+----+----+
| 1  | *2 | 4  |
+----+----+----+
| 1  | 2  | 2  |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
