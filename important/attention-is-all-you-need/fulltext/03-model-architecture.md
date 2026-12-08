# 3 Model Architecture（モデルアーキテクチャ）

## 原文（English）

> **Figure 1:** The Transformer - model architecture.

![Figure 1 切り抜き](../images/fig1.png)

Most competitive neural sequence transduction models have an encoder-decoder structure [5, 2, 35]. Here, the encoder maps an input sequence of symbol representations $(x_{1},...,x_{n})$ to a sequence of continuous representations $\mathbf{z}=(z_{1},...,z_{n})$. Given $\mathbf{z}$, the decoder then generates an output sequence $(y_{1},...,y_{m})$ of symbols one element at a time. At each step the model is auto-regressive [10], consuming the previously generated symbols as additional input when generating the next.

The Transformer follows this overall architecture using stacked self-attention and point-wise, fully connected layers for both the encoder and decoder, shown in the left and right halves of Figure 1, respectively.

### 3.1 Encoder and Decoder Stacks

##### Encoder:

The encoder is composed of a stack of $N=6$ identical layers. Each layer has two sub-layers. The first is a multi-head self-attention mechanism, and the second is a simple, position-wise fully connected feed-forward network. We employ a residual connection [11] around each of the two sub-layers, followed by layer normalization [1]. That is, the output of each sub-layer is $\mathrm{LayerNorm}(x+\mathrm{Sublayer}(x))$, where $\mathrm{Sublayer}(x)$ is the function implemented by the sub-layer itself. To facilitate these residual connections, all sub-layers in the model, as well as the embedding layers, produce outputs of dimension $d_{\text{model}}=512$.

##### Decoder:

The decoder is also composed of a stack of $N=6$ identical layers. In addition to the two sub-layers in each encoder layer, the decoder inserts a third sub-layer, which performs multi-head attention over the output of the encoder stack. Similar to the encoder, we employ residual connections around each of the sub-layers, followed by layer normalization. We also modify the self-attention sub-layer in the decoder stack to prevent positions from attending to subsequent positions. This masking, combined with fact that the output embeddings are offset by one position, ensures that the predictions for position $i$ can depend only on the known outputs at positions less than $i$.

### 3.2 Attention

An attention function can be described as mapping a query and a set of key-value pairs to an output, where the query, keys, values, and output are all vectors. The output is computed as a weighted sum of the values, where the weight assigned to each value is computed by a compatibility function of the query with the corresponding key.

#### 3.2.1 Scaled Dot-Product Attention

We call our particular attention "Scaled Dot-Product Attention" (Figure 2). The input consists of queries and keys of dimension $d_{k}$, and values of dimension $d_{v}$. We compute the dot products of the query with all keys, divide each by $\sqrt{d_{k}}$, and apply a softmax function to obtain the weights on the values.

In practice, we compute the attention function on a set of queries simultaneously, packed together into a matrix $Q$. The keys and values are also packed together into matrices $K$ and $V$. We compute the matrix of outputs as:

$$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}(\frac{QK^{T}}{\sqrt{d_{k}}})V$$ (1)

The two most commonly used attention functions are additive attention [2], and dot-product (multiplicative) attention. Dot-product attention is identical to our algorithm, except for the scaling factor of $\frac{1}{\sqrt{d_{k}}}$. Additive attention computes the compatibility function using a feed-forward network with a single hidden layer. While the two are similar in theoretical complexity, dot-product attention is much faster and more space-efficient in practice, since it can be implemented using highly optimized matrix multiplication code.

While for small values of $d_{k}$ the two mechanisms perform similarly, additive attention outperforms dot product attention without scaling for larger values of $d_{k}$ [3]. We suspect that for large values of $d_{k}$, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients (Footnote 1: To illustrate why the dot products get large, assume that the components of $q$ and $k$ are independent random variables with mean $0$ and variance $1$. Then their dot product, $q\cdot k=\sum_{i=1}^{d_{k}}q_{i}k_{i}$, has mean $0$ and variance $d_{k}$.) To counteract this effect, we scale the dot products by $\frac{1}{\sqrt{d_{k}}}$.

