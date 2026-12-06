# Appendix C Additional Ablation Studies（付録C：追加のアブレーション研究）

## 原文（English）

### C.1 Effect of Number of Training Steps

Figure 5 presents MNLI Dev accuracy after fine-tuning from a checkpoint that has been pre-trained for $k$ steps. This allows us to answer the following questions:

> **Figure 5:** Ablation over number of training steps. This shows the MNLI accuracy after fine-tuning, starting from model parameters that have been pre-trained for $k$ steps. The x-axis is the value of $k$. (Figure axes, as extracted: Pre-training Steps (Thousands) 200 / 400 / 600 / 800 / 1,000; MNLI Dev Accuracy 75–85; series: BERT${}_{\textsc{BASE}}$ (Masked LM) and BERT${}_{\textsc{BASE}}$ (Left-to-Right).)

1. **Question:** Does BERT really need such a large amount of pre-training (128,000 words/batch * 1,000,000 steps) to achieve high fine-tuning accuracy?
   **Answer:** Yes, BERT${}_{\textsc{BASE}}$ achieves almost 1.0% additional accuracy on MNLI when trained on 1M steps compared to 500k steps.

2. **Question:** Does MLM pre-training converge slower than LTR pre-training, since only 15% of words are predicted in each batch rather than every word?
   **Answer:** The MLM model does converge slightly slower than the LTR model. However, in terms of absolute accuracy the MLM model begins to outperform the LTR model almost immediately.

### C.2 Ablation for Different Masking Procedures

In Section 3.1, we mention that BERT uses a mixed strategy for masking the target tokens when pre-training with the masked language model (MLM) objective. The following is an ablation study to evaluate the effect of different masking strategies.

Note that the purpose of the masking strategies is to reduce the mismatch between pre-training and fine-tuning, as the [MASK] symbol never appears during the fine-tuning stage. We report the Dev results for both MNLI and NER. For NER, we report both fine-tuning and feature-based approaches, as we expect the mismatch will be amplified for the feature-based approach as the model will not have the chance to adjust the representations.

**Table 8: Ablation over different masking strategies.**

| Masking Rates: Mask | Same | Rnd | MNLI (Fine-tune) | NER (Fine-tune) | NER (Feature-based) |
|---|---|---|---|---|---|
| 80% | 10% | 10% | 84.2 | 95.4 | 94.9 |
| 100% | 0% | 0% | 84.3 | 94.9 | 94.0 |
| 80% | 0% | 20% | 84.1 | 95.2 | 94.6 |
| 80% | 20% | 0% | 84.4 | 95.2 | 94.7 |
| 0% | 20% | 80% | 83.7 | 94.8 | 94.6 |
| 0% | 0% | 100% | 83.6 | 94.9 | 94.6 |

The results are presented in Table 8. In the table, Mask means that we replace the target token with the [MASK] symbol for MLM; Same means that we keep the target token as is; Rnd means that we replace the target token with another random token.

The numbers in the left part of the table represent the probabilities of the specific strategies used during MLM pre-training (BERT uses 80%, 10%, 10%). The right part of the paper represents the Dev set results. For the feature-based approach, we concatenate the last 4 layers of BERT as the features, which was shown to be the best approach in Section 5.3.

From the table it can be seen that fine-tuning is surprisingly robust to different masking strategies. However, as expected, using only the Mask strategy was problematic when applying the feature-based approach to NER. Interestingly, using only the Rnd strategy performs much worse than our strategy as well.

## 直訳

### C.1 訓練ステップ数の効果（Effect of Number of Training Steps）

図5（Figure 5）は、$k$ ステップ事前学習されたチェックポイントからファインチューニングした後のMNLI Dev精度を提示する。これにより、以下の質問に答えることができる：

