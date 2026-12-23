# Appendix I: Case Study on SWE Bench（SWE-Benchの事例研究）

## 原文（English）

To complement the aggregate statistics from SWE-Bench experiments, we conduct an in-depth case study comparing agent behaviors under two configurations: a Baseline agent operating with full interaction histories, and a Pruner-augmented agent that applies context pruning to file observations. Both agents operate on the same set of software engineering tasks from SWE-Bench, and we analyze their trajectories through the lens of tool invocation patterns and token consumption. We select two representative instances that illustrate distinct benefits of context pruning: one where pruning enables task completion by preventing resource exhaustion, and another where pruning achieves structural efficiency gains even when both agents succeed.

### I.1 Case 1: High-Impact Scenario

The first case examines task django__django-10554, which requires fixing a missing deep copy in the Query.clone() method for the combined_queries attribute. As shown in Table 9, the Baseline agent exhausts its resource limits after 164 steps, accumulating over 7 million tokens with a maximum prompt length of 87,790 tokens. In contrast, the Pruner-augmented agent completes the task successfully in 56 steps with 1.17 million tokens and a peak prompt length of 38,226 tokens. The token reduction reaches 83.3% in absolute terms, demonstrating that context pruning can transform resource-bound failures into successful completions.

| Setting | Steps | Read | Search | Exec | Edit | Tokens |
|---|---|---|---|---|---|---|
| Baseline | 164 | 59 | 39 | 1 | 25 | 7,001,934 |
| Pruner | 56 | 20 | 10 | 0 | 11 | 1,170,160 |

Table 9: Comparison of agent behaviors on django__django-10554. Baseline exhausts limits while Pruner succeeds with 83.3% token reduction.

![Table 9 切り抜き](../images/table9.svg)

Examining the trajectory reveals fundamental differences in exploration strategy. The Baseline agent engages in extensive breadth-first file reading, issuing commands such as `find . -name "*.py" | grep union` followed by repeated segmented reads using `sed -n 'x,y'` across numerous files. This results in accumulation of redundant context from tangentially related code. Meanwhile, the Pruner agent directly navigates to the core file django/db/models/sql/query.py, reads it with line numbers (cat -n), and identifies the relevant branch (if self.combinator: ...) for modification. By filtering out irrelevant sections during file reads, the pruner enables the agent to maintain a focused working context, avoiding the context overflow that derails the Baseline.

### I.2 Case 2: Structural Efficiency Gains

The second case analyzes task django__django-11740, which requires adding foreign key dependency tracking to the migration autodetector's AlterField operation. Unlike the previous case, both agents successfully complete this task, but the Pruner achieves substantial efficiency improvements as shown in Table 10. Although the Pruner agent takes 6 additional steps (48 versus 42), its token consumption is 6.0% lower and its maximum prompt length is reduced by 30.2%. This illustrates that pruning benefits extend beyond preventing failures to improving resource efficiency in successful trajectories.

| Setting | Steps | Read | Search | Exec | Edit | Tokens |
|---|---|---|---|---|---|---|
| Baseline | 42 | 12 | 8 | 1 | 18 | 857,371 |
| Pruner | 48 | 14 | 8 | 0 | 13 | 806,220 |

Table 10: Comparison on django__django-11740. Both succeed, but Pruner achieves 30.2% reduction in peak prompt length.

![Table 10 切り抜き](../images/table10.svg)

Analysis of the trajectories shows that both agents converge on the same logical solution, modifying autodetector.py to adjust the _get_dependencies_for_foreign_key invocation. However, their reading strategies differ qualitatively. The Baseline agent performs multiple segmented reads of the target file and creates temporary validation scripts (e.g., python /tmp/test_uuid_to_fk3.py) to verify understanding, accumulating historical noise from these exploratory steps. The Pruner agent reads the complete file with line numbers once, directly edits the relevant section, and avoids auxiliary validation artifacts. This behavioral shift reflects a transition from defensive exploration to confident intervention, enabled by cleaner, more focused context at each decision point.

### Discussion

These cases illustrate two distinct modes of benefit from context pruning. In the high-impact scenario, pruning prevents catastrophic context overflow that leads to task abandonment, effectively converting failures into successes. In the structural efficiency scenario, pruning does not change task outcomes but significantly reduces the computational burden and maximum context requirements, improving operational cost-effectiveness. Both patterns support the hypothesis that context pruning serves not merely as an engineering optimization but as a cognitive strategy that enables more efficient problem-solving behaviors. By reducing the volume of irrelevant information presented to the agent at each step, pruning allows the underlying language model to allocate more attention to task-critical signals, thereby improving both decision quality and resource utilization.

## 直訳

SWE-Bench実験からの集計統計を補完するため、2つの設定の下でのエージェントの振る舞いを比較する詳細な事例研究を実施する。完全な対話履歴で動作するBaselineエージェントと、ファイル観測に文脈プルーニングを適用するPruner拡張エージェントである。両エージェントはSWE-Benchからの同じソフトウェアエンジニアリング課題の集合で動作し、ツール呼び出しパターンとトークン消費の観点からその軌跡を分析する。文脈プルーニングの異なる利点を例示する2つの代表的なインスタンスを選択する。1つはプルーニングがリソース枯渇を防ぐことで課題完了を可能にするもの、もう1つは両エージェントが成功する場合でもプルーニングが構造的な効率の利得を達成するものである。

### I.1 事例1：高インパクトシナリオ

最初の事例は課題django__django-10554を検討する。これは、combined_queries属性に対するQuery.clone()メソッドにおけるディープコピーの欠落を修正することを要求する。表9に示すように、Baselineエージェントは164ステップ後にリソース上限を使い果たし、最大プロンプト長87,790トークンで700万トークンを超えて蓄積する。対照的に、Pruner拡張エージェントは56ステップ、117万トークン、ピークプロンプト長38,226トークンで課題を正常に完了する。トークン削減は絶対値で83.3%に達し、文脈プルーニングがリソースに縛られた失敗を成功した完了へ変換できることを示す。

