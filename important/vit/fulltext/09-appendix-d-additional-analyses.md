# Appendix D 追加の分析

## 原文（English）

### D.1 SGD vs. Adam for ResNets

ResNets are typically trained with SGD and our use of Adam as optimizer is quite unconventional.

Here we show the experiments that motivated this choice.

Namely, we compare the fine-tuning performance of two ResNets – 50x1 and 152x2 – pre-trained on JFT with SGD and Adam.

For SGD, we use the hyperparameters recommended by Kolesnikov et al. (2020).

Results are presented in Table 7.

Adam pre-training outperforms SGD pre-training on most datasets and on average.

This justifies the choice of Adam as the optimizer used to pre-train ResNets on JFT.

Note that the absolute numbers are lower than those reported by Kolesnikov et al. (2020), since we pre-train only for $7$ epochs, not $30$.

| Dataset | ResNet50 Adam | ResNet50 SGD | ResNet152x2 Adam | ResNet152x2 SGD |
| --- | --- | --- | --- | --- |
| ImageNet | $77.54$ | $78.24$ | $84.97$ | $84.37$ |
| CIFAR10 | $97.67$ | $97.46$ | $99.06$ | $99.07$ |
| CIFAR100 | $86.07$ | $85.17$ | $92.05$ | $91.06$ |
| Oxford-IIIT Pets | $91.11$ | $91.00$ | $95.37$ | $94.79$ |
| Oxford Flowers-102 | $94.26$ | $92.06$ | $98.62$ | $99.32$ |
| Average | $89.33$ | $88.79$ | $94.01$ | $93.72$ |

Table 7: Fine-tuning ResNet models pre-trained with Adam and SGD.

### D.2 Transformer shape

Figure 8: Scaling different model dimensions of the Vision Transformer.

![Figure 8 切り抜き](../images/fig8.png)

We ran ablations on scaling different dimensions of the Transformer architecture to find out which are best suited for scaling to very large models. Figure 8 shows 5-shot performance on ImageNet for different configurations. All configurations are based on a ViT model with $8$ layers, $D=1024$, $D_{MLP}=2048$ and a patch size of $32$, the intersection of all lines. We can see that scaling the depth results in the biggest improvements which are clearly visible up until 64 layers. However, diminishing returns are already visible after 16 layers. Interestingly, scaling the width of the network seems to result in the smallest changes. Decreasing the patch size and thus increasing the effective sequence length shows surprisingly robust improvements without introducing parameters. These findings suggest that compute might be a better predictor of performance than the number of parameters, and that scaling should emphasize depth over width if any. Overall, we find that scaling all dimensions proportionally results in robust improvements.

Figure 9: Comparison of class-token and global average pooling classifiers. Both work similarly well, but require different learning-rates.

![Figure 9 切り抜き](../images/fig9.png)

### D.3 Head Type and class token

In order to stay as close as possible to the original Transformer model, we made use of an additional [class] token, which is taken as image representation. The output of this token is then transformed into a class prediction via a small multi-layer perceptron (MLP) with $\tanh$ as non-linearity in the single hidden layer.

This design is inherited from the Transformer model for text, and we use it throughout the main paper.

An initial attempt at using only image-patch embeddings, globally average-pooling (GAP) them, followed by a linear classifier—just like ResNet’s final feature map—performed very poorly.

However, we found that this is neither due to the extra token, nor to the GAP operation. Instead, the difference in performance is fully explained by the requirement for a different learning-rate, see Figure 9.

### D.4 Positional Embedding

We ran ablations on different ways of encoding spatial information using positional embedding. We tried the following cases:

