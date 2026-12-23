# Appendix C: Training Dataset for the Neural Skimmer（ニューラルスキマーの訓練データセット）

## 原文（English）

**Code Source and Preprocessing.**

We construct our training dataset from code snippets sampled from the GitHub Code 2025 dataset[^2], a meticulously curated collection comprising over 1.5 million repositories. This dataset employs a dual-perspective design that balances proven quality with emerging innovation: it includes both high-quality repositories (above 2 stars) representing established patterns and practices, as well as newly-created 2025 repositories capturing contemporary development trends. The dataset undergoes extensive preprocessing to remove binary files, build artifacts, configuration noise, and minified code, ensuring that only clean, meaningful source code is retained. This rigorous curation provides us with a diverse, polyglot code corpus spanning multiple programming languages and coding paradigms, which is essential for training a pruning model that generalizes across varied agentic scenarios.

[^2]: https://huggingface.co/datasets/nick007x/github-code-2025

**Agentic Task Taxonomy.**

To ensure the skimmer generalizes across diverse real-world coding scenarios, we design a comprehensive taxonomy of nine distinct agentic task types that reflect common information needs in software development workflows. These tasks encompass both exploratory activities and focused interventions. Code Summarization (code-summarize) targets high-level understanding by requesting concise summaries of code functionality for integration or review purposes. Code Refactoring (code-refactor) focuses on improving code quality through readability, modularity, or structural enhancements. Relevant Part Identification (find-relevant-part) and Code Location (code-locate) address navigation needs by asking to identify where specific features, bugs, or logic are implemented. Code Optimization (code-optimize) requests efficiency improvements in terms of performance, resource usage, or scalability. Code Explanation (code-explain) seeks understanding of particular algorithms or design choices without requiring full code walkthroughs. Code Debugging (code-debug) targets actionable assistance for resolving specific issues, exceptions, or edge cases. Feature Addition (feature-addition) involves extending existing code with new capabilities while maintaining integration with current logic. Finally, Code Completion (code-completion) represents a unique scenario where the query itself is a code snippet requiring contextual completion, simulating realistic code intelligence workflows. This taxonomy ensures broad coverage of task diversity while maintaining clear distinctions between query intents. Detailed generation instructions for each task type are provided in Table 5.

**Data Generation Pipeline.**

We synthesize queries and line-level labels for 200,000 sampled code snippets from 195,370 files across 5,945 repositories. For each code snippet $C$, we employ Qwen3-Coder-30B-A3B-Instruct [3] as the teacher LLM to generate task-oriented queries and corresponding line-level retention masks. Query generation employs a temperature of 0.7 and top-p sampling with $p=0.9$ to balance diversity and coherence. To ensure representativeness, we randomly sample across all nine task types, three snippet length levels (short, medium, long), and three relevance levels (low, medium, high). Following initial generation, we apply a rigorous quality control mechanism using Qwen3-Next-80B-A3B-Thinking as an LLM-as-a-Judge filter [57, 38, 50, 18, 28, 29]. This judge model evaluates the reasoning quality, annotation consistency, and task alignment of each sample, retaining approximately 1/6 of candidates that meet high-quality standards. The complete generation prompts and judge criteria are detailed in Appendix J.

**Dataset Statistics.**

Following filtering and quality enhancement procedures, we obtain 61,184 training samples with verified line-level annotations. The resulting dataset exhibits natural query length distributions with an average of 39.98 words and a median of 24.00 words per query, reflecting realistic information needs in agentic workflows. The average character count per query is 291.69, with a median of 169.00, indicating a balanced mix of concise and detailed information requests. This final corpus provides diverse, high-quality supervision for training the neural skimmer to handle varied agentic coding scenarios.

Table 5: Agentic Tasks Taxonomy used for Query Synthesis

