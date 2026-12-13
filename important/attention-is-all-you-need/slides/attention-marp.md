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

# Attention Is All You Need

## スライドだけで分かる「注意だけ」の翻訳モデル Transformer

- 著者：Ashish Vaswani、Noam Shazeer、Niki Parmar、Jakob Uszkoreit、Llion Jones、Aidan N. Gomez、Łukasz Kaiser、Illia Polosukhin（Google Brain／Google Research／トロント大学）
- 出典：arXiv:1706.03762 **v7**（本デッキの正本）、NeurIPS 2017
- 公式コード：https://github.com/tensorflow/tensor2tensor
- 読み方：本編（全体像→問題→手法→実験）→ 付録（数値早見・理解度チェック）

---

<!-- _footer: "再帰も畳み込みも捨て、注意だけで翻訳する。それが全部" -->
## 1枚結論（TL;DR）

<div class="big">

**再帰も畳み込みも捨て、「注意」だけで翻訳モデルを作る。**

</div>

- Transformer は **注意機構のみ**に基づく系列変換モデル。エンコーダ・デコーダを6層ずつ積む
- 成果：WMT 2014 英独 **28.4 BLEU**、英仏 **41.8 BLEU**。アンサンブルを含む既存の最良結果を上回る
- しかも速い：ベースモデルは 8台の P100 GPU で **12時間**。ビッグモデルでも 3.5 日
- 構文解析にも汎化し、半教師ありで F1 **92.7**。BERT の土台になった論文

<div class="src">根拠：Abstract、§1、§6</div>

---

## このデッキの地図

| 部 | 内容 | スライド |
|---|---|---|
| 全体像 | 論文の主張と読み方 | 3〜4 |
| 問題 | RNN の逐次性という足かせ | 5〜7 |
| 背景 | CNN 系先行研究の限界と自己注意 | 8〜10 |
| 手法 | Transformer の全構成要素 | 11〜23 |
| なぜ自己注意か | 3軸比較と Table 1 | 24〜27 |
| 学習 | データ・最適化・正則化 | 28〜32 |
| 実験 | 翻訳・バリエーション・構文解析 | 33〜38 |
| まとめ | 限界・結論・持ち帰り | 39〜42 |
| 付録 | 全数値の早見表・理解度チェック | 43〜44 |

---

<!-- _header: "全体像" -->
<!-- _footer: "新しい部品の発明ではなく、構成の決断が新規性" -->
## 論文の主張は3行に集約できる

- **提案**：注意機構のみに基づく新しい単純なネットワークアーキテクチャ Transformer。再帰と畳み込みを完全に排する
- **成果**：英独 28.4 BLEU（既存最良を 2 BLEU 以上上回る）、英仏 41.8 BLEU（単一モデル最先端）。学習は 8台の GPU で 3.5 日
- **汎化**：英語の構成素解析にも、大量の訓練データでも限られた訓練データでも成功

<div class="point">自己注意そのものは新しい部品ではない。新しいのは「自己注意だけで変換モデルを作る」という構成の決断。</div>

<div class="src">根拠：Abstract、§2</div>

---

<!-- _class: divider -->

# 第1部：問題

---

<!-- _header: "問題" -->
<!-- _footer: "RNN の問題は精度ではなく、速く学習できないこと" -->
## RNN の限界：逐次計算が並列化を妨げる

- RNN（LSTM・GRU）は系列モデリングの最先端だったが、計算を**位置＝計算時間のステップ**に沿って分解する
- 前の隠れ状態 $h_{t-1}$ と位置 $t$ の入力から $h_t$ を作るため、**訓練例内での並列化ができない**
- 系列が長いほど深刻に。メモリ制約が例をまたいだバッチ処理も制限する
- 因子分解のトリックや条件付き計算で効率は改善したが、**逐次計算という根本的な制約は残る**

<div class="src">根拠：§1</div>

---

<!-- _header: "問題" -->
<!-- _footer: "問いは「注意を主役にしたらどうなるか」" -->
## 注意はすでにあった — ただし RNN の脇役だった

