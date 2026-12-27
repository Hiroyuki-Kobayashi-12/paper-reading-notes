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

# SWE-Pruner

## スライドだけで分かる「文脈を目標に合わせて間引く」

- 論文：SWE-Pruner: Self-Adaptive Context Pruning for Coding Agents
- 著者：Yuhang Wang, Yuling Shi, Mo Yang ほか（全10名）
- 出典：arXiv:2601.16746 **v4**（本デッキの正本）
- プロジェクト：https://github.com/Ayanami1314/swe-pruner
- 読み方：全体像 → 問題 → 手法 → 実験 → 限界・総括

---

<!-- _header: "全体像" -->
<!-- _footer: "読む操作がトークンの76.1%。間引きの狙いはそこ" -->
## 1枚結論（TL;DR）

<div class="big">

**エージェントの目標に合わせて、<br>読んだコードを行単位で間引く。**

</div>

- 間引き役は**0.6Bの軽量スキマー**。要約ではなく行の取捨選択
- エージェント課題でトークン**23〜54%削減**、成功率は維持〜向上
- 単一ターン課題では最大**14.84倍圧縮**、性能影響は最小限
- 遅延は8Kトークンでも**100ms未満**。実務に挟める軽さ

<div class="src">根拠：Abstract、§2、§5</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "鍵は固定指標でなく、今の目標への関連性" -->
## 提案の3要素

<div class="lane"><div class="tag">①目標</div><div class="box"><span class="num">1</span>Goal Hint<br>「エラー処理に注目」</div><div class="arrow">→</div><div class="box">エージェント自身が<br>情報ニーズを言語化する</div></div>
<div class="lane"><div class="tag">②間引き</div><div class="box dark"><span class="num">2</span>ニューラルスキマー 0.6B<br>行単位で関連度を判定</div><div class="arrow">→</div><div class="box">構文を壊さず<br>必要な行だけ残す</div></div>
<div class="lane"><div class="tag">③組み込み</div><div class="box"><span class="num">3</span>ミドルウェア<br>ツール出力の手前で濾過</div><div class="arrow">→</div><div class="box">省略時は素通し<br>後方互換を保つ</div></div>

<div class="src">根拠：Abstract、§3</div>

---

<!-- _header: "全体像" -->
<!-- _footer: "このデッキの地図：問題→手法→実験→限界" -->
## デッキの地図（5日構成との対応）

| 部 | 内容 | 根拠 | 日 |
|---|---|---|---|
| 第1部 | 文脈の壁と「読みすぎ」の実測 | §1・§2 | Day 2 |
| 第2部 | Goal Hintとスキマーの仕組み | §3・付録B・C | Day 3 |
| 第3部 | 実験設定と比較相手 | §4 | Day 4 |
| 第4部 | 結果：削減と成功率の両立 | §5・付録E〜I | Day 4 |
| 第5部 | 位置づけ・限界・持ち帰り | §6・§7・Limitations | Day 5 |

<div class="src">根拠：論文全体の構成</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "長文脈でも、盲目的な取り込みはコストとノイズを生む" -->
# 第1部：問題

## 文脈の壁（Context Wall）

- エージェントはリポジトリ探索・テスト・パッチ提出まで担う時代
- 実リポジトリの探索は、巨大な**文脈の壁**に直面する
- 長文脈モデルでも、大量コードの取り込みは**高コスト**
- ノイズは注意の希釈と幻覚を招く

<div class="point">問題は「窓の大きさ」だけではない。入れる中身の質が問われる</div>

<div class="src">根拠：§1</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "既存圧縮は、構造と課題整合の両方でずれる" -->
## 既存の文脈圧縮のずれ

<div class="cols">
<div class="col">

### 構造のずれ

- トークン単位の間引きは
  構文の妥当性を損なう
- 抽象要約は文字レベルの
  実装詳細を捨てる
- デバッグには細部が要る

</div>
<div class="col">

### 課題整合のずれ

- 圧縮率は静的に固定
- 基準はパープレキシティ等の
  課題無関係な指標
- 進化する目標に追随できない

</div>
</div>

<div class="src">根拠：§1、Abstract</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "読む76.1%、実行12.1%、編集11.8%。狙いは明確" -->
## 実測：トークンは「読む」ことに消える

![w:355](../images/fig2.svg)

