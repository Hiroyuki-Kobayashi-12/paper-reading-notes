# Appendix E Experimental Details and Additional Results（付録E 実験の詳細と追加結果）

## 原文（English）

### E.1 Synthetic Tasks

#### Selective Copying.

Our setting is on sequences of length 4096, with a vocab size of 16 possible tokens (including the white “noise” token from Figure 2) and requiring models to memorize 16 “data” tokens.
We use 2 layer models with a model dimension of $D=64$.

Models are trained for 400K steps at a constant learning rate of $0.0001$ with a batch size of $64$.

#### Induction Heads.

> **Table 3:** (Induction heads.) Models are trained on sequence length $2^{8}=256$, and tested on various sequence lengths of $2^{6}=64$ up to $2^{20}=1048576$. ✓ denotes perfect generalization accuracy, while ✗ denotes out of memory.

| Model | Params | $2^{6}$ | $2^{7}$ | $\bm{2^{8}}$ | $2^{9}$ | $2^{10}$ | $2^{11}$ | $2^{12}$ | $2^{13}$ | $2^{14}$ | $2^{15}$ | $2^{16}$ | $2^{17}$ | $2^{18}$ | $2^{19}$ | $2^{20}$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MHA-Abs | 137K | ✓ | 99.6 | 100.0 | 58.6 | 26.6 | 18.8 | 9.8 | 10.9 | 7.8 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| MHA-RoPE | 137K | ✓ | ✓ | 100.0 | 83.6 | 31.3 | 18.4 | 8.6 | 9.0 | 5.5 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| MHA-xPos | 137K | ✓ | ✓ | 100.0 | 99.6 | 67.6 | 25.4 | 7.0 | 9.0 | 7.8 | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| H3 | 153K | ✓ | ✓ | 100.0 | 80.9 | 39.5 | 23.8 | 14.8 | 8.2 | 5.9 | 6.6 | 8.2 | 4.7 | 8.2 | 6.3 | 7.4 |
| Hyena | 69M∗ | 97.7 | ✓ | 100.0 | ✓ | 44.1 | 12.5 | 6.6 | 5.1 | 7.0 | 5.9 | 6.6 | 6.6 | 5.9 | 6.3 | 9.8 |
| Mamba | 74K | ✓ | ✓ | 100.0 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

∗ Most of the parameters are in learnable positional encodings.

![Table 3 切り抜き](../images/table3.png)

Training consists of randomly generating data every step, with a batch size of $8$.
We choose an “epoch” size of 8192 steps, and track the accuracy on fixed validation sets (also randomly generated) of each target sequence length. For the MHA-Abs and Mamba models, results are reported after the 25th epoch ($8192\times 25=204800$ steps).
For the MHA-RoPE and MHA-xPos models, results are reported after the 50th epoch ($8192\times 50=409600$ steps).
For the LTI H3 and Hyena models, results are reported after the 10th epoch ($81920$ steps) because they had converged by then and failed to improve further.

We use the Adam optimizer with no weight decay.
All models are trained at constant learning rates $2e-4$ and $1e-3$, and the better results are reported for each model ($2e-4$ for all models except Mamba).
The attention and Hyena models did not learn at LR $1e-3$.
H3 learned at both LRs, but interestingly generalized better to shorter sequences at the smaller LR of $2e-4$.
Mamba learned at both LRs, but extrapolated better at the larger LR of $1e-3$.

### E.2 Language Modeling

#### E.2.1 Scaling Law Details

Scaling law experiments generally followed the GPT3 recipe.
All models were trained on the Pile with the GPT2 tokenizer.

##### Model Sizes.

Table 4 specifies the model sizes we use for scaling laws.
This is taken directly from the GPT3 specifications (Brown et al., 2020), with very minor modifications.
First, we changed the batch size of the 1.3B model from 1M tokens to 0.5M tokens, since we did not use enough parallelization to require the larger batch size.
Second, we changed the number of training steps and total tokens to roughly match Chinchilla scaling laws (Hoffmann et al., 2022), which specify that training tokens should increase proportionally to model size.

> **Table 4:** (Scaling Law Model Sizes.) Our model sizes and hyperparameters for scaling experiments. (Model dimension and number of heads applies only to Transformer models.)

| Params | $\mathtt{n\_layers}$ | $\mathtt{d\_model}$ | $\mathtt{n\_heads}$ / $\mathtt{d\_head}$ | Training steps | Learning Rate | Batch Size | Tokens |
|---|---|---|---|---|---|---|---|
| 125M | 12 | 768 | 12 / 64 | 4800 | 6e-4 | 0.5M tokens | 2.5B |
| 350M | 24 | 1024 | 16 / 64 | 13500 | 3e-4 | 0.5M tokens | 7B |
| 760M | 24 | 1536 | 16 / 96 | 29000 | 2.5e-4 | 0.5M tokens | 15B |
| 1.3B | 24 | 2048 | 32 / 64 | 50000 | 2e-4 | 0.5M tokens | 26B |

![Table 4 切り抜き](../images/table4.png)

##### Training Recipes.

All models used the AdamW optimizer with

- gradient clip value $1.0$
- weight decay $0.1$
- no dropout
- linear learning rate warmup with cosine decay

By default, the peak learning rate is the GPT3 specification.

We give several models an “improved recipe”, inspired by changes adopted by popular large language models such as PaLM (Chowdhery et al., 2023) and LLaMa (Touvron et al., 2023).
These include:

- linear learning rate warmup with cosine decay to $1e-5$, with a peak value of $5\times$ the GPT3 value
- no linear bias terms
- RMSNorm instead of LayerNorm
- AdamW hyperparameter $\beta=(.9,.95)$ (the GPT3 value) instead of the PyTorch default of $\beta=(.9,.999)$

##### Architecture and Training Details.

Our models are:

- Transformer: The standard Transformer based on GPT3 (Table 4).
- Transformer++: A Transformer with an improved architecture, namely rotary positional encodings (Su et al., 2021) and SwiGLU MLP (Shazeer, 2020), and the improved training recipe above.
- Hyena: Interleaving a Hyena block (the H3 block with S4 replaced by a global convolution parameterized by an MLP) with standard MLP blocks. The MLP blocks have expansion factor $2$ instead of $4$ and the number of layers is correspondingly increased by $1.5\times$ to preserve parameter count.
- H3++: The H3 architecture with a few modifications, including (i) using the same “thin” Hyena dimensions above (ii) the improved training recipe above (iii) a linear attention head dimension of 8.
- RWKV: The default RWKV model from Peng et al. (2023), including its modified MLP block. We also used as much of its specified training recipe as possible, such as increasing the learning rates by $2\times$ or $3\times$ on certain parameters.
- RetNet: The default RetNet model from Sun et al. (2023). We also gave it the improved training recipe above.
- Mamba: The standard Mamba architecture, with the improved training recipe.

#### E.2.2 Additional Scaling Law Ablations

We perform additional ablations on the architecture using the same protocol as the 2k context length scaling laws in Figure 6 (Left).

##### Mamba Architecture: Interleaving Blocks.

We test the effect of different architectural blocks combined with the Mamba block.
We focus on the viewpoint that the Mamba block is simply the standard SwiGLU block with an extra $\mathsf{conv}\to\mathsf{SSM}$ path added.
This leads to two natural ablations:

- What if the Mamba block is interleaved with a standard MLP block, instead of stacked homogenously? This can also be interpreted as taking Mamba and removing half of the SSMs.
- What if the Mamba block is interleaved with MHA (multi-head attention) blocks? This can also be interpreted as taking a Transformer with SwiGLU MLPs (i.e. what we call Transformer++) and simply adding SSMs to the MLP blocks.