- 注意機構はすでに様々なタスクで「**距離に関わらず依存関係**をモデル化できる」ものとして不可欠な一部になっていた
- ただし、ごく一部の例外を除き、注意は**再帰ネットワークと組み合わせて**使われていた
- つまり当時の常識は「注意＝RNN の補助」。Transformer の問いは、この常識をひっくり返すこと

<div class="big">「注意を RNN の補助としてではなく、主役にしたらどうなるか」</div>

<div class="src">根拠：§1</div>

---

<!-- _class: divider -->

# 第2部：背景

---

<!-- _header: "背景" -->
<!-- _footer: "並列だが、離れた位置ほど結ぶのに手数がかかる" -->
## CNN 系の挑戦：並列だが経路長が伸びる

- 逐次計算を減らす試みは CNN 系にもあった：Extended Neural GPU、ByteNet、ConvS2S
- これらは**すべての入出力位置の隠れ表現を並列に計算**できる
- しかし落とし穴がある。任意の2位置の信号を関連付ける操作数は、**位置間の距離とともに増える**
  - ConvS2S では線形に、ByteNet では対数的に増える
  - → 離れた位置の依存関係を学習するのがより困難に

<div class="point">Transformer では、この操作数が「定数」に減る。ただし平均化による解像度の低下という代償があり、マルチヘッド注意で対抗する（§2）。</div>

<div class="src">根拠：§2</div>

---

<!-- _header: "背景" -->
<!-- _footer: "新しい部品ではなく、新しい構成" -->
## 自己注意の先行利用と「初めて」の意味

- 自己注意（self-attention／intra-attention）は、**単一の系列の異なる位置**を関連付けて系列の表現を計算する仕組み
- 先行利用：読解、抽象的要約、テキスト含意、タスク非依存の文表現の学習などで成功
- 決定的な一文：「我々の知る限り、Transformer は、系列に沿った RNN や畳み込みを用いずに、**自己注意のみに頼って**入力と出力の表現を計算する、初めての変換モデルである」

<div class="src">根拠：§2</div>

---

<!-- _class: divider -->

# 第3部：手法

---

<!-- _header: "手法" -->
<!-- _footer: "エンコーダが読む、デコーダが1語ずつ書く" -->
## 骨格：エンコーダ・デコーダ構造

<div class="flow">
<div class="box">入力系列<br>$(x_1, ..., x_n)$</div>
<div class="arrow">→</div>
<div class="box dark">エンコーダ<br>6層</div>
<div class="arrow">→</div>
<div class="box">連続表現<br>$\mathbf{z}=(z_1, ..., z_n)$</div>
<div class="arrow">→</div>
<div class="box dark">デコーダ<br>6層</div>
<div class="arrow">→</div>
<div class="box">出力系列<br>$(y_1, ..., y_m)$</div>
</div>

- デコーダは出力を**1要素ずつ**生成する。各ステップで自己回帰的（auto-regressive）
- 次を生成する際、それまでに生成された記号を追加の入力として消費する
- 左右の半分が Figure 1 のエンコーダ・デコーダに対応する

<div class="src">根拠：§3、Figure 1</div>

---

<!-- _header: "手法" -->
<!-- _footer: "層の数値は N=6、d_model=512" -->
## エンコーダ・デコーダの層構成

| 項目 | 値 |
|---|---|
| エンコーダの層数 $N$ | 6（同一の層の積み重ね） |
| デコーダの層数 $N$ | 6（同一の層の積み重ね） |
| モデル次元 $d_{\text{model}}$ | 512（すべてのサブ層と埋め込み層の出力次元） |
| エンコーダの各層 | （1）マルチヘッド自己注意、（2）位置ごとのフィードフォワード |
| デコーダの各層 | 上記2つ ＋ （3）エンコーダ出力に対するマルチヘッド注意 |

- 各サブ層の周りは**残差接続＋層正規化**。出力は $\mathrm{LayerNorm}(x+\mathrm{Sublayer}(x))$
- 残差接続を可能にするため、すべてのサブ層の出力次元は 512 に揃えてある

<div class="src">根拠：§3.1</div>

---

<!-- _header: "手法" -->
<!-- _footer: "デコーダは未来を見ない" -->
## デコーダのマスク：未来への情報の流れを防ぐ

