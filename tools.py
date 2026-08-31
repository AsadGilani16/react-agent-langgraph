import re
import wikipedia
from rag_tool import rag_search
from langchain_core.tools import tool
from dotenv import load_dotenv
load_dotenv()
from langchain_tavily import TavilySearch

tavily_search = TavilySearch(max_results=3)

@tool
def calculate( expression: str )->str:
    """Evaluates basic math expressions (addition, subtraction, multiplication, division). 
    Use this whenever you need to compute numbers."""
    if not re.fullmatch(r"[0-9+\-*/().\s]+", expression ):
        return "Error: Invalid characters in the expression!!"
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error evaluating expression: {e}"

@tool
def wiki_search(query: str)-> str:
    """Searches Wikipedia for general factual information, historical context, or entity summaries.
    Use this when answering broad real-world knowledge questions."""
    try:
        return wikipedia.summary(query, sentences = 3)
    except wikipedia.exceptions.PageError:
        return f"No Wikipedia page found for '{query}'"
    except Exception as e:
        return f"Error: {e}"

tools = [calculate, wiki_search, rag_search, tavily_search]
