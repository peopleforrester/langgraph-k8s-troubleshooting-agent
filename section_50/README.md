# Section 50: Memory & Streaming - Conversational Troubleshooter

## Learning Objectives

- Use `add_messages` reducer for conversation history
- Implement token counting with tiktoken
- Build context management with automatic summarization
- Create multi-turn conversational agents
- Understand LangGraph memory patterns
- Manage context window limits

## What You'll Build

**K8s Troubleshooter v0.4** - A conversational agent that:
- Maintains conversation history across multiple turns
- Counts tokens to track context usage
- Automatically summarizes when approaching token limits
- References previous questions and answers
- Preserves context across interactions
- Handles follow-up questions intelligently

## Prerequisites

- Completed Sections 20, 30, and 40
- Understanding of state reducers
- API keys configured

## Key New Concepts

### Conversation Memory with `add_messages`

LangGraph provides a special reducer for managing conversation history:

```python
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]  # Special reducer!
```

The `add_messages` reducer:
- Automatically appends new messages to history
- Handles message deduplication
- Preserves message ordering
- Integrates with LangChain's message types

### Token Counting

Track context usage to avoid exceeding model limits:

```python
import tiktoken

def count_tokens(text: str, model: str = "gpt-4") -> int:
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(str(text)))
```

### Context Management

Automatically summarize when context gets too long:

```python
MAX_TOKENS = 4000

if total_tokens > MAX_TOKENS:
    # Summarize old messages, keep recent ones
    summary = llm.invoke("Summarize: {old_messages}").content
    return {
        "conversation_summary": summary,
        "messages": recent_messages[-5:]
    }
```

## Implementation Steps

### Step 1: Add Memory Fields to State

```python
from langgraph.graph.message import add_messages
import tiktoken

class AgentState(TypedDict):
    # ... existing fields from Section 40 ...
    messages: Annotated[list, add_messages]  # Conversation history
    conversation_summary: str  # Summarized old context
    token_count: int  # Current token usage
```

### Step 2: Implement Token Counting

```python
def count_tokens(text: str, model: str = "gpt-4") -> int:
    """Count tokens in text using tiktoken"""
    try:
        encoding = tiktoken.encoding_for_model(model)
        return len(encoding.encode(str(text)))
    except Exception:
        # Fallback: rough estimate
        return len(str(text).split()) * 2
```

### Step 3: Create Context Management Node

```python
def manage_context(state: AgentState) -> dict:
    """Summarize conversation if context is too long"""
    messages = state.get("messages", [])
    total_tokens = sum(count_tokens(str(m)) for m in messages)

    MAX_TOKENS = 4000

    if total_tokens < MAX_TOKENS:
        return {"token_count": total_tokens}

    # Need to summarize - keep last 5 messages
    old_messages = messages[:-5]
    recent_messages = messages[-5:]

    if old_messages and llm:
        summary_prompt = f"""Summarize this K8s troubleshooting conversation:

{old_messages}

Focus on: Issues discussed, solutions provided, current context."""

        summary = llm.invoke(summary_prompt).content
        return {
            "conversation_summary": summary,
            "messages": recent_messages,
            "token_count": count_tokens(summary) + sum(count_tokens(str(m)) for m in recent_messages)
        }

    return {"token_count": total_tokens}
```

### Step 4: Update Answer Function to Use Memory

```python
def answer_with_memory(state: AgentState) -> dict:
    """Generate answer considering conversation history"""
    # Include summary if it exists
    context_prefix = ""
    if state.get("conversation_summary"):
        context_prefix = f"Previous conversation: {state['conversation_summary']}\n\n"

    # Build search context
    search_context = "\n".join([r['content'] for r in state.get("search_results", [])[:3]])

    # Include recent messages
    recent_messages = state.get("messages", [])[-5:]
    messages_context = "\n".join([f"{m.get('role', 'user')}: {m.get('content', '')}" for m in recent_messages])

    prompt = f"""{context_prefix}You are helping troubleshoot Kubernetes issues.

Recent conversation:
{messages_context}

Documentation found:
{search_context}

Current question: {state['question']}

Provide a helpful answer. Reference previous context if relevant."""

    response = llm.invoke(prompt)
    return {"answer": response.content}
```

