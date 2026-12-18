# 4 Experiments（実験）

## 原文（English）

We evaluate the representation learning capabilities of ResNet, Vision Transformer (ViT), and the hybrid. To understand the data requirements of each model, we pre-train on datasets of varying size and evaluate many benchmark tasks. When considering the computational cost of pre-training the model, ViT performs very favourably, attaining state of the art on most recognition benchmarks at a lower pre-training cost. Lastly, we perform a small experiment using self-supervision, and show that self-supervised ViT holds promise for the future.

### 4.1 Setup

**Datasets.** To explore model scalability, we use the ILSVRC-2012 ImageNet dataset with 1k classes and 1.3M images (we refer to it as ImageNet in what follows), its superset ImageNet-21k with 21k classes and 14M images (Deng et al., 2009), and JFT (Sun et al., 2017) with 18k classes and 303M high-resolution images. We de-duplicate the pre-training datasets w.r.t. the test sets of the downstream tasks following Kolesnikov et al. (2020). We transfer the models trained on these dataset to several benchmark tasks: ImageNet on the original validation labels and the cleaned-up ReaL labels (Beyer et al., 2020), CIFAR-10/100 (Krizhevsky, 2009), Oxford-IIIT Pets (Parkhi et al., 2012), and Oxford Flowers-102 (Nilsback & Zisserman, 2008). For these datasets, pre-processing follows Kolesnikov et al. (2020). We also evaluate on the 19-task VTAB classification suite (Zhai et al., 2019b). VTAB evaluates low-data transfer to diverse tasks, using 1 000 training examples per task. The tasks are divided into three groups: Natural – tasks like the above, Pets, CIFAR, etc. Specialized – medical and satellite imagery, and Structured – tasks that require geometric understanding like localization.

**Model Variants.** We base ViT configurations on those used for BERT (Devlin et al., 2019), as summarized in Table 1. The “Base” and “Large” models are directly adopted from BERT and we add the larger “Huge” model. In what follows we use brief notation to indicate the model size and the input patch size: for instance, ViT-L/16 means the “Large” variant with $16\times 16$ input patch size. Note that the Transformer’s sequence length is inversely proportional to the square of the patch size, thus models with smaller patch size are computationally more expensive. For the baseline CNNs, we use ResNet (He et al., 2016), but replace the Batch Normalization layers (Ioffe & Szegedy, 2015) with Group Normalization (Wu & He, 2018), and used standardized convolutions (Qiao et al., 2019). These modifications improve transfer (Kolesnikov et al., 2020), and we denote the modified model “ResNet (BiT)”. For the hybrids, we feed the intermediate feature maps into ViT with patch size of one “pixel”. To experiment with different sequence lengths, we either (i) take the output of stage 4 of a regular ResNet50 or (ii) remove stage 4, place the same number of layers in stage 3 (keeping the total number of layers), and take the output of this extended stage 3. Option (ii) results in a 4x longer sequence length, and a more expensive ViT model.

| Model | Layers | Hidden size $D$ | MLP size | Heads | Params |
|---|---|---|---|---|---|
| ViT-Base | 12 | 768 | 3072 | 12 | 86M |
| ViT-Large | 24 | 1024 | 4096 | 16 | 307M |
| ViT-Huge | 32 | 1280 | 5120 | 16 | 632M |

**Table 1: Details of Vision Transformer model variants.**

**Training & Fine-tuning.** We train all models, including ResNets, using Adam (Kingma & Ba, 2015) with $\beta_{1}=0.9$, $\beta_{2}=0.999$, a batch size of 4096 and apply a high weight decay of $0.1$, which we found to be useful for transfer of all models (Appendix D.1 shows that, in contrast to common practices, Adam works slightly better than SGD for ResNets in our setting). We use a linear learning rate warmup and decay, see Appendix B.1 for details. For fine-tuning we use SGD with momentum, batch size 512, for all models, see Appendix B.1.1. For ImageNet results in Table 2, we fine-tuned at higher resolution: $512$ for ViT-L/16 and $518$ for ViT-H/14, and also used Polyak & Juditsky (1992) averaging with a factor of $0.9999$ (Ramachandran et al., 2019; Wang et al., 2020b).

**Metrics.** We report results on downstream datasets either through few-shot or fine-tuning accuracy. Fine-tuning accuracies capture the performance of each model after fine-tuning it on the respective dataset. Few-shot accuracies are obtained by solving a regularized least-squares regression problem that maps the (frozen) representation of a subset of training images to $\{-1,1\}^{K}$ target vectors. This formulation allows us to recover the exact solution in closed form. Though we mainly focus on fine-tuning performance, we sometimes use linear few-shot accuracies for fast on-the-fly evaluation where fine-tuning would be too costly.

### 4.2 Comparison to State of the Art

