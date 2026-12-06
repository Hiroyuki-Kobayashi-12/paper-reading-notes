# Appendix D. Additional Results（付録D：追加結果）

## 原文（English）

**Table 6: Software Repository Long-Horizon Execution Scaling using Gemini-3-Flash. Baseline runtimes suffer catastrophic $O(N^{2})$ context collapse, whereas SKILL.state maintains an $O(1)$ prompt footprint.**

| Horizon | Runtime | Score | Avg Prompt Size | Total Tokens Consumed |
|---|---|---|---|---|
| 10 | Prompt | 0.89 ±0.11 | 3,411 ±197 | 11,670 ±841 |
|  | Memory | 0.93 ±0.09 | 4,379 ±234 | 15,732 ±562 |
|  | Stateful | 1.00 ±0.00 | 4,200 ±321 | 14,120 ±318 |
|  | SKILL.state | 1.00 ±0.00 | 2,298 ±134 | 7,608 ±149 |
| 25 | Prompt | 0.84 ±0.05 | 11,754 ±608 | 111,970 ±3,314 |
|  | Memory | 0.89 ±0.07 | 9,399 ±317 | 94,629 ±2,839 |
|  | Stateful | 0.94 ±0.03 | 14,016 ±586 | 128,702 ±3,863 |
|  | SKILL.state | 0.88 ±0.08 | 2,545 ±556 | 21,920 ±431 |
| 50 | Prompt | 0.71 ±0.14 | 23,136 ±911 | 462,118 ±13,764 |
|  | Memory | 0.65 ±0.12 | 35,550 ±2,412 | 688,182 ±23,539 |
|  | Stateful | 0.74 ±0.08 | 31,166 ±3,231 | 577,027 ±27,293 |
|  | SKILL.state | 0.86 ±0.04 | 2,545 ±63 | 45,100 ±894 |
| 100 | Prompt | 0.53 ±0.16 | 46,270 ±1,847 | 1,848,500 ±55,391 |
|  | Memory | 0.57 ±0.05 | 71,100 ±5,836 | 2,752,700 ±82,467 |
|  | Stateful | 0.63 ±0.10 | 62,330 ±2,488 | 2,308,000 ±35,183 |
|  | SKILL.state | 0.78 ±0.08 | 2,545 ±471 | 90,200 ±2,792 |

**Table 7: Gemma-4-31b-it Warehouse Scaling.**

| Horizon | Runtime | Score ± SD | Avg Prompt ± SD | Total Tokens ± SD |
|---|---|---|---|---|
| 10 Steps | Prompt | 0.90 ± 3.1% | 3,145 ± 242 | 9,092 ± 1,231 |
|  | Memory | 0.85 ± 4.2% | 2,611 ± 138 | 7,330 ± 838 |
|  | Stateful | 0.90 ± 2.8% | 3,191 ± 149 | 9,144 ± 518 |
|  | SKILL.state | 0.98 ± 1.5% | 2,116 ± 212 | 6,814 ± 875 |
| 25 Steps | Prompt | 0.64 ± 5.4% | 5,720 ± 182 | 41,697 ± 1,610 |
|  | Memory | 0.72 ± 4.8% | 3,990 ± 362 | 28,933 ± 412 |
|  | Stateful | 0.76 ± 4.1% | 5,714 ± 282 | 39,314 ± 585 |
|  | SKILL.state | 0.84 ± 3.6% | 2,080 ± 114 | 16,302 ± 2,190 |
| 50 Steps | Prompt | 0.31 ± 6.2% | 10,809 ± 352 | 151,845 ± 2,150 |
|  | Memory | 0.41 ± 5.8% | 7,217 ± 316 | 114,113 ± 1,620 |
|  | Stateful | 0.55 ± 5.1% | 11,083 ± 262 | 155,164 ± 2,210 |
|  | SKILL.state | 0.68 ± 3.9% | 2,113 ± 176 | 33,762 ± 1,385 |
| 100 Steps | Prompt | 0.21 ± 4.7% | 27,686 ± 412 | 923,164 ± 12,400 |
|  | Memory | 0.24 ± 4.2% | 18,537 ± 229 | 701,954 ± 9,850 |
|  | Stateful | 0.42 ± 4.5% | 20,210 ± 822 | 557,968 ± 8,100 |
|  | SKILL.state | 0.42 ± 4.1% | 2,105 ± 216 | 65,480 ± 1,258 |

**Table 8: Qwen 3-8b-it Warehouse Scaling.**

