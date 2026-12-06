# 3 SKILL.state（手法）

## 原文（English）

Current LLM agent runtimes execute procedural skills by repeatedly appending reasoning traces, actions, observations, and tool outputs to a growing conversational history. Consequently, the execution state is represented implicitly within natural language and must be reconstructed by the language model at every interaction. As execution horizons increase, both prompt size and the volume of obsolete information grow monotonically, making execution increasingly dependent on interpreting historical text rather than maintaining the current world state.

SKILL.state reformulates procedural skill execution as an explicit state transition process. Instead of representing execution as an append-only conversation, every execution step is defined by:

$$A_{t}=(P,\Sigma_{t},O_{t}), \tag{2}$$

where $P$ is the immutable procedural specification, $\Sigma_{t}$ is the structured execution state at step $t$, and $O_{t}$ is the latest observation received from the environment. The language model never receives previous observations, previous actions, or previous reasoning traces.

Figure 1 illustrates the execution cycle. At each step, the runtime constructs a prompt from $(P,\Sigma_{t},O_{t})$, invokes the language model, deterministically validates the proposed state transition, updates the execution state, executes the selected action, and repeats the process using the updated state.

> Figure 1: Overview of the SKILL.state architecture.（図1：SKILL.state アーキテクチャの概要。図そのものは arXiv HTML 版の Figure 1 を参照）

![Figure 1 切り抜き](../images/fig1.png)

### 3.1 Execution State and Schema Authoring

Unlike conversational runtimes, SKILL.state treats execution state as a first-class runtime abstraction. The state contains only information required for future execution and is represented using a structured schema defined for the domain. Schemas are authored once per domain rather than per task; for example, across all 100 diverse challenge instances in the InterCode CTF benchmark, the agent reuses a single static 5-field schema (discovered_flags, tested_hypotheses, active_files, working_dir, cmd_summary).

### 3.2 Reasoning and State Transitions

Reasoning is used strictly as an intermediate computation for producing state transitions and selecting the next action. Given the current execution context $(P,\Sigma_{t},O_{t})$, the language model generates:

$$(R_{t},\Delta\Sigma_{t},a_{t}), \tag{3}$$

where $R_{t}$ denotes the multi-step Chain-of-Thought reasoning trace, $\Delta\Sigma_{t}$ is a structured state update (a JSON dictionary of key mutations and deletions), and $a_{t}$ is the action to execute.

Crucially, within-step multi-step reasoning is fully intact during generation to support complex deductive planning. However, once the state transition has been validated and applied, the reasoning trace $R_{t}$ is discarded permanently and never appears in subsequent prompts. The execution state is updated according to:

$$\Sigma_{t+1}=\Sigma_{t}\oplus\Delta\Sigma_{t}, \tag{4}$$

where $\oplus$ denotes the runtime's dictionary merge operator with null-deletion semantics. This model projects transient reasoning into persistent structured state, allowing only information required for future execution to survive across interactions.

**Algorithm 1: SKILL.state Runtime**

```
1: Procedural specification P, initial state Σ_0
2: for t = 0, …, T do
3:   Receive latest observation O_t
4:   Construct prompt (P, Σ_t, O_t)
5:   Generate (R_t, ΔΣ_t, a_t) using the LLM
6:   Validate ΔΣ_t
7:   Σ_{t+1} ← Σ_t ⊕ ΔΣ_t
8:   Execute a_t
9: end for
```

Algorithm 1 summarizes the execution process.

### 3.3 Complexity Analysis

Let $T$ denote the execution horizon. For conversational runtimes, prompt length grows with the accumulated interaction history, $|C_{t}|=\mathcal{O}(t)$, leading to cumulative token complexity:

$$\sum_{t=1}^{T}|C_{t}|=\mathcal{O}(T^{2}). \tag{5}$$

In contrast, SKILL.state maintains only the procedural specification, structured execution state, and latest observation:

$$|P_{t}|=\mathcal{O}(|P|+|\Sigma|+|O|), \tag{6}$$

which is asymptotically bounded and independent of the number of previously executed turns $t$. Consequently, cumulative prompt complexity grows strictly linearly with the execution horizon:

$$\sum_{t=1}^{T}|P_{t}|=\mathcal{O}(T). \tag{7}$$

The resulting runtime shifts execution from reconstructing history toward maintaining an explicit, validated representation of the current execution state.

## 直訳

現在の LLM エージェント実行環境は、推論トレース、行動、観測、ツール出力を、増え続ける会話履歴へ繰り返し追記することで手続き型スキルを実行する。その結果、実行状態は自然言語の中に暗黙的に表現され、言語モデルが相互作用のたびに再構成しなければならない。実行ホライズンが長くなるにつれて、プロンプトサイズと陳腐化した情報の量はともに単調に増大し、実行は現在の世界状態（current world state）を保持することよりも、歴史的なテキストを解釈することにますます依存するようになる。

SKILL.state は、手続き型スキルの実行を明示的な状態遷移プロセス（explicit state transition process）として再定式化する。実行を追記専用（append-only）の会話として表現する代わりに、各実行ステップは次で定義される：

$$A_{t}=(P,\Sigma_{t},O_{t}), \tag{2}$$

ここで $P$ は不変の手続き仕様（immutable procedural specification）、$\Sigma_{t}$ はステップ $t$ における構造化された実行状態（structured execution state）、$O_{t}$ は環境から受け取った最新の観測（latest observation）である。言語モデルは、過去の観測、過去の行動、過去の推論トレースを決して受け取らない。