We first compare our largest models – ViT-H/14 and ViT-L/16 – to state-of-the-art CNNs from the literature. The first comparison point is Big Transfer (BiT) (Kolesnikov et al., 2020), which performs supervised transfer learning with large ResNets. The second is Noisy Student (Xie et al., 2020), which is a large EfficientNet trained using semi-supervised learning on ImageNet and JFT-300M with the labels removed. Currently, Noisy Student is the state of the art on ImageNet and BiT-L on the other datasets reported here. All models were trained on TPUv3 hardware, and we report the number of TPUv3-core-days taken to pre-train each of them, that is, the number of TPU v3 cores (2 per chip) used for training multiplied by the training time in days.

|  | Ours-JFT (ViT-H/14) | Ours-JFT (ViT-L/16) | Ours-I21k (ViT-L/16) | BiT-L (ResNet152x4) | Noisy Student (EfficientNet-L2) |
|---|---|---|---|---|---|
| ImageNet | **88.55** ±0.04 | 87.76 ±0.03 | 85.30 ±0.02 | 87.54 ±0.02 | 88.4/88.5* |
| ImageNet ReaL | **90.72** ±0.05 | 90.54 ±0.03 | 88.62 ±0.05 | 90.54 | 90.55 |
| CIFAR-10 | **99.50** ±0.06 | 99.42 ±0.03 | 99.15 ±0.03 | 99.37 ±0.06 | – |
| CIFAR-100 | **94.55** ±0.04 | 93.90 ±0.05 | 93.25 ±0.05 | 93.51 ±0.08 | – |
| Oxford-IIIT Pets | **97.56** ±0.03 | 97.32 ±0.11 | 94.67 ±0.15 | 96.62 ±0.23 | – |
| Oxford Flowers-102 | 99.68 ±0.02 | **99.74** ±0.00 | 99.61 ±0.02 | 99.63 ±0.03 | – |
| VTAB (19 tasks) | **77.63** ±0.23 | 76.28 ±0.46 | 72.72 ±0.21 | 76.29 ±1.70 | – |
| TPUv3-core-days | 2.5k | 0.68k | 0.23k | 9.9k | 12.3k |

**Table 2: Comparison with state of the art on popular image classification benchmarks. We report mean and standard deviation of the accuracies, averaged over three fine-tuning runs. Vision Transformer models pre-trained on the JFT-300M dataset outperform ResNet-based baselines on all datasets, while taking substantially less computational resources to pre-train. ViT pre-trained on the smaller public ImageNet-21k dataset performs well too. ∗Slightly improved $88.5\%$ result reported in Touvron et al. (2020).**

**Figure 2: Breakdown of VTAB performance in Natural, Specialized, and Structured task groups.**

![Figure 2 切り抜き](../images/fig2.png)

Table 2 shows the results. The smaller ViT-L/16 model pre-trained on JFT-300M outperforms BiT-L (which is pre-trained on the same dataset) on all tasks, while requiring substantially less computational resources to train. The larger model, ViT-H/14, further improves the performance, especially on the more challenging datasets – ImageNet, CIFAR-100, and the VTAB suite. Interestingly, this model still took substantially less compute to pre-train than prior state of the art. However, we note that pre-training efficiency may be affected not only by the architecture choice, but also other parameters, such as training schedule, optimizer, weight decay, etc. We provide a controlled study of performance vs. compute for different architectures in Section 4.4. Finally, the ViT-L/16 model pre-trained on the public ImageNet-21k dataset performs well on most datasets too, while taking fewer resources to pre-train: it could be trained using a standard cloud TPUv3 with 8 cores in approximately 30 days.

Figure 2 decomposes the VTAB tasks into their respective groups, and compares to previous SOTA methods on this benchmark: BiT, VIVI – a ResNet co-trained on ImageNet and Youtube (Tschannen et al., 2020), and S4L – supervised plus semi-supervised learning on ImageNet (Zhai et al., 2019a). ViT-H/14 outperforms BiT-R152x4, and other methods, on the Natural and Structured tasks. On the Specialized the performance of the top two models is similar.

### 4.3 Pre-training Data Requirements

**Figure 3: Transfer to ImageNet. While large ViT models perform worse than BiT ResNets (shaded area) when pre-trained on small datasets, they shine when pre-trained on larger datasets. Similarly, larger ViT variants overtake smaller ones as the dataset grows.**

![Figure 3 切り抜き](../images/fig3.png)

**Figure 4: Linear few-shot evaluation on ImageNet versus pre-training size. ResNets perform better with smaller pre-training datasets but plateau sooner than ViT, which performs better with larger pre-training. ViT-b is ViT-B with all hidden dimensions halved.**

![Figure 4 切り抜き](../images/fig4.png)