> **図5（Figure 5）：** 訓練ステップ数に関するアブレーション。これは、$k$ ステップ事前学習されたモデルパラメータから出発してファインチューニングした後のMNLI精度を示す。x軸は $k$ の値である。（図の軸は抽出された通り：事前学習ステップ数（千）200 / 400 / 600 / 800 / 1,000；MNLI Dev精度 75–85；系列は BERT${}_{\textsc{BASE}}$（Masked LM）と BERT${}_{\textsc{BASE}}$（Left-to-Right）。）

1. **質問（Question）：** BERTは本当に、高いファインチューニング精度を達成するために、これほど大量の事前学習（128,000単語/バッチ * 1,000,000ステップ）を必要とするのか？
   **答え（Answer）：** はい。BERT${}_{\textsc{BASE}}$ は、500kステップで訓練された場合と比べて、1Mステップで訓練されるとMNLIでほぼ1.0%の追加の精度を達成する。

2. **質問（Question）：** MLMの事前学習は、各バッチですべての単語ではなく15%の単語しか予測しないため、LTRの事前学習より収束が遅いのか？
   **答え（Answer）：** MLMモデルはLTRモデルよりわずかに遅く収束する。しかし、絶対精度の点では、MLMモデルはほぼ即座にLTRモデルを上回り始める。

### C.2 異なるマスキング手続きに関するアブレーション（Ablation for Different Masking Procedures）

第3.1節では、BERTがマスク化言語モデル（MLM）の目的で事前学習する際、目標トークンのマスキングに混合戦略を用いることを述べた。以下は、異なるマスキング戦略の効果を評価するためのアブレーション研究である。

マスキング戦略の目的は、[MASK]記号がファインチューニング段階では決して現れないため、事前学習とファインチューニングの間のミスマッチを減らすことであることに注意されたい。我々は、MNLIとNERの両方についてDev結果を報告する。NERについては、ファインチューニングと特徴量ベースの両方のアプローチを報告する。なぜなら、モデルが表現を調整する機会を持たないため、ミスマッチは特徴量ベースのアプローチで増幅されると予想されるからである。

**表8（Table 8）：異なるマスキング戦略に関するアブレーション。**

![Table 8 切り抜き](../images/table8.png)

（数値は原文の Table 8 を参照。BERTの 80% / 10% / 10% は MNLI 84.2、NER Fine-tune 95.4、NER Feature-based 94.9。Mask 100% は Feature-based が94.0へ低下する。）

結果は Table 8 に提示される。表において、Maskは、MLMのために目標トークンを[MASK]記号で置き換えることを意味し；Sameは、目標トークンをそのまま保持することを意味し；Rndは、目標トークンを別のランダムなトークンで置き換えることを意味する。

表の左側の数字は、MLMの事前学習中に用いられる特定の戦略の確率を表す（BERTは80%、10%、10%を用いる）。論文の右側はDevセットの結果を表す。特徴量ベースのアプローチについては、第5.3節で最良のアプローチであることが示されたように、BERTの最後の4層を特徴量として連結する。

表から、ファインチューニングは異なるマスキング戦略に対して驚くほど頑健（robust）であることが分かる。しかし、予想通り、Mask戦略のみを用いることは、特徴量ベースのアプローチをNERに適用する際に問題があった。興味深いことに、Rnd戦略のみを用いることも、我々の戦略よりはるかに悪い性能を示す。

## 章まとめ

- C.1：事前学習ステップ数を増やすとMNLI精度は上がり続け、1Mステップは500kステップ比でほぼ+1.0%。MLMの収束はLTRよりわずかに遅いが、絶対精度ではほぼ最初からLTRを上回る（Figure 5）。
- C.2：マスキング配分（Mask／Same／Rnd）のアブレーション（Table 8）。ファインチューニングは配分の違いに驚くほど頑健で、BERTの80%／10%／10%は MNLI 84.2。
- Mask 100%はファインチューニングでは問題が小さいが、特徴量ベースのNERでは94.9→94.0へ低下し、ミスマッチの影響が表れる。
- Rndのみ（0%／0%／100%）も MNLI 83.6 と悪化する。混合戦略に意味があることが示される。
