# 3 手法（Method）

## 原文（English）

Figure 1: Model overview. We split an image into fixed-size patches, linearly embed each of them, add position embeddings, and feed the resulting sequence of vectors to a standard Transformer encoder. In order to perform classification, we use the standard approach of adding an extra learnable "classification token" to the sequence. The illustration of the Transformer encoder was inspired by Vaswani et al. (2017).

![Figure 1 切り抜き](../images/fig1.png)

In model design we follow the original Transformer (Vaswani et al., 2017) as closely as possible. An advantage of this intentionally simple setup is that scalable NLP Transformer architectures – and their efficient implementations – can be used almost out of the box.

### 3.1 Vision Transformer (ViT)

An overview of the model is depicted in Figure 1. The standard Transformer receives as input a 1D sequence of token embeddings. To handle 2D images, we reshape the image $\mathbf{x}\in\mathbb{R}^{H\times W\times C}$ into a sequence of flattened 2D patches $\mathbf{x}_{p}\in\mathbb{R}^{N\times(P^{2}\cdot C)}$, where $(H,W)$ is the resolution of the original image, $C$ is the number of channels, $(P,P)$ is the resolution of each image patch, and $N=HW/P^{2}$ is the resulting number of patches, which also serves as the effective input sequence length for the Transformer. The Transformer uses constant latent vector size $D$ through all of its layers, so we flatten the patches and map to $D$ dimensions with a trainable linear projection (Eq. 1). We refer to the output of this projection as the patch embeddings.

Similar to BERT's `[class]` token, we prepend a learnable embedding to the sequence of embedded patches ($\mathbf{z}_{0}^{0}=\mathbf{x}_{\text{class}}$), whose state at the output of the Transformer encoder ($\mathbf{z}^{0}_{L}$) serves as the image representation $\mathbf{y}$ (Eq. 4). Both during pre-training and fine-tuning, a classification head is attached to $\mathbf{z}^{0}_{L}$. The classification head is implemented by a MLP with one hidden layer at pre-training time and by a single linear layer at fine-tuning time.

Position embeddings are added to the patch embeddings to retain positional information. We use standard learnable 1D position embeddings, since we have not observed significant performance gains from using more advanced 2D-aware position embeddings (Appendix D.4). The resulting sequence of embedding vectors serves as input to the encoder.

The Transformer encoder (Vaswani et al., 2017) consists of alternating layers of multiheaded self-attention (MSA, see Appendix A) and MLP blocks (Eq. 2, 3). Layernorm (LN) is applied before every block, and residual connections after every block (Wang et al., 2019; Baevski & Auli, 2019). The MLP contains two layers with a GELU non-linearity.

$$
\begin{aligned}
\mathbf{z}_{0} &= [\mathbf{x}_{\text{class}};\,\mathbf{x}^{1}_{p}\mathbf{E};\,\mathbf{x}^{2}_{p}\mathbf{E};\cdots;\,\mathbf{x}^{N}_{p}\mathbf{E}]+\mathbf{E}_{pos}, & \mathbf{E}\in\mathbb{R}^{(P^{2}\cdot C)\times D},\,\mathbf{E}_{pos}\in\mathbb{R}^{(N+1)\times D} \tag{1} \\
\mathbf{z^{\prime}}_{\ell} &= \operatorname{MSA}(\operatorname{LN}(\mathbf{z}_{\ell-1}))+\mathbf{z}_{\ell-1}, & \ell=1\ldots L \tag{2} \\
\mathbf{z}_{\ell} &= \operatorname{MLP}(\operatorname{LN}(\mathbf{z^{\prime}}_{\ell}))+\mathbf{z^{\prime}}_{\ell}, & \ell=1\ldots L \tag{3} \\
\mathbf{y} &= \operatorname{LN}(\mathbf{z}_{L}^{0}) \tag{4}
\end{aligned}
$$

#### Inductive bias.