### Step 5: Build Graph with Context Management

```python
def create_graph():
    graph = StateGraph(AgentState)

    # Add context management as first step
    graph.add_node("manage_context", manage_context)

    # Add all other nodes from Section 40
    graph.add_node("route", route_question)
    graph.add_node("search", search_k8s_docs)
    graph.add_node("answer_with_memory", answer_with_memory)
    # ... other nodes ...

    # Entry: manage context first
    graph.set_entry_point("manage_context")
    graph.add_edge("manage_context", "route")

    # Rest of graph from Section 40
    # ... routing, validation loop, etc. ...

    return graph.compile()
```

## Graph Flow

```
manage_context → route → (search → answer_with_memory) OR (direct)
                           ↓
                        validate → (retry → refine) OR finish
```

## Multi-Turn Conversation Pattern

```python
# Initialize conversation state
conversation_state = {
    "question": "",
    "answer": "",
    "messages": [],
    "conversation_summary": "",
    "token_count": 0,
    # ... other fields ...
}

# Process multiple questions
questions = [
    "What is a pod?",
    "How do I scale it?"  # References previous context
]

for question in questions:
    conversation_state["question"] = question
    result = app.invoke(conversation_state)

    # Update state for next turn
    conversation_state = result
```

## Testing

```bash
PYTHONPATH=. .venv/bin/python -m unittest tests.test_section_50 -v
```

All 9 tests should pass.

## Success Criteria

- ✅ State uses `add_messages` reducer
- ✅ Token counting works correctly
- ✅ Context management summarizes when needed
- ✅ Agent maintains conversation history
- ✅ Follow-up questions reference previous context
- ✅ All tests pass

## Common Issues

**Problem:** Conversation grows infinitely
**Solution:** Implement context management with MAX_TOKENS threshold

**Problem:** Agent doesn't remember previous questions
**Solution:** Ensure messages are being passed through state correctly with `add_messages` reducer

**Problem:** Token counting errors
**Solution:** Add try/except fallback in `count_tokens` function

**Problem:** Summary loses important context
**Solution:** Adjust how many recent messages to keep (currently last 5)

## Debugging Tips

1. **Track token usage:**
   ```python
   print(f"Tokens: {result.get('token_count', 0)}")
   print(f"Messages: {len(result.get('messages', []))}")
   ```

2. **Monitor summarization:**
   ```python
   if result.get('conversation_summary'):
       print(f"Summary: {result['conversation_summary']}")
   ```

3. **Test with long conversations:**
   Create test cases with many messages to verify summarization triggers

## Advanced: Streaming (Preview)

Section 60 will cover streaming responses for real-time output:

```python
# Preview: streaming syntax (covered in Section 60)
for chunk in app.stream(state):
    print(chunk)
```

## What's Next

Section 60 adds:
- Persistence with checkpointing
- LangSmith tracing and monitoring
- Advanced debugging techniques
- Performance optimization

## Resources

- [LangGraph Memory](https://langchain-ai.github.io/langgraph/concepts/#memory)
- [add_messages Reducer](https://langchain-ai.github.io/langgraph/concepts/#add_messages)
- [tiktoken Documentation](https://github.com/openai/tiktoken)
- [Context Window Management](https://langchain-ai.github.io/langgraph/how-tos/memory/)

## Exercise Challenges

1. **Custom Token Limits**: Modify MAX_TOKENS to 2000 and observe behavior
2. **Dynamic Retention**: Instead of keeping last 5 messages, keep last N where N depends on token count
3. **Selective Summarization**: Summarize only user questions, keep all assistant answers
4. **Memory Export**: Add ability to export full conversation history to JSON

---

Good luck building your conversational agent with memory! 🚀
