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

# Mamba

## スライドだけで分かる「選択する」状態空間モデル

- 著者：Albert Gu、Tri Dao
- 出典：arXiv:2312.00752 **v2**（本デッキの正本）
- 公式コード：https://github.com/state-spaces/mamba
- 読み方：全体像 → 問題 → SSMの基礎 → 手法 → 実験 → 限界・総括

---

<!-- _header: "全体像" -->
<!-- _footer: "注意なしで、線形時間に、Transformer級の品質を出す" -->
## 1枚結論（TL;DR）

<div class="big">

**SSMのパラメータを入力依存にし、<br>重要な情報を選んで覚える。**

</div>

- 従来SSMの弱点は<span class="red">内容に基づく選択</span>ができないこと
- $\Delta,\boldsymbol{B},\boldsymbol{C}$ を入力の関数にする（選択機構）
- 代償の計算コストは selective scan で線形時間に抑える
- 推論スループット **5倍**、100万長でも性能向上

<div class="src">根拠：Abstract、§1</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "品質と線形コストの両立が、この論文の問い" -->
## 構図：2つのモデルの弱点を埋める

<div class="cols">
<div class="col">

### Transformer

- 品質が高い
- 系列長に対して**2乗コスト**
- 有限ウィンドウの外は扱えない

</div>
<div class="col">

### 従来SSM（S4）

- 系列長に**線形コスト**
- 音声・視覚では強い
- テキスト等の**離散データで弱い**

</div>
</div>

<div class="point">Mambaの問い：注意なしで、Transformer級の品質を線形コストで出せるか</div>

<div class="src">根拠：Abstract、§1</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "提案は3要素：選択機構・ハードウェア対応・単純なブロック" -->
## 提案の3要素

<div class="lane"><div class="tag">①選択</div><div class="box"><span class="num">1</span>選択機構<br>Δ・B・C を入力依存に</div><div class="arrow">→</div><div class="box">無関係な情報を捨て<br>関連情報を無期限に記憶</div></div>
<div class="lane"><div class="tag">②計算</div><div class="box"><span class="num">2</span>ハードウェア対応アルゴリズム<br>畳み込みでなくスキャンで再帰計算</div><div class="arrow">→</div><div class="box">状態を実体化せず<br>A100で最大3倍高速</div></div>
<div class="lane"><div class="tag">③構成</div><div class="box dark"><span class="num">3</span>Mambaブロック<br>H3＋MLPを単一ブロックに統合</div><div class="arrow">→</div><div class="box">注意もMLPもない<br>単純で均一な構成</div></div>

<div class="src">根拠：§1</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "高品質・高速・長文脈の3点が背骨としての主張" -->
## 背骨（backbone）としての3つの性質

- **(i) 高品質**：選択性により言語・ゲノミクスなど密度の高いモダリティで強い
- **(ii) 高速な訓練と推論**：訓練は系列長に線形、推論は過去のキャッシュ不要で1ステップ定数時間
- **(iii) 長い文脈**：品質と効率の両立で、実データで系列長 **1M** まで性能向上

<div class="point">推論でKVキャッシュを持たないことが、スループット5倍の源泉</div>

<div class="src">根拠：§1、Abstract</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第1部：問題

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "自己注意の強さそのものが、2乗コストを生む" -->
## Transformer支配と、その代償

- 基盤モデルの背骨はほぼ単一：**Transformerと注意層**
- 自己注意の効能：文脈ウィンドウ内に情報を密にルーティングできる
- 代償①：有限ウィンドウの**外**をモデル化できない
- 代償②：ウィンドウ長に対する**2乗スケーリング**

<div class="point">効率的な注意の変種は、注意を有効にする性質を犠牲にしがちで、規模・ドメイン横断で有効と示されたものはなかった</div>

<div class="src">根拠：§1</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "SSMは線形で長距離に強いが、離散データで品質が足りない" -->
## SSMという候補と、その弱点

- 構造化SSMはRNNとCNNの組み合わせと解釈できる
- 再帰としても畳み込みとしても効率的に計算でき、**線形〜ほぼ線形**にスケール
- 長距離依存の原理的な仕組みを持ち、Long Range Arenaを支配
- 音声・視覚など連続信号では成功
- しかしテキストなど**離散的で情報密度の高いデータ**では有効でなかった

<div class="src">根拠：§1</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "弱点の鍵は、内容に基づく推論ができないこと" -->
## 診断：内容に基づく選択ができない

