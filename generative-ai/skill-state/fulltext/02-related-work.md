# 2 Related Work（関連研究）

## 原文（English）

### 2.1 Procedural Skills for LLM Agents

Existing research on reusable procedural skills primarily addresses skill discovery, representation, composition and and security threat modeling (Badhe et al., 2026; Badhe and Tiwari, 2026). Our work instead focuses on the largely unexplored mechanics of skill execution once a skill has been selected.

### 2.2 Memory Architectures for Long-Horizon Agents

Long-horizon agent architectures typically preserve conversational semantics through episodic retrieval (Park et al., 2023) or persistent storage (Chhikara et al., 2025; Zhong et al., 2024). These methods leave execution state implicitly distributed across accumulated logs. SKILL.state instead isolates execution into an explicit, mutable runtime state, eliminating the need to repeatedly reconstruct world models from textual history. Frameworks like LangGraph use auxiliary structured state to orchestrate workflows across agent nodes. However, these systems still rely on conversational transcripts as the primary reasoning substrate. SKILL.state replaces this substrate by discarding intermediate reasoning traces immediately after producing validated state transitions.

### 2.3 Dialogue State Tracking

Dialogue State Tracking (DST) maintains user slot values across conversational turns in task-oriented dialogue (Williams et al., 2013; Henderson et al., 2014; Rastogi et al., 2020; Wu et al., 2019; Heck et al., 2020; Hosseini-Asl et al., 2020). While both DST and SKILL.state maintain structured representations, they differ fundamentally in execution mechanics: DST tracks auxiliary state alongside full conversational transcripts in quasi-static dialogues, whereas SKILL.state treats the structured state as a sufficient statistic, discarding conversational history to execute autonomous skills in dynamic environments with bounded prompt footprints.

### 2.4 Context Management and Long-Context Reasoning

Language models exhibit degraded retrieval over long contexts (Liu et al., 2024; Zhang et al., 2024), motivating streaming attention (Xiao et al., 2024b) and prompt compression techniques (Jiang et al., 2023; Li et al., 2023). Rather than attempting to process or compress extended conversational histories, SKILL.state prevents history accumulation entirely by maintaining the canonical execution state required for the next computation.

## 直訳

### 2.1 LLMエージェントのための手続き型スキル（Procedural Skills for LLM Agents）

再利用可能な手続き型スキル（reusable procedural skills）に関する既存の研究は、主にスキルの発見（skill discovery）、表現（representation）、合成（composition）、そしてセキュリティ脅威モデリング（security threat modeling）を扱っている（Badhe et al., 2026; Badhe and Tiwari, 2026）。これに対して我々の研究は、スキルが一度選択された後の、スキル実行の仕組み（mechanics of skill execution）という、ほとんど未開拓の領域に焦点を当てる。

### 2.2 長ホライズンエージェントのためのメモリアーキテクチャ（Memory Architectures for Long-Horizon Agents）

長ホライズンエージェントのアーキテクチャは通常、エピソード検索（episodic retrieval）（Park et al., 2023）や永続ストレージ（persistent storage）（Chhikara et al., 2025; Zhong et al., 2024）を通じて会話のセマンティクス（conversational semantics）を保持する。これらの手法は、実行状態（execution state）を蓄積されたログ全体に暗黙的に分散させたままにする。これに対して SKILL.state は、実行を明示的で変更可能なランタイム状態（explicit, mutable runtime state）へ分離し、テキスト履歴から世界モデル（world models）を繰り返し再構成する必要をなくす。LangGraph のようなフレームワークは、エージェントノード間のワークフローを編成（orchestrate）するために補助的な構造化状態（auxiliary structured state）を使う。しかし、これらのシステムは依然として会話トランスクリプト（conversational transcripts）を主要な推論の基盤（reasoning substrate）として頼っている。SKILL.state は、検証済みの状態遷移（validated state transitions）を生成した直後に中間の推論トレースを破棄することで、この基盤そのものを置き換える。

### 2.3 対話状態追跡（Dialogue State Tracking）

対話状態追跡（DST: Dialogue State Tracking）は、タスク指向対話（task-oriented dialogue）において、会話ターンにわたってユーザーのスロット値（slot values）を保持する（Williams et al., 2013; Henderson et al., 2014; Rastogi et al., 2020; Wu et al., 2019; Heck et al., 2020; Hosseini-Asl et al., 2020）。DST と SKILL.state はどちらも構造化された表現を保持する点では共通するが、実行の仕組み（execution mechanics）において根本的に異なる。DST は準静的（quasi-static）な対話において、完全な会話トランスクリプトと並行して補助的な状態を追跡するのに対し、SKILL.state は構造化状態を十分統計量（sufficient statistic）として扱い、会話履歴を破棄して、動的な環境において有界なプロンプトフットプリント（bounded prompt footprints）の下で自律スキルを実行する。

### 2.4 コンテキスト管理と長コンテキスト推論（Context Management and Long-Context Reasoning）

言語モデルは長いコンテキストにおいて検索性能の劣化（degraded retrieval）を示し（Liu et al., 2024; Zhang et al., 2024）、それがストリーミングアテンション（streaming attention）（Xiao et al., 2024b）やプロンプト圧縮（prompt compression）技術（Jiang et al., 2023; Li et al., 2023）の動機となっている。SKILL.state は、拡張された会話履歴を処理したり圧縮したりしようとするのではなく、次の計算に必要な正準の実行状態（canonical execution state）を保持することで、履歴の蓄積そのものを完全に防ぐ。

## 章まとめ

- 2.1：先行研究はスキルの発見・表現・合成・セキュリティが中心で、「選択された後の実行の仕組み」は未開拓、という位置づけ。
- 2.2：エピソード検索や永続ストレージ型のメモリは、状態がログに暗黙的に分散したまま。LangGraph も補助的な構造化状態を使うが、推論の基盤は会話トランスクリプトのまま。SKILL.state はその基盤自体を置き換える。
- 2.3：DST との違いは、状態を「トランスクリプトと並行する補助情報」ではなく「十分統計量」として扱い、履歴を破棄する点。
- 2.4：長コンテキストの検索劣化への対処として、履歴を圧縮するのではなく、履歴を蓄積させない、という立場を取る。
