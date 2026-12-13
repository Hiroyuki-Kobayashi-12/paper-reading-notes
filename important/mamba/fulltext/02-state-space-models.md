# 2 State Space Models（状態空間モデル）

## 原文（English）

Structured state space sequence models (S4) are a recent class of sequence models for deep learning that are broadly related to RNNs, and CNNs, and classical state space models. They are inspired by a particular continuous system (1) that maps a 1-dimensional function or sequence $x(t)\in\mathbb{R}\mapsto y(t)\in\mathbb{R}$ through an implicit latent state $h(t)\in\mathbb{R}^{N}$.

Concretely, S4 models are defined with four parameters $(\Delta,\bm{A},\bm{B},\bm{C})$, which define a sequence-to-sequence transformation in two stages.

$$h^{\prime}(t)=\bm{A}h(t)+\bm{B}x(t) \tag{1a}$$

$$y(t)=\bm{C}h(t) \tag{1b}$$

$$h_{t}=\overline{\bm{A}}h_{t-1}+\overline{\bm{B}}x_{t} \tag{2a}$$

$$y_{t}=\bm{C}h_{t} \tag{2b}$$

$$\bm{\overline{K}}=(\bm{C}\bm{\overline{B}},\bm{C}\bm{\overline{A}}\bm{\overline{B}},\dots,\bm{C}\bm{\overline{A}}^{k}\bm{\overline{B}},\dots) \tag{3a}$$

$$y=x\ast\bm{\overline{K}} \tag{3b}$$

**Discretization.** The first stage transforms the "continuous parameters" $(\Delta,\bm{A},\bm{B})$ to "discrete parameters" $(\overline{\bm{A}},\overline{\bm{B}})$ through fixed formulas $\overline{\bm{A}}=f_{A}(\Delta,\bm{A})$ and $\overline{\bm{B}}=f_{B}(\Delta,\bm{A},\bm{B})$, where the pair $(f_{A},f_{B})$ is called a discretization rule.

Various rules can be used such as the zero-order hold (ZOH) defined in equation (4).

$$\overline{\bm{A}}=\exp(\Delta\bm{A})\qquad\overline{\bm{B}}=(\Delta\bm{A})^{-1}(\exp(\Delta\bm{A})-\bm{I})\cdot\Delta\bm{B} \tag{4}$$

Discretization has deep connections to continuous-time systems which can endow them with additional properties such as resolution invariance (Nguyen et al., 2022) and automatically ensuring that the model is properly normalized (Gu et al., 2023; Orvieto et al., 2023). It also has connections to gating mechanisms of RNNs (Tallec & Ollivier, 2018; Gu et al., 2020a) which we will revisit in Section 3.5. However, from a mechanical point of view discretization can simply be viewed as the first step of the computation graph in the forward pass of an SSM.

Alternate flavors of SSMs can bypass the discretization step and parameterize $(\overline{\bm{A}},\overline{\bm{B}})$ directly instead (Zhang et al., 2023), which may be easier to reason about.

**Computation.** After the parameters have been transformed from $(\Delta,\bm{A},\bm{B},\bm{C})\mapsto(\overline{\bm{A}},\overline{\bm{B}},\bm{C})$, the model can be computed in two ways, either as a linear recurrence (2) or a global convolution (3).

Commonly, the model uses the convolutional mode (3) for efficient parallelizable training (where the whole input sequence is seen ahead of time), and switched into recurrent mode (2) for efficient autoregressive inference (where the inputs are seen one timestep at a time).

**Linear Time Invariance (LTI).** An important property of equations (1) to (3) is that the model's dynamics are constant through time. In other words $(\Delta,\bm{A},\bm{B},\bm{C})$, and consequently $(\overline{\bm{A}},\overline{\bm{B}})$ as well, are fixed for all time-steps. This property is called linear time invariance (LTI), which is deeply connected to recurrence and convolutions. Informally, we think of LTI SSMs as being equivalent to any linear recurrence (2a) or convolution (3b), and use LTI as an umbrella term for these classes of models.

Thus far, all structured SSMs have been LTI (e.g. computed as convolutions) because of fundamental efficiency constraints, discussed in Section 3.3. However, a core insight of this work is that LTI models have fundamental limitations in modeling certain types of data, and our technical contributions involve removing the LTI constraint while overcoming the efficiency bottlenecks.

