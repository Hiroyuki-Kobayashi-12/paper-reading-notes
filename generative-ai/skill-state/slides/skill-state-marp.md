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

# SKILL.state: Scalable Long-Horizon Agent Skills

## スライドだけで分かる「状態中心」エージェント実行の教科書

- 著者：Sanket Badhe、Priyanka Tiwari、Jonghyun Chung（Google LLC／Purdue University）
- 出典：arXiv:2608.26263 **v3**（本デッキの正本）
- 参考にした二次解説：Zenn「Google提唱の『SKILL.state』について。プロンプトに型の概念を導入」（ナレッジセンス）
- 読み方：本編（問題→手法→実験→評価）→ 付録（数値早見・用語集・理解度チェック）

<!-- 発表ノート：このデッキは「読む教材」として作った。発表用に薄めた要約版ではない。 -->

---

<!-- _footer: "履歴を捨て、状態だけを渡す。それが全部" -->
## 1枚結論（TL;DR）

<div class="big">

**「会話履歴」を捨て、「現在の実行状態」だけを毎ステップ渡す。**

</div>

- 入力は3つだけ：不変の手順書 $P$、構造化された実行状態 $\Sigma_t$、最新の観測 $O_t$
- 推論過程は「状態の更新」を作るための中間計算。検証が通ったら**その場で破棄**
- 結果：プロンプト長は $\mathcal{O}(1)$ に有界、累積トークンは $\mathcal{O}(T)$（履歴型は $\mathcal{O}(T^2)$）
- 精度も上がる：200ステップでもスコア **0.94** を維持、公開ベンチマーク3種すべてで首位

<div class="src">根拠：Abstract、§1、§3、§5</div>

---

## このデッキの地図

| 部 | 内容 | スライド |
|---|---|---|
| 問題 | なぜ「履歴を溜める実行」は長くなるほど壊れるか | 4〜7 |
| 手法 | 状態遷移として実行を書き直す（数式・図・実例） | 8〜17 |
| 位置づけ | 関連研究との差と、成立の前提 | 18〜19 |
| 実験 | 設定と5つの実験を1つずつ読む | 20〜31 |
| 評価 | 限界・未解決・実装への持ち帰り、議論の問い | 後半 |
| 付録 | 全数値の早見表、用語集、理解度チェック | 末尾5枚 |

---

# 第1部：問題

## エージェントは「手順の実行者」になった

- LLMは受動的な言語インターフェースから、推論・ツール使用・環境との対話を担う自律システムへ進化した
- その能力は再利用可能な**手続きスキル（procedural skills）**としてカプセル化されつつある
  - 例：ソフトウェア開発、ワークフロー自動化、Web操作、科学的発見
- スキルが長く走るほど、問題は「賢さ」ではなく**実行の仕組み（システムの問題）**になる

<div class="src">根拠：§1 冒頭</div>

---

<!-- _header: "問題" -->
<!-- _footer: "現在の状態はどこにも明示されず、毎回テキストから復元している" -->
## 従来の実行モデル：会話履歴を溜め続ける

- ほぼ全ての既存ランタイムは「会話型」：毎ステップ、元の指示＋**増え続ける履歴全文**（推論・行動・観測・ツール出力）をモデルへ渡す
- 要約や検索で履歴を軽くする工夫（MemGPT、MemoryBank等）もあるが、実行の意味論は同じ
  - ＝将来の判断は、過去の実行の**テキスト再構成**に条件づけられる
- つまり「現在の状態」はどこにも明示されず、毎回テキストから復元しなければならない

<div class="src">根拠：§1、§2.2</div>

---

<!-- _header: "問題" -->
<!-- _footer: "コスト・汚染・復元の負担が、長くなるほど同時に効く" -->
## 履歴型の3つの破綻

1. **コストの爆発**：プロンプト長が実行長に比例して伸び、推論コストと遅延が増える
2. **コンテキスト汚染（context poisoning）**：古くなった観測や誤った推論が文脈に残り続け、現在の事実と混ざる
3. **状態復元の負担**：正しさが「蓄積されたテキストから現在を正しく読み解けるか」に依存する

