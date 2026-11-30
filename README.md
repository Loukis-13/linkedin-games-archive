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
## Today's games (2026-11-29)

### zip
```
+----+----+----+----+----+----+----+----+
| ..    3 | ..   .. | ..   ..   ..   .. |
+         +         +                   +
| ..   ..   .. |  2   .. | ..   ..   .. |
+              +         +              +
|  4   ..   ..   .. |  7   .. | ..   .. |
+                   +         +         +
| ..    1 | ..   ..   .. |  9   .. | .. |
+         +              +         +    +
| .. | ..    6 | ..   ..   .. |  8   .. |
+    +         +              +         +
| ..   .. | ..    5 | ..   ..   ..   11 |
+         +         +                   +
| ..   ..   .. | ..   10 | ..   ..   .. |
+              +         +              +
| ..   ..   ..   .. | ..   .. | 12   .. |
+---- ---- ---- ----+---- ----+---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . = . |
+---+---+---+-x-+---+---+
| . | . = . | . | . | . |
+-x-+---+---+---+---+---+
| . | . | . | S | S | M |
+---+---+---+---+---+---+
| M | M | S | . | . | . |
+---+---+---+---+---+-=-+
| . | . | . | . = . | . |
+---+---+-x-+---+---+---+
| . x . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟫⬛⬛⬛⬛⬛⬛⬛⬛
🟫⬛⬜⬜⬜⬜⬜🟦⬛
🟫⬛⬛⬛⬛⬛⬜🟦⬛
🟫🟫🟦🟦🟦⬛⬜🟦⬛
🟪🟫🟪🟪🟦⬛🟦🟦⬛
🟪🟪🟪🟧🟦⬛🟦🟩⬛
🟥🟧🟧🟧🟦🟦🟦🟩🟨
🟥🟧🟥🟨🟩🟩🟩🟩🟨
🟥🟥🟥🟨🟨🟨🟨🟨🟨
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │ 1 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 2 │ 3 │   ┃   │   │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 4 │ 5 │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │ 6 │ 4 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │   │   ┃   │ 5 │ 3 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 6 │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| +4 | .. | .. | .. | +4 | .. | .. |
+----+----+----+----+----+----+----+
| .. | =4 | .. | =4 | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | +4 | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | =  | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | =  | .. | |  | .. |
+----+----+----+----+----+----+----+
| .. | .. | =  | .. | .. | .. | -  |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+---+---+
| X | A | T | I | N | E | T |
+---+---+---+---+---+---+---+
| I | # | N | O | D | # | N |
+---+---+---+---+---+---+---+
| F | # | N | A | M | # | I |
+---+---+---+---+---+---+---+
| O | U | R | # | E | E | U |
+---+---+---+---+---+---+---+
| T | # | N | S | N | # | Q |
+---+---+---+---+---+---+---+
| C | # | E | U | T | # | I |
+---+---+---+---+---+---+---+
| O | N | S | S | A | N | T |
+---+---+---+---+---+---+---+

Words:
  INTEND
  ANTIQUE
  FIXATION
  CONSENSUS
  TOURNAMENT
```

### pinpoint
```
  1. Card
  2. Key
  3. Bill
  4. Skate
  5. Back to the drawing

  answer: Words that come before “board”!
```

### crossclimb
```
game      : crossclimb
number    : 943
date      : 2026-11-29
difficulty: None

Ladder (word : clue, top -> bottom):
  white : The top + bottom rows = A two-word phrase for the title animal in Moby-Dick, now a metaphor for an obsessively pursued goal. Keep in mind: The first word may be at the bottom.
  whine : Complain childishly
  shine : Be bright, like the sun
  shire : Word ending the names of many British counties (and one US state)
  share : Unit of a company's stock
  shale : Sedimentary rock that splits easily into sheets
  whale : The top + bottom rows = A two-word phrase for the title animal in Moby-Dick, now a metaphor for an obsessively pursued goal. Keep in mind: The first word may be at the bottom.
```

### sumbreak
```
+----+----+----+----+
| 1  | 1  | 1  |    |
+----+----+----+----+
| 8  | *4 | 1  | 2  |
+----+----+----+----+
| 16 | 32 | *4 | 1  |
+----+----+----+----+
|    | 32 | 8  | 16 |
+----+----+----+----+
```
<!-- DAILY-GAMES-END -->
