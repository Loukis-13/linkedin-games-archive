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
## Today's games (2026-12-23)

### pinpoint
```
  1. Pan
  2. Nike
  3. Demeter
  4. Poseidon
  5. Zeus

  answer: Names of Greek gods!
```

### crossclimb
```
game      : crossclimb
number    : 967
date      : 2026-12-23
difficulty: None

Ladder (word : clue, top -> bottom):
  rake : The top + bottom rows = A grassy area where leaves may fall, and a tool often used to collect leaves. Keep in mind: The first word may be at the bottom.
  bake : Make in an oven, as cookies
  bare : Without shoes or socks, as feet
  dare : Alternative to "truth" in a party game
  darn : Mend a hole in, especially socks
  dawn : Period when the sun rises
  lawn : The top + bottom rows = A grassy area where leaves may fall, and a tool often used to collect leaves. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..    1   ..   .. |
+                             +
| ..    4   ..   ..    5   .. |
+                             +
| ..   ..    3   ..   ..    6 |
+                             +
|  2   ..   ..    7   ..   .. |
+                             +
| ..    9   ..   ..   10   .. |
+                             +
| ..   ..    8   ..   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | S | . | . | . | . |
+---+---+---+---+---+---+
| . | . = . | . = . | . |
+---+---+---+---+---+---+
| . | . | . | . | M | S |
+---+---+---+---+---+---+
| S | S | . | . | . | . |
+---+---+---+---+---+---+
| . | . = . | . = . | . |
+---+---+---+---+---+---+
| . | . | . | . | S | M |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟥🟧🟧🟨🟨
🟥🟥🟥🟧🟧🟩🟨🟨
🟥🟥🟧🟧🟦🟩🟪🟨
🟥🟧🟧🟦🟦🟪🟪🟨
🟧🟧🟦🟦🟪🟪🟫🟨
🟧⬛⬛🟪🟪🟫🟫🟨
🟨🟨🟪🟪🟨🟫🟨🟨
🟨🟨🟨🟨🟨🟨🟨🟨
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 2 │ 4 │ 6 ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 4 │   │ 2 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 2 │   │ 1 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃ 4 │ 1 │ 5 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | .. | .. | +4 | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | +5 | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +  |
+----+----+----+----+----+----+
| +6 | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | +12 | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | +  | .. | .. | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| O | N | U | R | # |
+---+---+---+---+---+
| D | N | U | T | U |
+---+---+---+---+---+
| L | L | # | R | R |
+---+---+---+---+---+
| A | E | D | I | E |
+---+---+---+---+---+
| # | Y | D | L | E |
+---+---+---+---+---+

Words:
  UNDO
  ALLEY
  RIDDLE
  NURTURE
```

### sumbreak
```
+---+---+---+
| 1 | 1 | 1 |
+---+---+---+
| 1 | 2 | 4 |
+---+---+---+
| 1 | 8 | 4 |
+---+---+---+
| 1 | 4 | 4 |
+---+---+---+
```
<!-- DAILY-GAMES-END -->
