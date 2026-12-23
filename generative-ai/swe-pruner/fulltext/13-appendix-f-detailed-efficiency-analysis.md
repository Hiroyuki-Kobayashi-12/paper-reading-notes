# Appendix F: Detailed Efficiency Analysis（効率の詳細分析）

## 原文（English）

| Model | 64 | 128 | 512 | 2048 | 8192 |
|---|---|---|---|---|---|
| Qwen3-0.6B | 26.18 | 26.31 | 32.00 | 29.64 | 76.73 |
| Qwen3-4B | 64.75 | 97.24 | 104.93 | 99.10 | 241.97 |
| Qwen3-14B | 97.17 | 78.11 | 143.65 | 129.97 | 529.45 |
| Qwen3-32B | 73.99 | 55.46 | 84.01 | 274.22 | 1188.67 |
| SWE-Pruner | 44.70 | 43.91 | 42.05 | 49.05 | 102.00 |

Table 6: Average TTFT (ms) for different models and input lengths. SWE-Pruner maintains consistently low latency across all sequence lengths.

![Table 6 切り抜き](../images/table6.svg)

To complement the efficiency analysis in Section 5.3, we provide detailed first token latency measurements across different models and input lengths. Table 6 presents a comprehensive comparison demonstrating how SWE-Pruner maintains stable and low latency across various sequence lengths compared to larger generative models.

The latency analysis reveals critical insights for practical agent deployments. At 8192 tokens, SWE-Pruner achieves 102.00ms TTFT—a $7.5\times$ speedup compared to Qwen3-32B (1188.67ms) and $5.2\times$ compared to Qwen3-14B (529.45ms)—while exhibiting sublinear scaling ($2.1\times$ increase from 2048 to 8192 tokens vs. Qwen3-32B's $14.1\times$). Crucially, in real-world deployments with closed-source models like Claude Sonnet 4.5, API latency typically ranges from 500ms to several seconds per request, making our pruning overhead (40–50ms) less than 10% of typical roundtrip times. This marginal cost is amortized many times over through 23–54% token reductions (Table 1), yielding proportional savings in both inference time and API costs. Combined with 18.3–25.7% reductions in interaction rounds across models, the efficiency gains compound throughout multi-turn agent trajectories, delivering substantial end-to-end improvements despite the upfront pruning cost.

## 直訳

| モデル | 64 | 128 | 512 | 2048 | 8192 |
|---|---|---|---|---|---|
| Qwen3-0.6B | 26.18 | 26.31 | 32.00 | 29.64 | 76.73 |
| Qwen3-4B | 64.75 | 97.24 | 104.93 | 99.10 | 241.97 |
| Qwen3-14B | 97.17 | 78.11 | 143.65 | 129.97 | 529.45 |
| Qwen3-32B | 73.99 | 55.46 | 84.01 | 274.22 | 1188.67 |
| SWE-Pruner | 44.70 | 43.91 | 42.05 | 49.05 | 102.00 |

表6：異なるモデルと入力長に対する平均TTFT（ms）。SWE-Prunerはすべての系列長にわたって一貫して低いレイテンシを維持する。列見出しは入力長である。

![Table 6 切り抜き](../images/table6.svg)

5.3節の効率分析を補完するため、異なるモデルと入力長にわたる詳細な初回トークンレイテンシの測定値を提供する。表6は、より大きな生成モデルと比較して、SWE-Prunerがさまざまな系列長にわたって安定した低いレイテンシを維持することを示す包括的な比較を提示する。

レイテンシ分析は、実用的なエージェント展開にとって重要な洞察を明らかにする。8192トークンでは、SWE-Prunerは102.00msのTTFTを達成する。これはQwen3-32B（1188.67ms）と比較して $7.5\times$ の高速化、Qwen3-14B（529.45ms）と比較して $5.2\times$ の高速化であり、劣線形のスケーリングを示す（2048から8192トークンで $2.1\times$ の増加、対してQwen3-32Bは $14.1\times$）。重要なことに、Claude Sonnet 4.5のようなクローズドソースモデルを用いる実世界の展開では、APIレイテンシは通常リクエストあたり500msから数秒の範囲であるため、我々のプルーニングオーバーヘッド（40–50ms）は典型的なラウンドトリップ時間の10%未満になる。この限界コストは、23–54%のトークン削減（表1）によって何倍にも償却され、推論時間とAPIコストの両方で比例した節約をもたらす。モデル全体で18.3–25.7%の対話ラウンド削減と組み合わさることで、効率の利得はマルチターンのエージェント軌跡を通じて複利的に積み重なり、前段のプルーニングコストにもかかわらず、大幅なエンドツーエンドの改善をもたらす。

## 章まとめ

- 表6は入力長64〜8192に対する各モデルの平均TTFT（ms）で、SWE-Prunerは42.05〜102.00msと安定して低い。
- 8192トークンではSWE-Prunerが102.00msで、Qwen3-32B（1188.67ms）比 $7.5\times$、Qwen3-14B（529.45ms）比 $5.2\times$ の高速化と主張される。
- 2048→8192トークンでの増加はSWE-Prunerが $2.1\times$ と劣線形で、Qwen3-32Bの $14.1\times$ と対比される。
- プルーニングオーバーヘッド40–50msは、500ms〜数秒のAPIレイテンシに対して10%未満であり、23–54%のトークン削減で償却される。
- 18.3–25.7%のラウンド削減と合わさり、マルチターン軌跡全体で効率利得が積み重なると結論づけられる。

## 確認メモ

- 表6の列見出し「Input Length」は抽出テキストで2行に分かれていたため、入力長の値（64、128、512、2048、8192）を列見出しとして再現し、直訳側のキャプションにその旨を補った。
- 本文の倍率は表の値から単純計算した値と一致しない箇所がある（例：1188.67 / 102.00 ≒ 11.7倍で本文は $7.5\times$、Qwen3-32Bの2048→8192は274.22→1188.67で約4.3倍だが本文は $14.1\times$）。数値はすべて原文通り収録した。
