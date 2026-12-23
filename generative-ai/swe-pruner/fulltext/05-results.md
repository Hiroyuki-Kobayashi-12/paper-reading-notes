# §5 Results（結果）

## 原文（English）

### 5.1 Performance on Multi-Turn Tasks

| Agent | Rounds | Solved | Success (%) | Tokens (M) | Cost ($) |
|---|---|---|---|---|---|
| Mini SWE Agent (Claude Sonnet 4.5) | 51.0 | 353/500 | 70.6 | 0.911 | 0.504 |
| + SWE-Pruner | 41.7 | 360/500 | 72.0 $\uparrow$1.4% | 0.701 $\downarrow$23.1% | 0.369 $\downarrow$26.8% |
| Mini SWE Agent (GLM 4.6) | 49.3 | 277/500 | 55.4 | 0.791 | 0.055 |
| + SWE-Pruner | 36.6 | 283/500 | 56.6 $\uparrow$1.2% | 0.488 $\downarrow$38.3% | 0.035 $\downarrow$36.4% |

Table 1: Results on SWE-Bench Verified. SWE-Pruner reduces token consumption by 23–38% while improving success rates by 1.2–1.4 percentage points.

![Table 1 切り抜き](../images/table1.svg)

| Method | Avg Score | Avg Rounds | Tokens (K) |
|---|---|---|---|
| **Streamlink** | | | |
| Claude Sonnet 4.5 | 8.36 | 23.4 | 611.2 |
| + SWE-Pruner | 8.59 $\uparrow$0.23 | 23.9 | 557.1 $\downarrow$8.9% |
| GLM-4.6 | 8.56 | 18.2 | 318.2 |
| + SWE-Pruner | 8.56 $\uparrow$0.00 | 25.0 | 145.1 $\downarrow$54.4% |
| **Reflex** | | | |
| Claude Sonnet 4.5 | 8.68 | 33.2 | 1081.6 |
| + SWE-Pruner | 8.85 $\uparrow$0.17 | 32.4 | 866.8 $\downarrow$19.9% |
| GLM-4.6 | 8.37 | 26.1 | 142.3 |
| + SWE-Pruner | 8.23 $\downarrow$0.14 | 36.7 | 101.2 $\downarrow$28.9% |
| **Conan** | | | |
| Claude Sonnet 4.5 | 8.70 | 23.9 | 654.7 |
| + SWE-Pruner | 8.84 $\uparrow$0.14 | 23.5 | 520.7 $\downarrow$20.5% |
| GLM-4.6 | 8.58 | 21.4 | 175.9 |
| + SWE-Pruner | 8.45 $\downarrow$0.13 | 27.7 | 116.6 $\downarrow$33.7% |

Table 2: Results on SWE-QA across different repositories. SWE-Pruner achieves 29–54% token reduction on Streamlink, Reflex, and Conan repositories with minimal impact on task performance.

![Table 2 切り抜き](../images/table2.svg)

| Method | Rounds | Success (%) | Tokens (M) |
|---|---|---|---|
| Mini SWE Agent | 52.3 | 62.0 | 0.972 |
| + LLMLingua2 | 42.1 | 54.0 | 0.856 |
| + RAG | 40.2 | 50.0 | 0.771 |
| + LLM Summarize | 41.3 | 56.0 | 0.794 |
| + LongCodeZip | 44.3 | 54.0 | 0.889 |
| + SWE-Pruner | 41.1 | 64.0 | 0.670 |

Table 3: Comparison of context compression strategies on SWE-Bench. SWE-Pruner achieves highest success rate with lowest token usage.

![Table 3 切り抜き](../images/table3.svg)

**Evaluation across Diverse Tasks.**

