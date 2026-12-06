# 4 Experiments（実験）

## 原文（English）

In this section, we present BERT fine-tuning results on 11 NLP tasks.

### 4.1 GLUE

The General Language Understanding Evaluation (GLUE) benchmark (Wang et al., 2018a) is a collection of diverse natural language understanding tasks. Detailed descriptions of GLUE datasets are included in Appendix B.1.

To fine-tune on GLUE, we represent the input sequence (for single sentence or sentence pairs) as described in Section 3, and use the final hidden vector $C \in \mathbb{R}^{H}$ corresponding to the first input token ([CLS]) as the aggregate representation. The only new parameters introduced during fine-tuning are classification layer weights $W \in \mathbb{R}^{K \times H}$, where $K$ is the number of labels. We compute a standard classification loss with $C$ and $W$, i.e., $\log({\rm softmax}(CW^{T}))$.

We use a batch size of 32 and fine-tune for 3 epochs over the data for all GLUE tasks. For each task, we selected the best fine-tuning learning rate (among 5e-5, 4e-5, 3e-5, and 2e-5) on the Dev set. Additionally, for BERT${}_{\textsc{LARGE}}$ we found that fine-tuning was sometimes unstable on small datasets, so we ran several random restarts and selected the best model on the Dev set. With random restarts, we use the same pre-trained checkpoint but perform different fine-tuning data shuffling and classifier layer initialization. (Footnote 10: The GLUE data set distribution does not include the Test labels, and we only made a single GLUE evaluation server submission for each of BERT${}_{\textsc{BASE}}$ and BERT${}_{\textsc{LARGE}}$.)

