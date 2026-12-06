# 5 Ablation Studies（アブレーション研究）

## 原文（English）

In this section, we perform ablation experiments over a number of facets of BERT in order to better understand their relative importance. Additional ablation studies can be found in Appendix C.

### 5.1 Effect of Pre-training Tasks

We demonstrate the importance of the deep bidirectionality of BERT by evaluating two pre-training objectives using exactly the same pre-training data, fine-tuning scheme, and hyperparameters as BERT${}_{\textsc{BASE}}$:

**No NSP**: A bidirectional model which is trained using the "masked LM" (MLM) but without the "next sentence prediction" (NSP) task.

**LTR & No NSP**: A left-context-only model which is trained using a standard Left-to-Right (LTR) LM, rather than an MLM. The left-only constraint was also applied at fine-tuning, because removing it introduced a pre-train/fine-tune mismatch that degraded downstream performance. Additionally, this model was pre-trained without the NSP task. This is directly comparable to OpenAI GPT, but using our larger training dataset, our input representation, and our fine-tuning scheme.

**Table 5: Ablation over the pre-training tasks using the BERT${}_{\textsc{BASE}}$ architecture. "No NSP" is trained without the next sentence prediction task. "LTR & No NSP" is trained as a left-to-right LM without the next sentence prediction, like OpenAI GPT. "+ BiLSTM" adds a randomly initialized BiLSTM on top of the "LTR + No NSP" model during fine-tuning.**

|  | Dev Set |  |  |  |  |
|---|---|---|---|---|---|
| Tasks | MNLI-m (Acc) | QNLI (Acc) | MRPC (Acc) | SST-2 (Acc) | SQuAD (F1) |
| BERT${}_{\textsc{BASE}}$ | 84.4 | 88.4 | 86.7 | 92.7 | 88.5 |
| No NSP | 83.9 | 84.9 | 86.5 | 92.6 | 87.9 |
| LTR & No NSP | 82.1 | 84.3 | 77.5 | 92.1 | 77.8 |
| + BiLSTM | 82.1 | 84.1 | 75.7 | 91.6 | 84.9 |

We first examine the impact brought by the NSP task. In Table 5, we show that removing NSP hurts performance significantly on QNLI, MNLI, and SQuAD 1.1. Next, we evaluate the impact of training bidirectional representations by comparing "No NSP" to "LTR & No NSP". The LTR model performs worse than the MLM model on all tasks, with large drops on MRPC and SQuAD.

For SQuAD it is intuitively clear that a LTR model will perform poorly at token predictions, since the token-level hidden states have no right-side context. In order to make a good faith attempt at strengthening the LTR system, we added a randomly initialized BiLSTM on top. This does significantly improve results on SQuAD, but the results are still far worse than those of the pre-trained bidirectional models. The BiLSTM hurts performance on the GLUE tasks.

We recognize that it would also be possible to train separate LTR and RTL models and represent each token as the concatenation of the two models, as ELMo does. However: (a) this is twice as expensive as a single bidirectional model; (b) this is non-intuitive for tasks like QA, since the RTL model would not be able to condition the answer on the question; (c) this it is strictly less powerful than a deep bidirectional model, since it can use both left and right context at every layer.

### 5.2 Effect of Model Size

In this section, we explore the effect of model size on fine-tuning task accuracy. We trained a number of BERT models with a differing number of layers, hidden units, and attention heads, while otherwise using the same hyperparameters and training procedure as described previously.

Results on selected GLUE tasks are shown in Table 6. In this table, we report the average Dev Set accuracy from 5 random restarts of fine-tuning. We can see that larger models lead to a strict accuracy improvement across all four datasets, even for MRPC which only has 3,600 labeled training examples, and is substantially different from the pre-training tasks. It is also perhaps surprising that we are able to achieve such significant improvements on top of models which are already quite large relative to the existing literature. For example, the largest Transformer explored in Vaswani et al. (2017) is (L=6, H=1024, A=16) with 100M parameters for the encoder, and the largest Transformer we have found in the literature is (L=64, H=512, A=2) with 235M parameters (Al-Rfou et al., 2018). By contrast, BERT${}_{\textsc{BASE}}$ contains 110M parameters and BERT${}_{\textsc{LARGE}}$ contains 340M parameters.

**Table 6: Ablation over BERT model size. #L = the number of layers; #H = hidden size; #A = number of attention heads. "LM (ppl)" is the masked LM perplexity of held-out training data.**

