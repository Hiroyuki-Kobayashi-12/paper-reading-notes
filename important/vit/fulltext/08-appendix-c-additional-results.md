# Appendix C 追加の結果

## 原文（English）

We report detailed results corresponding to the figures presented in the paper.

Table 5 corresponds to Figure 3 from the paper and shows transfer performance of different ViT models pre-trained on datasets of increasing size: ImageNet, ImageNet-21k, and JFT-300M.

Table 6 corresponds to Figure 5 from the paper and shows the transfer performance of ViT, ResNet, and hybrid models of varying size, as well as the estimated computational cost of their pre-training.

|  |  | ViT-B/16 | ViT-B/32 | ViT-L/16 | ViT-L/32 | ViT-H/14 |
| --- | --- | --- | --- | --- | --- | --- |
| ImageNet | CIFAR-10 | 98.13 | 97.77 | 97.86 | 97.94 | - |
|  | CIFAR-100 | 87.13 | 86.31 | 86.35 | 87.07 | - |
|  | ImageNet | 77.91 | 73.38 | 76.53 | 71.16 | - |
|  | ImageNet ReaL | 83.57 | 79.56 | 82.19 | 77.83 | - |
|  | Oxford Flowers-102 | 89.49 | 85.43 | 89.66 | 86.36 | - |
|  | Oxford-IIIT-Pets | 93.81 | 92.04 | 93.64 | 91.35 | - |
| ImageNet-21k | CIFAR-10 | 98.95 | 98.79 | 99.16 | 99.13 | 99.27 |
|  | CIFAR-100 | 91.67 | 91.97 | 93.44 | 93.04 | 93.82 |
|  | ImageNet | 83.97 | 81.28 | 85.15 | 80.99 | 85.13 |
|  | ImageNet ReaL | 88.35 | 86.63 | 88.40 | 85.65 | 88.70 |
|  | Oxford Flowers-102 | 99.38 | 99.11 | 99.61 | 99.19 | 99.51 |
|  | Oxford-IIIT-Pets | 94.43 | 93.02 | 94.73 | 93.09 | 94.82 |
| JFT-300M | CIFAR-10 | 99.00 | 98.61 | 99.38 | 99.19 | 99.50 |
|  | CIFAR-100 | 91.87 | 90.49 | 94.04 | 92.52 | 94.55 |
|  | ImageNet | 84.15 | 80.73 | 87.12 | 84.37 | 88.04 |
|  | ImageNet ReaL | 88.85 | 86.27 | 89.99 | 88.28 | 90.33 |
|  | Oxford Flowers-102 | 99.56 | 99.27 | 99.56 | 99.45 | 99.68 |
|  | Oxford-IIIT-Pets | 95.80 | 93.40 | 97.11 | 95.83 | 97.56 |

Table 5: Top1 accuracy (in %) of Vision Transformer on various datasets when pre-trained on ImageNet, ImageNet-21k or JFT300M. These values correspond to Figure 3 in the main text. Models are fine-tuned at 384 resolution. Note that the ImageNet results are computed without additional techniques (Polyak averaging and 512 resolution images) used to achieve results in Table 2.

