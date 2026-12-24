# Part 1: LLM Basics

The words you need before anything else.

<img src="../images/parts/1-llm-basics.png" width="100%" alt="">

[Home](../README.md) · [Part 2: RAG and Context →](2-rag-and-context.md)

- [AI vs ML vs GenAI](#ai-vs-ml-vs-genai)
- [Tokens](#tokens)
- [Embeddings](#embeddings)
- [Attention](#attention)
- [Transformer](#transformer)
- [Next-token Prediction](#next-token-prediction)
- [Context Window](#context-window)
- [Sampling and Temperature](#sampling-and-temperature)
- [Hallucination](#hallucination)
- [Prompting](#prompting)
- [Reasoning Models](#reasoning-models)
- [Multimodal Models](#multimodal-models)

---

## AI vs ML vs GenAI

Four names that sit inside each other.

<a href="../images/001-ai-vs-ml-vs-genai.png"><img src="../images/001-ai-vs-ml-vs-genai.png" width="560" alt="AI vs ML vs GenAI: Four names that sit inside each other."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Vehicle, car, electric car: each one is a type of the one before.
- **Why it helps:** You pick the right tool instead of using GenAI for everything.
- **Watch out:** A simple rule or small ML model is often cheaper and more reliable.

</details>

---

## Tokens

Models read text as small pieces, not as words.

<a href="../images/002-tokens.png"><img src="../images/002-tokens.png" width="560" alt="Tokens: Models read text as small pieces, not as words."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Breaking a chapati into bite-size pieces before eating.
- **Why it helps:** Cost, speed and limits are all counted in tokens.
- **Watch out:** Indian languages often need more tokens than English for the same meaning.

</details>

---

## Embeddings

Text becomes a list of numbers that captures meaning.

<a href="../images/003-embeddings.png"><img src="../images/003-embeddings.png" width="560" alt="Embeddings: Text becomes a list of numbers that captures meaning."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A map where similar shops sit on the same street.
- **Why it helps:** Lets software search by meaning, not exact words.
- **Watch out:** Similar does not always mean correct. “Approved” and “not approved” can look close.

</details>

---

## Attention

Each token decides which other tokens matter to it.

<a href="../images/004-attention.png"><img src="../images/004-attention.png" width="560" alt="Attention: Each token decides which other tokens matter to it."></a>

<details>
<summary>Text version</summary>

- **Think of it:** In a meeting you listen most to the person who answers your question.
- **Why it helps:** This is how a model links “it” to the right word.
- **Watch out:** Work grows quickly as the text gets longer.

</details>

---

## Transformer

The building block design behind most LLMs.

<a href="../images/005-transformer.png"><img src="../images/005-transformer.png" width="560" alt="Transformer: The building block design behind most LLMs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** An assembly line where each station improves the same product.
- **Why it helps:** It handles long text and trains well on many GPUs.
- **Watch out:** The design gives ability, not truth. Data still decides quality.

</details>

---

## Next-token Prediction

An LLM writes by guessing one next token, again and again.

<a href="../images/006-next-token-prediction.png"><img src="../images/006-next-token-prediction.png" width="560" alt="Next-token Prediction: An LLM writes by guessing one next token, again and again."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Phone keyboard suggestions, but far stronger.
- **Why it helps:** Explains streaming replies and why long answers take longer.
- **Watch out:** A likely sentence can still be a wrong one.

</details>

---

## Context Window

The maximum text a model can see in one go.

<a href="../images/007-context-window.png"><img src="../images/007-context-window.png" width="560" alt="Context Window: The maximum text a model can see in one go."></a>

<details>
<summary>Text version</summary>

- **Think of it:** The size of your study table. Only what fits can be used.
- **Why it helps:** Decides how much history and data you can pass.
- **Watch out:** A bigger window costs more, and models can miss details in the middle.

</details>

---

## Sampling and Temperature

Settings that control how adventurous the next word is.

<a href="../images/008-sampling-and-temperature.png"><img src="../images/008-sampling-and-temperature.png" width="560" alt="Sampling and Temperature: Settings that control how adventurous the next word is."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Ordering your usual dish or trying something new.
- **Why it helps:** Match the style of output to the job.
- **Watch out:** Low temperature does not make an answer true.

</details>

---

## Hallucination

The model states something false with full confidence.

<a href="../images/009-hallucination.png"><img src="../images/009-hallucination.png" width="560" alt="Hallucination: The model states something false with full confidence."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A student who never leaves an exam answer blank.
- **Why it helps:** Knowing this, you design checks, sources and “I don’t know”.
- **Watch out:** Fake citations, names and numbers look very real.

</details>

---

## Prompting

Giving clear instructions so the model does the right job.

<a href="../images/010-prompting.png"><img src="../images/010-prompting.png" width="560" alt="Prompting: Giving clear instructions so the model does the right job."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Briefing a new colleague on the first day.
- **Why it helps:** Often the cheapest way to improve quality.
- **Watch out:** Vague prompts give vague answers. Test on many inputs.

</details>

---

## Reasoning Models

Models that spend extra steps thinking before answering.

<a href="../images/011-reasoning-models.png"><img src="../images/011-reasoning-models.png" width="560" alt="Reasoning Models: Models that spend extra steps thinking before answering."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Doing rough work before writing the final answer.
- **Why it helps:** Better results on multi-step problems.
- **Watch out:** Thinking tokens add cost and delay. Don’t use it for easy tasks.

</details>

---

## Multimodal Models

One model that works with text, images, audio or video.

<a href="../images/012-multimodal-models.png"><img src="../images/012-multimodal-models.png" width="560" alt="Multimodal Models: One model that works with text, images, audio or video."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A doctor who reads the report, sees the scan and hears the patient.
- **Why it helps:** Handles invoices, screenshots and voice in one system.
- **Watch out:** Small text in images and fine detail can be misread.

</details>

---

[Home](../README.md) · [Part 2: RAG and Context →](2-rag-and-context.md)