- Mini SWE Agent（Claude Sonnet 4.5）：**read 76.1%**／execute 12.1%／edit 11.8%
- 早いラウンドの取得コードが残り続け、蓄積する

<div class="src">根拠：§2、Figure 2（GLM-4.6でもread 67.5%、付録A）</div>

---

<!-- _header: "第1部：問題" -->
<!-- _footer: "要件は、目標への関連性と、遅延を招かない軽さ" -->
## 間引きへの要件

- **文脈を意識できること**
  エージェントの現在の目標に対して
  関連情報を特定できる
- **軽いこと**
  追加の遅延を招かない水準で動く
- 粗い探索自体は必要。
  問題は冗長な蓄積の側にある

<div class="point">人間のプログラマの「選択的な拾い読み」が設計の原像</div>

<div class="src">根拠：§2、Abstract</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "エージェントと環境の間に立つミドルウェア" -->
# 第2部：手法

## 全体像：ミドルウェアとしてのSWE-Pruner

![w:695](../images/fig3.svg)

<div class="src">根拠：§3.1、Figure 3</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "生文脈は届く前に濾過され、関連行だけが返る" -->
## 処理の流れ

<div class="lane"><div class="tag">エージェント</div><div class="box"><span class="num">1</span>grep／cat を発行<br>Goal Hintを添える</div><div class="arrow">→</div><div class="box"><span class="num">4</span>間引いた文脈を受け取り<br>推論・編集へ進む</div></div>
<div class="lane"><div class="tag llm">スキマー</div><div class="box dark"><span class="num">2</span>生文脈を捕捉<br>行ごとにスコアリング</div><div class="arrow">→</div><div class="box dark"><span class="num">3</span>閾値を超えた行だけ<br>残して返す</div></div>
<div class="lane"><div class="tag env">環境</div><div class="box">リポジトリ<br>数千行の生コード</div><div class="arrow">→</div><div class="discard">無関係な行は<br>文脈に入らない</div></div>

<div class="loop">↩ ラウンドごとに目標が変わり、間引きも追随する</div>

<div class="src">根拠：§3.1、Figure 3</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "基準は「一般に重要」ではなく「今知りたいこと」" -->
## Goal Hint：目標の言語化

- 現在の情報ニーズを表す自然言語の記述
- 例：「認証はどう処理されているか？」
  「MRO解決のロジックに注目」
- キーワード濾過ではなく、**自己完結した質問**の形
- ツールに任意パラメータ
  `context_focus_question` を追加
- 省略すればスキマーは迂回され、完全な出力が返る

<div class="src">根拠：§3.2（プロンプト詳細は付録J）</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "任意パラメータ1つで、既存基盤への変更は最小" -->
## 組み込みの形（§3.2の疑似コード）

```python
# 元のツール（変更なし）
def grep(file_path, pattern):
    return matches

# Pruner付きツール
def grep_with_pruner(file_path, pattern,
                     context_focus_question=None):
    raw_output = grep(file_path, pattern)
    if context_focus_question:
        return prune(raw_output, context_focus_question)
    return raw_output  # ヒントなしは素通し
```

<div class="src">根拠：§3.2</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "間引きは、目標条件つきの再ランキング問題" -->
## 定式化：トークンスコアから行スコアへ

文脈 $C=\{x_1,\dots,x_n\}$、目標クエリ $q$ に対して

$$s_i=\mathcal{F}(q,x_i\mid C;\theta) \tag{1}$$

行 $l_j$ のスコアは、構成トークンの平均

$$\bar{s}_j=\frac{1}{|T_j|}\sum_{t\in T_j}s_t \tag{2}$$

- 平均化で、少数の高スコアに支配されない
- 行全体の関連性で評価し、意味のまとまりを保つ
- $\bar{s}_j$ が閾値 $\tau$ を超えた行を残す（$\tau=0.5$）

<div class="src">根拠：§3.3、付録B.2</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "0.6Bでも、行選択に必要な知識は足りるという設計" -->
## バックボーン：Qwen3-Reranker-0.6B

![w:680](../images/fig6.svg)

- 効率とコード構造の事前知識が採用理由
- 多層特徴融合（7・14・28層）＋双ヘッド構成
- 間引きヘッド（CRF）と再ランキングヘッドを併持

