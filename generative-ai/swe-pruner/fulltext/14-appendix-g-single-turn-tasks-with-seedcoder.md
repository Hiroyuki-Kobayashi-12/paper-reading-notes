# Appendix G: Single-Turn Tasks with SeedCoder（SeedCoderでの単一ターン課題）

## 原文（English）

To validate the generalizability of our approach across different model architectures, we conduct additional evaluations using Seed-Coder-8B-Instruct on the Long Code Completion and Long Code QA benchmarks. Results are presented in Table 7.

| Methods | Long Code Completion (4x constraint) $1/\tau$ | ES | EM | Long Code Completion (8x constraint) $1/\tau$ | ES | EM | Long Code QA (4x constraint) $1/\tau$ | Acc | Long Code QA (8x constraint) $1/\tau$ | Acc |
|---|---|---|---|---|---|---|---|---|---|---|
| Full | 1.0 | 65.03 | 40.5 | 1.0 | 65.03 | 40.5 | 1.0 | 49.11 | 1.0 | 49.11 |
| No Context | $\infty$ | 43.85 | 14.0 | $\infty$ | 43.85 | 14.0 | $\infty$ | 37.50 | $\infty$ | 37.50 |
| Selective-Context | 3.27 | 53.68 | 24.5 | 7.49 | 49.89 | 17.5 | 2.71 | 51.33 | 6.69 | 46.43 |
| LLMLingua2 | 3.95 | 48.09 | 15.0 | 7.89 | 45.53 | 13.5 | 3.70 | 43.36 | 5.46 | 39.82 |
| RAG | 3.32 | 58.21 | 31.0 | 6.78 | 56.97 | 28.5 | 3.44 | 53.98 | 6.65 | 53.57 |
| LongCodeZip | 3.96 | 56.72 | 25.5 | 6.53 | 54.91 | 23.0 | 3.29 | 51.33 | 7.49 | 50.91 |
| SWE-Pruner | 4.22 | 57.71 | 31.0 | 8.13 | 56.73 | 28.5 | 9.98 | 56.25 | 14.68 | 55.75 |

Table 7: Results on Long Code Completion and Long Code QA with Seed-Coder-8B-Instruct. SWE-Pruner demonstrates consistent effectiveness across different model architectures, achieving superior compression while maintaining competitive task performance.

![Table 7 切り抜き](../images/table7.png)

The results with Seed-Coder-8B-Instruct exhibit similar patterns to those observed with Qwen2.5-Coder-7B-Instruct. On Long Code Completion, SWE-Pruner achieves 8.13x compression under 8x constraint with 56.73 ES and 28.5 EM, outperforming Selective-Context (7.49x/49.89 ES/17.5 EM) and LongCodeZip (6.53x/54.91 ES/23.0 EM). On Long Code QA, the advantages are particularly pronounced: under 8x constraint, our method achieves 14.68x compression with 55.75% accuracy, substantially exceeding all baselines including RAG (6.65x/53.57%) and LongCodeZip (7.49x/50.91%). This cross-model consistency validates that the effectiveness of task-aware, line-level pruning is not specific to a particular model architecture but represents a generalizable approach to context compression for code understanding tasks.

## 直訳

異なるモデルアーキテクチャにわたる我々のアプローチの汎化可能性を検証するため、Long Code CompletionとLong Code QAのベンチマークでSeed-Coder-8B-Instructを用いた追加評価を実施する。結果は表7に提示される。

| 手法 | Long Code Completion（4倍制約）$1/\tau$ | ES | EM | Long Code Completion（8倍制約）$1/\tau$ | ES | EM | Long Code QA（4倍制約）$1/\tau$ | Acc | Long Code QA（8倍制約）$1/\tau$ | Acc |
|---|---|---|---|---|---|---|---|---|---|---|
| Full | 1.0 | 65.03 | 40.5 | 1.0 | 65.03 | 40.5 | 1.0 | 49.11 | 1.0 | 49.11 |
| No Context | $\infty$ | 43.85 | 14.0 | $\infty$ | 43.85 | 14.0 | $\infty$ | 37.50 | $\infty$ | 37.50 |
| Selective-Context | 3.27 | 53.68 | 24.5 | 7.49 | 49.89 | 17.5 | 2.71 | 51.33 | 6.69 | 46.43 |
| LLMLingua2 | 3.95 | 48.09 | 15.0 | 7.89 | 45.53 | 13.5 | 3.70 | 43.36 | 5.46 | 39.82 |
| RAG | 3.32 | 58.21 | 31.0 | 6.78 | 56.97 | 28.5 | 3.44 | 53.98 | 6.65 | 53.57 |
| LongCodeZip | 3.96 | 56.72 | 25.5 | 6.53 | 54.91 | 23.0 | 3.29 | 51.33 | 7.49 | 50.91 |
| SWE-Pruner | 4.22 | 57.71 | 31.0 | 8.13 | 56.73 | 28.5 | 9.98 | 56.25 | 14.68 | 55.75 |

表7：Seed-Coder-8B-Instructを用いたLong Code CompletionとLong Code QAの結果。SWE-Prunerは異なるモデルアーキテクチャにわたって一貫した有効性を示し、競争力のある課題性能を維持しながら優れた圧縮を達成する。

![Table 7 切り抜き](../images/table7.png)

Seed-Coder-8B-Instructでの結果は、Qwen2.5-Coder-7B-Instructで観察されたものと同様のパターンを示す。Long Code Completionでは、SWE-Prunerは8倍制約の下で8.13倍の圧縮を56.73 ESと28.5 EMで達成し、Selective-Context（7.49倍／49.89 ES／17.5 EM）とLongCodeZip（6.53倍／54.91 ES／23.0 EM）を上回る。Long Code QAでは優位性が特に顕著である。8倍制約の下で、我々の手法は14.68倍の圧縮を55.75%の精度で達成し、RAG（6.65倍／53.57%）やLongCodeZip（7.49倍／50.91%）を含むすべてのベースラインを大幅に上回る。このモデル横断的な一貫性は、課題を意識した行レベルのプルーニングの有効性が特定のモデルアーキテクチャに固有のものではなく、コード理解課題に対する文脈圧縮の汎化可能なアプローチを表すことを検証する。

## 章まとめ

- Seed-Coder-8B-InstructでもLong Code Completion／Long Code QAで追加評価し、Qwen2.5-Coder-7B-Instructと同様のパターンを確認した。
- Long Code Completionの8倍制約では、SWE-Prunerが8.13倍圧縮・56.73 ES・28.5 EMでSelective-ContextとLongCodeZipを上回る。
- Long Code QAの8倍制約では14.68倍圧縮・55.75%精度と、RAG（6.65倍／53.57%）など全ベースラインを大幅に上回る。
- 4倍制約でもLong Code QAで9.98倍圧縮・56.25%精度と、制約を超える圧縮と最高精度を両立している。
- 課題を意識した行レベルプルーニングは特定アーキテクチャ固有でなく汎化可能だと結論づけられる。

## 確認メモ

- 表7は3段の見出し（ベンチマーク／制約／指標）を持つため、Markdown表では1行の見出しに平坦化して再現した。数値は原文通り。
- SWE-PrunerのLong Code QAにおける圧縮率（4倍制約で9.98、8倍制約で14.68）は制約値を大きく超えているが、原文通り収録した。
- 章タイトルの「SeedCoder」は指示の表記に従い、本文中のモデル名は原文通り「Seed-Coder-8B-Instruct」とした。