- Providing no positional information: Considering the inputs as a *bag of patches*.
- 1-dimensional positional embedding: Considering the inputs as a sequence of patches in the raster order (default across all other experiments in this paper).
- 2-dimensional positional embedding: Considering the inputs as a grid of patches in two dimensions. In this case, two sets of embeddings are learned, each for one of the axes, $X$-embedding, and $Y$-embedding, each with size $D/2$. Then, based on the coordinate on the path in the input, we concatenate the $X$ and $Y$ embedding to get the final positional embedding for that patch.
- Relative positional embeddings: Considering the relative distance between patches to encode the spatial information as instead of their absolute position. To do so, we use 1-dimensional Relative Attention, in which we define the relative distance all possible pairs of patches. Thus, for every given pair (one as query, and the other as key/value in the attention mechanism), we have an offset $p_{q}-p_{k}$, where each offset is associated with an embedding. Then, we simply run extra attention, where we use the original query (the content of query), but use relative positional embeddings as keys. We then use the logits from the relative attention as a bias term and add it to the logits of the main attention (content-based attention) before applying the softmax.

| Pos. Emb. | Default/Stem | Every Layer | Every Layer-Shared |
| --- | --- | --- | --- |
| No Pos. Emb. | 0.61382 | N/A | N/A |
| 1-D Pos. Emb. | 0.64206 | 0.63964 | 0.64292 |
| 2-D Pos. Emb. | 0.64001 | 0.64046 | 0.64022 |
| Rel. Pos. Emb. | 0.64032 | N/A | N/A |

Table 8: Results of the ablation study on positional embeddings with ViT-B/16 model evaluated on ImageNet 5-shot linear.

Figure 10: Position embeddings of models trained with different hyperparameters.

![Figure 10 切り抜き](../images/fig10.png)

In addition to different ways of encoding spatial information, we also tried different ways of incorporating this information in our model. For the 1-dimensional and 2-dimensional positional embeddings, we tried three different cases: (1) add positional embeddings to the inputs right after the stem of them model and before feeding the inputs to the Transformer encoder (default across all other experiments in this paper); (2) learn and add positional embeddings to the inputs at the beginning of each layer; (3) add a learned positional embeddings to the inputs at the beginning of each layer (shared between layers).

Table 8 summarizes the results from this ablation study on a ViT-B/16 model. As we can see, while there is a large gap between the performances of the model with no positional embedding and models with positional embedding, there is little to no difference between different ways of encoding positional information. We speculate that since our Transformer encoder operates on patch-level inputs, as opposed to pixel-level, the differences in how to encode spatial information is less important. More precisely, in patch-level inputs, the spatial dimensions are much smaller than the original pixel-level inputs, e.g., $14\times 14$ as opposed to $224\times 224$, and learning to represent the spatial relations in this resolution is equally easy for these different positional encoding strategies.

Even so, the specific pattern of position embedding similarity learned by the network depends on the training hyperparameters (Figure 10).

Figure 11: Size of attended area by head and network depth. Attention distance was computed for 128 example images by averaging the distance between the query pixel and all other pixels, weighted by the attention weight. Each dot shows the mean attention distance across images for one of 16 heads at one layer. Image width is 224 pixels.

![Figure 11 切り抜き](../images/fig11.png)

### D.5 Empirical Computational Costs

We are also interested in real-world speed of the architectures on our hardware, which is not always well predicted by theoretical FLOPs due to details like lane widths and cache sizes.

For this purpose, we perform timing of inference speed for the main models of interest, on a TPUv3 accelerator; the difference between inference and backprop speed is a constant model-independent factor.

Figure 12 (left) shows how many images one core can handle per second, across various input sizes.

Every single point refers to the peak performance measured across a wide range of batch-sizes.

As can be seen, the theoretical bi-quadratic scaling of ViT with image size only barely starts happening for the largest models at the largest resolutions.

Another quantity of interest is the largest batch-size each model can fit onto a core, larger being better for scaling to large datasets.

Figure 12 (right) shows this quantity for the same set of models.

This shows that large ViT models have a clear advantage in terms of memory-efficiency over ResNet models.

Figure 12: Left: Real wall-clock timings of various architectures across input sizes. ViT models have speed comparable to similar ResNets.

Right: Largest per-core batch-size fitting on device with various architectures across input sizes. ViT models are clearly more memory-efficient.