- デコーダの自己注意は、**後の位置への注意を防ぐ**ようマスクされる
- マスキングはスケール付き内積注意の内部で、ソフトマックスの入力のうち違法な接続に対応する値を $-\infty$ にすることで実現する
- 出力埋め込みが1位置ずれていることと組み合わさり、位置 $i$ の予測が **$i$ より小さい既知の出力にのみ**依存することが保証される
- これが自己回帰性を守る仕組み

<div class="src">根拠：§3.1、§3.2.3</div>

---

<!-- _header: "手法" -->
<!-- _footer: "出力は値の重み付き和、重みはクエリとキーの適合性" -->
## 注意とは何か：クエリ・キー・値

- 注意関数は、**クエリ**と**キー・値ペアの集合**を出力に写像する
- クエリ・キー・値・出力はすべてベクトル
- 出力は**値の重み付き和**として計算される
- 各値への重みは、クエリと対応するキーとの**適合性関数**で計算される

<div class="point">直感：クエリが「何を探しているか」、キーが「何を持っているか」、値が「渡す中身」。適合性が高いキーほど、その値が大きく重み付けされる。</div>

<div class="src">根拠：§3.2</div>

---

<!-- _header: "手法" -->
<!-- _footer: "1/√d_k が、ソフトマックスの勾配消失を防ぐ" -->
## スケール付き内積注意

<div class="big">$$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}(\frac{QK^{T}}{\sqrt{d_{k}}})V \tag{1}$$</div>

- クエリとキーの次元は $d_k$、値の次元は $d_v$
- クエリとすべてのキーの内積を計算し、$\sqrt{d_k}$ で割り、ソフトマックスで値への重みを得る
- 実際にはクエリの集合を行列 $Q$、キーと値を行列 $K$・$V$ にまとめて一度に計算する
- 加算注意と比べ、内積注意は**高度に最適化された行列積**で実装でき、高速で省メモリ

<div class="src">根拠：§3.2.1</div>

---

<!-- _header: "手法" -->
<!-- _footer: "割る理由は、内積の分散が d_k になるから" -->
## なぜ √d_k で割るのか

- $d_k$ が大きいと、内積は大きさが大きくなり、ソフトマックスを**勾配が極めて小さい領域**へ押しやってしまう
- $d_k$ が小さいとき、加算注意と内積注意は同程度の性能。$d_k$ が大きいと、スケーリングなしの内積注意は加算注意に劣る
- 脚注の説明：$q$ と $k$ の成分が平均 0・分散 1 の独立な確率変数なら、内積 $q\cdot k$ の平均は 0、**分散は $d_k$**
- だから $\frac{1}{\sqrt{d_k}}$ で割って、この効果を打ち消す

<div class="src">根拠：§3.2.1、脚注1</div>

---

<!-- _header: "手法" -->
<!-- _footer: "8つのヘッドが、別々の部分空間を同時に見る" -->
## マルチヘッド注意：8つのヘッドで並列に見る

<div class="big">$$\mathrm{MultiHead}(Q,K,V)=\mathrm{Concat}(\mathrm{head_{1}},...,\mathrm{head_{h}})W^{O}$$</div>

- $d_{\text{model}}$ 次元で1回の注意を行う代わりに、クエリ・キー・値を **$h$ 回、異なる学習された線形射影**で $d_k$・$d_k$・$d_v$ 次元に射影する
- それぞれで注意関数を並列に実行し、出力を連結して再び射影する
- 本研究では $h=8$、各ヘッドで $d_k=d_v=d_{\text{model}}/h=64$
- 各ヘッドの次元が小さいため、全体の計算コストは**完全な次元の単一ヘッド注意と同程度**

<div class="point">マルチヘッド注意により、モデルは異なる表現部分空間における異なる位置の情報に共同で注意を向けられる。単一の注意ヘッドでは、平均化がこれを阻害してしまう（§3.2.2）。</div>

<div class="src">根拠：§3.2.2、Figure 2</div>

---

<!-- _header: "手法" -->
<!-- _footer: "同じマルチヘッド注意を、3つの場所で使う" -->
## 注意の3つの使い方

