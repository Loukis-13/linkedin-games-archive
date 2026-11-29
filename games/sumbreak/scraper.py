import re
from playwright.sync_api import Page
from games import common as _c


def capture(page: Page, date_str: str, save_html: bool = False):
    page.goto("https://www.linkedin.com/games/sumbreak", wait_until="domcontentloaded")
    page.get_by_text(re.compile(r"Start game|Iniciar jogo")).first.click()
    page.wait_for_selector("div[aria-label='Gameboard']", timeout=15000)

    html = page.content()
    if save_html:
        _c.save_html(date_str, "sumbreak", html)
    return html