**Structure and Dimensions.** Finally, we note that structured SSMs are so named because computing them efficiently also requires imposing structure on the $\bm{A}$ matrix. The most popular form of structure is diagonal (Gupta et al., 2022; Gu et al., 2022a; Smith et al., 2023), which we also use.

In this case, the $\bm{A}\in\mathbb{R}^{N\times N},\bm{B}\in\mathbb{R}^{N\times 1},\bm{C}\in\mathbb{R}^{1\times N}$ matrices can all be represented by $N$ numbers. To operate over an input sequence $x$ of batch size $B$ and length $L$ with $D$ channels, the SSM is applied independently to each channel. Note that in this case, the total hidden state has dimension $DN$ per input, and computing it over the sequence length requires $O(BLDN)$ time and memory; this is the root of the fundamental efficiency bottleneck addressed in Section 3.3.

**General State Space Models.** We note that the term state space model has a very broad meaning which simply represents the notion of any recurrent process with a latent state. It has been used to refer to many disparate concepts in different disciplines, including Markov decision processes (MDP) (reinforcement learning (Hafner et al., 2020)), dynamic causal modeling (DCM) (computational neuroscience (Friston et al., 2003)), Kalman filters (controls (Kalman, 1960)), hidden Markov models (HMM) and linear dynamical systems (LDS) (machine learning), and recurrent (and sometimes convolutional) models at large (deep learning).

Throughout this entire paper we use the term "SSM" to refer exclusively to the class of structured SSMs or S4 models (Gu et al., 2022; Gupta et al., 2022; Gu et al., 2022a; Ma et al., 2023; Smith et al., 2023; Hasani et al., 2023) and use these terms interchangeably. For convenience we may also include derivatives of such models, such as those focusing on either the linear-recurrence or global-convolution viewpoints (Orvieto et al., 2023; Li et al., 2023; Poli et al., 2023), and clarify nuances when necessary.

**SSM Architectures.** SSMs are standalone sequence transformations that can be incorporated into end-to-end neural network architectures.

(We also sometimes call SSM architectures SSNNs, which are to SSM layers as CNNs are to linear convolution layers.)

We discuss some of the most well-known SSM architectures, many of which will also serve as our primary baselines.

- Linear attention (Katharopoulos et al., 2020) is an approximation of self-attention involving a recurrence which can be viewed as a degenerate linear SSM.

- H3 (Dao et al., 2023) generalized this recurrence to use S4; it can be viewed as an architecture with an SSM sandwiched by two gated connections (Figure 3). H3 also inserts a standard local convolution, which they frame as a shift-SSM, before the main SSM layer.

- Hyena (Poli et al., 2023) uses the same architecture as H3 but replaces the S4 layer with an MLP-parameterized global convolution (Romero et al., 2021).

- RetNet (Sun et al., 2023) adds an additional gate to the architecture and uses a simpler SSM, allowing an alternative parallelizable computation path, using a variant of multi-head attention (MHA) instead of convolutions.

- RWKV (Peng et al., 2023) is a recent RNN designed for language modeling based on another linear attention approximation, the attention-free Transformer (Zhai et al., 2021). Its main "WKV" mechanism involves LTI recurrences and can be viewed as the ratio of two SSMs.

Other closely related SSMs and architectures are discussed further in an extended related work (Appendix B). We highlight in particular S5 (Smith et al., 2023), QRNN (Bradbury et al., 2016), and SRU (Lei et al., 2017), which we view as the most closely related methods to our core selective SSM.

## 直訳

構造化状態空間系列モデル（Structured state space sequence models, S4）は、深層学習のための最近の系列モデルのクラスであり、RNNやCNN、古典的な状態空間モデルに広く関係している。それらは、1次元の関数または系列 $x(t)\in\mathbb{R}\mapsto y(t)\in\mathbb{R}$ を、暗黙の潜在状態 $h(t)\in\mathbb{R}^{N}$ を介して写像する、特定の連続システム（1）から着想を得ている。

具体的には、S4モデルは4つのパラメータ $(\Delta,\bm{A},\bm{B},\bm{C})$ で定義され、これらが2段階の系列から系列への変換を定義する。

$$h^{\prime}(t)=\bm{A}h(t)+\bm{B}x(t) \tag{1a}$$

$$y(t)=\bm{C}h(t) \tag{1b}$$

$$h_{t}=\overline{\bm{A}}h_{t-1}+\overline{\bm{B}}x_{t} \tag{2a}$$

$$y_{t}=\bm{C}h_{t} \tag{2b}$$

