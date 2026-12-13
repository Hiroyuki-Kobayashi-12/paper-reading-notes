# 3 Selective State Space Models（選択的状態空間モデル）

## 原文（English）

We motivate our selection mechanism using intuition from synthetic tasks (Section 3.1), then explain how to incorporate this mechanism into state space models (Section 3.2).
The resulting time-varying SSMs cannot use convolutions, presenting a technical challenge of how to compute them efficiently.
We overcome this with a hardware-aware algorithm that exploits the memory hierarchy on modern hardware (Section 3.3).
We then describe a simple SSM architecture without attention or even MLP blocks (Section 3.4).
Finally, we discuss some additional properties of selection mechanisms (Section 3.5).

### 3.1 Motivation: Selection as a Means of Compression

We argue that a fundamental problem of sequence modeling is compressing context into a smaller state.
In fact, we can view the tradeoffs of popular sequence models from this point of view.
For example, attention is both effective and inefficient because it explicitly does not compress context at all.
This can be seen from the fact that autoregressive inference requires explicitly storing the entire context (i.e. the KV cache), which directly causes the slow linear-time inference and quadratic-time training of Transformers.
On the other hand, recurrent models are efficient because they have a finite state, implying constant-time inference and linear-time training.
However, their effectiveness is limited by how well this state has compressed the context.

To understand this principle, we focus on two running examples of synthetic tasks (Figure 2).

- The Selective Copying task modifies the popular Copying task (Arjovsky et al., 2016) by varying the position of the tokens to memorize. It requires content-aware reasoning to be able to memorize the relevant tokens (colored) and filter out the irrelevant ones (white).

- The Induction Heads task is a well-known mechanism hypothesized to explain the majority of in-context learning abilities of LLMs (Olsson et al., 2022). It requires context-aware reasoning to know when to produce the correct output in the appropriate context (black).

These tasks reveal the failure mode of LTI models. From the recurrent view, their constant dynamics (e.g. the $(\overline{\bm{A}},\overline{\bm{B}})$ transitions in (2)) cannot let them select the correct information from their context, or affect the hidden state passed along the sequence in an input-dependent way.
From the convolutional view, it is known that global convolutions can solve the vanilla Copying task (Romero et al., 2021) because it only requires time-awareness, but that they have difficulty with the Selective Copying task because of lack of content-awareness (Figure 2).
More concretely, the spacing between inputs-to-outputs is varying and cannot be modeled by static convolution kernels.

In summary, the efficiency vs. effectiveness tradeoff of sequence models is characterized by how well they compress their state:
efficient models must have a small state, while effective models must have a state that contains all necessary information from the context.
In turn, we propose that a fundamental principle for building sequence models is
selectivity: or the context-aware ability to focus on or filter out inputs into a sequential state.
In particular, a selection mechanism controls how information propagates or interacts along the sequence dimension (see Section 3.5 for more discussion).

> **Figure 2:** (Left) The standard version of the Copying task involves constant spacing between input and output elements and is easily solved by time-invariant models such as linear recurrences and global convolutions.
> (Right Top) The Selective Copying task has random spacing in between inputs and requires time-varying models that can selectively remember or ignore inputs depending on their content.
> (Right Bottom) The Induction Heads task is an example of associative recall that requires retrieving an answer based on context, a key ability for LLMs.

![Figure 2 切り抜き](../images/fig2.png)

### 3.2 Improving SSMs with Selection

One method of incorporating a selection mechanism into models is by letting their parameters that affect interactions along the sequence (e.g. the recurrent dynamics of an RNN or the convolution kernel of a CNN) be input-dependent.

Algorithms 1 and 2 illustrates the main selection mechanism that we use. The main difference is simply making several parameters $\Delta,\bm{B},\bm{C}$ functions of the input, along with the associated changes to tensor shapes throughout.
In particular, we highlight that these parameters now have a length dimension $L$,
meaning that the model has changed from time-invariant to time-varying.
(Note that shape annotations were described in Section 2.)
This loses the equivalence to convolutions (3) with implications for its efficiency, discussed next.

We specifically choose $s_{B}(x)=\mathsf{Linear}_{N}(x)$, $s_{C}(x)=\mathsf{Linear}_{N}(x)$,
 $s_{\Delta}(x)=\mathsf{Broadcast}_{D}(\mathsf{Linear}_{1}(x))$, and $\tau_{\Delta}=\mathsf{softplus}$,
where $\mathsf{Linear}_{d}$ is a parameterized projection to dimension $d$.
The choice of $s_{\Delta}$ and $\tau_{\Delta}$ is due to a connection to RNN gating mechanisms explained in Section 3.5.

**Algorithm 1 SSM (S4)**

```
 1: x : (B,L,D)
 2: y : (B,L,D)
 3: A : (D,N) ← Parameter        ▷ Represents structured N×N matrix
 4: B : (D,N) ← Parameter
 5: C : (D,N) ← Parameter
 6: Δ : (D) ← τ_Δ(Parameter)
 7: Ā, B̄ : (D,N) ← discretize(Δ, A, B)
 8: y ← SSM(Ā, B̄, C)(x)         ▷ Time-invariant: recurrence or convolution
 9: return y
```

In LaTeX notation, the lines are: $x:\mathtt{(B,L,D)}$; $y:\mathtt{(B,L,D)}$; $\bm{A}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$ $\triangleright$ Represents structured $N\times N$ matrix; $\bm{B}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$; $\bm{C}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$; $\Delta:\mathtt{(D)}\leftarrow\tau_{\Delta}(\mathsf{Parameter})$; $\overline{\bm{A}},\overline{\bm{B}}:\mathtt{(D,N)}\leftarrow\mathsf{discretize}(\Delta,\bm{A},\bm{B})$; $y\leftarrow\mathsf{SSM}(\overline{\bm{A}},\overline{\bm{B}},\bm{C})(x)$ $\triangleright$ Time-invariant: recurrence or convolution; return $y$.

**Algorithm 2 SSM + Selection (S6)**

```
 1: x : (B,L,D)
 2: y : (B,L,D)
 3: A : (D,N) ← Parameter              ▷ Represents structured N×N matrix
 4: B : (B,L,N) ← s_B(x)
 5: C : (B,L,N) ← s_C(x)
 6: Δ : (B,L,D) ← τ_Δ(Parameter + s_Δ(x))
 7: Ā, B̄ : (B,L,D,N) ← discretize(Δ, A, B)
 8: y ← SSM(Ā, B̄, C)(x)               ▷ Time-varying: recurrence (scan) only
 9: return y
```

In LaTeX notation, the lines are: $x:\mathtt{(B,L,D)}$; $y:\mathtt{(B,L,D)}$; $\bm{A}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$ $\triangleright$ Represents structured $N\times N$ matrix; $\bm{B}:\mathtt{(B,L,N)}\leftarrow s_{B}(x)$; $\bm{C}:\mathtt{(B,L,N)}\leftarrow s_{C}(x)$; $\Delta:\mathtt{(B,L,D)}\leftarrow\tau_{\Delta}(\mathsf{Parameter}+s_{\Delta}(x))$; $\overline{\bm{A}},\overline{\bm{B}}:\mathtt{(B,L,D,N)}\leftarrow\mathsf{discretize}(\Delta,\bm{A},\bm{B})$; $y\leftarrow\mathsf{SSM}(\overline{\bm{A}},\overline{\bm{B}},\bm{C})(x)$ $\triangleright$ Time-varying: recurrence (scan) only; return $y$.

