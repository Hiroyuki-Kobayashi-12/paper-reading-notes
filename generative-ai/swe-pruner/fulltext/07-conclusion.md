# §7 Conclusion（結論）

## 原文（English）

Pruning long code context for agents requires both fine-grained, structure-preserving compression and dynamic, task-aware filtering. Our approach, SWE-Pruner, addresses these challenges through lightweight binary classifiers trained on synthetically diversified code-question pairs and an adaptive, query-conditioned thresholding mechanism. By integrating seamlessly as middleware within agentic workflows, SWE-Pruner reduces token usage by 23–38% on SWE-Bench while improving success rates by 1.2–1.4 percentage points, achieves 29–54% reduction on SWE-QA, and up to 14.84$\times$ compression on single-turn benchmarks. These results demonstrate that line-level, context-aware pruning effectively addresses context-window constraints across both agentic workflows and general code understanding tasks while reducing costs and improving efficiency.

### Limitations

We acknowledge several limitations. First, our implementation focuses on Python repositories, though our approach does not rely on Python-specific features and demonstrates effective generalization across different codebases. Comprehensive multilingual support remains future work. Second, we mitigate data leakage by selecting recently collected repositories from SWE-QA that postdate our training data, though continuous evaluation on newly released repositories remains important. Finally, while our lightweight neural skimmer significantly reduces token consumption, it introduces marginal latency overhead that could be further optimized through distillation or early-exit mechanisms.

### Acknowledgments

This paper is supported by the National Key Research and Development Program of China (Grant No. 2023YFB4503802) and the Natural Science Foundation of Shanghai (Grant No. 25ZR1401175).

## 直訳

エージェントのために長いコード文脈を刈り込むには、細粒度で構造を保持する圧縮と、動的で課題を意識したフィルタリングの両方が必要である。我々のアプローチであるSWE-Prunerは、合成によって多様化されたコードと質問のペアで訓練された軽量な二値分類器と、適応的でクエリ条件付きの閾値処理機構を通じて、これらの課題に対処する。エージェント的ワークフロー内にミドルウェアとしてシームレスに統合されることにより、SWE-PrunerはSWE-Benchで成功率を1.2–1.4ポイント改善しながらトークン使用量を23–38%削減し、SWE-QAで29–54%の削減を達成し、シングルターンのベンチマークでは最大14.84$\times$の圧縮を達成する。これらの結果は、行レベルで文脈を意識した刈り込みが、コストを削減し効率を改善しながら、エージェント的ワークフローと一般的なコード理解課題の両方にわたって文脈ウィンドウの制約に効果的に対処することを示している。

### 限界（Limitations）

我々はいくつかの限界を認める。第一に、我々の実装はPythonリポジトリに焦点を当てているが、我々のアプローチはPython固有の特徴に依存しておらず、異なるコードベースにわたる効果的な汎化を示している。包括的な多言語サポートは今後の課題として残る。第二に、我々は、訓練データより後に収集されたSWE-QAの最近のリポジトリを選択することによってデータ漏洩を軽減しているが、新たに公開されるリポジトリでの継続的な評価は依然として重要である。最後に、我々の軽量なニューラルスキマーはトークン消費を大幅に削減するが、わずかな遅延オーバーヘッドを導入し、これは蒸留や早期終了機構を通じてさらに最適化できる可能性がある。

### 謝辞（Acknowledgments）

本論文は、中国国家重点研究開発計画（Grant No. 2023YFB4503802）と上海市自然科学基金（Grant No. 25ZR1401175）の支援を受けている。

## 章まとめ

- SWE-Prunerは、合成で多様化したコードと質問のペアで訓練した軽量な二値分類器と、適応的なクエリ条件付き閾値処理により、細粒度で構造を保持する圧縮と動的な課題意識フィルタリングを両立する。
- 成果は、SWE-Benchでトークン23–38%削減かつ成功率1.2–1.4ポイント向上、SWE-QAで29–54%削減、シングルターンで最大14.84$\times$圧縮である。
- 限界は、実装がPythonリポジトリ中心であること（多言語対応は今後の課題）、データ漏洩への配慮として訓練データより新しいリポジトリで評価しているが継続評価が必要なこと、スキマーによるわずかな遅延オーバーヘッド（蒸留や早期終了で改善余地）である。
- 支援は中国国家重点研究開発計画（2023YFB4503802）と上海市自然科学基金（25ZR1401175）による。

## 確認メモ

- 原文の「14.84×\times」は抽出時の重複と判断し、14.84$\times$ に復元した。
