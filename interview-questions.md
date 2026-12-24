# Interview Questions

[Home](README.md)

Try to answer first, then open each one to check.

<details>
<summary><b>1. What is a token?</b></summary>

A small piece of text the model reads and writes. Cost and limits are counted in tokens.

</details>

<details>
<summary><b>2. Why do LLMs hallucinate?</b></summary>

They produce likely text, not verified facts. Retrieval, checks and allowing “I don’t know” reduce it.

</details>

<details>
<summary><b>3. RAG or fine-tuning?</b></summary>

RAG for changing or private facts. Fine-tuning for consistent style or a narrow skill.

</details>

<details>
<summary><b>4. How does chunk size matter?</b></summary>

Too big adds noise; too small loses meaning. Test on real questions.

</details>

<details>
<summary><b>5. Why use hybrid search?</b></summary>

Keywords catch exact codes; vectors catch similar meaning.

</details>

<details>
<summary><b>6. What makes something an agent?</b></summary>

The model chooses its next step and uses tools in a loop toward a goal.

</details>

<details>
<summary><b>7. What is MCP?</b></summary>

A standard way for AI apps to connect to tools and data sources.

</details>

<details>
<summary><b>8. When would you avoid multi-agent?</b></summary>

When one agent or a fixed workflow does the job. Extra agents add cost and failure points.

</details>

<details>
<summary><b>9. How do you stop a runaway agent?</b></summary>

Limit steps, time and spend, detect repeats, and require approval for risky actions.

</details>

<details>
<summary><b>10. How do you defend against prompt injection?</b></summary>

Treat outside content as untrusted, limit permissions, approve risky actions and log everything.

</details>

<details>
<summary><b>11. How do you evaluate an LLM app?</b></summary>

A versioned test set, clear metrics, a calibrated judge, human spot checks and live monitoring.

</details>

<details>
<summary><b>12. What do you trace?</b></summary>

Prompts, retrieval, tool calls, model version, latency, tokens, errors, with private data masked.

</details>

<details>
<summary><b>13. How do you release safely?</b></summary>

Run evals, ship to a few users, watch, and keep a rollback ready.

</details>

<details>
<summary><b>14. How would you cut inference cost?</b></summary>

Measure first. Trim context, cache, route, then quantize and tune serving.

</details>

<details>
<summary><b>15. Difference between KV cache and prompt caching?</b></summary>

KV cache reuses work within generation. Prompt caching reuses a shared prefix across requests.

</details>

<details>
<summary><b>16. What limits decoding speed?</b></summary>

Often memory bandwidth, since weights and cache are read for each token.

</details>

<details>
<summary><b>17. LoRA vs full fine-tuning?</b></summary>

LoRA trains small adapters and keeps base weights frozen, so it needs far less memory.

</details>

<details>
<summary><b>18. Data vs tensor parallelism?</b></summary>

Data: full model per GPU, different data. Tensor: each layer split across GPUs.

</details>

<details>
<summary><b>19. How do you size GPUs?</b></summary>

Weights plus KV cache for memory; load tests with real traffic for throughput.

</details>

<details>
<summary><b>20. API or self-host?</b></summary>

Compare volume, privacy, control, team skill and the full cost, including idle GPUs.

</details>
