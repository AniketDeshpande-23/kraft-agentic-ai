# KRAFT 2.0 — AI Thesis Assistant

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Perplexity](https://img.shields.io/badge/Perplexity-Research_LLM-8B5CF6)
![OpenRouter](https://img.shields.io/badge/OpenRouter-Free_Reasoning-F59E0B)
![Ollama](https://img.shields.io/badge/Ollama-Local_Fallback-orange)
![Docker](https://img.shields.io/badge/Docker-Supported-blue)
![Status](https://img.shields.io/badge/Status-Active-success)

KRAFT 2.0 is a multi-agent AI system that automates academic literature review for thesis work. Give it a research topic and it searches real papers on arXiv and Semantic Scholar, synthesises findings with live web context via Perplexity, and produces a publication-ready literature review with peer review feedback.

---

## What it does

1. **Decomposes** your research topic into focused sub-questions
2. **Searches** arXiv and Semantic Scholar in parallel for real papers
3. **Synthesises** findings with live web context via Perplexity
4. **Analyses** themes, research gaps, and contradictions across the literature
5. **Drafts** a 700–1000 word thematic literature review in APA format
6. **Peer reviews** the draft — checks for hallucinated citations, argument quality, and gap positioning

---

## Pipeline

```
User Input (research topic)
         ↓
   Planner Agent          ← extracts 3-5 sub-questions + search terms
         ↓
  Researcher Agent        ← parallel arXiv + Semantic Scholar fan-out
   (Perplexity LLM)          + live web synthesis via Perplexity
         ↓
   Analyst Agent          ← themes, gaps, contradictions, methodology
         ↓
    Writer Agent          ← thematic literature review, APA citations
         ↓
    Critic Agent          ← hallucination check, argument quality, rating
         ↓
  Final Output (lit review + peer review)
```

---

## LLM Routing

| Agent | LLM | Purpose |
|---|---|---|
| Researcher | Perplexity `sonar-small-online` | Live web search + citation synthesis |
| Planner, Analyst, Writer, Critic | OpenRouter `llama-3.1-8b-instruct:free` | Reasoning (free) |
| All agents (fallback) | Ollama local model | Works offline, no API keys needed |

Fallback chain: Perplexity → OpenRouter → Ollama. Set only the keys you have.

---

## Quick Start

### 1. Clone and install

```bash
git clone https://github.com/AniketDeshpande-23/kraft-agentic-ai.git
cd kraft-agentic-ai
pip install -r requirements.txt
```

### 2. Configure API keys

```bash
cp .env.example .env
```

Edit `.env`:

```env
PERPLEXITY_API_KEY=pplx-...       # perplexity.ai/settings/api
OPENROUTER_API_KEY=sk-or-...      # openrouter.ai/keys (free tier)
OLLAMA_MODEL=mistral:latest       # local fallback if no keys set
```

Both API keys are optional — if absent, falls back to local Ollama.

### 3. Run

```bash
uvicorn api.main:app --host 0.0.0.0 --port 8080
```

Open **http://localhost:8080**

---

## Docker

```bash
docker compose up --build
```

---

## Project Structure

```
kraft-agentic-ai/
├── api/
│   └── main.py               # FastAPI: /stream (SSE), /analyze, /health
├── agents/
│   ├── graph.py              # LangGraph state machine
│   ├── planner.py            # Sub-question decomposition
│   ├── researcher.py         # Parallel arXiv + S2 + Perplexity synthesis
│   ├── analyst.py            # Gap analysis, themes, contradictions
│   ├── writer.py             # Literature review drafter
│   └── critic.py             # Hallucination check + peer review
├── tools/
│   ├── arxiv_search.py       # arXiv API (free, no key)
│   ├── semantic_scholar.py   # Semantic Scholar API (free, no key)
│   ├── fetch_page.py
│   └── registry.py
├── llm/
│   ├── router.py             # Perplexity / OpenRouter / Ollama routing
│   └── client.py             # Backward-compat shim
├── memory/
│   └── session_store.py      # SQLite session persistence
├── config/
│   └── settings.py           # Pydantic settings (reads .env)
├── ui/
│   └── index.html            # Dark UI: phase progress, paper sidebar
├── requirements.txt
├── .env.example
├── Dockerfile
└── docker-compose.yml
```

---

## API Reference

### `POST /stream`

SSE endpoint. Streams pipeline progress as JSON events.

**Request:**
```json
{
  "messages": [{ "role": "user", "content": "Transformer models for low-resource NLP" }],
  "session_id": "optional-uuid"
}
```

**SSE event types:**

| type | payload |
|---|---|
| `start` | `message`, `session_id` |
| `phase_complete` | `phase`, `label` |
| `content` | `phase`, `content` |
| `papers` | `papers[]` (title, authors, year, url, source, citations) |
| `done` | — |
| `error` | `message` |

### `POST /analyze`

Synchronous. Returns full graph state as JSON.

### `GET /health`

```json
{ "status": "ok", "version": "2.0" }
```

---

## Cost Estimate

With Perplexity + OpenRouter free tier:

| Component | Cost per query |
|---|---|
| Perplexity (researcher) | ~$0.006 |
| OpenRouter (4 agents) | $0.00 |
| arXiv + Semantic Scholar | $0.00 |
| **Total** | **~$0.006** |

5 queries ≈ $0.03

---

## Tech Stack

- **Backend:** FastAPI + LangGraph
- **Research:** arXiv API, Semantic Scholar API, Perplexity sonar
- **Reasoning:** OpenRouter free LLMs / Ollama local
- **Streaming:** SSE (Server-Sent Events)
- **Persistence:** SQLite (sessions)
- **Frontend:** HTML/CSS/JS with marked.js
- **Deployment:** Docker + Uvicorn
