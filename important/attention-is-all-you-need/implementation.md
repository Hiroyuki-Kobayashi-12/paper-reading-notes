# Attention Is All You Need — 実装の観点のまとめ（初版）

**論文：** Attention Is All You Need（Vaswani et al., arXiv:1706.03762）
**状態：** 初版（Day 3・2026-12-10 時点）。§3（アーキテクチャ）と §5（訓練）・Table 3 の構成値までを反映。Day 5 で §4・§6・付録の知見を反映して完成版へ更新する。
**根拠：** 各項目の出典は `fulltext/` の対訳ファイルにリンクする。数値はすべて論文原文と照合済み。

## 公式実装

- **公式リポジトリ：** https://github.com/tensorflow/tensor2tensor — TensorFlow 実装。2026-12-08 に実在を確認済み（公開・アーカイブ済み、後継は Trax）。
- **Transformer のモデル定義：** `tensor2tensor/models/transformer.py` — 冒頭に "Transformer model from 'Attention Is All You Need'" と明記。エンコーダとデコーダの両方を「自己注意層のスタック＋フィードフォワード層」として実装する。2026-12-10 に実在を確認済み（SHA: 2bc8f33d1cadffdcd5e4dd260d79640b1bb0267d）。
- **主要モジュール（`transformer.py` の import より確認）：** `tensor2tensor/layers/common_attention.py`（注意機構）、`tensor2tensor/layers/transformer_layers.py`（`transformer_prepare_encoder`、`transformer_encoder`、`transformer_ffn_layer` など）、`tensor2tensor/layers/common_layers.py`、`tensor2tensor/utils/beam_search.py`（推論時のビームサーチ）。
- 参照：[arXiv:1706.03762](https://arxiv.org/abs/1706.03762)

## 再現するときの要点

### アーキテクチャ（[§3](fulltext/03-model-architecture.md)）

- エンコーダ・デコーダ構造。デコーダは自己回帰的に1要素ずつ生成する。
- エンコーダ：$N=6$ 層の同一層の積み重ね。各層は（1）マルチヘッド自己注意、（2）位置ごとの FFN の2サブ層。各サブ層の周りに残差接続＋層正規化（$\mathrm{LayerNorm}(x+\mathrm{Sublayer}(x))$）。
- デコーダ：$N=6$ 層で、エンコーダ出力へのマルチヘッド注意を第3サブ層として追加。デコーダの自己注意は後続位置へのマスキング付きで、出力埋め込みの1位置オフセットと組み合わせて、位置 $i$ の予測が $i$ より前の出力にのみ依存する。
- すべてのサブ層と埋め込み層の出力次元は $d_{\text{model}}=512$ に統一する（残差接続の足し算を可能にするため）。

### 注意（[§3.2](fulltext/03-model-architecture.md)）

- スケール付きドット積注意（式(1)）：$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}(\frac{QK^{T}}{\sqrt{d_{k}}})V$。
- $\frac{1}{\sqrt{d_{k}}}$ のスケーリングを忘れないこと。$d_{k}$ が大きいと内積が大きくなりソフトマックスの勾配が極小になる（脚注1：$q$ と $k$ の成分が平均0・分散1の独立な確率変数なら、内積 $q\cdot k$ の分散は $d_{k}$）。
- マルチヘッド注意：$h=8$、$d_{k}=d_{v}=d_{\text{model}}/h=64$。Q・K・V を異なる学習された線形射影で各ヘッドの次元に射影し、並列に注意を行って連結・再射影する（$W^{O}\in\mathbb{R}^{hd_{v}\times d_{\text{model}}}$）。各ヘッドの次元が小さいため総計算コストは単一ヘッドと同程度。
- 注意の3つの使い方：エンコーダ・デコーダ注意（Q はデコーダ、K・V はエンコーダ出力）、エンコーダ自己注意、デコーダ自己注意（マスク付き）。デコーダのマスクは、未来の位置への接続に対応するソフトマックスの入力を $-\infty$ に設定して実装する。

