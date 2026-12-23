# paper-reading-notes（論文解説）

論文を1本ずつ、5日間かけてガッツリ読む学習シリーズのリポジトリ。
スペース「論文解説」と対になる保存先で、カテゴリー > 論文 の階層に全文対訳・解説・説明画像をまとめていく。

## フォルダ構成

```
<カテゴリー>/<論文フォルダ>/
  README.md    論文情報（タイトル・著者・arXiv ID・出典・公式リポジトリ）／日程／進捗
  paper.pdf    論文PDF
  fulltext/    章ごとの全文対訳MD（英文全体 → 直訳全体 → 章まとめ）。付録も含む。正本は arXiv HTML
  days/        5日分の解説MD（理解度チェック問題つき。各回の末尾に根拠にした章へのリンク）
  images/      説明画像・図表切り抜き（SVG。GitHubプレビューでそのまま表示できる）
  implementation.md  実装の観点のまとめ（再現要点・公式実装の参照先など）
```

## ルール

- 1論文5日構成：全体 → 背景 → 手法 → 実験 → 限界・総括
- 読書中の本流1本＋ストック1本。緊急枠は日付指定で並行できる
- 数値・数式は原文（arXiv HTML）と照合してから載せる
- 変更を加えたら GitHub とスペースの両方を更新する

## 現在の本棚

- `generative-ai/swe-pruner/` — SWE-Pruner（生成AI、2026-12-23〜12-27、本流・進行中）
- `important/vit/` — ViT（重要、2026-12-18〜12-22、完結）
- `important/mamba/` — Mamba（重要、2026-12-13〜12-17、完結）
- `important/attention-is-all-you-need/` — Attention Is All You Need（重要、2026-12-08〜12-12、完結）
- `generative-ai/skill-state/` — SKILL.state（生成AI、2026-12-03〜12-07、完結）
- `nlp/bert/` — BERT（自然言語、2026-12-05〜12-09、緊急枠・完結）

## 見返し方

- `open_papers.bat` — 本棚ページ（index.html）を開く
- `build_pages.bat` — MDから見返し用HTMLを再生成する（MDが正本、HTMLは生成物）
- 画像はSVG化済みで、GitHubのMarkdownプレビューでも相対パスのまま表示できる
