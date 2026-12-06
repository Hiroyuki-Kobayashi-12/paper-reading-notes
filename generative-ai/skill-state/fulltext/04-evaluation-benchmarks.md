# 4 Evaluation Benchmarks（評価ベンチマーク）

## 原文（English）

### 4.1 SkillExecBench (Controlled Diagnostic Testbed)

SkillExecBench isolates execution mechanics from open-ended heuristic search by providing sequential procedural tasks with deterministic ground-truth world transitions:

- **Environment 1 (Warehouse Management):** A discrete physical inventory domain tracking 500 independent shelves. Actions include Store, Ship, Move, and Wait. This environment tests the model's ability to maintain independent, non-overlapping state variables over extended horizons where early observations leave the context window.
- **Environment 2 (Software Repository):** A deeply nested, relational graph of Git branches, commits, Pull Requests, and CI test statuses. Actions include CherryPick, Merge, RunTests, CreateRelease, and Rollback. Features dense dependencies where a single action (e.g., merging a PR) fundamentally alters the state of the target branch and dependent PRs, testing complex structural reasoning over an entangled graph.

### 4.2 Public Interactive Benchmarks

To evaluate SKILL.state on real-world, non-deterministic tasks with complex search, generation, and tool use, we evaluate on two public benchmarks:

- **InterCode CTF (Yang et al., 2023):** A suite of 100 Linux bash Capture-The-Flag challenges spanning reverse engineering, forensics, cryptography, and binary exploitation. Agents execute bash commands in Docker containers and iteratively test hypotheses to discover hidden flags.
- **Sierra $\tau$-Bench (Yao et al., 2024):** A benchmark for tool-agent-user interaction in enterprise customer service (Retail and Airline domains). Agents interact with simulated users, query relational SQLite databases via tool calls, and execute transactional actions (e.g., flight rebooking, refunds) under business policy constraints.

### 4.3 Evaluation Metrics

We evaluate runtimes across three dimensions:

- **Task Accuracy / Success Rate:** In SkillExecBench, accuracy is measured continuously as the ratio of valid, correct actions matching the ground-truth deterministic simulation ($\text{Score}=\frac{\text{Successful Actions}}{\text{Total Actionable Events}}$). In InterCode CTF, success is binary pass@1 (exact match on the binary-verified flag). In $\tau$-Bench, success is scored by the official programmatic evaluator, which verifies that the final database state satisfies user intent without policy violations.
- **Average Prompt Size:** The mean token footprint per LLM invocation.
- **Total Token Cost:** The cumulative token burn across the entire execution horizon.

**Table 1: Warehouse Management Long-Horizon Scaling using Gemini-3-Flash. Baseline runtimes suffer $\mathcal{O}(T^{2})$ context accumulation, whereas SKILL.state maintains a bounded $\mathcal{O}(1)$ prompt footprint (Mean $\pm$ SD across 5 seeds).**

| Horizon ($T$) | Runtime | Score (Accuracy) | Avg Prompt (Tokens) | Total Tokens |
|---|---|---|---|---|
| 10 | Prompt (ReAct) | 0.90 ±0.02 | 3,249 ±94 | 9,438 ±371 |
|  | Memory (Summary) | 1.00 ±0.00 | 3,300 ±123 | 9,972 ±204 |
|  | Stateful (LangGraph) | 1.00 ±0.00 | 3,430 ±42 | 10,337 ±299 |
|  | SKILL.state | 1.00 ±0.00 | 1,775 ±74 | 5,870 ±131 |
| 25 | Prompt (ReAct) | 0.92 ±0.02 | 6,052 ±192 | 42,689 ±2,238 |
|  | Memory (Summary) | 0.99 ±0.00 | 6,357 ±203 | 43,067 ±1,948 |
|  | Stateful (LangGraph) | 1.00 ±0.00 | 5,858 ±301 | 41,238 ±3,196 |
|  | SKILL.state | 1.00 ±0.00 | 1,736 ±49 | 14,714 ±564 |
| 50 | Prompt (ReAct) | 0.88 ±0.04 | 11,931 ±346 | 171,658 ±6,978 |
|  | Memory (Summary) | 0.93 ±0.03 | 7,582 ±283 | 131,455 ±6,841 |
|  | Stateful (LangGraph) | 0.94 ±0.00 | 11,594 ±438 | 170,992 ±7,918 |
|  | SKILL.state | 0.96 ±0.01 | 1,773 ±53 | 30,151 ±1,231 |
| 100 | Prompt (ReAct) | 0.84 ±0.07 | 36,362 ±1,304 | 1,245,413 ±53,241 |
|  | Memory (Summary) | 0.87 ±0.05 | 29,607 ±978 | 1,082,154 ±83,212 |
|  | Stateful (LangGraph) | 0.91 ±0.02 | 31,354 ±831 | 1,062,387 ±53,839 |
|  | SKILL.state | 0.94 ±0.01 | 1,905 ±93 | 65,408 ±5,431 |
| 200 | Prompt (ReAct) | 0.74 ±0.14 | 48,007 ±2,092 | 2,608,755 ±102,415 |
|  | Memory (Summary) | 0.84 ±0.09 | 84,364 ±3,446 | 6,175,509 ±294,089 |
|  | Stateful (LangGraph) | 0.88 ±0.03 | 72,305 ±3,096 | 5,041,164 ±346,925 |
|  | SKILL.state | 0.94 ±0.02 | 1,811 ±184 | 122,384 ±4,522 |