| Horizon | Runtime | Score ± SD | Avg Prompt ± SD | Total Tokens ± SD |
|---|---|---|---|---|
| 10 Steps | Prompt | 0.84 ± 3.8% | 3,150 ± 245 | 9,150 ± 1,250 |
|  | Memory | 0.80 ± 4.5% | 2,640 ± 145 | 7,420 ± 860 |
|  | Stateful | 0.84 ± 3.4% | 3,210 ± 155 | 9,210 ± 540 |
|  | SKILL.state | 0.94 ± 2.1% | 2,120 ± 215 | 6,920 ± 890 |
| 25 Steps | Prompt | 0.54 ± 6.1% | 5,790 ± 195 | 42,450 ± 1,680 |
|  | Memory | 0.62 ± 5.4% | 4,050 ± 375 | 29,640 ± 440 |
|  | Stateful | 0.66 ± 4.8% | 5,780 ± 295 | 39,950 ± 610 |
|  | SKILL.state | 0.76 ± 4.2% | 2,088 ± 120 | 16,680 ± 2,240 |
| 50 Steps | Prompt | 0.24 ± 6.5% | 10,950 ± 365 | 154,200 ± 2,280 |
|  | Memory | 0.33 ± 6.1% | 7,320 ± 330 | 116,400 ± 1,710 |
|  | Stateful | 0.44 ± 5.7% | 11,210 ± 280 | 158,300 ± 2,340 |
|  | SKILL.state | 0.58 ± 4.5% | 2,118 ± 185 | 34,510 ± 1,420 |
| 100 Steps | Prompt | 0.15 ± 5.1% | 28,150 ± 430 | 941,500 ± 12,800 |
|  | Memory | 0.18 ± 4.6% | 18,840 ± 245 | 718,200 ± 10,200 |
|  | Stateful | 0.31 ± 4.9% | 20,580 ± 850 | 569,400 ± 8,450 |
|  | SKILL.state | 0.34 ± 4.6% | 2,110 ± 220 | 66,850 ± 1,310 |

**Table 9: Software Repository Experiment 2 i.e. Noise Robustness. Evaluation of runtime resilience to irrelevant syslog telemetry (Condition 1) during a 50-step horizon using Gemini-3-Flash.**

| Noise Level | Runtime | Score |
|---|---|---|
| 0 Events (Baseline) | Prompt | 0.76 |
|  | Memory | 0.85 |
|  | Stateful | 0.88 |
|  | SKILL.state | 0.90 |
| 5 Events (Low) | Prompt | 0.62 |
|  | Memory | 0.85 |
|  | Stateful | 0.86 |
|  | SKILL.state | 0.88 |
| 20 Events (Medium) | Prompt | 0.48 |
|  | Memory | 0.83 |
|  | Stateful | 0.85 |
|  | SKILL.state | 0.86 |
| 50 Events (High) | Prompt | 0.11 |
|  | Memory | 0.74 |
|  | Stateful | 0.78 |
|  | SKILL.state | 0.80 |

### D.1 Software Repository State Recovery Experiment 3 using Gemini-3-Flash

**Table 10: Software Repository State Recovery (Env 2, Exp 3). Comparison of hallucination lag (recovery steps) when the repository state is altered via unstructured alerts.**

| Scenario | Runtime | Success | Recovery Steps |
|---|---|---|---|
| A: Force Push | Prompt | Yes | 12 |
|  | Memory | Yes | 8 |
|  | Stateful | Yes | 10 |
|  | SKILL.state | Yes | 0 |
| B: Flaky CI Test | Prompt | Yes | 14 |
|  | Memory | Yes | 9 |
|  | Stateful | Yes | 11 |
|  | SKILL.state | Yes | 0 |
| C: PR Closed | All Runtimes | No | N/A |

### D.2 Extended Budget-Matched Scaling across Horizons

Table 11 presents the full multi-horizon scaling results for the budget-matched control configurations on the Warehouse environment ($T\in\{10,25,50,100\}$, Gemini-3-Flash), evaluated across 5 environmental seeds. While all budget-matched runtimes perform comparably at short horizons ($T=10$), sliding-window truncation and statistical perplexity compression (LLMLingua) experience catastrophic accuracy collapse as horizon length increases, whereas SKILL.state maintains robust performance across all horizons.

**Table 11: Extended Budget-Matched Scaling on Warehouse across Horizons (Gemini-3-Flash, Target Budget $\sim$1,800 tokens, Score $\pm$ SD across 5 seeds).**

