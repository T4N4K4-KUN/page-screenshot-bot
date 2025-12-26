# コンテキスト
出力は日本語。コード内のログ/エラーメッセージは英語。

## 目的
Playwright を使って Web ページのフルページスクリーンショットを撮る簡単な POC を提供する。

## 仕組み
- `automation/poc_screenshot.py` は `sync_playwright` でヘッドレス Chromium を起動する。
- 固定ビューポート (1400x900) でページを開く。
- `domcontentloaded` を待ってフルページスクリーンショットを取得する。
- 出力は `out/poc.png` に保存される。

## セットアップ
- `scripts/setup.ps1` で venv を作成し、Playwright をインストールしてブラウザをダウンロードする。

## 実行
- `\.\.venv\Scripts\activate`
- `python automation/poc_screenshot.py https://example.com`

## 出力
- `out/poc.png`

## リポジトリ構成
- `automation/`: 自動化スクリプト
- `scripts/`: セットアップ用ヘルパー
- `docs/`: ランブックとセットアップノート
- `out/`: 生成物