<div class="big">

**特定の入力に集中したり、<br>無視したりする能力がない**

</div>

- 従来SSMは入力によらず同じ振る舞い（時不変）
- 重要なトークンも不要なトークンも、同じ仕方で状態に入る
- だから離散データで品質が出ない、というのが著者らの診断

<div class="src">根拠：Abstract、§1</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第2部：SSMの基礎

---

<!-- _header: "第2部：SSMの基礎" -->
<!-- _footer: "SSMは潜在状態 h を通じて入力を出力へ写す" -->
## 状態空間モデルの定義

1次元系列 $x(t)$ を、潜在状態 $h(t)\in\mathbb{R}^{N}$ を通じて $y(t)$ へ写す連続システム：

$$h'(t)=\boldsymbol{A}h(t)+\boldsymbol{B}x(t) \tag{1a}$$
$$y(t)=\boldsymbol{C}h(t) \tag{1b}$$

- S4モデルは4パラメータ $(\Delta,\boldsymbol{A},\boldsymbol{B},\boldsymbol{C})$ で定義される
- $\boldsymbol{A}$：状態の遷移、$\boldsymbol{B}$：入力の書き込み、$\boldsymbol{C}$：状態からの読み出し

<div class="src">根拠：§2</div>

---

<!-- _header: "第2部：SSMの基礎" -->
<!-- _footer: "Δは連続システムの刻み幅。後で入力依存になる" -->
## 第1段階：離散化

「連続パラメータ」$(\Delta,\boldsymbol{A},\boldsymbol{B})$ を「離散パラメータ」$(\overline{\boldsymbol{A}},\overline{\boldsymbol{B}})$ へ変換する。

ゼロ次ホールド（ZOH）：

$$\overline{\boldsymbol{A}}=\exp(\Delta\boldsymbol{A})\qquad\overline{\boldsymbol{B}}=(\Delta\boldsymbol{A})^{-1}(\exp(\Delta\boldsymbol{A})-\boldsymbol{I})\cdot\Delta\boldsymbol{B} \tag{4}$$

- $\Delta$ は刻み幅のような量
- 離散化は解像度不変性など連続時間系の性質も与える

<div class="src">根拠：§2</div>

---

<!-- _header: "第2部：SSMの基礎" -->
<!-- _footer: "訓練は畳み込みで並列に、推論は再帰で定数メモリに" -->
## 第2段階：2つの計算方法

<div class="cols">
<div class="col">

### 再帰モード

$$h_t=\overline{\boldsymbol{A}}h_{t-1}+\overline{\boldsymbol{B}}x_t$$
$$y_t=\boldsymbol{C}h_t$$

自己回帰推論に使う

</div>
<div class="col">

### 畳み込みモード

$$\overline{\boldsymbol{K}}=(\boldsymbol{C}\overline{\boldsymbol{B}},\boldsymbol{C}\overline{\boldsymbol{A}}\overline{\boldsymbol{B}},\dots)$$
$$y=x\ast\overline{\boldsymbol{K}}$$

並列な訓練に使う

</div>
</div>

<div class="point">この二面性がSSMの魅力。ただし両立には「時不変」が要る</div>

<div class="src">根拠：§2</div>

---

<!-- _header: "第2部：SSMの基礎" -->
<!-- _footer: "LTIが効率の源泉であり、同時に限界の源泉" -->
## 線形時不変性（LTI）

- $(\Delta,\boldsymbol{A},\boldsymbol{B},\boldsymbol{C})$ がすべての時間ステップで**固定**
- これが再帰⇔畳み込みの等価性を支える
- 従来の構造化SSMはすべてLTIだった（効率の制約のため）

<div class="big">

**核心の洞察：LTIには根本的な限界がある。<br>効率を保ちながらLTIを外すのが本論文**

</div>

<div class="src">根拠：§2</div>

---

<!-- _header: "第2部：SSMの基礎" -->
<!-- _footer: "状態の大きさ O(BLDN) が効率ボトルネックの根源" -->
## 構造と次元

- 効率計算には $\boldsymbol{A}$ に構造が要る。最も一般的なのは**対角構造**（本論文も採用）
- 入力：バッチ $B$、長さ $L$、$D$ チャネル。SSMは各チャネルに独立に適用
- 隠れ状態全体は入力あたり $DN$ 次元
- 系列長にわたる計算は $O(BLDN)$ の時間とメモリ