Figure 17 (Right) shows these variants compared to the original (homogenous) Mamba architecture.
Interestingly, neither change matters too much.
The Mamba-MLP architecture is only slightly worse, and still better than all models except Transformer++.
The Mamba-MHA architecture is only slightly better, which is somewhat surprising in light of the fact that many recent works have found that combining (LTI) SSMs with Attention can lead to substantial improvements (Dao et al., 2023; Fathullah et al., 2023; Saon et al., 2023; Zuo et al., 2022; Fathi et al., 2023).

##### H3 Architecture: Training Recipes.

Next we ablate differences between the Hyena and H3++ models, our weakest and strongest models outside of Transformer++ and Mamba, particularly to isolate the effect of training recipes.

- Hyena: The Hyena block with its original architecture and GPT3 training recipe (same as Figure 6).
- Hyena+: The same architecture but with the improved training recipe described above.
- H3+: The same architecture as Hyena+ but with the Hyena convolution kernel swapped out for S4D convolution kernel.
- H3++: The same as H3+, but with a linear attention head dimension of 8. This increases computation inside the SSM recurrence but does not increase parameters.

Our general convention is that “Model+” represents the base model with the improved training recipe, and “Model++” also allows for architectural changes.

Figure 17 (Right) shows that

- A large improvement is achieved by the improved training recipe, which was used for many of the models in the main Figure 6 (RetNet, H3++, Transformer++, Mamba).
- The choice of the inner LTI SSM does not matter (e.g. Hyena vs. S4), consistent with findings throughout this paper.
- The head dimension expansion improves performance, consistent with one of our main themes that expanded state dimension improves performance for SSMs (Section 3).

> **Figure 17:** (Scaling laws: extra ablations.) (Left) Instead of (Right) Instead of

![Figure 17 切り抜き](../images/fig17.png)

#### E.2.3 Downstream Evaluation Details

This pretraining procedure is the same as the scaling law protocol, but extended to 300B tokens and with the GPT-NeoX tokenizer (Black et al., 2022) instead of GPT2 tokenizer.
For the 1.3B model, we use a batch size of 1M tokens to be consistent with the GPT3 specifications.
We report the perplexity on the Pile validation set, and for this metric only compare to models trained on the same dataset and with the same tokenizer, in particular Pythia and RWKV.

For downstream evaluation, we use the LM evaluation harness from EleutherAI (Gao et al., 2021), as done by most work in this area.
We evaluate on the following tasks/datasets that measure common sense reasoning:

- LAMBADA (Paperno et al., 2016)
- HellaSwag (Zellers et al., 2019)
- PIQA (Bisk et al., 2020)
- ARC-challenge (Clark et al., 2018)
- ARC-easy: an easy subset of ARC-challenge
- WinoGrande (Sakaguchi et al., 2021)

We report accuracy for LAMBADA, WinoGrande, PIQA, and ARC-easy, and accuracy normalized by sequence length for HellaSwag and ARC-challenge (since normalized accuracy is higher for almost all models for these task).

### E.3 DNA Modeling

#### E.3.1 Pretraining Details

We describe the dataset and training procedure of the HG38 pretraining task in more detail.

The dataset follows the splits from the prior Enformer work on genomics (Avsec et al., 2021); the training split contains a total of $S=34021$ segments of length $2^{17}=131072$ that cover the genome, for a total of approximately 4.5 billion tokens (DNA base pairs).
These segments are pairs of (chromosome number, starting index, ending index), and can be extended if necessary (e.g. to get longer segments).

We deviate from HyenaDNA when the training sequence length is not $2^{17}$.
HyenaDNA always takes a fixed sub-segment (e.g. the beginning or middle of the prescribed segment), and thus for any training sequence length each epoch is fixed to $34021$ samples and doesn’t necessarily go through the whole genome.
On the other hand, we use the entire training data:

- When the context length $L$ is less than (or equal to) $2^{17}$, we divide up each segment into non-overlapping sub-segments of length $L$, so that there are $S\times\frac{2^{17}}{L}$ total samples and $S\times 2^{17}\approx 4.5B$ tokens per epoch.
- When the context length $L$ is greater than $2^{17}$, we turn each segment into two samples, one that begins with the prescribed segment and one that ends with the prescribed segment. Thus each epoch has $2S$ items and $2SL$ tokens per epoch. For example, at sequence length $2^{18}=262144$ there are $4\times$ as many tokens as the default, and at sequence length $2^{20}$ there are $16\times$ as many tokens.

Other training details generally follow the same protocol as our language modeling experiments (Section E.2).
For example, we use the AdamW with $(\beta_{1},\beta_{2})=(0.9,0.95)$, no dropout, weight decay $0.1$.
We use a cosine learning rate scheduler with linear warmup for 10% of total steps.

#### E.3.2 Scaling: Model Size Details

##### Models.

The models we consider are:

- Transformer++: a Transformer with improved architecture, notably the usage of RoPE positional encodings (Su et al., 2021). Informally, we found these to be noticeably better than vanilla positional encodings from (Vaswani et al., 2017).
- HyenaDNA: the Hyena model from Poli et al. (2023); Nguyen et al. (2023), which is roughly a Transformer with the MHA block replaced by an H3 block using a global convolution parameterized by an MLP.
- Mamba: the standard Mamba architecture.

##### Model Sizes.

We use the following model sizes.

| Blocks | 4 | 5 | 6 | 7 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| Model Dimension | 64 | 96 | 128 | 192 | 256 | 384 | 512 |
| Params (Approx.) | 250K | 700K | 1.4M | 3.5M | 7.0M | 19.3M | 40.7M |

Note that the number of blocks for Mamba is doubled, because one Transformer “layer” includes both the MHA and MLP blocks (and similarly for Hyena), which requires two Mamba blocks to match parameters (Section 3.4).

##### Training.

For each model (Transformer++, HyenaDNA, Mamba), we swept the learning rate across $\{1e-3,2e-3,4e-3,8e-3\}$.
The optimal Transformer and HyenaDNA learning rates were 2e-3 across all sizes.
The optimal Mamba learning rate was 8e-3; note that Mamba performed better than baselines with matched learning rates (2e-3), but was more stable and improved even more at higher learning rates.
(Furthermore, as this LR is on the upper range of the sweep, it is possible that our results are still suboptimal.)

Note that, in contrast to standard LM scaling laws (Table 4), our LR held constant across model sizes for simplicity.
The optimal LR should go down for larger models, but we didn’t find a noticeable effect at the small model sizes (at most a few million parameters) we considered.

#### E.3.3 Scaling: Context Length Details

We use a total batch size of $2^{24}\approx 16M$ tokens per training step, for every sequence length (e.g. at length $2^{20}$ there are $16$ segments per batch and at length $2^{10}$ there are $16384$ segments per batch).
This is a large batch size relative to the model size by usual LM standards, but note that a batch size of $2^{23}$ is the minimum possible on a machine with 8 GPUs and sequence length of $2^{2}0$, and that HyenaDNA used much larger batches of $2^{28}$.

The learning rate used was $0.008$ for Mamba and 0.001 for HyenaDNA; we initially attempted to use the same learning rate of $0.002$ from the previous section for HyenaDNA, but found that it was unstable at the longest context length.

##### Sequence Length Warmup.

Following (Nguyen et al., 2023), we use sequence length warmup (SLW) during pretraining.
We choose a simple schedule of 2 epochs at each power-of-two sequence length starting from $2^{10}=1024$.
(Note that because of how data is curated, at the longest sequence lengths more steps and tokens are spent proportionally. In particular, each stage up to length $2^{17}$ processes the same number of tokens, but $4\times$ as many tokens are processed at length $2^{18}$, $8\times$ as many at length $2^{19}$, and $16\times$ as many at length $2^{20}$.)

Unlike HyenaDNA, we always control for the number of tokens per gradient update, so the batch size is successively halved as the sequence lengths are doubled in each stage.

###### Remark E.1.

We also note that the schedule was not tuned, and we never experimented with turning off sequence length warmup for these pretraining experiments.
We later found that SLW did not help noticeably for audio pretraining at similar lengths (Section 4.4), and it is possible that it is not necessary for DNA pretraining either.