> **Figure 2:** (left) Scaled Dot-Product Attention. (right) Multi-Head Attention consists of several attention layers running in parallel.

![Figure 2 切り抜き](../images/fig2.png)

#### 3.2.2 Multi-Head Attention

Instead of performing a single attention function with $d_{\text{model}}$-dimensional keys, values and queries, we found it beneficial to linearly project the queries, keys and values $h$ times with different, learned linear projections to $d_{k}$, $d_{k}$ and $d_{v}$ dimensions, respectively.

On each of these projected versions of queries, keys and values we then perform the attention function in parallel, yielding $d_{v}$-dimensional output values. These are concatenated and once again projected, resulting in the final values, as depicted in Figure 2.

Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions. With a single attention head, averaging inhibits this.

$$\mathrm{MultiHead}(Q,K,V)=\mathrm{Concat}(\mathrm{head_{1}},...,\mathrm{head_{h}})W^{O}$$

$$\text{where}~\mathrm{head_{i}}=\mathrm{Attention}(QW^{Q}_{i},KW^{K}_{i},VW^{V}_{i})$$

Where the projections are parameter matrices $W^{Q}_{i}\in\mathbb{R}^{d_{\text{model}}\times d_{k}}$, $W^{K}_{i}\in\mathbb{R}^{d_{\text{model}}\times d_{k}}$, $W^{V}_{i}\in\mathbb{R}^{d_{\text{model}}\times d_{v}}$ and $W^{O}\in\mathbb{R}^{hd_{v}\times d_{\text{model}}}$.

In this work we employ $h=8$ parallel attention layers, or heads. For each of these we use $d_{k}=d_{v}=d_{\text{model}}/h=64$.

Due to the reduced dimension of each head, the total computational cost is similar to that of single-head attention with full dimensionality.

#### 3.2.3 Applications of Attention in our Model

The Transformer uses multi-head attention in three different ways:

- In "encoder-decoder attention" layers, the queries come from the previous decoder layer, and the memory keys and values come from the output of the encoder. This allows every position in the decoder to attend over all positions in the input sequence. This mimics the typical encoder-decoder attention mechanisms in sequence-to-sequence models such as [38, 2, 9].

- The encoder contains self-attention layers. In a self-attention layer all of the keys, values and queries come from the same place, in this case, the output of the previous layer in the encoder. Each position in the encoder can attend to all positions in the previous layer of the encoder.

- Similarly, self-attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position. We need to prevent leftward information flow in the decoder to preserve the auto-regressive property. We implement this inside of scaled dot-product attention by masking out (setting to $-\infty$) all values in the input of the softmax which correspond to illegal connections. See Figure 2.

### 3.3 Position-wise Feed-Forward Networks

In addition to attention sub-layers, each of the layers in our encoder and decoder contains a fully connected feed-forward network, which is applied to each position separately and identically. This consists of two linear transformations with a ReLU activation in between.

$$\mathrm{FFN}(x)=\max(0,xW_{1}+b_{1})W_{2}+b_{2}$$ (2)

While the linear transformations are the same across different positions, they use different parameters from layer to layer. Another way of describing this is as two convolutions with kernel size 1. The dimensionality of input and output is $d_{\text{model}}=512$, and the inner-layer has dimensionality $d_{ff}=2048$.

### 3.4 Embeddings and Softmax

Similarly to other sequence transduction models, we use learned embeddings to convert the input tokens and output tokens to vectors of dimension $d_{\text{model}}$. We also use the usual learned linear transformation and softmax function to convert the decoder output to predicted next-token probabilities. In our model, we share the same weight matrix between the two embedding layers and the pre-softmax linear transformation, similar to [30]. In the embedding layers, we multiply those weights by $\sqrt{d_{\text{model}}}$.

### 3.5 Positional Encoding

Since our model contains no recurrence and no convolution, in order for the model to make use of the order of the sequence, we must inject some information about the relative or absolute position of the tokens in the sequence. To this end, we add "positional encodings" to the input embeddings at the bottoms of the encoder and decoder stacks. The positional encodings have the same dimension $d_{\text{model}}$ as the embeddings, so that the two can be summed. There are many choices of positional encodings, learned and fixed [9].

