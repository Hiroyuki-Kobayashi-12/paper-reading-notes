# 1 はじめに（Introduction）

## 原文（English）

Self-attention-based architectures, in particular Transformers (Vaswani et al., 2017), have become the model of choice in natural language processing (NLP). The dominant approach is to pre-train on a large text corpus and then fine-tune on a smaller task-specific dataset (Devlin et al., 2019). Thanks to Transformers' computational efficiency and scalability, it has become possible to train models of unprecedented size, with over 100B parameters (Brown et al., 2020; Lepikhin et al., 2020). With the models and datasets growing, there is still no sign of saturating performance.

In computer vision, however, convolutional architectures remain dominant (LeCun et al., 1989; Krizhevsky et al., 2012; He et al., 2016). Inspired by NLP successes, multiple works try combining CNN-like architectures with self-attention (Wang et al., 2018; Carion et al., 2020), some replacing the convolutions entirely (Ramachandran et al., 2019; Wang et al., 2020a). The latter models, while theoretically efficient, have not yet been scaled effectively on modern hardware accelerators due to the use of specialized attention patterns. Therefore, in large-scale image recognition, classic ResNet-like architectures are still state of the art (Mahajan et al., 2018; Xie et al., 2020; Kolesnikov et al., 2020).

Inspired by the Transformer scaling successes in NLP, we experiment with applying a standard Transformer directly to images, with the fewest possible modifications. To do so, we split an image into patches and provide the sequence of linear embeddings of these patches as an input to a Transformer. Image patches are treated the same way as tokens (words) in an NLP application. We train the model on image classification in supervised fashion.

When trained on mid-sized datasets such as ImageNet without strong regularization, these models yield modest accuracies of a few percentage points below ResNets of comparable size. This seemingly discouraging outcome may be expected: Transformers lack some of the inductive biases inherent to CNNs, such as translation equivariance and locality, and therefore do not generalize well when trained on insufficient amounts of data. However, the picture changes if the models are trained on larger datasets (14M-300M images). We find that large scale training trumps inductive bias. Our Vision Transformer (ViT) attains excellent results when pre-trained at sufficient scale and transferred to tasks with fewer datapoints. When pre-trained on the public ImageNet-21k dataset or the in-house JFT-300M dataset, ViT approaches or beats state of the art on multiple image recognition benchmarks. In particular, the best model reaches the accuracy of $88.55\%$ on ImageNet, $90.72\%$ on ImageNet-ReaL, $94.55\%$ on CIFAR-100, and $77.63\%$ on the VTAB suite of 19 tasks.

## 直訳

自己注意に基づくアーキテクチャ、とりわけTransformer（Vaswani et al., 2017）は、自然言語処理（NLP）における第一の選択肢となるモデルとなった。支配的なアプローチは、大規模なテキストコーパスで事前学習し、その後より小さいタスク固有のデータセットでファインチューニングすることである（Devlin et al., 2019）。Transformerの計算効率とスケーラビリティのおかげで、100Bを超えるパラメータを持つ、前例のない大きさのモデルを学習することが可能になった（Brown et al., 2020; Lepikhin et al., 2020）。モデルとデータセットが成長するにつれ、性能が飽和する兆しは依然として見られない。

しかしコンピュータビジョンでは、畳み込みアーキテクチャが依然として支配的である（LeCun et al., 1989; Krizhevsky et al., 2012; He et al., 2016）。NLPの成功に触発され、複数の研究がCNNのようなアーキテクチャと自己注意を組み合わせようとしており（Wang et al., 2018; Carion et al., 2020）、中には畳み込みを完全に置き換えるものもある（Ramachandran et al., 2019; Wang et al., 2020a）。後者のモデルは、理論的には効率的であるものの、特殊な注意パターンを用いるため、現代のハードウェアアクセラレータ上で効果的にスケールさせることがまだできていない。したがって、大規模画像認識においては、古典的なResNetのようなアーキテクチャが依然として最先端である（Mahajan et al., 2018; Xie et al., 2020; Kolesnikov et al., 2020）。

NLPにおけるTransformerのスケーリングの成功に触発され、私たちは、可能な限り最小限の変更で、標準的なTransformerを画像に直接適用する実験を行う。そのために、画像をパッチに分割し、これらのパッチの線形埋め込みの系列をTransformerへの入力として与える。画像パッチは、NLPアプリケーションにおけるトークン（単語）と同じように扱われる。私たちはモデルを教師ありの方式で画像分類について学習させる。

強い正則化なしにImageNetのような中規模データセットで学習された場合、これらのモデルは、同程度の大きさのResNetより数パーセントポイント低い、控えめな精度しか得られない。この一見落胆させる結果は予想されうるものである。すなわち、Transformerは、平行移動同変性や局所性といった、CNNに内在する帰納バイアスの一部を欠いており、そのため不十分な量のデータで学習された場合にはうまく汎化しない。しかし、モデルがより大きなデータセット（14M〜300M枚の画像）で学習されれば、状況は変わる。私たちは、大規模学習が帰納バイアスに勝ることを見出した。私たちのVision Transformer（ViT）は、十分なスケールで事前学習され、より少ないデータ点のタスクへ転移されたときに、優れた結果を達成する。公開されているImageNet-21kデータセット、または社内のJFT-300Mデータセットで事前学習された場合、ViTは複数の画像認識ベンチマークにおいて最先端に近づくか、それを上回る。特に、最良のモデルは、ImageNetで $88.55\%$、ImageNet-ReaLで $90.72\%$、CIFAR-100で $94.55\%$、そして19タスクからなるVTABスイートで $77.63\%$ の精度に到達する。

## 章まとめ

- NLPではTransformerが第一の選択肢となり、「大規模コーパスで事前学習→小規模タスクでファインチューニング」が支配的アプローチである。100B超パラメータでも性能飽和の兆しはない。
- 一方ビジョンではCNNが支配的で、自己注意との組み合わせや畳み込みの完全置き換えも試みられたが、特殊な注意パターンのためハードウェアアクセラレータ上で効果的にスケールできず、大規模画像認識ではResNet系が依然として最先端だった。
- 本論文のアイデアは、最小限の変更で標準Transformerを画像に直接適用すること。画像をパッチに分割し、その線形埋め込み系列を入力とし、パッチをNLPのトークン（単語）と同様に扱い、教師あり画像分類で学習する。
- 中規模データ（ImageNetなど）・強い正則化なしでは、同規模ResNetより数ポイント低い控えめな精度にとどまる。理由は、平行移動同変性・局所性といったCNN固有の帰納バイアスを欠くためである。
- しかし14M〜300M枚の大規模データで学習すると状況が変わり、「大規模学習が帰納バイアスに勝る」。
- ImageNet-21kまたはJFT-300Mで事前学習したViTは複数ベンチマークで最先端に近づく／上回り、最良モデルはImageNet $88.55\%$、ImageNet-ReaL $90.72\%$、CIFAR-100 $94.55\%$、VTAB（19タスク）$77.63\%$ を達成する。