#### E.3.4 Species (Great Apes) Classification

Models are causal and therefore only the last element (across the sequence length) of the model’s output is used for the classification head.
Note that we control for the total number of elements in the loss function per gradient step.
The pretraining objective includes all positions across the sequence length, so that $\mathtt{batch\_size}\times\mathtt{sequence\_length}$ is held constant; in other words, the batch size decreases as the sequence length increases.
However, for a classification task, since only the last position enters the loss, the batch size itself is held constant.
Note that this also means that fine-tuning models with longer sequence lengths is more computationally expensive.

Training consists of 10 epochs, each of which has 1024 gradient steps.
Each gradient step uses batch size 64, which are all independently randomly drawn by uniformly picking a species, uniformly picking a chromosome, and then uniformly picking a contiguous segment of DNA.

Following (Nguyen et al., 2023), models with a maximum context length greater than $2^{14}=16384$ use sequence length warmup with 1 epoch at length $2^{14}=16384$, 1 epoch at length $2^{15}=32768$, 1 epoch at length $2^{16}=65536$, and so on up to the maximum sequence length.
For example, the model with $2^{20}=1048576$ context undergoes $6$ epochs of sequence length warmup before $4$ more epochs at its maximum sequence length.

The learning rate for all Hyena models is $\mathtt{4e-5}$, while the learning rate for all Mamba models is $\mathtt{1e-4}$.
These were found by performing learning rate sweeps for each model among $\{1e-5,2e-5,4e-5,1e-4,2e-4\}$ for the smaller sequence lengths $(2^{10},2^{12},2^{14},2^{16})$, and these values were consistently found to be the best for each model.
An abridged learning rate sweep was done at length $2^{18}$, which agreed with these values, and a single run at length $2^{20}$ was performed (as described above, the computational cost of these experiments is proportional to the sequence length).
The learning rate followed a cosine decay schedule with warmup with 5 epochs of linear warmup to the maximum learning rate, and 5 epochs of cosine decay down to $1e-6$.
The unusually long learning rate warmup schedule was chosen because the sequence length warmup was also long (e.g. comprising 6 out of 10 epochs for the model with context length $2^{20}$); we did not experiment with this choice.

Results for the Species classification task are in Table 5.

> **Table 5:** (Great Apes DNA Classification.) Accuracy after fine-tuning on sequences of length $2^{10}=1024$ up to $2^{20}=1048576$ using pretrained models of the same context length. Random guessing is 20%.

| Model | Params | $2^{10}$ | $2^{12}$ | $2^{14}$ | $2^{16}$ | $2^{18}$ | $2^{20}$ |
|---|---|---|---|---|---|---|---|
| HyenaDNA | 1.4M | 28.04 | 28.43 | 41.17 | 42.22 | 31.10 | 54.87 |
| Mamba | 1.4M | 31.47 | 27.50 | 27.66 | 40.72 | 42.41 | 71.67 |
| Mamba | 7M | 30.00 | 29.01 | 31.48 | 43.73 | 56.60 | 81.31 |

![Table 5 切り抜き](../images/table5.png)

### E.4 Audio Details

#### E.4.1 YouTubeMix Audio Pretraining

##### Model.

We use a model with 3 blocks per stage ($3\times 5=15$ total Mamba blocks), pooling factor $p=16$, and outer dimension $D=64$, for about 3.5M parameters.

##### Dataset.

The data is mu-law encoded at 8 bits, so the model is modeling discrete tokens with a vocab size of $256$.

The dataset consists of clips of up to 1 minute long, or length $960000$, which is subsampled and divided into segments of any desired sequence length.
Since the architecture involves two stages of pooling by a factor of $16$, and we want the resulting sequence length to be a a multiple of $8$ for hardware efficiency, the longest possible sequence is $468\times 2048=958464$.
The rest of our sequence lengths are defined by successively halving this and rounding up to the nearest multiple of $2048$.

Table 6 lists the specifications used in Figure 9.
Beyond the varying batch sizes, the number of valid segments in the training set varied between different sequence lengths (e.g. the number of training steps per epoch was not constant for different points in the graph), which may have contributed to kinks in the scaling curves.

> **Table 6:** YouTubeMix length scaling sequence lengths and batch sizes.

| Sequence length | Batch size | Tokens / batch |
|---|---|---|
| $468\times 2048=958464$ | $1$ | $958464$ |
| $234\times 2048=479232$ | $2$ | $958464$ |
| $117\times 2048=239616$ | $4$ | $958464$ |
| $59\times 2048=120832$ | $8$ | $966656$ |
| $30\times 2048=61440$ | $16$ | $983040$ |
| $15\times 2048=30720$ | $32$ | $983040$ |
| $8\times 2048=16384$ | $64$ | $1048576$ |
| $4\times 2048=8192$ | $128$ | $1048576$ |

![Table 6 切り抜き](../images/table6.png)

##### Training.

Models were trained for $200K$ training steps with a maximum learning rate of $0.002$, $20K$ (10%) warmup steps, and weight decay $0.1$ (similar to our general pretraining recipe across domains).

##### Additional Ablations: SSM Parameterizations.

We investigate SSM parameterizations on long-form audio waveform pretraining in the setting of Figure 9.
The setting is modified slightly to use larger models ($8$ layers and $D=64$ for 6M params, the SaShiMi default), shorter sequences ($2^{11}=2048$ to $2^{18}=262144$ instead of $2^{13}$ to $2^{20}$), lower LR ($0.001$ from $0.002$), and shorter training cycles (100K instead of 200K steps).

Figure 18 shows that the change from S4 $\to$ S6 (i.e. the selection mechanism) is not always beneficial.
On long-form audio waveforms, it in fact significantly hampers performance, which may be intuitive from the point of view that audio is uniformly sampled and very smooth, and therefore benefits from continuous linear time-invariant (LTI) methods.
After ablating away the selection mechanism, note that the resulting model is the S4 layer inside the Mamba block.
To disambiguate, we call this Mamba-S4 as opposed the default Mamba architecture Mamba-S6.

However, on the right side, we keep the outer layers of the U-Net Mamba-S4 and ablate only the inner layers.
The performance differences shrink dramatically; this reinforces the hypothesis that layers closer to the raw audio signal should be LTI, but once they are “tokenized” and compressed by the outer layers, the inner layers no longer need to be LTI.
In this setting however, the real-valued SSM still underperforms the complex-valued one.

> **Figure 18:** (Audio Pretraining (YouTubeMix) Ablations.) As a uniformly-sampled “continuous” signal modality, audio waveforms actually benefit from LTI models which have matching inductive bias. (Left) Homogenous models (all blocks have the same parameterization) (Right) Only the center U-Net blocks are ablated; the outer blocks are Mamba-S4. Purple line is same as figure on left.

![Figure 18 切り抜き](../images/fig18.png)

#### E.4.2 SC09 Speech Generation

Autoregressive training largely followed the autoregressive language modeling protocol, such as

- Weight decay $0.1$
- Learning rate warmup for 10% of total steps
- AdamW optimizer with $\beta=(0.9,0.95)$
- Gradient clip value $0.1$

We used a learning rate of $0.002$ and $200000$ training steps at a batch size of $16$.

The large Mamba model in Figure 11 has 15 layers per stage with an outer dimension of $D=96$ and pooling factor $4$.
We note that this dataset is small (training went through 100 epochs) and for this large model, there was significant overfitting of the BPB or NLL. However, automated metrics of generated samples continually improving throughout training.

The models in the architecture ablations in Figure 11 all have 8 layers per stage with an outer dimension of $\mathtt{D}=64$ and pooling factor $4$.
The S4+MLP block has roughly $2D^{2}+4D^{2}$ parameters (expansion factor $2$ in the MLP).
The Transformer block has $4D^{2}+2D^{2}$ parameters (expansion factor $1$ in the MLP).
The Mamba block has the usual $\approx 6D^{2}$ parameters.
All models have roughly 6M total parameters.

