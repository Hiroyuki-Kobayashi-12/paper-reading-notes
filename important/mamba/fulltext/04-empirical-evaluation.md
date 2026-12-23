# 4 Empirical Evaluation（実験的評価）

## 原文（English）

In Section 4.1 we test Mamba's ability to solve the two synthetic tasks motivated in Section 3.1. We then evaluate on three domains, each evaluated on autoregressive pretraining as well as downstream tasks.

- Section 4.2: language model pretraining (scaling laws), and zero-shot downstream evaluation.
- Section 4.3: DNA sequence pretraining, and fine-tuning on a long-sequence classification task.
- Section 4.4: audio waveform pretraining, and the quality of autoregressively generated speech clips.

Finally, Section 4.5 shows Mamba's computational efficiency at both training and inference time, and Section 4.6 ablates various components of the architecture and selective SSMs.

### 4.1 Synthetic Tasks

Full experiment details for these tasks including task details and training protocol are in Section E.1.

#### 4.1.1 Selective Copying

The Copying task is one of the most well-studied synthetic tasks for sequence modeling, originally designed to test the memorization abilities of recurrent models. As discussed in Section 3.1, LTI SSMs (linear recurrences and global convolutions) can easily solve this task by only keeping track of time instead of reasoning about the data; for example, by constructing a convolution kernel of exactly the right length (Figure 2). This was explicitly validated in earlier work on global convolutions (Romero et al., 2021). The Selective Copying task prevents this shortcut by randomizing the spacing between tokens. Note that this task has been introduced before as the Denoising task (Jing et al., 2019).

Note that many previous works argue that adding architecture gating (multiplicative interactions) can endow models with "data-dependence" and solve related tasks (Dao et al., 2023; Poli et al., 2023). However, we find this explanation insufficient intuitively because such gating does not interact along the sequence axis, and cannot affect the spacing between tokens. In particular architecture gating is not an instance of a selection mechanism (Appendix A).

Figure 5 confirms that gated architectures such as H3 and Mamba only partially improve performance, while the selection mechanism (modifying S4 to S6) easily solves this task, particularly when combined with these more powerful architectures.

**Figure 4: (Selective Copying.) Accuracy for combinations of architectures and inner sequence layers.**

| Model | Arch. | Layer | Acc. |
|---|---|---|---|
| S4 | No gate | S4 | 18.3 |
| - | No gate | S6 | 97.0 |
| H3 | H3 | S4 | 57.0 |
| Hyena | H3 | Hyena | 30.1 |
| - | H3 | S6 | 99.7 |
| - | Mamba | S4 | 56.4 |
| - | Mamba | Hyena | 28.4 |
| Mamba | Mamba | S6 | 99.8 |

#### 4.1.2 Induction Heads

Induction heads (Olsson et al., 2022) is a simple task from the mechanistic interpretability lens (Elhage et al., 2021) that is surprisingly predictive of the in-context learning ability of LLMs. It requires models to perform associative recall and copy: for example, if the model has seen a bigram such as "Harry Potter" in the sequence, then the next time "Harry" appears in the same sequence, the model should be able to predict "Potter" by copying from history.

**Dataset.** We train a 2-layer model on the induction heads task at sequence length $256$, with a vocab size of $16$, which is comparable to prior work on this task (Dao et al., 2023) but with longer sequences. We additionally investigate generalization and extrapolation abilities by evaluating on a range of sequence lengths from $2^{6}=64$ up to $2^{20}=1048576$ at test time.

**Models.** Following established work on induction heads, we use 2 layer models, which allows attention to mechanistically solve the induction heads task (Olsson et al., 2022). We test both multi-head attention (8 heads, with various positional encodings) and SSM variants. We use a model dimension $D$ of $64$ for Mamba and $128$ for the other models.

**Results.** Figure 5 shows that Mamba—or more precisely, its selective SSM layer—has the ability to solve the task perfectly because of its ability to selectively remember the relevant token while ignoring everything else in between. It generalizes perfectly to million-length sequences, or $4000\times$ longer than it saw during training, while no other method goes beyond $2\times$.

Out of positional encoding variants for attention models, xPos (which was designed for length extrapolation) is slightly better than the others; also note that all attention models were only tested up to sequence length $2^{14}=16384$ due to memory limitations. Out of other SSMs, H3 and Hyena are similar, contrary to the findings in Poli et al. (2023).

**Figure 5: (Induction Heads.) Models are trained on sequence length $2^{8}=256$, and tested on increasing sequence lengths of $2^{6}=64$ up to $2^{20}=1048576$. Full numbers in Table 3.**

### 4.2 Language Modeling

We evaluate the Mamba architecture on standard autoregressive language modeling against other architectures, on both pretraining metrics (perplexity) and zero-shot evaluations. We set the model sizes (depth and width) to mirror GPT3 specifications. We use the Pile dataset (Gao et al., 2020), and follow the training recipe described in Brown et al. (2020). All training details are in Section E.2.

#### 4.2.1 Scaling Laws

For baselines, we compare against the standard Transformer architecture (GPT3 architecture), as well as the strongest Transformer recipe we know of (here referred to as Transformer++), based on the PaLM and LLaMa architectures (e.g. rotary embedding, SwiGLU MLP, RMSNorm instead of LayerNorm, no linear bias, and higher learning rates). We also compare against other recent subquadratic architectures (Figure 6). All model details are in Section E.2.

Figure 6 shows scaling laws under the standard Chinchilla (Hoffmann et al., 2022) protocol, on models from $\approx 125M$ to $\approx 1.3B$ parameters. Mamba is the first attention-free model to match the performance of a very strong Transformer recipe (Transformer++) that has now become standard, particularly as the sequence length grows. (We note that full results on context length 8k are missing for the RWKV and RetNet baselines, prior strong recurrent models that can also be interpreted as SSMs, because of a lack of efficient implementations leading to out-of-memory or unrealistic computation requirements.)

**Figure 6: (Scaling Laws.) Models of size $\approx 125M$ to $\approx 1.3B$ parameters, trained on the Pile. Mamba scales better than all other attention-free models and is the first to match the performance of a very strong "Transformer++" recipe that has now become standard, particularly as the sequence length grows.**

#### 4.2.2 Downstream Evaluations

Table 1 shows the performance of Mamba on a range of popular downstream zero-shot evaluation tasks. We compare against the most well-known open source models at these sizes, most importantly Pythia (Biderman et al., 2023) and RWKV (Peng et al., 2023) which were trained with the same tokenizer, dataset, and training length (300B tokens) as our models. (Note that Mamba and Pythia are trained with context length 2048, while RWKV was trained with context length 1024.)

**Table 1: (Zero-shot Evaluations.) Best results for each size in bold. We compare against open source LMs with various tokenizers, trained for up to 300B tokens. Pile refers to the validation split, comparing only against models trained on the same dataset and tokenizer (GPT-NeoX-20B). For each model size, Mamba is best-in-class on every single evaluation result, and generally matches baselines at twice the model size.**

