
 # 🤖 Multi-Agent Research Assistant


An autonomous research pipeline built with **LangGraph**, **Gemini**, and **Tavily Search**. This system utilizes an Orchestrator-Worker architecture to break down complex topics, conduct parallel web research, and synthesize findings into professional Markdown reports.

## 🚀 Features
- **Multi-Agent Orchestration**: A specialized 'Planner' agent decomposes topics into targeted search queries.
- **Automated Research**: Worker agents utilize the Tavily API to gather high-relevance web data.
- **Smart Synthesis**: A 'Writer' agent compiles raw data into a structured, Wikipedia-style report.
- **State Persistence**: Uses LangGraph's `MemorySaver` for session-based state management and thread tracking.
- **Streamlit UI**: A clean, interactive frontend for triggering research and viewing results in real-time.

## 🛠️ Tech Stack
- **Framework**: [LangGraph](https://langchain-ai.github.io/langgraph/)
- **LLM**: [Google Gemini](https://ai.google.dev/)
- **Search Tool**: [Tavily AI](https://tavily.com/)
- **Frontend**: [Streamlit](https://streamlit.io/)
- **Environment**: Python 3.12+

## 📂 Project Structure
```text
research-project/
├── app.py           # Streamlit frontend and UI logic
├── backend.py       # LangGraph nodes, state machine, and agent logic
├── schema.py        # Shared ResearchState definitions
├── .env             # API keys (excluded from Git)
└── requirements.txt #requirements file
└── README.md        # Project documentation