In this work, we use sine and cosine functions of different frequencies:

$$PE_{(pos,2i)}=sin(pos/10000^{2i/d_{\text{model}}})$$

$$PE_{(pos,2i+1)}=cos(pos/10000^{2i/d_{\text{model}}})$$

where $pos$ is the position and $i$ is the dimension. That is, each dimension of the positional encoding corresponds to a sinusoid. The wavelengths form a geometric progression from $2\pi$ to $10000\cdot 2\pi$. We chose this function because we hypothesized it would allow the model to easily learn to attend by relative positions, since for any fixed offset $k$, $PE_{pos+k}$ can be represented as a linear function of $PE_{pos}$.

We also experimented with using learned positional embeddings [9] instead, and found that the two versions produced nearly identical results (see Table 3 row (E)). We chose the sinusoidal version because it may allow the model to extrapolate to sequence lengths longer than the ones encountered during training.

## 直訳

> **図1（Figure 1）：** Transformer — モデルアーキテクチャ。

![Figure 1 切り抜き](../images/fig1.png)

最も競争力のあるニューラル系列変換モデルのほとんどは、エンコーダ・デコーダ構造を持つ[5, 2, 35]。ここでエンコーダは、シンボル表現の入力系列 $(x_{1},...,x_{n})$ を連続表現の系列 $\mathbf{z}=(z_{1},...,z_{n})$ に写像する。$\mathbf{z}$ が与えられると、デコーダは次にシンボルの出力系列 $(y_{1},...,y_{m})$ を一度に1要素ずつ生成する。各ステップにおいてモデルは自己回帰的（auto-regressive）であり[10]、次を生成する際に、既に生成されたシンボルを追加の入力として消費する。

Transformerはこの全体的なアーキテクチャに従い、エンコーダとデコーダの両方に、積み重ねられた自己注意（stacked self-attention）と位置ごとの全結合層（point-wise, fully connected layers）を用いる。これらは図1の左半分と右半分にそれぞれ示されている。

### 3.1 エンコーダとデコーダの積層（Encoder and Decoder Stacks）

##### エンコーダ：

エンコーダは、$N=6$ 層の同一の層の積み重ねから構成される。各層は2つのサブ層を持つ。1つ目はマルチヘッド自己注意機構であり、2つ目はシンプルな位置ごとの全結合フィードフォワードネットワークである。我々は2つのサブ層のそれぞれの周りに残差接続（residual connection）[11]を用い、その後に層正規化（layer normalization）[1]を行う。すなわち、各サブ層の出力は $\mathrm{LayerNorm}(x+\mathrm{Sublayer}(x))$ であり、ここで $\mathrm{Sublayer}(x)$ はそのサブ層自身が実装する関数である。これらの残差接続を容易にするために、モデル内のすべてのサブ層は、埋め込み層と同様に、次元 $d_{\text{model}}=512$ の出力を生成する。

##### デコーダ：

デコーダもまた、$N=6$ 層の同一の層の積み重ねから構成される。エンコーダの各層の2つのサブ層に加えて、デコーダは第3のサブ層を挿入する。これはエンコーダスタックの出力に対するマルチヘッド注意を行う。エンコーダと同様に、我々は各サブ層の周りに残差接続を用い、その後に層正規化を行う。また、デコーダスタックの自己注意サブ層を変更し、位置がそれより後の位置に注意を向けることを防ぐ。このマスキングは、出力埋め込みが1位置だけオフセットされていることと組み合わさることで、位置 $i$ の予測が、$i$ より小さい位置における既知の出力にのみ依存することを保証する。

### 3.2 注意（Attention）

注意関数（attention function）は、クエリとキー・バリューペアの集合を出力に写像するものとして記述できる。ここでクエリ、キー、バリュー、出力はすべてベクトルである。出力はバリューの重み付き和として計算され、各バリューに割り当てられる重みは、クエリと対応するキーとの適合性関数（compatibility function）によって計算される。

