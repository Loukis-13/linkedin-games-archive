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
## Today's games (2026-12-12)

### pinpoint
```
  1. Sculptor
  2. Crater
  3. Telescopium
  4. Aries
  5. Ursa Major

  answer: Names of constellations!
```

### crossclimb
```
game      : crossclimb
number    : 956
date      : 2026-12-12
difficulty: None

Ladder (word : clue, top -> bottom):
  spot : The top + bottom rows = A two-word phrase for a sentimental weakness for something. Keep in mind: The first word may be at the bottom.
  slot : Space in a schedule for an appointment
  blot : Stain, especially from ink
  boot : Storage area in the back of a car, called a "trunk" in the US
  loot : In video games, valuable items that may come in a box
  loft : Space just under a house's roof
  soft : The top + bottom rows = A two-word phrase for a sentimental weakness for something. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   .. |
+               ----               +
|  8    9   ..   ..   ..   10    7 |
+                                  +
| ..   ..   .. | ..   ..   ..   .. |
+              +----               +
| ..    1   ..   ..   ..    6   .. |
+               ----               +
| ..   ..   ..   .. | ..   ..   .. |
+                   +              +
|  4    2   ..   ..   ..    3    5 |
+               ----               +
| ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | M | S | . = . | . |
+---+---+---+---+---+---+
| M | . | . | . | . | . |
+---+---+---+---+---+-x-+
| S | . | . | . | . | . |
+---+---+-=-+-x-+---+---+
| S | . | . | . | . | . |
+---+---+---+---+---+-=-+
| M | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . x . | M | S | . |
+---+---+---+---+---+---+
```

### queens
```
🟦🟦🟦🟦🟦🟦🟦🟦
🟦🟦🟦🟦🟫🟦🟫🟦
🟦🟦🟧🟦🟫🟫🟫🟦
🟦🟧🟧🟧🟪🟫🟪🟦
⬜🟧🟥🟧🟪🟪🟪🟦
⬜🟥🟥🟥🟨🟪🟨🟦
⬜🟥🟩🟥🟨🟨🟨🟦
⬜🟩🟩🟩🟩🟨🟦🟦
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 1 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 3 │ 4 ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 3 │ 1 │ 2 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 3 │ 2 │ 1 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃ 5 │ 3 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 4 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | =  | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | +2 | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | |  | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | =  | .. | +4 | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | +2 | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | -  | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +14 | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| S | H | E | # | # | P |
+---+---+---+---+---+---+
| R | A | C | N | E | A |
+---+---+---+---+---+---+
| # | M | I | D | I | T |
+---+---+---+---+---+---+
| R | G | A | K | M | # |
+---+---+---+---+---+---+
| A | E | E | N | I | D |
+---+---+---+---+---+---+
| M | # | # | R | I | A |
+---+---+---+---+---+---+

Words:
  KNEE
  MARSH
  MIDAIR
  DIAGRAM
  PATIENCE
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  | 1  | 1  |
+----+----+----+----+
| 2  | 1  | 1  | 4  |
+----+----+----+----+
| 2  | 8  | 16 | 8  |
+----+----+----+----+
| 2  | 4  | 4  | 8  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
