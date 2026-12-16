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
## Today's games (2026-12-16)

### pinpoint
```
  1. Azure
  2. Midnight
  3. Ultramarine
  4. Sapphire
  5. Robin egg (not white but 🪺)

  answer: Shades of blue!
```

### crossclimb
```
game      : crossclimb
number    : 960
date      : 2026-12-16
difficulty: None

Ladder (word : clue, top -> bottom):
  lean : The top + bottom rows = Two words that can describe someone who is thin.
  bean : Word following "coffee" or "kidney"
  bear : "It's more than I can ___!" (overwhelmed phrase)
  sear : Char to seal in the juices
  seam : Line on a garment
  slam : Shut, but certainly not gently
  slim : The top + bottom rows = Two words that can describe someone who is thin.
```

### zip
```
+----+----+----+----+----+----+
|  6   ..   ..   ..   ..    7 |
+                             +
| ..   ..   ..   ..   ..   .. |
+               ----          +
| .. |  5   ..    1 | ..   .. |
+    +              +         +
| ..   .. |  2   ..    4 | .. |
+         +----          +    +
| ..   ..   ..   ..   ..   .. |
+                             +
|  3   ..   ..   ..   ..    8 |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . x . | . | . |
+---+---+---+---+---+---+
| . | M | S | S | M | . |
+---+---+---+---+---+---+
| . | M | . | . | S | . |
+---+---+---+---+---+---+
| . | S | S | M | S | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥⬛⬛⬛🟨🟨🟨🟨
🟥⬛⬛🟩🟩🟩🟨🟨
🟥⬛🟩🟩🟦🟩🟨🟨
🟥🟥🟩🟦🟦🟧🟧🟨
🟥🟥🟩🟩🟩🟩🟨🟨
🟫🟥🟩🟩🟩🟩🟨🟨
🟫🟥🟩🟩🟩🟩🟨🟨
🟫🟫🟩🟩🟩🟩🟪🟪
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ 4 │   │   ┃ 2 │   │ 5 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 3 │   │ 1 ┃ 6 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │ 2 ┃ 5 │   │ 3 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │   │ 6 ┃   │   │ 4 ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| +2 | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | =  | .. | .. | .. | .. |
+----+----+----+----+----+----+
| |3 | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | |4 |
+----+----+----+----+----+----+
| .. | .. | .. | .. | -  | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +6 |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| B | # | E | # | H |
+---+---+---+---+---+
| L | A | Z | R | C |
+---+---+---+---+---+
| T | O | # | E | T |
+---+---+---+---+---+
| C | R | M | B | A |
+---+---+---+---+---+
| H | # | E | # | M |
+---+---+---+---+---+

Words:
  BLAZE
  TORCH
  EMBER
  MATCH
```

### sumbreak
```
+---+---+---+
| 2 | 1 | 1 |
+---+---+---+
| 1 | 1 | 2 |
+---+---+---+
| 4 | 2 | 2 |
+---+---+---+
```
<!-- DAILY-GAMES-END -->