### 3.3 Efficient Implementation of Selective SSMs

Hardware-friendly primitives such as convolutions (Krizhevsky et al., 2012) and attention (Bahdanau et al., 2015; Vaswani et al., 2017) enjoy widespread application.
Here we aim to make selective SSMs efficient on modern hardware (GPUs) as well.
The selection mechanism is quite natural, and earlier works attempted to incorporate special cases of selection, such as letting $\Delta$ vary over time in recurrent SSMs (Gu et al., 2020).
However, as previously mentioned a core limitation in the usage of SSMs is their computational efficiency, which was why S4 and all derivatives used LTI (non-selective) models, most commonly in the form of global convolutions.

#### 3.3.1 Motivation of Prior Models

We first revisit this motivation and overview our approach to overcome limitations of prior methods.

- At a high level, recurrent models such as SSMs always balance a tradeoff between expressivity and speed: as discussed in Section 3.1, models with larger hidden state dimension should be more effective but slower. Thus we want to maximize hidden state dimension without paying speed and memory costs.

- Note that the recurrent mode is more flexible than the convolution mode, since the latter (3) is derived from expanding the former (2) (Gu et al., 2021; Gu et al., 2022).
However, this would require computing and materializing the latent state $h$ with shape $\mathtt{(B,L,D,N)}$, which is much larger (by a factor of $N$, the SSM state dimension) than the input $x$ and output $y$ of shape $\mathtt{(B,L,D)}$.
Thus the more efficient convolution mode was introduced which could bypass the state computation and materializes a convolution kernel (3a) of size only $\mathtt{(B,L,D)}$.

- Prior LTI state space models leverage the dual recurrent-convolutional forms to increase the effective state dimension by a factor of $N$ ($\approx 10-100$), much larger than traditional RNNs, without efficiency penalties.

#### 3.3.2 Overview of Selective Scan: Hardware-Aware State Expansion

The selection mechanism is designed to overcome the limitations of LTI models;
at the same time, we therefore need to revisit the computation problem of SSMs.
We address this with three classical techniques: kernel fusion, parallel scan, and recomputation.
We make two main observations:

- The naive recurrent computation uses $O(BLDN)$ FLOPs while the convolutional computation uses $O(BLD\log(L))$ FLOPs, and the former has a lower constant factor.
Thus for long sequences and not-too-large state dimension $N$, the recurrent mode can actually use fewer FLOPs.

- The two challenges are the sequential nature of recurrence, and the large memory usage.
To address the latter, just like the convolutional mode, we can attempt to not actually materialize the full state $h$.

The main idea is to leverage properties of modern accelerators (GPUs) to materialize the state $h$ only in more efficient levels of the memory hierarchy.
In particular, most operations (except matrix multiplication)
are bounded by memory bandwidth (Williams et al., 2009; Ivanov et al., 2021; Dao et al., 2022).
This includes our scan operation,
and we use
kernel fusion to reduce the amount of memory IOs, leading to a significant speedup
compared to a standard implementation.

Concretely, instead of preparing the scan input
 $(\overline{\bm{A}},\overline{\bm{B}})$ of size $\mathtt{(B,L,D,N)}$ in GPU HBM
(high-bandwidth memory),
we load the SSM parameters $(\Delta,\bm{A},\bm{B},\bm{C})$ directly from slow HBM to fast SRAM,
perform the discretization and recurrence in SRAM,
and then write the final outputs of size $(\mathtt{B,L,D})$ back to HBM.

To avoid the sequential recurrence, we observe that
despite not being linear it can still be parallelized with a
work-efficient parallel scan algorithm (Blelloch, 1990; Martin & Cundy, 2018; Smith et al., 2023).

Finally, we must also avoid saving the intermediate states, which are necessary for backpropagation.
We carefully apply the classic technique of recomputation to reduce the memory requirements: the intermediate states are not stored but recomputed in the backward pass when the inputs are loaded from HBM to SRAM.
As a result, the fused selective scan layer has the same memory requirements as an optimized
transformer implementation with FlashAttention.

Details of the fused kernel and recomputation are in Appendix D.

The full Selective SSM layer and algorithm is illustrated in Figure 1.

### 3.4 A Simplified SSM Architecture

As with structured SSMs, selective SSMs are standalone sequence transformations that can be flexibly incorporated into neural networks.
The H3 architecture is the basis for the most well-known SSM architectures (Section 2), which are generally comprised of a block inspired by linear attention interleaved with an MLP (multi-layer perceptron) block.
We simplify this architecture by combining these two components into one, which is stacked homogenously (Figure 3).
This is inspired by the gated attention unit (GAU) (Hua et al., 2022), which did something similar for attention.

This architecture involves expanding the model dimension $D$ by a controllable expansion factor $E$.
For each block, most of the parameters ($3ED^{2}$) are in the linear projections
($2ED^{2}$ for input projections, $ED^{2}$ for output projection)
while the inner SSM contributes less.

The number of SSM parameters (projections for $\Delta,\bm{B},\bm{C}$, and the matrix $\bm{A}$) are much smaller in comparison.

We repeat this block, interleaved with standard normalization and residual connections, to form the Mamba architecture.
We always fix to $E=2$ in our experiments and use two stacks of the block to match the $12D^{2}$ parameters of a Transformer's interleaved MHA (multi-head attention) and MLP blocks.

We use the SiLU / Swish activation function (Hendrycks & Gimpel, 2016; Ramachandran et al., 2017),
motivated so that the Gated MLP becomes the popular "SwiGLU" variant (Dauphin et al., 2017; Shazeer, 2020; Chowdhery et al., 2023; Touvron et al., 2023).

Finally, we additionally use an optional normalization layer (we choose LayerNorm (Ba et al., 2016a)),
motivated by RetNet's usage of a normalization layer in a similar location (Sun et al., 2023).

> **Figure 3:** (Architecture.) Our simplified block design combines the H3 block, which is the basis of most SSM architectures, with the ubiquitous MLP block of modern neural networks. Instead of interleaving these two blocks, we simply repeat the Mamba block homogenously.
> Compared to the H3 block, Mamba replaces the first multiplicative gate with an activation function.
> Compared to the MLP block, Mamba adds an SSM to the main branch.
> For $\sigma$ we use the SiLU / Swish activation (Hendrycks & Gimpel, 2016; Ramachandran et al., 2017).

![Figure 3 切り抜き](../images/fig3.png)

### 3.5 Properties of Selection Mechanisms

The selection mechanism is a broader concept that can be applied in different ways,
such as to more traditional RNNs or CNNs, to different parameters (e.g. $\bm{A}$ in Algorithm 2), or using different transformations $s(x)$.

#### 3.5.1 Connection to Gating Mechanisms