The Vision Transformer performs well when pre-trained on a large JFT-300M dataset. With fewer inductive biases for vision than ResNets, how crucial is the dataset size? We perform two series of experiments. First, we pre-train ViT models on datasets of increasing size: ImageNet, ImageNet-21k, and JFT-300M. To boost the performance on the smaller datasets, we optimize three basic regularization parameters – weight decay, dropout, and label smoothing. Figure 3 shows the results after fine-tuning to ImageNet (results on other datasets are shown in Table 5)². When pre-trained on the smallest dataset, ImageNet, ViT-Large models underperform compared to ViT-Base models, despite (moderate) regularization. With ImageNet-21k pre-training, their performances are similar. Only with JFT-300M, do we see the full benefit of larger models. Figure 3 also shows the performance region spanned by BiT models of different sizes. The BiT CNNs outperform ViT on ImageNet, but with the larger datasets, ViT overtakes.

> ² Note that the ImageNet pre-trained models are also fine-tuned, but again on ImageNet. This is because the resolution increase during fine-tuning improves the performance.

Second, we train our models on random subsets of 9M, 30M, and 90M as well as the full JFT-300M dataset. We do not perform additional regularization on the smaller subsets and use the same hyper-parameters for all settings. This way, we assess the intrinsic model properties, and not the effect of regularization. We do, however, use early-stopping, and report the best validation accuracy achieved during training. To save compute, we report few-shot linear accuracy instead of full fine-tuning accuracy. Figure 4 contains the results. Vision Transformers overfit more than ResNets with comparable computational cost on smaller datasets. For example, ViT-B/32 is slightly faster than ResNet50; it performs much worse on the 9M subset, but better on 90M+ subsets. The same is true for ResNet152x2 and ViT-L/16. This result reinforces the intuition that the convolutional inductive bias is useful for smaller datasets, but for larger ones, learning the relevant patterns directly from data is sufficient, even beneficial. Overall, the few-shot results on ImageNet (Figure 4), as well as the low-data results on VTAB (Table 2) seem promising for very low-data transfer. Further analysis of few-shot properties of ViT is an exciting direction of future work.

**Figure 5: Performance versus pre-training compute for different architectures: Vision Transformers, ResNets, and hybrids. Vision Transformers generally outperform ResNets with the same computational budget. Hybrids improve upon pure Transformers for smaller model sizes, but the gap vanishes for larger models.**

![Figure 5 切り抜き](../images/fig5.png)

### 4.4 Scaling Study

We perform a controlled scaling study of different models by evaluating transfer performance from JFT-300M. In this setting data size does not bottleneck the models’ performances, and we assess performance versus pre-training cost of each model. The model set includes: 7 ResNets, R50x1, R50x2 R101x1, R152x1, R152x2, pre-trained for 7 epochs, plus R152x2 and R200x3 pre-trained for 14 epochs; 6 Vision Transformers, ViT-B/32, B/16, L/32, L/16, pre-trained for 7 epochs, plus L/16 and H/14 pre-trained for 14 epochs; and 5 hybrids, R50+ViT-B/32, B/16, L/32, L/16 pre-trained for 7 epochs, plus R50+ViT-L/16 pre-trained for 14 epochs (for hybrids, the number at the end of the model name stands not for the patch size, but for the total downsampling ratio in the ResNet backbone). Figure 5 contains the transfer performance versus total pre-training compute (see Appendix D.5 for details on computational costs). Detailed results per model are provided in Table 6 in the Appendix. A few patterns can be observed. First, Vision Transformers dominate ResNets on the performance/compute trade-off. ViT uses approximately $2-4\times$ less compute to attain the same performance (average over 5 datasets). Second, hybrids slightly outperform ViT at small computational budgets, but the difference vanishes for larger models. This result is somewhat surprising, since one might expect convolutional local feature processing to assist ViT at any size. Third, Vision Transformers appear not to saturate within the range tried, motivating future scaling efforts.

### 4.5 Inspecting Vision Transformer

**Figure 6: Representative examples of attention from the output token to the input space. See Appendix D.7 for details.**

![Figure 6 切り抜き](../images/fig6.png)

To begin to understand how the Vision Transformer processes image data, we analyze its internal representations. The first layer of the Vision Transformer linearly projects the flattened patches into a lower-dimensional space (Eq. 1). Figure 7 (left) shows the top principal components of the the learned embedding filters. The components resemble plausible basis functions for a low-dimensional representation of the fine structure within each patch. After the projection, a learned position embedding is added to the patch representations. Figure 7 (center) shows that the model learns to encode distance within the image in the similarity of position embeddings, i.e. closer patches tend to have more similar position embeddings. Further, the row-column structure appears; patches in the same row/column have similar embeddings. Finally, a sinusoidal structure is sometimes apparent for larger grids (Appendix D). That the position embeddings learn to represent 2D image topology explains why hand-crafted 2D-aware embedding variants do not yield improvements (Appendix D.4).

