# Part 7: Model Training

How a model learns, from raw data to a tuned assistant.

<img src="../images/parts/7-model-training.png" width="100%" alt="">

[← Part 6: Faster, Cheaper Inference](6-faster-cheaper-inference.md) · [Home](../README.md) · [Part 8: GPUs and Scale →](8-gpus-and-scale.md)

- [Data Collection and Cleaning](#data-collection-and-cleaning)
- [Tokenizer Training](#tokenizer-training)
- [Pretraining](#pretraining)
- [Loss Function](#loss-function)
- [Backpropagation](#backpropagation)
- [Optimizers](#optimizers)
- [Learning Rate Schedule](#learning-rate-schedule)
- [Scaling Laws](#scaling-laws)
- [Fine-tuning](#fine-tuning)
- [LoRA](#lora)
- [QLoRA](#qlora)
- [Instruction Tuning](#instruction-tuning)
- [RLHF](#rlhf)
- [DPO](#dpo)
- [Reinforcement Fine-tuning](#reinforcement-fine-tuning)
- [Synthetic Data](#synthetic-data)
- [Mixed Precision](#mixed-precision)
- [Gradient Accumulation and Checkpointing](#gradient-accumulation-and-checkpointing)
- [Benchmarks](#benchmarks)

---

## Data Collection and Cleaning

Gather text, then remove junk, copies and private data.

<a href="../images/085-data-collection-and-cleaning.png"><img src="../images/085-data-collection-and-cleaning.png" width="560" alt="Data Collection and Cleaning: Gather text, then remove junk, copies and private data."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Washing and sorting rice before cooking.
- **Why it helps:** Clean data often matters more than a bigger model.
- **Watch out:** Check you have the right to use the data.

</details>

---

## Tokenizer Training

Learn which text pieces become tokens.

<a href="../images/086-tokenizer-training.png"><img src="../images/086-tokenizer-training.png" width="560" alt="Tokenizer Training: Learn which text pieces become tokens."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Creating shorthand for words you write often.
- **Why it helps:** Good tokens mean shorter, cheaper sequences.
- **Watch out:** Changing the tokenizer later means retraining.

</details>

---

## Pretraining

The model learns language by predicting the next token.

<a href="../images/087-pretraining.png"><img src="../images/087-pretraining.png" width="560" alt="Pretraining: The model learns language by predicting the next token."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A child learning by hearing millions of sentences.
- **Why it helps:** Gives broad knowledge for later tasks.
- **Watch out:** Very expensive. Few teams need to do it from scratch.

</details>

---

## Loss Function

A number that says how wrong the prediction was.

<a href="../images/088-loss-function.png"><img src="../images/088-loss-function.png" width="560" alt="Loss Function: A number that says how wrong the prediction was."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Your score in darts: distance from the centre.
- **Why it helps:** Training tries to push this number down. Example values.
- **Watch out:** Low training loss can mean memorising. Check unseen data.

</details>

---

## Backpropagation

Work out how much each weight caused the error.

<a href="../images/089-backpropagation.png"><img src="../images/089-backpropagation.png" width="560" alt="Backpropagation: Work out how much each weight caused the error."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Tracing a wrong dish back to the extra salt.
- **Why it helps:** Makes learning billions of weights possible.
- **Watch out:** Gradients can explode or vanish. Watch them.

</details>

---

## Optimizers

The rule that turns gradients into weight updates.

<a href="../images/090-optimizers.png"><img src="../images/090-optimizers.png" width="560" alt="Optimizers: The rule that turns gradients into weight updates."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Walking downhill in fog, using your past steps.
- **Why it helps:** Faster and steadier training.
- **Watch out:** Settings copied from another model may not suit yours.

</details>

---

## Learning Rate Schedule

How big each update step is over time.

<a href="../images/091-learning-rate-schedule.png"><img src="../images/091-learning-rate-schedule.png" width="560" alt="Learning Rate Schedule: How big each update step is over time."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Driving: start gently, cruise, slow to park.
- **Why it helps:** Stable start and a better finish.
- **Watch out:** Too high diverges. Too low wastes GPU hours.

</details>

---

## Scaling Laws

Loss falls predictably as model, data and compute grow.

<a href="../images/092-scaling-laws.png"><img src="../images/092-scaling-laws.png" width="560" alt="Scaling Laws: Loss falls predictably as model, data and compute grow."></a>

<details>
<summary>Text version</summary>

- **Think of it:** More practice helps, but each extra hour helps a bit less.
- **Why it helps:** Helps plan size and data before spending. Illustrative loss.
- **Watch out:** Lower loss does not guarantee every skill improves.

</details>

---

## Fine-tuning

Train an existing model further on your examples.

<a href="../images/093-fine-tuning.png"><img src="../images/093-fine-tuning.png" width="560" alt="Fine-tuning: Train an existing model further on your examples."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A trained chef learning your family recipes.
- **Why it helps:** Consistent style and format for a narrow task.
- **Watch out:** It is not the best way to add changing facts. Use RAG.

</details>

---

## LoRA

Train small add-on matrices and freeze the big model.

<a href="../images/094-lora.png"><img src="../images/094-lora.png" width="560" alt="LoRA: Train small add-on matrices and freeze the big model."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Sticky notes in a textbook instead of reprinting it.
- **Why it helps:** Much less memory and storage.
- **Watch out:** May fall short when the task needs big changes.

</details>

---

## QLoRA

LoRA on top of a 4-bit quantized base model.

<a href="../images/095-qlora.png"><img src="../images/095-qlora.png" width="560" alt="QLoRA: LoRA on top of a 4-bit quantized base model."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Studying from a compact pocket edition and adding notes.
- **Why it helps:** Fine-tune larger models on a single GPU.
- **Watch out:** Training can be slower, and check quality after.

</details>

---

## Instruction Tuning

Teach a model to follow requests.

<a href="../images/096-instruction-tuning.png"><img src="../images/096-instruction-tuning.png" width="560" alt="Instruction Tuning: Teach a model to follow requests."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Training new staff with example customer replies.
- **Why it helps:** Turns a text predictor into a helpful assistant.
- **Watch out:** It copies the flaws in the examples.

</details>

---

## RLHF

Learn from human preferences using a reward model.

<a href="../images/097-rlhf.png"><img src="../images/097-rlhf.png" width="560" alt="RLHF: Learn from human preferences using a reward model."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A singer improving from audience response.
- **Why it helps:** Better tone, helpfulness and safety.
- **Watch out:** It can learn to please rather than be right.

</details>

---

## DPO

Learn directly from preferred and rejected answers.

<a href="../images/098-dpo.png"><img src="../images/098-dpo.png" width="560" alt="DPO: Learn directly from preferred and rejected answers."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Showing “do this, not that”.
- **Why it helps:** Simpler than RLHF: no separate reward model.
- **Watch out:** Noisy preference pairs teach noisy behaviour.

</details>

---

## Reinforcement Fine-tuning

Reward the model when a grader says the result is good.

<a href="../images/099-reinforcement-fine-tuning.png"><img src="../images/099-reinforcement-fine-tuning.png" width="560" alt="Reinforcement Fine-tuning: Reward the model when a grader says the result is good."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Practising sums with an answer checker.
- **Why it helps:** Strong for tasks with checkable results, like code.
- **Watch out:** A weak grader gets gamed.

</details>

---

## Synthetic Data

Training examples generated by a model.

<a href="../images/100-synthetic-data.png"><img src="../images/100-synthetic-data.png" width="560" alt="Synthetic Data: Training examples generated by a model."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Mock exam papers for extra practice.
- **Why it helps:** Covers rare cases cheaply.
- **Watch out:** Unchecked, it repeats errors and loses variety.

</details>

---

## Mixed Precision

Use smaller number formats where it is safe.

<a href="../images/101-mixed-precision.png"><img src="../images/101-mixed-precision.png" width="560" alt="Mixed Precision: Use smaller number formats where it is safe."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Rounding prices in rough work, exact in the final bill.
- **Why it helps:** Faster training and bigger batches.
- **Watch out:** Watch for unstable values, especially with FP16.

</details>

---

## Gradient Accumulation and Checkpointing

Two tricks to train with less GPU memory.

<a href="../images/102-gradient-accumulation-and-checkpointing.png"><img src="../images/102-gradient-accumulation-and-checkpointing.png" width="560" alt="Gradient Accumulation and Checkpointing: Two tricks to train with less GPU memory."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Carrying bags in two trips; redoing a sum instead of saving it.
- **Why it helps:** Bigger effective batch and model on the same GPU.
- **Watch out:** Both trade time for memory.

</details>

---

## Benchmarks

Standard tests used to compare models.

<a href="../images/103-benchmarks.png"><img src="../images/103-benchmarks.png" width="560" alt="Benchmarks: Standard tests used to compare models."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Board exam marks: useful, not the whole person.
- **Why it helps:** Quick first filter. Example scores.
- **Watch out:** Test leakage inflates results. Always test on your own task.

</details>

---

[← Part 6: Faster, Cheaper Inference](6-faster-cheaper-inference.md) · [Home](../README.md) · [Part 8: GPUs and Scale →](8-gpus-and-scale.md)