We integrate SWE-Pruner into the Mini SWE Agent [68] framework for SWE-Bench Verified [24] and the OpenHands [53] framework for SWE-QA [43], evaluating with different backbone models. On SWE-Bench Verified, SWE-Pruner achieves substantial token reductions of 23–38% across models while even improving success rates (by 1.2–1.4 percentage points). Notably, interaction rounds decrease by 18–26%. By filtering redundant information while preserving task-relevant code, SWE-Pruner enables agents to locate issues more precisely and make more decisive decisions, thereby reducing repeated reads of exploratory files and completing tasks earlier. We conduct in-depth case studies in Appendix I to illustrate these behavioral differences, showing how context pruning transforms both failure-to-success scenarios (with 83.3% token reduction) and successful trajectories (with 30.2% reduction in peak prompt length). On SWE-QA, similar efficiency gains emerge with 29–54% token reduction across repositories. Interestingly, we observe that GLM-4.6 exhibits increased rounds (29–41% more) while Claude Sonnet 4.5 maintains similar round counts with minor variations (within 3%). Through trajectory analysis, we find that after pruning, GLM tends to explore more files before formulating answers, suggesting a more conservative reasoning strategy when presented with focused context. Nevertheless, the overall token consumption remains substantially lower, demonstrating that SWE-Pruner maintains efficiency advantages regardless of the agent's exploration patterns. These model-agnostic efficiency gains directly translate to proportional cost savings. Detailed analysis is provided in Appendix E.

| Methods | Long Code Completion (4x constraint) $1/\tau$ | ES | EM | Long Code Completion (8x constraint) $1/\tau$ | ES | EM | Long Code QA (4x constraint) $1/\tau$ | Acc | Long Code QA (8x constraint) $1/\tau$ | Acc |
|---|---|---|---|---|---|---|---|---|---|---|
| Full | 1.0 | 64.65 | 40.5 | 1.0 | 64.65 | 40.5 | 1.0 | 54.05 | 1.0 | 54.05 |
| No Context | $\infty$ | 44.90 | 13.5 | $\infty$ | 44.90 | 13.5 | $\infty$ | 38.39 | $\infty$ | 38.39 |
| Selective-Context | 3.27 | 52.48 | 22.0 | 7.49 | 48.67 | 17.0 | 3.69 | 55.36 | 7.32 | 51.79 |
| LLMLingua2 | 3.32 | 49.47 | 15.5 | 7.89 | 44.74 | 13.0 | 3.57 | 55.36 | 7.68 | 51.33 |
| RAG | 3.29 | 58.97 | 30.5 | 6.60 | 55.82 | 29.0 | 3.06 | 58.04 | 5.87 | 55.86 |
| LongCodeZip | 2.77 | 57.77 | 28.0 | 7.85 | 56.08 | 27.5 | 3.98 | 52.25 | 7.39 | 54.95 |
| SWE-Pruner | 5.56 | 58.63 | 31.5 | 10.92 | 57.58 | 31.0 | 13.95 | 59.46 | 14.84 | 58.71 |

Table 4: Main results on Long Code Completion and Long Code QA tasks. The table compares the performance and compression ratio ($1/\tau$) under 4x and 8x constraints. SWE-Pruner demonstrates superior effectiveness in maintaining high performance while achieving significant context compression.

![Table 4 切り抜き](../images/table4.svg)

**Comparison with Alternative Context Management Strategies.**

To understand what design choices contribute to SWE-Pruner's effectiveness, we compare against three categories of baselines: token-level compression (LLMLingua2), coarse-grained retrieval (RAG), and generative summarization (LLM Summarize). Due to computational cost considerations, we conduct this comparison on a random subset with 50 samples of SWE-Bench Verified following Xia et al. [65], Chen et al. [6]. As shown in Table 3, our method achieves the best success rate (64%), outperforming the vanilla agent baseline (62%) despite using 31% fewer tokens. In contrast, LLMLingua2 and RAG degrade performance substantially (to 54% and 50%), likely because token-level pruning disrupts code syntax while coarse-grained retrieval misses fine-grained implementation details. LLM Summarize achieves moderate performance (56%) but incurs additional latency. These results validate our design choice of line-level granularity with task-aware filtering, striking an optimal balance between compression and information retention. The effectiveness of SWE-Pruner is further validated by consistent improvements on single-turn tasks (Table 4), where we observe similar advantages across diverse compression constraints.

