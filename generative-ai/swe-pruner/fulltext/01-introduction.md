# §1 Introduction（序論）

## 原文（English）

Large Language Models (LLMs) have rapidly progressed in software engineering tasks, from simple code understanding [7, 33, 69, 20, 72] to interactive agents capable of navigating repositories, running tests, and submitting patches end-to-end [48, 8, 31, 66, 62]. Recent coding agents like Claude Code [2] and Gemini CLI [15] have augmented LLMs with sophisticated toolchains including terminals, editors, and file search, enabling multi-step reasoning over complex codebases.

Despite this progress, a critical bottleneck remains: the accumulation of context length within the constrained window of LLMs. Navigating real-world software repositories confronts agents with a massive “Context Wall.” Although long-context models have emerged [1, 52], blindly ingesting large volumes of code incurs prohibitive inference costs [22] and introduces severe noise, leading to attention dilution and hallucinations [37, 32, 61, 60].

Although context compression techniques offer a potential remedy, existing approaches face critical limitations when applied to coding agents. Prior work on context compression primarily targets natural language [22, 34, 23, 41], leading to severe trade-offs when applied to code [46]: token pruning methods compromise syntactic validity, while abstractive techniques discard character-level information critical for debugging [22, 34]. Beyond structural concerns, these methods are fundamentally misaligned with coding agent requirements—they operate with static compression ratios and task-agnostic criteria (e.g., perplexity), unable to dynamically prioritize context based on the evolving goals of multi-turn agent interactions [75, 67].

To address these limitations, we introduce SWE-Pruner, a self-adaptive pruning framework tailored for coding agents. Our key insight stems from how both programmers and agents navigate large codebases: rather than reading code line by line, they employ goal-driven selective attention that programmers quickly scan to locate relevant sections based on their goals (e.g., “find error handling logic”), while agents use tools like grep or file search to coarsely retrieve targeted code regions including excessive surrounding context. SWE-Pruner refines this process by enabling agents to articulate explicit natural language goals alongside retrieval actions. To capture the dynamic, task-specific objectives of agent workflows, we train a lightweight 0.6B pruning model on 61K synthetic data, enabling adaptive selection conditioned on given goals. By operating at line-level granularity, our approach preserves syntactic and structural integrity while achieving precise compression that distills coarse retrieval results into focused, task-relevant context.

We evaluate SWE-Pruner across multi-turn agent tasks (SWE-Bench Verified [24] and SWE-QA [43]) and single-turn long-context understanding tasks (Long Code Completion [17] and Long Code QA [45]). Across models and benchmarks, SWE-Pruner consistently delivers substantial efficiency gains while maintaining or even improving task performance. Beyond token savings (e.g., 39% reduction on SWE-Bench Verified with Claude Sonnet 4.5, as illustrated in Figure 1), the focused context also improves agent decision quality, reducing interaction rounds by up to 26% through more decisive reasoning and fewer redundant exploratory actions.

In summary, we make the following contributions:

- We propose a novel pruning framework for coding agents that performs task-aware, line-level pruning to alleviate the context wall problem.
- We design a novel architecture with a lightweight backbone of only 0.6B parameters for efficient inference with adaptive, task-dependent pruning.
- Evaluations across various benchmarks demonstrate 23–54% token reduction on agent tasks and up to 14.8× compression on single-turn tasks with minimal performance impact.

## 直訳

大規模言語モデル（LLMs: Large Language Models）はソフトウェアエンジニアリングタスクにおいて急速に進歩してきた。単純なコード理解（code understanding）[7, 33, 69, 20, 72]から、リポジトリを探索し、テストを実行し、パッチをエンドツーエンドで提出できる対話型エージェント（interactive agents）[48, 8, 31, 66, 62]に至るまでである。Claude Code [2]やGemini CLI [15]のような近年のコーディングエージェントは、ターミナル、エディタ、ファイル検索を含む洗練されたツールチェーン（toolchains）でLLMを拡張し、複雑なコードベースに対する多段階推論（multi-step reasoning）を可能にしている。

この進歩にもかかわらず、重大なボトルネックが残っている。すなわち、LLMの制約されたウィンドウ内におけるコンテキスト長の蓄積である。実世界のソフトウェアリポジトリを探索することは、エージェントを巨大な「コンテキストの壁（Context Wall）」に直面させる。長コンテキストモデル（long-context models）が登場してきた[1, 52]とはいえ、大量のコードを盲目的に取り込むことは法外な推論コスト（inference costs）を招き[22]、深刻なノイズを導入して、注意の希釈（attention dilution）と幻覚（hallucinations）につながる[37, 32, 61, 60]。