<div class="point">状態を実体化すると入力・出力の N 倍（N≈10〜100）になる</div>

<div class="src">根拠：§2、§3.3.1</div>

---

<!-- _header: "第2部：SSMの基礎" -->
<!-- _footer: "H3・Hyena・RetNetが後のベースラインになる" -->
## SSMアーキテクチャの系譜

| モデル | 位置づけ |
|---|---|
| 線形注意 | 退化した線形SSMと見なせる |
| H3 | SSMを2つのゲート接続で挟んだ構成 |
| Hyena | H3構成でS4をMLPパラメータ化の大域畳み込みに置換 |
| RetNet | 追加ゲート＋より単純なSSM |

<div class="src">根拠：§2</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第3部：手法

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "注意は圧縮しない。再帰は圧縮するが、選び方が問題" -->
## 動機：圧縮としての選択

- 系列モデリングの根本問題は、文脈を小さい状態へ**圧縮**すること
- 注意：圧縮しない（KVキャッシュで全体保持）→ 高品質だが推論が非効率
- 再帰：有限状態へ圧縮 → 効率的だが、圧縮が内容に依存しないと重要情報を残せない

<div class="big">

**だから「何を残し、何を捨てるか」を<br>内容で決める必要がある**

</div>

<div class="src">根拠：§3.1</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "間隔がランダムになると、時不変モデルは解けなくなる" -->
## 合成タスクで見る選択の必要性

<div class="cols">
<div class="col">

### 選択的コピー

- 通常コピー：間隔一定 → 時不変モデルで容易
- 選択的コピー：間隔が**ランダム**
- 内容で記憶／無視を決める時変モデルが必要

</div>
<div class="col">

### 帰納ヘッド

- 連想想起の例。LLMの鍵となる能力
- 「Harry Potter」を見た後、再び「Harry」で「Potter」を予測
- 文脈に基づく検索が必要

</div>
</div>

<div class="src">根拠：§3.1 Figure 2、§4.1.2</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "変更は一点：Δ・B・Cを入力の関数にする" -->
## 選択機構：S4からS6へ

| パラメータ | S4（従来） | S6（選択的） |
|---|---|---|
| $\boldsymbol{A}$ | (D,N) パラメータ | (D,N) パラメータ |
| $\boldsymbol{B}$ | (D,N) パラメータ | (B,L,N) $\leftarrow s_B(x)$ |
| $\boldsymbol{C}$ | (D,N) パラメータ | (B,L,N) $\leftarrow s_C(x)$ |
| $\Delta$ | (D) | (B,L,D) $\leftarrow\tau_\Delta($パラメータ$+s_\Delta(x))$ |
| 計算 | 時不変：再帰／畳み込み | 時変：再帰（スキャン）のみ |

<div class="src">根拠：§3.2 Algorithm 1・2</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "パラメータ化は単純な線形射影とsoftplus" -->
## パラメータ化の具体形

- $s_B(x)=\mathsf{Linear}_N(x)$
- $s_C(x)=\mathsf{Linear}_N(x)$
- $s_\Delta(x)=\mathsf{Broadcast}_D(\mathsf{Linear}_1(x))$
- $\tau_\Delta=\mathsf{softplus}$

<div class="point">Δ と τΔ の選択は、RNNのゲーティング機構との接続による（§3.5）</div>

<div class="src">根拠：§3.2</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "Δが大きいトークンは強く書き込まれ、小さいと無視される" -->
## 直観：トークンごとの「注目と忘却」

- $\Delta$ **大**：現在の入力に集中し、状態へ強く書き込む
- $\Delta$ **小**：入力をほぼ無視し、過去の文脈を保持
- $\boldsymbol{B}$：入力を状態へどう書き込むかをトークンごとに変える
- $\boldsymbol{C}$：状態からどう読み出すかをトークンごとに変える
- $\boldsymbol{A}$ 自体は固定だが $\overline{\boldsymbol{A}}=\exp(\Delta\boldsymbol{A})$ が入力依存になり、忘却の速さも変わる

<div class="src">根拠：§3.2、§3.5.2</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "選択性を得る代償は、畳み込みによる高速訓練の喪失" -->
## 代償：畳み込みとの等価性が失われる

- パラメータが長さ次元 $L$ を持ち、モデルは**時変**になる
- 畳み込み（3）への変換ができなくなる
- 素朴な再帰は状態 (B,L,D,N) の実体化を要し、メモリが $N$ 倍

<div class="big">

