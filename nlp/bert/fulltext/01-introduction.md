# 1 Introduction（序論）

## 原文（English）

Language model pre-training has been shown to be effective for improving many natural language processing tasks (Dai and Le, 2015; Peters et al., 2018a; Radford et al., 2018; Howard and Ruder, 2018). These include sentence-level tasks such as natural language inference (Bowman et al., 2015; Williams et al., 2018) and paraphrasing (Dolan and Brockett, 2005), which aim to predict the relationships between sentences by analyzing them holistically, as well as token-level tasks such as named entity recognition and question answering, where models are required to produce fine-grained output at the token level (Tjong Kim Sang and De Meulder, 2003; Rajpurkar et al., 2016).

There are two existing strategies for applying pre-trained language representations to downstream tasks: feature-based and fine-tuning. The feature-based approach, such as ELMo (Peters et al., 2018a), uses task-specific architectures that include the pre-trained representations as additional features. The fine-tuning approach, such as the Generative Pre-trained Transformer (OpenAI GPT) (Radford et al., 2018), introduces minimal task-specific parameters, and is trained on the downstream tasks by simply fine-tuning all pre-trained parameters. The two approaches share the same objective function during pre-training, where they use unidirectional language models to learn general language representations.

We argue that current techniques restrict the power of the pre-trained representations, especially for the fine-tuning approaches. The major limitation is that standard language models are unidirectional, and this limits the choice of architectures that can be used during pre-training. For example, in OpenAI GPT, the authors use a left-to-right architecture, where every token can only attend to previous tokens in the self-attention layers of the Transformer (Vaswani et al., 2017). Such restrictions are sub-optimal for sentence-level tasks, and could be very harmful when applying fine-tuning based approaches to token-level tasks such as question answering, where it is crucial to incorporate context from both directions.

In this paper, we improve the fine-tuning based approaches by proposing BERT: Bidirectional Encoder Representations from Transformers. BERT alleviates the previously mentioned unidirectionality constraint by using a "masked language model" (MLM) pre-training objective, inspired by the Cloze task (Taylor, 1953). The masked language model randomly masks some of the tokens from the input, and the objective is to predict the original vocabulary id of the masked word based only on its context. Unlike left-to-right language model pre-training, the MLM objective enables the representation to fuse the left and the right context, which allows us to pre-train a deep bidirectional Transformer. In addition to the masked language model, we also use a "next sentence prediction" task that jointly pre-trains text-pair representations. The contributions of our paper are as follows:

- We demonstrate the importance of bidirectional pre-training for language representations. Unlike Radford et al. (2018), which uses unidirectional language models for pre-training, BERT uses masked language models to enable pre-trained deep bidirectional representations. This is also in contrast to Peters et al. (2018a), which uses a shallow concatenation of independently trained left-to-right and right-to-left LMs.
- We show that pre-trained representations reduce the need for many heavily-engineered task-specific architectures. BERT is the first fine-tuning based representation model that achieves state-of-the-art performance on a large suite of sentence-level and token-level tasks, outperforming many task-specific architectures.
- BERT advances the state of the art for eleven NLP tasks.

The code and pre-trained models are available at https://github.com/google-research/bert.

## 直訳

言語モデル（language model）の事前学習（pre-training）は、多くの自然言語処理（natural language processing）タスクを改善するのに有効であることが示されてきた（Dai and Le, 2015; Peters et al., 2018a; Radford et al., 2018; Howard and Ruder, 2018）。これには、文を全体的に分析することで文同士の関係を予測することを目指す自然言語推論（natural language inference）（Bowman et al., 2015; Williams et al., 2018）やパラフレーズ（paraphrasing）（Dolan and Brockett, 2005）のような文レベル（sentence-level）のタスクと、モデルがトークン（token）レベルで細粒度の出力を生成することを要求される固有表現認識（named entity recognition）や質問応答（question answering）のようなトークンレベル（token-level）のタスクが含まれる（Tjong Kim Sang and De Meulder, 2003; Rajpurkar et al., 2016）。