![Figure 12 切り抜き](../images/fig12.png)

### D.6 Axial Attention

Axial Attention (Huang et al., 2020; Ho et al., 2019) is a simple, yet effective technique to run self-attention on large inputs that are organized as multidimensional tensors. The general idea of axial attention is to perform multiple attention operations, each along a single axis of the input tensor, instead of applying 1-dimensional attention to the flattened version of the input. In axial attention, each attention mixes information along a particular axis, while keeping information along the other axes independent.

Along this line, Wang et al. (2020b) proposed the AxialResNet model in which all the convolutions with kernel size $3\times 3$ in a ResNet50 are replaced by axial self-attention, i.e. a row and column attention, augmented by relative positional encoding.

We have implemented AxialResNet as a baseline model. Our implementation is based on the open-sourced PyTorch implementation in https://github.com/csrhddlam/axial-deeplab. In our experiments, we reproduced the scores reported in (Wang et al., 2020b) in terms of accuracy, however, our implementation, similar to the open-source implementation, is very slow on TPUs.

Therefore, we were not able to use it for extensive large-scale experiments.

These may be unlocked by a carefully optimized implementation..

Moreover, we have modified ViT to process inputs in the 2-dimensional shape, instead of a 1-dimensional sequence of patches, and incorporate Axial Transformer blocks, in which instead of a self-attention followed by an MLP, we have a a row-self-attention plus an MLP followed by a column-self-attention plus an MLP.

Figure 13: Performance of Axial-Attention based models, in terms of top-1 accuracy on ImageNet 5-shot linear, versus their speed in terms of number of FLOPs (left) and inference time (left).

![Figure 13 切り抜き](../images/fig13.png)

Figure 13, present the performance of Axial ResNet, Axial-ViT-B/32 and Axial-ViT-B/16 on ImageNet 5shot linear, when pretrained on JFT dataset, verses the pretraining compute, both in terms of number of FLOPs and inference time (example per seconds). As we can see, both Axial-ViT-B/32 and Axial-ViT-B/16 do better than their ViT-B counterpart in terms of performance, but it comes at the cost of more compute. This is because in Axial-ViT models, each Transformer block with global self-attention is replaced by two Axial Transformer blocks, one with row and one with column self-attention and although the sequence length that self-attention operates on is smaller in axial case, there is a extra MLP per Axial-ViT block.

For the AxialResNet, although it looks reasonable in terms of accuracy/compute trade-off (Figure 13, left), the naive implementation is extremely slow on TPUs (Figure 13, right).

### D.7 Attention Distance

To understand how ViT uses self-attention to integrate information across the image, we analyzed the average distance spanned by attention weights at different layers (Figure 11). This “attention distance” is analogous to receptive field size in CNNs. Average attention distance is highly variable across heads in lower layers, with some heads attending to much of the image, while others attend to small regions at or near the query location. As depth increases, attention distance increases for all heads. In the second half of the network, most heads attend widely across tokens.

### D.8 Attention Maps

To compute maps of the attention from the output token to the input space (Figures 6 and 14), we used Attention Rollout (Abnar & Zuidema, 2020). Briefly, we averaged attention weights of ViT-L/16 across all heads and then recursively multiplied the weight matrices of all layers. This accounts for the mixing of attention across tokens through all layers.

Figure 14: Further example attention maps as in Figure 6 (random selection).

![Figure 14 切り抜き](../images/fig14.png)

### D.9 ObjectNet Results

We also evaluate our flagship ViT-H/14 model on the ObjectNet benchmark following the evaluation setup in Kolesnikov et al. (2020), resulting in 82.1% top-5 accuracy and 61.7% top-1 accuracy.

### D.10 VTAB Breakdown

Table 9 shows the scores attained on each of the VTAB-1k tasks.

Table 9: Breakdown of VTAB-1k performance across tasks.