| Model | Token. | Pile ppl $\downarrow$ | LAMBADA ppl $\downarrow$ | LAMBADA acc $\uparrow$ | HellaSwag acc $\uparrow$ | PIQA acc $\uparrow$ | Arc-E acc $\uparrow$ | Arc-C acc $\uparrow$ | WinoGrande acc $\uparrow$ | Average acc $\uparrow$ |
|---|---|---|---|---|---|---|---|---|---|---|
| Hybrid H3-130M | GPT2 | — | 89.48 | 25.77 | 31.7 | 64.2 | 44.4 | 24.2 | 50.6 | 40.1 |
| Pythia-160M | NeoX | 29.64 | 38.10 | 33.0 | 30.2 | 61.4 | 43.2 | 24.1 | 51.9 | 40.6 |
| Mamba-130M | NeoX | 10.56 | 16.07 | 44.3 | 35.3 | 64.5 | 48.0 | 24.3 | 51.9 | 44.7 |
| Hybrid H3-360M | GPT2 | — | 12.58 | 48.0 | 41.5 | 68.1 | 51.4 | 24.7 | 54.1 | 48.0 |
| Pythia-410M | NeoX | 9.95 | 10.84 | 51.4 | 40.6 | 66.9 | 52.1 | 24.6 | 53.8 | 48.2 |
| Mamba-370M | NeoX | 8.28 | 8.14 | 55.6 | 46.5 | 69.5 | 55.1 | 28.0 | 55.3 | 50.0 |
| Pythia-1B | NeoX | 7.82 | 7.92 | 56.1 | 47.2 | 70.7 | 57.0 | 27.1 | 53.5 | 51.9 |
| Mamba-790M | NeoX | 7.33 | 6.02 | 62.7 | 55.1 | 72.1 | 61.2 | 29.5 | 56.1 | 57.1 |
| GPT-Neo 1.3B | GPT2 | — | 7.50 | 57.2 | 48.9 | 71.1 | 56.2 | 25.9 | 54.9 | 52.4 |
| Hybrid H3-1.3B | GPT2 | — | 11.25 | 49.6 | 52.6 | 71.3 | 59.2 | 28.1 | 56.9 | 53.0 |
| OPT-1.3B | OPT | — | 6.64 | 58.0 | 53.7 | 72.4 | 56.7 | 29.6 | 59.5 | 55.0 |
| Pythia-1.4B | NeoX | 7.51 | 6.08 | 61.7 | 52.1 | 71.0 | 60.5 | 28.5 | 57.2 | 55.2 |
| RWKV-1.5B | NeoX | 7.70 | 7.04 | 56.4 | 52.5 | 72.4 | 60.5 | 29.4 | 54.6 | 54.3 |
| Mamba-1.4B | NeoX | 6.80 | 5.04 | 64.9 | 59.1 | 74.2 | 65.5 | 32.8 | 61.5 | 59.7 |
| GPT-Neo 2.7B | GPT2 | — | 5.63 | 62.2 | 55.8 | 72.1 | 61.1 | 30.2 | 57.6 | 56.5 |
| Hybrid H3-2.7B | GPT2 | — | 7.92 | 55.7 | 59.7 | 73.3 | 65.6 | 32.3 | 61.4 | 58.0 |
| OPT-2.7B | OPT | — | 5.12 | 63.6 | 60.6 | 74.8 | 60.8 | 31.3 | 61.0 | 58.7 |
| Pythia-2.8B | NeoX | 6.73 | 5.04 | 64.7 | 59.3 | 74.0 | 64.1 | 32.9 | 59.7 | 59.1 |
| RWKV-3B | NeoX | 7.00 | 5.24 | 63.9 | 59.6 | 73.7 | 67.8 | 33.1 | 59.6 | 59.6 |
| Mamba-2.8B | NeoX | 6.22 | 4.23 | 69.2 | 66.1 | 75.2 | 69.7 | 36.3 | 63.5 | 63.3 |
| GPT-J-6B | GPT2 | – | 4.10 | 68.3 | 66.3 | 75.4 | 67.0 | 36.6 | 64.1 | 63.0 |
| OPT-6.7B | OPT | – | 4.25 | 67.7 | 67.2 | 76.3 | 65.6 | 34.9 | 65.5 | 62.9 |
| Pythia-6.9B | NeoX | 6.51 | 4.45 | 67.1 | 64.0 | 75.2 | 67.3 | 35.5 | 61.3 | 61.7 |
| RWKV-7.4B | NeoX | 6.31 | 4.38 | 67.2 | 65.5 | 76.1 | 67.8 | 37.5 | 61.0 | 62.5 |

### 4.3 DNA Modeling

Motivated by the success of large language models, there has been recent exploration into using the foundation model paradigm for genomics. DNA has been likened to language in that it consists of sequences of discrete tokens with a finite vocabulary. It is also known for requiring long-range dependencies to model (Avsec et al., 2021). We investigate Mamba as a FM backbone for pretraining and fine-tuning in the same setting as recent works on long-sequence models for DNA (Nguyen et al., 2023). In particular, we focus on two explorations of scaling laws across model size and sequence length (Figure 7), and a difficult downstream synthetic classification task requiring long context (Figure 9).

For pretraining, we largely follow a standard causal language modeling (next token prediction) setup for the training and model details (see also Section E.2). For the dataset, we largely follow the setup of HyenaDNA (Nguyen et al., 2023), which uses the HG38 dataset for pretraining consisting of a single human genome with about 4.5 billion tokens (DNA base pairs) in the training split.

#### 4.3.1 Scaling: Model Size

In this experiment, we investigate the scaling properties of genomics foundation models with various model backbones (Figure 7 Left).

**Training.** To advantage the baselines, we train on a short sequence length of $1024$; as shown in Section 4.3.2, we expect results to favor Mamba even more at longer sequence lengths. We fix a global batch size of $1024$, for a total of $2^{20}\approx 1M$ tokens per batch. Models were trained for $10K$ gradient steps for a total of $10B$ tokens.

**Results.** Figure 7 (Left) shows that Mamba's pretraining perplexity improves smoothly with model size, and that Mamba scales better than both HyenaDNA and Transformer++. For example, at the largest model size of $\approx 40M$ parameters, the curve shows that Mamba can match the Transformer++ and HyenaDNA models with roughly $3\times$ to $4\times$ fewer parameters.

#### 4.3.2 Scaling: Context Length

In the next DNA experiment, we investigate the scaling properties of models with respect to sequence length. We only compare the HyenaDNA and Mamba models, as quadratic attention becomes prohibitively expensive at longer sequence lengths. We pretrain models on sequence lengths $2^{10}=1024$, $2^{12}=4096$, $2^{14}=16384$, $2^{16}=65536$, $2^{18}=262144$, $2^{20}=1048576$. We fix a model size of 6 layers by width $128$ (about 1.3M-1.4M parameters). Models were trained for $20K$ gradient steps for a total of $\approx 330B$ tokens. The longer sequence lengths used sequence length warmup similar to (Nguyen et al., 2023).

**Results.** Figure 7 (Right) shows that Mamba is able to make use of longer context even up to extremely long sequences of length 1M, and its pretraining perplexity improves as the context increases. On the other hand, the HyenaDNA model gets worse with sequence length. This is intuitive from the discussion in Section 3.5 on properties of the selection mechanism. In particular, LTI models cannot selectively ignore information; from a convolutional perspective, a very long convolution kernel is aggregating all information across a long sequence which may be very noisy. Note that while HyenaDNA claims to improve with longer context, their results do not control for computation time.

#### 4.3.3 Synthetic Species Classification

We evaluate models on a downstream task of classifying between 5 different species by randomly sampling a contiguous segment of their DNA. This task is adapted from HyenaDNA, which used the species $\{\texttt{human},\texttt{lemur},\texttt{mouse},\texttt{pig},\texttt{hippo}\}$. We modify the task to be significantly more challenging by classifying between the five great apes species $\{\texttt{human},\texttt{chimpanzee},\texttt{gorilla},\texttt{orangutan},\texttt{bonobo}\}$, which are known to share 99% of their DNA.

**Figure 7: (DNA Scaling Laws.) Pretraining on the HG38 (human genome) dataset. (Left) Fixing short context length $2^{10}=1024$ and increasing size from $\approx 200K$ to $\approx 40M$ parameters, Mamba scales better than baselines. (Right) Fixing model size and increasing sequence lengths while keeping tokens/batch and total training tokens fixed. Unlike baselines, the selection mechanism of Mamba facilitates better performance with increasing context length.**

**Figure 8: (Great Apes DNA Classification.) Accuracy after fine-tuning on sequences of length $2^{10}=1024$ up to $2^{20}=1048576$ using pretrained models of the same context length. Numerical results in Table 5.**