Figure 1 は実行サイクル（execution cycle）を示す。各ステップにおいて、ランタイムは $(P,\Sigma_{t},O_{t})$ からプロンプトを構成し、言語モデルを呼び出し、提案された状態遷移を決定論的に検証（deterministically validates）し、実行状態を更新し、選択された行動を実行し、更新された状態を用いてこのプロセスを繰り返す。

### 3.1 実行状態とスキーマ作成（Execution State and Schema Authoring）

会話型ランタイムとは異なり、SKILL.state は実行状態を第一級のランタイム抽象（first-class runtime abstraction）として扱う。状態には将来の実行に必要な情報のみが含まれ、そのドメインに対して定義された構造化スキーマ（structured schema）を用いて表現される。スキーマはタスクごとではなくドメインごとに一度だけ作成（authored）される。例えば、InterCode CTF ベンチマークの多様な100件すべてのチャレンジインスタンスにわたって、エージェントは単一の静的な5フィールドのスキーマ（discovered_flags, tested_hypotheses, active_files, working_dir, cmd_summary）を再利用する。

### 3.2 推論と状態遷移（Reasoning and State Transitions）

推論は、状態遷移を生成し次の行動を選択するための中間計算（intermediate computation）として、厳密にその目的でのみ使われる。現在の実行コンテキスト $(P,\Sigma_{t},O_{t})$ が与えられたとき、言語モデルは次を生成する：

$$(R_{t},\Delta\Sigma_{t},a_{t}), \tag{3}$$

ここで $R_{t}$ は複数ステップの Chain-of-Thought 推論トレース（multi-step Chain-of-Thought reasoning trace）、$\Delta\Sigma_{t}$ は構造化された状態更新（キーの変更と削除からなる JSON 辞書（JSON dictionary））、$a_{t}$ は実行すべき行動（action）を表す。

決定的に重要なのは、複雑な演繹的計画（deductive planning）を支えるために、ステップ内の複数ステップ推論は生成中は完全に保持される（fully intact）ことである。しかし、状態遷移が検証され適用されると、推論トレース $R_{t}$ は永久に破棄され、その後のプロンプトには決して現れない。実行状態は次に従って更新される：

$$\Sigma_{t+1}=\Sigma_{t}\oplus\Delta\Sigma_{t}, \tag{4}$$

ここで $\oplus$ は、null による削除のセマンティクス（null-deletion semantics）を持つランタイムの辞書マージ演算子（dictionary merge operator）を表す。このモデルは、一過性の推論（transient reasoning）を永続的な構造化状態（persistent structured state）へ射影（projects）し、将来の実行に必要な情報のみが相互作用を越えて生き残ることを可能にする。

**Algorithm 1：SKILL.state ランタイム**

```
1: 手続き仕様 P、初期状態 Σ_0
2: for t = 0, …, T do
3:   最新の観測 O_t を受け取る
4:   プロンプト (P, Σ_t, O_t) を構成する
5:   LLM を用いて (R_t, ΔΣ_t, a_t) を生成する
6:   ΔΣ_t を検証する
7:   Σ_{t+1} ← Σ_t ⊕ ΔΣ_t
8:   a_t を実行する
9: end for
```

Algorithm 1 は実行プロセスを要約したものである。

### 3.3 計算量解析（Complexity Analysis）

$T$ を実行ホライズン（execution horizon）とする。会話型ランタイムでは、プロンプト長は蓄積された相互作用履歴とともに増大し、$|C_{t}|=\mathcal{O}(t)$ となり、次の累積トークン計算量（cumulative token complexity）を導く：

$$\sum_{t=1}^{T}|C_{t}|=\mathcal{O}(T^{2}). \tag{5}$$

これに対して SKILL.state は、手続き仕様、構造化された実行状態、最新の観測のみを保持する：

$$|P_{t}|=\mathcal{O}(|P|+|\Sigma|+|O|), \tag{6}$$

これは漸近的に有界（asymptotically bounded）であり、過去に実行されたターン数 $t$ には依存しない。その結果、累積プロンプト計算量は実行ホライズンに対して厳密に線形（strictly linearly）に増大する：

$$\sum_{t=1}^{T}|P_{t}|=\mathcal{O}(T). \tag{7}$$

こうして得られるランタイムは、実行を「履歴の再構成」から「現在の実行状態の明示的で検証済みの表現の保持」へと移行させる。

## 章まとめ

- 手法の核は、各ステップの入力を $A_t=(P,\Sigma_t,O_t)$ に限定し、過去の観測・行動・推論トレースをモデルに渡さないこと。
- 状態はドメインごとに一度だけ作る構造化スキーマで表現され、将来の実行に必要な情報のみを含む。例：InterCode CTF では100件すべてで単一の静的5フィールドスキーマを再利用。
- モデルは $(R_t,\Delta\Sigma_t,a_t)$ を生成し、検証が通れば $\Sigma_{t+1}=\Sigma_t\oplus\Delta\Sigma_t$（辞書マージ＋null削除）で状態を更新する。推論トレース $R_t$ はステップ内では完全に使われるが、適用後は永久に破棄される。
- 計算量は、会話型の累積 $\mathcal{O}(T^2)$ に対して、プロンプト $\mathcal{O}(1)$・累積 $\mathcal{O}(T)$。
