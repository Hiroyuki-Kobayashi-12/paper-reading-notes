# Appendix B Related Work（付録B 関連研究）

## 原文（English）

We overview several prior works related to our methods. We mention that some of the most closely related models include recurrent layers such as S4, S5, and quasi-RNNs; as well as end-to-end architectures such as H3, RetNet, and RWKV.

### B.1 S4 Variants and Derivatives

We describe a brief overview of some structured SSMs from past work, particularly those that have a relation to our method.

- S4 (Gu et al., 2021; Gu et al., 2022) introduced the first structured SSM, describing diagonal structure and diagonal plus low-rank (DPLR). It focused on efficient convolutional algorithms for DPLR SSMs due to a connection to continuous-time online memorization (HIPPO) (Gu et al., 2020).

- DSS (Gupta et al., 2022) first discovered the empirical effectiveness of diagonal structured SSMs by approximating the HIPPO initialization. This was expanded on theoretically in S4D (Gu et al., 2022a).

- S5 (Smith et al., 2023) independently discovered the diagonal SSM approximation, and is the first S4 model to be computed recurrently with the parallel scan. However, this required lowering the effective state dimension, which they accomplished by switching the SSM dimensions from a SISO (single-input single-output) to MIMO (multi-input multi-output) formulation. Our proposed S6 shares the scan, but differs by (i) keeping the SISO dimensions, which provides a larger effective recurrent state, (ii) using a hardware-aware algorithm to overcome the computation issue, (iii) adding the selection mechanism.

Lu et al. (2023) applied S5 to meta-RL in order to handle resetting the SSM state between episode trajectories. Their mechanism can be viewed as a particular hard-coded instance of a selection mechanism, where $\overline{\bm{A}}$ is manually set to $0$, instead of our learnable mechanism that depends on the input. It would be interesting to apply selective SSMs generically to this setting and probe if the model has learned to automatically reset its state on episode boundaries.

- Mega (Ma et al., 2023) introduced a simplification of S4 to be real- instead of complex-valued, giving it an interpretation of being an exponential moving average (EMA). They additionally make an interesting connection of the discretization step of SSMs to an EMA damping term. Contrary to findings in the original S4 papers, this was the first model to show that real-valued SSMs are empirically effective in certain settings or when combined with different architectural components.

- Liquid S4 (Hasani et al., 2023) is also motivated by augmenting S4 with an input-dependent state transition. From this perspective it shares similarity to selection mechanisms, although in a limited form which is still computed convolutionally and close to LTI.

- SGConv (Li et al., 2023), Hyena (Poli et al., 2023), LongConv (Fu et al., 2023), MultiresConv (Shi et al., 2023a), and Toeplitz Neural Network (Qin et al., 2023) all focus on the convolutional representation of S4 and create global or long convolution kernels with different parameterizations. However, these methods cannot do fast autoregressive inference directly.

Notably, all of these methods, and all other structured SSMs that we are aware of, have been non-selective and usually strictly LTI (linear time invariant).

### B.2 SSM Architectures

We use SSM architectures or state space neural networks (SSNN) to refer to deep neural network architectures incorporating one of the previous SSMs as a black box layer.

- GSS (Mehta et al., 2023) was the first gated neural network architecture incorporating SSMs. It is motivated by the gated attention unit (GAU) of Hua et al. (2022) and looks quite similar to our block, except with additional projections. Most importantly, its projection contracts the model dimension to reduce the state size of the SSM, while ours expands the model dimension in order to increase the state size, based on the motivation in Section 3.1.

- Mega (Ma et al., 2023) combined the EMA simplification of S4 described above into a hybrid architecture using an efficient attention approximation.

- H3 (Dao et al., 2023) is motivated by combining S4 with linear attention (Katharopoulos et al., 2020). It is the first to generalize this formulation of linear attention to more general recurrences, which is also the basis of later architectures.

- Selective S4 (Wang et al., 2023) incorporates S4 as a black box to generate a binary mask which is multiplied on the input. While sharing the "selection" name, we consider this an architectural modification that is closer to architectural gating than a selection mechanism (Appendix A). For example, we hypothesize that it would not solve the Selective Copying task because simply masking out the irrelevant inputs does not affect the spacing between the relevant ones (indeed, the Selective Copying task can even be viewed as coming pre-masked if the noise tokens are embedded to 0).

- RetNet (Sun et al., 2023) is also based on Linear Attention and very similar to H3, but reduces the inner S4 layer to a special case where the state dimension is $N=1$. Although not framed as such, its recurrence can be viewed as a special case of a linear SSM.

