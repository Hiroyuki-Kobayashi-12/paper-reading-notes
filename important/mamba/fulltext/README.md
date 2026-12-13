# Mamba 全文対訳

論文: Mamba: Linear-Time Sequence Modeling with Selective State Spaces（Albert Gu, Tri Dao）
- arXiv: 2312.00752
- 正本: arXiv HTML（2312.00752v2）— 数値・数式・表は HTML 原文と照合
- 公式リポジトリ: https://github.com/state-spaces/mamba
- 各ファイルの構成: 章タイトル → 原文（English）→ 直訳 → 章まとめ

## 章ファイル一覧

- [00-abstract.md](00-abstract.md) — Abstract（選択機構、5倍スループット、Mamba-3B）
- [01-introduction.md](01-introduction.md) — §1 Introduction（Transformer の2乗コスト、SSM の弱点、3要素の提案、Figure 1）
- [02-state-space-models.md](02-state-space-models.md) — §2 State Space Models（離散化、再帰と畳み込み、LTI）
- [03-selective-state-space-models.md](03-selective-state-space-models.md) — §3 Selective State Space Models（選択機構、selective scan、Mamba ブロック、Figure 2・3、Algorithm 1・2）
- [04-empirical-evaluation.md](04-empirical-evaluation.md) — §4 Empirical Evaluation（合成・言語・DNA・音声・速度・アブレーション、Table 1・2、Figure 4〜16）
- [05-discussion.md](05-discussion.md) — §5 Discussion（連続・離散トレードオフ、限界）
- [06-conclusion.md](06-conclusion.md) — §6 Conclusion（謝辞を含む）
- [07-appendix-a-selection-mechanism.md](07-appendix-a-selection-mechanism.md) — Appendix A（選択機構とゲーティング等の関係）
- [08-appendix-b-related-work.md](08-appendix-b-related-work.md) — Appendix B（関連研究）
- [09-appendix-c-mechanics.md](09-appendix-c-mechanics.md) — Appendix C（定理の証明）
- [10-appendix-d-hardware-aware-algorithm.md](10-appendix-d-hardware-aware-algorithm.md) — Appendix D（ハードウェア対応アルゴリズム詳細）
- [11-appendix-e-experimental-details.md](11-appendix-e-experimental-details.md) — Appendix E（実験詳細、Table 3〜7、Figure 17・18）
- [99-references.md](99-references.md) — References（全116件）