| Task Type | Instruction for Query Generation |
|---|---|
| code-summarize | Summarize the main purpose or functionality of the code, but do not explain every line. Frame your query as a developer seeking a summary for integration or review. |
| code-refactor | Suggest a refactoring or improvement for the code. Your query should be practical, such as asking to improve readability, modularity, or performance. |
| find-relevant-part | Ask to locate or identify the part of the code that implements a specific feature or logic. Your query should be about finding where something is handled in the code. |
| code-optimize | Request an optimization for the (core logic maybe) code, such as improving efficiency, reducing resource usage, or enhancing scalability. |
| code-locate | Ask to pinpoint the location of a bug, feature, or important logic within the code. |
| code-explain | Request an explanation for a particular logic, algorithm, or design choice in the code, but do not ask for a full code walkthrough. |
| code-debug | Ask for help debugging a specific issue, exception, or edge case in the code. Your query should be actionable and focused. |
| feature-addition | Request to add a new feature or capability to the code, specifying what should be added and how it should interact with existing logic. |
| code-completion | This is a special query format. In code completion, the query should be CODE instead of text, which means you should image yourself as a developer write other code snippet(query) that can used the code given for completion. The completion will be the next line for query, but you should keep it in your mind and never write the completion in query. QUERY like a PUZZLE. |

![Table 5 切り抜き](../images/table5.png)

## 直訳

**コードの出典と前処理（Code Source and Preprocessing）。**

我々は訓練データセットを、150万を超えるリポジトリから構成される入念にキュレーションされたコレクションであるGitHub Code 2025データセット[^2]からサンプリングしたコード断片から構築する。このデータセットは、実証された品質と新たな革新のバランスを取る二重視点の設計を採用している。すなわち、確立されたパターンと実践を表す高品質なリポジトリ（2スター超）と、現代の開発トレンドを捉える2025年に新規作成されたリポジトリの両方を含む。データセットは、バイナリファイル、ビルド成果物、設定のノイズ、ミニファイされたコードを除去する広範な前処理を受け、クリーンで意味のあるソースコードだけが保持されることが保証される。この厳格なキュレーションは、複数のプログラミング言語とコーディングパラダイムにまたがる多様で多言語のコードコーパスを我々に提供し、これは多様なエージェント的シナリオにわたって汎化する刈り込みモデルを訓練するために不可欠である。

[^2]: https://huggingface.co/datasets/nick007x/github-code-2025

**エージェント的課題の分類体系（Agentic Task Taxonomy）。**

スキマーが多様な実世界のコーディングシナリオにわたって汎化することを保証するため、我々は、ソフトウェア開発ワークフローにおける一般的な情報ニーズを反映する9種類の異なるエージェント的課題タイプからなる包括的な分類体系を設計する。これらの課題は、探索的な活動と焦点を絞った介入の両方を包含する。コード要約（code-summarize）は、統合やレビューの目的でコード機能の簡潔な要約を要求することにより、高レベルの理解を対象とする。コードリファクタリング（code-refactor）は、可読性、モジュール性、構造の改善を通じてコード品質を向上させることに焦点を当てる。関連部分の特定（find-relevant-part）とコード位置特定（code-locate）は、特定の機能、バグ、ロジックがどこに実装されているかを特定するよう求めることにより、ナビゲーションのニーズに対処する。コード最適化（code-optimize）は、性能、リソース使用量、スケーラビリティの面での効率改善を要求する。コード説明（code-explain）は、コード全体のウォークスルーを要求することなく、特定のアルゴリズムや設計上の選択の理解を求める。コードデバッグ（code-debug）は、特定の問題、例外、エッジケースを解決するための実行可能な支援を対象とする。機能追加（feature-addition）は、現在のロジックとの統合を保ちながら、既存コードを新しい能力で拡張することを伴う。最後に、コード補完（code-completion）は、クエリ自体が文脈的補完を必要とするコード断片であるという独特なシナリオを表し、現実的なコードインテリジェンスのワークフローをシミュレートする。この分類体系は、クエリの意図の間の明確な区別を保ちながら、課題の多様性の広いカバレッジを保証する。各課題タイプについての詳細な生成指示は表5に示す。

**データ生成パイプライン（Data Generation Pipeline）。**

我々は、5,945のリポジトリにまたがる195,370ファイルからサンプリングした200,000のコード断片について、クエリと行レベルのラベルを合成する。各コード断片 $C$ について、我々はQwen3-Coder-30B-A3B-Instruct [3] を教師LLMとして用い、課題指向のクエリと対応する行レベルの保持マスクを生成する。クエリ生成は、多様性と一貫性のバランスを取るため、温度0.7と $p=0.9$ のtop-pサンプリングを用いる。代表性を保証するため、我々は9つすべての課題タイプ、3つの断片長レベル（短、中、長）、3つの関連性レベル（低、中、高）にわたってランダムにサンプリングする。初期生成に続いて、我々はQwen3-Next-80B-A3B-ThinkingをLLM-as-a-Judgeフィルタ [57, 38, 50, 18, 28, 29] として用いる厳格な品質管理機構を適用する。この判定モデルは各サンプルの推論品質、アノテーションの一貫性、課題との整合性を評価し、高品質基準を満たす候補の約1/6を保持する。完全な生成プロンプトと判定基準は付録Jに詳述する。