**Figure 9: (Audio Pretraining.) Mamba improves performance over prior state-of-the-art (Sashimi) in autoregressive audio modeling, while improving up to minute-long context or million-length sequences (controlling for computation).**

### 4.4 Audio Modeling and Generation

For the audio waveform modality, we compare primarily to the SaShiMi architecture and training protocols (Goel et al., 2022).

This model comprises:

1. a U-Net backbone with two stages of pooling by a factor $p$ that doubles the model dimension $D$ per stage,
2. alternating S4 and MLP blocks in each stage.

We consider replacing the S4+MLP blocks with Mamba blocks.

Experiment details are in Section E.4.

#### 4.4.1 Long-Context Autoregressive Pretraining

We evaluate pretraining quality (autoregressive next-sample prediction) on YouTubeMix (DeepSound, 2017), a standard piano music dataset used by prior work consisting of $4$ hours of solo piano music, sampled at a rate of 16000 Hz. Pretraining details largely follow the standard language modeling setup (Section 4.2). Figure 9 evaluates the effect of increasing training sequence lengths from $2^{13}=8192$ to $2^{20}\approx 10^{6}$, while keeping computation fixed.

(There are some slight edge cases to the way the data is curated, which may lead to kinks in the scaling curves. For example, only minute-long clips were available so the maximum sequence length is actually bounded by $60s\cdot 16000Hz=960000$.)

Both Mamba and the SaShiMi (S4+MLP) baseline improve consistently with longer context lengths; Mamba is better throughout, and the gap widens at longer lengths. The main metric is bits per byte (BPB), which is a constant factor $\log(2)$ of the standard negative log-likelihood (NLL) loss for pretraining other modalities.

We note one important detail: this is the only experiment in this paper in which we switched from the real parameterization to complex (Section 3.6). We show additional ablations in Section E.4.

#### 4.4.2 Autoregressive Speech Generation

SC09 is a benchmark speech generation dataset (Warden, 2018; Donahue et al., 2019), consisting of $1$-second clips sampled at 16000 Hz of the digits "zero" through "nine" with highly variable characteristics. We largely follow the autoregressive training setup and generation protocol of Goel et al. (2022).

Figure 11 shows automated metrics of the Mamba-UNet model compared to a variety of baselines from Goel et al. (2022): WaveNet (Oord et al., 2016), SampleRNN (Mehri et al., 2017), WaveGAN (Donahue et al., 2019), DiffWave (Kong et al., 2021), and SaShiMi. A small Mamba model outperforms the state-of-the-art (and much larger) GAN- and diffusion- based models. A larger model parameter-matched to the baselines further improves on fidelity metrics dramatically.

Figure 11 takes the small Mamba model and investigates combinations of different architectures for the outer stages and center stage. It shows that Mamba is consistently better than S4+MLP in the outer blocks, and Mamba $>$ S4+MLP $>$ MHA+MLP in the center blocks.

**Figure 10: (SC09) Automated metrics for unconditional generation on a challenging dataset of fixed-length speech clips. (Top to Bottom) Autoregressive baselines, non-autoregressive baselines, Mamba, and dataset metrics.**

| Model | Params | NLL $\downarrow$ | FID $\downarrow$ | IS $\uparrow$ | mIS $\uparrow$ | AM $\downarrow$ |
|---|---|---|---|---|---|---|
| SampleRNN | 35.0M | 2.042 | 8.96 | 1.71 | 3.02 | 1.76 |
| WaveNet | 4.2M | 1.925 | 5.08 | 2.27 | 5.80 | 1.47 |
| SaShiMi | 5.8M | 1.873 | 1.99 | 5.13 | 42.57 | 0.74 |
| WaveGAN | 19.1M | - | 2.03 | 4.90 | 36.10 | 0.80 |
| DiffWave | 24.1M | - | 1.92 | 5.26 | 51.21 | 0.68 |
| + SaShiMi | 23.0M | - | 1.42 | 5.94 | 69.17 | 0.59 |
| Mamba | 6.1M | 1.852 | 0.94 | 6.26 | 88.54 | 0.52 |
| Mamba | 24.3M | 1.860 | 0.67 | 7.33 | 144.9 | 0.36 |
| Train | - | - | $0.00$ | $8.56$ | $292.5$ | $0.16$ |
| Test | - | - | $0.02$ | $8.33$ | $257.6$ | $0.19$ |

**Figure 11: (SC09 Model Ablations) Models with 6M parameters. In SaShiMi's U-Net backbone, there are 8 center blocks operating on sequence length $1000$, sandwiched on each side by 8 outer blocks on sequence length $4000$, sandwiched by 8 outer blocks on sequence length $16000$ (40 blocks total). The architecture of the 8 center blocks are ablated independently of the rest. Note that Transformers (MHA+MLP) were not tested in the more important outer blocks because of efficiency constraints.**

| Outer | Center | NLL $\downarrow$ | FID $\downarrow$ | IS $\uparrow$ | mIS $\uparrow$ | AM $\downarrow$ |
|---|---|---|---|---|---|---|
| S4+MLP | MHA+MLP | 1.859 | 1.45 | 5.06 | 47.03 | 0.70 |
| S4+MLP | S4+MLP | 1.867 | 1.43 | 5.42 | 53.54 | 0.65 |
| S4+MLP | Mamba | 1.859 | 1.42 | 5.71 | 56.51 | 0.64 |
| Mamba | MHA+MLP | 1.850 | 1.37 | 5.63 | 58.23 | 0.62 |
| Mamba | S4+MLP | 1.853 | 1.07 | 6.05 | 73.34 | 0.55 |
| Mamba | Mamba | 1.852 | 0.94 | 6.26 | 88.54 | 0.52 |

### 4.5 Speed and Memory Benchmarks

We benchmark the speed of the SSM scan operation (state expansion $N=16$), as well as the end-to-end inference throughput of Mamba, in Figure 12. Our efficient SSM scan is faster than the best attention implementation that we know of (FlashAttention-2 (Dao, 2024)) beyond sequence length 2K, and up to 20-40 $\times$ faster than a standard scan implementation in PyTorch. Mamba achieves 4-5 $\times$ higher inference throughput than a Transformer of similar size, since without the KV cache it can use much higher batch sizes. For example, a Mamba-6.9B (untrained) would have higher inference throughput than a $5\times$ smaller Transformer-1.3B. Details in Section E.5, which additionally includes a benchmark of memory consumption.

**Figure 12: (Efficiency Benchmarks.) (Left) Training: our efficient scan is $40\times$ faster than a standard implementation. (Right) Inference: as a recurrent model, Mamba can achieve $5\times$ higher throughput than Transformers.**

### 4.6 Model Ablations

We perform a series of detailed ablations on components of our model, focusing on the setting of language modeling with size $\approx 350$M models at Chinchilla token counts (same setting as Figure 6).

#### 4.6.1 Architecture

Table 2 investigates the effects of the architecture (block) and its inner SSM layer (Figure 3). We find that

- Among previous non-selective (LTI) SSMs, which are equivalent to global convolutions, performance is very similar.
- Replacing the complex-valued S4 variant from previous work with a real-valued one does not affect performance much, suggesting that (at least for LM) real-valued SSMs may be a better choice when accounting for hardware efficiency.
- Replacing any of these with a selective SSM (S6) significantly improves performance, validating the motivation of Section 3.
- The Mamba architecture performs similarly to the H3 architecture (and seems slightly better when using a selective layer).

We also investigate interleaving the Mamba block with other blocks such as MLP (a traditional architecture) MHA (a hybrid attention architecture) in Section E.2.2.

#### 4.6.2 Selective SSM

Figure 14 ablates the selective SSM layer by considering different combinations of selective $\Delta$, $\bm{B}$, and $\bm{C}$ parameters (Algorithm 2), showing that $\Delta$ is the most important parameter due to its connection to RNN gating (Theorem 1).

