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
## Today's games (2026-12-19)

### pinpoint
```
  1. Mark
  2. Proof
  3. Fall
  4. Ski
  5. Cooler (get a drink and chat)

  answer: Words that come after “water”!
```

### crossclimb
```
game      : crossclimb
number    : 963
date      : 2026-12-19
difficulty: None

Ladder (word : clue, top -> bottom):
  test : The top + bottom rows = A two-word phrase for a legal proceeding that establishes a precedent. Keep in mind: The first word may be at the bottom.
  best : Adjective for the winner of a competition
  bust : Statue of the upper part of a person's body
  bush : Shrub (which has all but one of the letters of "shrub")
  bash : Really big party, or to hit hard
  cash : Alternative to a credit or debit card
  case : The top + bottom rows = A two-word phrase for a legal proceeding that establishes a precedent. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   ..   .. |
+     ---- ----           ---- ----     +
| .. |  1   ..   ..   ..   ..    8 | .. |
+    +---- ----           ---- ----+    +
|  3   ..    2   ..   ..    7   ..    4 |
+                                       +
| ..    5   ..   .. | ..   ..    6   .. |
+               ----+----               +
| ..   ..   ..   .. | ..   ..   ..   .. |
+     ----          +          ----     +
| ..   ..   ..   ..   ..   ..   ..   .. |
+                                       +
| ..   .. | ..   ..   ..   .. | ..   .. |
+         +---- ---- ---- ----+         +
| ..   ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+-x-+---+---+---+---+---+
| . | . = . | . | . | . |
+---+---+---+---+---+-x-+
| S | . x . | . = . | . |
+---+---+---+---+---+---+
| . | . = . | . x . | S |
+-x-+---+---+---+---+---+
| . | . | . | . = . | . |
+---+---+---+---+---+-=-+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
⬜⬜⬜⬜⬜⬜⬜⬜⬜
⬜⬜⬜🟪🟪🟪⬜⬜⬜
⬜🟪🟪🟪🟦🟦🟦🟦⬜
⬜🟪🟧🟧🟧🟨🟨🟦⬜
⬜🟫🟧🟥🟥🟥🟨🟦⬜
⬜🟫🟧🟥🟥🟥🟨🟩⬜
⬜🟫🟧🟥🟥🟥🟨🟩⬜
⬜⬛⬛🟥🟥🟥⬛🟩⬜
⬜⬛⬛⬛⬛⬛⬛⬛⬛
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 1 │ 2 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 3 │ 4 │ 5 ┃   │   │ 6 ┃
┃───┼───┼───┃───┼───┼───┃
┃ 6 │   │   ┃ 4 │ 5 │ 3 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 3 │ 5 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| .. | +4 | .. | .. | .. | .. | +3 | .. |
+----+----+----+----+----+----+----+----+
| .. | |8 | .. | .. | .. | .. | =4 | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +  | .. | .. | +  | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | +4 | +5 | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| +3 | .. | .. | .. | .. | .. | .. | +6 |
+----+----+----+----+----+----+----+----+
| .. | +4 | .. | .. | .. | .. | +8 | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +3 | .. | .. | +4 | .. | .. |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| # | N | N | E | Q | U | # |
+---+---+---+---+---+---+---+
| M | A | C | E | P | I | N |
+---+---+---+---+---+---+---+
| R | R | A | # | I | L | N |
+---+---+---+---+---+---+---+
| E | E | # | # | # | O | O |
+---+---+---+---+---+---+---+
| N | N | I | # | U | G | I |
+---+---+---+---+---+---+---+
| O | I | P | O | E | U | S |
+---+---+---+---+---+---+---+
| # | P | R | O | T | R | # |
+---+---+---+---+---+---+---+

Words:
  CAREER
  OPINION
  EPILOGUE
  MANNEQUIN
  PROTRUSION
```

### sumbreak
```
+---+---+---+---+
| 2 | 1 | 1 |   |
+---+---+---+---+
| 1 | 1 | 1 | 1 |
+---+---+---+---+
| 2 | 1 | 1 | 1 |
+---+---+---+---+
|   | 1 | 1 | 1 |
+---+---+---+---+
```
<!-- DAILY-GAMES-END -->