Results are presented in Table 9. Both BERT${}_{\textsc{BASE}}$ and BERT${}_{\textsc{LARGE}}$ outperform all systems on all tasks by a substantial margin, obtaining 4.5% and 7.0% respective average accuracy improvement over the prior state of the art. Note that BERT${}_{\textsc{BASE}}$ and OpenAI GPT are nearly identical in terms of model architecture apart from the attention masking. For the largest and most widely reported GLUE task, MNLI, BERT obtains a 4.6% absolute accuracy improvement. On the official GLUE leaderboard (Footnote 11: https://gluebenchmark.com/leaderboard), BERT${}_{\textsc{LARGE}}$ obtains a score of 80.5, compared to OpenAI GPT, which obtains 72.8 as of the date of writing.

We find that BERT${}_{\textsc{LARGE}}$ significantly outperforms BERT${}_{\textsc{BASE}}$ across all tasks, especially those with very little training data. The effect of model size is explored more thoroughly in Section 5.2.

**Table 1: GLUE Test results, scored by the evaluation server (https://gluebenchmark.com/leaderboard). The number below each task denotes the number of training examples. The "Average" column is slightly different than the official GLUE score, since we exclude the problematic WNLI set. (Footnote 9: See question 10 in https://gluebenchmark.com/faq.) BERT and OpenAI GPT are single-model, single task. F1 scores are reported for QQP and MRPC, Spearman correlations are reported for STS-B, and accuracy scores are reported for the other tasks. We exclude entries that use BERT as one of their components.**

| System | MNLI-(m/mm) | QQP | QNLI | SST-2 | CoLA | STS-B | MRPC | RTE | Average |
|---|---|---|---|---|---|---|---|---|---|
|  | 392k | 363k | 108k | 67k | 8.5k | 5.7k | 3.5k | 2.5k | - |
| Pre-OpenAI SOTA | 80.6/80.1 | 66.1 | 82.3 | 93.2 | 35.0 | 81.0 | 86.0 | 61.7 | 74.0 |
| BiLSTM+ELMo+Attn | 76.4/76.1 | 64.8 | 79.8 | 90.4 | 36.0 | 73.3 | 84.9 | 56.8 | 71.0 |
| OpenAI GPT | 82.1/81.4 | 70.3 | 87.4 | 91.3 | 45.4 | 80.0 | 82.3 | 56.0 | 75.1 |
| BERT${}_{\textsc{BASE}}$ | 84.6/83.4 | 71.2 | 90.5 | 93.5 | 52.1 | 85.8 | 88.9 | 66.4 | 79.6 |
| BERT${}_{\textsc{LARGE}}$ | 86.7/85.9 | 72.1 | 92.7 | 94.9 | 60.5 | 86.5 | 89.3 | 70.1 | 82.1 |

### 4.2 SQuAD v1.1

The Stanford Question Answering Dataset (SQuAD v1.1) is a collection of 100k crowdsourced question/answer pairs (Rajpurkar et al., 2016). Given a question and a passage from Wikipedia containing the answer, the task is to predict the answer text span in the passage.

As shown in Figure 1, in the question answering task, we represent the input question and passage as a single packed sequence, with the question using the A embedding and the passage using the B embedding. We only introduce a start vector $S \in \mathbb{R}^{H}$ and an end vector $E \in \mathbb{R}^{H}$ during fine-tuning. The probability of word $i$ being the start of the answer span is computed as a dot product between $T_{i}$ and $S$ followed by a softmax over all of the words in the paragraph: $P_{i}=\frac{e^{S \cdot T_{i}}}{\sum_{j}e^{S \cdot T_{j}}}$. The analogous formula is used for the end of the answer span. The score of a candidate span from position $i$ to position $j$ is defined as $S \cdot T_{i} + E \cdot T_{j}$, and the maximum scoring span where $j \geq i$ is used as a prediction. The training objective is the sum of the log-likelihoods of the correct start and end positions. We fine-tune for 3 epochs with a learning rate of 5e-5 and a batch size of 32.

**Table 2: SQuAD 1.1 results. The BERT ensemble is 7x systems which use different pre-training checkpoints and fine-tuning seeds.**

| System | Dev EM | Dev F1 | Test EM | Test F1 |
|---|---|---|---|---|
| Top Leaderboard Systems (Dec 10th, 2018) |  |  |  |  |
| Human | - | - | 82.3 | 91.2 |
| #1 Ensemble - nlnet | - | - | 86.0 | 91.7 |
| #2 Ensemble - QANet | - | - | 84.5 | 90.5 |
| Published |  |  |  |  |
| BiDAF+ELMo (Single) | - | 85.6 | - | 85.8 |
| R.M. Reader (Ensemble) | 81.2 | 87.9 | 82.3 | 88.5 |
| Ours |  |  |  |  |
| BERT${}_{\textsc{BASE}}$ (Single) | 80.8 | 88.5 | - | - |
| BERT${}_{\textsc{LARGE}}$ (Single) | 84.1 | 90.9 | - | - |
| BERT${}_{\textsc{LARGE}}$ (Ensemble) | 85.8 | 91.8 | - | - |
| BERT${}_{\textsc{LARGE}}$ (Sgl.+TriviaQA) | 84.2 | 91.1 | 85.1 | 91.8 |
| BERT${}_{\textsc{LARGE}}$ (Ens.+TriviaQA) | 86.2 | 92.2 | 87.4 | 93.2 |

Table 2 shows top leaderboard entries as well as results from top published systems (Seo et al., 2017; Clark and Gardner, 2018; Peters et al., 2018a; Hu et al., 2018). The top results from the SQuAD leaderboard do not have up-to-date public system descriptions available, (Footnote 12: QANet is described in Yu et al. (2018), but the system has improved substantially after publication.) and are allowed to use any public data when training their systems. We therefore use modest data augmentation in our system by first fine-tuning on TriviaQA (Joshi et al., 2017) before fine-tuning on SQuAD.

Our best performing system outperforms the top leaderboard system by +1.5 F1 in ensembling and +1.3 F1 as a single system. In fact, our single BERT model outperforms the top ensemble system in terms of F1 score. Without TriviaQA fine-tuning data, we only lose 0.1-0.4 F1, still outperforming all existing systems by a wide margin. (Footnote 13: The TriviaQA data we used consists of paragraphs from TriviaQA-Wiki formed of the first 400 tokens in documents, that contain at least one of the provided possible answers.)

### 4.3 SQuAD v2.0

The SQuAD 2.0 task extends the SQuAD 1.1 problem definition by allowing for the possibility that no short answer exists in the provided paragraph, making the problem more realistic.

We use a simple approach to extend the SQuAD v1.1 BERT model for this task. We treat questions that do not have an answer as having an answer span with start and end at the [CLS] token. The probability space for the start and end answer span positions is extended to include the position of the [CLS] token. For prediction, we compare the score of the no-answer span: $s_{\tt null}=S \cdot C+E \cdot C$ to the score of the best non-null span $\hat{s_{i,j}}$ = ${\tt max}_{j \geq i} S \cdot T_{i} + E \cdot T_{j}$. We predict a non-null answer when $\hat{s_{i,j}} > s_{\tt null} + \tau$, where the threshold $\tau$ is selected on the dev set to maximize F1. We did not use TriviaQA data for this model. We fine-tuned for 2 epochs with a learning rate of 5e-5 and a batch size of 48.

The results compared to prior leaderboard entries and top published work (Sun et al., 2018; Wang et al., 2018b) are shown in Table 3, excluding systems that use BERT as one of their components. We observe a +5.1 F1 improvement over the previous best system.

**Table 3: SQuAD 2.0 results. We exclude entries that use BERT as one of their components.**

| System | Dev EM | Dev F1 | Test EM | Test F1 |
|---|---|---|---|---|
| Top Leaderboard Systems (Dec 10th, 2018) |  |  |  |  |
| Human | 86.3 | 89.0 | 86.9 | 89.5 |
| #1 Single - MIR-MRC (F-Net) | - | - | 74.8 | 78.0 |
| #2 Single - nlnet | - | - | 74.2 | 77.1 |
| Published |  |  |  |  |
| unet (Ensemble) | - | - | 71.4 | 74.9 |
| SLQA+ (Single) | - |  | 71.4 | 74.4 |
| Ours |  |  |  |  |
| BERT${}_{\textsc{LARGE}}$ (Single) | 78.7 | 81.9 | 80.0 | 83.1 |

（Table 3 の完全な表は上記の通り。Dev EM / Dev F1 / Test EM / Test F1 の4列構成である。）

### 4.4 SWAG

The Situations With Adversarial Generations (SWAG) dataset contains 113k sentence-pair completion examples that evaluate grounded commonsense inference (Zellers et al., 2018). Given a sentence, the task is to choose the most plausible continuation among four choices.

When fine-tuning on the SWAG dataset, we construct four input sequences, each containing the concatenation of the given sentence (sentence A) and a possible continuation (sentence B). The only task-specific parameters introduced is a vector whose dot product with the [CLS] token representation $C$ denotes a score for each choice which is normalized with a softmax layer.

We fine-tune the model for 3 epochs with a learning rate of 2e-5 and a batch size of 16. Results are presented in Table 4. BERT${}_{\textsc{LARGE}}$ outperforms the authors' baseline ESIM+ELMo system by +27.1% and OpenAI GPT by 8.3%.

**Table 4: SWAG Dev and Test accuracies. † Human performance is measured with 100 samples, as reported in the SWAG paper.**

| System | Dev | Test |
|---|---|---|
| ESIM+GloVe | 51.9 | 52.7 |
| ESIM+ELMo | 59.1 | 59.2 |
| OpenAI GPT | - | 78.0 |
| BERT${}_{\textsc{BASE}}$ | 81.6 | - |
| BERT${}_{\textsc{LARGE}}$ | 86.6 | 86.3 |
| Human (expert) † | - | 85.0 |
| Human (5 annotations) † | - | 88.0 |

## 直訳

本節では、11のNLPタスクに対するBERTのファインチューニング結果を提示する。

### 4.1 GLUE

General Language Understanding Evaluation（GLUE）ベンチマーク（Wang et al., 2018a）は、多様な自然言語理解タスクの集合である。GLUEデータセットの詳細な説明は付録B.1に含まれる。

GLUEでファインチューニングするために、我々は入力列（単一文または文ペア）を第3節で述べた通りに表現し、最初の入力トークン（[CLS]）に対応する最終隠れベクトル $C \in \mathbb{R}^{H}$ を集約表現として用いる。ファインチューニング中に導入される新しいパラメータは、分類層の重み $W \in \mathbb{R}^{K \times H}$ のみであり、ここで $K$ はラベルの数である。我々は $C$ と $W$ を用いて標準的な分類損失、すなわち $\log({\rm softmax}(CW^{T}))$ を計算する。

我々はバッチサイズ32を用い、すべてのGLUEタスクでデータに対して3エポック（epochs）ファインチューニングする。各タスクについて、Devセット上で最良のファインチューニング学習率（learning rate）（5e-5、4e-5、3e-5、2e-5の中から）を選択した。加えて、BERT${}_{\textsc{LARGE}}$ については、小さいデータセットではファインチューニングが時に不安定になることが分かったため、ランダムリスタート（random restarts）を数回実行し、Devセット上で最良のモデルを選択した。ランダムリスタートでは、同じ事前学習済みチェックポイントを用いるが、異なるファインチューニングのデータシャッフルと分類層の初期化を行う。（脚注10：GLUEデータセットの配布にはTestラベルは含まれず、我々は BERT${}_{\textsc{BASE}}$ と BERT${}_{\textsc{LARGE}}$ のそれぞれについてGLUE評価サーバへの提出を1回だけ行った。）

結果は Table 9 に提示される（※直訳注：arXiv HTML版の表番号表記。本文中の参照はこの表記に従う）。BERT${}_{\textsc{BASE}}$ と BERT${}_{\textsc{LARGE}}$ の両方が、すべてのタスクですべてのシステムを大幅な差で上回り、従来の最先端に対してそれぞれ4.5%と7.0%の平均精度の改善を達成した。BERT${}_{\textsc{BASE}}$ とOpenAI GPTは、注意マスキング（attention masking）を除けばモデルアーキテクチャの点でほぼ同一であることに注意されたい。最大かつ最も広く報告されるGLUEタスクであるMNLIでは、BERTは絶対値で4.6%の精度改善を達成する。公式GLUEリーダーボード（脚注11：https://gluebenchmark.com/leaderboard）では、執筆日時点でOpenAI GPTが72.8を達成するのに対し、BERT${}_{\textsc{LARGE}}$ はスコア80.5を達成する。

BERT${}_{\textsc{LARGE}}$ はすべてのタスクで BERT${}_{\textsc{BASE}}$ を有意に上回り、特に訓練データが非常に少ないタスクで顕著であることが分かる。モデルサイズの効果は第5.2節でより徹底的に探求される。

**表1（Table 1）：GLUEのTest結果。評価サーバ（https://gluebenchmark.com/leaderboard）によってスコア付けされる。各タスクの下の数字は訓練例の数を表す。「Average」列は、問題のあるWNLIセットを除外しているため、公式GLUEスコアとは少し異なる。（脚注9：https://gluebenchmark.com/faq の質問10を参照。）BERTとOpenAI GPTは単一モデル・単一タスクである。QQPとMRPCにはF1スコアが、STS-Bにはスピアマン相関（Spearman correlations）が、その他のタスクには精度スコアが報告される。BERTを構成要素の1つとして用いるエントリは除外する。**

![Table 1 切り抜き](../images/table1.png)

（表の数値は原文（English）の Table 1 を参照。BERT${}_{\textsc{BASE}}$ の Average は79.6、BERT${}_{\textsc{LARGE}}$ の Average は82.1、OpenAI GPTは75.1。MNLI-(m/mm) は BERT${}_{\textsc{LARGE}}$ が86.7/85.9、OpenAI GPTが82.1/81.4。）

### 4.2 SQuAD v1.1

Stanford Question Answering Dataset（SQuAD v1.1）は、100k件のクラウドソーシングされた質問／回答ペアの集合である（Rajpurkar et al., 2016）。質問と、答えを含むWikipediaの文章が与えられたとき、タスクは文章中の答えのテキスト区間（span）を予測することである。

図1に示すように、質問応答タスクでは、我々は入力の質問と文章を1つの詰め込まれた列として表現し、質問にはA埋め込みを、文章にはB埋め込みを用いる。ファインチューニング中には、開始ベクトル $S \in \mathbb{R}^{H}$ と終了ベクトル $E \in \mathbb{R}^{H}$ のみを導入する。単語 $i$ が答え区間の開始である確率は、$T_{i}$ と $S$ の内積（dot product）の後に段落中のすべての単語に対するソフトマックスを取って計算される：$P_{i}=\frac{e^{S \cdot T_{i}}}{\sum_{j}e^{S \cdot T_{j}}}$。答え区間の終了についても同様の式が用いられる。位置 $i$ から位置 $j$ までの候補区間のスコアは $S \cdot T_{i} + E \cdot T_{j}$ と定義され、$j \geq i$ の条件で最大スコアの区間が予測として用いられる。訓練目的は、正しい開始位置と終了位置の対数尤度（log-likelihoods）の和である。我々は学習率5e-5、バッチサイズ32で3エポックファインチューニングする。

**表2（Table 2）：SQuAD 1.1の結果。BERTのアンサンブルは、異なる事前学習チェックポイントとファインチューニングのシードを用いる7倍のシステムである。**

![Table 2 切り抜き](../images/table2.png)

（表の数値は原文の Table 2 を参照。最良の BERT${}_{\textsc{LARGE}}$（Ens.+TriviaQA）は Test EM 87.4 / F1 93.2、人間は Test EM 82.3 / F1 91.2。）

Table 2 は、リーダーボードの上位エントリと、上位の公表システム（Seo et al., 2017; Clark and Gardner, 2018; Peters et al., 2018a; Hu et al., 2018）の結果を示す。SQuADリーダーボードの上位結果は最新の公的システム記述が利用可能ではなく、（脚注12：QANetは Yu et al. (2018) で記述されているが、システムは出版後に大幅に改善されている。）システムの訓練時に任意の公開データの使用が許可されている。したがって我々は、SQuADでファインチューニングする前にまずTriviaQA（Joshi et al., 2017）でファインチューニングすることにより、控えめなデータ拡張（data augmentation）をシステムに用いる。

我々の最良のシステムは、アンサンブルではリーダーボード最上位のシステムを+1.5 F1、単一システムとしては+1.3 F1上回る。実際、我々の単一のBERTモデルは、F1スコアの点で最上位のアンサンブルシステムを上回る。TriviaQAのファインチューニングデータがなくても、失うのは0.1-0.4 F1のみであり、それでもすべての既存システムを大きく上回る。（脚注13：我々が用いたTriviaQAデータは、提供された候補回答の少なくとも1つを含む文書の最初の400トークンから形成された TriviaQA-Wiki の段落から構成される。）

### 4.3 SQuAD v2.0

SQuAD 2.0タスクは、提供された段落の中に短い答えが存在しない可能性を許すことでSQuAD 1.1の問題定義を拡張し、問題をより現実的にしている。

我々は、このタスクのためにSQuAD v1.1のBERTモデルを拡張する単純なアプローチを用いる。答えのない質問は、[CLS]トークンに開始と終了を持つ答え区間を持つものとして扱う。開始と終了の答え区間の位置の確率空間は、[CLS]トークンの位置を含むよう拡張される。予測については、無回答区間のスコア $s_{\tt null}=S \cdot C+E \cdot C$ と、最良の非空（non-null）区間のスコア $\hat{s_{i,j}}$ = ${\tt max}_{j \geq i} S \cdot T_{i} + E \cdot T_{j}$ を比較する。$\hat{s_{i,j}} > s_{\tt null} + \tau$ のとき、非空の答えを予測する。ここで閾値 $\tau$ はF1を最大化するようdevセットで選択される。このモデルにはTriviaQAデータを使用しなかった。学習率5e-5、バッチサイズ48で2エポックファインチューニングした。

先行するリーダーボードのエントリと上位の公表研究（Sun et al., 2018; Wang et al., 2018b）との比較結果は Table 3 に示され、BERTを構成要素の1つとして用いるシステムは除外される。我々は、従来の最良のシステムに対して+5.1 F1の改善を観測する。

**表3（Table 3）：SQuAD 2.0の結果。BERTを構成要素の1つとして用いるエントリは除外する。**

![Table 3 切り抜き](../images/table3.png)

（表の数値は原文の Table 3 を参照。BERT${}_{\textsc{LARGE}}$（Single）は Test EM 80.0 / F1 83.1。）

### 4.4 SWAG

Situations With Adversarial Generations（SWAG）データセットは、根拠のある常識推論（grounded commonsense inference）を評価する113k件の文ペア補完例を含む（Zellers et al., 2018）。文が与えられたとき、タスクは4つの選択肢の中から最も妥当な続きを選ぶことである。

SWAGデータセットでファインチューニングする際、我々は4つの入力列を構成し、それぞれが、与えられた文（文A）と可能な続き（文B）の連結を含む。導入される唯一のタスク固有パラメータは、[CLS]トークン表現 $C$ との内積が各選択肢のスコアを表すベクトルであり、スコアはソフトマックス層で正規化される。

我々は学習率2e-5、バッチサイズ16で3エポックモデルをファインチューニングする。結果は Table 4 に提示される。BERT${}_{\textsc{LARGE}}$ は、著者らのベースラインであるESIM+ELMoシステムを+27.1%、OpenAI GPTを8.3%上回る。

**表4（Table 4）：SWAGのDevとTestの精度。† 人間の性能は、SWAG論文で報告されているように、100サンプルで測定される。**

![Table 4 切り抜き](../images/table4.png)

（表の数値は原文の Table 4 を参照。BERT${}_{\textsc{LARGE}}$ は Dev 86.6 / Test 86.3、OpenAI GPTは Test 78.0。）

## 章まとめ

- §4.1 GLUE：[CLS] の $C$ と分類重み $W \in \mathbb{R}^{K \times H}$ のみを新規導入し、損失は $\log({\rm softmax}(CW^{T}))$。バッチ32・3エポック、学習率は {5e-5, 4e-5, 3e-5, 2e-5} から選択。Table 1 の平均は BASE 79.6 / LARGE 82.1（従来SOTA比でそれぞれ +4.5% / +7.0% の平均改善と本文で述べる）、公式スコアでは LARGE が80.5（GPTは72.8）。
- §4.2 SQuAD v1.1：開始ベクトル $S$ と終了ベクトル $E$ のみを導入し、区間スコアは $S \cdot T_i + E \cdot T_j$。学習率5e-5・バッチ32・3エポック。最良構成（LARGE, Ens.+TriviaQA）は Test F1 93.2 で、単一モデルでも最上位アンサンブルを上回る。
- §4.3 SQuAD v2.0：無回答を [CLS] 位置の区間として扱い、$\hat{s_{i,j}} > s_{\tt null} + \tau$ のときに非空の答えを予測。学習率5e-5・バッチ48・2エポック、TriviaQAなし。従来最良比 +5.1 F1（Test F1 83.1）。
- §4.4 SWAG：4選択肢それぞれを文A＋文Bの列にし、$C$ との内積をソフトマックスで正規化。学習率2e-5・バッチ16・3エポック。LARGE は ESIM+ELMo を +27.1%、GPTを8.3%上回る（Test 86.3）。
- 全11タスク共通の型は「新規パラメータは最小限、全パラメータをファインチューニング」で、タスクごとの差は入力の組み立て方と出力層だけである。

## 確認メモ

- 本文中の表参照は “Results are presented in Table 9” など、arXiv HTML版（v2）の表番号表記のまま転記した。PDF版では GLUE の表が Table 1 として採番されており、HTML版のキャプション付き表（本ファイルで Table 1〜4 としたもの）と対応する。数値自体はHTML版の表から転記し、改変していない。
- Table 3 の SLQA+ (Single) の Dev EM 欄は原文HTMLでも空欄だったため、そのまま空欄とした。
