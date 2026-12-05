# Appendix B Detailed Experimental Setup（付録B：実験設定の詳細）

## 原文（English）

### B.1 Detailed Descriptions for the GLUE Benchmark Experiments.

Our GLUE results in Table 9 are obtained from https://gluebenchmark.com/leaderboard and https://blog.openai.com/language-unsupervised. The GLUE benchmark includes the following datasets, the descriptions of which were originally summarized in Wang et al. (2018a):

#### MNLI

Multi-Genre Natural Language Inference is a large-scale, crowdsourced entailment classification task (Williams et al., 2018). Given a pair of sentences, the goal is to predict whether the second sentence is an entailment, contradiction, or neutral with respect to the first one.

#### QQP

Quora Question Pairs is a binary classification task where the goal is to determine if two questions asked on Quora are semantically equivalent (Chen et al., 2018).

#### QNLI

Question Natural Language Inference is a version of the Stanford Question Answering Dataset (Rajpurkar et al., 2016) which has been converted to a binary classification task (Wang et al., 2018a). The positive examples are (question, sentence) pairs which do contain the correct answer, and the negative examples are (question, sentence) from the same paragraph which do not contain the answer.

#### SST-2

The Stanford Sentiment Treebank is a binary single-sentence classification task consisting of sentences extracted from movie reviews with human annotations of their sentiment (Socher et al., 2013).

#### CoLA

The Corpus of Linguistic Acceptability is a binary single-sentence classification task, where the goal is to predict whether an English sentence is linguistically "acceptable" or not (Warstadt et al., 2018).

#### STS-B

The Semantic Textual Similarity Benchmark is a collection of sentence pairs drawn from news headlines and other sources (Cer et al., 2017). They were annotated with a score from 1 to 5 denoting how similar the two sentences are in terms of semantic meaning.

#### MRPC

Microsoft Research Paraphrase Corpus consists of sentence pairs automatically extracted from online news sources, with human annotations for whether the sentences in the pair are semantically equivalent (Dolan and Brockett, 2005).

#### RTE

Recognizing Textual Entailment is a binary entailment task similar to MNLI, but with much less training data (Bentivogli et al., 2009). (Footnote 15: Note that we only report single-task fine-tuning results in this paper. A multitask fine-tuning approach could potentially push the performance even further. For example, we did observe substantial improvements on RTE from multi-task training with MNLI.)

#### WNLI

Winograd NLI is a small natural language inference dataset (Levesque et al., 2011). The GLUE webpage notes that there are issues with the construction of this dataset, (Footnote 16: https://gluebenchmark.com/faq) and every trained system that's been submitted to GLUE has performed worse than the 65.1 baseline accuracy of predicting the majority class. We therefore exclude this set to be fair to OpenAI GPT. For our GLUE submission, we always predicted the majority class.

## 直訳

### B.1 GLUEベンチマーク実験の詳細な説明（Detailed Descriptions for the GLUE Benchmark Experiments）

Table 9 における我々のGLUEの結果は、https://gluebenchmark.com/leaderboard と https://blog.openai.com/language-unsupervised から得られたものである。GLUEベンチマークには以下のデータセットが含まれ、その説明はもともと Wang et al. (2018a) で要約されたものである：

#### MNLI

Multi-Genre Natural Language Inference（多ジャンル自然言語推論）は、大規模でクラウドソーシングされた含意（entailment）分類タスクである（Williams et al., 2018）。文のペアが与えられたとき、目標は、2番目の文が1番目の文に対して含意（entailment）、矛盾（contradiction）、中立（neutral）のいずれであるかを予測することである。

#### QQP

Quora Question Pairs は、Quoraで尋ねられた2つの質問が意味的に等価であるかどうかを判定することが目標の、二値分類タスクである（Chen et al., 2018）。

#### QNLI

Question Natural Language Inference（質問自然言語推論）は、Stanford Question Answering Dataset（Rajpurkar et al., 2016）を二値分類タスクへ変換した版である（Wang et al., 2018a）。正例は正しい答えを実際に含む（質問、文）ペアであり、負例は同じ段落からの、答えを含まない（質問、文）である。

#### SST-2

Stanford Sentiment Treebank（スタンフォード感情ツリーバンク）は、映画レビューから抽出され、その感情（sentiment）について人間の注釈が付けられた文から構成される、二値の単一文分類タスクである（Socher et al., 2013）。

#### CoLA

The Corpus of Linguistic Acceptability（言語的受容性コーパス）は、英語の文が言語的に「受容可能（acceptable）」であるかどうかを予測することが目標の、二値の単一文分類タスクである（Warstadt et al., 2018）。

#### STS-B

The Semantic Textual Similarity Benchmark（意味的テキスト類似性ベンチマーク）は、ニュースの見出しやその他の情報源から引かれた文ペアの集合である（Cer et al., 2017）。それらには、2つの文が意味的な意味の点でどれほど類似しているかを示す1から5までのスコアが注釈されている。

#### MRPC

Microsoft Research Paraphrase Corpus は、オンラインニュースの情報源から自動的に抽出された文ペアから構成され、ペアの文が意味的に等価であるかどうかについて人間の注釈が付けられている（Dolan and Brockett, 2005）。

#### RTE

Recognizing Textual Entailment（テキスト含意認識）は、MNLIに似た二値の含意タスクであるが、訓練データがはるかに少ない（Bentivogli et al., 2009）。（脚注15：本論文では単一タスクのファインチューニング結果のみを報告することに注意されたい。マルチタスクのファインチューニングのアプローチは、性能をさらに押し上げる可能性がある。例えば、我々はMNLIとのマルチタスク訓練によりRTEに大幅な改善を観測した。）

#### WNLI

Winograd NLI は、小規模な自然言語推論データセットである（Levesque et al., 2011）。GLUEのウェブページは、このデータセットの構築には問題があることを述べており、（脚注16：https://gluebenchmark.com/faq）GLUEに提出された訓練済みシステムはすべて、多数クラスを予測する65.1のベースライン精度より悪い性能を示してきた。したがって我々は、OpenAI GPTに対して公平であるために、このセットを除外する。我々のGLUE提出については、常に多数クラスを予測した。

## 章まとめ

- 付録BはGLUEの9データセット（MNLI、QQP、QNLI、SST-2、CoLA、STS-B、MRPC、RTE、WNLI）の定義を Wang et al. (2018a) に基づき整理したもの。
- 分類の内訳：含意系がMNLI（3分類）・RTE・QNLI、等価性系がQQP・MRPC、単一文がSST-2（感情）とCoLA（受容可能性）、類似度がSTS-B（1〜5のスコア）。
- WNLIは構築上の問題があり、提出システムがすべて多数クラス予測の65.1ベースラインを下回るため、GPTへの公平性から評価から除外し、提出では常に多数クラスを予測した。
- 本論文の報告は単一タスクのファインチューニングのみで、マルチタスク（例：MNLIとの併用）はRTEを大幅に改善しうることが脚注で示唆される。
