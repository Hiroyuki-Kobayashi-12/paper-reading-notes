# 3 BERT（手法）

## 原文（English）

We introduce BERT and its detailed implementation in this section. There are two steps in our framework: pre-training and fine-tuning.

During pre-training, the model is trained on unlabeled data over different pre-training tasks.

For fine-tuning, the BERT model is first initialized with the pre-trained parameters, and all of the parameters are fine-tuned using labeled data from the downstream tasks.

Each downstream task has separate fine-tuned models, even though they are initialized with the same pre-trained parameters. The question-answering example in Figure 1 will serve as a running example for this section.

A distinctive feature of BERT is its unified architecture across different tasks. There is minimal difference between the pre-trained architecture and the final downstream architecture.

### Model Architecture

BERT's model architecture is a multi-layer bidirectional Transformer encoder based on the original implementation described in Vaswani et al. (2017) and released in the tensor2tensor library. (Footnote 1: https://github.com/tensorflow/tensor2tensor) Because the use of Transformers has become common and our implementation is almost identical to the original, we will omit an exhaustive background description of the model architecture and refer readers to Vaswani et al. (2017) as well as excellent guides such as "The Annotated Transformer." (Footnote 2: http://nlp.seas.harvard.edu/2018/04/03/attention.html)

In this work, we denote the number of layers (i.e., Transformer blocks) as $L$, the hidden size as $H$, and the number of self-attention heads as $A$. (Footnote 3: In all cases we set the feed-forward/filter size to be $4H$, i.e., 3072 for the $H=768$ and 4096 for the $H=1024$.) We primarily report results on two model sizes: BERT${}_{\textsc{BASE}}$ (L=12, H=768, A=12, Total Parameters=110M) and BERT${}_{\textsc{LARGE}}$ (L=24, H=1024, A=16, Total Parameters=340M).

BERT${}_{\textsc{BASE}}$ was chosen to have the same model size as OpenAI GPT for comparison purposes. Critically, however, the BERT Transformer uses bidirectional self-attention, while the GPT Transformer uses constrained self-attention where every token can only attend to context to its left. (Footnote 4: We note that in the literature the bidirectional Transformer is often referred to as a "Transformer encoder" while the left-context-only version is referred to as a "Transformer decoder" since it can be used for text generation.)

### Input/Output Representations

To make BERT handle a variety of down-stream tasks, our input representation is able to unambiguously represent both a single sentence and a pair of sentences (e.g., $\langle$ Question, Answer $\rangle$) in one token sequence. Throughout this work, a "sentence" can be an arbitrary span of contiguous text, rather than an actual linguistic sentence. A "sequence" refers to the input token sequence to BERT, which may be a single sentence or two sentences packed together.

We use WordPiece embeddings (Wu et al., 2016) with a 30,000 token vocabulary.

The first token of every sequence is always a special classification token ([CLS]). The final hidden state corresponding to this token is used as the aggregate sequence representation for classification tasks.

Sentence pairs are packed together into a single sequence. We differentiate the sentences in two ways. First, we separate them with a special token ([SEP]). Second, we add a learned embedding to every token indicating whether it belongs to sentence A or sentence B.

As shown in Figure 1, we denote input embedding as $E$, the final hidden vector of the special [CLS] token as $C \in \mathbb{R}^{H}$, and the final hidden vector for the $i^{\rm th}$ input token as $T_{i} \in \mathbb{R}^{H}$.

For a given token, its input representation is constructed by summing the corresponding token, segment, and position embeddings.

A visualization of this construction can be seen in Figure 2.

> **Figure 2:** BERT input representation. The input embeddings are the sum of the token embeddings, the segmentation embeddings and the position embeddings.

### 3.1 Pre-training BERT

Unlike Peters et al. (2018a) and Radford et al. (2018), we do not use traditional left-to-right or right-to-left language models to pre-train BERT. Instead, we pre-train BERT using two unsupervised tasks, described in this section. This step is presented in the left part of Figure 1.

#### Task #1: Masked LM

Intuitively, it is reasonable to believe that a deep bidirectional model is strictly more powerful than either a left-to-right model or the shallow concatenation of a left-to-right and a right-to-left model. Unfortunately, standard conditional language models can only be trained left-to-right or right-to-left, since bidirectional conditioning would allow each word to indirectly "see itself", and the model could trivially predict the target word in a multi-layered context.

