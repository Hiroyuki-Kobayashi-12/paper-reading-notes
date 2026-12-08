# 4 Why Self-Attention（なぜ自己注意か）

## 原文（English）

In this section we compare various aspects of self-attention layers to the recurrent and convolutional layers commonly used for mapping one variable-length sequence of symbol representations $(x_{1},...,x_{n})$ to another sequence of equal length $(z_{1},...,z_{n})$, with $x_{i},z_{i}\in\mathbb{R}^{d}$, such as a hidden layer in a typical sequence transduction encoder or decoder. Motivating our use of self-attention we consider three desiderata.

One is the total computational complexity per layer.

Another is the amount of computation that can be parallelized, as measured by the minimum number of sequential operations required.

The third is the path length between long-range dependencies in the network. Learning long-range dependencies is a key challenge in many sequence transduction tasks. One key factor affecting the ability to learn such dependencies is the length of the paths forward and backward signals have to traverse in the network. The shorter these paths between any combination of positions in the input and output sequences, the easier it is to learn long-range dependencies [12]. Hence we also compare the maximum path length between any two input and output positions in networks composed of the different layer types.

**Table 1: Maximum path lengths, per-layer complexity and minimum number of sequential operations for different layer types. $n$ is the sequence length, $d$ is the representation dimension, $k$ is the kernel size of convolutions and $r$ the size of the neighborhood in restricted self-attention.**

| Layer Type | Complexity per Layer | Sequential Operations | Maximum Path Length |
|---|---|---|---|
| Self-Attention | $O(n^{2}\cdot d)$ | $O(1)$ | $O(1)$ |
| Recurrent | $O(n\cdot d^{2})$ | $O(n)$ | $O(n)$ |
| Convolutional | $O(k\cdot n\cdot d^{2})$ | $O(1)$ | $O(log_{k}(n))$ |
| Self-Attention (restricted) | $O(r\cdot n\cdot d)$ | $O(1)$ | $O(n/r)$ |

As noted in Table 1, a self-attention layer connects all positions with a constant number of sequentially executed operations, whereas a recurrent layer requires $O(n)$ sequential operations.

In terms of computational complexity, self-attention layers are faster than recurrent layers when the sequence length $n$ is smaller than the representation dimensionality $d$, which is most often the case with sentence representations used by state-of-the-art models in machine translations, such as word-piece [38] and byte-pair [31] representations.

To improve computational performance for tasks involving very long sequences, self-attention could be restricted to considering only a neighborhood of size $r$ in the input sequence centered around the respective output position. This would increase the maximum path length to $O(n/r)$. We plan to investigate this approach further in future work.

A single convolutional layer with kernel width $k<n$ does not connect all pairs of input and output positions. Doing so requires a stack of $O(n/k)$ convolutional layers in the case of contiguous kernels, or $O(log_{k}(n))$ in the case of dilated convolutions [18], increasing the length of the longest paths between any two positions in the network.

Convolutional layers are generally more expensive than recurrent layers, by a factor of $k$. Separable convolutions [6], however, decrease the complexity considerably, to $O(k\cdot n\cdot d+n\cdot d^{2})$. Even with $k=n$, however, the complexity of a separable convolution is equal to the combination of a self-attention layer and a point-wise feed-forward layer, the approach we take in our model.

As side benefit, self-attention could yield more interpretable models. We inspect attention distributions from our models and present and discuss examples in the appendix. Not only do individual attention heads clearly learn to perform different tasks, many appear to exhibit behavior related to the syntactic and semantic structure of the sentences.

## 直訳

本節では、典型的な系列変換のエンコーダやデコーダの隠れ層のように、シンボル表現の可変長系列 $(x_{1},...,x_{n})$ を同じ長さの別の系列 $(z_{1},...,z_{n})$（ただし $x_{i},z_{i}\in\mathbb{R}^{d}$）に写像するためによく用いられる回帰層や畳み込み層と、自己注意層の様々な側面を比較する。自己注意の使用を動機づけるため、我々は3つの望ましい性質（desiderata）を検討する。

1つは、層あたりの総計算量（total computational complexity）である。

もう1つは、並列化できる計算の量であり、必要な逐次演算の最小回数（minimum number of sequential operations）によって測られる。

3つ目は、ネットワーク内の長距離依存関係の間の経路長（path length）である。長距離依存関係の学習は、多くの系列変換タスクにおける重要な課題である。そのような依存関係を学習する能力に影響する重要な要因の1つは、順方向と逆方向の信号がネットワーク内を通過しなければならない経路の長さである。入力系列と出力系列の位置の任意の組み合わせの間のこれらの経路が短いほど、長距離依存関係を学習しやすくなる[12]。したがって我々は、異なる層タイプからなるネットワークにおける、任意の2つの入出力位置間の最大経路長（maximum path length）も比較する。

