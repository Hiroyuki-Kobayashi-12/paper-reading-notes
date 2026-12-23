# Attention Is All You Need

- 著者: Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin (Google Brain / Google Research / University of Toronto)
- arXiv: 1706.03762
- カテゴリー: 重要（important）
- タグ: Transformer / 注意機構 / 機械翻訳
- 公式リポジトリ: https://github.com/tensorflow/tensor2tensor（2026-12-08 に実在を確認。公開・アーカイブ済み。後継は Trax）
- 日程: 2026-12-08〜12-12（5日構成、本流）

## 進捗

- Day 1（12-08）全体説明＋全文対訳＋解説スライド（Marp v3、全44枚） — 完了（days/day1-overview.md、画像: images/day1-overview.svg、スライド: slides/attention-marp.md）
- Day 2（12-09）問題設定と背景 — 完了（days/day2-problem-background.md、画像: images/day2-problem-background.svg）
- Day 3（12-10）手法の詳細 — 完了（days/day3-method.md、画像: images/day3-method.svg、implementation.md 初版を作成）
- Day 4（12-11）実験の深掘り — 完了（days/day4-experiments.md、画像: images/day4-experiments.svg）
- Day 5（12-12）バリエーション分析・限界・総括 — 完了（days/day5-variation-limits.md、画像: images/day5-variation-limits.svg、implementation.md 完成版へ更新）

## 注意点

- 英仏 BLEU は Abstract・Table 2 では 41.8 だが、§6.1 の本文では 41.0 と述べられている。原論文自体の表記ゆれとして記録し、Day 4 で確認済み（原論文の表記ゆれとして記録）。
- 本論文には BERT の §5 のような「エラー分析」の章はない。Day 5 は Table 3 のバリエーション分析と §4 の比較、付録の注意可視化を材料に限界・総括を行う。