In order to train a deep bidirectional representation, we simply mask some percentage of the input tokens at random, and then predict those masked tokens. We refer to this procedure as a "masked LM" (MLM), although it is often referred to as a Cloze task in the literature (Taylor, 1953). In this case, the final hidden vectors corresponding to the mask tokens are fed into an output softmax over the vocabulary, as in a standard LM. In all of our experiments, we mask 15% of all WordPiece tokens in each sequence at random. In contrast to denoising auto-encoders (Vincent et al., 2008), we only predict the masked words rather than reconstructing the entire input.

Although this allows us to obtain a bidirectional pre-trained model, a downside is that we are creating a mismatch between pre-training and fine-tuning, since the [MASK] token does not appear during fine-tuning. To mitigate this, we do not always replace "masked" words with the actual [MASK] token. The training data generator chooses 15% of the token positions at random for prediction. If the $i$-th token is chosen, we replace the $i$-th token with (1) the [MASK] token 80% of the time (2) a random token 10% of the time (3) the unchanged $i$-th token 10% of the time. Then, $T_{i}$ will be used to predict the original token with cross entropy loss. We compare variations of this procedure in Appendix C.2.

#### Task #2: Next Sentence Prediction (NSP)

Many important downstream tasks such as Question Answering (QA) and Natural Language Inference (NLI) are based on understanding the relationship between two sentences, which is not directly captured by language modeling. In order to train a model that understands sentence relationships, we pre-train for a binarized next sentence prediction task that can be trivially generated from any monolingual corpus. Specifically, when choosing the sentences A and B for each pre-training example, 50% of the time B is the actual next sentence that follows A (labeled as IsNext), and 50% of the time it is a random sentence from the corpus (labeled as NotNext). As we show in Figure 1, $C$ is used for next sentence prediction (NSP). (Footnote 5: The final model achieves 97%-98% accuracy on NSP. Despite its simplicity, we demonstrate in Section 5.1 that pre-training towards this task is very beneficial to both QA and NLI.) (Footnote 6: The vector $C$ is not a meaningful sentence representation without fine-tuning, since it was trained with NSP.) The NSP task is closely related to representation-learning objectives used in Jernite et al. (2017) and Logeswaran and Lee (2018). However, in prior work, only sentence embeddings are transferred to down-stream tasks, where BERT transfers all parameters to initialize end-task model parameters.

#### Pre-training data

The pre-training procedure largely follows the existing literature on language model pre-training. For the pre-training corpus we use the BooksCorpus (800M words) (Zhu et al., 2015) and English Wikipedia (2,500M words). For Wikipedia we extract only the text passages and ignore lists, tables, and headers. It is critical to use a document-level corpus rather than a shuffled sentence-level corpus such as the Billion Word Benchmark (Chelba et al., 2013) in order to extract long contiguous sequences.

### 3.2 Fine-tuning BERT

Fine-tuning is straightforward since the self-attention mechanism in the Transformer allows BERT to model many downstream tasks—whether they involve single text or text pairs—by swapping out the appropriate inputs and outputs. For applications involving text pairs, a common pattern is to independently encode text pairs before applying bidirectional cross attention, such as Parikh et al. (2016); Seo et al. (2017). BERT instead uses the self-attention mechanism to unify these two stages, as encoding a concatenated text pair with self-attention effectively includes bidirectional cross attention between two sentences.

For each task, we simply plug in the task-specific inputs and outputs into BERT and fine-tune all the parameters end-to-end. At the input, sentence A and sentence B from pre-training are analogous to (1) sentence pairs in paraphrasing, (2) hypothesis-premise pairs in entailment, (3) question-passage pairs in question answering, and (4) a degenerate text-$\varnothing$ pair in text classification or sequence tagging. At the output, the token representations are fed into an output layer for token-level tasks, such as sequence tagging or question answering, and the [CLS] representation is fed into an output layer for classification, such as entailment or sentiment analysis.

Compared to pre-training, fine-tuning is relatively inexpensive. All of the results in the paper can be replicated in at most 1 hour on a single Cloud TPU, or a few hours on a GPU, starting from the exact same pre-trained model. (Footnote 7: For example, the BERT SQuAD model can be trained in around 30 minutes on a single Cloud TPU to achieve a Dev F1 score of 91.0%.) We describe the task-specific details in the corresponding subsections of Section 4. More details can be found in Appendix A.5.

