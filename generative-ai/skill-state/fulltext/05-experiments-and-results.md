# 5 Experiments and Results（実験と結果）

## 原文（English）

### 5.1 Experimental Setup

We evaluate SKILL.state against two families of baselines (see Appendix A. Runtime Prompts for exact prompt templates):

**Primary Runtime Paradigms:**

1. **Prompt (ReAct-style):** Appends every observation, intermediate reasoning trace, and action to a continually growing transcript (Yao et al., 2022).
2. **Memory (Summarization-style):** Maintains a rolling 3-step conversational window alongside a periodically updated natural language summary of past interactions (Packer et al., 2023).
3. **Stateful (LangGraph-style):** Injects a structured state block into the context window alongside the full rolling conversational transcript.

**Budget-Matched and Compression Controls:**

1. **Truncated (Sliding Window):** Retains only the most recent interaction turns that fit within a fixed token budget.
2. **Summary-capped:** Strictly enforces a hard token ceiling on the natural language summary.
3. **ReAct + LLMLingua (Jiang et al., 2023):** Uses budget-aware small-model perplexity compression to prune tokens from the full history down to the target budget.

**Underlying Models:** Evaluations are conducted across proprietary and open-weight models: Gemini-3-Flash, Gemma-4-31B-it, and Qwen-3-8B-it. Decoding is controlled at temperature $0.0$ and top-$p$ $1.0$ across all runs to ensure deterministic reproducibility.

**Statistical Significance:** All synthetic experiments are evaluated across 5 distinct procedural generator seeds. Results are reported as mean $\pm$ sample standard deviation. Differences between SKILL.state and baselines at extended horizons ($T\geq 50$) are statistically significant (paired $t$-test, $p<0.01$).

### 5.2 Experiment 1: Long-Horizon Execution Scaling

We evaluate runtime accuracy and context expansion across execution horizons scaling from $T=10$ to $T=200$ steps.

**Results:** As shown in Table 1, SKILL.state matches or exceeds baseline accuracy across all horizons while maintaining a flat prompt size ($\sim$1,736–1,905 tokens). In contrast, history-appending baselines suffer quadratic token accumulation $\mathcal{O}(T^{2})$. At $T=100$, the Stateful baseline consumes 1,062,387 tokens, whereas SKILL.state consumes only 65,408 tokens (a $16.2\times$ token reduction). At $T=200$, SKILL.state maintains 0.94 accuracy consuming 122k tokens, while the Memory baseline inflates to 6.1M tokens. Additional scaling results for the Software Repository and open-weight models are detailed in Appendix D. Additional Results.

**Table 2: Warehouse Noise Robustness ($T=50$, Gemini-3-Flash).**

| Noise Level | Runtime | Score |
|---|---|---|
| 5 Events (Low) | Prompt | 0.68 |
|  | Memory | 1.00 |
|  | Stateful | 1.00 |
|  | SKILL.state | 1.00 |
| 20 Events (Medium) | Prompt | 0.61 |
|  | Memory | 1.00 |
|  | Stateful | 0.98 |
|  | SKILL.state | 0.97 |
| 50 Events (High) | Prompt | 0.53 |
|  | Memory | 0.96 |
|  | Stateful | 0.98 |
|  | SKILL.state | 0.98 |

### 5.3 Experiment 2: Context Corruption (Noise Robustness)

Real-world execution environments emit dense background telemetry. We fix the horizon at $T=50$ and inject distractor events (system telemetry, irrelevant git branch activities, and rule overrides) at rates of 5, 20, and 50 events per turn (see Appendix C. Noise Construction (Experiment 2) for calibration details).

**Results:** As shown in Table 2, the standard Prompt runtime degrades sharply from 0.68 at low noise down to 0.53 at high noise. In contrast, SKILL.state maintains robust task completion ($\geq 0.97$) across all noise levels because distractors are filtered out during state patch generation and never enter subsequent prompts.

**Table 3: Warehouse State Recovery (Gemini-3-Flash).**