## 直訳

### 4.1 SkillExecBench（管理された診断用テストベッド）

SkillExecBench は、決定論的な正解の世界遷移（deterministic ground-truth world transitions）を伴う逐次的な手続き型タスクを提供することで、実行の仕組み（execution mechanics）をオープンエンドなヒューリスティック探索（open-ended heuristic search）から切り離す。

- **Environment 1（倉庫管理：Warehouse Management）：** 500個の独立した棚を追跡する離散的な物理在庫ドメイン。行動（Actions）には Store、Ship、Move、Wait が含まれる。この環境は、初期の観測がコンテキストウィンドウ（context window）から離脱するような長いホライズンにわたって、独立で重ならない状態変数（state variables）を保持するモデルの能力をテストする。
- **Environment 2（ソフトウェアリポジトリ：Software Repository）：** Git のブランチ、コミット、Pull Requests、CI テストステータスからなる、深くネストした関係グラフ（relational graph）。行動には CherryPick、Merge、RunTests、CreateRelease、Rollback が含まれる。単一の行動（例：PR のマージ）がターゲットブランチとそれに依存する PR 群の状態を根本的に変えてしまう密な依存関係（dense dependencies）を特徴とし、絡み合ったグラフ（entangled graph）に対する複雑な構造的推論をテストする。

### 4.2 公開インタラクティブベンチマーク（Public Interactive Benchmarks）

複雑な探索、生成、ツール利用を伴う実世界の非決定論的タスクで SKILL.state を評価するために、2つの公開ベンチマークで評価を行う。

- **InterCode CTF（Yang et al., 2023）：** リバースエンジニアリング、フォレンジクス、暗号、バイナリ悪用（binary exploitation）にわたる100件の Linux bash Capture-The-Flag チャレンジのスイート。エージェントは Docker コンテナ内で bash コマンドを実行し、隠されたフラグ（flags）を発見するために仮説を反復的にテストする。
- **Sierra $\tau$-Bench（Yao et al., 2024）：** エンタープライズのカスタマーサービス（Retail および Airline ドメイン）におけるツール・エージェント・ユーザー相互作用のためのベンチマーク。エージェントはシミュレートされたユーザーと対話し、ツール呼び出しによってリレーショナルな SQLite データベースを検索し、ビジネスポリシー（business policy）の制約の下でトランザクション的な行動（例：フライトの再予約（flight rebooking）、返金（refunds））を実行する。

### 4.3 評価指標（Evaluation Metrics）

我々はランタイムを3つの観点で評価する。

- **タスク精度／成功率（Task Accuracy / Success Rate）：** SkillExecBench では、精度は正解の決定論的シミュレーションに一致する有効で正しい行動の比率として連続的に測定される（$\text{Score}=\frac{\text{Successful Actions}}{\text{Total Actionable Events}}$）。InterCode CTF では、成功は二値の pass@1（バイナリ検証されたフラグとの完全一致）である。$\tau$-Bench では、成功は公式のプログラム的評価器（official programmatic evaluator）によって採点され、最終的なデータベース状態がポリシー違反なしにユーザーの意図を満たすことを検証する。
- **平均プロンプトサイズ（Average Prompt Size）：** LLM 呼び出し1回あたりの平均トークンフットプリント（mean token footprint）。
- **総トークンコスト（Total Token Cost）：** 実行ホライズン全体にわたる累積トークン消費（cumulative token burn）。

**Table 1：Gemini-3-Flash を用いた倉庫管理の長ホライズンスケーリング。ベースラインのランタイムは $\mathcal{O}(T^{2})$ のコンテキスト蓄積に苦しむのに対し、SKILL.state は有界な $\mathcal{O}(1)$ のプロンプトフットプリントを維持する（5シードにわたる平均 ± SD）。**

![Table 1 切り抜き](../images/table1.png)

（数値は原文の表の通り。上記「原文（English）」の Table 1 を参照）

## 章まとめ

- SkillExecBench は実行の仕組みだけを切り分けて測るための診断用ベンチマークで、Warehouse（500棚、Store/Ship/Move/Wait）と Software Repository（Gitグラフ、密な依存）の2環境からなる。
- 実世界側の評価は InterCode CTF（100件のbash CTF）と Sierra $\tau$-Bench（Retail/Airline、SQLiteとポリシー制約つき）。
- 評価指標は3つ：タスク精度／成功率、平均プロンプトサイズ、総トークンコスト。
- Table 1（Warehouse、Gemini-3-Flash）では、SKILL.state は全ホライズンで精度が同等以上でありながらプロンプトが約1,736〜1,905トークンで平坦。T=100 で総トークン 65,408（Stateful 1,062,387）、T=200 で 122,384・精度0.94（ReAct は 2,608,755・0.74）。