| Horizon ($T$) | SKILL.state | Summary-capped | Truncated (Window) | ReAct + LLMLingua | ReAct (Full) |
|---|---|---|---|---|---|
| 10 | 1.00 ±0.00 | 0.92 ±0.03 | 0.90 ±0.04 | 0.88 ±0.04 | 0.90 ±0.02 |
| 25 | 1.00 ±0.00 | 0.76 ±0.04 | 0.62 ±0.05 | 0.60 ±0.05 | 0.92 ±0.02 |
| 50 | 0.96 ±0.01 | 0.64 ±0.05 | 0.35 ±0.06 | 0.38 ±0.06 | 0.88 ±0.04 |
| 100 | 0.94 ±0.01 | 0.52 ±0.05 | 0.18 ±0.05 | 0.22 ±0.05 | 0.84 ±0.07 |

## 直訳

**Table 6：Gemini-3-Flash を用いた Software Repository の長ホライズン実行スケーリング。ベースラインのランタイムは壊滅的な $O(N^{2})$ のコンテキスト崩壊に苦しむのに対し、SKILL.state は $O(1)$ のプロンプトフットプリントを維持する。**（数値は原文の表の通り。上記「原文（English）」の Table 6 を参照）

![Table 6 切り抜き](../images/table6.png)

**Table 7：Gemma-4-31b-it の倉庫スケーリング。**（数値は原文の表の通り。上記「原文（English）」の Table 7 を参照）

![Table 7 切り抜き](../images/table7.png)

**Table 8：Qwen 3-8b-it の倉庫スケーリング。**（数値は原文の表の通り。上記「原文（English）」の Table 8 を参照）

![Table 8 切り抜き](../images/table8.png)

**Table 9：Software Repository の実験2、すなわちノイズ頑健性。Gemini-3-Flash を用いた50ステップホライズンにおける、無関係な syslog テレメトリ（Condition 1）に対するランタイムの回復力の評価。**（数値は原文の表の通り。上記「原文（English）」の Table 9 を参照）

![Table 9 切り抜き](../images/table9.png)

### D.1 Gemini-3-Flash を用いた Software Repository の状態回復（実験3）

**Table 10：Software Repository の状態回復（Env 2、Exp 3）。リポジトリの状態が非構造化アラートによって変更された際の、幻覚ラグ（hallucination lag）（回復ステップ数）の比較。**（数値は原文の表の通り。上記「原文（English）」の Table 10 を参照）

![Table 10 切り抜き](../images/table10.png)

### D.2 ホライズンにわたる拡張予算一致スケーリング（Extended Budget-Matched Scaling across Horizons）

Table 11 は、Warehouse 環境における予算一致対照条件構成の完全なマルチホライズンスケーリング結果を示す（$T\in\{10,25,50,100\}$、Gemini-3-Flash、5つの環境シードで評価）。すべての予算一致ランタイムは短いホライズン（$T=10$）では同等の性能を示す一方で、スライディングウィンドウによる切り捨てと統計的パープレキシティ圧縮（LLMLingua）は、ホライズンが長くなるにつれて壊滅的な精度崩壊（catastrophic accuracy collapse）を経験するのに対し、SKILL.state は全ホライズンで頑健な性能を維持する。

**Table 11：ホライズンにわたる倉庫での拡張予算一致スケーリング（Gemini-3-Flash、目標予算 $\sim$1,800 トークン、5シードにわたるスコア ± SD）。**（数値は原文の表の通り。上記「原文（English）」の Table 11 を参照）

![Table 11 切り抜き](../images/table11.png)

## 章まとめ

- Table 6（Software Repository、Gemini-3-Flash）：履歴型は T=100 でスコア 0.53〜0.63・総トークン最大 2,752,700 まで崩れるが、SKILL.state は 0.78・90,200 トークンで、プロンプトは約2,545で平坦。
- Table 7（Gemma-4-31B-it、Warehouse）：全ランタイムが Gemini より低く、T=100 では SKILL.state と Stateful が 0.42 で並ぶ。SKILL.state のプロンプトは約2,105で平坦だが、精度面の優位は小さい。
- Table 8（Qwen-3-8B-it、Warehouse）：T=100 で SKILL.state 0.34 が最良だが全体に低く、小モデルでは絶対性能が大きく落ちることが分かる。
- Table 9（Software Repository のノイズ頑健性）：ノイズ50件で Prompt は 0.11 まで崩壊する一方、SKILL.state は 0.80 を維持。
- Table 10（Software Repository の状態回復）：SKILL.state は回復ステップ0、履歴型は 8〜14ステップの幻覚ラグ。シナリオC（PR Closed）は全ランタイム失敗。
- Table 11（拡張予算一致）：短ホライズンでは差が小さいが、T=100 では SKILL.state 0.94 に対し Summary-capped 0.52、Truncated 0.18、LLMLingua 0.22 と、圧縮型の崩壊がホライズンとともに進むことが確認できる。