We note that Vision Transformer has much less image-specific inductive bias than CNNs. In CNNs, locality, two-dimensional neighborhood structure, and translation equivariance are baked into each layer throughout the whole model. In ViT, only MLP layers are local and translationally equivariant, while the self-attention layers are global. The two-dimensional neighborhood structure is used very sparingly: in the beginning of the model by cutting the image into patches and at fine-tuning time for adjusting the position embeddings for images of different resolution (as described below). Other than that, the position embeddings at initialization time carry no information about the 2D positions of the patches and all spatial relations between the patches have to be learned from scratch.

#### Hybrid Architecture.

As an alternative to raw image patches, the input sequence can be formed from feature maps of a CNN (LeCun et al., 1989). In this hybrid model, the patch embedding projection $\mathbf{E}$ (Eq. 1) is applied to patches extracted from a CNN feature map. As a special case, the patches can have spatial size 1x1, which means that the input sequence is obtained by simply flattening the spatial dimensions of the feature map and projecting to the Transformer dimension. The classification input embedding and position embeddings are added as described above.

### 3.2 Fine-tuning and Higher Resolution

Typically, we pre-train ViT on large datasets, and fine-tune to (smaller) downstream tasks. For this, we remove the pre-trained prediction head and attach a zero-initialized $D\times K$ feedforward layer, where $K$ is the number of downstream classes. It is often beneficial to fine-tune at higher resolution than pre-training (Touvron et al., 2019; Kolesnikov et al., 2020). When feeding images of higher resolution, we keep the patch size the same, which results in a larger effective sequence length. The Vision Transformer can handle arbitrary sequence lengths (up to memory constraints), however, the pre-trained position embeddings may no longer be meaningful. We therefore perform 2D interpolation of the pre-trained position embeddings, according to their location in the original image. Note that this resolution adjustment and patch extraction are the only points at which an inductive bias about the 2D structure of the images is manually injected into the Vision Transformer.

## 直訳

図1：モデルの概要。私たちは画像を固定サイズのパッチに分割し、それぞれを線形に埋め込み、位置埋め込みを加え、その結果得られるベクトルの系列を標準的なTransformerエンコーダに入力する。分類を行うために、系列に追加の学習可能な「分類トークン（classification token）」を加えるという標準的なアプローチを用いる。Transformerエンコーダの図はVaswani et al. (2017)に触発されたものである。

![Figure 1 切り抜き](../images/fig1.png)

モデル設計において、私たちは元のTransformer（Vaswani et al., 2017）に可能な限り忠実に従う。この意図的にシンプルな設定の利点は、スケーラブルなNLP Transformerアーキテクチャ――およびその効率的な実装――を、ほぼそのまま（out of the boxで）使えることである。

### 3.1 Vision Transformer（ViT）

モデルの概要は図1に描かれている。標準的なTransformerは、入力としてトークン埋め込みの1次元系列を受け取る。2次元画像を扱うために、私たちは画像 $\mathbf{x}\in\mathbb{R}^{H\times W\times C}$ を、平坦化された2次元パッチの系列 $\mathbf{x}_{p}\in\mathbb{R}^{N\times(P^{2}\cdot C)}$ に変形（reshape）する。ここで $(H,W)$ は元の画像の解像度、$C$ はチャンネル数、$(P,P)$ は各画像パッチの解像度、そして $N=HW/P^{2}$ はその結果得られるパッチの数であり、これはTransformerにとっての実効的な入力系列長としても機能する。Transformerはそのすべての層を通して一定の潜在ベクトルサイズ $D$ を用いるため、私たちはパッチを平坦化し、学習可能な線形射影によって $D$ 次元へ写像する（式1）。私たちはこの射影の出力をパッチ埋め込みと呼ぶ。

