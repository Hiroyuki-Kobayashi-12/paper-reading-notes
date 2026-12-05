# 7 Limitations（限界）

## 原文（English）

SKILL.state assumes that the execution state can be made a *sufficient statistic* for future execution: that everything in the past bearing on future actions can be projected into the structured state as soon as it becomes known. Where this holds, discarding intermediate reasoning and conversational history is lossless. However, this assumption fails in three distinct settings: (1) when no fixed schema is known in advance and the relevant state structure must be discovered dynamically during execution; (2) when a correct state update depends on an earlier observation whose relevance was not recognized when first observed, and was therefore never committed to state; and (3) when the task objective is defined over the historical trajectory itself (e.g., auditing, debugging provenance, or explaining past actions), where interaction history is the target output rather than operational overhead.

Our current implementation focuses on single-agent procedural execution. While the explicit state abstraction extends naturally to multi-agent systems—where a shared execution state acts as the central coordination substrate instead of exchanging quadratic conversational transcripts—multi-agent environments introduce concurrent writes, requiring deterministic conflict-resolution semantics in the merge operator $\oplus$ that our single-agent setting does not exercise.

Finally, SKILL.state relies on the language model to propose valid structured state patches. Because schema ownership and validation reside in the deterministic runtime rather than the model, malformed outputs cannot corrupt persistent state $\Sigma_{t}$; an invalid patch triggers a rollback-retry cycle. For smaller open-weight models, integrating grammar-constrained decoding can eliminate syntactic formatting errors, allowing the model to focus entirely on semantic state transitions.

## 直訳

SKILL.state は、実行状態を将来の実行に対する十分統計量（sufficient statistic）にできることを仮定している。すなわち、将来の行動に関わる過去のすべてが、それが知られた時点ですぐに構造化状態へ射影（projected）できるという仮定である。この仮定が成り立つ場合、中間推論と会話履歴の破棄は無損失（lossless）である。しかし、この仮定は3つの異なる状況では成り立たない。(1) 固定されたスキーマ（schema）が事前に知られておらず、関連する状態構造を実行中に動的に発見（discovered dynamically）しなければならない場合。(2) 正しい状態更新が、最初に観測された時点でその関連性が認識されず、そのため状態にコミット（committed）されることがなかった初期の観測に依存している場合。(3) タスクの目的そのものが歴史的な軌跡（historical trajectory）に対して定義されている場合（例：監査（auditing）、出所のデバッグ（debugging provenance）、過去の行動の説明）であり、相互作用履歴が運用上のオーバーヘッド（operational overhead）ではなく目標出力（target output）そのものである場合。

我々の現在の実装は、単一エージェント（single-agent）の手続き型実行に焦点を当てている。明示的な状態の抽象はマルチエージェントシステムへも自然に拡張できる——そこでは、共有された実行状態が、二次的な会話トランスクリプト（quadratic conversational transcripts）を交換する代わりに、中心的な調整基盤（central coordination substrate）として働く——が、マルチエージェント環境は同時書き込み（concurrent writes）をもたらし、マージ演算子 $\oplus$ における決定論的な競合解決セマンティクス（deterministic conflict-resolution semantics）を必要とする。これは我々の単一エージェント設定では検証されていない。

最後に、SKILL.state は、有効な構造化状態パッチ（structured state patches）を提案することを言語モデルに依存している。スキーマの所有権（schema ownership）と検証はモデルではなく決定論的なランタイム側にあるため、不正な形式の出力（malformed outputs）が永続的な状態 $\Sigma_{t}$ を破壊することはない。無効なパッチはロールバック・リトライのサイクル（rollback-retry cycle）を引き起こす。より小さいオープンウェイトモデルについては、文法制約付きデコーディング（grammar-constrained decoding）を統合することで構文的な書式エラーを排除でき、モデルは意味的な状態遷移（semantic state transitions）に完全に集中できるようになる。

## 章まとめ

- 前提は「状態を十分統計量にできること」。成り立てば履歴破棄は無損失だが、崩れる場面が3つある：①スキーマを実行中に発見しなければならない場合、②関連性が当時認識されず状態に入らなかった過去の観測が後で必要になる場合、③監査や出所追跡のように履歴自体が目的の場合。
- 現在の実装は単一エージェントのみ。マルチエージェントでは共有状態への同時書き込みと、$\oplus$ の競合解決セマンティクスが未検証の課題になる。
- 状態パッチの提案はモデル依存だが、検証は決定論的ランタイム側にあるため不正な出力で $\Sigma_t$ は壊れず、無効なパッチはロールバック・リトライになる。
- 小さいオープンウェイトモデルの書式エラー対策として、文法制約付きデコーディングの統合が今後の方向として挙げられている。
