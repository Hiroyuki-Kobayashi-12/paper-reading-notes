# 6 Results（結果）

## 原文（English）

### 6.1 Machine Translation

**Table 2: The Transformer achieves better BLEU scores than previous state-of-the-art models on the English-to-German and English-to-French newstest2014 tests at a fraction of the training cost.**

| Model | BLEU (EN-DE) | BLEU (EN-FR) | Training Cost (FLOPs) (EN-DE) | Training Cost (FLOPs) (EN-FR) |
|---|---|---|---|---|
| ByteNet [18] | 23.75 |  |  |  |
| Deep-Att + PosUnk [39] |  | 39.2 |  | $1.0\cdot 10^{20}$ |
| GNMT + RL [38] | 24.6 | 39.92 | $2.3\cdot 10^{19}$ | $1.4\cdot 10^{20}$ |
| ConvS2S [9] | 25.16 | 40.46 | $9.6\cdot 10^{18}$ | $1.5\cdot 10^{20}$ |
| MoE [32] | 26.03 | 40.56 | $2.0\cdot 10^{19}$ | $1.2\cdot 10^{20}$ |
| Deep-Att + PosUnk Ensemble [39] |  | 40.4 |  | $8.0\cdot 10^{20}$ |
| GNMT + RL Ensemble [38] | 26.30 | 41.16 | $1.8\cdot 10^{20}$ | $1.1\cdot 10^{21}$ |
| ConvS2S Ensemble [9] | 26.36 | 41.29 | $7.7\cdot 10^{19}$ | $1.2\cdot 10^{21}$ |
| Transformer (base model) | 27.3 | 38.1 | $3.3\cdot 10^{18}$ |  |
| Transformer (big) | 28.4 | 41.8 | $2.3\cdot 10^{19}$ |  |

On the WMT 2014 English-to-German translation task, the big transformer model (Transformer (big) in Table 2) outperforms the best previously reported models (including ensembles) by more than $2.0$ BLEU, establishing a new state-of-the-art BLEU score of $28.4$. The configuration of this model is listed in the bottom line of Table 3. Training took $3.5$ days on $8$ P100 GPUs. Even our base model surpasses all previously published models and ensembles, at a fraction of the training cost of any of the competitive models.

On the WMT 2014 English-to-French translation task, our big model achieves a BLEU score of $41.0$, outperforming all of the previously published single models, at less than $1/4$ the training cost of the previous state-of-the-art model. The Transformer (big) model trained for English-to-French used dropout rate $P_{drop}=0.1$, instead of $0.3$.

For the base models, we used a single model obtained by averaging the last 5 checkpoints, which were written at 10-minute intervals. For the big models, we averaged the last 20 checkpoints. We used beam search with a beam size of $4$ and length penalty $\alpha=0.6$ [38]. These hyperparameters were chosen after experimentation on the development set. We set the maximum output length during inference to input length + $50$, but terminate early when possible [38].

Table 2 summarizes our results and compares our translation quality and training costs to other model architectures from the literature. We estimate the number of floating point operations used to train a model by multiplying the training time, the number of GPUs used, and an estimate of the sustained single-precision floating-point capacity of each GPU (Footnote 2: We used values of 2.8, 3.7, 6.0 and 9.5 TFLOPS for K80, K40, M40 and P100, respectively.).

### 6.2 Model Variations

**Table 3: Variations on the Transformer architecture. Unlisted values are identical to those of the base model. All metrics are on the English-to-German translation development set, newstest2013. Listed perplexities are per-wordpiece, according to our byte-pair encoding, and should not be compared to per-word perplexities.**