We highlight the most important connection: the classical gating mechanism of RNNs is an instance of our selection mechanism for SSMs.
We note that the connection between RNN gating and the discretization of continuous-time systems is well established (Funahashi & Nakamura, 1993; Tallec & Ollivier, 2018).
In fact, Theorem 1 is an improvement of Gu et al. (2021, Lemma 3.1) generalizing to the ZOH discretization and input-dependent gates (proof in Appendix C).
More broadly, $\Delta$ in SSMs can be seen to play a generalized role of the RNN gating mechanism.
In line with prior work, we adopt the view that discretization of SSMs is the principled foundation of heuristic gating mechanisms.

**Theorem 1.**
When $N=1,\bm{A}=-1,\bm{B}=1,s_{\Delta}=\mathsf{Linear}(x)$, and $\tau_{\Delta}=\mathsf{softplus}$,
then the selective SSM recurrence (Algorithm 2) takes the form

$$g_{t}=\sigma(\mathsf{Linear}(x_{t})) \tag{5}$$

$$h_{t}=(1-g_{t})h_{t-1}+g_{t}x_{t}.$$

As mentioned in Section 3.2, our specific choices of $s_{\Delta},\tau_{\Delta}$ is from this connection.
In particular, note that if a given input $x_{t}$ should be completely ignored (as necessary in the synthetic tasks),
all $D$ channels should ignore it, and so we project the input down to $1$ dimension before repeating/broadcasting with $\Delta$.

#### 3.5.2 Interpretation of Selection Mechanisms

We elaborate on three particular mechanistic effects of selection.

**Variable Spacing.**

Selectivity allows filtering out irrelevant noise tokens that may occur between inputs of interest.
This is exemplified by the Selective Copying task, but occurs ubiquitously in common data modalities, particularly for discrete data – for example the presence of language fillers such as "um".
This property arises because the model can mechanistically filter out any particular input $x_{t}$, for example in the gated RNN case (Theorem 1) when $g_{t}\to 0$.

**Filtering Context.**

It has been empirically observed that many sequence models do not improve with longer context (Shi et al., 2023), despite the principle that more context should lead to strictly better performance. An explanation is that many sequence models cannot effectively ignore irrelevant context when necessary; an intuitive example are global convolutions (and general LTI models).
On the other hand, selective models can simply reset their state at any time to remove extraneous history,
and thus their performance in principle improves monotonicly with context length (e.g. Section 4.3.2).

**Boundary Resetting.**

In settings where multiple independent sequences are stitched together, Transformers can keep them separate by instantiating a particular attention mask,
while LTI models will bleed information between the sequences.
Selective SSMs can also reset their state at boundaries (e.g. $\Delta_{t}\to\infty$, or Theorem 1 when $g_{t}\to 1$).
These settings may occur artificially (e.g. packing documents together to improve hardware utilization)
or naturally (e.g. episode boundaries in reinforcement learning (Lu et al., 2023)).

Additionally, we elaborate on effects of each selective parameter.

**Interpretation of $\Delta$.**

In general, $\Delta$ controls the balance between how much to focus or ignore the current input $x_{t}$.
It generalizes RNN gates (e.g. $g_{t}$ in Theorem 1):
mechanically, a large $\Delta$ resets the state $h$ and focuses on the current input $x$,
while a small $\Delta$ persists the state and ignores the current input.
SSMs (1)-(2) can be interpreted as a continuous system discretized by a timestep $\Delta$,
and in this context the intuition is that large $\Delta\to\infty$ represents the system focusing on the current input for longer (thus "selecting" it and forgetting its current state)
while a small $\Delta\to 0$ represents a transient input that is ignored.

**Interpretation of $\bm{A}$.**

We remark that while the $\bm{A}$ parameter could also be selective, it ultimately affects the model only through its interaction with $\Delta$ via $\overline{\bm{A}}=\exp(\Delta\bm{A})$ (the discretization (4)).
Thus selectivity in $\Delta$ is enough to ensure selectivity in $(\overline{\bm{A}},\overline{\bm{B}})$, and is the main source of improvement.
We hypothesize that making $\bm{A}$ selective in addition to (or instead of) $\Delta$ would have similar performance,
and leave it out for simplicity.

**Interpretation of $\bm{B}$ and $\bm{C}$.**

As discussed in Section 3.1, the most important property of selectivity is filtering out irrelevant information
so that a sequence model's context can be compressed into an efficient state.
In an SSM, modifying $\bm{B}$ and $\bm{C}$ to be selective allows finer-grained control over whether to let an input $x_{t}$ into the state $h_{t}$, or the state into the output $y_{t}$.
These can be interpreted as allowing the model to modulate the recurrent dynamics based on content (input) and context (hidden states) respectively.

### 3.6 Additional Model Details

**Real vs. Complex.**

Most prior SSMs use complex numbers in their state $h$, which is necessary for strong performance on many tasks in perceptual modalities (Gu et al., 2022).
However, it has been empirically observed that completely real-valued SSMs seem to work fine, and possibly even better, in some settings (Ma et al., 2023).
We use real values as the default, which work well for all but one of our tasks;
we hypothesize that the complex-real tradeoff is related to the continuous-discrete spectrum in data modalities, where complex numbers are helpful for continuous modalities (e.g. audio, video) but not discrete (e.g. text, DNA).

**Initialization.**

Most prior SSMs also suggest special initializations, particularly in the complex-valued case, which can help in several settings such as low-data regimes.
Our default initialization for the complex case is S4D-Lin
and for the real case is S4D-Real (Gu et al., 2022a),
which is based on the HIPPO theory (Gu et al., 2020).
These define the $n$-th element of $\bm{A}$ as $-1/2+ni$
and $-(n+1)$ respectively.
However, we expect many initializations to work fine, particularly in the large-data and real-valued SSM regimes;
some ablations are considered in Section 4.6.

**Parameterization of $\Delta$.**

We defined the selective adjustment to $\Delta$ as $s_{\Delta}(x)=\mathsf{Broadcast}_{D}(\mathsf{Linear}_{1}(x))$,
which was motivated by the mechanics of $\Delta$ (Section 3.5).
We observe that it can be generalized
from dimension $1$ to a larger dimension $\mathtt{R}$.
We set this to be a small fraction of $\mathtt{D}$,
which uses a negligible number of parameters compared to the main Linear projections in the block.
We additionally note that the broadcasting operation can instead
be viewed as another Linear projection, initialized to a specific pattern of $1$'s and $0$'s;
if this projection is trainable, this leads to the alternative $s_{\Delta}(x)=\mathsf{Linear}_{D}(\mathsf{Linear}_{R}(x))$, which can be viewed as a low-rank projection.

In our experiments, the $\Delta$ parameter (which can be viewed as a bias term) is initialized to $\tau_{\Delta}^{-1}(\mathsf{Uniform}([0.001,0.1]))$,
following prior work on SSMs (Gu et al., 2023).

**Remark 3.1.**
For brevity in our experimental results, we sometimes abbreviate selective SSMs as S6 models, because they are S4 models with a selection mechanism and computed with a scan.

## 直訳

我々は、合成タスク（synthetic tasks）からの直観を用いて選択機構（selection mechanism）を動機付け（Section 3.1）、次に、この機構を状態空間モデルにどのように組み込むかを説明する（Section 3.2）。
結果として得られる時変（time-varying）SSMは畳み込みを使うことができないため、それらを効率的に計算する方法という技術的課題が生じる。
我々は、現代のハードウェアにおけるメモリ階層を活用するハードウェア配慮型（hardware-aware）アルゴリズムによってこれを克服する（Section 3.3）。
次に、注意（attention）もMLPブロックさえもないシンプルなSSMアーキテクチャを記述する（Section 3.4）。
最後に、選択機構のいくつかの追加的な性質を議論する（Section 3.5）。