|  | Caltech101 | CIFAR-100 | DTD | Flowers102 | Pets | Sun397 | SVHN | Camelyon | EuroSAT | Resisc45 | Retinopathy | Clevr-Count | Clevr-Dist | DMLab | dSpr-Loc | dSpr-Ori | KITTI-Dist | sNORB-Azim | sNORB-Elev | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ViT-H/14 (JFT) | 95.3 | 85.5 | 75.2 | 99.7 | 97.2 | 65.0 | 88.9 | 83.3 | 96.7 | 91.4 | 76.6 | 91.7 | 63.8 | 53.1 | 79.4 | 63.3 | 84.5 | 33.2 | 51.2 | 77.6 |
| ViT-L/16 (JFT) | 95.4 | 81.9 | 74.3 | 99.7 | 96.7 | 63.5 | 87.4 | 83.6 | 96.5 | 89.7 | 77.1 | 86.4 | 63.1 | 49.7 | 74.5 | 60.5 | 82.2 | 36.2 | 51.1 | 76.3 |
| ViT-L/16 (I21k) | 90.8 | 84.1 | 74.1 | 99.3 | 92.7 | 61.0 | 80.9 | 82.5 | 95.6 | 85.2 | 75.3 | 70.3 | 56.1 | 41.9 | 74.7 | 64.9 | 79.9 | 30.5 | 41.7 | 72.7 |

## 直訳

### D.1 ResNetにおけるSGD対Adam

ResNetは通常SGDで学習され、オプティマイザとしてAdamを使う我々の方法はかなり非慣習的である。

ここでは、この選択の動機となった実験を示す。

すなわち、JFTでSGDとAdamを用いて事前学習した2つのResNet、50x1と152x2のファインチューニング性能を比較する。

SGDについては、Kolesnikov et al. (2020)が推奨するハイパーパラメータを用いる。

結果を表7に示す。

Adamによる事前学習は、ほとんどのデータセットと平均でSGDによる事前学習を上回る。

これにより、JFTでResNetを事前学習するために使うオプティマイザとしてAdamを選んだことが正当化される。

なお、絶対値はKolesnikov et al. (2020)が報告したものより低い。なぜなら、我々は30エポックではなく、7エポックだけ事前学習するからである。

表7：AdamとSGDで事前学習したResNetモデルのファインチューニング。

![Table 7 切り抜き](../images/table7.png)

### D.2 Transformerの形状

図8：Vision Transformerの異なるモデル次元のスケーリング。

![Figure 8 切り抜き](../images/fig8.png)

どの次元が非常に大きなモデルへのスケーリングに最も適しているかを見つけるため、Transformerアーキテクチャの異なる次元をスケーリングするアブレーションを実行した。図8は、異なる構成におけるImageNetの5-shot性能を示す。すべての構成は、8層、$D=1024$、$D_{MLP}=2048$、パッチサイズ32のViTモデルに基づいており、これがすべての線の交点である。深さをスケーリングすると最大の改善が得られ、それは64層まで明確に見えることが分かる。しかし、16層の後ではすでに収穫逓減が見える。興味深いことに、ネットワークの幅をスケーリングすると最小の変化しか生じないようである。パッチサイズを小さくし、それによって実効的な系列長を増やすことは、パラメータを導入することなく、驚くほど堅牢な改善を示す。これらの知見は、計算量がパラメータ数よりも性能の良い予測子かもしれないこと、そしてスケーリングは、どちらかといえば幅よりも深さを重視すべきであることを示唆する。全体として、すべての次元を比例してスケーリングすると堅牢な改善が得られることが分かった。

図9：クラストークン分類器と大域平均プーリング分類器の比較。どちらも同様によく機能するが、異なる学習率を必要とする。

![Figure 9 切り抜き](../images/fig9.png)

### D.3 ヘッドの種類とクラストークン

元のTransformerモデルにできるだけ近づけるため、画像表現として用いる追加の[class]トークンを使用した。このトークンの出力は、単一の隠れ層に非線形性として$\tanh$を持つ小さな多層パーセプトロン（MLP）を介してクラス予測に変換される。