#### 3.2.1 スケール付きドット積注意（Scaled Dot-Product Attention）

我々は自分たちの注意を「スケール付きドット積注意」（Scaled Dot-Product Attention）と呼ぶ（図2）。入力は次元 $d_{k}$ のクエリとキー、次元 $d_{v}$ のバリューからなる。我々はクエリとすべてのキーとのドット積を計算し、それぞれを $\sqrt{d_{k}}$ で割り、ソフトマックス関数を適用してバリューに対する重みを得る。

実際には、我々はクエリの集合に対して注意関数を同時に計算し、行列 $Q$ にまとめて詰め込む。キーとバリューもまた行列 $K$ と $V$ にまとめて詰め込む。出力の行列は次のように計算される：

$$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}(\frac{QK^{T}}{\sqrt{d_{k}}})V$$ (1)

最もよく用いられる2つの注意関数は、加算型注意（additive attention）[2]とドット積（乗算型）注意である。ドット積注意は、$\frac{1}{\sqrt{d_{k}}}$ というスケーリング係数を除けば我々のアルゴリズムと同一である。加算型注意は、単一の隠れ層を持つフィードフォワードネットワークを用いて適合性関数を計算する。理論的な計算量は両者で類似しているが、ドット積注意は、高度に最適化された行列乗算コードを用いて実装できるため、実際にははるかに高速で、空間効率も良い。

$d_{k}$ が小さい値の場合、2つの機構の性能は似ているが、$d_{k}$ が大きい値の場合、加算型注意はスケーリングなしのドット積注意を上回る[3]。我々は、$d_{k}$ が大きい値の場合、ドット積が大きくなり、ソフトマックス関数が勾配が極めて小さい領域へ押し込まれるのではないかと推測する（脚注1：ドット積が大きくなる理由を示すために、$q$ と $k$ の各成分が平均 $0$、分散 $1$ の独立な確率変数であると仮定する。すると、それらのドット積 $q\cdot k=\sum_{i=1}^{d_{k}}q_{i}k_{i}$ は平均 $0$、分散 $d_{k}$ を持つ）。この効果を相殺するために、我々はドット積を $\frac{1}{\sqrt{d_{k}}}$ でスケールする。

> **図2（Figure 2）：**（左）スケール付きドット積注意。（右）マルチヘッド注意は、並列に動作する複数の注意層からなる。

![Figure 2 切り抜き](../images/fig2.png)

#### 3.2.2 マルチヘッド注意（Multi-Head Attention）

$d_{\text{model}}$ 次元のキー、バリュー、クエリを用いて単一の注意関数を行う代わりに、クエリ、キー、バリューを、異なる学習された線形射影を用いて $h$ 回線形に射影し、それぞれ $d_{k}$、$d_{k}$、$d_{v}$ 次元にすることが有益であることが分かった。

これらの射影されたクエリ、キー、バリューの各版に対して、我々は次に注意関数を並列に行い、$d_{v}$ 次元の出力値を得る。これらを連結し、再び射影することで、図2に示すように最終的な値が得られる。

マルチヘッド注意により、モデルは異なる位置における異なる表現部分空間からの情報に同時に参加できるようになる。単一の注意ヘッドでは、平均化がこれを妨げる。

$$\mathrm{MultiHead}(Q,K,V)=\mathrm{Concat}(\mathrm{head_{1}},...,\mathrm{head_{h}})W^{O}$$

$$\text{ここで}~\mathrm{head_{i}}=\mathrm{Attention}(QW^{Q}_{i},KW^{K}_{i},VW^{V}_{i})$$

ここで射影はパラメータ行列 $W^{Q}_{i}\in\mathbb{R}^{d_{\text{model}}\times d_{k}}$、$W^{K}_{i}\in\mathbb{R}^{d_{\text{model}}\times d_{k}}$、$W^{V}_{i}\in\mathbb{R}^{d_{\text{model}}\times d_{v}}$、および $W^{O}\in\mathbb{R}^{hd_{v}\times d_{\text{model}}}$ である。

