# KRAFT — Industrial Agentic AI System

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-ready-green)]()
[![Ollama](https://img.shields.io/badge/LLM-Ollama-black)]()
[![Multi-Agent](https://img.shields.io/badge/Architecture-Multi--Agent-critical)]()
[![Status](https://img.shields.io/badge/status-active-success)]()

KRAFT is a multi-agent artificial intelligence platform designed to solve complex industrial and technical problems through coordinated AI collaboration.

Instead of relying on a single model response, KRAFT orchestrates specialized agents that plan, research, analyze, and generate structured reports using a defined reasoning workflow.

The system simulates a team of domain experts working together to produce reliable analytical outputs.

---

## Table of Contents

- Overview  
- Key Features  
- Multi-Agent Workflow  
- System Architecture  
- Request Lifecycle  
- Core Capabilities  
- Target Use Cases  
- Project Structure  
- Quick Start  
- API Reference  
- Limitations  
- Technology Stack  
- Contributing  

---

## Overview

KRAFT enables users to submit natural language tasks and receive comprehensive analytical outputs generated through multi-step reasoning.

The platform supports real-time streaming, session memory, local model execution, and modular extensibility.

---

## Key Features

- Multi-agent reasoning pipeline  
- Structured report generation  
- Real-time streaming responses  
- Conversational context retention  
- Local-first execution with Ollama  
- API-driven backend  
- Modular architecture  
- Tool-ready design  
- Containerized deployment support  

---

## Multi-Agent Workflow

KRAFT decomposes tasks into stages handled by specialized agents.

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


---

## System Architecture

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


---

## Request Lifecycle

User Request
↓
Frontend sends messages to backend
↓
Backend streams request to agent system
↓
Agents collaborate to solve task
↓
LLM generates intermediate outputs
↓
Writer agent composes final report
↓
Response streamed back to UI


---

## Core Capabilities

### Autonomous Multi-Step Reasoning
Breaks complex problems into manageable stages and solves them sequentially.

### Structured Report Generation
Produces coherent analytical outputs rather than simple conversational replies.

### Real-Time Streaming
Delivers output incrementally for improved responsiveness.

### Conversational Context Retention
Maintains session-level memory to support follow-up queries.

### Local AI Operation
Runs entirely offline using locally hosted models through Ollama.

### Modular Extensibility
Agents and components can be extended or replaced independently.

### Tool Integration Ready
Designed to integrate external capabilities such as search, code execution, and data sources.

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

ai-analyst-mcp/
├── api/ # FastAPI server and endpoints
├── agents/ # Multi-agent orchestration logic
├── tools/ # External tool integrations
├── llm/ # Model interface layer
├── memory/ # Session memory components
├── config/ # Application settings
├── ui/ # Frontend interface
├── requirements.txt
├── Dockerfile
└── docker-compose.yml


---

## Quick Start

### Local Execution with Ollama

Install Ollama:

https://ollama.com

Pull a model:

ollama pull llama3


Install dependencies:

pip install -r requirements.txt


Start the API server:

uvicorn api.main:app --reload


Open in browser:

http://localhost:8000


---

### Containerized Deployment

docker compose up --build


---

## API Reference

### Streamed Analysis Endpoint

POST `/stream`

Request body:

{
"messages": [
{ "role": "user", "content": "Explain Industry 4.0" }
]
}


The endpoint returns a progressively streamed response suitable for real-time interfaces.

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
- Deployment: Docker (optional)  

---

## Contributing

Contributions, issues, and feature requests are welcome.

1. Fork the repository  
2. Create a feature branch  
3. Commit your changes  
4. Submit a pull request 