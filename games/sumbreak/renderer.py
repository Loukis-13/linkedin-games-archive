#!/usr/bin/env python3
"""Sumbreak renderer -- print an extracted day's initial board.

The board is a rectangular list of strings: plain numbers ('64') or wildcards
('x2', '+3', etc.). Cells are padded to the widest glyph so rows align in
monospace, then wrapped in ``` fences like the other games.
"""
from games import common as _c

def _header(puz):
    return [
        f"game:      {puz.game}"
        f"number:    {puz.number}"
        f"grid size: {len(puz.grid)}x{len(puz.grid[0])}"
    ]

def render(date_str, fmt):
    puz = _c.load(date_str, "sumbreak")
    if puz is None:
        return [f"(no sumbreak.json for {date_str})"]
    grid = puz["grid"]
    ncol = max(len(str(c)) for row in grid for c in row)
    div = "+" + "+".join(["-"*(ncol+2)] * len(grid[0])) + "+"
    out = [div]
    for row in grid:
        out += ["| " + " | ".join(c.ljust(ncol) for c in row) + " |"]
        out += [div]
    return out
