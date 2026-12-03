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
## Today's games (2026-12-03)

### pinpoint
```
  1. Milk chocolate
  2. Square flag
  3. Fondue
  4. Political neutrality
  5. Multi-tool pocketknives

  answer: Things associated with Switzerland 🇨🇭!
```

### crossclimb
```
game      : crossclimb
number    : 947
date      : 2026-12-03
difficulty: None

Ladder (word : clue, top -> bottom):
  shop : The top + bottom rows = A compound word for a seminar in which skills are demonstrated and learned. Keep in mind: The first word may be at the bottom.
  shot : ___ put (track-and-field event)
  soot : Residue from combustion
  sort : Separate into their respective categories
  fort : Secure military building
  fork : Utensil used to eat pasta
  work : The top + bottom rows = A compound word for a seminar in which skills are demonstrated and learned. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   10   ..   ..   11 |
+                                  +
| ..   ..    8   ..   ..    6   .. |
+                                  +
|  9   ..   ..   ..   ..   ..   .. |
+                                  +
| ..    1   ..   ..   ..   12   .. |
+                                  +
| ..   ..   ..   ..   ..   ..    4 |
+                                  +
| ..    7   ..   ..    5   ..   .. |
+                                  +
|  2   ..   ..    3   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | M | S | S | . | . |
+---+---+---+---+---+---+
| . | M | M | S | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+-x-+-x-+-=-+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟧🟧🟧🟧🟧🟧🟧🟧
🟧🟧🟨🟨🟨🟨🟧🟧
🟥🟨🟨🟩🟩🟨🟨🟧
🟥🟨🟩🟩🟩🟩🟦🟧
🟥🟨🟩🟩🟩🟩🟦🟧
🟥🟨🟨🟩🟩🟪🟦🟧
🟥🟥🟨🟫🟪🟪🟧🟧
🟥🟥🟥🟫🟫⬛⬛⬛
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │ 2 │ 1 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 3 │   │   ┃ 6 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 4 │   │   ┃ 1 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 3 │ 6 ┃ 5 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 5 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │ 3 ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | .. | +6 | .. | .. | .. |
+----+----+----+----+----+----+
| .. | =  | .. | .. | .. | .. |
+----+----+----+----+----+----+
| +4 | .. | .. | +4 | .. | .. |
+----+----+----+----+----+----+
| .. | .. | +8 | .. | .. | +4 |
+----+----+----+----+----+----+
| .. | .. | .. | .. | =  | .. |
+----+----+----+----+----+----+
| .. | .. | .. | +2 | .. | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| I | M | E | E | L | G | N |
+---+---+---+---+---+---+---+
| D | S | N | # | # | # | A |
+---+---+---+---+---+---+---+
| O | I | I | R | T | # | I |
+---+---+---+---+---+---+---+
| N | T | A | # | # | # | R |
+---+---+---+---+---+---+---+
| A | H | L | O | N | # | T |
+---+---+---+---+---+---+---+
| L | S | K | # | # | # | S |
+---+---+---+---+---+---+---+
| M | U | E | T | E | E | R |
+---+---+---+---+---+---+---+

Words:
  TRIANGLE
  TRIATHLON
  MUSKETEERS
  DIMENSIONAL
```

### sumbreak
```
+-------+-------+-------+
| 1     | 1     | 1     |
+-------+-------+-------+
| Add 2 | 2     | Add 2 |
+-------+-------+-------+
| 3     | 6     | 6     |
+-------+-------+-------+
```
<!-- DAILY-GAMES-END -->
