# Abstract（要旨）

## 原文（English）

Large Language Models (LLMs) increasingly act as autonomous agents executing complex, long-running procedural skills. Existing agent runtimes maintain execution by continually appending observations, actions, and intermediate reasoning traces to an ever-growing conversation history, causing latency degradation and context-poisoning failures over long horizons. We present SKILL.state, a runtime architecture that replaces append-only conversational history with an explicit, mutable execution state. At each execution step, the model receives only the immutable skill specification, the current structured execution state, and the latest observation. Intermediate reasoning is discarded immediately after producing a validated state update, preventing prompt growth with execution history. Across diverse datasets, models, and execution environments, SKILL.state improves task accuracy while substantially reducing cumulative token consumption. Our results demonstrate that explicit execution state is an effective and architecture-agnostic abstraction for scalable long-horizon agent skills.

## 直訳

大規模言語モデル（LLM: Large Language Models）は、複雑で長時間にわたる手続き型スキル（procedural skills）を実行する自律エージェント（autonomous agents）として振る舞うことが増えている。既存のエージェント実行環境（agent runtimes）は、観測（observations）、行動（actions）、中間の推論トレース（intermediate reasoning traces）を、増え続ける会話履歴（conversation history）へ継続的に追記することで実行を維持しており、長いホライズン（long horizons）において遅延の悪化（latency degradation）とコンテキスト汚染（context-poisoning）による失敗を引き起こしている。我々は、追記専用（append-only）の会話履歴を、明示的で変更可能な実行状態（explicit, mutable execution state）に置き換えるランタイムアーキテクチャ（runtime architecture）である SKILL.state を提案する。各実行ステップにおいて、モデルが受け取るのは、不変のスキル仕様（immutable skill specification）、現在の構造化された実行状態（structured execution state）、そして最新の観測（latest observation）のみである。中間推論（intermediate reasoning）は、検証済みの状態更新（validated state update）を生成した直後に破棄され、実行履歴によるプロンプトの増大（prompt growth）が防がれる。多様なデータセット、モデル、実行環境にわたって、SKILL.state はタスク精度（task accuracy）を改善しつつ、累積トークン消費（cumulative token consumption）を大幅に削減する。我々の結果は、明示的な実行状態（explicit execution state）が、スケーラブルな長ホライズン・エージェントスキル（scalable long-horizon agent skills）に対する効果的でアーキテクチャ非依存（architecture-agnostic）な抽象（abstraction）であることを示している。

## 章まとめ

- 既存のエージェント実行環境は会話履歴への追記で実行を維持するため、長ホライズンで遅延悪化とコンテキスト汚染による失敗が起きる。
- SKILL.state は、追記専用の会話履歴を「明示的で変更可能な実行状態」に置き換えるランタイムアーキテクチャである。
- 各ステップでモデルが受け取るのは、不変のスキル仕様・現在の構造化実行状態・最新の観測の3点のみ。
- 中間推論は検証済みの状態更新を出した直後に破棄され、プロンプトが実行履歴で増大しない。
- 多様なデータセット・モデル・環境で、精度改善と累積トークン消費の大幅削減を両立したと主張する。
