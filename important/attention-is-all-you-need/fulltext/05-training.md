# 5 Training（訓練）

## 原文（English）

This section describes the training regime for our models.

### 5.1 Training Data and Batching

We trained on the standard WMT 2014 English-German dataset consisting of about 4.5 million sentence pairs. Sentences were encoded using byte-pair encoding [3], which has a shared source-target vocabulary of about 37000 tokens. For English-French, we used the significantly larger WMT 2014 English-French dataset consisting of 36M sentences and split tokens into a 32000 word-piece vocabulary [38]. Sentence pairs were batched together by approximate sequence length. Each training batch contained a set of sentence pairs containing approximately 25000 source tokens and 25000 target tokens.

### 5.2 Hardware and Schedule

We trained our models on one machine with 8 NVIDIA P100 GPUs. For our base models using the hyperparameters described throughout the paper, each training step took about 0.4 seconds. We trained the base models for a total of 100,000 steps or 12 hours. For our big models, (described on the bottom line of table 3), step time was 1.0 seconds. The big models were trained for 300,000 steps (3.5 days).

### 5.3 Optimizer

We used the Adam optimizer [20] with $\beta_{1}=0.9$, $\beta_{2}=0.98$ and $\epsilon=10^{-9}$. We varied the learning rate over the course of training, according to the formula:

$$lrate=d_{\text{model}}^{-0.5}\cdot\min({step\_num}^{-0.5},{step\_num}\cdot{warmup\_steps}^{-1.5})$$ (3)

This corresponds to increasing the learning rate linearly for the first $warmup\_steps$ training steps, and decreasing it thereafter proportionally to the inverse square root of the step number. We used $warmup\_steps=4000$.

### 5.4 Regularization

We employ three types of regularization during training:

##### Residual Dropout

We apply dropout [33] to the output of each sub-layer, before it is added to the sub-layer input and normalized. In addition, we apply dropout to the sums of the embeddings and the positional encodings in both the encoder and decoder stacks. For the base model, we use a rate of $P_{drop}=0.1$.

##### Label Smoothing

During training, we employed label smoothing of value $\epsilon_{ls}=0.1$ [36]. This hurts perplexity, as the model learns to be more unsure, but improves accuracy and BLEU score.

## 直訳

本節では、我々のモデルの訓練体制（training regime）を説明する。

### 5.1 訓練データとバッチ化（Training Data and Batching）

我々は、約450万の文ペアからなる標準的なWMT 2014英語-ドイツ語データセットで訓練した。文はバイトペアエンコーディング[3]を用いて符号化され、これは約37000トークンの共有されたソース・ターゲット語彙を持つ。英語-フランス語については、3600万文からなる大幅に大きなWMT 2014英語-フランス語データセットを用い、トークンを32000のワードピース語彙[38]に分割した。文ペアは、おおよその系列長によって一緒にバッチ化された。各訓練バッチには、約25000のソーストークンと約25000のターゲットトークンを含む文ペアの集合が含まれていた。

### 5.2 ハードウェアとスケジュール（Hardware and Schedule）

我々は、8基のNVIDIA P100 GPUを搭載した1台のマシンでモデルを訓練した。本論文全体で述べるハイパーパラメータを用いるベースモデルについては、各訓練ステップは約0.4秒かかった。ベースモデルは合計100,000ステップ、すなわち12時間訓練した。ビッグモデル（Table 3の最下行で述べる）については、ステップ時間は1.0秒だった。ビッグモデルは300,000ステップ（3.5日間）訓練した。

### 5.3 最適化手法（Optimizer）

我々は、$\beta_{1}=0.9$、$\beta_{2}=0.98$、$\epsilon=10^{-9}$ としたAdam最適化手法（Adam optimizer）[20]を用いた。訓練の過程で学習率を次の式に従って変化させた：

$$lrate=d_{\text{model}}^{-0.5}\cdot\min({step\_num}^{-0.5},{step\_num}\cdot{warmup\_steps}^{-1.5})$$ (3)

これは、最初の $warmup\_steps$ 訓練ステップの間は学習率を線形に増加させ、その後はステップ数の逆平方根に比例して減少させることに対応する。我々は $warmup\_steps=4000$ を用いた。

### 5.4 正則化（Regularization）

訓練中、我々は3種類の正則化を用いる：

##### 残差ドロップアウト（Residual Dropout）

我々はドロップアウト[33]を各サブ層の出力に適用する。これはサブ層入力に加算され正規化される前に行う。加えて、エンコーダスタックとデコーダスタックの両方において、埋め込みと位置エンコーディングの和にもドロップアウトを適用する。ベースモデルについては、$P_{drop}=0.1$ の割合を用いる。

##### ラベル平滑化（Label Smoothing）

訓練中、我々は $\epsilon_{ls}=0.1$ の値のラベル平滑化（label smoothing）[36]を用いた。これは、モデルがより不確かになることを学ぶため、パープレキシティを悪化させるが、精度とBLEUスコアを改善する。

## 章まとめ

- 訓練データ：WMT 2014英語-ドイツ語は約450万文ペア、バイトペアエンコーディングで約37000トークンの共有語彙。英語-フランス語は3600万文、32000のワードピース語彙。バッチはおおよその系列長でまとめ、各バッチは約25000ソーストークン＋約25000ターゲットトークン。
- ハードウェア：8基のNVIDIA P100 GPUを搭載した1台のマシン。ベースモデルは1ステップ約0.4秒、合計100,000ステップ（12時間）。ビッグモデルは1ステップ1.0秒、300,000ステップ（3.5日間）。
- 最適化手法：Adam（$\beta_{1}=0.9$、$\beta_{2}=0.98$、$\epsilon=10^{-9}$）。学習率は式(3)に従い、最初の $warmup\_steps=4000$ ステップで線形に増加させ、その後はステップ数の逆平方根に比例して減少させる。
- 正則化（3種類）：残差ドロップアウト（各サブ層出力への適用、埋め込み＋位置エンコーディングの和への適用、ベースモデルでは $P_{drop}=0.1$）、ラベル平滑化（$\epsilon_{ls}=0.1$。パープレキシティは悪化するが精度とBLEUは改善）。
