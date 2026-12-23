# Appendix H: Syntactic Structure Preservation Analysis（構文構造の保持に関する分析）

## 原文（English）

Line-level pruning preserves syntactic structure better than token-level compression. Our pruning strategy retains semantically relevant lines with minimal syntactic context for code integrity, while token-level methods disrupt AST structure through arbitrary token deletion. We evaluate AST correctness using tree-sitter [55] on Long Code Completion. Table 8 presents results.

| Method | AST Correctness (%) |
|---|---|
| **Baseline (No Compression)** | |
| Full Context | 98.5 |
| No Context | 98.5 |
| **Token-Level Compression** | |
| LLMLingua2 | 0.29 |
| Selective Context | 12.4 |
| Random Token Pruner | 49.6 |
| **Line-Level Compression** | |
| Function RAG | 92.3 |
| + Random Line Pruner | 78.2 |
| + SWE-Pruner | 87.3 |
| **Structural Compression** | |
| LongCodeZip | 89.3 |
| + SWE-Pruner | 76.8 |

Table 8: AST Correctness Rate after Compression. Line-level methods maintain substantially higher syntactic validity compared to token-level approaches.

![Table 8 切り抜き](../images/table8.png)

Token-level methods (LLMLingua2, Selective Context) achieve near-zero AST correctness (0.29%, 12.4%), while line-level approaches maintain substantially higher validity. Our SWE-Pruner achieves 87.3% AST correctness on Function RAG, outperforming random token pruning (49.6%) and competitive with random line pruning (78.2%). This demonstrates that structure-aware labeling successfully identifies safe removals while preserving syntactic dependencies. Note that SWE-Pruner operates as a second-stage pruner on top of Function RAG's output, meaning any additional compression inherently introduces some risk of removing syntactically critical lines. The slight reduction from baseline Function RAG (92.3%) to our method (87.3%) reflects this compression-validity trade-off, where the 5% decrease enables substantially higher compression ratios while maintaining practical code validity for downstream tasks.

## 直訳

行レベルのプルーニングは、トークンレベルの圧縮よりも構文構造をよく保持する。我々のプルーニング戦略は、コードの完全性のための最小限の構文文脈とともに意味的に関連する行を保持する一方、トークンレベルの手法は任意のトークン削除によってAST構造を破壊する。Long Code Completionにおいてtree-sitter [55]を用いてASTの正しさを評価する。表8に結果を示す。

| 手法 | AST正しさ率（%） |
|---|---|
| **ベースライン（圧縮なし）** | |
| Full Context | 98.5 |
| No Context | 98.5 |
| **トークンレベル圧縮** | |
| LLMLingua2 | 0.29 |
| Selective Context | 12.4 |
| Random Token Pruner | 49.6 |
| **行レベル圧縮** | |
| Function RAG | 92.3 |
| + Random Line Pruner | 78.2 |
| + SWE-Pruner | 87.3 |
| **構造的圧縮** | |
| LongCodeZip | 89.3 |
| + SWE-Pruner | 76.8 |

表8：圧縮後のAST正しさ率。行レベルの手法は、トークンレベルのアプローチと比較して大幅に高い構文的妥当性を維持する。

![Table 8 切り抜き](../images/table8.png)

トークンレベルの手法（LLMLingua2、Selective Context）はほぼゼロのAST正しさ率（0.29%、12.4%）を達成する一方、行レベルのアプローチは大幅に高い妥当性を維持する。我々のSWE-PrunerはFunction RAG上で87.3%のAST正しさ率を達成し、ランダムなトークンプルーニング（49.6%）を上回り、ランダムな行プルーニング（78.2%）と競争力がある。これは、構造を意識したラベリングが構文的依存関係を保持しながら安全な除去をうまく特定することを示す。SWE-PrunerはFunction RAGの出力の上に第二段階のプルーナーとして動作することに注意されたい。つまり、追加の圧縮は本質的に、構文的に重要な行を除去するリスクをある程度導入する。ベースラインのFunction RAG（92.3%）から我々の手法（87.3%）へのわずかな低下はこの圧縮と妥当性のトレードオフを反映しており、5%の低下により、下流課題に対する実用的なコード妥当性を維持しながら大幅に高い圧縮率が可能になる。

## 章まとめ

- Long Code Completionでtree-sitterを用いて圧縮後のAST正しさ率を評価した（表8）。
- トークンレベル手法はLLMLingua2が0.29%、Selective Contextが12.4%とほぼゼロで、Random Token Prunerでも49.6%にとどまる。
- 行レベルではFunction RAGが92.3%、そこにSWE-Prunerを重ねると87.3%で、Random Line Pruner（78.2%）より高い。
- LongCodeZip単体は89.3%だが、SWE-Prunerを重ねると76.8%まで下がる。
- Function RAGからの5%低下は、第二段階プルーニングによる圧縮率向上と構文妥当性のトレードオフとして説明される。

## 確認メモ

- 表8のカテゴリ見出し行（Baseline (No Compression)など）は値を持たない行として再現し、「+ Random Line Pruner」「+ SWE-Pruner」のインデントは「+」表記のみで再現した。
- 本文は87.3%を「competitive with random line pruning (78.2%)」と表現しているが、数値上は上回っている。原文通り収録した。
- Full ContextとNo Contextはどちらも98.5%で、圧縮なしでも100%にはならない点は本文で説明されていない。