## 直訳

本節ではBERTとその詳細な実装を導入する。我々のフレームワークには2つのステップがある：事前学習（pre-training）とファインチューニング（fine-tuning）である。

事前学習の間、モデルは異なる事前学習タスクを通じてラベルなしデータで訓練される。

ファインチューニングにおいては、BERTモデルはまず事前学習済みパラメータで初期化され、すべてのパラメータが下流タスクのラベル付きデータを用いてファインチューニングされる。

各下流タスクは、同じ事前学習済みパラメータで初期化されているにもかかわらず、別々のファインチューニング済みモデルを持つ。図1（Figure 1）の質問応答の例が、本節を通しての具体例（running example）として機能する。

BERTの際立った特徴は、異なるタスクにまたがる統一されたアーキテクチャ（unified architecture）である。事前学習されたアーキテクチャと最終的な下流アーキテクチャの差は最小限である。

### モデルアーキテクチャ（Model Architecture）

BERTのモデルアーキテクチャは、Vaswani et al. (2017) で記述され tensor2tensor ライブラリで公開された元の実装に基づく、多層の双方向Transformerエンコーダ（multi-layer bidirectional Transformer encoder）である。（脚注1：https://github.com/tensorflow/tensor2tensor）Transformerの使用が一般的になり、我々の実装が元のものとほぼ同一であるため、モデルアーキテクチャの網羅的な背景説明は省略し、読者には Vaswani et al. (2017) および “The Annotated Transformer” のような優れたガイドを参照してもらう。（脚注2：http://nlp.seas.harvard.edu/2018/04/03/attention.html）

本研究では、層（Transformerブロック）の数を $L$、隠れサイズ（hidden size）を $H$、自己注意ヘッド（self-attention heads）の数を $A$ と表記する。（脚注3：すべての場合でフィードフォワード／フィルタサイズは $4H$ とし、すなわち $H=768$ のとき3072、$H=1024$ のとき4096である。）我々は主に2つのモデルサイズの結果を報告する：BERT${}_{\textsc{BASE}}$（L=12, H=768, A=12, 総パラメータ数=110M）と BERT${}_{\textsc{LARGE}}$（L=24, H=1024, A=16, 総パラメータ数=340M）である。

BERT${}_{\textsc{BASE}}$ は、比較のためにOpenAI GPTと同じモデルサイズになるよう選ばれた。しかし決定的に重要なのは、BERTのTransformerが双方向の自己注意（bidirectional self-attention）を用いるのに対し、GPTのTransformerは、すべてのトークンが左側の文脈にのみ注意を向けることができる制約付き自己注意（constrained self-attention）を用いる点である。（脚注4：文献では、双方向Transformerはしばしば「Transformerエンコーダ（Transformer encoder）」と呼ばれ、左文脈のみの版はテキスト生成に使えるため「Transformerデコーダ（Transformer decoder）」と呼ばれることに留意する。）

### 入力／出力表現（Input/Output Representations）

BERTが多様な下流タスクを扱えるようにするため、我々の入力表現は、単一の文と文のペア（例：$\langle$ Question, Answer $\rangle$）の両方を、1つのトークン列の中で曖昧さなく表現できる。本研究を通して、「文（sentence）」は実際の言語学的な文ではなく、連続したテキストの任意の区間でありうる。「列（sequence）」はBERTへの入力トークン列を指し、単一の文の場合も、2つの文が一緒に詰め込まれた場合もある。

我々は、30,000トークンの語彙を持つWordPiece埋め込み（WordPiece embeddings）（Wu et al., 2016）を用いる。

すべての列の最初のトークンは常に特殊な分類トークン（[CLS]）である。このトークンに対応する最終隠れ状態（final hidden state）が、分類タスクのための集約された列表現（aggregate sequence representation）として用いられる。

文のペアは1つの列に一緒に詰め込まれる。文同士は2つの方法で区別される。第一に、特殊トークン（[SEP]）で区切る。第二に、そのトークンが文Aと文Bのどちらに属するかを示す学習された埋め込み（learned embedding）をすべてのトークンに加える。

