# Appendix A. Runtime Prompts（付録A：ランタイムプロンプト）

## 原文（English）

This appendix provides the exact system prompts used by the four evaluated runtimes. To ensure reproducibility, all prompts are presented exactly as they were dynamically constructed and formatted in the benchmark execution loop.

### A.1 Prompt Runtime (ReAct-style)

```
Instructions: {skill.instructions}

History:
Observation: {history[0].observation}
Reasoning & Action: {history[0].response}
[... Appends all previous observations and actions ...]
Latest Observation: {observation}
Generate your next reasoning and action (format 'Action: <cmd>'):
```

### A.2 Memory-Augmented Runtime

```
Instructions: {skill.instructions}

Summarized History: {summary_string_of_past_steps}

Recent History:
Observation: {recent_observations[0]}
Response: {recent_responses[0]}
[... Appends the 3 most recent turns ...]
Latest Observation: {observation}
Generate your next reasoning and action (format 'Action: <cmd>'):
```

### A.3 Stateful Runtime (LangGraph-style)

```
Instructions: {skill.instructions}

Current State:
{json.dumps(state, indent=2)}

History:
Observation: {history[0].observation}
Response: {history[0].response}
[... Appends all previous observations and actions ...]
Latest Observation: {observation}
Update the state if necessary, provide reasoning, and output 'Action: <cmd>'.
To update state, use the format: StateUpdate: {"key": "value"}
```

### A.4 SKILL.state Runtime

```
Instructions: {skill.instructions}

Skill Execution State: '''json
{json.dumps(state, separators=(',', ':'))}

Latest Observation: {observation}

Provide your response with:
1. Step-by-step reasoning (will be discarded after execution)
2. A JSON block fenced with json ... containing both your State Patch and your Action. The JSON block MUST have exactly these two keys: {"state_patch": {<dict: your state updates, set keys to null to delete>}, "action": "<string: the exact command you want to execute>"}
```

Note: The skill.instructions placeholder dynamically injects the task-specific system prompt (e.g., the agent's persona, the available action space, and the environment rules). This ensures that across all runtime evaluations, the agent receives the exact same baseline instructions, isolating context management as the only independent variable.

## 直訳

この付録は、評価された4つのランタイムで使用された正確なシステムプロンプト（system prompts）を提供する。再現性（reproducibility）を確保するために、すべてのプロンプトは、ベンチマークの実行ループにおいて動的に構成され整形された通りの形で正確に提示されている。

### A.1 Prompt ランタイム（ReAct 方式）

```
Instructions: {skill.instructions}（指示：スキルの指示）

History:（履歴）
Observation: {history[0].observation}（観測）
Reasoning & Action: {history[0].response}（推論と行動）
[... 過去のすべての観測と行動を追記する ...]
Latest Observation: {observation}（最新の観測）
Generate your next reasoning and action (format 'Action: <cmd>'):（次の推論と行動を生成せよ（書式は 'Action: <cmd>'））
```

### A.2 メモリ拡張ランタイム（Memory-Augmented Runtime）

```
Instructions: {skill.instructions}

Summarized History: {summary_string_of_past_steps}（要約された履歴：過去ステップの要約文字列）

Recent History:（直近の履歴）
Observation: {recent_observations[0]}
Response: {recent_responses[0]}
[... 直近3ターンを追記する ...]
Latest Observation: {observation}
Generate your next reasoning and action (format 'Action: <cmd>'):
```

### A.3 Stateful ランタイム（LangGraph 方式）

```
Instructions: {skill.instructions}

Current State:（現在の状態）
{json.dumps(state, indent=2)}

History:
Observation: {history[0].observation}
Response: {history[0].response}
[... 過去のすべての観測と行動を追記する ...]
Latest Observation: {observation}
Update the state if necessary, provide reasoning, and output 'Action: <cmd>'.（必要なら状態を更新し、推論を示し、'Action: <cmd>' を出力せよ）
To update state, use the format: StateUpdate: {"key": "value"}（状態を更新するには書式 StateUpdate: {"key": "value"} を使うこと）
```

### A.4 SKILL.state ランタイム

```
Instructions: {skill.instructions}

Skill Execution State: '''json（スキル実行状態）
{json.dumps(state, separators=(',', ':'))}

Latest Observation: {observation}

Provide your response with:（応答には次を含めること）
1. Step-by-step reasoning (will be discarded after execution)（ステップごとの推論（実行後に破棄される））
2. A JSON block fenced with json ... containing both your State Patch and your Action. The JSON block MUST have exactly these two keys: {"state_patch": {<dict: your state updates, set keys to null to delete>}, "action": "<string: the exact command you want to execute>"}（State Patch と Action の両方を含む、json で囲まれた JSON ブロック。この JSON ブロックは正確に次の2つのキーを持たなければならない：{"state_patch": {<辞書：状態の更新。削除するキーは null を設定>}, "action": "<文字列：実行したい正確なコマンド>"}）
```

注記：skill.instructions プレースホルダは、タスク固有のシステムプロンプト（例：エージェントのペルソナ、利用可能な行動空間、環境のルール）を動的に注入する。これにより、すべてのランタイム評価にわたって、エージェントは正確に同じベースラインの指示を受け取り、コンテキスト管理（context management）が唯一の独立変数（independent variable）として分離されることが保証される。

## 章まとめ

- 評価した4ランタイム（ReAct型、メモリ拡張型、Stateful型、SKILL.state）の正確なシステムプロンプトテンプレートを、再現性のためにそのまま収録した付録。
- 構造の差は明確で、ReAct は全履歴、メモリ型は要約＋直近3ターン、Stateful は状態ブロック＋全履歴、SKILL.state は状態（JSON）＋最新観測のみを渡す。
- SKILL.state の応答形式は「破棄される推論」と、state_patch と action の2キーだけを持つ JSON ブロックに固定されている。
- skill.instructions は全ランタイム共通で動的に注入され、コンテキスト管理だけが独立変数になるよう統制されている。

## 確認メモ

- プロンプトテンプレートのコードブロックは、arXiv HTML のテキスト抽出では文字間に空白が挿入される形で取得されたため、本ファイルでは原文の意図に沿って空白・引用符を正規化して再現した。空白単位の完全な一致が必要な場合は、arXiv HTML 版（Appendix A）のコードブロック表示を直接確認すること。
