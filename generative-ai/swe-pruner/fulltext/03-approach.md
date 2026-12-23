# §3 Approach（手法）

## 原文（English）

### 3.1 Overview

We introduce SWE-Pruner, a framework that prunes long code contexts for agents through task-aware, adaptive filtering. As illustrated in Figure 3, SWE-Pruner operates as middleware between coding agents and their environment. When an agent issues file-reading commands (e.g., grep, cat), the raw retrieved context—often thousands of lines—is captured and filtered before reaching the agent. To guide this pruning, the agent generates a Goal Hint describing its current information need (e.g., “Focus on MRO resolution logic”). A lightweight neural skimmer is trained to adaptively selects relevant lines from the raw context, while preserving code structure. Only this pruned context (relevant and low-noise) is returned to the agent.

The framework comprises three core components as introduced in the following sections, respectively. First, the target agent is instructed to provide a goal hint indicating the current information need (Section 3.2). Next, a lightweight neural skimmer is designed to score context tokens and aggregate relevant lines (Section 3.3). Finally, we integrate the skimmer into real agentic systems with minimal modifications (Section 3.4).

### 3.2 Goal Hint Generation

Central to our framework is the Goal Hint—a natural language description of the agent’s current information need. Rather than relying on keyword-based filtering, we instruct the agent to generate goal hints as complete, self-contained questions (e.g., “How is authentication handled?”) that capture the semantic intent of its current reasoning step (detailed prompt in Appendix J). To enable agents to communicate these goal hints to our pruning system, we augment standard file manipulation tools (e.g., cat, grep) with an optional context_focus_question parameter. When provided, this parameter passes the goal hint to the skimmer, which then filters large outputs for query-relevant content. When omitted, the skimmer is bypassed and full outputs are returned, preserving backward compatibility. This lightweight wrapper design (illustrated below) requires minimal modifications to existing agent infrastructures, enabling seamless integration without disrupting established workflows.

```python
# Original tool (unchanged)
def grep(file_path, pattern):
    # ... original grep implementation ...
    return matches

# New tool with pruner
def grep_with_pruner(file_path, pattern, context_focus_question=None):
    # Call original tool
    raw_output = grep(file_path, pattern)
    if context_focus_question:
        # Prune if hint provided
        return prune(raw_output, context_focus_question)
    return raw_output  # Bypass pruner otherwise
```

### 3.3 Lightweight Neural Skimmer

**Model Architecture.**

We formulate context pruning as a reranking problem: Given the agent context $C=\{x_1,x_2,...,x_n\}$ where each $x_i$ represents a token, and a query $q$ representing the agent’s current goal, the model computes a relevance score $s_i$ for each token through a neural scoring function:

$$s_i=\mathcal{F}(q,x_i|C;\theta) \tag{1}$$

where $\mathcal{F}$ represents the scoring function parameterized by $\theta$ that evaluates token $x_i$ in the context of both the query $q$ and the full code context $C$.

To enable line-level pruning decisions, we aggregate token scores to the line level. Let $L=\{l_1,...,l_m\}$ denote the set of lines obtained by splitting $C$, and let $T_j$ denote the set of tokens in line $l_j$. The line-level relevance score $\bar{s}_j$ is computed as the average of its constituent token scores:

$$\bar{s}_j=\frac{1}{|T_j|}\sum_{t\in T_j}s_t \tag{2}$$

This averaging operation ensures that lines are evaluated based on their overall relevance rather than being dominated by a few high-scoring tokens, maintaining the semantic coherence necessary for code comprehension.

We adopt the Qwen3-Reranker-0.6B [76] as our backbone due to its efficiency and pre-trained knowledge of code structures. During inference, a line $l_j$ is retained if its aggregated score $\bar{s}_j$ exceeds a predefined threshold $\tau$. The model processes retrieved chunks in parallel to minimize latency. Given its lightweight architecture of 0.6B parameters, pruning overhead is negligible compared to the token savings for downstream agent LLMs. See Algorithm 1 for detailed inference steps.

**Training Objective.**

