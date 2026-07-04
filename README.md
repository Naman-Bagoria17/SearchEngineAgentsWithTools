# 🔎 Search Engine Tools & Agents

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-orange)](https://github.com/langchain-ai/langchain)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/Groq-Llama%203.1-green)](https://groq.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

An end-to-end demonstration of building AI-powered search and research assistants using LangChain Agents, custom Search Tools, and Large Language Models (LLMs). The project features both **legacy** and **modernized** implementations of LLM agents, demonstrating the evolution from deprecated LangChain patterns to the modern LangGraph ecosystem.

---

## 📖 Table of Contents
1. [Project Overview](#-project-overview)
2. [What are AI Agents?](#-what-are-ai-agents)
3. [The Role of Search Tools](#-the-role-of-search-tools)
4. [Key Features](#-key-features)
5. [Repository Structure](#-repository-structure)
6. [File Descriptions](#-file-descriptions)
7. [Older vs. Latest LangChain Implementations](#-older-vs-latest-langchain-implementations)
8. [System Workflow](#-system-workflow)
9. [Technologies Used](#-technologies-used)
10. [Installation & Setup](#-installation--setup)
11. [Configuration](#-configuration)
12. [Running the Applications](#-running-the-applications)
13. [Example Usage](#-example-usage)
14. [Future Improvements](#-future-improvements)
15. [Contributing](#-contributing)
16. [License](#-license)

---

## 🔎 Project Overview
This project showcases how to integrate external APIs and tools (such as Wikipedia, Arxiv, and DuckDuckGo Search) with Llama 3.1 hosted on Groq. It contains two distinct implementations:
- **Older Version**: Uses legacy patterns (`initialize_agent`, `AgentType.ZERO_SHOT_REACT_DESCRIPTION`, `StreamlitCallbackHandler`).
- **Latest Version**: Uses modern, non-deprecated APIs (`create_react_agent` from LangGraph, `@tool` decorators, custom Streamlit status containers, and event streaming).

---

## 🤖 What are AI Agents?
An **AI Agent** is a system that uses a Large Language Model (LLM) as its central brain to reason, plan, and decide when and how to invoke external tools to complete a given task.

As detailed in `theory.txt`:
* **Brain (LLM)**: Understands language, reasons, plans, and generates responses.
* **Hands (Tools)**: Performs actions the LLM cannot do natively (e.g. searching the web, executing code, calling external APIs).
* **Agent**: Coordinates the Brain and Hands. It dynamically decides which tools to invoke, in what order, and how to combine their outputs to satisfy the user's intent.

---

## 🛠️ The Role of Search Tools
Standard LLMs suffer from a static knowledge cutoff and lack real-time or domain-specific data. **Search Tools** bridge this gap by enabling LLM applications to query external sources dynamically:
* **Wikipedia**: Retrieves high-quality summaries of historical, geographical, and general-knowledge concepts.
* **ArXiv**: Accesses scientific publications and research papers to answer complex academic queries.
* **Web Search (DuckDuckGo)**: Resolves queries requiring real-time facts, news, and trending web data.

---

## ✨ Key Features
* **Modern Agent Architecture**: Implements LangGraph's `create_react_agent` for ReAct-based tool-use execution.
* **Secure Tool Naming**: Custom `@tool` schemas that enforce strict, single-argument input models to prevent validation errors with Groq API.
* **Event Streaming & Streamlit Status UI**: Leverages `st.status` and `agent.stream()` to display agent thoughts and intermediate tool outputs in a clean, collapsible UI without deprecated callback handlers.
* **Compatibility Patches**: Custom monkeypatches for the `arxiv` v4.0.0 package client and explicit User-Agent settings for Wikipedia query handlers.
* **Multi-Turn Chat History**: Retains full conversational context across Streamlit reruns.

---

## 📁 Repository Structure
```
5-Search+Engine_ToolsAgents/
│
├── .env                              # Environment configuration (API keys)
├── .gitignore                        # Standard git ignore definitions
├── LICENSE                           # MIT License file
├── Plan.png                          # Workflow architecture diagram
├── README.md                         # Detailed project documentation
├── appLatestversion.py               # Modernized Streamlit app (LangGraph, st.status)
├── appOlderVersion.py                # Legacy Streamlit app (initialize_agent)
├── requirements.txt                  # Python dependencies
├── theory.txt                        # Notes on Tools and Agents
│
├── tools_agentsLatestVersion.ipynb   # Modernized Jupyter notebook demonstrations
└── tools_agentsOlderVersions.ipynb   # Legacy Jupyter notebook demonstrations
```

---

## 📄 File Descriptions
* **`appLatestversion.py`**: The modernized, production-ready Streamlit interface using `create_react_agent` and `st.status` blocks.
* **`appOlderVersion.py`**: The legacy Streamlit interface using `initialize_agent` and `StreamlitCallbackHandler`.
* **`tools_agentsLatestVersion.ipynb`**: Interactive notebook showing modernized agent setup, vector retriever tools (LangSmith), and tool-calling execution.
* **`tools_agentsOlderVersions.ipynb`**: Interactive notebook showcasing legacy agent setups and the older `initialize_agent` workflow.
* **`Plan.png`**: High-level visual diagram illustrating the search agent execution loop.
* **`theory.txt`**: Conceptual documentation explaining the relationship between LLM brains, tools, and agents.

---

## 🔄 Older vs. Latest LangChain Implementations

| Feature | Legacy Implementation (`appOlderVersion.py`) | Modern Implementation (`appLatestversion.py`) |
| :--- | :--- | :--- |
| **Agent Creation** | `initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, ...)` | `create_react_agent(model=llm, tools=tools, prompt=...)` |
| **Streaming UI** | `StreamlitCallbackHandler(st.container(), ...)` (Deprecated) | Native `st.status(...)` wrapped around `agent.stream(..., stream_mode="updates")` |
| **Tool Definition** | Direct instantiation of classes (`WikipediaQueryRun`, `ArxivQueryRun`) | Customized `@tool` wrappers enforcing strict input parameters |
| **Underlying Engine** | LangChain's legacy `AgentExecutor` | LangGraph compiled state graphs (`CompiledStateGraph`) |

---

## ⚙️ System Workflow
```mermaid
graph TD
    A[User Enters Query] --> B{Agent Analyzes Intent}
    B -->|Requires Web Search| C[Brave/DuckDuckGo Search]
    B -->|Requires Scientific Research| D[ArXiv Search]
    B -->|Requires General Facts| E[Wikipedia Search]
    B -->|Has Enough Context| F[Generate Direct Response]
    C --> G[Retrieved Text & Metadata]
    D --> G
    E --> G
    G --> H[Input Passed to LLM Context]
    H --> F
    F --> I[Final Answer Displayed to User]
```
1. **User enters a query** in the Streamlit input bubble.
2. The **Agent decides** whether to answer directly or query external tools based on its system instructions and tool descriptions.
3. The **selected tool is executed** with the query generated by the agent.
4. The **tool returns the raw string result** back to the agent state.
5. The **LLM synthesizes** all retrieved context to generate the final, formatted answer.

---

## 💻 Technologies Used
* **Python**: Core programming language.
* **Streamlit**: Web UI framework.
* **LangChain & LangGraph**: Agent orchestrators.
* **LangChain Groq**: Hosting interface for `llama-3.1-8b-instant`.
* **Wikipedia API**: Knowledge-base query engine.
* **Arxiv API**: Scientific research retrieval engine.
* **DuckDuckGo Search**: Web search query interface.
* **FAISS**: Vector databases for document retrievers (in notebooks).
* **OpenAI Embeddings**: Semantic vector generators (in notebooks).

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/Search-Engine-Tools-Agents.git
cd Search-Engine-Tools-Agents
```

### 2. Create and Activate Virtual Environment
```bash
# On Windows
python -m venv venv
.\venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🔑 Configuration
Create a `.env` file in the root directory and add your API keys:
```env
GROQ_API_KEY="your-groq-api-key-here"
OPENAI_API_KEY="your-openai-api-key-here"
```

---

## 🏃 Running the Applications

### Run the Modern Streamlit Application
```bash
streamlit run appLatestversion.py
```

### Run the Legacy Streamlit Application
```bash
streamlit run appOlderVersion.py
```

### Run the Notebooks
Start your Jupyter server and open the corresponding notebook:
```bash
jupyter notebook
```

---

## 📝 Example Usage
* **General Knowledge**: "Explain quantum computing in simple terms." (Triggers *Wikipedia Search*)
* **Recent Developments**: "What are the latest updates about Llama 3.1?" (Triggers *DuckDuckGo/Brave Search*)
* **Academic Papers**: "Search for papers about Retrieval-Augmented Generation." (Triggers *ArXiv Search*)

---

## 🔮 Future Improvements
* **Tavily/Google Search Integration**: Migrating from DuckDuckGo to specialized search APIs like Tavily.
* **Agent Memory Persistence**: Storing multi-turn dialogue context inside an external SQLite/PostgreSQL checkpointer database.
* **Parallel Tool Execution**: Configuring LangGraph to run multiple search tools simultaneously.

---

## 🤝 Contributing
Contributions are welcome! Please open an issue or submit a pull request if you want to add new search tools, improve agent prompts, or update legacy versions.

---

## 📄 License
This project is licensed under the MIT License. See the [LICENSE](./LICENSE) file for more details.
