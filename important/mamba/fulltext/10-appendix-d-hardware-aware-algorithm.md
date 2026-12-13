# Appendix D Hardware-aware Algorithm For Selective SSMs（付録D 選択的SSMのためのハードウェアを意識したアルゴリズム）

## 原文（English）

Without input-dependent selectivity, SSMs can be efficiently implemented as a convolution (Gu et al., 2022; Dao et al., 2023), which leverages the fast Fourier transform (FFT) as primitive.
With selectivity, SSMs are no-longer equivalent to convolution, but we leverage the parallel associative scan.
While SSM scans are theoretically efficient ($O(BLDN)$ FLOPs, scaling linear in $L$), training foundation models with selective SSMs requires them to be efficient on modern hardware (GPUs) as well.
We describe how we use *kernel fusion* and *recomputation* to make SSM scan fast and memory-efficient.
We evaluate the speed of our scan implementation compared to convolution and attention in Section 4.5, showing that it is up to 7$\times$ times faster than attention at sequence length 32K, and is as memory-efficient as the best attention implementation (FlashAttention).

### Speed.

On modern hardware accelerators (GPUs) most operations (except matrix multiply) are bounded by memory-bandwidth (Williams et al., 2009; Ivanov et al., 2021; Dao et al., 2022).
This the case with our scan operation, and we use kernel fusion to reduce the amount of memory IOs, leading to significant speedup compared to a standard implementation.

The standard way to implement the scan algorithm in Section 3.2 is to prepare the scan input $\overline{\bm{A}},\overline{\bm{B}}$ of size $(B,L,D,N)$ in GPU HBM (high-bandwidth memory, commonly referred to as GPU memory), call a parallel associative scan implementation to write the scan output of size $(B,L,D,N)$ to GPU HBM, then multiply that scan output with $\bm{C}$ to produce an output of size $(B,L,D)$.
However, this requires the number of memory reads/writes on the order of $O(BLDN)$.
We can instead fuse the discretization step, the scan, and the multiplication with $\bm{C}$ into one kernel:

1. We read in $O(BLD+DN)$ bytes of memory ($\Delta,\bm{A},\bm{B},\bm{C}$) from slow HBM to fast SRAM.
2. We discretize to produce $\overline{\bm{A}},\overline{\bm{B}}$ of size $(B,L,D,N)$ in SRAM.
3. We perform a parallel associative scan, yielding intermediate states of size $(B,L,D,N)$ in SRAM.
4. We multiply and sum with $\bm{C}$, producing outputs of size $(B,L,D)$ and write it to HBM.

This way, we reduce IOs by a factor of $O(N)$ (the state dimension), which in practice speeds up the operation by 20-40 times (Section 4.5).

For sequence length $L$ too long where we cannot fit the sequence in SRAM (which is much smaller than HBM), we split the sequences into chunks and perform the fused scan on each chunk. As long as we have the intermediate scan states, we can continue the scan with the next chunk.

### Memory.

We describe how we use the classical technique of *recomputation* to reduce the total amount of memory required to train selective SSM layers.

From the way we fuse the forward pass, we do not save the intermediate states of size $(B,L,D,N)$ to avoid memory blowup.
However, these intermediate states are necessary for the backward pass to compute gradients.
We instead recompute those intermediate states in the backward pass.
Since the inputs $\Delta,\bm{A},\bm{B},\bm{C}$ and output gradient read from HBM to SRAM are of size $O(BLN+DN)$, and the input gradients are also of size $O(BLN+DN)$, recomputation avoids the cost of reading $O(BLND)$ elements from HBM.
This means that recomputation of the SSM states in the backward pass speeds up the computation compared to storing them and reading them from HBM.

Beyond optimizing for the memory requirement of just the scan operation, we also use recomputation to optimize the memory requirement of the entire selective SSM block (input projection, convolution, activation, scan, output projection).
In particular, we do not save intermediate activations that take a lot of memory but are fast to recompute (e.g. output of activation function or short convolution).
As a result, the selective SSM layer has the same memory requirement as an optimized Transformer implementation with FlashAttention.
In particular, each attention layer (FlashAttention) stores around 12 bytes of activations per token, an each MLP layer stores around 20 bytes of activations per token, for a total of 32 bytes ((assuming mixed-precision training in FP16 or BF16)).
Each selective SSM stores around 16 bytes of activations per token.
Hence two layers of selective SSMs have around the same activation memory as an attention layer and an MLP layer.

## 直訳

入力依存の選択性がなければ、SSMは畳み込みとして効率的に実装できる（Gu et al., 2022; Dao et al., 2023）。畳み込みは高速フーリエ変換（fast Fourier transform, FFT）を基本演算として活用する。
選択性がある場合、SSMはもはや畳み込みと等価ではないが、我々は並列結合スキャン（parallel associative scan）を活用する。
SSMスキャンは理論的には効率的である（$O(BLDN)$ FLOPsで、$L$ に対して線形にスケールする）が、選択的SSMで基盤モデルを学習するには、現代のハードウェア（GPU）上でも効率的であることが必要である。
我々は、SSMスキャンを高速かつメモリ効率的にするために *kernel fusion*（カーネル融合）と *recomputation*（再計算）をどのように使うかを説明する。
我々は Section 4.5 で、畳み込みおよび注意と比較した我々のスキャン実装の速度を評価し、系列長32Kでは注意より最大で7倍高速であり、最高の注意実装（FlashAttention）と同程度にメモリ効率的であることを示す。

### 速度（Speed）。

