# 2 Background（背景）

## 原文（English）

The goal of reducing sequential computation also forms the foundation of the Extended Neural GPU [16], ByteNet [18] and ConvS2S [9], all of which use convolutional neural networks as basic building block, computing hidden representations in parallel for all input and output positions. In these models, the number of operations required to relate signals from two arbitrary input or output positions grows in the distance between positions, linearly for ConvS2S and logarithmically for ByteNet. This makes it more difficult to learn dependencies between distant positions [12]. In the Transformer this is reduced to a constant number of operations, albeit at the cost of reduced effective resolution due to averaging attention-weighted positions, an effect we counteract with Multi-Head Attention as described in section 3.2.

Self-attention, sometimes called intra-attention is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. Self-attention has been used successfully in a variety of tasks including reading comprehension, abstractive summarization, textual entailment and learning task-independent sentence representations [4, 27, 28, 22].

End-to-end memory networks are based on a recurrent attention mechanism instead of sequence-aligned recurrence and have been shown to perform well on simple-language question answering and language modeling tasks [34].

To the best of our knowledge, however, the Transformer is the first transduction model relying entirely on self-attention to compute representations of its input and output without using sequence-aligned RNNs or convolution.

In the following sections, we will describe the Transformer, motivate self-attention and discuss its advantages over models such as [17, 18] and [9].

## 直訳

逐次計算を減らすという目標は、Extended Neural GPU [16]、ByteNet [18]、ConvS2S [9] の基礎にもなっている。これらはすべて畳み込みニューラルネットワークを基本的な構成要素として用い、すべての入出力位置について隠れ表現を並列に計算する。これらのモデルでは、任意の2つの入出力位置からの信号を関連づけるのに必要な演算の数が、位置間の距離とともに増大する。ConvS2Sでは線形に、ByteNetでは対数的に増大する。このため、離れた位置間の依存関係を学習することがより困難になる[12]。Transformerでは、これは定数回の演算に削減される。ただし、注意で重み付けされた位置を平均化することによる実効的な解像度の低下という代償を伴う。この効果は、第3.2節で述べるMulti-Head Attentionによって相殺する。

自己注意（self-attention）は、自己内注意（intra-attention）と呼ばれることもあり、系列の表現を計算するために、単一の系列の異なる位置同士を関連づける注意機構である。自己注意は、読解、抽象型要約、テキスト含意、タスクに依存しない文表現の学習を含む様々なタスクで成功裏に用いられてきた[4, 27, 28, 22]。

エンドツーエンドのメモリネットワーク（end-to-end memory networks）は、系列に沿った回帰の代わりに回帰的な注意機構に基づいており、平易な言語の質問応答と言語モデリングのタスクで良い性能を示すことが分かっている[34]。

しかし我々の知る限り、Transformerは、系列に沿ったRNNや畳み込みを用いることなく、入力と出力の表現を計算するのに完全に自己注意に依拠する、初めての変換モデルである。

以下の節では、Transformerを説明し、自己注意の動機を述べ、[17, 18]や[9]のようなモデルに対するその利点を論じる。

## 章まとめ

- 逐次計算の削減は、Extended Neural GPU、ByteNet、ConvS2SといったCNNベースのモデルにも共通する目標だった。ただしCNNでは、任意の2位置を結ぶ演算数が距離とともに増大（ConvS2Sは線形、ByteNetは対数）し、遠距離の依存関係の学習が難しい。
- Transformerでは任意の2位置の結合が定数回の演算で済む。代償として注意重み付き位置の平均化による実効解像度の低下があるが、Multi-Head Attention（§3.2）で対処する。
- 自己注意（自己内注意）は、単一の系列内の異なる位置を関連づけて系列の表現を計算する機構で、読解・要約・含意・文表現学習などで実績がある。
- エンドツーエンドメモリネットワークは回帰的な注意機構に基づくが、Transformerは系列に沿ったRNNも畳み込みも使わず、完全に自己注意のみに依拠する初めての変換モデルである。