### 3.1 動機付け：圧縮の手段としての選択（Motivation: Selection as a Means of Compression）

我々は、系列モデリングの根本的な問題は、文脈（context）をより小さな状態（state）へ圧縮することであると主張する。
実際、人気のある系列モデルのトレードオフをこの観点から見ることができる。
例えば、注意は、文脈を明示的にまったく圧縮しないため、効果的であると同時に非効率である。
これは、自己回帰推論が文脈全体を明示的に保存すること（すなわちKVキャッシュ）を必要とし、それがTransformerの遅い線形時間の推論と二次時間の学習を直接引き起こすという事実から見ることができる。
一方、再帰モデルは、有限の状態を持つため効率的であり、定数時間の推論と線形時間の学習を意味する。
しかし、その効果は、この状態が文脈をどれだけうまく圧縮したかによって制限される。

この原理を理解するために、我々は合成タスクの2つの継続的な例（running examples）に焦点を当てる（Figure 2）。

- Selective Copying（選択的コピー）タスクは、覚えるべきトークンの位置を変えることによって、人気のあるCopyingタスク（Arjovsky et al., 2016）を修正したものである。関連するトークン（色付き）を覚え、無関係なもの（白）を除外できるようにするために、内容を意識した（content-aware）推論が必要である。

- Induction Heads（帰納ヘッド）タスクは、LLMの文脈内学習能力の大部分を説明すると仮説されている、よく知られた機構である（Olsson et al., 2022）。適切な文脈（黒）において正しい出力をいつ生成すべきかを知るために、文脈を意識した（context-aware）推論が必要である。

これらのタスクは、LTIモデルの失敗モードを明らかにする。再帰の観点からは、それらの定数ダイナミクス（例えば、(2)における $(\overline{\bm{A}},\overline{\bm{B}})$ の遷移）は、文脈から正しい情報を選択したり、系列に沿って渡される隠れ状態に入力依存の方法で影響を与えたりすることができない。
畳み込みの観点からは、大域的畳み込み（global convolutions）は、時間認識（time-awareness）だけを必要とするため通常の（vanilla）Copyingタスクを解くことができるが（Romero et al., 2021）、内容認識（content-awareness）を欠くためSelective Copyingタスクでは困難を抱えることが知られている（Figure 2）。
より具体的には、入力から出力までの間隔（spacing）が変動しており、静的な畳み込みカーネルではモデル化できない。

要約すると、系列モデルの効率性対効果のトレードオフは、それらが状態をどれだけうまく圧縮するかによって特徴づけられる：
効率的なモデルは小さな状態を持たなければならず、一方、効果的なモデルは文脈からのすべての必要な情報を含む状態を持たなければならない。
次に、我々は、系列モデルを構築するための根本原理は
選択性（selectivity）、すなわち、逐次的な状態への入力に焦点を当てるか、あるいは除外するかという文脈を意識した能力であると提案する。
特に、選択機構は、情報が系列次元に沿ってどのように伝播し、あるいは相互作用するかを制御する（さらなる議論についてはSection 3.5を参照）。

> **図2（Figure 2）：**（左）Copyingタスクの標準版は、入力要素と出力要素の間の定数の間隔を含み、線形再帰や大域的畳み込みのような時不変（time-invariant）モデルによって容易に解かれる。
> （右上）Selective Copyingタスクは、入力の間にランダムな間隔を持ち、その内容に応じて入力を選択的に覚えたり無視したりできる時変モデルを必要とする。
> （右下）Induction Headsタスクは、文脈に基づいて答えを検索することを必要とする連想想起（associative recall）の例であり、LLMにとって鍵となる能力である。

![Figure 2 切り抜き](../images/fig2.png)

### 3.2 選択によるSSMの改善（Improving SSMs with Selection）

選択機構をモデルに組み込む一つの方法は、系列に沿った相互作用に影響を与えるパラメータ（例えば、RNNの再帰ダイナミクスやCNNの畳み込みカーネル）を入力依存にすることである。

Algorithms 1 and 2（アルゴリズム1と2）は、我々が使う主要な選択機構を示している。主要な違いは、単にいくつかのパラメータ $\Delta,\bm{B},\bm{C}$ を入力の関数にすることであり、それに伴って全体にわたるテンソル形状の変更がなされる。
特に、これらのパラメータが今や長さ次元 $L$ を持つことを強調する。
これは、モデルが時不変から時変へ変わったことを意味する。
（形状の注釈はSection 2で記述されたことに注意。）
これにより、畳み込みとの等価性 (3) が失われ、その効率性への含意があり、次に議論する。

我々は具体的には $s_{B}(x)=\mathsf{Linear}_{N}(x)$、$s_{C}(x)=\mathsf{Linear}_{N}(x)$、
 $s_{\Delta}(x)=\mathsf{Broadcast}_{D}(\mathsf{Linear}_{1}(x))$、および $\tau_{\Delta}=\mathsf{softplus}$ を選ぶ。
ここで $\mathsf{Linear}_{d}$ は次元 $d$ へのパラメータ化された射影である。
$s_{\Delta}$ と $\tau_{\Delta}$ の選択は、Section 3.5で説明されるRNNゲーティング機構との関連によるものである。

**アルゴリズム1 SSM (S4)（Algorithm 1 SSM (S4)）**

```
 1: x : (B,L,D)
 2: y : (B,L,D)
 3: A : (D,N) ← Parameter        ▷ 構造化された N×N 行列を表す
 4: B : (D,N) ← Parameter
 5: C : (D,N) ← Parameter
 6: Δ : (D) ← τ_Δ(Parameter)
 7: Ā, B̄ : (D,N) ← discretize(Δ, A, B)
 8: y ← SSM(Ā, B̄, C)(x)         ▷ 時不変：再帰または畳み込み
 9: return y
```

LaTeX記法では、各行は次の通りである：$x:\mathtt{(B,L,D)}$；$y:\mathtt{(B,L,D)}$；$\bm{A}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$ $\triangleright$ 構造化された $N\times N$ 行列を表す；$\bm{B}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$；$\bm{C}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$；$\Delta:\mathtt{(D)}\leftarrow\tau_{\Delta}(\mathsf{Parameter})$；$\overline{\bm{A}},\overline{\bm{B}}:\mathtt{(D,N)}\leftarrow\mathsf{discretize}(\Delta,\bm{A},\bm{B})$；$y\leftarrow\mathsf{SSM}(\overline{\bm{A}},\overline{\bm{B}},\bm{C})(x)$ $\triangleright$ 時不変：再帰または畳み込み；$y$ を返す。

**アルゴリズム2 SSM + 選択 (S6)（Algorithm 2 SSM + Selection (S6)）**

```
 1: x : (B,L,D)
 2: y : (B,L,D)
 3: A : (D,N) ← Parameter              ▷ 構造化された N×N 行列を表す
 4: B : (B,L,N) ← s_B(x)
 5: C : (B,L,N) ← s_C(x)
 6: Δ : (B,L,D) ← τ_Δ(Parameter + s_Δ(x))
 7: Ā, B̄ : (B,L,D,N) ← discretize(Δ, A, B)
 8: y ← SSM(Ā, B̄, C)(x)               ▷ 時変：再帰（スキャン）のみ
 9: return y
```

