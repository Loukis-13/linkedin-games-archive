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
## Today's games (2027-01-01)

### pinpoint
```
  1. Aid
  2. Impression
  3. Class
  4. Floor
  5. -Name basis (very familiar with)

  answer: Words that come after “first”!
```

### crossclimb
```
game      : crossclimb
number    : 976
date      : 2027-01-01
difficulty: None

Ladder (word : clue, top -> bottom):
  fine : The top + bottom rows = A hyphenated word meaning to make small adjustments to something. Keep in mind: The first word may be at the bottom.
  five : Number of clues in the first part of a Crossclimb puzzle
  dive : Enter a swimming pool head-first
  dove : Bird that's the opposite of a hawk regarding war
  done : "There, all finished!"
  dune : Frank Herbert sci-fi novel recently adapted into films starring Timothée Chalamet
  tune : The top + bottom rows = A hyphenated word meaning to make small adjustments to something. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..    9 |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
|  8   ..    2   ..   ..    4   .. |
+                                  +
| ..   ..   ..    1   ..   ..   .. |
+                                  +
| ..    7   ..   ..    3   ..    6 |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
|  5   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| S | S | M | . | . | . |
+---+---+---+---+---+---+
| S | M | M | . | . | . |
+---+---+---+---+---+---+
| M | . | . | . | . | . |
+---+---+---+---+---+-x-+
| M | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+-x-+-x-+-=-+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
⬛⬛⬛⬛⬛⬛⬛⬛⬛
⬛🟥🟥⬜⬛🟨🟧🟧⬛
⬛🟥⬜⬜⬛🟨🟨🟧⬛
⬛🟥⬜⬛⬛⬛🟨🟧⬛
⬛🟥⬜🟪🟪🟪🟩🟧🟦
🟦🟥⬜🟫🟫🟫🟩🟧🟦
🟦🟥⬜⬜🟫🟩🟩🟧🟦
🟦🟥🟥⬜🟦🟩🟧🟧🟦
🟦🟦🟦🟦🟦🟦🟦🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 1 ┃   │ 3 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │   │ 2 ┃   │ 1 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 1 │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │ 1 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 1 │   ┃ 3 │   │ 4 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 6 │   ┃ 1 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +14 | .. |
+----+----+----+----+----+----+----+
| .. | -  | .. | .. | =  | .. | .. |
+----+----+----+----+----+----+----+
| +2 | .. | .. | .. | .. | .. | |  |
+----+----+----+----+----+----+----+
| .. | .. | +3 | .. | .. | +12 | .. |
+----+----+----+----+----+----+----+
| .. | -  | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| # | N | E | W | # | # |
+---+---+---+---+---+---+
| # | Y | E | A | R | # |
+---+---+---+---+---+---+
| P | M | D | E | I | P |
+---+---+---+---+---+---+
| H | M | O | S | L | P |
+---+---+---+---+---+---+
| # | R | U | S | E | # |
+---+---+---+---+---+---+
| # | O | N | E | # | # |
+---+---+---+---+---+---+

Words:
  NYMPH
  RIPPLE
  SEAWEED
  ENORMOUS
```

### sumbreak
```
+---+---+---+---+
| 1 | 1 | 1 | 1 |
+---+---+---+---+
| 2 | 8 | 2 | 2 |
+---+---+---+---+
| 2 | 1 | 2 | 2 |
+---+---+---+---+
| 2 | 1 | 2 | 2 |
+---+---+---+---+
```
<!-- DAILY-GAMES-END -->