### 5.2 Performance on Single-Turn Tasks

While SWE-Pruner is designed for coding agents, its query-aware, line-level pruning mechanism generalizes to single-turn tasks. We evaluate on Long Code Completion and Long Code QA under 4x and 8x compression constraints with Qwen2.5-Coder-7B-Instruct [21]. These benchmarks require direct completion or question answering without iterative exploration. Notably, SWE-Pruner achieves substantially higher effective compression ratios than baselines configured at identical compression targets. We also validate with Seed-Coder-8B-Instruct [5], obtaining similar results (see Appendix G).

On Long Code Completion (Table 4), SWE-Pruner achieves up to 10.92x effective compression under the 8x constraint while maintaining an Edit Similarity (ES) score of 57.58 and an Exact Match (EM) rate of 31.0. As compression constraints tighten, token-level methods (LLMLingua2, Selective-Context) experience rapid performance degradation—Selective-Context drops to 48.67 ES under 8x constraint—whereas SWE-Pruner maintains stable performance through line-level granularity that preserves syntactic structure. Under the 4x constraint, SWE-Pruner achieves 5.56x compression with 58.63 ES and 31.5 EM, outperforming all baselines.

On Long Code QA, the advantages become even more pronounced. SWE-Pruner achieves 14.84x compression under 8x constraint with 58.71% accuracy, substantially exceeding other baselines. Under the 4x constraint, our method achieves 13.95x compression while maintaining 59.46% accuracy, demonstrating that task-aware line-level pruning excels at identifying relevant code segments for question answering. This highlights the synergy between query-aware filtering and line-level granularity, validating that our approach generalizes effectively to single-turn code understanding tasks.

### 5.3 Efficiency Impact

Beyond token reduction, a critical consideration for practical deployment is the computational overhead introduced by the skimmer itself. As shown in Figure 4, our approach maintains remarkably low and stable first token latency across all sequence lengths, remaining below 100ms even at 8K tokens. In contrast, larger generative models exhibit exponential latency growth, with Qwen3-32B exceeding 1200ms and closed-source models incurring even more overhead. Since our skimmer employs only a 0.6B encoder, its computational cost is negligible and readily amortized by the reduced decoding cost from context compression.

This lightweight characteristic validates the practical viability of our approach for real-world applications. Detailed latency measurements are provided in Table 6.

Figure 4: First token latency comparison across different sequence lengths. SWE-Pruner maintains consistently low latency below 100 ms.

![Figure 4 切り抜き](../images/fig4.svg)

## 直訳

### 5.1 マルチターン課題での性能

| エージェント | ラウンド数 | 解決数 | 成功率 (%) | トークン数 (M) | コスト ($) |
|---|---|---|---|---|---|
| Mini SWE Agent (Claude Sonnet 4.5) | 51.0 | 353/500 | 70.6 | 0.911 | 0.504 |
| + SWE-Pruner | 41.7 | 360/500 | 72.0 $\uparrow$1.4% | 0.701 $\downarrow$23.1% | 0.369 $\downarrow$26.8% |
| Mini SWE Agent (GLM 4.6) | 49.3 | 277/500 | 55.4 | 0.791 | 0.055 |
| + SWE-Pruner | 36.6 | 283/500 | 56.6 $\uparrow$1.2% | 0.488 $\downarrow$38.3% | 0.035 $\downarrow$36.4% |

表1：SWE-Bench Verifiedでの結果。SWE-Prunerはトークン消費を23–38%削減しながら、成功率を1.2–1.4ポイント改善する。

![Table 1 切り抜き](../images/table1.svg)

