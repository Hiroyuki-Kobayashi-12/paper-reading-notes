# 2 Related Work（関連研究）

## 原文（English）

There is a long history of pre-training general language representations, and we briefly review the most widely-used approaches in this section.

### 2.1 Unsupervised Feature-based Approaches

Learning widely applicable representations of words has been an active area of research for decades, including non-neural (Brown et al., 1992; Ando and Zhang, 2005; Blitzer et al., 2006) and neural (Mikolov et al., 2013; Pennington et al., 2014) methods. Pre-trained word embeddings are an integral part of modern NLP systems, offering significant improvements over embeddings learned from scratch (Turian et al., 2010). To pre-train word embedding vectors, left-to-right language modeling objectives have been used (Mnih and Hinton, 2009), as well as objectives to discriminate correct from incorrect words in left and right context (Mikolov et al., 2013).

These approaches have been generalized to coarser granularities, such as sentence embeddings (Kiros et al., 2015; Logeswaran and Lee, 2018) or paragraph embeddings (Le and Mikolov, 2014). To train sentence representations, prior work has used objectives to rank candidate next sentences (Jernite et al., 2017; Logeswaran and Lee, 2018), left-to-right generation of next sentence words given a representation of the previous sentence (Kiros et al., 2015), or denoising auto-encoder derived objectives (Hill et al., 2016).

> **Figure 1:** Overall pre-training and fine-tuning procedures for BERT. Apart from output layers, the same architectures are used in both pre-training and fine-tuning. The same pre-trained model parameters are used to initialize models for different down-stream tasks. During fine-tuning, all parameters are fine-tuned. [CLS] is a special symbol added in front of every input example, and [SEP] is a special separator token (e.g. separating questions/answers).

ELMo and its predecessor (Peters et al., 2017; Peters et al., 2018a) generalize traditional word embedding research along a different dimension. They extract *context-sensitive* features from a left-to-right and a right-to-left language model. The contextual representation of each token is the concatenation of the left-to-right and right-to-left representations. When integrating contextual word embeddings with existing task-specific architectures, ELMo advances the state of the art for several major NLP benchmarks (Peters et al., 2018a) including question answering (Rajpurkar et al., 2016), sentiment analysis (Socher et al., 2013), and named entity recognition (Tjong Kim Sang and De Meulder, 2003). Melamud et al. (2016) proposed learning contextual representations through a task to predict a single word from both left and right context using LSTMs. Similar to ELMo, their model is feature-based and not deeply bidirectional. Fedus et al. (2018) shows that the cloze task can be used to improve the robustness of text generation models.

### 2.2 Unsupervised Fine-tuning Approaches

As with the feature-based approaches, the first works in this direction only pre-trained word embedding parameters from unlabeled text (Collobert and Weston, 2008).

More recently, sentence or document encoders which produce contextual token representations have been pre-trained from unlabeled text and fine-tuned for a supervised downstream task (Dai and Le, 2015; Howard and Ruder, 2018; Radford et al., 2018). The advantage of these approaches is that few parameters need to be learned from scratch. At least partly due to this advantage, OpenAI GPT (Radford et al., 2018) achieved previously state-of-the-art results on many sentence-level tasks from the GLUE benchmark (Wang et al., 2018a). Left-to-right language modeling and auto-encoder objectives have been used for pre-training such models (Howard and Ruder, 2018; Radford et al., 2018; Dai and Le, 2015).

### 2.3 Transfer Learning from Supervised Data

There has also been work showing effective transfer from supervised tasks with large datasets, such as natural language inference (Conneau et al., 2017) and machine translation (McCann et al., 2017).

Computer vision research has also demonstrated the importance of transfer learning from large pre-trained models, where an effective recipe is to fine-tune models pre-trained with ImageNet (Deng et al., 2009; Yosinski et al., 2014).

## 直訳

汎用的な言語表現を事前学習することには長い歴史があり、本節では最も広く用いられているアプローチを簡単にレビューする。

### 2.1 教師なし特徴量ベースのアプローチ

広く適用可能な単語の表現を学習することは、非ニューラルな手法（Brown et al., 1992; Ando and Zhang, 2005; Blitzer et al., 2006）とニューラルな手法（Mikolov et al., 2013; Pennington et al., 2014）を含め、数十年にわたり活発な研究領域である。事前学習された単語埋め込み（word embeddings）は現代のNLPシステムに不可欠な要素であり、ゼロから学習された埋め込みに対して大幅な改善をもたらす（Turian et al., 2010）。単語埋め込みベクトルを事前学習するために、左から右への言語モデリングの目的（Mnih and Hinton, 2009）が用いられてきたほか、左と右の文脈における正しい単語と誤った単語を識別する目的（Mikolov et al., 2013）も用いられてきた。

