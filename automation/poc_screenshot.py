from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from playwright.sync_api import sync_playwright

OUT = Path("out")
OUT.mkdir(exist_ok=True)

TRACKING_PARAMS = {"fbclid", "gclid", "msclkid"}
OUTPUT_NAME = "001.png"


def normalize_url(raw_url: str) -> str:
    candidate = raw_url.strip()
    if "://" not in candidate:
        candidate = f"https://{candidate}"

    parts = urlsplit(candidate)
    filtered = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if not (key.startswith("utm_") or key in TRACKING_PARAMS)
    ]
    return urlunsplit(parts._replace(query=urlencode(filtered, doseq=True)))


def main(url: str):
    normalized_url = normalize_url(url)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1400, "height": 900})
        page.goto(normalized_url, wait_until="domcontentloaded")
        page.screenshot(path=str(OUT / OUTPUT_NAME), full_page=True)
        browser.close()

if __name__ == "__main__":
    import sys
    main(sys.argv[1])
