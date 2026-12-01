# Autonomous AI Agents

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-black)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![CI](https://github.com/tharukakaru/autonomous-ai-agents/actions/workflows/ci.yml/badge.svg)

A local agentic AI framework featuring structured task planning,
controlled tool execution, persistent memory and multi-agent workflows.

## Features

- Local LLM inference using Ollama and Qwen
- Configurable AI agent roles
- Multi-agent collaboration
- Structured JSON task planning
- Schema-constrained tool selection
- Calculator and text analysis tools
- SQLite execution history
- Interactive Streamlit dashboard
- 14 automated unit tests
- GitHub Actions CI

## Architecture

```mermaid
flowchart TD
    A[User Task] --> B[AI Agent]
    B --> C[Ollama LLM]
    C --> D[Structured JSON Action]
    D --> E[Tool Registry]
    E --> F[Execution Result]
    F --> G[SQLite History]
    F --> H[Streamlit Dashboard]
```

## Installation

```bash
git clone https://github.com/tharukakaru/autonomous-ai-agents.git
cd autonomous-ai-agents
pip install -r requirements.txt
ollama pull qwen2.5:1.5b
```

Install and start Ollama separately.

## Run

```bash
python -m streamlit run app.py --server.address 127.0.0.1
```

## Testing

```bash
python -m unittest discover -v
```

## Verified Results

- 14 automated unit tests passed.
- Live calculator tool selection returned 300 for 25 multiplied by 12.
- Streamlit dashboard successfully launched.
- Persistent execution history verified.

## Limitations

This is an experimental local AI agent prototype.
Tools are restricted to registered functions.
Model outputs may be inaccurate.
Multi-step autonomous execution and production deployment
require further development.

## Roadmap

- REST API
- Semantic long-term memory
- Multi-step tool execution
- Agent performance evaluation
- Parallel workflows
