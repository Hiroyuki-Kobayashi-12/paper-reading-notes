# 1 Introduction（序論）

## 原文（English）

Foundation models (FMs), or large models pretrained on massive data then adapted for downstream tasks, have emerged as an effective paradigm in modern machine learning. The backbone of these FMs are often sequence models, operating on arbitrary sequences of inputs from a wide variety of domains such as language, images, speech, audio, time series, and genomics (Sutskever et al., 2014; Dosovitskiy et al., 2020; Oord et al., 2016; Brown et al., 2020; Ismail et al., 2019; Poli et al., 2023). While this concept is agnostic to a particular choice of model architecture, modern FMs are predominantly based on a single type of sequence model: the Transformer (Vaswani et al., 2017) and its core attention layer (Bahdanau et al., 2015). The efficacy of self-attention is attributed to its ability to route information densely within a context window, allowing it to model complex data. However, this property brings fundamental drawbacks: an inability to model anything outside of a finite window, and quadratic scaling with respect to the window length. An enormous body of research has appeared on more efficient variants of attention to overcome these drawbacks (Tay et al., 2022), but often at the expense of the very properties that makes it effective. As of yet, none of these variants have been shown to be empirically effective at scale across domains.

Recently, structured state space sequence models (SSMs) (Gu et al., 2021; Gu et al., 2022) have emerged as a promising class of architectures for sequence modeling. These models can be interpreted as a combination of recurrent neural networks (RNNs) and convolutional neural networks (CNNs), with inspiration from classical state space models (Kalman, 1960). This class of models can be computed very efficiently as either a recurrence or convolution, with linear or near-linear scaling in sequence length. Additionally, they have principled mechanisms for modeling long-range dependencies (Gu et al., 2020) in certain data modalities, and have dominated benchmarks such as the Long Range Arena (Tay et al., 2021). Many flavors of SSMs (Gu et al., 2022; Gupta et al., 2022; Gu et al., 2022a; Li et al., 2023; Ma et al., 2023; Smith et al., 2023; Orvieto et al., 2023) have been successful in domains involving continuous signal data such as audio and vision (Goel et al., 2022; Saon et al., 2023; Nguyen et al., 2022). However, they have been less effective at modeling discrete and information-dense data such as text.

We propose a new class of selective state space models, that improves on prior work on several axes to achieve the modeling power of Transformers while scaling linearly in sequence length.

**Selection Mechanism.** First, we identify a key limitation of prior models: the ability to efficiently select data in an input-dependent manner (i.e. focus on or ignore particular inputs). Building on intuition based on important synthetic tasks such as selective copy and induction heads, we design a simple selection mechanism by parameterizing the SSM parameters based on the input. This allows the model to filter out irrelevant information and remember relevant information indefinitely.

**Hardware-aware Algorithm.** This simple change poses a technical challenge for the computation of the model; in fact, all prior SSMs models must be time- and input-invariant in order to be computationally efficient. We overcome this with a hardware-aware algorithm that computes the model recurrently with a scan instead of convolution, but does not materialize the expanded state in order to avoid IO access between different levels of the GPU memory hierarchy. The resulting implementation is faster than previous methods both in theory (scaling linearly in sequence length, compared to pseudo-linear for all convolution-based SSMs) and on modern hardware (up to 3$\times$ faster on A100 GPUs).

**Architecture.** We simplify prior deep sequence model architectures by combining the design of prior SSM architectures (Dao et al., 2023) with the MLP block of Transformers into a single block, leading to a simple and homogenous architecture design (Mamba) incorporating selective state spaces.

Selective SSMs, and by extension the Mamba architecture, are fully recurrent models with key properties that make them suitable as the backbone of general foundation models operating on sequences.

(i) High quality: selectivity brings strong performance on dense modalities such as language and genomics.

(ii) Fast training and inference: computation and memory scales linearly in sequence length during training, and unrolling the model autoregressively during inference requires only constant time per step since it does not require a cache of previous elements.

(iii) Long context: the quality and efficiency together yield performance improvements on real data up to sequence length 1M.

We empirically validate Mamba's potential as a general sequence FM backbone, in both pretraining quality and domain-specific task performance, on several types of modalities and settings:

- Synthetics. On important synthetic tasks such as copying and induction heads that have been proposed as being key to large language models, Mamba not only solves them easily but can extrapolate solutions indefinitely long ($>$1M tokens).

