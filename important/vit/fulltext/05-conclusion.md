# 5 Conclusion（結論）＋ Acknowledgements（謝辞）

## 原文（English）

### 5 Conclusion

We have explored the direct application of Transformers to image recognition. Unlike prior works using self-attention in computer vision, we do not introduce image-specific inductive biases into the architecture apart from the initial patch extraction step. Instead, we interpret an image as a sequence of patches and process it by a standard Transformer encoder as used in NLP. This simple, yet scalable, strategy works surprisingly well when coupled with pre-training on large datasets. Thus, Vision Transformer matches or exceeds the state of the art on many image classification datasets, whilst being relatively cheap to pre-train.

While these initial results are encouraging, many challenges remain. One is to apply ViT to other computer vision tasks, such as detection and segmentation. Our results, coupled with those in Carion et al. (2020), indicate the promise of this approach. Another challenge is to continue exploring self-supervised pre-training methods. Our initial experiments show improvement from self-supervised pre-training, but there is still large gap between self-supervised and large-scale supervised pre-training. Finally, further scaling of ViT would likely lead to improved performance.

### Acknowledgements

The work was performed in Berlin, Zürich, and Amsterdam. We thank many colleagues at Google for their help, in particular Andreas Steiner for crucial help with the infrastructure and the open-source release of the code; Joan Puigcerver and Maxim Neumann for help with the large-scale training infrastructure; Dmitry Lepikhin, Aravindh Mahendran, Daniel Keysers, Mario Lučić, Noam Shazeer, Ashish Vaswani, and Colin Raffel for useful discussions.

## 直訳

### 5 結論

我々は、Transformerを画像認識へ直接適用することを探求してきた。コンピュータビジョンで自己注意を用いる従来研究とは異なり、初期のパッチ抽出ステップを除いて、画像固有の帰納バイアスをアーキテクチャへ導入しない。その代わりに、画像をパッチの系列として解釈し、NLPで用いられる標準的なTransformerエンコーダで処理する。この単純でありながらスケーラブルな戦略は、大規模データセットでの事前学習と組み合わされると、驚くほどよく機能する。したがって、Vision Transformerは、事前学習が比較的安価でありながら、多くの画像分類データセットで最先端手法に匹敵するか、それを上回る。

これらの初期結果は勇気づけられるものである一方、多くの課題が残っている。1つは、検出やセグメンテーションのような他のコンピュータビジョンタスクへViTを適用することである。我々の結果は、Carion et al. (2020)の結果と相まって、このアプローチの有望さを示している。もう1つの課題は、自己教師あり事前学習手法の探索を続けることである。我々の初期実験は自己教師あり事前学習による改善を示すが、自己教師あり事前学習と大規模な教師あり事前学習の間には依然として大きな隔たりがある。最後に、ViTのさらなるスケーリングは、おそらく性能の改善につながるであろう。

### 謝辞

本研究はBerlin、Zürich、Amsterdamで行われた。Googleの多くの同僚の助けに感謝する。特に、インフラストラクチャとコードのオープンソース公開に関する決定的な助けについてAndreas Steinerに、大規模学習インフラストラクチャに関する助けについてJoan PuigcerverとMaxim Neumannに、有用な議論についてDmitry Lepikhin、Aravindh Mahendran、Daniel Keysers、Mario Lučić、Noam Shazeer、Ashish Vaswani、Colin Raffelに感謝する。

## 章まとめ

- 結論：初期パッチ抽出以外に画像固有の帰納バイアスを入れず、画像をパッチ系列として標準Transformerエンコーダで処理する単純でスケーラブルな戦略は、大規模事前学習と組み合わせると驚くほどよく機能し、比較的安価な事前学習で多くの画像分類データセットでSOTAに匹敵／凌駕する。
- 残る課題：検出・セグメンテーションなど他のCVタスクへの適用（Carion et al. (2020)と合わせて有望）、自己教師あり事前学習の探索継続（改善は見られるが大規模教師あり事前学習との隔たりは依然大きい）、ViTのさらなるスケーリングによる性能改善。
- 謝辞：研究はBerlin、Zürich、Amsterdamで実施。インフラとコード公開、大規模学習基盤、議論への貢献者への感謝が述べられている（人名は直訳本文を参照）。