LaTeX記法では、各行は次の通りである：$x:\mathtt{(B,L,D)}$；$y:\mathtt{(B,L,D)}$；$\bm{A}:\mathtt{(D,N)}\leftarrow\mathsf{Parameter}$ $\triangleright$ 構造化された $N\times N$ 行列を表す；$\bm{B}:\mathtt{(B,L,N)}\leftarrow s_{B}(x)$；$\bm{C}:\mathtt{(B,L,N)}\leftarrow s_{C}(x)$；$\Delta:\mathtt{(B,L,D)}\leftarrow\tau_{\Delta}(\mathsf{Parameter}+s_{\Delta}(x))$；$\overline{\bm{A}},\overline{\bm{B}}:\mathtt{(B,L,D,N)}\leftarrow\mathsf{discretize}(\Delta,\bm{A},\bm{B})$；$y\leftarrow\mathsf{SSM}(\overline{\bm{A}},\overline{\bm{B}},\bm{C})(x)$ $\triangleright$ 時変：再帰（スキャン）のみ；$y$ を返す。

### 3.3 選択的SSMの効率的な実装（Efficient Implementation of Selective SSMs）

畳み込み（Krizhevsky et al., 2012）や注意（Bahdanau et al., 2015; Vaswani et al., 2017）のようなハードウェアに優しいプリミティブは、広く応用されている。
ここでは、選択的SSMも現代のハードウェア（GPU）上で効率的にすることを目指す。
選択機構はかなり自然であり、初期の研究は、再帰的SSMにおいて $\Delta$ を時間とともに変化させる（Gu et al., 2020）ような、選択の特殊なケースを組み込むことを試みた。
しかし、先に述べたように、SSMの利用における核心的な制限はその計算効率であり、それが、S4とすべての派生モデルがLTI（非選択的）モデルを、最も一般的には大域的畳み込みの形で使った理由であった。

#### 3.3.1 先行モデルの動機付け（Motivation of Prior Models）

我々はまずこの動機付けを再訪し、先行手法の制限を克服するための我々のアプローチを概観する。

- 高いレベルでは、SSMのような再帰モデルは、常に表現力と速度のトレードオフのバランスを取る：Section 3.1で議論したように、より大きな隠れ状態次元を持つモデルは、より効果的であるべきだが、より遅い。したがって、我々は速度とメモリのコストを払うことなく、隠れ状態次元を最大化したい。

- 再帰モードは畳み込みモードよりも柔軟であることに注意。なぜなら、後者 (3) は前者 (2) を展開することから導出されるからである（Gu et al., 2021; Gu et al., 2022）。
しかし、これは形状 $\mathtt{(B,L,D,N)}$ の潜在状態 $h$ を計算し、実体化（materializing）することを必要とし、それは形状 $\mathtt{(B,L,D)}$ の入力 $x$ と出力 $y$ よりもはるかに大きい（$N$ 倍、SSM状態次元）。
したがって、状態計算を迂回でき、大きさが $\mathtt{(B,L,D)}$ だけの畳み込みカーネル (3a) を実体化する、より効率的な畳み込みモードが導入された。

- 先行するLTI状態空間モデルは、再帰と畳み込みの双対形式を活用して、効率性のペナルティなしに、有効な状態次元を $N$ 倍（$\approx 10-100$）に増やし、従来のRNNよりもはるかに大きくする。

#### 3.3.2 選択的スキャンの概要：ハードウェア配慮型の状態拡張（Overview of Selective Scan: Hardware-Aware State Expansion）

選択機構は、LTIモデルの制限を克服するために設計されている；
同時に、したがって、我々はSSMの計算問題を再訪する必要がある。
我々はこれを3つの古典的な技法で対処する：カーネル融合（kernel fusion）、並列スキャン（parallel scan）、および再計算（recomputation）。
我々は2つの主要な観察を行う：

- 素朴な再帰計算は $O(BLDN)$ FLOPsを使い、一方、畳み込み計算は $O(BLD\log(L))$ FLOPsを使い、前者はより低い定数係数を持つ。
したがって、長い系列と、大きすぎない状態次元 $N$ については、再帰モードは実際にはより少ないFLOPsを使うことができる。

- 2つの課題は、再帰の逐次的な性質と、大きなメモリ使用量である。
後者に対処するために、畳み込みモードとちょうど同じように、我々は完全な状態 $h$ を実際に実体化しないことを試みることができる。

主要なアイデアは、現代のアクセラレータ（GPU）の性質を活用して、メモリ階層のより効率的なレベルにおいてのみ状態 $h$ を実体化することである。
特に、ほとんどの演算（行列乗算を除く）
はメモリ帯域幅によって制限される（Williams et al., 2009; Ivanov et al., 2021; Dao et al., 2022）。
これには我々のスキャン演算も含まれ、
我々は
メモリIOの量を減らすためにカーネル融合を使い、標準的な実装と比較して大幅な高速化をもたらす。

具体的には、大きさ $\mathtt{(B,L,D,N)}$ のスキャン入力
 $(\overline{\bm{A}},\overline{\bm{B}})$ をGPU HBM
（高帯域幅メモリ）に準備する代わりに、
我々はSSMパラメータ $(\Delta,\bm{A},\bm{B},\bm{C})$ を遅いHBMから高速なSRAMへ直接ロードし、
SRAMで離散化と再帰を行い、
そして大きさ $(\mathtt{B,L,D})$ の最終出力をHBMへ書き戻す。

逐次的な再帰を避けるために、我々は、
それが線形ではないにもかかわらず、作業効率の良い並列スキャンアルゴリズムで依然として並列化できることを観察する（Blelloch, 1990; Martin & Cundy, 2018; Smith et al., 2023）。

最後に、我々は、逆伝播に必要な中間状態を保存することも避けなければならない。
我々は、メモリ要件を減らすために、古典的な再計算の技法を注意深く適用する：中間状態は保存されず、入力がHBMからSRAMへロードされるときに、後方パスで再計算される。
その結果、融合された選択的スキャン層は、FlashAttentionを用いた最適化された
Transformer実装と同じメモリ要件を持つ。

融合カーネルと再計算の詳細はAppendix Dにある。

完全な選択的SSM層とアルゴリズムはFigure 1に示されている。

### 3.4 簡略化されたSSMアーキテクチャ（A Simplified SSM Architecture）

構造化SSMと同様に、選択的SSMは、ニューラルネットワークに柔軟に組み込むことができる独立した系列変換である。
H3アーキテクチャは、最もよく知られたSSMアーキテクチャの基礎であり（Section 2）、それらは一般に、線形注意に着想を得たブロックとMLP（多層パーセプトロン）ブロックを交互に配置したものから構成される。
我々は、これら2つの構成要素を1つに組み合わせ、それを均質に積み重ねることによって、このアーキテクチャを簡略化する（Figure 3）。
これは、注意に対して同様のことをしたゲート付き注意ユニット（gated attention unit、GAU）（Hua et al., 2022）に着想を得ている。

