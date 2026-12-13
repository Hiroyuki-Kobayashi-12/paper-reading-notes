# Appendix C Mechanics of Selective SSMs（付録C 選択的SSMの仕組み）

## 原文（English）

### Proof of Theorem 1.

Consider a selective SSM (Algorithm 2) with $N=1,\bm{A}=-1,\bm{B}=1,s_{\Delta}=\mathsf{Linear}(x),\tau_{\Delta}=\mathsf{softplus}$.
The corresponding continuous-time SSM (1) is

$$h(t)=-h(t)+x(t)$$

which is also called a *leaky integrator*.

The discretization step size is

$$\begin{aligned}
\Delta_{t} &= \tau_{\Delta}(\mathsf{Parameter}+s_{\Delta}(x_{t})) \\
&= \mathsf{softplus}(\mathsf{Parameter}+\mathsf{Linear}(x_{t})) \\
&= \mathsf{softplus}(\mathsf{Linear}(x_{t}))
\end{aligned}$$

where we observe that the parameter can be viewed as a learnable bias and folded into the linear projection.

Now applying the zero-order hold (ZOH) discretization formulas:

$$\begin{aligned}
\overline{\bm{A}}_{t} &= \exp(\Delta\bm{A})=\frac{1}{1+\exp(\mathsf{Linear}(x_{t}))}=\sigma(-\mathsf{Linear}(x_{t})) \\
&= 1-\sigma(\mathsf{Linear}(x_{t})) \\
\overline{\bm{B}}_{t} &= (\Delta\bm{A})^{-1}(\exp(\Delta\bm{A})-\bm{I})\cdot\Delta\bm{B}=-(\exp(\Delta\bm{A})-\bm{I})=1-\overline{\bm{A}} \\
&= \sigma(\mathsf{Linear}(x_{t})).
\end{aligned}$$

Thus the final discrete recurrence (2a) is

$$\begin{aligned}
g_{t} &= \sigma(\mathsf{Linear}(x_{t})) \\
h_{t} &= (1-g_{t})h_{t-1}+g_{t}x_{t}
\end{aligned}$$

as desired. ∎

## 直訳

### 定理1の証明。

$N=1,\bm{A}=-1,\bm{B}=1,s_{\Delta}=\mathsf{Linear}(x),\tau_{\Delta}=\mathsf{softplus}$ である選択的SSM（Algorithm 2）を考える。
対応する連続時間SSM（式(1)）は

$$h(t)=-h(t)+x(t)$$

であり、これは *leaky integrator*（漏れ積分器）とも呼ばれる。

離散化ステップサイズは

$$\begin{aligned}
\Delta_{t} &= \tau_{\Delta}(\mathsf{Parameter}+s_{\Delta}(x_{t})) \\
&= \mathsf{softplus}(\mathsf{Parameter}+\mathsf{Linear}(x_{t})) \\
&= \mathsf{softplus}(\mathsf{Linear}(x_{t}))
\end{aligned}$$

である。ここで、そのパラメータは学習可能なバイアスとみなして線形射影に畳み込むことができることに注意する。

次に、零次ホールド（zero-order hold, ZOH）の離散化公式を適用すると、

$$\begin{aligned}
\overline{\bm{A}}_{t} &= \exp(\Delta\bm{A})=\frac{1}{1+\exp(\mathsf{Linear}(x_{t}))}=\sigma(-\mathsf{Linear}(x_{t})) \\
&= 1-\sigma(\mathsf{Linear}(x_{t})) \\
\overline{\bm{B}}_{t} &= (\Delta\bm{A})^{-1}(\exp(\Delta\bm{A})-\bm{I})\cdot\Delta\bm{B}=-(\exp(\Delta\bm{A})-\bm{I})=1-\overline{\bm{A}} \\
&= \sigma(\mathsf{Linear}(x_{t})).
\end{aligned}$$

となる。したがって、最終的な離散漸化式（式(2a)）は

$$\begin{aligned}
g_{t} &= \sigma(\mathsf{Linear}(x_{t})) \\
h_{t} &= (1-g_{t})h_{t-1}+g_{t}x_{t}
\end{aligned}$$

となり、示すべきことが示された。∎

## 章まとめ

- 本付録は定理1の証明であり、$N=1$、$\bm{A}=-1$、$\bm{B}=1$、$s_{\Delta}=\mathsf{Linear}(x)$、$\tau_{\Delta}=\mathsf{softplus}$ という最も単純な設定の選択的SSMが、古典的なゲーティング付き漸化式に帰着することを示す。
- 対応する連続時間SSMは leaky integrator（漏れ積分器）である。なお arXiv HTML版では左辺が $h(t)$ と表示されているが、式(1a) の形から微分（$\dot{h}(t)$ 相当）を表すものである。
- $\Delta_t=\mathsf{softplus}(\mathsf{Linear}(x_t))$ と置くと、ZOH離散化により $\overline{\bm{A}}_t=1-\sigma(\mathsf{Linear}(x_t))$、$\overline{\bm{B}}_t=\sigma(\mathsf{Linear}(x_t))$ となる。ここで $\sigma$ はシグモイド関数である。
- 結果として $g_t=\sigma(\mathsf{Linear}(x_t))$、$h_t=(1-g_t)h_{t-1}+g_t x_t$ という、入力依存ゲート $g_t$ による「過去の保持（$1-g_t$）と現在入力の取り込み（$g_t$）」の凸結合の形が得られる。すなわち、選択的SSMの離散化ステップ $\Delta$ の入力依存性は、RNNのゲーティング機構と本質的に同じ働きをすることが示される。