Figure 14 considers different initializations of the SSM, which have been shown to make a large difference in some data modalities and settings (Gu et al., 2022; Gu et al., 2022a). On language modeling, we find that simpler real-valued diagonal initializations (S4D-Real, row 3) instead of more standard complex-valued parameterizations (S4D-Lin, row 1) perform better. Random initializations also work well, consistent with findings from prior work (Mehta et al., 2023).

Figure 16 and Figure 16 consider varying the dimension of the $\Delta$ and $(\bm{B},\bm{C})$ projections respectively. Changing them from static to selective provides the most benefit, while increasing the dimensions further generally improves performance modestly with a small increase in parameter count.

**Table 2: (Ablations: Architecture and SSM layer.) The Mamba block performs similarly to H3 while being simpler. In the inner layer, there is little difference among different parameterizations of LTI models, while selective SSMs (S6) provide a large improvement. More specifically, the S4 (real) variant is S4D-Real and the S4 (complex) variant is S4D-Lin.**

| Model | Arch. | SSM Layer | Perplexity |
|---|---|---|---|
| Hyena | H3 | Hyena | $10.24$ |
| H3 | H3 | S4 (complex) | $10.30$ |
| - | H3 | S4 (real) | $10.34$ |
| - | H3 | S6 | $\mathbf{8.95}$ |
| - | Mamba | Hyena | $10.75$ |
| - | Mamba | S4 (complex) | $10.54$ |
| - | Mamba | S4 (real) | $10.56$ |
| Mamba | Mamba | S6 | $\mathbf{8.69}$ |

**Figure 13: (Ablations: Selective parameters.) $\Delta$ is the most important parameter (Theorem 1), but using multiple selective parameters together synergizes.**

| Selective $\Delta$ | Selective $\bm{B}$ | Selective $\bm{C}$ | Perplexity |
|---|---|---|---|
| ✗ | ✗ | ✗ | 10.93 |
| ✗ | ✓ | ✗ | 10.15 |
| ✗ | ✗ | ✓ | 9.98 |
| ✓ | ✗ | ✗ | 9.81 |
| ✓ | ✓ | ✓ | 8.71 |

**Figure 14: (Ablations: Parameterization of $\bm{A}$.) The more standard initializations based on S4D-Lin (Gu et al., 2022a) perform worse than S4D-Real or a random initialization, when the SSM is selective.**

| $\bm{A}_{n}$ Initialization | Field | Perplexity |
|---|---|---|
| $\bm{A}_{n}=-\frac{1}{2}+ni$ | Complex | 9.16 |
| $\bm{A}_{n}=-1/2$ | Real | 8.85 |
| $\bm{A}_{n}=-(n+1)$ | Real | 8.71 |
| $\bm{A}_{n}\sim\exp(\mathcal{N}(0,1))$ | Real | 8.71 |

**Figure 15: (Ablations: Expressivity of $\Delta$.) The selection mechanism of $\Delta$ constructs it with a projection of the input. Projecting it even to dim. $1$ provides a large increase in performance; increasing it further provides further improvements at the cost of a modest increase in parameters. State size fixed to $N=16$.**

| Size of $\Delta$ proj. | Params (M) | Perplexity |
|---|---|---|
| - | 358.9 | 9.12 |
| $1$ | 359.1 | 8.97 |
| $2$ | 359.3 | 8.97 |
| $4$ | 359.7 | 8.91 |
| $8$ | 360.5 | 8.83 |
| $16$ | 362.1 | 8.84 |
| $32$ | 365.2 | 8.80 |
| $64$ | 371.5 | 8.71 |

**Figure 16: (Ablations: SSM state dimension.) (Top) Constant $\bm{B}$ and $\bm{C}$ (Bottom) Selective $\bm{B}$ and $\bm{C}$. Increasing the SSM state dimension $N$, which can be viewed as an expansion factor on the dimension of the recurrent state, can significantly improve performance for a negligible cost in parameters/FLOPs, but only when $\bm{B}$ and $\bm{C}$ are also selective. Size of $\Delta$ projection fixed to $64$.**

| State dimension $N$ | Params (M) | Perplexity |
|---|---|---|
| $1$ | 367.1 | 9.88 |
| $2$ | 367.4 | 9.86 |
| $4$ | 368.0 | 9.82 |
| $8$ | 369.1 | 9.82 |
| $16$ | 371.5 | 9.81 |
| $1$ | 367.1 | 9.73 |
| $2$ | 367.4 | 9.40 |
| $4$ | 368.0 | 9.09 |
| $8$ | 369.1 | 8.84 |
| $16$ | 371.5 | 8.71 |

Of particular note is the dramatic improvement of the selective SSM when the state size $N$ is increased, with over a 1.0 perplexity improvement for a cost of only 1% additional parameters. This validates our core motivation in Sections 3.1 and 3.3.

## 直訳

第4.1節では、第3.1節で動機づけられた2つの合成タスクを解くMambaの能力をテストする。次に3つのドメインで評価し、いずれも自己回帰事前学習と下流タスクの両方で評価する。

- 第4.2節：言語モデルの事前学習（スケーリング則）と、ゼロショット下流評価。
- 第4.3節：DNA系列の事前学習と、長系列分類タスクでのファインチューニング。
- 第4.4節：音声波形の事前学習と、自己回帰的に生成された音声クリップの品質。

最後に、第4.5節では訓練時と推論時の両方におけるMambaの計算効率を示し、第4.6節ではアーキテクチャと選択的SSMのさまざまな構成要素をアブレーションする。

### 4.1 合成タスク（Synthetic Tasks）

タスクの詳細と訓練プロトコルを含む、これらのタスクの完全な実験詳細は第E.1節にある。

#### 4.1.1 選択的コピー（Selective Copying）

コピー（Copying）タスクは系列モデリングで最もよく研究された合成タスクの一つであり、もともとは再帰モデルの記憶能力をテストするために設計された。第3.1節で論じたように、LTI SSM（線形再帰と大域畳み込み）は、データについて推論するのではなく時間だけを追跡することによって、このタスクを容易に解くことができる。例えば、ちょうど適切な長さの畳み込みカーネルを構築することによってである（Figure 2）。これは大域畳み込みに関する初期の研究で明示的に検証された（Romero et al., 2021）。選択的コピー（Selective Copying）タスクは、トークン間の間隔をランダム化することによって、この近道を防ぐ。なお、このタスクは以前にノイズ除去（Denoising）タスクとして導入されている（Jing et al., 2019）。

なお、多くの先行研究は、アーキテクチャのゲーティング（乗算的相互作用）を追加することでモデルに「データ依存性」を与え、関連タスクを解けると主張している（Dao et al., 2023; Poli et al., 2023）。しかし、我々はこの説明が直感的に不十分であると考える。なぜなら、そのようなゲーティングは系列軸に沿って相互作用せず、トークン間の間隔に影響を与えられないからである。特に、アーキテクチャのゲーティングは選択機構の一例ではない（付録A）。

Figure 5は、H3やMambaのようなゲート付きアーキテクチャが性能を部分的にしか改善しない一方で、選択機構（S4をS6に変更すること）がこのタスクを容易に解くこと、特にこれらのより強力なアーキテクチャと組み合わせた場合にそうであることを確認している。

**図4（Figure 4）：（選択的コピー。）アーキテクチャと内部の系列層の組み合わせに対する精度。**

![Figure 4 切り抜き](../images/fig4.svg)

（表の数値は原文（English）の Figure 4 を参照。主要数値：ゲートなし＋S4は18.3、ゲートなし＋S6は97.0、H3＋S4は57.0、H3＋Hyenaは30.1、H3＋S6は99.7、Mamba＋S4は56.4、Mamba＋Hyenaは28.4、Mamba（Mamba＋S6）は99.8。）

#### 4.1.2 帰納ヘッド（Induction Heads）