Its primary source of improvement is using a linear attention with large head dimension, which can be viewed as another method to perform input-dependent state expansion. Using a larger head dimension in the context of linear attention variants was first done by H3, but not extensively used since this requires a proportional amount of extra computation. RetNet avoids this with an alternate way to parallelize the computation with a variant of standard multi-head attention instead of convolutions, made feasible by their particular special case of SSMs which acts as a simple EMA.

- RWKV (Peng et al., 2023) is another recent RNN designed for language modeling. It is based on AFT (attention-free Transformer (Zhai et al., 2021)), another variant of linear attention. Its main "WKV" mechanism involves LTI recurrences and can be seen as the ratio of two SSMs.

We also highlight the gated attention unit (GAU) from Hua et al. (2022), which was motivated by combining the Transformer's MHA and MLP blocks together and was an inspiration for our architecture (Section 3.4) combining the H3 and MLP blocks.

### B.3 Relationship to RNNs

RNNs and SSMs are broadly related, as they both involve the concepts of recurrence on a latent state.

Several older RNNs such as the strongly typed RNN (Balduzzi & Ghifary, 2016), quasi-RNN (QRNN) (Bradbury et al., 2016), and simple recurrent unit (SRU) (Lei et al., 2017; Lei, 2021) involve forms of gated RNNs without time-wise nonlinearities. Because of the connections of gating mechanisms and selection mechanisms, these can be viewed as cases of selective SSMs, and are thus more powerful in a sense than the family of LTI structured SSMs above. The main differences are:

- They do not use state expansion ($N=1$) or selective $\bm{B},\bm{C}$ parameters, both of which are important for performance (Section 4.6).

- They use a heuristic gating mechanism, which we generalize as a consequence of the selection mechanism + discretization (Theorem 1). The connections to principled SSM theory provides better parameterizations and initializations (Section 3.6).

Additionally, older RNNs famously suffered from efficiency issues and the vanishing gradients problem (Hochreiter, 1991; Hochreiter et al., 2001; Pascanu et al., 2013), both caused by their sequential nature. The former could be solved for some of the above RNNs by leveraging the parallel scan (Martin & Cundy, 2018), but the latter was difficult without theory later developed for SSMs. For example, modern structured SSMs differ in more careful parameterization of the recurrent dynamics inspired by classical SSM theory (e.g. through discretization (Gu et al., 2021; Gu et al., 2023)), or direct analysis (Orvieto et al., 2023; Kaul, 2020; Gupta et al., 2022a)).

We also note that there is a long line of work on orthogonal RNNs (Arjovsky et al., 2016; Henaff et al., 2016; Mhammedi et al., 2017; Vorontsov et al., 2017; Lezcano-Casado & Martínez-Rubio, 2019) which are motivated by constraining the $\overline{\bm{A}}$ transition matrix to be orthogonal or unitary, in order to control its eigenvalues and prevent the vanishing gradient problem. However, these had other limitations; we believe that these stem from the fact that orthogonal/unitary RNNs are also LTI. For example, they are almost always evaluated on the Copying task which they can solve perfectly, but observed to struggle on the Selective Copying task (Jing et al., 2019).

### B.4 Linear Attention

The Linear Attention (LA) (Katharopoulos et al., 2020) framework is an important result popularizing kernel attention and showing how it relates to recurrent autoregressive models. Many variants have proposed alternative kernels and other modifications. Random Feature Attention (RFA) (Peng et al., 2021) chooses the kernel feature map to approximate softmax attention (i.e. the $\exp$ feature map) using the random Fourier feature approximation of Gaussian kernels (Rahimi & Recht, 2007). Performer (Choromanski et al., 2021) finds an approximation to the exponential kernel involving only positive features, which also allows the softmax normalization term. TransNormer (Qin et al., 2022) showed that the LA denominator term can be unstable and proposed replacing it with a LayerNorm. cosFormer (Qin et al., 2022a) augments RFA with a cosine reweighting mechanism that incorporates positional information to emphasize locality. Linear Randomized Attention (Zheng et al., 2022) generalize RFA from the perspective of importance sampling, and generalize it to provide better estimates of the full softmax kernel (rather than just the $\exp$-transformed numerator).

Aside from kernel attention, many other variants of efficient attention exist; the survey Tay et al. (2022) offers an extensive categorization of many of these.

### B.5 Long Context Models