**この代償をどう払うかが、<br>次の selective scan の課題**

</div>

<div class="src">根拠：§3.2、§3.3.1</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "状態はSRAMの中でのみ実体化し、HBMへは出さない" -->
## Selective Scan：3つの古典技法

<div class="lane"><div class="tag">融合</div><div class="box"><span class="num">1</span>カーネル融合<br>パラメータをHBM→SRAMへ直接読み込み</div><div class="arrow">→</div><div class="box">離散化と再帰をSRAM内で実行<br>出力 (B,L,D) だけ書き戻す</div></div>
<div class="lane"><div class="tag">並列</div><div class="box"><span class="num">2</span>並列スキャン<br>逐次再帰を並列化</div><div class="arrow">→</div><div class="box">作業効率の良い<br>scanアルゴリズム</div></div>
<div class="lane"><div class="tag">再計算</div><div class="box dark"><span class="num">3</span>再計算<br>中間状態を保存しない</div><div class="arrow">→</div><div class="box">逆伝播時にSRAMで再計算<br>メモリはFlashAttention並み</div></div>

<div class="src">根拠：§3.3.2、付録D</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "長い系列では再帰の方がFLOPsも少なくなりうる" -->
## 計算量の見方

- 素朴な再帰：$O(BLDN)$ FLOPs（定数係数が小さい）
- 畳み込み：$O(BLD\log(L))$ FLOPs
- 長い系列で $N$ が大きすぎなければ、再帰の方が実際にFLOPsが少ない場合がある
- 課題は逐次性とメモリ使用量の2つで、selective scanが両方に対処

<div class="src">根拠：§3.3.2</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "H3とMLPを統合した単一ブロックを均一に積む" -->
## Mambaブロック

- H3ブロック＋MLPブロックを**単一ブロックに統合**し均一に積み重ねる
- モデル次元 $D$ を拡張係数 $E$ で拡張。パラメータの大部分（$3ED^2$）は線形射影
- 実験では常に $E=2$、2段でTransformerの $12D^2$ パラメータに合わせる
- 活性化は **SiLU / Swish**（ゲート付きMLPがSwiGLUになることに動機づけ）
- 任意の正規化層（LayerNorm）を追加

<div class="point">H3比：最初の乗算ゲート→活性化関数。MLP比：主分岐にSSMを追加</div>

<div class="src">根拠：§3.4 Figure 3</div>

---

<!-- _header: "第3部：手法" -->
<!-- _footer: "RNNのゲーティングは、選択機構の一例である" -->
## 選択機構の性質

- **RNNの古典的ゲーティング**は、SSMに対する選択機構の一例（§3.5.1）
- $\Delta$ の解釈：大きい＝現在に集中、小さい＝過去を保持（§3.5.2）
- 実数値と複素数値のパラメータ化にトレードオフがある（§3.6）
- 音声実験だけが複素数値に切り替えた唯一の実験（§4.4）

<div class="src">根拠：§3.5、§3.6</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第4部：実験

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "合成・言語・DNA・音声・速度・アブレーションの順に検証" -->
## 実験の地図

| 節 | 内容 |
|---|---|
| §4.1 | 合成タスク（選択的コピー、帰納ヘッド） |
| §4.2 | 言語モデリング（スケーリング則、下流評価） |
| §4.3 | DNAモデリング |
| §4.4 | 音声モデリングと生成 |
| §4.5 | 速度とメモリ |
| §4.6 | アブレーション |

<div class="src">根拠：§4</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "ゲーティングだけでは足りず、選択機構が課題を解く" -->
## 合成タスク①：選択的コピー

| 構成 | 精度 |
|---|---|
| ゲートなし＋S4 | 18.3 |
| ゲートなし＋S6 | 97.0 |
| H3＋S4 | 57.0 |
| H3＋S6 | 99.7 |
| Mamba構成＋S4 | 56.4 |
| **Mamba（S6）** | **99.8** |

<div class="src">根拠：§4.1.1 Figure 4</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "訓練長256から100万長まで、4000倍の外挿に成功" -->
## 合成タスク②：帰納ヘッド

- 系列長 **256** で訓練した2層モデル
- **100万長**の系列まで完全に汎化（訓練時の **4000倍**）
- 他のどの手法も **2倍** を超えない
- 注意モデルはメモリ制限で $2^{14}=16384$ までしかテストできず

<div class="point">関連トークンを選択的に覚え、間を無視できることが外挿を可能にする</div>

