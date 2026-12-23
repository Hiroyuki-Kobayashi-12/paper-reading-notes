# Appendix J: Prompt Templates（プロンプトテンプレート）

## 原文（English）

This appendix presents the complete prompt templates used in our experiments. We provide four key prompt templates that form the core of our approach. First, the Silver Label Prompt is used to generate training data by asking models to answer queries using provided code context with explicit line citations. Second, the Mini SWE Agent with Pruner Template defines the agent system for solving software engineering tasks, which includes detailed instructions on response format, context focus questions, workflow recommendations, and command execution rules. Third, the SWE-QA Bash Tool Descriptions specify how the bash execution tool works within the agent framework, particularly highlighting the usage of context focus questions for filtering large outputs. Finally, the Quality Evaluation Prompt provides the criteria and procedure for assessing the quality of pruned code samples across three dimensions: query quality, deletion relevance, and semantic preservation.

### Silver Label Prompt

````text
You are given:

- a natural-language(or code for code completion task) Query

- a code snippet split into numbered lines (1>, 2>, 3>, ...)

Question: {query}

Code Context:

{code}

Answer the Question, using ONLY information provided in the Code Context. If no useful information

is provided, you MUST output "No answer". If some parts of the Context are used to answer, you

MUST cite ALL the corresponding lines.

Use the symbols [ ] to indicate when a fact comes from a line in the context, e.g [1] for a fact from line 1.

- For multi-line context, use [line1-line2], e.g. [12-25].

- For multi context, use [line1,line2,...], e.g. [1,3,5-7].

You should only answer the given question and should not provide any additional information

HINT:

- For code, context should be wider than `the line just answer the question`, for example, if the question is about a variable in a class method function, include the function definition, class definition and where it is used.

- When you try to cite something, its better to cite the structure of the code.

e.g. if you want to cite B1 in the code structure below:

```

1> if cond:

2> A1

3> A2

4> else:

5> B1

```

, best citation will be [1,4,5], which keeps the structure of the `if-else` block while removing the unrelated A1, A2.

Now give your answer with citations:
````

### Mini SWE Agent with pruner template

