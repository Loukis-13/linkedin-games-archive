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
## Today's games (2026-12-05)

### pinpoint
```
  1. Cruise
  2. Holland
  3. Hardy
  4. Hiddleston
  5. Hanks

  answer: Famous actors named “Tom”!
```

### crossclimb
```
game      : crossclimb
number    : 949
date      : 2026-12-05
difficulty: None

Ladder (word : clue, top -> bottom):
  earl : The top + bottom rows = Two ranks of British nobility.
  earn : Deservedly get, as money for doing work
  darn : Mend a hole in, or an exclamation of disappointment
  dare : "Don't you ___!" ("You'd better not do that!")
  dane : Resident of Copenhagen, say
  dune : Wind-formed hill of sand
  duke : The top + bottom rows = Two ranks of British nobility.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   .. |
+     ----                         +
| ..    2 | ..   ..   11   10   .. |
+         +----                    +
| ..   ..    3   ..   ..    9    1 |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
|  7    6   ..   ..   12   ..   .. |
+                    ----          +
| ..    5    4   ..   .. |  8   .. |
+                        +----     +
| ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| S | . = . x . | . | . |
+---+---+---+---+---+---+
| . | M | . | . | . | . |
+-=-+---+---+---+---+---+
| . | . | M | . | . | . |
+-x-+---+---+---+---+-x-+
| . | . | . | S | . | . |
+---+---+---+---+---+-x-+
| . | . | . | . | M | . |
+---+---+---+---+---+---+
| . | . | . = . x . | M |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟧🟧🟨🟨🟨🟨
🟥🟩🟩🟩🟧🟨🟨🟨🟨
🟥🟦🟦🟩🟧🟨🟨🟨🟨
🟦🟦🟦🟩🟨🟨🟪🟪🟪
🟦🟦🟦🟦🟨🟫🟫🟪🟪
🟦🟦🟦⬛⬛⬛🟫🟪🟪
🟦🟦🟦🟦⬜⬛🟫🟫🟪
🟦🟦🟦🟦⬜⬛🟫🟫🟪
🟦🟦🟦🟦⬜⬜⬜🟫🟫
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 1 ┃ 2 │ 3 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 4 ┃ 1 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 5 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 6 │ 2 ┃ 4 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | -  | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | +  |
+----+----+----+----+----+----+----+
| +5 | .. | .. | .. | +10 | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | +15 | .. | .. | .. | +5 |
+----+----+----+----+----+----+----+
| +  | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | =  | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| M | A | L | E | E | R | B |
+---+---+---+---+---+---+---+
| A | # | C | X | P | # | O |
+---+---+---+---+---+---+---+
| T | # | E | H | Y | # | L |
+---+---+---+---+---+---+---+
| I | # | U | R | E | # | E |
+---+---+---+---+---+---+---+
| O | N | S | U | K | A | W |
+---+---+---+---+---+---+---+
| E | # | P | R | A | # | E |
+---+---+---+---+---+---+---+
| S | I | R | E | M | O | S |
+---+---+---+---+---+---+---+

Words:
  EUREKA
  AWESOME
  SURPRISE
  HYPERBOLE
  EXCLAMATION
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  | 1  | 1  |
+----+----+----+----+
| 8  | 4  | 2  | 1  |
+----+----+----+----+
| 16 | 16 | 4  | 1  |
+----+----+----+----+
| 2  | 2  | 2  | 2  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
