# Mamba: Linear-Time Sequence Modeling with Selective State Spaces

- 著者: Albert Gu, Tri Dao
- arXiv: 2312.00752
- カテゴリー: 重要（important）
- タグ: 自然言語 / 状態空間モデル / 長文脈 / Transformer代替
- 公式リポジトリ: https://github.com/state-spaces/mamba（2026-12-13 に実在を確認。論文 §1 に明記）
- 日程: 2026-12-13〜12-17（5日構成、本流）

## 進捗

- Day 1（12-13）全体説明＋全文対訳＋解説スライド（Marp v3・全45枚） — 完了（days/day1-overview.md、画像: images/day1-overview.png、スライド: slides/mamba-marp.md）
- Day 2（12-14）問題設定と背景 — 完了（days/day2-problem-background.md、画像: images/day2-problem-background.png）
- Day 3（12-15）手法の詳細 — 完了（days/day3-method.md、画像: images/day3-method.png、implementation.md 初版を作成）
- Day 4（12-16）実験の深掘り — 完了（days/day4-experiments.md、画像: images/day4-experiments.png）
- Day 5（12-17）限界・総括 — 完了（days/day5-limits-conclusion.md、画像: images/day5-limits-conclusion.png、implementation.md 完成版）

## 注意点

- arXiv HTML（v2）には図番号の不整合がある（§4.1.1 本文 Figure 5 ↔ キャプション Fig.4 など）。全文対訳では原文通りに転記し、確認メモに記録した。
- Figure 17 のキャプションは arXiv HTML（v2）でも途中で切れている。捏造せずそのまま収録した。
- 評価は最大でも約3B規模で、7B規模以上のスケーリングは未評価（§5）。