### E.5 Efficiency Benchmark

##### Scan Operation.

We compare the core operation of selective SSMs, which is the parallel scan (Section 3.3), against convolution and attention, measured on an A100 80GB PCIe GPU.
Note that these do not include the cost of other operations outside of this core operation, such as computing the convolutional kernel in global-convolution models, or computing the QKV projections in attention.

As a baseline, we implement a standard parallel scan in PyTorch with no kernel fusion. This requires materializing the parameters $\overline{\bm{A}},\overline{\bm{B}},\bm{C}$ in HBM.

Our scan implementation fuses the discretization step and the parallel scan, avoiding the cost of materializing all the large parameters in HBM.

For convolution, we use the standard implementation in PyTorch, which separately performs FFTs on the inputs and the filters, multiply them in frequency domain, then performs an inverse FFT to obtain the result. The theoretical complexity is $O(L\log(L))$ for sequence length $L$.

For attention, we compare against the fastest implementation that we are aware of (FlashAttention-2 (Dao, 2024)), with causal mask. Note that FlashAttention-2 with causal mask is about 1.7$\times$ faster than without causal mask, since approximately only half of the attention entries are computed.

We use batch size of 1 and increase the sequence length from $2^{9}=512$, $2^{10}\approx 1K$, $2^{11}\approx 2K$, up to $2^{19}\approx 500K$ (some of the baselines run out of memory before reaching 500K).
We use a model dimension of $D=1024$ and state dimension $N=16$.
We measure with BF16 inputs, which is the data type most commonly used for large scale training.

##### End-to-end Inference.

We measure the inference throughput of a Mamba 1.4B model and an untrained Mamba 6.9B model, against a standard Transformer (GPT3 architecture) at 1.3B and 6.7B size.
We use the standard Transformer implementation in the Huggingface transformers library.

We set the prompt length to be 2048 and the generation length to be 128. We vary the batch size from 1, 2, 4, 8, 16, 32, 64, to 128, and measure time time taken to generate 128 tokens. We then calculate the throughput (tokens/s) as $\text{batch size}\times 128/\text{time taken}$.
We repeat the measurements 3 times and take the average.
Measurements are done on an A100 80GB PCIe GPU.

##### Memory Benchmark.

The memory usage simply scales proportionally to the size of the activation tensors, as with most deep sequence models. We report measurements of the training memory requirements of 125M models on 1 A100 80GB GPU. Each batch consists of sequences of length 2048. We compare to the most memory-efficient Transformer implementation we are aware of (with kernel fusion from torch.compile and with FlashAttention-2). Table 7 shows that Mamba’s memory requirement is comparable to a similar-sized Transformer with an extremely optimized implementation, and we expect further improvement in Mamba’s memory footprint in the future.

> **Table 7:** (Memory benchmark.) Mamba’s memory footprint is comparable to the most optimized Transformer. Results for 125M models.

| Batch size | Transformer (w/ FlashAttention-2) | Mamba |
|---|---|---|
| 1 | 4.6GB | 4.8GB |
| 2 | 5.2GB | 5.8GB |
| 4 | 6.9GB | 7.3GB |
| 8 | 11.5GB | 12.3GB |
| 16 | 20.7GB | 23.1GB |
| 32 | 34.5GB | 38.2GB |

![Table 7 切り抜き](../images/table7.png)

## 直訳

### E.1 合成タスク（Synthetic Tasks）

#### 選択的コピー（Selective Copying）。

我々の設定は系列長4096で、語彙サイズは16種類の可能なトークン（Figure 2 の白い「ノイズ」トークンを含む）であり、モデルには16個の「データ」トークンを記憶することが要求される。
モデル次元 $D=64$ の2層モデルを用いる。

モデルは、定数学習率 $0.0001$、バッチサイズ $64$ で、400Kステップ学習される。

#### インダクションヘッド（Induction Heads）。

> **表3（Table 3）：**（インダクションヘッド。）モデルは系列長 $2^{8}=256$ で学習され、$2^{6}=64$ から $2^{20}=1048576$ までのさまざまな系列長でテストされる。✓ は完全な汎化精度を、✗ はメモリ不足（out of memory）を表す。

（表3の全数値は原文側の表を参照。主要な結果：MHA-Abs（137K）・MHA-RoPE（137K）・MHA-xPos（137K）はいずれも学習長 $2^{8}$ で100.0だが、$2^{9}$ でそれぞれ58.6・83.6・99.6まで低下し、$2^{14}$ で7.8・5.5・7.8、$2^{15}$ 以降はメモリ不足（✗）である。H3（153K）は $2^{9}$ で80.9、$2^{20}$ で7.4まで低下する。Hyena（69M∗、パラメータの大半は学習可能な位置符号化にある）は $2^{6}$ で97.7、$2^{9}$ で✓だが $2^{10}$ で44.1、$2^{20}$ で9.8である。これに対しMamba（74K）は $2^{6}$・$2^{7}$ で✓、$2^{8}$ で100.0、$2^{9}$ から $2^{20}$ まで全て✓（完全な汎化）である。）

![Table 3 切り抜き](../images/table3.png)

学習は、バッチサイズ $8$ で、毎ステップデータをランダムに生成することからなる。
「エポック」サイズを8192ステップとし、各目標系列長の固定検証セット（これもランダム生成）における精度を追跡する。MHA-AbsモデルとMambaモデルについては、25エポック目（$8192\times 25=204800$ ステップ）の後の結果を報告する。
MHA-RoPEモデルとMHA-xPosモデルについては、50エポック目（$8192\times 50=409600$ ステップ）の後の結果を報告する。
LTIであるH3モデルとHyenaモデルについては、その時点までに収束し、それ以上の改善が見られなかったため、10エポック目（$81920$ ステップ）の後の結果を報告する。

weight decayなしのAdam最適化手法を用いる。
すべてのモデルは定数学習率 $2e-4$ と $1e-3$ で学習され、各モデルについてより良い結果を報告する（Mamba以外のすべてのモデルでは $2e-4$）。
注意モデルとHyenaモデルは学習率 $1e-3$ では学習しなかった。
H3はどちらの学習率でも学習したが、興味深いことに、より小さい学習率 $2e-4$ の方が短い系列への汎化が良かった。
Mambaはどちらの学習率でも学習したが、より大きい学習率 $1e-3$ の方が外挿が良かった。

### E.2 言語モデリング（Language Modeling）

#### E.2.1 スケーリング則の詳細（Scaling Law Details）

スケーリング則の実験は概ねGPT3のレシピに従った。
すべてのモデルは、GPT2トークナイザを用いてPileで学習された。

##### モデルサイズ（Model Sizes）。

表4（Table 4）は、スケーリング則に用いるモデルサイズを指定する。
これはGPT3の仕様（Brown et al., 2020）から直接取ったもので、ごくわずかな変更がある。
第一に、1.3Bモデルのバッチサイズを1Mトークンから0.5Mトークンに変更した。より大きなバッチサイズを必要とするほどの並列化を用いなかったためである。
第二に、学習ステップ数と総トークン数を、Chinchillaスケーリング則（Hoffmann et al., 2022）に概ね一致するよう変更した。Chinchillaスケーリング則は、学習トークン数がモデルサイズに比例して増加すべきであると規定する。

> **表4（Table 4）：**（スケーリング則のモデルサイズ。）スケーリング実験のためのモデルサイズとハイパーパラメータ。（モデル次元とヘッド数はTransformerモデルにのみ適用される。）

