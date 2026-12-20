# ViT — 実装の観点のまとめ（初版）

**論文：** An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale（Dosovitskiy et al., arXiv:2010.11929）
**状態：** 初版（Day 3・2026-12-20、§3と付録A・B、§4.1のモデル変種と訓練設定）。実験結果・限界の反映は Day 5（2026-12-22）に完成版へ更新する。
**根拠：** 各項目の出典は `fulltext/` の対訳ファイルにリンクする。数値はすべて論文原文と照合済み。

## 公式実装

- **公式リポジトリ：** https://github.com/google-research/vision_transformer — Abstract 脚注に明記。2026-12-18 に実在を確認済み。
- 参照：[arXiv:2010.11929](https://arxiv.org/abs/2010.11929)
- 再現の第一選択は公式リポジトリの事前学習済み重みとファインチューニング手順を使うこと。JFT-300M は社内データセットで公開されていないため、最良モデルの事前学習そのものは再現できない。公開データで再現する場合は ImageNet-21k 事前学習（Ours-I21k、§4.2）が現実的な上限になる。

## 再現するときの要点

### 入力変換：パッチ埋め込み（[§3.1](fulltext/03-method.md)）

- 画像 $\mathbf{x}\in\mathbb{R}^{H\times W\times C}$ を平坦化パッチ系列 $\mathbf{x}_{p}\in\mathbb{R}^{N\times(P^{2}\cdot C)}$ に変形する。$N=HW/P^{2}$ が実効系列長。
- 学習可能な線形射影 $\mathbf{E}\in\mathbb{R}^{(P^{2}\cdot C)\times D}$ で潜在次元 $D$ へ写像する（式1）。実装上はカーネルサイズ $P$・ストライド $P$ の畳み込みと等価に書けるが、論文の記述は平坦化＋線形射影。
- 例：224×224、$P=16$ なら $N=196$、[class] トークン込みで系列長197。系列長はパッチサイズの2乗に反比例する（§4.1）。

### [class] トークンと位置埋め込み（[§3.1](fulltext/03-method.md)）

- 学習可能な分類トークン $\mathbf{x}_{\text{class}}$ を系列先頭に付加する（$\mathbf{z}_{0}^{0}=\mathbf{x}_{\text{class}}$）。エンコーダ出力 $\mathbf{z}_{L}^{0}$ に LN をかけた $\mathbf{y}=\operatorname{LN}(\mathbf{z}_{L}^{0})$ が画像表現（式4）。
- 分類ヘッドは事前学習時：隠れ層1つの MLP、ファインチューニング時：単一線形層。
- 位置埋め込み $\mathbf{E}_{pos}\in\mathbb{R}^{(N+1)\times D}$ は学習可能な1次元。2次元を意識した位置埋め込みでも有意な向上なし（付録D.4）。初期化時は2次元位置の情報を持たない。

### Transformer エンコーダ（[§3.1](fulltext/03-method.md)、[付録A](fulltext/06-appendix-a-multihead-self-attention.md)）

- MSA ブロックと MLP ブロックの交互積み重ね。各ブロック前に LayerNorm、後に残差接続（pre-norm、式2・3）。MLP は GELU 非線形性を持つ2層。
- MSA：$[\mathbf{q},\mathbf{k},\mathbf{v}] = \mathbf{z}\mathbf{U}_{qkv}$（$\mathbf{U}_{qkv}\in\mathbb{R}^{D\times 3D_{h}}$、式5）、$A = \operatorname{softmax}(\mathbf{q}\mathbf{k}^{\top}/\sqrt{D_{h}})$（式6）、$\operatorname{SA}(\mathbf{z}) = A\mathbf{v}$（式7）を $k$ ヘッド並列に実行し、連結出力を $\mathbf{U}_{msa}\in\mathbb{R}^{k\cdot D_{h}\times D}$ で射影（式8）。$D_{h}$ は通常 $D/k$。

### ハイブリッド構成（[§3.1](fulltext/03-method.md)、[§4.1](fulltext/04-experiments.md)）

- CNN 特徴マップから抽出したパッチに射影 $\mathbf{E}$ を適用する。空間サイズ1×1なら特徴マップの空間次元の平坦化＋射影。
- §4.1 の条件：中間特徴マップをパッチサイズ1「ピクセル」で入力。(i) ResNet50 の stage 4 出力、(ii) stage 4 を除いて stage 3 を拡張した出力（系列長4倍、計算コスト増）。

### ファインチューニングと高解像度（[§3.2](fulltext/03-method.md)）

- 事前学習済み予測ヘッドを外し、ゼロ初期化した $D\times K$ フィードフォワード層（$K$ は下流クラス数）を取り付ける。
- 高解像度ではパッチサイズを保ち系列長を増やす。事前学習済み位置埋め込みは元の画像位置に従って2次元補間する。パッチ抽出とこの解像度調整が、2次元構造の帰納バイアスを手作業で注入する唯一の箇所。
- Table 2 の ImageNet 結果：ViT-L/16 は解像度512、ViT-H/14 は518でファインチューニングし、係数0.9999の Polyak 平均化も使用（§4.1）。

## データと前処理（[§4.1](fulltext/04-experiments.md)、[付録B](fulltext/07-appendix-b-experiment-details.md)）

- 事前学習データセット：ImageNet（1kクラス、1.3M枚）、ImageNet-21k（21kクラス、14M枚）、JFT（18kクラス、303M枚）。下流タスクのテストセットに対する重複除去を実施（Kolesnikov et al., 2020 に従う）。
- 転移先：ImageNet（原ラベルと ReaL ラベル）、CIFAR-10/100、Oxford-IIIT Pets、Oxford Flowers-102（前処理は Kolesnikov et al., 2020 に従う）、19タスクの VTAB（タスクあたり訓練1000例、Natural／Specialized／Structured の3群）。
- 事前学習の解像度は224。ファインチューニング解像度は特に言及がなければ384（付録B.1.1）。

## 主要ハイパーパラメータ

### モデル変種（Table 1、[§4.1](fulltext/04-experiments.md)）

BERT の構成に基づく。Base と Large は BERT から直接採用、Huge を追加。表記 ViT-L/16 は Large＋16×16パッチ。

| モデル | 層数 | 隠れ次元 $D$ | MLP サイズ | ヘッド数 | パラメータ数 |
|---|---|---|---|---|---|
| ViT-Base | 12 | 768 | 3072 | 12 | 86M |
| ViT-Large | 24 | 1024 | 4096 | 16 | 307M |
| ViT-Huge | 32 | 1280 | 5120 | 16 | 632M |

### 訓練・ファインチューニング（[§4.1](fulltext/04-experiments.md)、[付録B](fulltext/07-appendix-b-experiment-details.md)）

| 項目 | 事前学習 | ファインチューニング | 出典 |
|---|---|---|---|
| オプティマイザ | Adam（$\beta_1=0.9$、$\beta_2=0.999$） | モーメンタム0.9の SGD | §4.1、付録B.1.1 |
| バッチサイズ | 4096 | 512 | §4.1、付録B |
| weight decay | 0.1（高い値が転移に有用） | なし | §4.1、付録B.1.1 |
| 学習率 | 線形ウォームアップ10kステップ＋減衰 | cosine 減衰、小さなグリッドサーチで選択 | §4.1、付録B |
| 勾配クリッピング | ImageNet スクラッチ学習時に global norm 1 が有益 | global norm 1 | 付録B |
| 解像度 | 224 | 384（特に言及がなければ） | 付録B |

- データセット別の訓練設定（付録B、Table 3）：JFT-300M は7〜14エポック、学習率減衰 linear、weight decay 0.1、Dropout 0.0。ImageNet-21k は90エポック（ViT-L は30/90）、weight decay 0.03、Dropout 0.1。ImageNet スクラッチは300エポック、cosine 減衰、weight decay 0.3、Dropout 0.1 と強い正則化が鍵。
- Dropout は qkv 射影を除くすべての密結合層の後と、位置埋め込みをパッチ埋め込みに加えた直後に適用（付録B.1）。
- ファインチューニングの学習率選択：訓練セットのサブ分割（Pets・Flowers 10%、CIFAR 2%、ImageNet 1%）を開発セットにし、最終結果は訓練セット全体で学習してテストデータで評価（付録B.1.1）。
- ベースライン ResNet は Batch Normalization を Group Normalization に置換し標準化畳み込みを用いた「ResNet (BiT)」。Adam はこの設定では ResNet に対しても SGD よりわずかに良い（§4.1、付録D.1）。

## つまずきどころ

- **位置埋め込みの補間で [class] 分を混ぜない**：高解像度ファインチューニング（§3.2）では、[class] トークンの位置埋め込みを除いたパッチ分だけを2次元グリッドに戻して補間し、再平坦化して [class] 分を戻す。系列全体をそのまま補間すると [class] の位置情報が壊れる。
- **系列長とメモリ**：パッチサイズを半分にすると系列長は4倍、注意行列は16倍になる（$N=HW/P^{2}$、§3.1・§4.1）。高解像度ファインチューニング（512／518、§4.1）ではメモリ制約が実効上限になる。
- **小規模データでは正則化が前提**：帰納バイアスが少ないため、ImageNet スクラッチ学習では weight decay 0.3・Dropout 0.1・300エポックの強い正則化が鍵とされる（付録B.1）。中規模データ・強い正則化なしでは同規模 ResNet より数ポイント低い（§1）。
- **事前学習効率の留保**：事前学習の計算効率はアーキテクチャだけでなく訓練スケジュール・オプティマイザ・weight decay 等にも影響されうる（§4.2）。制御比較は §4.4（Day 4 で精読）。
- **JFT-300M は非公開**：最良数値（ImageNet 88.55%等）は JFT-300M 事前学習のもので、公開データだけでは再現できない。ImageNet-21k 事前学習 ViT-L/16 の ImageNet 85.30%（Table 2）が公開範囲の目安。
- **ヘッドの付け替え**：事前学習時の分類ヘッド（隠れ層1つの MLP）とファインチューニング時（単一線形層、ゼロ初期化 $D\times K$）は別物（§3.1・§3.2）。重みを引き継ぐのはエンコーダ本体と埋め込みまで。

## 残課題（Day 5 で完成版へ）

- §4.2〜§4.6 の実験結果（SOTA 比較、データ量要件、スケーリング、自己教師あり）と §5 の限界を反映する。
- 付録C・D の追加結果・分析（正則化、位置埋め込み、注意距離など）から実装上の注意を回収する。
