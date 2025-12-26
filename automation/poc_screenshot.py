from pathlib import Path
from playwright.sync_api import sync_playwright

OUT = Path("out")
OUT.mkdir(exist_ok=True)

def main(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1400, "height": 900})
        page.goto(url, wait_until="domcontentloaded")
        page.screenshot(path=str(OUT / "poc.png"), full_page=True)
        browser.close()

if __name__ == "__main__":
    import sys
    main(sys.argv[1])