この設計はテキスト用のTransformerモデルから引き継いだもので、本論文全体を通して用いる。

画像パッチ埋め込みだけを用い、それらを大域平均プーリング（GAP）し、続いて線形分類器を用いるという最初の試みは、ResNetの最終特徴マップとちょうど同じであるが、非常に悪い性能だった。

しかし、これは余分なトークンのせいでも、GAP操作のせいでもないことが分かった。代わりに、性能の差は異なる学習率の必要性によって完全に説明される。図9を参照。

### D.4 位置埋め込み

位置埋め込みを用いて空間情報を符号化する異なる方法についてアブレーションを実行した。以下のケースを試した。

- 位置情報を提供しない：入力をパッチの袋（bag of patches）とみなす。
- 1次元位置埋め込み：入力をラスター順のパッチの系列とみなす（本論文の他のすべての実験におけるデフォルト）。
- 2次元位置埋め込み：入力を2次元のパッチのグリッドとみなす。この場合、各軸に1つずつ、2組の埋め込みが学習される。すなわち、$X$埋め込みと$Y$埋め込みであり、それぞれサイズは$D/2$である。次に、入力中の経路上の座標に基づいて、$X$埋め込みと$Y$埋め込みを連結し、そのパッチの最終的な位置埋め込みを得る。
- 相対位置埋め込み：絶対位置の代わりに、パッチ間の相対距離を考慮して空間情報を符号化する。そのために1次元のRelative Attentionを用いる。そこでは、パッチのすべての可能なペアの相対距離を定義する。したがって、与えられた各ペア（attention機構において一方がクエリ、他方がキー／バリュー）について、オフセット$p_q-p_k$があり、各オフセットには埋め込みが関連付けられている。次に、単に追加のattentionを実行する。そこでは元のクエリ（クエリの内容）を用いるが、キーとして相対位置埋め込みを用いる。次に、相対attentionからのロジットをバイアス項として用い、softmaxを適用する前に、主attention（内容ベースのattention）のロジットに加える。

表8：ImageNet 5-shot linearで評価したViT-B/16モデルによる位置埋め込みのアブレーション研究の結果。

![Table 8 切り抜き](../images/table8.png)

図10：異なるハイパーパラメータで学習したモデルの位置埋め込み。

![Figure 10 切り抜き](../images/fig10.png)

空間情報を符号化する異なる方法に加えて、この情報をモデルに組み込む異なる方法も試した。1次元および2次元位置埋め込みについて、3つの異なるケースを試した。(1) モデルのstemの直後、入力をTransformerエンコーダに与える前に、入力に位置埋め込みを加える（本論文の他のすべての実験におけるデフォルト）。(2) 各層の開始時に位置埋め込みを学習して入力に加える。(3) 各層の開始時に、学習された位置埋め込みを入力に加える（層間で共有）。

表8は、ViT-B/16モデルに対するこのアブレーション研究の結果を要約する。分かるように、位置埋め込みのないモデルと位置埋め込みのあるモデルの性能の間には大きな隔たりがある一方で、位置情報を符号化する異なる方法の間にはほとんど、あるいはまったく差がない。我々は、Transformerエンコーダがピクセルレベルではなくパッチレベルの入力に対して動作するため、空間情報を符号化する方法の違いはそれほど重要ではないと推測する。より正確には、パッチレベルの入力では、空間次元は元のピクセルレベルの入力よりもはるかに小さく、例えば$224\times224$に対して$14\times14$であり、この解像度で空間的関係を表現することを学習するのは、これらの異なる位置符号化戦略にとって等しく容易である。

それでも、ネットワークが学習する位置埋め込み類似度の具体的なパターンは、学習ハイパーパラメータに依存する（図10）。

図11：ヘッドとネットワークの深さごとの、注意が向けられた領域のサイズ。attention距離は128枚の例画像について、クエリピクセルと他のすべてのピクセルの間の距離を、attention重みで重み付けして平均することにより計算した。各点は、1つの層における16個のヘッドのうち1つについて、画像全体で平均したattention距離を示す。画像の幅は224ピクセルである。

