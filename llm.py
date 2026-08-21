from langchain_groq import ChatGroq
from tools import tools

llm = ChatGroq(model="llama-3.3-70b-versatile")
llm_with_tools = llm.bind_tools(tools)