本研究では、$h=8$ の並列な注意層、すなわちヘッドを用いる。それぞれについて $d_{k}=d_{v}=d_{\text{model}}/h=64$ とする。

各ヘッドの次元が削減されているため、総計算コストは、完全な次元の単一ヘッド注意と類似している。

#### 3.2.3 我々のモデルにおける注意の応用（Applications of Attention in our Model）

Transformerはマルチヘッド注意を3つの異なる方法で用いる：

- 「エンコーダ・デコーダ注意」（encoder-decoder attention）層では、クエリは前のデコーダ層から来て、メモリのキーとバリューはエンコーダの出力から来る。これにより、デコーダのすべての位置が入力系列のすべての位置に注意を向けることができる。これは[38, 2, 9]のような系列対系列モデルにおける典型的なエンコーダ・デコーダ注意機構を模倣するものである。

- エンコーダは自己注意層を含む。自己注意層では、キー、バリュー、クエリのすべてが同じ場所から来る。この場合、エンコーダにおける前の層の出力である。エンコーダの各位置は、エンコーダの前の層のすべての位置に注意を向けることができる。

- 同様に、デコーダにおける自己注意層により、デコーダの各位置は、その位置を含めそれまでのデコーダのすべての位置に注意を向けることができる。自己回帰性を保つために、デコーダにおける左向きの情報の流れを防ぐ必要がある。我々はこれを、スケール付きドット積注意の内部で、違法な接続に対応するソフトマックスの入力のすべての値をマスクアウトする（$-\infty$ に設定する）ことで実装する。図2を参照。

### 3.3 位置ごとのフィードフォワードネットワーク（Position-wise Feed-Forward Networks）

注意サブ層に加えて、エンコーダとデコーダの各層は全結合フィードフォワードネットワークを含み、これは各位置に別々に、かつ同一に適用される。これは間にReLU活性化関数を挟んだ2つの線形変換からなる。

$$\mathrm{FFN}(x)=\max(0,xW_{1}+b_{1})W_{2}+b_{2}$$ (2)

線形変換は異なる位置にわたって同じである一方で、層ごとに異なるパラメータを用いる。これを別の言い方で述べると、カーネルサイズ1の2つの畳み込みである。入力と出力の次元は $d_{\text{model}}=512$ であり、内側の層の次元は $d_{ff}=2048$ である。

### 3.4 埋め込みとソフトマックス（Embeddings and Softmax）

他の系列変換モデルと同様に、我々は学習された埋め込みを用いて入力トークンと出力トークンを次元 $d_{\text{model}}$ のベクトルに変換する。また、通常の学習された線形変換とソフトマックス関数を用いて、デコーダ出力を予測される次のトークンの確率に変換する。我々のモデルでは、[30]と同様に、2つの埋め込み層とソフトマックス前の線形変換の間で、同じ重み行列を共有する。埋め込み層では、それらの重みに $\sqrt{d_{\text{model}}}$ を掛ける。

### 3.5 位置エンコーディング（Positional Encoding）

我々のモデルは回帰も畳み込みも含まないため、モデルが系列の順序を利用できるようにするためには、系列中のトークンの相対的あるいは絶対的な位置に関する何らかの情報を注入しなければならない。この目的のため、我々はエンコーダスタックとデコーダスタックの下部にある入力埋め込みに「位置エンコーディング」（positional encodings）を加える。位置エンコーディングは、埋め込みと同じ次元 $d_{\text{model}}$ を持ち、そのため両者を合計できる。位置エンコーディングには、学習されたものと固定されたもの[9]など、多くの選択肢がある。

本研究では、異なる周波数の正弦（sine）と余弦（cosine）関数を用いる：

$$PE_{(pos,2i)}=sin(pos/10000^{2i/d_{\text{model}}})$$

$$PE_{(pos,2i+1)}=cos(pos/10000^{2i/d_{\text{model}}})$$