| Scenario | Runtime | Success | Recovery Steps |
|---|---|---|---|
| A: Secret Audit | Prompt / Memory / Stateful | Yes | 5–8 |
|  | SKILL.state | Yes | 0 |
| B: Secret Barcode | Prompt / Memory / Stateful | Yes | 6–8 |
|  | SKILL.state | Yes | 0 |
| C: Secret Move | Prompt / Memory / Stateful | Yes | 5–8 |
|  | SKILL.state | Yes | 0 |
| D: Canceled Order | All Runtimes | No | N/A |

### 5.4 Experiment 3: State Recovery

We test runtime resilience to silent external environment drift where the true world state is modified outside the agent's action loop (e.g., an external actor moves an inventory item).

**Results:** As shown in Table 3, history-based baselines hallucinate for 5 to 8 consecutive turns because obsolete facts in their prompt history overpower contradictory new observations. In sharp contrast, SKILL.state requires zero recovery steps: because its decisions depend on the current structured state, the state is updated immediately upon receiving the corrective alert.

**Table 4: Evaluation on Public Interactive Benchmarks using Gemini-3-Flash. SKILL.state achieves the highest task success rates while significantly reducing prompt sizes and cumulative token consumption.**

| Runtime | InterCode CTF — Pass@1 | InterCode CTF — Prompt | InterCode CTF — Tokens | $\tau$-Bench (Retail) — Pass Rate | $\tau$-Bench (Retail) — Prompt | $\tau$-Bench (Retail) — Tokens | $\tau$-Bench (Airline) — Pass Rate | $\tau$-Bench (Airline) — Prompt | $\tau$-Bench (Airline) — Tokens |
|---|---|---|---|---|---|---|---|---|---|---|
| Prompt (ReAct) | 43.2% | 1,909 | 977k | 48.2% | 2,819 | 4.48M | 21.8% | 5,100 | 4.85M |
| Memory (Summary) | 46.4% | 1,797 | 1.03M | 29.9% | 2,737 | 4.24M | 23.6% | 4,700 | 4.65M |
| Stateful (LangGraph) | 41.8% | 1,946 | 1.13M | 51.7% | 3,065 | 3.92M | 28.1% | 5,400 | 5.28M |
| SKILL.state | 54.2% | 813 | 387k | 58.3% | 3,325 | 3.47M | 32.4% | 2,800 | 2.88M |

### 5.5 Experiment 4: Public Interactive Benchmarks

To test generalizability on open-ended tasks with complex search, generation, and tool use, we evaluate SKILL.state on InterCode CTF and Sierra $\tau$-Bench.

**Results:** As shown in Table 4, SKILL.state achieves the highest task completion rates across all three benchmarks while substantially cutting cumulative token consumption. In InterCode CTF, maintaining explicit hypotheses and discovered flags in $\Sigma_{t}$ prevents the model from repeating failed commands, increasing pass@1 to 54.2% (+7.8 points over the strongest baseline and +12.4 points over Stateful) while cutting total tokens by 60.4% vs. ReAct and 65.9% vs. Stateful. In $\tau$-Bench Retail, SKILL.state leads with 58.3% pass rate at the lowest total token cost. In $\tau$-Bench Airline, where complex database responses cause baseline prompts to peak above 11,000 tokens/step, SKILL.state maintains a flat footprint of $\sim$2,800 tokens/step and achieves a 32.4% pass rate, saving 40.5% tokens vs. ReAct and 45.4% vs. Stateful.

**Table 5: Budget-Matched Controls on Warehouse ($T=100$, Gemini-3-Flash, Budget $\sim$1,800 tokens).**

| Runtime / Configuration | Score | Avg Prompt | Total Tokens |
|---|---|---|---|
| Full ReAct (Unbounded) | 0.84 | 36,362 | 1,245,413 |
| Truncated (Sliding Window) | 0.18 | 1,800 | 62,100 |
| Summary-capped | 0.52 | 1,840 | 63,400 |
| ReAct + LLMLingua | 0.22 | 1,810 | 62,350 |
| SKILL.state (Structured) | 0.94 | 1,905 | 65,408 |

### 5.6 Experiment 5: Budget-Matched Controls and Statistical Compression

To determine whether SKILL.state's performance gains stem merely from shorter prompts or from structured state representation, we evaluate budget-matched baselines on Warehouse ($T=100$, Gemini-3-Flash) pinned to the token budget of SKILL.state ($\sim$1,800 tokens). Full multi-horizon scaling across $T\in\{10,25,50,100\}$ is detailed in Appendix D.2.