→ 長期ホライズンでは、この3つが同時に効いてくる。これが解くべき問題。

<div class="src">根拠：§1、§3 冒頭</div>

---

<!-- _header: "問題" -->
<!-- _footer: "違いは「何を次へ渡すか」の一点" -->

## 図で見る：履歴型 vs 状態型

<div class="cols">
<div class="col"><h3>履歴型（従来）</h3>

<div class="box">指示 ＋ 履歴すべて</div>
<div class="arrow" style="text-align:center">↓ 毎ステップ伸びる</div>
<div class="box">推論・行動・観測を追記</div>
<div class="arrow" style="text-align:center">↓</div>
<div class="box">現在を履歴から復元</div>

</div>
<div class="col"><h3>SKILL.state</h3>

<div class="box">指示 P ＋ 状態 Σ ＋ 最新の観測 O</div>
<div class="arrow" style="text-align:center">↓ 大きさは一定</div>
<div class="box dark">検証された状態更新だけを適用</div>
<div class="arrow" style="text-align:center">↓</div>
<div class="box">現在の状態がそのまま入力</div>

</div>
</div>

<div class="src">根拠：§1、§3（本デッキ著者による図解）</div>

---

<!-- _header: "問題" -->
## Zenn記事の言い方を借りると

- 「**会話が長引くほどバカになる**」——入力文字数が長すぎることが原因、という直感的な問題提起
- 既存の対策は「過去の会話履歴を**どう圧縮するか**」の角度だった
- SKILL.stateは別角度：履歴を圧縮するのではなく、**履歴そのものを入力しない**
- 記事タイトルの「**プロンプトに型の概念を導入**」が本質を突いている
  - ＝状態にスキーマ（型）を持たせ、更新を型に従った差分として扱う

※二次解説の比喩は理解の助けに使い、事実・数値は論文を正とする。

<div class="src">出典：Zenn記事「ざっくりサマリー」「問題意識」／論文 §1</div>

---

# 第2部：手法

## 核のアイデア：実行＝状態遷移

![w:600](../images/day3-method.png)

- 会話の追記（append-only）ではなく、**明示的で変更可能な実行状態**への置き換え
- 各ステップでモデルが受け取るのは $(P, \Sigma_t, O_t)$ の3点だけ
- 中間推論は、検証済みの状態更新を生んだら即破棄され、プロンプトは履歴で膨らまない

<div class="src">根拠：Abstract、§3 ／ 図は本シリーズの説明画像（day3-method）</div>

---

<!-- _header: "手法" -->
<!-- _footer: "モデルは過去の観測・行動・推論を一切受け取らない" -->
## 入力の定義（式1）

$$A_t = (P,\ \Sigma_t,\ O_t)$$

| 記号 | 意味 | 性質 |
|---|---|---|
| $P$ | 手続き仕様（スキル指示） | **不変**。全ステップで同一 |
| $\Sigma_t$ | 構造化された実行状態 | 唯一の「記憶」。スキーマに従う |
| $O_t$ | 最新の環境観測 | そのステップで受け取ったものだけ |

- モデルは**過去の観測・過去の行動・過去の推論を一切受け取らない**
- 「実行は現在の世界状態に厳密に依存する」設計

<div class="src">根拠：§1 式(1)、§3 式(2)</div>

---

<!-- _header: "手法" -->
## 論文の Figure 1（全体像）

![w:480](../images/fig1.png)

- 左：履歴型（履歴が伸び続ける）／右：SKILL.state（状態だけが回る）
- 流れ：組み立て → 提案 → **決定的に検証** → 更新 → 行動実行、の循環

<div class="src">根拠：§3 Figure 1（論文からの切り抜き）</div>

---

<!-- _header: "手法" -->
## 実行サイクル（Algorithm 1）

```
入力: 手続き仕様 P、初期状態 Σ0
for t = 0, …, T:
  1. 最新の観測 Ot を受け取る
  2. プロンプト (P, Σt, Ot) を構築する
  3. LLMに (Rt, ΔΣt, at) を生成させる
  4. ΔΣt を検証する
  5. Σt+1 ← Σt ⊕ ΔΣt
  6. 行動 at を実行する
```

