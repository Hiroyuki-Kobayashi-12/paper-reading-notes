# Appendix A: Empirical Results on GLM Model（GLMモデルでの実証結果）

## 原文（English）

In our main experiments, we demonstrated that Claude Sonnet 4.5 dedicates 76.1% of its token budget to read operations when solving software engineering tasks on SWE-Bench Verified. To verify whether this token consumption pattern generalizes across different model architectures, we extend our analysis to GLM-4.6, an open-source large language model with fundamentally different training methodology and architecture. We conduct parallel analysis on GLM-4.6 agent trajectories using the same experimental setup as in Section 3, categorizing token usage into read, edit, and execute operations. The results reveal consistent patterns that validate the model-agnostic nature of context pruning needs in coding agents.

Figure 5: Token cost distribution over different tool calls for Mini-SWE-Agent with GLM-4.6 on SWE-Bench Verified. Read operations dominate token consumption at 67.5%, further validating the necessity of context pruning mechanisms across different backbone models.

![Figure 5 切り抜き](../images/fig5.png)

As illustrated in Figure 5, GLM-4.6 exhibits remarkably similar token consumption patterns to Claude Sonnet 4.5. Read-type operations account for 67.5% of total tokens (2.89M), demonstrating that the dominance of codebase exploration remains consistent across different model architectures. Edit and execute operations consume 18.5% (0.79M) and 14.0% (0.60M) respectively, with their relative proportions slightly different from Claude Sonnet 4.5 but still maintaining read operations as the overwhelming majority. This cross-model consistency strongly reinforces our motivation for context pruning: regardless of the underlying model architecture, training methodology, or parameter scale, coding agents universally spend the majority of their token budget on codebase exploration rather than reasoning or editing. These findings establish that SWE-Pruner addresses a fundamental inefficiency inherent to the agentic workflow itself, rather than model-specific behavior.

## 直訳

我々の主実験では、Claude Sonnet 4.5がSWE-Bench Verifiedでソフトウェアエンジニアリング課題を解く際、トークン予算の76.1%を読み取り操作に費やすことを示した。このトークン消費パターンが異なるモデル構造にわたって一般化するかどうかを検証するため、我々は分析を、訓練方法と構造が根本的に異なるオープンソースの大規模言語モデルであるGLM-4.6へ拡張する。我々は、§3と同じ実験設定を用いてGLM-4.6のエージェント軌跡について並行分析を行い、トークン使用量を読み取り、編集、実行の操作に分類する。結果は一貫したパターンを明らかにし、コーディングエージェントにおける文脈刈り込みの必要性がモデルに依存しない性質を持つことを裏付ける。

図5：SWE-Bench VerifiedにおけるGLM-4.6を用いたMini-SWE-Agentの、異なるツール呼び出しにわたるトークンコストの分布。読み取り操作が67.5%でトークン消費を支配しており、異なるバックボーンモデルにわたる文脈刈り込み機構の必要性をさらに裏付ける。

![Figure 5 切り抜き](../images/fig5.png)

図5に示すように、GLM-4.6はClaude Sonnet 4.5と著しく似たトークン消費パターンを示す。読み取り型の操作は全トークンの67.5%（2.89M）を占め、コードベース探索の支配が異なるモデル構造にわたって一貫していることを示す。編集と実行の操作はそれぞれ18.5%（0.79M）と14.0%（0.60M）を消費し、その相対的な割合はClaude Sonnet 4.5とはわずかに異なるが、それでも読み取り操作が圧倒的多数を保っている。このモデルを横断した一貫性は、文脈刈り込みに対する我々の動機を強く補強する。すなわち、基盤となるモデル構造、訓練方法、パラメータ規模にかかわらず、コーディングエージェントは普遍的に、推論や編集ではなくコードベース探索にトークン予算の大部分を費やす。これらの知見は、SWE-Prunerがモデル固有の振る舞いではなく、エージェント的ワークフロー自体に内在する根本的な非効率に対処することを確立する。

## 章まとめ

- Claude Sonnet 4.5では読み取り操作がトークン予算の76.1%を占めた（主実験）。
- GLM-4.6でも読み取りが67.5%（2.89M）、編集18.5%（0.79M）、実行14.0%（0.60M）と、読み取り支配のパターンが再現した（図5）。
- モデル構造・訓練方法・規模が違っても、コーディングエージェントはトークンの大半をコードベース探索に使う。
- したがって文脈刈り込みの必要性はモデル固有ではなく、エージェント的ワークフロー自体の根本的な非効率への対処である。
