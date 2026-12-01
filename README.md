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
## Today's games (2026-12-01)

### pinpoint
```
  1. Houndstooth
  2. Herringbone
  3. Paisley
  4. Tartan (or plaid)
  5. Pinstripe (as in business suits)

  answer: Textile patterns!
```

### crossclimb
```
game      : crossclimb
number    : 945
date      : 2026-12-01
difficulty: None

Ladder (word : clue, top -> bottom):
  race : The top + bottom rows = Two words for a high-speed running competition.
  rare : Very infrequent
  bare : Unclothed, as hands or feet
  bars : They're uneven or parallel for gymnasts
  bass : Type of clef for low voices
  bash : Hit heavily and repeatedly
  dash : The top + bottom rows = Two words for a high-speed running competition.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   .. |
+                             +
|  1   12    8    7    3    2 |
+                             +
| ..   ..   ..   ..   ..   .. |
+                             +
| ..   ..   ..   ..   ..   .. |
+                             +
| 11    9   10    5    6    4 |
+                             +
| ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . = . | . = . | . |
+---+---+---+---+---+---+
| . | . | M | M | . | . |
+---+---+---+---+---+---+
| . | . | M | S | . | . |
+---+---+---+---+---+---+
| . | . | S | S | . | . |
+---+---+---+---+---+---+
| . | . | S | M | . | . |
+---+---+---+---+---+---+
| . | . = . | . x . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟧🟨🟨🟨
🟥🟥🟩🟧🟧🟨🟨
🟦🟥🟩🟪🟧🟨🟨
🟦🟥🟩🟪🟧🟧🟨
🟦🟦🟪🟪🟪🟧🟨
🟦🟦🟪🟫🟫🟧🟧
🟦🟦🟪🟪🟪🟧🟧
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 1 ┃   │   │ 6 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │   ┃ 4 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 3 │   │ 5 ┃   │ 6 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 6 │   ┃ 1 │   │ 3 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 2 ┃   │ 4 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 1 │   │   ┃ 5 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | .. | .. | -3 | .. | +4 |
+----+----+----+----+----+----+
| .. | .. | +6 | .. | .. | .. |
+----+----+----+----+----+----+
| +5 | .. | .. | .. | +2 | .. |
+----+----+----+----+----+----+
| .. | +2 | .. | .. | .. | +4 |
+----+----+----+----+----+----+
| .. | .. | .. | +6 | .. | .. |
+----+----+----+----+----+----+
| +2 | .. | |2 | .. | .. | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| L | Y | M | O | Y |
+---+---+---+---+---+
| E | N | # | N | E |
+---+---+---+---+---+
| P | O | # | H | O |
+---+---+---+---+---+
| I | L | # | R | N |
+---+---+---+---+---+
| O | N | E | E | E |
+---+---+---+---+---+

Words:
  HONE
  MONEY
  LONELY
  PIONEER
```

### sumbreak
```
+---+---+---+
| 1 | 1 | 1 |
+---+---+---+
| 1 | 1 | 4 |
+---+---+---+
| 2 | 1 | 4 |
+---+---+---+
```
<!-- DAILY-GAMES-END -->