| 使い方 | クエリの出所 | キー・値の出所 |
|---|---|---|
| エンコーダ・デコーダ注意 | 前のデコーダ層 | エンコーダの出力 |
| エンコーダの自己注意 | 前のエンコーダ層の出力 | 同じく前のエンコーダ層の出力 |
| デコーダの自己注意（マスク付き） | デコーダの当該位置まで | 同じくデコーダの当該位置まで |

- エンコーダ・デコーダ注意により、デコーダのすべての位置が**入力系列のすべての位置**に注意を向けられる
- エンコーダの自己注意では、各位置が前の層のすべての位置に注意を向けられる
- デコーダの自己注意はマスクされ、自己回帰性を保つ

<div class="src">根拠：§3.2.3</div>

---

<!-- _header: "手法" -->
<!-- _footer: "FFN は各位置に同じ変換、層ごとに別パラメータ" -->
## 位置ごとのフィードフォワードネットワーク

<div class="big">$$\mathrm{FFN}(x)=\max(0,xW_{1}+b_{1})W_{2}+b_{2} \tag{2}$$</div>

- 注意サブ層に加え、エンコーダとデコーダの各層が持つ全結合フィードフォワードネットワーク
- **各位置に別々に、同一に**適用される。ReLU 活性化を挟んだ2つの線形変換
- 入力と出力の次元は $d_{\text{model}}=512$、内層の次元は $d_{ff}=2048$
- 位置ごとに同じ線形変換だが、**層ごとにパラメータは異なる**
- 別の見方をすれば、カーネルサイズ 1 の2つの畳み込み

<div class="src">根拠：§3.3</div>

---

<!-- _header: "手法" -->
<!-- _footer: "重みを共有して、パラメータを節約する" -->
## 埋め込みとソフトマックス：重み行列の共有

- 学習された埋め込みで、入力トークンと出力トークンを $d_{\text{model}}$ 次元のベクトルに変換する
- 学習された線形変換とソフトマックスで、デコーダ出力を**次トークンの確率**に変換する
- 2つの埋め込み層と、ソフトマックス前の線形変換の間で、**同じ重み行列を共有**する
- 埋め込み層では、その重みを $\sqrt{d_{\text{model}}}$ 倍する

<div class="src">根拠：§3.4</div>

---

<!-- _header: "手法" -->
<!-- _footer: "位置は sine／cosine で注入する" -->
## 位置エンコーディング：順序を数式で与える

- モデルは再帰も畳み込みも含まないため、系列の順序を利用するには**位置の情報を注入**しなければならない
- エンコーダとデコーダのスタックの底部で、入力埋め込みに「位置エンコーディング」を加える
- 位置エンコーディングは埋め込みと同じ $d_{\text{model}}$ 次元で、両者を加算できる

<div class="big">$$PE_{(pos,2i)}=\sin(pos/10000^{2i/d_{\text{model}}})$$ $$PE_{(pos,2i+1)}=\cos(pos/10000^{2i/d_{\text{model}}})$$</div>

- 波長は $2\pi$ から $10000 \cdot 2\pi$ まで幾何級数的に並ぶ
- 任意の固定されたオフセット $k$ に対して $PE_{pos+k}$ が $PE_{pos}$ の**線形関数**として表せるため、相対位置への注意を学びやすい

<div class="src">根拠：§3.5</div>

---

<!-- _header: "手法" -->
<!-- _footer: "正弦波を選んだ理由は、長い系列への外挿" -->
## 正弦波 vs 学習された位置埋め込み

- 位置エンコーディングには、学習されたものと固定されたものなど多くの選択肢がある
- 学習された位置埋め込みを使った実験も行われ、**ほぼ同一の結果**になった（Table 3 の行 (E)：PPL 4.92、BLEU 25.7。ベースは PPL 4.92、BLEU 25.8）
- それでも正弦波版を選んだ理由：訓練時に出会ったものより**長い系列長へ外挿できる**可能性があるため

<div class="point">性能が同じなら、汎化の可能性が高い方を選ぶ。これも設計の決断のひとつ。</div>

<div class="src">根拠：§3.5、§6.2 Table 3</div>

---

<!-- _class: divider -->

# 第4部：なぜ自己注意か

---

<!-- _header: "なぜ自己注意か" -->
<!-- _footer: "短い経路ほど、長距離依存を学びやすい" -->
## 比較の3つの軸

