# Attention Is All You Need 全文対訳

論文: Attention Is All You Need（Vaswani et al.、Google Brain / Google Research）
- arXiv: 1706.03762
- 正本: arXiv HTML（1706.03762v7）— 数値・数式・表はHTML原文と照合。Table 3 は paper.pdf とも突き合わせて確定
- 公式リポジトリ: https://github.com/tensorflow/tensor2tensor
- 各ファイルの構成: 章タイトル → 原文（English）→ 直訳 → 章まとめ

## 章ファイル一覧

- [00-abstract.md](00-abstract.md) — Abstract（英独28.4 BLEU、英仏41.8 BLEU、8基のGPUで3.5日間）
- [01-introduction.md](01-introduction.md) — §1 Introduction（RNNの逐次性の限界、Transformerの提案）
- [02-background.md](02-background.md) — §2 Background（CNNベースモデル、自己注意、メモリネットワーク）
- [03-model-architecture.md](03-model-architecture.md) — §3 Model Architecture（3.1 エンコーダ・デコーダ、3.2 注意、3.3 FFN、3.4 埋め込み、3.5 位置エンコーディング、Figure 1・2）
- [04-why-self-attention.md](04-why-self-attention.md) — §4 Why Self-Attention（計算量・逐次演算・最大経路長の比較、Table 1）
- [05-training.md](05-training.md) — §5 Training（5.1 データとバッチ化、5.2 ハードウェアとスケジュール、5.3 Adam、5.4 正則化）
- [06-results.md](06-results.md) — §6 Results（6.1 機械翻訳 Table 2／6.2 モデルのバリエーション Table 3／6.3 英語構成素構文解析 Table 4）
- [07-conclusion.md](07-conclusion.md) — §7 Conclusion（tensor2tensorへのリンク、謝辞を含む）
- [08-appendix-attention-visualizations.md](08-appendix-attention-visualizations.md) — Attention Visualizations（付録。Figure 3・4・5）
- [99-references.md](99-references.md) — References（[1]〜[40]、タイトル中心の一覧）
