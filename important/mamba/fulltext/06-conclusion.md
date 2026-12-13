# 6 Conclusion（結論）

## 原文（English）

We introduce a selection mechanism to structured state space models, allowing them to perform context-dependent reasoning while scaling linearly in sequence length. When incorporated into a simple attention-free architecture, Mamba achieves state-of-the-art results on a diverse set of domains, where it matches or exceeds the performance of strong Transformer models. We are excited about the broad applications of selective state space models to build foundation models for different domains, especially in emerging modalities requiring long context such as genomics, audio, and video. Our results suggest that Mamba is a strong candidate to be a general sequence model backbone.

**Acknowledgments**

We thank Karan Goel, Arjun Desai, and Kush Bhatia for helpful feedback on the draft.

## 直訳

我々は構造化状態空間モデルに選択機構（selection mechanism）を導入し、系列長に対して線形にスケールしながら、文脈依存の推論（context-dependent reasoning）を行うことを可能にした。単純な注意なし（attention-free）アーキテクチャに組み込まれると、Mambaは多様なドメインの集合において最先端の結果を達成し、強力なTransformerモデルの性能に匹敵するか、それを上回る。我々は、異なるドメインのための基盤モデルを構築するための選択的状態空間モデルの広範な応用、特にゲノミクス、音声、動画のような長い文脈を必要とする新興モダリティにおける応用に期待している。我々の結果は、Mambaが汎用的な系列モデルのバックボーン（general sequence model backbone）の有力な候補であることを示唆している。

**謝辞（Acknowledgments）**

原稿への有益なフィードバックについて、Karan Goel、Arjun Desai、Kush Bhatiaに感謝する。

## 章まとめ

- 構造化SSMへの選択機構の導入により、系列長に対して線形にスケールしながら文脈依存の推論が可能になった。
- 単純な注意なしアーキテクチャに組み込んだMambaは、多様なドメインで最先端の結果を達成し、強力なTransformerモデルに匹敵するか上回る。
- 選択的SSMは、ゲノミクス・音声・動画のような長い文脈を要する新興モダリティを含む、異なるドメインの基盤モデル構築への広範な応用が期待される。
- 結論として、Mambaは汎用的な系列モデルのバックボーンの有力な候補である。
