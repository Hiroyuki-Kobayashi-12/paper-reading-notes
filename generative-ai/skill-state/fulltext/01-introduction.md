# 1 Introduction（序論）

## 原文（English）

Large Language Models (LLMs) have rapidly evolved from passive language interfaces into autonomous systems capable of iterative reasoning, tool use, and interaction with external environments (Yao et al., 2022; Schick et al., 2023; Qin et al., 2024; Wu et al., 2023). Recent work further demonstrates that these capabilities can be encapsulated as reusable procedural skills, enabling agents to perform software engineering, workflow automation, web interaction, and scientific discovery through modular compositions of specialized behaviors (Badhe et al., 2026). As agents increasingly execute long-running procedures, execution itself becomes a systems problem rather than purely a reasoning problem.

Modern agent runtimes almost universally adopt a conversational execution model. At every execution step, the language model receives the original skill specification together with an ever-growing transcript of previous reasoning, actions, observations, and tool outputs (Yao et al., 2022; Mialon et al., 2023). Although memory systems alleviate context growth through summarization or retrieval (Packer et al., 2023; Wang et al., 2023; Zhong et al., 2023), they preserve the same execution semantics: future decisions are conditioned on textual reconstructions of past execution rather than an explicit representation of the current execution state.

This design introduces fundamental limitations for long-horizon procedural skills. Prompt size grows with execution length, increasing token consumption and inference cost (Liu et al., 2024; Xiao et al., 2024a). Historical observations and obsolete reasoning remain embedded in the context long after they cease to be relevant, requiring the model to continually distinguish current facts from historical artifacts. Consequently, execution correctness increasingly depends on reconstructing state from accumulated textual history.

In this paper, we introduce SKILL.state, a runtime architecture that reformulates procedural skill execution as explicit state transitions rather than conversational history accumulation. Figure 1 provides an overview of the proposed runtime. At execution step $t$, the language model receives only three inputs:

$$A_{t}=(P,\Sigma_{t},O_{t}), \tag{1}$$

where $P$ denotes the immutable procedural specification, $\Sigma_{t}$ is the structured execution state, and $O_{t}$ is the latest environment observation. After producing a validated state update, the intermediate reasoning trace is discarded while only the updated execution state is retained. Consequently, execution depends strictly on the current world state instead of replaying historical trajectories.

To evaluate this hypothesis, we evaluate SKILL.state across both synthetic and real-world benchmarks: SkillExecBench, a controlled benchmark designed for long-horizon procedural skill execution under scaling, noise, and state recovery; InterCode CTF (Yang et al., 2023), featuring interactive Linux terminal exploitation; and Sierra $\tau$-Bench (Yao et al., 2024), evaluating multi-turn customer-service workflows over complex database APIs.

Experimental results demonstrate that explicit execution state substantially improves the scalability of long-horizon procedural skills by maintaining bounded prompt sizes while cutting token consumption and outperforming history-based and compression-based baselines across multiple model families.

Our contributions are summarized as follows:

- We propose SKILL.state, a runtime architecture that executes procedural skills through explicit structured execution state where intermediate reasoning is discarded after each step, proving a strictly bounded $\mathcal{O}(1)$ prompt footprint and $\mathcal{O}(T)$ cumulative token complexity.
- We present SkillExecBench, alongside evaluations on public benchmarks (InterCode CTF and Sierra $\tau$-Bench), for evaluating long-horizon procedural skill execution in sequential, stateful environments.
- Across multiple execution horizons and runtime baselines, we demonstrate that state-centric execution maintains competitive task performance while substantially reducing prompt growth and cumulative token consumption across both proprietary and open-weight models.

> Figure 1: Overview of the SKILL.state architecture.（図1：SKILL.state アーキテクチャの概要。図そのものは arXiv HTML 版の Figure 1 を参照）

![Figure 1 切り抜き](../images/fig1.png)

## 直訳

大規模言語モデル（LLM: Large Language Models）は、受動的な言語インターフェースから、反復的な推論（iterative reasoning）、ツール利用（tool use）、外部環境との相互作用（interaction with external environments）が可能な自律システムへと急速に進化してきた（Yao et al., 2022; Schick et al., 2023; Qin et al., 2024; Wu et al., 2023）。近年の研究はさらに、これらの能力を再利用可能な手続き型スキル（reusable procedural skills）としてカプセル化（encapsulate）できることを示しており、エージェントは特化した振る舞いのモジュール的な組み合わせ（modular compositions）を通じて、ソフトウェアエンジニアリング、ワークフロー自動化、Web操作、科学的発見を行えるようになっている（Badhe et al., 2026）。エージェントが長時間にわたる手続きを実行することが増えるにつれて、実行そのものが、純粋な推論の問題ではなくシステムの問題（systems problem）になってきている。

