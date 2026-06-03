from langchain_core.tools import tool

from rag.vector_store import vector_db

@tool
def search_documents(query: str) -> str:
    """
    Search the PDF documents for relevant information.
    Use this tool for document-related questions.
    """

    docs = vector_db.similarity_search(
        query,
        k=4
    )

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    return context