帰納ヘッド（Induction heads）（Olsson et al., 2022）は、機構的解釈可能性のレンズ（Elhage et al., 2021）から見た単純なタスクであり、驚くべきことにLLMの文脈内学習能力を予測する。それはモデルに連想想起とコピーを実行することを要求する。例えば、モデルが系列の中で「Harry Potter」のようなバイグラムを見た場合、次に同じ系列で「Harry」が現れたとき、モデルは履歴からコピーすることによって「Potter」を予測できるべきである。

**データセット。** 我々は、系列長 $256$、語彙サイズ $16$ で、帰納ヘッドタスクにおいて2層モデルを訓練する。これはこのタスクに関する先行研究（Dao et al., 2023）と同等であるが、より長い系列を用いる。さらに、テスト時に $2^{6}=64$ から $2^{20}=1048576$ までの範囲の系列長で評価することにより、汎化能力と外挿能力を調査する。

**モデル。** 帰納ヘッドに関する確立された研究に従い、我々は2層モデルを用いる。これにより、アテンションが機構的に帰納ヘッドタスクを解くことが可能になる（Olsson et al., 2022）。我々はマルチヘッドアテンション（8ヘッド、さまざまな位置エンコーディング付き）とSSMのバリエーションの両方をテストする。我々はモデル次元 $D$ として、Mambaには $64$、その他のモデルには $128$ を用いる。

**結果。** Figure 5は、Mamba——より正確にはその選択的SSM層——が、間にある他のすべてを無視しながら関連するトークンを選択的に記憶する能力のために、タスクを完全に解く能力を持つことを示している。それは100万長の系列、すなわち訓練中に見たものより $4000\times$ 長い系列へ完全に汎化する一方、他のいかなる手法も $2\times$ を超えない。

アテンションモデルの位置エンコーディングのバリエーションの中では、xPos（長さ外挿のために設計された）が他よりわずかに良い。また、すべてのアテンションモデルはメモリ制限のため系列長 $2^{14}=16384$ までしかテストされなかったことに注意せよ。その他のSSMの中では、H3とHyenaは似ており、これはPoli et al. (2023)の知見と反する。

**図5（Figure 5）：（帰納ヘッド。）モデルは系列長 $2^{8}=256$ で訓練され、$2^{6}=64$ から $2^{20}=1048576$ まで増加する系列長でテストされる。完全な数値はTable 3にある。**

![Figure 5 切り抜き](../images/fig5.svg)

### 4.2 言語モデリング（Language Modeling）

我々は、事前学習指標（パープレキシティ）とゼロショット評価の両方において、標準的な自己回帰言語モデリングでMambaアーキテクチャを他のアーキテクチャと比較して評価する。我々はモデルサイズ（深さと幅）をGPT3の仕様を反映するように設定する。我々はPileデータセット（Gao et al., 2020）を用い、Brown et al. (2020)で説明された訓練レシピに従う。すべての訓練詳細は第E.2節にある。

#### 4.2.1 スケーリング則（Scaling Laws）

ベースラインとして、我々は標準的なTransformerアーキテクチャ（GPT3アーキテクチャ）と比較するほか、我々が知る最も強いTransformerレシピ（ここではTransformer++と呼ぶ）とも比較する。これはPaLMおよびLLaMaアーキテクチャに基づく（例えば、回転埋め込み、SwiGLU MLP、LayerNormの代わりのRMSNorm、線形バイアスなし、より高い学習率）。我々は他の最近の劣二次（subquadratic）アーキテクチャとも比較する（Figure 6）。すべてのモデルの詳細は第E.2節にある。

Figure 6は、$\approx 125M$ から $\approx 1.3B$ パラメータのモデルにおいて、標準的なChinchilla（Hoffmann et al., 2022）プロトコルの下でのスケーリング則を示している。Mambaは、現在では標準となった非常に強いTransformerレシピ（Transformer++）の性能に匹敵する最初のアテンションなしモデルであり、特に系列長が長くなるにつれてそうである。（文脈長8kにおける完全な結果が、RWKVおよびRetNetベースラインについては欠けていることに注意する。これらはSSMとしても解釈できる以前の強い再帰モデルであるが、効率的な実装の欠如によりメモリ不足や非現実的な計算要件が生じるためである。）

**図6（Figure 6）：（スケーリング則。）$\approx 125M$ から $\approx 1.3B$ パラメータのサイズのモデルで、Pileで訓練された。Mambaは他のすべてのアテンションなしモデルより良くスケールし、現在では標準となった非常に強い「Transformer++」レシピの性能に匹敵する最初のモデルであり、特に系列長が長くなるにつれてそうである。**

![Figure 6 切り抜き](../images/fig6.svg)

#### 4.2.2 下流評価（Downstream Evaluations）

Table 1は、人気のある下流ゼロショット評価タスクの範囲におけるMambaの性能を示している。我々はこれらのサイズで最もよく知られたオープンソースモデルと比較する。最も重要なのはPythia（Biderman et al., 2023）とRWKV（Peng et al., 2023）であり、これらは我々のモデルと同じトークナイザ、データセット、訓練長（300Bトークン）で訓練された。（MambaとPythiaは文脈長2048で訓練されたのに対し、RWKVは文脈長1024で訓練されたことに注意せよ。）

**表1（Table 1）：（ゼロショット評価。）各サイズの最良結果は太字。さまざまなトークナイザを持つオープンソースLMと比較し、最大300Bトークンまで訓練されている。Pileは検証分割を指し、同じデータセットとトークナイザで訓練されたモデル（GPT-NeoX-20B）とのみ比較する。各モデルサイズにおいて、Mambaはあらゆる評価結果でクラス最良であり、一般に2倍のモデルサイズのベースラインに匹敵する。**

![Table 1 切り抜き](../images/table1.svg)

（表の数値は原文（English）の Table 1 を参照。主要数値：Mamba-130MはPile ppl 10.56、LAMBADA ppl 16.07／acc 44.3、HellaSwag 35.3、PIQA 64.5、Arc-E 48.0、Arc-C 24.3、WinoGrande 51.9、平均44.7。Mamba-370MはPile ppl 8.28、平均50.0。Mamba-790MはPile ppl 7.33、平均57.1。Mamba-1.4BはPile ppl 6.80、平均59.7。Mamba-2.8BはPile ppl 6.22、LAMBADA ppl 4.23／acc 69.2、HellaSwag 66.1、PIQA 75.2、Arc-E 69.7、Arc-C 36.3、WinoGrande 63.5、平均63.3であり、GPT-J-6Bの平均63.0、OPT-6.7Bの62.9、Pythia-6.9Bの61.7、RWKV-7.4Bの62.5を上回る。）

### 4.3 DNAモデリング（DNA Modeling）

大規模言語モデルの成功に動機づけられ、ゲノミクスに基盤モデルパラダイムを用いることへの最近の探求がある。DNAは、有限の語彙を持つ離散トークンの系列からなるという点で、言語に例えられてきた。また、モデル化するために長距離依存性を必要とすることでも知られている（Avsec et al., 2021）。我々は、DNAのための長系列モデルに関する最近の研究と同じ設定で、事前学習とファインチューニングのためのFMバックボーンとしてMambaを調査する（Nguyen et al., 2023）。特に、モデルサイズと系列長にわたるスケーリング則の2つの探求（Figure 7）と、長い文脈を必要とする困難な下流合成分類タスク（Figure 9）に焦点を当てる。

事前学習については、訓練とモデルの詳細において標準的な因果言語モデリング（次のトークン予測）設定に大まかに従う（第E.2節も参照）。データセットについては、HyenaDNA（Nguyen et al., 2023）の設定に大まかに従う。これは事前学習にHG38データセットを用い、訓練分割に約45億トークン（DNA塩基対）を持つ単一のヒトゲノムからなる。

