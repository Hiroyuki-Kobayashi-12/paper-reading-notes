# 付録B 実験の詳細（Appendix B Experiment details）

## 原文（English）

### B.1 Training

| Models | Dataset | Epochs | Base LR | LR decay | Weight decay | Dropout |
| --- | --- | --- | --- | --- | --- | --- |
| ViT-B/{16,32} | JFT-300M | 7 | $8\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-L/32 | JFT-300M | 7 | $6\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-L/16 | JFT-300M | 7/14 | $4\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-H/14 | JFT-300M | 14 | $3\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50x{1,2} | JFT-300M | 7 | $10^{-3}$ | linear | 0.1 | 0.0 |
| R101x1 | JFT-300M | 7 | $8\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R152x{1,2} | JFT-300M | 7 | $6\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50+ViT-B/{16,32} | JFT-300M | 7 | $8\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50+ViT-L/32 | JFT-300M | 7 | $2\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50+ViT-L/16 | JFT-300M | 7/14 | $4\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-B/{16,32} | ImageNet-21k | 90 | $10^{-3}$ | linear | 0.03 | 0.1 |
| ViT-L/{16,32} | ImageNet-21k | 30/90 | $10^{-3}$ | linear | 0.03 | 0.1 |
| ViT-$\ast$ | ImageNet | 300 | $3\cdot 10^{-3}$ | cosine | 0.3 | 0.1 |

Table 3: Hyperparameters for training. All models are trained with a batch size of 4096 and learning rate warmup of 10k steps. For ImageNet we found it beneficial to additionally apply gradient clipping at global norm 1. Training resolution is 224.

Table 3 summarizes our training setups for our different models. We found strong regularization to be key when training models from scratch on ImageNet. Dropout, when used, is applied after every dense layer except for the the qkv-projections and directly after adding positional- to patch embeddings. Hybrid models are trained with the exact setup as their ViT counterparts. Finally, all training is done on resolution 224.

#### B.1.1 Fine-tuning

| Dataset | Steps | Base LR |
| --- | --- | --- |
| ImageNet | 20 000 | {0.003, 0.01, 0.03, 0.06} |
| CIFAR100 | 10 000 | {0.001, 0.003, 0.01, 0.03} |
| CIFAR10 | 10 000 | {0.001, 0.003, 0.01, 0.03} |
| Oxford-IIIT Pets | 500 | {0.001, 0.003, 0.01, 0.03} |
| Oxford Flowers-102 | 500 | {0.001, 0.003, 0.01, 0.03} |
| VTAB (19 tasks) | 2 500 | 0.01 |

Table 4: Hyperparameters for fine-tuning. All models are fine-tuned with cosine learning rate decay, a batch size of 512, no weight decay, and grad clipping at global norm 1. If not mentioned otherwise, fine-tuning resolution is 384.

We fine-tune all ViT models using SGD with a momentum of 0.9.

We run a small grid search over learning rates, see learning rate ranges in Table 4. To do so, we use small sub-splits from the training set (10% for Pets and Flowers, 2% for CIFAR, 1% ImageNet) as development set and train on the remaining data. For final results we train on the entire training set and evaluate on the respective test data.

For fine-tuning ResNets and hybrid models we use the exact same setup, with the only exception of ImageNet where we add another value $0.06$ to the learning rate sweep.

Additionally, for ResNets we also run the setup of Kolesnikov et al. (2020) and select the best results across this run and our sweep.

Finally, if not mentioned otherwise, all fine-tuning experiments run at 384 resolution (running fine-tuning at different resolution than training is common practice (Kolesnikov et al., 2020)).

When transferring ViT models to another dataset, we remove the whole head (two linear layers) and replace it by a single, zero-initialized linear layer outputting the number of classes required by the target dataset.

We found this to be a little more robust than simply re-initializing the very last layer.

For VTAB we follow the protocol in Kolesnikov et al. (2020), and use the same hyperparameter setting for all tasks.