### 位置ごとの FFN（[§3.3](fulltext/03-model-architecture.md)）

- $\mathrm{FFN}(x)=\max(0,xW_{1}+b_{1})W_{2}+b_{2}$。位置ごとに同一だが層ごとにパラメータが異なる。カーネルサイズ1の畳み込み2層と等価。
- 入力と出力の次元は $d_{\text{model}}=512$、内側の層の次元は $d_{ff}=2048$。

### 埋め込みとソフトマックス（[§3.4](fulltext/03-model-architecture.md)）

- 2つの埋め込み層（入力・出力）とソフトマックス前の線形変換で同じ重み行列を共有する。
- 埋め込み層では重みに $\sqrt{d_{\text{model}}}$ を掛ける（位置エンコーディングに対して埋め込みが小さくなりすぎないようにする）。

### 位置エンコーディング（[§3.5](fulltext/03-model-architecture.md)）

- 正弦・余弦関数：$PE_{(pos,2i)}=\sin(pos/10000^{2i/d_{\text{model}}})$、$PE_{(pos,2i+1)}=\cos(pos/10000^{2i/d_{\text{model}}})$。波長は $2\pi$ から $10000\cdot 2\pi$ までの等比数列。
- エンコーダスタックとデコーダスタックの下部で、入力埋め込みに加算する。位置エンコーディングも $d_{\text{model}}$ 次元。
- 学習された位置埋め込みとはほぼ同一の結果（Table 3 行(E)：PPL 4.92、BLEU 25.7 に対しベースは PPL 4.92、BLEU 25.8）だが、正弦波版は訓練時より長い系列への外挿を期待して採用された。

## データと前処理

### 訓練データ（[§5.1](fulltext/05-training.md)）

- WMT 2014 英独：約450万文ペア。バイトペアエンコーディング（BPE）で約37,000トークンの共有ソース・ターゲット語彙。
- WMT 2014 英仏：3,600万文。32,000 のワードピース語彙。
- 文ペアはおおよその系列長でバッチ化する。各訓練バッチは約25,000ソーストークン＋約25,000ターゲットトークンを含む文ペアの集合。

## 主要ハイパーパラメータと実験設定（[§5](fulltext/05-training.md)、[Table 3](fulltext/06-results.md)）

### ベースモデルとビッグモデル

| 項目 | ベースモデル | ビッグモデル |
|---|---|---|
| 層数 $N$ | 6 | 6 |
| $d_{\text{model}}$ | 512 | 1024 |
| $d_{ff}$ | 2048 | 4096 |
| ヘッド数 $h$ | 8 | 16 |
| $d_{k}$ / $d_{v}$ | 64 / 64 | 64 / 64 |
| ドロップアウト $P_{drop}$ | 0.1 | 0.3（英仏は 0.1） |
| ラベル平滑化 $\epsilon_{ls}$ | 0.1 | 0.1 |
| 訓練ステップ数 | 100,000（12時間） | 300,000（3.5日） |
| 1ステップの時間 | 約0.4秒 | 1.0秒 |
| パラメータ数 | 65M | 213M |
| PPL（dev）/ BLEU（dev） | 4.92 / 25.8 | 4.33 / 26.4 |

### 最適化手法（[§5.3](fulltext/05-training.md)）

- Adam（$\beta_{1}=0.9$、$\beta_{2}=0.98$、$\epsilon=10^{-9}$）。
- 学習率は式(3)：$lrate=d_{\text{model}}^{-0.5}\cdot\min({step\_num}^{-0.5},{step\_num}\cdot{warmup\_steps}^{-1.5})$。最初の $warmup\_steps=4000$ ステップで線形に増加させ、その後はステップ数の逆平方根に比例して減少させる。

### 正則化（[§5.4](fulltext/05-training.md)）