We train the pruning model by minimizing the conditional random field negative log likelihood (CRF-NLL) [79]. Unlike mere binary cross entropy, CRF explicitly models transition probabilities between retain/prune states, enabling the model to learn line-level retention decisions while capturing sequential dependencies.

Given the context representation $\mathbf{x}=\mathbf{x}_1,\ldots,\mathbf{x}_n$ and silver labels $\mathbf{y}$, the pruning head minimizes the following loss function:

$$\mathcal{L}_{\text{compress}}=\frac{1}{B}\sum_{i=1}^{B}\frac{\mathcal{L}_{\text{CRF-NLL}}(\mathbf{x}_i,\mathbf{y}_i)}{L_i} \tag{3}$$

where $\mathbf{x}_i$ denotes the learned feature representation for each token; $L_i$ is the sequence-length normalization, which prevents bias toward aggressive pruning in long contexts. We keep the original reranking head in Qwen Reranker [3] to preserve document-level relevance scoring capability. The reranking head minimizes $\mathcal{L}_{\text{rerank}}=\text{MSE}(s_{\text{pred}},s_{\text{ref}})$ between predicted and reference document-level relevance scores in $[0,1]$. The final objective combines both heads with a balancing weight $\lambda$:

$$\mathcal{L}_{\text{total}}=(1-\lambda)\cdot\mathcal{L}_{\text{compress}}+\lambda\cdot\mathcal{L}_{\text{rerank}} \tag{4}$$

More details about the architecture, CRF formulations, and training configurations are provided in Appendix B.

**Constructing Training Data.**

Training the neural skimmer requires data with line-level supervision that preserves both relevance and code structure. Since such dataset is unavailable, we construct a polyglot training corpus following a teacher-student paradigm. We sample code snippets from GitHub[^1], a curated collection of high-quality repositories, and utilize a teacher LLM (Qwen3-Coder-30B-A3B-Instruct [54]) to synthesize task-oriented queries that target specific functional subsets of each snippet. This process produces training quadruplets $(q,C,M,S)$, where $M$ is a binary line-level mask indicating which lines to retain and $S$ is a document-level relevance score.

[^1]: https://huggingface.co/datasets/nick007x/github-code-2025

To ensure generalization across diverse coding scenarios, we design queries based on a taxonomy of nine distinct agentic tasks, such as Code Debugging, Feature Addition, and Code Refactoring, covering common information needs in real-world agentic workflows. We employ an LLM-as-a-Judge filtering mechanism [57, 18] with Qwen3-Next-80B-A3B-Thinking [54] to ensure annotation quality. This rigorous filtering yields a final training corpus of 61,184 high-quality samples with verified line-level annotations. Complete details on task taxonomy, data statistics, and generation configurations are provided in Appendix C.

### 3.4 Integration with Agentic Workflows

The trained skimmer is deployed in real coding agents to accomplish specific tasks. Our framework flexibly adapts to different task scenarios. For multi-turn agent tasks (e.g., SWE-Bench), agents dynamically generate Goal Hints at each round based on their evolving reasoning trace, enabling them to shift focus from high-level navigation to detailed debugging as needed. For single-turn tasks with inherent queries (e.g., code question answering), the task description serves as the initial Goal Hint, though agents can refine it in subsequent retrieval rounds. This flexibility allows agents to seamlessly transition between broad exploration (no pruning) and focused investigation (with pruning) as their information needs evolve.

## 直訳

### 3.1 概要（Overview）

我々は、タスクを意識した適応的フィルタリング（task-aware, adaptive filtering）を通じてエージェント向けの長いコードコンテキストを枝刈りするフレームワークであるSWE-Prunerを導入する。Figure 3に示すように、SWE-Prunerはコーディングエージェントとその環境の間のミドルウェア（middleware）として動作する。エージェントがファイル読み取りコマンド（例：grep、cat）を発行すると、生の取得コンテキスト（raw retrieved context）——しばしば数千行に及ぶ——は、エージェントに届く前に捕捉されフィルタリングされる。この枝刈りを導くため、エージェントは現在の情報ニーズ（information need）を記述するGoal Hint（ゴールヒント）（例：「MRO解決ロジックに注目せよ（Focus on MRO resolution logic）」）を生成する。軽量なニューラル・スキマー（neural skimmer）は、コード構造を保ちながら、生コンテキストから関連行を適応的に選択するよう訓練される。この枝刈り済みコンテキスト（関連性が高く低ノイズ）のみがエージェントに返される。

