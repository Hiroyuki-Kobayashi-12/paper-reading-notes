# Appendix E: Agent Rounds and Token Consumption Analysis（エージェントのラウンド数とトークン消費の分析）

## 原文（English）

Table 1 shows the token consumption and interaction rounds for two different backbone models: Claude Sonnet 4.5 and GLM 4.6. For Claude Sonnet 4.5, SWE-Pruner reduces average tokens per instance from 0.911M to 0.701M (23.1% reduction), while reducing average rounds from 51.0 to 41.7 (18.2% reduction). The GLM 4.6 model exhibits even more substantial improvements, with token reduction from 0.791M to 0.488M (38.3% reduction) and rounds reduction from 49.3 to 36.6 (25.7% reduction).

Figure 7 present the complete distribution shifts for both models, revealing consistent patterns across prompt and completion tokens. GLM 4.6 exhibits 44.2% and 44.0% reductions respectively, while Claude Sonnet 4.5 demonstrates 38.7% and 40.8% reductions. This symmetry indicates that SWE-Pruner not only reduces input context but also enables more focused agent responses, distinguishing it from naive retrieval filtering which would primarily affect prompt tokens. The variation in pruning effectiveness between models provides insights into architectural differences: GLM 4.6's more pronounced gains (34.6% round reduction vs. Claude's 18.3%) suggest greater susceptibility to context noise, while Claude's extensive context capabilities maintain reasonable focus even unpruned. The reduction in agent rounds represents a qualitative improvement—for GLM 4.6, the shift from 49.3 to 36.6 rounds translates to faster task completion and reduced cumulative latency in production environments where each round incurs API overhead and rate-limiting delays.

Figure 7: Comprehensive efficiency analysis on SWE-Bench Verified. SWE-Pruner (orange) achieves substantial reductions compared to baseline (gray). (a) With Claude Sonnet 4.5: 38.7% in prompt tokens, 40.8% in completion tokens, 39.2% in total tokens, and 18.3% in agent rounds. (b) With GLM 4.6: 44.2% in prompt tokens, 44.0% in completion tokens, 43.6% in total tokens, and 34.6% in agent rounds.

![Figure 7 切り抜き](../images/fig7.png)

## 直訳

表1は、2つの異なるバックボーンモデル、Claude Sonnet 4.5とGLM 4.6についてのトークン消費量と対話ラウンド数を示す。Claude Sonnet 4.5については、SWE-Prunerはインスタンスあたりの平均トークン数を0.911Mから0.701Mへ削減し（23.1%削減）、平均ラウンド数を51.0から41.7へ削減する（18.2%削減）。GLM 4.6モデルはさらに大幅な改善を示し、トークンは0.791Mから0.488Mへ削減され（38.3%削減）、ラウンド数は49.3から36.6へ削減される（25.7%削減）。

図7は両モデルについての分布の完全な変化を示し、プロンプトトークンと補完トークンにわたる一貫したパターンを明らかにする。GLM 4.6はそれぞれ44.2%と44.0%の削減を示し、Claude Sonnet 4.5は38.7%と40.8%の削減を示す。この対称性は、SWE-Prunerが入力文脈を削減するだけでなく、より焦点の定まったエージェントの応答を可能にすることを示しており、主にプロンプトトークンに影響するであろう素朴な検索フィルタリングと区別される。モデル間でのプルーニング効果のばらつきは、アーキテクチャの違いについての洞察を与える。GLM 4.6のより顕著な利得（ラウンド削減34.6%対Claudeの18.3%）は、文脈ノイズに対する感受性がより大きいことを示唆する一方、Claudeの広範な文脈能力はプルーニングしなくても合理的な焦点を維持する。エージェントラウンド数の削減は質的な改善を表す。GLM 4.6については、49.3から36.6ラウンドへの変化は、各ラウンドがAPIオーバーヘッドとレート制限による遅延を伴う本番環境において、より速い課題完了と累積レイテンシの削減につながる。

図7：SWE-Bench Verifiedにおける包括的な効率分析。SWE-Pruner（オレンジ）はベースライン（グレー）と比較して大幅な削減を達成する。(a) Claude Sonnet 4.5の場合：プロンプトトークンで38.7%、補完トークンで40.8%、総トークンで39.2%、エージェントラウンド数で18.3%の削減。(b) GLM 4.6の場合：プロンプトトークンで44.2%、補完トークンで44.0%、総トークンで43.6%、エージェントラウンド数で34.6%の削減。

![Figure 7 切り抜き](../images/fig7.png)

## 章まとめ

- Claude Sonnet 4.5では平均トークン数が0.911M→0.701M（23.1%削減）、平均ラウンド数が51.0→41.7（18.2%削減）。
- GLM 4.6では平均トークン数が0.791M→0.488M（38.3%削減）、平均ラウンド数が49.3→36.6（25.7%削減）と、改善幅がより大きい。
- プロンプト／補完トークンの削減率は、GLM 4.6で44.2%／44.0%、Claude Sonnet 4.5で38.7%／40.8%と対称的で、入力削減だけでなく応答の焦点化も起きていると解釈される。
- GLM 4.6の利得の大きさは文脈ノイズへの感受性の高さ、Claudeの小ささは元々の文脈処理能力の高さによると考察されている。
- ラウンド削減はAPIオーバーヘッドやレート制限遅延のある本番環境で累積レイテンシ削減につながる質的改善と位置づけられる。

## 確認メモ

- Figure 7のキャプションは抽出テキスト上は付録D側に現れたが、本付録で議論されているため、指示に従い本ファイルにもキャプションと画像を収録した。
- ラウンド削減率は第1段落ではClaude 18.2%・GLM 25.7%、第2段落と図キャプションではClaude 18.3%・GLM 34.6%と食い違う。同様にトークン削減率も第1段落（23.1%・38.3%）と図キャプションの総トークン（39.2%・43.6%）で異なる。いずれも原文通り収録した。
- 原文第2段落冒頭の "Figure 7 present" は主語と動詞の数が一致していないが、原文通り収録した。