**データセット統計（Dataset Statistics）。**

フィルタリングと品質向上の手続きに続いて、我々は検証済みの行レベルアノテーションを持つ61,184の訓練サンプルを得る。得られたデータセットは自然なクエリ長分布を示し、クエリあたり平均39.98語、中央値24.00語で、エージェント的ワークフローにおける現実的な情報ニーズを反映している。クエリあたりの平均文字数は291.69で、中央値は169.00であり、簡潔な情報要求と詳細な情報要求のバランスの取れた混合を示している。この最終コーパスは、多様なエージェント的コーディングシナリオに対処するようニューラルスキマーを訓練するための、多様で高品質な教師信号を提供する。

表5：クエリ合成に用いるエージェント的課題の分類体系

| 課題タイプ | クエリ生成のための指示 |
|---|---|
| code-summarize | コードの主な目的または機能を要約するが、すべての行を説明しない。クエリは、統合やレビューのために要約を求める開発者として枠付ける。 |
| code-refactor | コードのリファクタリングまたは改善を提案する。クエリは、可読性、モジュール性、性能の改善を求めるような実用的なものにすべきである。 |
| find-relevant-part | 特定の機能やロジックを実装するコードの部分の位置を特定するか、それを同定するよう求める。クエリは、コードの中で何かがどこで処理されているかを見つけることについてのものにすべきである。 |
| code-optimize | （おそらく核となるロジックの）コードの最適化を要求する。例えば、効率の改善、リソース使用量の削減、スケーラビリティの向上などである。 |
| code-locate | バグ、機能、重要なロジックのコード内の位置を正確に特定するよう求める。 |
| code-explain | コード内の特定のロジック、アルゴリズム、設計上の選択の説明を要求するが、コード全体のウォークスルーは求めない。 |
| code-debug | コード内の特定の問題、例外、エッジケースのデバッグの助けを求める。クエリは実行可能で焦点の絞られたものにすべきである。 |
| feature-addition | コードへの新しい機能や能力の追加を要求し、何を追加すべきか、既存ロジックとどのように相互作用すべきかを指定する。 |
| code-completion | これは特殊なクエリ形式である。コード補完では、クエリはテキストではなくコードであるべきであり、つまり、補完のために与えられたコードを使える別のコード断片（クエリ）を書く開発者である自分を想像すべきである。補完はクエリの次の行になるが、それは心の中にとどめ、決してクエリの中に補完を書いてはならない。クエリはパズルのように。 |

![Table 5 切り抜き](../images/table5.png)

## 章まとめ

- 訓練データの出典はGitHub Code 2025（150万超のリポジトリ）。2スター超の高品質リポジトリと2025年新規リポジトリの二重視点で、バイナリやミニファイ済みコード等を除去した多言語コーパスである。
- エージェント的課題を9タイプ（code-summarize、code-refactor、find-relevant-part、code-optimize、code-locate、code-explain、code-debug、feature-addition、code-completion）に分類し、探索と介入の両方をカバーする（表5）。
- 生成は、5,945リポジトリ・195,370ファイルからサンプリングした200,000断片に対し、教師LLM Qwen3-Coder-30B-A3B-Instruct（温度0.7、top-p $p=0.9$）がクエリと行レベル保持マスクを合成する。
- 課題タイプ×断片長（短・中・長）×関連性（低・中・高）でランダムサンプリングし、Qwen3-Next-80B-A3B-ThinkingのLLM-as-a-Judgeで約1/6に絞り込む。
- 最終データは61,184サンプル。クエリ長は平均39.98語（中央値24.00語）、平均291.69文字（中央値169.00文字）である。

## 確認メモ

- 脚注2のURLは抽出テキストにあったため、脚注として復元した。
- 表5のcode-completionの指示文には原文に文法上の乱れ（"you should image yourself" 等）があるが、原文テキスト通りに保持し、直訳では意図に沿って訳した。
- 「200,000 sampled code snippets」からフィルタ後に61,184サンプルになる過程の数値関係（約1/6保持との対応）は原文の記述通りに保持した。
