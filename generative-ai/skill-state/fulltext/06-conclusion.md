# 6 Conclusion（結論）

## 原文（English）

We presented SKILL.state, a runtime architecture that replaces append-only conversational history with explicit, structured execution state. By discarding intermediate reasoning traces after each validated transition, SKILL.state maintains a bounded $\mathcal{O}(1)$ prompt footprint and scales linearly $\mathcal{O}(T)$ in cumulative tokens. Across controlled diagnostic tasks and public interactive benchmarks, explicit execution state consistently improves task accuracy while substantially reducing prompt growth and token consumption.

## 直訳

我々は、追記専用（append-only）の会話履歴を明示的で構造化された実行状態（explicit, structured execution state）に置き換えるランタイムアーキテクチャである SKILL.state を提示した。検証済みの各遷移（validated transition）の後に中間の推論トレースを破棄することで、SKILL.state は有界な $\mathcal{O}(1)$ のプロンプトフットプリントを維持し、累積トークンにおいて線形 $\mathcal{O}(T)$ にスケールする。管理された診断タスクと公開インタラクティブベンチマークにわたって、明示的な実行状態は、プロンプトの増大とトークン消費を大幅に削減しながら、タスク精度を一貫して改善する。

## 章まとめ

- SKILL.state は「追記専用の会話履歴 → 明示的で構造化された実行状態」への置き換えである、と再定義する。
- 検証済み遷移の後に推論トレースを破棄することで、プロンプトは $\mathcal{O}(1)$、累積トークンは $\mathcal{O}(T)$ に収まる。
- 診断タスクと公開ベンチマークの双方で、精度改善とコスト削減が一貫して得られたと結論づける。