| 手法 | 平均スコア | 平均ラウンド数 | トークン数 (K) |
|---|---|---|---|
| **Streamlink** | | | |
| Claude Sonnet 4.5 | 8.36 | 23.4 | 611.2 |
| + SWE-Pruner | 8.59 $\uparrow$0.23 | 23.9 | 557.1 $\downarrow$8.9% |
| GLM-4.6 | 8.56 | 18.2 | 318.2 |
| + SWE-Pruner | 8.56 $\uparrow$0.00 | 25.0 | 145.1 $\downarrow$54.4% |
| **Reflex** | | | |
| Claude Sonnet 4.5 | 8.68 | 33.2 | 1081.6 |
| + SWE-Pruner | 8.85 $\uparrow$0.17 | 32.4 | 866.8 $\downarrow$19.9% |
| GLM-4.6 | 8.37 | 26.1 | 142.3 |
| + SWE-Pruner | 8.23 $\downarrow$0.14 | 36.7 | 101.2 $\downarrow$28.9% |
| **Conan** | | | |
| Claude Sonnet 4.5 | 8.70 | 23.9 | 654.7 |
| + SWE-Pruner | 8.84 $\uparrow$0.14 | 23.5 | 520.7 $\downarrow$20.5% |
| GLM-4.6 | 8.58 | 21.4 | 175.9 |
| + SWE-Pruner | 8.45 $\downarrow$0.13 | 27.7 | 116.6 $\downarrow$33.7% |

表2：異なるリポジトリにおけるSWE-QAでの結果。SWE-PrunerはStreamlink、Reflex、Conanのリポジトリで、課題性能への影響を最小限に抑えながら29–54%のトークン削減を達成する。

![Table 2 切り抜き](../images/table2.svg)

| 手法 | ラウンド数 | 成功率 (%) | トークン数 (M) |
|---|---|---|---|
| Mini SWE Agent | 52.3 | 62.0 | 0.972 |
| + LLMLingua2 | 42.1 | 54.0 | 0.856 |
| + RAG | 40.2 | 50.0 | 0.771 |
| + LLM Summarize | 41.3 | 56.0 | 0.794 |
| + LongCodeZip | 44.3 | 54.0 | 0.889 |
| + SWE-Pruner | 41.1 | 64.0 | 0.670 |

表3：SWE-Benchにおける文脈圧縮戦略の比較。SWE-Prunerは最も少ないトークン使用量で最も高い成功率を達成する。

![Table 3 切り抜き](../images/table3.svg)

**多様な課題にわたる評価。**

我々はSWE-Prunerを、SWE-Bench Verified [24] についてはMini SWE Agent [68] フレームワークに、SWE-QA [43] についてはOpenHands [53] フレームワークに統合し、異なるバックボーンモデルで評価する。SWE-Bench Verifiedでは、SWE-Prunerはモデルを問わず23–38%という大幅なトークン削減を達成しながら、成功率さえも改善する（1.2–1.4ポイント）。注目すべきことに、対話ラウンド数は18–26%減少する。冗長な情報を除去しながら課題に関連するコードを保持することにより、SWE-Prunerはエージェントが問題をより正確に特定し、より決断力のある判断を下せるようにし、それによって探索用ファイルの繰り返し読み込みを減らし、課題をより早く完了させる。我々は付録Iでこれらの行動の違いを示す詳細なケーススタディを行い、文脈の刈り込みが、失敗から成功へ転じるシナリオ（トークン83.3%削減）と、成功した軌跡（ピークのプロンプト長30.2%削減）の両方をどのように変えるかを示す。SWE-QAでは、リポジトリを問わず29–54%のトークン削減という同様の効率向上が現れる。興味深いことに、GLM-4.6ではラウンド数が増加する（29–41%多い）一方、Claude Sonnet 4.5ではラウンド数がほぼ同様に保たれ、変動は小さい（3%以内）ことが観察される。軌跡分析を通じて、刈り込みの後、GLMは回答をまとめる前により多くのファイルを探索する傾向があり、これは、焦点の絞られた文脈を提示されたときに、より慎重な推論戦略を取ることを示唆していることが分かる。それでも全体のトークン消費は大幅に低いままであり、SWE-Prunerがエージェントの探索パターンにかかわらず効率上の優位性を保つことを示している。これらのモデルに依存しない効率向上は、そのまま比例したコスト削減につながる。詳細な分析は付録Eに示す。

