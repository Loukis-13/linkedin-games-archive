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
## Today's games (2026-12-27)

### pinpoint
```
  1. Stripe
  2. Prevent
  3. Measure (in music)
  4. Unit of atmospheric pressure
  5. Place that serves drinks

  answer: Different definitions of “bar”!
```

### crossclimb
```
game      : crossclimb
number    : 971
date      : 2026-12-27
difficulty: None

Ladder (word : clue, top -> bottom):
  bulb : The top + bottom rows = A light source in a home, and the object within it that lights up. Keep in mind: The first word may be at the bottom.
  bull : Horned animal that may charge at a red cape
  pull : Word on a door that opens towards you
  pulp : Stringy stuff in some fruit juice
  pump : Device used to put air or fuel in something
  lump : ___ sum (single payment)
  lamp : The top + bottom rows = A light source in a home, and the object within it that lights up. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   ..   .. |
+                    ---- ---- ----     +
| ..   15   16    5   ..   ..   .. | .. |
+                                  +    +
| ..    9   ..    6   .. | .. | .. | .. |
+                        +    +    +    +
| ..    8    7    4   ..   ..   .. | .. |
+                                  +    +
| .. | ..   ..   ..   12   13   14   .. |
+    +                                  +
| .. | .. | .. | ..   11   ..   10   .. |
+    +    +    +                        +
| .. | ..   ..   ..    3    2    1   .. |
+    +---- ---- ----                    +
| ..   ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . x . | S | . | . | . |
+-x-+---+---+-=-+---+---+
| . | M | . x . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . x . | S | . |
+---+---+-x-+---+---+-=-+
| . | . | . | S | . = . |
+---+---+---+---+---+---+
```

### queens
```
⬛⬛⬛⬛⬛⬛⬛⬛⬛
⬛⬛⬛🟥🟥🟪⬛⬛⬛
⬛⬛🟥🟥🟪🟪🟪⬛⬛
⬛🟥🟥🟥🟧🟧🟪🟪⬛
⬛🟥🟥🟥🟧🟨🟨🟨⬜
⬛🟥🟫🟧🟧🟨🟨🟨⬜
⬛⬛🟫🟫🟩🟩🟩⬜⬜
⬛🟦🟦🟫🟩🟩⬜⬜🟦
⬛🟦🟦🟦🟦🟦🟦🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │ 1 ┃ 2 │ 3 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 4 │   ┃   │   │ 5 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │   │   ┃   │ 6 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 3 │ 2 ┃ 5 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| =  | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | =  | =  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | =  | =  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | =  | -  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | -  | -  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | |  |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| E | L | D | A | B | M | E |
+---+---+---+---+---+---+---+
| I | C | N | # | D | O | N |
+---+---+---+---+---+---+---+
| T | H | A | # | B | U | M |
+---+---+---+---+---+---+---+
| C | # | # | # | # | # | B |
+---+---+---+---+---+---+---+
| E | L | C | # | D | E | L |
+---+---+---+---+---+---+---+
| O | I | E | # | A | B | S |
+---+---+---+---+---+---+---+
| N | L | E | D | N | E | E |
+---+---+---+---+---+---+---+

Words:
  HANDLE
  ABDOMEN
  ECLECTIC
  DANDELION
  BUMBLEBEES
```

### sumbreak
```
+----+----+----+----+
| 5  | 6  | *2 |    |
+----+----+----+----+
| 5  | *2 | 3  | *2 |
+----+----+----+----+
| +2 | 3  | +2 | 1  |
+----+----+----+----+
|    | +2 | 1  | 1  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
