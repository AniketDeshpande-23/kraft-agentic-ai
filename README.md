# KRAFT — Industrial Agentic AI System

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-orange)
![Docker](https://img.shields.io/badge/Docker-Supported-blue)
![License](https://img.shields.io/badge/License-MIT-lightgrey)
![Status](https://img.shields.io/badge/Status-Active-success)

KRAFT is a multi-agent artificial intelligence platform designed to solve complex industrial and technical problems through coordinated AI collaboration.

Rather than relying on a single model, KRAFT orchestrates specialized agents that plan, research, analyze, and generate structured reports through a defined reasoning pipeline.

---

## Overview

KRAFT enables users to submit natural language tasks and receive comprehensive analytical outputs produced through multi-step reasoning.

Key capabilities include:

- Multi-agent reasoning architecture  
- Structured report generation  
- Real-time streaming responses  
- Conversational context retention  
- Local-first execution using Ollama  
- API-driven backend  
- Modular and extensible design  
- Web-based interface  
- Container-ready deployment  

---

## Multi-Agent Workflow

KRAFT decomposes complex tasks into coordinated stages handled by specialized agents.

```
User Input
   ↓
Task Interpretation
   ↓
Planner Agent
   ↓
Research Phase
   ↓
Researcher Agent
   ↓
Analysis Phase
   ↓
Analyst Agent
   ↓
Report Generation
   ↓
Writer Agent
   ↓
Quality Review
   ↓
Critic Agent
   ↓
Final Structured Output
```

---

## Agent Roles

**Planner**  
Defines the solution strategy and decomposes tasks into actionable steps.

**Researcher**  
Collects relevant knowledge, context, and supporting information.

**Analyst**  
Processes findings, performs reasoning, and derives insights.

**Writer**  
Generates structured, human-readable reports.

**Critic**  
Evaluates output quality, coherence, and completeness.

---

## System Architecture

```
Browser (Web UI)
      ↓
FastAPI Backend
      ↓
Streaming Controller
      ↓
Agent Orchestrator
      ↓
Multi-Agent Pipeline
      ↓
LLM Interface Layer
      ↓
Local Model (Ollama) or External API
```

---

## Request Lifecycle

```
User Request
      ↓
Frontend sends request to backend
      ↓
Backend streams request to agent system
      ↓
Agents collaborate to solve task
      ↓
Intermediate outputs generated
      ↓
Writer agent composes final report
      ↓
Response streamed back to UI
```

---

## Core Capabilities

### Autonomous Multi-Step Reasoning
Breaks complex problems into manageable stages and solves them sequentially.

### Structured Report Generation
Produces coherent analytical outputs instead of simple conversational replies.

### Real-Time Streaming
Delivers output incrementally for improved responsiveness.

### Conversational Context Retention
Maintains session-level memory to support follow-up interactions.

### Local AI Operation
Runs entirely offline using locally hosted models via Ollama.

### Modular Extensibility
Agents and components can be extended or replaced independently.

### Tool Integration Ready
Supports integration with external capabilities such as search, code execution, and data sources.

---

## Target Use Cases

- Industry 4.0 analysis  
- Manufacturing optimization  
- Engineering research  
- Risk assessment  
- Technical documentation  
- Strategic planning  
- Process evaluation  
- Knowledge synthesis  

---

## Project Structure

```
ai-analyst-mcp/
├── api/              # FastAPI server and endpoints
├── agents/           # Multi-agent orchestration logic
├── tools/            # External tool integrations
├── llm/              # Model interface layer
├── memory/           # Session memory components
├── config/           # Application settings
├── ui/               # Frontend interface
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```

---

## Quick Start

### Install Ollama

Download and install:

https://ollama.com

Pull a model:

```bash
ollama pull llama3
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Start the API Server

```bash
uvicorn api.main:app --reload
```

---

### Access the Application

Open a browser and navigate to:

```
http://localhost:8000
```

---

## Containerized Deployment

Run the system using Docker:

```bash
docker compose up --build
```

---

## API Reference

### Streamed Analysis Endpoint

**POST /stream**

#### Request Body

```json
{
  "messages": [
    { "role": "user", "content": "Explain Industry 4.0" }
  ]
}
```

Returns a progressively streamed response suitable for real-time interfaces.

---

## Limitations

- Output quality depends on the underlying language model  
- Long conversations may exceed model context limits  
- Session memory resets unless persistent storage is implemented  
- Without external tools, knowledge is static  
- Multi-agent workflows may introduce additional latency  
- Local models may require significant compute resources  

---

## Technology Stack

- Backend: FastAPI (Python)  
- Language Models: Ollama or OpenAI-compatible APIs  
- Agent System: Custom orchestration graph  
- Frontend: HTML, CSS, JavaScript  
- Streaming: Server-side streaming responses  
- Deployment: Docker  

---

## Contributing

Contributions, issues, and feature requests are welcome.

1. Fork the repository  
2. Create a feature branch  
3. Commit your changes  
4. Submit a pull request  