- ポイントは手順4の**検証がランタイム側（決定的処理）**にあること
- モデルの出力は「提案」であり、状態への反映は検証を通過したものだけ

<div class="src">根拠：§3 Algorithm 1</div>

---

<!-- _header: "手法" -->
<!-- _footer: "検証を通過した更新だけが、次の入力になる" -->

## 図で見る：実行サイクルの1周

<div class="lane">
<div class="tag env">環境</div>
<div class="box"><span class="num">1</span>観測 O<sub>t</sub> が届く</div>
<div class="arrow">→</div>
<div class="box"><span class="num">6</span>行動 a<sub>t</sub> を実行</div>
<div class="discard">推論 R<sub>t</sub> は残らない</div>
</div>

<div class="lane">
<div class="tag">ランタイム</div>
<div class="box"><span class="num">2</span>プロンプト構築 (P, Σ<sub>t</sub>, O<sub>t</sub>)</div>
<div class="arrow">→</div>
<div class="box dark"><span class="num">4</span>検証（決定的に判定）</div>
<div class="arrow">→</div>
<div class="box dark"><span class="num">5</span>状態更新 Σ<sub>t+1</sub> = Σ<sub>t</sub> ⊕ ΔΣ<sub>t</sub></div>
</div>

<div class="lane">
<div class="tag llm">LLM</div>
<div class="box"><span class="num">3</span>生成 (R<sub>t</sub>, ΔΣ<sub>t</sub>, a<sub>t</sub>)</div>
<div class="arrow">→</div>
<div class="box">検証が通らなければ差し戻し（ロールバック＋リトライ）</div>
</div>

<div class="loop">↩ 次の周へ持ち越されるのは、更新された状態 Σ<sub>t+1</sub> だけ</div>

<div class="src">根拠：§3 Algorithm 1、§7（担当の色分けと番号は本デッキ著者による図解上の工夫）</div>

---

<!-- _header: "手法" -->
<!-- _footer: "スキーマはタスクごとでなく、ドメインごとに1回作る" -->
## 状態とスキーマ（§3.1）

- 状態は「将来の実行に必要な情報だけ」を持つ、ドメインごとの**スキーマ**で定義される
- スキーマはタスクごとではなく**ドメインごとに1回**作る
- 実例（InterCode CTF）：100件の多様な課題すべてで、静的な**5フィールド**を再利用
  - `discovered_flags`（発見済みフラグ）
  - `tested_hypotheses`（検証済み仮説）
  - `active_files`（作業中ファイル）
  - `working_dir`（作業ディレクトリ）
  - `cmd_summary`（コマンド要約）

→ Zenn記事の言う「現状のまとめJSONを毎回更新させる」イメージは、この設計のこと［§3.1］


---

<!-- _header: "手法" -->
<!-- _footer: "推論は使い捨て。残るのは検証済みの状態だけ" -->
## 状態遷移の作法（§3.2）

モデルは現在の文脈 $(P, \Sigma_t, O_t)$ から3つを生成する：

$$(R_t,\ \Delta\Sigma_t,\ a_t)$$

| 出力 | 意味 | 行く末 |
|---|---|---|
| $R_t$ | 多段階の推論過程（CoT） | 遷移が適用されたら**永久に破棄** |
| $\Delta\Sigma_t$ | 状態更新（JSON辞書：キーの変更と削除） | 検証後に状態へマージ |
| $a_t$ | 実行する行動 | 環境で実行 |

状態の更新式： $\Sigma_{t+1} = \Sigma_t \oplus \Delta\Sigma_t$（$\oplus$ は辞書マージ、**null は「削除」**）

<div class="point">ステップ内の推論は生成中は完全に保持される。捨てるのは「次への持ち越し」だけ。</div>

<div class="src">根拠：§3.2 式(3)(4)</div>

---

<!-- _header: "手法" -->
## 具体例で見る1ターン（付録B.3）

観測：「顧客が item_12 を注文した」

モデルの推論（破棄される部分）：
> item_12 を出荷する必要がある。状態を見ると shelf_42 にある。Ship を実行し、shelf_42 を空にする更新を作る。

