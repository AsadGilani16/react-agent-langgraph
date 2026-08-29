from typing import Annotated, TypedDict

from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver
from llm import llm_with_tools
from tools import tools


class MessagesState(TypedDict):
    messages: Annotated[list, add_messages]


def llm_node(state: MessagesState):
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}


graph = StateGraph(MessagesState)


graph.add_node('llm_node', llm_node)
tool_node = ToolNode(tools)
graph.add_node('tools', tool_node)

graph.add_edge(START, 'llm_node')
graph.add_conditional_edges('llm_node', tools_condition)
graph.add_edge('tools','llm_node')

cp = InMemorySaver()
workflow = graph.compile(checkpointer=cp)


