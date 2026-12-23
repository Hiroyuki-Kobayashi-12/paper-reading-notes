# 要旨（Abstract）

## 原文（English）

LLM agents have demonstrated remarkable capabilities in software development, but their performance is hampered by long interaction contexts, which incur high API costs and latency.

While various context compression approaches such as LongLLMLingua have emerged to tackle this challenge, they typically rely on fixed metrics such as PPL, ignoring the task-specific nature of code understanding. As a result, they frequently disrupt syntactic and logical structure and fail to retain critical implementation details.

In this paper, we propose SWE-Pruner, a self-adaptive context pruning framework tailored for coding agents. Drawing inspiration from how human programmers “selectively skim” source code during development and debugging, SWE-Pruner performs task-aware adaptive pruning for long contexts. Given the current task, the agent formulates an explicit goal (e.g., “focus on error handling”) as a hint to guide the pruning targets. A lightweight neural skimmer (0.6B parameters) is trained to dynamically select relevant lines from the surrounding context given the goal.

Evaluations across four benchmarks and multiple models validate SWE-Pruner’s effectiveness in various scenarios, achieving 23-54% token reduction on agent tasks like SWE-Bench Verified while even improving success rates, and up to 14.84× compression on single-turn tasks like LongCodeQA with minimal performance impact.

*Equal Contribution. Corresponding author: xiaodong.gu@sjtu.edu.cn*

Figure 1: Efficiency analysis on SWE-Bench Verified. SWE-Pruner (orange) achieves substantial reductions on Token Cost and Agent Rounds for the base Mini SWE Agent (gray) for both Claude Sonnet 4.5 and GLM 4.6.

![Figure 1 切り抜き](../images/fig1.png)

## 直訳

LLMエージェントはソフトウェア開発において目覚ましい能力を示してきたが、その性能は長い相互作用コンテキスト（interaction contexts）によって妨げられており、それは高いAPIコストと遅延（latency）を招く。

LongLLMLinguaのような様々なコンテキスト圧縮（context compression）アプローチがこの課題に取り組むために登場してきた一方で、それらは典型的にはPPLのような固定された指標（fixed metrics）に依存しており、コード理解のタスク固有な性質（task-specific nature）を無視している。その結果、それらは頻繁に構文的・論理的構造（syntactic and logical structure）を破壊し、重要な実装の詳細（critical implementation details）を保持することに失敗する。

本論文では、コーディングエージェント向けに特化した自己適応型コンテキスト枝刈り（self-adaptive context pruning）フレームワークであるSWE-Prunerを提案する。人間のプログラマが開発とデバッグの最中にソースコードを「選択的に流し読み（selectively skim）」する方法から着想を得て、SWE-Prunerは長いコンテキストに対してタスクを意識した適応的な枝刈り（task-aware adaptive pruning）を実行する。現在のタスクが与えられると、エージェントは明示的なゴール（goal）（例：「エラー処理に注目せよ（focus on error handling）」）を、枝刈りの対象を導くヒント（hint）として定式化する。軽量なニューラル・スキマー（neural skimmer、0.6Bパラメータ）は、ゴールが与えられたときに周囲のコンテキストから関連する行を動的に選択するよう訓練される。

4つのベンチマークと複数のモデルにわたる評価は、様々なシナリオにおけるSWE-Prunerの有効性を検証しており、SWE-Bench Verifiedのようなエージェントタスクでは成功率を改善しさえしながら23-54%のトークン削減を達成し、LongCodeQAのような単一ターン（single-turn）タスクでは性能への影響を最小限に抑えながら最大14.84×の圧縮を達成する。

*同等貢献（Equal Contribution）。責任著者（Corresponding author）: xiaodong.gu@sjtu.edu.cn*

Figure 1: SWE-Bench Verifiedにおける効率分析。SWE-Pruner（オレンジ）は、Claude Sonnet 4.5とGLM 4.6の両方について、ベースのMini SWE Agent（グレー）に対してToken Cost（トークンコスト）とAgent Rounds（エージェントのラウンド数）の大幅な削減を達成する。

![Figure 1 切り抜き](../images/fig1.png)

## 章まとめ

- LLMエージェントは長い相互作用コンテキストにより、高いAPIコストと遅延に性能を妨げられている。
- LongLLMLingua等の既存のコンテキスト圧縮はPPLのような固定指標に依存し、コード理解のタスク固有性を無視するため、構文・論理構造を壊し重要な実装詳細を失いがちである。
- SWE-Prunerは、人間のプログラマの「選択的な流し読み」に着想を得た、コーディングエージェント向けの自己適応型コンテキスト枝刈りフレームワークである。
- エージェントが明示的なゴールをヒントとして定式化し、0.6Bパラメータの軽量なニューラル・スキマーがゴールに応じて関連行を動的に選択する。
- 4ベンチマーク・複数モデルでの評価で、SWE-Bench Verified等のエージェントタスクでは成功率を改善しつつ23-54%のトークン削減、LongCodeQA等の単一ターンタスクでは性能影響を最小限に最大14.84×圧縮を達成したと主張する。

## 確認メモ

- 抽出テキストでは Figure 1 のキャプション前に「(a)」「(b)」のみが残っており、サブフィギュアのラベル以外の本文はないため、そのまま省略した。
- 「14.84×」は抽出テキストでは「14.84×\\times」と崩れていたため、文脈から明らかな範囲で「14.84×」に復元した。
- 脚注（Equal Contribution／Corresponding author）は抽出テキストの表記を整えて掲載した。