出力される JSON（残る部分）：

```json
{ "state_patch": { "inventory": { "shelf_42": null } },
  "action": "Ship item_12 shelf_42" }
```

- 次の観測は「Success: Shipped item_12 from shelf_42」
- 次ステップの入力は、更新済みの状態だけ。**このターンの推論テキストはもう存在しない**

<div class="src">根拠：Appendix B.3 Example Episode Trajectory</div>

---

<!-- _header: "手法" -->
## 実際のランタイムプロンプト（付録A.4）

- モデルへの指示は「1. 推論（実行後に破棄される）」「2. JSONブロック」の2部構成
- JSONブロックは**ちょうど2つのキー**を持つことが必須：

```json
{ "state_patch": { "<dict>": "更新。nullで削除" },
  "action": "<string: 実行する正確なコマンド>" }
```

- 比較対象の全ランタイムで、タスク固有の指示（ペルソナ・行動空間・環境ルール）は同一に注入される
  - ＝実験で違うのは**文脈管理だけ**という統制

<div class="src">根拠：Appendix A.4、A末尾の注記</div>

---

<!-- _header: "手法" -->
<!-- _footer: "プロンプトは O(1) に有界、累積トークンは O(T)" -->
## 複雑性の話：なぜ効くのか（§3.3）

履歴型：プロンプト長 $|C_t| = \mathcal{O}(t)$ なので累積は

$$\sum_{t=1}^{T} |C_t| = \mathcal{O}(T^2)$$

SKILL.state：プロンプト長は仕様・状態・観測だけに依存し

$$|P_t| = \mathcal{O}(|P| + |\Sigma| + |O|)$$

と**ステップ数に依らず有界**。したがって累積は

$$\sum_{t=1}^{T} |P_t| = \mathcal{O}(T)$$

- 「履歴から現在を復元する実行」から「検証された現在の状態を維持する実行」への転換［§3.3］


---

<!-- _header: "手法" -->
<!-- _footer: "検証はランタイム側。不正なパッチは状態を壊さない" -->
## 検証とロールバック（安全弁）

- スキーマの所有権と検証は、モデルではなく**決定的なランタイム側**にある
- だから不正な形式のパッチが永続状態 $\Sigma_t$ を壊すことはない
- 不正なパッチは**ロールバック＋リトライ**のサイクルを引き起こすだけ
- 小さいモデルで残る書式ミスには、文法制約付きデコーディングの導入が将来課題として挙げられている

<div class="src">根拠：§7 末尾、§5.7</div>

---

# 第3部：位置づけ

## 関連研究との差（§2）

| 領域 | 従来 | SKILL.state との差 |
|---|---|---|
| スキル研究（§2.1） | 発見・表現・合成・セキュリティが中心 | 「選ばれた後の**実行の仕組み**」に焦点 |
| 記憶アーキテクチャ（§2.2） | 検索や永続保存でも状態はログに分散 | 状態を明示的で変更可能な実行時抽象として分離 |
| LangGraph等（§2.2） | 構造化状態は補助、推論の基盤は会話履歴 | **基盤そのものを置き換える**（履歴を残さない） |
| 対話状態追跡 DST（§2.3） | 履歴と併走する補助的なスロット管理 | 状態を「十分統計量」とし、動的環境で履歴を捨てる |
| 文脈管理（§2.4） | 長文脈の処理・圧縮の工夫 | 履歴の蓄積そのものを**発生させない** |

<div class="src">根拠：§2.1〜§2.4</div>

---

<!-- _header: "位置づけ" -->
<!-- _footer: "設計の仕事は「状態に何を持たせるか」に集約される" -->
## 成立の前提：十分統計量の仮定

この手法が無損失に働くのは、1つの仮定が成り立つときだけ：

> **「将来の行動に関わる過去の情報はすべて、その時点で構造化状態へ投影できる」**

- この仮定が崩れる場面では、履歴を捨てることが損失になる（→ 限界のスライドで詳述）
- 逆に言えば、設計の仕事は「状態スキーマに何を持たせるか」に集約される
- Zenn記事の指摘とも一致する：**手順が決まっている決定論的なタスクほど相性が良い**

