# page-screenshot-bot
Playwright を使って Web ページのフルページスクリーンショットを取得する簡単な POC です。

## セットアップ
`scripts/setup.ps1` を実行して venv と Playwright を準備します。

## 実行例
```bash
python automation/poc_screenshot.py --url-template "https://example.com/?p={page}" --start 1 --end 5
```

```bash
python automation/poc_screenshot.py --url-template "example.com/?p={page}" --start 1 --end 3 --outdir out
```

```bash
python automation/poc_screenshot.py --url-template "https://example.com/?p={page}" --start 1 --end 1 --test
```

- スキーム無しの URL は `https://` を補完します。
- `utm_*` と `fbclid` / `gclid` / `msclkid` は削除して正規化します。
- 出力は `out/001.png` のような 3 桁連番です。
- `--test` を付けると `test_poc_screenshot_YYYYmmddHHMMSS_001.png` の形式で保存します。
