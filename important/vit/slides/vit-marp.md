---
marp: true
theme: default
paginate: true
size: 16:9
header: ""
footer: ""
style: |
  section {
    background-color: #fdfdfe;
    background-image:
      repeating-linear-gradient(115deg, rgba(255,255,255,0.05) 0 2px, rgba(255,255,255,0) 2px 14px),
      linear-gradient(115deg, rgba(14,40,65,0.97) 0%, rgba(21,96,130,0.93) 38%, rgba(15,158,213,0.8) 62%, rgba(21,96,130,0.5) 80%, rgba(255,255,255,0) 97%);
    background-size: 100% 84px, 100% 84px;
    background-repeat: no-repeat;
    color: #14202e;
    font-family: "Yu Gothic", "Meiryo", "Hiragino Kaku Gothic ProN", sans-serif;
    font-size: 25px;
    line-height: 1.7;
    padding: 90px 56px 70px 56px;
  }
  li { margin-bottom: 8px; }
  header {
    position: absolute; top: 20px; left: 44px;
    color: #ffffff; font-size: 27px; font-weight: 800; letter-spacing: 2px;
  }
  footer {
    position: absolute; left: 56px; right: 56px; bottom: 20px;
    border-top: 2px solid transparent;
    border-image: linear-gradient(90deg, #156082, rgba(185,198,214,0.4)) 1;
    padding-top: 9px;
    color: #0033cc; font-size: 21px; font-weight: 700;
  }
  footer::before { content: "■ "; color: #0f9ed5; font-size: 15px; vertical-align: 3px; }
  section::after { color: #333333; font-size: 16px; font-weight: 700; }
  h1 { color: #156082; font-size: 27px; font-weight: 800; text-align: left; letter-spacing: 1px; margin: 0 0 2px 0; }
  h2 { color: #14202e; font-size: 36px; font-weight: 800; text-align: left; margin: 2px 0 20px 0; border: none; }
  h2::after {
    content: ""; display: block; width: 64px; height: 4px; border-radius: 2px;
    background: linear-gradient(90deg, #156082, #0f9ed5);
    margin: 12px 0 0 0;
  }
  strong { color: #0033cc; }
  .red { color: #c81e3a; font-weight: 800; }
  table { font-size: 21px; line-height: 1.45; margin: 0 auto; border-collapse: separate; border-spacing: 0; }
  th { background: #d9e4f2; color: #14202e; font-weight: 800; border-bottom: 2.5px solid #0e2841; }
  td, th { border: 1px solid #b9c6d6; padding: 5px 12px; }
  tr:nth-child(even) td { background: #f4f8fc; }
  code { background: #eef3fa; color: #0e2841; }
  pre { background: #eef3fa; font-size: 20px; line-height: 1.5; border: 1.5px solid #156082; border-radius: 8px; }
  .src {
    font-size: 15px; color: #666666; margin-top: 18px;
    border-left: 3.5px solid #156082; padding-left: 9px; line-height: 1.5;
  }
  .big { font-size: 31px; font-weight: 800; text-align: center; }
  .point {
    background: #f7f0dc; color: #6e5f1e; font-weight: 700;
    padding: 13px 20px 13px 16px; margin-top: 18px;
    border-left: 6px solid #c9a227; border-radius: 0 10px 10px 0;
  }
  .flow { display: flex; align-items: stretch; gap: 10px; margin: 18px 0; }
  .box {
    flex: 1; border: 2px solid #156082; background: #eaf2fa; color: #0e2841;
    font-weight: 700; text-align: center; padding: 13px 8px; font-size: 22px;
    border-radius: 10px; box-shadow: 0 1.5px 4px rgba(14,40,65,0.13);
  }
  .box.dark { background: linear-gradient(135deg, #0e2841, #156082); border-color: #0e2841; color: #ffffff; }
  .arrow { align-self: center; color: #156082; font-size: 26px; font-weight: 800; }
  .cols { display: flex; gap: 22px; }
  .col { flex: 1; }
  .col h3 { font-size: 24px; font-weight: 800; text-align: center; margin: 4px 0 12px 0; }
  .lane { display: flex; align-items: stretch; gap: 9px; margin: 19px 0; }
  .tag {
    flex: 0 0 96px; display: flex; align-items: center; justify-content: center;
    background: #0e2841; color: #ffffff; font-size: 18px; font-weight: 800;
    border-radius: 8px; letter-spacing: 1px; text-align: center;
  }
  .tag.llm { background: #156082; }
  .tag.env { background: #5b7a8c; }
  .lane .box { font-size: 21px; padding: 13px 6px; }
  .num {
    display: inline-flex; align-items: center; justify-content: center;
    width: 25px; height: 25px; border-radius: 50%;
    background: #0f9ed5; color: #ffffff; font-size: 16px; font-weight: 800;
    margin-right: 6px; vertical-align: 2px;
  }
  .box.dark .num { background: #ffd166; color: #0e2841; }
  .discard {
    flex: 1; border: 2px dashed #9aa7b4; background: #f4f6f8; color: #66707c;
    font-weight: 700; text-align: center; padding: 13px 6px; font-size: 21px; border-radius: 10px;
  }
  .loop {
    margin-top: 20px; background: #eef6fb; border: 1.5px solid #b9d6ea; border-radius: 10px;
    color: #0e4da4; font-weight: 800; font-size: 21px; text-align: center; padding: 9px 10px;
  }
  section.title {
    background-size: cover;
    background-image: linear-gradient(125deg, #0e2841 0%, #123f6e 34%, #156082 58%, #0f9ed5 82%, #7cc4e8 100%);
    color: #ffffff; text-align: center; padding-top: 170px;
  }
  section.title h1 { color: #ffffff; font-size: 46px; text-align: center; }
  section.title h2 { color: #eaf6ff; font-size: 28px; text-align: center; }
  section.title h2::after { display: none; }
  section.title strong { color: #ffd166; }
  section.title header, section.title footer { display: none; }
  section.divider {
    background-size: cover;
    background-image: linear-gradient(125deg, #0e2841 0%, #156082 60%, #0f9ed5 100%);
    color: #ffffff; padding-top: 250px;
  }
  section.divider h1 { color: #ffffff; font-size: 44px; text-align: left; }
  section.divider header, section.divider footer { display: none; }
---

<!-- _class: title -->
<!-- _paginate: false -->
<!-- _header: "" -->

# ViT

## スライドだけで分かる「画像を16×16の単語として読む」

- 論文：An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale
- 著者：Dosovitskiy, Beyer, Kolesnikov ほか（Google Research, Brain Team）
- 出典：arXiv:2010.11929 **v2**（本デッキの正本）
- 公式コード：https://github.com/google-research/vision_transformer
- 読み方：全体像 → 問題 → 手法 → 実験 → 限界・総括

---

<!-- _header: "全体像" -->
<!-- _footer: "CNNの帰納バイアスなしで、標準Transformerが画像分類に勝つ" -->
## 1枚結論（TL;DR）

<div class="big">

**画像を16×16パッチの列として、<br>標準Transformerにそのまま読ませる。**

</div>

- CNNへの依存は<span class="red">不要</span>：パッチ列への純粋なTransformerで高精度
- 条件は**大規模事前学習**（14M〜300M枚）と下流への転移
- 最良モデル：ImageNet **88.55%**、VTAB **77.63%**
- 訓練の計算資源は最先端CNNより大幅に少ない

<div class="src">根拠：Abstract、§1</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "NLPの型を、最小変更で画像へ持ち込むのが設計思想" -->
## 構図：2つの世界の対比

<div class="cols">
<div class="col">

### NLP（Transformer支配）

- 大規模事前学習→ファインチューニング
- 100B超パラメータでも飽和の兆しなし
- 計算効率とスケーラビリティが武器

</div>
<div class="col">

### 視覚（CNN支配）

- 注意はCNNと併用、または部品の置換
- 特殊な注意パターンは効率的にスケールしない
- 大規模画像認識ではResNet系が最先端

</div>
</div>

<div class="point">ViTの問い：可能な限り少ない変更で、標準Transformerを直接画像に適用できるか</div>

<div class="src">根拠：§1、Abstract</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "鍵は新しい部品でなく、パッチ＝トークンという見立てと規模" -->
## 提案の3要素

<div class="lane"><div class="tag">①入力</div><div class="box"><span class="num">1</span>パッチ分割<br>画像→16×16パッチの列</div><div class="arrow">→</div><div class="box">パッチを単語（トークン）と<br>まったく同じ扱いにする</div></div>
<div class="lane"><div class="tag">②本体</div><div class="box"><span class="num">2</span>標準Transformerエンコーダ<br>元の設計に可能な限り忠実</div><div class="arrow">→</div><div class="box">NLPの実装を<br>ほぼそのまま使える</div></div>
<div class="lane"><div class="tag">③学習</div><div class="box dark"><span class="num">3</span>大規模事前学習＋転移<br>ImageNet-21k／JFT-300M</div><div class="arrow">→</div><div class="box">帰納バイアスの不足を<br>データ規模で補う</div></div>

<div class="src">根拠：§1、§3</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "代償はデータ不足時の弱さ、見返りは規模での逆転" -->
## 代償と見返り

- **代償**：平行移動等変性・局所性という帰納バイアスがない
  - ImageNet規模・強い正則化なしでは同規模ResNetより数ポイント低い
- **見返り**：14M〜300M枚で訓練すると構図が変わる
  - **「大規模訓練が帰納バイアスに勝つ」**
  - 少ないデータ点のタスクへ転移して優れた結果

<div class="point">ViTの成否はアーキテクチャ単体でなく、事前学習の規模とセットで決まる</div>

<div class="src">根拠：§1</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第1部：問題

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "NLPでは事前学習→ファインチューニングが支配的な型" -->
## NLPの成功：スケーリングが止まらない

- 自己注意ベース、特に**Transformer**がNLPのモデルとして定着
- 支配的な型：大規模テキストで事前学習→小さいタスクでファインチューニング
- 計算効率とスケーラビリティで**100B超パラメータ**の訓練が可能に
- モデルとデータが大きくなっても、性能飽和の兆しなし

<div class="src">根拠：§1</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "視覚ではCNNが支配的で、注意の近似はスケールしなかった" -->
## 視覚の現状：CNN支配と、注意近似の壁

- コンピュータビジョンでは**畳み込みアーキテクチャが依然支配的**
- CNN＋自己注意の組み合わせ、畳み込みの完全置換も試行
- しかし後者は特殊な注意パターンのため、現代のアクセラレータで**効率的にスケールできない**
- 大規模画像認識では古典的ResNet系が依然として最先端

<div class="src">根拠：§1</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "ピクセル単位の注意は2乗コストで現実的サイズに届かない" -->
## なぜ素朴な注意は画像に使えないのか

- 各ピクセルが他の全ピクセルに注意 → **ピクセル数に対して2乗コスト**
- 現実的な入力サイズにスケールしない
- 試されてきた近似：
  - 局所近傍だけに注意（畳み込みの完全置換も可能）
  - 疎な近似（Sparse Transformer）
  - ブロック分割、軸方向のみの注意
- 多くは効率実装に**複雑な工夫**を要した

<div class="src">根拠：§2</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "最も近い先行研究との違いは、規模の実証と解像度" -->
## 最も近い先行研究との違い

<div class="cols">
<div class="col">

### Cordonnier et al. (2020)

- 2×2パッチ＋完全な自己注意
- ViTと非常によく似たモデル
- 小さいパッチのため**小解像度画像のみ**

</div>
<div class="col">

### ViT（本論文）

- 大規模事前学習で素のTransformerが最先端CNNと競合・凌駕することを実証
- **中解像度画像**も扱える

</div>
</div>

<div class="point">新規性は部品でなく、「規模があれば素のTransformerで勝てる」という実証にある</div>

<div class="src">根拠：§2</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "CNN＋注意の系譜と、ピクセルTransformerの到達点" -->
## 周辺の系譜

- **CNN＋自己注意**：特徴マップの拡張、検出・動画・分類・物体発見・テキスト-視覚統合など
- **iGPT**：解像度と色空間を落としてピクセルにTransformerを適用
  - 教師なし生成モデルとして訓練、ImageNet最大**72%**
- **大規模データの活用**：追加データ源で標準ベンチマークの最先端を狙う流れ
  - ImageNet-21k／JFT-300MからのCNN転移学習の実証研究が土台
  - 本論文は同じ2データセットで、ResNetでなくTransformerを訓練する

<div class="src">根拠：§2</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第2部：手法

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "設計方針は元のTransformerへの忠実さ、そのものが利点" -->
## 設計方針：意図的に単純に

- モデル設計は**元のTransformerに可能な限り忠実**に従う
- 利点：スケーラブルなNLP Transformerアーキテクチャと効率的実装を、ほぼそのまま使える
- 画像固有の工夫は最小限：
  - 冒頭のパッチ抽出
  - ファインチューニング時の位置埋め込み調整

<div class="point">「画像用に作り替えない」ことが、スケーリングの武器をそのまま持ち込む条件</div>

<div class="src">根拠：§3、§5</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "パッチ数Nが、そのままTransformerの系列長になる" -->
## 入力の作り方：パッチ列への変形

- 画像 $\mathbf{x}\in\mathbb{R}^{H\times W\times C}$ を平坦化パッチ列 $\mathbf{x}_{p}\in\mathbb{R}^{N\times(P^{2}\cdot C)}$ へ
- $(P,P)$：パッチ解像度、$N=HW/P^{2}$：パッチ数＝**実効系列長**
- Transformerは全層で一定の潜在サイズ $D$ を使う
- パッチを平坦化し、学習可能な線形射影で $D$ 次元へ（式1）
- この射影の出力が**パッチ埋め込み**

<div class="src">根拠：§3.1</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "BERTの型をそのまま借りる：[class]トークンが画像表現" -->
## [class]トークンと位置埋め込み

- BERTの `[class]` と同様、先頭に**学習可能な埋め込み**を追加
  - エンコーダ出力のその状態 $\mathbf{z}^{0}_{L}$ が画像表現 $\mathbf{y}$（式4）
- 分類ヘッドは $\mathbf{z}^{0}_{L}$ に付ける
  - 事前学習：隠れ層1つのMLP／ファインチューニング：単一線形層
- 位置情報は**学習可能1次元位置埋め込み**を加算
  - 2次元を意識した高度な埋め込みでも有意な向上なし（付録D.4）

<div class="src">根拠：§3.1</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "本体はMSAとMLPの交互積み重ね、LNは前・残差は後" -->
## エンコーダ本体

<div class="lane"><div class="tag">入力</div><div class="box"><span class="num">1</span>埋め込み列<br>[class]＋パッチ＋位置</div><div class="arrow">→</div><div class="box"><span class="num">2</span>LN → MSA → 残差<br>（式2）</div><div class="arrow">→</div><div class="box"><span class="num">3</span>LN → MLP → 残差<br>（式3、GELU付き2層）</div></div>

- マルチヘッド自己注意（MSA、付録A）とMLPブロックの交互積み重ね
- **LayerNormは各ブロックの前、残差接続は各ブロックの後**
- 出力 $\mathbf{y}=\operatorname{LN}(\mathbf{z}_{L}^{0})$（式4）

<div class="src">根拠：§3.1</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "式(1)〜(4)で手法の全体が尽くされる" -->
## 手法の全体像：式(1)〜(4)

$$\mathbf{z}_{0}=[\mathbf{x}_{\text{class}};\,\mathbf{x}^{1}_{p}\mathbf{E};\cdots;\mathbf{x}^{N}_{p}\mathbf{E}]+\mathbf{E}_{pos} \tag{1}$$

$$\mathbf{z'}_{\ell}=\operatorname{MSA}(\operatorname{LN}(\mathbf{z}_{\ell-1}))+\mathbf{z}_{\ell-1},\quad \ell=1\ldots L \tag{2}$$

$$\mathbf{z}_{\ell}=\operatorname{MLP}(\operatorname{LN}(\mathbf{z'}_{\ell}))+\mathbf{z'}_{\ell} \tag{3}$$

$$\mathbf{y}=\operatorname{LN}(\mathbf{z}_{L}^{0}) \tag{4}$$

<div class="src">根拠：§3.1</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "空間関係は教えられず、すべてゼロから学習する" -->
## 帰納バイアスの少なさ

<div class="cols">
<div class="col">

### CNN

- 局所性・2次元近傍構造・平行移動等変性が**各層に組み込み**

</div>
<div class="col">

### ViT

- 局所的で平行移動等変なのは**MLP層だけ**、自己注意は大域的
- 2次元構造の使用はパッチ分割と位置埋め込み調整のみ
- 初期化時の位置埋め込みは2次元位置の情報を**何も持たない**

</div>
</div>

<div class="point">「画像らしさ」を教えられない設計だからこそ、データ規模が成否を分ける</div>

<div class="src">根拠：§3.1</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "ハイブリッドはCNN特徴マップを入力列にする代替案" -->
## ハイブリッド構成

- 生パッチの代替：**CNNの特徴マップ**から入力列を作る
- 特徴マップから抽出したパッチに射影 $\mathbf{E}$（式1）を適用
- 特殊形：パッチ空間サイズ1×1
  - 特徴マップの空間次元を平坦化してTransformer次元へ射影するだけ
- [class]トークンと位置埋め込みは通常通り追加
- 純粋なViTとの優劣はスケーリング研究で比較（§4.4）

<div class="src">根拠：§3.1</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "高解像度化では系列が伸び、位置埋め込みを2次元補間する" -->
## ファインチューニングと高解像度

- 大規模事前学習→（小さい）下流タスクへファインチューニング
- 予測ヘッドを外し、**ゼロ初期化した $D\times K$ 層**を付ける（$K$：下流クラス数）
- 高解像度ファインチューニングが有益なことが多い
  - パッチサイズ固定→実効系列長が増える
  - 事前学習済み位置埋め込みは意味を失いうる
  - → 元画像の位置に応じて**2次元補間**
- 解像度調整とパッチ抽出が、手作業で2次元構造の帰納バイアスを入れる**唯一の箇所**

<div class="src">根拠：§3.2</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第3部：実験

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "評価の軸は、データ要件と事前学習コストの2つ" -->
## 実験の全体像

- ResNet・ViT・ハイブリッドの**表現学習能力**を評価
- さまざまなサイズのデータセットで事前学習し、多くのベンチマークで評価
- 事前学習の計算コストを考えるとViTは非常に有利
  - ほとんどの認識ベンチマークで最先端を、より低い事前学習コストで
- 最後に自己教師ありの小実験で将来性を示す

<div class="src">根拠：§4</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "事前学習は1.3M／14M／303M枚の3段階で規模を振る" -->
## 設定：データセット

| 事前学習 | クラス数 | 画像数 |
|---|---|---|
| ImageNet（ILSVRC-2012） | 1k | 1.3M |
| ImageNet-21k（上位集合） | 21k | 14M |
| JFT | 18k | 303M（高解像度） |

- 事前学習データは下流テストセットに対して**重複除去**
- 転移先：ImageNet／ReaL、CIFAR-10/100、Pets、Flowers-102、VTAB（19タスク）
- VTAB：タスクあたり訓練例**1,000件**の低データ転移
  - Natural／Specialized（医療・衛星）／Structured（幾何学的理解）

<div class="src">根拠：§4.1</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "構成はBERT準拠、表記はサイズ／パッチサイズ" -->
## 設定：モデル変種（Table 1）

| モデル | 層数 | 隠れ $D$ | MLP | ヘッド | パラメータ |
|---|---|---|---|---|---|
| ViT-Base | 12 | 768 | 3072 | 12 | 86M |
| ViT-Large | 24 | 1024 | 4096 | 16 | 307M |
| ViT-Huge | 32 | 1280 | 5120 | 16 | 632M |

- Base／LargeはBERTから直接採用、Hugeを追加
- 表記例：**ViT-L/16**＝Large＋16×16パッチ
- 系列長はパッチサイズの2乗に反比例→小パッチほど高コスト

<div class="src">根拠：§4.1、Table 1</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "ベースラインも転移に有利な形へ改良してから比べる" -->
## 設定：ベースラインと訓練

- ベースラインCNN：ResNetのBNを**Group Normalization**へ、標準化畳み込みを採用
  - 転移が改善する改良版を「ResNet (BiT)」と呼ぶ
- ハイブリッド：中間特徴マップをパッチサイズ1「ピクセル」でViTへ
- 訓練：全モデルAdam（$\beta_1=0.9$、$\beta_2=0.999$）、バッチ4096、重み減衰**0.1**
- ファインチューニング：モメンタム付きSGD、バッチ512
- Table 2のImageNet：高解像度（L/16は512、H/14は518）＋Polyak平均0.9999

<div class="src">根拠：§4.1</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "指標はファインチューニング精度が主、few-shotが補助" -->
## 設定：指標

- **ファインチューニング精度**：各データセットでファインチューニング後の性能
- **few-shot精度**：凍結した表現から $\{-1,1\}^{K}$ への写像を正則化最小二乗で解く
  - 閉形式で厳密解が得られる
  - ファインチューニングが高コストな場面の高速評価に使う

<div class="point">「表現の質」と「適応後の性能」を分けて測る設計</div>

<div class="src">根拠：§4.1</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "比較相手は当時の最先端2手法、コストはTPUv3-core-days" -->
## 最先端との比較：相手と物差し

- 対象：最大モデル **ViT-H/14** と **ViT-L/16**
- 比較相手：
  - **BiT**：大規模ResNetの教師あり転移学習
  - **Noisy Student**：ラベルを除いたImageNet＋JFT-300Mで半教師あり学習した大規模EfficientNet
- 当時の最先端：ImageNetはNoisy Student、他はBiT-L
- 全モデルTPUv3で訓練、コストは**TPUv3-core-days**で報告

<div class="src">根拠：§4.2</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "精度で上回り、事前学習コストは桁違いに小さい" -->
## 最先端との比較：結果（Table 2）

|  | ViT-H/14 (JFT) | ViT-L/16 (JFT) | ViT-L/16 (I21k) | BiT-L | Noisy Student |
|---|---|---|---|---|---|
| ImageNet | **88.55** | 87.76 | 85.30 | 87.54 | 88.4/88.5* |
| ImageNet ReaL | **90.72** | 90.54 | 88.62 | 90.54 | 90.55 |
| CIFAR-100 | **94.55** | 93.90 | 93.25 | 93.51 | - |
| VTAB (19) | **77.63** | 76.28 | 72.72 | 76.29 | - |
| TPUv3-core-days | 2.5k | 0.68k | 0.23k | 9.9k | 12.3k |

- 精度は3回のファインチューニングの平均（標準偏差は本文Table 2）
- JFT事前学習ViTはResNetベースラインを全データセットで上回る

<div class="src">根拠：§4.2、Table 2（*はTouvron et al. 2020の88.5%）</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "同じJFTでもViT-L/16がBiT-Lを全タスクで上回る" -->
## 最先端との比較：読み解き

- **ViT-L/16（JFT）**：同じJFT-300M事前学習のBiT-Lを**全タスクで上回り**、計算資源は大幅に少ない（0.68k対9.9k）
- **ViT-H/14**：さらに改善、特に難しいImageNet・CIFAR-100・VTABで顕著
  - それでも事前学習計算は従来最先端より大幅に少ない（2.5k）
- **ViT-L/16（ImageNet-21k）**：公開データでもほとんどのデータセットで良好
  - 標準クラウドTPUv3（8コア）で約30日の規模（0.23k）
- 留保：事前学習効率はスケジュール・最適化・重み減衰にも依存→§4.4で制御比較

<div class="src">根拠：§4.2</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "VTABではNaturalとStructuredで勝ち、Specializedは同程度" -->
## VTABのグループ別分解（Figure 2）

- 比較：BiT、VIVI（ImageNet＋YouTube共訓練ResNet）、S4L（教師あり＋半教師あり）
- **Natural**：ViT-H/14がBiT-R152x4や他手法を上回る
- **Structured**：ViT-H/14が上回る
- **Specialized**：上位2モデルの性能は同程度

<div class="point">低データ転移（1タスク1,000件）でも、大規模事前学習の表現が効く</div>

<div class="src">根拠：§4.2、Figure 2</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "データが小さいうちは大きいモデルほど不利になる" -->
## データ要件①：データセット規模を振る（Figure 3）

- ImageNet→ImageNet-21k→JFT-300Mと事前学習規模を増やす
- 小データでは重み減衰・ドロップアウト・ラベル平滑化を最適化
- 結果（ImageNetへファインチューニング）：
  - **ImageNet事前学習**：ViT-LargeはViT-Baseを下回る
  - **ImageNet-21k**：同程度
  - **JFT-300M**：大きなモデルの利点が初めて完全に見える
- BiT CNNはImageNetではViTを上回るが、大きいデータでは**ViTが追い越す**

<div class="src">根拠：§4.3、Figure 3</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "正則化を揃えると、過学習の差がそのまま見える" -->
## データ要件②：JFTの部分集合（Figure 4）

- JFTのランダム部分集合9M／30M／90Mと全300Mで訓練
- 追加正則化なし、全設定で同じハイパーパラメータ
  - 正則化の効果でなく**モデル固有の性質**を評価
- 早期停止＋最良検証精度、評価はfew-shot線形精度
- ViTは同程度コストのResNetより小データで**過学習**する
  - ViT-B/32はResNet50よりわずかに高速だが9Mではずっと悪く、90M以上で良い
  - ResNet152x2とViT-L/16でも同じ

<div class="src">根拠：§4.3、Figure 4</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "帰納バイアスは小データで有用、大データでは直接学習が勝る" -->
## データ要件：結論

<div class="big">

畳み込みの帰納バイアスは小さいデータセットでは有用だが、<br>大きいデータセットでは**関連パターンを直接学ぶ**ことで十分、むしろ有益。

</div>

- few-shot結果（Figure 4）とVTABの低データ結果（Table 2）は、極低データ転移にも有望
- ViTのfew-shot特性のさらなる分析は今後の方向

<div class="src">根拠：§4.3</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "データがボトルネックでない条件で、性能対コストを比べる" -->
## スケーリング研究：設計（§4.4）

- JFT-300Mからの転移性能で、**事前学習コストに対する性能**を評価
- データサイズが性能のボトルネックにならない設定
- モデル集合：ResNet 7種、ViT 6種、ハイブリッド5種
  - 7エポック事前学習が基本、一部は14エポック
- 結果はFigure 5、モデル別詳細は付録Table 6

<div class="src">根拠：§4.4</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "同じ性能に2〜4倍少ない計算、ハイブリッドの優位は小規模だけ" -->
## スケーリング研究：3つのパターン

- **① ViTがResNetを支配**：同じ性能（5データセット平均）に約**2〜4倍少ない計算量**
- **② ハイブリッドは小さい計算予算でのみViTをわずかに上回る**
  - 大きなモデルでは差が消える
  - 畳み込みの局所処理が全サイズで助けると予想されそうなだけに意外
- **③ ViTは試した範囲で飽和していない**
  - さらなるスケーリング努力を動機づける

<div class="src">根拠：§4.4、Figure 5</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "埋め込みフィルタはパッチ内構造の基底関数に似る" -->
## 内部検査①：埋め込みフィルタ（Figure 7左）

- 第一層は平坦化パッチを低次元空間へ線形射影（式1）
- 学習された埋め込みフィルタの上位主成分を可視化
- 各パッチ内の細かい構造の低次元表現のための、**もっともらしい基底関数**に似る

<div class="point">「画像らしさ」は教えられなくても、第一層の射影に現れる</div>

<div class="src">根拠：§4.5、Figure 7</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "位置埋め込みは2次元位相を自分で学ぶ" -->
## 内部検査②：位置埋め込み（Figure 7中央）

- モデルは画像内の**距離を位置埋め込みの類似度に符号化**することを学ぶ
  - 近いパッチほど位置埋め込みが似る
- **行・列の構造**も現れる：同じ行／列のパッチは似た埋め込み
- 大きなグリッドでは正弦波状の構造が見えることも
- → 手作りの2次元対応埋め込みが改善をもたらさない理由を説明（付録D.4）

<div class="src">根拠：§4.5、Figure 7</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "最下層から大域的に見るヘッドと、局所的に見るヘッドが共存" -->
## 内部検査③：注意距離（Figure 7右・Figure 6）

- 「注意距離」＝注意重みに基づく情報統合の平均距離（CNNの受容野に相当）
- 一部のヘッドは**最下層ですでに画像の大部分**に注意
  - 大域統合の能力が実際に使われている
- 他のヘッドは下層で一貫して**小さい注意距離**
  - ハイブリッドでは目立たず、CNN初期畳み込み層と似た機能の可能性
- 注意距離は**深さとともに増える**
- 大域的には分類に意味的に関連する領域に注意（Figure 6）

<div class="src">根拠：§4.5、Figure 6・7</div>

---

<!-- _header: "第3部：実験" -->
<!-- _footer: "自己教師ありは有望だが、教師あり事前学習には届かない" -->
## 自己教師あり（§4.6）

- NLPの成功はスケーラビリティ＋**大規模自己教師あり事前学習**にも由来
- BERTのマスク言語モデリングを模した**マスクパッチ予測**を予備的に探索
- ViT-B/16：ImageNet **79.9%**
  - ゼロから訓練より **+2%** の有意な改善
  - 教師あり事前学習にはまだ **4%** 届かない
- 対照学習による事前学習の探索は今後の課題

<div class="src">根拠：§4.6</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第4部：限界・総括

---

<!-- _header: "第4部：限界・総括" -->
<!-- _footer: "成り立つ条件と、まだ示されていない範囲を切り分ける" -->
## 限界と留保の整理

- **データ規模が条件**：小データでは帰納バイアスの欠如が不利に働く（§1、§4.3）
  - 大きなモデルの利点はJFT-300M規模で初めて完全に見える
- **効率の主張には留保**：事前学習効率はスケジュール・最適化・重み減衰にも依存（§4.2）
  - 制御比較（§4.4）でもViT優位は保たれた
- **分類以外は未検証**：検出・セグメンテーションへの適用は今後の課題（§5）
- **自己教師ありは途上**：教師あり事前学習との隔たりが大きい（§4.6、§5）
- **弱いタスクも残る**：VTAB平均77.63の内訳にsNORB-Azim 33.2など（Table 9）、ObjectNet top-1 61.7%（付録D.9）

<div class="src">根拠：§1、§4.2〜4.6、§5、付録D.9・D.10</div>

---

<!-- _header: "第4部：限界・総括" -->
<!-- _footer: "残された課題は3点、どれも後の研究の入口になった" -->
## 結論と残された課題（§5）

- 結論：パッチ抽出以外に画像固有の帰納バイアスを入れず、標準Transformerエンコーダで処理する単純でスケーラブルな戦略が、大規模事前学習と組み合わせて驚くほどよく機能する
- 多くの画像分類データセットで最先端に匹敵・凌駕し、事前学習は比較的安価
- 残された課題：
  - ① 検出・セグメンテーションなど他タスクへの適用
  - ② 自己教師あり事前学習のさらなる探索
  - ③ さらなるスケーリング（性能改善の可能性が高い）

<div class="src">根拠：§5</div>

---

<!-- _header: "第4部：限界・総括" -->
<!-- _footer: "5日間で、条件つきの主張を根拠つきで読み切る" -->
## 5日間の読み方

| 日 | 範囲 | 内容 |
|---|---|---|
| Day 1（今日） | 全体 | 全体説明＋全文対訳＋解説スライド |
| Day 2（12-19） | §1・§2 | 問題設定と背景 |
| Day 3（12-20） | §3・付録A | 手法の詳細＋implementation初版 |
| Day 4（12-21） | §4・付録B・C | 実験の深掘り |
| Day 5（12-22） | §5・付録D | 限界・総括＋implementation完成 |

<div class="src">根拠：台帳の5日構成</div>

---

<!-- _header: "第4部：限界・総括" -->
<!-- _footer: "主張は条件つき：規模があれば、素のTransformerで勝てる" -->
## 今日のまとめ

- ViT＝16×16パッチ列＋[class]トークン＋位置埋め込み→標準Transformerエンコーダ（§3.1）
- 帰納バイアスはパッチ抽出と位置補間の2箇所だけ、空間関係はゼロから学習（§3.1・§3.2）
- 小データではResNetに負け、大規模事前学習で逆転する（§1、§4.3）
- ViT-H/14：ImageNet **88.55%**、VTAB **77.63%**、事前学習2.5k TPUv3-core-days（Table 2）
- 同じ性能に約2〜4倍少ない計算、ハイブリッド優位は小規模だけ、飽和なし（§4.4）
- 位置埋め込みは2次元位相を学び、注意は最下層から大域的（§4.5）
- 課題は他タスク適用・自己教師あり・さらなるスケーリング（§5）

<div class="src">根拠：Abstract、§1〜§5</div>