| Hyperparams #L | #H | #A | LM (ppl) | MNLI-m | MRPC | SST-2 |
|---|---|---|---|---|---|---|
| 3 | 768 | 12 | 5.84 | 77.9 | 79.8 | 88.4 |
| 6 | 768 | 3 | 5.24 | 80.6 | 82.2 | 90.7 |
| 6 | 768 | 12 | 4.68 | 81.9 | 84.8 | 91.3 |
| 12 | 768 | 12 | 3.99 | 84.4 | 86.7 | 92.9 |
| 12 | 1024 | 16 | 3.54 | 85.7 | 86.9 | 93.3 |
| 24 | 1024 | 16 | 3.23 | 86.6 | 87.8 | 93.7 |

It has long been known that increasing the model size will lead to continual improvements on large-scale tasks such as machine translation and language modeling, which is demonstrated by the LM perplexity of held-out training data shown in Table 6. However, we believe that this is the first work to demonstrate convincingly that scaling to extreme model sizes also leads to large improvements on very small scale tasks, provided that the model has been sufficiently pre-trained. Peters et al. (2018b) presented mixed results on the downstream task impact of increasing the pre-trained bi-LM size from two to four layers and Melamud et al. (2016) mentioned in passing that increasing hidden dimension size from 200 to 600 helped, but increasing further to 1,000 did not bring further improvements. Both of these prior works used a feature-based approach — we hypothesize that when the model is fine-tuned directly on the downstream tasks and uses only a very small number of randomly initialized additional parameters, the task-specific models can benefit from the larger, more expressive pre-trained representations even when downstream task data is very small.

### 5.3 Feature-based Approach with BERT

All of the BERT results presented so far have used the fine-tuning approach, where a simple classification layer is added to the pre-trained model, and all parameters are jointly fine-tuned on a downstream task. However, the feature-based approach, where fixed features are extracted from the pre-trained model, has certain advantages. First, not all tasks can be easily represented by a Transformer encoder architecture, and therefore require a task-specific model architecture to be added. Second, there are major computational benefits to pre-compute an expensive representation of the training data once and then run many experiments with cheaper models on top of this representation.

In this section, we compare the two approaches by applying BERT to the CoNLL-2003 Named Entity Recognition (NER) task (Tjong Kim Sang and De Meulder, 2003). In the input to BERT, we use a case-preserving WordPiece model, and we include the maximal document context provided by the data. Following standard practice, we formulate this as a tagging task but do not use a CRF layer in the output. We use the representation of the first sub-token as the input to the token-level classifier over the NER label set.

To ablate the fine-tuning approach, we apply the feature-based approach by extracting the activations from one or more layers without fine-tuning any parameters of BERT. These contextual embeddings are used as input to a randomly initialized two-layer 768-dimensional BiLSTM before the classification layer.

Results are presented in Table 7. BERT${}_{\textsc{LARGE}}$ performs competitively with state-of-the-art methods. The best performing method concatenates the token representations from the top four hidden layers of the pre-trained Transformer, which is only 0.3 F1 behind fine-tuning the entire model. This demonstrates that BERT is effective for both fine-tuning and feature-based approaches.

**Table 7: CoNLL-2003 Named Entity Recognition results. Hyperparameters were selected using the Dev set. The reported Dev and Test scores are averaged over 5 random restarts using those hyperparameters.**

| System | Dev F1 | Test F1 |
|---|---|---|
| ELMo (Peters et al., 2018a) | 95.7 | 92.2 |
| CVT (Clark et al., 2018) | - | 92.6 |
| CSE (Akbik et al., 2018) | - | 93.1 |
| Fine-tuning approach |  |  |
| BERT${}_{\textsc{LARGE}}$ | 96.6 | 92.8 |
| BERT${}_{\textsc{BASE}}$ | 96.4 | 92.4 |
| Feature-based approach (BERT${}_{\textsc{BASE}}$) |  |  |
| Embeddings | 91.0 | - |
| Second-to-Last Hidden | 95.6 | - |
| Last Hidden | 94.9 | - |
| Weighted Sum Last Four Hidden | 95.9 | - |
| Concat Last Four Hidden | 96.1 | - |
| Weighted Sum All 12 Layers | 95.5 | - |

## 直訳

本節では、BERTのいくつかの側面について、それらの相対的な重要性をよりよく理解するためにアブレーション（ablation）実験を行う。追加のアブレーション研究は付録Cに見られる。

### 5.1 事前学習タスクの効果

我々は、BERT${}_{\textsc{BASE}}$ とまったく同じ事前学習データ、ファインチューニング方式、ハイパーパラメータを用いて、2つの事前学習目的を評価することで、BERTの深い双方向性の重要性を実証する：

**No NSP**：「マスク化LM」（MLM）を用いて訓練されるが、「次文予測」（NSP）タスクなしで訓練される双方向モデル。