BERTの `[class]` トークンと同様に、私たちは埋め込まれたパッチの系列の先頭に学習可能な埋め込みを付加し（$\mathbf{z}_{0}^{0}=\mathbf{x}_{\text{class}}$）、そのTransformerエンコーダの出力における状態（$\mathbf{z}^{0}_{L}$）が画像表現 $\mathbf{y}$ として機能する（式4）。事前学習時にもファインチューニング時にも、分類ヘッドが $\mathbf{z}^{0}_{L}$ に取り付けられる。分類ヘッドは、事前学習時には隠れ層を1つ持つMLPによって、ファインチューニング時には単一の線形層によって実装される。

位置情報を保持するために、位置埋め込みがパッチ埋め込みに加えられる。私たちは標準的な学習可能な1次元位置埋め込みを用いる。なぜなら、より高度な2次元を意識した位置埋め込みを用いても有意な性能向上が観察されなかったからである（付録D.4）。その結果得られる埋め込みベクトルの系列が、エンコーダへの入力として機能する。

Transformerエンコーダ（Vaswani et al., 2017）は、マルチヘッド自己注意（MSA、付録A参照）とMLPブロックの交互の層から構成される（式2、3）。LayerNorm（LN）は各ブロックの前に適用され、残差接続は各ブロックの後に適用される（Wang et al., 2019; Baevski & Auli, 2019）。MLPは、GELU非線形性を持つ2つの層を含む。

$$
\begin{aligned}
\mathbf{z}_{0} &= [\mathbf{x}_{\text{class}};\,\mathbf{x}^{1}_{p}\mathbf{E};\,\mathbf{x}^{2}_{p}\mathbf{E};\cdots;\,\mathbf{x}^{N}_{p}\mathbf{E}]+\mathbf{E}_{pos}, & \mathbf{E}\in\mathbb{R}^{(P^{2}\cdot C)\times D},\,\mathbf{E}_{pos}\in\mathbb{R}^{(N+1)\times D} \tag{1} \\
\mathbf{z^{\prime}}_{\ell} &= \operatorname{MSA}(\operatorname{LN}(\mathbf{z}_{\ell-1}))+\mathbf{z}_{\ell-1}, & \ell=1\ldots L \tag{2} \\
\mathbf{z}_{\ell} &= \operatorname{MLP}(\operatorname{LN}(\mathbf{z^{\prime}}_{\ell}))+\mathbf{z^{\prime}}_{\ell}, & \ell=1\ldots L \tag{3} \\
\mathbf{y} &= \operatorname{LN}(\mathbf{z}_{L}^{0}) \tag{4}
\end{aligned}
$$

#### 帰納バイアス（Inductive bias）。

Vision TransformerはCNNよりも画像固有の帰納バイアスがはるかに少ないことに注意する。CNNでは、局所性、2次元近傍構造、平行移動同変性が、モデル全体を通して各層に焼き込まれている。ViTでは、MLP層だけが局所的で平行移動同変であり、一方自己注意層はグローバルである。2次元近傍構造は非常に控えめに用いられる。すなわち、モデルの冒頭で画像をパッチに切り分けることと、ファインチューニング時に異なる解像度の画像のために位置埋め込みを調整すること（以下に述べる）においてである。それ以外では、初期化時の位置埋め込みはパッチの2次元位置についての情報を何も持たず、パッチ間のすべての空間的関係はゼロから学習されなければならない。

#### ハイブリッドアーキテクチャ（Hybrid Architecture）。

生の画像パッチの代替として、入力系列はCNN（LeCun et al., 1989）の特徴マップから形成することができる。このハイブリッドモデルでは、パッチ埋め込み射影 $\mathbf{E}$（式1）は、CNN特徴マップから抽出されたパッチに適用される。特殊な場合として、パッチは空間サイズ1x1を持つことができ、これは、入力系列が特徴マップの空間次元を単に平坦化し、Transformerの次元へ射影することによって得られることを意味する。分類入力埋め込みと位置埋め込みは、上に述べたように加えられる。

### 3.2 ファインチューニングと高解像度（Fine-tuning and Higher Resolution）