#### 4.3.1 スケーリング：モデルサイズ（Scaling: Model Size）

この実験では、さまざまなモデルバックボーンを持つゲノミクス基盤モデルのスケーリング特性を調査する（Figure 7 左）。

**訓練。** ベースラインに有利にするため、我々は短い系列長 $1024$ で訓練する。第4.3.2節で示すように、より長い系列長では結果がさらにMambaに有利になると予想する。我々はグローバルバッチサイズを $1024$ に固定し、バッチあたり合計 $2^{20}\approx 1M$ トークンとする。モデルは $10K$ 勾配ステップ、合計 $10B$ トークンで訓練された。

**結果。** Figure 7（左）は、Mambaの事前学習パープレキシティがモデルサイズとともに滑らかに改善し、MambaがHyenaDNAとTransformer++の両方より良くスケールすることを示している。例えば、最大のモデルサイズである $\approx 40M$ パラメータでは、曲線は、Mambaがおよそ $3\times$ から $4\times$ 少ないパラメータでTransformer++およびHyenaDNAモデルに匹敵できることを示している。

#### 4.3.2 スケーリング：文脈長（Scaling: Context Length）

次のDNA実験では、系列長に関するモデルのスケーリング特性を調査する。我々はHyenaDNAとMambaモデルのみを比較する。なぜなら、より長い系列長では二次アテンションが法外に高価になるからである。我々は系列長 $2^{10}=1024$、$2^{12}=4096$、$2^{14}=16384$、$2^{16}=65536$、$2^{18}=262144$、$2^{20}=1048576$ でモデルを事前学習する。我々はモデルサイズを6層、幅 $128$（約1.3M-1.4Mパラメータ）に固定する。モデルは $20K$ 勾配ステップ、合計 $\approx 330B$ トークンで訓練された。より長い系列長では、（Nguyen et al., 2023）と同様の系列長ウォームアップを用いた。

**結果。** Figure 7（右）は、Mambaが長さ1Mの極めて長い系列まででもより長い文脈を利用でき、文脈が長くなるにつれてその事前学習パープレキシティが改善することを示している。一方、HyenaDNAモデルは系列長とともに悪化する。これは選択機構の特性に関する第3.5節の議論から直感的である。特に、LTIモデルは情報を選択的に無視できない。畳み込みの観点からは、非常に長い畳み込みカーネルは、非常にノイズが多い可能性のある長い系列にわたるすべての情報を集約している。なお、HyenaDNAはより長い文脈で改善すると主張するが、その結果は計算時間を統制していない。

#### 4.3.3 合成種分類（Synthetic Species Classification）

我々は、DNAの連続したセグメントをランダムにサンプリングすることによって5つの異なる種の間で分類する下流タスクでモデルを評価する。このタスクはHyenaDNAから適応されたもので、種 $\{\texttt{human},\texttt{lemur},\texttt{mouse},\texttt{pig},\texttt{hippo}\}$ を用いていた。我々は、DNAの99%を共有することが知られている5つの類人猿（great apes）種 $\{\texttt{human},\texttt{chimpanzee},\texttt{gorilla},\texttt{orangutan},\texttt{bonobo}\}$ の間で分類することによって、タスクを大幅により困難なものに変更する。

**図7（Figure 7）：（DNAスケーリング則。）HG38（ヒトゲノム）データセットでの事前学習。（左）短い文脈長 $2^{10}=1024$ を固定し、サイズを $\approx 200K$ から $\approx 40M$ パラメータまで増加させると、Mambaはベースラインより良くスケールする。（右）モデルサイズを固定し、バッチあたりトークン数と総訓練トークン数を固定したまま系列長を増加させる。ベースラインとは異なり、Mambaの選択機構は文脈長の増加とともにより良い性能を促進する。**

![Figure 7 切り抜き](../images/fig7.svg)

**図8（Figure 8）：（類人猿DNA分類。）同じ文脈長の事前学習モデルを用いて、長さ $2^{10}=1024$ から $2^{20}=1048576$ までの系列でファインチューニングした後の精度。数値結果はTable 5にある。**

![Figure 8 切り抜き](../images/fig8.svg)

**図9（Figure 9）：（音声事前学習。）Mambaは自己回帰音声モデリングにおいて従来の最先端（Sashimi）より性能を改善し、1分長の文脈すなわち100万長の系列まで改善する（計算量を統制して）。**

![Figure 9 切り抜き](../images/fig9.svg)

### 4.4 音声モデリングと生成（Audio Modeling and Generation）

音声波形モダリティについては、主にSaShiMiアーキテクチャと訓練プロトコルと比較する（Goel et al., 2022）。

このモデルは以下からなる：

1. 係数 $p$ のプーリングの2段階を持ち、段階ごとにモデル次元 $D$ を2倍にするU-Netバックボーン、
2. 各段階で交互に配置されるS4とMLPブロック。

我々はS4+MLPブロックをMambaブロックに置き換えることを検討する。

実験詳細は第E.4節にある。

#### 4.4.1 長文脈自己回帰事前学習（Long-Context Autoregressive Pretraining）

我々は、YouTubeMix（DeepSound, 2017）で事前学習品質（自己回帰的な次のサンプル予測）を評価する。これは先行研究で用いられた標準的なピアノ音楽データセットであり、16000 Hzのレートでサンプリングされた $4$ 時間のソロピアノ音楽からなる。事前学習の詳細は標準的な言語モデリング設定（第4.2節）に大まかに従う。Figure 9は、計算量を固定したまま、訓練系列長を $2^{13}=8192$ から $2^{20}\approx 10^{6}$ まで増加させる効果を評価する。

（データのキュレーション方法にはいくつかのわずかなエッジケースがあり、スケーリング曲線に折れ曲がり（kinks）を生じさせる可能性がある。例えば、1分長のクリップしか利用できなかったため、最大系列長は実際には $60s\cdot 16000Hz=960000$ によって制限される。）

MambaとSaShiMi（S4+MLP）ベースラインの両方が、より長い文脈長で一貫して改善する。Mambaは全体を通してより良く、ギャップはより長い長さで広がる。主要指標はバイトあたりビット数（BPB）であり、これは他のモダリティの事前学習のための標準的な負の対数尤度（NLL）損失の定数倍 $\log(2)$ である。

我々は1つの重要な詳細に注意する。これは本論文で、実数パラメータ化から複素数パラメータ化に切り替えた唯一の実験である（第3.6節）。追加のアブレーションを第E.4節に示す。

#### 4.4.2 自己回帰音声生成（Autoregressive Speech Generation）

SC09はベンチマーク音声生成データセットであり（Warden, 2018; Donahue et al., 2019）、非常に可変的な特性を持つ、数字「zero」から「nine」までの、16000 Hzでサンプリングされた $1$ 秒クリップからなる。我々はGoel et al. (2022)の自己回帰訓練設定と生成プロトコルに大まかに従う。

Figure 11は、Goel et al. (2022)からのさまざまなベースラインと比較したMamba-UNetモデルの自動指標を示している：WaveNet（Oord et al., 2016）、SampleRNN（Mehri et al., 2017）、WaveGAN（Donahue et al., 2019）、DiffWave（Kong et al., 2021）、SaShiMi。小さなMambaモデルは、最先端の（そしてはるかに大きな）GANベースおよび拡散ベースのモデルを上回る。ベースラインとパラメータ数を合わせたより大きなモデルは、忠実度指標をさらに劇的に改善する。

Figure 11は小さなMambaモデルを取り上げ、外側の段階と中央の段階について異なるアーキテクチャの組み合わせを調査する。それは、外側ブロックではMambaがS4+MLPより一貫して良く、中央ブロックではMamba $>$ S4+MLP $>$ MHA+MLPであることを示している。

**図10（Figure 10）：（SC09）固定長音声クリップの困難なデータセットにおける無条件生成の自動指標。（上から下へ）自己回帰ベースライン、非自己回帰ベースライン、Mamba、データセット指標。**