**Results:** As shown in Table 5, all budget-matched compression baselines suffer catastrophic failure. Sliding-window truncation drops to 0.18 because critical early inventory allocations are evicted. LLMLingua drops to 0.22 because statistical entropy filtering removes seemingly redundant slot identifiers that are semantically vital. In contrast, SKILL.state achieves 0.94 score, demonstrating that structured state maintenance preserves exact relational dependencies that statistical compressors destroy.

### 5.7 Error Taxonomy for Open-Weight Models

On open-weight models (Gemma-4-31B at $T=100$, score 0.42), we analyze failure logs and categorize errors into three distinct modes:

1. **Premature State Overwrite / Deletion (68%):** The model accidentally omits existing keys during state update rather than merging in-place.
2. **Schema Comprehension / Type Coercion (20%):** Inconsistencies between expected nested lists and dictionaries.
3. **JSON Syntax / Formatting Slips (12%):** Malformed JSON delimiters or trailing commas.

This error distribution shows that small-model degradation stems from structured output adherence rather than reasoning capacity, motivating constrained decoding in future runtime iterations.

## 直訳

### 5.1 実験設定（Experimental Setup）

我々は SKILL.state を2つの系統のベースラインに対して評価する（正確なプロンプトテンプレートは Appendix A. Runtime Prompts を参照）。

**主要なランタイムパラダイム（Primary Runtime Paradigms）：**

1. **Prompt（ReAct 方式）：** すべての観測、中間の推論トレース、行動を、継続的に増大するトランスクリプトへ追記する（Yao et al., 2022）。
2. **Memory（要約方式）：** 過去の相互作用の自然言語要約（周期的に更新される）と併せて、直近3ステップの会話ウィンドウ（rolling 3-step conversational window）を保持する（Packer et al., 2023）。
3. **Stateful（LangGraph 方式）：** 完全なローリング会話トランスクリプト（full rolling conversational transcript）と併せて、構造化された状態ブロックをコンテキストウィンドウへ注入する。

**予算一致・圧縮の対照条件（Budget-Matched and Compression Controls）：**

1. **Truncated（スライディングウィンドウ）：** 固定のトークン予算内に収まる直近の相互作用ターンのみを保持する。
2. **Summary-capped：** 自然言語要約に対して厳格なトークン上限（hard token ceiling）を課す。
3. **ReAct + LLMLingua（Jiang et al., 2023）：** 予算を意識した小モデルのパープレキシティ圧縮（perplexity compression）を用いて、完全な履歴から目標予算までトークンを剪定（prune）する。

**基盤モデル（Underlying Models）：** 評価はプロプライエタリモデルとオープンウェイトモデルにわたって行われる。すなわち Gemini-3-Flash、Gemma-4-31B-it、Qwen-3-8B-it である。デコーディングは、決定論的な再現性（deterministic reproducibility）を確保するために、全実行にわたって温度（temperature）$0.0$、top-$p$ $1.0$ に制御される。

**統計的有意性（Statistical Significance）：** すべての合成実験は5つの異なる手続き生成シード（procedural generator seeds）で評価される。結果は平均 ± 標本標準偏差（mean $\pm$ sample standard deviation）として報告される。拡張されたホライズン（$T\geq 50$）における SKILL.state とベースラインの差は統計的に有意である（対応のある $t$ 検定（paired $t$-test）、$p<0.01$）。

### 5.2 実験1：長ホライズン実行スケーリング（Experiment 1: Long-Horizon Execution Scaling）

実行ホライズンを $T=10$ から $T=200$ ステップまでスケールさせながら、ランタイムの精度とコンテキストの膨張を評価する。

**結果：** Table 1 に示すように、SKILL.state は全ホライズンでベースラインの精度に匹敵するか上回りながら、平坦なプロンプトサイズ（$\sim$1,736–1,905 トークン）を維持する。対照的に、履歴追記型のベースラインは二次的なトークン蓄積 $\mathcal{O}(T^{2})$ に苦しむ。$T=100$ では、Stateful ベースラインが 1,062,387 トークンを消費するのに対し、SKILL.state はわずか 65,408 トークンしか消費しない（$16.2\times$ のトークン削減）。$T=200$ では、SKILL.state は 122k トークンを消費して 0.94 の精度を維持する一方、Memory ベースラインは 6.1M トークンに膨張する。Software Repository とオープンウェイトモデルの追加のスケーリング結果は Appendix D. Additional Results に詳述されている。