|  | N | $d_{\text{model}}$ | $d_{ff}$ | h | $d_{k}$ | $d_{v}$ | $P_{drop}$ | $\epsilon_{ls}$ | train steps | PPL (dev) | BLEU (dev) | params $\times 10^{6}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| base | 6 | 512 | 2048 | 8 | 64 | 64 | 0.1 | 0.1 | 100K | 4.92 | 25.8 | 65 |
| (A) |  |  |  | 1 | 512 | 512 |  |  |  | 5.29 | 24.9 |  |
|  |  |  |  | 4 | 128 | 128 |  |  |  | 5.00 | 25.5 |  |
|  |  |  |  | 16 | 32 | 32 |  |  |  | 4.91 | 25.8 |  |
|  |  |  |  | 32 | 16 | 16 |  |  |  | 5.01 | 25.4 |  |
| (B) |  |  |  |  | 16 |  |  |  |  | 5.16 | 25.1 | 58 |
|  |  |  |  |  | 32 |  |  |  |  | 5.01 | 25.4 | 60 |
| (C) | 2 |  |  |  |  |  |  |  |  | 6.11 | 23.7 | 36 |
|  | 4 |  |  |  |  |  |  |  |  | 5.19 | 25.3 | 50 |
|  | 8 |  |  |  |  |  |  |  |  | 4.88 | 25.5 | 80 |
|  |  | 256 |  |  | 32 | 32 |  |  |  | 5.75 | 24.5 | 28 |
|  |  | 1024 |  |  | 128 | 128 |  |  |  | 4.66 | 26.0 | 168 |
|  |  |  | 1024 |  |  |  |  |  |  | 5.12 | 25.4 | 53 |
|  |  |  | 4096 |  |  |  |  |  |  | 4.75 | 26.2 | 90 |
| (D) |  |  |  |  |  |  | 0.0 |  |  | 5.77 | 24.6 |  |
|  |  |  |  |  |  |  | 0.2 |  |  | 4.95 | 25.5 |  |
|  |  |  |  |  |  |  |  | 0.0 |  | 4.67 | 25.3 |  |
|  |  |  |  |  |  |  |  | 0.2 |  | 5.47 | 25.7 |  |
| (E) | positional embedding instead of sinusoids |  |  |  |  |  |  |  |  | 4.92 | 25.7 |  |
| big | 6 | 1024 | 4096 | 16 |  |  | 0.3 |  | 300K | 4.33 | 26.4 | 213 |

To evaluate the importance of different components of the Transformer, we varied our base model in different ways, measuring the change in performance on English-to-German translation on the development set, newstest2013. We used beam search as described in the previous section, but no checkpoint averaging. We present these results in Table 3.

In Table 3 rows (A), we vary the number of attention heads and the attention key and value dimensions, keeping the amount of computation constant, as described in Section 3.2.2. While single-head attention is 0.9 BLEU worse than the best setting, quality also drops off with too many heads.

In Table 3 rows (B), we observe that reducing the attention key size $d_{k}$ hurts model quality. This suggests that determining compatibility is not easy and that a more sophisticated compatibility function than dot product may be beneficial. We further observe in rows (C) and (D) that, as expected, bigger models are better, and dropout is very helpful in avoiding over-fitting. In row (E) we replace our sinusoidal positional encoding with learned positional embeddings [9], and observe nearly identical results to the base model.

### 6.3 English Constituency Parsing

**Table 4: The Transformer generalizes well to English constituency parsing (Results are on Section 23 of WSJ)**

| Parser | Training | WSJ 23 F1 |
|---|---|---|
| Vinyals & Kaiser el al. (2014) [37] | WSJ only, discriminative | 88.3 |
| Petrov et al. (2006) [29] | WSJ only, discriminative | 90.4 |
| Zhu et al. (2013) [40] | WSJ only, discriminative | 90.4 |
| Dyer et al. (2016) [8] | WSJ only, discriminative | 91.7 |
| Transformer (4 layers) | WSJ only, discriminative | 91.3 |
| Zhu et al. (2013) [40] | semi-supervised | 91.3 |
| Huang & Harper (2009) [14] | semi-supervised | 91.3 |
| McClosky et al. (2006) [26] | semi-supervised | 92.1 |
| Vinyals & Kaiser el al. (2014) [37] | semi-supervised | 92.1 |
| Transformer (4 layers) | semi-supervised | 92.7 |
| Luong et al. (2015) [23] | multi-task | 93.0 |
| Dyer et al. (2016) [8] | generative | 93.3 |

