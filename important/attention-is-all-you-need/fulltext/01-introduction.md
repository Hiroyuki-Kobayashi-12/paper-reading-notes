# 1 Introduction（序論）

## 原文（English）

Recurrent neural networks, long short-term memory [13] and gated recurrent [7] neural networks in particular, have been firmly established as state of the art approaches in sequence modeling and transduction problems such as language modeling and machine translation [35, 2, 5]. Numerous efforts have since continued to push the boundaries of recurrent language models and encoder-decoder architectures [38, 24, 15].

Recurrent models typically factor computation along the symbol positions of the input and output sequences. Aligning the positions to steps in computation time, they generate a sequence of hidden states $h_{t}$, as a function of the previous hidden state $h_{t-1}$ and the input for position $t$. This inherently sequential nature precludes parallelization within training examples, which becomes critical at longer sequence lengths, as memory constraints limit batching across examples.

Recent work has achieved significant improvements in computational efficiency through factorization tricks [21] and conditional computation [32], while also improving model performance in case of the latter. The fundamental constraint of sequential computation, however, remains.

Attention mechanisms have become an integral part of compelling sequence modeling and transduction models in various tasks, allowing modeling of dependencies without regard to their distance in the input or output sequences [2, 19]. In all but a few cases [27], however, such attention mechanisms are used in conjunction with a recurrent network.

In this work we propose the Transformer, a model architecture eschewing recurrence and instead relying entirely on an attention mechanism to draw global dependencies between input and output. The Transformer allows for significantly more parallelization and can reach a new state of the art in translation quality after being trained for as little as twelve hours on eight P100 GPUs.

## 直訳

回帰型ニューラルネットワーク、とりわけ長短期記憶（long short-term memory）[13]とゲート付き回帰型（gated recurrent）[7]ニューラルネットワークは、言語モデリングや機械翻訳[35, 2, 5]といった系列モデリング（sequence modeling）と変換（transduction）の問題において、最先端のアプローチとして確固たる地位を築いてきた。その後も多くの取り組みが、回帰型言語モデルとエンコーダ・デコーダアーキテクチャの限界を押し広げ続けている[38, 24, 15]。

回帰モデルは通常、計算を入力系列と出力系列のシンボル位置に沿って分解する（factor computation）。位置を計算時間のステップに対応づけ、位置 $t$ の入力と前の隠れ状態 $h_{t-1}$ の関数として、隠れ状態の系列 $h_{t}$ を生成する。この本質的に逐次的な性質により、訓練例の内部での並列化が妨げられるが、これは系列長が長くなるほど重大になる。メモリの制約により、例をまたいだバッチ化が制限されるからである。

最近の研究では、因数分解のトリック[21]や条件付き計算[32]により計算効率が大幅に改善され、後者についてはモデルの性能も改善された。しかし、逐次計算という根本的な制約は残ったままである。

注意機構（attention mechanisms）は、様々なタスクにおける優れた系列モデリングと変換モデルの不可欠な一部となっており、入力系列や出力系列内での距離にかかわらず依存関係をモデル化することを可能にする[2, 19]。しかし、ごく少数の場合[27]を除いて、このような注意機構は回帰ネットワークと組み合わせて用いられる。

本研究では、回帰を排し、代わりに注意機構のみに依拠して入力と出力の間の大域的な依存関係（global dependencies）を引き出すモデルアーキテクチャ、Transformerを提案する。Transformerは大幅な並列化を可能にし、8基のP100 GPUでわずか12時間の訓練で、翻訳品質における新たな最先端に到達できる。

## 章まとめ

- RNN（特にLSTMとGRU）は系列モデリングと変換の最先端だったが、位置を計算時間に対応づける逐次性のため、訓練例内部の並列化ができず、長い系列ほど問題になる。
- 因数分解や条件付き計算で効率は改善されたが、逐次計算という根本的な制約は残った。
- 注意機構は距離によらない依存関係のモデリングを可能にしたが、従来はほぼ常に回帰ネットワークと併用されていた。
- 本研究の提案：回帰を排し、注意機構のみで入力と出力の大域的な依存関係を扱うTransformer。8基のP100 GPUで12時間の訓練で翻訳品質の新記録に到達できる。
