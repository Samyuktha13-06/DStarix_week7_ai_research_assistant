# 🌌 DStarix AI Research Assistant

An advanced, context-aware agentic research assistant built with **LangGraph**, **Groq (120B Model)**, and **Tavily Advanced Search Depth API**. This platform resolves multi-turn contextual queries (like *"explain the first application"*), executes multi-query search parallelization, and returns structured, source-cited answers with persistent SQL conversation memory.

---

## 📐 Architecture Diagram

```mermaid
graph TD
    User([User Input]) --> RouterNode[Router Node]
    
    RouterNode -->|Route: chat| ChatNode[Chat Node]
    RouterNode -->|Route: tool| ToolNode[Tool Node]
    RouterNode -->|Route: research| PlannerNode[Planner Node]
    
    PlannerNode -->|Formulate Queries| SearchNode[Search Node]
    SearchNode -->|Fetch Web Results| SummaryNode[Summary Node]
    
    ChatNode --> MemoryUpdate[Memory Update Node]
    ToolNode --> MemoryUpdate
    SummaryNode --> MemoryUpdate
    
    MemoryUpdate --> MemoryStore[(Conversation Memory)]
    MemoryUpdate --> Response([Final Answer & Sources])
    
    MemoryStore -.->|Provide History| PlannerNode
    MemoryStore -.->|Provide History| SummaryNode
    MemoryStore -.->|Provide History| ChatNode
```

---

## ✨ Features

- **Contextual Query Resolution**: Utilizes conversation history to resolve pronouns, ellipsis, and context-dependent queries (e.g. *"Explain the first one"*).
- **Parallel Multi-Query Research**: Formulates three distinct search queries to thoroughly cover different aspects of the target subject.
- **Tavily Advanced Search**: Conducts deep semantic query expansion and parses web page content under strict token-limit safety.
- **Structured Source Preservation**: Collects and retains search metadata (title, URL, snippets) and appends a formatted `Sources` reference list directly to the output.
- **Persistent Memory Store**: Features robust session isolation and persistent SQL query structures to isolate different chats.
- **Dual Interfaces**: Fully operational console-based CLI interface and a premium, responsive Streamlit dashboard.

---

## 🛠️ Technologies Used

- **LLM Engine**: Groq API (`openai/gpt-oss-120b`)
- **Search Tool**: Tavily Advanced API
- **Agent Orchestrator**: LangGraph & LangChain Core
- **Frontend Dashboard**: Streamlit
- **Unit Testing**: Pytest
- **Environment config**: Python-dotenv

---

## 🚀 Installation Instructions

### Prerequisite
Ensure Python 3.10+ is installed on your system.

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Samyuktha13-06/DStarix_week7_ai_research_assistant.git
   cd DStarix_week7_ai_research_assistant
   ```

2. **Set up the virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## ⚙️ Setup Instructions

1. Create a `.env` file in the root directory.
2. Add your Groq and Tavily API credentials:
   ```env
   GROQ_API_KEY=gsk_...
   TAVILY_API_KEY=tvly-...
   ```

---

## 📖 Usage Guide

### Running the Web Interface (Streamlit)
To start the interactive web application, execute:
```bash
venv\Scripts\streamlit run app.py
```
Open [http://localhost:8501](http://localhost:8501) in your browser.

### Running the Command Line Interface (CLI)
To run the lightweight console assistant:
```bash
venv\Scripts\python cli.py
```

### Running the Test Suite
To execute all 34 unit, integration, and end-to-end tests:
```bash
venv\Scripts\python -m pytest -v
```

---

## 📁 Project Structure

```text
├── agent/                  # Graph compilation & configuration
│   ├── graph.py            # Graph construction and edge definition
│   └── state.py            # TypedDict state schemas
├── memory/                 # SQL persistent session memory models
│   └── conversation_memory.py
├── nodes/                  # LangGraph individual node workers
│   ├── chat_node.py
│   ├── memory_node.py
│   ├── memory_update_node.py
│   ├── planner_node.py
│   ├── research_planner.py # Generates queries using LLM
│   ├── router_node.py      # Classifier router
│   ├── search_node.py
│   ├── summary_node.py     # Source-aware summarizer
│   └── tool_node.py
├── tests/                  # Pytest unit, integration, and E2E tests
│   ├── test_agent_workflow.py
│   ├── test_end_to_end.py
│   ├── test_structured_search.py
│   ├── test_summary_node.py
│   └── ...
├── tools/                  # Custom tools for routing tasks
│   ├── calculator.py
│   ├── research_search.py
│   └── web_search.py       # Tavily client implementation
├── utils/                  # Shared configurations and prompts
│   ├── config.py
│   └── llm.py              # LLM client setup and parsing utils
├── app.py                  # Streamlit dashboard
├── cli.py                  # CLI console script
├── requirements.txt        # Package configuration list
└── .gitignore              # Repository exclusions
```
