# Slides — Attention Is All You Need

この論文の発表資料（PowerPoint など）を置くフォルダ。

- ファイル名の例: `attention-is-all-you-need.pptx`
- スライドの書き出し画像（PNG/JPG）もここに入れると、md からそのまま表示できる

## md で画像を表示する表記

同じフォルダの画像を表示:

```md
![スライド1](slide-01.png)
```

論文フォルダ直下の README.md からこのフォルダの画像を表示（相対パス）:

```md
![スライド1](slides/slide-01.png)
```

## Mermaid（図を md 内に描く表記）

画像ではなく図解をテキストで描きたいときは Mermaid を使う。例:

```mermaid
flowchart LR
    A[論文を読む] --> B[解説 days/]
    B --> C[発表資料 slides/]
```
