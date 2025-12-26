# page-screenshot-bot
Playwright を使って Web ページのフルページスクリーンショットを取得する簡単な POC です。

## セットアップ
`scripts/setup.ps1` を実行して venv と Playwright を準備します。

## 実行例
```bash
python automation/poc_screenshot.py example.com
```

- スキーム無しの URL は `https://` を補完します。
- `utm_*` と `fbclid` / `gclid` / `msclkid` は削除して正規化します。
- 出力は `out/001.png` です。