これらのアプローチは、文埋め込み（sentence embeddings）（Kiros et al., 2015; Logeswaran and Lee, 2018）や段落埋め込み（paragraph embeddings）（Le and Mikolov, 2014）のような、より粗い粒度へと一般化されてきた。文表現を訓練するために、先行研究は、次文の候補を順位付けする目的（Jernite et al., 2017; Logeswaran and Lee, 2018）、前の文の表現が与えられたときに次文の単語を左から右へ生成する目的（Kiros et al., 2015）、あるいはノイズ除去オートエンコーダ（denoising auto-encoder）に由来する目的（Hill et al., 2016）を用いてきた。

> **図1（Figure 1）：** BERTの事前学習とファインチューニングの全体手順。出力層を除いて、事前学習とファインチューニングで同じアーキテクチャが用いられる。異なる下流タスクのモデルの初期化には、同じ事前学習済みモデルパラメータが用いられる。ファインチューニング中は、すべてのパラメータがファインチューニングされる。[CLS]はすべての入力例の先頭に加えられる特殊記号であり、[SEP]は特殊な区切りトークン（例：質問と回答の区切り）である。

![Figure 1 切り抜き](../images/fig1.png)

ELMoとその前身（Peters et al., 2017; Peters et al., 2018a）は、従来の単語埋め込み研究を異なる次元へ一般化する。彼らは左から右への言語モデルと右から左への言語モデルから、文脈依存（context-sensitive）の特徴量を抽出する。各トークンの文脈表現は、左から右への表現と右から左への表現の連結である。文脈付き単語埋め込みを既存のタスク固有アーキテクチャと統合すると、ELMoは質問応答（Rajpurkar et al., 2016）、感情分析（sentiment analysis）（Socher et al., 2013）、固有表現認識（Tjong Kim Sang and De Meulder, 2003）を含むいくつかの主要なNLPベンチマークで最先端を前進させた（Peters et al., 2018a）。Melamud et al. (2016) は、LSTMを用いて左と右の両方の文脈から単一の単語を予測するタスクを通じて文脈表現を学習することを提案した。ELMoと同様に、彼らのモデルは特徴量ベースであり、深く双方向ではない。Fedus et al. (2018) は、clozeタスクがテキスト生成モデルの頑健性（robustness）を改善するために使用できることを示している。

### 2.2 教師なしファインチューニングのアプローチ

特徴量ベースのアプローチと同様に、この方向の最初の研究は、ラベルなしテキストから単語埋め込みパラメータのみを事前学習した（Collobert and Weston, 2008）。

より最近では、文脈付きトークン表現を生成する文または文書のエンコーダが、ラベルなしテキストから事前学習され、教師あり下流タスクのためにファインチューニングされてきた（Dai and Le, 2015; Howard and Ruder, 2018; Radford et al., 2018）。これらのアプローチの利点は、ゼロから学習する必要のあるパラメータが少ないことである。少なくとも部分的にはこの利点のおかげで、OpenAI GPT（Radford et al., 2018）はGLUEベンチマーク（Wang et al., 2018a）の多くの文レベルタスクで当時の最先端の結果を達成した。左から右への言語モデリングとオートエンコーダの目的が、そのようなモデルの事前学習に用いられてきた（Howard and Ruder, 2018; Radford et al., 2018; Dai and Le, 2015）。

### 2.3 教師ありデータからの転移学習

大規模データセットを持つ教師ありタスク、例えば自然言語推論（Conneau et al., 2017）や機械翻訳（McCann et al., 2017）からの効果的な転移を示す研究も存在する。

コンピュータビジョンの研究も、大規模な事前学習済みモデルからの転移学習の重要性を示してきた。そこでは、ImageNet（Deng et al., 2009; Yosinski et al., 2014）で事前学習されたモデルをファインチューニングすることが効果的なレシピである。

## 章まとめ

- §2.1 特徴量ベース：単語埋め込みから文・段落埋め込みへ拡張されてきた系譜。ELMoは左右別々のLMの文脈特徴を連結するが「深い双方向」ではなく特徴量ベースにとどまる。
- §2.2 ファインチューニング：文・文書エンコーダを事前学習して下流タスクで調整する系譜で、OpenAI GPTがGLUEの文レベルタスクで当時の最先端を達成。ただし左から右のLMが前提。
- §2.3 教師あり転移：自然言語推論や機械翻訳などの教師ありタスク、さらにImageNet事前学習（コンピュータビジョン）からの転移も有効と位置づけられる。
- Figure 1 の要点：事前学習とファインチューニングで（出力層を除き）同一アーキテクチャ・同一初期パラメータを使い、[CLS] と [SEP] が特殊トークンとして導入される。
