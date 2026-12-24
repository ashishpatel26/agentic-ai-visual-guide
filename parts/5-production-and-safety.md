# Part 5: Production and Safety

Measure, protect and run AI systems.

<img src="../images/parts/5-production-and-safety.png" width="100%" alt="">

[← Part 4: Agentic AI Architecture](4-agentic-ai-architecture.md) · [Home](../README.md) · [Part 6: Faster, Cheaper Inference →](6-faster-cheaper-inference.md)

- [Evals](#evals)
- [Golden Datasets](#golden-datasets)
- [LLM as Judge](#llm-as-judge)
- [Tracing](#tracing)
- [Observability](#observability)
- [Guardrails](#guardrails)
- [Prompt Injection](#prompt-injection)
- [Tool Permissions](#tool-permissions)
- [PII Protection](#pii-protection)
- [Red Teaming](#red-teaming)
- [Versioning](#versioning)
- [Canary Releases](#canary-releases)
- [Fallbacks](#fallbacks)
- [Rate Limits](#rate-limits)
- [LLMOps Pipeline](#llmops-pipeline)
- [Cost Tracking](#cost-tracking)

---

## Evals

Tests that score how well your AI does its job.

<a href="../images/055-evals.png"><img src="../images/055-evals.png" width="560" alt="Evals: Tests that score how well your AI does its job."></a>

<details>
<summary>Text version</summary>

- **Think of it:** An exam paper for every new version.
- **Why it helps:** You change prompts and models with confidence.
- **Watch out:** A high score on weak tests means little.

</details>

---

## Golden Datasets

A trusted set of inputs with expected answers.

<a href="../images/056-golden-datasets.png"><img src="../images/056-golden-datasets.png" width="560" alt="Golden Datasets: A trusted set of inputs with expected answers."></a>

<details>
<summary>Text version</summary>

- **Think of it:** The answer key teachers use for marking.
- **Why it helps:** A stable yardstick across versions.
- **Watch out:** Update it, or it stops matching real use.

</details>

---

## LLM as Judge

A model scores another model’s answer using a rubric.

<a href="../images/057-llm-as-judge.png"><img src="../images/057-llm-as-judge.png" width="560" alt="LLM as Judge: A model scores another model’s answer using a rubric."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A second examiner checking papers.
- **Why it helps:** Scales review far beyond manual work.
- **Watch out:** Judges have biases. Compare with human scores first.

</details>

---

## Tracing

A step-by-step record of one request.

<a href="../images/058-tracing.png"><img src="../images/058-tracing.png" width="560" alt="Tracing: A step-by-step record of one request."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Courier tracking for every parcel.
- **Why it helps:** Find exactly which step failed or was slow. Example timings.
- **Watch out:** Traces hold user data. Mask and limit access.

</details>

---

## Observability

Watching the health of the whole system.

<a href="../images/059-observability.png"><img src="../images/059-observability.png" width="560" alt="Observability: Watching the health of the whole system."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A car dashboard showing speed and fuel.
- **Why it helps:** Problems show before users complain. Example values.
- **Watch out:** Green latency charts don’t prove answers are right.

</details>

---

## Guardrails

Checks that block unsafe input, output or actions.

<a href="../images/060-guardrails.png"><img src="../images/060-guardrails.png" width="560" alt="Guardrails: Checks that block unsafe input, output or actions."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Barriers on a mountain road.
- **Why it helps:** Reduces harmful or off-topic behaviour.
- **Watch out:** Too strict blocks real users. No guardrail is perfect.

</details>

---

## Prompt Injection

Hidden instructions in content trick the model.

<a href="../images/061-prompt-injection.png"><img src="../images/animated/prompt-injection.svg" width="560" alt="Prompt Injection: Hidden instructions in content trick the model."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A forged note slipped into your inbox.
- **Why it helps:** Knowing it, you limit what the agent can do.
- **Watch out:** No prompt fully prevents it. Control permissions.

</details>

---

## Tool Permissions

Each tool gets only the access it needs.

<a href="../images/062-tool-permissions.png"><img src="../images/062-tool-permissions.png" width="560" alt="Tool Permissions: Each tool gets only the access it needs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A new employee gets a limited ID card.
- **Why it helps:** A mistake cannot become a disaster.
- **Watch out:** Shared admin keys remove all protection.

</details>

---

## PII Protection

Keep personal data from leaking.

<a href="../images/063-pii-protection.png"><img src="../images/063-pii-protection.png" width="560" alt="PII Protection: Keep personal data from leaking."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Covering your card number when sharing a photo.
- **Why it helps:** Protects users and helps meet privacy laws.
- **Watch out:** Detectors miss things. Don’t log raw data.

</details>

---

## Red Teaming

Attack your own system to find weak points.

<a href="../images/064-red-teaming.png"><img src="../images/064-red-teaming.png" width="560" alt="Red Teaming: Attack your own system to find weak points."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A fire drill before a real fire.
- **Why it helps:** Finds problems before outsiders do.
- **Watch out:** One round is not enough. Repeat after changes.

</details>

---

## Versioning

Track every prompt, model, tool and dataset change.

<a href="../images/065-versioning.png"><img src="../images/065-versioning.png" width="560" alt="Versioning: Track every prompt, model, tool and dataset change."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Dated copies of a contract.
- **Why it helps:** You can explain and undo any change.
- **Watch out:** Pin model versions where possible; silent updates change behaviour.

</details>

---

## Canary Releases

Give a new version to a few users first.

<a href="../images/066-canary-releases.png"><img src="../images/066-canary-releases.png" width="560" alt="Canary Releases: Give a new version to a few users first."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Tasting a spoonful before serving the pot.
- **Why it helps:** A bad release hurts few people.
- **Watch out:** Rare failures may not show in a small group.

</details>

---

## Fallbacks

A backup when a model or tool fails.

<a href="../images/067-fallbacks.png"><img src="../images/067-fallbacks.png" width="560" alt="Fallbacks: A backup when a model or tool fails."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A generator when the power goes.
- **Why it helps:** The service stays up.
- **Watch out:** Test the backup. It may behave differently.

</details>

---

## Rate Limits

Cap how many requests or tokens can be used.

<a href="../images/068-rate-limits.png"><img src="../images/068-rate-limits.png" width="560" alt="Rate Limits: Cap how many requests or tokens can be used."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A token number at the bank.
- **Why it helps:** Controls cost and stops abuse.
- **Watch out:** Retry with increasing delays, or you make it worse.

</details>

---

## LLMOps Pipeline

The repeatable path from change to production.

<a href="../images/069-llmops-pipeline.png"><img src="../images/069-llmops-pipeline.png" width="560" alt="LLMOps Pipeline: The repeatable path from change to production."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A restaurant improving a dish from customer comments.
- **Why it helps:** Quality improves steadily, not by luck.
- **Watch out:** Feedback is useless unless it becomes new test cases.

</details>

---

## Cost Tracking

Know what each feature and user costs.

<a href="../images/070-cost-tracking.png"><img src="../images/070-cost-tracking.png" width="560" alt="Cost Tracking: Know what each feature and user costs."></a>

<details>
<summary>Text version</summary>

- **Think of it:** An itemised phone bill.
- **Why it helps:** You fix the biggest spend first. Example figures.
- **Watch out:** Count retries, tools and embeddings too, not only chat tokens.

</details>

---

[← Part 4: Agentic AI Architecture](4-agentic-ai-architecture.md) · [Home](../README.md) · [Part 6: Faster, Cheaper Inference →](6-faster-cheaper-inference.md)
