# Appendix A Additional Details for BERT（付録A：BERTの追加詳細）

## 原文（English）

> **Figure 3:** Differences in pre-training model architectures. BERT uses a bidirectional Transformer. OpenAI GPT uses a left-to-right Transformer. ELMo uses the concatenation of independently trained left-to-right and right-to-left LSTMs to generate features for downstream tasks. Among the three, only BERT representations are jointly conditioned on both left and right context in all layers. In addition to the architecture differences, BERT and OpenAI GPT are fine-tuning approaches, while ELMo is a feature-based approach.

### A.1 Illustration of the Pre-training Tasks

We provide examples of the pre-training tasks in the following.

#### Masked LM and the Masking Procedure

Assuming the unlabeled sentence is *my dog is hairy*, and during the random masking procedure we chose the 4-th token (which corresponding to *hairy*), our masking procedure can be further illustrated by

- 80% of the time: Replace the word with the [MASK] token, e.g., *my dog is hairy* $\rightarrow$ *my dog is [MASK]*
- 10% of the time: Replace the word with a random word, e.g., *my dog is hairy* $\rightarrow$ *my dog is apple*
- 10% of the time: Keep the word unchanged, e.g., *my dog is hairy* $\rightarrow$ *my dog is hairy*. The purpose of this is to bias the representation towards the actual observed word.

The advantage of this procedure is that the Transformer encoder does not know which words it will be asked to predict or which have been replaced by random words, so it is forced to keep a distributional contextual representation of every input token. Additionally, because random replacement only occurs for 1.5% of all tokens (i.e., 10% of 15%), this does not seem to harm the model's language understanding capability. In Section C.2, we evaluate the impact this procedure.

Compared to standard langauge model training, the masked LM only make predictions on 15% of tokens in each batch, which suggests that more pre-training steps may be required for the model to converge. In Section C.1 we demonstrate that MLM does converge marginally slower than a left-to-right model (which predicts every token), but the empirical improvements of the MLM model far outweigh the increased training cost.

#### Next Sentence Prediction

The next sentence prediction task can be illustrated in the following examples.

|  | Input | [CLS] the man went to [MASK] store [SEP] |
|---|---|---|
|  |  | he bought a gallon [MASK] milk [SEP] |
|  | Label | IsNext |
|  | Input | [CLS] the man [MASK] to the store [SEP] |
|  |  | penguin [MASK] are flight ##less birds [SEP] |
|  | Label | NotNext |

### A.2 Pre-training Procedure

To generate each training input sequence, we sample two spans of text from the corpus, which we refer to as "sentences" even though they are typically much longer than single sentences (but can be shorter also). The first sentence receives the A embedding and the second receives the B embedding. 50% of the time B is the actual next sentence that follows A and 50% of the time it is a random sentence, which is done for the "next sentence prediction" task. They are sampled such that the combined length is $\leq$ 512 tokens. The LM masking is applied after WordPiece tokenization with a uniform masking rate of 15%, and no special consideration given to partial word pieces.

We train with batch size of 256 sequences (256 sequences * 512 tokens = 128,000 tokens/batch) for 1,000,000 steps, which is approximately 40 epochs over the 3.3 billion word corpus. We use Adam with learning rate of 1e-4, $\beta_{1}=0.9$, $\beta_{2}=0.999$, L2 weight decay of $0.01$, learning rate warmup over the first 10,000 steps, and linear decay of the learning rate. We use a dropout probability of 0.1 on all layers. We use a gelu activation (Hendrycks and Gimpel, 2016) rather than the standard relu, following OpenAI GPT. The training loss is the sum of the mean masked LM likelihood and the mean next sentence prediction likelihood.