| パラメータ数 | $\mathtt{n\_layers}$ | $\mathtt{d\_model}$ | $\mathtt{n\_heads}$ / $\mathtt{d\_head}$ | 学習ステップ数 | 学習率 | バッチサイズ | トークン数 |
|---|---|---|---|---|---|---|---|
| 125M | 12 | 768 | 12 / 64 | 4800 | 6e-4 | 0.5M tokens | 2.5B |
| 350M | 24 | 1024 | 16 / 64 | 13500 | 3e-4 | 0.5M tokens | 7B |
| 760M | 24 | 1536 | 16 / 96 | 29000 | 2.5e-4 | 0.5M tokens | 15B |
| 1.3B | 24 | 2048 | 32 / 64 | 50000 | 2e-4 | 0.5M tokens | 26B |

![Table 4 切り抜き](../images/table4.png)

##### 学習レシピ（Training Recipes）。

すべてのモデルは、以下を伴うAdamW最適化手法を用いた。

- 勾配クリップ値 $1.0$
- weight decay $0.1$
- dropoutなし
- 線形の学習率ウォームアップとコサイン減衰

デフォルトでは、ピーク学習率はGPT3の仕様である。

いくつかのモデルには、PaLM（Chowdhery et al., 2023）やLLaMa（Touvron et al., 2023）のような人気の大規模言語モデルが採用した変更に着想を得た「改良レシピ（improved recipe）」を与える。
これには以下が含まれる。

- $1e-5$ までコサイン減衰する線形の学習率ウォームアップ（ピーク値はGPT3の値の $5\times$）
- 線形層のバイアス項なし
- LayerNormの代わりにRMSNorm
- PyTorchのデフォルト $\beta=(.9,.999)$ の代わりに、AdamWハイパーパラメータ $\beta=(.9,.95)$（GPT3の値）

##### アーキテクチャと学習の詳細（Architecture and Training Details）。

我々のモデルは以下の通りである。

- Transformer：GPT3に基づく標準的なTransformer（表4）。
- Transformer++：改良されたアーキテクチャ、すなわち回転位置符号化（rotary positional encodings, Su et al., 2021）とSwiGLU MLP（Shazeer, 2020）を持つTransformerで、上記の改良レシピを用いる。
- Hyena：Hyenaブロック（S4を、MLPでパラメータ化された大域畳み込みに置き換えたH3ブロック）を標準的なMLPブロックと交互に配置したもの。MLPブロックの拡張係数は $4$ の代わりに $2$ で、パラメータ数を保つために層数はそれに応じて $1.5\times$ に増やされている。
- H3++：いくつかの変更を加えたH3アーキテクチャ。(i) 上記の同じ「細い（thin）」Hyena次元を用いること、(ii) 上記の改良レシピ、(iii) 線形注意のヘッド次元8、を含む。
- RWKV：Peng et al. (2023) のデフォルトのRWKVモデルで、その変更されたMLPブロックを含む。指定された学習レシピも可能な限り用いた。例えば、特定のパラメータの学習率を $2\times$ または $3\times$ に増やすなどである。
- RetNet：Sun et al. (2023) のデフォルトのRetNetモデル。これにも上記の改良レシピを与えた。
- Mamba：標準的なMambaアーキテクチャで、改良レシピを用いる。

#### E.2.2 スケーリング則の追加アブレーション（Additional Scaling Law Ablations）

Figure 6（左）の2kコンテキスト長のスケーリング則と同じプロトコルを用いて、アーキテクチャに関する追加のアブレーションを行う。

##### Mambaアーキテクチャ：ブロックの交互配置（Interleaving Blocks）。

Mambaブロックと組み合わせる異なるアーキテクチャブロックの効果をテストする。
Mambaブロックは、標準的なSwiGLUブロックに追加の $\mathsf{conv}\to\mathsf{SSM}$ 経路を加えたものにすぎないという見方に注目する。
これにより、2つの自然なアブレーションが得られる。

- Mambaブロックを同質に積み重ねる代わりに、標準的なMLPブロックと交互に配置したらどうなるか。これは、Mambaを取り上げてSSMの半分を取り除くこととしても解釈できる。
- MambaブロックをMHA（multi-head attention）ブロックと交互に配置したらどうなるか。これは、SwiGLU MLPを持つTransformer（すなわち我々がTransformer++と呼ぶもの）を取り上げて、MLPブロックに単にSSMを加えることとしても解釈できる。

Figure 17（右）は、これらの変種を元の（同質な）Mambaアーキテクチャと比較して示す。
興味深いことに、どちらの変更もそれほど重要ではない。
Mamba-MLPアーキテクチャはわずかに悪いだけであり、Transformer++以外のすべてのモデルより依然として良い。
Mamba-MHAアーキテクチャはわずかに良いだけであり、これは、（LTI）SSMと注意を組み合わせることで大幅な改善が得られると多くの最近の研究が報告している（Dao et al., 2023; Fathullah et al., 2023; Saon et al., 2023; Zuo et al., 2022; Fathi et al., 2023）ことを考えると、やや驚くべきことである。

##### H3アーキテクチャ：学習レシピ（Training Recipes）。

次に、Transformer++とMambaを除く中で最弱と最強のモデルであるHyenaモデルとH3++モデルの違いをアブレーションし、特に学習レシピの効果を切り分ける。

- Hyena：元のアーキテクチャとGPT3学習レシピを持つHyenaブロック（Figure 6 と同じ）。
- Hyena+：同じアーキテクチャだが、上記の改良レシピを用いる。
- H3+：Hyena+と同じアーキテクチャだが、Hyena畳み込みカーネルをS4D畳み込みカーネルに交換したもの。
- H3++：H3+と同じだが、線形注意のヘッド次元が8である。これはSSM漸化式内部の計算を増やすが、パラメータは増やさない。

我々の一般的な規約は、「Model+」が改良レシピを用いたベースモデルを表し、「Model++」はアーキテクチャの変更も許す、というものである。

Figure 17（右）が示すのは以下のことである。

- 改良レシピによって大きな改善が達成される。改良レシピは、本文のFigure 6 の多くのモデル（RetNet、H3++、Transformer++、Mamba）に用いられた。
- 内側のLTI SSMの選択は重要ではない（例：Hyena 対 S4）。これは本論文全体を通じた知見と整合する。
- ヘッド次元の拡張は性能を改善する。これは、状態次元の拡張がSSMの性能を改善するという我々の主要テーマの1つ（Section 3）と整合する。

> **図17（Figure 17）：**（スケーリング則：追加アブレーション。）（左）Instead of（右）Instead of

![Figure 17 切り抜き](../images/fig17.png)

#### E.2.3 下流評価の詳細（Downstream Evaluation Details）

この事前学習手順はスケーリング則プロトコルと同じだが、300Bトークンに拡張され、GPT2トークナイザの代わりにGPT-NeoXトークナイザ（Black et al., 2022）を用いる。
1.3Bモデルについては、GPT3の仕様と整合させるため、1Mトークンのバッチサイズを用いる。
Pile検証セットにおけるパープレキシティを報告し、この指標については、同じデータセットと同じトークナイザで学習されたモデル、特にPythiaとRWKVとのみ比較する。

下流評価には、この分野のほとんどの研究と同様に、EleutherAIのLM evaluation harness（Gao et al., 2021）を用いる。
常識推論を測る以下のタスク／データセットで評価する。

- LAMBADA（Paperno et al., 2016）
- HellaSwag（Zellers et al., 2019）
- PIQA（Bisk et al., 2020）
- ARC-challenge（Clark et al., 2018）
- ARC-easy：ARC-challengeの易しいサブセット
- WinoGrande（Sakaguchi et al., 2021）

LAMBADA、WinoGrande、PIQA、ARC-easyについては精度を報告し、HellaSwagとARC-challengeについては系列長で正規化した精度を報告する（これらのタスクでは、ほぼすべてのモデルで正規化精度の方が高いため）。

### E.3 DNAモデリング（DNA Modeling）

#### E.3.1 事前学習の詳細（Pretraining Details）

HG38事前学習タスクのデータセットと学習手順をより詳しく説明する。

