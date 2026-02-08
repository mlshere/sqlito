# SQLito: The Multi-Agent SQL Query Buddy

**Submission for #CodecademyGenAIBootcamp 2026** 

## Overview
SQLito is an agentic RAG application designed to democratize data access for non-technical users. It uses a **Dual-Agent Collaboration Protocol** to translate complex business questions into optimized SQL, providing verified insights with a nostalgic 1990s enterprise aesthetic.

## Advanced Agentic Architecture
This project goes beyond simple text-to-SQL by implementing the **ReAct (Reason + Act) Framework** through two specialized personas:

1.  **Role 1: Senior Data Analyst**: Responsible for intent classification, schema selection, and generating strategic business narratives.
2.  **Role 2: Data Integrity Auditor**: A "hidden" agent that reviews generated SQL for performance and cross-references AI insights against raw data to prevent hallucinations.

### Key Features:
* **Semantic Schema RAG**: Uses FAISS vector search to identify relevant tables based on query context.
* **Self-Correction Loop**: The Auditor can reject and force the Analyst to rewrite queries if errors or data mismatches are detected.
* **Episodic Memory**: Maintains full conversation context using `ConversationBufferMemory` for complex, multi-turn data exploration.
* **Whimsical UI**: A React-based MS-DOS "Office" terminal with CRT scanline effects and real-time reasoning logs.

## Tech Stack
* **LLM**: OpenAI GPT-4o / GPT-4o-Mini
* **Orchestration**: LangChain (SQLDatabaseToolkit, OpenAI Tools Agent)
* **Backend**: FastAPI (Python 3.13)
* **Database**: SQLite
* **Frontend**: React 19 + Tailwind CSS

## Getting Started
1. Install dependencies: `pip install -r requirements.txt`
2. Initialize data: `python init_db.py`
3. Launch Backend: `uvicorn main:app --reload`
4. Launch Frontend: `npm run dev`
