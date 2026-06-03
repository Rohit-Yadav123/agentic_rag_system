# Agentic RAG (Retrieval-Augmented Generation) System

An Agentic Retrieval-Augmented Generation (RAG) system built with **LangGraph** and **LangChain**. Rather than a static retrieve-and-synthesize pipeline, this application implements a **ReAct (Reasoning and Acting) agent** equipped with tools. The agent dynamically decides whether to query the document store, perform calculations, or reply directly, enabling it to answer complex, multi-step questions.

---

## 🚀 Key Features

*   **Dynamic Tool Calling:** The agent determines which tool to invoke (or both in sequence) based on the user's prompt.
*   **Available Tools:**
    *   `search_documents`: Queries the local Chroma DB vector database for relevant content extracted from a source PDF document.
    *   `calculator`: Dynamically evaluates mathematical expressions.
*   **ReAct Loop Execution:** Uses LangGraph's prebuilt agent framework (`create_react_agent`) to iterate between reasoning and executing actions.
*   **Local Embedding Generation:** Automatically creates text embeddings locally using Hugging Face's `all-MiniLM-L6-v2` model.
*   **OpenAI-Compatible LLM Integration:** Communicates with custom LLMs via an OpenAI-standard endpoint defined in `.env`.

---

## 🛠️ Tech Stack & Dependencies

*   **Agent Runtime:** [LangGraph](https://github.com/langchain-ai/langgraph)
*   **Orchestration:** [LangChain Core / LangChain Community](https://github.com/langchain-ai/langchain)
*   **Vector Database:** [Chroma DB](https://github.com/chroma-core/chroma)
*   **PDF Loader:** `pypdf`
*   **Embeddings:** Hugging Face `sentence-transformers/all-MiniLM-L6-v2`
*   **API Client:** `httpx`
*   **Configuration:** `python-dotenv`

---

## 📂 Project Structure

```text
agentic_rag/
├── agents/
│   └── rag_agent.py      # Prebuilt ReAct agent setup and tool registration
├── tools/
│   ├── calculator_tool.py# Math evaluation tool
│   └── rag_tool.py       # Chroma DB search tool definition
├── rag/
│   ├── ingest.py         # Parses source PDF and populates the vector store
│   └── vector_store.py   # Instantiates Chroma DB referencing local embeddings
├── data/
│   └── sample.pdf        # PDF document used for search context
├── config.py             # Client setup for ChatOpenAI model
├── .env                  # Environment configurations (API key, base URL, model name)
├── main.py               # Interactive CLI loop entrypoint
└── requirements.txt      # Dependency configurations
```

---

## ⚙️ Setup and Installation

### 1. Prerequisites
Ensure **Python 3.8+** is installed on your computer.

### 2. Navigate to Directory
```bash
cd agentic_rag
```

### 3. Create & Activate Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables
Create or edit the `.env` file in the root of the `agentic_rag` folder:
```env
LLM_BASE_URL=https://0.0.0.0/v1
LLM_API_KEY=your_llm_api_key_here
LLM_MODEL=your_model_name
```

---

## 📊 Ingestion & DB Setup

You must build the vector database before queries can return document context.

1.  Add your PDF file inside the `data/` folder and name it `sample.pdf`.
2.  Run the document ingestion script:
    ```bash
    python rag/ingest.py
    ```

This processes `data/sample.pdf`, splits it into text chunks (`chunk_size=1000`, `chunk_overlap=200`), generates embeddings, and saves the vector database to the `./chroma_db` folder.

---

## 💻 How to Run

Start the interactive agent terminal:

```bash
python main.py
```

### Example Multi-Step Run:
**User Input:** *"How many pages does the document have and what is that number multiplied by 5?"*
1.  The agent calls `search_documents` to find facts about page counts or loads the document.
2.  The tool returns the result (e.g., `"The document has 20 pages"`).
3.  The agent parses this, reasons it needs a calculation, and calls `calculator("20 * 5")`.
4.  The calculator tool returns `"100"`.
5.  The agent replies with the final answer: *"The document has 20 pages, and 20 multiplied by 5 is 100."*

---

## 🧠 System Architecture & Tool Flow

The agent runs a dynamic reasoning loop:

```mermaid
graph TD
    User([User Prompt]) --> Agent{ReAct Agent Loop}
    Agent -->|Decides to Search DB| SearchTool[search_documents tool]
    Agent -->|Decides to Calculate| CalcTool[calculator tool]
    Agent -->|Formulates Final Answer| FinalAnswer([Final Answer])
    
    SearchTool -->|Returns Context| Agent
    CalcTool -->|Returns Math Result| Agent
```

---

## ⚠️ Security Notice

> [!WARNING]
> The `calculator` tool in [calculator_tool.py](file:///home/ubuntu/Generative_AI/agentic_rag/tools/calculator_tool.py) uses Python's built-in `eval()` function to compute results:
> 
> ```python
> result = eval(expression)
> ```
> 
> Running `eval()` on raw user or LLM-generated inputs is **highly insecure** in production environments. Please swap this with a safe library like `sympy` or use an AST parsing framework to prevent remote code execution.