| name | Epochs | ImageNet | ImageNet ReaL | CIFAR-10 | CIFAR-100 | Pets | Flowers | exaFLOPs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ViT-B/32 | 7 | 80.73 | 86.27 | 98.61 | 90.49 | 93.40 | 99.27 | 55 |
| ViT-B/16 | 7 | 84.15 | 88.85 | 99.00 | 91.87 | 95.80 | 99.56 | 224 |
| ViT-L/32 | 7 | 84.37 | 88.28 | 99.19 | 92.52 | 95.83 | 99.45 | 196 |
| ViT-L/16 | 7 | 86.30 | 89.43 | 99.38 | 93.46 | 96.81 | 99.66 | 783 |
| ViT-L/16 | 14 | 87.12 | 89.99 | 99.38 | 94.04 | 97.11 | 99.56 | 1567 |
| ViT-H/14 | 14 | 88.08 | 90.36 | 99.50 | 94.71 | 97.11 | 99.71 | 4262 |
| ResNet50x1 | 7 | 77.54 | 84.56 | 97.67 | 86.07 | 91.11 | 94.26 | 50 |
| ResNet50x2 | 7 | 82.12 | 87.94 | 98.29 | 89.20 | 93.43 | 97.02 | 199 |
| ResNet101x1 | 7 | 80.67 | 87.07 | 98.48 | 89.17 | 94.08 | 95.95 | 96 |
| ResNet152x1 | 7 | 81.88 | 87.96 | 98.82 | 90.22 | 94.17 | 96.94 | 141 |
| ResNet152x2 | 7 | 84.97 | 89.69 | 99.06 | 92.05 | 95.37 | 98.62 | 563 |
| ResNet152x2 | 14 | 85.56 | 89.89 | 99.24 | 91.92 | 95.75 | 98.75 | 1126 |
| ResNet200x3 | 14 | 87.22 | 90.15 | 99.34 | 93.53 | 96.32 | 99.04 | 3306 |
| R50x1+ViT-B/32 | 7 | 84.90 | 89.15 | 99.01 | 92.24 | 95.75 | 99.46 | 106 |
| R50x1+ViT-B/16 | 7 | 85.58 | 89.65 | 99.14 | 92.63 | 96.65 | 99.40 | 274 |
| R50x1+ViT-L/32 | 7 | 85.68 | 89.04 | 99.24 | 92.93 | 96.97 | 99.43 | 246 |
| R50x1+ViT-L/16 | 7 | 86.60 | 89.72 | 99.18 | 93.64 | 97.03 | 99.40 | 859 |
| R50x1+ViT-L/16 | 14 | 87.12 | 89.76 | 99.31 | 93.89 | 97.36 | 99.11 | 1668 |

Table 6: Detailed results of model scaling experiments. These correspond to Figure 5 in the main paper. We show transfer accuracy on several datasets, as well as the pre-training compute (in exaFLOPs).

## 直訳

本論文で提示した図に対応する詳細な結果を報告する。

表5は本論文の図3に対応し、サイズが増大するデータセット、すなわちImageNet、ImageNet-21k、JFT-300Mで事前学習した異なるViTモデルの転移性能を示す。

表6は本論文の図5に対応し、さまざまなサイズのViT、ResNet、ハイブリッドモデルの転移性能と、それらの事前学習の推定計算コストを示す。

表5：ImageNet、ImageNet-21k、またはJFT300Mで事前学習した場合の、さまざまなデータセットにおけるVision TransformerのTop1精度（％）。これらの値は本文の図3に対応する。モデルは384の解像度でファインチューニングされる。なお、ImageNetの結果は、表2の結果を達成するために使用した追加手法（Polyak平均と512解像度画像）なしで計算されている。

![Table 5 切り抜き](../images/table5.png)

表6：モデルスケーリング実験の詳細な結果。これらは本論文の図5に対応する。いくつかのデータセットにおける転移精度と、事前学習の計算量（exaFLOPs単位）を示す。

![Table 6 切り抜き](../images/table6.png)

## 章まとめ

- 表5は図3の詳細値で、事前学習データがImageNet→ImageNet-21k→JFT-300Mと大きくなるほど、概ね転移性能が向上することを示す。例えばViT-L/16のImageNet精度は76.53→85.15→87.12と上がる。
- 表5のViT-H/14はImageNet事前学習の行がなく（-）、ImageNet-21kでImageNet 85.13、JFT-300Mで88.04である。
- 表5の値は384解像度でファインチューニングしたもので、表2で使ったPolyak平均と512解像度は使っていない。
- 表6は図5の詳細値で、ViT・ResNet・ハイブリッドの転移精度と事前学習計算量（exaFLOPs）を並べる。最大のViT-H/14（14エポック）は4262 exaFLOPsでImageNet 88.08。
- 表6では、同じ7エポックでもViT-B/16（224 exaFLOPs、ImageNet 84.15）はResNet152x2（563 exaFLOPs、84.97）に近い精度をより少ない計算量で出すなど、計算量対精度の比較ができる。