事前学習された言語表現を下流タスク（downstream tasks）に応用する既存の戦略は2つある：特徴量ベース（feature-based）とファインチューニング（fine-tuning）である。ELMo（Peters et al., 2018a）のような特徴量ベースのアプローチは、事前学習された表現を追加の特徴量（features）として含むタスク固有のアーキテクチャを用いる。Generative Pre-trained Transformer（OpenAI GPT）（Radford et al., 2018）のようなファインチューニングのアプローチは、最小限のタスク固有パラメータを導入し、すべての事前学習済みパラメータを単にファインチューニングすることで下流タスクで訓練される。この2つのアプローチは事前学習時に同じ目的関数（objective function）を共有し、そこでは単方向（unidirectional）言語モデルを用いて汎用的な言語表現を学習する。

我々は、現在の技術が事前学習された表現の力を制限していると主張する。特にファインチューニングのアプローチにおいてそうである。主な限界は、標準的な言語モデルが単方向であり、これが事前学習時に使用できるアーキテクチャの選択肢を制限することである。例えばOpenAI GPTでは、著者らは左から右への（left-to-right）アーキテクチャを用いており、そこではすべてのトークンはTransformer（Vaswani et al., 2017）の自己注意（self-attention）層において前のトークンにのみ注意を向ける（attend）ことができる。このような制限は文レベルのタスクでは最適ではなく、両方向からの文脈を取り入れることが決定的に重要な質問応答のようなトークンレベルのタスクにファインチューニングベースのアプローチを適用する際には、非常に有害になりうる。

本論文では、BERT（Bidirectional Encoder Representations from Transformers）を提案することで、ファインチューニングベースのアプローチを改善する。BERTは、Clozeタスク（Taylor, 1953）に着想を得た「マスク化言語モデル」（masked language model, MLM）の事前学習目的を用いることで、前述の単方向性の制約を緩和する。マスク化言語モデルは、入力からいくつかのトークンをランダムにマスクし、その目的は、マスクされた単語の元の語彙ID（vocabulary id）を、その文脈のみに基づいて予測することである。左から右への言語モデルの事前学習とは異なり、MLMの目的は、表現が左と右の文脈を融合することを可能にし、それにより我々は深い双方向（deep bidirectional）Transformerを事前学習できる。マスク化言語モデルに加えて、我々はテキストペア（text-pair）の表現を共同で事前学習する「次文予測」（next sentence prediction）タスクも用いる。本論文の貢献は以下の通りである：

- 言語表現に対する双方向の事前学習の重要性を実証する。単方向言語モデルを事前学習に用いる Radford et al. (2018) とは異なり、BERTはマスク化言語モデルを用いて、事前学習された深い双方向表現を可能にする。これは、独立に訓練された左から右と右から左のLMの浅い連結（shallow concatenation）を用いる Peters et al. (2018a) とも対照的である。
- 事前学習された表現が、高度に設計されたタスク固有アーキテクチャの多くを不要にすることを示す。BERTは、文レベルとトークンレベルのタスクの大きな集合に対して最先端の性能を達成し、多くのタスク固有アーキテクチャを上回る、初めてのファインチューニングベースの表現モデルである。
- BERTは11のNLPタスクで最先端を前進させる。

コードと事前学習済みモデルは https://github.com/google-research/bert で入手可能である。

## 章まとめ

- 事前学習済み表現の下流タスクへの応用法は、特徴量ベース（ELMo）とファインチューニング（OpenAI GPT）の2戦略があり、どちらも単方向言語モデルで事前学習していた。
- 著者らの主張：単方向性が事前学習表現の力を制限する。特に質問応答のようなトークンレベルタスクでは、両方向の文脈が不可欠なのに使えないことが有害。
- BERTの解決策：Clozeタスクに着想を得たマスク化言語モデル（MLM）で深い双方向Transformerを事前学習し、さらに次文予測（NSP）でテキストペア表現も共同で学ぶ。
- 貢献は3点：双方向事前学習の重要性の実証、タスク固有アーキテクチャの多くを不要にすること、11のNLPタスクでの最先端更新。公式コードは google-research/bert で公開。