<div class="src">根拠：§4.1.2 Figure 5</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "Transformer++に匹敵する初めての注意なしモデル" -->
## 言語①：スケーリング則

- Pileデータセット、GPT-3仕様に合わせたモデルサイズ
- 約125M〜約1.3Bパラメータ、Chinchillaプロトコル
- 比較相手は標準Transformerと、PaLM・LLaMA系の強いレシピ **Transformer++**
- MambaはTransformer++に匹敵する**初めての注意なしモデル**
- 特に系列長が長くなるほど傾向が強い

<div class="src">根拠：§4.2.1 Figure 6</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "各サイズで同クラス最良、2倍サイズに匹敵" -->
## 言語②：ゼロショット下流評価（Table 1）

| モデル | 平均スコア |
|---|---|
| Mamba-130M | 44.7 |
| Mamba-370M | 50.0 |
| Mamba-790M | 57.1 |
| Mamba-1.4B | 59.7 |
| Mamba-2.8B | 63.3（Pile ppl 6.22） |

- 各サイズで全評価が同クラス最良、一般に2倍サイズに匹敵
- Pythia・RWKVは同じトークナイザ・データ・訓練長（300Bトークン）

<div class="src">根拠：§4.2.2 Table 1</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "常識推論でPythia-7Bすら上回る、という要約" -->
## 言語③：3B規模の要約

- Mamba-3Bの品質は**2倍サイズのTransformerに匹敵**（Abstract）
- 常識推論の平均でPythia-3Bより **4ポイント**高く、Pythia-7Bも上回る（§1）
- 生成スループットは同程度サイズのTransformerの **5倍**（§1）
- 線形時間モデルでTransformer級の品質を本当に達成した最初、と主張

<div class="src">根拠：Abstract、§1、§4.2</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "DNAでは3〜4倍少ないパラメータで匹敵し、1M文脈まで改善" -->
## DNAモデリング

- HG38（ヒトゲノム、訓練分割で約45億トークン）で事前訓練
- サイズのスケーリング：約40Mで **3〜4倍少ないパラメータ**でTransformer++・HyenaDNAに匹敵
- 文脈長のスケーリング：$1024$ から $1048576$ まで、Mambaは改善し続ける
- HyenaDNAは系列長とともに**悪化**（LTIは情報を選択的に無視できない）
- 下流：DNAの99%を共有する類人猿5種の分類

<div class="src">根拠：§4.3 Figure 7・8</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "音声でも長文脈で差が広がり、生成FIDは半分以下" -->
## 音声モデリングと生成

- YouTubeMix（4時間ソロピアノ、16000 Hz）で自己回帰事前訓練
- 系列長 $8192$ から約 $10^6$ まで、Mambaが終始良く長いほど差が広がる
- SC09生成：小さいMambaが大きいGAN・拡散モデルを上回る

| モデル | FID（低いほど良い） |
|---|---|
| SaShiMi 5.8M | 1.99 |
| Mamba 6.1M | 0.94 |
| Mamba 24.3M | 0.67 |

<div class="src">根拠：§4.4 Figure 9〜11</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "スキャン最大20〜40倍、推論スループット4〜5倍" -->
## 速度とメモリ

- 効率的スキャン（$N=16$）：系列長2K超でFlashAttention-2より速い
- PyTorch標準スキャンより最大 **20〜40倍**高速
- 推論スループットは同程度サイズのTransformerの **4〜5倍**
- KVキャッシュがないため、はるかに大きいバッチを使える
- 未訓練Mamba-6.9Bが、5倍小さいTransformer-1.3Bより高スループット

<div class="src">根拠：§4.5 Figure 12</div>

---

<!-- _header: "第4部：実験" -->
<!-- _footer: "選択性がパープレキシティを約10.9から8.7へ下げる" -->
## アブレーション（約350M、言語）

- LTI SSM同士の性能は非常に似ている（約10.24〜10.75）
- S6に置換すると大幅改善：H3+S6で **8.95**、Mambaで **8.69**
- 選択的 $\Delta$ のみ 9.81／選択なし 10.93／すべて選択的 **8.71**
- 状態次元 $N$：1→16で 9.73→8.71（$\boldsymbol{B},\boldsymbol{C}$ 選択的な場合のみ）
- パラメータ増は約1%で、1.0超のパープレキシティ改善

<div class="src">根拠：§4.6 Table 2</div>

---

