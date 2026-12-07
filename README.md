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
## Today's games (2026-12-07)

### pinpoint
```
  1. Malé
  2. Ulaanbaatar
  3. Jakarta
  4. Tokyo
  5. New Delhi

  answer: Capital cities in Asia!
```

### crossclimb
```
game      : crossclimb
number    : 951
date      : 2026-12-07
difficulty: None

Ladder (word : clue, top -> bottom):
  land : The top + bottom rows = A compound word for a person who rents property to tenants. Keep in mind: The first word may be at the bottom.
  lane : Division of a wide road
  wane : Shrink, like the moon often appears to do
  ware : Ending for "hard" or "soft," in computing
  wore : Was clothed in
  lore : Traditional stories often handed down
  lord : The top + bottom rows = A compound word for a person who rents property to tenants. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
|  6   ..   ..   ..   ..   .. |
+               ---- ----     +
| ..    4   ..   ..    5 | .. |
+               ----     +    +
| ..   ..   ..    1 | .. | .. |
+                   +    +    +
| .. | .. |  2   ..   ..   .. |
+    +    +----               +
| .. |  3   ..   ..    8   .. |
+    +---- ----               +
| ..   ..   ..   ..   ..    7 |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | M | . | M | . | M |
+-x-+---+-=-+---+-=-+---+
| . | M | . | M | . | S |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| M | . | S | . | M | . |
+---+-=-+---+-x-+---+-x-+
| S | . | M | . | M | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟩🟩🟩🟨🟩
🟩🟧🟩🟩🟩🟩🟨🟩
🟩🟧🟩🟩🟩🟩🟨🟩
🟩🟧🟦🟦🟦🟩🟩🟩
🟩🟩🟩🟩🟩🟩🟩🟩
🟪🟫🟫🟫🟩🟩🟩🟩
🟪🟩🟩🟩🟩🟩🟩🟩
🟪🟩🟩🟩⬛⬛⬛🟩
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │ 1 │ 2 ┃ 3 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │   │ 5 ┃   │ 6 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 1 │ 6 │   ┃ 5 │ 4 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │   │ 4 ┃   │ 3 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 4 │ 1 ┃ 6 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | +6 | -4 | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | +6 | +5 |
+----+----+----+----+----+----+
| +3 | +4 | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | -6 | +2 | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| # | D | E | C | # |
+---+---+---+---+---+
| D | E | # | K | D |
+---+---+---+---+---+
| A | F | O | R | R |
+---+---+---+---+---+
| R | G | # | W | A |
+---+---+---+---+---+
| # | H | S | A | # |
+---+---+---+---+---+

Words:
  ASH
  DECK
  GRADE
  FORWARD
```

### sumbreak
```
+----+----+----+
| 1  | 1  | 1  |
+----+----+----+
| 1  | 4  | 16 |
+----+----+----+
| 4  | 2  | 2  |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