コンテキスト圧縮技術は潜在的な救済策を提供するものの、既存のアプローチはコーディングエージェントに適用されると重大な限界に直面する。コンテキスト圧縮に関する先行研究は主に自然言語を対象としており[22, 34, 23, 41]、コードに適用すると深刻なトレードオフを招く[46]。すなわち、トークン枝刈り手法（token pruning methods）は構文的妥当性（syntactic validity）を損ない、一方で抽象化手法（abstractive techniques）はデバッグに不可欠な文字レベルの情報（character-level information）を捨ててしまう[22, 34]。構造上の懸念を超えて、これらの手法はコーディングエージェントの要件と根本的に整合していない。それらは静的な圧縮率（static compression ratios）とタスク非依存の基準（task-agnostic criteria）（例：パープレキシティ（perplexity））で動作し、多ターン（multi-turn）のエージェント相互作用において進化するゴールに基づいてコンテキストを動的に優先順位付けすることができない[75, 67]。

これらの限界に対処するため、我々はコーディングエージェント向けに特化した自己適応型枝刈り（self-adaptive pruning）フレームワークであるSWE-Prunerを導入する。我々の鍵となる洞察は、プログラマとエージェントの両方が大規模コードベースを探索する方法に由来する。コードを1行ずつ読むのではなく、彼らはゴール駆動の選択的注意（goal-driven selective attention）を用いる。すなわち、プログラマは自身のゴール（例：「エラー処理ロジックを見つけよ（find error handling logic）」）に基づいて関連セクションを特定するために素早く走査し、一方でエージェントはgrepやファイル検索のようなツールを使って、過剰な周囲コンテキストを含む対象コード領域を粗く取得する。SWE-Prunerは、エージェントが取得アクションと並行して明示的な自然言語ゴールを言語化できるようにすることで、このプロセスを洗練する。エージェントワークフローの動的でタスク固有な目的を捉えるため、我々は61Kの合成データ（synthetic data）で軽量な0.6B枝刈りモデルを訓練し、与えられたゴールに条件付けられた適応的選択（adaptive selection）を可能にする。行レベルの粒度（line-level granularity）で動作することにより、我々のアプローチは構文的・構造的完全性（syntactic and structural integrity）を保ちながら、粗い取得結果を焦点の合ったタスク関連コンテキストへ蒸留する精密な圧縮を達成する。

我々は、多ターンエージェントタスク（SWE-Bench Verified [24]とSWE-QA [43]）と、単一ターンの長コンテキスト理解タスク（Long Code Completion [17]とLong Code QA [45]）にわたってSWE-Prunerを評価する。モデルとベンチマークを通じて、SWE-Prunerはタスク性能を維持し、あるいは改善しさえしながら、一貫して大幅な効率向上をもたらす。トークンの節約（例：Figure 1に示すように、Claude Sonnet 4.5を用いたSWE-Bench Verifiedでの39%削減）を超えて、焦点の合ったコンテキストはエージェントの意思決定の質も改善し、より決定的な推論とより少ない冗長な探索アクションを通じて、相互作用ラウンドを最大26%削減する。

要約すると、我々の貢献は以下の通りである。

- コンテキストの壁の問題を緩和するために、タスクを意識した行レベルの枝刈りを実行する、コーディングエージェント向けの新しい枝刈りフレームワークを提案する。
- 適応的でタスク依存の枝刈りを伴う効率的な推論のために、わずか0.6Bパラメータの軽量バックボーン（backbone）を持つ新しいアーキテクチャを設計する。
- 様々なベンチマークにわたる評価は、エージェントタスクでの23–54%のトークン削減と、性能への影響を最小限に抑えた単一ターンタスクでの最大14.8×圧縮を示す。

## 章まとめ

- LLMはコード理解から、リポジトリ探索・テスト実行・パッチ提出まで行う対話型エージェントへ進歩したが、制約されたウィンドウ内でのコンテキスト長の蓄積という「Context Wall」がボトルネックとして残る。
- 長コンテキストモデルでも、大量コードの盲目的な取り込みは法外な推論コストと深刻なノイズを招き、注意の希釈と幻覚につながる。
- 既存のコンテキスト圧縮は自然言語向けが中心で、トークン枝刈りは構文的妥当性を損ない、抽象化はデバッグに不可欠な文字レベル情報を捨てるうえ、静的な圧縮率とタスク非依存の基準では多ターンで進化するゴールに追随できない。
- SWE-Prunerは、プログラマとエージェントのゴール駆動の選択的注意に着想を得て、エージェントが取得時に自然言語ゴールを言語化し、61K合成データで訓練した0.6Bモデルが行レベルで適応的に選択することで、構文・構造の完全性を保ちながら精密に圧縮する。
- 多ターン（SWE-Bench Verified、SWE-QA）と単一ターン（Long Code Completion、Long Code QA）の評価で、性能を維持・改善しつつ大幅な効率向上を示し、Claude Sonnet 4.5での39%トークン削減に加え相互作用ラウンドも最大26%削減する。

## 確認メモ

- 「14.8×」は抽出テキストでは「14.8×\\times」と崩れていたため、文脈から明らかな範囲で「14.8×」に復元した。Abstractの「14.84×」とは桁数が異なるが、原文テキスト通りにそれぞれ写した。
- Figure 1のキャプションと切り抜き画像はAbstract側（00-abstract.md）に掲載したため、本章では重複掲載していない。本文中のFigure 1への参照のみを保持した。
