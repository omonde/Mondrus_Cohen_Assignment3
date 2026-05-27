# Customer Service Dataset Analysis Agent

A LangGraph + LangChain agent for analyzing the Bitext Customer Support dataset.

The system supports:

- structured dataset analysis
- qualitative summarization
- tool-based reasoning
- persistent conversation memory
- persistent user profiles
- session restoration across restarts
- FastMCP tool serving

---

## Dataset

Source:

https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset

Dataset columns:

- flags
- instruction
- category
- intent
- response

Dataset shape:

```text
(26872, 5)
```
## Dataset setup

Download the Bitext dataset and place it in:

```text
data/bitext_customer_service.csv
```

Alternatively run:

```powershell
python download_dataset.py
```

---

## Features

### Structured analysis

Examples:

- What categories exist in the dataset?
- How many refund requests did we get?
- Show me 3 examples from SHIPPING.
- What is the distribution of intents in ACCOUNT?

### Unstructured analysis

Examples:

- Summarize the FEEDBACK category.
- Describe common response patterns.

### Persistent memory

Conversation state is persisted using:

- SQLite checkpoints
- session IDs

### Persistent user profiles

The agent stores lightweight profiles:

- preferred categories
- recent interaction topics
- last focus area

---

## Project structure

```text
project_root/
│
├── data/
│   └── bitext_customer_service.csv
│
├── src/
│   ├── agent.py
│   ├── config.py
│   ├── data_loader.py
│   ├── memory.py
│   ├── mcp_server.py
│   ├── profile.py
│   ├── router.py
│   ├── schemas.py
│   └── tools.py
│
├── main.py
├── download_dataset.py
├── inspect_dataset.py
│
├── test_router.py
├── test_tools.py
├── test_agent.py
├── test_mcp_direct.py
│
├── README.md
├── requirements.txt
├── .env.example
├── .python-version
└── .gitignore
```
## Runtime-generated directories (not committed)

The following folders are created automatically while running the system:

```text
memory/
├── checkpoints.sqlite
└── profiles/

outputs/
```
These are excluded via `.gitignore`.

---

## Attention: Python version

This project requires:

```text
Python 3.13
```

Python 3.14 is not currently supported because some dependencies
(e.g. `pydantic_core` / PyO3 dependency chain) may fail to build.

Check your version:

```powershell
python --version
```

## Installation

Clone the repository:

```bash
git clone <your_repo_url>
cd Mondrus_Cohen
```

Create and activate a virtual environment.

Windows PowerShell:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

---

## Environment setup

Create the environment file from the template:

```powershell
copy .env.example .env
```

Then open `.env` and add your Nebius API key.

Example:

```env
NEBIUS_API_KEY=your_api_key_here

NEBIUS_BASE_URL=https://api.studio.nebius.com/v1/

MAIN_MODEL=meta-llama/Llama-3.3-70B-Instruct
ROUTER_MODEL=meta-llama/Llama-3.3-70B-Instruct

DATA_PATH=data/bitext_customer_service.csv

CHECKPOINT_DB_PATH=memory/checkpoints.sqlite
PROFILE_DIR=memory/profiles

MAX_AGENT_ITERATIONS=20
```

## Model choice

**Router:** meta-llama/Llama-3.3-70B-Instruct

**Main agent:** meta-llama/Llama-3.3-70B-Instruct

**Reason:** The model provides reliable tool use, routing accuracy,
and strong summarization quality for structured and
unstructured dataset analysis tasks.

---

## Running the agent

Start the interactive CLI:

```powershell
python main.py --session demo
```

#### Example session:

```text
Customer Service Data Analyst Agent
Session: demo

You can ask things like:
- What categories exist in the dataset?
- How many refund requests did we get?
- Show me 3 examples from the SHIPPING category
- Summarize the FEEDBACK category
- What is the distribution of intents in the ACCOUNT category?
- Show me examples of cancel_order requests
- Show me 3 more   (after a previous request)

Type 'exit' or 'quit' to stop.

You: What categories exist in the dataset?

You: Show me 3 examples from SHIPPING

You: Summarize the FEEDBACK category

You: What do you remember about me?
```

Session IDs support persistent memory.

Example:

```powershell
python main.py --session research_demo
```

Restarting the program with the same session ID restores conversation state.

---

## Architecture

The agent combines:

- LangChain tools
- LangGraph ReAct agent
- LLM-based query router
- SQLite checkpoint memory
- persistent JSON user profiles

### Routing layer

Queries are first classified into:

1. **structured**
   - counts
   - examples
   - categories
   - intent distributions
   - filtered retrieval