**Figure 7: Left: Filters of the initial linear embedding of RGB values of ViT-L/32. Center: Similarity of position embeddings of ViT-L/32. Tiles show the cosine similarity between the position embedding of the patch with the indicated row and column and the position embeddings of all other patches. Right: Size of attended area by head and network depth. Each dot shows the mean attention distance across images for one of 16 heads at one layer. See Appendix D.7 for details.**

![Figure 7 切り抜き](../images/fig7.png)

Self-attention allows ViT to integrate information across the entire image even in the lowest layers. We investigate to what degree the network makes use of this capability. Specifically, we compute the average distance in image space across which information is integrated, based on the attention weights (Figure 7, right). This “attention distance” is analogous to receptive field size in CNNs. We find that some heads attend to most of the image already in the lowest layers, showing that the ability to integrate information globally is indeed used by the model. Other attention heads have consistently small attention distances in the low layers. This highly localized attention is less pronounced in hybrid models that apply a ResNet before the Transformer (Figure 7, right), suggesting that it may serve a similar function as early convolutional layers in CNNs. Further, the attention distance increases with network depth. Globally, we find that the model attends to image regions that are semantically relevant for classification (Figure 6).

### 4.6 Self-supervision

Transformers show impressive performance on NLP tasks. However, much of their success stems not only from their excellent scalability but also from large scale self-supervised pre-training (Devlin et al., 2019; Radford et al., 2018). We also perform a preliminary exploration on masked patch prediction for self-supervision, mimicking the masked language modeling task used in BERT. With self-supervised pre-training, our smaller ViT-B/16 model achieves 79.9% accuracy on ImageNet, a significant improvement of 2% to training from scratch, but still 4% behind supervised pre-training. Appendix B.1.2 contains further details. We leave exploration of contrastive pre-training (Chen et al., 2020b; He et al., 2020; Bachman et al., 2019; Hénaff et al., 2020) to future work.

## 直訳

ResNet、Vision Transformer（ViT）、およびハイブリッドの表現学習能力を評価する。各モデルのデータ要件を理解するため、大きさの異なるデータセットで事前学習し、多くのベンチマークタスクで評価する。モデルの事前学習の計算コストを考慮すると、ViTは非常に好ましい性能を示し、より低い事前学習コストでほとんどの認識ベンチマークにおいて最先端（state of the art）に到達する。最後に、自己教師あり学習を用いた小規模な実験を行い、自己教師ありViTが将来に向けて有望であることを示す。

### 4.1 設定（Setup）

**データセット。** モデルのスケーラビリティを探るため、1kクラス・1.3M枚の画像を持つILSVRC-2012 ImageNetデータセット（以下ではImageNetと呼ぶ）、その上位集合（superset）である21kクラス・14M枚の画像を持つImageNet-21k（Deng et al., 2009）、および18kクラス・303M枚の高解像度画像を持つJFT（Sun et al., 2017）を用いる。Kolesnikov et al. (2020)に従い、下流タスクのテストセットに関して事前学習データセットの重複を除去する。これらのデータセットで学習したモデルを、いくつかのベンチマークタスクへ転移する：元の検証ラベルと、クリーンアップされたReaLラベル（Beyer et al., 2020）の両方におけるImageNet、CIFAR-10/100（Krizhevsky, 2009）、Oxford-IIIT Pets（Parkhi et al., 2012）、およびOxford Flowers-102（Nilsback & Zisserman, 2008）である。これらのデータセットについては、前処理はKolesnikov et al. (2020)に従う。19タスクのVTAB分類スイート（Zhai et al., 2019b）でも評価する。VTABは、タスクごとに1,000個の学習例を用いて、多様なタスクへの低データ転移を評価する。タスクは3つのグループに分けられる：Natural（上記のようなタスク、Pets、CIFARなど）、Specialized（医療画像と衛星画像）、Structured（位置特定のような幾何学的理解を要するタスク）である。

**モデルバリアント。** ViTの設定はBERT（Devlin et al., 2019）で用いられたものに基づき、Table 1に要約する。「Base」と「Large」モデルはBERTから直接採用し、より大きな「Huge」モデルを追加する。以下では、モデルサイズと入力パッチサイズを示す簡略表記を用いる：例えばViT-L/16は、$16\times 16$の入力パッチサイズを持つ「Large」バリアントを意味する。Transformerの系列長はパッチサイズの2乗に反比例することに注意されたい。したがって、パッチサイズが小さいモデルほど計算コストが高い。ベースラインCNNにはResNet（He et al., 2016）を用いるが、Batch Normalization層（Ioffe & Szegedy, 2015）をGroup Normalization（Wu & He, 2018）に置き換え、標準化畳み込み（standardized convolutions、Qiao et al., 2019）を用いた。これらの変更は転移を改善し（Kolesnikov et al., 2020）、変更後のモデルを「ResNet (BiT)」と表記する。ハイブリッドについては、中間特徴マップを、パッチサイズが1「ピクセル」のViTへ入力する。異なる系列長で実験するため、(i) 通常のResNet50のstage 4の出力を取るか、(ii) stage 4を取り除き、同じ数の層をstage 3に配置し（層の総数は保つ）、この拡張されたstage 3の出力を取るかのいずれかを行う。選択肢(ii)は4倍長い系列長をもたらし、より高コストなViTモデルになる。

