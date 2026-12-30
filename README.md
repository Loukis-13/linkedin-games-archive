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
## Today's games (2026-12-30)

### pinpoint
```
  1. Breakfast
  2. Club
  3. Cucumber
  4. Ice cream
  5. Grilled cheese

  answer: Words that come before “sandwich”!
```

### crossclimb
```
game      : crossclimb
number    : 974
date      : 2026-12-30
difficulty: None

Ladder (word : clue, top -> bottom):
  gold : The top + bottom rows = A two-word phrase for an award for a job well done; it may be metaphorical or a shiny sticker. Keep in mind: The first word may be at the bottom.
  told : Relayed information to
  toad : Amphibian known for its leathery, bumpy skin
  road : Place for a moving car
  roar : Ferocious sound from the king of the jungle
  soar : Go sky-high
  star : The top + bottom rows = A two-word phrase for an award for a job well done; it may be metaphorical or a shiny sticker. Keep in mind: The first word may be at the bottom.
```

### zip
```
+----+----+----+----+----+----+
| ..    6   ..   ..   ..   .. |
+                             +
| ..   ..    3   ..    2   .. |
+                             +
| ..   ..    1   ..   ..   .. |
+                             +
| ..   ..   ..    4   ..   .. |
+                             +
| ..    8   ..    7   ..   .. |
+                             +
| ..   ..   ..   ..    5   .. |
+---- ---- ---- ---- ---- ----+
```

### tango
```
+---+---+---+---+---+---+
| M | . | . | . | M | . |
+---+---+---+---+---+---+
| . | M | . x . | . | M |
+---+---+---+---+---+---+
| M | . | . | . | S | . |
+---+---+---+---+---+---+
| . | S | . | . | . | M |
+---+---+---+---+---+---+
| S | . | . x . | S | . |
+---+---+---+---+---+---+
| . | M | . | . | . | S |
+---+---+---+---+---+---+
```

### queens
```
🟥🟥🟧🟧🟧🟨🟨
🟥🟩🟧🟧🟧🟩🟨
🟥🟩🟦🟩🟪🟩🟨
🟥🟩🟦🟩🟪🟩🟨
🟨🟩🟩🟩🟩🟩🟨
🟨🟫🟫🟫🟫🟫🟨
🟨🟨🟨🟨🟨🟨🟨
```

### minisudoku
```
┏━━━━━━━━━━━┳━━━━━━━━━━━┓
┃   │   │   ┃   │   │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 1 │ 2 ┃ 3 │ 4 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 3 │   ┃   │ 5 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │ 5 │   ┃   │ 6 │   ┃
┣━━━━━━━━━━━╋━━━━━━━━━━━┫
┃   │ 4 │ 3 ┃ 2 │ 1 │   ┃
┃───┼───┼───┃───┼───┼───┃
┃   │   │   ┃   │   │   ┃
┗━━━━━━━━━━━┻━━━━━━━━━━━┛
```

### patches
```
+----+----+----+----+----+----+----+
| .. | .. | -3 | .. | .. | -4 | .. |
+----+----+----+----+----+----+----+
| .. | -2 | .. | .. | -5 | .. | .. |
+----+----+----+----+----+----+----+
| -2 | .. | .. | -6 | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | .. | .. | .. | .. |
+----+----+----+----+----+----+----+
| .. | .. | .. | |3 | .. | .. | |5 |
+----+----+----+----+----+----+----+
| .. | .. | |5 | .. | .. | |3 | .. |
+----+----+----+----+----+----+----+
| .. | |8 | .. | .. | |3 | .. | .. |
+----+----+----+----+----+----+----+
```

### wend
```
+---+---+---+---+---+
| I | R | R | A | T |
+---+---+---+---+---+
| V | E | E | A | S |
+---+---+---+---+---+
| # | V | V | V | # |
+---+---+---+---+---+
| U | A | L | O | V |
+---+---+---+---+---+
| L | T | # | I | N |
+---+---+---+---+---+

Words:
  VAST
  VAULT
  ARRIVE
  INVOLVE
```

### sumbreak
```
+----+----+----+
| 1  | 1  | 1  |
+----+----+----+
| 1  | 1  | 1  |
+----+----+----+
| +1 | 3  | +2 |
+----+----+----+
```
<!-- DAILY-GAMES-END -->