**LTR & No NSP**：MLMではなく標準的な左から右（Left-to-Right, LTR）のLMを用いて訓練される、左文脈のみのモデル。左のみの制約はファインチューニング時にも適用された。なぜなら、それを外すと事前学習／ファインチューニングのミスマッチが生じ、下流の性能が低下したからである。加えて、このモデルはNSPタスクなしで事前学習された。これはOpenAI GPTと直接比較可能であるが、我々のより大きな訓練データセット、我々の入力表現、我々のファインチューニング方式を用いている。

**表5（Table 5）：BERT${}_{\textsc{BASE}}$ アーキテクチャを用いた事前学習タスクに関するアブレーション。「No NSP」は次文予測タスクなしで訓練される。「LTR & No NSP」はOpenAI GPTのように、次文予測なしで左から右のLMとして訓練される。「+ BiLSTM」は、ファインチューニング中に「LTR + No NSP」モデルの上にランダムに初期化されたBiLSTMを追加する。**

![Table 5 切り抜き](../images/table5.png)

（数値は原文の Table 5 を参照。BERT${}_{\textsc{BASE}}$ は MNLI-m 84.4 / QNLI 88.4 / MRPC 86.7 / SST-2 92.7 / SQuAD 88.5。No NSP は QNLI 84.9・SQuAD 87.9へ低下、LTR & No NSP は MRPC 77.5・SQuAD 77.8へ大きく低下する。）

まず、NSPタスクがもたらす影響を調べる。Table 5 において、NSPを取り除くとQNLI、MNLI、SQuAD 1.1の性能が有意に損なわれることを示す。次に、「No NSP」と「LTR & No NSP」を比較することで、双方向表現を訓練することの影響を評価する。LTRモデルはすべてのタスクでMLMモデルより性能が悪く、MRPCとSQuADで大きな低下がある。

SQuADについては、トークンレベルの隠れ状態が右側の文脈を持たないため、LTRモデルがトークン予測で性能が悪くなることは直感的に明らかである。LTRシステムを強化する誠実な試みとして、我々はランダムに初期化されたBiLSTMを上に追加した。これはSQuADの結果を有意に改善するが、結果は依然として事前学習された双方向モデルのものよりはるかに悪い。BiLSTMはGLUEタスクの性能を損なう。

我々は、ELMoが行うように、別々のLTRモデルとRTLモデルを訓練し、各トークンを2つのモデルの連結として表現することも可能だと認識している。しかし、(a) これは単一の双方向モデルの2倍のコストがかかる；(b) これはQAのようなタスクでは直感的でない。なぜならRTLモデルは質問を条件として答えを扱うことができないからである；(c) これは、すべての層で左と右の両方の文脈を使用できるため、深い双方向モデルよりも厳密に力が弱い。

### 5.2 モデルサイズの効果

本節では、モデルサイズがファインチューニングのタスク精度に与える効果を探求する。我々は、層の数、隠れユニット、注意ヘッドの数が異なる多数のBERTモデルを訓練し、それ以外は前述と同じハイパーパラメータと訓練手続きを用いた。

選択されたGLUEタスクの結果は Table 6 に示される。この表では、ファインチューニングの5回のランダムリスタートの平均Devセット精度を報告する。より大きなモデルが、わずか3,600件のラベル付き訓練例しか持たず、事前学習タスクとは大幅に異なるMRPCに対してさえ、4つのデータセットすべてにわたって厳密な精度改善をもたらすことが分かる。既存の文献に比べてすでにかなり大きなモデルに対して、これほど有意な改善を達成できることも、おそらく驚くべきことである。例えば、Vaswani et al. (2017) で探求された最大のTransformerは、エンコーダで100Mパラメータの (L=6, H=1024, A=16) であり、文献で我々が見つけた最大のTransformerは235Mパラメータの (L=64, H=512, A=2)（Al-Rfou et al., 2018）である。対照的に、BERT${}_{\textsc{BASE}}$ は110Mパラメータを含み、BERT${}_{\textsc{LARGE}}$ は340Mパラメータを含む。

**表6（Table 6）：BERTのモデルサイズに関するアブレーション。#L = 層の数；#H = 隠れサイズ；#A = 注意ヘッドの数。「LM (ppl)」は、ホールドアウトされた訓練データのマスク化LMのパープレキシティ（perplexity）である。**

![Table 6 切り抜き](../images/table6.png)

（数値は原文の Table 6 を参照。最大構成 (L=24, H=1024, A=16) は LM (ppl) 3.23、MNLI-m 86.6、MRPC 87.8、SST-2 93.7。）