Long context has become a popular subject, and several recent models have claimed to scale to longer and longer sequences. However, these are often from a computational standpoint and have not been extensively validated. These include:

- Recurrent Memory Transformer (Bulatov et al., 2023), a lightweight wrapper around a Transformer backbone. It showed ability to generalize up to 1M sequences but only on synthetic memorization tasks; their main result is similar to our Induction Heads extrapolation experiment (Figure 5).

- LongNet (Ding et al., 2023), which claimed to scale to 1B length but only evaluated on length $<100K$ for actual tasks.

- Hyena and HyenaDNA (Poli et al., 2023; Nguyen et al., 2023), which claimed to leverage up to 1M context. However, their experiments trained on proportionally more data at longer contexts, making it hard to conclude if quality improvements at 1M context are due to context length or due to more data and computation.

- Sparse Transformer (Child et al., 2019) showed a proof-of-concept of using a strided sparse attention Transformer to model audio waveforms of length $2^{20}=1048576$, although did not discuss performance tradeoffs when controlling for computation and model size.

In contrast, we believe this work presents one of the first approaches to meaningfully demonstrate increasing performance with longer context.

## 直訳

我々の手法に関連するいくつかの先行研究を概観する。最も密接に関連するモデルには、S4、S5、quasi-RNNのような回帰層や、H3、RetNet、RWKVのようなエンドツーエンドのアーキテクチャが含まれることを述べておく。

### B.1 S4の変種と派生（S4 Variants and Derivatives）

過去の研究におけるいくつかの構造化SSM、特に我々の手法と関係のあるものについて、簡潔な概観を述べる。

- S4（Gu et al., 2021; Gu et al., 2022）は最初の構造化SSMを導入し、対角構造と対角＋低ランク（diagonal plus low-rank、DPLR）を記述した。それは、連続時間のオンライン記憶（HIPPO）（Gu et al., 2020）とのつながりのため、DPLR SSMに対する効率的な畳み込みアルゴリズムに焦点を当てた。

- DSS（Gupta et al., 2022）は、HIPPO初期化を近似することにより、対角構造化SSMの実証的な有効性を初めて発見した。これはS4D（Gu et al., 2022a）において理論的に拡張された。

- S5（Smith et al., 2023）は対角SSM近似を独立に発見し、並列スキャン（parallel scan）で回帰的に計算される最初のS4モデルである。しかし、これには実効的な状態次元を下げることが必要であり、彼らはSSMの次元をSISO（single-input single-output、単一入力単一出力）からMIMO（multi-input multi-output、多入力多出力）の定式化へ切り替えることでそれを達成した。我々の提案するS6はスキャンを共有するが、(i) より大きな実効的な回帰状態を提供するSISO次元を保つこと、(ii) 計算の問題を克服するためにハードウェアを意識した（hardware-aware）アルゴリズムを用いること、(iii) 選択機構を追加すること、において異なる。

Lu et al.（2023）は、エピソード軌道の間でSSMの状態をリセットすることを扱うために、S5をメタ強化学習（meta-RL）に適用した。彼らの機構は、入力に依存する我々の学習可能な機構の代わりに、$\overline{\bm{A}}$ が手動で $0$ に設定される、選択機構の特定のハードコードされた事例と見ることができる。選択的SSMをこの設定に一般的に適用し、モデルがエピソード境界で自動的に状態をリセットすることを学習したかどうかを調べることは興味深いだろう。

- Mega（Ma et al., 2023）は、S4を複素数値ではなく実数値にする単純化を導入し、それに指数移動平均（exponential moving average、EMA）であるという解釈を与えた。彼らはさらに、SSMの離散化ステップとEMAの減衰項との興味深いつながりを示している。元のS4論文における知見とは対照的に、これは、実数値SSMが特定の設定において、あるいは異なるアーキテクチャ構成要素と組み合わせたときに実証的に有効であることを示した最初のモデルであった。

- Liquid S4（Hasani et al., 2023）も、入力依存の状態遷移でS4を拡張することに動機づけられている。この観点から、それは選択機構と類似性を共有するが、依然として畳み込み的に計算され、LTIに近い、限定的な形態である。

- SGConv（Li et al., 2023）、Hyena（Poli et al., 2023）、LongConv（Fu et al., 2023）、MultiresConv（Shi et al., 2023a）、Toeplitz Neural Network（Qin et al., 2023）はすべて、S4の畳み込み表現に焦点を当て、異なるパラメータ化で大域的または長い畳み込みカーネルを作成する。しかし、これらの手法は高速な自己回帰推論を直接行うことはできない。