- Audio and Genomics. Mamba out-performs prior state-of-the-art models such as SaShiMi, Hyena, and Transformers on modeling audio waveforms and DNA sequences, both in pretraining quality and downstream metrics (e.g. reducing FID on a challenging speech generation dataset by more than half). In both settings, its performance improves with longer context up to million-length sequences.

- Language Modeling. Mamba is the first linear-time sequence model that truly achieves Transformer-quality performance, both in pretraining perplexity and downstream evaluations. With scaling laws up to 1B parameters, we show that Mamba exceeds the performance of a large range of baselines, including very strong modern Transformer training recipes based on LLaMa (Touvron et al., 2023). Our Mamba language model has 5$\times$ generation throughput compared to Transformers of similar size, and Mamba-3B's quality matches that of Transformers twice its size (e.g. 4 points higher avg. on common sense reasoning compared to Pythia-3B and even exceeding Pythia-7B).

Model code and pre-trained checkpoints are open-sourced at https://github.com/state-spaces/mamba.

> **Figure 1:** (Overview.) Structured SSMs independently map each channel (e.g. $D=5$) of an input $x$ to output $y$ through a higher dimensional latent state $h$ (e.g. $N=4$). Prior SSMs avoid materializing this large effective state ($DN$, times batch size $B$ and sequence length $L$) through clever alternate computation paths requiring time-invariance: the $(\Delta,\bm{A},\bm{B},\bm{C})$ parameters are constant across time. Our selection mechanism adds back input-dependent dynamics, which also requires a careful hardware-aware algorithm to only materialize the expanded states in more efficient levels of the GPU memory hierarchy.

![Figure 1 切り抜き](../images/fig1.svg)

## 直訳

基盤モデル（Foundation models, FMs）、すなわち、大量のデータで事前学習され、その後下流タスクに適応される大規模モデルは、現代の機械学習における効果的なパラダイムとして現れてきた。これらのFMのバックボーンはしばしば系列モデルであり、言語、画像、音声、オーディオ、時系列、ゲノミクスなど、幅広いドメインからの任意の入力系列に対して動作する（Sutskever et al., 2014; Dosovitskiy et al., 2020; Oord et al., 2016; Brown et al., 2020; Ismail et al., 2019; Poli et al., 2023）。この概念は、特定のモデルアーキテクチャの選択には依存しない（agnostic）が、現代のFMは主に、単一のタイプの系列モデルに基づいている。すなわち、Transformer（Vaswani et al., 2017）とその中核である注意層（Bahdanau et al., 2015）である。自己注意の有効性は、文脈ウィンドウ（context window）内で情報を密にルーティングし、複雑なデータをモデル化できる能力に起因する。しかし、この性質は根本的な欠点をもたらす。すなわち、有限なウィンドウの外にあるものは何もモデル化できないことと、ウィンドウ長に対して二次的にスケーリングすることである。これらの欠点を克服するために、注意のより効率的な変種に関する膨大な量の研究が現れてきた（Tay et al., 2022）が、しばしば、それを効果的にしているまさにその性質を犠牲にしてきた。これまでのところ、これらの変種のいずれも、ドメインを横断して大規模に経験的に効果的であることは示されていない。

最近、構造化状態空間系列モデル（structured state space sequence models, SSMs）（Gu et al., 2021; Gu et al., 2022）が、系列モデリングのための有望なアーキテクチャのクラスとして現れてきた。これらのモデルは、古典的な状態空間モデル（Kalman, 1960）から着想を得て、回帰型ニューラルネットワーク（RNN）と畳み込みニューラルネットワーク（CNN）の組み合わせとして解釈できる。このクラスのモデルは、回帰としても畳み込みとしても非常に効率的に計算でき、系列長に対して線形またはほぼ線形にスケーリングする。さらに、それらは特定のデータモダリティにおいて長距離依存関係をモデル化するための原理的な機構を持ち（Gu et al., 2020）、Long Range Arena（Tay et al., 2021）のようなベンチマークを支配してきた。SSMの多くのフレーバー（Gu et al., 2022; Gupta et al., 2022; Gu et al., 2022a; Li et al., 2023; Ma et al., 2023; Smith et al., 2023; Orvieto et al., 2023）は、音声や視覚のような連続信号データを伴うドメインで成功してきた（Goel et al., 2022; Saon et al., 2023; Nguyen et al., 2022）。しかし、それらはテキストのような離散的で情報密度の高いデータをモデル化する点では、それほど効果的ではなかった。

