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
## Today's games (2026-12-29)

### pinpoint
```
  1. Shoulder
  2. Ramp
  3. Median
  4. Rumble strip
  5. Guardrail

  answer: Parts of a road!
```

### crossclimb
```
game      : crossclimb
number    : 973
date      : 2026-12-29
difficulty: None

Ladder (word : clue, top -> bottom):
  step : The top + bottom rows = A compound word for a single unit that a fitness tracker may track. Keep in mind: The first word may be at the bottom.
  stop : "Don't do that!"
  slop : Food in a pig trough
  slot : Place for a coin in a vending machine
  blot : Stain that ink frequently causes
  boot : Shoe that's good for walking in snow or mud
  foot : The top + bottom rows = A compound word for a single unit that a fitness tracker may track. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..    6   ..   ..   .. |
+                             +
| ..    1   10    7   ..   .. |
+                             +
| ..   ..    9   ..   ..   .. |
+                             +
| ..   ..   ..    2   ..   .. |
+                             +
| ..   ..    5    3    8   .. |
+                             +
| ..   ..   ..    4   ..   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | M |
+---+---+---+-=-+---+---+
| . | . | . | . | S | . |
+---+---+-=-+---+---+-=-+
| . | . | . | S | . | . |
+---+-x-+---+---+-=-+---+
| . | . | S | . | . | . |
+-=-+---+---+-x-+---+---+
| . | M | . | . | . | . |
+---+---+-x-+---+---+---+
| M | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟪🟪🟫🟫🟫
🟥🟥🟥🟪🟩🟩🟫
🟥🟨🟨🟪🟦🟩🟫
🟥🟥🟨🟪🟧🟩🟫
🟧🟥🟨🟧🟧🟩🟫
🟧🟥🟨🟧🟧🟧🟫
🟧🟧🟧🟧🟧🟧🟧
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃ 1 │   │ 5 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 1 │ 2 ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 4 │ 3 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 2 │ 3 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃ 5 │ 4 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 4 │   │ 6 ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| .. | +2 | .. | +2 | .. | .. |
+----+----+----+----+----+----+
| .. | |  | .. | -  | .. | .. |
+----+----+----+----+----+----+
| .. | .. | |2 | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | |4 | .. | .. |
+----+----+----+----+----+----+
| .. | .. | -  | .. | |  | .. |
+----+----+----+----+----+----+
| .. | .. | +3 | .. | +2 | .. |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| I | D | R | A | T |
+---+---+---+---+---+
| A | # | G | # | I |
+---+---+---+---+---+
| G | R | A | G | N |
+---+---+---+---+---+
| N | # | M | # | P |
+---+---+---+---+---+
| R | E | T | T | A |
+---+---+---+---+---+

Words:
  DIAGRAM
  GRATING
  PATTERN
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  | 2  | 2  |
+----+----+----+----+
| 2  | 4  | 2  | 2  |
+----+----+----+----+
| 32 | 4  | 2  | 2  |
+----+----+----+----+
| 4  | 2  | 1  | 1  |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
