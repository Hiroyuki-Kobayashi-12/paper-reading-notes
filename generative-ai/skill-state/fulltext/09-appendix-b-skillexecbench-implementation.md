# Appendix B. SkillExecBench Implementation Details（付録B：SkillExecBench の実装詳細）

## 原文（English）

To maintain focus on the core experimental findings in Section 5, we provide the full implementation details of the SkillExecBench environments, task generation logic, and episode trajectories in this appendix.

### B.1 Environment Design

#### Environment 1: Warehouse Management

- **State Representation:** A discrete inventory mapping of 500 independent shelves (e.g., shelf_0 through shelf_499), where each shelf holds exactly one item string identifier or is null.
- **Action Space:**
  - Store <item_id> <empty_shelf_id>
  - Ship <item_id> <shelf_id>
  - Move <item_id> <old_shelf_id> <new_shelf_id>
  - Wait
- **Observation Format:** Textual alerts triggered by system events, including: Shipment arrived containing [item], Customer ordered [item], and Maintenance required on [shelf].
- **Transition Rules:** If an agent calls Store, the environment validates the shelf is empty before placing the item. If Ship is called, the item is destroyed. Invalid actions (e.g., storing an item on an occupied shelf) return a local error observation and reject the state transition.
- **Success Criterion:** The ratio of successfully executed valid actions matching the ground-truth deterministic simulation (Score = Successful Actions / Total Actionable Events).

#### Environment 2: Software Repository

