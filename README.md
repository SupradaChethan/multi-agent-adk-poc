# Multi-Agent Research System

A multi-agent application built with Google's Agent Development Kit (ADK) that orchestrates research and summarization tasks using specialized AI agents.

## Overview

This project demonstrates a multi-agent architecture where a coordinator agent orchestrates two specialized sub-agents to perform research and summarization tasks:

- **Research Coordinator**: Main agent that orchestrates the workflow
- **Research Agent**: Searches for relevant information using Google Search
- **Summary Agent**: Creates concise summaries from research findings

## Features

- Multi-agent orchestration with ADK
- Google Search integration for research
- Automated summarization workflow
- Interactive web UI for testing
- Environment-based configuration

## Project Structure

```
multi-agent-adk/
├── .env                           # Environment variables (API keys)
├── .env.example                   # Template for environment variables
├── .gitignore                     # Git ignore rules
├── requirements.txt               # Python dependencies
├── README.md                      # This file
├── agents/                        # Main agents (visible in ADK web)
│   └── research_coordinator/
│       ├── __init__.py
│       └── research_coordinator.py
└── sub_agents/                    # Sub-agents (used as tools)
    ├── research_agent/
    │   ├── __init__.py
    │   └── research_agent.py
    └── summary_agent/
        ├── __init__.py
        └── summary_agent.py
```

## Prerequisites

- Python 3.8 or higher
- Google API Key (for Gemini models)

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd multi-agent-adk
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your Google API key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```

## Usage

### Running with ADK Web Interface

Start the web interface to interact with the research coordinator:

```bash
adk web agents
```

This will:
- Start a local web server at `http://localhost:8000`
- Display only the **ResearchCoordinator** in the agent menu
- Allow you to chat with the coordinator through an interactive UI

### How It Works

1. **User Query**: You send a research question through the web interface
2. **Research Phase**: The coordinator calls the Research Agent to find relevant information using Google Search
3. **Summarization Phase**: The coordinator passes the research findings to the Summary Agent
4. **Final Output**: The coordinator presents a concise, bulleted summary to you

### Example Workflow

```
User: "What are the latest developments in quantum computing?"

1. ResearchCoordinator receives query
2. Calls ResearchAgent → searches Google for quantum computing developments
3. Calls SummaryAgent → creates bulleted summary from findings
4. Returns final summary to user
```

## Agent Details

### Research Coordinator
- **Model**: `gemini-2.5-flash-lite`
- **Role**: Orchestrates the research workflow
- **Tools**: Research Agent, Summary Agent

### Research Agent
- **Model**: `gemini-2.5-flash-lite`
- **Role**: Finds relevant information on topics
- **Tools**: Google Search
- **Output**: Research findings with citations

### Summary Agent
- **Model**: `gemini-2.5-flash-lite`
- **Role**: Creates concise summaries
- **Output**: Bulleted list with 3-5 key points

## Configuration

### Retry Configuration

All agents are configured with retry logic for API calls:
- **Attempts**: 5
- **Initial delay**: 1 second
- **Exponential base**: 7
- **Retry on**: 429, 500, 503, 504 status codes

### Customization

To customize agent behavior, edit the respective files:
- Coordinator: `agents/research_coordinator/research_coordinator.py`
- Research: `sub_agents/research_agent/research_agent.py`
- Summary: `sub_agents/summary_agent/summary_agent.py`

You can modify:
- Instructions/prompts
- Model selection
- Retry configuration
- Tool assignments

## Dependencies

- `python-dotenv`: Environment variable management
- `google-adk`: Google Agent Development Kit

## Security

- Never commit your `.env` file (it's in `.gitignore`)
- Keep your API keys secure
- Share only the `.env.example` template with others

## Troubleshooting

### "Invalid value for '[AGENTS_DIR]': Directory 'X' is a file"
Make sure you're running `adk web agents` (pointing to the directory, not a file)

### "ValidationError: tools.0.callable"
Ensure tools are imported as objects, not strings:
```python
from google.adk.tools import google_search
tools=[google_search]  # Correct
tools=["google_search"]  # Incorrect
```

### Agent not loading
Check that:
- `.env` file exists with valid `GOOGLE_API_KEY`
- All `__init__.py` files export the correct agent names
- Dependencies are installed

## License

This project is provided as-is for educational and development purposes.