<!-- _class: divider -->
<!-- _paginate: false -->

# 第5部：限界・総括

---

<!-- _header: "第5部：限界・総括" -->
<!-- _footer: "選択性は離散データに効くが、連続データでは逆効果も" -->
## 限界①：連続・離散トレードオフ

- SSMはもともと連続システムの離散化で、音声・動画など連続時間データへの強い帰納バイアスを持つ
- 選択機構はテキスト・DNAなど離散モダリティの弱点を克服
- しかし逆に、LTI SSMが得意なデータでの性能を**妨げる場合**がある
- 音声波形のアブレーションでこのトレードオフを詳しく検討

<div class="big">

**「No Free Lunch」：万能の改善ではない**

</div>

<div class="src">根拠：§5</div>

---

<!-- _header: "第5部：限界・総括" -->
<!-- _footer: "下流の使い勝手と大規模スケーリングは未検証" -->
## 限界②③：affordanceとスケーリング

- **下流affordance**：ファインチューニング、プロンプティング、文脈内学習、指示チューニング、RLHF、量子化など、Transformer基盤モデルの豊かなエコシステムと同等の性質があるか未検証
- **スケーリング**：評価は小さいモデルサイズに限られ、Llamaや7B規模以上で評価されたRWKV・RetNetの閾値以下
- より大きいサイズでも有利かは未評価。工学的な調整も今後の課題
- 訓練メモリは最適化Transformerに匹敵する水準でわずかに多い実測（125M・バッチ32で38.2GB対34.5GB、付録E.5）。高速はスループット側の主張

<div class="src">根拠：§5</div>

---

<!-- _header: "第5部：限界・総括" -->
<!-- _footer: "線形スケーリングと文脈依存推論の両立が結論" -->
## 結論

<div class="big">

**選択機構により、線形にスケールしながら<br>文脈依存の推論ができる**

</div>

- 注意なしの単純な構成で、多様なドメインで最先端
- 強いTransformerに匹敵するか上回る
- ゲノミクス・音声・動画など長文脈モダリティへの応用に期待
- Mambaは汎用系列モデルの背骨の**強い候補**

<div class="src">根拠：§6</div>

---

<!-- _header: "第5部：限界・総括" -->
<!-- _footer: "Attentionの代償への応答として読むと、位置づけが鮮明になる" -->
## Attentionとの対比で総括

| 観点 | Transformer | Mamba |
|---|---|---|
| 文脈の保持 | 圧縮しない（KVキャッシュ） | 有限状態へ選択的に圧縮 |
| 系列長コスト | 2乗 | 線形 |
| 推論 | キャッシュが伸びる | 1ステップ定数時間 |
| 選択の仕方 | 注意の重み | $\Delta,\boldsymbol{B},\boldsymbol{C}$ の入力依存化 |
| 弱点 | 長文脈の効率 | 大規模・下流affordance未検証 |

<div class="src">根拠：§1、§3.1、§5（対比は本デッキの整理）</div>

---

<!-- _header: "付録" -->
<!-- _footer: "数値はすべて原文の表・図キャプションと照合済み" -->
## 数値早見表

| 項目 | 値 | 根拠 |
|---|---|---|
| 推論スループット | Transformerの5倍 | Abstract |
| 長文脈 | 実データで1Mまで改善 | §1 |
| 選択的コピー | 99.8 | §4.1.1 |
| 帰納ヘッド外挿 | 256→100万長（4000倍） | §4.1.2 |
| Mamba-2.8B平均 | 63.3（Pile ppl 6.22） | Table 1 |
| SC09 FID | 0.94（6.1M） | §4.4.2 |
| スキャン高速化 | 最大20〜40倍 | §4.5 |
| アブレーション | 10.93→8.71 | §4.6.2 |

---

<!-- _header: "付録" -->
<!-- _footer: "5日間で深掘りし、最終日までにデッキへ反映する" -->
## 5日間の読み方と理解度チェック

| 日 | 範囲 |
|---|---|
| Day 1 | 全体説明＋全文対訳＋本スライド |
| Day 2 | §1・§2 問題設定と背景 |
| Day 3 | §3 手法の詳細＋implementation.md初版 |
| Day 4 | §4 実験の深掘り |
| Day 5 | §5・§6・付録 限界・総括＋implementation.md完成 |

理解度チェック3問は Day 1 解説（days/day1-overview.md）の末尾にあります。

<div class="src">根拠：台帳の5日構成</div>