<div class="src">根拠：§3.3、付録B.1、Figure 6</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "保持と間引きの並び自体を、CRFで学ぶ" -->
## 訓練目的：CRFと再ランキングの併用

$$\mathcal{L}_{\text{compress}}=\frac{1}{B}\sum_{i=1}^{B}\frac{\mathcal{L}_{\text{CRF-NLL}}(\mathbf{x}_i,\mathbf{y}_i)}{L_i} \tag{3}$$

$$\mathcal{L}_{\text{total}}=(1-\lambda)\cdot\mathcal{L}_{\text{compress}}+\lambda\cdot\mathcal{L}_{\text{rerank}} \tag{4}$$

- CRFは保持／間引きの**遷移確率**を明示的にモデル化
- 系列長正規化で、長文脈での過剰間引きを防ぐ
- 再ランキングヘッドは文書レベルの関連度を保持
- $\lambda=0.05$（付録D）

<div class="src">根拠：§3.3、付録B・D.1</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "教師LLMが作り、判定LLMが濾過した61,184件" -->
## 訓練データ：合成と濾過

<div class="lane"><div class="tag">素材</div><div class="box"><span class="num">1</span>GitHubコード<br>200,000断片を抽出</div><div class="arrow">→</div><div class="box">5,945リポジトリ<br>195,370ファイル由来</div></div>
<div class="lane"><div class="tag llm">教師</div><div class="box dark"><span class="num">2</span>Qwen3-Coder-30B<br>クエリと行マスクを合成</div><div class="arrow">→</div><div class="box">四つ組 $(q,C,M,S)$<br>保持マスク＋関連度</div></div>
<div class="lane"><div class="tag env">判定</div><div class="box"><span class="num">3</span>LLM-as-a-Judge濾過<br>約1/6だけ残す</div><div class="arrow">→</div><div class="box dark"><span class="num">4</span>61,184件<br>検証済み行ラベル</div></div>

<div class="src">根拠：§3.3、付録C</div>

---

<!-- _header: "第2部：手法" -->
<!-- _footer: "9種の課題分類で、実務の情報ニーズを覆う" -->
## クエリの9タスク分類（付録C・Table 5）

| 分類 | 情報ニーズの例 |
|---|---|
| code-summarize | 機能の要約（統合・レビュー用） |
| code-refactor | 可読性・モジュール性の改善 |
| find-relevant-part | 機能やロジックの所在 |
| code-optimize | 性能・資源・拡張性の改善 |
| code-locate | バグや重要ロジックの特定 |
| code-explain | アルゴリズムや設計判断の説明 |
| code-debug | 問題・例外への対処 |
| feature-addition | 既存コードへの機能追加 |
| code-completion | コード断片をクエリとする補完 |


---

<!-- _header: "第2部：手法" -->
<!-- _footer: "探索と調査の間を、ニーズに応じて行き来できる" -->
## ワークフローへの統合

<div class="cols">
<div class="col">

### 多ターン課題

- ラウンドごとにGoal Hintを
  動的に生成
- 高レベルの探索から
  詳細デバッグへ焦点移動
- 例：SWE-Bench

</div>
<div class="col">

### 単一ターン課題

- 課題記述自体が
  初期のGoal Hint
- 後続ラウンドで洗練も可能
- 例：コードQA

</div>
</div>

<div class="point">広い探索（間引きなし）と焦点調査（間引きあり）の継ぎ目ない移行</div>

<div class="src">根拠：§3.4</div>

---

<!-- _header: "第3部：実験設定" -->
<!-- _footer: "単一ターンと多ターン、4ベンチマークで検証" -->
# 第3部：実験設定

## ベンチマークとエージェント

| 課題 | 種別 | 規模・条件 |
|---|---|---|
| Long Code Completion | 単一ターン | Python 500件、文脈5K+ |
| Long Code QA | 単一ターン | 文脈最大100万トークン |
| SWE-Bench Verified | 多ターン | 実イシュー500件、Mini SWE Agent |
| SWE-QA | 多ターン | 3リポジトリ、OpenHands |

- バックボーン：Claude Sonnet 4.5 と GLM-4.6
- 単一ターンは4倍・8倍の圧縮制約下で評価

<div class="src">根拠：§4.1、付録D.2</div>

---

