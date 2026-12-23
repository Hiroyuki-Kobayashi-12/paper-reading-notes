# Appendix D: Experimental Details（実験の詳細）

## 原文（English）

This section provides comprehensive details about our experimental setup, including training hyperparameters, benchmark specifications, agent frameworks, and baseline configurations.

### D.1 Training Configuration

**Training Hyperparameters.**

We fine-tune the Qwen3-Reranker-0.6B backbone with a global batch size of 128, obtained from a per-device batch size of 16 on 8 GPUs with tensor parallelism. We use the AdamW optimizer with a learning rate of $3 \times 10^{-5}$ and weight decay of 0.01, training for 3 epochs with a dropout rate of 0.4. The CRF-based pruning head fuses hidden states from three intermediate transformer layers (layers 7, 14, and 28). Only the last two transformer layers of the backbone are fine-tuned, along with an additional feature fusion module consisting of a self-attention block followed by multi-head attention (8 heads, hidden size 256) and a CRF layer. The weight balancing parameter is set to $\lambda = 0.05$. Detailed architecture specifications are provided in Appendix B.

**Inference Configuration.**

The pruning threshold is set to $\tau = 0.5$, tuned on a held-out validation set. Agent tasks use a maximum of 250 interaction rounds. All experiments employ Claude Sonnet 4.5 and GLM-4.6 APIs with temperature 0 for deterministic generation, averaged over three random seeds where applicable.

### D.2 Benchmark and Agent Descriptions

We evaluate SWE-Pruner on both single-turn and multi-turn benchmarks spanning diverse code intelligence tasks. For single-turn evaluation, we use Long Code Completion [17], which evaluates code completion under long contexts, and Long Code QA [45], which tests code comprehension through question answering on contexts up to 1 million tokens drawn from real-world GitHub issues and documentation across multiple languages and project domains. For multi-turn agent benchmarks, we use SWE-Bench Verified [24], which contains 500 GitHub issues from 12 Python repositories where success is measured by automated test execution in Docker containers and patches must pass all tests without regressions, and SWE-QA [43], which evaluates repository-specific question answering across three repositories (streamlink, reflex, conan) with answers scored via LLM-as-a-judge across five dimensions: correctness, completeness, relevance, clarity, and reasoning.

For agent frameworks, we integrate SWE-Pruner with two representative systems. Mini SWE Agent [68] is a typical agent framework designed for SWE-Bench that operates with three tool categories: file reading (cat, grep), code editing (sed), and command execution. We integrate SWE-Pruner as middleware intercepting file reading operations to apply task-aware pruning. OpenHands [53], which we use following the SWE-QA original paper, provides comprehensive tools including repository exploration, version control, and debugging. Our integration with both frameworks demonstrates that SWE-Pruner generalizes across agent architectures as a modular component.

### D.3 Baseline Configurations

(a)

(b)

Figure 7: Comprehensive efficiency analysis on SWE-Bench Verified. SWE-Pruner (orange) achieves substantial reductions compared to baseline (gray). (a) With Claude Sonnet 4.5: 38.7% in prompt tokens, 40.8% in completion tokens, 39.2% in total tokens, and 18.3% in agent rounds. (b) With GLM 4.6: 44.2% in prompt tokens, 44.0% in completion tokens, 43.6% in total tokens, and 34.6% in agent rounds.

![Figure 7 切り抜き](../images/fig7.svg)

All baseline methods are configured to match identical compression constraints (4x and 8x) under the same experimental conditions. For performance bounds, Full Context provides complete code context as an upper bound, while No Context provides only task instructions as a lower bound. For token-level compression baselines, Selective-Context [34] computes self-information $-\log P(x_i \mid \text{instruction})$ and removes low-information tokens, and LLMLingua-2 [42] uses a trained token classifier (XLM-RoBERTa) to predict binary retention decisions. Both operate at sub-word granularity without code-specific syntactic constraints. For retrieval-based methods, RAG employs function-level chunking with UniXCoder [16, 74] embeddings, retrieving top-k chunks via cosine similarity. LongCodeZip [46] represents code-specific compression that combines AST-based chunking with entropy-guided compression, retaining high-entropy regions. Finally, LLM Summarize (for multi-turn agent tasks only) generates abstractive summaries of code files using the backbone model, trading summarization cost for reduced downstream tokens.

## 直訳

本節では、学習ハイパーパラメータ、ベンチマークの仕様、エージェントフレームワーク、ベースラインの設定を含む、実験設定の包括的な詳細を示す。

### D.1 学習設定

**学習ハイパーパラメータ。**

Qwen3-Reranker-0.6Bバックボーンを、テンソル並列を用いた8台のGPU上でデバイスあたりバッチサイズ16とすることで得られる、全体バッチサイズ128でファインチューニングする。AdamWオプティマイザを用い、学習率は $3 \times 10^{-5}$、重み減衰は0.01とし、ドロップアウト率0.4で3エポック学習する。CRFベースのプルーニングヘッドは、3つの中間Transformer層（第7層、第14層、第28層）の隠れ状態を融合する。ファインチューニングされるのはバックボーンの最後の2つのTransformer層のみであり、それに加えて、自己注意ブロックの後にマルチヘッド注意（8ヘッド、隠れサイズ256）とCRF層からなる追加の特徴融合モジュールも学習される。重みバランシングパラメータは $\lambda = 0.05$ に設定する。アーキテクチャの詳細な仕様は付録Bに示す。

**推論設定。**