注目すべきことに、これらの手法のすべて、および我々が知る他のすべての構造化SSMは、非選択的（non-selective）であり、通常は厳密にLTI（linear time invariant、線形時不変）であった。

### B.2 SSMアーキテクチャ（SSM Architectures）

我々は、SSMアーキテクチャまたは状態空間ニューラルネットワーク（state space neural networks、SSNN）を、前述のSSMの1つをブラックボックス層として組み込む深層ニューラルネットワークアーキテクチャを指すために用いる。

- GSS（Mehta et al., 2023）は、SSMを組み込む最初のゲート付きニューラルネットワークアーキテクチャであった。それはHua et al.（2022）のゲート付き注意ユニット（gated attention unit、GAU）に動機づけられ、追加の射影を除けば我々のブロックとかなり似て見える。最も重要なことに、その射影はSSMの状態サイズを減らすためにモデル次元を縮小するが、我々の射影は、3.1節の動機に基づいて、状態サイズを増やすためにモデル次元を拡張する。

- Mega（Ma et al., 2023）は、上記のS4のEMA単純化を、効率的な注意近似を用いるハイブリッドアーキテクチャに組み合わせた。

- H3（Dao et al., 2023）は、S4を線形注意（Katharopoulos et al., 2020）と組み合わせることに動機づけられている。それは、この線形注意の定式化をより一般的な回帰へ一般化した最初のものであり、後のアーキテクチャの基礎でもある。

- Selective S4（Wang et al., 2023）は、入力に乗算されるバイナリマスクを生成するために、S4をブラックボックスとして組み込む。「選択」という名前を共有するが、我々はこれを、選択機構よりもアーキテクチャ的なゲーティングに近いアーキテクチャ的変更とみなす（付録A）。例えば、我々は、それがSelective Copyingタスクを解けないだろうと仮説を立てる。なぜなら、無関係な入力を単にマスクアウトすることは、関係のある入力同士の間隔に影響しないからである（実際、ノイズトークンが0に埋め込まれるなら、Selective Copyingタスクは事前にマスクされた状態で与えられているとさえ見ることができる）。

- RetNet（Sun et al., 2023）も線形注意に基づいており、H3と非常に似ているが、内部のS4層を、状態次元が $N=1$ である特殊ケースに還元する。そのようには定式化されていないが、その回帰は線形SSMの特殊ケースと見ることができる。

その改善の主要な源は、大きなヘッド次元を持つ線形注意を用いることであり、これは入力依存の状態拡張を行う別の方法と見ることができる。線形注意の変種の文脈でより大きなヘッド次元を用いることはH3によって最初に行われたが、それに比例する量の追加計算を必要とするため、広くは用いられてこなかった。RetNetは、畳み込みの代わりに標準的なマルチヘッド注意の変種を用いて計算を並列化する代替の方法でこれを回避するが、これは、単純なEMAとして作用する彼らのSSMの特定の特殊ケースによって可能になった。

- RWKV（Peng et al., 2023）は、言語モデリングのために設計された別の最近のRNNである。それはAFT（attention-free Transformer（Zhai et al., 2021））、すなわち線形注意の別の変種に基づいている。その主要な「WKV」機構はLTI回帰を含み、2つのSSMの比と見ることができる。

我々はまた、Hua et al.（2022）のゲート付き注意ユニット（GAU）も強調する。それはTransformerのMHAブロックとMLPブロックを組み合わせることに動機づけられ、H3ブロックとMLPブロックを組み合わせる我々のアーキテクチャ（3.4節）の着想源であった。

### B.3 RNNとの関係（Relationship to RNNs）

RNNとSSMは、どちらも潜在状態上の回帰の概念を含むため、広く関連している。

strongly typed RNN（Balduzzi & Ghifary, 2016）、quasi-RNN（QRNN）（Bradbury et al., 2016）、simple recurrent unit（SRU）（Lei et al., 2017; Lei, 2021）のような、いくつかの古いRNNは、時間方向の非線形性を持たないゲート付きRNNの形態を含む。ゲーティング機構と選択機構のつながりのため、これらは選択的SSMの事例と見ることができ、したがってある意味では上記のLTI構造化SSMの族よりも強力である。主な違いは以下の通りである：

- それらは状態拡張（$N=1$）も、選択的な $\bm{B},\bm{C}$ パラメータも用いないが、どちらも性能にとって重要である（4.6節）。

