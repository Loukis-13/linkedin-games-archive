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
## Today's games (2026-12-25)

### pinpoint
```
  1. Horse
  2. Bag
  3. Card
  4. Wrap
  5. From above (unexpected blessing)

  answer: Words that come after “gift”!
```

### crossclimb
```
game      : crossclimb
number    : 969
date      : 2026-12-25
difficulty: None

Ladder (word : clue, top -> bottom):
  yule : The top + bottom rows = A two-word phrase for items found in Christmas fireplaces. Keep in mind: The first word may be at the bottom.
  rule : Element of a board game's instruction manual
  rune : Character carved by a Norseman
  runs : Participates in a 10K, say
  rugs : Woven items on the floor
  lugs : Hauls around (or a slimy creature if you move the last letter to the front)
  logs : The top + bottom rows = A two-word phrase for items found in Christmas fireplaces. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
| ..    2    8    9   10   12   .. |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
| ..   ..    4   ..    7   ..   .. |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
| ..    1    3    5    6   11   .. |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| S | S | M | S | . | . |
+---+---+---+---+---+---+
| M | . x . | . | . | . |
+---+-x-+---+---+---+---+
| S | . | . x . | . | . |
+---+---+-x-+---+---+---+
| S | . | . | . x . | . |
+---+---+---+-x-+---+---+
| . | . | . | . | . = . |
+---+---+---+---+-x-+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟦🟦🟦🟦🟥⬛⬛⬛⬛
🟦🟦🟦🟥🟥🟥⬛⬛⬛
🟦🟦🟧🟧🟧🟨🟨⬛⬛
🟦🟦🟦🟨🟨🟨⬛⬛⬛
🟦🟦🟫🟫🟫🟪🟪⬛⬛
🟦🟫🟫🟫⬜🟪🟪🟪⬛
🟦🟦🟦⬜⬜🟪⬛⬛⬛
🟦🟦🟩🟩🟩🟩🟩⬛⬛
🟦🟩🟩🟩🟩🟩🟩🟩⬛
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │ 4 ┃ 6 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 3 │   ┃   │ 1 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 4 │   ┃   │ 2 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │ 5 ┃ 4 │ 3 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| -  | .. | .. | .. | .. | +  | .. | -  |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +12 | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +25 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| =  | .. | +  | .. | .. | .. | .. | =  |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+
| N | E | M | E | E | R |
+---+---+---+---+---+---+
| T | O | # | M | P | I |
+---+---+---+---+---+---+
| N | # | # | A | S | N |
+---+---+---+---+---+---+
| O | M | A | # | # | E |
+---+---+---+---+---+---+
| I | B | S | # | O | P |
+---+---+---+---+---+---+
| T | I | H | A | K | E |
+---+---+---+---+---+---+

Words:
  OPEN
  SHAKE
  ASPIRE
  MEMENTO
  AMBITION
```

### sumbreak
```
+----+----+----+----+----+
| 2  | 1  | 1  | 1  | 2  |
+----+----+----+----+----+
| 8  | 1  | 2  | 1  | 2  |
+----+----+----+----+----+
| 16 | 1  | 1  | 1  | 8  |
+----+----+----+----+----+
| 16 | 32 | 64 | 16 | 8  |
+----+----+----+----+----+
| 16 | 32 | 8  | 8  | 8  |
+----+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