プルーニングのしきい値は $\tau = 0.5$ に設定し、ホールドアウトした検証セットで調整した。エージェント課題では最大250回の対話ラウンドを用いる。すべての実験では、決定的な生成のためにtemperature 0でClaude Sonnet 4.5とGLM-4.6のAPIを用い、該当する場合は3つのランダムシードで平均を取る。

### D.2 ベンチマークとエージェントの説明

SWE-Prunerを、多様なコード知能課題にわたる単一ターンのベンチマークとマルチターンのベンチマークの両方で評価する。単一ターンの評価には、長文脈下でのコード補完を評価するLong Code Completion [17]と、複数の言語とプロジェクトドメインにわたる実世界のGitHub Issueやドキュメントから抽出された最大100万トークンの文脈に対する質問応答を通じてコード理解をテストするLong Code QA [45]を用いる。マルチターンのエージェントベンチマークには、12のPythonリポジトリからの500件のGitHub Issueを含み、成功がDockerコンテナ内での自動テスト実行によって測定され、パッチがリグレッションなくすべてのテストに合格しなければならないSWE-Bench Verified [24]と、3つのリポジトリ（streamlink、reflex、conan）にわたるリポジトリ固有の質問応答を評価し、回答が正確さ、完全さ、関連性、明瞭さ、推論の5つの次元でLLM-as-a-judgeにより採点されるSWE-QA [43]を用いる。

エージェントフレームワークについては、SWE-Prunerを2つの代表的なシステムに統合する。Mini SWE Agent [68]は、SWE-Bench向けに設計された典型的なエージェントフレームワークであり、ファイル読み取り（cat、grep）、コード編集（sed）、コマンド実行の3つのツールカテゴリで動作する。SWE-Prunerを、ファイル読み取り操作をインターセプトして課題を意識したプルーニングを適用するミドルウェアとして統合する。SWE-QAの原論文に従って用いるOpenHands [53]は、リポジトリ探索、バージョン管理、デバッグを含む包括的なツールを提供する。両フレームワークとの統合により、SWE-Prunerがモジュール式のコンポーネントとしてエージェントアーキテクチャを横断して汎化することが示される。

### D.3 ベースラインの設定

(a)

(b)

図7：SWE-Bench Verifiedにおける包括的な効率分析。SWE-Pruner（オレンジ）はベースライン（グレー）と比較して大幅な削減を達成する。(a) Claude Sonnet 4.5の場合：プロンプトトークンで38.7%、補完トークンで40.8%、総トークンで39.2%、エージェントラウンド数で18.3%の削減。(b) GLM 4.6の場合：プロンプトトークンで44.2%、補完トークンで44.0%、総トークンで43.6%、エージェントラウンド数で34.6%の削減。

![Figure 7 切り抜き](../images/fig7.svg)

すべてのベースライン手法は、同じ実験条件下で同一の圧縮制約（4倍と8倍）に一致するよう設定される。性能の境界については、Full Contextが完全なコード文脈を上限として提供し、No Contextが課題の指示のみを下限として提供する。トークンレベルの圧縮ベースラインについては、Selective-Context [34]は自己情報量 $-\log P(x_i \mid \text{instruction})$ を計算し、情報量の少ないトークンを除去し、LLMLingua-2 [42]は学習済みのトークン分類器（XLM-RoBERTa）を用いて保持するかどうかの二値判断を予測する。どちらもコード固有の構文制約なしにサブワード粒度で動作する。検索ベースの手法については、RAGはUniXCoder [16, 74]の埋め込みを用いた関数レベルのチャンキングを採用し、コサイン類似度により上位k個のチャンクを検索する。LongCodeZip [46]は、ASTベースのチャンキングとエントロピー誘導型圧縮を組み合わせ、エントロピーの高い領域を保持する、コード固有の圧縮を代表する。最後に、LLM Summarize（マルチターンのエージェント課題のみ）は、バックボーンモデルを用いてコードファイルの抽象的要約を生成し、要約のコストと引き換えに下流のトークンを削減する。

## 章まとめ

- バックボーンはQwen3-Reranker-0.6B、全体バッチサイズ128、学習率 $3 \times 10^{-5}$、3エポック、ドロップアウト0.4、$\lambda = 0.05$ で学習し、推論しきい値は $\tau = 0.5$。
- エージェント課題は最大250ラウンド、Claude Sonnet 4.5とGLM-4.6をtemperature 0で用い、該当する場合は3シード平均。
- 単一ターン評価はLong Code CompletionとLong Code QA、マルチターン評価はSWE-Bench Verified（500件）とSWE-QA（3リポジトリ、5次元採点）。
- 統合先はMini SWE Agent（ファイル読み取りをインターセプトするミドルウェア）とOpenHandsの2系統。
- ベースラインは4倍・8倍の同一圧縮制約で比較し、Full／No Context、Selective-Context、LLMLingua-2、RAG、LongCodeZip、LLM Summarizeを含む。

## 確認メモ

- 抽出テキストでは学習率・$\lambda$・$\tau$ の数式が重複表示されていたため、LaTeX記法に復元した。
- Figure 7のキャプションは抽出テキスト上、D.3見出し直後（ベースライン本文の前）に現れたため、その位置に収録した。図の内容は付録Eで議論されている。
- Figure 7キャプションのラウンド削減率（Claude 18.3%、GLM 34.6%）は、付録E第1段落の値（18.2%、25.7%）と一致しない。原文通り両方を収録した。