**表1（Table 1）：異なる層タイプにおける、最大経路長、層あたりの計算量、逐次演算の最小回数。$n$ は系列長、$d$ は表現次元、$k$ は畳み込みのカーネルサイズ、$r$ は制限付き自己注意における近傍のサイズである。**

![Table 1 切り抜き](../images/table1.png)

（表の数値は原文（English）の Table 1 を参照。自己注意は計算量 $O(n^{2}\cdot d)$、逐次演算 $O(1)$、最大経路長 $O(1)$。回帰層は $O(n\cdot d^{2})$、$O(n)$、$O(n)$。畳み込み層は $O(k\cdot n\cdot d^{2})$、$O(1)$、$O(log_{k}(n))$。制限付き自己注意は $O(r\cdot n\cdot d)$、$O(1)$、$O(n/r)$。）

Table 1に示されるように、自己注意層は、定数回の逐次的に実行される演算で、すべての位置を接続する。一方、回帰層は $O(n)$ 回の逐次演算を必要とする。

計算量の点では、自己注意層は、系列長 $n$ が表現次元 $d$ より小さい場合に回帰層より高速である。これは、機械翻訳の最先端モデルで用いられる文表現、例えばワードピース[38]やバイトペア[31]表現では、ほとんどの場合に当てはまる。

非常に長い系列を伴うタスクの計算性能を改善するためには、自己注意を、各出力位置を中心とした入力系列内のサイズ $r$ の近傍のみを考慮するように制限することができる。これにより最大経路長は $O(n/r)$ まで増加する。我々はこのアプローチを今後の研究でさらに調査する予定である。

カーネル幅 $k<n$ の単一の畳み込み層は、すべての入出力位置のペアを接続しない。それを行うには、連続したカーネルの場合は $O(n/k)$ 層の畳み込み層の積み重ね、拡張畳み込み（dilated convolutions）[18]の場合は $O(log_{k}(n))$ 層の積み重ねが必要であり、ネットワーク内の任意の2位置間の最長経路の長さが増加する。

畳み込み層は一般に回帰層より $k$ 倍高価である。しかし、分離可能畳み込み（separable convolutions）[6]は計算量を大幅に削減し、$O(k\cdot n\cdot d+n\cdot d^{2})$ にする。ただし、$k=n$ の場合でも、分離可能畳み込みの計算量は、自己注意層と位置ごとのフィードフォワード層の組み合わせ、すなわち我々のモデルが採用するアプローチと等しい。

副次的な利点として、自己注意はより解釈可能なモデルをもたらしうる。我々はモデルから得た注意分布を調べ、その例を付録で提示し議論する。個々の注意ヘッドが明らかに異なるタスクを行うことを学習するだけでなく、多くのヘッドが文の統語的・意味的構造に関連する振る舞いを示すように見える。

## 章まとめ

- 自己注意を評価する3つの観点：(1) 層あたりの総計算量、(2) 逐次演算の最小回数（並列化可能性）、(3) 長距離依存関係の間の最大経路長。経路が短いほど長距離依存関係を学びやすい。
- Table 1：自己注意は計算量 $O(n^{2}\cdot d)$、逐次演算 $O(1)$、最大経路長 $O(1)$。回帰層は $O(n\cdot d^{2})$、$O(n)$、$O(n)$。畳み込み層は $O(k\cdot n\cdot d^{2})$、$O(1)$、$O(log_{k}(n))$。制限付き自己注意は $O(r\cdot n\cdot d)$、$O(1)$、$O(n/r)$。
- 自己注意層は定数回の逐次演算で全位置を接続する。系列長 $n$ が表現次元 $d$ より小さい場合（機械翻訳の文表現で典型的）には回帰層より高速。
- 非常に長い系列では、サイズ $r$ の近傍に制限する案があり、その場合の最大経路長は $O(n/r)$。今後の検討課題。
- 単一の畳み込み層（カーネル幅 $k<n$）は全位置ペアを接続できない。連続カーネルでは $O(n/k)$ 層、拡張畳み込みでは $O(log_{k}(n))$ 層の積み重ねが必要。
- 畳み込み層は回帰層より $k$ 倍高価だが、分離可能畳み込みは $O(k\cdot n\cdot d+n\cdot d^{2})$ まで削減する。$k=n$ でも、自己注意層＋位置ごとのFFNという我々のアプローチと計算量は等しい。
- 副次的な利点：自己注意は解釈可能性を高めうる。各ヘッドは異なるタスクを学び、文の統語・意味構造に関連する振る舞いを示す（例は付録参照）。
