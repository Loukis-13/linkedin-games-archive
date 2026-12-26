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
## Today's games (2026-12-26)

### pinpoint
```
  1. Month: September
  2. Day: Wednesday
  3. Planet: Venus
  4. Country: Zimbabwe
  5. Element: Zirconium (after Zinc)

  answer: Last alphabetically in their group!
```

### crossclimb
```
game      : crossclimb
number    : 970
date      : 2026-12-26
difficulty: None

Ladder (word : clue, top -> bottom):
  worm : The top + bottom rows = Two animals that tunnel into the earth.
  warm : Not cold, but not quite hot
  farm : Place where crops are grown
  fare : Cost of an Uber or bus ride
  mare : Mature horse
  male : Like a stallion, but unlike the other horse mentioned in this puzzle
  mole : The top + bottom rows = Two animals that tunnel into the earth.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
| ..   10   ..   ..   ..    9   .. |
+                                  +
| ..   ..    1   ..   ..   ..    2 |
+                                  +
| ..   ..    7   ..    4   ..   .. |
+                                  +
|  6   ..   ..   ..    5   ..   .. |
+                                  +
| ..    8   ..   ..   ..    3   .. |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | . | . | . | . x . |
+---+-x-+---+---+---+-=-+
| . x . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . = . |
+-x-+---+---+---+-=-+---+
| . = . | . | . | . | S |
+---+---+---+---+---+---+
```

### queens
```
🟦🟦🟦🟦🟦🟪🟫🟫🟫
🟦🟧🟥🟥🟦🟪🟪🟫🟫
🟦🟧🟥🟥🟦🟪🟪🟪🟫
🟦🟧🟧🟧🟦🟪🟪🟪🟪
🟦🟦🟦🟦🟦🟦🟦🟦🟦
⬛⬛⬛⬜🟦🟩🟨🟨🟦
⬛⬜⬜⬜🟦🟩🟩🟨🟦
⬛⬜⬛⬜🟦🟨🟨🟨🟦
⬛⬛⬛⬛🟦🟦🟦🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ 1 │   │ 2 ┃ 3 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 6 │   │   ┃   │   │ 1 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │   │ 3 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │   │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 4 │   │   ┃   │   │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │ 1 ┃ 4 │   │ 6 ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| |6 | .. | .. | .. | .. | .. | .. | |6 |
+----+----+----+----+----+----+----+----+
| .. | .. | -  | .. | .. | +4 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +2 | .. | .. | -  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +  | .. | +3 | +  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +  | +2 | .. | +  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | -  | .. | .. | +3 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +2 | .. | .. | -  | .. | .. |
+----+----+----+----+----+----+----+----+
| |6 | .. | .. | .. | .. | .. | .. | -6 |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| E | C | S | E | R | # | # |
+---+---+---+---+---+---+---+
| N | O | R | I | C | D | O |
+---+---+---+---+---+---+---+
| T | # | # | G | I | L | C |
+---+---+---+---+---+---+---+
| I | L | I | # | N | A | T |
+---+---+---+---+---+---+---+
| W | A | G | H | # | # | R |
+---+---+---+---+---+---+---+
| T | C | O | T | E | N | I |
+---+---+---+---+---+---+---+
| # | # | U | S | T | I | C |
+---+---+---+---+---+---+---+

Words:
  ORIGINAL
  CRESCENT
  DOCTRINE
  ACOUSTIC
  TWILIGHT
```

### sumbreak
```
+----+----+----+
| 1  | 3  | 3  |
+----+----+----+
| +2 | 3  | +2 |
+----+----+----+
| 1  | 2  | 3  |
+----+----+----+
| 1  | +2 | 3  |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