データセットは、ゲノミクスに関する先行研究Enformer（Avsec et al., 2021）の分割に従う。学習分割は、ゲノムを覆う長さ $2^{17}=131072$ のセグメントを合計 $S=34021$ 個含み、合計でおよそ45億トークン（DNA塩基対）である。
これらのセグメントは（染色体番号、開始インデックス、終了インデックス）の組であり、必要に応じて拡張できる（例：より長いセグメントを得るため）。

学習系列長が $2^{17}$ でない場合、我々はHyenaDNAと異なる方法を取る。
HyenaDNAは常に固定の部分セグメント（例：規定セグメントの先頭や中央）を取るため、どの学習系列長でも各エポックは $34021$ サンプルに固定され、必ずしもゲノム全体を通らない。
一方、我々は学習データ全体を用いる。

- コンテキスト長 $L$ が $2^{17}$ 未満（または以下）の場合、各セグメントを長さ $L$ の重ならない部分セグメントに分割する。そのため、合計サンプル数は $S\times\frac{2^{17}}{L}$、エポックあたりのトークン数は $S\times 2^{17}\approx 4.5B$ になる。
- コンテキスト長 $L$ が $2^{17}$ より大きい場合、各セグメントを2つのサンプルに変える。1つは規定セグメントで始まるもの、もう1つは規定セグメントで終わるものである。したがって各エポックは $2S$ 個の項目と $2SL$ トークンを持つ。例えば、系列長 $2^{18}=262144$ ではデフォルトの $4\times$ のトークンがあり、系列長 $2^{20}$ では $16\times$ のトークンがある。

その他の学習の詳細は概ね、言語モデリング実験（Section E.2）と同じプロトコルに従う。
例えば、$(\beta_{1},\beta_{2})=(0.9,0.95)$ のAdamW、dropoutなし、weight decay $0.1$ を用いる。
総ステップ数の10%の線形ウォームアップを伴うコサイン学習率スケジューラを用いる。

#### E.3.2 スケーリング：モデルサイズの詳細（Scaling: Model Size Details）

##### モデル（Models）。

検討するモデルは以下の通りである。

- Transformer++：改良されたアーキテクチャを持つTransformerで、特にRoPE位置符号化（Su et al., 2021）の使用が特徴である。非公式には、これらが（Vaswani et al., 2017）の素朴な位置符号化より目立って良いことが分かった。
- HyenaDNA：Poli et al. (2023); Nguyen et al. (2023) のHyenaモデルで、概ね、MHAブロックを、MLPでパラメータ化された大域畳み込みを用いるH3ブロックに置き換えたTransformerである。
- Mamba：標準的なMambaアーキテクチャ。

##### モデルサイズ（Model Sizes）。

以下のモデルサイズを用いる。

| ブロック数 | 4 | 5 | 6 | 7 | 8 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| モデル次元 | 64 | 96 | 128 | 192 | 256 | 384 | 512 |
| パラメータ数（概算） | 250K | 700K | 1.4M | 3.5M | 7.0M | 19.3M | 40.7M |

Mambaのブロック数が2倍であることに注意する。Transformerの「層」1つにはMHAブロックとMLPブロックの両方が含まれ（Hyenaも同様）、パラメータ数を合わせるにはMambaブロックが2つ必要だからである（Section 3.4）。

##### 学習（Training）。

各モデル（Transformer++、HyenaDNA、Mamba）について、学習率を $\{1e-3,2e-3,4e-3,8e-3\}$ の範囲でスイープした。
最適なTransformerとHyenaDNAの学習率は、すべてのサイズで2e-3であった。
最適なMambaの学習率は8e-3であった。Mambaは学習率を合わせた場合（2e-3）でもベースラインより良い性能を示したが、より高い学習率ではより安定し、さらに改善したことに注意する。
（さらに、この学習率はスイープの上限側にあるため、我々の結果はまだ最適でない可能性がある。）

標準的なLMスケーリング則（表4）とは対照的に、単純化のため、学習率はモデルサイズによらず一定に保ったことに注意する。
最適な学習率はより大きなモデルでは下がるべきだが、検討した小さなモデルサイズ（最大で数百万パラメータ）では目立った効果は見られなかった。

#### E.3.3 スケーリング：コンテキスト長の詳細（Scaling: Context Length Details）

すべての系列長について、学習ステップあたり合計 $2^{24}\approx 16M$ トークンのバッチサイズを用いる（例：長さ $2^{20}$ ではバッチあたり $16$ セグメント、長さ $2^{10}$ ではバッチあたり $16384$ セグメント）。
これは通常のLMの基準ではモデルサイズに対して大きなバッチサイズだが、$2^{23}$ のバッチサイズが、8基のGPUと系列長 $2^{2}0$ のマシンで可能な最小値であること、そしてHyenaDNAがはるかに大きな $2^{28}$ のバッチを用いたことに注意する。

用いた学習率はMambaが $0.008$、HyenaDNAが0.001であった。当初、前節と同じ学習率 $0.002$ をHyenaDNAに用いることを試みたが、最も長いコンテキスト長では不安定であることが分かった。

##### 系列長ウォームアップ（Sequence Length Warmup）。

（Nguyen et al., 2023）に従い、事前学習中に系列長ウォームアップ（sequence length warmup, SLW）を用いる。
$2^{10}=1024$ から始めて、2の冪の各系列長で2エポックという単純なスケジュールを選択する。
（データのキュレーションの仕方のため、最も長い系列長では比例してより多くのステップとトークンが費やされることに注意する。特に、長さ $2^{17}$ までの各段階は同じトークン数を処理するが、長さ $2^{18}$ では $4\times$、長さ $2^{19}$ では $8\times$、長さ $2^{20}$ では $16\times$ のトークンが処理される。）

HyenaDNAとは異なり、勾配更新あたりのトークン数を常に制御するため、各段階で系列長が2倍になるにつれてバッチサイズは順次半分になる。

###### 注記E.1（Remark E.1）。

スケジュールは調整されておらず、これらの事前学習実験で系列長ウォームアップを切る実験は一度も行わなかったことも述べておく。
後に、SLWは同様の長さの音声事前学習では目立って役立たないことが分かり（Section 4.4）、DNA事前学習でも必要でない可能性がある。

#### E.3.4 種（大型類人猿）分類（Species (Great Apes) Classification）

モデルは因果的であるため、分類ヘッドにはモデルの出力の（系列長方向の）最後の要素だけが用いられる。
勾配ステップあたりの損失関数中の要素の総数を制御することに注意する。
事前学習の目的関数は系列長方向のすべての位置を含むため、$\mathtt{batch\_size}\times\mathtt{sequence\_length}$ は一定に保たれる。言い換えれば、系列長が増えるにつれてバッチサイズは減少する。
しかし分類タスクでは、最後の位置だけが損失に入るため、バッチサイズ自体が一定に保たれる。
これは、より長い系列長でモデルをファインチューニングする方が計算コストが高くなることも意味することに注意する。

学習は10エポックからなり、各エポックは1024勾配ステップを持つ。
各勾配ステップはバッチサイズ64を用い、それらはすべて、種を一様に選び、染色体を一様に選び、次に連続したDNAセグメントを一様に選ぶことで、独立にランダムに抽出される。

（Nguyen et al., 2023）に従い、最大コンテキスト長が $2^{14}=16384$ より大きいモデルは、長さ $2^{14}=16384$ で1エポック、長さ $2^{15}=32768$ で1エポック、長さ $2^{16}=65536$ で1エポック、というように最大系列長まで続く系列長ウォームアップを用いる。
例えば、$2^{20}=1048576$ コンテキストのモデルは、最大系列長でのさらなる $4$ エポックの前に、$6$ エポックの系列長ウォームアップを受ける。