![Figure 10 切り抜き](../images/fig10.svg)

（表の数値は原文（English）の Figure 10 を参照。主要数値：Mamba 6.1MはNLL 1.852、FID 0.94、IS 6.26、mIS 88.54、AM 0.52。Mamba 24.3MはNLL 1.860、FID 0.67、IS 7.33、mIS 144.9、AM 0.36。SaShiMi 5.8MはNLL 1.873、FID 1.99、IS 5.13、mIS 42.57、AM 0.74。+SaShiMi 23.0MはFID 1.42、IS 5.94、mIS 69.17、AM 0.59。訓練データはFID 0.00、IS 8.56、mIS 292.5、AM 0.16、テストデータはFID 0.02、IS 8.33、mIS 257.6、AM 0.19。）

**図11（Figure 11）：（SC09モデルアブレーション）6Mパラメータのモデル。SaShiMiのU-Netバックボーンでは、系列長 $1000$ で動作する8つの中央ブロックがあり、その両側を系列長 $4000$ の8つの外側ブロックが挟み、さらに系列長 $16000$ の8つの外側ブロックが挟む（合計40ブロック）。8つの中央ブロックのアーキテクチャは残りとは独立にアブレーションされる。なお、Transformer（MHA+MLP）は効率上の制約のため、より重要な外側ブロックではテストされなかった。**

![Figure 11 切り抜き](../images/fig11.svg)

（表の数値は原文（English）の Figure 11 を参照。主要数値：外側Mamba＋中央MambaはNLL 1.852、FID 0.94、IS 6.26、mIS 88.54、AM 0.52で最良。外側S4+MLP＋中央S4+MLPはNLL 1.867、FID 1.43、IS 5.42、mIS 53.54、AM 0.65。外側Mamba＋中央S4+MLPはFID 1.07、mIS 73.34。外側S4+MLP＋中央MambaはFID 1.42、mIS 56.51。）

### 4.5 速度とメモリのベンチマーク（Speed and Memory Benchmarks）

我々は、Figure 12において、SSMスキャン演算の速度（状態拡張 $N=16$）と、Mambaのエンドツーエンド推論スループットをベンチマークする。我々の効率的なSSMスキャンは、系列長2Kを超えると、我々が知る最良のアテンション実装（FlashAttention-2（Dao, 2024））より速く、PyTorchにおける標準的なスキャン実装より最大20-40 $\times$ 速い。Mambaは、同様のサイズのTransformerより4-5 $\times$ 高い推論スループットを達成する。なぜなら、KVキャッシュなしでは、はるかに大きなバッチサイズを用いることができるからである。例えば、Mamba-6.9B（未訓練）は、$5\times$ 小さなTransformer-1.3Bより高い推論スループットを持つだろう。詳細は第E.5節にあり、そこにはメモリ消費のベンチマークも追加で含まれる。

**図12（Figure 12）：（効率ベンチマーク。）（左）訓練：我々の効率的なスキャンは標準的な実装より $40\times$ 速い。（右）推論：再帰モデルとして、MambaはTransformerより $5\times$ 高いスループットを達成できる。**

![Figure 12 切り抜き](../images/fig12.svg)

### 4.6 モデルアブレーション（Model Ablations）

我々は、Chinchillaトークン数におけるサイズ $\approx 350$Mモデルの言語モデリング設定（Figure 6と同じ設定）に焦点を当て、我々のモデルの構成要素に関する一連の詳細なアブレーションを実行する。

#### 4.6.1 アーキテクチャ（Architecture）

Table 2は、アーキテクチャ（ブロック）とその内部SSM層（Figure 3）の効果を調査する。我々は以下を見出した：

- 大域畳み込みと等価な、従来の非選択的（LTI）SSMの中では、性能は非常に似ている。
- 先行研究の複素数値S4バリアントを実数値のものに置き換えても性能にあまり影響しない。これは、（少なくともLMについては）ハードウェア効率を考慮すると実数値SSMがより良い選択である可能性を示唆する。
- これらのいずれかを選択的SSM（S6）に置き換えると性能が大幅に改善し、第3節の動機を検証する。
- MambaアーキテクチャはH3アーキテクチャと同様に機能する（そして選択的層を用いる場合にわずかに良いようである）。

我々は、MambaブロックをMLP（伝統的なアーキテクチャ）やMHA（ハイブリッドアテンションアーキテクチャ）のような他のブロックと交互配置することも第E.2.2節で調査する。

#### 4.6.2 選択的SSM（Selective SSM）

Figure 14は、選択的な $\Delta$、$\bm{B}$、$\bm{C}$ パラメータの異なる組み合わせを考慮することによって選択的SSM層をアブレーションし（Algorithm 2）、$\Delta$ がRNNゲーティングとのつながりのために最も重要なパラメータであることを示している（定理1）。

Figure 14はSSMの異なる初期化を考慮する。これらは一部のデータモダリティと設定で大きな違いを生むことが示されている（Gu et al., 2022; Gu et al., 2022a）。言語モデリングでは、より標準的な複素数値パラメータ化（S4D-Lin、行1）の代わりに、より単純な実数値対角初期化（S4D-Real、行3）がより良く機能することを見出した。ランダム初期化もよく機能し、これは先行研究の知見と一致する（Mehta et al., 2023）。

Figure 16とFigure 16は、それぞれ $\Delta$ と $(\bm{B},\bm{C})$ 射影の次元を変化させることを考慮する。それらを静的から選択的に変更することが最も利益をもたらす一方、次元をさらに増加させると、パラメータ数の小さな増加とともに一般に性能が控えめに改善する。

**表2（Table 2）：（アブレーション：アーキテクチャとSSM層。）Mambaブロックは、より単純でありながらH3と同様に機能する。内部層では、LTIモデルの異なるパラメータ化の間にはほとんど違いがない一方、選択的SSM（S6）は大きな改善をもたらす。より具体的には、S4（実数）バリアントはS4D-Realであり、S4（複素数）バリアントはS4D-Linである。**

![Table 2 切り抜き](../images/table2.svg)

（表の数値は原文（English）の Table 2 を参照。主要数値：H3アーキテクチャではHyena 10.24、S4（複素数）10.30、S4（実数）10.34、S6 8.95。MambaアーキテクチャではHyena 10.75、S4（複素数）10.54、S4（実数）10.56、Mamba（S6）8.69。）

**図13（Figure 13）：（アブレーション：選択的パラメータ。）$\Delta$ が最も重要なパラメータである（定理1）が、複数の選択的パラメータを一緒に用いると相乗効果がある。**

![Figure 13 切り抜き](../images/fig13.svg)

（表の数値は原文（English）の Figure 13 を参照。主要数値：選択的なものが何もない場合はパープレキシティ10.93、$\bm{B}$ のみ10.15、$\bm{C}$ のみ9.98、$\Delta$ のみ9.81、$\Delta$・$\bm{B}$・$\bm{C}$ すべてで8.71。）

**図14（Figure 14）：（アブレーション：$\bm{A}$ のパラメータ化。）S4D-Lin（Gu et al., 2022a）に基づくより標準的な初期化は、SSMが選択的である場合、S4D-Realやランダム初期化より悪く機能する。**

![Figure 14 切り抜き](../images/fig14.svg)

（表の数値は原文（English）の Figure 14 を参照。主要数値：$\bm{A}_{n}=-\frac{1}{2}+ni$（複素数）9.16、$\bm{A}_{n}=-1/2$（実数）8.85、$\bm{A}_{n}=-(n+1)$（実数）8.71、$\bm{A}_{n}\sim\exp(\mathcal{N}(0,1))$（実数）8.71。）

**図15（Figure 15）：（アブレーション：$\Delta$ の表現力。）$\Delta$ の選択機構は、入力の射影によってそれを構築する。次元 $1$ に射影することさえ性能の大きな向上をもたらす。それをさらに増加させると、控えめなパラメータ増加のコストでさらなる改善がもたらされる。状態サイズは $N=16$ に固定。**

