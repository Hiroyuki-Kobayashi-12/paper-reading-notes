# Appendix B: Model Architecture and Inference Details（モデル構造と推論の詳細）

## 原文（English）

Figure 6: SWE-Pruner Model Architecture. The model consists of a lightweight reranker backbone with multi-layer feature fusion, followed by dual heads for pruning and reranking. The pruning head employs a CRF layer to model structured retention decisions, while the reranking head produces document-level relevance scores.

![Figure 6 切り抜き](../images/fig6.png)

### B.1 Model Architecture

The neural skimmer extends the Qwen3-Reranker-0.6B backbone with two specialized heads: a CRF-based pruning head for line-level filtering and a reranking head for document-level scoring. An overview of the architecture is shown in Figure 6.

**Multi-Layer Feature Fusion.**

To capture representations at different semantic levels, we extract and concatenate hidden states from three intermediate layers (layers 7, 14, and 28) of the backbone. These fused features are processed through a self-attention block followed by a multi-head attention layer (8 heads, hidden size 256) to refine contextual representations.

**CRF-Based Pruning Head.**

The pruning head formulates line-level retention as a structured sequence labeling problem using a Conditional Random Field. Let $\mathbf{x}$ denote the input token sequence and $\mathbf{y}$ the corresponding label sequence in space $\mathcal{Y}=\{\text{retain},\text{prune}\}$. The CRF negative log-likelihood is:

$$\mathcal{L}_{\text{CRF-NLL}}(\mathbf{x},\mathbf{y})=\log Z(\mathbf{x})-\text{score}(\mathbf{x},\mathbf{y}) \tag{5}$$

where the score function combines emission and transition potentials:

$$\text{score}(\mathbf{x},\mathbf{y})=\text{start}_{y_{1}}+\sum_{t=1}^{T}\text{emissions}_{t,y_{t}}+\sum_{t=2}^{T}\text{transitions}_{y_{t},y_{t-1}}+\text{end}_{y_{T}} \tag{6}$$

and the partition function normalizes over all possible label sequences:

$$\log Z(\mathbf{x})=\log\sum_{\mathbf{y}^{\prime}\in\mathcal{Y}}\exp(\text{score}(\mathbf{x},\mathbf{y}^{\prime})) \tag{7}$$

Emissions $\mathbf{E}_{t}=\text{MLP}(\mathbf{h}_{t})\in\mathbb{R}^{2}$ represent local confidence for each token, while transitions $\mathbf{T}\in\mathbb{R}^{2\times 2}$ capture dependencies between adjacent decisions. This structured formulation encourages coherent pruning patterns that respect syntactic boundaries.

**Reranking Head.**

The reranking head reuses the original language modeling head from Qwen3-Reranker, producing a scalar relevance score for the entire document via mean squared error against teacher-provided scores.

### B.2 Inference Strategy

During inference, the pruning head computes token-level scores through forward propagation, which are then aggregated to line-level scores via averaging (as detailed in Algorithm 1). The CRF layer applies Viterbi decoding to find the optimal label sequence, ensuring structurally coherent pruning decisions. Lines are retained if their average token score exceeds the threshold $\tau=0.5$. The reranking head simultaneously produces document-level scores, enabling the system to perform both granular pruning and coarse-grained relevance assessment in a single forward pass.

**Algorithm 1: Token Scoring and Line-level Aggregation**

```
Input: text X = {x1, x2, ..., xn}, token-level scoring model f(·), threshold τ
Output: Set of kept lines L_kept
1:  L_kept = ∅
2:  Compute token scores S = {s1, s2, ..., sn} where si = f(xi)
3:  for each line li ∈ X do
4:      Let Ti be the set of tokens in line li
5:      Compute line score s̄i = (1/|Ti|) Σ_{t∈Ti} st
6:      if s̄i > τ then
7:          L_kept ← L_kept ∪ {li}
8:      end if
9:  end for
10: return L_kept
```

Algorithm 1 summarizes the complete scoring and aggregation pipeline. The algorithm first computes token-level relevance scores for all input tokens (Step 2), then iterates through each line to aggregate token scores via averaging (Steps 4-7), and finally applies the threshold-based retention criterion (Step 8) to produce the final set of kept lines.

## 直訳

図6：SWE-Prunerのモデル構造。このモデルは、多層特徴融合を伴う軽量なリランカーバックボーンと、それに続く刈り込み用とリランキング用の2つのヘッドから構成される。刈り込みヘッドは構造化された保持判断をモデル化するためにCRF層を用い、リランキングヘッドは文書レベルの関連性スコアを生成する。

![Figure 6 切り抜き](../images/fig6.png)

### B.1 モデル構造

ニューラルスキマーは、Qwen3-Reranker-0.6Bバックボーンを、行レベルのフィルタリングのためのCRFに基づく刈り込みヘッドと、文書レベルのスコアリングのためのリランキングヘッドという2つの専用ヘッドで拡張する。構造の概要を図6に示す。

**多層特徴融合（Multi-Layer Feature Fusion）。**

異なる意味レベルの表現を捉えるため、我々はバックボーンの3つの中間層（第7層、第14層、第28層）から隠れ状態を抽出して連結する。これらの融合された特徴は、自己注意ブロックと、それに続くマルチヘッド注意層（8ヘッド、隠れサイズ256）を通じて処理され、文脈表現が洗練される。

**CRFに基づく刈り込みヘッド（CRF-Based Pruning Head）。**