このアーキテクチャは、モデル次元 $D$ を制御可能な拡張係数 $E$ によって拡張することを含む。
各ブロックについて、パラメータのほとんど（$3ED^{2}$）は線形射影の中にあり
（入力射影に $2ED^{2}$、出力射影に $ED^{2}$）、
一方、内側のSSMの寄与はより少ない。

SSMパラメータの数（$\Delta,\bm{B},\bm{C}$ のための射影、および行列 $\bm{A}$）は、比較してはるかに小さい。

我々は、標準的な正規化と残差接続を交互に配置しながらこのブロックを繰り返し、Mambaアーキテクチャを形成する。
我々は実験において常に $E=2$ に固定し、Transformerの交互に配置されたMHA（マルチヘッド注意）とMLPブロックの $12D^{2}$ パラメータに合わせるために、ブロックの2つのスタックを使う。

我々はSiLU / Swish活性化関数を使い（Hendrycks & Gimpel, 2016; Ramachandran et al., 2017）、
これは、ゲート付きMLPが人気のある「SwiGLU」変種になるように動機付けられている（Dauphin et al., 2017; Shazeer, 2020; Chowdhery et al., 2023; Touvron et al., 2023）。

最後に、我々は追加で任意の正規化層を使い（我々はLayerNormを選ぶ（Ba et al., 2016a））、
これは、同様の位置における正規化層のRetNetの使用に動機付けられている（Sun et al., 2023）。

> **図3（Figure 3）：**（アーキテクチャ。）我々の簡略化されたブロック設計は、ほとんどのSSMアーキテクチャの基礎であるH3ブロックと、現代のニューラルネットワークの至るところにあるMLPブロックを組み合わせる。これら2つのブロックを交互に配置する代わりに、我々は単にMambaブロックを均質に繰り返す。
> H3ブロックと比較して、Mambaは最初の乗算ゲートを活性化関数で置き換える。
> MLPブロックと比較して、Mambaは主分岐にSSMを追加する。
> $\sigma$ には、我々はSiLU / Swish活性化を使う（Hendrycks & Gimpel, 2016; Ramachandran et al., 2017）。

![Figure 3 切り抜き](../images/fig3.png)

### 3.5 選択機構の性質（Properties of Selection Mechanisms）

選択機構は、より広い概念であり、異なる方法で適用できる。
例えば、より従来型のRNNやCNNに、異なるパラメータに（例えば、Algorithm 2における $\bm{A}$）、あるいは異なる変換 $s(x)$ を用いて、である。

#### 3.5.1 ゲーティング機構との関連（Connection to Gating Mechanisms）

我々は最も重要な関連を強調する：RNNの古典的なゲーティング機構は、SSMに対する我々の選択機構の一例である。
我々は、RNNゲーティングと連続時間システムの離散化との関連がよく確立されていることに注意する（Funahashi & Nakamura, 1993; Tallec & Ollivier, 2018）。
実際、Theorem 1は、ZOH離散化と入力依存ゲートへ一般化するGu et al. (2021, Lemma 3.1) の改良である（証明はAppendix C）。
より広く、SSMにおける $\Delta$ は、RNNゲーティング機構の一般化された役割を果たすと見ることができる。
先行研究に沿って、我々は、SSMの離散化がヒューリスティックなゲーティング機構の原理的な基礎であるという見方を採用する。

**定理1（Theorem 1）。**
$N=1,\bm{A}=-1,\bm{B}=1,s_{\Delta}=\mathsf{Linear}(x)$、および $\tau_{\Delta}=\mathsf{softplus}$ のとき、
選択的SSM再帰（Algorithm 2）は次の形を取る

$$g_{t}=\sigma(\mathsf{Linear}(x_{t})) \tag{5}$$

$$h_{t}=(1-g_{t})h_{t-1}+g_{t}x_{t}.$$

Section 3.2で述べたように、$s_{\Delta},\tau_{\Delta}$ に関する我々の具体的な選択は、この関連によるものである。
特に、与えられた入力 $x_{t}$ が完全に無視されるべきである場合（合成タスクで必要であるように）、
すべての $D$ チャネルがそれを無視すべきであり、そのため我々は、$\Delta$ で繰り返す／ブロードキャストする前に、入力を $1$ 次元へ射影して下げることに注意する。

#### 3.5.2 選択機構の解釈（Interpretation of Selection Mechanisms）

我々は、選択の3つの特定の機構的効果について詳しく述べる。

**可変の間隔（Variable Spacing）。**

選択性は、関心のある入力の間に生じうる無関係なノイズトークンを除外することを可能にする。
これはSelective Copyingタスクによって例示されるが、一般的なデータモダリティにおいて至るところで生じ、特に離散データについては――例えば、「um」のような言語のフィラーの存在である。
この性質は、モデルが任意の特定の入力 $x_{t}$ を機構的に除外できるために生じる。例えば、ゲート付きRNNの場合（Theorem 1）において $g_{t}\to 0$ のときである。

**文脈の除外（Filtering Context）。**

多くの系列モデルは、より長い文脈でも改善しないことが経験的に観察されてきた（Shi et al., 2023）。より多くの文脈が厳密により良い性能をもたらすべきであるという原理にもかかわらずである。一つの説明は、多くの系列モデルが、必要なときに無関係な文脈を効果的に無視できないことである；直観的な例は大域的畳み込み（および一般的なLTIモデル）である。
一方、選択的モデルは、余分な履歴を取り除くためにいつでも単に状態をリセットでき、
したがって、その性能は原理的には文脈長とともに単調に改善する（例えば、Section 4.3.2）。

**境界でのリセット（Boundary Resetting）。**

複数の独立した系列がつなぎ合わされる設定では、Transformerは特定の注意マスクを実体化することによってそれらを分離して保つことができるが、
一方、LTIモデルは系列の間で情報を漏らす。
選択的SSMも、境界で状態をリセットできる（例えば、$\Delta_{t}\to\infty$、あるいはTheorem 1において $g_{t}\to 1$ のとき）。
これらの設定は、人工的に生じうる（例えば、ハードウェア利用率を改善するために文書を一緒にパッキングすること）
あるいは自然に生じうる（例えば、強化学習におけるエピソード境界（Lu et al., 2023））。

さらに、我々は各選択的パラメータの効果について詳しく述べる。

**$\Delta$ の解釈（Interpretation of $\Delta$）。**

一般に、$\Delta$ は、現在の入力 $x_{t}$ にどれだけ焦点を当てるか、あるいは無視するかのバランスを制御する。
それはRNNゲートを一般化する（例えば、Theorem 1における $g_{t}$）：
機構的には、大きな $\Delta$ は状態 $h$ をリセットし、現在の入力 $x$ に焦点を当て、
一方、小さな $\Delta$ は状態を存続させ、現在の入力を無視する。
SSM (1)-(2) は、タイムステップ $\Delta$ によって離散化された連続システムとして解釈でき、
この文脈では、直観は、大きな $\Delta\to\infty$ は、システムが現在の入力により長く焦点を当てること（したがって、それを「選択」し、現在の状態を忘れること）を表し、
一方、小さな $\Delta\to 0$ は、無視される一時的な入力を表すということである。

**$\bm{A}$ の解釈（Interpretation of $\bm{A}$）。**