$$\bm{\overline{K}}=(\bm{C}\bm{\overline{B}},\bm{C}\bm{\overline{A}}\bm{\overline{B}},\dots,\bm{C}\bm{\overline{A}}^{k}\bm{\overline{B}},\dots) \tag{3a}$$

$$y=x\ast\bm{\overline{K}} \tag{3b}$$

**離散化（Discretization）。** 第一の段階は、「連続パラメータ（continuous parameters）」$(\Delta,\bm{A},\bm{B})$ を、固定された式 $\overline{\bm{A}}=f_{A}(\Delta,\bm{A})$ および $\overline{\bm{B}}=f_{B}(\Delta,\bm{A},\bm{B})$ を通じて「離散パラメータ（discrete parameters）」$(\overline{\bm{A}},\overline{\bm{B}})$ へ変換する。ここで、対 $(f_{A},f_{B})$ は離散化規則（discretization rule）と呼ばれる。

式（4）で定義されるゼロ次ホールド（zero-order hold, ZOH）のような、様々な規則を用いることができる。

$$\overline{\bm{A}}=\exp(\Delta\bm{A})\qquad\overline{\bm{B}}=(\Delta\bm{A})^{-1}(\exp(\Delta\bm{A})-\bm{I})\cdot\Delta\bm{B} \tag{4}$$

離散化は連続時間システムと深い結びつきを持ち、それは、解像度不変性（resolution invariance）（Nguyen et al., 2022）や、モデルが適切に正規化されることを自動的に保証すること（Gu et al., 2023; Orvieto et al., 2023）のような追加的な性質を、それらに与えることができる。それはまた、RNNのゲーティング機構（Tallec & Ollivier, 2018; Gu et al., 2020a）とも結びつきを持ち、我々はこれをSection 3.5で再び取り上げる。しかし、機械的な観点からは、離散化は単に、SSMの順伝播における計算グラフの最初のステップとして見ることができる。

SSMの代替的なフレーバーは、離散化ステップを迂回し、代わりに $(\overline{\bm{A}},\overline{\bm{B}})$ を直接パラメータ化することができる（Zhang et al., 2023）。これは、推論するのがより容易であるかもしれない。

**計算（Computation）。** パラメータが $(\Delta,\bm{A},\bm{B},\bm{C})\mapsto(\overline{\bm{A}},\overline{\bm{B}},\bm{C})$ と変換された後、モデルは2つの方法で計算できる。すなわち、線形回帰（2）として、あるいは大域的畳み込み（global convolution）（3）としてである。

通常、モデルは、効率的で並列化可能な訓練（入力系列全体が事前に見られる）のために畳み込みモード（3）を用い、効率的な自己回帰推論（入力が一度に1タイムステップずつ見られる）のために回帰モード（2）に切り替える。

**線形時間不変性（Linear Time Invariance, LTI）。** 式（1）から（3）の重要な性質は、モデルのダイナミクスが時間を通じて定数であることである。言い換えれば、$(\Delta,\bm{A},\bm{B},\bm{C})$ は、そしてその結果として $(\overline{\bm{A}},\overline{\bm{B}})$ もまた、すべてのタイムステップに対して固定されている。この性質は線形時間不変性（linear time invariance, LTI）と呼ばれ、回帰と畳み込みに深く結びついている。非形式的には、我々はLTI SSMを、任意の線形回帰（2a）または畳み込み（3b）と等価なものと考え、LTIをこれらのモデルのクラスに対する包括的な用語（umbrella term）として用いる。

これまで、すべての構造化SSMは、Section 3.3で議論される根本的な効率性の制約のために、LTIであった（例えば、畳み込みとして計算された）。しかし、本研究の中核的な洞察は、LTIモデルが特定の種類のデータをモデル化するうえで根本的な限界を持つことであり、我々の技術的貢献は、効率性のボトルネックを克服しながらLTIの制約を取り除くことを伴う。

**構造と次元（Structure and Dimensions）。** 最後に、構造化SSMがそのように名付けられているのは、それらを効率的に計算することが、$\bm{A}$ 行列に構造を課すことも必要とするからであることを、我々は指摘する。最も一般的な構造の形式は対角（diagonal）であり（Gupta et al., 2022; Gu et al., 2022a; Smith et al., 2023）、我々もこれを用いる。

