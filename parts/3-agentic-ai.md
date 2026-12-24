# Part 3: Agentic AI

Models that plan, use tools and finish tasks.

<img src="../images/parts/3-agentic-ai.png" width="100%" alt="">

[← Part 2: RAG and Context](2-rag-and-context.md) · [Home](../README.md) · [Part 4: Agentic AI Architecture →](4-agentic-ai-architecture.md)

- [AI Agent](#ai-agent)
- [Workflow vs Agent](#workflow-vs-agent)
- [Agent Loop](#agent-loop)
- [Tool Calling](#tool-calling)
- [MCP](#mcp)
- [Planning](#planning)
- [ReAct](#react)
- [Reflection](#reflection)
- [Short-term Memory](#short-term-memory)
- [Long-term Memory](#long-term-memory)
- [Skills](#skills)
- [Sub-agents](#sub-agents)
- [Multi-agent Systems](#multi-agent-systems)
- [Orchestrator-Worker](#orchestrator-worker)
- [A2A](#a2a)
- [Human in the Loop](#human-in-the-loop)
- [Agent Harness](#agent-harness)
- [Sandboxes](#sandboxes)
- [Retries and Checkpoints](#retries-and-checkpoints)
- [Computer Use](#computer-use)

---

## AI Agent

An LLM that uses tools in a loop to reach a goal.

<a href="../images/027-ai-agent.png"><img src="../images/027-ai-agent.png" width="560" alt="AI Agent: An LLM that uses tools in a loop to reach a goal."></a>

<details>
<summary>Text version</summary>

- **Think of it:** An assistant who books the ticket, not one who only explains how.
- **Why it helps:** Completes multi-step work, not just chat.
- **Watch out:** More freedom means more ways to fail. Set limits.

</details>

---

## Workflow vs Agent

Fixed steps in code, or steps chosen by the model.

<a href="../images/028-workflow-vs-agent.png"><img src="../images/028-workflow-vs-agent.png" width="560" alt="Workflow vs Agent: Fixed steps in code, or steps chosen by the model."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A train on tracks versus a taxi that picks the route.
- **Why it helps:** Choosing well saves cost and trouble.
- **Watch out:** Don’t use an agent when the steps are already known.

</details>

---

## Agent Loop

Think, act, look at the result, and repeat.

<a href="../images/029-agent-loop.png"><img src="../images/animated/agent-loop.svg" width="560" alt="Agent Loop: Think, act, look at the result, and repeat."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Cooking: taste, adjust, taste again.
- **Why it helps:** The agent can correct itself using real results.
- **Watch out:** Without a step limit it can loop and burn money.

</details>

---

## Tool Calling

The model asks your code to run a function.

<a href="../images/030-tool-calling.png"><img src="../images/030-tool-calling.png" width="560" alt="Tool Calling: The model asks your code to run a function."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A manager writes a request, the accounts team executes it.
- **Why it helps:** Gives the model live data and real actions.
- **Watch out:** Validate every argument. The model can get them wrong.

</details>

---

## MCP

Model Context Protocol: a common way to plug tools into AI apps.

<a href="../images/031-mcp.png"><img src="../images/animated/mcp.svg" width="560" alt="MCP: Model Context Protocol: a common way to plug tools into AI apps."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A USB port: one standard, many devices.
- **Why it helps:** Build a connector once, reuse it in many apps.
- **Watch out:** An untrusted server can feed harmful instructions.

</details>

---

## Planning

Break a big goal into steps before acting.

<a href="../images/032-planning.png"><img src="../images/032-planning.png" width="560" alt="Planning: Break a big goal into steps before acting."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Checking the route before a road trip.
- **Why it helps:** Fewer wasted actions on long tasks.
- **Watch out:** A plan made on wrong facts must be revised, not followed.

</details>

---

## ReAct

A pattern that mixes reasoning and actions step by step.

<a href="../images/033-react.png"><img src="../images/033-react.png" width="560" alt="ReAct: A pattern that mixes reasoning and actions step by step."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A doctor asks, tests, then decides.
- **Why it helps:** Each step is visible and easy to debug.
- **Watch out:** Many small steps add delay and tokens.

</details>

---

## Reflection

The agent reviews its own work and improves it.

<a href="../images/034-reflection.png"><img src="../images/034-reflection.png" width="560" alt="Reflection: The agent reviews its own work and improves it."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Reading your email once before sending it.
- **Why it helps:** Catches obvious mistakes.
- **Watch out:** The same model can miss the same error. Use tests where possible.

</details>

---

## Short-term Memory

What the agent remembers during the current task.

<a href="../images/035-short-term-memory.png"><img src="../images/035-short-term-memory.png" width="560" alt="Short-term Memory: What the agent remembers during the current task."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A waiter remembering your order until it is served.
- **Why it helps:** Keeps the task on track.
- **Watch out:** It grows fast. Summarise and trim.

</details>

---

## Long-term Memory

Facts saved and recalled across sessions.

<a href="../images/036-long-term-memory.png"><img src="../images/036-long-term-memory.png" width="560" alt="Long-term Memory: Facts saved and recalled across sessions."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A family doctor who keeps your file.
- **Why it helps:** Users don’t repeat themselves.
- **Watch out:** Let users see and delete it. Never store secrets.

</details>

---

## Skills

Reusable instructions and files an agent loads when needed.

<a href="../images/037-skills.png"><img src="../images/037-skills.png" width="560" alt="Skills: Reusable instructions and files an agent loads when needed."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A recipe card you pull out only for that dish.
- **Why it helps:** Consistent work without a giant prompt.
- **Watch out:** Outdated skills give outdated behaviour.

</details>

---

## Sub-agents

A helper agent given one focused job and its own context.

<a href="../images/038-sub-agents.png"><img src="../images/038-sub-agents.png" width="560" alt="Sub-agents: A helper agent given one focused job and its own context."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Asking a colleague to research while you write.
- **Why it helps:** Keeps the main context clean and allows parallel work.
- **Watch out:** The helper knows only what you tell it.

</details>

---

## Multi-agent Systems

Several agents with different roles work together.

<a href="../images/039-multi-agent-systems.png"><img src="../images/039-multi-agent-systems.png" width="560" alt="Multi-agent Systems: Several agents with different roles work together."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A newsroom: reporter, editor, fact checker.
- **Why it helps:** Clear roles for large tasks.
- **Watch out:** More tokens and more places to fail. Start with one.

</details>

---

## Orchestrator-Worker

One agent splits the task and collects the results.

<a href="../images/040-orchestrator-worker.png"><img src="../images/040-orchestrator-worker.png" width="560" alt="Orchestrator-Worker: One agent splits the task and collects the results."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A site manager giving jobs to electricians and painters.
- **Why it helps:** Independent parts run at the same time.
- **Watch out:** Unclear instructions create duplicate or missing work.

</details>

---

## A2A

Agent2Agent: a protocol for agents to talk to each other.

<a href="../images/041-a2a.png"><img src="../images/041-a2a.png" width="560" alt="A2A: Agent2Agent: a protocol for agents to talk to each other."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Companies dealing through a standard purchase order.
- **Why it helps:** Agents from different teams or vendors can cooperate.
- **Watch out:** Check identity and permission before trusting a reply.

</details>

---

## Human in the Loop

A person approves or corrects at key points.

<a href="../images/042-human-in-the-loop.png"><img src="../images/042-human-in-the-loop.png" width="560" alt="Human in the Loop: A person approves or corrects at key points."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A junior drafts the payment, the manager signs.
- **Why it helps:** Stops costly mistakes and builds trust.
- **Watch out:** Too many approvals and people click yes without reading.

</details>

---

## Agent Harness

The code around the model that makes it a working agent.

<a href="../images/043-agent-harness.png"><img src="../images/043-agent-harness.png" width="560" alt="Agent Harness: The code around the model that makes it a working agent."></a>

<details>
<summary>Text version</summary>

- **Think of it:** The car around the engine: brakes, steering, dashboard.
- **Why it helps:** The same model performs very differently with a better harness.
- **Watch out:** Don’t blame the model before checking the harness.

</details>

---

## Sandboxes

A closed space where agent code runs safely.

<a href="../images/044-sandboxes.png"><img src="../images/044-sandboxes.png" width="560" alt="Sandboxes: A closed space where agent code runs safely."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A practice kitchen where spills harm nothing.
- **Why it helps:** Mistakes stay contained.
- **Watch out:** A sandbox with open network or secrets is not safe.

</details>

---

## Retries and Checkpoints

Save progress and try again when a step fails.

<a href="../images/045-retries-and-checkpoints.png"><img src="../images/045-retries-and-checkpoints.png" width="560" alt="Retries and Checkpoints: Save progress and try again when a step fails."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Saving a game before a hard level.
- **Why it helps:** Long tasks survive errors without starting over.
- **Watch out:** Retrying a payment or email can do it twice. Use unique keys.

</details>

---

## Computer Use

The agent works on a screen: it sees, clicks and types.

<a href="../images/046-computer-use.png"><img src="../images/046-computer-use.png" width="560" alt="Computer Use: The agent works on a screen: it sees, clicks and types."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Guiding someone over screen share.
- **Why it helps:** Automates apps that have no API.
- **Watch out:** Slower and fragile. Prefer an API when one exists.

</details>

---

[← Part 2: RAG and Context](2-rag-and-context.md) · [Home](../README.md) · [Part 4: Agentic AI Architecture →](4-agentic-ai-architecture.md)
