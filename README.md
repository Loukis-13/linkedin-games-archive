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
## Today's games (2026-12-31)

### pinpoint
```
  1. Ball
  2. New Year’s Eve party
  3. Water balloon
  4. Paper airplane
  5. A stick (when playing fetch)

  answer: Things you can throw!
```

### crossclimb
```
game      : crossclimb
number    : 975
date      : 2026-12-31
difficulty: None

Ladder (word : clue, top -> bottom):
  nail : The top + bottom rows = A small piece of hardware, and where you should hit it, either literally or metaphorically. Keep in mind: The first word may be at the bottom.
  tail : A happy dog wags it
  tall : Like skyscrapers
  tell : William who shot an apple off his son's head, in legend
  teal : Color similar to aquamarine
  heal : Fade away, as a cut in the skin
  head : The top + bottom rows = A small piece of hardware, and where you should hit it, either literally or metaphorically. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..    1    2    6   .. |
+                             +
| ..    3   ..   ..   ..   .. |
+          ----               +
| .. | ..   ..   .. | ..   .. |
+    +              +         +
| ..   .. | ..   ..   .. | .. |
+         +     ----     +    +
| ..   ..   ..   ..    5   .. |
+                             +
| ..    4    8    7   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | M | S | . | . | . |
+-x-+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | S | M | . |
+-=-+---+---+---+---+-x-+
| . | M | M | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+-=-+
| . | . | . | M | S | . |
+---+---+---+---+---+---+
```

### queens
```
⬛⬛⬛⬛⬛⬛🟫🟫
⬛⬛🟦🟦🟦🟩🟫🟫
⬛🟦🟦🟧🟦🟩🟪🟫
⬛🟦🟥🟧🟨🟩🟪🟫
⬛🟦🟥🟧🟨🟦🟪🟫
⬛🟦🟥🟦🟨🟦🟦🟫
⬛🟦🟦🟦🟦🟦🟫🟫
⬛⬛🟫🟫🟫🟫🟫🟫
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │ 1 │ 3 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │ 4 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 6 │   │ 2 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 2 │   │ 6 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 3 │ 1 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 5 │ 4 │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| +5 | .. | .. | .. | .. | .. | .. | -5 |
+----+----+----+----+----+----+----+----+
| .. | .. | +4 | |  | +4 | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +  | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +  | |  | .. | +  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +  | .. | |  | +  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | +4 | |  | +4 | .. | .. |
+----+----+----+----+----+----+----+----+
| =4 | .. | .. | .. | .. | .. | .. | +4 |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| C | A | N | C | A | N |
+---+---+---+---+---+---+
| E | B | # | # | E | T |
+---+---+---+---+---+---+
| P | A | # | # | E | S |
+---+---+---+---+---+---+
| N | R | # | # | N | C |
+---+---+---+---+---+---+
| A | C | A | N | N | A |
+---+---+---+---+---+---+
| C | L | E | V | A | S |
+---+---+---+---+---+---+

Words:
  SCAN
  PECAN
  CANVAS
  CANTEEN
  BARNACLE
```

### sumbreak
```
+----+----+----+
| 1  | 1  | 1  |
+----+----+----+
| +1 | 3  | +1 |
+----+----+----+
| 2  | +2 | 12 |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