<div class="src">根拠：§7 冒頭 ／ Zenn記事「まとめ」</div>

---

# 第4部：実験

## 評価の全体像（§4）

| ベンチマーク | 種類 | 何を測るか |
|---|---|---|
| SkillExecBench | 制御された診断用 | 実行の仕組みそのもの（決定論的な正解遷移あり） |
| InterCode CTF | 公開・実世界 | Linux bash のCTF 100問（リバースエンジニアリング、フォレンジクス、暗号、バイナリ悪用） |
| Sierra τ-Bench | 公開・実世界 | 顧客対応ワークフロー（Retail／Airline、DB API＋ポリシー制約） |

評価は3軸：**タスク精度**、**平均プロンプトサイズ**、**累積トークン消費**

<div class="src">根拠：§4、§4.3</div>

---

<!-- _header: "実験" -->
## SkillExecBench の中身（§4.1／付録B）

**環境1：Warehouse Management**
- 500の棚の在庫管理。行動は Store／Ship／Move／Wait
- 観測は「荷物が届いた」「注文が入った」「棚の保守が必要」等のテキストアラート
- 長いホライズンで初期の観測が文脈から落ちる状況を試す

**環境2：Software Repository**
- ブランチ・コミット・PR・CI状態が絡む Git グラフ
- 行動は Commit／CreatePR／Merge／FixCI／Wait（マージ1つで依存関係全体が変わる）

- タスクは決定論的乱数（seed固定）で生成され、全ランタイムが**同一のイベント列**を経験する

<div class="src">根拠：§4.1、Appendix B.1、B.2</div>

---

<!-- _header: "実験" -->
## 指標と実験条件（§4.3／§5.1）

- SkillExecBench のスコア：正解シミュレーションに一致する有効な行動の比率（連続値）
- InterCode CTF：フラグの完全一致による二値の pass@1
- τ-Bench：公式のプログラム的評価器（最終DB状態が意図を満たし、ポリシー違反がないか）
- 使用モデル：Gemini-3-Flash、Gemma-4-31B-it、Qwen-3-8B-it（プロプライエタリ＋オープンウェイト）
- デコーディング：temperature 0.0、top-p 1.0 で統一
- 合成実験は5つの生成シードで平均±標準偏差、$T \geq 50$ でのベースラインとの差は paired t-test で **p<0.01**

<div class="src">根拠：§4.3、§5.1</div>

---

<!-- _header: "実験" -->
## 比較相手（ベースライン）

**主要な実行パラダイム3種**
1. **Prompt（ReAct型）**：全履歴を追記し続ける
2. **Memory（要約型）**：直近3ステップの窓＋定期更新される自然言語の要約
3. **Stateful（LangGraph型）**：構造化状態ブロック＋**履歴全文も併走**

**統制条件3種（実験5用）**
4. Truncated（スライディングウィンドウ）
5. Summary-capped（要約に厳しいトークン上限）
6. ReAct + LLMLingua（統計的圧縮）

<div class="src">根拠：§5.1</div>

---

<!-- _header: "実験" -->
## 実験1：長期スケーリング（Table 1）

![w:520](../images/table1.png)

<div class="src">根拠：§5.2、Table 1（Warehouse、Gemini-3-Flash、5シード平均±SD）／切り抜き</div>

---

<!-- _header: "実験" -->
<!-- _footer: "T=200でもスコア0.94。プロンプトは約1,800字で横ばい" -->
## 実験1の読み方：200ステップで何が起きるか

| ランタイム | スコア（T=200） | 平均プロンプト | 累積トークン |
|---|---|---|---|
| Prompt（ReAct） | 0.74 ±0.14 | 48,007字 | 約261万 |
| Memory（要約） | 0.84 ±0.09 | 84,364字 | 約618万 |
| Stateful（LangGraph） | 0.88 ±0.03 | 72,305字 | 約504万 |
| **SKILL.state** | **0.94 ±0.02** | **1,811字** | **約12万** |