フレームワークは、以下の節でそれぞれ紹介される3つの中核コンポーネントから構成される。第一に、対象エージェントは現在の情報ニーズを示すゴールヒントを提供するよう指示される（Section 3.2）。次に、軽量なニューラル・スキマーが、コンテキストトークンをスコア付けし関連行を集約するよう設計される（Section 3.3）。最後に、我々は最小限の修正でスキマーを実際のエージェントシステムへ統合する（Section 3.4）。

### 3.2 ゴールヒント生成（Goal Hint Generation）

我々のフレームワークの中心にあるのはGoal Hintである。すなわち、エージェントの現在の情報ニーズの自然言語記述である。キーワードベースのフィルタリング（keyword-based filtering）に頼るのではなく、我々はエージェントに、現在の推論ステップの意味的意図（semantic intent）を捉える完全で自己完結した質問（complete, self-contained questions）（例：「認証はどのように処理されているか？（How is authentication handled?）」）としてゴールヒントを生成するよう指示する（詳細なプロンプトはAppendix J）。エージェントがこれらのゴールヒントを我々の枝刈りシステムへ伝達できるようにするため、我々は標準的なファイル操作ツール（例：cat、grep）に任意の`context_focus_question`パラメータを追加する。提供された場合、このパラメータはゴールヒントをスキマーへ渡し、スキマーは次に大きな出力をクエリ関連内容（query-relevant content）のためにフィルタリングする。省略された場合、スキマーは迂回され、完全な出力が返され、後方互換性（backward compatibility）が保たれる。この軽量なラッパー設計（wrapper design）（以下に示す）は、既存のエージェント基盤への最小限の修正しか必要とせず、確立されたワークフローを乱すことなくシームレスな統合を可能にする。

```python
# Original tool (unchanged)
def grep(file_path, pattern):
    # ... original grep implementation ...
    return matches

# New tool with pruner
def grep_with_pruner(file_path, pattern, context_focus_question=None):
    # Call original tool
    raw_output = grep(file_path, pattern)
    if context_focus_question:
        # Prune if hint provided
        return prune(raw_output, context_focus_question)
    return raw_output  # Bypass pruner otherwise
```

### 3.3 軽量ニューラル・スキマー（Lightweight Neural Skimmer）

**モデルアーキテクチャ（Model Architecture）。**

我々はコンテキスト枝刈りを再ランク付け問題（reranking problem）として定式化する。エージェントコンテキスト $C=\{x_1,x_2,...,x_n\}$（各 $x_i$ はトークンを表す）と、エージェントの現在のゴールを表すクエリ $q$ が与えられたとき、モデルはニューラルスコア付け関数（neural scoring function）を通じて各トークンの関連性スコア（relevance score） $s_i$ を計算する。

$$s_i=\mathcal{F}(q,x_i|C;\theta) \tag{1}$$

ここで $\mathcal{F}$ は、クエリ $q$ と完全なコードコンテキスト $C$ の両方の文脈においてトークン $x_i$ を評価する、$\theta$ でパラメータ化されたスコア付け関数を表す。

行レベルの枝刈り決定を可能にするため、我々はトークンスコアを行レベルへ集約する。$L=\{l_1,...,l_m\}$ を $C$ を分割して得られる行の集合とし、$T_j$ を行 $l_j$ 内のトークンの集合とする。行レベルの関連性スコア $\bar{s}_j$ は、その構成トークンスコアの平均として計算される。

$$\bar{s}_j=\frac{1}{|T_j|}\sum_{t\in T_j}s_t \tag{2}$$

この平均化操作は、行が少数の高スコアトークンに支配されるのではなく全体的な関連性に基づいて評価されることを保証し、コード理解に必要な意味的一貫性（semantic coherence）を維持する。

