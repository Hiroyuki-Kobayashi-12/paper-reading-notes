# 付録A マルチヘッド自己注意（Appendix A Multihead Self-attention）

## 原文（English）

Standard $\mathbf{qkv}$ self-attention (SA, Vaswani et al. (2017)) is a popular building block for neural architectures. For each element in an input sequence $\mathbf{z}\in\mathbb{R}^{N\times D}$, we compute a weighted sum over all values $\mathbf{v}$ in the sequence. The attention weights $A_{ij}$ are based on the pairwise similarity between two elements of the sequence and their respective query $\mathbf{q}^{i}$ and key $\mathbf{k}^{j}$ representations.

$$
[\mathbf{q},\mathbf{k},\mathbf{v}] = \mathbf{z}\mathbf{U}_{qkv}, \qquad \mathbf{U}_{qkv}\in\mathbb{R}^{D\times 3D_{h}}, \tag{5}
$$

$$
A = \operatorname{softmax}\left(\mathbf{q}\mathbf{k}^{\top}/\sqrt{D_{h}}\right), \qquad A\in\mathbb{R}^{N\times N}, \tag{6}
$$

$$
\operatorname{SA}(\mathbf{z}) = A\mathbf{v}. \tag{7}
$$

Multihead self-attention (MSA) is an extension of SA in which we run $k$ self-attention operations, called “heads”, in parallel, and project their concatenated outputs. To keep compute and number of parameters constant when changing $k$, $D_{h}$ (Eq. 5) is typically set to $D/k$.

$$
\operatorname{MSA}(\mathbf{z}) = [\operatorname{SA}_{1}(z);\operatorname{SA}_{2}(z);\cdots;\operatorname{SA}_{k}(z)]\,\mathbf{U}_{msa}, \qquad \mathbf{U}_{msa}\in\mathbb{R}^{k\cdot D_{h}\times D} \tag{8}
$$

## 直訳

標準的な $\mathbf{qkv}$ 自己注意（SA、Vaswani et al. (2017)）は、ニューラルアーキテクチャの一般的な構成要素である。入力系列 $\mathbf{z}\in\mathbb{R}^{N\times D}$ の各要素について、系列中のすべての値（value）$\mathbf{v}$ に対する重み付き和を計算する。注意重み $A_{ij}$ は、系列の2つの要素の間のペアワイズな類似度と、それぞれのクエリ $\mathbf{q}^{i}$ およびキー $\mathbf{k}^{j}$ 表現に基づく。

$$
[\mathbf{q},\mathbf{k},\mathbf{v}] = \mathbf{z}\mathbf{U}_{qkv}, \qquad \mathbf{U}_{qkv}\in\mathbb{R}^{D\times 3D_{h}}, \tag{5}
$$

$$
A = \operatorname{softmax}\left(\mathbf{q}\mathbf{k}^{\top}/\sqrt{D_{h}}\right), \qquad A\in\mathbb{R}^{N\times N}, \tag{6}
$$

$$
\operatorname{SA}(\mathbf{z}) = A\mathbf{v}. \tag{7}
$$

マルチヘッド自己注意（MSA）はSAの拡張であり、「ヘッド」と呼ばれる $k$ 個の自己注意操作を並列に実行し、それらを連結した出力を射影する。$k$ を変えたときに計算量とパラメータ数を一定に保つため、$D_{h}$（式5）は通常 $D/k$ に設定される。

$$
\operatorname{MSA}(\mathbf{z}) = [\operatorname{SA}_{1}(z);\operatorname{SA}_{2}(z);\cdots;\operatorname{SA}_{k}(z)]\,\mathbf{U}_{msa}, \qquad \mathbf{U}_{msa}\in\mathbb{R}^{k\cdot D_{h}\times D} \tag{8}
$$

## 章まとめ

- 標準的なqkv自己注意（SA）は、入力系列 $\mathbf{z}\in\mathbb{R}^{N\times D}$ からクエリ・キー・値を線形射影で作り（式5）、クエリとキーの類似度を $\sqrt{D_{h}}$ で割ってsoftmaxを取った注意重み $A\in\mathbb{R}^{N\times N}$（式6）で値の重み付き和を取る（式7）。
- マルチヘッド自己注意（MSA）は、$k$ 個の「ヘッド」の自己注意を並列に実行し、連結した出力を $\mathbf{U}_{msa}$ で射影する拡張である（式8）。
- ヘッド数 $k$ を変えても計算量とパラメータ数を一定に保つため、ヘッドごとの次元 $D_{h}$ は通常 $D/k$ に設定される。
