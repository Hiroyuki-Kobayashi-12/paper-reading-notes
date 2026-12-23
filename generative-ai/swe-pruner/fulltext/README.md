# SWE-Pruner 全文対訳

論文: SWE-Pruner: Self-Adaptive Context Pruning for Coding Agents（Wang et al.）
- arXiv: 2601.16746（v4）
- 正本: arXiv HTML — 数値・数式・表は HTML 原文と照合。図表切り抜きは HTML 画像と PDF 切り抜きを併用
- プロジェクトページ: https://github.com/Ayanami1314/swe-pruner
- 各ファイルの構成: 章タイトル → 原文（English）→ 直訳 → 章まとめ

## 章ファイル一覧

- [00-abstract.md](00-abstract.md) — Abstract（Goal Hintと0.6Bスキマー、23〜54%削減、14.84倍圧縮）
- [01-introduction.md](01-introduction.md) — §1 Introduction（文脈の壁、既存圧縮のずれ、貢献3点）
- [02-motivation.md](02-motivation.md) — §2 Motivation（read操作76.1%の実測、Figure 2・3）
- [03-approach.md](03-approach.md) — §3 Approach（Goal Hint、スキマーの定式化・訓練・データ合成、統合）
- [04-experiments.md](04-experiments.md) — §4 Experiments（4ベンチマーク、比較相手、評価指標）
- [05-results.md](05-results.md) — §5 Results（Table 1〜4、ラウンド減少、遅延、Figure 4）
- [06-related-works.md](06-related-works.md) — §6 Related Works（プロンプト圧縮と履歴管理との位置づけ）
- [07-conclusion.md](07-conclusion.md) — §7 Conclusion＋Limitations＋Acknowledgments
- [08-appendix-a-empirical-results-on-glm-model.md](08-appendix-a-empirical-results-on-glm-model.md) — Appendix A（GLM-4.6でもread 67.5%、Figure 5）
- [09-appendix-b-model-architecture-and-inference-details.md](09-appendix-b-model-architecture-and-inference-details.md) — Appendix B（多層特徴融合、CRFヘッド、Algorithm 1、Figure 6）
- [10-appendix-c-training-dataset.md](10-appendix-c-training-dataset.md) — Appendix C（9タスク分類 Table 5、61,184件の合成・濾過）
- [11-appendix-d-experimental-details.md](11-appendix-d-experimental-details.md) — Appendix D（訓練・推論設定、ベンチマークとベースライン詳細、Figure 7）
- [12-appendix-e-agent-rounds-and-token-consumption.md](12-appendix-e-agent-rounds-and-token-consumption.md) — Appendix E（ラウンドとトークンの内訳分析）
- [13-appendix-f-detailed-efficiency-analysis.md](13-appendix-f-detailed-efficiency-analysis.md) — Appendix F（遅延測定 Table 6）
- [14-appendix-g-single-turn-tasks-with-seedcoder.md](14-appendix-g-single-turn-tasks-with-seedcoder.md) — Appendix G（Seed-Coder-8Bでの再現、Table 7）
- [15-appendix-h-syntactic-structure-preservation.md](15-appendix-h-syntactic-structure-preservation.md) — Appendix H（AST正確性 Table 8）
- [16-appendix-i-case-study-on-swe-bench.md](16-appendix-i-case-study-on-swe-bench.md) — Appendix I（django事例2件、Table 9・10）
- [17-appendix-j-prompt-templates.md](17-appendix-j-prompt-templates.md) — Appendix J（プロンプトテンプレート4種）
- [99-references.md](99-references.md) — References（全79件）