- **State Representation:** A simulated Git repository tracking branch histories, file contents, active Pull Requests (PRs), and Continuous Integration (CI) test statuses.
- **Action Space:** Commit(branch, file), CreatePR(branch), Merge(pr_id), FixCI(branch), Wait.
- **Observation Format:** CI/CD webhook notifications (e.g., CI Pipeline Failed for PR #3), code review comments, and issue assignments.
- **Transition Rules:** Pushing a commit triggers a background CI evaluation transition. Merging a PR successfully transitions the master branch state and deletes the feature branch.
- **Success Criterion:** The percentage of correctly resolved feature requests merged into master without breaking CI checks.

### B.2 Task Generation

Tasks are procedurally generated using a deterministic random number generator. By seeding the generator, we guarantee that all evaluated baseline runtimes experience the exact same sequence of events, ensuring fair comparisons. The horizon length dictates the number of sequential events the agent must handle.

**Algorithm 2: Warehouse Task Generation Pseudo-code**

```
1:  seed ← 42
2:  rng ← Random(seed)
3:  gt_shelves ← {shelf_0: Null, ..., shelf_499: Null}
4:  events ← []
5:  for i = 1 to Horizon do
6:    available ← FindEmptyShelves(gt_shelves)
7:    occupied ← FindOccupiedShelves(gt_shelves)
8:    possible_events ← [Receive]
9:    if occupied is not empty then
10:     possible_events.append(Order, Maintenance)
11:   end if
12:   event_type ← rng.choice(possible_events)
13:   events.append(ConstructObservation(event_type))
14:   UpdateGroundTruth(gt_shelves, event_type)
15: end for
16: return events
```

### B.3 Example Episode Trajectory

To illustrate the execution flow, below is a concrete, single-turn trajectory for the SKILL.state runtime operating in the Warehouse environment.

**1. Observation Received (Environment → LLM)**

```
Latest Observation: Customer ordered item_12.
```

**2. LLM Processing (LLM Internal)**

```
Reasoning:
The customer ordered item_12. I need to ship it.
I will check my Skill Execution State to locate it.
Looking at the state schema, item_12 is located on shelf_42.
I must generate a Ship action and update my state to remove it from shelf_42.
```

**3. State Update and Action Generation (LLM → Runtime)**

```json
{
  "state_patch": {
    "inventory": {
      "shelf_42": null
    }
  },
  "action": "Ship item_12 shelf_42"
}
```

**4. Next Observation (Environment → LLM)**

```
Latest Observation:
Success: Shipped item_12 from shelf_42.
```

## 直訳

Section 5 の中核的な実験的知見に焦点を維持するために、我々は SkillExecBench の環境、タスク生成ロジック、エピソード軌跡（episode trajectories）の完全な実装詳細をこの付録に提供する。

### B.1 環境設計（Environment Design）

#### Environment 1：倉庫管理（Warehouse Management）

- **状態表現（State Representation）：** 500個の独立した棚（例：shelf_0 から shelf_499）の離散的な在庫マッピング。各棚は正確に1つのアイテム文字列識別子を保持するか、null である。
- **行動空間（Action Space）：**
  - Store <item_id> <empty_shelf_id>（空の棚へ格納）
  - Ship <item_id> <shelf_id>（棚から出荷）
  - Move <item_id> <old_shelf_id> <new_shelf_id>（棚間を移動）
  - Wait（待機）
- **観測形式（Observation Format）：** システムイベントによってトリガーされるテキストのアラート。「Shipment arrived containing [item]（[item] を含む出荷が到着した）」「Customer ordered [item]（顧客が [item] を注文した）」「Maintenance required on [shelf]（[shelf] にメンテナンスが必要）」を含む。
- **遷移ルール（Transition Rules）：** エージェントが Store を呼ぶと、環境はアイテムを置く前に棚が空であることを検証する。Ship が呼ばれると、アイテムは破棄（destroyed）される。無効な行動（例：占有された棚への格納）は、ローカルなエラー観測を返し、状態遷移を拒否する。
- **成功基準（Success Criterion）：** 正解の決定論的シミュレーションに一致する、成功裏に実行された有効な行動の比率（Score = Successful Actions / Total Actionable Events）。

#### Environment 2：ソフトウェアリポジトリ（Software Repository）

- **状態表現：** ブランチの履歴、ファイルの内容、アクティブな Pull Requests（PRs）、継続的インテグレーション（CI: Continuous Integration）のテストステータスを追跡する、シミュレートされた Git リポジトリ。
- **行動空間：** Commit(branch, file)、CreatePR(branch)、Merge(pr_id)、FixCI(branch)、Wait。
- **観測形式：** CI/CD ウェブフック通知（例：CI Pipeline Failed for PR #3）、コードレビューコメント、Issue の割り当て。
- **遷移ルール：** コミットのプッシュは、バックグラウンドの CI 評価遷移をトリガーする。PR を正常にマージすると、master ブランチの状態が遷移し、フィーチャーブランチ（feature branch）は削除される。
- **成功基準：** CI チェックを壊すことなく master へマージされた、正しく解決された機能リクエスト（feature requests）の割合。

### B.2 タスク生成（Task Generation）

タスクは、決定論的な乱数生成器（deterministic random number generator）を用いて手続き的に生成される。生成器にシード（seeding）を与えることで、評価されるすべてのベースラインランタイムが正確に同じイベント列を経験することを保証し、公正な比較（fair comparisons）を確保する。ホライズンの長さが、エージェントが処理しなければならない逐次イベントの数を決定する。

**Algorithm 2：倉庫タスク生成の疑似コード**

```
1:  seed ← 42
2:  rng ← Random(seed)（乱数生成器）
3:  gt_shelves ← {shelf_0: Null, ..., shelf_499: Null}（正解の棚状態）
4:  events ← []
5:  for i = 1 to Horizon do
6:    available ← FindEmptyShelves(gt_shelves)（空の棚を探す）
7:    occupied ← FindOccupiedShelves(gt_shelves)（占有された棚を探す）
8:    possible_events ← [Receive]（受入）
9:    if occupied is not empty then
10:     possible_events.append(Order, Maintenance)（注文、メンテナンス）
11:   end if
12:   event_type ← rng.choice(possible_events)
13:   events.append(ConstructObservation(event_type))（観測を構成）
14:   UpdateGroundTruth(gt_shelves, event_type)（正解を更新）
15: end for
16: return events
```

### B.3 エピソード軌跡の例（Example Episode Trajectory）

実行フローを説明するために、以下に、Warehouse 環境で動作する SKILL.state ランタイムの具体的な1ターンの軌跡を示す。

**1. 観測の受信（環境 → LLM）**

```
Latest Observation: Customer ordered item_12.（最新の観測：顧客が item_12 を注文した）
```

**2. LLM の処理（LLM 内部）**

```
Reasoning:（推論）
The customer ordered item_12. I need to ship it.（顧客が item_12 を注文した。出荷しなければならない）
I will check my Skill Execution State to locate it.（Skill Execution State を確認して場所を特定する）
Looking at the state schema, item_12 is located on shelf_42.（状態スキーマを見ると、item_12 は shelf_42 にある）
I must generate a Ship action and update my state to remove it from shelf_42.（Ship 行動を生成し、状態を更新して shelf_42 から取り除かなければならない）
```

**3. 状態更新と行動生成（LLM → ランタイム）**

```json
{
  "state_patch": {
    "inventory": {
      "shelf_42": null
    }
  },
  "action": "Ship item_12 shelf_42"
}
```

**4. 次の観測（環境 → LLM）**

```
Latest Observation:
Success: Shipped item_12 from shelf_42.（成功：item_12 を shelf_42 から出荷した）
```

## 章まとめ

- Warehouse 環境：500棚の離散在庫。各棚は1アイテムか null。Store は空棚検証つき、Ship でアイテムは破棄され、無効な行動はエラー観測を返して遷移が拒否される。
- Software Repository 環境：ブランチ履歴・ファイル内容・PR・CIステータスを持つ模擬 Git。コミットで CI 評価が走り、PR マージで master が遷移しフィーチャーブランチは削除される。
- タスクはシードつき決定論的乱数で手続き生成され、全ランタイムが同一のイベント列を経験する（Algorithm 2、seed=42）。
- B.3 の具体例では、「Customer ordered item_12」という観測から、状態で shelf_42 を特定し、`shelf_42: null` の state_patch と `Ship item_12 shelf_42` を返す1ターンの流れが示される。

## 確認メモ

- Algorithm 2 の疑似コードは、arXiv HTML のテキスト抽出では行が圧縮されて取得されたため、原文の行構成（16行）に復元して再現した。行単位の厳密な一致が必要な場合は arXiv HTML 版（Appendix B.2）を確認すること。