To evaluate if the Transformer can generalize to other tasks we performed experiments on English constituency parsing. This task presents specific challenges: the output is subject to strong structural constraints and is significantly longer than the input.

Furthermore, RNN sequence-to-sequence models have not been able to attain state-of-the-art results in small-data regimes [37].

We trained a 4-layer transformer with $d_{model}=1024$ on the Wall Street Journal (WSJ) portion of the Penn Treebank [25], about 40K training sentences. We also trained it in a semi-supervised setting, using the larger high-confidence and BerkleyParser corpora from with approximately 17M sentences [37]. We used a vocabulary of 16K tokens for the WSJ only setting and a vocabulary of 32K tokens for the semi-supervised setting.

We performed only a small number of experiments to select the dropout, both attention and residual (section 5.4), learning rates and beam size on the Section 22 development set, all other parameters remained unchanged from the English-to-German base translation model. During inference, we increased the maximum output length to input length + $300$. We used a beam size of $21$ and $\alpha=0.3$ for both WSJ only and the semi-supervised setting.

Our results in Table 4 show that despite the lack of task-specific tuning our model performs surprisingly well, yielding better results than all previously reported models with the exception of the Recurrent Neural Network Grammar [8].

In contrast to RNN sequence-to-sequence models [37], the Transformer outperforms the BerkeleyParser [29] even when training only on the WSJ training set of 40K sentences.

## 直訳

### 6.1 機械翻訳（Machine Translation）

**表2（Table 2）：Transformerは、訓練コストのごく一部で、英語→ドイツ語と英語→フランス語のnewstest2014テストにおいて、従来の最先端モデルよりも良いBLEUスコアを達成する。**

![Table 2 切り抜き](../images/table2.png)

（表の数値は原文（English）の Table 2 を参照。Transformer (big) は英独28.4／英仏41.8 BLEU、訓練コスト $2.3\cdot 10^{19}$ FLOPs。Transformer (base model) は英独27.3／英仏38.1 BLEU、訓練コスト $3.3\cdot 10^{18}$ FLOPs。従来最良のアンサンブルは ConvS2S Ensemble の英独26.36／英仏41.29。）

WMT 2014英語→ドイツ語翻訳タスクでは、ビッグTransformerモデル（Table 2のTransformer (big)）は、これまでに報告された最良のモデル（アンサンブルを含む）を2.0 BLEU以上上回り、新しい最先端のBLEUスコア28.4を確立した。このモデルの構成はTable 3の最下行に記載されている。訓練には8基のP100 GPUで3.5日間かかった。我々のベースモデルでさえ、競争力のあるモデルのいずれの訓練コストのごく一部で、以前に発表されたすべてのモデルとアンサンブルを上回る。

WMT 2014英語→フランス語翻訳タスクでは、我々のビッグモデルはBLEUスコア41.0を達成し、以前の最先端モデルの訓練コストの1/4未満で、以前に発表されたすべての単一モデルを上回った。英語→フランス語用に訓練されたTransformer (big) モデルは、0.3ではなく $P_{drop}=0.1$ のドロップアウト率を用いた。

ベースモデルについては、10分間隔で書き込まれた最後の5つのチェックポイントを平均して得た単一のモデルを用いた。ビッグモデルについては、最後の20のチェックポイントを平均した。我々は、ビームサイズ $4$、長さペナルティ $\alpha=0.6$ [38]のビームサーチを用いた。これらのハイパーパラメータは、開発セットでの実験の後に選ばれた。我々は、推論時の最大出力長を入力長＋$50$ に設定したが、可能な場合は早期に終了した[38]。

Table 2は我々の結果を要約し、翻訳品質と訓練コストを文献の他のモデルアーキテクチャと比較する。我々は、モデルを訓練するのに用いられた浮動小数点演算の数を、訓練時間、GPUの使用数、および各GPUの持続的な単精度浮動小数点能力の見積もりを掛けることによって見積もった（脚注2：K80、K40、M40、P100について、それぞれ2.8、3.7、6.0、9.5 TFLOPSの値を用いた）。