Training of BERT${}_{\textsc{BASE}}$ was performed on 4 Cloud TPUs in Pod configuration (16 TPU chips total). (Footnote 14: https://cloudplatform.googleblog.com/2018/06/Cloud-TPU-now-offers-preemptible-pricing-and-global-availability.html) Training of BERT${}_{\textsc{LARGE}}$ was performed on 16 Cloud TPUs (64 TPU chips total). Each pre-training took 4 days to complete.

Longer sequences are disproportionately expensive because attention is quadratic to the sequence length. To speed up pretraing in our experiments, we pre-train the model with sequence length of 128 for 90% of the steps. Then, we train the rest 10% of the steps of sequence of 512 to learn the positional embeddings.

### A.3 Fine-tuning Procedure

For fine-tuning, most model hyperparameters are the same as in pre-training, with the exception of the batch size, learning rate, and number of training epochs. The dropout probability was always kept at 0.1. The optimal hyperparameter values are task-specific, but we found the following range of possible values to work well across all tasks:

- Batch size: 16, 32
- Learning rate (Adam): 5e-5, 3e-5, 2e-5
- Number of epochs: 2, 3, 4

We also observed that large data sets (e.g., 100k+ labeled training examples) were far less sensitive to hyperparameter choice than small data sets. Fine-tuning is typically very fast, so it is reasonable to simply run an exhaustive search over the above parameters and choose the model that performs best on the development set.

### A.4 Comparison of BERT, ELMo, and OpenAI GPT

Here we studies the differences in recent popular representation learning models including ELMo, OpenAI GPT and BERT. The comparisons between the model architectures are shown visually in Figure 3. Note that in addition to the architecture differences, BERT and OpenAI GPT are fine-tuning approaches, while ELMo is a feature-based approach.

The most comparable existing pre-training method to BERT is OpenAI GPT, which trains a left-to-right Transformer LM on a large text corpus. In fact, many of the design decisions in BERT were intentionally made to make it as close to GPT as possible so that the two methods could be minimally compared. The core argument of this work is that the bi-directionality and the two pre-training tasks presented in Section 3.1 account for the majority of the empirical improvements, but we do note that there are several other differences between how BERT and GPT were trained:

- GPT is trained on the BooksCorpus (800M words); BERT is trained on the BooksCorpus (800M words) and Wikipedia (2,500M words).
- GPT uses a sentence separator ([SEP]) and classifier token ([CLS]) which are only introduced at fine-tuning time; BERT learns [SEP], [CLS] and sentence A/B embeddings during pre-training.
- GPT was trained for 1M steps with a batch size of 32,000 words; BERT was trained for 1M steps with a batch size of 128,000 words.
- GPT used the same learning rate of 5e-5 for all fine-tuning experiments; BERT chooses a task-specific fine-tuning learning rate which performs the best on the development set.

To isolate the effect of these differences, we perform ablation experiments in Section 5.1 which demonstrate that the majority of the improvements are in fact coming from the two pre-training tasks and the bidirectionality they enable.

### A.5 Illustrations of Fine-tuning on Different Tasks

The illustration of fine-tuning BERT on different tasks can be seen in Figure 4. Our task-specific models are formed by incorporating BERT with one additional output layer, so a minimal number of parameters need to be learned from scratch. Among the tasks, (a) and (b) are sequence-level tasks while (c) and (d) are token-level tasks. In the figure, $E$ represents the input embedding, $T_{i}$ represents the contextual representation of token $i$, [CLS] is the special symbol for classification output, and [SEP] is the special symbol to separate non-consecutive token sequences.

> **Figure 4:** Illustrations of Fine-tuning BERT on Different Tasks.

## 直訳

> **図3（Figure 3）：** 事前学習モデルのアーキテクチャの違い。BERTは双方向Transformerを用いる。OpenAI GPTは左から右へのTransformerを用いる。ELMoは、独立に訓練された左から右と右から左のLSTMの連結を用いて、下流タスクのための特徴量を生成する。3つの中で、BERTの表現のみが、すべての層で左と右の両方の文脈を共同で条件としている。アーキテクチャの違いに加えて、BERTとOpenAI GPTはファインチューニングのアプローチであり、ELMoは特徴量ベースのアプローチである。

### A.1 事前学習タスクの説明（Illustration of the Pre-training Tasks）

以下に事前学習タスクの例を示す。

#### マスク化LMとマスキング手続き（Masked LM and the Masking Procedure）

ラベルなし文が *my dog is hairy* であり、ランダムマスキングの手続き中に我々が4番目のトークン（*hairy* に対応）を選んだと仮定すると、我々のマスキング手続きはさらに以下のように説明できる。

- 80%の確率：その単語を[MASK]トークンで置き換える。例：*my dog is hairy* $\rightarrow$ *my dog is [MASK]*
- 10%の確率：その単語をランダムな単語で置き換える。例：*my dog is hairy* $\rightarrow$ *my dog is apple*
- 10%の確率：その単語を変更しない。例：*my dog is hairy* $\rightarrow$ *my dog is hairy*。この目的は、表現を実際に観測された単語の方へ偏らせる（bias）ことである。

この手続きの利点は、Transformerエンコーダが、どの単語を予測するよう求められるか、あるいはどの単語がランダムな単語で置き換えられたかを知らないため、すべての入力トークンの分布的な文脈表現（distributional contextual representation）を保持し続けることを強制される点である。加えて、ランダム置換はすべてのトークンの1.5%（すなわち15%のうちの10%）でしか起こらないため、これはモデルの言語理解能力を損なうようには見えない。第C.2節では、この手続きの影響を評価する。

標準的な言語モデルの訓練と比べて、マスク化LMは各バッチのトークンの15%に対してのみ予測を行うため、モデルが収束するにはより多くの事前学習ステップが必要かもしれないことが示唆される。第C.1節では、MLMが（すべてのトークンを予測する）左から右のモデルよりわずかに遅く収束することを実証するが、MLMモデルの経験的な改善は、増加した訓練コストをはるかに上回る。

#### 次文予測（Next Sentence Prediction）

次文予測タスクは、以下の例で説明できる。

|  | Input（入力） | [CLS] the man went to [MASK] store [SEP] |
|---|---|---|
|  |  | he bought a gallon [MASK] milk [SEP] |
|  | Label（ラベル） | IsNext |
|  | Input（入力） | [CLS] the man [MASK] to the store [SEP] |
|  |  | penguin [MASK] are flight ##less birds [SEP] |
|  | Label（ラベル） | NotNext |

### A.2 事前学習の手続き（Pre-training Procedure）

各訓練入力列を生成するために、我々はコーパスから2つのテキスト区間をサンプリングし、それらは通常単一の文よりはるかに長い（ただしより短い場合もある）にもかかわらず「文」と呼ぶ。最初の文はA埋め込みを受け取り、2番目の文はB埋め込みを受け取る。50%の確率でBはAの後に実際に続く次の文であり、50%の確率でランダムな文である。これは「次文予測」タスクのために行われる。それらは、合計の長さが $\leq$ 512トークンになるようサンプリングされる。LMのマスキングは、WordPieceトークン化の後に、一様なマスキング率15%で適用され、部分的なワードピースへの特別な配慮はなされない。

我々は、256列のバッチサイズ（256列 * 512トークン = 128,000トークン/バッチ）で1,000,000ステップ訓練し、これは33億単語（3.3 billion word）のコーパスに対する約40エポックである。学習率1e-4、$\beta_{1}=0.9$、$\beta_{2}=0.999$、L2重み減衰（weight decay）$0.01$、最初の10,000ステップでの学習率ウォームアップ（warmup）、および学習率の線形減衰（linear decay）を持つAdamを用いる。すべての層に0.1のドロップアウト（dropout）確率を用いる。OpenAI GPTに従い、標準的なreluではなくgelu活性化（Hendrycks and Gimpel, 2016）を用いる。訓練損失は、平均マスク化LM尤度（likelihood）と平均次文予測尤度（likelihood）の和である。

BERT${}_{\textsc{BASE}}$ の訓練は、Pod構成の4台のCloud TPU（合計16 TPUチップ）で実行された。（脚注14：https://cloudplatform.googleblog.com/2018/06/Cloud-TPU-now-offers-preemptible-pricing-and-global-availability.html）BERT${}_{\textsc{LARGE}}$ の訓練は16台のCloud TPU（合計64 TPUチップ）で実行された。各事前学習は完了までに4日を要した。

より長い列は、注意（attention）が列の長さに対して二乗（quadratic）であるため、不釣り合いに高価である。我々の実験の事前学習を高速化するために、我々はステップの90%で列の長さ128でモデルを事前学習する。その後、位置埋め込み（positional embeddings）を学習するために、残り10%のステップを列の長さ512で訓練する。

### A.3 ファインチューニングの手続き（Fine-tuning Procedure）

ファインチューニングについては、バッチサイズ、学習率、訓練エポック数を除き、ほとんどのモデルハイパーパラメータは事前学習と同じである。ドロップアウト確率は常に0.1に保たれた。最適なハイパーパラメータ値はタスク固有であるが、以下の範囲の可能な値がすべてのタスクでうまく機能することが分かった：

- バッチサイズ（Batch size）：16, 32
- 学習率（Adam）（Learning rate (Adam)）：5e-5, 3e-5, 2e-5
- エポック数（Number of epochs）：2, 3, 4

我々はまた、大規模なデータセット（例：100k件以上のラベル付き訓練例）は、小規模なデータセットよりハイパーパラメータの選択にはるかに鈍感であることも観測した。ファインチューニングは通常非常に高速であるため、上記のパラメータに対する網羅的探索（exhaustive search）を単に実行し、開発セット（development set）で最良の性能を示すモデルを選ぶことが合理的である。

### A.4 BERT、ELMo、OpenAI GPTの比較（Comparison of BERT, ELMo, and OpenAI GPT）

ここでは、ELMo、OpenAI GPT、BERTを含む、最近の人気のある表現学習モデルの違いを研究する。モデルアーキテクチャ間の比較は図3に視覚的に示される。アーキテクチャの違いに加えて、BERTとOpenAI GPTはファインチューニングのアプローチであり、ELMoは特徴量ベースのアプローチであることに注意されたい。

BERTに最も比較可能な既存の事前学習手法は、大きなテキストコーパスで左から右のTransformer LMを訓練するOpenAI GPTである。実際、BERTの設計上の決定の多くは、2つの手法を最小限に比較できるよう、意図的にGPTに可能な限り近づけるために行われた。本研究の核心的な主張は、双方向性（bi-directionality）と第3.1節で提示された2つの事前学習タスクが、経験的な改善の大部分を占めるということであるが、BERTとGPTの訓練方法には他にもいくつかの違いがあることには留意する：

- GPTはBooksCorpus（800M単語）で訓練される；BERTはBooksCorpus（800M単語）とWikipedia（2,500M単語）で訓練される。
- GPTは、ファインチューニング時にのみ導入される文の区切り（[SEP]）と分類トークン（[CLS]）を用いる；BERTは事前学習中に[SEP]、[CLS]、文A／B埋め込みを学習する。
- GPTはバッチサイズ32,000単語で1Mステップ訓練された；BERTはバッチサイズ128,000単語で1Mステップ訓練された。
- GPTはすべてのファインチューニング実験に同じ学習率5e-5を用いた；BERTは開発セットで最良の性能を示すタスク固有のファインチューニング学習率を選ぶ。

これらの違いの効果を分離するために、我々は第5.1節でアブレーション実験を行い、改善の大部分が実際に2つの事前学習タスクと、それらが可能にする双方向性から来ていることを実証する。

### A.5 異なるタスクでのファインチューニングの説明（Illustrations of Fine-tuning on Different Tasks）

異なるタスクでのBERTのファインチューニングの説明は、図4（Figure 4）に見られる。我々のタスク固有モデルは、BERTに追加の出力層を1つ組み込むことで形成されるため、ゼロから学習する必要のあるパラメータは最小数である。タスクの中で、(a)と(b)は列レベルのタスクであり、(c)と(d)はトークンレベルのタスクである。図では、$E$ は入力埋め込みを表し、$T_{i}$ はトークン $i$ の文脈表現を表し、[CLS]は分類出力のための特殊記号であり、[SEP]は連続しないトークン列を区切るための特殊記号である。

> **図4（Figure 4）：** 異なるタスクでのBERTのファインチューニングの説明。

## 章まとめ

- A.1 マスキング手続きの具体例（*my dog is hairy* の4番目のトークン）：80% [MASK]置換、10%ランダム単語置換、10%そのまま。ランダム置換は全トークンの1.5%に過ぎず、MLMは予測が15%のみのため収束はやや遅いが改善がコストを上回る。NSPの入出力例（IsNext／NotNext）も示される。
- A.2 事前学習の条件：バッチ256列（128,000トークン/バッチ）×1,000,000ステップ（33億単語コーパスの約40エポック）、Adam（学習率1e-4、$\beta_{1}=0.9$、$\beta_{2}=0.999$、L2重み減衰0.01、ウォームアップ10,000ステップ＋線形減衰）、ドロップアウト0.1、活性化はgelu。損失はMLM尤度とNSP尤度の平均の和。BASEは16 TPUチップ、LARGEは64 TPUチップで各4日。列長は90%のステップで128、残り10%で512。
- A.3 ファインチューニングの推奨探索範囲：バッチサイズ {16, 32}、学習率 {5e-5, 3e-5, 2e-5}、エポック {2, 3, 4}、ドロップアウトは常に0.1。大規模データセットはハイパーパラメータに鈍感。
- A.4 GPTとの差は主に4点：訓練データ（BERTはWikipedia 2,500M単語を追加）、[SEP]／[CLS]／文A・B埋め込みを事前学習で学ぶ点、バッチ128,000単語（GPTは32,000）、タスク固有の学習率選択。改善の主因は双方向性と2つの事前学習タスクだと §5.1 で分離して示す。
- Figure 3 の要点：3モデルのうち全層で左右両文脈を共同条件とするのはBERTのみ。Figure 4 は (a)(b) が列レベル、(c)(d) がトークンレベルのファインチューニング例。
