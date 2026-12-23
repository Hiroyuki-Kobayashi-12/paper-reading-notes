# §4 Experiments（実験設定）

## 原文（English）

### 4.1 Benchmarks and Agents

We evaluate SWE-Pruner on four benchmarks spanning single-turn and multi-turn scenarios. For single-turn tasks, we use Long Code Completion [17] (500 Python examples with 5K+ token contexts) and Long Code QA [45] (question answering on long code contexts up to 1M tokens), evaluating under 4x and 8x compression constraints. For multi-turn agent tasks, we use SWE-Bench Verified [24] (500 real-world GitHub issues requiring patch generation) and SWE-QA [43] (repository-specific question answering across three repositories). Specifically, we integrate SWE-Pruner into Mini SWE Agent [68] for SWE-Bench Verified and OpenHands [53] for SWE-QA, evaluating with Claude Sonnet 4.5 and GLM-4.6 backbone models. Detailed benchmark descriptions, agent configurations, and experimental settings are provided in Appendix D.

### 4.2 Baselines

We compare SWE-Pruner against representative methods for compressing code context and environment observations. Full Context and No Context establish upper and lower performance bounds. For compression baselines, we evaluate LLMLingua-2 [42] and Selective-Context [34] which perform token-level pruning based on perplexity and self-information respectively, RAG which retrieves code chunks via embedding similarity using UniXCoder [16], and LongCodeZip [46] which leverages program structure for compression. For multi-turn agent tasks, we additionally compare with LLM Summarize that generates abstractive summaries using the backbone model. All baselines are configured to match 4x and 8x compression constraints under identical experimental settings. We did not compare with agent history compression methods [71, 25]. While these methods effectively manage long-horizon agent interactions, they tackle a different problem to ours. They aim at compressing agents’ prior interaction trajectories, while our method compresses agents’ observations like repository content, making them incomparable to our approach.

### 4.3 Metrics

We evaluate both task performance and compression efficiency. Task performance is measured through Edit Similarity (ES) and Exact Match (EM) for code completion [17], Accuracy for question answering [45], Resolve Rate on SWE-Bench Verified [24], and Average LLM-as-a-Judge Score on SWE-QA [43]. Compression efficiency is quantified via Compression Ratio ($1/\tau=|C_{\text{original}}|/|C_{\text{compressed}}|$), absolute Token Consumption, interaction Rounds, and API Cost (\$).

## 直訳

### 4.1 ベンチマークとエージェント（Benchmarks and Agents）

我々は、単一ターン（single-turn）と多ターン（multi-turn）のシナリオにまたがる4つのベンチマークでSWE-Prunerを評価する。単一ターンタスクについては、Long Code Completion [17]（5K+トークンのコンテキストを持つ500件のPython例）とLong Code QA [45]（最大1Mトークンの長いコードコンテキストに対する質問応答）を用い、4xと8xの圧縮制約（compression constraints）の下で評価する。多ターンエージェントタスクについては、SWE-Bench Verified [24]（パッチ生成を必要とする500件の実世界GitHub issue）とSWE-QA [43]（3つのリポジトリにわたるリポジトリ固有の質問応答）を用いる。具体的には、SWE-Bench VerifiedについてはMini SWE Agent [68]へ、SWE-QAについてはOpenHands [53]へSWE-Prunerを統合し、Claude Sonnet 4.5とGLM-4.6のバックボーンモデルで評価する。詳細なベンチマーク記述、エージェント設定、実験設定はAppendix Dに提供される。

### 4.2 ベースライン（Baselines）

我々は、コードコンテキストと環境観測（environment observations）を圧縮するための代表的な手法に対してSWE-Prunerを比較する。Full Context（完全コンテキスト）とNo Context（コンテキストなし）が性能の上限と下限を定める。圧縮ベースラインについては、パープレキシティ（perplexity）と自己情報量（self-information）にそれぞれ基づいてトークンレベルの枝刈りを実行するLLMLingua-2 [42]とSelective-Context [34]、UniXCoder [16]を用いた埋め込み類似度（embedding similarity）によってコードチャンクを取得するRAG、そして圧縮のためにプログラム構造（program structure）を活用するLongCodeZip [46]を評価する。多ターンエージェントタスクについては、バックボーンモデルを用いて抽象的要約（abstractive summaries）を生成するLLM Summarizeとも追加で比較する。すべてのベースラインは、同一の実験設定の下で4xと8xの圧縮制約に一致するよう構成される。我々はエージェント履歴圧縮手法（agent history compression methods）[71, 25]とは比較しなかった。これらの手法は長ホライズンのエージェント相互作用を効果的に管理する一方で、我々のものとは異なる問題に取り組んでいる。それらはエージェントの過去の相互作用軌跡（interaction trajectories）を圧縮することを目指すのに対し、我々の手法はリポジトリ内容のようなエージェントの観測を圧縮するため、我々のアプローチとは比較できないものとなっている。

### 4.3 指標（Metrics）

我々はタスク性能（task performance）と圧縮効率（compression efficiency）の両方を評価する。タスク性能は、コード補完についてはEdit Similarity（ES、編集類似度）とExact Match（EM、完全一致）[17]、質問応答についてはAccuracy（正確度）[45]、SWE-Bench VerifiedについてはResolve Rate（解決率）[24]、SWE-QAについてはAverage LLM-as-a-Judge Score（LLM-as-a-Judge平均スコア）[43]を通じて測定される。圧縮効率は、Compression Ratio（圧縮比、$1/\tau=|C_{\text{original}}|/|C_{\text{compressed}}|$）、絶対的なToken Consumption（トークン消費量）、interaction Rounds（相互作用ラウンド数）、API Cost（APIコスト、\$）によって定量化される。

## 章まとめ

- 評価は単一ターンと多ターンにまたがる4ベンチマークで行う。単一ターンはLong Code Completion（5K+トークンコンテキストのPython例500件）とLong Code QA（最大1Mトークンの長コードコンテキストへの質問応答）で、4x・8x圧縮制約の下で評価する。
- 多ターンはSWE-Bench Verified（パッチ生成を要する実世界GitHub issue 500件）とSWE-QA（3リポジトリにわたるリポジトリ固有の質問応答）で、Mini SWE AgentとOpenHandsへそれぞれ統合し、Claude Sonnet 4.5とGLM-4.6で評価する。
- ベースラインはFull Context／No Context（性能の上限／下限）、LLMLingua-2、Selective-Context、RAG（UniXCoderの埋め込み類似度）、LongCodeZipで、多ターンではLLM Summarizeも追加し、全て同一設定で4x・8x圧縮制約に合わせる。
- エージェント履歴圧縮手法とは比較しない。あちらは過去の相互作用軌跡の圧縮、こちらはリポジトリ内容等の観測の圧縮であり、問題設定が異なり比較できないためである。
- 指標はタスク性能（ES、EM、Accuracy、Resolve Rate、Average LLM-as-a-Judge Score）と圧縮効率（Compression Ratio $1/\tau=|C_{\text{original}}|/|C_{\text{compressed}}|$、Token Consumption、Rounds、API Cost）の両面で測る。

## 確認メモ

- 「4x」「8x」は抽出テキストの表記通りに写した（組版上は「4×」「8×」の可能性があるが、抽出テキストでは「x」であった）。
- Compression Ratioの数式は抽出テキストのLaTeX断片から復元した。
- 本章の抽出テキストには表・図のキャプションは含まれていなかったため、切り抜き画像の埋め込みはない。
