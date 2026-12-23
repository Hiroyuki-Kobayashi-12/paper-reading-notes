---
marp: true
theme: default
paginate: true
size: 16:9
header: "手法"
footer: "検証を通過した更新だけが、次の入力になる"
style: |
  section {
    background-color: #fdfdfe;
    background-image:
      repeating-linear-gradient(115deg, rgba(255,255,255,0.05) 0 2px, rgba(255,255,255,0) 2px 14px),
      linear-gradient(115deg, rgba(14,40,65,0.97) 0%, rgba(21,96,130,0.93) 38%, rgba(15,158,213,0.8) 62%, rgba(21,96,130,0.5) 80%, rgba(255,255,255,0) 97%);
    background-size: 100% 84px, 100% 84px;
    background-repeat: no-repeat;
    color: #14202e;
    font-family: "Yu Gothic", "Meiryo", "Hiragino Kaku Gothic ProN", sans-serif;
    font-size: 25px;
    line-height: 1.7;
    padding: 90px 56px 70px 56px;
  }
  li { margin-bottom: 8px; }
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
  h2 { color: #14202e; font-size: 36px; font-weight: 800; text-align: left; margin: 2px 0 20px 0; border: none; }
  h2::after {
    content: ""; display: block; width: 64px; height: 4px; border-radius: 2px;
    background: linear-gradient(90deg, #156082, #0f9ed5);
    margin: 12px 0 0 0;
  }
  strong { color: #0033cc; }
  .src {
    font-size: 15px; color: #666666; margin-top: 18px;
    border-left: 3.5px solid #156082; padding-left: 9px;
  }
  .lane { display: flex; align-items: stretch; gap: 9px; margin: 19px 0; }
  .tag {
    flex: 0 0 96px; display: flex; align-items: center; justify-content: center;
    background: #0e2841; color: #ffffff; font-size: 18px; font-weight: 800;
    border-radius: 8px; letter-spacing: 1px; text-align: center;
  }
  .tag.llm { background: #156082; }
  .tag.env { background: #5b7a8c; }
  .box {
    flex: 1; border: 2px solid #156082; background: #eaf2fa; color: #0e2841;
    font-weight: 700; text-align: center; padding: 13px 6px; font-size: 21px;
    border-radius: 10px; box-shadow: 0 1.5px 4px rgba(14,40,65,0.13);
  }
  .box.dark { background: linear-gradient(135deg, #0e2841, #156082); border-color: #0e2841; color: #ffffff; }
  .num {
    display: inline-flex; align-items: center; justify-content: center;
    width: 25px; height: 25px; border-radius: 50%;
    background: #0f9ed5; color: #ffffff; font-size: 16px; font-weight: 800;
    margin-right: 6px; vertical-align: 2px;
  }
  .box.dark .num { background: #ffd166; color: #0e2841; }
  .arrow { align-self: center; color: #156082; font-size: 24px; font-weight: 800; }
  .discard {
    flex: 1; border: 2px dashed #9aa7b4; background: #f4f6f8; color: #66707c;
    font-weight: 700; text-align: center; padding: 10px 6px; font-size: 21px; border-radius: 10px;
  }
  .loop {
    margin-top: 20px; background: #eef6fb; border: 1.5px solid #b9d6ea; border-radius: 10px;
    color: #0e4da4; font-weight: 800; font-size: 21px; text-align: center; padding: 8px 10px;
  }
---

## 図で見る：実行サイクルの1周

<div class="lane">
<div class="tag env">環境</div>
<div class="box"><span class="num">1</span>観測 O<sub>t</sub> が届く</div>
<div class="arrow">→</div>
<div class="box"><span class="num">6</span>行動 a<sub>t</sub> を実行</div>
<div class="discard">推論 R<sub>t</sub> は残らない</div>
</div>

<div class="lane">
<div class="tag">ランタイム</div>
<div class="box"><span class="num">2</span>プロンプト構築 (P, Σ<sub>t</sub>, O<sub>t</sub>)</div>
<div class="arrow">→</div>
<div class="box dark"><span class="num">4</span>検証（決定的に判定）</div>
<div class="arrow">→</div>
<div class="box dark"><span class="num">5</span>状態更新 Σ<sub>t+1</sub> = Σ<sub>t</sub> ⊕ ΔΣ<sub>t</sub></div>
</div>

<div class="lane">
<div class="tag llm">LLM</div>
<div class="box"><span class="num">3</span>生成 (R<sub>t</sub>, ΔΣ<sub>t</sub>, a<sub>t</sub>)</div>
<div class="arrow">→</div>
<div class="box">検証が通らなければ差し戻し（ロールバック＋リトライ）</div>
</div>

<div class="loop">↩ 次の周へ持ち越されるのは、更新された状態 Σ<sub>t+1</sub> だけ</div>

<div class="src">根拠：§3 Algorithm 1、§7（担当の色分けと番号は本デッキ著者による図解上の工夫）</div>