我々は、$\bm{A}$ パラメータも選択的にできる一方で、それは最終的には、$\overline{\bm{A}}=\exp(\Delta\bm{A})$（離散化 (4)）を介した $\Delta$ との相互作用を通してのみモデルに影響を与えることに言及する。
したがって、$\Delta$ における選択性は、$(\overline{\bm{A}},\overline{\bm{B}})$ における選択性を保証するのに十分であり、改善の主な源である。
我々は、$\Delta$ に加えて（あるいはその代わりに）$\bm{A}$ を選択的にすることは、同様の性能を持つだろうと仮説を立て、
簡潔さのためにそれを省く。

**$\bm{B}$ と $\bm{C}$ の解釈（Interpretation of $\bm{B}$ and $\bm{C}$）。**

Section 3.1で議論したように、選択性の最も重要な性質は、無関係な情報を除外することであり、
そのため系列モデルの文脈を効率的な状態へ圧縮できる。
SSMにおいて、$\bm{B}$ と $\bm{C}$ を選択的になるよう修正することは、入力 $x_{t}$ を状態 $h_{t}$ へ入れるか、あるいは状態を出力 $y_{t}$ へ入れるかについて、より細かい粒度の制御を可能にする。
これらは、モデルがそれぞれ内容（入力）と文脈（隠れ状態）に基づいて再帰ダイナミクスを変調することを可能にするものとして解釈できる。

### 3.6 追加のモデル詳細（Additional Model Details）

**実数対複素数（Real vs. Complex）。**

ほとんどの先行SSMは状態 $h$ に複素数を使い、それは知覚モダリティにおける多くのタスクで強い性能のために必要である（Gu et al., 2022）。
しかし、完全に実数値のSSMは、いくつかの設定ではうまく機能し、もしかするとより良くさえ機能するように見えることが経験的に観察されてきた（Ma et al., 2023）。
我々は実数値をデフォルトとして使い、それは我々のタスクの1つを除くすべてでうまく機能する；
我々は、複素数と実数のトレードオフは、データモダリティにおける連続・離散のスペクトルに関連しており、そこでは複素数は連続モダリティ（例えば、音声、動画）には役立つが、離散（例えば、テキスト、DNA）には役立たないと仮説を立てる。

**初期化（Initialization）。**

ほとんどの先行SSMは、特に複素数値の場合に、特別な初期化も提案しており、それは低データのレジームのような、いくつかの設定で役立ちうる。
複素数の場合の我々のデフォルト初期化はS4D-Linであり、
実数の場合のものはS4D-Realであり（Gu et al., 2022a）、
それはHIPPO理論に基づいている（Gu et al., 2020）。
これらは $\bm{A}$ の $n$ 番目の要素を、それぞれ $-1/2+ni$
および $-(n+1)$ として定義する。
しかし、我々は、特に大規模データと実数値SSMのレジームでは、多くの初期化がうまく機能すると期待する；
いくつかのアブレーションはSection 4.6で検討される。

**$\Delta$ のパラメータ化（Parameterization of $\Delta$）。**

我々は、$\Delta$ への選択的な調整を $s_{\Delta}(x)=\mathsf{Broadcast}_{D}(\mathsf{Linear}_{1}(x))$ として定義し、
それは $\Delta$ の機構によって動機付けられた（Section 3.5）。
我々は、それが
次元 $1$ からより大きな次元 $\mathtt{R}$ へ一般化できることを観察する。
我々はこれを $\mathtt{D}$ の小さな割合に設定し、
それはブロック内の主要なLinear射影と比較して無視できる数のパラメータを使う。
我々はさらに、ブロードキャスト演算は代わりに、
$1$ と $0$ の特定のパターンに初期化された、もう一つのLinear射影として見ることができると注意する；
この射影が学習可能であれば、これは代替案 $s_{\Delta}(x)=\mathsf{Linear}_{D}(\mathsf{Linear}_{R}(x))$ につながり、それは低ランク射影として見ることができる。

我々の実験では、$\Delta$ パラメータ（バイアス項として見ることができる）は $\tau_{\Delta}^{-1}(\mathsf{Uniform}([0.001,0.1]))$ に初期化され、
SSMに関する先行研究に従っている（Gu et al., 2023）。

**注記3.1（Remark 3.1）。**
我々の実験結果における簡潔さのために、我々は選択的SSMをS6モデルと略すことがある。なぜなら、それらは選択機構を持ち、スキャンで計算されるS4モデルだからである。

## 章まとめ