自己注意層を、再帰層・畳み込み層と比較する。比較の軸は3つ（§4）。

1. **層あたりの総計算複雑性** — 1層の計算にどれだけかかるか
2. **並列化できる計算量** — 逐次操作の最小数で測る。少ないほど並列化しやすい
3. **長距離依存間の経路長** — 信号がネットワークを往復する経路の長さ。**短いほど長距離依存を学習しやすい**

<div class="point">長距離依存の学習は、多くの系列変換タスクにおける鍵となる課題。経路が短いほど、遠くの情報を学びやすい（§4）。</div>

<div class="src">根拠：§4</div>

---

<!-- _header: "なぜ自己注意か" -->
<!-- _footer: "自己注意だけが、逐次操作数も経路長も O(1)" -->
## Table 1：層の種類による比較

| 層の種類 | 層あたりの計算量 | 逐次操作数 | 最大経路長 |
|---|---|---|---|
| 自己注意 | $O(n^{2}\cdot d)$ | $O(1)$ | $O(1)$ |
| 再帰 | $O(n\cdot d^{2})$ | $O(n)$ | $O(n)$ |
| 畳み込み | $O(k\cdot n\cdot d^{2})$ | $O(1)$ | $O(\log_{k}(n))$ |
| 自己注意（制限付き） | $O(r\cdot n\cdot d)$ | $O(1)$ | $O(n/r)$ |

（$n$ は系列長、$d$ は表現次元、$k$ はカーネルサイズ、$r$ は制限付き自己注意における近傍のサイズ。）

- 自己注意は、すべての位置を**定数回の逐次操作**で結ぶ。再帰は $O(n)$ 回の逐次操作が必要
- 畳み込み1層はすべての位置ペアを結べない。連続カーネルで $O(n/k)$ 層、拡張畳み込みで $O(\log_k(n))$ 層が必要

<div class="src">根拠：§4、Table 1</div>

---

<!-- _header: "なぜ自己注意か" -->
<!-- _footer: "2乗コストが、自己注意の代償" -->
## 2乗コストという代償と、制限付き自己注意

- 自己注意が再帰より速いのは、**系列長 $n$ が表現次元 $d$ より小さい場合**。機械翻訳の文表現ではほとんどの場合そうである
- ただし計算量 $O(n^{2}\cdot d)$ は系列長の2乗に比例する。非常に長い系列ではこれが重くなる
- 対策として、自己注意を**近傍サイズ $r$ に制限**する案がある。最大経路長は $O(n/r)$ になる
- 畳み込みとの比較：分離畳み込みでも、$k=n$ の場合の計算量は、自己注意層と位置ごとの FFN の組み合わせと等しい
- 副次的な利点：自己注意は**より解釈可能なモデル**になりうる。注意分布を調べると、個々のヘッドが異なるタスクを学習している（付録 Figure 3〜5）

<div class="src">根拠：§4</div>

---

<!-- _class: divider -->

# 第5部：学習

---

<!-- _header: "学習" -->
<!-- _footer: "英独は450万文ペア、英仏は3600万文" -->
## 学習データとバッチ

| 項目 | 英独 | 英仏 |
|---|---|---|
| データセット | WMT 2014 英独 | WMT 2014 英仏 |
| 規模 | 約450万文ペア | 3,600万文 |
| トークン化 | バイトペア符号化（BPE） | ワードピース |
| 語彙 | 約37,000トークンの共有語彙 | 32,000 のワードピース語彙 |

- 文ペアは、近似的な系列長でまとめてバッチ化する
- 各訓練バッチは、約25,000ソーストークンと約25,000ターゲットトークンを含む文ペアの集合

<div class="src">根拠：§5.1</div>

---

<!-- _header: "学習" -->
<!-- _footer: "ベース12時間、ビッグ3.5日" -->
## ハードウェアと日程

- 8台の **NVIDIA P100 GPU** を搭載した1台のマシンで学習
- ベースモデル：1ステップ約 **0.4秒**、合計 **100,000ステップ（12時間）**
- ビッグモデル：1ステップ **1.0秒**、合計 **300,000ステップ（3.5日）**

