# digest/images — 毎朝速報の説明画像置き場

このフォルダは、毎朝のアブスト速報（`digest/YYYY-MM-DD.md`）に添付する説明画像の置き場です。

## 命名規則

- ファイル名は `YYYY-MM-DD-<slug>.png` の形式にする
  - `YYYY-MM-DD`：速報の日付
  - `<slug>`：論文タイトル等から作る英小文字・ハイフン区切りのスラッグ
  - 例：`2026-12-06-agentic-geometric-perception.png`

## 運用

- 説明画像は、アブストラクトだけでなく論文全体（手法・実験・結果・限界）を読んだ上で作る図解を置く。
- 速報本文（`digest/YYYY-MM-DD.md`）からは、`![説明画像：論文名](images/YYYY-MM-DD-<slug>.png)` の形で埋め込む。
- 画像ファイル（バイナリ）の GitHub へのアップロードは、既定ルール通りユーザーが後で行う（自動 push はしない）。