| 手法 | Long Code Completion（4倍制約）$1/\tau$ | ES | EM | Long Code Completion（8倍制約）$1/\tau$ | ES | EM | Long Code QA（4倍制約）$1/\tau$ | Acc | Long Code QA（8倍制約）$1/\tau$ | Acc |
|---|---|---|---|---|---|---|---|---|---|---|
| Full | 1.0 | 64.65 | 40.5 | 1.0 | 64.65 | 40.5 | 1.0 | 54.05 | 1.0 | 54.05 |
| No Context | $\infty$ | 44.90 | 13.5 | $\infty$ | 44.90 | 13.5 | $\infty$ | 38.39 | $\infty$ | 38.39 |
| Selective-Context | 3.27 | 52.48 | 22.0 | 7.49 | 48.67 | 17.0 | 3.69 | 55.36 | 7.32 | 51.79 |
| LLMLingua2 | 3.32 | 49.47 | 15.5 | 7.89 | 44.74 | 13.0 | 3.57 | 55.36 | 7.68 | 51.33 |
| RAG | 3.29 | 58.97 | 30.5 | 6.60 | 55.82 | 29.0 | 3.06 | 58.04 | 5.87 | 55.86 |
| LongCodeZip | 2.77 | 57.77 | 28.0 | 7.85 | 56.08 | 27.5 | 3.98 | 52.25 | 7.39 | 54.95 |
| SWE-Pruner | 5.56 | 58.63 | 31.5 | 10.92 | 57.58 | 31.0 | 13.95 | 59.46 | 14.84 | 58.71 |

表4：Long Code Completion課題とLong Code QA課題での主要結果。この表は、4倍と8倍の制約の下での性能と圧縮率（$1/\tau$）を比較する。SWE-Prunerは、高い性能を保ちながら大幅な文脈圧縮を達成する点で優れた有効性を示す。

![Table 4 切り抜き](../images/table4.svg)

**代替的な文脈管理戦略との比較。**

SWE-Prunerの有効性にどの設計上の選択が寄与しているかを理解するため、我々は3つのカテゴリのベースラインと比較する。すなわち、トークンレベルの圧縮（LLMLingua2）、粗粒度の検索（RAG）、生成による要約（LLM Summarize）である。計算コストの考慮から、我々はこの比較を、Xia et al. [65]、Chen et al. [6] に従い、SWE-Bench Verifiedの50サンプルからなるランダムな部分集合で行う。表3に示すように、我々の手法は最高の成功率（64%）を達成し、トークンを31%少なく使いながらも素のエージェントのベースライン（62%）を上回る。対照的に、LLMLingua2とRAGは性能を大幅に劣化させる（54%と50%へ）。これはおそらく、トークンレベルの刈り込みがコードの構文を壊す一方、粗粒度の検索は細粒度の実装の詳細を取りこぼすためである。LLM Summarizeは中程度の性能（56%）を達成するが、追加の遅延を招く。これらの結果は、課題を意識したフィルタリングを伴う行レベルの粒度という我々の設計上の選択を裏付け、圧縮と情報保持の最適なバランスを取っている。SWE-Prunerの有効性は、シングルターン課題（表4）での一貫した改善によってさらに裏付けられ、そこでは多様な圧縮制約にわたって同様の優位性が観察される。

### 5.2 シングルターン課題での性能

SWE-Prunerはコーディングエージェント向けに設計されているが、そのクエリを意識した行レベルの刈り込み機構はシングルターン課題にも一般化する。我々はQwen2.5-Coder-7B-Instruct [21] を用いて、4倍と8倍の圧縮制約の下でLong Code CompletionとLong Code QAを評価する。これらのベンチマークは、反復的な探索なしに直接の補完または質問応答を要求する。注目すべきことに、SWE-Prunerは、同一の圧縮目標に設定されたベースラインよりも大幅に高い実効圧縮率を達成する。我々はSeed-Coder-8B-Instruct [5] でも検証し、同様の結果を得た（付録G参照）。

