# 2 関連研究（Related Work）

## 原文（English）

Transformers were proposed by Vaswani et al. (2017) for machine translation, and have since become the state of the art method in many NLP tasks. Large Transformer-based models are often pre-trained on large corpora and then fine-tuned for the task at hand: BERT (Devlin et al., 2019) uses a denoising self-supervised pre-training task, while the GPT line of work uses language modeling as its pre-training task (Radford et al., 2018; 2019; Brown et al., 2020).

Naive application of self-attention to images would require that each pixel attends to every other pixel. With quadratic cost in the number of pixels, this does not scale to realistic input sizes. Thus, to apply Transformers in the context of image processing, several approximations have been tried in the past. Parmar et al. (2018) applied the self-attention only in local neighborhoods for each query pixel instead of globally. Such local multi-head dot-product self attention blocks can completely replace convolutions (Hu et al., 2019; Ramachandran et al., 2019; Zhao et al., 2020). In a different line of work, Sparse Transformers (Child et al., 2019) employ scalable approximations to global self-attention in order to be applicable to images. An alternative way to scale attention is to apply it in blocks of varying sizes (Weissenborn et al., 2019), in the extreme case only along individual axes (Ho et al., 2019; Wang et al., 2020a). Many of these specialized attention architectures demonstrate promising results on computer vision tasks, but require complex engineering to be implemented efficiently on hardware accelerators.

Most related to ours is the model of Cordonnier et al. (2020), which extracts patches of size $2\times 2$ from the input image and applies full self-attention on top. This model is very similar to ViT, but our work goes further to demonstrate that large scale pre-training makes vanilla transformers competitive with (or even better than) state-of-the-art CNNs. Moreover, Cordonnier et al. (2020) use a small patch size of $2\times 2$ pixels, which makes the model applicable only to small-resolution images, while we handle medium-resolution images as well.

There has also been a lot of interest in combining convolutional neural networks (CNNs) with forms of self-attention, e.g. by augmenting feature maps for image classification (Bello et al., 2019) or by further processing the output of a CNN using self-attention, e.g. for object detection (Hu et al., 2018; Carion et al., 2020), video processing (Wang et al., 2018; Sun et al., 2019), image classification (Wu et al., 2020), unsupervised object discovery (Locatello et al., 2020), or unified text-vision tasks (Chen et al., 2020c; Lu et al., 2019; Li et al., 2019).

Another recent related model is image GPT (iGPT) (Chen et al., 2020a), which applies Transformers to image pixels after reducing image resolution and color space. The model is trained in an unsupervised fashion as a generative model, and the resulting representation can then be fine-tuned or probed linearly for classification performance, achieving a maximal accuracy of 72% on ImageNet.

Our work adds to the increasing collection of papers that explore image recognition at larger scales than the standard ImageNet dataset. The use of additional data sources allows to achieve state-of-the-art results on standard benchmarks (Mahajan et al., 2018; Touvron et al., 2019; Xie et al., 2020). Moreover, Sun et al. (2017) study how CNN performance scales with dataset size, and Kolesnikov et al. (2020); Djolonga et al. (2020) perform an empirical exploration of CNN transfer learning from large scale datasets such as ImageNet-21k and JFT-300M. We focus on these two latter datasets as well, but train Transformers instead of ResNet-based models used in prior works.

## 直訳

TransformerはVaswani et al. (2017)によって機械翻訳のために提案され、それ以来多くのNLPタスクにおける最先端の手法となった。大規模なTransformerベースのモデルは、しばしば大規模コーパスで事前学習され、その後当面のタスクのためにファインチューニングされる。BERT（Devlin et al., 2019）はノイズ除去の自己教師あり事前学習タスクを用い、一方GPTの系統の研究は言語モデリングを事前学習タスクとして用いる（Radford et al., 2018; 2019; Brown et al., 2020）。

自己注意を画像に素朴に適用すると、各ピクセルが他のすべてのピクセルに注意を向けることが必要になる。ピクセル数に対して二次（quadratic）のコストがかかるため、これは現実的な入力サイズにはスケールしない。したがって、画像処理の文脈でTransformerを適用するために、過去にいくつかの近似が試みられてきた。Parmar et al. (2018)は、グローバルではなく、各クエリピクセルに対する局所近傍内でのみ自己注意を適用した。そのような局所マルチヘッド内積自己注意ブロックは、畳み込みを完全に置き換えることができる（Hu et al., 2019; Ramachandran et al., 2019; Zhao et al., 2020）。別の系統の研究では、Sparse Transformer（Child et al., 2019）が、画像に適用可能にするために、グローバルな自己注意に対するスケーラブルな近似を用いている。注意をスケールさせる別の方法は、さまざまなサイズのブロックでそれを適用することであり（Weissenborn et al., 2019）、極端な場合には個々の軸に沿ってのみ適用することである（Ho et al., 2019; Wang et al., 2020a）。これらの特殊な注意アーキテクチャの多くはコンピュータビジョンタスクで有望な結果を示しているが、ハードウェアアクセラレータ上で効率的に実装するには複雑なエンジニアリングが必要である。

