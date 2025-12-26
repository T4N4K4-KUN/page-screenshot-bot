from datetime import datetime
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from playwright.sync_api import sync_playwright

TRACKING_PARAMS = {"fbclid", "gclid", "msclkid"}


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


def build_output_path(outdir: Path, index: int, prefix: str) -> Path:
    return outdir / f"{prefix}{index:03}.png"


def build_test_prefix() -> str:
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    return f"test_{Path(__file__).stem}_{timestamp}_"


def main(url_template: str, start: int, end: int, outdir: Path, test_mode: bool):
    outdir.mkdir(parents=True, exist_ok=True)
    prefix = build_test_prefix() if test_mode else ""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(viewport={"width": 1400, "height": 900})
        for index, page_number in enumerate(range(start, end + 1), start=1):
            rendered_url = url_template.format(page=page_number)
            normalized_url = normalize_url(rendered_url)
            page.goto(normalized_url, wait_until="domcontentloaded")
            page.screenshot(
                path=str(build_output_path(outdir, index, prefix)),
                full_page=True,
            )
        browser.close()

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--url-template", required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--outdir", default="out")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()

    if args.start > args.end:
        raise SystemExit("--start must be <= --end")

    main(args.url_template, args.start, args.end, Path(args.outdir), args.test)
