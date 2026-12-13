# 5 Discussion（議論）

## 原文（English）

We discuss related work, limitations, and some future directions.

**Related Work.**

Appendix A discusses how the selection mechanism relates to similar concepts. Appendix B has an extended related work of SSMs and other related models.

**No Free Lunch: Continuous-Discrete Spectrum.**

Structured SSMs were originally defined as discretizations of continuous systems (1), and have had a strong inductive bias toward continuous-time data modalities such as perceptual signals (e.g. audio, video). As discussed in Sections 3.1 and 3.5, the selection mechanism overcomes their weaknesses on discrete modalities such as text and DNA; but this conversely can impede their performance on data that LTI SSMs excel on. Our ablations on audio waveforms examine this tradeoff in more detail.

**Downstream Affordances.**

Transformer-based foundation models (particularly LLMs) have a rich ecosystem of properties and modes of interaction with pretrained models, such as fine-tuning, adaptation, prompting, in-context learning, instruction tuning, RLHF, quantization, and so on. We are particularly interested in whether Transformer alternatives such as SSMs have similar properties and affordances.

**Scaling.**

Our empirical evaluation is limited to small model sizes, below the threshold of most strong open source LLMs (e.g. Llama (Touvron et al., 2023)) as well as other recurrent models such as RWKV (Peng et al., 2023) and RetNet (Sun et al., 2023), which have been evaluated at the 7B parameter scale and beyond. It remains to assess whether Mamba still compares favorably at these larger sizes. We also note that scaling SSMs may involve further engineering challenges and adjustments to the model that are not discussed in this paper.

## 直訳

関連研究、限界、およびいくつかの将来の方向性について議論する。

**関連研究（Related Work）。**

付録Aでは、選択機構（selection mechanism）が類似の概念とどのように関係するかを議論する。付録Bには、SSMおよびその他の関連モデルに関する拡張された関連研究がある。

**無料の昼食はない（No Free Lunch）：連続―離散スペクトル。**

構造化SSMはもともと連続系（1）の離散化として定義され、知覚信号（例えば音声、動画）のような連続時間のデータモダリティに対する強い帰納的バイアス（inductive bias）を持ってきた。3.1節と3.5節で議論したように、選択機構はテキストやDNAのような離散モダリティにおけるそれらの弱点を克服する。しかし、逆にこれは、LTI SSMが得意とするデータにおける性能を阻害する可能性がある。我々の音声波形に関するアブレーションは、このトレードオフをより詳細に検討する。

**下流の利便性（Downstream Affordances）。**

Transformerベースの基盤モデル（特にLLM）は、ファインチューニング、適応（adaptation）、プロンプティング、文脈内学習（in-context learning）、指示チューニング（instruction tuning）、RLHF、量子化（quantization）など、事前訓練済みモデルとの相互作用の性質と様式の豊かなエコシステムを持つ。我々は特に、SSMのようなTransformerの代替が同様の性質と利便性（affordances）を持つかどうかに関心がある。

**スケーリング（Scaling）。**

我々の実証的評価は小さいモデルサイズに限定されており、ほとんどの強力なオープンソースLLM（例えばLlama（Touvron et al., 2023））の閾値以下であり、またRWKV（Peng et al., 2023）やRetNet（Sun et al., 2023）のような、7Bパラメータのスケール以上で評価されてきた他の回帰モデル以下である。Mambaがこれらのより大きなサイズでもなお有利に比較できるかどうかを評価することは、今後に残されている。また、SSMのスケーリングには、本論文では議論されていないさらなる工学上の課題とモデルへの調整が伴う可能性があることも指摘しておく。

## 章まとめ

- 関連研究の詳細は付録A（選択機構と類似概念の関係）と付録B（SSMと関連モデルの拡張された関連研究）に置かれている。
- No Free Lunch：構造化SSMは連続系の離散化として定義され、音声・動画のような連続時間モダリティへの強い帰納的バイアスを持つ。選択機構はテキスト・DNAのような離散モダリティの弱点を克服するが、逆にLTI SSMが得意なデータでの性能を阻害しうる。このトレードオフは音声波形のアブレーションで検討される。
- 下流の利便性：Transformerベースの基盤モデル（特にLLM）にはファインチューニング、適応、プロンプティング、文脈内学習、指示チューニング、RLHF、量子化などの豊かなエコシステムがあり、SSMのような代替が同様の性質を持つかが今後の関心である。
- スケーリング：評価は小さいモデルサイズに限定され、Llamaなどの強力なオープンソースLLMや、7Bパラメータ以上で評価されたRWKV・RetNetの規模以下である。より大きなサイズでもMambaが有利かどうかは未評価で、スケーリングには本論文で議論されていない工学上の課題と調整が伴う可能性がある。