**表1：Vision Transformerのモデルバリアントの詳細。**（数値は原文の表を参照：ViT-Baseは12層・隠れ次元768・MLP 3072・12ヘッド・86Mパラメータ、ViT-Largeは24層・1024・4096・16ヘッド・307M、ViT-Hugeは32層・1280・5120・16ヘッド・632M）

![Table 1 切り抜き](../images/table1.png)

**学習とファインチューニング。** ResNetを含むすべてのモデルを、$\beta_{1}=0.9$、$\beta_{2}=0.999$のAdam（Kingma & Ba, 2015）、バッチサイズ4096で学習し、高いweight decay $0.1$を適用する。これはすべてのモデルの転移に有用であることを見いだした（Appendix D.1は、一般的な慣行とは対照的に、我々の設定ではAdamがResNetに対してSGDよりわずかに優れていることを示す）。線形の学習率ウォームアップと減衰を用いる。詳細はAppendix B.1を参照。ファインチューニングには、すべてのモデルについて、モーメンタム付きSGD、バッチサイズ512を用いる。Appendix B.1.1を参照。Table 2のImageNetの結果については、より高い解像度でファインチューニングした：ViT-L/16は$512$、ViT-H/14は$518$であり、係数$0.9999$のPolyak & Juditsky (1992)平均化も用いた（Ramachandran et al., 2019; Wang et al., 2020b）。

**指標。** 下流データセットの結果は、few-shot精度またはファインチューニング精度のいずれかで報告する。ファインチューニング精度は、それぞれのデータセットでファインチューニングした後の各モデルの性能を捉える。few-shot精度は、学習画像の部分集合の（凍結された）表現を$\{-1,1\}^{K}$のターゲットベクトルへ写像する、正則化最小二乗回帰問題を解くことで得られる。この定式化により、厳密解を閉形式で復元できる。主にファインチューニング性能に焦点を当てるが、ファインチューニングが高コストすぎる場合の高速なオンザフライ評価には、ときに線形few-shot精度を用いる。

### 4.2 最先端手法との比較

まず、我々の最大のモデル（ViT-H/14とViT-L/16）を、文献中の最先端CNNと比較する。最初の比較対象はBig Transfer（BiT）（Kolesnikov et al., 2020）であり、大きなResNetで教師あり転移学習を行う。2つ目はNoisy Student（Xie et al., 2020）であり、ラベルを取り除いたImageNetとJFT-300M上で半教師あり学習を用いて学習された大きなEfficientNetである。現在、Noisy StudentがImageNetにおける最先端であり、BiT-Lがここで報告する他のデータセットにおける最先端である。すべてのモデルはTPUv3ハードウェアで学習され、各モデルの事前学習にかかったTPUv3-core-daysの数を報告する。すなわち、学習に用いたTPU v3コア数（チップあたり2個）に学習時間（日数）を掛けたものである。

**表2：人気のある画像分類ベンチマークにおける最先端手法との比較。精度の平均と標準偏差を、3回のファインチューニング実行で平均して報告する。JFT-300Mデータセットで事前学習されたVision Transformerモデルは、事前学習に実質的により少ない計算リソースしか要しない一方で、すべてのデータセットでResNetベースのベースラインを上回る。より小さい公開データセットImageNet-21kで事前学習されたViTも良い性能を示す。∗Touvron et al. (2020)で報告された、わずかに改善された$88.5\%$の結果。**（数値は原文の表を参照：JFT事前学習ViT-H/14はImageNet 88.55±0.04、ImageNet ReaL 90.72±0.05、CIFAR-10 99.50±0.06、CIFAR-100 94.55±0.04、Oxford-IIIT Pets 97.56±0.03、Oxford Flowers-102 99.68±0.02、VTAB 77.63±0.23、2.5k TPUv3-core-days。JFT事前学習ViT-L/16はImageNet 87.76±0.03、VTAB 76.28±0.46、0.68k。ImageNet-21k事前学習ViT-L/16はImageNet 85.30±0.02、VTAB 72.72±0.21、0.23k。BiT-L（ResNet152x4）はImageNet 87.54±0.02、VTAB 76.29±1.70、9.9k。Noisy Student（EfficientNet-L2）はImageNet 88.4/88.5*、ImageNet ReaL 90.55、12.3k）