<!-- _header: "第3部：実験設定" -->
<!-- _footer: "履歴圧縮とは別問題。比較対象から外す線引き" -->
## 比較相手（ベースライン）

- **Full／No Context**：性能の上限と下限
- **LLMLingua-2／Selective-Context**
  パープレキシティ・自己情報量のトークン間引き
- **RAG**：UniXCoder埋め込みでチャンク取得
- **LongCodeZip**：プログラム構造を使う圧縮
- **LLM Summarize**：多ターン課題のみ、抽象要約

<div class="point">履歴圧縮手法とは比較しない。あちらは軌跡、こちらは観測が対象</div>

<div class="src">根拠：§4.2、付録D.3</div>

---

<!-- _header: "第3部：実験設定" -->
<!-- _footer: "性能と効率の両面で測る" -->
## 評価指標

<div class="cols">
<div class="col">

### 課題性能

- 補完：Edit Similarity／Exact Match
- QA：Accuracy
- SWE-Bench：Resolve Rate
- SWE-QA：LLM-as-a-Judge平均

</div>
<div class="col">

### 圧縮効率

- 圧縮率 $1/\tau$
- トークン消費量（絶対値）
- 対話ラウンド数
- APIコスト（ドル）

</div>
</div>

<div class="src">根拠：§4.3</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "削減と成功率向上が、同時に起きる" -->
# 第4部：結果

## SWE-Bench Verified（Table 1）

![w:980](../images/table1.svg)

<div class="src">根拠：§5.1、Table 1</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "ClaudeでもGLMでも、削減と改善が両立" -->
## Table 1の読み方

| モデル | 成功率 | トークン | ラウンド |
|---|---|---|---|
| Claude Sonnet 4.5 | 70.6→**72.0%** | 0.911→0.701M（**23.1%減**） | 51.0→41.7 |
| GLM 4.6 | 55.4→**56.6%** | 0.791→0.488M（**38.3%減**） | 49.3→36.6 |

- コストも26.8%／36.4%削減
- ラウンドは18〜26%減少
- 焦点の合った文脈が、決断を速くし
  冗長な探索を減らすという解釈

<div class="src">根拠：§5.1、付録E</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "分布ごと左へ寄る。入力だけでなく応答も絞れる" -->
## 効率の分布（Figure 1・7）

![w:775](../images/fig1.svg)

- プロンプト・補完・総トークン、ラウンドの全分布が改善
- 付録E：Claudeは総トークン39.2%減、GLMは43.6%減


---

<!-- _header: "第4部：結果" -->
<!-- _footer: "29〜54%削減。ただしGLMではラウンドが増える" -->
## SWE-QA（Table 2）

![w:630](../images/table2.svg)

<div class="src">根拠：§5.1、Table 2</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "モデル差も正直に報告されている" -->
## SWE-QAの読み方：モデルで違う振る舞い

- 3リポジトリで**29〜54%**のトークン削減
- 課題性能への影響は最小限
- ただし振る舞いにモデル差：
  - GLM-4.6：ラウンドが**29〜41%増**
    焦点化後に、より多く探索する保守的戦略
  - Claude Sonnet 4.5：ラウンドはほぼ同数
    （3%以内の変動）
- それでも総トークンは大幅に少ないまま

<div class="src">根拠：§5.1</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "行単位×課題意識が、最適な均衡という主張" -->
## 代替戦略との比較（Table 3）

![w:820](../images/table3.svg)

- 50件サブセットで成功率**64.0%**（素は62.0%）
- LLMLingua2 54.0%／RAG 50.0%／要約56.0%
- トークンは最少の0.670M

<div class="src">根拠：§5.1、Table 3（計算コストの都合で50件）</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "単一ターンでも、実効圧縮率は他を大きく上回る" -->
## 単一ターン課題（Table 4）

![w:900](../images/table4.svg)

<div class="src">根拠：§5.2、Table 4（Qwen2.5-Coder-7B）</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "14.84倍圧縮で、精度はFull Context超え" -->
## Table 4の読み方

- Long Code Completion（8倍制約）
  実効**10.92倍**、ES 57.58、EM 31.0
  トークン手法は制約が厳しくなると急落
- Long Code QA（8倍制約）
  実効**14.84倍**、精度**58.71%**
  Full Context（54.05%）を上回る