Long Code Completion（表4）では、SWE-Prunerは8倍制約の下で最大10.92倍の実効圧縮を達成しながら、Edit Similarity（ES）スコア57.58とExact Match（EM）率31.0を保つ。圧縮制約が厳しくなるにつれて、トークンレベルの手法（LLMLingua2、Selective-Context）は急速な性能劣化を経験する――Selective-Contextは8倍制約の下で48.67 ESまで落ちる――のに対し、SWE-Prunerは構文構造を保持する行レベルの粒度を通じて安定した性能を保つ。4倍制約の下では、SWE-Prunerは58.63 ESと31.5 EMで5.56倍の圧縮を達成し、すべてのベースラインを上回る。

Long Code QAでは、優位性はさらに顕著になる。SWE-Prunerは8倍制約の下で58.71%の精度とともに14.84倍の圧縮を達成し、他のベースラインを大幅に上回る。4倍制約の下では、我々の手法は59.46%の精度を保ちながら13.95倍の圧縮を達成し、課題を意識した行レベルの刈り込みが質問応答に関連するコード断片の特定に優れていることを示す。これはクエリを意識したフィルタリングと行レベルの粒度の相乗効果を浮き彫りにし、我々のアプローチがシングルターンのコード理解課題へ効果的に一般化することを裏付ける。

### 5.3 効率への影響

トークン削減を超えて、実運用への展開における決定的な考慮事項は、スキマー自体が導入する計算オーバーヘッドである。図4に示すように、我々のアプローチはすべての系列長にわたって著しく低く安定した初回トークン遅延を保ち、8Kトークンでも100ms未満にとどまる。対照的に、より大きな生成モデルは指数関数的な遅延の増大を示し、Qwen3-32Bは1200msを超え、クローズドソースのモデルはさらに大きなオーバーヘッドを招く。我々のスキマーは0.6Bのエンコーダしか使わないため、その計算コストは無視できるほど小さく、文脈圧縮によるデコーディングコストの削減によって容易に相殺される。

この軽量な特性は、実世界の応用における我々のアプローチの実用的な実現可能性を裏付ける。詳細な遅延測定は表6に示す。

図4：異なる系列長における初回トークン遅延の比較。SWE-Prunerは一貫して100 ms未満の低い遅延を保つ。

![Figure 4 切り抜き](../images/fig4.svg)

## 章まとめ

- SWE-Bench Verifiedでは、Claude Sonnet 4.5で成功率70.6%→72.0%、トークン0.911M→0.701M（23.1%減）、GLM 4.6で55.4%→56.6%、0.791M→0.488M（38.3%減）と、削減と成功率向上が両立した（表1）。
- 対話ラウンド数も18–26%減少し、冗長な読み込みを減らすことでエージェントがより早く課題を終えられるようになった。
- SWE-QAでは29–54%のトークン削減。ただしGLM-4.6はラウンド数が29–41%増える（焦点の絞られた文脈でより慎重に探索する）一方、Claude Sonnet 4.5のラウンド数はほぼ不変だった（表2）。
- 代替手法との比較（50サンプル）ではSWE-Prunerが成功率64%・トークン0.670Mで最良。LLMLingua2（54%）やRAG（50%）は構文破壊や詳細の取りこぼしで劣化した（表3）。
- シングルターンでも一般化し、Long Code QAで14.84倍圧縮・精度58.71%、Long Code Completionで10.92倍圧縮・ES 57.58を達成した（表4）。
- スキマーの初回トークン遅延は8Kトークンでも100ms未満で、0.6Bエンコーダのオーバーヘッドは無視できる（図4）。

## 確認メモ

- 抽出テキストでは表1〜3が§5.1冒頭に、表4が本文段落の間に置かれていた（フロート配置）。原文の並びをそのまま保持した。
- 表4は多段ヘッダー（課題×制約×指標）を1行のヘッダーに平坦化して再現した。数値は原文通り。
- 「14.84x」等の「x」は原文テキストの表記通りに保持した。