![Table 2 切り抜き](../images/table2.png)

**図2：Natural、Specialized、StructuredのタスクグループにおけるVTAB性能の内訳。**

![Figure 2 切り抜き](../images/fig2.png)

Table 2が結果を示す。JFT-300Mで事前学習されたより小さいViT-L/16モデルは、（同じデータセットで事前学習された）BiT-Lをすべてのタスクで上回り、一方で学習には実質的により少ない計算リソースしか要しない。より大きなモデルViT-H/14は性能をさらに改善し、特により困難なデータセット（ImageNet、CIFAR-100、VTABスイート）でそうである。興味深いことに、このモデルでさえ、従来の最先端手法より実質的に少ない計算量で事前学習できた。しかし、事前学習の効率はアーキテクチャの選択だけでなく、学習スケジュール、オプティマイザ、weight decayなど他のパラメータにも影響され得ることに注意する。異なるアーキテクチャについての性能対計算量の統制された研究をSection 4.4で提供する。最後に、公開データセットImageNet-21kで事前学習されたViT-L/16モデルも、事前学習により少ないリソースしか要しない一方で、ほとんどのデータセットで良い性能を示す：8コアの標準的なクラウドTPUv3を用いて約30日で学習できる。

Figure 2はVTABタスクをそれぞれのグループに分解し、このベンチマークにおける従来のSOTA手法と比較する：BiT、VIVI（ImageNetとYoutubeで共学習されたResNet、Tschannen et al., 2020）、S4L（ImageNetにおける教師あり＋半教師あり学習、Zhai et al., 2019a）である。ViT-H/14はNaturalタスクとStructuredタスクでBiT-R152x4および他の手法を上回る。Specializedでは、上位2モデルの性能は同程度である。

### 4.3 事前学習データ要件

**図3：ImageNetへの転移。大きなViTモデルは小さいデータセットで事前学習されるとBiT ResNet（網掛け領域）より劣るが、より大きなデータセットで事前学習されると輝きを放つ。同様に、より大きなViTバリアントは、データセットが大きくなるにつれてより小さいものを追い越す。**

![Figure 3 切り抜き](../images/fig3.png)

**図4：事前学習サイズに対するImageNetにおける線形few-shot評価。ResNetはより小さい事前学習データセットでより良い性能を示すが、ViTより早く頭打ちになる。ViTはより大きな事前学習でより良い性能を示す。ViT-bは、すべての隠れ次元を半分にしたViT-Bである。**

![Figure 4 切り抜き](../images/fig4.png)

Vision Transformerは、大きなJFT-300Mデータセットで事前学習されると良い性能を示す。ResNetより視覚に対する帰納バイアスが少ない中で、データセットサイズはどれほど決定的なのか？我々は2系列の実験を行う。第一に、大きさが増していくデータセット（ImageNet、ImageNet-21k、JFT-300M）でViTモデルを事前学習する。より小さいデータセットでの性能を高めるため、3つの基本的な正則化パラメータ（weight decay、dropout、label smoothing）を最適化する。Figure 3はImageNetへファインチューニングした後の結果を示す（他のデータセットの結果はTable 5に示す）²。最も小さいデータセットImageNetで事前学習されると、ViT-Largeモデルは、（適度な）正則化にもかかわらず、ViT-Baseモデルと比較して劣る。ImageNet-21k事前学習では、それらの性能は同程度である。JFT-300Mでのみ、より大きなモデルの完全な恩恵が見られる。Figure 3は、異なるサイズのBiTモデルが張る性能領域も示す。BiT CNNはImageNetでViTを上回るが、より大きなデータセットではViTが追い越す。

> ² ImageNetで事前学習されたモデルもファインチューニングされるが、再びImageNetに対してであることに注意されたい。これは、ファインチューニング中の解像度増加が性能を改善するためである。

第二に、9M、30M、90Mのランダムな部分集合と、JFT-300Mデータセット全体でモデルを学習する。より小さい部分集合には追加の正則化を行わず、すべての設定に同じハイパーパラメータを用いる。このようにして、正則化の効果ではなく、モデル固有の性質を評価する。ただし、early-stoppingは用い、学習中に達成された最良の検証精度を報告する。計算量を節約するため、完全なファインチューニング精度の代わりにfew-shot線形精度を報告する。Figure 4が結果を含む。Vision Transformerは、より小さいデータセットでは、同程度の計算コストのResNetより過学習する。例えば、ViT-B/32はResNet50よりわずかに高速である；9M部分集合でははるかに劣るが、90M以上の部分集合ではより良い。ResNet152x2とViT-L/16についても同じことが言える。この結果は、畳み込みの帰納バイアスはより小さいデータセットに有用だが、より大きなデータセットでは、関連するパターンをデータから直接学習することで十分であり、むしろ有益であるという直観を強める。全体として、ImageNetにおけるfew-shot結果（Figure 4）と、VTABにおける低データ結果（Table 2）は、非常に低データな転移に対して有望に見える。ViTのfew-shot特性のさらなる分析は、将来の研究の刺激的な方向性である。