- SKILL.state のプロンプト長は T=10（1,775字）から T=200（1,811字）まで**ほぼ横ばい**
- T=100 では Stateful 比で累積トークン **16.2倍削減**（1,062,387 → 65,408）
- Zenn記事の数字（従来 617万 vs SKILL.state 12万）はこの表の T=200 の行

<div class="src">根拠：Table 1、§5.2</div>

---

<!-- _header: "実験" -->
<!-- _footer: "ノイズは状態更新の段階で弾かれ、次へ持ち越されない" -->
## 実験2：ノイズ耐性（Table 2）

![w:255](../images/table2.png)

- 条件：T=50 固定で、無関係なテレメトリ等の「邪魔イベント」を毎ターン 5／20／50 件注入（性質は付録C）
- Prompt型は 0.68 → **0.53** まで劣化。SKILL.state は全レベルで **0.97以上**を維持［§5.3、Table 2］


---

<!-- _header: "実験" -->
<!-- _footer: "状態を書き換えた瞬間に復帰する。回復は0ステップ" -->
## 実験3：状態回復（Table 3）

![w:400](../images/table3.png)

- 条件：外部の主体が、エージェントの知らないところで世界の状態を変える
- 履歴型は古い事実に引きずられ **5〜8ターン**間違い続ける。SKILL.state は**回復ステップ 0**
- ただしシナリオD（キャンセルされた注文）は**全ランタイム失敗**——万能ではない［§5.4、Table 3］


---

<!-- _header: "実験" -->
## 実験4：公開ベンチマーク（Table 4）

![w:1150](../images/table4.png)

<div class="src">根拠：§5.5、Table 4（Gemini-3-Flash）／切り抜き</div>

---

<!-- _header: "実験" -->
<!-- _footer: "CTF +7.8ポイント、トークンは6割減" -->
## 実験4の読み方：実世界でも効くか

**InterCode CTF（100問）**
- pass@1 **54.2%** で首位。最強ベースライン（Memory 46.4%）に **+7.8ポイント**
- 累積トークンは ReAct 比 **−60.4%**、Stateful 比 −65.9%
- 効いた理由：仮説と発見済みフラグが状態に残るので、失敗したコマンドを繰り返さない

**Sierra τ-Bench**
- Retail：**58.3%** で首位、かつ累積トークンは最少（3.47M）
- Airline：**32.4%** で首位。ベースラインが1ステップ11,000トークン超まで膨らむ場面でも、約2,800トークン／ステップの横ばいを維持し、トークンは ReAct 比 −40.5%

<div class="src">根拠：§5.5、Table 4</div>

---

<!-- _header: "実験" -->
<!-- _footer: "効いているのは短さではなく、構造化された状態表現" -->
## 実験5：予算を揃えた統制実験（Table 5）

![w:460](../images/table5.png)

- 疑問への回答と結果：予算を約1,800に固定すると Truncated **0.18**、LLMLingua **0.22**、Summary-capped **0.52**、SKILL.state **0.94**
- 切り捨て・統計的圧縮は重要な情報を消す。**効くのは短さではなく構造**

<div class="src">根拠：§5.6、Table 5 ／ 切り抜き</div>

---

<!-- _header: "実験" -->
<!-- _footer: "劣化の主因は推論能力ではなく、構造化出力への追従" -->
## 小さいモデルでは何が壊れるか（§5.7）

オープンウェイトモデル（Gemma-4-31B、T=100、スコア0.42）の失敗ログの分類：

| 失敗モード | 割合 |
|---|---|
| 状態の早すぎる上書き・削除（マージではなく置換してしまう） | **68%** |
| スキーマ理解・型の不一致（リストと辞書の取り違え等） | 20% |
| JSON書式ミス（区切り文字、末尾カンマ等） | 12% |

- 劣化の主因は**推論能力ではなく、構造化出力への追従**
- だから処方箋は「もっと考えさせる」ではなく「文法制約付きデコーディング」になる

<div class="src">根拠：§5.7 Error Taxonomy</div>

---

## 付録Dの追加結果（Table 6〜8）

![w:430](../images/table6.png)

- Software Repository（Table 6）：T=100 で **0.78**（Prompt型 0.53）、累積トークン 90,200（同 1,848,500）
- Gemma-4-31B（Table 7）は 0.42、Qwen-3-8B（Table 8）は 0.34。**プロンプトの有界性はモデルに依らず保たれる**［付録D］