![Figure 15 切り抜き](../images/fig15.svg)

（表の数値は原文（English）の Figure 15 を参照。主要数値：$\Delta$ 射影なし（358.9M）9.12、次元1（359.1M）8.97、次元2（359.3M）8.97、次元4（359.7M）8.91、次元8（360.5M）8.83、次元16（362.1M）8.84、次元32（365.2M）8.80、次元64（371.5M）8.71。）

**図16（Figure 16）：（アブレーション：SSM状態次元。）（上）定数 $\bm{B}$ と $\bm{C}$（下）選択的 $\bm{B}$ と $\bm{C}$。再帰状態の次元に対する拡張係数と見ることができるSSM状態次元 $N$ を増加させると、パラメータ／FLOPにおける無視できるコストで性能を大幅に改善できるが、それは $\bm{B}$ と $\bm{C}$ も選択的である場合に限る。$\Delta$ 射影のサイズは $64$ に固定。**

![Figure 16 切り抜き](../images/fig16.svg)

（表の数値は原文（English）の Figure 16 を参照。主要数値：定数 $\bm{B}$・$\bm{C}$ では $N=1$（367.1M）9.88、$N=2$（367.4M）9.86、$N=4$（368.0M）9.82、$N=8$（369.1M）9.82、$N=16$（371.5M）9.81。選択的 $\bm{B}$・$\bm{C}$ では $N=1$（367.1M）9.73、$N=2$（367.4M）9.40、$N=4$（368.0M）9.09、$N=8$（369.1M）8.84、$N=16$（371.5M）8.71。）

特に注目すべきは、状態サイズ $N$ を増加させた場合の選択的SSMの劇的な改善であり、わずか1%の追加パラメータのコストで1.0を超えるパープレキシティ改善がある。これは第3.1節と第3.3節における我々の中核的な動機を検証する。

## 章まとめ

- §4.1 合成タスク：選択的コピーでは、ゲート付きアーキテクチャ（H3＋S4 57.0、Mamba＋S4 56.4）は部分的な改善にとどまる一方、選択機構（S4→S6）がタスクを容易に解く（ゲートなし＋S6 97.0、H3＋S6 99.7、Mamba 99.8。ゲートなし＋S4は18.3）。帰納ヘッド（2層、訓練系列長256、語彙16、Mambaは $D=64$・他は $D=128$）では、Mambaは100万長（訓練の $4000\times$）まで完全に汎化し、他の手法は $2\times$ を超えない。アテンションはメモリ制限のため $2^{14}=16384$ まで、xPosがわずかに最良。
- §4.2 言語モデリング（Pile、GPT3仕様のサイズ）：スケーリング則（$\approx 125M$〜$\approx 1.3B$、Chinchillaプロトコル）で、MambaはTransformer++に匹敵する最初のアテンションなしモデル。ゼロショット（Table 1、最大300Bトークン）では各サイズで全評価クラス最良で、一般に2倍サイズのベースラインに匹敵する（Mamba-2.8B平均63.3、Pile ppl 6.22。Mamba-1.4B平均59.7、Mamba-790M平均57.1、Mamba-370M平均50.0、Mamba-130M平均44.7）。
- §4.3 DNA（HG38、訓練約45億トークン）：モデルサイズのスケーリング（系列長1024、バッチ1024、10Kステップ・10Bトークン）でMambaはHyenaDNAとTransformer++より良くスケールし、$\approx 40M$ では約 $3\times$〜$4\times$ 少ないパラメータで匹敵。文脈長スケーリング（6層・幅128・約1.3M-1.4M、20Kステップ・$\approx 330B$ トークン、$2^{10}$〜$2^{20}$）ではMambaは1M長まで文脈を活用して改善する一方、HyenaDNAは悪化。合成種分類はDNAの99%を共有する類人猿5種（human、chimpanzee、gorilla、orangutan、bonobo）へ変更して困難化。
- §4.4 音声：YouTubeMix（4時間、16000 Hz）では系列長 $2^{13}=8192$〜$2^{20}\approx 10^{6}$（最大は $60s\cdot 16000Hz=960000$）でMambaが全体を通してSaShiMi（S4+MLP）より良く、ギャップは長長さで拡大。指標はBPB。複素数パラメータ化へ切り替えた唯一の実験。SC09（1秒、16000 Hz）ではMamba 6.1MがFID 0.94・mIS 88.54、Mamba 24.3MがFID 0.67・mIS 144.9で、SaShiMi 5.8M（FID 1.99・mIS 42.57）やGAN・拡散ベースを上回る。アブレーションでは外側・中央ともMambaが最良（中央はMamba $>$ S4+MLP $>$ MHA+MLP）。
- §4.5 速度・メモリ：効率的SSMスキャン（$N=16$）は系列長2K超でFlashAttention-2より速く、標準的PyTorchスキャンより最大20-40 $\times$ 速い（Figure 12左は $40\times$）。推論スループットは同サイズTransformerの4-5 $\times$（Figure 12右は $5\times$）。未訓練のMamba-6.9Bは $5\times$ 小さなTransformer-1.3Bより高いスループット。
- §4.6 アブレーション（$\approx 350$M、Chinchillaトークン数）：LTI SSM同士はほぼ同等（H3で10.24〜10.34、Mambaで10.54〜10.75）、S6で大幅改善（H3＋S6 8.95、Mamba 8.69）。選択的パラメータでは $\Delta$ が最重要（$\Delta$ のみ9.81、なし10.93、すべて8.71）。$\bm{A}$ の初期化はS4D-Lin（複素数、9.16）よりS4D-Real系・ランダム（8.71）が良い。$\Delta$ 射影は次元1でも9.12→8.97、次元64で8.71。状態次元 $N$ の増加は $\bm{B}$・$\bm{C}$ が選択的な場合にのみ大きく効き、$N=1$ の9.73から $N=16$ の8.71へ、約1%のパラメータ増で1.0超のパープレキシティ改善。

## 確認メモ

- 原文の図番号の不整合はそのまま転記した。§4.1.1本文は「Figure 5 confirms」と述べるが、選択的コピーの表キャプションはFigure 4である。§4.3本文は長文脈分類タスクを「(Figure 9)」と参照するが、そのキャプションはFigure 8（Great Apes DNA Classification）であり、Figure 9は音声事前学習のキャプションである。§4.4.2本文はSC09の自動指標とアブレーションの両方を「Figure 11」と参照するが、自動指標のキャプションはFigure 10、アブレーションのキャプションはFigure 11である。§4.6.2本文は選択的パラメータのアブレーションを「Figure 14」と述べるが、そのキャプションはFigure 13であり、Figure 14は $\bm{A}$ のパラメータ化のキャプションである。また同節は「Figure 16 and Figure 16」と重複して述べるが、キャプションでは $\Delta$ の表現力がFigure 15、SSM状態次元がFigure 16である。
- §4.6.2本文の「S4D-Real, row 3」「S4D-Lin, row 1」という行番号は、Figure 14の表の行順（1行目がS4D-Lin相当の複素数初期化、3行目が $\bm{A}_{n}=-(n+1)$）と対応する形でそのまま転記した。
- Table 1のPile列で、GPT-J-6B・OPT-6.7B・Pythia-6.9B・RWKV-7.4Bの行は、他の欠損行の「—」とは異なり「–」と記載されているため、そのまま転記した。
- Figure 9キャプションの「(Sashimi)」は、本文の「SaShiMi」と表記が異なるが、原文のまま転記した。
- §4.3.3の本文は類人猿5種への変更までで終わり、数値結果はFigure 8キャプションが指すTable 5（付録）に委ねられている。本章内に精度の数値表はない。
- 脚注：本章（§4）には脚注はない。