**図5：異なるアーキテクチャ（Vision Transformer、ResNet、ハイブリッド）についての、事前学習計算量に対する性能。Vision Transformerは一般に、同じ計算予算でResNetを上回る。ハイブリッドはより小さいモデルサイズでは純粋なTransformerを改善するが、より大きなモデルではその差は消える。**

![Figure 5 切り抜き](../images/fig5.png)

### 4.4 スケーリング研究

JFT-300Mからの転移性能を評価することで、異なるモデルの統制されたスケーリング研究を行う。この設定ではデータサイズがモデルの性能のボトルネックにならず、各モデルの事前学習コストに対する性能を評価する。モデル集合には以下が含まれる：7個のResNet（7エポック事前学習されたR50x1、R50x2、R101x1、R152x1、R152x2に加え、14エポック事前学習されたR152x2とR200x3）；6個のVision Transformer（7エポック事前学習されたViT-B/32、B/16、L/32、L/16に加え、14エポック事前学習されたL/16とH/14）；および5個のハイブリッド（7エポック事前学習されたR50+ViT-B/32、B/16、L/32、L/16に加え、14エポック事前学習されたR50+ViT-L/16。ハイブリッドについては、モデル名末尾の数字はパッチサイズではなく、ResNetバックボーンにおける総ダウンサンプリング比率を表す）。Figure 5は、総事前学習計算量に対する転移性能を含む（計算コストの詳細はAppendix D.5を参照）。モデルごとの詳細な結果はAppendixのTable 6に提供される。いくつかのパターンが観察できる。第一に、Vision Transformerは性能／計算量のトレードオフにおいてResNetを支配する。ViTは同じ性能に到達するのに約$2-4\times$少ない計算量を用いる（5データセット平均）。第二に、ハイブリッドは小さい計算予算ではViTをわずかに上回るが、より大きなモデルではその差は消える。これはやや驚くべき結果である。なぜなら、畳み込みによる局所特徴処理があらゆるサイズでViTを助けると予想するかもしれないからである。第三に、Vision Transformerは試した範囲内では飽和していないように見え、将来のスケーリングの取り組みを動機づける。

### 4.5 Vision Transformerの検査

**図6：出力トークンから入力空間への注意（attention）の代表例。詳細はAppendix D.7を参照。**

![Figure 6 切り抜き](../images/fig6.png)

Vision Transformerが画像データをどのように処理するかを理解し始めるため、その内部表現を分析する。Vision Transformerの最初の層は、平坦化されたパッチをより低次元の空間へ線形射影する（式1）。Figure 7（左）は、学習された埋め込みフィルタの上位主成分を示す。これらの成分は、各パッチ内の微細構造の低次元表現のための、もっともらしい基底関数に似ている。射影の後、学習された位置埋め込みがパッチ表現に加えられる。Figure 7（中央）は、モデルが位置埋め込みの類似度の中に画像内の距離を符号化することを学習することを示す。すなわち、より近いパッチほどより類似した位置埋め込みを持つ傾向がある。さらに、行・列構造が現れる；同じ行／列のパッチは類似した埋め込みを持つ。最後に、より大きなグリッドでは、ときに正弦波構造が明らかになる（Appendix D）。位置埋め込みが2D画像トポロジーを表現することを学習することが、手作りの2D対応埋め込みバリアントが改善をもたらさない理由を説明する（Appendix D.4）。

**図7：左：ViT-L/32のRGB値の初期線形埋め込みのフィルタ。中央：ViT-L/32の位置埋め込みの類似度。タイルは、示された行と列のパッチの位置埋め込みと、他のすべてのパッチの位置埋め込みとの間のコサイン類似度を示す。右：ヘッドとネットワーク深さごとの、注意を向けた領域の大きさ。各点は、1つの層における16ヘッドのうち1つについて、画像全体で平均した注意距離を示す。詳細はAppendix D.7を参照。**

![Figure 7 切り抜き](../images/fig7.png)