---

# 第5部：評価と持ち帰り

## 限界（§7）：仮定が崩れる3つの場面

1. **スキーマが事前に分からない**：関連する状態構造を、実行しながら発見しなければならない場合
2. **重要性が後から分かる観測**：最初に見た時点では重要と気づかれず、状態に記録されなかった情報が後で必要になる場合
3. **履歴自体が目的のタスク**：監査、デバッグの来歴追跡、過去の行動の説明など、履歴が「成果物」そのものの場合

この3つに当てはまる仕事では、履歴を捨てる設計はそのまま使えない。

<div class="src">根拠：§7 Limitations</div>

---

<!-- _header: "評価" -->
## 未解決：マルチエージェントと検証の依存

- 現在の実装は単一エージェントの手続き実行が対象
- 共有状態を中心に置く拡張は自然だが、マルチエージェントでは**同時書き込み**が発生する
  - マージ演算子 $\oplus$ に決定的な競合解決の意味論が必要（単一エージェントでは未検証）
- 状態パッチの提案は依然としてLLMに依存する
  - 検証とロールバックが安全弁だが、「正しいパッチを出せるか」はモデル次第（§5.7の通り）

<div class="src">根拠：§7</div>

---

<!-- _header: "評価" -->
## 実装の観点：自分のエージェントに持ち帰るなら

1. **状態スキーマを先に設計する**：ドメインごとに「将来の判断に必要な項目」だけを型として定義する
2. **更新は差分（パッチ）で**：状態全文の再出力ではなく、変更と削除（null）の差分にすると検証もマージも決定的にできる
3. **検証はランタイム側に置く**：モデルの出力を信用せず、型・必須キー・値域をコードで検査し、不正ならロールバック＋リトライ
4. **推論と状態を分ける**：推論テキストは使い捨て、残すのは検証済みの状態だけ
5. **履歴が成果物の仕事とは分ける**：監査・説明責任が要る処理は、実行状態とは別にログを残す設計にする

<div class="src">根拠：§3、§7、Appendix A.4 からの実装上の帰結（本デッキ著者による整理）</div>

---

<!-- _header: "評価" -->
## 議論のための問い（輪講・ディスカッション用）

1. 自分の業務のエージェントで、「状態スキーマ」に何を入れるか？ 逆に、状態に入れられない情報は何か？
2. 実験5の結果は「圧縮」全般への反論になるか？ それとも「意味を保つ圧縮＝状態化」という言い換えか？
3. 失敗の68%が「状態の上書き・削除」だった事実は、プロンプト設計と制約付きデコーディングのどちらで直すべきか？
4. 履歴が成果物になるタスク（監査・説明）と、実行用の状態は、1つのシステムでどう両立させるか？
5. Zenn記事の「決定論的なタスクと相性が良い」という評価は、論文の限界（§7）と一致しているか？

---

<!-- _header: "評価" -->
<!-- _footer: "成立条件は「状態が十分統計量になること」。その見極めが適用判断のすべて" -->
## まとめ（Take-home）

- SKILL.state は「記憶の工夫」ではなく、**実行の意味論の置き換え**：履歴の蓄積 → 状態の遷移
- 数式で言えば、入力を $A_t = (P, \Sigma_t, O_t)$ に固定し、推論を $\Delta\Sigma_t$ を作るための中間計算に格下げしたこと
- 実験の核心は実験5：**同じ短さでも、切り捨て・統計的圧縮は崩壊し、構造化状態だけが 0.94 を保った**
- 成立条件は「状態が十分統計量になること」。この前提の見極めが、適用判断のすべて

<div class="src">根拠：§6 Conclusion、§5.6、§7</div>

---

# 付録

## 付録1：主要数値の早見表