<div class="point">§1 の「8台の P100 GPU でわずか 12 時間で新しい最先端に到達」という約束は、ベースモデルの学習時間そのものである。</div>

<div class="src">根拠：§5.2</div>

---

<!-- _header: "学習" -->
<!-- _footer: "4000ステップのウォームアップの後、逆平方根で減衰" -->
## 最適化：Adam と学習率スケジュール

- Adam（$\beta_1=0.9$、$\beta_2=0.98$、$\epsilon=10^{-9}$）を使用
- 学習率は訓練の過程で次の式に従って変化させる

<div class="big">$$lrate=d_{\text{model}}^{-0.5}\cdot\min({step\_num}^{-0.5},{step\_num}\cdot{warmup\_steps}^{-1.5}) \tag{3}$$</div>

- 最初の $warmup\_steps=4000$ ステップで学習率を**線形に増加**させ、その後ステップ数の**逆平方根に比例して減少**させる

<div class="src">根拠：§5.3</div>

---

<!-- _header: "学習" -->
<!-- _footer: "ラベル平滑化はパープレキシティを悪化させるが BLEU を上げる" -->
## 正則化：ドロップアウトとラベル平滑化

訓練中は3種類の正則化を用いる（§5.4）。

- **残差ドロップアウト**：各サブ層の出力にドロップアウトを適用してから、サブ層入力に加えて正規化する。埋め込みと位置エンコーディングの和にも適用する。ベースモデルでは $P_{drop}=0.1$
- **ラベル平滑化**：$\epsilon_{ls}=0.1$ のラベル平滑化を用いる。モデルが「より確信を持たなくなる」ためパープレキシティは悪化するが、**精度と BLEU スコアが改善する**

<div class="src">根拠：§5.4</div>

---

<!-- _class: divider -->

# 第6部：実験

---

<!-- _header: "実験" -->
<!-- _footer: "ベースでも既存のアンサンブルを超え、コストは桁違いに小さい" -->
## 翻訳の結果：Table 2

| Model | BLEU EN-DE | BLEU EN-FR | 学習コスト（FLOPs）EN-DE |
|---|---|---|---|
| GNMT + RL | 24.6 | 39.92 | $2.3\cdot 10^{19}$ |
| ConvS2S | 25.16 | 40.46 | $9.6\cdot 10^{18}$ |
| MoE | 26.03 | 40.56 | $2.0\cdot 10^{19}$ |
| GNMT + RL Ensemble | 26.30 | 41.16 | $1.8\cdot 10^{20}$ |
| ConvS2S Ensemble | 26.36 | 41.29 | $7.7\cdot 10^{19}$ |
| Transformer (base) | **27.3** | 38.1 | $3.3\cdot 10^{18}$ |
| Transformer (big) | **28.4** | **41.8** | $2.3\cdot 10^{19}$ |

- ビッグモデルは英独で 28.4 BLEU。アンサンブルを含む既存の最良モデルを **2.0 BLEU 以上**上回る
- 英仏では 41.8 BLEU で、単一モデルの最先端。先行最先端の **1/4 未満の学習コスト**

<div class="src">根拠：§6.1、Table 2</div>

---

<!-- _header: "実験" -->
<!-- _footer: "速さと精度を両立させたことが、この表の意味" -->
## ベースモデルでもアンサンブルを超える

- 「我々のベースモデルでさえ、既存のすべての公開モデルとアンサンブルを上回っている。しかも、競合モデルの何分の1かの学習コストで」
- 推論の工夫：ビームサイズ 4、長さペナルティ $\alpha=0.6$ のビームサーチ
- ベースモデルは最後の **5チェックポイント**（10分間隔で書き込み）を平均化。ビッグモデルは最後の **20チェックポイント**を平均化
- 推論時の最大出力長は「入力長 + 50」。ただし可能な場合は早期に終了する

<div class="point">精度の記録更新だけでなく、「学習コストの桁違いの小ささ」が同時に示されたことが、この論文の衝撃の半分である。</div>

<div class="src">根拠：§6.1</div>

---

<!-- _header: "実験" -->
<!-- _footer: "大きいモデルほど良く、ドロップアウトは過学習を防ぐ" -->
## モデルバリエーション：Table 3

