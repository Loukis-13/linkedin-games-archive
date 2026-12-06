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
## Today's games (2026-12-06)

### pinpoint
```
  1. Hair
  2. Retirement savings
  3. Your career (by learning skills)
  4. A garden
  5. Fingernails, unless clipped

  answer: Things you can grow!
```

### crossclimb
```
game      : crossclimb
number    : 950
date      : 2026-12-06
difficulty: None

Ladder (word : clue, top -> bottom):
  cold : The top + bottom rows = A two-word phrase for nerves and unease felt right before doing something. Keep in mind: The first word may be at the bottom.
  bold : Intrepid
  bolt : Piece of hardware often paired with a nut
  belt : Boxing champion's prize
  beat : Defeat in a race
  feat : Impressive achievement
  feet : The top + bottom rows = A two-word phrase for nerves and unease felt right before doing something. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+----+
| ..   ..   ..    7   16   ..   ..   .. |
+                                       +
| ..   ..    6   .. | ..    4   ..   .. |
+                   +                   +
| ..    5   .. | ..   .. | ..    3   .. |
+              +         +              +
|  8   ..   ..   ..   ..   ..   ..   15 |
+----      ----           ----      ----+
|  9   ..   ..   ..   ..   ..   ..   14 |
+                                       +
| ..   12   .. | ..   .. | ..    1   .. |
+              +         +              +
| ..   ..   11   .. | ..    2   ..   .. |
+                   +                   +
| ..   ..   ..   10   13   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| S | . | . | . | . | S |
+---+---+---+---+---+---+
| . | . x . x . = . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+-=-+---+---+---+---+
| . | . | . x . x . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+-x-+---+---+-x-+---+
| . | . = . x . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟦🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦⬜🟦🟦🟪🟪🟦🟦
🟦🟦⬜⬜🟦🟩🟪🟪🟦
🟦🟦🟦⬜⬜🟩🟩🟪🟫
🟦🟧🟧🟥🟥🟥🟩🟩🟫
🟦🟦🟧🟧🟨🟥🟫🟫🟫
⬛🟦🟦🟧🟨🟥🟦🟦🟦
⬛🟦🟦🟦🟨🟨🟨🟦🟦
⬛⬛⬛🟦🟦🟦🟦🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃ 1 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │   ┃   │ 3 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 4 ┃   │   │ 5 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │   │   ┃ 4 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 3 │   ┃   │ 6 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │ 1 ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| +4 | .. | .. | -  | .. | .. | .. | |  |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | -  | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | =9 | .. | .. | -3 | .. | .. |
+----+----+----+----+----+----+----+----+
| |  | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | -  |
+----+----+----+----+----+----+----+----+
| .. | .. | |2 | .. | .. | |3 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | =  | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| |  | .. | .. | .. | |  | .. | .. | +6 |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| # | W | E | # | N | D | # |
+---+---+---+---+---+---+---+
| P | O | R | I | E | S | H |
+---+---+---+---+---+---+---+
| L | L | F | R | E | P | I |
+---+---+---+---+---+---+---+
| # | I | W | # | V | G | # |
+---+---+---+---+---+---+---+
| A | D | Y | R | E | E | N |
+---+---+---+---+---+---+---+
| Y | E | S | S | E | L | T |
+---+---+---+---+---+---+---+
| # | G | A | # | M | E | # |
+---+---+---+---+---+---+---+

Words:
  GENTLE
  MESSAGE
  EVERYDAY
  WILLPOWER
  FRIENDSHIP
```

### sumbreak
```
+----+----+----+----+
|    | 1  | 3  |    |
+----+----+----+----+
| 1  | 1  | +2 | 5  |
+----+----+----+----+
| 1  | +2 | 6  | +2 |
+----+----+----+----+
|    | 50 | +2 | 24 |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