We use a learning rate of $0.01$ and train for $2500$ steps (Tab. 4).

We chose this setting by running a small sweep over two learning rates and two schedules, and selecting the setting with the highest VTAB score on the 200-example validation sets.

We follow the pre-processing used in Kolesnikov et al. (2020), except that we do not use task-specific input resolutions.

Instead we find that Vision Transformer benefits most from a high resolution ($384\times 384$) for all tasks.

#### B.1.2 Self-supervision

We employ the masked patch prediction objective for preliminary self-supervision experiments. To do so we corrupt 50% of patch embeddings by either replacing their embeddings with a learnable `[mask]` embedding (80%), a random other patch embedding (10%) or just keeping them as is (10%). This setup is very similar to the one used for language by Devlin et al. (2019). Finally, we predict the 3-bit, mean color (i.e., 512 colors in total) of every corrupted patch using their respective patch representations.

We trained our self-supervised model for 1M steps (ca. 14 epochs) with batch size 4096 on JFT. We use Adam, with a base learning rate of $2\cdot 10^{-4}$, warmup of 10k steps and cosine learning rate decay. As prediction targets for pretraining we tried the following settings: 1) predicting only the mean, 3bit color (i.e., 1 prediction of 512 colors), 2) predicting a $4\times 4$ downsized version of the $16\times 16$ patch with 3bit colors in parallel (i.e., 16 predictions of 512 colors), 3) regression on the full patch using L2 (i.e., 256 regressions on the 3 RGB channels). Surprisingly, we found that all worked quite well, though L2 was slightly worse. We report final results only for option 1) because it has shown best few-shot performance. We also experimented with 15% corruption rate as used by Devlin et al. (2019) but results were also slightly worse on our few-shot metrics.

Lastly, we would like to remark that our instantiation of masked patch prediction doesn’t require such an enormous amount of pretraining nor a large dataset such as JFT in order to lead to similar performance gains on ImageNet classification. That is, we observed diminishing returns on downstream performance after 100k pretraining steps, and see similar gains when pretraining on ImageNet.

## 直訳

### B.1 学習（Training）

| モデル | データセット | エポック数 | ベース学習率 | 学習率減衰 | 重み減衰 | Dropout |
| --- | --- | --- | --- | --- | --- | --- |
| ViT-B/{16,32} | JFT-300M | 7 | $8\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-L/32 | JFT-300M | 7 | $6\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-L/16 | JFT-300M | 7/14 | $4\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-H/14 | JFT-300M | 14 | $3\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50x{1,2} | JFT-300M | 7 | $10^{-3}$ | linear | 0.1 | 0.0 |
| R101x1 | JFT-300M | 7 | $8\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R152x{1,2} | JFT-300M | 7 | $6\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50+ViT-B/{16,32} | JFT-300M | 7 | $8\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50+ViT-L/32 | JFT-300M | 7 | $2\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| R50+ViT-L/16 | JFT-300M | 7/14 | $4\cdot 10^{-4}$ | linear | 0.1 | 0.0 |
| ViT-B/{16,32} | ImageNet-21k | 90 | $10^{-3}$ | linear | 0.03 | 0.1 |
| ViT-L/{16,32} | ImageNet-21k | 30/90 | $10^{-3}$ | linear | 0.03 | 0.1 |
| ViT-$\ast$ | ImageNet | 300 | $3\cdot 10^{-3}$ | cosine | 0.3 | 0.1 |

表3: 学習のハイパーパラメータ。すべてのモデルはバッチサイズ4096、学習率ウォームアップ10kステップで学習される。ImageNetについては、global norm 1での勾配クリッピングを追加で適用することが有益であることが分かった。学習解像度は224である。

![Table 3 切り抜き](../images/table3.svg)