2. **unstructured**
   - summaries
   - qualitative pattern analysis
   - response behavior explanation

3. **out_of_scope**
   - unrelated questions
   - general knowledge
   - unsupported requests

Routing is implemented in:

```text
src/router.py
```

---

### Tool layer

The agent uses dedicated dataset tools.

Available tools:

| Tool | Purpose |
|------|------|
| `list_categories` | return dataset categories |
| `list_intents` | return intents |
| `count_rows` | filtered counts |
| `show_examples` | retrieve dataset examples |
| `search_customer_queries` | keyword search |
| `intent_distribution` | category intent frequencies |
| `summarize_subset` | summarization support |

Tool schemas are implemented using Pydantic validation.

Files:

```text
src/tools.py
src/schemas.py
```

---

### ReAct agent

The main agent is built using:

- `create_react_agent`
- LangGraph
- ChatOpenAI/Nebius backend

The agent:

- receives router context
- receives persistent profile context
- selects tools dynamically
- generates structured or qualitative answers

Implementation:

```text
src/agent.py
```

---

## Memory system

The project implements **two persistent memory layers**.

### 1. Conversation memory

Implemented using:

```text
LangGraph SQLite checkpoints
```

Storage:

```text
memory/checkpoints.sqlite
```

Capabilities:

- multi-turn conversations
- restart persistence
- session restoration
- follow-up queries

Example:

```text
Show me 3 examples from SHIPPING
Show me 3 more
```

---

### 2. Persistent user profiles

Implemented using JSON storage.

Location:

```text
memory/profiles/
```

Stored information:

- preferred categories
- preferred intents
- recent interaction topics
- last focus category

Example profile:

```json
{
  "preferred_categories": ["SHIPPING", "FEEDBACK"],
  "preferred_intents": [],
  "recent_topics": ["examples", "summaries"],
  "last_focus": "FEEDBACK"
}
```

Implemented in:

```text
src/profile.py
```

---

## Example outputs

### Structured question

Input:

```text
What categories exist in the dataset?
```

Output:

```text
ACCOUNT, CANCEL, CONTACT, DELIVERY, FEEDBACK,
INVOICE, ORDER, PAYMENT, REFUND, SHIPPING,
SUBSCRIPTION
```

---

### Unstructured question

Input:

```text
Summarize the FEEDBACK category.
```

Output:

```text
The FEEDBACK category is dominated by complaints,
claims, and dissatisfaction reports. Responses
typically use apologetic language, request details,
and guide customers through complaint processes.
```

---

### Profile inspection

Input:

```text
What do you remember about me?
```

Output:

```text
Preferred categories: ['SHIPPING', 'FEEDBACK']
Recent topics: ['examples', 'summaries']
Last focus: FEEDBACK
```

---

## MCP server

The project exposes dataset tools through a FastMCP server.

Start the MCP server from the project root:

```powershell
python -m src.mcp_server
```

The server uses STDIO transport and exposes these tools:

- `categories`
- `count`
- `examples`

### Example MCP tool functionality

The exposed tools wrap the same dataset-analysis logic used by the agent.

Example tool behavior:

```text
categories()
```

returns the available dataset categories.

```text
count(category="REFUND")
```

returns the number of rows in the REFUND category.

```text
examples(category="SHIPPING", n=3)
```

returns three SHIPPING examples from the dataset.

### Example client configuration

A client that supports MCP over STDIO can connect using:

```json
{
  "mcpServers": {
    "customer-service-dataset": {
      "command": "python",
      "args": ["-m", "src.mcp_server"]
    }
  }
}
```

Run the client from the project root so that `src` imports resolve correctly.

### Start the MCP server

Run:

```powershell
python -m src.mcp_server
```

Expected output:

```text
Starting MCP server 'Customer Service Dataset MCP'
Transport: STDIO
```

The server waits for an MCP client connection.

Stop the server with:

```text
Ctrl + C
```

### MCP local tool test

To test the MCP-exposed tool logic directly:

```powershell
python test_mcp_direct.py
```
**Expected output includes:**

 - dataset categories
 - count for REFUND
 - examples from SHIPPING

## Quick verification

Router test:

```powershell
python test_router.py
```

Tool test:

```powershell
python test_tools.py
```

Agent test:

```powershell
python test_agent.py
```

Direct MCP tool test:

```powershell
python test_mcp_direct.py
```

Interactive CLI:

```powershell
python main.py --session demo
```

MCP server:

```powershell
python -m src.mcp_server
```

Expected server startup:

```text
Starting MCP server 'Customer Service Dataset MCP'
Transport: STDIO
```