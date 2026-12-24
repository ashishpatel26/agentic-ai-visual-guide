# Part 6: Faster, Cheaper Inference

Serve answers with less money and less waiting.

<img src="../images/parts/6-faster-cheaper-inference.png" width="100%" alt="">

[← Part 5: Production and Safety](5-production-and-safety.md) · [Home](../README.md) · [Part 7: Model Training →](7-model-training.md)

- [Context Trimming](#context-trimming)
- [Semantic Cache](#semantic-cache)
- [Model Routing](#model-routing)
- [Parallel Tool Calls](#parallel-tool-calls)
- [KV Cache](#kv-cache)
- [Prompt Caching](#prompt-caching)
- [Sliding Window](#sliding-window)
- [Quantization](#quantization)
- [Distillation](#distillation)
- [Mixture of Experts (MoE)](#mixture-of-experts-moe)
- [Continuous Batching](#continuous-batching)
- [Paged Attention](#paged-attention)
- [Flash Attention](#flash-attention)
- [Speculative Decoding](#speculative-decoding)

---

## Context Trimming

Send the model only what it needs for this question. Drop or shorten the rest.

<a href="../images/071-context-trimming.png"><img src="../images/071-context-trimming.png" width="560" alt="Context Trimming: Send the model only what it needs for this question. Drop or shorten the rest."></a>

<details>
<summary>Text version</summary>

- **Think of it:** You pack a small bag for a day trip. You don’t carry the whole cupboard.
- **Why it helps:** You pay for every input token. Fewer tokens also means a quicker first word.
- **Watch out:** Cut too much and the model forgets a key fact. Test answers after trimming.

</details>

---

## Semantic Cache

If a new question means the same as an old one, reuse the old answer.

<a href="../images/072-semantic-cache.png"><img src="../images/072-semantic-cache.png" width="560" alt="Semantic Cache: If a new question means the same as an old one, reuse the old answer."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A shopkeeper hears “price?” and “how much?” and gives the same reply.
- **Why it helps:** Repeat questions skip the model fully. The reply comes back almost at once.
- **Watch out:** “Cancel order” and “cancel account” look close. Set a strict match score.

</details>

---

## Model Routing

Send easy questions to a small model and hard ones to a big model.

<a href="../images/073-model-routing.png"><img src="../images/073-model-routing.png" width="560" alt="Model Routing: Send easy questions to a small model and hard ones to a big model."></a>

<details>
<summary>Text version</summary>

- **Think of it:** For a small cold you visit the local clinic. You don’t call a heart surgeon.
- **Why it helps:** Small models cost less per token and reply faster. You save on every easy question.
- **Watch out:** A wrong route gives a weak answer. Add a fallback to the bigger model.

</details>

---

## Parallel Tool Calls

When an agent needs many tools, call them together. Don’t wait one by one.

<a href="../images/074-parallel-tool-calls.png"><img src="../images/074-parallel-tool-calls.png" width="560" alt="Parallel Tool Calls: When an agent needs many tools, call them together. Don’t wait one by one."></a>

<details>
<summary>Text version</summary>

- **Think of it:** While rice cooks, you cut the vegetables. You don’t stand and watch the rice.
- **Why it helps:** Total wait equals the slowest tool, not the sum. Fewer model round trips too.
- **Watch out:** Only for tools that don’t need each other’s result. Book after you search.

</details>

---

## KV Cache

The model writes one token at a time. It saves its notes on old tokens and reuses them.

<a href="../images/075-kv-cache.png"><img src="../images/075-kv-cache.png" width="560" alt="KV Cache: The model writes one token at a time. It saves its notes on old tokens and reuses them."></a>

> **Correction:** the caption mentions blue and green. In this picture, **dark orange** means worked out now and **light orange** means read from memory.

<details>
<summary>Text version</summary>

- **Think of it:** You keep notes while reading a book. You don’t restart from page 1 every time.
- **Why it helps:** Each new token needs only its own work. Long answers become much faster.
- **Watch out:** The notes fill GPU memory. Long chats and many users make them very big.

</details>

---

## Prompt Caching

Many requests start with the same text. Process that part once, then reuse it.

<a href="../images/076-prompt-caching.png"><img src="../images/076-prompt-caching.png" width="560" alt="Prompt Caching: Many requests start with the same text. Process that part once, then reuse it."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A teacher writes the rules on the board once, then takes many questions.
- **Why it helps:** It is the KV cache shared across requests. Cached input is cheaper and starts faster.
- **Watch out:** The start must match exactly. Put fixed text first and changing text last.

</details>

---

## Sliding Window

Each token looks only at the last few tokens, not at the full text.

<a href="../images/077-sliding-window.png"><img src="../images/077-sliding-window.png" width="560" alt="Sliding Window: Each token looks only at the last few tokens, not at the full text."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Looking out of a train window. You see what is near, and old stations go away.
- **Why it helps:** The KV cache stops growing after a fixed size. Long text stays affordable.
- **Watch out:** Old details can get lost. Many models mix window layers with full layers.

</details>

---

## Quantization

Store the model’s numbers with fewer digits. The model becomes much smaller.

<a href="../images/078-quantization.png"><img src="../images/078-quantization.png" width="560" alt="Quantization: Store the model’s numbers with fewer digits. The model becomes much smaller."></a>

<details>
<summary>Text version</summary>

- **Think of it:** You save a photo as JPEG. The file is small and your eye sees little change.
- **Why it helps:** It fits on fewer or cheaper GPUs, and less data moves for each token.
- **Watch out:** Going too low hurts maths, code and rare languages. Test on your own tasks.

</details>

---

## Distillation

A big model teaches a small model. Then you run only the small one.

<a href="../images/079-distillation.png"><img src="../images/079-distillation.png" width="560" alt="Distillation: A big model teaches a small model. Then you run only the small one."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A senior trains a junior. After that the junior handles the daily work alone.
- **Why it helps:** A small model does less maths per token, so each reply is cheaper and faster.
- **Watch out:** The student is good at what it was taught. Outside that area it can be weak.

</details>

---

## Mixture of Experts (MoE)

One big model made of many experts. Only a few of them work on each token.

<a href="../images/080-mixture-of-experts-moe.png"><img src="../images/080-mixture-of-experts-moe.png" width="560" alt="Mixture of Experts (MoE): One big model made of many experts. Only a few of them work on each token."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A hospital has many doctors. For a tooth problem only the dentist sees you.
- **Why it helps:** You get big-model quality while running only a small part of it each time.
- **Watch out:** All experts still sit in memory. You save compute, not memory space.

</details>

---

## Continuous Batching

As soon as one reply finishes, a new request takes its place on the GPU.

<a href="../images/081-continuous-batching.png"><img src="../images/081-continuous-batching.png" width="560" alt="Continuous Batching: As soon as one reply finishes, a new request takes its place on the GPU."></a>

<details>
<summary>Text version</summary>

- **Think of it:** In a shared auto, one person gets down and the next person sits at once.
- **Why it helps:** The GPU stays busy, so the same machine serves many more users.
- **Watch out:** With too many users together, each one’s reply slows down. Set a limit.

</details>

---

## Paged Attention

Cut the KV cache into small blocks. Give a user one more block only when needed.

<a href="../images/082-paged-attention.png"><img src="../images/082-paged-attention.png" width="560" alt="Paged Attention: Cut the KV cache into small blocks. Give a user one more block only when needed."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A hotel gives rooms one by one. It doesn’t lock a full floor for one guest.
- **Why it helps:** Very little GPU memory is wasted, so more users fit on the same GPU.
- **Watch out:** If blocks run out, some requests must pause. Watch your memory use.

</details>

---

## Flash Attention

Same maths, same answer. It just moves much less data inside the GPU.

<a href="../images/083-flash-attention.png"><img src="../images/083-flash-attention.png" width="560" alt="Flash Attention: Same maths, same answer. It just moves much less data inside the GPU."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Keep the masala box near the stove. Don’t walk to the store room each time.
- **Why it helps:** GPUs often wait for data, not for maths. Fewer trips means faster long text.
- **Watch out:** It needs a supported GPU and library. Often it is just one setting to turn on.

</details>

---

## Speculative Decoding

A small model guesses the next few tokens. The big model checks them in one go.

<a href="../images/084-speculative-decoding.png"><img src="../images/animated/speculative-decoding.svg" width="560" alt="Speculative Decoding: A small model guesses the next few tokens. The big model checks them in one go."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A junior writes the draft, the senior signs it. That is faster than senior typing.
- **Why it helps:** Checking many tokens together takes about as long as writing just one.
- **Watch out:** Bad guesses waste work. The gain also drops when the GPU is already full.

</details>

---

[← Part 5: Production and Safety](5-production-and-safety.md) · [Home](../README.md) · [Part 7: Model Training →](7-model-training.md)