我々は、その効率性とコード構造に関する事前訓練知識（pre-trained knowledge）のために、Qwen3-Reranker-0.6B [76]をバックボーンとして採用する。推論時、行 $l_j$ は、その集約スコア $\bar{s}_j$ が事前に定義された閾値（threshold） $\tau$ を超えた場合に保持される。モデルは遅延を最小化するために取得チャンク（retrieved chunks）を並列に処理する。0.6Bパラメータという軽量アーキテクチャを考えると、枝刈りのオーバーヘッドは下流のエージェントLLMに対するトークン節約と比較して無視できる。詳細な推論ステップについてはAlgorithm 1を参照せよ。

**訓練目的（Training Objective）。**

我々は、条件付きランダムフィールド負の対数尤度（conditional random field negative log likelihood、CRF-NLL）[79]を最小化することにより枝刈りモデルを訓練する。単なる二値交差エントロピー（binary cross entropy）とは異なり、CRFは保持／枝刈り状態間の遷移確率（transition probabilities）を明示的にモデル化し、モデルが系列依存性（sequential dependencies）を捉えながら行レベルの保持決定を学習できるようにする。

コンテキスト表現 $\mathbf{x}=\mathbf{x}_1,\ldots,\mathbf{x}_n$ とシルバーラベル（silver labels） $\mathbf{y}$ が与えられたとき、枝刈りヘッド（pruning head）は以下の損失関数を最小化する。

$$\mathcal{L}_{\text{compress}}=\frac{1}{B}\sum_{i=1}^{B}\frac{\mathcal{L}_{\text{CRF-NLL}}(\mathbf{x}_i,\mathbf{y}_i)}{L_i} \tag{3}$$

ここで $\mathbf{x}_i$ は各トークンについて学習された特徴表現（feature representation）を表す。$L_i$ は系列長正規化（sequence-length normalization）であり、長いコンテキストにおける攻撃的な枝刈りへのバイアスを防ぐ。我々は、文書レベルの関連性スコア付け能力を保つために、Qwen Reranker [3]の元の再ランク付けヘッド（reranking head）を保持する。再ランク付けヘッドは、$[0,1]$ 内の予測された文書レベル関連性スコアと参照文書レベル関連性スコアの間の $\mathcal{L}_{\text{rerank}}=\text{MSE}(s_{\text{pred}},s_{\text{ref}})$ を最小化する。最終目的は、バランス重み（balancing weight） $\lambda$ を用いて両ヘッドを組み合わせる。

$$\mathcal{L}_{\text{total}}=(1-\lambda)\cdot\mathcal{L}_{\text{compress}}+\lambda\cdot\mathcal{L}_{\text{rerank}} \tag{4}$$

アーキテクチャ、CRFの定式化、訓練設定に関するさらなる詳細はAppendix Bに提供される。

**訓練データの構築（Constructing Training Data）。**

ニューラル・スキマーの訓練には、関連性とコード構造の両方を保つ行レベルの教師信号（line-level supervision）を持つデータが必要である。そのようなデータセットは入手できないため、我々は教師・生徒パラダイム（teacher-student paradigm）に従って多言語（polyglot）の訓練コーパスを構築する。我々は、高品質リポジトリのキュレーションされたコレクションであるGitHub[^1]からコードスニペットをサンプリングし、教師LLM（Qwen3-Coder-30B-A3B-Instruct [54]）を利用して、各スニペットの特定の機能的サブセットを対象とするタスク指向クエリ（task-oriented queries）を合成する。このプロセスは訓練四つ組（training quadruplets） $(q,C,M,S)$ を生成する。ここで $M$ はどの行を保持するかを示す二値の行レベルマスク（binary line-level mask）であり、$S$ は文書レベルの関連性スコアである。

[^1]: https://huggingface.co/datasets/nick007x/github-code-2025