我々は、系列長に対して線形にスケーリングしながらTransformerのモデリング能力を達成するために、いくつかの軸において先行研究を改良する、新しいクラスの選択的状態空間モデル（selective state space models）を提案する。

**選択機構（Selection Mechanism）。** 第一に、我々は先行モデルの主要な限界を特定する。すなわち、入力に依存する形でデータを効率的に選択する能力（つまり、特定の入力に注目するか、あるいは無視するか）である。選択的コピー（selective copy）や帰納ヘッド（induction heads）のような重要な合成タスクに基づく直観を土台として、我々は、SSMのパラメータを入力に基づいてパラメータ化することにより、単純な選択機構を設計する。これにより、モデルは無関係な情報をフィルタリングして取り除き、関係のある情報を無期限に記憶することができる。

**ハードウェアを意識したアルゴリズム（Hardware-aware Algorithm）。** この単純な変更は、モデルの計算に技術的な課題をもたらす。実際、すべての先行SSMモデルは、計算効率を高めるためには、時間に対しても入力に対しても不変（time- and input-invariant）でなければならない。我々はこれを、畳み込みの代わりにスキャン（scan）でモデルを回帰的に計算するが、GPUメモリ階層の異なるレベル間のIOアクセスを避けるために、拡張された状態を実体化（materialize）しない、ハードウェアを意識したアルゴリズムによって克服する。得られる実装は、理論上も（すべての畳み込みベースのSSMが擬似線形であるのに対して、系列長に対して線形にスケーリングする）、現代のハードウェア上でも（A100 GPUで最大3$\times$高速）、従来の手法より高速である。

**アーキテクチャ（Architecture）。** 我々は、先行するSSMアーキテクチャの設計（Dao et al., 2023）とTransformerのMLPブロックを単一のブロックに組み合わせることで、先行する深い系列モデルアーキテクチャを簡素化し、選択的状態空間を取り込んだ、単純で均質なアーキテクチャ設計（Mamba）へと至る。

選択的SSMは、そして拡張すればMambaアーキテクチャは、系列に対して動作する一般的な基盤モデルのバックボーンとして適した主要な性質を持つ、完全な回帰モデルである。

(i) 高品質：選択性（selectivity）は、言語やゲノミクスのような密度の高いモダリティにおいて強い性能をもたらす。

(ii) 高速な訓練と推論：訓練時には計算とメモリが系列長に対して線形にスケーリングし、推論時にモデルを自己回帰的に展開することは、前の要素のキャッシュを必要としないため、ステップあたり定数時間しか必要としない。

(iii) 長い文脈：品質と効率が相まって、系列長1Mまでの実データにおいて性能の向上をもたらす。

我々は、事前学習の品質とドメイン固有のタスク性能の両方において、一般的な系列FMのバックボーンとしてのMambaの可能性を、いくつかの種類のモダリティと設定で経験的に検証する。

- 合成タスク（Synthetics）。大規模言語モデルにとって重要であると提案されてきた、コピーや帰納ヘッドのような重要な合成タスクにおいて、Mambaはそれらを容易に解くだけでなく、解を無期限に長く外挿できる（$>$1Mトークン）。

- 音声とゲノミクス（Audio and Genomics）。Mambaは、音声波形とDNA配列のモデリングにおいて、事前学習の品質と下流の指標の両方で、SaShiMi、Hyena、Transformerのような先行する最先端モデルを上回る（例えば、困難な音声生成データセットにおいてFIDを半分以上削減する）。どちらの設定においても、その性能は、100万長の系列までのより長い文脈で向上する。

- 言語モデリング（Language Modeling）。Mambaは、事前学習のパープレキシティと下流評価の両方において、真にTransformer品質の性能を達成する、最初の線形時間系列モデルである。最大1Bパラメータまでのスケーリング則を用いて、我々は、LLaMaに基づく非常に強い現代のTransformer訓練レシピ（Touvron et al., 2023）を含む、幅広いベースラインの性能をMambaが上回ることを示す。我々のMamba言語モデルは、同様のサイズのTransformerと比較して5$\times$の生成スループットを持ち、Mamba-3Bの品質はその2倍のサイズのTransformerの品質に匹敵する（例えば、常識推論においてPythia-3Bと比較して平均4ポイント高く、Pythia-7Bさえ上回る）。