- §3全体：合成タスクから選択機構を動機付け（§3.1）、SSMへの組み込みを説明し（§3.2）、畳み込みが使えない時変SSMをハードウェア配慮型アルゴリズムで効率化し（§3.3）、注意もMLPもない簡略化アーキテクチャを述べ（§3.4）、選択機構の追加的性質を議論する（§3.5）。加えて §3.6 で追加のモデル詳細を示す。
- §3.1 圧縮としての選択：系列モデリングの根本問題は文脈の小さな状態への圧縮。注意は圧縮しないため効果的だが非効率（KVキャッシュ、線形時間推論・二次時間学習）。再帰モデルは有限状態で効率的（定数時間推論・線形時間学習）だが、効果は状態の圧縮の良さに制限される。
- 合成タスク2例（Figure 2）：Selective Copyingは覚えるトークンの位置が変動し内容認識が必要。Induction Headsは文脈認識が必要で、LLMの文脈内学習の大部分を説明すると仮説される。LTIモデルは定数ダイナミクス $(\overline{\bm{A}},\overline{\bm{B}})$ のため失敗し、大域的畳み込みは時間認識のみで通常のCopyingは解けても、内容認識を欠くためSelective Copyingでは困難。入力―出力間隔が変動し静的カーネルでモデル化できない。
- 選択性（selectivity）：系列モデル構築の根本原理として提案される、逐次的状態への入力に焦点を当てるか除外するかという文脈認識能力。選択機構は系列次元に沿った情報の伝播・相互作用を制御する。
- §3.2 選択の組み込み：系列に沿った相互作用に影響するパラメータを入力依存にする。Algorithm 1（S4）と Algorithm 2（S6）の主差は $\Delta,\bm{B},\bm{C}$ を入力の関数にすること。形状は $\bm{B},\bm{C}$ が $\mathtt{(D,N)}$ から $\mathtt{(B,L,N)}$ へ、$\Delta$ が $\mathtt{(D)}$ から $\mathtt{(B,L,D)}$ へ、$\overline{\bm{A}},\overline{\bm{B}}$ が $\mathtt{(D,N)}$ から $\mathtt{(B,L,D,N)}$ へ変わり、時不変から時変になり、畳み込みとの等価性 (3) を失う。
- 具体的な選択：$s_{B}(x)=\mathsf{Linear}_{N}(x)$、$s_{C}(x)=\mathsf{Linear}_{N}(x)$、$s_{\Delta}(x)=\mathsf{Broadcast}_{D}(\mathsf{Linear}_{1}(x))$、$\tau_{\Delta}=\mathsf{softplus}$。$\mathsf{Linear}_{d}$ は次元 $d$ へのパラメータ化射影。$s_{\Delta},\tau_{\Delta}$ の選択はRNNゲーティングとの関連による（§3.5）。
- §3.3 効率的実装：選択の特殊ケース（$\Delta$ を時間変化させる等）は先行研究でも試みられたが、計算効率が核心的制限で、S4と派生はLTI・大域的畳み込みを使った。§3.3.1：再帰は畳み込みより柔軟だが状態 $h$ は $\mathtt{(B,L,D,N)}$ で入力・出力 $\mathtt{(B,L,D)}$ の $N$ 倍。畳み込みは状態計算を迂回しカーネル (3a) は $\mathtt{(B,L,D)}$ のみ。LTIは双対形式で有効状態次元を $N$ 倍（$\approx 10-100$）にし、効率性ペナルティなし。
- §3.3.2 選択的スキャン：カーネル融合・並列スキャン・再計算の3技法。素朴な再帰は $O(BLDN)$ FLOPs、畳み込みは $O(BLD\log(L))$ FLOPsで、前者は定数係数が小さいため、長い系列・大きすぎない $N$ では再帰が少ないFLOPsになりうる。課題は再帰の逐次性と大きなメモリ使用量で、完全な状態 $h$ を実体化しないことを目指す。
- ハードウェア配慮：ほとんどの演算（行列乗算を除く）はメモリ帯域幅律速。$(\overline{\bm{A}},\overline{\bm{B}})$（$\mathtt{(B,L,D,N)}$）をHBMに準備せず、$(\Delta,\bm{A},\bm{B},\bm{C})$ をHBMからSRAMへ直接ロードし、SRAMで離散化と再帰を行い、$(\mathtt{B,L,D})$ の出力をHBMへ書き戻す。逐次再帰は作業効率の良い並列スキャンで並列化。中間状態は保存せず後方パスで再計算。融合選択的スキャン層のメモリ要件はFlashAttention付き最適化Transformer実装と同じ。詳細はAppendix D、全体はFigure 1。
- §3.4 簡略化アーキテクチャ（Figure 3）：H3ブロックとMLPブロックを1つに組み合わせ均質に積み重ねる（GAUに着想）。モデル次元 $D$ を拡張係数 $E$ で拡張。各ブロックのパラメータのほとんどは $3ED^{2}$ の線形射影（入力 $2ED^{2}$、出力 $ED^{2}$）で、内側SSMの寄与は小さい。SSMパラメータ（$\Delta,\bm{B},\bm{C}$ の射影と $\bm{A}$）は比較してはるかに小さい。標準的正規化・残差接続を交互に配置して繰り返しMambaを形成。実験では $E=2$ 固定、ブロック2スタックでTransformerのMHA+MLPの $12D^{2}$ に合わせる。活性化はSiLU / Swish（ゲート付きMLPがSwiGLUになる動機）。任意の正規化層としてLayerNorm（RetNetの同様位置の使用に動機付け）。Figure 3：H3比で最初の乗算ゲートを活性化関数に置換、MLP比で主分岐にSSMを追加、$\sigma$ はSiLU / Swish。
- §3.5 選択機構の性質：より広い概念で、従来型RNN/CNN、異なるパラメータ（例：Algorithm 2の $\bm{A}$）、異なる変換 $s(x)$ にも適用可能。
- §3.5.1 ゲーティングとの関連：RNNの古典的ゲーティングはSSM選択機構の一例。Theorem 1：$N=1,\bm{A}=-1,\bm{B}=1,s_{\Delta}=\mathsf{Linear}(x)$、$\tau_{\Delta}=\mathsf{softplus}$ のとき、$g_{t}=\sigma(\mathsf{Linear}(x_{t}))$ (5)、$h_{t}=(1-g_{t})h_{t-1}+g_{t}x_{t}$。Gu et al. (2021, Lemma 3.1) をZOH離散化・入力依存ゲートへ一般化した改良（証明Appendix C）。$\Delta$ はRNNゲーティングの一般化された役割で、SSM離散化がヒューリスティックなゲーティングの原理的基礎。入力を完全に無視するには全 $D$ チャネルが無視すべきため、$\Delta$ でブロードキャストする前に $1$ 次元へ射影する。
- §3.5.2 機構的効果3つ：可変間隔（無関係ノイズトークンの除外、例：Selective Copying、「um」のようなフィラー、$g_{t}\to 0$）；文脈の除外（状態をいつでもリセットして余分な履歴を除去、原理的には文脈長とともに単調改善、例：§4.3.2）；境界リセット（$\Delta_{t}\to\infty$ または $g_{t}\to 1$、文書パッキング、強化学習のエピソード境界）。
- パラメータ解釈：$\Delta$ は現在の入力 $x_{t}$ への焦点／無視のバランスを制御しRNNゲートを一般化。大きい $\Delta$ は状態 $h$ をリセットして現在の入力に焦点、小さい $\Delta$ は状態を存続させ入力を無視。$\Delta\to\infty$ は現在の入力へ長く焦点（選択し状態を忘れる）、$\Delta\to 0$ は無視される一時的入力。$\bm{A}$ は $\overline{\bm{A}}=\exp(\Delta\bm{A})$（離散化 (4)）を介してのみ影響するため、$\Delta$ の選択性で $(\overline{\bm{A}},\overline{\bm{B}})$ の選択性に十分で改善の主源。$\bm{A}$ も選択的にすれば同様性能と仮説し簡潔さのため省略。$\bm{B},\bm{C}$ の選択化は、入力 $x_{t}$ を状態 $h_{t}$ へ、状態を出力 $y_{t}$ へ入れるかの細かい制御を可能にし、内容（入力）と文脈（隠れ状態）に基づく再帰ダイナミクスの変調と解釈できる。
- §3.6 実数対複素数：先行SSMの多くは状態 $h$ に複素数を使い知覚モダリティで必要だが、実数値でもうまく、場合によりより良く機能。デフォルトは実数値で、タスクの1つを除くすべてで良好。トレードオフは連続―離散スペクトルに関連し、複素数は連続モダリティ（音声、動画）に役立ち離散（テキスト、DNA）には役立たないと仮説。
- §3.6 初期化：複素数デフォルトはS4D-Lin、実数デフォルトはS4D-Real（HIPPO理論に基づく）。$\bm{A}$ の $n$ 番目要素はそれぞれ $-1/2+ni$、$-(n+1)$。大規模データ・実数値レジームでは多くの初期化が機能すると期待。アブレーションは§4.6。
- §3.6 $\Delta$ のパラメータ化：$s_{\Delta}(x)=\mathsf{Broadcast}_{D}(\mathsf{Linear}_{1}(x))$ を次元 $1$ から $\mathtt{R}$ へ一般化可能。$\mathtt{R}$ は $\mathtt{D}$ の小さな割合でパラメータ数は無視可能。ブロードキャストは $1$ と $0$ のパターンに初期化されたLinear射影とも見なせ、学習可能なら $s_{\Delta}(x)=\mathsf{Linear}_{D}(\mathsf{Linear}_{R}(x))$ という低ランク射影。$\Delta$ パラメータ（バイアス項）は $\tau_{\Delta}^{-1}(\mathsf{Uniform}([0.001,0.1]))$ に初期化。
- Remark 3.1：実験結果の簡潔さのため、選択的SSMをS6モデルと略すことがある。選択機構を持ちスキャンで計算されるS4モデルだからである。