表3は、異なるモデルに対する我々の学習設定を要約したものである。ImageNetでモデルをスクラッチから学習する際には、強い正則化が鍵であることが分かった。Dropoutは、使用される場合、qkv射影を除くすべての密結合層の後と、位置埋め込みをパッチ埋め込みに加えた直後に適用される。ハイブリッドモデルは、対応するViTモデルとまったく同じ設定で学習される。最後に、すべての学習は解像度224で行われる。

#### B.1.1 ファインチューニング（Fine-tuning）

| データセット | ステップ数 | ベース学習率 |
| --- | --- | --- |
| ImageNet | 20 000 | {0.003, 0.01, 0.03, 0.06} |
| CIFAR100 | 10 000 | {0.001, 0.003, 0.01, 0.03} |
| CIFAR10 | 10 000 | {0.001, 0.003, 0.01, 0.03} |
| Oxford-IIIT Pets | 500 | {0.001, 0.003, 0.01, 0.03} |
| Oxford Flowers-102 | 500 | {0.001, 0.003, 0.01, 0.03} |
| VTAB (19 tasks) | 2 500 | 0.01 |

表4: ファインチューニングのハイパーパラメータ。すべてのモデルは、cosine学習率減衰、バッチサイズ512、重み減衰なし、global norm 1での勾配クリッピングでファインチューニングされる。特に言及がない限り、ファインチューニング解像度は384である。

![Table 4 切り抜き](../images/table4.svg)

すべてのViTモデルは、モーメンタム0.9のSGDを用いてファインチューニングする。

学習率について小さなグリッドサーチを行う。学習率の範囲は表4を参照。そのために、学習セットから小さなサブ分割（PetsとFlowersは10%、CIFARは2%、ImageNetは1%）を開発セットとして使用し、残りのデータで学習する。最終結果については、学習セット全体で学習し、それぞれのテストデータで評価する。

ResNetとハイブリッドモデルのファインチューニングには、まったく同じ設定を使用する。唯一の例外はImageNetで、学習率スイープにもう1つの値 $0.06$ を追加する。

加えて、ResNetについてはKolesnikov et al. (2020)の設定も実行し、この実行と我々のスイープの間で最良の結果を選択する。

最後に、特に言及がない限り、すべてのファインチューニング実験は解像度384で実行される（学習とは異なる解像度でファインチューニングを実行することは一般的な慣行である（Kolesnikov et al., 2020））。

ViTモデルを別のデータセットへ転移する際には、ヘッド全体（2つの線形層）を除去し、対象データセットに必要なクラス数を出力する、ゼロ初期化された単一の線形層で置き換える。

これは、最後の層だけを再初期化するよりも少し頑健であることが分かった。

VTABについてはKolesnikov et al. (2020)のプロトコルに従い、すべてのタスクに同じハイパーパラメータ設定を使用する。

学習率 $0.01$ を使用し、$2500$ ステップ学習する（表4）。

この設定は、2つの学習率と2つのスケジュールについて小さなスイープを行い、200例の検証セットで最も高いVTABスコアを示した設定を選択することで決めた。

Kolesnikov et al. (2020)で使用された前処理に従うが、タスク固有の入力解像度は使用しない。

その代わり、Vision Transformerはすべてのタスクで高解像度（$384\times 384$）から最も恩恵を受けることが分かる。

#### B.1.2 自己教師あり学習（Self-supervision）

予備的な自己教師あり学習実験には、マスク付きパッチ予測（masked patch prediction）目的関数を用いる。そのために、パッチ埋め込みの50%を破損させる。方法は、その埋め込みを学習可能な `[mask]` 埋め込みで置き換える（80%）、ランダムな他のパッチ埋め込みで置き換える（10%）、あるいはそのままにしておく（10%）のいずれかである。この設定は、Devlin et al. (2019)が言語に対して用いたものと非常によく似ている。最後に、各パッチ表現を用いて、破損したすべてのパッチの3ビット平均色（すなわち合計512色）を予測する。