- 4倍制約でも13.95倍・59.46%
- Seed-Coder-8Bでも同傾向（付録G）

<div class="src">根拠：§5.2、付録G・Table 7</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "間引き自体の遅延は、誤差の範囲" -->
## 効率：スキマーの遅延（Figure 4）

![w:610](../images/fig4.svg)

- 8Kトークンでも初トークン遅延は約100ms
- Qwen3-32Bは1200ms超。閉源モデルはさらに上
- 削減で得る復号コスト減に容易に償却される

<div class="src">根拠：§5.3、Figure 4、付録F・Table 6</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "行単位は構文を守り、トークン単位は壊す" -->
## 構文保持の検証（付録H・Table 8）

| 手法 | AST正確性 |
|---|---|
| Full Context | 98.5% |
| LLMLingua2 | **0.29%** |
| Selective Context | 12.4% |
| Random Token Pruner | 49.6% |
| Function RAG | 92.3% |
| RAG＋SWE-Pruner | **87.3%** |
| LongCodeZip | 89.3% |

- 92.3→87.3%の低下は、圧縮と妥当性の交換条件

<div class="src">根拠：付録H、Table 8（tree-sitterで判定）</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "資源枯渇による失敗が、成功に変わる事例" -->
## 事例1：失敗→成功（付録I.1）

- 課題：django__django-10554
  Query.clone() の深いコピー欠落の修正
- 素のエージェント：164ステップで資源上限
  700万トークン超、最大プロンプト87,790
- Pruner付き：**56ステップで成功**
  117万トークン、ピーク38,226
- トークン削減**83.3%**

<div class="point">文脈の溢れが、課題の成否そのものを分ける場合がある</div>

<div class="src">根拠：付録I.1、Table 9</div>

---

<!-- _header: "第4部：結果" -->
<!-- _footer: "成功同士でも、ピーク文脈は30.2%下がる" -->
## 事例2：構造的な効率化（付録I.2）

- 課題：django__django-11740
  マイグレーション自動検出への依存追跡追加
- 両者とも成功。ステップは48対42と微増
- トークンは6.0%減
- 最大プロンプト長は**30.2%削減**
- 防御的な分割読みから、
  一度読んで直接編集する動きへ

<div class="src">根拠：付録I.2、Table 10</div>

---

<!-- _header: "第5部：位置づけ・限界" -->
<!-- _footer: "履歴管理とは直交。組み合わせが効く" -->
# 第5部：位置づけ・限界

## 関連研究との差（§6）

<div class="cols">
<div class="col">

### プロンプト圧縮

- トークン単位／コード特化
- 主に単一ラウンドの代理課題
- 静的で内容のみの基準
- コメントを一律除去する等

</div>
<div class="col">

### 履歴管理

- 要約・切り捨て・マスキング
- 強化学習による履歴管理
- 対象は過去の対話軌跡
- SWE-Prunerは観測が対象

</div>
</div>

<div class="point">SWE-Prunerは境界のミドルウェア。履歴管理と直交し併用できる</div>

<div class="src">根拠：§6</div>

---

<!-- _header: "第5部：位置づけ・限界" -->
<!-- _footer: "著者ら自身が挙げる3つの限界" -->
## 限界（Limitations）

- **Python中心**
  実装はPythonリポジトリが中心
  包括的な多言語対応は今後の課題
- **データ漏洩の残存リスク**
  訓練より新しいリポジトリで緩和したが
  新規リポジトリでの継続評価が重要
- **遅延オーバーヘッド**
  蒸留や早期終了で
  さらに最適化し得る

<div class="src">根拠：Limitations</div>

---

<!-- _header: "第5部：位置づけ・限界" -->
<!-- _footer: "数字の読み方には、条件の留保が要る" -->
## 実験条件の留保（読み手の注意）

- 代替戦略比較（Table 3）は**50件サブセット**
- SWE-QAの採点は**LLM-as-a-Judge**（判定モデル依存）
- 閾値 $\tau=0.5$ は検証集合で調整。環境が変われば再調整
- 成功率の差は500件中6〜7件分、分散の報告なし（Table 1）
- 単一ターンは実効圧縮率が制約値を超過（Table 4）
- SWE-QA削減は表の値で8.9〜54.4%（結論は「29〜54%」）

<div class="src">根拠：§5.1、付録D</div>

