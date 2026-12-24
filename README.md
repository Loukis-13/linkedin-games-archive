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
## Today's games (2026-12-24)

### pinpoint
```
  1. Balance
  2. Vault
  3. Branch
  4. Interest
  5. Deposit or withdrawal

  answer: Words associated with banks and banking!
```

### crossclimb
```
game      : crossclimb
number    : 968
date      : 2026-12-24
difficulty: None

Ladder (word : clue, top -> bottom):
  draw : The top + bottom rows = A two-word phrase meaning to come closer. Keep in mind: The first word may be at the bottom.
  drag : Pull along the ground, as something heavy
  brag : Boast
  brat : Spoiled or annoying child
  beat : Rhythm that a drummer might keep
  neat : Without ice or mixers, as an alcoholic drink
  near : The top + bottom rows = A two-word phrase meaning to come closer. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..    8    9   ..   ..   ..   .. |
+                                  +
|  7   ..   ..   14   13   ..   .. |
+                                  +
|  6   ..   ..   ..   ..   15   .. |
+                                  +
| ..   10   ..   ..   ..    1   .. |
+                                  +
| ..    5   ..   ..   ..   ..   16 |
+                                  +
| ..   ..   11   12   ..   ..    2 |
+                                  +
| ..   ..   ..   ..    4    3   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | . | . | . | . | M |
+---+---+---+---+---+---+
| . | . | . = . x . | . |
+---+-=-+---+---+---+---+
| . | . | . x . | . | . |
+---+-x-+-x-+-=-+-x-+---+
| . | . | . = . | . | . |
+---+---+---+---+-x-+---+
| . | . x . x . | . | . |
+---+---+---+---+---+---+
| S | . | . | . | . | M |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟥🟧🟨🟨
🟥🟥🟥🟩🟧🟧🟨
🟥🟥🟩🟩🟩🟧🟨
🟦🟦🟩🟩🟩🟧🟨
🟪🟦🟩🟩🟩🟧🟨
🟪🟪🟪🟩🟧🟧🟨
🟫🟫🟪🟨🟨🟨🟨
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │ 1 │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 3 │ 4 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 5 │ 6 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 1 │ 5 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 2 │ 1 │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 6 │ 4 │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| =  | .. | +2 | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| +  | .. | =  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | +16 | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | -  | .. | =  |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | +8 | .. | -  |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| E | M | O | N | M | E |
+---+---+---+---+---+---+
| B | E | Y | O | R | T |
+---+---+---+---+---+---+
| # | # | O | # | # | # |
+---+---+---+---+---+---+
| # | # | N | # | O | # |
+---+---+---+---+---+---+
| C | E | D | Y | N | I |
+---+---+---+---+---+---+
| O | N | O | M | N | O |
+---+---+---+---+---+---+

Words:
  ONION
  BEYOND
  ECONOMY
  METRONOME
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  | 4  | 8  |
+----+----+----+----+
| 1  | 2  | 2  | 16 |
+----+----+----+----+
| 1  | 1  | 2  | 32 |
+----+----+----+----+
| 2  | 1  | 8  | 16 |
+----+----+----+----+
| 2  | 4  | 8  | 16 |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