| 設定 | ステップ数 | Read | Search | Exec | Edit | トークン数 |
|---|---|---|---|---|---|---|
| Baseline | 164 | 59 | 39 | 1 | 25 | 7,001,934 |
| Pruner | 56 | 20 | 10 | 0 | 11 | 1,170,160 |

表9：django__django-10554におけるエージェントの振る舞いの比較。Baselineは上限を使い果たす一方、Prunerは83.3%のトークン削減で成功する。

![Table 9 切り抜き](../images/table9.svg)

軌跡を検討すると、探索戦略における根本的な違いが明らかになる。Baselineエージェントは広範な幅優先のファイル読み取りを行い、`find . -name "*.py" | grep union` のようなコマンドを発行し、続いて多数のファイルにわたって `sed -n 'x,y'` を用いた分割読み取りを繰り返す。これにより、接線的に関連するコードからの冗長な文脈が蓄積する。一方、Prunerエージェントは中核ファイルdjango/db/models/sql/query.pyへ直接移動し、行番号付きで読み取り（cat -n）、修正すべき関連分岐（if self.combinator: ...）を特定する。ファイル読み取り時に無関係なセクションをフィルタリングすることで、プルーナーはエージェントが焦点の定まった作業文脈を維持できるようにし、Baselineを脱線させる文脈オーバーフローを回避する。

### I.2 事例2：構造的な効率の利得

2番目の事例は課題django__django-11740を分析する。これは、マイグレーションのautodetectorのAlterField操作に外部キー依存関係の追跡を追加することを要求する。前の事例と異なり、両エージェントともこの課題を正常に完了するが、表10に示すようにPrunerは大幅な効率改善を達成する。Prunerエージェントは6ステップ多く要する（48対42）ものの、そのトークン消費は6.0%少なく、最大プロンプト長は30.2%削減される。これは、プルーニングの利点が失敗の防止を超えて、成功した軌跡におけるリソース効率の改善にまで及ぶことを例示する。

| 設定 | ステップ数 | Read | Search | Exec | Edit | トークン数 |
|---|---|---|---|---|---|---|
| Baseline | 42 | 12 | 8 | 1 | 18 | 857,371 |
| Pruner | 48 | 14 | 8 | 0 | 13 | 806,220 |

表10：django__django-11740における比較。両者とも成功するが、Prunerはピークプロンプト長の30.2%削減を達成する。

![Table 10 切り抜き](../images/table10.svg)

軌跡の分析は、両エージェントが同じ論理的解法に収束し、_get_dependencies_for_foreign_keyの呼び出しを調整するためにautodetector.pyを修正することを示す。しかし、その読み取り戦略は質的に異なる。Baselineエージェントは対象ファイルの分割読み取りを複数回行い、理解を検証するために一時的な検証スクリプト（例：python /tmp/test_uuid_to_fk3.py）を作成し、これらの探索的ステップからの歴史的ノイズを蓄積する。Prunerエージェントは完全なファイルを行番号付きで一度読み取り、関連セクションを直接編集し、補助的な検証成果物を回避する。この振る舞いの変化は、各意思決定時点でよりクリーンで焦点の定まった文脈によって可能になる、防御的な探索から自信のある介入への移行を反映する。

### 考察

これらの事例は、文脈プルーニングからの2つの異なる利点のモードを例示する。高インパクトシナリオでは、プルーニングは課題放棄につながる壊滅的な文脈オーバーフローを防ぎ、事実上失敗を成功へ変換する。構造的効率のシナリオでは、プルーニングは課題の結果を変えないが、計算負担と最大文脈要件を大幅に削減し、運用の費用対効果を改善する。両パターンは、文脈プルーニングが単なるエンジニアリング最適化としてではなく、より効率的な問題解決行動を可能にする認知戦略として機能するという仮説を支持する。各ステップでエージェントに提示される無関係な情報の量を削減することで、プルーニングは基盤の言語モデルが課題に重要な信号へより多くの注意を割り当てることを可能にし、それによって意思決定の質とリソース利用の両方を改善する。

## 章まとめ

- 事例1（django__django-10554）ではBaselineが164ステップ・7,001,934トークンで上限枯渇したのに対し、Prunerは56ステップ・1,170,160トークンで成功し、83.3%のトークン削減となった。
- 最大プロンプト長も87,790→38,226トークンへ下がり、幅優先の分割読み取りによる冗長文脈の蓄積を回避できた。
- 事例2（django__django-11740）では両者成功したが、Prunerは48ステップ（Baselineは42）と多い一方、トークンは806,220対857,371で6.0%少なく、最大プロンプト長は30.2%削減された。
- Prunerはファイル全体を行番号付きで一度読み直接編集する「自信のある介入」へ振る舞いが変わり、検証スクリプト等の補助成果物を作らなかった。
- プルーニングの利点は「失敗を成功に変える」モードと「成功時の効率を上げる」モードの2つがあり、認知戦略として解釈される。

## 確認メモ

- 表9・表10のRead／Search／Exec／Editの合計はStepsと一致しない（表9 Baseline：59+39+1+25=124対164、Pruner：41対56。表10 Baseline：39対42、Pruner：35対48）。他の操作カテゴリがあると推測されるが、本文に説明はないため原文通り収録した。
- 最大プロンプト長（87,790、38,226、30.2%削減）は本文とキャプションにのみ現れ、表には含まれていない。
- 抽出テキストの引用符は `sed -n 'x,y'` のように通常の引用符へ復元した。
