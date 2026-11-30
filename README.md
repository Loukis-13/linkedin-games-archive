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
## Today's games (2026-11-30)

### pinpoint
```
  1. Triangle
  2. Claves
  3. Rattle
  4. Cowbell
  5. Snare drum

  answer: Percussion instruments!
```

### crossclimb
```
game      : crossclimb
number    : 944
date      : 2026-11-30
difficulty: None

Ladder (word : clue, top -> bottom):
  boar : The top + bottom rows = A two-word phrase for a pig that isn't domesticated. Keep in mind: The first word may be at the bottom.
  bear : One of three in the story of Goldilocks
  bead : Piece of an abacus or a rosary
  bend : Don't be rigid
  bind : Join, as pages of a book
  wind : Weather that helps fly a kite
  wild : The top + bottom rows = A two-word phrase for a pig that isn't domesticated. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..   ..   ..   ..   ..    3 |
+     ---- ---- ----          +
| .. | ..   ..   ..    1   .. |
+    +     ---- ----          +
| .. | .. |  4   ..   ..   .. |
+    +    +                   +
| .. | .. |  5   ..   ..   .. |
+    +    +---- ----          +
| .. | ..   ..   ..    2   .. |
+    +---- ---- ----          +
| ..   ..   ..   ..   ..    6 |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
| M | S | . | . | . x . |
+---+---+---+---+-x-+---+
| . | S | S | . x . | . |
+---+---+---+---+---+---+
| . | . x . | S | M | . |
+---+-=-+---+---+---+---+
| . x . | . | . | M | S |
+---+---+---+---+---+---+
| . | . | . | . | . | . |
+---+---+---+---+---+---+
```

### queens
```
🟨🟨🟨🟨🟨🟨🟨
🟨🟨🟨🟨🟨🟧🟨
🟨🟨🟥🟨🟨🟧🟨
🟨🟨🟥🟩🟩🟧🟨
🟦🟨🟥🟩🟩🟧🟪
🟦🟫🟥🟩🟩🟧🟪
🟦🟫🟥🟩🟩🟧🟪
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │ 1 │ 2 ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 6 │ 1 ┃   │ 3 │ 4 ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 2 │ 3 ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃ 1 │ 2 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃ 6 │ 1 │   ┃ 3 │ 4 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃ 5 │ 3 │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+
| +12 | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | -12 | .. | .. |
+----+----+----+----+----+----+
| .. | .. | |3 | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | +9 |
+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| L | A | W | E | L |
+---+---+---+---+---+
| # | O | E | Z | T |
+---+---+---+---+---+
| # | N | L | A | T |
+---+---+---+---+---+
| # | L | Y | H | I |
+---+---+---+---+---+
| # | # | # | # | L |
+---+---+---+---+---+

Words:
  LAW
  ONLY
  HAZEL
  LITTLE
```

### sumbreak
```
+---------------+---------------+---------------+---------------+
| 2             | Multiply by 2 | 4             | 8             |
+---------------+---------------+---------------+---------------+
| Multiply by 2 | 2             | 8             | 256           |
+---------------+---------------+---------------+---------------+
| 1             | 4             | 16            | Multiply by 4 |
+---------------+---------------+---------------+---------------+
| 1             | 1             | Multiply by 4 | 8             |
+---------------+---------------+---------------+---------------+
```
<!-- DAILY-GAMES-END -->
