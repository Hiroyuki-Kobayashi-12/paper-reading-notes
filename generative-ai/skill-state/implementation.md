# SKILL.state — 実装の観点のまとめ（初版）

**論文：** SKILL.state: Scalable Long-Horizon Agent Skills（Badhe et al., arXiv:2608.26263v2）
**状態：** 完成版（Day 5・2026-12-07 総括）。Day 3 初版に Day 4・Day 5 の内容を反映して完成させた。
**根拠：** 各項目の出典は `fulltext/` の対訳ファイルにリンクする。数値はすべて論文原文と照合済み。

## 公式実装

- 論文の全文対訳（Abstract〜§7、付録A〜D、参考文献）を確認した限り、**公式GitHubリポジトリへのリンクの記載はない**。そのため本ファイルには実装リンクを載せていない。ただし付録Aに4ランタイム分のプロンプトが原文のまま載っており、プロンプト・レベルでの再現はそこから可能。
- 参照：[arXiv:2608.26263](https://arxiv.org/abs/2608.26263)（HTML版を正本として照合）

## 再現するときの要点

### 実行ループ（Algorithm 1）

1ステップは次の9操作の繰り返し（[§3](fulltext/03-skill-state.md)、Algorithm 1）。

1. 手順仕様 `P` と初期状態 `Σ₀` を受け取る
2. `t = 0, …, T` で繰り返す
3. 最新の観測 `O_t` を受け取る
4. プロンプト `(P, Σ_t, O_t)` を構築する
5. LLM に `(R_t, ΔΣ_t, a_t)` を生成させる
6. `ΔΣ_t` を検証する（決定的検証）
7. `Σ_{t+1} ← Σ_t ⊕ ΔΣ_t`
8. `a_t` を実行する
9. ループへ戻る

核となる制約は、プロンプトに含めるのが **`(P, Σ_t, O_t)` の3つだけ** という点。過去の観測・行動・推論トレースは渡さない。

### プロンプトの実物（付録 A.4）

SKILL.state 用のプロンプトテンプレートは次の通り（[付録A](fulltext/08-appendix-a-runtime-prompts.md)）。

```
Instructions: {skill.instructions}
Skill Execution State: ```json
{json.dumps(state, separators=(',', ':'))}
Latest Observation: {observation}
Provide your response with:
1. Step-by-step reasoning (will be discarded after execution)
2. A JSON block fenced with ```json ... ``` containing both your State Patch and your Action.
   The JSON block MUST have exactly these two keys:
   { "state_patch": { <dict: your state updates, set keys to null to delete> },
     "action": "<string: the exact command you want to execute>" }
```

- JSON ブロックはちょうど2キー（`state_patch` と `action`）だけ。余計なキーは許されない設計。
- 推論は「破棄される」ことがプロンプト内で LLM 自身に明示されている。
- `{skill.instructions}` にはタスク固有のシステムプロンプト（ペルソナ、使えるアクション、環境ルール）が動的に注入される。4ランタイムすべてに同じベース指示が与えられるため、比較されているのは純粋に「文脈管理の方法」だけである。

### 状態更新のセマンティクス

- `Σ_{t+1} = Σ_t ⊕ ΔΣ_t`（式 (4)）。`⊕` は null 削除セマンティクス付きの辞書マージ演算子。
- 削除は「キーの値を `null` にする」パッチで行う。例：`"shelf_42": null` で shelf_42 から item_12 がなくなったことを反映する（[付録B.3](fulltext/09-appendix-b-skillexecbench-implementation.md)）。
- 推論トレース `R_t` はステップ内では完全に使われるが、検証・適用後は永久に破棄され、後続のプロンプトには現れない。
- `ΔΣ_t` は適用前にランタイムが決定的に検証する。壊れたパッチは状態を汚さず、ロールバック・リトライになる（§7「限界」より）。

### スキーマ設計

- スキーマは**タスクごとではなくドメインごとに一度だけ作る**。スキーマの所有権はモデルではなくランタイム側にある。
- 例：InterCode CTF では100件すべての課題で単一の静的5フィールド・スキーマを再利用する（`discovered_flags`, `tested_hypotheses`, `active_files`, `working_dir`, `cmd_summary`）。
- 倉庫環境では、状態は500棚（shelf_0〜shelf_499）の在庫マッピングで、各棚はアイテムID文字列1つか `null`。

## データと前処理

### SkillExecBench（合成ベンチマーク、[§4](fulltext/04-evaluation-benchmarks.md)・[付録B](fulltext/09-appendix-b-skillexecbench-implementation.md)）

| 環境 | 状態 | 行動空間 | 観測 |
|---|---|---|---|
| 倉庫管理 | 500棚の在庫マッピング（各棚はアイテムID1つか `null`） | `Store <item_id> <empty_shelf_id>` / `Ship <item_id> <shelf_id>` / `Move <item_id> <old_shelf_id> <new_shelf_id>` / `Wait` | 到着・注文・メンテナンスのアラート文 |
| ソフトウェアリポジトリ | ブランチ履歴・ファイル内容・PR・CIテストステータスの模擬Git | `Commit(branch, file)` / `CreatePR(branch)` / `Merge(pr_id)` / `FixCI(branch)` / `Wait` | CI/CD webhook通知、レビューコメント、issue割当 |

- タスク生成は決定論的乱数生成器で、**seed 42**（Algorithm 2）。全ベースラインがまったく同じイベント列を経験するため、公平な比較になる。
- 成功基準（倉庫）：正解の決定論的シミュレーションに一致した有効行動の比率（Score = Successful Actions / Total Actionable Events）。
- 無効な行動（例：占有された棚への格納）はローカルなエラー観測を返し、状態遷移を拒否する。
- ノイズ実験（[付録C](fulltext/10-appendix-c-noise-construction.md)）：1ターンあたり5 / 20 / 50件の妨害イベント（システムテレメトリ、無関係なgit活動、ルール上書き）を注入する。

### 公開ベンチマーク（[§5.5](fulltext/05-experiments-and-results.md)）

- InterCode CTF（100課題）、Sierra τ-Bench（Retail / Airline）。
- SKILL.state の結果（Gemini-3-Flash）：InterCode CTF pass@1 54.2%、τ-Bench Retail 58.3%、Airline 32.4%。いずれも3ベンチマークで首位。

## 主要ハイパーパラメータと実験設定（[§5.1](fulltext/05-experiments-and-results.md)）

| 項目 | 値 |
|---|---|
| 基盤モデル | Gemini-3-Flash、Gemma-4-31B-it、Qwen-3-8B-it |
| デコーディング | temperature **0.0**、top-p **1.0**（全実行で決定論的再現性を確保） |
| 実行ホライズン | T = 10〜200 ステップ |
| 合成実験のシード | 5つの異なる procedural generator seed、平均 ± 標本標準偏差で報告 |
| 有意性 | T ≥ 50 での差は paired t-test で p < 0.01 |
| プロンプトサイズ（倉庫） | SKILL.state は約1,736〜1,905トークンで平坦（Tによらず有界） |
| 累積トークン（T=200、倉庫） | SKILL.state 122,384・精度0.94 ／ ReAct 2,608,755・精度0.74 |

## つまずきどころ

1. **状態パッチの上書きミスが最大の失敗要因。** オープンウェイトモデル（Gemma-4-31B、T=100、スコア0.42）のエラー分類（[§5.7](fulltext/05-experiments-and-results.md)）：早期の状態上書き・削除 68%、スキーマ理解・型強制の不一致 20%、JSON構文・書式ミス 12%。「既存キーを省略してしまう」のではなく「差分（パッチ）として出す」実装にすること。将来の改善方向として constrained decoding（制約付きデコーディング）が示唆されている。
2. **スキーマは事前に決めておくこと。** スキーマが事前に決められないドメインや、観測時の関連性に気づかず状態に入れ損ねた場合は、計算量の保証の前提（Σ_t が十分統計量であること）が崩れる（§3.3、[§7](fulltext/07-limitations.md)）。これが Day 5 で確認した本論文の限界の核心である。
3. **検証はランタイム側、提案はモデル側。** LLM の出力をそのまま状態にしないこと。スキーマ外のキーや型不一致は検証で弾き、ロールバック・リトライする設計にする。
4. **履歴を「補助」として残さないこと。** LangGraph 風（Stateful）も構造化状態を持つが、会話履歴の全文も併せて渡すため、履歴が推論の基盤に残る。SKILL.state の効果は「状態を履歴の代わりにし、履歴そのものを捨てる」ところにある（[付録A](fulltext/08-appendix-a-runtime-prompts.md) の A.3 との比較）。
5. **比較実験ではイベント列を固定すること。** ベースライン比較の公平性は seed 42 の決定論的タスク生成に依存する。シードを変えるとイベント列が変わる。
6. **ノイズは状態パッチ生成時に落とす。** 妨害イベント（無関係なテレメトリ等）は `ΔΣ_t` に入れなければ後続プロンプトに入らない、というのがノイズ頑健性（T=50で ≥0.97 を維持）の仕組み。観測をそのまま履歴に残す設計ではこの効果は出ない。

## 限界と適用範囲（Day 5、[§7](fulltext/07-limitations.md)）

SKILL.state の設計は「実行状態を将来の実行に対する十分統計量にできる」という仮定の上に立つ。成り立てば履歴破棄は無損失だが、次の3つの場面では崩れる。

1. **スキーマが事前に不明**：関連する状態構造を実行中に動的に発見しなければならない場合。
2. **観測時の関連性を見逃した**：最初に観測された時点で関連性が認識されず、状態にコミットされなかった初期の観測が、後で必要になる場合。ノイズ除去のフィルタリングは両刃の剣で、捨てた情報は取り戻せない。
3. **履歴自体が目的**：監査、出所のデバッグ、過去の行動の説明のように、相互作用履歴が目標出力そのものである場合。

その他の適用範囲の注意点：

- **タスクの前提そのものが消滅する失敗は救えない。** 倉庫のシナリオ D（Canceled Order）と Software Repository のシナリオ C（PR Closed）は SKILL.state を含む全ランタイムが失敗（[§5.4](fulltext/05-experiments-and-results.md)、[付録D](fulltext/11-appendix-d-additional-results.md)）。状態回復は「正しい状態」を取り戻す仕組みで、「タスクの意味」を取り戻す仕組みではない。
- **現在の実装は単一エージェントのみ。** マルチエージェントへの拡張は発想として自然（共有状態を中心的な調整基盤にする）だが、同時書き込みに対するマージ演算子 $\oplus$ の決定論的な競合解決セマンティクスは未検証。
- **小モデルの弱点は推論能力ではなく構造化出力への準拠。** Gemma-4-31B-it のエラー分類（T=100、スコア 0.42）：早期の状態上書き／削除 68%、スキーマ理解／型強制 20%、JSON 構文／書式ミス 12%。今後の方向として文法制約付きデコーディング（grammar-constrained decoding）の統合が示されている。
- **小モデルでは精度の絶対値が大きく落ちる。** 付録 D の Table 7（Gemma-4-31B-it、倉庫、T=100）では SKILL.state のスコアは 0.42 と Stateful と並び、Table 8（Qwen-3-8B-it、倉庫、T=100）では 0.34 が最良だが全体に低い。トークン削減の効果は保たれるが、精度面の優位は小さい。

## 根拠にした章

- [§6 Conclusion](fulltext/06-conclusion.md) — 結論の3点（$\mathcal{O}(1)$ プロンプト、$\mathcal{O}(T)$ 累積トークン、精度改善とコスト削減の両立）
- [§7 Limitations](fulltext/07-limitations.md) — 十分統計量の仮定が崩れる3場面、単一エージェントの範囲、制約付きデコーディング
- [§3 SKILL.state（手法）](fulltext/03-skill-state.md) — 実行ループ、状態更新、計算量
- [§4 評価ベンチマーク](fulltext/04-evaluation-benchmarks.md) — SkillExecBench の2環境
- [§5 実験と結果](fulltext/05-experiments-and-results.md) — 実験設定、ハイパーパラメータ、結果、エラー分類
- [付録A Runtime Prompts](fulltext/08-appendix-a-runtime-prompts.md) — プロンプト実物（A.4）
- [付録B SkillExecBench 実装詳細](fulltext/09-appendix-b-skillexecbench-implementation.md) — 環境設計、タスク生成（seed 42）、実行例
- [付録C ノイズ構築](fulltext/10-appendix-c-noise-construction.md) — 妨害イベントの作り方
