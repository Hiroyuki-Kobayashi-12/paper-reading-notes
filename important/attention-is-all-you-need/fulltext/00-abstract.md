# Abstract（要旨）

## 原文（English）

The dominant sequence transduction models are based on complex recurrent or convolutional neural networks that include an encoder and a decoder. The best performing models also connect the encoder and decoder through an attention mechanism. We propose a new simple network architecture, the Transformer, based solely on attention mechanisms, dispensing with recurrence and convolutions entirely. Experiments on two machine translation tasks show these models to be superior in quality while being more parallelizable and requiring significantly less time to train. Our model achieves 28.4 BLEU on the WMT 2014 English-to-German translation task, improving over the existing best results, including ensembles, by over 2 BLEU. On the WMT 2014 English-to-French translation task, our model establishes a new single-model state-of-the-art BLEU score of 41.8 after training for 3.5 days on eight GPUs, a small fraction of the training costs of the best models from the literature. We show that the Transformer generalizes well to other tasks by applying it successfully to English constituency parsing both with large and limited training data.

## 直訳

支配的な系列変換（sequence transduction）モデルは、エンコーダとデコーダを含む複雑な回帰型あるいは畳み込み型のニューラルネットワークに基づいている。最も性能の良いモデルは、注意機構（attention mechanism）を通じてエンコーダとデコーダも接続している。我々は、注意機構のみに基づき、回帰と畳み込みを完全に排した、新しいシンプルなネットワークアーキテクチャ、Transformerを提案する。2つの機械翻訳タスクにおける実験は、これらのモデルが品質において優れており、より並列化可能で、訓練に要する時間が大幅に少ないことを示す。我々のモデルは、WMT 2014英語→ドイツ語翻訳タスクで28.4 BLEUを達成し、アンサンブルを含む既存の最良の結果を2 BLEU以上上回った。WMT 2014英語→フランス語翻訳タスクでは、我々のモデルは、8基のGPUで3.5日間訓練した後、新しい単一モデルとして最先端のBLEUスコア41.8を確立した。これは文献中の最良のモデルの訓練コストのごく一部である。我々は、Transformerが他のタスクにも良く汎化することを、訓練データが大量の場合と限られた場合の両方で、英語の構成素構文解析（English constituency parsing）に適用して成功させることで示す。

## 章まとめ

- 従来の系列変換モデルは、エンコーダ・デコーダを持つ複雑なRNN／CNNに注意機構を組み合わせたものだった。
- 提案するTransformerは、注意機構のみに基づき、回帰と畳み込みを完全に排したシンプルなアーキテクチャである。
- WMT 2014英語→ドイツ語で28.4 BLEU（既存最良を2 BLEU以上上回る）、英語→フランス語で単一モデル最先端の41.8 BLEU（8基のGPUで3.5日間訓練）を達成。
- 訓練データの多い場合と限られた場合の両方で、英語構成素構文解析にも成功し、他タスクへの汎化を示した。
