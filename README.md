# react-agent-langgraph

A rebuild of [react-agent-from-scratch](https://github.com/AsadGilani16/react-agent-from-scratch) using LangGraph — same core idea (reason, act, observe, repeat), but using the framework's native abstractions (nodes, conditional edges, structured tool-calling, checkpointing) instead of hand-rolled regex parsing and manual message-list bookkeeping.

## Why rebuild the same agent?

The scratch version parses raw text (`Action: tool: input`) because plain text generation has no native way to signal "call this function" — that parser was a workaround built by hand. This version uses the model's **native structured tool-calling** (`bind_tools`, `.tool_calls`) instead, which is how production agent frameworks actually handle tool use. Rebuilding the same agent two ways made the contrast concrete instead of abstract.

## Tools

- **calculate** — evaluates math expressions
- **wiki_search** — returns a Wikipedia summary for general, static knowledge
- **rag_search** — queries a separately containerized RAG service ([rag-from-scratch-fastapi](#)) over uploaded documents
- **tavily_search** — live web search for current/time-sensitive questions Wikipedia can't answer

## Architecture

- `tools.py` — tool functions (`@tool`-decorated) and the prebuilt `TavilySearch` tool, exported as a single `tools` list
- `rag_tool.py` — HTTP client for the RAG service's `/ask` endpoint
- `llm.py` — initializes the chat model and binds tools to it (`bind_tools`)
- `graph.py` — the LangGraph graph: state schema, LLM node, `ToolNode`, conditional routing (`tools_condition`), and an `InMemorySaver` checkpointer for conversation memory
- `main.py` — CLI entry point; runs a conversational loop, passing a consistent `thread_id` so the agent remembers prior turns

## How it works

1. `llm_node` calls the model (with tools bound) using the full message history for the current `thread_id`
2. `tools_condition` checks the response: did the model request a tool call?
   - Yes → `ToolNode` executes the requested tool(s), results are appended to state, then loops back to `llm_node`
   - No → route to `END`, returning the final answer
3. The `InMemorySaver` checkpointer persists state per `thread_id`, so multi-turn conversations (e.g. "add 100 to that") resolve correctly without re-sending history manually

No manual text parsing, no `Action:`/`PAUSE` protocol — tool calls are structured data the model returns natively, and memory is handled by the framework rather than a hand-maintained list.

## Setup

```bash
git clone https://github.com/AsadGilani16/react-agent-langgraph
cd react-agent-langgraph
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add GROQ_API_KEY and TAVILY_API_KEY
```

`rag_search` requires the RAG service running separately on `http://localhost:8000` — see that repo's README for setup. `tavily_search` requires a free API key from [tavily.com](https://tavily.com).

## Usage

```bash
python main.py
```

Runs a conversational loop — the agent remembers earlier turns within the same session (same `thread_id`).

## Example — memory across turns
You: What is 45 * 12?
Agent: 45 * 12 is 540.

You: Add 100 to that.
Agent: 540 + 100 is 640.

## Example — tool selection

You: What's a major tech news story from this week?
→ [tool call: tavily_search]

You: According to the uploaded document, what is the security situation on Pakistan's eastern border?
→ [tool call: rag_search]