刈り込みヘッドは、条件付きランダム場（Conditional Random Field）を用いて、行レベルの保持を構造化系列ラベリング問題として定式化する。$\mathbf{x}$ を入力トークン系列、$\mathbf{y}$ を空間 $\mathcal{Y}=\{\text{retain},\text{prune}\}$ における対応するラベル系列とする。CRFの負の対数尤度は次の通りである。

$$\mathcal{L}_{\text{CRF-NLL}}(\mathbf{x},\mathbf{y})=\log Z(\mathbf{x})-\text{score}(\mathbf{x},\mathbf{y}) \tag{5}$$

ここでスコア関数は放出ポテンシャルと遷移ポテンシャルを組み合わせる。

$$\text{score}(\mathbf{x},\mathbf{y})=\text{start}_{y_{1}}+\sum_{t=1}^{T}\text{emissions}_{t,y_{t}}+\sum_{t=2}^{T}\text{transitions}_{y_{t},y_{t-1}}+\text{end}_{y_{T}} \tag{6}$$

そして分配関数は、可能なすべてのラベル系列にわたって正規化する。

$$\log Z(\mathbf{x})=\log\sum_{\mathbf{y}^{\prime}\in\mathcal{Y}}\exp(\text{score}(\mathbf{x},\mathbf{y}^{\prime})) \tag{7}$$

放出 $\mathbf{E}_{t}=\text{MLP}(\mathbf{h}_{t})\in\mathbb{R}^{2}$ は各トークンについての局所的な確信度を表し、遷移 $\mathbf{T}\in\mathbb{R}^{2\times 2}$ は隣接する判断の間の依存関係を捉える。この構造化された定式化は、構文境界を尊重する一貫した刈り込みパターンを促す。

**リランキングヘッド（Reranking Head）。**

リランキングヘッドはQwen3-Rerankerの元の言語モデルヘッドを再利用し、教師が提供するスコアに対する平均二乗誤差を通じて、文書全体についてのスカラーの関連性スコアを生成する。

### B.2 推論戦略

推論時、刈り込みヘッドは順伝播を通じてトークンレベルのスコアを計算し、それらは平均化によって行レベルのスコアへ集約される（Algorithm 1に詳細を示す）。CRF層は最適なラベル系列を見つけるためにViterbiデコーディングを適用し、構造的に一貫した刈り込み判断を保証する。行は、その平均トークンスコアが閾値 $\tau=0.5$ を超える場合に保持される。リランキングヘッドは同時に文書レベルのスコアを生成し、システムが1回の順伝播で、細粒度の刈り込みと粗粒度の関連性評価の両方を実行できるようにする。

**Algorithm 1：トークンスコアリングと行レベル集約**

```
入力: テキスト X = {x1, x2, ..., xn}、トークンレベルのスコアリングモデル f(·)、閾値 τ
出力: 保持される行の集合 L_kept
1:  L_kept = ∅
2:  トークンスコア S = {s1, s2, ..., sn} を計算する。ここで si = f(xi)
3:  X 内の各行 li について do
4:      Ti を行 li 内のトークンの集合とする
5:      行スコア s̄i = (1/|Ti|) Σ_{t∈Ti} st を計算する
6:      if s̄i > τ then
7:          L_kept ← L_kept ∪ {li}
8:      end if
9:  end for
10: L_kept を返す
```

Algorithm 1は、スコアリングと集約の完全なパイプラインを要約する。このアルゴリズムはまずすべての入力トークンについてトークンレベルの関連性スコアを計算し（ステップ2）、次に各行を反復して平均化によりトークンスコアを集約し（ステップ4-7）、最後に閾値に基づく保持基準を適用して（ステップ8）、保持される行の最終集合を生成する。

## 章まとめ

- ニューラルスキマーはQwen3-Reranker-0.6Bをバックボーンとし、CRFに基づく刈り込みヘッドとリランキングヘッドの2ヘッド構成である（図6）。
- 多層特徴融合では第7・14・28層の隠れ状態を連結し、自己注意ブロックとマルチヘッド注意層（8ヘッド、隠れサイズ256）で文脈表現を洗練する。
- 刈り込みは $\mathcal{Y}=\{\text{retain},\text{prune}\}$ の構造化系列ラベリングとして定式化され、放出（各トークンの局所的確信度）と遷移（隣接判断の依存）により構文境界を尊重する一貫した刈り込みを促す（式5〜7）。
- リランキングヘッドは元の言語モデルヘッドを再利用し、教師スコアに対する平均二乗誤差で文書レベルの関連性スコアを出す。
- 推論時はトークンスコアを行ごとに平均し、閾値 $\tau=0.5$ を超えた行を保持する（Algorithm 1）。CRFのViterbiデコーディングで構造的一貫性を保証し、1回の順伝播で細粒度の刈り込みと粗粒度の関連性評価を両立する。

## 確認メモ

- 抽出テキストでは図6のキャプションが付録B冒頭に置かれていた（フロート配置）。原文の並びを保持した。
- Algorithm 1の入出力行は抽出時に行番号「0:」が重複していたため、Input/Outputとして復元した。本文の「Step 8」は抽出テキスト通りに保持したが、Algorithm 1内では閾値判定は6行目に当たる（原文のステップ番号のずれの可能性があり、捏造を避けてそのまま写した）。
- 式(7)の和の範囲は抽出テキスト通り $\mathbf{y}^{\prime}\in\mathcal{Y}$ とした（系列全体の集合を指す記法の可能性があるが、原文テキスト通りに保持）。
