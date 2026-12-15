# Mamba — 実装の観点のまとめ（初版）

**論文：** Mamba: Linear-Time Sequence Modeling with Selective State Spaces（Gu & Dao, arXiv:2312.00752）
**状態：** 初版（Day 3・2026-12-15 作成）。§3（手法）と付録 A・C・D を根拠に作成。実験設定・ハイパーパラメータの詳細（§4、付録 E）と限界（§5）は Day 4・Day 5 で反映して完成させる。
**根拠：** 各項目の出典は `fulltext/` の対訳ファイルにリンクする。数値はすべて論文原文と照合済み。

## 公式実装

- **公式リポジトリ：** https://github.com/state-spaces/mamba — 論文 §1 に明記。2026-12-13 に実在を確認済み。
- 参照：[arXiv:2312.00752](https://arxiv.org/abs/2312.00752)
- 再現の第一選択は公式リポジトリの selective scan カーネルを使うこと。自前実装では §3.3 のハードウェア対応（カーネル融合・並列スキャン・再計算）を再現しない限り、速度とメモリで論文の主張に届かない（§3.3、付録 D）。

## 再現するときの要点

### 選択的 SSM 層（S6）（[§3.2](fulltext/03-selective-state-space-models.md)）

- 入力 $x$：$\mathtt{(B,L,D)}$、出力 $y$：$\mathtt{(B,L,D)}$。$B$ はバッチサイズ、$L$ は系列長、$D$ はチャネル数、$N$ は状態次元。
- $\bm{A}$：$\mathtt{(D,N)}$ の Parameter。構造化された $N\times N$ 行列を表す（対角構造、§2）。選択化しない。
- $\bm{B}$：$\mathtt{(B,L,N)}$ ← $s_B(x)=\mathsf{Linear}_N(x)$。チャネル $D$ 方向には共有される。
- $\bm{C}$：$\mathtt{(B,L,N)}$ ← $s_C(x)=\mathsf{Linear}_N(x)$。同上。
- $\Delta$：$\mathtt{(B,L,D)}$ ← $\tau_\Delta(\text{Parameter}+s_\Delta(x))$。$s_\Delta(x)=\mathsf{Broadcast}_D(\mathsf{Linear}_1(x))$、$\tau_\Delta=\mathsf{softplus}$。一般化として次元 $\mathtt{R}$（$\mathtt{D}$ の小さな割合）への射影や低ランク射影 $s_\Delta(x)=\mathsf{Linear}_D(\mathsf{Linear}_R(x))$ も可（§3.6）。
- 離散化：$\overline{\bm{A}},\overline{\bm{B}}$：$\mathtt{(B,L,D,N)}$ ← discretize$(\Delta,\bm{A},\bm{B})$。ZOH では $\overline{\bm{A}}=\exp(\Delta\bm{A})$、$\overline{\bm{B}}=(\Delta\bm{A})^{-1}(\exp(\Delta\bm{A})-\bm{I})\cdot\Delta\bm{B}$（式（4）、§2）。
- 計算は時変のため再帰（スキャン）のみ。畳み込みモードは使えない（§3.2）。
- $\Delta$ の1次元射影＋ブロードキャストは、入力を完全に無視する場合に全 $D$ チャネルが無視すべきであるため（§3.5.1）。チャネルごとに独立な $\Delta$ に変えると、この一貫性が崩れる。

### selective scan（[§3.3](fulltext/03-selective-state-space-models.md)、[付録 D](fulltext/10-appendix-d-hardware-aware-algorithm.md)）

- 3技法：カーネル融合、並列スキャン、再計算。
- $\mathtt{(B,L,D,N)}$ のスキャン入力 $(\overline{\bm{A}},\overline{\bm{B}})$ を HBM に準備しない。パラメータ $(\Delta,\bm{A},\bm{B},\bm{C})$（$O(BLD+DN)$ バイト）を HBM から SRAM へロードし、SRAM で離散化・並列結合スキャン・$\bm{C}$ との乗算を行い、出力 $\mathtt{(B,L,D)}$ だけを HBM へ書き戻す。
- IO は $O(N)$ 倍削減され、実際には演算が20〜40倍高速化される（付録 D、§4.5 参照）。
- 系列が SRAM に収まらない場合はチャンクに分割し、中間スキャン状態を引き継いで継続する（付録 D）。
- 中間状態 $\mathtt{(B,L,D,N)}$ は保存せず、逆伝播で再計算する。ブロック全体でも、再計算が速い中間活性化（活性化関数や短い畳み込みの出力）は保存しない（付録 D）。
- 活性化メモリの目安（FP16／BF16 混合精度）：選択的 SSM 約16バイト／トークン。注意層（FlashAttention）約12バイト＋MLP 層約20バイト＝32バイトに対し、選択的 SSM 2層 ≒ 注意層＋MLP 層（付録 D）。
- FLOPs の目安：素朴な再帰は $O(BLDN)$、畳み込みは $O(BLD\log L)$。前者は定数係数が小さいため、長い系列・大きすぎない $N$ では再帰が少ない FLOPs になりうる（§3.3.2）。ボトルネックは FLOPs でなくメモリ帯域幅。

### Mamba ブロックとアーキテクチャ（[§3.4](fulltext/03-selective-state-space-models.md)）

- 注意も MLP もない単一ブロックを、標準的な正規化と残差接続を交互に配置しながら均質に繰り返す。
- モデル次元 $D$ を拡張係数 $E$ で拡張。実験では常に $E=2$ 固定。
- パラメータのほとんどは線形射影：1ブロック $3ED^2$（入力射影 $2ED^2$、出力射影 $ED^2$）。内側 SSM のパラメータ（$\Delta,\bm{B},\bm{C}$ の射影と $\bm{A}$）は比較してはるかに小さい。
- ブロックの2つのスタックで Transformer の MHA＋MLP の $12D^2$ パラメータに合わせる（$E=2$ のとき1ブロック $6D^2$）。
- 活性化は SiLU／Swish（$\sigma$）。H3 比で最初の乗算ゲートを活性化関数に置換、MLP 比で主分岐に SSM を追加（Figure 3）。
- 任意の正規化層として LayerNorm（RetNet の同様位置の使用に動機付け）。

### 初期化と数値の型（[§3.6](fulltext/03-selective-state-space-models.md)）

- デフォルトは実数値。タスクの1つを除くすべてで良好。複素数は連続モダリティ（音声、動画）向けの仮説。
- $\bm{A}$ の初期化：実数デフォルトは S4D-Real（$n$ 番目要素 $-(n+1)$）、複素数デフォルトは S4D-Lin（$-1/2+ni$）。HIPPO 理論に基づく。
- $\Delta$ パラメータ（バイアス項）は $\tau_\Delta^{-1}(\mathsf{Uniform}([0.001,0.1]))$ に初期化する。

### 解釈の要点（デバッグ時の確認観点）（[§3.5](fulltext/03-selective-state-space-models.md)）

- 大きな $\Delta$ は状態 $h$ をリセットして現在の入力に焦点を当て、小さな $\Delta$ は状態を存続させて入力を無視する。$\Delta_t\to\infty$ で境界リセット、定理1の形では $g_t\to 1$ がリセット、$g_t\to 0$ が無視に対応する。
- $\bm{A}$ を選択的にしても $\overline{\bm{A}}=\exp(\Delta\bm{A})$ を介してのみ影響するため、$\Delta$ の選択性で十分とされる。$\bm{A}$ の選択化は簡潔さのため省略。
- 定理1：$N=1,\bm{A}=-1,\bm{B}=1,s_\Delta=\mathsf{Linear}(x),\tau_\Delta=\mathsf{softplus}$ のとき $g_t=\sigma(\mathsf{Linear}(x_t))$、$h_t=(1-g_t)h_{t-1}+g_t x_t$（式（5）、証明は付録 C）。最小構成の単体テストとして使える。

## データと前処理

- Day 4（§4、付録 E）で反映予定。合成タスク（Selective Copying、Induction Heads）、音声・ゲノミクス、言語モデリングの設定を確認してから追記する。

## 主要ハイパーパラメータ

| 項目 | 値 | 出典 |
|---|---|---|
| 拡張係数 $E$ | 2（実験では常に固定） | §3.4 |
| ブロックのスタック | 2スタックで $12D^2$ パラメータ（Transformer の MHA＋MLP 相当） | §3.4 |
| 活性化 | SiLU／Swish | §3.4、Figure 3 |
| 正規化 | LayerNorm（任意） | §3.4 |
| $\tau_\Delta$ | softplus | §3.2 |
| $s_B, s_C$ | $\mathsf{Linear}_N(x)$ | §3.2 |
| $s_\Delta$ | $\mathsf{Broadcast}_D(\mathsf{Linear}_1(x))$、一般化は次元 $\mathtt{R}$（$\mathtt{D}$ の小さな割合） | §3.2、§3.6 |
| $\Delta$ 初期化 | $\tau_\Delta^{-1}(\mathsf{Uniform}([0.001,0.1]))$ | §3.6 |
| $\bm{A}$ 初期化 | S4D-Real（実数、$-(n+1)$）／S4D-Lin（複素数、$-1/2+ni$） | §3.6 |
| 状態の型 | 実数値がデフォルト | §3.6 |

状態次元 $N$、モデル次元 $D$、層数、学習率などの実験設定は Day 4（§4、付録 E）で反映予定。

## つまずきどころ

- **畳み込みモードを使おうとすること。**選択化した時点で畳み込みとの等価性（3）は失われ、計算は再帰（スキャン）のみになる（§3.2）。S4 の畳み込み実装を流用できない。
- **状態 $\mathtt{(B,L,D,N)}$ を HBM に実体化すること。**入力・出力 $\mathtt{(B,L,D)}$ の $N$ 倍のメモリ IO が発生し、速度とメモリの主張が崩れる。カーネル融合で SRAM 内に閉じ込めるのが前提（§3.3、付録 D）。
- **中間状態を保存すること。**逆伝播用に保存するとメモリが膨らむ。再計算が前提であり、保存するより速くもなる（付録 D）。
- **$\Delta$ をチャネルごとに独立にすること。**入力を完全に無視するには全 $D$ チャネルが無視すべきであり、そのための1次元射影＋ブロードキャスト（§3.5.1）。一般化する場合も次元 $\mathtt{R}$ は $\mathtt{D}$ の小さな割合にとどめる（§3.6）。
- **$\bm{A}$ の選択化を必須だと思うこと。**$\Delta$ の選択性で $(\overline{\bm{A}},\overline{\bm{B}})$ の選択性に十分とされ、$\bm{A}$ の選択化は省略されている（§3.5.2）。
- **複素数をデフォルトにすること。**デフォルトは実数値で、複素数は知覚・連続モダリティ向け（§3.6）。テキストや DNA のような離散モダリティでは実数値が前提。
- **「ゲーティング」と混同すること。**要素ごとの乗算的な「ゲート付きアーキテクチャ」とは異なり、選択は系列次元に沿った相互作用を制御する機構を指す（付録 A）。