| 実験 | 条件 | SKILL.state | 最も比べたい相手 |
|---|---|---|---|
| 実験1 | Warehouse T=200 | 0.94／約12万トークン | Memory 0.84／約618万 |
| 実験1 | Warehouse T=100 | 累積 65,408 | Stateful 1,062,387（16.2倍差） |
| 実験2 | ノイズ50件／ターン | 0.98 | Prompt 0.53 |
| 実験3 | 外部ドリフト | 回復 0ステップ | 履歴型 5〜8ステップ |
| 実験4 | InterCode CTF | 54.2% | Memory 46.4%（+7.8pt） |
| 実験4 | τ-Bench Retail | 58.3% | Stateful 51.7% |
| 実験4 | τ-Bench Airline | 32.4% | Stateful 28.1% |
| 実験5 | 予算統一 T=100 | 0.94 | Truncated 0.18／LLMLingua 0.22 |

<div class="src">根拠：Table 1〜5</div>

---

## 付録2：用語集

| 用語 | 意味 |
|---|---|
| 実行状態 $\Sigma_t$ | 各ステップで保持される構造化された現在の実行状態。履歴全体ではなく、これだけが次へ渡る |
| 状態更新 $\Delta\Sigma_t$ | 検証を経て $\Sigma_t$ へ適用される構造化された更新（JSON辞書のキー変更と削除、null＝削除） |
| コンテキスト汚染 | 古くなった観測や推論が履歴に残り続け、現在の判断を誤らせる失敗の形 |
| 十分統計量 | 過去のうち将来に関わる情報をすべて担う表現。これが成り立つとき履歴の破棄は無損失 |
| スキーマ | 状態が持つべき項目と型の定義。ドメインごとに1回作る |
| ロールバック＋リトライ | 不正なパッチを状態へ反映せず差し戻し、再生成させる安全弁 |
| SkillExecBench | 決定論的な正解遷移を持つ診断用テストベッド（Warehouse／Software Repository） |
| τ-Bench | 企業向け顧客対応のツール使用ベンチマーク（Retail／Airline） |

---

## 付録3：理解度チェック（1/2）

**Q1.** SKILL.state で、ステップをまたいで保持されるのはどれか？
- A. 推論過程 $R_t$ の全文　B. 構造化された実行状態 $\Sigma_t$　C. 観測の履歴全文

**Q2.** 実験5（予算統一）で Truncated と LLMLingua が崩壊した理由として、論文の説明に合うのはどれか？
- A. プロンプトが長すぎた　B. 意味的に重要な情報まで失われた　C. モデルの温度設定が高すぎた

**Q3.** 状態回復実験で、履歴型が訂正後も5〜8ターン間違い続けた主因は？
- A. 状態スキーマの型不一致　B. 古い事実がプロンプト内に残り新しい観測に勝った　C. 検証のリトライ回数不足

---

## 付録4：理解度チェック（2/2）解答

- **Q1：B** — $R_t$ は遷移が検証・適用された時点で永久に破棄される（§3.2）
- **Q2：B** — 切り捨ては初期の在庫割当を、統計的圧縮はスロット識別子を失った。「短さ」ではなく「構造」が効いた証拠（§5.6）
- **Q3：B** — 判断根拠が現在の状態だけの SKILL.state は回復0ステップだった（§5.4）

**追加の自習問い**：あなたの担当システムで「十分統計量の仮定」が崩れるのはどの場面か、§7の3分類で言い当ててみること。

---

<!-- _header: "付録" -->
## 出典と素材

- 正本：SKILL.state: Scalable Long-Horizon Agent Skills（arXiv:2608.26263v3、HTML版）https://arxiv.org/html/2608.26263v3
- 二次解説：Zenn「Google提唱の『SKILL.state』について。プロンプトに型の概念を導入」株式会社ナレッジセンス https://zenn.dev/knowledgesense/articles/ad123283bdea26
  - 採用した要素：「会話が長引くほどバカになる」という問題の言い換え、「型の概念」「現状のまとめJSON」という比喩、決定論的タスクとの相性という評価
  - 事実・数値・主張はすべて論文側で照合し、食い違う場合は論文を正とした
- 画像：Figure 1 と Table 1〜6 は論文からの切り抜き（`../images/`）。day3-method は本シリーズの説明画像
- 本デッキは試作（プロトタイプ）：スペース「論文解説」へは未反映、GitHubへも未push
