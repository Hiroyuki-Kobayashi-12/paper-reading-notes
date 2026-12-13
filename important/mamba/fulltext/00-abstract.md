# Abstract（要旨）

## 原文（English）

Foundation models, now powering most of the exciting applications in deep learning, are almost universally based on the Transformer architecture and its core attention module. Many subquadratic-time architectures such as linear attention, gated convolution and recurrent models, and structured state space models (SSMs) have been developed to address Transformers' computational inefficiency on long sequences, but they have not performed as well as attention on important modalities such as language. We identify that a key weakness of such models is their inability to perform content-based reasoning, and make several improvements. First, simply letting the SSM parameters be functions of the input addresses their weakness with discrete modalities, allowing the model to selectively propagate or forget information along the sequence length dimension depending on the current token. Second, even though this change prevents the use of efficient convolutions, we design a hardware-aware parallel algorithm in recurrent mode. We integrate these selective SSMs into a simplified end-to-end neural network architecture without attention or even MLP blocks (Mamba). Mamba enjoys fast inference (5$\times$ higher throughput than Transformers) and linear scaling in sequence length, and its performance improves on real data up to million-length sequences. As a general sequence model backbone, Mamba achieves state-of-the-art performance across several modalities such as language, audio, and genomics. On language modeling, our Mamba-3B model outperforms Transformers of the same size and matches Transformers twice its size, both in pretraining and downstream evaluation.

## 直訳

現在、深層学習における興味深いアプリケーションのほとんどを支えている基盤モデル（Foundation models）は、ほぼ例外なくTransformerアーキテクチャとその中核である注意モジュール（attention module）に基づいている。線形注意（linear attention）、ゲート付き畳み込みモデルと回帰モデル、構造化状態空間モデル（structured state space models, SSMs）など、多くの準二次時間（subquadratic-time）のアーキテクチャが、長い系列に対するTransformerの計算上の非効率性に対処するために開発されてきたが、それらは言語のような重要なモダリティにおいて、注意ほど良い性能を示してこなかった。我々は、そのようなモデルの主要な弱点が、内容に基づく推論（content-based reasoning）を行うことができない点にあることを特定し、いくつかの改良を行う。第一に、単にSSMのパラメータを入力の関数とすることで、離散的なモダリティに対するそれらの弱点に対処し、現在のトークンに応じて、系列長の次元に沿って情報を選択的に伝播させたり忘れたりすることをモデルに可能にする。第二に、この変更により効率的な畳み込みの使用が妨げられるにもかかわらず、我々は回帰モードにおけるハードウェアを意識した並列アルゴリズム（hardware-aware parallel algorithm）を設計する。我々は、これらの選択的SSM（selective SSMs）を、注意も、さらにはMLPブロックさえも持たない、簡素化されたエンドツーエンドのニューラルネットワークアーキテクチャ（Mamba）に統合する。Mambaは高速な推論（Transformerより5$\times$高いスループット）と、系列長に対する線形のスケーリングを享受し、その性能は、100万長までの系列の実データにおいて向上する。一般的な系列モデルのバックボーンとして、Mambaは、言語、音声、ゲノミクスなど、いくつかのモダリティにわたって最先端の性能を達成する。言語モデリングにおいて、我々のMamba-3Bモデルは、事前学習と下流評価の両方において、同じサイズのTransformerを上回り、その2倍のサイズのTransformerに匹敵する。

## 章まとめ

- 基盤モデルはほぼ例外なくTransformerと注意モジュールに基づく。線形注意、ゲート付き畳み込み・回帰モデル、構造化SSMなど準二次時間のアーキテクチャは、長い系列に対する計算の非効率性に対処するために開発されたが、言語のような重要なモダリティでは注意に及ばなかった。
- 主要な弱点は内容に基づく推論ができないことであり、改良は2点：SSMパラメータを入力の関数として現在のトークンに応じて情報を選択的に伝播・忘却させることと、効率的な畳み込みが使えなくなる代わりに回帰モードのハードウェアを意識した並列アルゴリズムを設計すること。
- 選択的SSMを、注意もMLPブロックも持たない簡素化されたエンドツーエンドのアーキテクチャMambaに統合する。
- MambaはTransformerより5$\times$高い推論スループットと系列長に対する線形スケーリングを持ち、100万長までの系列の実データで性能が向上する。
- 言語・音声・ゲノミクスなど複数のモダリティで最先端の性能を達成し、言語モデリングではMamba-3Bが同サイズのTransformerを上回り、2倍のサイズのTransformerに匹敵する（事前学習・下流評価の両方）。
