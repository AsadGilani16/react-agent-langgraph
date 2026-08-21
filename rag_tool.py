import requests
from langchain_core.tools import tool

RAG_API_URL = "http://localhost:8000/ask"

@tool
def rag_search(query: str) -> str:
    """Searches the internal document database for relevant domain knowledge.
    Use this tool whenever answering questions about uploaded documents, context, or internal data."""
    try:
        response = requests.post(
            RAG_API_URL,
            json={"query": query, "top_k": 3},
            timeout=15
        )
        data = response.json()
        answer = data["answer"]
        grounded = data["is_grounded"]

        if not grounded:
            return f"(Warning: answer may not be well-grounded in the documents) {answer}"
        return answer
    except Exception as e:
        return f"Error calling rag services: {e}"