- ベースモデル：PPL 4.92、BLEU（dev）25.8、パラメータ数 65M
- ビッグモデル：PPL 4.33、BLEU（dev）26.4、パラメータ数 213M

| 変化 | 結果 |
|---|---|
| (A) ヘッド数と $d_k$・$d_v$ を変える | 単一ヘッドは最良より 0.9 BLEU 悪い。ヘッドが多すぎても品質は低下 |
| (B) $d_k$ を小さくする | 品質が低下。適合性の判定は容易ではなく、内積より洗練された適合性関数が有益かもしれない |
| (C)(D) モデルサイズとドロップアウト | 予想通り、大きいモデルほど良い。ドロップアウトは過学習の回避に非常に役立つ |
| (E) 学習された位置埋め込み | 正弦波とほぼ同一（PPL 4.92、BLEU 25.7） |

<div class="src">根拠：§6.2、Table 3</div>

---

<!-- _header: "実験" -->
<!-- _footer: "タスク固有のチューニングなしに、構文解析でも最先端級" -->
## 構文解析への汎化：Table 4

- Transformer が他のタスクに汎化するかを、英語構成素解析で評価
- このタスクの課題：出力は強い構造的制約を受け、**入力より大幅に長い**。RNN 系列変換モデルは小さいデータで最先端に届かなかった
- 4層の Transformer（$d_{model}=1024$）を、Penn Treebank の WSJ（約40K訓練文）で学習。半教師あり設定では約1,700万文も使用
- ビームサイズ 21、$\alpha=0.3$。推論時の最大出力長は「入力長 + 300」

| 設定 | WSJ 23 F1 |
|---|---|
| Transformer（4層、WSJ のみ） | 91.3 |
| Transformer（4層、半教師あり） | **92.7** |
| Recurrent Neural Network Grammar | 93.3 |
| BerkeleyParser ほか既存モデル | 88.3〜92.1 |

<div class="src">根拠：§6.3、Table 4</div>

---

<!-- _header: "実験" -->
<!-- _footer: "見出しの数字は 41.8。41.0 は原論文内の表記ゆれとして記録する" -->
## 数値の注意点：41.0 vs 41.8

- Abstract と Table 2 では、ビッグモデルの英仏 BLEU は **41.8**
- しかし §6.1 の本文では「我々のビッグモデルは BLEU スコア **41.0** を達成する」と述べられている
- 本文によれば、英仏のビッグモデルはドロップアウト率 $P_{drop}=0.1$（0.3 ではなく）を使用
- これは**原論文自体の表記ゆれ**であり、どちらも改変せずに転記している
- 本デッキでは見出しの数字として Abstract・Table 2 の 41.8 を採用する

<div class="point">数値の食い違いは「間違い探し」ではなく、論文を原文で読むからこそ気づける点である。Day 4 の実験の深掘りと Day 5 の総括で確認済み。</div>

<div class="src">根拠：Abstract、§6.1、Table 2</div>

---

<!-- _class: divider -->

# 第7部：まとめ

---

<!-- _header: "まとめ" -->
<!-- _footer: "残された課題は、2乗コストと逐次生成" -->
## 限界：何が残されたか

- **系列長の2乗コスト**：自己注意の計算量は $O(n^{2}\cdot d)$。非常に長い系列では重くなる。制限付き自己注意（近傍サイズ $r$）が今後の課題として挙げられている
- **デコーダの逐次生成**：エンコーダは並列化できても、デコーダの生成は1語ずつで逐次的。「生成をより逐次的でなくすること」も今後の研究目標とされている
- **解釈可能性の途中**：注意分布の観察では、個々のヘッドが異なるタスクを学習していることが示唆されるが、体系的な分析は付録の可視化（Figure 3〜5）にとどまる

<div class="src">根拠：§4、§7、付録 Attention Visualizations</div>

---

<!-- _header: "まとめ" -->
<!-- _footer: "Transformer は、注意だけの初めての系列変換モデル" -->
## 結論：Transformer が変えたもの

