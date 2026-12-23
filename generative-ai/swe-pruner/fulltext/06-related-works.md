# §6 Related Works（関連研究）

## 原文（English）

### Prompt Compression

Prompt compression has been extensively studied for both natural language and code. Token-level pruning methods such as LLMLingua [22, 23], Selective Context [34], and AttentionRAG [12], along with embedding/retrieval-based approaches like RAG [30, 10, 47], XRAG [9], and repo-level retrieval for code completion [74, 27], can reduce prompt length on single-round tasks but often fail to preserve syntactic structures essential for code correctness [46]. Code-specific methods including DietCode [77], SlimCode [59], LongCodeZip [46], CodeOCR [49], and context inlining [19, 73] address structural concerns but are primarily evaluated on single-round proxy tasks (e.g., code search, completion) rather than multi-round agentic workflows. Moreover, these approaches typically apply static, content-only compression that lacks contextual awareness, leading to fixed behaviors such as indiscriminately removing comments [67] regardless of task requirements. In contrast, SWE-Pruner performs line-level pruning with dynamic, query-conditioned thresholding that adapts to the agent's current task stage, enabling context-aware compression validated on end-to-end benchmarks like SWE-Bench [24] without repository-specific retraining.

### Agent Context Management

Modern coding LLMs support context windows of 128k tokens or more [1, 52], yet they remain insufficient for large-scale codebases and suffer from documented performance degradation on long contexts [37, 26, 32]. Agentic systems [70, 63] for software engineering [68, 58, 64, 4, 44, 36, 13, 78] face critical challenges in managing multi-turn interaction contexts. In NLP domains, trajectory management approaches employ LLM-based summarization when contexts overflow [11, 2], fixed-size truncation [14], or simple observation masking [35]. For long-horizon scenarios, recent frameworks such as SUPO [39] and FoldGRPO [51] learn to manage history through reinforcement learning, while others like COMPASS [56], ACON [25], AgentDiet [66], and AgentFold [71] introduce hierarchical oversight or proactive folding policies. These methods primarily optimize prior interaction histories, whereas SWE-Pruner serves as lightweight middleware at the agent–environment boundary to prune the environment's observation (i.e., file content); it is thus orthogonal to and can be seamlessly combined with such learned history managers.

## 直訳

### プロンプト圧縮

プロンプト圧縮は、自然言語とコードの両方について広く研究されてきた。LLMLingua [22, 23]、Selective Context [34]、AttentionRAG [12] のようなトークンレベルの刈り込み手法は、RAG [30, 10, 47]、XRAG [9]、コード補完のためのリポジトリレベルの検索 [74, 27] のような埋め込み／検索に基づくアプローチとともに、シングルラウンド課題ではプロンプト長を削減できるが、コードの正しさに不可欠な構文構造を保持できないことが多い [46]。DietCode [77]、SlimCode [59]、LongCodeZip [46]、CodeOCR [49]、文脈インライン化 [19, 73] を含むコード特化の手法は構造面の懸念に対処するが、主にシングルラウンドの代理課題（例：コード検索、補完）で評価されており、マルチラウンドのエージェント的ワークフローでは評価されていない。さらに、これらのアプローチは通常、文脈を意識しない静的でコンテンツのみに基づく圧縮を適用するため、課題の要件にかかわらずコメントを無差別に除去する [67] ような固定した振る舞いにつながる。対照的に、SWE-Prunerは、エージェントの現在の課題段階に適応する動的でクエリ条件付きの閾値処理を伴う行レベルの刈り込みを行い、リポジトリ固有の再訓練なしに、SWE-Bench [24] のようなエンドツーエンドのベンチマークで検証された文脈を意識した圧縮を可能にする。

### エージェントの文脈管理

現代のコーディングLLMは128kトークン以上の文脈ウィンドウをサポートする [1, 52] が、それでも大規模なコードベースには不十分であり、長い文脈における性能劣化が報告されている [37, 26, 32]。ソフトウェアエンジニアリング [68, 58, 64, 4, 44, 36, 13, 78] のためのエージェント的システム [70, 63] は、マルチターンの対話文脈の管理において重大な課題に直面している。NLP領域では、軌跡管理のアプローチは、文脈が溢れたときのLLMに基づく要約 [11, 2]、固定サイズの切り捨て [14]、あるいは単純な観測マスキング [35] を用いる。長期的なシナリオについては、SUPO [39] やFoldGRPO [51] のような最近のフレームワークは強化学習を通じて履歴の管理を学習し、COMPASS [56]、ACON [25]、AgentDiet [66]、AgentFold [71] のような他のものは階層的な監督や先回りした折りたたみポリシーを導入する。これらの手法は主に過去の対話履歴を最適化するのに対し、SWE-Prunerはエージェントと環境の境界における軽量なミドルウェアとして機能し、環境の観測（すなわちファイル内容）を刈り込む。したがって、それはそのような学習された履歴管理手法とは直交し、シームレスに組み合わせることができる。

## 章まとめ

- 既存のプロンプト圧縮は、トークンレベルの刈り込みがコードの構文構造を壊しやすく、コード特化手法も主にシングルラウンドの代理課題でしか評価されていない。
- 既存手法は静的でコンテンツのみに基づく圧縮が中心で、課題要件を無視した固定した振る舞い（例：コメントの無差別除去）になりがちである。
- SWE-Prunerは行レベルの刈り込み＋動的なクエリ条件付き閾値処理で、エージェントの現在の課題段階に適応し、リポジトリ固有の再訓練なしにSWE-Benchで検証された。
- エージェントの文脈管理（要約、切り捨て、観測マスキング、強化学習による履歴管理、折りたたみ等）は主に過去の対話履歴を最適化する。
- SWE-Prunerは環境の観測（ファイル内容）を刈り込むミドルウェアであり、履歴管理手法とは直交して組み合わせ可能である。