モデルのコードと事前学習済みチェックポイントは、https://github.com/state-spaces/mamba でオープンソース化されている。

> **図1（Figure 1）：**（概要。）構造化SSMは、入力 $x$ の各チャネル（例えば $D=5$）を、より高次元の潜在状態 $h$（例えば $N=4$）を介して、出力 $y$ へ独立に写像する。先行するSSMは、時間不変性を必要とする巧妙な代替計算経路を通じて、この大きな実効状態（$DN$、バッチサイズ $B$ と系列長 $L$ の分だけ）を実体化することを避ける。すなわち、$(\Delta,\bm{A},\bm{B},\bm{C})$ パラメータは時間を通じて定数である。我々の選択機構は、入力に依存するダイナミクスを戻して加えるが、これは、拡張された状態をGPUメモリ階層のより効率的なレベルにおいてのみ実体化するための、慎重なハードウェアを意識したアルゴリズムも必要とする。

![Figure 1 切り抜き](../images/fig1.svg)

## 章まとめ

- 基盤モデル（FM）のバックボーンは系列モデルであり、現代のFMは主にTransformerとその注意層に基づく。自己注意は文脈ウィンドウ内で情報を密にルーティングできるが、有限なウィンドウの外をモデル化できず、ウィンドウ長に対して二次的にスケーリングするという根本的な欠点を持つ。注意の効率的な変種は、しばしばその有効性の源である性質自体を犠牲にし、ドメインを横断して大規模に効果的とは示されていない。
- 構造化SSMはRNNとCNNの組み合わせとして解釈でき、回帰としても畳み込みとしても効率的に計算でき、系列長に対して線形またはほぼ線形にスケーリングする。長距離依存関係の原理的な機構を持ちLong Range Arenaを支配したが、音声・視覚のような連続信号では成功する一方、テキストのような離散的で情報密度の高いデータでは効果が低かった。
- 提案は選択的状態空間モデルであり、3つの要素からなる。選択機構（SSMパラメータを入力に基づいてパラメータ化し、無関係な情報を除き関係のある情報を無期限に記憶する）、ハードウェアを意識したアルゴリズム（畳み込みの代わりにスキャンで回帰的に計算し、拡張された状態を実体化せず、理論上もA100 GPU上で最大3$\times$高速）、アーキテクチャ（先行SSMアーキテクチャの設計とTransformerのMLPブロックを単一ブロックに統合したMamba）。
- 選択的SSM／Mambaの性質は、(i) 高品質（言語・ゲノミクスのような密度の高いモダリティで強い）、(ii) 高速な訓練と推論（訓練は線形スケーリング、推論はステップあたり定数時間でキャッシュ不要）、(iii) 長い文脈（系列長1Mまでの実データで性能向上）。
- 経験的検証：合成タスク（コピー・帰納ヘッドを容易に解き、$>$1Mトークンまで外挿）、音声とゲノミクス（SaShiMi、Hyena、Transformerを上回り、音声生成のFIDを半分以上削減、100万長まで性能向上）、言語モデリング（Transformer品質を達成する最初の線形時間系列モデル、最大1Bパラメータまでのスケーリング則でLLaMaベースの強いTransformerレシピを含むベースラインを上回り、生成スループット5$\times$、Mamba-3Bは2倍サイズのTransformerに匹敵し、常識推論でPythia-3Bより平均4ポイント高くPythia-7Bも上回る）。
- モデルのコードと事前学習済みチェックポイントは https://github.com/state-spaces/mamba でオープンソース化されている。
- 図1（Figure 1）：構造化SSMは各チャネル（例：$D=5$）を潜在状態 $h$（例：$N=4$）を介して独立に写像する。先行SSMは時間不変性を要する代替計算経路で大きな実効状態（$DN$ にバッチサイズ $B$ と系列長 $L$ の分）の実体化を避けるが、選択機構は入力依存ダイナミクスを戻すため、拡張状態をGPUメモリ階層の効率的なレベルでのみ実体化するハードウェアを意識したアルゴリズムが必要になる。