私たちの研究に最も関連するのはCordonnier et al. (2020)のモデルであり、これは入力画像から $2\times 2$ サイズのパッチを抽出し、その上に完全な自己注意を適用する。このモデルはViTに非常に似ているが、私たちの研究はさらに進んで、大規模な事前学習が素の（vanilla）Transformerを最先端CNNと競合できるもの（あるいはそれよりも良いもの）にすることを示す。さらに、Cordonnier et al. (2020)は $2\times 2$ ピクセルという小さいパッチサイズを用いており、そのためモデルは小さい解像度の画像にしか適用できないが、私たちは中程度の解像度の画像も扱う。

畳み込みニューラルネットワーク（CNN）と自己注意の形態を組み合わせることにも大きな関心が寄せられてきた。例えば、画像分類のために特徴マップを拡張すること（Bello et al., 2019）や、自己注意を用いてCNNの出力をさらに処理すること、例えば物体検出（Hu et al., 2018; Carion et al., 2020）、動画処理（Wang et al., 2018; Sun et al., 2019）、画像分類（Wu et al., 2020）、教師なし物体発見（Locatello et al., 2020）、あるいは統一的なテキスト・ビジョンタスク（Chen et al., 2020c; Lu et al., 2019; Li et al., 2019）のためである。

もう一つの最近の関連モデルはimage GPT（iGPT）（Chen et al., 2020a）であり、これは画像の解像度と色空間を縮小した後、画像ピクセルにTransformerを適用する。モデルは生成モデルとして教師なしの方式で学習され、その結果得られる表現は、その後分類性能のためにファインチューニングされたり線形にプローブされたりすることができ、ImageNetで最大72%の精度を達成する。

私たちの研究は、標準的なImageNetデータセットよりも大きなスケールで画像認識を探求する、増え続ける論文群に加わるものである。追加のデータ源の利用により、標準ベンチマークで最先端の結果を達成することが可能になる（Mahajan et al., 2018; Touvron et al., 2019; Xie et al., 2020）。さらに、Sun et al. (2017)はCNNの性能がデータセットサイズとともにどのようにスケールするかを研究し、Kolesnikov et al. (2020)；Djolonga et al. (2020)は、ImageNet-21kやJFT-300Mのような大規模データセットからのCNN転移学習の実証的探求を行っている。私たちもこれら後者の2つのデータセットに注目するが、先行研究で用いられたResNetベースのモデルの代わりにTransformerを学習させる。

## 章まとめ

- Transformerは機械翻訳のために提案され（Vaswani et al., 2017）、多くのNLPタスクで最先端となった。大規模モデルは事前学習→ファインチューニングが定石で、BERTはノイズ除去の自己教師あり、GPT系統は言語モデリングを事前学習タスクとする。
- 自己注意の素朴な画像への適用はピクセル数に対して二次のコストとなり現実的サイズにスケールしないため、局所近傍のみの注意（Parmar et al., 2018）、Sparse Transformer、ブロック単位／軸方向のみの注意などの近似が試みられた。しかし特殊な注意アーキテクチャはハードウェアアクセラレータでの効率的実装に複雑なエンジニアリングを要する。
- 最も近い先行研究はCordonnier et al. (2020)：$2\times 2$ パッチ＋完全な自己注意。ViTとの違いは、(1) 大規模事前学習により素のTransformerが最先端CNNと競合／上回ることを示した点、(2) 小さいパッチのため小解像度限定だったのに対し中解像度も扱う点。
- CNNと自己注意の組み合わせも盛んで、特徴マップ拡張やCNN出力の後処理が物体検出・動画処理・画像分類・教師なし物体発見・テキスト・ビジョン統合などに使われてきた。
- iGPT（Chen et al., 2020a）は解像度・色空間を縮小したピクセルにTransformerを適用し、生成モデルとして教師なし学習する。ImageNetで最大72%。
- 本研究は、ImageNetより大きなスケールでの画像認識を探求する流れに位置づく。追加データ源による最先端達成、CNN性能のデータセットサイズに対するスケーリング、ImageNet-21k／JFT-300MからのCNN転移学習の先行研究に対し、本研究は同じ2データセットでResNetではなくTransformerを学習させる。
