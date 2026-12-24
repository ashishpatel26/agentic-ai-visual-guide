# Part 2: RAG and Context

Giving the model the right facts at the right time.

<img src="../images/parts/2-rag-and-context.png" width="100%" alt="">

[← Part 1: LLM Basics](1-llm-basics.md) · [Home](../README.md) · [Part 3: Agentic AI →](3-agentic-ai.md)

- [RAG](#rag)
- [Chunking](#chunking)
- [Vector Database](#vector-database)
- [Similarity Search](#similarity-search)
- [BM25](#bm25)
- [Hybrid Search](#hybrid-search)
- [Reranking](#reranking)
- [Query Rewriting](#query-rewriting)
- [Metadata Filtering](#metadata-filtering)
- [GraphRAG](#graphrag)
- [Agentic RAG](#agentic-rag)
- [Citations](#citations)
- [RAG Evaluation](#rag-evaluation)
- [Context Engineering](#context-engineering)

---

## RAG

Retrieve useful text first, then let the model answer from it.

<a href="../images/013-rag.png"><img src="../images/animated/rag.svg" width="560" alt="RAG: Retrieve useful text first, then let the model answer from it."></a>

<details>
<summary>Text version</summary>

- **Think of it:** An open-book exam instead of memory alone.
- **Why it helps:** Uses fresh and private data without retraining.
- **Watch out:** Bad retrieval gives bad answers, however good the model is.

</details>

---

## Chunking

Cut documents into small, meaningful pieces.

<a href="../images/014-chunking.png"><img src="../images/014-chunking.png" width="560" alt="Chunking: Cut documents into small, meaningful pieces."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Cutting a cake so each slice has all the layers.
- **Why it helps:** Search finds the exact part, not the whole book.
- **Watch out:** Cutting a table or sentence in half destroys meaning.

</details>

---

## Vector Database

A store built to find similar embeddings quickly.

<a href="../images/015-vector-database.png"><img src="../images/015-vector-database.png" width="560" alt="Vector Database: A store built to find similar embeddings quickly."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A library arranged by topic, not by title.
- **Why it helps:** Fast search across millions of chunks.
- **Watch out:** Changing the embedding model means indexing everything again.

</details>

---

## Similarity Search

Find items whose vectors are closest to the question.

<a href="../images/016-similarity-search.png"><img src="../images/016-similarity-search.png" width="560" alt="Similarity Search: Find items whose vectors are closest to the question."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Picking the paint shade nearest to your sample.
- **Why it helps:** Matches meaning even with different words. Example scores.
- **Watch out:** The nearest result can still be irrelevant. Set a cut-off.

</details>

---

## BM25

Classic keyword search that rewards rare, matching words.

<a href="../images/017-bm25.png"><img src="../images/017-bm25.png" width="560" alt="BM25: Classic keyword search that rewards rare, matching words."></a>

<details>
<summary>Text version</summary>

- **Think of it:** The index at the back of a textbook.
- **Why it helps:** Excellent for IDs, error codes and product names.
- **Watch out:** It misses synonyms: “car” will not match “vehicle”.

</details>

---

## Hybrid Search

Use keyword and meaning search together.

<a href="../images/018-hybrid-search.png"><img src="../images/018-hybrid-search.png" width="560" alt="Hybrid Search: Use keyword and meaning search together."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Asking both a librarian and the catalogue.
- **Why it helps:** Catches exact codes and similar meaning.
- **Watch out:** Scores differ in scale. Use a method like rank fusion.

</details>

---

## Reranking

A second, stronger model reorders the first results.

<a href="../images/019-reranking.png"><img src="../images/019-reranking.png" width="560" alt="Reranking: A second, stronger model reorders the first results."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Shortlisting many CVs, then interviewing five.
- **Why it helps:** Often a large quality gain for little work.
- **Watch out:** Adds delay. Rerank only a limited set.

</details>

---

## Query Rewriting

Turn a messy question into a clear search query.

<a href="../images/020-query-rewriting.png"><img src="../images/020-query-rewriting.png" width="560" alt="Query Rewriting: Turn a messy question into a clear search query."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A shop assistant asking “you mean this model?”
- **Why it helps:** Follow-up questions start working.
- **Watch out:** A wrong rewrite changes the user’s meaning.

</details>

---

## Metadata Filtering

Narrow search using fields like date, team or product.

<a href="../images/021-metadata-filtering.png"><img src="../images/021-metadata-filtering.png" width="560" alt="Metadata Filtering: Narrow search using fields like date, team or product."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Choosing the aisle before looking for the item.
- **Why it helps:** More accurate, and it can enforce who sees what.
- **Watch out:** Permissions must be applied in code, never left to the prompt.

</details>

---

## GraphRAG

Store how things connect, then retrieve along those links.

<a href="../images/022-graphrag.png"><img src="../images/022-graphrag.png" width="560" alt="GraphRAG: Store how things connect, then retrieve along those links."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A family tree shows relations a list cannot.
- **Why it helps:** Helps with questions that join many documents.
- **Watch out:** Building and updating the graph takes effort and money.

</details>

---

## Agentic RAG

The agent decides what to search and when to search again.

<a href="../images/023-agentic-rag.png"><img src="../images/023-agentic-rag.png" width="560" alt="Agentic RAG: The agent decides what to search and when to search again."></a>

<details>
<summary>Text version</summary>

- **Think of it:** A detective following clues instead of one lookup.
- **Why it helps:** Handles hard, multi-part questions.
- **Watch out:** Slower and costlier. Cap the number of rounds.

</details>

---

## Citations

Show which source each claim came from.

<a href="../images/024-citations.png"><img src="../images/024-citations.png" width="560" alt="Citations: Show which source each claim came from."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Footnotes in a research paper.
- **Why it helps:** Users can verify, and errors are easier to trace.
- **Watch out:** A citation can exist and still not support the claim.

</details>

---

## RAG Evaluation

Measure search and answer separately.

<a href="../images/025-rag-evaluation.png"><img src="../images/025-rag-evaluation.png" width="560" alt="RAG Evaluation: Measure search and answer separately."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Checking both the ingredients and the dish.
- **Why it helps:** You know which part to fix.
- **Watch out:** A few hand-picked questions hide real failures.

</details>

---

## Context Engineering

Choose everything that enters the model’s window.

<a href="../images/026-context-engineering.png"><img src="../images/026-context-engineering.png" width="560" alt="Context Engineering: Choose everything that enters the model’s window."></a>

<details>
<summary>Text version</summary>

- **Think of it:** Packing a file for your manager: only what helps the decision.
- **Why it helps:** Better answers with fewer tokens.
- **Watch out:** Old or conflicting information confuses the model.

</details>

---

[← Part 1: LLM Basics](1-llm-basics.md) · [Home](../README.md) · [Part 3: Agentic AI →](3-agentic-ai.md)