### 6.2 モデルのバリエーション（Model Variations）

**表3（Table 3）：Transformerアーキテクチャのバリエーション。記載されていない値はベースモデルと同一である。すべての指標は、英語→ドイツ語翻訳の開発セットnewstest2013におけるものである。記載されたパープレキシティは、バイトペアエンコーディングによるワードピースあたりのものであり、単語あたりのパープレキシティと比較してはならない。**

![Table 3 切り抜き](../images/table3.png)

（表の数値は原文（English）の Table 3 を参照。ベースモデルは N=6, $d_{\text{model}}$=512, $d_{ff}$=2048, h=8, $d_{k}$=$d_{v}$=64, $P_{drop}$=0.1, $\epsilon_{ls}$=0.1, 100K steps, PPL 4.92, BLEU(dev) 25.8, 65M params。ビッグモデルは N=6, $d_{\text{model}}$=1024, $d_{ff}$=4096, h=16, $P_{drop}$=0.3, 300K steps, PPL 4.33, BLEU(dev) 26.4, 213M params。）

Transformerの様々な構成要素の重要性を評価するため、我々はベースモデルを様々な方法で変化させ、開発セットnewstest2013における英語→ドイツ語翻訳の性能の変化を測定した。前節で述べたビームサーチを用いたが、チェックポイントの平均化は行わなかった。これらの結果をTable 3に提示する。

Table 3の行(A)では、第3.2.2節で述べたように、計算量を一定に保ちながら、注意ヘッドの数と注意のキーとバリューの次元を変化させる。単一ヘッドの注意は、最良の設定より0.9 BLEU悪い一方で、ヘッドが多すぎても品質は低下する。

Table 3の行(B)では、注意のキーサイズ $d_{k}$ を小さくするとモデルの品質が損なわれることが観測される。これは、適合性を決定することが容易ではなく、ドット積よりも洗練された適合性関数が有益である可能性を示唆する。さらに、行(C)と(D)では、予想通り、より大きなモデルがより良く、ドロップアウトが過学習の回避に非常に役立つことが観測される。行(E)では、我々の正弦波位置エンコーディングを学習された位置埋め込み[9]に置き換え、ベースモデルとほぼ同一の結果を観測する。

### 6.3 英語構成素構文解析（English Constituency Parsing）

**表4（Table 4）：Transformerは英語構成素構文解析によく汎化する（結果はWSJのSection 23におけるもの）。**

![Table 4 切り抜き](../images/table4.png)

（表の数値は原文（English）の Table 4 を参照。Transformer (4 layers) は WSJ onlyでF1 91.3、semi-supervisedでF1 92.7。最良は Dyer et al. (2016) [8] の generative で93.3。）

Transformerが他のタスクに汎化できるかを評価するために、我々は英語構成素構文解析の実験を行った。このタスクは特有の課題を提示する：出力は強い構造的制約を受け、入力よりも大幅に長い。

さらに、RNNの系列対系列モデルは、少量データの体制では最先端の結果を達成できていない[37]。

我々は、Penn Treebank [25]のWall Street Journal（WSJ）部分（約4万の訓練文）で、$d_{model}=1024$ の4層Transformerを訓練した。また、約1700万文からなる、より大きな高信頼度およびBerkleyParserコーパスを用いて、半教師あり設定でも訓練した。WSJのみの設定では16Kトークンの語彙を、半教師あり設定では32Kトークンの語彙を用いた。

我々は、Section 22の開発セット上でドロップアウト（注意と残差の両方、第5.4節）、学習率、ビームサイズを選択するために、少数の実験のみを行った。その他のすべてのパラメータは、英語→ドイツ語のベース翻訳モデルから変更しなかった。推論時には、最大出力長を入力長＋$300$ に増やした。WSJのみと半教師ありの両方の設定で、ビームサイズ $21$、$\alpha=0.3$ を用いた。