自己教師ありモデルを、JFT上でバッチサイズ4096で1Mステップ（約14エポック）学習した。Adamを使用し、ベース学習率は $2\cdot 10^{-4}$、ウォームアップは10kステップ、学習率減衰はcosineである。事前学習の予測対象として、以下の設定を試した。1) 平均の3ビット色のみを予測する（すなわち512色の予測1つ）、2) $16\times 16$ パッチを $4\times 4$ に縮小した版を3ビット色で並列に予測する（すなわち512色の予測16個）、3) L2を用いてパッチ全体に対して回帰を行う（すなわち3つのRGBチャネルに対する256個の回帰）。驚くべきことに、すべてがかなりうまく機能したが、L2はわずかに劣っていた。最終結果は選択肢1)についてのみ報告する。なぜなら、それが最良のfew-shot性能を示したからである。Devlin et al. (2019)が用いた15%の破損率でも実験したが、few-shot指標では結果もわずかに劣っていた。

最後に、我々のマスク付きパッチ予測の実装は、ImageNet分類で同様の性能向上をもたらすために、それほど膨大な事前学習も、JFTのような大きなデータセットも必要としないことを述べておきたい。すなわち、事前学習ステップ100kの後では下流性能への収穫逓減が観察され、ImageNetで事前学習した場合にも同様の向上が見られる。

## 章まとめ

- 学習（表3）: すべてのモデルはバッチサイズ4096、学習率ウォームアップ10kステップ、解像度224で学習される。JFT-300Mでは7〜14エポック、学習率減衰はlinear、重み減衰0.1、Dropout 0.0。ImageNet-21kでは90エポック（ViT-Lは30/90）、重み減衰0.03、Dropout 0.1。ImageNetでスクラッチ学習する場合は300エポック、cosine減衰、重み減衰0.3、Dropout 0.1と強い正則化が鍵で、global norm 1の勾配クリッピングも有益だった。
- Dropoutはqkv射影を除くすべての密結合層の後と、位置埋め込みをパッチ埋め込みに加えた直後に適用される。ハイブリッドモデルは対応するViTと同じ設定で学習される。
- ファインチューニング（表4）: モーメンタム0.9のSGD、cosine学習率減衰、バッチサイズ512、重み減衰なし、global norm 1の勾配クリッピング、解像度384（特に言及がない限り）。学習率は小さなグリッドサーチで選び、開発セットには学習セットのサブ分割（Pets・Flowers 10%、CIFAR 2%、ImageNet 1%）を使う。最終結果は学習セット全体で学習してテストデータで評価する。
- 転移時にはヘッド全体（2つの線形層）を除去し、ゼロ初期化された単一の線形層に置き換える。これは最後の層だけの再初期化より少し頑健だった。ResNet・ハイブリッドも同じ設定で、ResNetはKolesnikov et al. (2020)の設定も実行して最良の結果を選ぶ。
- VTABはKolesnikov et al. (2020)のプロトコルに従い、全タスク共通で学習率0.01、2500ステップ。タスク固有の入力解像度は使わず、全タスクで $384\times 384$ の高解像度が最も有益だった。
- 自己教師あり学習（B.1.2）: マスク付きパッチ予測。パッチ埋め込みの50%を破損させ（`[mask]` 80%、ランダムな他パッチ10%、そのまま10%）、3ビット平均色（512色）を予測する。JFT上でバッチサイズ4096、1Mステップ（約14エポック）、Adam、ベース学習率 $2\cdot 10^{-4}$、ウォームアップ10kステップ、cosine減衰で学習した。
- 予測対象の3案（平均色のみ／$4\times 4$ 縮小版の並列予測／L2回帰）はいずれもかなり機能したがL2はわずかに劣り、few-shot性能が最良だった平均色のみを最終結果として報告した。15%破損率もわずかに劣っていた。事前学習100kステップ以降は収穫逓減が見られ、ImageNetでの事前学習でも同様の向上が得られた。
