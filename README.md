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
## Today's games (2026-12-20)

### pinpoint
```
  1. Scratch
  2. Twenty
  3. Unexpected bargain
  4. Musical arrangement for a film
  5. Tally of points as on a test

  answer: Different definitions of “score”!
```

### crossclimb
```
game      : crossclimb
number    : 964
date      : 2026-12-20
difficulty: None

Ladder (word : clue, top -> bottom):
  candy : The top + bottom rows = A two-word phrase for striped treats often enjoyed around Christmas. Keep in mind: The first word may be at the bottom.
  handy : Skilled around the house
  hanky : Cloth you might use to wipe your face, informally
  hanks : Tom who played Forrest Gump
  banks : Places with vaults
  banes : Very bad things; the opposite of "boons"
  canes : The top + bottom rows = A two-word phrase for striped treats often enjoyed around Christmas. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   ..   .. |
+                                       +
| ..    8    7    6   ..   ..    4   .. |
+                                       +
| ..    9   ..    5   ..   ..   12   .. |
+                                       +
| ..   10   ..   ..   ..   ..   18   .. |
+                                       +
| ..   11   ..   ..   ..   ..   17   .. |
+                                       +
| ..    1   ..   ..   16   ..   13   .. |
+                                       +
| ..    3   ..   ..    2   15   14   .. |
+                                       +
| ..   ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | M | S | M |
+---+---+---+---+---+---+
| . | . | . x . | . | M |
+---+---+---+---+---+---+
| . | M | . | . | . | S |
+---+---+---+---+-x-+---+
| . | S | . | . | . | . |
+-x-+---+---+---+---+---+
| . | S | S | M | . | . |
+---+---+---+---+---+---+
| . | . x . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟫🟫🟫🟫🟫🟫🟫🟫
🟫⬛⬛🟩🟩🟩🟩🟫
🟫🟫⬛🟩🟨🟧🟩🟫
🟪🟫⬛🟨🟨🟧🟩🟩
🟪🟫⬛🟨🟧🟧🟦🟩
🟪🟫⬛🟨🟧🟥🟦🟩
🟪🟫🟫🟥🟥🟥🟦🟩
🟪🟪🟪🟪🟪🟦🟦🟩
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │ 2 │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 1 │   │ 3 ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 4 │   ┃   │   │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │   │   ┃   │ 6 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃ 5 │   │ 3 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 4 │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | .. | .. | -3 | .. | .. | .. |
+----+----+----+----+----+----+----+
| +2 | .. | =  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | +3 | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| +  | .. | +4 | .. | +6 | .. | +  |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +3 | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | =  | .. | +2 |
+----+----+----+----+----+----+----+
| .. | .. | .. | |6 | .. | .. | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| A | W | K | C | U | I | T |
+---+---+---+---+---+---+---+
| R | # | C | R | I | # | O |
+---+---+---+---+---+---+---+
| D | P | A | B | C | S | U |
+---+---+---+---+---+---+---+
| R | E | D | E | F | A | N |
+---+---+---+---+---+---+---+
| I | E | G | H | I | N | C |
+---+---+---+---+---+---+---+
| O | # | U | D | E | # | I |
+---+---+---+---+---+---+---+
| D | E | R | I | T | L | A |
+---+---+---+---+---+---+---+

Words:
  HEDGE
  PERIOD
  ERUDITE
  BACKWARD
  FINANCIAL
  CIRCUITOUS
```

### sumbreak
```
+-----+-----+-----+-----+
| *2  | 128 | 1   | *4  |
+-----+-----+-----+-----+
| 16  | 32  | 4   | 4   |
+-----+-----+-----+-----+
| 2   | 2   | 8   | 4   |
+-----+-----+-----+-----+
| *4  | 2   | 2   | *2  |
+-----+-----+-----+-----+
```
<!-- DAILY-GAMES-END -->
