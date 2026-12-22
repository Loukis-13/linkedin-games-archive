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
## Today's games (2026-12-22)

### pinpoint
```
  1. Bridge
  2. Rack
  3. Chalk
  4. Cue
  5. Multicolored balls

  answer: Things associated with billiards (or pool, snooker, and related games)!
```

### crossclimb
```
game      : crossclimb
number    : 966
date      : 2026-12-22
difficulty: None

Ladder (word : clue, top -> bottom):
  fork : The top + bottom rows = Two items commonly used when eating salad.
  folk : Genre of music steeped in tradition
  fold : Drop out of a poker hand
  food : It's consumed at mealtime
  fool : Tricked person, or a royal jester
  fowl : Birds, as in the phrase "neither fish nor ___"
  bowl : The top + bottom rows = Two items commonly used when eating salad.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   .. |
+                             +
|  9   ..   .. |  7    8   .. |
+              +              +
| ..    2   .. | ..   ..    6 |
+              +              +
|  3   ..   .. | ..    4   .. |
+              +              +
| ..    1   10 | ..   ..    5 |
+              +              +
| ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . x . | . |
+---+---+---+---+---+---+
| . | . | . x . | . | . |
+-=-+---+---+---+---+---+
| . | . | S | S | . | . |
+---+-=-+---+---+-x-+---+
| . | . | M | S | . | . |
+---+---+---+---+---+-x-+
| . | . | . x . | . | . |
+---+---+---+---+---+---+
| . | . x . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟦🟦🟧🟧🟨🟨🟨
🟦🟦🟧🟧🟩🟩🟥
🟦🟦🟧🟧🟩🟩🟥
🟧🟧🟧🟪🟩🟩🟥
🟫🟫🟫🟫🟫🟩🟥
🟫🟫🟫🟫🟫🟩🟩
🟫🟫🟫🟫🟫🟩🟩
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ 1 │ 2 │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 3 │   ┃   │ 2 │ 1 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 6 │ 4 │   ┃   │   │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 2 │   │   ┃   │ 1 │ 4 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 3 │ 1 │   ┃   │ 4 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 5 │ 3 ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| -2 | .. | -3 | .. | .. | +5 |
+----+----+----+----+----+----+
| .. | .. | .. | -4 | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | -  | .. | .. | .. |
+----+----+----+----+----+----+
| +  | .. | .. | -  | .. | -  |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| # | P | Y | T | # |
+---+---+---+---+---+
| # | E | B | A | # |
+---+---+---+---+---+
| Y | Y | M | Y | Y |
+---+---+---+---+---+
| R | S | # | E | I |
+---+---+---+---+---+
| E | T | # | L | D |
+---+---+---+---+---+

Words:
  BAY
  TYPE
  YIELD
  MYSTERY
```

### sumbreak
```
+---+---+---+---+
| 1 | 1 | 1 | 2 |
+---+---+---+---+
| 1 |   | 2 | 2 |
+---+---+---+---+
| 1 | 4 | 8 | 4 |
+---+---+---+---+
| 1 | 1 | 1 | 2 |
+---+---+---+---+
```
<!-- DAILY-GAMES-END -->