**Table 2：倉庫のノイズ頑健性（$T=50$、Gemini-3-Flash）。**（数値は原文の表の通り。上記「原文（English）」の Table 2 を参照）

![Table 2 切り抜き](../images/table2.png)

### 5.3 実験2：コンテキスト汚染（ノイズ頑健性）（Experiment 2: Context Corruption (Noise Robustness)）

実世界の実行環境は密な背景テレメトリ（background telemetry）を発する。我々はホライズンを $T=50$ に固定し、ターンあたり 5、20、50 件の率で妨害イベント（distractor events）（システムテレメトリ、無関係な git ブランチの活動、ルールの上書き（rule overrides））を注入する（調整の詳細は Appendix C. Noise Construction (Experiment 2) を参照）。

**結果：** Table 2 に示すように、標準の Prompt ランタイムは低ノイズでの 0.68 から高ノイズでの 0.53 へと急激に劣化する。対照的に SKILL.state は、妨害要素（distractors）が状態パッチ生成の過程でフィルタリングされ、その後のプロンプトに決して入らないため、すべてのノイズレベルで頑健なタスク完了（$\geq 0.97$）を維持する。

**Table 3：倉庫の状態回復（Gemini-3-Flash）。**（数値は原文の表の通り。上記「原文（English）」の Table 3 を参照）

![Table 3 切り抜き](../images/table3.png)

### 5.4 実験3：状態回復（Experiment 3: State Recovery）

真の世界状態がエージェントの行動ループの外側で変更される（例：外部のアクターが在庫アイテムを移動させる）ような、静かな外部環境ドリフト（silent external environment drift）に対するランタイムの回復力（resilience）をテストする。

**結果：** Table 3 に示すように、履歴ベースのベースラインは、プロンプト履歴の中の陳腐化した事実が矛盾する新しい観測を圧倒するため、5〜8ターン連続で幻覚（hallucinate）を起こす。対照的に SKILL.state は回復ステップをゼロ必要とする。その意思決定が現在の構造化状態に依存するため、修正のアラート（corrective alert）を受け取ると直ちに状態が更新されるからである。

**Table 4：Gemini-3-Flash を用いた公開インタラクティブベンチマークでの評価。SKILL.state はプロンプトサイズと累積トークン消費を大幅に削減しながら最高のタスク成功率を達成する。**（数値は原文の表の通り。上記「原文（English）」の Table 4 を参照）

![Table 4 切り抜き](../images/table4.png)

### 5.5 実験4：公開インタラクティブベンチマーク（Experiment 4: Public Interactive Benchmarks）

複雑な探索、生成、ツール利用を伴うオープンエンドなタスクでの汎化性能（generalizability）をテストするために、InterCode CTF と Sierra $\tau$-Bench で SKILL.state を評価する。

**結果：** Table 4 に示すように、SKILL.state は3つのベンチマークすべてで最高のタスク完了率を達成しつつ、累積トークン消費を大幅に削減する。InterCode CTF では、明示的な仮説と発見済みフラグを $\Sigma_{t}$ に保持することで、モデルが失敗したコマンドを繰り返すことを防ぎ、pass@1 を 54.2% まで高め（最強のベースラインに対して +7.8 ポイント、Stateful に対して +12.4 ポイント）、総トークンを ReAct 比で 60.4%、Stateful 比で 65.9% 削減する。$\tau$-Bench Retail では、SKILL.state は最も低い総トークンコストで 58.3% のパス率を達成して首位に立つ。$\tau$-Bench Airline では、複雑なデータベース応答によってベースラインのプロンプトが 11,000 トークン/ステップを超えてピークに達する一方で、SKILL.state は $\sim$2,800 トークン/ステップの平坦なフットプリントを維持し、32.4% のパス率を達成して、トークンを ReAct 比で 40.5%、Stateful 比で 45.4% 節約する。

**Table 5：倉庫における予算一致対照条件（$T=100$、Gemini-3-Flash、予算 $\sim$1,800 トークン）。**（数値は原文の表の通り。上記「原文（English）」の Table 5 を参照）

