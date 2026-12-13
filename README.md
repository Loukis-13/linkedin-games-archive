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
  1. Referees
  2. Marmots
  3. The wind (through a gap)
  4. Steam locomotives
  5. Tea kettles (when boiling)

  answer: Things that whistle!
```

### crossclimb
```
game      : crossclimb
number    : 957
date      : 2026-12-13
difficulty: None

Ladder (word : clue, top -> bottom):
  tent : The top + bottom rows = An item of camping equipment and something that supports it, or a compound word describing a profitable film that can support smaller projects. Keep in mind: The first word may be at the bottom.
  rent : Monthly expense for many city dwellers
  rant : Tirade
  pant : Breathe quickly, like dogs do with their tongues out
  pane : Glass in a window frame
  pale : What a frightened person's face might turn
  pole : The top + bottom rows = An item of camping equipment and something that supports it, or a compound word describing a profitable film that can support smaller projects. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
|  5   ..   ..   ..   ..   ..   .. |
+          ----           ----     +
| ..    4   ..   .. | ..    8   .. |
+                   +              +
| ..   ..    3 | ..   ..   .. | .. |
+     ----     +              +    +
| ..   ..   .. |  9 | ..   ..   .. |
+              +    +     ----     +
| .. | ..   ..   .. |  1   ..   .. |
+    +              +              +
| ..    2   .. | ..   ..    7   .. |
+     ----     +     ----          +
| ..   ..   ..   ..   ..   ..    6 |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . = . | M | . | . | . |
+-x-+---+---+---+---+---+
| . | S | . | . | . | . |
+---+---+---+---+---+---+
| M | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | S |
+---+---+---+---+---+---+
| . | . | . | . | S | . |
+---+---+---+---+---+-x-+
| . | . | . | M | . = . |
+---+---+---+---+---+---+
```

### queens
```
⬜⬜⬜⬜⬜⬜⬜⬜⬜
🟥🟥🟥🟥🟥🟦🟦🟦⬜
🟥🟪🟪🟩🟩🟩🟩🟦⬜
🟥🟪🟨🟨🟨🟨🟩🟩⬜
🟥🟪🟨🟨⬜⬜⬜⬜⬜
🟥🟧🟨🟨⬜⬜⬜⬜⬜
🟥🟧🟨🟨🟨🟨🟫🟫⬜
🟥🟧🟧🟧🟧🟫🟫⬛⬜
🟥🟥🟥🟥🟥⬛⬛⬛⬜
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 2 ┃ 1 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │ 3 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 5 │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │ 2 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 1 │ 3 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │ 3 ┃ 5 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | =  | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | =  | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +12 | .. | .. | .. | +12 | .. |
+----+----+----+----+----+----+----+----+
| .. | |  | .. | .. | .. | |6 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | +6 | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | +12 | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| # | L | I | R | O | G | # |
+---+---+---+---+---+---+---+
| A | L | # | N | # | H | C |
+---+---+---+---+---+---+---+
| # | N | G | A | M | I | # |
+---+---+---+---+---+---+---+
| R | A | U | T | P | A | N |
+---+---+---+---+---+---+---+
| O | M | # | # | # | E | Z |
+---+---+---+---+---+---+---+
| # | A | N | D | R | E | # |
+---+---+---+---+---+---+---+
| # | # | L | L | I | # | # |
+---+---+---+---+---+---+---+

Words:
  GORILLA
  MANDRILL
  ORANGUTAN
  CHIMPANZEE
```

### sumbreak
```
+----+----+----+----+
| 2  | 1  | 16 |    |
+----+----+----+----+
| 1  | *2 | 8  | 16 |
+----+----+----+----+
| 1  | 1  | *2 | 8  |
+----+----+----+----+
|    | 1  | 2  | 2  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
