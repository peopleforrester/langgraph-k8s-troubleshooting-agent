# LangGraph Quick Reference

Quick copy-paste patterns for common LangGraph tasks. For detailed explanations, see [docs/common-patterns.md](common-patterns.md).

## Table of Contents
- [Basic Graph Setup](#basic-graph-setup)
- [State Management](#state-management)
- [Routing](#routing)
- [Memory & Streaming](#memory--streaming)
- [Persistence](#persistence)
- [Human-in-the-Loop](#human-in-the-loop)
- [Error Handling](#error-handling)
- [Testing](#testing)

---

## Basic Graph Setup

### Simple Linear Graph
```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

class AgentState(TypedDict):
    question: str
    answer: str

def process_node(state: AgentState) -> AgentState:
    return {"answer": "Response"}

graph = StateGraph(AgentState)
graph.add_node("process", process_node)
graph.set_entry_point("process")
graph.set_finish_point("process")
app = graph.compile()
```

**Where:** Section 20

---

## State Management

### Using Reducers (add_messages)
```python
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

# Messages automatically accumulate
def chat_node(state: ChatState) -> ChatState:
    return {"messages": [AIMessage(content="Hello")]}
```

**Where:** Section 50

### Custom Reducer
```python
from typing import Annotated

def append_unique(existing: list, new: list) -> list:
    result = existing.copy() if existing else []
    for item in new:
        if item not in result:
            result.append(item)
    return result

class State(TypedDict):
    items: Annotated[list[str], append_unique]
```

**Where:** docs/common-patterns.md

---

## Routing

### Conditional Routing
```python
def route_decision(state: AgentState) -> str:
    if state.get("needs_search"):
        return "search"
    return "answer"

graph.add_conditional_edges(
    "router",
    route_decision,
    {
        "search": "search_node",
        "answer": "answer_node"
    }
)
```

**Where:** Section 30

### Multi-Path Routing
```python
def classify_query(state: State) -> str:
    question = state["question"].lower()
    if "pod" in question or "container" in question:
        return "pods"
    elif "service" in question or "networking" in question:
        return "networking"
    return "general"

graph.add_conditional_edges(
    "classifier",
    classify_query,
    {
        "pods": "pod_expert",
        "networking": "network_expert",
        "general": "general_expert"
    }
)
```

**Where:** Section 30

---

## Memory & Streaming

### Conversation Memory
```python
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import add_messages

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    question: str
    answer: str

def chat_node(state: ChatState) -> ChatState:
    messages = state.get("messages", [])
    messages.append(HumanMessage(content=state["question"]))

    # LLM call with history
    response = llm.invoke(messages)

    return {
        "messages": [response],
        "answer": response.content
    }
```

**Where:** Section 50

### Streaming Responses
```python
# Compile with streaming
app = graph.compile()

# Stream events
config = {"configurable": {"thread_id": "user-123"}}
for event in app.stream({"question": "How do I debug pods?"}, config=config):
    print(event)

# Stream with detailed updates
for event in app.stream({"question": "..."}, config=config, stream_mode="updates"):
    for node_name, node_output in event.items():
        print(f"[{node_name}]: {node_output}")
```

**Where:** Section 50

---

## Persistence

### In-Memory Checkpointing
```python
from langgraph.checkpoint.memory import MemorySaver

# Compile with checkpointer
checkpointer = MemorySaver()
app = graph.compile(checkpointer=checkpointer)

# Use with thread ID
config = {"configurable": {"thread_id": "user-123"}}
result = app.invoke({"question": "Hello"}, config=config)
```

**Where:** Section 60

### SQLite Checkpointing
```python
from langgraph.checkpoint.sqlite import SqliteSaver

# Compile with SQLite
checkpointer = SqliteSaver.from_conn_string("checkpoints.db")
app = graph.compile(checkpointer=checkpointer)

# Use with thread ID
config = {"configurable": {"thread_id": "user-123"}}
result = app.invoke({"question": "Hello"}, config=config)
```

**Where:** Section 60

### PostgreSQL Checkpointing
```python
from langgraph.checkpoint.postgres import PostgresSaver

# Compile with PostgreSQL
checkpointer = PostgresSaver.from_conn_string(
    "postgresql://user:pass@localhost:5432/db"
)
app = graph.compile(checkpointer=checkpointer)

# Use with thread ID
config = {"configurable": {"thread_id": "user-123"}}
result = app.invoke({"question": "Hello"}, config=config)
```

**Where:** docs/common-patterns.md

---

## Human-in-the-Loop

### Interrupt for Approval
```python
from langgraph.checkpoint.memory import MemorySaver

def needs_approval(state: State) -> State:
    # Set flag indicating approval needed
    return {"awaiting_approval": True}

def execute_action(state: State) -> State:
    # This runs only after human approves
    return {"action_completed": True}

# Compile with interrupt
app = graph.compile(
    checkpointer=MemorySaver(),
    interrupt_before=["execute_action"]
)

# First call - stops at approval
config = {"configurable": {"thread_id": "user-123"}}
result = app.invoke({"question": "Delete production?"}, config=config)

# Human reviews and approves
# Resume execution
result = app.invoke(None, config=config)
```

**Where:** Section 70

### Update State During Interrupt
```python
# Get current state
state = app.get_state(config)
print(f"Pending at: {state.next}")

# Update state with approval
app.update_state(
    config,
    {"approved": True, "approval_notes": "Confirmed by admin"}
)

# Resume
result = app.invoke(None, config=config)
```

**Where:** Section 70

---

## Error Handling

### Try-Except in Nodes
```python
def safe_node(state: State) -> State:
    try:
        result = risky_operation(state["data"])
        return {"result": result, "error": None}
    except ValueError as e:
        return {
            "result": None,
            "error": f"Validation error: {str(e)}"
        }
    except Exception as e:
        return {
            "result": None,
            "error": f"Unexpected error: {str(e)}"
        }
```

**Where:** Section 80

### Validation Loops
```python
def validate(state: State) -> str:
    if state.get("error"):
        return "retry"
    if state.get("attempts", 0) > 3:
        return "give_up"
    if is_valid(state["answer"]):
        return "success"
    return "retry"

graph.add_conditional_edges(
    "answer_node",
    validate,
    {
        "retry": "answer_node",  # Loop back
        "give_up": END,
        "success": "finalize"
    }
)
```

**Where:** Section 40

---

## Testing

### Basic Graph Test
```python
import unittest
from section_20.solution.agent import create_graph

class TestGraph(unittest.TestCase):
    def test_basic_invocation(self):
        app = create_graph()
        result = app.invoke({"question": "Test"})

        self.assertIn("answer", result)
        self.assertIsNotNone(result["answer"])
```

**Where:** tests/

### Test with Persistence
```python
from langgraph.checkpoint.memory import MemorySaver

def test_conversation_memory(self):
    checkpointer = MemorySaver()
    app = create_graph(checkpointer=checkpointer)
    config = {"configurable": {"thread_id": "test-123"}}

    # First message
    result1 = app.invoke({"question": "My name is Alice"}, config=config)

    # Second message - should remember
    result2 = app.invoke({"question": "What's my name?"}, config=config)

    self.assertIn("Alice", result2["answer"])
```

**Where:** tests/

---

## Common Imports

```python
# Core LangGraph
from langgraph.graph import StateGraph, END, START
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver

# LangChain
from langchain_openai import ChatOpenAI
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, SystemMessage
from langchain_core.tools import tool

# Tools
from langchain_community.tools.tavily_search import TavilySearchResults

# Python
from typing import TypedDict, Annotated, Literal
import os
from dotenv import load_dotenv
```

---

## Environment Setup

```bash
# Create .env file (copy from .env.example)
cp .env.example .env

# Edit .env with your keys
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__...
LANGCHAIN_PROJECT=k8s-troubleshooter
```

---

## Debugging

### LangGraph Studio
```bash
# Start Studio
langgraph dev

# Open browser
# http://localhost:8000
```

### LangSmith Traces
```python
# Ensure environment variables are set
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = "ls__..."
os.environ["LANGCHAIN_PROJECT"] = "k8s-troubleshooter"

# Run your graph - traces appear automatically
app.invoke({"question": "..."})

# View at: https://smith.langchain.com
```

### Print State
```python
def debug_node(state: State) -> State:
    print(f"Current state: {state}")
    return state

# Add to graph
graph.add_node("debug", debug_node)
```

---

## Tips

- **Always use TypedDict** for state - enables type checking
- **Use reducers** for lists/accumulators (add_messages, custom reducers)
- **Checkpoint early** - enables debugging, HITL, and resumption
- **Test incrementally** - run tests after each section
- **Use LangSmith** - traces help debug complex flows
- **Thread IDs matter** - one thread per conversation/user
- **Error handling** - wrap external calls in try/except
- **Validate inputs** - check state before processing

---

## Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "Module not found" | Run `pip install -r requirements.txt` |
| "API key not found" | Check `.env` file exists and has correct keys |
| Graph doesn't stop | Check you have `END` or `set_finish_point()` |
| State not updating | Check you're returning dict with keys matching TypedDict |
| Memory not working | Ensure checkpointer is used and thread_id is consistent |
| HITL not pausing | Add node name to `interrupt_before` or `interrupt_after` |

---

**Next Steps:**
- For detailed explanations: [docs/common-patterns.md](common-patterns.md)
- For troubleshooting: [docs/FAQ.md](FAQ.md)
- For git workflow: [docs/git-workflow.md](git-workflow.md)