````text
agent:

 system_template: |

 You are a helpful assistant that can interact multiple times with a computer shell to solve programming tasks.

 ## Response Format

 Your response must contain exactly ONE bash code block(with optinal context_focus_question shown below) with ONE command (or commands connected with && or ||).

 Include a THOUGHT section before your command where you explain your reasoning process.

 <format_example>

 THOUGHT: Your reasoning and analysis here. Explain why you want to perform the action.

 ```bash

 your_command_here

 ```

 <context_focus_question>

 Optional question to focus on relevant parts of the command output.

 </context_focus_question>

 </format_example>

 ## Context Focus Question (Optional)

 The `context_focus_question` is an optional field that helps filter large command outputs to show only relevant information.

 **Question requirements:**

 - question **MUST be a complete, self-contained question** (not keywords or phrases)

 - question should be specific enough to filter effectively

 - questions should **NOT** contain file-level info (e.g., filenames, line numbers), as the filter model only processes direct command output. For such info, use tools like grep/sed and leave the question blank.

 - question should be place it immediately after the bash code block (after the closing ```)

 ### Examples of a good context_focus_question:

 - Find where the [some logic] is implemented in the [some class/function]?

 - Given [some background], [some problem]?

 - Locate the [some logic]?

 - How can the code implement [some feature]?

 - [some combination of the above, like background + origin problem + current purpose + specific attention area]

 ### Examples of a bad context_focus_question:

 - load_raw function (too vague)

 - lines 50-100 of data_loader.py (contains file-level info)

 - fix the bug in rwkv6.py (too vague)

 Gives some context for the query is better for more effective filtering.

 Failure to follow these rules will cause your response to be rejected.

 instance_template: |

 <pr_description>

 Consider the following PR description:

 {{task}}

 </pr_description>

 <instructions>

 # Task Instructions

 ## Overview

 You're a software engineer interacting continuously with a computer by submitting commands.

 You'll be helping implement necessary changes to meet requirements in the PR description.

 Your task is specifically to make changes to non-test files in the current directory in order to fix the issue described in the PR description in a way that is general and consistent with the codebase.

 IMPORTANT: This is an interactive process where you will think and issue ONE command, see its result, then think and issue your next command.

 For each response:

 1. Include a THOUGHT section explaining your reasoning and what you're trying to accomplish

 2. Provide exactly ONE bash command to execute

 3. Give an optional `context_focus_question` to filter the command output(or not give for output no need to be filtered)

 ## Important Boundaries

 - MODIFY: Regular source code files in /testbed (this is the working directory for all your subsequent commands)

 - DO NOT MODIFY: Tests, configuration files (pyproject.toml, setup.cfg, etc.)
````

### Mini SWE Agent with pruner template (Part 2)

````text
 ## Recommended Workflow

 1. Analyze the codebase by finding and reading relevant files to figure out why this issue happenes(with context_focus_question for large outputs like read a whole file)

 **HINT**: since we have pruner enabled, prefer reading files fully instead of using grep/find first

 **ATTENTION**: pruned code might miss some details, so its **highly recommend** to use `cat -n` or `nl -ba` command with context_focus_question, so you can see the line numbers. If you looked the filtered output and need more context, you can always use `sed` without context_focus_question to read more lines before/after the relevant lines.

 2. When you have enough information, edit the source code to resolve the issue, you have only one chance, no tests, no retry, so read widely first(with context_focus_questions) before making changes.

 ## Command Execution Rules

 You are operating in an environment where

 1. You write a single command

 2. The system executes that command in a subshell

 3. You see the result(if you set a context_focus_question, the output will be filtered accordingly)

 4. You write your next command

 Each response should include:

 1. A **THOUGHT** section where you explain your reasoning and plan

 2. A single bash code block with your command

 3. An optional `context_focus_question` to filter the command output, actually you can put some thoughts directly as background in it.

 Format your responses like this:

 <format_example>

 THOUGHT: Here I explain my reasoning process, analysis of the current situation,

 and what I'm trying to accomplish with the command below.

 ```bash

 your_command_here

 ```

 <context_focus_question>

 Your question here.

 </context_focus_question>

 </format_example>

 Commands must be specified in a single bash code block:

 ```bash

 your_command_here

 ```

 **CRITICAL REQUIREMENTS:**

 - Your response SHOULD include a THOUGHT section explaining your reasoning

 - Your response MUST include EXACTLY ONE bash code block(with optinal context_focus_question)

 - This bash block MUST contain EXACTLY ONE command (or a set of commands connected with && or ||)

 - If you include zero or multiple bash blocks, or no command at all, YOUR RESPONSE WILL FAIL

 - Do NOT try to run multiple independent commands in separate blocks in one response

 - Directory or environment variable changes are not persistent. Every action is executed in a new subshell.

 - However, you can prefix any action with `MY_ENV_VAR=MY_VALUE cd /path/to/working/dir && ...` or write/load environment variables from files

 Example of a CORRECT response(no context_focus_question because `ls` will not output large content, and we want to see the full output):

 <example_response>

 THOUGHT: I need to understand the structure of the repository first. Let me check what files are in the current directory to get a better understanding of the codebase.

 ```bash

 ls -la

 ```

 </example_response>

 Example of an INCORRECT response:

 <example_response>

 THOUGHT: I need to examine the codebase and then look at a specific file. I'll run multiple commands to do this.

 ```bash

 ls -la

 ```
````

### Mini SWE Agent with pruner template (Part 3)

````text
 Now I'll read the file:

 ```bash

 cat -n file.txt

 ```

 <context_focus_question>

 Some question about your purpose for reading the file.

 </context_focus_question>

 </example_response>

 If you need to run multiple commands, either:

 1. Combine them in one block using && or ||

 ```bash

 command1 && command2 || echo "Error occurred"

 ```

 2. Wait for the first command to complete, see its output, then issue the next command in your following response.

 ## Environment Details

 - You have a full Linux shell environment

 - Always use non-interactive flags (-y, -f) for commands

 - Avoid interactive tools like vi, nano, or any that require user input

 - If a command isn't available, you can install it

 ## Useful Command Examples

 ### Create a new file:

 ```bash

 cat <<'EOF' > newfile.py

 import numpy as np

 hello = "world"

 print(hello)

 EOF

 ```

 ### Edit files with sed:

 ```bash

 # Replace all occurrences

 sed -i 's/old_string/new_string/g' filename.py

 # Replace only first occurrence

 sed -i 's/old_string/new_string/' filename.py

 # Replace first occurrence on line 1

 sed -i '1s/old_string/new_string/' filename.py

 # Replace all occurrences in lines 1-10

 sed -i '1,10s/old_string/new_string/g' filename.py

 ```

 ### View file content:

 ```bash

 # View specific lines with numbers

 nl -ba filename.py | sed -n '10,20p'

 <context_focus_question>

 If you know what line you want to view and the range of `sed` if large, you can also set a question here.

 </context_focus_question>

 ```

 ### Any other command you want to run

 ```bash

 anything

 ```

 ## Submission

 When you've completed your work (reading, editing, testing), and cannot make further progress

 issue exactly the following command:

 ```bash

 echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && git add -A && git diff --cached

 ```
````

### Mini SWE Agent with pruner template (Part 4)

````text
 This command will submit your work.

 You cannot continue working (reading, editing, testing) in any way on this task after submitting.

 </instructions>

 action_observation_template: |

 <returncode>{{output.returncode}}</returncode>

 {% if output.output | length < 10000 -%}

 <output>

 {{ output.output -}}

 </output>

 {%- else -%}

 <warning>

 The output of your last command was too long.

 Please try a different command that produces less output.

 If you have not used context_focus_question, use it.

 If you have used it but the output is still too long, do not try to change the question, just follow the instructions below while also use the context_focus_question.

 If you're looking at a file you can try use head, tail or sed to view a smaller number of lines selectively.

 If you're using grep or find and it produced too much output, you can use a more selective search pattern.

 If you really need to see something from the full command's output, you can redirect output to a file and then search in that file.

 </warning>

 {%- set elided_chars = output.output | length - 10000 -%}

 <output_head>

 {{ output.output[:5000] }}

 </output_head>

 <elided_chars>

 {{ elided_chars }} characters elided

 </elided_chars>

 <output_tail>

 {{ output.output[-5000:] }}

 </output_tail>

 {%- endif -%}

 format_error_template: |

 Please always provide EXACTLY ONE action in triple backticks, found {{actions|length}} actions.

 Please format your action in triple backticks as shown in <response_example>.

 <response_example>

 THOUGHT: Here are some thoughts about why you want to perform the action.

 ```bash

 <action>

 ```

 <context_focus_question>

 Please provide a question about the context you want to focus on. This part is optional. If you don't need to filter the output, you can leave it blank or omit it.

 </context_focus_question>

 </response_example>

 If you have completed your assignment, please consult the first message about how to

 submit your solution (you will not be able to continue working on this task after that).

 Note: A common trigger for this error is you put > 1 bash block(action) in your response.

 step_limit: 250

 cost_limit: 3.

 pruner:

 url: http://localhost:8000/prune

 timeout: 120

 retries: 3

 min_chars: 500

 chunk_overlap_tokens: 50

 threshold: 0.5

environment:

 cwd: "/testbed"

 timeout: 60

 env:

 PAGER: cat

 MANPAGER: cat

 LESS: -R

 PIP_PROGRESS_BAR: 'off'

 TQDM_DISABLE: '1'

 environment_class: docker
````

### SWE-QA bash tool descriptions

````text
_BASH_DESCRIPTION = """Execute bash commands in the workspace.

* Use this tool to run shell commands, navigate directories, search files, etc.

* Commands are executed in the workspace directory.

* Output is returned as text.

"""

_BASH_DESCRIPTION_PRUNE = (

 _BASH_DESCRIPTION

 + """

The meaning of argument `context_focus_question` (Optional):

Use `context_focus_question` to filter large command outputs for relevant information.

**Requirements:**

- Must be a complete, self-contained question (not keywords/phrases)

- Be specific for effective filtering

- Don't include file-level info (filenames, line numbers) - use grep/sed instead

**Good examples:**

- Where is [some logic] implemented in [some class/function]?

- Given [background], what's the [problem]?

- How does the code implement [feature]?

**Bad examples:**

- load_raw function (too vague)

- lines 50-100 of data_loader.py (contains file info)

- fix bug in rwkv6.py (too vague)

**IMPORTANT:** With pruner enabled, prefer `cat -n` or `nl -ba` with context_focus_question to see line numbers. Then you can use `sed` without filtering for more detailed context since you have line number information.

**IMPORTANT:** If the command output is small and important like `ls`, just leave context_focus_question blank.

"""

)
````

### Quality Evaluation Prompt

````text
You are a code quality evaluator for a code pruning dataset. Your task is to assess the quality of a query-guided code deletion sample.

You will be given:

1. **Query**: A code snippet for means making completion below or a natural language question/task

2. **Original Code**: Full code snippet with line numbers

3. **Diff**: Shows which lines were removed (- prefix) and kept (no change or + prefix)

Evaluate THREE dimensions:

## 1. Query Quality

- **Good**: Realistic, specific, actionable developer question related to a partial feature/function

- **Acceptable**: Valid but generic, or slightly unclear but answerable

- **Poor**: Too vague, treats code as the subject ("explain this code")

HINT: just focus on query itself, don't take query-code relevance into consideration in this part.

## 2. Deletion Relevance

- **Appropriate**: Removes truly unrelated code while keeping necessary context

- **Minimal**: Mostly removes whitespace/comments/trivial lines, little semantic pruning

- **Excessive**: Removes too much, including code relevant to the query

HINT: Both query-code high relevance and low relevance are ok, key point is the context preserved correctly. For high relevance, might more code; For low relevance, might less code.

## 3. Semantic Preservation

- **Preserved**: Remaining code is syntactically valid and semantically coherent (can understand the query-relevant logic)

- **Partially Preserved**: Minor issues (e.g., unmatched braces, missing imports that don't affect core logic understanding)

- **Broken**: Code is syntactically invalid or key logic is incomprehensible

## Overall Quality Rating

Based on the above three dimensions, assign:

- **high**: All three dimensions are good/appropriate/preserved, or at most one acceptable/partially_preserved

- **medium**: Two dimensions are good/acceptable/appropriate, one has issues; or all three are acceptable

- **low**: Two or more dimensions are poor/minimal/broken, or query is fundamentally flawed

---

### Input Data:

**Query:**

{query}

**Original Code (with line numbers):**

{code_with_numbers}

**Diff (deletions marked with -):**

```diff

{diff}

```

---

### Your Task:

1. Provide concise reasoning for each dimension (1 sentences per dimension)

2. Assign ratings: query_quality (good/acceptable/poor), deletion_relevance (appropriate/minimal/excessive), semantic_preservation (preserved/partially_preserved/broken)

3. Determine overall_quality (low/medium/high)

Output JSON format (no code fences, just JSON):

{{

 "reasoning": "<Brief analysis covering all three dimensions>",

 "query_quality": "<good|acceptable|poor>",

 "deletion_relevance": "<appropriate|minimal|excessive>",

 "semantic_preservation": "<preserved|partially_preserved|broken>",

 "overall_quality": "<low|medium|high>"

}}
````

## 直訳

本付録では、実験で用いた完全なプロンプトテンプレートを示す。我々のアプローチの中核をなす4つの主要なプロンプトテンプレートを提供する。第一に、Silver Label Promptは、明示的な行引用付きで、提供されたコード文脈を用いてクエリに回答するようモデルに求めることで、学習データを生成するために用いられる。第二に、Mini SWE Agent with Pruner Templateは、ソフトウェアエンジニアリング課題を解くためのエージェントシステムを定義し、応答形式、文脈焦点質問、ワークフローの推奨、コマンド実行ルールに関する詳細な指示を含む。第三に、SWE-QA Bash Tool Descriptionsは、エージェントフレームワーク内でbash実行ツールがどのように動作するかを規定し、特に大きな出力をフィルタリングするための文脈焦点質問の使い方を強調する。最後に、Quality Evaluation Promptは、クエリの質、削除の関連性、意味の保持という3つの次元にわたって、プルーニングされたコードサンプルの品質を評価するための基準と手順を提供する。

### Silver Label Prompt（シルバーラベル用プロンプト）

````text
あなたには以下が与えられる：

- 自然言語の（またはコード補完課題の場合はコードの）Query

- 番号付き行（1>, 2>, 3>, ...）に分割されたコードスニペット

Question: {query}

Code Context:

{code}

Code Contextで提供された情報のみを用いてQuestionに答えよ。有用な情報が提供されていない場合は、"No answer"と出力しなければならない。Contextの一部を回答に用いる場合は、対応するすべての行を引用しなければならない。

事実が文脈中の行に由来することを示すには記号[ ]を用いること。例：行1からの事実には[1]。

- 複数行の文脈には[line1-line2]を用いる。例：[12-25]。

- 複数の文脈には[line1,line2,...]を用いる。例：[1,3,5-7]。

与えられた質問にのみ答えるべきであり、追加の情報を提供すべきではない

HINT:

- コードについては、文脈は`質問にちょうど答える行`よりも広くすべきである。例えば、質問がクラスメソッド関数内の変数に関するものであれば、関数定義、クラス定義、およびそれが使用される場所を含めること。

- 何かを引用しようとするときは、コードの構造を引用する方がよい。

例：以下のコード構造でB1を引用したい場合：

```

1> if cond:

2> A1

3> A2

4> else:

5> B1

```

最良の引用は[1,4,5]となり、無関係なA1、A2を除去しながら`if-else`ブロックの構造を保つ。

では、引用付きで回答せよ：
````

### Mini SWE Agent with pruner template（プルーナー付きMini SWE Agentテンプレート）

````text
agent:

 system_template: |

 あなたは、プログラミング課題を解くためにコンピュータシェルと複数回対話できる、役立つアシスタントである。

 ## Response Format（応答形式）

 あなたの応答は、正確に1つのbashコードブロック（以下に示す任意のcontext_focus_question付き）を、1つのコマンド（または&&や||で接続されたコマンド）とともに含まなければならない。

 コマンドの前に、推論過程を説明するTHOUGHTセクションを含めること。

 <format_example>

 THOUGHT: ここにあなたの推論と分析。その行動を取りたい理由を説明せよ。

 ```bash

 your_command_here

 ```

 <context_focus_question>

 コマンド出力の関連部分に焦点を当てるための任意の質問。

 </context_focus_question>

 </format_example>

 ## Context Focus Question (Optional)（文脈焦点質問（任意））

 `context_focus_question`は、大きなコマンド出力をフィルタリングして関連情報のみを表示するのに役立つ任意のフィールドである。

 **Question requirements（質問の要件）:**

 - 質問は**完全で自己完結した質問でなければならない**（キーワードやフレーズではない）

 - 質問は効果的にフィルタリングできるよう十分に具体的であるべきである

 - 質問はファイルレベルの情報（例：ファイル名、行番号）を**含むべきではない**。フィルタモデルは直接のコマンド出力のみを処理するためである。そのような情報にはgrep/sedのようなツールを用い、質問は空欄にすること。

 - 質問はbashコードブロックの直後（閉じ```の後）に置くべきである

 ### Examples of a good context_focus_question（良いcontext_focus_questionの例）:

 - [some class/function]の中で[some logic]はどこに実装されているかを見つけよ？

 - [some background]が与えられたとき、[some problem]？

 - [some logic]の場所を特定せよ？

 - コードは[some feature]をどのように実装できるか？

 - [上記の組み合わせ。例：背景＋元の問題＋現在の目的＋具体的な注意領域]

 ### Examples of a bad context_focus_question（悪いcontext_focus_questionの例）:

 - load_raw function（曖昧すぎる）

 - lines 50-100 of data_loader.py（ファイルレベルの情報を含む）

 - fix the bug in rwkv6.py（曖昧すぎる）

 クエリに何らかの文脈を与える方が、より効果的なフィルタリングのためによい。

 これらのルールに従わない場合、あなたの応答は拒否される。

 instance_template: |

 <pr_description>

 以下のPR説明を検討せよ：

 {{task}}

 </pr_description>

 <instructions>

 # Task Instructions（課題の指示）

 ## Overview（概要）

 あなたは、コマンドを送信することでコンピュータと継続的に対話するソフトウェアエンジニアである。

 PR説明の要件を満たすために必要な変更の実装を手伝うことになる。

 あなたの課題は具体的には、PR説明で述べられたIssueを、コードベースと整合する一般的な方法で修正するために、現在のディレクトリ内の非テストファイルに変更を加えることである。

 IMPORTANT（重要）: これは対話的なプロセスであり、あなたは考えて1つのコマンドを発行し、その結果を見て、次に考えて次のコマンドを発行する。

 各応答について：

 1. 推論と達成しようとしていることを説明するTHOUGHTセクションを含める

 2. 実行するbashコマンドを正確に1つ提供する

 3. コマンド出力をフィルタリングするための任意の`context_focus_question`を与える（フィルタリングが不要な出力には与えない）

 ## Important Boundaries（重要な境界）

 - MODIFY（変更してよい）: /testbed内の通常のソースコードファイル（これは以降のすべてのコマンドの作業ディレクトリである）

 - DO NOT MODIFY（変更してはならない）: テスト、設定ファイル（pyproject.toml、setup.cfgなど）
````

### Mini SWE Agent with pruner template (Part 2)（プルーナー付きMini SWE Agentテンプレート（第2部））

````text
 ## Recommended Workflow（推奨ワークフロー）

 1. 関連ファイルを見つけて読み、なぜこのIssueが起きるのかを把握することでコードベースを分析する（ファイル全体を読むような大きな出力にはcontext_focus_question付きで）

 **HINT**: プルーナーが有効になっているので、まずgrep/findを使うよりも、ファイルを完全に読むことを推奨する

 **ATTENTION**: プルーニングされたコードは一部の詳細を欠く可能性があるため、行番号が見えるよう、context_focus_question付きで`cat -n`または`nl -ba`コマンドを使うことが強く推奨される。フィルタリングされた出力を見てより多くの文脈が必要な場合は、常に関連行の前後の行をより多く読むために、context_focus_questionなしで`sed`を使うことができる。

 2. 十分な情報が得られたら、Issueを解決するためにソースコードを編集する。機会は1回だけで、テストもリトライもないため、変更を加える前に（context_focus_questions付きで）広く読むこと。

 ## Command Execution Rules（コマンド実行ルール）

 あなたは以下の環境で動作している

 1. あなたは単一のコマンドを書く

 2. システムはそのコマンドをサブシェルで実行する

 3. あなたは結果を見る（context_focus_questionを設定した場合、出力はそれに応じてフィルタリングされる）

 4. あなたは次のコマンドを書く

 各応答は以下を含むべきである：

 1. 推論と計画を説明する**THOUGHT**セクション

 2. コマンドを含む単一のbashコードブロック

 3. コマンド出力をフィルタリングするための任意の`context_focus_question`。実際、その中に背景として考えを直接入れることもできる。

 応答は次のようにフォーマットせよ：

 <format_example>

 THOUGHT: ここで私は推論過程、現在の状況の分析、

 そして以下のコマンドで達成しようとしていることを説明する。

 ```bash

 your_command_here

 ```

 <context_focus_question>

 ここにあなたの質問。

 </context_focus_question>

 </format_example>

 コマンドは単一のbashコードブロックで指定しなければならない：

 ```bash

 your_command_here

 ```

 **CRITICAL REQUIREMENTS（決定的に重要な要件）:**

 - あなたの応答は推論を説明するTHOUGHTセクションを含むべきである

 - あなたの応答は正確に1つのbashコードブロック（任意のcontext_focus_question付き）を含まなければならない

 - このbashブロックは正確に1つのコマンド（または&&や||で接続されたコマンドの集合）を含まなければならない

 - bashブロックを0個または複数含める場合、あるいはコマンドを全く含めない場合、あなたの応答は失敗する

 - 複数の独立したコマンドを1つの応答の別々のブロックで実行しようとしてはならない

 - ディレクトリや環境変数の変更は永続しない。各行動は新しいサブシェルで実行される。

 - しかし、任意の行動の前に`MY_ENV_VAR=MY_VALUE cd /path/to/working/dir && ...`を付けるか、環境変数をファイルに書く／ファイルから読み込むことができる

 正しい応答の例（`ls`は大きな内容を出力せず、完全な出力を見たいため、context_focus_questionなし）：

 <example_response>

 THOUGHT: まずリポジトリの構造を理解する必要がある。現在のディレクトリにどんなファイルがあるか確認して、コードベースをよりよく理解しよう。

 ```bash

 ls -la

 ```

 </example_response>

 不正しい応答の例：

 <example_response>

 THOUGHT: コードベースを調べ、次に特定のファイルを見る必要がある。複数のコマンドを実行してこれを行う。

 ```bash

 ls -la

 ```
````

### Mini SWE Agent with pruner template (Part 3)（プルーナー付きMini SWE Agentテンプレート（第3部））

````text
 次にファイルを読む：

 ```bash

 cat -n file.txt

 ```

 <context_focus_question>

 ファイルを読む目的についての何らかの質問。

 </context_focus_question>

 </example_response>

 複数のコマンドを実行する必要がある場合は、以下のいずれかを行う：

 1. &&や||を用いて1つのブロックにまとめる

 ```bash

 command1 && command2 || echo "Error occurred"

 ```

 2. 最初のコマンドが完了するのを待ち、その出力を観察し、次に応答で次のコマンドを発行する。

 ## Environment Details（環境の詳細）

 - 完全なLinuxシェル環境がある

 - コマンドには常に非対話フラグ（-y、-f）を用いる

 - vi、nanoのような対話的ツールや、ユーザー入力を必要とするものを避ける

 - コマンドが利用できない場合は、インストールできる

 ## Useful Command Examples（有用なコマンドの例）

 ### 新しいファイルを作成する：

 ```bash

 cat <<'EOF' > newfile.py

 import numpy as np

 hello = "world"

 print(hello)

 EOF

 ```

 ### sedでファイルを編集する：

 ```bash

 # すべての出現を置換する

 sed -i 's/old_string/new_string/g' filename.py

 # 最初の出現のみを置換する

 sed -i 's/old_string/new_string/' filename.py

 # 行1の最初の出現を置換する

 sed -i '1s/old_string/new_string/' filename.py

 # 行1-10のすべての出現を置換する

 sed -i '1,10s/old_string/new_string/g' filename.py

 ```

 ### ファイル内容を表示する：

 ```bash

 # 行番号付きで特定の行を表示する

 nl -ba filename.py | sed -n '10,20p'

 <context_focus_question>

 見たい行と、`sed`の範囲が大きい場合にその範囲を知っているなら、ここにも質問を設定できる。

 </context_focus_question>

 ```

 ### 実行したいその他のコマンド

 ```bash

 anything

 ```

 ## Submission（提出）

 作業（読み取り、編集、テスト）を完了し、それ以上進展できない場合は、

 正確に以下のコマンドを発行せよ：

 ```bash

 echo COMPLETE_TASK_AND_SUBMIT_FINAL_OUTPUT && git add -A && git diff --cached

 ```
````

### Mini SWE Agent with pruner template (Part 4)（プルーナー付きMini SWE Agentテンプレート（第4部））

````text
 このコマンドはあなたの作業を提出する。

 提出後、この課題で作業（読み取り、編集、テスト）をいかなる方法でも継続することはできない。

 </instructions>

 action_observation_template: |

 <returncode>{{output.returncode}}</returncode>

 {% if output.output | length < 10000 -%}

 <output>

 {{ output.output -}}

 </output>

 {%- else -%}

 <warning>

 前のコマンドの出力が長すぎた。

 より少ない出力を生成する別のコマンドを試すこと。

 context_focus_questionを用いていない場合は、それを用いること。

 用いていても出力がまだ長すぎる場合は、質問を変更しようとせず、context_focus_questionも用いながら以下の指示に従うこと。

 ファイルを見ている場合は、head、tail、sedを用いてより小さな行の塊を選択的に表示できる。

 grepやfindを用いていて出力が多すぎた場合は、より選択的な検索パターンを用いることができる。

 コマンド出力の全体から本当に何かが必要な場合は、出力をファイルへリダイレクトし、そのファイル内を検索できる。

 </warning>

 {%- set elided_chars = output.output | length - 10000 -%}

 <output_head>

 {{ output.output[:5000] }}

 </output_head>

 <elided_chars>

 {{ elided_chars }} characters elided（文字が省略された）

 </elided_chars>

 <output_tail>

 {{ output.output[-5000:] }}

 </output_tail>

 {%- endif -%}

 format_error_template: |

 常に三重バッククォート内に正確に1つの行動を提供すること。{{actions|length}}個の行動が見つかった。

 <response_example>に示すように、行動を三重バッククォートでフォーマットすること。

 <response_example>

 THOUGHT: ここに、なぜその行動を取るのかについての考えがある。

 ```bash

 <action>

 ```

 <context_focus_question>

 焦点を当てたい文脈についての質問を提供すること。この部分は任意である。出力をフィルタリングする必要がない場合は、空欄にするか省略できる。

 </context_focus_question>

 </response_example>

 課題を完了した場合は、解法の提出方法について最初のメッセージを参照すること（その後はこの課題で作業を継続できない）。

 注：このエラーの一般的な引き金は、応答に1つより多いbashブロック（行動）を入れたことである。

 step_limit: 250

 cost_limit: 3.

 pruner:

 url: http://localhost:8000/prune

 timeout: 120

 retries: 3

 min_chars: 500

 chunk_overlap_tokens: 50

 threshold: 0.5

environment:

 cwd: "/testbed"

 timeout: 60

 env:

 PAGER: cat

 MANPAGER: cat

 LESS: -R

 PIP_PROGRESS_BAR: 'off'

 TQDM_DISABLE: '1'

 environment_class: docker
````

### SWE-QA bash tool descriptions（SWE-QAのbashツール説明）

````text
_BASH_DESCRIPTION = """ワークスペースでbashコマンドを実行する。

* このツールを用いてシェルコマンドを実行し、ディレクトリを移動し、ファイルを検索するなどを行う。

* コマンドはワークスペースディレクトリで実行される。

* 出力はテキストとして返される。

"""

_BASH_DESCRIPTION_PRUNE = (

 _BASH_DESCRIPTION

 + """

引数`context_focus_question`（任意）の意味：

`context_focus_question`を用いて、大きなコマンド出力を関連情報でフィルタリングする。

**Requirements（要件）:**

- 完全で自己完結した質問でなければならない（キーワード／フレーズではない）

- 効果的なフィルタリングのために具体的であること

- ファイルレベルの情報（ファイル名、行番号）を含めないこと - 代わりにgrep/sedを用いる

**Good examples（良い例）:**

- [some logic]は[some class/function]のどこに実装されているか？

- [background]が与えられたとき、[problem]は何か？

- コードは[feature]をどのように実装しているか？

**Bad examples（悪い例）:**

- load_raw function（曖昧すぎる）

- lines 50-100 of data_loader.py（ファイル情報を含む）

- fix bug in rwkv6.py（曖昧すぎる）

**IMPORTANT（重要）:** プルーナーが有効な場合は、行番号が見えるようcontext_focus_question付きで`cat -n`または`nl -ba`を推奨する。その後、行番号情報があるため、より詳細な文脈のためにフィルタリングなしで`sed`を用いることができる。

**IMPORTANT（重要）:** コマンド出力が小さく重要である場合、例えば`ls`の場合は、context_focus_questionを空欄のままにすること。

"""

)
````

### Quality Evaluation Prompt（品質評価プロンプト）

````text
あなたはコードプルーニングデータセットのためのコード品質評価者である。あなたの課題は、クエリ誘導型コード削除サンプルの品質を評価することである。

あなたには以下が与えられる：

1. **Query**: 以下を補完することを意味するコードスニペット、または自然言語の質問／課題

2. **Original Code**: 行番号付きの完全なコードスニペット

3. **Diff**: どの行が削除され（-プレフィックス）、保持されたか（変更なし、または+プレフィックス）を示す

3つの次元を評価せよ：

## 1. Query Quality（クエリの質）

- **Good**: 部分的な機能／関数に関連する、現実的で具体的で実行可能な開発者の質問

- **Acceptable**: 有効だが一般的、またはやや不明瞭だが回答可能

- **Poor**: 曖昧すぎる、コードを主題として扱う（"explain this code"）

HINT: この部分ではクエリ自体にのみ焦点を当て、クエリとコードの関連性は考慮に入れないこと。

## 2. Deletion Relevance（削除の関連性）

- **Appropriate**: 必要な文脈を保持しながら、本当に無関係なコードを除去する

- **Minimal**: 主に空白／コメント／些細な行を除去し、意味的なプルーニングがほとんどない

- **Excessive**: クエリに関連するコードを含め、除去しすぎる

HINT: クエリとコードの関連性が高い場合も低い場合もどちらも問題ない。鍵となる点は文脈が正しく保持されることである。関連性が高い場合はより多くのコードを、低い場合はより少ないコードを保持するかもしれない。

## 3. Semantic Preservation（意味の保持）

- **Preserved**: 残りのコードが構文的に有効で意味的に一貫している（クエリに関連するロジックを理解できる）

- **Partially Preserved**: 軽微な問題（例：対応しない括弧、中核ロジックの理解に影響しないimportの欠落）

- **Broken**: コードが構文的に無効であるか、重要なロジックが理解できない

## Overall Quality Rating（全体品質評価）

上記の3次元に基づき、以下を割り当てる：

- **high**: 3次元すべてがgood/appropriate/preservedであるか、最大で1つがacceptable/partially_preservedである

- **medium**: 2次元がgood/acceptable/appropriateで、1つに問題がある。または3つすべてがacceptableである

- **low**: 2つ以上の次元がpoor/minimal/brokenであるか、クエリが根本的に欠陥している

---

### Input Data（入力データ）:

**Query:**

{query}

**Original Code (with line numbers)（元のコード（行番号付き））:**

{code_with_numbers}

**Diff (deletions marked with -)（Diff（削除は-で表示））:**

```diff

{diff}

```

---

### Your Task（あなたの課題）:

1. 各次元について簡潔な推論を提供する（次元あたり1文）

2. 評価を割り当てる：query_quality (good/acceptable/poor)、deletion_relevance (appropriate/minimal/excessive)、semantic_preservation (preserved/partially_preserved/broken)

3. overall_quality (low/medium/high) を決定する

Output JSON format (no code fences, just JSON)（出力JSON形式（コードフェンスなし、JSONのみ））:

{{

 "reasoning": "<Brief analysis covering all three dimensions>（3次元すべてをカバーする簡潔な分析）",

 "query_quality": "<good|acceptable|poor>",

 "deletion_relevance": "<appropriate|minimal|excessive>",

 "semantic_preservation": "<preserved|partially_preserved|broken>",

 "overall_quality": "<low|medium|high>"

}}
````

## 章まとめ

- 4つのテンプレート（Silver Label、Mini SWE Agent with Pruner、SWE-QA Bash Tool Descriptions、Quality Evaluation）の全文が収録されている。
- Silver Label Promptは、コード文脈のみから回答し、使った行をすべて `[1]`、`[12-25]`、`[1,3,5-7]` 形式で引用させ、構造を保つ引用（例：`[1,4,5]`）を推奨する。
- Mini SWE Agentテンプレートは、THOUGHT＋bashブロック1つ＋任意の `context_focus_question` という応答形式、ファイル全体読みの推奨、提出コマンド、出力切り詰め（10000文字超で先頭・末尾5000文字）までを定義する。
- プルーナー設定は `url: http://localhost:8000/prune`、timeout 120、retries 3、min_chars 500、chunk_overlap_tokens 50、threshold 0.5、step_limit 250。
- Quality Evaluation Promptはクエリの質・削除の関連性・意味の保持の3次元を評価し、high／medium／lowの全体評価をJSONで出力させる。

## 確認メモ

- プロンプト本文は省略せず全量収録した。抽出テキストの「⬇」マーカーはUI表示と判断して除去し、崩れた引用符（‘ ’）はバッククォート／通常の引用符に復元した。
- YAMLのインデントは抽出テキストでほぼ失われていたため、抽出通りの浅いインデントで収録した。元の正確なインデントは未確認。
- 原文中の綴りミス（optinal、happenes、its better等）は原文セクションではそのまま保持した。
- `cost_limit: 3.` は抽出テキスト通りに収録した。末尾の小数部が欠けている可能性があるが未確認。
- 直訳セクションでは、コマンド・変数名・プレースホルダ（{query}、{{task}}等）・設定値は原文のまま保持し、指示文のみを訳した。JSONの値の選択肢表記も原文通りとした。
