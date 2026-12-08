# Attention Visualizations（注意の可視化・付録）

## 原文（English）

> **Figure 3:** An example of the attention mechanism following long-distance dependencies in the encoder self-attention in layer 5 of 6. Many of the attention heads attend to a distant dependency of the verb 'making', completing the phrase 'making…more difficult'. Attentions here shown only for the word 'making'. Different colors represent different heads. Best viewed in color.

![Figure 3 切り抜き](../images/fig3.png)

> **Figure 4:** Two attention heads, also in layer 5 of 6, apparently involved in anaphora resolution. Top: Full attentions for head 5. Bottom: Isolated attentions from just the word 'its' for attention heads 5 and 6. Note that the attentions are very sharp for this word.

![Figure 4 切り抜き](../images/fig4.png)

> **Figure 5:** Many of the attention heads exhibit behaviour that seems related to the structure of the sentence. We give two such examples above, from two different heads from the encoder self-attention at layer 5 of 6. The heads clearly learned to perform different tasks.

![Figure 5 切り抜き](../images/fig5.png)

## 直訳

> **図3（Figure 3）：** 6層中の第5層のエンコーダ自己注意において、長距離依存関係を追跡する注意機構の例。多くの注意ヘッドが、動詞「making」の遠い依存関係に注意を向け、「making…more difficult」という句を完成させている。ここに示す注意は「making」という単語に対するものだけである。異なる色が異なるヘッドを表す。カラーでの閲覧が最適である。

![Figure 3 切り抜き](../images/fig3.png)

> **図4（Figure 4）：** 同じく6層中の第5層の2つの注意ヘッド。どうやら照応（anaphora）解決に関与しているようである。上：ヘッド5の完全な注意。下：注意ヘッド5と6について、「its」という単語だけからの分離された注意。この単語に対する注意は非常にシャープであることに注意されたい。

![Figure 4 切り抜き](../images/fig4.png)

> **図5（Figure 5）：** 多くの注意ヘッドが、文の構造に関連するように見える振る舞いを示す。上記では、6層中の第5層のエンコーダ自己注意の2つの異なるヘッドから、そのような例を2つ挙げる。ヘッドは明らかに異なるタスクを行うことを学習した。

![Figure 5 切り抜き](../images/fig5.png)

## 章まとめ

- 本節は arXiv HTML版では References の後に置かれた「Attention Visualizations」で、本文 §4 の末尾で「付録で提示し議論する」と言及された注意分布の例である。
- Figure 3：6層中の第5層のエンコーダ自己注意。動詞「making」の遠距離依存関係（「making…more difficult」）を多くのヘッドが追跡する。
- Figure 4：同じく第5層の2つのヘッドで、照応解決に関与していると見られるもの。ヘッド5の完全な注意と、「its」からの分離された注意（ヘッド5・6）。「its」に対する注意は非常にシャープ。
- Figure 5：第5層のエンコーダ自己注意の2つの異なるヘッドの例。多くのヘッドが文の構造に関連する振る舞いを示し、ヘッドごとに異なるタスクを学習していることが分かる。

## 確認メモ

- 原論文の PDF 版ではこの節は付録（Appendix）にあたるが、arXiv HTML 版（v7）では References の後に「Attention Visualizations」として置かれている。タスク指示に従い、付録として 08-appendix-attention-visualizations.md に収録した。
- Figure 3〜5 は本文中にキャプションのみがあり、図そのものは画像ファイル（fig3.png / fig4.png / fig5.png）として別途ユーザーが対応する。