自己注意（self-attention）により、ViTは最も低い層においてさえ画像全体にわたって情報を統合できる。ネットワークがこの能力をどの程度利用しているかを調べる。具体的には、注意重みに基づいて、情報が統合される画像空間における平均距離を計算する（Figure 7、右）。この「注意距離（attention distance）」は、CNNにおける受容野サイズに類似している。いくつかのヘッドは最も低い層ですでに画像の大部分に注意を向けており、情報を大域的に統合する能力が実際にモデルに使われていることを示すことを見いだす。他の注意ヘッドは、低い層では一貫して小さい注意距離を持つ。この高度に局所化された注意は、Transformerの前にResNetを適用するハイブリッドモデルではあまり顕著ではなく（Figure 7、右）、CNNにおける初期の畳み込み層と同様の機能を果たしている可能性を示唆する。さらに、注意距離はネットワーク深さとともに増加する。大域的には、モデルが分類にとって意味的に関連する画像領域に注意を向けることを見いだす（Figure 6）。

### 4.6 自己教師あり学習

TransformerはNLPタスクで印象的な性能を示す。しかし、その成功の多くは、優れたスケーラビリティだけでなく、大規模な自己教師あり事前学習にも由来する（Devlin et al., 2019; Radford et al., 2018）。我々も、BERTで用いられるmasked language modelingタスクを模倣し、自己教師あり学習のためのmasked patch predictionについて予備的な探索を行う。自己教師あり事前学習により、より小さいViT-B/16モデルはImageNetで79.9%の精度を達成する。これはスクラッチからの学習に対して2%の有意な改善であるが、教師あり事前学習にはまだ4%及ばない。Appendix B.1.2がさらなる詳細を含む。対照的（contrastive）事前学習の探索（Chen et al., 2020b; He et al., 2020; Bachman et al., 2019; Hénaff et al., 2020）は将来の研究に委ねる。

## 章まとめ

- §4.1 設定：事前学習はImageNet（1kクラス・1.3M枚）、ImageNet-21k（21kクラス・14M枚）、JFT（18kクラス・303M枚）。転移先はImageNet／ReaL、CIFAR-10/100、Oxford-IIIT Pets、Oxford Flowers-102、19タスクVTAB（各1,000学習例、Natural／Specialized／Structured）。
- ViTバリアント（Table 1）：Base（12層・768・86M）、Large（24層・1024・307M）、Huge（32層・1280・632M）。系列長はパッチサイズの2乗に反比例する。ベースラインはGroup Normalization＋標準化畳み込みの「ResNet (BiT)」。
- 学習は全モデルAdam（$\beta_1=0.9$、$\beta_2=0.999$、バッチ4096、weight decay 0.1）、ファインチューニングはモーメンタム付きSGD（バッチ512）。Table 2のImageNetでは高解像度（ViT-L/16は512、ViT-H/14は518）＋Polyak平均化（0.9999）。指標はファインチューニング精度と、閉形式で解ける正則化最小二乗によるfew-shot精度。
- §4.2 SOTA比較（Table 2）：JFT事前学習ViT-H/14がImageNet 88.55±0.04、VTAB 77.63±0.23などで最良、事前学習は2.5k TPUv3-core-days（BiT-L 9.9k、Noisy Student 12.3kより大幅に少ない）。ViT-L/16（JFT）も全タスクでBiT-Lを上回り0.68k。ImageNet-21k事前学習ViT-L/16も良好で0.23k（8コアTPUv3で約30日）。
- VTAB内訳（Figure 2）：ViT-H/14はNaturalとStructuredでBiT-R152x4等を上回り、Specializedでは上位2モデルが同程度。
- §4.3 データ要件：小さいデータではViT-LargeはViT-Baseに劣り、ImageNet-21kで同程度、JFT-300Mで初めて大型化の恩恵が出る。BiT CNNはImageNet事前学習ではViTを上回るが、より大きなデータではViTが追い越す（Figure 3）。JFT部分集合（9M／30M／90M／全体）でも、小データではViTが過学習しやすく、大データで逆転する（Figure 4）。畳み込みの帰納バイアスは小データで有用、大データではデータから直接学ぶ方が十分で有益。
- §4.4 スケーリング：JFT-300Mからの転移で、ViTは同じ性能に約2〜4倍少ない計算量で到達し性能／計算量トレードオフでResNetを支配する。ハイブリッドは小さい計算予算でのみわずかに優位で、大型では差が消える。試した範囲ではViTは飽和していない（Figure 5）。
- §4.5 内部表現：初期線形埋め込みフィルタはパッチ内微細構造の基底関数らしく、位置埋め込みは距離・行列構造（ときに正弦波構造）を学習する。注意距離はCNNの受容野に類似し、低層でも大域注意ヘッドと局所注意ヘッドが共存し、深さとともに増加する。モデルは分類に意味的に関連する領域へ注意を向ける（Figure 6・7）。
- §4.6 自己教師あり：masked patch predictionでViT-B/16がImageNet 79.9%（スクラッチ比+2%、教師あり事前学習には4%及ばない）。対照的事前学習は将来課題。