- Transformer は、**注意のみに基づく初めての系列変換モデル**。エンコーダ・デコーダで最も一般的に使われる再帰層を、マルチヘッド自己注意で置き換えた
- 翻訳タスクでは、再帰層や畳み込み層に基づくアーキテクチャより**大幅に速く学習**できる
- WMT 2014 英独・英仏翻訳の両方で新しい最先端を達成。英独では既存のアンサンブルすべてをも上回る
- 今後の展望：テキスト以外の入出力モダリティへの拡張、局所的・制限付き注意機構の調査、生成の逐次性の緩和

<div class="src">根拠：§7</div>

---

<!-- _header: "まとめ" -->
<!-- _footer: "" -->
## まとめ：持ち帰り3点

<div class="big">注意だけで、速く、正確に。</div>

- <span class="num">1</span> **構成の決断が新規性**：新しい部品ではなく、自己注意だけを構成要素に据えた。エンコーダ・デコーダ各6層、$d_{\text{model}}=512$
- <span class="num">2</span> **並列化と長距離依存を同時に解決**：逐次操作数 $O(1)$・最大経路長 $O(1)$。代償は $O(n^{2}\cdot d)$ の計算量
- <span class="num">3</span> **速さと精度の両立**：英独 28.4・英仏 41.8 BLEU。ベースモデルは 12 時間で学習でき、構文解析にも汎化する

次に議論したい問い：自己注意の2乗コストをどう克服するか。デコーダの逐次生成をどう速くするか。

---

<!-- _header: "付録" -->
<!-- _footer: "" -->
## 付録：全数値の早見表

| 項目 | 数値 |
|---|---|
| 層数 $N$／モデル次元 $d_{\text{model}}$ | 6／512 |
| ヘッド数 $h$／$d_k$・$d_v$ | 8／64・64 |
| FFN 内層次元 $d_{ff}$ | 2048 |
| 英独データ／英仏データ | 約450万文ペア／3,600万文 |
| バッチ | 約25,000＋25,000トークン |
| ベース学習時間／ビッグ学習時間 | 12時間（100,000ステップ）／3.5日（300,000ステップ） |
| Adam | $\beta_1=0.9$、$\beta_2=0.98$、$\epsilon=10^{-9}$、ウォームアップ 4000 |
| ドロップアウト／ラベル平滑化 | $P_{drop}=0.1$／$\epsilon_{ls}=0.1$ |
| 英独 BLEU（base／big） | 27.3／28.4 |
| 英仏 BLEU（base／big） | 38.1／41.8（§6.1 本文では 41.0 との表記ゆれあり） |
| ベース学習コスト／ビッグ学習コスト | $3.3\cdot 10^{18}$／$2.3\cdot 10^{19}$ FLOPs |
| 構文解析 F1（WSJ のみ／半教師あり） | 91.3／92.7 |

<div class="src">根拠：Abstract、§3、§5、§6</div>

---

<!-- _header: "付録" -->
<!-- _footer: "" -->
## 付録：理解度チェック

**Q1.** エンコーダの構成として、§3.1 の記述と一致するものはどれか。
(a) $N=6$ の同一の層の積み重ねで、各層はマルチヘッド自己注意と位置ごとのフィードフォワードの2つのサブ層を持ち、残差接続と層正規化で包まれる (b) $N=12$ の層で、畳み込みと自己注意を交互に持つ (c) 各層は自己注意だけを持つ (d) エンコーダは1層だけ

**Q2.** スケール付き内積注意で内積を $\sqrt{d_k}$ で割る理由はどれか。
(a) 計算量を減らすため (b) $d_k$ が大きいと内積が大きくなり、ソフトマックスが勾配の極めて小さい領域に入ってしまうため (c) クエリとキーの次元を揃えるため (d) 注意の重みをスパースにするため

**Q3.** マルチヘッド注意の設定として、§3.2.2 の記述と一致するものはどれか。
(a) $h=8$、$d_k=d_v=64$。全体の計算コストは単一ヘッド注意と同程度 (b) $h=16$、$d_k=d_v=512$ (c) $h=1$ で単一の注意関数 (d) $h=8$ だが各ヘッドは同じ射影行列を共有する

**解答：Q1 (a)／Q2 (b)／Q3 (a)** — 解説は Day 1 の解説文「理解度チェック」を参照。

<div class="src">根拠：§3.1、§3.2.1、§3.2.2</div>
