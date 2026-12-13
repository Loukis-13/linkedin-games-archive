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
## Today's games (2026-12-13)

### pinpoint
```
  1. Furniture
  2. Eight
  3. Advice
  4. Music
  5. Cake (it's very easy to do)

  answer: Words that follow "piece of"!
```

### crossclimb
```
game      : crossclimb
number    : 957
date      : 2026-12-13
difficulty: None

Ladder (word : clue, top -> bottom):
  power : The top + bottom rows = A two-word phrase for a type of naturally sourced energy that includes hydroelectricity. Keep in mind: The first word may be at the bottom.
  lower : Better, as a golf score
  loser : Harsher word for "runner-up"
  laser : Beam of focused light
  lager : Type of beer that's not an ale
  wager : Bet (whether a noun or a verb)
  water : The top + bottom rows = A two-word phrase for a type of naturally sourced energy that includes hydroelectricity. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+----+
| ..    8   ..   .. | ..   ..   10   .. |
+                   +                   +
| ..    7   ..   .. | ..   ..    9   .. |
+                   +                   +
| ..   14   ..   ..   ..   ..    2   .. |
+                                       +
| ..   ..   ..    1   ..   ..   ..   .. |
+          ---- ---- ---- ----          +
| ..   ..   ..   ..    4   ..   ..   .. |
+                                       +
| ..    6   ..   ..   ..   ..    3   .. |
+                                       +
| ..    5   ..   .. | ..   ..   12   .. |
+                   +                   +
| ..   13   ..   .. | ..   ..   11   .. |
+---- ---- ---- ----+---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| S | S | . | . | . | . |
+---+---+---+---+---+---+
| S | M | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . x . | . |
+---+---+-=-+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+-=-+---+
| . | . | . x . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | M |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟥🟥🟥🟥🟥🟥
🟥🟧🟧🟧🟥🟨🟨🟨🟥
🟥🟧⬛🟧🟥🟨⬜🟨🟥
🟥⬛⬛🟧🟥⬜⬜🟨🟥
🟥🟫🟧🟧🟥⬜🟨🟨🟥
🟥🟫🟧🟪🟥⬜🟨🟩🟥
🟥🟫🟪🟪🟥⬜⬜🟩🟥
🟫🟫🟪🟦🟦🟦🟩🟩🟩
🟫🟪🟪🟪🟪🟦🟦🟦🟩
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │ 4 │   ┃   │   │ 1 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 6 │   │ 2 ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 2 │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 3 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃ 5 │   │ 3 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │   │   ┃   │ 1 │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| .. | .. | .. | +4 | -  | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | -3 | .. | .. | +6 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | -6 | .. | .. | .. | .. | =  | .. |
+----+----+----+----+----+----+----+----+
| +  | .. | .. | .. | .. | .. | .. | +  |
+----+----+----+----+----+----+----+----+
| +2 | .. | .. | .. | .. | .. | .. | +2 |
+----+----+----+----+----+----+----+----+
| .. | -  | .. | .. | .. | .. | =  | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +5 | .. | .. | |  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | -4 | +  | .. | .. | .. |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| # | # | I | L | O | B | A |
+---+---+---+---+---+---+---+
| # | # | S | E | N | T | T |
+---+---+---+---+---+---+---+
| L | E | M | N | O | M | E |
+---+---+---+---+---+---+---+
| C | A | T | # | P | M | O |
+---+---+---+---+---+---+---+
| I | X | S | R | Q | E | C |
+---+---+---+---+---+---+---+
| F | O | B | O | U | # | # |
+---+---+---+---+---+---+---+
| E | R | P | T | A | # | # |
+---+---+---+---+---+---+---+

Words:
  PREFIX
  EQUATOR
  OBSTACLE
  COMPONENT
  METABOLISM
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  | 1  | 1  |
+----+----+----+----+
| 2  | *2 | 64 | 2  |
+----+----+----+----+
| 4  | 4  | *2 | 2  |
+----+----+----+----+
| 2  | 2  | 1  | 1  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