図1に示すように、入力埋め込みを $E$、特殊トークン[CLS]の最終隠れベクトルを $C \in \mathbb{R}^{H}$、$i$ 番目の入力トークンの最終隠れベクトルを $T_{i} \in \mathbb{R}^{H}$ と表記する。

あるトークンについて、その入力表現は、対応するトークン埋め込み（token embedding）、セグメント埋め込み（segment embedding）、位置埋め込み（position embedding）の和として構成される。

この構成の視覚化は図2（Figure 2）に見られる。

> **図2（Figure 2）：** BERTの入力表現。入力埋め込みは、トークン埋め込み、セグメンテーション埋め込み、位置埋め込みの和である。

![Figure 2 切り抜き](../images/fig2.png)

### 3.1 BERTの事前学習（Pre-training BERT）

Peters et al. (2018a) や Radford et al. (2018) とは異なり、我々はBERTの事前学習に伝統的な左から右、あるいは右から左の言語モデルを用いない。その代わりに、本節で述べる2つの教師なしタスクを用いてBERTを事前学習する。このステップは図1の左側に示されている。

#### タスク#1：マスク化LM（Masked LM）

直感的には、深い双方向モデルは、左から右へのモデル、あるいは左から右と右から左のモデルの浅い連結のどちらよりも、厳密により強力であると信じるのが妥当である。残念ながら、標準的な条件付き言語モデルは左から右、あるいは右から左にしか訓練できない。なぜなら、双方向の条件付けは各単語が間接的に「自分自身を見る」ことを許し、多層の文脈の中でモデルが目標の単語を自明に予測できてしまうからである。

深い双方向表現を訓練するために、我々は単に入力トークンの一定割合をランダムにマスクし、それらのマスクされたトークンを予測する。我々はこの手続きを「マスク化LM」（masked LM, MLM）と呼ぶが、文献ではClozeタスク（Taylor, 1953）と呼ばれることも多い。この場合、マスクトークンに対応する最終隠れベクトルが、標準的なLMと同様に、語彙に対する出力ソフトマックス（output softmax）に入力される。我々のすべての実験では、各列のすべてのWordPieceトークンの15%をランダムにマスクする。ノイズ除去オートエンコーダ（denoising auto-encoders）（Vincent et al., 2008）とは対照的に、我々は入力全体を再構成するのではなく、マスクされた単語のみを予測する。

これにより双方向の事前学習済みモデルが得られる一方で、欠点は、[MASK]トークンがファインチューニング時には現れないため、事前学習とファインチューニングの間にミスマッチ（mismatch）が生じることである。これを緩和するために、我々は「マスクされた」単語を常に実際の[MASK]トークンで置き換えるわけではない。訓練データ生成器は、予測のためにトークン位置の15%をランダムに選ぶ。$i$ 番目のトークンが選ばれた場合、我々は $i$ 番目のトークンを、(1) 80%の確率で[MASK]トークンに、(2) 10%の確率でランダムなトークンに、(3) 10%の確率で変更しない $i$ 番目のトークンのままに、置き換える。その後、$T_{i}$ がクロスエントロピー損失（cross entropy loss）で元のトークンを予測するために用いられる。この手続きのバリエーションの比較は付録C.2で行う。

#### タスク#2：次文予測（Next Sentence Prediction, NSP）

質問応答（QA）や自然言語推論（NLI）のような多くの重要な下流タスクは、2つの文の間の関係の理解に基づいており、これは言語モデリングでは直接捉えられない。文の関係を理解するモデルを訓練するために、我々は、任意の単一言語コーパスから自明に生成できる二値化された次文予測タスクで事前学習する。具体的には、各事前学習例のために文Aと文Bを選ぶ際、50%の確率でBはAの後に実際に続く次の文であり（IsNextとラベル付けされる）、50%の確率でコーパスからのランダムな文である（NotNextとラベル付けされる）。図1に示すように、$C$ が次文予測（NSP）に用いられる。（脚注5：最終モデルはNSPで97%-98%の精度を達成する。その単純さにもかかわらず、第5.1節で示すように、このタスクに向けた事前学習はQAとNLIの両方に非常に有益である。）（脚注6：ベクトル $C$ は、NSPで訓練されたため、ファインチューニングなしでは意味のある文表現ではない。）NSPタスクは、Jernite et al. (2017) と Logeswaran and Lee (2018) で用いられた表現学習の目的と密接に関連する。しかし、先行研究では文埋め込みのみが下流タスクに転移されるのに対し、BERTはエンドタスクのモデルパラメータを初期化するためにすべてのパラメータを転移する。