現代のハードウェアアクセラレータ（GPU）では、ほとんどの演算（行列乗算を除く）はメモリ帯域幅によって律速される（Williams et al., 2009; Ivanov et al., 2021; Dao et al., 2022）。
我々のスキャン演算もこの場合に当てはまり、我々はメモリIOの量を減らすためにカーネル融合を用いることで、標準的な実装と比較して大幅な高速化を実現する。

Section 3.2 のスキャンアルゴリズムを実装する標準的な方法は、サイズ $(B,L,D,N)$ のスキャン入力 $\overline{\bm{A}},\overline{\bm{B}}$ をGPUのHBM（high-bandwidth memory、高帯域幅メモリ。一般にGPUメモリと呼ばれる）に用意し、並列結合スキャンの実装を呼び出してサイズ $(B,L,D,N)$ のスキャン出力をGPUのHBMに書き込み、次にそのスキャン出力に $\bm{C}$ を乗じてサイズ $(B,L,D)$ の出力を生成することである。
しかし、これには $O(BLDN)$ のオーダーのメモリ読み書きが必要になる。
代わりに、離散化ステップ、スキャン、および $\bm{C}$ との乗算を1つのカーネルに融合できる。

1. $O(BLD+DN)$ バイトのメモリ（$\Delta,\bm{A},\bm{B},\bm{C}$）を、遅いHBMから速いSRAMへ読み込む。
2. 離散化して、サイズ $(B,L,D,N)$ の $\overline{\bm{A}},\overline{\bm{B}}$ をSRAM内に生成する。
3. 並列結合スキャンを実行し、サイズ $(B,L,D,N)$ の中間状態をSRAM内に得る。
4. $\bm{C}$ と乗算して総和し、サイズ $(B,L,D)$ の出力を生成してHBMに書き込む。

このようにすることで、IOを $O(N)$ 倍（$N$ は状態次元）削減でき、実際には演算が20〜40倍高速化される（Section 4.5）。

系列がSRAM（HBMよりはるかに小さい）に収まらないほど系列長 $L$ が長い場合、系列をチャンクに分割し、各チャンクに対して融合スキャンを実行する。中間スキャン状態さえあれば、次のチャンクでスキャンを継続できる。

### メモリ（Memory）。

選択的SSM層の学習に必要なメモリ総量を削減するために、古典的な技法である *recomputation*（再計算）をどのように使うかを説明する。

順伝播の融合の仕方から、メモリの膨張を避けるため、サイズ $(B,L,D,N)$ の中間状態は保存しない。
しかし、これらの中間状態は勾配を計算するための逆伝播に必要である。
代わりに、逆伝播においてそれらの中間状態を再計算する。
HBMからSRAMへ読み込む入力 $\Delta,\bm{A},\bm{B},\bm{C}$ と出力勾配はサイズ $O(BLN+DN)$ であり、入力勾配もサイズ $O(BLN+DN)$ であるため、再計算により $O(BLND)$ 個の要素をHBMから読み込むコストを回避できる。
これは、逆伝播におけるSSM状態の再計算が、それらを保存してHBMから読み込む場合と比較して計算を高速化することを意味する。

スキャン演算だけのメモリ要件の最適化を超えて、選択的SSMブロック全体（入力射影、畳み込み、活性化、スキャン、出力射影）のメモリ要件の最適化にも再計算を用いる。
特に、メモリを多く取るが再計算が速い中間活性化（例：活性化関数や短い畳み込みの出力）は保存しない。
その結果、選択的SSM層は、FlashAttentionを用いた最適化済みTransformer実装と同じメモリ要件を持つ。
具体的には、各注意層（FlashAttention）はトークンあたり約12バイトの活性化を保存し、各MLP層はトークンあたり約20バイトの活性化を保存し、合計32バイトである（（FP16またはBF16による混合精度学習を仮定））。
各選択的SSMはトークンあたり約16バイトの活性化を保存する。
したがって、選択的SSMの2層は、注意層1層とMLP層1層とほぼ同じ活性化メモリを持つ。

## 章まとめ

- 選択性によりSSMは畳み込み（FFT）と等価でなくなるため、並列結合スキャンを使う。理論計算量は $O(BLDN)$ で $L$ に線形だが、GPU上ではメモリ帯域が律速になるため、カーネル融合と再計算が鍵になる。
- 速度：標準実装はサイズ $(B,L,D,N)$ の中間テンソルをHBMに読み書きするためIOが $O(BLDN)$ になる。離散化・スキャン・$\bm{C}$ との乗算を1カーネルに融合し、$O(BLD+DN)$ バイトだけをHBMからSRAMへ読み込むことでIOを $O(N)$ 倍削減し、実際には20〜40倍高速化される。SRAMに収まらない長い系列はチャンク分割し、中間状態を引き継いで継続する。
- メモリ：サイズ $(B,L,D,N)$ の中間状態は保存せず、逆伝播で再計算する。再計算は $O(BLND)$ 要素のHBM読み込みを回避するので、保存するより速くもなる。ブロック全体でも、再計算が速い中間活性化は保存しない。
- 活性化メモリの目安（FP16/BF16混合精度）：注意層（FlashAttention）約12バイト／トークン、MLP層約20バイト／トークン（合計32バイト）に対し、選択的SSMは約16バイト／トークン。つまり選択的SSM 2層 ≒ 注意層＋MLP層である。
- Section 4.5 の評価では、系列長32Kで注意より最大7倍高速であり、メモリ効率はFlashAttentionと同程度とされる。