![Figure 11 切り抜き](../images/fig11.png)

### D.5 経験的な計算コスト

我々はまた、我々のハードウェア上でのアーキテクチャの実世界の速度にも関心がある。これは、レーン幅やキャッシュサイズのような詳細のため、理論的なFLOPsでは必ずしもよく予測できない。

この目的のため、TPUv3アクセラレータ上で、関心のある主要モデルの推論速度のタイミングを実行する。推論速度と逆伝播速度の差は、モデルに依存しない定数因子である。

図12（左）は、さまざまな入力サイズにわたって、1つのコアが1秒あたり何枚の画像を処理できるかを示す。

各点は、広い範囲のバッチサイズにわたって測定したピーク性能を指す。

分かるように、画像サイズに対するViTの理論的な二重二次スケーリングは、最大の解像度における最大のモデルで、かろうじて始まりかけているにすぎない。

関心のあるもう1つの量は、各モデルがコアに収めることができる最大のバッチサイズであり、大きいほど大規模データセットへのスケーリングに良い。

図12（右）は、同じモデルの組についてこの量を示す。

これは、大きなViTモデルがResNetモデルに対してメモリ効率の点で明確な利点を持つことを示す。

図12：左：さまざまな入力サイズにわたる、さまざまなアーキテクチャの実際の実時間タイミング。ViTモデルは、同様のResNetに匹敵する速度を持つ。

右：さまざまな入力サイズにわたる、さまざまなアーキテクチャでデバイスに収まるコアあたりの最大バッチサイズ。ViTモデルは明らかにメモリ効率が良い。

![Figure 12 切り抜き](../images/fig12.png)

### D.6 Axial Attention

Axial Attention（Huang et al., 2020; Ho et al., 2019）は、多次元テンソルとして組織された大きな入力に対してself-attentionを実行する、単純でありながら効果的な手法である。axial attentionの一般的な考え方は、入力テンソルの平坦化されたバージョンに1次元attentionを適用する代わりに、入力テンソルの単一の軸に沿って、それぞれ複数のattention操作を実行することである。axial attentionでは、各attentionは特定の軸に沿って情報を混合し、他の軸に沿った情報は独立に保つ。

この流れに沿って、Wang et al. (2020b)はAxialResNetモデルを提案した。そこでは、ResNet50におけるカーネルサイズ$3\times3$のすべての畳み込みが、相対位置符号化で増強されたaxial self-attention、すなわち行attentionと列attentionに置き換えられる。

我々はベースラインモデルとしてAxialResNetを実装した。我々の実装は、https://github.com/csrhddlam/axial-deeplab のオープンソース化されたPyTorch実装に基づく。我々の実験では、精度の点で（Wang et al., 2020b）が報告したスコアを再現したが、我々の実装は、オープンソース実装と同様に、TPU上では非常に遅い。

したがって、広範な大規模実験にそれを用いることはできなかった。

これらは、注意深く最適化された実装によって可能になるかもしれない。

さらに、ViTを、パッチの1次元系列の代わりに、2次元の形状で入力を処理するよう修正し、Axial Transformerブロックを組み込んだ。そこでは、self-attentionに続くMLPの代わりに、行self-attentionとMLPに続いて、列self-attentionとMLPがある。

図13：ImageNet 5-shot linearにおけるtop-1精度の点での、Axial-Attentionに基づくモデルの性能と、FLOPs数（左）および推論時間（左）の点での速度との対比。

![Figure 13 切り抜き](../images/fig13.png)

図13は、JFTデータセットで事前学習した場合の、ImageNet 5shot linearにおけるAxial ResNet、Axial-ViT-B/32、Axial-ViT-B/16の性能と、FLOPs数と推論時間（秒あたりの例数）の両方の点での事前学習計算量との対比を示す。分かるように、Axial-ViT-B/32とAxial-ViT-B/16はどちらも、性能の点では対応するViT-Bよりも優れているが、それはより多くの計算量を要する。これは、Axial-ViTモデルでは、大域self-attentionを持つ各Transformerブロックが、行self-attentionと列self-attentionを持つ2つのAxial Transformerブロックに置き換えられ、axialの場合にself-attentionが動作する系列長は小さいものの、Axial-ViTブロックごとに余分なMLPがあるためである。