![Table 5 切り抜き](../images/table5.png)

### 5.6 実験5：予算一致対照条件と統計的圧縮（Experiment 5: Budget-Matched Controls and Statistical Compression）

SKILL.state の性能向上が、単にプロンプトが短いことに由来するのか、それとも構造化された状態表現に由来するのかを判断するために、SKILL.state のトークン予算（$\sim$1,800 トークン）に固定した予算一致ベースラインを Warehouse（$T=100$、Gemini-3-Flash）で評価する。$T\in\{10,25,50,100\}$ にわたる完全なマルチホライズンのスケーリングは Appendix D.2 に詳述されている。

**結果：** Table 5 に示すように、予算一致の圧縮ベースラインはすべて壊滅的な失敗（catastrophic failure）を起こす。スライディングウィンドウによる切り捨ては、重要で初期の在庫割り当てが追い出される（evicted）ため 0.18 まで低下する。LLMLingua は、統計的なエントロピーフィルタリング（statistical entropy filtering）が、一見冗長に見えるが意味的に不可欠なスロット識別子（slot identifiers）を除去してしまうため 0.22 まで低下する。対照的に SKILL.state は 0.94 のスコアを達成し、構造化された状態保持が、統計的圧縮器（statistical compressors）が破壊してしまう正確な関係依存性（exact relational dependencies）を保存することを示している。

### 5.7 オープンウェイトモデルのエラー分類（Error Taxonomy for Open-Weight Models）

オープンウェイトモデル（Gemma-4-31B、$T=100$、スコア 0.42）において、失敗ログを分析し、エラーを3つの異なるモードに分類する。

1. **早期の状態上書き／削除（Premature State Overwrite / Deletion）（68%）：** モデルがインプレースのマージ（merging in-place）を行わず、状態更新の際に既存のキーを誤って省略してしまう。
2. **スキーマ理解／型強制（Schema Comprehension / Type Coercion）（20%）：** 期待されるネストしたリストと辞書の間の不整合。
3. **JSON 構文／書式のミス（JSON Syntax / Formatting Slips）（12%）：** 不正な形式の JSON 区切り文字（malformed JSON delimiters）や末尾のカンマ（trailing commas）。

このエラー分布は、小モデルの劣化が推論能力（reasoning capacity）ではなく構造化出力への準拠（structured output adherence）に起因することを示しており、将来のランタイムの反復における制約付きデコーディング（constrained decoding）の動機となる。

## 章まとめ

- 実験設定：ベースラインは主要パラダイム3種（Prompt/ReAct、Memory/要約、Stateful/LangGraph）と予算一致・圧縮対照3種（スライディングウィンドウ、Summary-capped、ReAct+LLMLingua）。モデルは Gemini-3-Flash、Gemma-4-31B-it、Qwen-3-8B-it。温度0.0・top-p 1.0、合成実験は5シード、$T\geq 50$ での差は $p<0.01$ で有意。
- 実験1（スケーリング）：SKILL.state はプロンプト約1,736–1,905トークンで平坦。T=100 で 65,408 トークン（Stateful の 1/16.2）、T=200 でも精度0.94を維持。
- 実験2（ノイズ）：Prompt は 0.68→0.53 に劣化する一方、SKILL.state は全レベルで 0.97 以上。妨害要素は状態パッチ生成時に除かれ、後のプロンプトに入らないため。
- 実験3（状態回復）：履歴型は外部ドリフト後に5〜8ターンの幻覚ラグがあるが、SKILL.state は回復ステップ0。
- 実験4（公開ベンチマーク）：InterCode CTF pass@1 54.2%、$\tau$-Bench Retail 58.3%、Airline 32.4% とすべて首位で、トークンも大幅削減。
- 実験5（予算一致）：同じ約1,800トークン予算では圧縮型は 0.18〜0.52 に崩壊し、SKILL.state のみ 0.94。「短さ」ではなく「構造化状態」が効いていることの証拠と位置づけられる。
- エラー分類（オープンウェイト）：失敗の68%は早期の状態上書き／削除、20%はスキーマ・型、12%はJSON構文。小モデルの弱点は推論能力ではなく構造化出力への準拠にある。