- 残差ドロップアウト：各サブ層の出力（サブ層入力に加算され正規化される前）と、エンコーダ・デコーダ両スタックでの埋め込み＋位置エンコーディングの和に適用。ベースモデルでは $P_{drop}=0.1$。
- ラベル平滑化：$\epsilon_{ls}=0.1$。パープレキシティは悪化するが精度と BLEU スコアは改善する。

### ハードウェア（[§5.2](fulltext/05-training.md)）

- 8基の NVIDIA P100 GPU を搭載した1台のマシンで訓練。

### 推論（[§6.1](fulltext/06-results.md)）

- ビームサイズ 4、長さペナルティ $\alpha=0.6$ のビームサーチ。ベースモデルは最後の5チェックポイント（10分間隔で書き出し）、ビッグモデルは最後の20チェックポイントを平均化する。
- 推論時の最大出力長は入力長 $+50$（早期終了あり）。

## つまずきどころ

1. **$\frac{1}{\sqrt{d_{k}}}$ のスケーリングを忘れないこと。** スケーリングなしのドット積注意は、$d_{k}$ が大きいとソフトマックスの勾配が極小になり学習が進まなくなる（[§3.2.1](fulltext/03-model-architecture.md)）。
2. **デコーダのマスキングを実装すること。** 未来の位置への接続に対応するソフトマックスの入力を $-\infty$ に設定し、出力埋め込みを1位置オフセットする。マスクがないと学習時に未来をカンニングしてしまい、推論時に再現できない（[§3.1](fulltext/03-model-architecture.md)、[§3.2.3](fulltext/03-model-architecture.md)）。
3. **すべてのサブ層の出力次元を $d_{\text{model}}$ に統一すること。** 残差接続（$x+\mathrm{Sublayer}(x)$）には次元の一致が必須。FFN の内層だけが $d_{ff}=2048$ と広い（[§3.1](fulltext/03-model-architecture.md)、[§3.3](fulltext/03-model-architecture.md)）。
4. **埋め込みに $\sqrt{d_{\text{model}}}$ を掛けること。** 掛けないと位置エンコーディングに対して埋め込みが小さくなりすぎる（[§3.4](fulltext/03-model-architecture.md)）。
5. **学習率スケジュールを式(3)通りに実装すること。** ウォームアップ 4,000 ステップの線形増加＋逆平方根の減衰。Adam の $\beta_{2}=0.98$ は一般的な 0.999 ではない点に注意（[§5.3](fulltext/05-training.md)）。
6. **ラベル平滑化はパープレキシティを悪化させる。** $\epsilon_{ls}=0.1$ で PPL は悪化するが BLEU は改善する。PPL だけを見て「悪化した」と判断しないこと（[§5.4](fulltext/05-training.md)）。
7. **英仏のビッグモデルはドロップアウト率が異なる。** 英独のビッグモデルは $P_{drop}=0.3$ だが、英仏のビッグモデルは $P_{drop}=0.1$ を使う（[§6.1](fulltext/06-results.md)）。
8. **英仏 BLEU の表記ゆれに注意。** Abstract・Table 2 ではビッグモデルの英仏 BLEU は 41.8 だが、§6.1 の本文では 41.0 と述べられている。原論文自体の表記ゆれとして記録し、Day 4 で確認する（[§6.1](fulltext/06-results.md)）。

## 根拠にした章

- [§3 Model Architecture](fulltext/03-model-architecture.md) — アーキテクチャ、注意、FFN、埋め込み、位置エンコーディング
- [§5 Training](fulltext/05-training.md) — 訓練データとバッチ化、ハードウェアと日程、Adam と学習率の式(3)、残差ドロップアウトとラベル平滑化
- [§6 Results](fulltext/06-results.md) — Table 3 のベースモデルとビッグモデルの構成値、推論時のビームサーチとチェックポイント平均化、英仏 BLEU の表記ゆれ