#### 事前学習データ（Pre-training data）

事前学習の手続きは、言語モデルの事前学習に関する既存の文献に概ね従う。事前学習コーパスには BooksCorpus（800M単語）（Zhu et al., 2015）と英語Wikipedia（2,500M単語）を用いる。Wikipediaについては、テキストの文章のみを抽出し、リスト、表、ヘッダーは無視する。長い連続した列を抽出するために、Billion Word Benchmark（Chelba et al., 2013）のようなシャッフルされた文レベルのコーパスではなく、文書レベル（document-level）のコーパスを用いることが決定的に重要である。

### 3.2 BERTのファインチューニング（Fine-tuning BERT）

Transformerの自己注意機構により、BERTは適切な入力と出力を入れ替えることで、単一テキストを含むタスクでもテキストペアを含むタスクでも、多くの下流タスクをモデル化できるため、ファインチューニングは単純である。テキストペアを含む応用では、双方向のクロスアテンション（bidirectional cross attention）を適用する前にテキストペアを独立にエンコードするのが一般的なパターンであり、例えば Parikh et al. (2016); Seo et al. (2017) がある。BERTは代わりに自己注意機構を用いてこれら2つの段階を統一する。なぜなら、連結されたテキストペアを自己注意でエンコードすることは、2つの文の間の双方向クロスアテンションを実質的に含むからである。

各タスクについて、我々は単にタスク固有の入力と出力をBERTに差し込み、すべてのパラメータをエンドツーエンド（end-to-end）でファインチューニングする。入力側では、事前学習の文Aと文Bは、(1) パラフレーズにおける文ペア、(2) 含意（entailment）における仮説と前提のペア、(3) 質問応答における質問と文章のペア、(4) テキスト分類や系列ラベリングにおける退化したテキスト-$\varnothing$ ペア、にそれぞれ対応する。出力側では、トークン表現が、系列ラベリングや質問応答のようなトークンレベルのタスクのための出力層に入力され、[CLS]表現が、含意や感情分析のような分類のための出力層に入力される。

事前学習と比べて、ファインチューニングは比較的安価である。本論文のすべての結果は、まったく同じ事前学習済みモデルから出発して、単一のCloud TPUで最大1時間、あるいはGPUで数時間で再現できる。（脚注7：例えば、BERTのSQuADモデルは、単一のCloud TPUで約30分訓練することで、Dev F1スコア91.0%を達成できる。）タスク固有の詳細は第4節の対応する小節で述べる。より詳細は付録A.5に見られる。

## 章まとめ

- アーキテクチャは多層双方向Transformerエンコーダ。表記は層数 $L$、隠れサイズ $H$、ヘッド数 $A$（FFNは $4H$）。BERT_BASE は L=12, H=768, A=12, 110M、BERT_LARGE は L=24, H=1024, A=16, 340M。GPTとの決定的な差は双方向自己注意。
- 入力表現：WordPiece（語彙30,000）。先頭に [CLS]（その最終隠れ状態 $C$ が分類用の集約表現）、文ペアは [SEP] と文A／Bのセグメント埋め込みで区別。各トークンの入力はトークン＋セグメント＋位置埋め込みの和。
- 事前学習タスク#1 MLM：各列のWordPieceトークンの15%をランダムにマスクして予測する（入力全体の再構成ではない）。ミスマッチ緩和のため、選ばれたトークンは80% [MASK]／10%ランダム／10%そのままに置換し、クロスエントロピーで元トークンを予測。
- 事前学習タスク#2 NSP：文Bが文Aの実際の次文（IsNext）かランダムな文（NotNext）かを50%ずつで二値予測し、$C$ を使う。最終モデルのNSP精度は97%-98%。
- 事前学習データは BooksCorpus（800M単語）と英語Wikipedia（2,500M単語）。長い連続列を得るため文書レベルコーパスが必須。
- ファインチューニングは入力／出力を差し替えて全パラメータをエンドツーエンドで調整するだけ。トークンレベルタスクは $T_i$、分類は [CLS] の $C$ を出力層へ。再現は単一Cloud TPUで最大1時間程度と安価。
