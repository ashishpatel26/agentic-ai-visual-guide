# Part 4: Agentic AI Architecture

How the pieces fit, and the practices that keep them safe.

<img src="../images/parts/4-agentic-ai-architecture.png" width="100%" alt="">

[← Part 3: Agentic AI](3-agentic-ai.md) · [Home](../README.md) · [Part 5: Production and Safety →](5-production-and-safety.md)

- [Reference Architecture](#reference-architecture)
- [Single Agent Pattern](#single-agent-pattern)
- [Orchestrator-Worker Pattern](#orchestrator-worker-pattern)
- [Sequential, Parallel and Router](#sequential-parallel-and-router)
- [Memory and RAG Architecture](#memory-and-rag-architecture)
- [MCP and Tool Gateway](#mcp-and-tool-gateway)
- [Security and Guardrail Architecture](#security-and-guardrail-architecture)
- [Production Best Practices](#production-best-practices)

---

## Reference Architecture

The main layers of a production agent system.

<a href="../images/047-reference-architecture.png"><img src="../images/animated/reference-architecture.svg" width="560" alt="Reference Architecture: The main layers of a production agent system."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A building plan: foundation, floors, wiring and alarms.
- **Why it helps:** Every team sees where its part fits.
- **Watch out:** Don’t build all layers on day one. Add as risk grows.

</details>

---

## Single Agent Pattern

One agent, a few tools, one clear goal.

<a href="../images/048-single-agent-pattern.png"><img src="../images/048-single-agent-pattern.png" width="560" alt="Single Agent Pattern: One agent, a few tools, one clear goal."></a>

<details>
<summary>Text version</summary>

- **Think of it:** One skilled generalist at a small clinic.
- **Why it helps:** Simplest to build, test and debug.
- **Watch out:** Too many tools confuse it. Split only then.

</details>

---

## Orchestrator-Worker Pattern

A lead agent plans; workers execute and report back.

<a href="../images/049-orchestrator-worker-pattern.png"><img src="../images/049-orchestrator-worker-pattern.png" width="560" alt="Orchestrator-Worker Pattern: A lead agent plans; workers execute and report back."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A wedding planner coordinating caterer and decorator.
- **Why it helps:** Scales to broad tasks with parallel work.
- **Watch out:** Set a budget per worker and check what each returns.

</details>

---

## Sequential, Parallel and Router

Three simple ways to arrange model calls.

<a href="../images/050-sequential-parallel-and-router.png"><img src="../images/050-sequential-parallel-and-router.png" width="560" alt="Sequential, Parallel and Router: Three simple ways to arrange model calls."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A queue, three billing counters, and a help desk sign.
- **Why it helps:** Predictable and cheaper than a free agent.
- **Watch out:** Add checks between steps so errors don’t travel.

</details>

---

## Memory and RAG Architecture

Where knowledge and memory live and how they return.

<a href="../images/051-memory-and-rag-architecture.png"><img src="../images/051-memory-and-rag-architecture.png" width="560" alt="Memory and RAG Architecture: Where knowledge and memory live and how they return."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Desk, drawer, personal file and library.
- **Why it helps:** Each kind of information has a proper home.
- **Watch out:** Keep users’ data separate. Apply access rules at search.

</details>

---

## MCP and Tool Gateway

One controlled door between agents and all tools.

<a href="../images/052-mcp-and-tool-gateway.png"><img src="../images/052-mcp-and-tool-gateway.png" width="560" alt="MCP and Tool Gateway: One controlled door between agents and all tools."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Office reception checking passes before anyone goes inside.
- **Why it helps:** Central control of access and audit.
- **Watch out:** Without it, keys spread into many agents.

</details>

---

## Security and Guardrail Architecture

Several layers, so one failure is not fatal.

<a href="../images/053-security-and-guardrail-architecture.png"><img src="../images/053-security-and-guardrail-architecture.png" width="560" alt="Security and Guardrail Architecture: Several layers, so one failure is not fatal."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A bank has a guard, a locker and a camera.
- **Why it helps:** Limits the damage when the model is fooled.
- **Watch out:** A prompt saying “be safe” is not a security control.

</details>

---

## Production Best Practices

Ten habits before and after release.

<a href="../images/054-production-best-practices.png"><img src="../images/054-production-best-practices.png" width="560" alt="Production Best Practices: Ten habits before and after release."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A pilot’s checklist before take-off.
- **Why it helps:** Fewer surprises in production.
- **Watch out:** A checklist helps only if someone owns each line.

</details>

---

[← Part 3: Agentic AI](3-agentic-ai.md) · [Home](../README.md) · [Part 5: Production and Safety →](5-production-and-safety.md)