典型的には、私たちはViTを大規模データセットで事前学習し、（より小さい）下流タスクへファインチューニングする。そのために、事前学習済みの予測ヘッドを取り除き、ゼロ初期化された $D\times K$ のフィードフォワード層を取り付ける。ここで $K$ は下流クラスの数である。事前学習よりも高い解像度でファインチューニングすることが有益な場合が多い（Touvron et al., 2019; Kolesnikov et al., 2020）。より高い解像度の画像を入力するとき、私たちはパッチサイズを同じに保ち、その結果、より大きな実効系列長になる。Vision Transformerは（メモリ制約の範囲内で）任意の系列長を扱うことができるが、事前学習済みの位置埋め込みはもはや意味を持たなくなるかもしれない。したがって私たちは、元の画像におけるそれらの位置に従って、事前学習済み位置埋め込みの2次元補間を行う。この解像度調整とパッチ抽出が、画像の2次元構造についての帰納バイアスがVision Transformerに手作業で注入される唯一の箇所であることに注意する。

## 章まとめ

- 設計方針は元のTransformer（Vaswani et al., 2017）に可能な限り忠実に従うこと。意図的にシンプルにすることで、スケーラブルなNLP Transformerアーキテクチャとその効率的実装をほぼそのまま使える（図1）。
- 入力の作り方：画像 $\mathbf{x}\in\mathbb{R}^{H\times W\times C}$ を平坦化した2次元パッチ系列 $\mathbf{x}_{p}\in\mathbb{R}^{N\times(P^{2}\cdot C)}$（$N=HW/P^{2}$ が実効系列長）に変形し、学習可能な線形射影 $\mathbf{E}$ で潜在次元 $D$ へ写像してパッチ埋め込みとする（式1）。
- BERTの `[class]` トークンと同様に、学習可能な分類トークン $\mathbf{x}_{\text{class}}$ を系列先頭に付加し、エンコーダ出力のその状態 $\mathbf{z}^{0}_{L}$ を画像表現 $\mathbf{y}=\operatorname{LN}(\mathbf{z}_{L}^{0})$ とする（式4）。分類ヘッドは事前学習時は隠れ層1つのMLP、ファインチューニング時は単一線形層。
- 位置埋め込みは標準的な学習可能な1次元位置埋め込み $\mathbf{E}_{pos}\in\mathbb{R}^{(N+1)\times D}$。2次元を意識した位置埋め込みでも有意な性能向上はなかった（付録D.4）。
- エンコーダはマルチヘッド自己注意（MSA）とMLPブロックの交互層で、各ブロック前にLayerNorm、後に残差接続（式2、3）。MLPはGELU非線形性を持つ2層。
- 帰納バイアス：ViTはCNNより画像固有の帰納バイアスがはるかに少ない。CNNでは局所性・2次元近傍構造・平行移動同変性が各層に焼き込まれているが、ViTではMLP層だけが局所的・平行移動同変で、自己注意層はグローバル。2次元近傍構造の利用は冒頭のパッチ分割とファインチューニング時の位置埋め込み調整のみで、空間的関係はゼロから学習する必要がある。
- ハイブリッドアーキテクチャ：生パッチの代わりにCNN特徴マップから入力系列を作ることもできる。パッチ埋め込み射影 $\mathbf{E}$ を特徴マップから抽出したパッチに適用し、特殊な場合として空間サイズ1x1（特徴マップの空間次元を平坦化して射影）も可能。
- ファインチューニング：大規模データで事前学習し小さい下流タスクへ転移する。予測ヘッドを外し、ゼロ初期化した $D\times K$ フィードフォワード層（$K$ は下流クラス数）を取り付ける。
- 高解像度ファインチューニング：パッチサイズを保つと系列長が増える。ViTはメモリ制約内で任意の系列長を扱えるが、位置埋め込みが意味を失うため、元の画像位置に従って2次元補間する。解像度調整とパッチ抽出が、2次元構造の帰納バイアスを手作業で注入する唯一の箇所である。
