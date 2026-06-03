from langgraph.prebuilt import create_react_agent

from config import llm

from tools.rag_tool import search_documents

from tools.calculator_tool import calculator

# =========================
# REGISTER TOOLS
# =========================

tools = [
    search_documents,
    calculator
]

# =========================
# CREATE AGENT
# =========================

agent = create_react_agent(
    model=llm,
    tools=tools
)