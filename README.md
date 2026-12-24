<div align="center">

<a href="https://ashishpatel26.github.io/agentic-ai-visual-guide/"><img src="images/animated/banner.svg" alt="AI in One Page: From Agents to GPUs, a visual field guide" width="100%"></a>

# Agentic AI Visual Guide

**AI in One Page: From Agents to GPUs**

128 AI topics, from tokens to agents to GPUs. One page and one picture each, in plain English.

[![License: CC BY 4.0](https://img.shields.io/badge/license-CC%20BY%204.0-1d4ed8)](LICENSE)
[![Topics](https://img.shields.io/badge/topics-128-6d28d9)](#all-128-topics)
[![GitHub stars](https://img.shields.io/github/stars/ashishpatel26/agentic-ai-visual-guide?style=flat&logo=github&color=c2410c)](https://github.com/ashishpatel26/agentic-ai-visual-guide/stargazers)
[![From the maker of 500 AI Agents Projects](https://img.shields.io/github/stars/ashishpatel26/500-AI-Agents-Projects?style=flat&label=From%20the%20maker%20of%20500%20AI%20Agents%20Projects&color=15803d)](https://github.com/ashishpatel26/500-AI-Agents-Projects)

[![Read online](https://img.shields.io/badge/Read%20online-6d28d9?style=for-the-badge)](https://ashishpatel26.github.io/agentic-ai-visual-guide/)
[![Download PDF](https://img.shields.io/badge/Download%20PDF-be123c?style=for-the-badge)](VisualGuide_of_AgenticAI.pdf)
[![Interview questions](https://img.shields.io/badge/Interview%20questions-0f766e?style=for-the-badge)](interview-questions.md)
[![Glossary](https://img.shields.io/badge/Glossary-1d4ed8?style=for-the-badge)](glossary.md)

</div>

## Read it like a real book

**[Open the book in your browser](https://ashishpatel26.github.io/agentic-ai-visual-guide/)**: turn the pages, jump between parts with the coloured tabs, search every topic, and download the PDF in one click.

## See it in motion

Six of the 128 pages, animated. Click a card to open its topic.

<table>
  <tr>
    <td width="33%"><a href="parts/3-agentic-ai.md#agent-loop"><img src="images/animated/agent-loop.svg" alt="Agent Loop: think, act, look at the result, and repeat"></a></td>
    <td width="33%"><a href="parts/2-rag-and-context.md#rag"><img src="images/animated/rag.svg" alt="RAG: retrieve useful text first, then let the model answer from it"></a></td>
    <td width="33%"><a href="parts/3-agentic-ai.md#mcp"><img src="images/animated/mcp.svg" alt="MCP: a common way to plug tools into AI apps"></a></td>
  </tr>
  <tr>
    <td width="33%"><a href="parts/4-agentic-ai-architecture.md#reference-architecture"><img src="images/animated/reference-architecture.svg" alt="Reference Architecture: the main layers of a production agent system"></a></td>
    <td width="33%"><a href="parts/5-production-and-safety.md#prompt-injection"><img src="images/animated/prompt-injection.svg" alt="Prompt Injection: hidden instructions in content trick the model"></a></td>
    <td width="33%"><a href="parts/6-faster-cheaper-inference.md#speculative-decoding"><img src="images/animated/speculative-decoding.svg" alt="Speculative Decoding: a small model guesses, the big model checks"></a></td>
  </tr>
</table>

## Explore the 9 parts

Each part builds on the one before.

<table>
  <tr>
    <td width="33%"><a href="parts/1-llm-basics.md"><img src="images/parts/1-llm-basics.png" alt="Part 1: LLM Basics. The words you need before anything else."></a></td>
    <td width="33%"><a href="parts/2-rag-and-context.md"><img src="images/parts/2-rag-and-context.png" alt="Part 2: RAG and Context. Giving the model the right facts at the right time."></a></td>
    <td width="33%"><a href="parts/3-agentic-ai.md"><img src="images/parts/3-agentic-ai.png" alt="Part 3: Agentic AI. Models that plan, use tools and finish tasks."></a></td>
  </tr>
  <tr>
    <td width="33%"><a href="parts/4-agentic-ai-architecture.md"><img src="images/parts/4-agentic-ai-architecture.png" alt="Part 4: Agentic AI Architecture. How the pieces fit, and the practices that keep them safe."></a></td>
    <td width="33%"><a href="parts/5-production-and-safety.md"><img src="images/parts/5-production-and-safety.png" alt="Part 5: Production and Safety. Measure, protect and run AI systems."></a></td>
    <td width="33%"><a href="parts/6-faster-cheaper-inference.md"><img src="images/parts/6-faster-cheaper-inference.png" alt="Part 6: Faster, Cheaper Inference. Serve answers with less money and less waiting."></a></td>
  </tr>
  <tr>
    <td width="33%"><a href="parts/7-model-training.md"><img src="images/parts/7-model-training.png" alt="Part 7: Model Training. How a model learns, from raw data to a tuned assistant."></a></td>
    <td width="33%"><a href="parts/8-gpus-and-scale.md"><img src="images/parts/8-gpus-and-scale.png" alt="Part 8: GPUs and Scale. The hardware, and how to spread work across it."></a></td>
    <td width="33%"><a href="parts/9-putting-it-together.md"><img src="images/parts/9-putting-it-together.png" alt="Part 9: Putting It Together. Turn the pieces into decisions and a plan."></a></td>
  </tr>
</table>

## Where to start

| You are | Read these first |
|---|---|
| **New to AI** | [Tokens](parts/1-llm-basics.md#tokens) → [Context Window](parts/1-llm-basics.md#context-window) → [Hallucination](parts/1-llm-basics.md#hallucination) → [Prompting](parts/1-llm-basics.md#prompting) → [RAG](parts/2-rag-and-context.md#rag) |
| **Building an agent** | [AI Agent](parts/3-agentic-ai.md#ai-agent) → [Agent Loop](parts/3-agentic-ai.md#agent-loop) → [Tool Calling](parts/3-agentic-ai.md#tool-calling) → [MCP](parts/3-agentic-ai.md#mcp) → [Single Agent Pattern](parts/4-agentic-ai-architecture.md#single-agent-pattern) |
| **Taking AI to production** | [Evals](parts/5-production-and-safety.md#evals) → [Tracing](parts/5-production-and-safety.md#tracing) → [Guardrails](parts/5-production-and-safety.md#guardrails) → [Prompt Injection](parts/5-production-and-safety.md#prompt-injection) → [Demo to Production](parts/9-putting-it-together.md#demo-to-production) |
| **Cutting cost and latency** | [Context Trimming](parts/6-faster-cheaper-inference.md#context-trimming) → [Model Routing](parts/6-faster-cheaper-inference.md#model-routing) → [Prompt Caching](parts/6-faster-cheaper-inference.md#prompt-caching) → [KV Cache](parts/6-faster-cheaper-inference.md#kv-cache) → [Quantization](parts/6-faster-cheaper-inference.md#quantization) |
| **Training or scaling models** | [Fine-tuning](parts/7-model-training.md#fine-tuning) → [LoRA](parts/7-model-training.md#lora) → [VRAM and HBM](parts/8-gpus-and-scale.md#vram-and-hbm) → [Data Parallelism](parts/8-gpus-and-scale.md#data-parallelism) → [Capacity Planning](parts/8-gpus-and-scale.md#capacity-planning) |
| **Preparing for an interview** | [20 questions with short answers](interview-questions.md) and the [64-term glossary](glossary.md) |

## All 128 topics

Open a part to see its topics.

<!-- topics:start -->

<details>
<summary><b>Part 1: LLM Basics</b> · 12 topics · The words you need before anything else.</summary>

[Read Part 1 →](parts/1-llm-basics.md)

| # | Topic | In one line |
|--:|---|---|
| 1 | [AI vs ML vs GenAI](parts/1-llm-basics.md#ai-vs-ml-vs-genai) | Four names that sit inside each other. |
| 2 | [Tokens](parts/1-llm-basics.md#tokens) | Models read text as small pieces, not as words. |
| 3 | [Embeddings](parts/1-llm-basics.md#embeddings) | Text becomes a list of numbers that captures meaning. |
| 4 | [Attention](parts/1-llm-basics.md#attention) | Each token decides which other tokens matter to it. |
| 5 | [Transformer](parts/1-llm-basics.md#transformer) | The building block design behind most LLMs. |
| 6 | [Next-token Prediction](parts/1-llm-basics.md#next-token-prediction) | An LLM writes by guessing one next token, again and again. |
| 7 | [Context Window](parts/1-llm-basics.md#context-window) | The maximum text a model can see in one go. |
| 8 | [Sampling and Temperature](parts/1-llm-basics.md#sampling-and-temperature) | Settings that control how adventurous the next word is. |
| 9 | [Hallucination](parts/1-llm-basics.md#hallucination) | The model states something false with full confidence. |
| 10 | [Prompting](parts/1-llm-basics.md#prompting) | Giving clear instructions so the model does the right job. |
| 11 | [Reasoning Models](parts/1-llm-basics.md#reasoning-models) | Models that spend extra steps thinking before answering. |
| 12 | [Multimodal Models](parts/1-llm-basics.md#multimodal-models) | One model that works with text, images, audio or video. |

</details>

<details>
<summary><b>Part 2: RAG and Context</b> · 14 topics · Giving the model the right facts at the right time.</summary>

[Read Part 2 →](parts/2-rag-and-context.md)

| # | Topic | In one line |
|--:|---|---|
| 13 | [RAG](parts/2-rag-and-context.md#rag) | Retrieve useful text first, then let the model answer from it. |
| 14 | [Chunking](parts/2-rag-and-context.md#chunking) | Cut documents into small, meaningful pieces. |
| 15 | [Vector Database](parts/2-rag-and-context.md#vector-database) | A store built to find similar embeddings quickly. |
| 16 | [Similarity Search](parts/2-rag-and-context.md#similarity-search) | Find items whose vectors are closest to the question. |
| 17 | [BM25](parts/2-rag-and-context.md#bm25) | Classic keyword search that rewards rare, matching words. |
| 18 | [Hybrid Search](parts/2-rag-and-context.md#hybrid-search) | Use keyword and meaning search together. |
| 19 | [Reranking](parts/2-rag-and-context.md#reranking) | A second, stronger model reorders the first results. |
| 20 | [Query Rewriting](parts/2-rag-and-context.md#query-rewriting) | Turn a messy question into a clear search query. |
| 21 | [Metadata Filtering](parts/2-rag-and-context.md#metadata-filtering) | Narrow search using fields like date, team or product. |
| 22 | [GraphRAG](parts/2-rag-and-context.md#graphrag) | Store how things connect, then retrieve along those links. |
| 23 | [Agentic RAG](parts/2-rag-and-context.md#agentic-rag) | The agent decides what to search and when to search again. |
| 24 | [Citations](parts/2-rag-and-context.md#citations) | Show which source each claim came from. |
| 25 | [RAG Evaluation](parts/2-rag-and-context.md#rag-evaluation) | Measure search and answer separately. |
| 26 | [Context Engineering](parts/2-rag-and-context.md#context-engineering) | Choose everything that enters the model’s window. |

</details>

<details>
<summary><b>Part 3: Agentic AI</b> · 20 topics · Models that plan, use tools and finish tasks.</summary>

[Read Part 3 →](parts/3-agentic-ai.md)

| # | Topic | In one line |
|--:|---|---|
| 27 | [AI Agent](parts/3-agentic-ai.md#ai-agent) | An LLM that uses tools in a loop to reach a goal. |
| 28 | [Workflow vs Agent](parts/3-agentic-ai.md#workflow-vs-agent) | Fixed steps in code, or steps chosen by the model. |
| 29 | [Agent Loop](parts/3-agentic-ai.md#agent-loop) | Think, act, look at the result, and repeat. |
| 30 | [Tool Calling](parts/3-agentic-ai.md#tool-calling) | The model asks your code to run a function. |
| 31 | [MCP](parts/3-agentic-ai.md#mcp) | Model Context Protocol: a common way to plug tools into AI apps. |
| 32 | [Planning](parts/3-agentic-ai.md#planning) | Break a big goal into steps before acting. |
| 33 | [ReAct](parts/3-agentic-ai.md#react) | A pattern that mixes reasoning and actions step by step. |
| 34 | [Reflection](parts/3-agentic-ai.md#reflection) | The agent reviews its own work and improves it. |
| 35 | [Short-term Memory](parts/3-agentic-ai.md#short-term-memory) | What the agent remembers during the current task. |
| 36 | [Long-term Memory](parts/3-agentic-ai.md#long-term-memory) | Facts saved and recalled across sessions. |
| 37 | [Skills](parts/3-agentic-ai.md#skills) | Reusable instructions and files an agent loads when needed. |
| 38 | [Sub-agents](parts/3-agentic-ai.md#sub-agents) | A helper agent given one focused job and its own context. |
| 39 | [Multi-agent Systems](parts/3-agentic-ai.md#multi-agent-systems) | Several agents with different roles work together. |
| 40 | [Orchestrator-Worker](parts/3-agentic-ai.md#orchestrator-worker) | One agent splits the task and collects the results. |
| 41 | [A2A](parts/3-agentic-ai.md#a2a) | Agent2Agent: a protocol for agents to talk to each other. |
| 42 | [Human in the Loop](parts/3-agentic-ai.md#human-in-the-loop) | A person approves or corrects at key points. |
| 43 | [Agent Harness](parts/3-agentic-ai.md#agent-harness) | The code around the model that makes it a working agent. |
| 44 | [Sandboxes](parts/3-agentic-ai.md#sandboxes) | A closed space where agent code runs safely. |
| 45 | [Retries and Checkpoints](parts/3-agentic-ai.md#retries-and-checkpoints) | Save progress and try again when a step fails. |
| 46 | [Computer Use](parts/3-agentic-ai.md#computer-use) | The agent works on a screen: it sees, clicks and types. |

</details>

<details>
<summary><b>Part 4: Agentic AI Architecture</b> · 8 topics · How the pieces fit, and the practices that keep them safe.</summary>

[Read Part 4 →](parts/4-agentic-ai-architecture.md)

| # | Topic | In one line |
|--:|---|---|
| 47 | [Reference Architecture](parts/4-agentic-ai-architecture.md#reference-architecture) | The main layers of a production agent system. |
| 48 | [Single Agent Pattern](parts/4-agentic-ai-architecture.md#single-agent-pattern) | One agent, a few tools, one clear goal. |
| 49 | [Orchestrator-Worker Pattern](parts/4-agentic-ai-architecture.md#orchestrator-worker-pattern) | A lead agent plans; workers execute and report back. |
| 50 | [Sequential, Parallel and Router](parts/4-agentic-ai-architecture.md#sequential-parallel-and-router) | Three simple ways to arrange model calls. |
| 51 | [Memory and RAG Architecture](parts/4-agentic-ai-architecture.md#memory-and-rag-architecture) | Where knowledge and memory live and how they return. |
| 52 | [MCP and Tool Gateway](parts/4-agentic-ai-architecture.md#mcp-and-tool-gateway) | One controlled door between agents and all tools. |
| 53 | [Security and Guardrail Architecture](parts/4-agentic-ai-architecture.md#security-and-guardrail-architecture) | Several layers, so one failure is not fatal. |
| 54 | [Production Best Practices](parts/4-agentic-ai-architecture.md#production-best-practices) | Ten habits before and after release. |

</details>

<details>
<summary><b>Part 5: Production and Safety</b> · 16 topics · Measure, protect and run AI systems.</summary>

[Read Part 5 →](parts/5-production-and-safety.md)

| # | Topic | In one line |
|--:|---|---|
| 55 | [Evals](parts/5-production-and-safety.md#evals) | Tests that score how well your AI does its job. |
| 56 | [Golden Datasets](parts/5-production-and-safety.md#golden-datasets) | A trusted set of inputs with expected answers. |
| 57 | [LLM as Judge](parts/5-production-and-safety.md#llm-as-judge) | A model scores another model’s answer using a rubric. |
| 58 | [Tracing](parts/5-production-and-safety.md#tracing) | A step-by-step record of one request. |
| 59 | [Observability](parts/5-production-and-safety.md#observability) | Watching the health of the whole system. |
| 60 | [Guardrails](parts/5-production-and-safety.md#guardrails) | Checks that block unsafe input, output or actions. |
| 61 | [Prompt Injection](parts/5-production-and-safety.md#prompt-injection) | Hidden instructions in content trick the model. |
| 62 | [Tool Permissions](parts/5-production-and-safety.md#tool-permissions) | Each tool gets only the access it needs. |
| 63 | [PII Protection](parts/5-production-and-safety.md#pii-protection) | Keep personal data from leaking. |
| 64 | [Red Teaming](parts/5-production-and-safety.md#red-teaming) | Attack your own system to find weak points. |
| 65 | [Versioning](parts/5-production-and-safety.md#versioning) | Track every prompt, model, tool and dataset change. |
| 66 | [Canary Releases](parts/5-production-and-safety.md#canary-releases) | Give a new version to a few users first. |
| 67 | [Fallbacks](parts/5-production-and-safety.md#fallbacks) | A backup when a model or tool fails. |
| 68 | [Rate Limits](parts/5-production-and-safety.md#rate-limits) | Cap how many requests or tokens can be used. |
| 69 | [LLMOps Pipeline](parts/5-production-and-safety.md#llmops-pipeline) | The repeatable path from change to production. |
| 70 | [Cost Tracking](parts/5-production-and-safety.md#cost-tracking) | Know what each feature and user costs. |

</details>

<details>
<summary><b>Part 6: Faster, Cheaper Inference</b> · 14 topics · Serve answers with less money and less waiting.</summary>

[Read Part 6 →](parts/6-faster-cheaper-inference.md)

| # | Topic | In one line |
|--:|---|---|
| 71 | [Context Trimming](parts/6-faster-cheaper-inference.md#context-trimming) | Send the model only what it needs for this question. Drop or shorten the rest. |
| 72 | [Semantic Cache](parts/6-faster-cheaper-inference.md#semantic-cache) | If a new question means the same as an old one, reuse the old answer. |
| 73 | [Model Routing](parts/6-faster-cheaper-inference.md#model-routing) | Send easy questions to a small model and hard ones to a big model. |
| 74 | [Parallel Tool Calls](parts/6-faster-cheaper-inference.md#parallel-tool-calls) | When an agent needs many tools, call them together. Don’t wait one by one. |
| 75 | [KV Cache](parts/6-faster-cheaper-inference.md#kv-cache) | The model writes one token at a time. It saves its notes on old tokens and reuses them. |
| 76 | [Prompt Caching](parts/6-faster-cheaper-inference.md#prompt-caching) | Many requests start with the same text. Process that part once, then reuse it. |
| 77 | [Sliding Window](parts/6-faster-cheaper-inference.md#sliding-window) | Each token looks only at the last few tokens, not at the full text. |
| 78 | [Quantization](parts/6-faster-cheaper-inference.md#quantization) | Store the model’s numbers with fewer digits. The model becomes much smaller. |
| 79 | [Distillation](parts/6-faster-cheaper-inference.md#distillation) | A big model teaches a small model. Then you run only the small one. |
| 80 | [Mixture of Experts (MoE)](parts/6-faster-cheaper-inference.md#mixture-of-experts-moe) | One big model made of many experts. Only a few of them work on each token. |
| 81 | [Continuous Batching](parts/6-faster-cheaper-inference.md#continuous-batching) | As soon as one reply finishes, a new request takes its place on the GPU. |
| 82 | [Paged Attention](parts/6-faster-cheaper-inference.md#paged-attention) | Cut the KV cache into small blocks. Give a user one more block only when needed. |
| 83 | [Flash Attention](parts/6-faster-cheaper-inference.md#flash-attention) | Same maths, same answer. It just moves much less data inside the GPU. |
| 84 | [Speculative Decoding](parts/6-faster-cheaper-inference.md#speculative-decoding) | A small model guesses the next few tokens. The big model checks them in one go. |

</details>

<details>
<summary><b>Part 7: Model Training</b> · 19 topics · How a model learns, from raw data to a tuned assistant.</summary>

[Read Part 7 →](parts/7-model-training.md)

| # | Topic | In one line |
|--:|---|---|
| 85 | [Data Collection and Cleaning](parts/7-model-training.md#data-collection-and-cleaning) | Gather text, then remove junk, copies and private data. |
| 86 | [Tokenizer Training](parts/7-model-training.md#tokenizer-training) | Learn which text pieces become tokens. |
| 87 | [Pretraining](parts/7-model-training.md#pretraining) | The model learns language by predicting the next token. |
| 88 | [Loss Function](parts/7-model-training.md#loss-function) | A number that says how wrong the prediction was. |
| 89 | [Backpropagation](parts/7-model-training.md#backpropagation) | Work out how much each weight caused the error. |
| 90 | [Optimizers](parts/7-model-training.md#optimizers) | The rule that turns gradients into weight updates. |
| 91 | [Learning Rate Schedule](parts/7-model-training.md#learning-rate-schedule) | How big each update step is over time. |
| 92 | [Scaling Laws](parts/7-model-training.md#scaling-laws) | Loss falls predictably as model, data and compute grow. |
| 93 | [Fine-tuning](parts/7-model-training.md#fine-tuning) | Train an existing model further on your examples. |
| 94 | [LoRA](parts/7-model-training.md#lora) | Train small add-on matrices and freeze the big model. |
| 95 | [QLoRA](parts/7-model-training.md#qlora) | LoRA on top of a 4-bit quantized base model. |
| 96 | [Instruction Tuning](parts/7-model-training.md#instruction-tuning) | Teach a model to follow requests. |
| 97 | [RLHF](parts/7-model-training.md#rlhf) | Learn from human preferences using a reward model. |
| 98 | [DPO](parts/7-model-training.md#dpo) | Learn directly from preferred and rejected answers. |
| 99 | [Reinforcement Fine-tuning](parts/7-model-training.md#reinforcement-fine-tuning) | Reward the model when a grader says the result is good. |
| 100 | [Synthetic Data](parts/7-model-training.md#synthetic-data) | Training examples generated by a model. |
| 101 | [Mixed Precision](parts/7-model-training.md#mixed-precision) | Use smaller number formats where it is safe. |
| 102 | [Gradient Accumulation and Checkpointing](parts/7-model-training.md#gradient-accumulation-and-checkpointing) | Two tricks to train with less GPU memory. |
| 103 | [Benchmarks](parts/7-model-training.md#benchmarks) | Standard tests used to compare models. |

</details>

<details>
<summary><b>Part 8: GPUs and Scale</b> · 19 topics · The hardware, and how to spread work across it.</summary>

[Read Part 8 →](parts/8-gpus-and-scale.md)

| # | Topic | In one line |
|--:|---|---|
| 104 | [CPU vs GPU](parts/8-gpus-and-scale.md#cpu-vs-gpu) | A few strong cores, or thousands of simpler ones. |
| 105 | [CUDA](parts/8-gpus-and-scale.md#cuda) | NVIDIA’s platform for running code on its GPUs. |
| 106 | [VRAM and HBM](parts/8-gpus-and-scale.md#vram-and-hbm) | The GPU’s own memory; HBM is its very fast type. |
| 107 | [Tensor Cores](parts/8-gpus-and-scale.md#tensor-cores) | GPU units made for fast matrix multiply-add. |
| 108 | [Memory Bandwidth](parts/8-gpus-and-scale.md#memory-bandwidth) | How fast data moves between memory and compute. |
| 109 | [FLOPs](parts/8-gpus-and-scale.md#flops) | Count of floating point operations; a measure of work. |
| 110 | [Data Parallelism](parts/8-gpus-and-scale.md#data-parallelism) | Each GPU holds the whole model and takes part of the data. |
| 111 | [Tensor Parallelism](parts/8-gpus-and-scale.md#tensor-parallelism) | Split each layer’s matrices across GPUs. |
| 112 | [Pipeline Parallelism](parts/8-gpus-and-scale.md#pipeline-parallelism) | Different GPUs hold different layers. |
| 113 | [Expert Parallelism](parts/8-gpus-and-scale.md#expert-parallelism) | Place different MoE experts on different GPUs. |
| 114 | [Sequence Parallelism](parts/8-gpus-and-scale.md#sequence-parallelism) | Split a long sequence across GPUs. |
| 115 | [ZeRO and FSDP](parts/8-gpus-and-scale.md#zero-and-fsdp) | Shard weights, gradients and optimizer state across GPUs. |
| 116 | [NCCL](parts/8-gpus-and-scale.md#nccl) | NVIDIA’s library for GPUs to exchange data. |
| 117 | [NVLink and InfiniBand](parts/8-gpus-and-scale.md#nvlink-and-infiniband) | Fast connections inside and between servers. |
| 118 | [TPUs](parts/8-gpus-and-scale.md#tpus) | Google’s chips designed for tensor maths. |
| 119 | [MIG](parts/8-gpus-and-scale.md#mig) | Split one supported NVIDIA GPU into isolated parts. |
| 120 | [Kubernetes for GPUs](parts/8-gpus-and-scale.md#kubernetes-for-gpus) | Schedule GPU workloads across a cluster. |
| 121 | [Serving Engines](parts/8-gpus-and-scale.md#serving-engines) | Software built to run LLMs efficiently. |
| 122 | [Capacity Planning](parts/8-gpus-and-scale.md#capacity-planning) | Estimate GPUs needed for your traffic. |

</details>

<details>
<summary><b>Part 9: Putting It Together</b> · 6 topics · Turn the pieces into decisions and a plan.</summary>

[Read Part 9 →](parts/9-putting-it-together.md)

| # | Topic | In one line |
|--:|---|---|
| 123 | [End-to-end System Blueprint](parts/9-putting-it-together.md#end-to-end-system-blueprint) | From data to a running, improving product. |
| 124 | [Demo to Production](parts/9-putting-it-together.md#demo-to-production) | The gap between a good demo and a reliable service. |
| 125 | [API vs Self-host](parts/9-putting-it-together.md#api-vs-self-host) | Rent a model or run it yourself. |
| 126 | [Prompt vs RAG vs Fine-tune](parts/9-putting-it-together.md#prompt-vs-rag-vs-fine-tune) | Three ways to improve answers. Try them in order. |
| 127 | [Cost Worksheet](parts/9-putting-it-together.md#cost-worksheet) | A simple way to estimate monthly model cost. |
| 128 | [Learning Roadmap](parts/9-putting-it-together.md#learning-roadmap) | A suggested order to learn by building. |

</details>

<!-- topics:end -->

**Extras:** [Glossary](glossary.md) (64 terms) · [Interview questions](interview-questions.md) (20)

## How to read a page

Every topic has the same five parts:

| Part | What it gives you |
|---|---|
| **One line** | What the idea is, in simple words |
| **Diagram** | How it works, as a picture |
| **Think of it** | An everyday example to remember it by |
| **Why it helps** | What you gain by using it |
| **Watch out** | The mistake or cost to check first |

Figures marked as examples only explain the idea. Measure your own system.

## Contributing

Found a mistake, or want a topic added? [Open an issue](https://github.com/ashishpatel26/agentic-ai-visual-guide/issues/new/choose) or read the [contributing guide](CONTRIBUTING.md).

If the guide helped you, a star helps other people find it.

## Author

Made by **Ashish Patel** ([@ashishpatel26](https://github.com/ashishpatel26)), who also maintains [500 AI Agents Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects).

## License

[CC BY 4.0](LICENSE). You may share and adapt this guide, including commercially, as long as you give credit:

> "AI in One Page: From Agents to GPUs" by Ashish Patel, https://github.com/ashishpatel26/agentic-ai-visual-guide, CC BY 4.0

To cite it in a paper, use the **Cite this repository** button on GitHub.
