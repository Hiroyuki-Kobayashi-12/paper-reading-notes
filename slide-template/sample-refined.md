---
marp: true
theme: default
paginate: true
size: 16:9
header: "手法"
footer: "推論は使い捨て。残るのは検証済みの状態だけ"
style: |
  section {
    background-color: #fdfdfe;
    background-image:
      repeating-linear-gradient(115deg, rgba(255,255,255,0.05) 0 2px, rgba(255,255,255,0) 2px 14px),
      linear-gradient(115deg, rgba(14,40,65,0.97) 0%, rgba(21,96,130,0.93) 38%, rgba(15,158,213,0.8) 62%, rgba(21,96,130,0.5) 80%, rgba(255,255,255,0) 97%);
    background-size: 100% 84px, 100% 84px;
    background-repeat: no-repeat;
    border-bottom: none;
    color: #14202e;
    font-family: "Yu Gothic", "Meiryo", "Hiragino Kaku Gothic ProN", sans-serif;
    font-size: 25px;
    line-height: 1.5;
    padding: 108px 56px 76px 56px;
    box-shadow: inset 0 -2px 0 rgba(15,158,213,0);
  }
  header {
    position: absolute; top: 20px; left: 44px;
    color: #ffffff; font-size: 27px; font-weight: 800; letter-spacing: 2px;
  }
  footer {
    position: absolute; left: 56px; right: 56px; bottom: 20px;
    border-top: 2px solid transparent;
    border-image: linear-gradient(90deg, #156082, rgba(185,198,214,0.4)) 1;
    padding-top: 9px;
    color: #0033cc; font-size: 21px; font-weight: 700;
  }
  footer::before { content: "■ "; color: #0f9ed5; font-size: 15px; vertical-align: 3px; }
  section::after { color: #333333; font-size: 16px; font-weight: 700; }
  h1 { color: #156082; font-size: 27px; font-weight: 800; text-align: left; letter-spacing: 1px; margin: 0 0 2px 0; }
  h2 { color: #14202e; font-size: 31px; font-weight: 800; text-align: center; margin: 4px 0 16px 0; border: none; }
  h2::after {
    content: ""; display: block; width: 64px; height: 4px; border-radius: 2px;
    background: linear-gradient(90deg, #156082, #0f9ed5);
    margin: 10px auto 0 auto;
  }
  strong { color: #0033cc; }
  .red { color: #c81e3a; font-weight: 800; }
  table { font-size: 21px; margin: 0 auto; border-collapse: separate; border-spacing: 0; }
  th { background: #d9e4f2; color: #14202e; font-weight: 800; border-bottom: 2.5px solid #0e2841; }
  td, th { border: 1px solid #b9c6d6; padding: 5px 12px; }
  tr:nth-child(even) td { background: #f4f8fc; }
  .src {
    font-size: 15px; color: #666666; margin-top: 12px;
    border-left: 3.5px solid #156082; padding-left: 9px;
  }
  .point {
    background: #f7f0dc; color: #6e5f1e; font-weight: 700;
    padding: 13px 20px 13px 16px; margin-top: 16px;
    border-left: 6px solid #c9a227; border-radius: 0 10px 10px 0;
  }
---

## 状態遷移の作法（§3.2）

モデルは現在の文脈 $(P, \Sigma_t, O_t)$ から3つを生成する：

$$(R_t,\ \Delta\Sigma_t,\ a_t)$$

| 出力 | 意味 | 行く末 |
|---|---|---|
| $R_t$ | 多段階の推論過程（CoT） | 遷移が適用されたら**永久に破棄** |
| $\Delta\Sigma_t$ | 状態更新（JSON辞書：キーの変更と削除） | 検証後に状態へマージ |
| $a_t$ | 実行する行動 | 環境で実行 |

状態の更新式： $\Sigma_{t+1} = \Sigma_t \oplus \Delta\Sigma_t$（$\oplus$ は辞書マージ、**null は「削除」**）

<div class="point">ステップ内の推論は生成中は完全に保持される。捨てるのは「次への持ち越し」だけ。</div>

<div class="src">根拠：§3.2 式(3)(4)</div>
