# An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale

- 著者: Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, Mostafa Dehghani, Matthias Minderer, Georg Heigold, Sylvain Gelly, Jakob Uszkoreit, Neil Houlsby（Google Research, Brain Team）
- arXiv: 2010.11929（v2）
- カテゴリー: 重要（important）
- タグ: コンピュータビジョン / 画像分類 / 事前学習 / Transformer
- 公式リポジトリ: https://github.com/google-research/vision_transformer（2026-12-18 に実在を確認。Abstract 脚注に明記）
- 日程: 2026-12-18〜12-22（5日構成、本流）

## 進捗

- Day 1（12-18）全体説明＋全文対訳＋解説スライド（Marp v3・全44枚） — 完了（days/day1-overview.md、画像: images/day1-overview.svg、スライド: slides/vit-marp.md）
- Day 2（12-19）問題設定と背景 — 完了（days/day2-problem-background.md、画像: images/day2-problem-background.svg）
- Day 3（12-20）手法の詳細 — 完了（days/day3-method.md、画像: images/day3-method.svg、implementation.md 初版）
- Day 4（12-21）実験の深掘り — 完了（days/day4-experiments.md、画像: images/day4-experiments.svg）
- Day 5（12-22）限界・総括 — 完了（days/day5-limits-conclusion.md、画像: images/day5-limits-conclusion.svg、implementation.md 完成版）。シリーズ完結

## 注意点

- 主張は条件つき：小規模データでは帰納バイアスの欠如により ResNet に劣り、大規模事前学習（ImageNet-21k／JFT-300M）で逆転する（§1、§4.3）。
- 事前学習効率の主張には、訓練スケジュール・最適化手法・重み減衰等への依存という留保がある（§4.2）。制御比較は §4.4。
- paper.pdf はバイナリのため別途対応。図表切り抜き画像（fig1〜14、table1〜9）はSVG化して収録済みで、全文対訳から相対パスで参照する。