モデルサイズを大きくすることが、機械翻訳や言語モデリングのような大規模タスクで継続的な改善をもたらすことは長く知られており、これは Table 6 に示されるホールドアウトされた訓練データのLMパープレキシティによって実証される。しかし我々は、モデルが十分に事前学習されていることを条件として、極端なモデルサイズへのスケーリングが非常に小規模なタスクでも大きな改善をもたらすことを説得力を持って示した最初の研究であると信じる。Peters et al. (2018b) は、事前学習された双方向LMのサイズを2層から4層へ増やすことの下流タスクへの影響について混合した結果を提示し、Melamud et al. (2016) は、隠れ次元サイズを200から600へ増やすことは役立ったが、さらに1,000へ増やしてもさらなる改善はもたらされなかったと通りすがりに言及した。これらの先行研究はいずれも特徴量ベースのアプローチを用いていた。我々は、モデルが下流タスクで直接ファインチューニングされ、ランダムに初期化される追加パラメータが非常に少数しか使われない場合、下流タスクのデータが非常に小さい場合でも、タスク固有モデルはより大きく、より表現力のある事前学習済み表現から利益を得ることができると仮説を立てる。

### 5.3 BERTによる特徴量ベースのアプローチ

これまでに提示されたすべてのBERTの結果は、事前学習済みモデルに単純な分類層を追加し、すべてのパラメータを下流タスクで共同でファインチューニングするファインチューニングのアプローチを用いてきた。しかし、事前学習済みモデルから固定された特徴量を抽出する特徴量ベースのアプローチには、一定の利点がある。第一に、すべてのタスクがTransformerエンコーダアーキテクチャで容易に表現できるわけではなく、したがってタスク固有のモデルアーキテクチャを追加する必要がある。第二に、訓練データの高価な表現を一度だけ事前計算し、その表現の上でより安価なモデルで多くの実験を実行できるという、大きな計算上の利点がある。

本節では、BERTをCoNLL-2003固有表現認識（NER）タスク（Tjong Kim Sang and De Meulder, 2003）に適用することで、2つのアプローチを比較する。BERTへの入力では、大文字小文字を保持するWordPieceモデルを用い、データが提供する最大の文書文脈（document context）を含む。標準的な慣行に従い、これをタグ付けタスクとして定式化するが、出力にはCRF層を用いない。我々は、NERラベル集合に対するトークンレベルの分類器への入力として、最初のサブトークンの表現を用いる。

ファインチューニングのアプローチをアブレーションするために、我々は、BERTのパラメータを一切ファインチューニングすることなく、1つ以上の層から活性（activations）を抽出することで特徴量ベースのアプローチを適用する。これらの文脈埋め込みは、分類層の前段として、ランダムに初期化された2層の768次元BiLSTMへの入力として用いられる。

結果は Table 7 に提示される。BERT${}_{\textsc{LARGE}}$ は最先端の手法と競争力のある性能を示す。最も性能の良い方法は、事前学習されたTransformerの上位4つの隠れ層のトークン表現を連結するもので、モデル全体をファインチューニングするのにわずか0.3 F1だけ後れを取る。これは、BERTがファインチューニングと特徴量ベースの両方のアプローチに有効であることを実証する。

**表7（Table 7）：CoNLL-2003固有表現認識の結果。ハイパーパラメータはDevセットを用いて選択された。報告されるDevとTestのスコアは、それらのハイパーパラメータを用いた5回のランダムリスタートの平均である。**

![Table 7 切り抜き](../images/table7.png)

（数値は原文の Table 7 を参照。ファインチューニングでは BERT${}_{\textsc{LARGE}}$ が Dev F1 96.6 / Test F1 92.8。特徴量ベースの最良「Concat Last Four Hidden」は Dev F1 96.1。）

## 章まとめ

- §5.1 NSPの除去（No NSP）は QNLI（88.4→84.9）、MNLI、SQuAD（88.5→87.9）を有意に悪化させる。NSPはQAとNLIに効く。
- §5.1 左から右のみ（LTR & No NSP）は全タスクでMLMより悪く、特に MRPC（86.7→77.5）と SQuAD（88.5→77.8）の低下が大きい。BiLSTM追加はSQuADを84.9まで戻すが双方向事前学習には遠く及ばず、GLUEは悪化する。
- §5.2 モデルを大きくすると、MRPC（訓練例3,600件）のような小タスクでも一貫して精度が上がる（Table 6：最大構成で MNLI-m 86.6）。十分な事前学習を前提に、極端なスケールが小タスクにも効くことを示した最初の研究と主張する。
- §5.3 特徴量ベースでもBERTは有効で、CoNLL-2003 NERでは上位4層の連結が Dev F1 96.1 と、全体ファインチューニング（96.6）に0.3 F1差まで迫る。