この場合、$\bm{A}\in\mathbb{R}^{N\times N},\bm{B}\in\mathbb{R}^{N\times 1},\bm{C}\in\mathbb{R}^{1\times N}$ という行列は、すべて $N$ 個の数で表すことができる。バッチサイズ $B$、長さ $L$、$D$ チャネルを持つ入力系列 $x$ に対して動作するために、SSMは各チャネルに独立に適用される。この場合、隠れ状態全体は入力あたり次元 $DN$ を持ち、それを系列長にわたって計算することは $O(BLDN)$ の時間とメモリを必要とすることに注意されたい。これが、Section 3.3で対処される根本的な効率性ボトルネックの根源である。

**一般的な状態空間モデル（General State Space Models）。** 状態空間モデル（state space model）という用語は、潜在状態を持つ任意の回帰過程という概念を単に表す、非常に広い意味を持つことを、我々は指摘する。それは、異なる学問分野における多くの多様な概念を指すために用いられてきた。それらには、マルコフ決定過程（Markov decision processes, MDP）（強化学習（Hafner et al., 2020））、動的因果モデリング（dynamic causal modeling, DCM）（計算論的神経科学（Friston et al., 2003））、カルマンフィルタ（Kalman filters）（制御（Kalman, 1960））、隠れマルコフモデル（hidden Markov models, HMM）と線形動的システム（linear dynamical systems, LDS）（機械学習）、そして回帰モデル（および時には畳み込みモデル）全般（深層学習）が含まれる。

本論文全体を通じて、我々は「SSM」という用語を、構造化SSMまたはS4モデルのクラス（Gu et al., 2022; Gupta et al., 2022; Gu et al., 2022a; Ma et al., 2023; Smith et al., 2023; Hasani et al., 2023）を排他的に指すために用い、これらの用語を互換的に用いる。便宜上、我々は、そのようなモデルの派生形、例えば線形回帰または大域的畳み込みの観点のいずれかに焦点を当てるもの（Orvieto et al., 2023; Li et al., 2023; Poli et al., 2023）も含めることがあり、必要な場合にはニュアンスを明確にする。

**SSMアーキテクチャ（SSM Architectures）。** SSMは、エンドツーエンドのニューラルネットワークアーキテクチャに組み込むことができる、独立した系列変換である。

（我々はまた、SSMアーキテクチャをSSNNと呼ぶこともある。これは、線形畳み込み層に対するCNNの関係が、SSM層に対するSSNNの関係であるようなものである。）

我々は、最もよく知られたSSMアーキテクチャのいくつかを議論する。その多くは、我々の主要なベースラインとしても役立つ。

- 線形注意（Linear attention）（Katharopoulos et al., 2020）は、自己注意の近似であり、縮退した線形SSMと見ることができる回帰を伴う。

- H3（Dao et al., 2023）は、この回帰をS4を用いるように一般化した。それは、2つのゲート付き接続に挟まれたSSMを持つアーキテクチャと見ることができる（Figure 3）。H3はまた、主要なSSM層の前に、彼らがシフトSSM（shift-SSM）と位置づける、標準的な局所畳み込みを挿入する。

- Hyena（Poli et al., 2023）は、H3と同じアーキテクチャを用いるが、S4層を、MLPでパラメータ化された大域的畳み込み（Romero et al., 2021）で置き換える。

- RetNet（Sun et al., 2023）は、アーキテクチャに追加のゲートを加え、より単純なSSMを用いて、畳み込みの代わりにマルチヘッド注意（multi-head attention, MHA）の変種を用いる、代替の並列化可能な計算経路を可能にする。

- RWKV（Peng et al., 2023）は、別の線形注意近似である注意なしTransformer（attention-free Transformer）（Zhai et al., 2021）に基づいて、言語モデリングのために設計された最近のRNNである。その主要な「WKV」機構はLTI回帰を伴い、2つのSSMの比と見ることができる。

他の密接に関連するSSMとアーキテクチャは、拡張された関連研究（Appendix B）でさらに議論される。我々は特に、S5（Smith et al., 2023）、QRNN（Bradbury et al., 2016）、SRU（Lei et al., 2017）を強調する。我々はこれらを、我々の中核である選択的SSMに最も密接に関連する手法と見ている。

## 章まとめ

