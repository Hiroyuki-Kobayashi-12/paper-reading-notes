# §2 Motivation（動機）

## 原文（English）

Figure 2: Token cost distribution over different tool calls for Mini-SWE-Agent on SWE-Bench Verified with Claude Sonnet 4.5. Read operations dominate token consumption at 76.1%, motivating the need for context pruning mechanisms.

![Figure 2 切り抜き](../images/fig2.svg)

Figure 3: Overview of SWE-Pruner. Left: The Interaction Workflow demonstrates how SWE-Pruner functions as a middleware between the Coding Agent and the Environment. It intercepts the Raw Context from file operations and delivers a Pruned Context to the agent. Right: The Pruning Pipeline details the internal mechanism. Based on a specific goal hint from the coding agent, the neural skimmer processes the raw context through line-level scoring and adaptive selection to deliver the pruned context.

![Figure 3 切り抜き](../images/fig3.svg)

In practice, coding agents spend an excessive amount of their token budget on repeatedly exploring the codebase [40, 66]. To quantify this, we perform a preliminary analysis of the trajectories by a Mini SWE Agent [68]. The agent is instantiated with Claude Sonnet 4.5 on SWE-Bench Verified. We extract action types from the trajectories and categorize them into three types: 1) read, which denotes file and directory inspection operations such as cat, grep, and head; 2) execute, which means running programs or scripts for testing, and 3) edit, representing in-place modifications. We count the total tokens consumed in each agent round. As shown in Figure 2, read-type operations consume an overwhelming 76.1% of total tokens, significantly exceeding execute (12.1%) and edit (11.8%) operations combined. This issue is further exacerbated in multi-round agent interactions, where code retrieved in earlier rounds persists in the context and accumulates as the interaction progresses. Similar patterns are observed with other backbone models like GLM-4.6 (Appendix A).

This empirical pattern reveals a critical opportunity for context optimization. When navigating unfamiliar codebases, agents must extensively explore through coarse-grained file operations that stream entire files or blocks into the context. While this exploratory strategy is necessary for understanding the codebase structure, it causes substantial token costs and introduces redundant content that accumulates across rounds. Addressing this challenge requires a context pruning mechanism that is context-aware (capable of identifying relevant information based on the agent’s current goal) and lightweight enough to avoid introducing additional latency. These observations strongly motivate SWE-Pruner, an lightweight pruning framework that enables more efficient token allocation throughout the problem-solving trajectory.

## 直訳

Figure 2: Claude Sonnet 4.5を用いたSWE-Bench VerifiedにおけるMini-SWE-Agentの、異なるツール呼び出しにわたるトークンコスト分布。読み取り操作（read operations）がトークン消費の76.1%を占めて支配的であり、コンテキスト枝刈り機構（context pruning mechanisms）の必要性を動機付けている。

![Figure 2 切り抜き](../images/fig2.svg)

Figure 3: SWE-Prunerの概要。左：Interaction Workflow（相互作用ワークフロー）は、SWE-PrunerがCoding Agent（コーディングエージェント）とEnvironment（環境）の間のミドルウェア（middleware）としてどのように機能するかを示す。それはファイル操作からのRaw Context（生コンテキスト）を傍受し、Pruned Context（枝刈り済みコンテキスト）をエージェントに届ける。右：Pruning Pipeline（枝刈りパイプライン）は内部機構を詳述する。コーディングエージェントからの具体的なゴールヒント（goal hint）に基づいて、ニューラル・スキマー（neural skimmer）は行レベルのスコア付け（line-level scoring）と適応的選択（adaptive selection）を通じて生コンテキストを処理し、枝刈り済みコンテキストを届ける。

![Figure 3 切り抜き](../images/fig3.svg)

実際には、コーディングエージェントはコードベースを繰り返し探索することに、トークン予算の過剰な量を費やしている[40, 66]。これを定量化するため、我々はMini SWE Agent [68]による軌跡（trajectories）の予備的分析を実行する。エージェントはSWE-Bench Verified上でClaude Sonnet 4.5を用いてインスタンス化される。我々は軌跡からアクションタイプを抽出し、それらを3つのタイプに分類する。1) read（読み取り）：cat、grep、headのようなファイルとディレクトリの検査操作を表す。2) execute（実行）：テストのためにプログラムやスクリプトを実行することを意味する。3) edit（編集）：その場での修正（in-place modifications）を表す。我々は各エージェントラウンドで消費された総トークンを数える。Figure 2に示すように、readタイプの操作は総トークンの圧倒的な76.1%を消費し、execute（12.1%）とedit（11.8%）の操作を合わせたものを大幅に上回る。この問題は、複数ラウンドのエージェント相互作用においてさらに悪化する。そこでは、初期のラウンドで取得されたコードがコンテキスト内に残り続け、相互作用が進むにつれて蓄積する。GLM-4.6のような他のバックボーンモデルでも同様のパターンが観察される（Appendix A）。

この経験的パターンは、コンテキスト最適化（context optimization）のための重大な機会を明らかにする。馴染みのないコードベースを探索するとき、エージェントはファイル全体やブロックをコンテキストへ流し込む粗粒度のファイル操作（coarse-grained file operations）を通じて広範囲に探索しなければならない。この探索戦略はコードベース構造を理解するために必要である一方で、大幅なトークンコストを引き起こし、ラウンドをまたいで蓄積する冗長な内容を導入する。この課題に対処するには、コンテキストを意識し（context-aware）（エージェントの現在のゴールに基づいて関連情報を特定できる）、追加の遅延を導入しない程度に十分軽量な、コンテキスト枝刈り機構が必要である。これらの観察は、問題解決の軌跡全体を通じてより効率的なトークン配分（token allocation）を可能にする軽量な枝刈りフレームワークであるSWE-Prunerを強く動機付ける。

## 章まとめ

- Mini SWE Agent（Claude Sonnet 4.5、SWE-Bench Verified）の軌跡分析では、read操作が総トークンの76.1%を消費し、execute（12.1%）とedit（11.8%）の合計を大幅に上回る。
- 初期ラウンドで取得したコードがコンテキストに残り続けて蓄積するため、複数ラウンドの相互作用ではこの問題がさらに悪化する。GLM-4.6でも同様のパターンが観察される。
- 粗粒度のファイル操作による広範な探索はコードベース理解に必要だが、大幅なトークンコストと冗長な内容の蓄積を招く。
- 求められるのは、エージェントの現在のゴールに基づいて関連情報を特定できるコンテキスト意識型で、追加遅延を生まない軽量な枝刈り機構であり、これがSWE-Prunerの動機である。
- Figure 3の概要では、SWE-Prunerはコーディングエージェントと環境の間のミドルウェアとして生コンテキストを傍受し、ゴールヒントに基づく行レベルスコア付けと適応的選択で枝刈り済みコンテキストを届ける。

## 確認メモ

- 抽出テキストでは Figure 2・Figure 3 のキャプションが章冒頭（本文より前）に置かれていたため、その順序のまま掲載した。
- 原文最終文の「an lightweight」は抽出テキスト通りに写した（文法的には「a lightweight」が自然だが、原文表記を優先した）。
