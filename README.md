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
## Today's games (2026-12-15)

### pinpoint
```
  1. Harira
  2. Vichyssoise
  3. Tom yum
  4. Minestrone
  5. Phở (rice noodles + broth + …)

  answer: Types of soup!
```

### crossclimb
```
game      : crossclimb
number    : 959
date      : 2026-12-15
difficulty: None

Ladder (word : clue, top -> bottom):
  flow : The top + bottom rows = Two verbs for how water might exit a faucet, one slow and one fast. Keep in mind: The first word may be at the bottom.
  glow : ___-in-the-dark (like some luminous paint)
  grow : Get taller
  crow : Blackbird that's also a synonym for "brag"
  crop : Image-editing option that trims the edges
  drop : Let fall to the ground
  drip : The top + bottom rows = Two verbs for how water might exit a faucet, one slow and one fast. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
|  1   ..   ..   ..   ..   .. |
+                             +
| ..   ..   10    9   ..   .. |
+                             +
| ..    5   ..   ..    8   .. |
+                             +
| ..    6   ..   ..    3   .. |
+                             +
| ..   ..    7    2   ..   .. |
+                             +
| ..   ..   ..   ..   ..    4 |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | M | S | . = . | . |
+---+---+---+-x-+-x-+---+
| . | M | M | . = . | . |
+---+---+---+---+---+---+
| . | . = . | M | M | . |
+---+-x-+-=-+---+---+---+
| . | . x . | M | M | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟥🟧🟧🟧
🟥🟨🟥🟥🟧🟧🟧
🟥🟨🟥🟥🟧🟩🟧
🟥🟦🟦🟦🟧🟩🟧
🟥🟥🟥🟪🟪🟪🟧
🟥🟥🟥🟫🟧🟧🟧
🟥🟥🟥🟫🟧🟧🟧
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 1 │ 2 ┃ 3 │ 4 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 2 │ 3 ┃ 4 │ 5 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 4 │ 5 ┃ 6 │ 2 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 5 │ 4 ┃ 1 │ 6 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
(no patches.json for 2026-12-15)
```

### wend
```
+---+---+---+---+---+
| A | # | # | # | B |
+---+---+---+---+---+
| X | C | L | I | M |
+---+---+---+---+---+
| L | E | # | A | T |
+---+---+---+---+---+
| U | E | H | C | E |
+---+---+---+---+---+
| C | # | # | # | D |
+---+---+---+---+---+

Words:
  CUE
  AXLE
  CLIMB
  DETACH
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  | 2  | 4  |
+----+----+----+----+
| 1  |    | 4  | 4  |
+----+----+----+----+
| 1  | 2  |    | 16 |
+----+----+----+----+
| 2  | 2  | 8  | 16 |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