- それらはヒューリスティックなゲーティング機構を用いるが、我々はそれを選択機構＋離散化の帰結として一般化する（定理1）。原理的なSSM理論とのつながりは、より良いパラメータ化と初期化を提供する（3.6節）。

さらに、古いRNNは、効率の問題と勾配消失問題（Hochreiter, 1991; Hochreiter et al., 2001; Pascanu et al., 2013）でよく知られていたが、どちらもその逐次的な性質によって引き起こされた。前者は、上記のRNNのいくつかについては並列スキャン（Martin & Cundy, 2018）を活用することで解くことができたが、後者は、後にSSMのために開発された理論なしには困難であった。例えば、現代の構造化SSMは、古典的なSSM理論に着想を得た回帰ダイナミクスのより慎重なパラメータ化（例えば離散化（Gu et al., 2021; Gu et al., 2023）を通じて）や、直接的な解析（Orvieto et al., 2023; Kaul, 2020; Gupta et al., 2022a）において異なる。

我々はまた、直交RNN（orthogonal RNNs）に関する長い研究の系譜（Arjovsky et al., 2016; Henaff et al., 2016; Mhammedi et al., 2017; Vorontsov et al., 2017; Lezcano-Casado & Martínez-Rubio, 2019）があることも指摘する。それらは、その固有値を制御し勾配消失問題を防ぐために、$\overline{\bm{A}}$ 遷移行列を直交またはユニタリに制約することに動機づけられている。しかし、これらには他の限界があった。我々は、それらが、直交／ユニタリRNNもまたLTIであるという事実に由来すると考える。例えば、それらはほぼ常に、それらが完全に解くことができるCopyingタスクで評価されるが、Selective Copyingタスクでは苦戦することが観察されている（Jing et al., 2019）。

### B.4 線形注意（Linear Attention）

線形注意（Linear Attention、LA）（Katharopoulos et al., 2020）の枠組みは、カーネル注意を普及させ、それが回帰的な自己回帰モデルとどのように関係するかを示した重要な結果である。多くの変種が、代替のカーネルやその他の変更を提案してきた。Random Feature Attention（RFA）（Peng et al., 2021）は、ガウスカーネルのランダムフーリエ特徴近似（Rahimi & Recht, 2007）を用いて、ソフトマックス注意（すなわち $\exp$ 特徴マップ）を近似するためにカーネル特徴マップを選択する。Performer（Choromanski et al., 2021）は、正の特徴のみを含む指数カーネルの近似を見つけ、それはソフトマックス正規化項も可能にする。TransNormer（Qin et al., 2022）は、LAの分母項が不安定になりうることを示し、それをLayerNormで置き換えることを提案した。cosFormer（Qin et al., 2022a）は、局所性を強調するために位置情報を組み込むコサイン再重み付け機構でRFAを拡張する。Linear Randomized Attention（Zheng et al., 2022）は、重点サンプリング（importance sampling）の観点からRFAを一般化し、（単に $\exp$ 変換された分子だけでなく）完全なソフトマックスカーネルのより良い推定を提供するためにそれを一般化する。

カーネル注意とは別に、効率的な注意の他の多くの変種が存在する。Tay et al.（2022）のサーベイは、その多くについて広範な分類を提供している。

### B.5 長文脈モデル（Long Context Models）

長文脈は人気のある主題となり、いくつかの最近のモデルがますます長い系列へスケールすると主張してきた。しかし、これらはしばしば計算の観点からのものであり、広く検証されてはいない。これらには以下が含まれる：

- Recurrent Memory Transformer（Bulatov et al., 2023）は、Transformerバックボーンの周りの軽量なラッパーである。それは最大1Mの系列へ一般化する能力を示したが、合成的な記憶タスクにおいてのみであった。その主要な結果は、我々のInduction Heads外挿実験（Figure 5）と似ている。

- LongNet（Ding et al., 2023）は、長さ1Bへスケールすると主張したが、実際のタスクについては長さ $<100K$ でのみ評価された。

- HyenaとHyenaDNA（Poli et al., 2023; Nguyen et al., 2023）は、最大1Mの文脈を活用すると主張した。しかし、それらの実験はより長い文脈で比例してより多くのデータで訓練したため、1M文脈における品質の改善が文脈長によるものなのか、より多くのデータと計算によるものなのかを結論づけることは難しい。

- Sparse Transformer（Child et al., 2019）は、長さ $2^{20}=1048576$ の音声波形をモデル化するために、ストライド付きスパース注意Transformerを用いる概念実証を示したが、計算とモデルサイズを制御したときの性能のトレードオフについては議論しなかった。

