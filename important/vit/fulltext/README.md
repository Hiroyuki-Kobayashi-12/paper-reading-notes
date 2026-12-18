# ViT 全文対訳

論文: An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale（Dosovitskiy et al.）
- arXiv: 2010.11929（v2）
- 正本: arXiv HTML — 数値・数式・表は HTML 原文と照合
- 公式リポジトリ: https://github.com/google-research/vision_transformer
- 各ファイルの構成: 章タイトル → 原文（English）→ 直訳 → 章まとめ

## 章ファイル一覧

- [00-abstract.md](00-abstract.md) — Abstract（CNN依存は不要、パッチ列への純粋なTransformer、転移結果）
- [01-introduction.md](01-introduction.md) — §1 Introduction（NLPの成功とCNN支配、大規模訓練が帰納バイアスに勝つ、最良モデルの精度）
- [02-related-work.md](02-related-work.md) — §2 Related Work（ピクセル注意の2乗コスト、近似の系譜、Cordonnier et al.、iGPT）
- [03-method.md](03-method.md) — §3 Method（パッチ埋め込み、式(1)〜(4)、帰納バイアス、ハイブリッド、高解像度ファインチューニング、Figure 1）
- [04-experiments.md](04-experiments.md) — §4 Experiments（設定、Table 1・2、データ要件、スケーリング、内部検査、自己教師あり、Figure 2〜7）
- [05-conclusion.md](05-conclusion.md) — §5 Conclusion（結論と残された課題、謝辞を含む）
- [06-appendix-a-multihead-self-attention.md](06-appendix-a-multihead-self-attention.md) — Appendix A（マルチヘッド自己注意の定式化、式(5)〜(8)）
- [07-appendix-b-experiment-details.md](07-appendix-b-experiment-details.md) — Appendix B（実験詳細、Table 3・4）
- [08-appendix-c-additional-results.md](08-appendix-c-additional-results.md) — Appendix C（追加結果、Table 5・6）
- [09-appendix-d-additional-analyses.md](09-appendix-d-additional-analyses.md) — Appendix D（追加分析 D.1〜D.10、Table 7〜9、Figure 8〜14）
- [99-references.md](99-references.md) — References（全58件）