多様なコーディングシナリオにわたる汎化（generalization）を保証するため、我々は、Code Debugging（コードデバッグ）、Feature Addition（機能追加）、Code Refactoring（コードリファクタリング）のような9つの異なるエージェントタスクの分類体系（taxonomy）に基づいてクエリを設計し、実世界のエージェントワークフローにおける一般的な情報ニーズをカバーする。我々は、アノテーション品質を保証するために、Qwen3-Next-80B-A3B-Thinking [54]を用いたLLM-as-a-Judgeフィルタリング機構[57, 18]を採用する。この厳格なフィルタリングは、検証済みの行レベルアノテーションを持つ61,184件の高品質サンプルからなる最終訓練コーパスをもたらす。タスク分類体系、データ統計、生成設定に関する完全な詳細はAppendix Cに提供される。

### 3.4 エージェントワークフローへの統合（Integration with Agentic Workflows）

訓練されたスキマーは、具体的なタスクを達成するために実際のコーディングエージェントに配備される。我々のフレームワークは異なるタスクシナリオに柔軟に適応する。多ターンエージェントタスク（例：SWE-Bench）では、エージェントは進化する推論トレース（reasoning trace）に基づいて各ラウンドで動的にGoal Hintを生成し、必要に応じて高レベルの探索から詳細なデバッグへ焦点を移すことができる。固有のクエリを持つ単一ターンタスク（例：コード質問応答）では、タスク記述が初期Goal Hintとして機能するが、エージェントは後続の取得ラウンドでそれを洗練できる。この柔軟性により、エージェントは情報ニーズの進化に応じて、広範な探索（枝刈りなし）と焦点の合った調査（枝刈りあり）の間をシームレスに遷移できる。

## 章まとめ

- SWE-Prunerはコーディングエージェントと環境の間のミドルウェアとして動作し、grepやcat等の生の取得コンテキスト（しばしば数千行）をエージェントに届く前に捕捉・フィルタリングし、関連性が高く低ノイズな枝刈り済みコンテキストのみを返す。
- Goal Hintはエージェントの現在の情報ニーズの自然言語記述であり、キーワードではなく完全で自己完結した質問として生成される。既存ツールへ任意パラメータ`context_focus_question`を追加する軽量ラッパーで渡され、省略時はスキマーを迂回して後方互換性を保つ。
- ニューラル・スキマーは枝刈りを再ランク付け問題として定式化し、トークン関連性スコア $s_i=\mathcal{F}(q,x_i|C;\theta)$ を行内で平均して行スコア $\bar{s}_j$ とし、閾値 $\tau$ を超えた行を保持する。バックボーンはQwen3-Reranker-0.6Bで、取得チャンクを並列処理する。
- 訓練目的はCRF-NLLによる枝刈り損失（保持／枝刈り状態間の遷移確率と系列依存性をモデル化し、系列長正規化で攻撃的枝刈りへのバイアスを防ぐ）と、文書レベル再ランク付け損失MSEを重み $\lambda$ で組み合わせたものである。
- 訓練データは教師・生徒パラダイムで構築され、GitHubのコードスニペットに対して教師LLM（Qwen3-Coder-30B-A3B-Instruct）が9種のエージェントタスク分類に基づくクエリを合成し、LLM-as-a-Judge（Qwen3-Next-80B-A3B-Thinking）のフィルタリングを経て61,184件の高品質サンプルが得られた。
- 統合面では、多ターンタスクでは各ラウンドでGoal Hintを動的に生成して焦点を移し、単一ターンタスクではタスク記述を初期Goal Hintとして後続ラウンドで洗練でき、広範な探索と焦点の合った調査を切り替えられる。

## 確認メモ

- 数式（1）〜（4）およびインライン数式は、抽出テキストに残っていたLaTeX断片から文脈上明らかな範囲で復元した。式（3）の分母 $L_i$ による正規化の置き方は抽出テキストのLaTeX断片通りに写した。
- コードブロックは抽出テキストではインデントが崩れていたため、Pythonとして自然なインデントに整えた。コード内の文言自体は抽出テキスト通りに写した。抽出テキスト冒頭の「⬇」記号は図示マーカーとみなし省略した。
- Algorithm 1への参照はあるが、アルゴリズム本体は本章の抽出テキストに含まれていなかったため掲載していない。
- 原文「adaptively selects」は抽出テキスト通りに写した（文法的には「adaptively select」が自然だが、原文表記を優先した）。
- GitHubデータセットへの脚注URLは抽出テキスト通りに写した。
