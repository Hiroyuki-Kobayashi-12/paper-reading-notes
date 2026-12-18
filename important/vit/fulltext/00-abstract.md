# 要旨（Abstract）

## 原文（English）

While the Transformer architecture has become the de-facto standard for natural language processing tasks, its applications to computer vision remain limited. In vision, attention is either applied in conjunction with convolutional networks, or used to replace certain components of convolutional networks while keeping their overall structure in place. We show that this reliance on CNNs is not necessary and a pure transformer applied directly to sequences of image patches can perform very well on image classification tasks. When pre-trained on large amounts of data and transferred to multiple mid-sized or small image recognition benchmarks (ImageNet, CIFAR-100, VTAB, etc.), Vision Transformer (ViT) attains excellent results compared to state-of-the-art convolutional networks while requiring substantially fewer computational resources to train.[^1]

[^1]: Fine-tuning code and pre-trained models are available at https://github.com/google-research/vision_transformer

## 直訳

Transformerアーキテクチャは自然言語処理タスクにおける事実上の標準となった一方で、そのコンピュータビジョンへの応用は依然として限られている。ビジョンにおいて、注意（attention）は、畳み込みネットワークと組み合わせて適用されるか、あるいは畳み込みネットワークの全体的な構造はそのままに保ちながら、その特定の構成要素を置き換えるために用いられている。私たちは、このCNNへの依存は必要ではなく、画像パッチの系列に直接適用された純粋なTransformerが、画像分類タスクにおいて非常に良い性能を発揮できることを示す。大量のデータで事前学習され、複数の中規模または小規模な画像認識ベンチマーク（ImageNet、CIFAR-100、VTABなど）へ転移されたとき、Vision Transformer（ViT）は、最先端の畳み込みネットワークと比較して優れた結果を達成しつつ、学習に要する計算資源は大幅に少なくて済む。[^1]

[^1]: ファインチューニングのコードと事前学習済みモデルは https://github.com/google-research/vision_transformer で入手可能である。

## 章まとめ

- TransformerはNLPの事実上の標準だが、ビジョンへの応用は限られていた。
- 従来のビジョンでの注意は、CNNとの併用、またはCNNの一部置き換えにとどまっていた。
- 本論文は、CNNへの依存は不要であり、画像パッチの系列に直接適用する純粋なTransformerで画像分類が十分にうまくいくことを示す。
- 大量データで事前学習して中・小規模ベンチマーク（ImageNet、CIFAR-100、VTABなど）へ転移すると、ViTは最先端CNNに匹敵する優れた結果を、大幅に少ない学習計算資源で達成する。
