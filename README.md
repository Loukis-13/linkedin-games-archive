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
  1. Dune
  2. Tumbleweed
  3. Camel
  4. Cactus
  5. Oasis (or is it a mirage?)

  answer: Things found in a desert!
```

### crossclimb
```
game      : crossclimb
number    : 960
date      : 2026-12-16
difficulty: None

Ladder (word : clue, top -> bottom):
  hurt : The top + bottom rows = Two words that mean "feeling pain."
  hurl : Throw with great force
  curl : Ringlet of hair
  cure : Treatment that a disease researcher seeks
  pure : Without any corruption or contamination
  pore : Opening in the skin where sweat emerges
  sore : The top + bottom rows = Two words that mean "feeling pain."
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..    1   ..   ..   12   .. |
+                                  +
| ..    5   ..   ..    2   ..   .. |
+                                  +
|  6   ..   ..    9   ..   ..   .. |
+                                  +
| ..    4   ..   ..   ..   11   .. |
+                                  +
| ..   ..   ..    8   ..   ..   13 |
+                                  +
| ..   ..    3   ..   ..   10   .. |
+                                  +
| ..    7   ..   ..   14   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | M | M | S | S |
+---+---+---+---+---+---+
| . | . | . | . = . x . |
+---+---+---+---+---+---+
| . | . | . | . | . = . |
+---+---+---+---+---+---+
| . = . | . | . | . | . |
+---+---+---+---+---+---+
| . = . x . | . | . | . |
+---+---+---+---+---+---+
| S | M | M | S | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟧🟧🟧🟨🟨
🟥🟥🟥🟧🟧🟧🟨🟨
🟥🟥🟥🟧🟩🟩🟩🟨
🟥🟦🟦🟦🟩🟩🟩🟪
🟥🟦🟦🟦🟩🟪🟪🟪
🟫🟦🟫🟫🟩🟫🟪🟪
🟫🟫🟫🟫🟫🟫🟫⬛
🟫🟫🟫🟫🟫🟫🟫⬛
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 2 ┃ 3 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 6 │ 4 │   ┃   │   │ 1 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 6 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 5 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 3 │   │   ┃   │ 1 │ 4 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │ 1 ┃ 2 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | +  | =  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | +  | +  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | +16 | .. | .. | .. | +8 | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | +  | +  | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | |  | +  | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| O | C | P | O | T |
+---+---+---+---+---+
| C | O | G | # | F |
+---+---+---+---+---+
| O | # | O | L | O |
+---+---+---+---+---+
| O | N | # | D | O |
+---+---+---+---+---+
| R | O | N | O | R |
+---+---+---+---+---+

Words:
  LOGO
  DONOR
  COCOON
  ROOFTOP
```

### sumbreak
```
+----+----+----+
| 1  | *4 | 8  |
+----+----+----+
| 1  | 2  | 4  |
+----+----+----+
| 1  | 1  | 2  |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
