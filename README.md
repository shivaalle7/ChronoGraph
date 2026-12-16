# ChronoGraph-AI

### Temporal GraphRAG for Enterprise Forensic Intelligence

Infotact Solutions · Batch 23 · Advanced Generative AI Engineering · Month 2

**Scaffold.** The Atlas fixture and [validated Python contracts](docs/evidence.md) run locally. Ingestion, graph queries, generation and the UI are planned.

## Investigation

Why did the fictional Atlas team switch from AWS to GCP in 2023? A useful answer must distinguish the proposal, objections and implementation. Each claim should open the original evidence in the timeline. A merged PR alone cannot establish motive.

## Planned data flow

1. Python workers in backend/ingestion and Airflow DAGs normalize mock Slack, GitHub and Jira events.
2. backend/extraction uses LlamaIndex with Llama 3 via Ollama to propose person–relationship–technology triples. Keep source IDs and event times.
3. backend/graph stores timestamped nodes and relationships in Neo4j. backend/retrieval uses LangChain to select parameterized, read-only Cypher queries.
4. backend/agents coordinates retrieval and community summaries. backend/services adapts model providers. GPT-4o synthesizes cited answers from approved synthetic evidence.
5. backend/api streams responses over WebSockets to a Next.js, React and Tailwind client. React Flow displays the subgraph alongside the timeline.

## Get the project

```sh
git clone https://github.com/shivaalle7/ChronoGraph-AI.git
cd ChronoGraph-AI
```

## Run the contract and fixture checks

From the repository root with Python 3.11 or later, install dependencies with `python -m pip install -r requirements.txt` and run
`python -m unittest discover -s tests -v`. No credentials or external services are needed.

See [weekly issues and milestones](docs/plan.md), [evidence contract](docs/evidence.md) and [contribution workflow](CONTRIBUTING.md).