対照的に、我々は、本研究が、より長い文脈で性能が向上することを意味のある形で実証した最初のアプローチの1つを提示すると考える。

## 章まとめ

- 最も密接に関連するモデルは、回帰層としてのS4・S5・quasi-RNNと、エンドツーエンドのアーキテクチャとしてのH3・RetNet・RWKVである。
- B.1 S4の変種と派生：S4（対角構造とDPLR、HIPPOとのつながり）、DSSとS4D（対角SSMの有効性）、S5（並列スキャンで回帰的に計算される最初のS4モデルだが、MIMO化で実効状態次元を下げた）。提案するS6はスキャンを共有しつつ、(i) SISO次元を保ちより大きな実効回帰状態を持ち、(ii) ハードウェアを意識したアルゴリズムを用い、(iii) 選択機構を追加する。Lu et al.（2023）のS5のメタ強化学習への適用は、$\overline{\bm{A}}$ を手動で $0$ に設定する、選択機構のハードコードされた事例と見られる。Megaは実数値化によるEMA解釈、Liquid S4は入力依存の状態遷移を持つが畳み込み計算でLTIに近い。SGConv・Hyena・LongConv・MultiresConv・Toeplitz Neural Networkは畳み込み表現に焦点を当て、高速な自己回帰推論を直接行えない。これらすべて、および知られている他のすべての構造化SSMは、非選択的で通常は厳密にLTIであった。
- B.2 SSMアーキテクチャ：GSSはSSMを組み込む最初のゲート付きアーキテクチャだが、モデル次元を縮小するのに対し、本手法は状態サイズを増やすために拡張する（3.1節）。MegaはEMA単純化と効率的な注意近似のハイブリッド。H3はS4と線形注意を組み合わせ、線形注意をより一般的な回帰へ一般化した最初。Selective S4はバイナリマスクを乗算するもので、選択機構よりもアーキテクチャ的なゲーティングに近く、Selective Copyingタスクを解けないと仮説される。RetNetは状態次元 $N=1$ の特殊ケースで、大きなヘッド次元の線形注意が改善の主要因であり、マルチヘッド注意の変種で並列化する。RWKVはAFTに基づき、「WKV」機構はLTI回帰を含み2つのSSMの比と見られる。GAU（Hua et al., 2022）は、H3とMLPを組み合わせる本アーキテクチャ（3.4節）の着想源であった。
- B.3 RNNとの関係：strongly typed RNN、QRNN、SRUのような時間方向の非線形性を持たないゲート付きRNNは、選択的SSMの事例と見られ、LTI構造化SSMよりもある意味で強力である。違いは、状態拡張（$N=1$）と選択的な $\bm{B},\bm{C}$ を用いないこと（どちらも性能に重要、4.6節）、およびヒューリスティックなゲーティングを用いること（本手法は選択機構＋離散化の帰結として一般化、定理1。原理的なSSM理論がより良いパラメータ化と初期化を与える、3.6節）。古いRNNは効率の問題と勾配消失問題に苦しんだ。前者は並列スキャンで解ける場合があるが、後者はSSMのために開発された理論なしには困難であった。直交RNNは $\overline{\bm{A}}$ を直交／ユニタリに制約するが、LTIであることに由来する限界を持ち、Copyingタスクは完全に解けてもSelective Copyingタスクでは苦戦する。
- B.4 線形注意：LA（Katharopoulos et al., 2020）はカーネル注意を普及させ、回帰的な自己回帰モデルとの関係を示した。変種にはRFA、Performer、TransNormer、cosFormer、Linear Randomized Attentionがある。効率的な注意の他の多くの変種についてはTay et al.（2022）のサーベイが広範な分類を提供する。
- B.5 長文脈モデル：Recurrent Memory Transformer（最大1M系列への一般化は合成的な記憶タスクのみ）、LongNet（1B長へのスケールを主張するが実際のタスクは $<100K$ のみ）、Hyena・HyenaDNA（最大1M文脈を主張するが、より長い文脈で比例してより多くのデータで訓練）、Sparse Transformer（長さ $2^{20}=1048576$ の音声波形の概念実証だが、計算とモデルサイズを制御したトレードオフは未議論）は、しばしば計算の観点からの主張で広く検証されていない。対照的に、本研究はより長い文脈で性能が向上することを意味のある形で実証した最初のアプローチの1つであると主張される。