Table 4の我々の結果は、タスク固有のチューニングが欠けているにもかかわらず、モデルが驚くほど良い性能を示し、Recurrent Neural Network Grammar [8]を除く、以前に報告されたすべてのモデルよりも良い結果をもたらすことを示している。

RNNの系列対系列モデル[37]とは対照的に、Transformerは、4万文のWSJ訓練セットのみで訓練した場合でも、BerkeleyParser [29]を上回る。

## 章まとめ

- §6.1 機械翻訳（Table 2）：ビッグモデルは英独28.4 BLEUで、アンサンブルを含む従来最良を2.0 BLEU以上上回り新記録。英仏は41.8 BLEU（Table 2の値）。訓練は8基のP100 GPUで3.5日間。ベースモデルでも従来のすべてのモデルとアンサンブルを、ごく一部の訓練コストで上回る（英独27.3／英仏38.1）。英仏用ビッグモデルは $P_{drop}=0.1$（0.3ではなく）。ベースモデルは最後の5チェックポイント（10分間隔）、ビッグモデルは最後の20チェックポイントの平均。ビームサーチはビームサイズ4、長さペナルティ $\alpha=0.6$、最大出力長は入力長＋50。
- §6.2 モデルのバリエーション（Table 3、開発セットnewstest2013）：(A) ヘッド数を変え計算量を一定に保つと、単一ヘッドは最良より0.9 BLEU悪く、ヘッドが多すぎても品質は低下。(B) $d_{k}$ を小さくすると品質が低下。(C)(D) より大きなモデルがより良く、ドロップアウトは過学習回避に非常に有効。(E) 学習された位置埋め込みは正弦波とほぼ同一の結果（PPL 4.92／BLEU 25.7）。
- §6.3 英語構成素構文解析（Table 4、WSJ Section 23）：4層・$d_{model}=1024$ のTransformerをWSJ（約4万文）および半教師あり（約1700万文）で訓練。WSJのみでF1 91.3（BerkeleyParserを上回る）、半教師ありでF1 92.7。Recurrent Neural Network Grammar [8]（93.3）を除くすべての既存モデルを上回る。ビームサイズ21、$\alpha=0.3$、最大出力長は入力長＋300。
- FLOPsの見積もりは、訓練時間×GPU数×各GPUの持続的単精度浮動小数点能力（K80: 2.8、K40: 3.7、M40: 6.0、P100: 9.5 TFLOPS）。

## 確認メモ

- Table 3は、arXiv HTMLのテキスト抽出では行ラベル (A)〜(D) と数値列の対応が崩れて読めたため、ダウンロードした paper.pdf の Table 3 と突き合わせて確定した。PDFとHTMLの数値は一致する。(A)行の $d_{k}$/$d_{v}$ は、h=1で512/512、h=4で128/128、h=16で32/32、h=32で16/16（$d_{\text{model}}/h$ に一致）。(C)行の $d_{\text{model}}$=256では $d_{k}$/$d_{v}$=32/32、$d_{\text{model}}$=1024では128/128。(D)行は前半2行が $P_{drop}$=0.0/0.2、後半2行が $\epsilon_{ls}$=0.0/0.2。bigは $d_{k}$/$d_{v}$=64（ベースモデルと同一、記載なし）、$\epsilon_{ls}$=0.1（同上）。
- 英仏BLEUの不一致（原文のまま）：AbstractとTable 2ではビッグモデルの英仏BLEUは41.8だが、§6.1の本文では「41.0」と述べられている。原論文自体の表記ゆれであり、どちらも改変せず転記した。
- Table 2のTransformer行のTraining Cost（EN-FR）欄は、HTML版・PDF版ともに空欄である（$2.3\cdot 10^{19}$ はEN-DE欄に記載）。そのまま空欄とした。
- Table 4の "Vinyals & Kaiser el al. (2014)" は "et al." の誤植と思われるが、HTML版・PDF版の両方で "el al." と記載されているため、原文のまま転記した。
- §6.3の "BerkleyParser corpora" は原文のまま（"BerkeleyParser" ではなく "BerkleyParser" と記載されている）。
