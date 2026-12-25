import unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def run(page):
    page.goto((ROOT / "index.html").as_uri())
    page.fill('#v','42'); page.click('#a')
    return page.inner_text('#out')


class AppTest(unittest.TestCase):
    def test_app(self):
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 700, "height": 600})
            text = run(page)
            self.assertTrue('26.10' in text)
            page.screenshot(path=str(ROOT / "results" / "output-screenshot.png"), full_page=True)
            browser.close()


if __name__ == "__main__":
    unittest.main()
