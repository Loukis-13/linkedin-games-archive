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
## Today's games (2027-01-02)

### pinpoint
```
  1. A connected path of dots
  2. A direct glance
  3. Being somewhere familiar
  4. A quick tap with a finger
  5. A four-to-six digit PIN

  answer: Ways to unlock a smartphone!
```

### crossclimb
```
game      : crossclimb
number    : 977
date      : 2027-01-02
difficulty: None

Ladder (word : clue, top -> bottom):
  hard : The top + bottom rows = A two-word phrase for an aggressive form of advertising, or a proposal that people are likely to resist. Keep in mind: The first word may be at the bottom.
  hare : Rabbit's relative
  hale : In good health, or a homophone of solid precipitation
  bale : Tight bundle on a farm
  ball : Word at the end of the names of many sports
  bell : ___ curve (normal distribution in statistics)
  sell : The top + bottom rows = A two-word phrase for an aggressive form of advertising, or a proposal that people are likely to resist. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+----+
| ..   ..   ..   ..   ..   ..   .. |
+                                  +
| ..    7   ..    6   ..    1   .. |
+                                  +
| ..   ..    8   ..    4   ..   .. |
+                                  +
| ..    5   ..    3   ..    2   .. |
+                                  +
| ..   ..    9   ..   10   ..   .. |
+                                  +
| ..   13   ..   12   ..   11   .. |
+                                  +
| ..   ..   ..   ..   ..   ..   .. |
+---- ---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | M |
+---+-x-+---+---+---+---+
| . | . | . | . | . | S |
+---+---+---+---+---+---+
| . | M | . | . | M | . |
+-x-+---+---+---+---+-x-+
| . | S | . | . | M | . |
+---+---+---+---+---+---+
| S | . | . | . | . | . |
+---+---+---+---+-x-+---+
| S | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟥🟥🟧🟧🟨🟨🟨
🟥🟪🟪🟥🟧🟧🟩🟨🟨
🟥🟪🟪🟥🟩🟩🟩🟩🟨
🟥🟥🟥🟥🟩🟩🟩🟩🟩
🟦🟦🟦🟫🟫🟩🟩🟩🟩
🟦🟦🟦🟫🟫⬛⬛🟩🟩
🟦🟦🟦🟩🟩⬛⬛🟩🟩
⬜🟩🟩🟩🟩🟩🟩🟩🟩
⬜⬜🟩🟩🟩🟩🟩🟩🟩
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃ 1 │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 2 │ 3 ┃ 4 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 4 │   ┃ 5 │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 3 │ 5 ┃ 2 │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 5 │ 4 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 3 │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | +12 | .. | .. | .. | .. | =  | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | +3 | .. | .. | =9 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | +  | |  | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | |  | +  | .. | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | |5 | .. | .. | +3 | .. | .. |
+----+----+----+----+----+----+----+----+
| .. | +  | .. | .. | .. | .. | +8 | .. |
+----+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| # | # | E | S | B | O | # |
+---+---+---+---+---+---+---+
| # | V | R | I | T | # | O |
+---+---+---+---+---+---+---+
| B | A | N | O | A | T | B |
+---+---+---+---+---+---+---+
| L | E | A | L | U | O | M |
+---+---+---+---+---+---+---+
| A | N | A | M | Q | J | U |
+---+---+---+---+---+---+---+
| C | # | T | E | R | Y | # |
+---+---+---+---+---+---+---+
| # | C | A | G | O | # | # |
+---+---+---+---+---+---+---+

Words:
  JUMBO
  ALMANAC
  CATEGORY
  QUOTATION
  OBSERVABLE
```

### sumbreak
```
+----+----+----+
| 1  | 1  | +1 |
+----+----+----+
| +2 | 3  | 3  |
+----+----+----+
| 2  | 2  | +1 |
+----+----+----+
| +2 | 7  | 7  |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