AxialResNetについては、精度／計算量のトレードオフの点では妥当に見えるものの（図13、左）、素朴な実装はTPU上では極めて遅い（図13、右）。

### D.7 Attention距離

ViTが画像全体にわたって情報を統合するためにself-attentionをどのように用いるかを理解するため、異なる層におけるattention重みが広がる平均距離を分析した（図11）。この「attention距離」は、CNNにおける受容野のサイズに類似している。平均attention距離は低い層ではヘッド全体にわたって非常にばらつきがあり、一部のヘッドは画像の多くに注意を向け、他のヘッドはクエリ位置にある、またはその近くの小さな領域に注意を向ける。深さが増すにつれて、すべてのヘッドでattention距離が増える。ネットワークの後半では、ほとんどのヘッドがトークン全体にわたって広く注意を向ける。

### D.8 Attentionマップ

出力トークンから入力空間へのattentionのマップ（図6と図14）を計算するため、Attention Rollout（Abnar & Zuidema, 2020）を用いた。簡単に言えば、ViT-L/16のattention重みをすべてのヘッド全体で平均し、次にすべての層の重み行列を再帰的に乗算した。これにより、すべての層を通したトークン間のattentionの混合が考慮される。

図14：図6と同様の追加のattentionマップの例（ランダムな選択）。

![Figure 14 切り抜き](../images/fig14.png)

### D.9 ObjectNetの結果

Kolesnikov et al. (2020)の評価設定に従って、旗艦モデルのViT-H/14をObjectNetベンチマークでも評価し、top-5精度82.1％、top-1精度61.7％という結果が得られた。

### D.10 VTABの内訳

表9は、VTAB-1kタスクのそれぞれで達成したスコアを示す。

表9：タスク全体にわたるVTAB-1k性能の内訳。

![Table 9 切り抜き](../images/table9.png)

## 章まとめ

- D.1：ResNetのJFT事前学習ではAdamがSGDを平均で上回り（ResNet50平均89.33対88.79、ResNet152x2平均94.01対93.72）、Adam採用が正当化される。事前学習は7エポックのみ。
- D.2：Transformerのスケーリングでは深さが最大の改善をもたらし（64層まで、ただし16層以降は収穫逓減）、幅は最小、パッチサイズ縮小はパラメータなしで堅牢に改善する。全次元の比例スケーリングが堅牢。
- D.3：[class]トークンとGAP＋線形分類器は、適切な学習率を用いれば同等によく機能する。初期のGAPの悪さは学習率のせいだった。
- D.4：位置埋め込みなし（0.61382）は大きく劣るが、1次元・2次元・相対の方式間や組み込み方の間にはほとんど差がない（表8、約0.64）。
- D.5：TPUv3上ではViTの実速度は同程度のResNetに匹敵し、大きなViTはメモリ効率で明確に優れる（図12）。
- D.6：Axial-ViTは対応するViT-Bより性能が良いが計算量が増える。AxialResNetの素朴な実装はTPUで極めて遅く、大規模実験には使えなかった。
- D.7：attention距離は低い層ではヘッドごとにばらつき、深さとともに増え、後半ではほとんどのヘッドが広く注意を向ける。
- D.8：attentionマップはAttention Rolloutで計算する（全ヘッド平均＋全層の重み行列の再帰的乗算）。
- D.9：ViT-H/14のObjectNetはtop-5 82.1％、top-1 61.7％。
- D.10：表9にVTAB-1kの19タスク内訳を示し、平均はViT-H/14 (JFT) 77.6、ViT-L/16 (JFT) 76.3、ViT-L/16 (I21k) 72.7。