---

<!-- _header: "第5部：位置づけ・限界" -->
<!-- _footer: "常時読ませるより、問いに応じて引く形へ" -->
## 持ち帰り：Copilot効率化への含意

- 文脈ファイルの常時投入は、
  read操作の蓄積と同じ構造を持つ
- 効くのは「全部入れる」ではなく
  **問い（Goal Hint）に合わせて引く**形
- 索引＋必要時の取得という
  知の構造化の方向と一致する
- 間引き役は小さくてよい。
  大きなモデルに要約させる必要はない

<div class="point">自分の環境では、文脈の投入量より「問いの言語化」が先に効く（§2・§3からの含意）</div>

---

<!-- _header: "第5部：位置づけ・限界" -->
<!-- _footer: "SKILL.stateと対になる、文脈管理の両輪" -->
## SKILL.stateとの対比

| 観点 | SKILL.state | SWE-Pruner |
|---|---|---|
| 対象 | 対話履歴・状態 | 環境の観測（ファイル内容） |
| 仕組み | 型付き状態への更新 | 目標条件つき行間引き |
| 基準 | スキーマと検証 | Goal Hintへの関連度 |
| 効果 | 文脈を有界に保つ | 入力を課題に絞る |
| 関係 | 履歴管理 | 観測管理。直交し併用可 |

<div class="src">根拠：§4.2・§6の線引き、SKILL.state Day 1〜5</div>

---

<!-- _header: "まとめ" -->
<!-- _footer: "目標に合わせて間引く。それが文脈の壁への答え" -->
## まとめ（Take-home）

<div class="big">

**読む量を減らすのではなく、<br>今の目標に合う行だけを残す。**

</div>

- read操作76.1%という実測が、狙いを定めた
- Goal Hint＋0.6Bスキマーで、行単位・課題意識の間引き
- SWE-Benchで23.1%・38.3%削減、成功率は落とさない
- 最大14.84倍圧縮は圧縮量不揃いの条件つき
- 限界はPython中心・漏洩・遅延。条件つきで読む

<div class="src">根拠：Abstract、§7、Limitations</div>

---

<!-- _header: "付録" -->
<!-- _footer: "理解度チェック：答えは次のスライド" -->
## 理解度チェック

**Q1.** 間引きの基準は？
(a) 固定圧縮率までPPL順に削る　(b) Goal Hintに条件づけ行単位で判定
(c) 古いファイルから切り捨てる　(d) バックボーンが全体を要約する

**Q2.** §2の実測は？
(a) editが76.1%　(b) readが76.1%　(c) ほぼ均等　(d) GLMではread 10%未満

**Q3.** Table 1・4の結果は？
(a) 削減の代償に成功率低下　(b) 削減と成功率向上が両立、14.84倍圧縮
(c) 圧縮は最大4倍程度　(d) GLMでは逆効果

<div class="src">根拠：§2、§3、§5</div>

---

<!-- _header: "付録" -->
<!-- _footer: "全問、本文の数値と仕組みで裏づけられる" -->
## 理解度チェック：解答

- **Q1: (b)**
  `context_focus_question` でGoal Hintを渡し、
  スキマーが行スコアと閾値 $\tau$ で判定（§3.2・§3.3）
- **Q2: (b)**
  read 76.1%／execute 12.1%／edit 11.8%（§2）
  GLM-4.6でもread 67.5%（付録A）
- **Q3: (b)**
  成功率+1.2〜1.4ポイント、トークン23〜38%減
  Long Code QAで14.84倍・58.71%（§5）

<div class="src">根拠：§2、§3、§5、付録A</div>

---

<!-- _header: "付録" -->
<!-- _footer: "正本はarXiv HTML v4。数値は原文通り" -->
## 出典と素材

- 論文：SWE-Pruner: Self-Adaptive Context Pruning
  for Coding Agents（Wang et al.）
- arXiv:2601.16746 **v4**（HTMLを正本として読解）
- プロジェクト：github.com/Ayanami1314/swe-pruner
- 図表切り抜き：Figure 1〜7、Table 1〜10
  （HTML画像とPDF切り抜きを併用）
- 全文対訳：fulltext/（Abstract〜付録J＋参考文献）
- 様式：洗練版v3（slide-template/design.md）

<div class="src">根拠：論文全体</div>
