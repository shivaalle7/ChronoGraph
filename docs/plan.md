# Proposed milestones and issue drafts

Each row represents one issue. The owner supplies test results and updates the relevant documentation in the PR.

## Week 1 · Ingestion, extraction and chat

| Owner | Issue | Acceptance check |
|---|---|---|
| Lead | Define evidence schema and Python API | Document sample events, triples and streamed responses with stable IDs. |
| Member 2 | Build Airflow ingestion and local extraction | Replay Slack, GitHub and Jira fixtures twice without duplicates. Check LlamaIndex and Ollama triples against labeled examples. |
| Member 2 | Scaffold Next.js chat | Display mock replies, loading and error states with Tailwind. |

## Week 2 · Graph construction and mid-project review

| Owner | Issue | Acceptance check |
|---|---|---|
| Lead | Load Neo4j and audit Cypher | Require timestamps on all nodes and edges. Demonstrate engineer-to-technology paths before and after the cutover. |
| Member 2 | Render the interactive graph and timeline | Select a dated event beside chat and highlight its nodes and edges. |
| Member 2 | Audit extraction accuracy | Compare expected and observed triples, count omissions and unsupported edges, and investigate J1. |

## Week 3 · Temporal retrieval and citations

| Owner | Issue | Acceptance check |
|---|---|---|
| Lead | Route questions through LangChain and Neo4j | Validate query parameters and return chronological evidence. Test date boundaries and empty results. |
| Lead | Stream grounded GPT-4o answers | Resolve each claim to retrieved IDs. Reject unknown citations and demonstrate insufficient evidence. |
| Member 2 | Connect citation controls | Open the exact Slack message, GitHub PR or Jira ticket from an answer and highlight the timeline event. |

## Week 4 · Community summaries and final review

| Owner | Issue | Acceptance check |
|---|---|---|
| Lead | Summarize graph communities | Condense one month of debate while retaining dissent, date range and source IDs. |
| Member 2 | Test follow-ups and document the UI | Preserve graph context across two questions and verify a fresh session clears it. |
| Lead | Integrate and present the investigation | Reproduce setup and demo the cited Atlas decision, interactive network and follow-up. Explain what a paragraph-only baseline misses. |
