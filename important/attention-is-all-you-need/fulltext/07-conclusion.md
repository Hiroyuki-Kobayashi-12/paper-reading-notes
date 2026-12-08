# 7 Conclusion（結論）

## 原文（English）

In this work, we presented the Transformer, the first sequence transduction model based entirely on attention, replacing the recurrent layers most commonly used in encoder-decoder architectures with multi-headed self-attention.

For translation tasks, the Transformer can be trained significantly faster than architectures based on recurrent or convolutional layers. On both WMT 2014 English-to-German and WMT 2014 English-to-French translation tasks, we achieve a new state of the art. In the former task our best model outperforms even all previously reported ensembles.

We are excited about the future of attention-based models and plan to apply them to other tasks. We plan to extend the Transformer to problems involving input and output modalities other than text and to investigate local, restricted attention mechanisms to efficiently handle large inputs and outputs such as images, audio and video.

Making generation less sequential is another research goals of ours.

The code we used to train and evaluate our models is available at https://github.com/tensorflow/tensor2tensor.

##### Acknowledgements

We are grateful to Nal Kalchbrenner and Stephan Gouws for their fruitful comments, corrections and inspiration.

## 直訳

本研究では、エンコーダ・デコーダアーキテクチャで最も一般的に用いられる回帰層をマルチヘッド自己注意に置き換えた、完全に注意に基づく初めての系列変換モデル、Transformerを提示した。

翻訳タスクにおいて、Transformerは回帰層や畳み込み層に基づくアーキテクチャよりも大幅に速く訓練できる。WMT 2014英語→ドイツ語とWMT 2014英語→フランス語の両翻訳タスクにおいて、我々は新たな最先端を達成した。前者のタスクでは、我々の最良のモデルは以前に報告されたすべてのアンサンブルさえも上回る。

我々は注意に基づくモデルの将来に興奮しており、それらを他のタスクに適用する予定である。我々は、Transformerをテキスト以外の入出力モダリティを伴う問題へ拡張し、画像、音声、ビデオのような大きな入出力を効率的に扱うために、局所的な制限付き注意機構を調査する予定である。

生成をより逐次的でなくすることも、我々のもう1つの研究目標である。

我々のモデルの訓練と評価に用いたコードは、https://github.com/tensorflow/tensor2tensor で利用可能である。

##### 謝辞

我々は、Nal KalchbrennerとStephan Gouwsの実りあるコメント、修正、ひらめきに感謝する。

## 章まとめ

- Transformerは、エンコーダ・デコーダの回帰層をマルチヘッド自己注意に置き換えた、完全に注意に基づく初めての系列変換モデルである。
- 翻訳タスクでは、RNN／CNNベースのアーキテクチャより大幅に速く訓練でき、WMT 2014英独・英仏の両方で新記録を達成。英独では最良モデルが従来のすべてのアンサンブルを上回った。
- 今後の展望：他タスクへの適用、テキスト以外のモダリティ（画像・音声・ビデオ）への拡張、大きな入出力を扱うための局所的・制限付き注意機構の調査、生成の非逐次化。
- モデルの訓練・評価に用いたコードは https://github.com/tensorflow/tensor2tensor で公開されている。
