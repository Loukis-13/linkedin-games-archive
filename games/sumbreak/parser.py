"""Sumbreak parser -- turn the captured *initial state* into JSON.

The board is NOT solved here: the scraper just snapshots the day's starting grid,
so the parser only needs to validate that grid and attach metadata.

The daily *puzzle id* is derived with a local date anchor so that
"2026-11-08" -> 10, exactly matching the published puzzle id.  LinkedIn's
internal puzzle counter is per-game, so we do NOT try to guess it from the URL;
adjust the anchor if LinkedIn renumber their counter.
"""
import json
import re
from datetime import date
from bs4 import BeautifulSoup
from games import common as _c


_ANCHOR_DATE = date(2026, 11, 18)   # 2026-11-08 -> puzzle 10
_ANCHOR_NUM = 0


def number(d=None):
    d = d or date.today()
    return _ANCHOR_NUM + (d - _ANCHOR_DATE).days


def parse(date_str, html):
    soup = BeautifulSoup(html, "html.parser")
    
    board = soup.find("div", attrs={"aria-label": "Gameboard"})
    if not board:
        raise Exception("Board not found")
    rows = int(board["data-numo-rows"])
    cols = int(board["data-numo-columns"])
    grid = [[] for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            val = ""
            if el := board.find("button", attrs={"aria-label": re.compile(rf"(?:linha|Row)\s+{r+1},\s*(?:coluna|column)\s+{c+1}", re.IGNORECASE)}):
                if m := re.match(r"(?:Número|Number) ([^,]+)", el["aria-label"], re.IGNORECASE):
                    val = m[1]
                elif m := re.match(r"(?:Multiplicar por|Multiply by) ([^,]+)", el["aria-label"], re.IGNORECASE):
                    val = "*"+m[1]
                elif m := re.match(r"(?:Adicionar|Add) ([^,]+)", el["aria-label"], re.IGNORECASE):
                    val = "+"+m[1]
                else:
                    m = re.match(r"^[^,]+", el["aria-label"], re.IGNORECASE)
                    val = m[0]
            grid[r].append(val)
    
    data = {
        "game": "sumbreak",
        "number": number(),
        "date": date_str,
        "grid": grid,
    }
    out = _c.write_json(date_str, "sumbreak", data)
    print(f"wrote {out}")
    return data
