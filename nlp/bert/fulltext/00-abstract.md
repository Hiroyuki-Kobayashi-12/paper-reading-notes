# Abstract（要旨）

## 原文（English）

We introduce a new language representation model called BERT, which stands for Bidirectional Encoder Representations from Transformers. Unlike recent language representation models (Peters et al., 2018a; Radford et al., 2018), BERT is designed to pre-train deep bidirectional representations from unlabeled text by jointly conditioning on both left and right context in all layers. As a result, the pre-trained BERT model can be fine-tuned with just one additional output layer to create state-of-the-art models for a wide range of tasks, such as question answering and language inference, without substantial task-specific architecture modifications.

BERT is conceptually simple and empirically powerful. It obtains new state-of-the-art results on eleven natural language processing tasks, including pushing the GLUE score to 80.5% (7.7% point absolute improvement), MultiNLI accuracy to 86.7% (4.6% absolute improvement), SQuAD v1.1 question answering Test F1 to 93.2 (1.5 point absolute improvement) and SQuAD v2.0 Test F1 to 83.1 (5.1 point absolute improvement).

## 直訳

我々は、BERT（Bidirectional Encoder Representations from Transformers）と呼ばれる新しい言語表現モデル（language representation model）を導入する。最近の言語表現モデル（Peters et al., 2018a; Radford et al., 2018）とは異なり、BERTは、すべての層において左と右の両方の文脈（context）を共同で条件とすることにより、ラベルなしテキスト（unlabeled text）から深い双方向表現（deep bidirectional representations）を事前学習（pre-train）するよう設計されている。その結果、事前学習済みのBERTモデルは、出力層（output layer）を1つ追加するだけでファインチューニング（fine-tune）でき、タスク固有のアーキテクチャ（architecture）の大幅な変更なしに、質問応答（question answering）や言語推論（language inference）などの幅広いタスクに対して最先端（state-of-the-art）のモデルを作ることができる。

BERTは概念的にシンプルで、経験的に強力である。BERTは11の自然言語処理（natural language processing）タスクで新しい最先端の結果を達成しており、GLUEスコアを80.5%（絶対値で7.7ポイントの改善）、MultiNLIの精度（accuracy）を86.7%（絶対値で4.6%の改善）、SQuAD v1.1質問応答のTest F1を93.2（絶対値で1.5ポイントの改善）、SQuAD v2.0のTest F1を83.1（絶対値で5.1ポイントの改善）まで押し上げたことが含まれる。

## 章まとめ

- BERTは「すべての層で左右両文脈を条件とする」ことで、ラベルなしテキストから深い双方向表現を事前学習する言語表現モデルである。
- 事前学習済みモデルは出力層を1つ追加するだけでファインチューニングでき、タスク固有の大幅なアーキテクチャ変更が不要。
- 11のNLPタスクで最先端を更新：GLUE 80.5%（+7.7）、MultiNLI 86.7%（+4.6）、SQuAD v1.1 Test F1 93.2（+1.5）、SQuAD v2.0 Test F1 83.1（+5.1）。