すべてのHyenaモデルの学習率は $\mathtt{4e-5}$ であり、すべてのMambaモデルの学習率は $\mathtt{1e-4}$ である。
これらは、より小さい系列長 $(2^{10},2^{12},2^{14},2^{16})$ について、各モデルの学習率を $\{1e-5,2e-5,4e-5,1e-4,2e-4\}$ の中でスイープすることで見出され、これらの値が各モデルで一貫して最良であることが分かった。
長さ $2^{18}$ では簡略版の学習率スイープが行われ、これらの値と一致した。長さ $2^{20}$ では単一の実行が行われた（上記の通り、この実験の計算コストは系列長に比例する）。
学習率は、最大学習率までの5エポックの線形ウォームアップと、$1e-6$ までの5エポックのコサイン減衰を伴う、ウォームアップ付きコサイン減衰スケジュールに従った。
異常に長い学習率ウォームアップスケジュールが選ばれたのは、系列長ウォームアップも長かったためである（例：コンテキスト長 $2^{20}$ のモデルでは10エポック中6エポックを占める）。この選択については実験しなかった。

種分類タスクの結果は表5（Table 5）にある。

> **表5（Table 5）：**（大型類人猿DNA分類。）同じコンテキスト長で事前学習されたモデルを用いて、長さ $2^{10}=1024$ から $2^{20}=1048576$ までの系列でファインチューニングした後の精度。ランダムな推測は20%である。

| モデル | パラメータ数 | $2^{10}$ | $2^{12}$ | $2^{14}$ | $2^{16}$ | $2^{18}$ | $2^{20}$ |
|---|---|---|---|---|---|---|---|
| HyenaDNA | 1.4M | 28.04 | 28.43 | 41.17 | 42.22 | 31.10 | 54.87 |
| Mamba | 1.4M | 31.47 | 27.50 | 27.66 | 40.72 | 42.41 | 71.67 |
| Mamba | 7M | 30.00 | 29.01 | 31.48 | 43.73 | 56.60 | 81.31 |

![Table 5 切り抜き](../images/table5.png)

### E.4 音声の詳細（Audio Details）

#### E.4.1 YouTubeMix音声事前学習（YouTubeMix Audio Pretraining）

##### モデル（Model）。

ステージあたり3ブロック（合計 $3\times 5=15$ 個のMambaブロック）、プーリング係数 $p=16$、外側次元 $D=64$ のモデルを用い、約3.5Mパラメータである。

##### データセット（Dataset）。

データは8ビットでmu-law符号化されているため、モデルは語彙サイズ $256$ の離散トークンをモデリングしている。

データセットは、最大1分の長さ、すなわち長さ $960000$ のクリップからなり、サブサンプリングされて任意の所望の系列長のセグメントに分割される。
アーキテクチャは係数 $16$ のプーリングを2段階含み、ハードウェア効率のために得られる系列長が $8$ の倍数であることを望むため、可能な最長の系列は $468\times 2048=958464$ である。
残りの系列長は、これを順次半分にし、$2048$ の最も近い倍数に切り上げることで定義される。

表6（Table 6）は、Figure 9 で用いられた仕様を一覧する。
バッチサイズが異なることに加えて、学習セット中の有効セグメント数も系列長によって異なっていた（例：エポックあたりの学習ステップ数はグラフの点ごとに一定ではなかった）。これがスケーリング曲線の折れ目（kinks）に寄与した可能性がある。

> **表6（Table 6）：** YouTubeMixの長さスケーリングにおける系列長とバッチサイズ。

| 系列長 | バッチサイズ | バッチあたりトークン数 |
|---|---|---|
| $468\times 2048=958464$ | $1$ | $958464$ |
| $234\times 2048=479232$ | $2$ | $958464$ |
| $117\times 2048=239616$ | $4$ | $958464$ |
| $59\times 2048=120832$ | $8$ | $966656$ |
| $30\times 2048=61440$ | $16$ | $983040$ |
| $15\times 2048=30720$ | $32$ | $983040$ |
| $8\times 2048=16384$ | $64$ | $1048576$ |
| $4\times 2048=8192$ | $128$ | $1048576$ |

![Table 6 切り抜き](../images/table6.png)

##### 学習（Training）。

モデルは、最大学習率 $0.002$、$20K$（10%）のウォームアップステップ、weight decay $0.1$ で、$200K$ 学習ステップ学習された（ドメインを横断する我々の一般的な事前学習レシピと同様）。

##### 追加アブレーション：SSMパラメータ化（Additional Ablations: SSM Parameterizations）。

Figure 9 の設定における長尺音声波形事前学習で、SSMパラメータ化を調べる。
設定はわずかに変更され、より大きなモデル（$8$ 層、$D=64$ で6Mパラメータ、SaShiMiのデフォルト）、より短い系列（$2^{13}$ から $2^{20}$ の代わりに $2^{11}=2048$ から $2^{18}=262144$）、より低い学習率（$0.002$ から $0.001$）、より短い学習サイクル（200Kステップの代わりに100K）が用いられる。

Figure 18 は、S4 $\to$ S6 への変更（すなわち選択機構）が常には有益でないことを示す。
長尺音声波形では、それは実際には性能を大幅に損なう。これは、音声が一様にサンプリングされ非常に滑らかであるため、連続的な線形時不変（linear time-invariant, LTI）手法から恩恵を受けるという観点からは直感的かもしれない。
選択機構をアブレーションで取り除いた後、得られるモデルがMambaブロック内部のS4層であることに注意する。
区別するため、これをMamba-S4と呼び、デフォルトのMambaアーキテクチャMamba-S6と対比する。

しかし右側では、U-Netの外側層をMamba-S4のままにし、内側層だけをアブレーションする。
性能差は劇的に縮小する。これは、生の音声信号に近い層はLTIであるべきだが、外側層によって「トークン化」され圧縮された後は、内側層はもはやLTIである必要がない、という仮説を補強する。
しかしこの設定では、実数値SSMは依然として複素数値SSMに劣る。

> **図18（Figure 18）：**（音声事前学習（YouTubeMix）アブレーション。）一様にサンプリングされた「連続」信号モダリティとして、音声波形は実際には、一致する帰納バイアスを持つLTIモデルから恩恵を受ける。（左）同質なモデル（すべてのブロックが同じパラメータ化を持つ）（右）中央のU-Netブロックだけがアブレーションされ、外側ブロックはMamba-S4である。紫の線は左の図と同じである。

![Figure 18 切り抜き](../images/fig18.png)

#### E.4.2 SC09音声生成（SC09 Speech Generation）

自己回帰学習は概ね自己回帰言語モデリングプロトコルに従った。例えば以下の通りである。

- Weight decay $0.1$
- 総ステップ数の10%の学習率ウォームアップ
- $\beta=(0.9,0.95)$ のAdamW最適化手法
- 勾配クリップ値 $0.1$

学習率 $0.002$ と、バッチサイズ $16$ で $200000$ 学習ステップを用いた。

Figure 11 の大きなMambaモデルは、ステージあたり15層、外側次元 $D=96$、プーリング係数 $4$ を持つ。
このデータセットは小さく（学習は100エポックを通った）、この大きなモデルについてはBPBやNLLの大幅な過学習があったことに注意する。しかし、生成サンプルの自動指標は学習を通じて継続的に改善した。

Figure 11 のアーキテクチャアブレーションにおけるモデルはすべて、ステージあたり8層、外側次元 $\mathtt{D}=64$、プーリング係数 $4$ を持つ。
S4+MLPブロックはおよそ $2D^{2}+4D^{2}$ パラメータを持つ（MLPの拡張係数は $2$）。
Transformerブロックは $4D^{2}+2D^{2}$ パラメータを持つ（MLPの拡張係数は $1$）。
Mambaブロックは通常の $\approx 6D^{2}$ パラメータを持つ。
すべてのモデルは合計でおよそ6Mパラメータを持つ。

### E.5 効率ベンチマーク（Efficiency Benchmark）

##### スキャン演算（Scan Operation）。

