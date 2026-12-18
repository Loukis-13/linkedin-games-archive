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
## Today's games (2026-12-18)

### pinpoint
```
  1. Party
  2. Card
  3. Computer
  4. Arcade
  5. Role-playing (the G of RPG)

  answer: Types of game!
```

### crossclimb
```
game      : crossclimb
number    : 962
date      : 2026-12-18
difficulty: None

Ladder (word : clue, top -> bottom):
  bird : The top + bottom rows = A two-word phrase for an animal that is hunted for food, like a quail or pheasant. Keep in mind: The first word may be at the bottom.
  bind : Tie up, or a difficult situation
  band : One might include a guitarist, bassist, and drummer
  sand : Hourglass's contents
  sane : Of sound mind
  same : "Ditto!"
  game : The top + bottom rows = A two-word phrase for an animal that is hunted for food, like a quail or pheasant. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..    6   ..   ..   ..   ..   .. |
+                    ----          +
| ..    8   ..   ..   ..   ..   .. |
+               ----      ----     +
| ..    7   ..   ..   ..   ..   .. |
+          ----      ---- ----     +
| ..    2   ..   ..   ..    1   .. |
+     ---- ----      ----          +
| ..   ..   ..   ..   ..    3   .. |
+     ----      ----               +
| ..   ..   ..   ..   ..    4   .. |
+          ----                    +
| ..   ..   ..   ..   ..    5   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+-=-+-=-+-x-+-x-+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . x . | . | M | . x . |
+---+---+---+---+---+---+
| . = . | S | . | . x . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+-x-+-x-+-x-+-=-+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟦🟦🟦🟦🟦🟦⬛⬛
🟦🟦🟦🟦🟦🟦🟪⬛
🟦🟫🟫🟫🟪🟪🟪⬛
🟦🟥🟫🟥🟨🟪🟨⬛
🟦🟥🟥🟥🟨🟨🟨⬛
🟦🟩🟥🟧🟧🟨🟩⬛
🟦🟩🟩🟩🟩🟩🟩⬛
🟦🟦🟦🟩🟩⬛⬛⬛
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 2 ┃ 4 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 1 │   ┃   │ 5 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 1 ┃   │ 6 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │   ┃ 1 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 6 │   ┃   │ 1 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │ 5 ┃ 3 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | =  | .. | |12 | .. | .. | |  |
+----+----+----+----+----+----+----+
| |  | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| +9 | .. | .. | .. | .. | .. | +3 |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | |  |
+----+----+----+----+----+----+----+
| -  | .. | .. | |6 | .. | |  | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| E | C | H | R | F | U |
+---+---+---+---+---+---+
| L | # | E | E | # | L |
+---+---+---+---+---+---+
| A | T | E | E | L | I |
+---+---+---+---+---+---+
| J | # | D | D | # | G |
+---+---+---+---+---+---+
| O | D | # | # | T | H |
+---+---+---+---+---+---+
| Y | A | L | G | E | D |
+---+---+---+---+---+---+

Words:
  JOY
  GLAD
  ELATED
  CHEERFUL
  DELIGHTED
```

### sumbreak
```
+----+----+----+
| 1  | *4 | 1  |
+----+----+----+
| 1  | 1  | 1  |
+----+----+----+
| 4  | 8  | 16 |
+----+----+----+
| 4  | *4 | 64 |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
