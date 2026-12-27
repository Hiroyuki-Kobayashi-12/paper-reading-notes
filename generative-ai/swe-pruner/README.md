# SWE-Pruner: Self-Adaptive Context Pruning for Coding Agents

- 著者: Yuhang Wang, Yuling Shi, Mo Yang, Rongrui Zhang, Shilin He, Heng Lian, Yuting Chen, Siyu Ye, Kai Cai, Xiaodong Gu
- arXiv: 2601.16746（v4、2026-05-07改訂。初版2026-01-23）
- カテゴリー: 生成AI（generative-ai）
- タグ: コーディングエージェント / 文脈圧縮 / Copilot効率化
- プロジェクトページ: https://github.com/Ayanami1314/swe-pruner（arXiv HTML冒頭に明記、2026-12-23に確認）
- 日程: 2026-12-23〜12-27（5日構成、本流）。年末にかかるため、実際の配信日がずれる可能性がある

## 進捗

- Day 1（12-23）全体説明＋全文対訳（19ファイル）＋解説スライド（Marp v3・全42枚） — 完了（days/day1-overview.md、画像: images/day1-overview.svg、スライド: slides/swe-pruner-marp.md）
- Day 2（12-24）問題設定と背景 — 完了（days/day2-problem-background.md、画像: images/day2-problem-background.svg）
- Day 3（12-25）手法の詳細 — 完了（days/day3-method.md、画像: images/day3-method.svg、implementation.md 初版）
- Day 4（12-26）実験の深掘り — 完了（days/day4-experiments.md、画像: images/day4-experiments.svg）
- Day 5（12-27）限界・総括 — 完了（days/day5-limits-conclusion.md、画像: images/day5-limits-conclusion.svg、implementation.md 完成版）。シリーズ完結

## 注意点

- 主張は条件つき：トークン削減23〜54%はエージェント課題（SWE-Bench Verified／SWE-QA）での値で、モデル・リポジトリにより幅がある。単一ターン課題の最大14.84倍圧縮は Long Code QA の8倍制約下の実効圧縮率（Abstract、§5）。
- 実装は Python リポジトリ中心で、多言語対応は今後の課題と著者ら自身が述べている（Limitations）。
- 図表切り抜き画像（fig1〜7、table1〜10）と説明画像はSVG化して収録済み。全文対訳から相対パスで参照する。