選択的SSMの中核演算である並列スキャン（Section 3.3）を、畳み込みおよび注意と比較し、A100 80GB PCIe GPUで測定する。
これらには、この中核演算の外側の他の演算のコスト、例えば大域畳み込みモデルにおける畳み込みカーネルの計算や、注意におけるQKV射影の計算は含まれないことに注意する。

ベースラインとして、カーネル融合なしのPyTorchによる標準的な並列スキャンを実装する。これにはパラメータ $\overline{\bm{A}},\overline{\bm{B}},\bm{C}$ をHBMに実体化する必要がある。

我々のスキャン実装は離散化ステップと並列スキャンを融合し、大きなパラメータすべてをHBMに実体化するコストを回避する。

畳み込みについては、PyTorchの標準実装を用いる。これは入力とフィルタに対して別々にFFTを実行し、周波数領域で乗算し、次に逆FFTを実行して結果を得る。理論計算量は系列長 $L$ に対して $O(L\log(L))$ である。

注意については、我々が知る最速の実装（FlashAttention-2（Dao, 2024））と、因果マスク付きで比較する。因果マスク付きのFlashAttention-2は、注意要素のおよそ半分だけが計算されるため、因果マスクなしの場合より約1.7倍高速であることに注意する。

バッチサイズ1を用い、系列長を $2^{9}=512$、$2^{10}\approx 1K$、$2^{11}\approx 2K$ から $2^{19}\approx 500K$ まで増やす（ベースラインの一部は500Kに達する前にメモリ不足になる）。
モデル次元 $D=1024$ と状態次元 $N=16$ を用いる。
大規模学習で最も一般的に用いられるデータ型であるBF16入力で測定する。

##### エンドツーエンド推論（End-to-end Inference）。

Mamba 1.4Bモデルと未学習のMamba 6.9Bモデルの推論スループットを、1.3Bと6.7Bサイズの標準的なTransformer（GPT3アーキテクチャ）と比較して測定する。
Huggingface transformersライブラリの標準的なTransformer実装を用いる。

プロンプト長を2048、生成長を128に設定する。バッチサイズを1、2、4、8、16、32、64から128まで変え、128トークンを生成するのにかかる時間を測定する。次にスループット（tokens/s）を $\text{batch size}\times 128/\text{time taken}$ として計算する。
測定を3回繰り返し、平均を取る。
測定はA100 80GB PCIe GPUで行われる。

##### メモリベンチマーク（Memory Benchmark）。

メモリ使用量は、ほとんどの深層系列モデルと同様に、活性化テンソルのサイズに比例してスケールする。1基のA100 80GB GPUにおける125Mモデルの学習メモリ要件の測定を報告する。各バッチは長さ2048の系列からなる。我々が知る最もメモリ効率的なTransformer実装（torch.compileによるカーネル融合とFlashAttention-2を用いたもの）と比較する。表7（Table 7）は、Mambaのメモリ要件が、極めて最適化された実装を持つ同程度のサイズのTransformerと同等であることを示し、将来Mambaのメモリフットプリントがさらに改善されることを期待する。

> **表7（Table 7）：**（メモリベンチマーク。）Mambaのメモリフットプリントは、最も最適化されたTransformerと同等である。125Mモデルの結果。

| バッチサイズ | Transformer（FlashAttention-2付き） | Mamba |
|---|---|---|
| 1 | 4.6GB | 4.8GB |
| 2 | 5.2GB | 5.8GB |
| 4 | 6.9GB | 7.3GB |
| 8 | 11.5GB | 12.3GB |
| 16 | 20.7GB | 23.1GB |
| 32 | 34.5GB | 38.2GB |

![Table 7 切り抜き](../images/table7.png)

## 章まとめ

- E.1 合成タスク：選択的コピーは系列長4096・語彙16・記憶対象16トークン、2層・$D=64$、400Kステップ・学習率0.0001・バッチ64。インダクションヘッド（表3）は系列長 $2^{8}=256$ で学習し $2^{6}=64$〜$2^{20}=1048576$ でテスト。Mamba（74K）は $2^{20}$ まで完全な汎化（✓）を維持する唯一のモデルで、MHA系（137K）は $2^{15}$ 以降メモリ不足、H3（153K）は $2^{20}$ で7.4、Hyena（69M、パラメータの大半は学習可能な位置符号化）は $2^{20}$ で9.8まで低下する。学習率はMambaのみ $1e-3$、他は $2e-4$ が最良。
- E.2 言語モデリング：スケーリング則はGPT3レシピ＋Pile＋GPT2トークナイザ。モデルサイズは表4の通り125M（12層・768次元・4800ステップ・2.5Bトークン）から1.3B（24層・2048次元・50000ステップ・26Bトークン）まで、バッチは0.5Mトークン。改良レシピはピーク学習率GPT3値の5倍から $1e-5$ へのコサイン減衰、バイアスなし、RMSNorm、$\beta=(.9,.95)$。追加アブレーション（Figure 17）では、MambaへのMLP／MHA交互配置はどちらも影響が小さく、改良レシピの効果が大きく、内側LTI SSMの選択（Hyena対S4）は重要でなく、ヘッド次元8への拡張が効く。下流評価は300Bトークン・GPT-NeoXトークナイザで、LAMBADA・HellaSwag・PIQA・ARC-challenge・ARC-easy・WinoGrandeの6タスク。
- E.3 DNAモデリング：HG38は長さ $2^{17}=131072$ のセグメント34021個（約45億トークン）。HyenaDNAと異なり学習データ全体を使い、$L\le 2^{17}$ では分割、$L>2^{17}$ では各セグメントから2サンプル作るため $2^{20}$ では16倍のトークンになる。モデルサイズはブロック4〜12・次元64〜512・250K〜40.7M（Mambaのブロック数は2倍）。最適学習率はTransformer++/HyenaDNAが2e-3、Mambaが8e-3。コンテキスト長スケーリングはステップあたり $2^{24}\approx16M$ トークン、系列長ウォームアップ（$2^{10}$ から各長さ2エポック）付き。大型類人猿分類（表5、ランダム推測20%）では $2^{20}$ でHyenaDNA 1.4Mが54.87、Mamba 1.4Mが71.67、Mamba 7Mが81.31。
- E.4 音声：YouTubeMixはステージあたり3ブロック（計15）・プーリング係数16・$D=64$・約3.5Mパラメータ、8ビットmu-lawで語彙256、最長系列 $468\times2048=958464$（表6に系列長とバッチサイズ）。200Kステップ・最大学習率0.002。SSMパラメータ化アブレーション（Figure 18）では、滑らかな音声波形ではS4→S6（選択機構）がむしろ性能を損ない、内側層だけのアブレーションでは差が劇的に縮小する。実数値SSMは複素数値SSMに劣る。SC09は学習率0.002・200000ステップ・バッチ16で、大モデルはステージあたり15層・$D=96$・プーリング係数4、アブレーション各モデルは約6Mパラメータ。
- E.5 効率ベンチマーク：並列スキャンを畳み込み・注意（FlashAttention-2、因果マスク付きで約1.7倍高速）と比較。A100 80GB PCIe、バッチ1、系列長 $2^{9}=512$〜$2^{19}\approx500K$、$D=1024$、$N=16$、BF16。推論はMamba 1.4B／未学習6.9B対Transformer 1.3B／6.7B、プロンプト2048・生成128、バッチ1〜128、3回平均。メモリ（表7、125Mモデル、系列長2048）はバッチ1でTransformer（FlashAttention-2付き）4.6GB対Mamba 4.8GB、バッチ32で34.5GB対38.2GBと同等。
- 確認メモ：Figure 17のキャプションはarXiv HTML版（v2）でも「(Left) Instead of (Right) Instead of」と途中で切れており、原文・直訳ともそのまま収録した。E.3.3の「系列長 $2^{2}0$」もHTML版の表記そのままである（文脈上 $2^{20}$ の意）。