現代のエージェント実行環境（agent runtimes）は、ほぼ例外なく会話型の実行モデル（conversational execution model）を採用している。各実行ステップにおいて、言語モデルは元のスキル仕様（skill specification）とともに、過去の推論、行動、観測、ツール出力からなる増え続けるトランスクリプト（transcript）を受け取る（Yao et al., 2022; Mialon et al., 2023）。メモリシステム（memory systems）は要約（summarization）や検索（retrieval）によってコンテキストの増大を緩和するものの（Packer et al., 2023; Wang et al., 2023; Zhong et al., 2023）、同じ実行セマンティクス（execution semantics）を保持している。すなわち、将来の意思決定は、現在の実行状態の明示的な表現（explicit representation）ではなく、過去の実行をテキストで再構成したもの（textual reconstructions）に条件付けられている。

この設計は、長ホライズンの手続き型スキルに対して根本的な限界をもたらす。プロンプトサイズは実行の長さとともに増大し、トークン消費と推論コストを増加させる（Liu et al., 2024; Xiao et al., 2024a）。過去の観測や陳腐化した推論は、関連性を失った後も長くコンテキストに埋め込まれたまま残り、モデルは現在の事実と歴史的な産物（historical artifacts）を継続的に区別し続けなければならない。その結果、実行の正しさは、蓄積されたテキスト履歴から状態を再構成することにますます依存するようになる。

本論文では、手続き型スキルの実行を、会話履歴の蓄積ではなく明示的な状態遷移（explicit state transitions）として再定式化するランタイムアーキテクチャ（runtime architecture）である SKILL.state を導入する。Figure 1 は提案するランタイムの概要を示す。実行ステップ $t$ において、言語モデルが受け取る入力は次の3点のみである：

$$A_{t}=(P,\Sigma_{t},O_{t}), \tag{1}$$

ここで $P$ は不変の手続き仕様（immutable procedural specification）、$\Sigma_{t}$ は構造化された実行状態（structured execution state）、$O_{t}$ は最新の環境観測（latest environment observation）を表す。検証済みの状態更新（validated state update）を生成した後、中間の推論トレース（intermediate reasoning trace）は破棄され、更新された実行状態のみが保持される。その結果、実行は歴史的な軌跡（historical trajectories）を再生することにではなく、厳密に現在の世界状態（current world state）に依存する。

この仮説を評価するために、我々は SKILL.state を合成ベンチマークと実世界ベンチマークの両方で評価する。すなわち、スケーリング、ノイズ、状態回復（state recovery）の下での長ホライズン手続き型スキル実行のために設計された管理されたベンチマークである SkillExecBench、対話的な Linux ターミナル悪用（interactive Linux terminal exploitation）を特徴とする InterCode CTF（Yang et al., 2023）、そして複雑なデータベース API 上の複数ターンにわたるカスタマーサービスのワークフローを評価する Sierra $\tau$-Bench（Yao et al., 2024）である。

実験結果は、明示的な実行状態が、プロンプトサイズを有界（bounded）に保ちながらトークン消費を削減し、複数のモデルファミリーにわたって履歴ベースおよび圧縮ベースのベースライン（history-based and compression-based baselines）を上回ることで、長ホライズン手続き型スキルのスケーラビリティを大幅に改善することを示している。

我々の貢献は以下のようにまとめられる：

- 我々は SKILL.state を提案する。これは、中間推論を各ステップの後に破棄する明示的な構造化実行状態（explicit structured execution state）を通じて手続き型スキルを実行するランタイムアーキテクチャであり、厳密に有界な $\mathcal{O}(1)$ のプロンプトフットプリント（prompt footprint）と $\mathcal{O}(T)$ の累積トークン計算量（cumulative token complexity）を証明する。
- 我々は、逐次的で状態を持つ環境（sequential, stateful environments）における長ホライズン手続き型スキル実行を評価するために、SkillExecBench を提示し、あわせて公開ベンチマーク（InterCode CTF および Sierra $\tau$-Bench）での評価を行う。
- 複数の実行ホライズンとランタイムベースラインにわたって、状態中心の実行（state-centric execution）が、プロプライエタリモデルとオープンウェイトモデル（proprietary and open-weight models）の双方において、プロンプト増大と累積トークン消費を大幅に削減しながら、競合力のあるタスク性能を維持することを示す。

## 章まとめ

- LLMエージェントが長時間の手続きを実行する時代になり、実行は「推論の問題」ではなく「システムの問題」になった、という問題意識から始まる。
- 既存の会話型実行モデルは、増え続けるトランスクリプトを毎ステップ入力するため、プロンプト増大・コスト増・古い情報との混同という根本的な限界を持つ。要約や検索を使うメモリシステムも、実行セマンティクス自体は変えていない。
- SKILL.state は実行を「会話履歴の蓄積」から「明示的な状態遷移」へ再定式化し、各ステップの入力を $A_t=(P,\Sigma_t,O_t)$ の3点に限定する。推論トレースは検証後に破棄される。
- 評価は SkillExecBench（合成）、InterCode CTF、Sierra $\tau$-Bench の3ベンチマークで行う。
- 貢献は3点：$\mathcal{O}(1)$ プロンプトと $\mathcal{O}(T)$ 累積トークンをうたうランタイムの提案、新ベンチマーク SkillExecBench、複数モデルファミリーでの実証。