ここで $pos$ は位置、$i$ は次元である。すなわち、位置エンコーディングの各次元は正弦波（sinusoid）に対応する。波長は $2\pi$ から $10000\cdot 2\pi$ までの等比数列をなす。我々はこの関数を選んだ。なぜなら、任意の固定したオフセット $k$ に対して、$PE_{pos+k}$ が $PE_{pos}$ の線形関数として表せるため、モデルが相対位置によって注意することを容易に学べるだろうと仮説を立てたからである。

我々は代わりに学習された位置埋め込み[9]を用いることも実験し、2つの版がほぼ同一の結果を生むことを発見した（Table 3の行(E)を参照）。正弦波の版を選んだのは、訓練中に遭遇したものより長い系列長へ外挿できる可能性があるためである。

## 章まとめ

- Transformerはエンコーダ・デコーダ構造。エンコーダは入力シンボル列を連続表現 $\mathbf{z}$ に写像し、デコーダは $\mathbf{z}$ から出力シンボルを1つずつ自己回帰的に生成する。
- エンコーダは $N=6$ 層の同一層の積み重ね。各層はマルチヘッド自己注意＋位置ごとのFFNの2サブ層で、各サブ層の周りに残差接続＋層正規化（$\mathrm{LayerNorm}(x+\mathrm{Sublayer}(x))$）。全サブ層と埋め込みの出力次元は $d_{\text{model}}=512$。
- デコーダも $N=6$ 層で、エンコーダ出力へのマルチヘッド注意を第3サブ層として追加。デコーダの自己注意は後続位置へのマスキング付きで、位置 $i$ の予測が $i$ より前の出力にのみ依存する。
- 注意関数：クエリとキー・バリューペアの集合を出力に写像し、出力はバリューの重み付き和。重みはクエリとキーの適合性関数で決まる。
- スケール付きドット積注意（式(1)）：$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}(\frac{QK^{T}}{\sqrt{d_{k}}})V$。$d_{k}$ が大きいとドット積が大きくなりソフトマックスの勾配が極小になるため、$\frac{1}{\sqrt{d_{k}}}$ でスケールする（脚注1：$q\cdot k$ の分散は $d_{k}$）。
- マルチヘッド注意：Q・K・Vを $h=8$ 回、異なる学習された線形射影で $d_{k}=d_{v}=64$ に射影し、並列に注意を行って連結・再射影する。異なる表現部分空間への同時参加が可能になり、単一ヘッドの平均化による阻害を避ける。各ヘッドの次元が小さいため総計算コストは単一ヘッドと同程度。
- 注意の3つの用途：エンコーダ・デコーダ注意（Qはデコーダ、K・Vはエンコーダ出力）、エンコーダ自己注意、デコーダ自己注意（後続位置を $-\infty$ でマスク）。
- 位置ごとのFFN（式(2)）：$\mathrm{FFN}(x)=\max(0,xW_{1}+b_{1})W_{2}+b_{2}$。位置ごとに同一だが層ごとにパラメータが異なる。カーネルサイズ1の畳み込み2層と等価。$d_{\text{model}}=512$、$d_{ff}=2048$。
- 埋め込み：2つの埋め込み層とソフトマックス前の線形変換で重み行列を共有。埋め込み層では重みに $\sqrt{d_{\text{model}}}$ を掛ける。
- 位置エンコーディング：正弦・余弦関数（$PE_{(pos,2i)}=sin(pos/10000^{2i/d_{\text{model}}})$、$PE_{(pos,2i+1)}=cos(pos/10000^{2i/d_{\text{model}}})$）。波長は $2\pi$ から $10000\cdot 2\pi$ までの等比数列。固定オフセット $k$ に対し $PE_{pos+k}$ は $PE_{pos}$ の線形関数になるため、相対位置への注意を学びやすい。学習された位置埋め込みとはほぼ同一の結果（Table 3行(E)）だが、訓練時より長い系列への外挿を期待して正弦波版を採用。

## 確認メモ

- Figure 2のキャプションの位置はarXiv HTML版に従った（§3.2.1の末尾、§3.2.2の直前）。
- §3.2.1の脚注1は、HTML版で脚注本文が文中に崩れて表示されていたため、BERTの形式に倣い "(Footnote 1: ...)" として末尾にまとめた。内容は原文の通りである。
