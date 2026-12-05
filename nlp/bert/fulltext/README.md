# BERT 全文対訳

論文: BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding（Devlin et al.、Google AI Language）
- arXiv: 1810.04805
- 正本: arXiv HTML（1810.04805v2）— 数値・数式・表はHTML原文と照合
- 公式リポジトリ: https://github.com/google-research/bert
- 各ファイルの構成: 章タイトル → 原文（English）→ 直訳 → 章まとめ

## 章ファイル一覧

- [00-abstract.md](00-abstract.md) — Abstract（GLUE 80.5、SQuAD v1.1 F1 93.2 など主要結果）
- [01-introduction.md](01-introduction.md) — §1 Introduction（単方向性の限界、MLMとNSPの提案、貢献3点）
- [02-related-work.md](02-related-work.md) — §2 Related Work（2.1 特徴量ベース／2.2 ファインチューニング／2.3 教師あり転移、Figure 1）
- [03-bert.md](03-bert.md) — §3 BERT（アーキテクチャ、入力表現、3.1 MLM／NSP、事前学習データ、3.2 ファインチューニング）
- [04-experiments.md](04-experiments.md) — §4 Experiments（4.1 GLUE Table 1／4.2 SQuAD v1.1 Table 2／4.3 SQuAD v2.0 Table 3／4.4 SWAG Table 4）
- [05-ablation-studies.md](05-ablation-studies.md) — §5 Ablation Studies（5.1 事前学習タスク Table 5／5.2 モデルサイズ Table 6／5.3 特徴量ベース Table 7）
- [06-conclusion.md](06-conclusion.md) — §6 Conclusion
- [07-appendix-a-additional-details.md](07-appendix-a-additional-details.md) — Appendix A（A.1 タスク例／A.2 事前学習手続き／A.3 ファインチューニング手続き／A.4 ELMo・GPTとの比較／A.5 タスク別図解、Figure 3・4）
- [08-appendix-b-experimental-setup.md](08-appendix-b-experimental-setup.md) — Appendix B（B.1 GLUE 9データセットの説明）
- [09-appendix-c-additional-ablations.md](09-appendix-c-additional-ablations.md) — Appendix C（C.1 訓練ステップ数 Figure 5／C.2 マスキング手続き Table 8）
- [99-references.md](99-references.md) — References（タイトル中心の一覧）