- 構造化状態空間系列モデル（S4）はRNN、CNN、古典的な状態空間モデルに広く関係し、1次元の関数または系列 $x(t)\in\mathbb{R}\mapsto y(t)\in\mathbb{R}$ を潜在状態 $h(t)\in\mathbb{R}^{N}$ を介して写像する連続システム（1）から着想を得ている。S4は4つのパラメータ $(\Delta,\bm{A},\bm{B},\bm{C})$ で定義され、2段階の系列から系列への変換を定める（式（1）〜（3））。
- 離散化（Discretization）：第一段階で連続パラメータ $(\Delta,\bm{A},\bm{B})$ を固定式 $\overline{\bm{A}}=f_{A}(\Delta,\bm{A})$、$\overline{\bm{B}}=f_{B}(\Delta,\bm{A},\bm{B})$ により離散パラメータ $(\overline{\bm{A}},\overline{\bm{B}})$ へ変換する。対 $(f_{A},f_{B})$ が離散化規則であり、例はゼロ次ホールド（ZOH、式（4）：$\overline{\bm{A}}=\exp(\Delta\bm{A})$、$\overline{\bm{B}}=(\Delta\bm{A})^{-1}(\exp(\Delta\bm{A})-\bm{I})\cdot\Delta\bm{B}$）。離散化は解像度不変性や適切な正規化の自動保証、RNNのゲーティング機構との結びつきを持つが、機械的には順伝播の計算グラフの最初のステップと見なせる。離散化を迂回して $(\overline{\bm{A}},\overline{\bm{B}})$ を直接パラメータ化する代替形もある。
- 計算（Computation）：$(\Delta,\bm{A},\bm{B},\bm{C})\mapsto(\overline{\bm{A}},\overline{\bm{B}},\bm{C})$ の変換後、線形回帰（2）としても大域的畳み込み（3）としても計算できる。通常は並列化可能な訓練に畳み込みモード（3）、自己回帰推論に回帰モード（2）を用いる。
- 線形時間不変性（LTI）：式（1）〜（3）ではダイナミクスが時間を通じて定数であり、$(\Delta,\bm{A},\bm{B},\bm{C})$ と $(\overline{\bm{A}},\overline{\bm{B}})$ がすべてのタイムステップで固定される。LTI SSMは任意の線形回帰（2a）または畳み込み（3b）と等価と見なされる。これまでの構造化SSMは効率性の制約からすべてLTIだったが、LTIには特定のデータのモデリングにおける根本的な限界があり、本研究は効率性のボトルネックを克服しながらLTI制約を取り除く。
- 構造と次元（Structure and Dimensions）：効率的な計算には $\bm{A}$ 行列への構造が必要で、最も一般的な対角構造を用いる。この場合 $\bm{A}\in\mathbb{R}^{N\times N},\bm{B}\in\mathbb{R}^{N\times 1},\bm{C}\in\mathbb{R}^{1\times N}$ はすべて $N$ 個の数で表せる。SSMは $D$ チャネルの各チャネルに独立に適用され、隠れ状態全体は入力あたり次元 $DN$、系列長にわたる計算は $O(BLDN)$ の時間とメモリを要し、これが効率性ボトルネックの根源である。
- 一般的な状態空間モデル（General State Space Models）：「状態空間モデル」は潜在状態を持つ任意の回帰過程を表す広い用語で、MDP、DCM、カルマンフィルタ、HMMとLDS、回帰（時には畳み込み）モデル全般など多様な概念を指してきた。本論文では「SSM」は構造化SSMまたはS4モデルのクラスを排他的に指し、便宜上その派生形も含めることがある。
- SSMアーキテクチャ（SSM Architectures）：SSMはエンドツーエンドのニューラルネットワークに組み込める独立した系列変換であり、SSMアーキテクチャはSSNNとも呼ばれる。主要なベースラインでもある既知のアーキテクチャは、線形注意（縮退した線形SSMと見なせる回帰を伴う自己注意の近似）、H3（S4を用いるよう一般化し、2つのゲート付き接続に挟まれたSSMと、主要SSM層の前の局所畳み込み＝シフトSSMを持つ）、Hyena（H3と同じアーキテクチャでS4層をMLPパラメータ化の大域的畳み込みに置換）、RetNet（追加ゲートとより単純なSSM、畳み込みの代わりにMHAの変種による並列化可能な計算経路）、RWKV（注意なしTransformerに基づく言語モデリング用RNNで、「WKV」機構はLTI回帰を伴い2つのSSMの比と見なせる）。他の関連SSM・アーキテクチャはAppendix Bで議論され、特にS5、QRNN、SRUが中核の選択的SSMに最も密接に関連する。
