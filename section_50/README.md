# Section 50: Memory & Streaming - Conversational Troubleshooter

## Learning Objectives

- Use `add_messages` reducer for conversation history
- Implement token counting with tiktoken
- Build context management with automatic summarization
- Create multi-turn conversational agents
- Understand LangGraph memory patterns
- Manage context window limits

## Course Narrative

**Where you are:**
- ✅ **Section 20:** Built the foundation (StateGraph basics)
- ✅ **Section 30:** Added intelligence (tools, routing, LLM)
- ✅ **Section 40:** Added reliability (self-correction, Studio debugging)

**The gap:** Your agent works great for single questions, but real troubleshooting involves conversations:
- "What is a pod?"
- "How do I restart it?" ← *"it"* refers to the pod from the previous question
- "What if it fails again?" ← Agent needs context from the whole conversation

**The breakthrough:** In this section, you'll add:
1. **Conversation memory** - Track history across multiple turns
2. **Context management** - Handle token limits intelligently
3. **Streaming** - Show answers as they're generated (token-by-token)

**Why streaming matters:** Users don't want to wait. Streaming makes your agent feel responsive and professional. This is a critical user experience feature.

**The evolution:**
- **Before:** One question → One answer → Done
- **Now:** Multi-turn conversations with memory and streaming

Your agent is becoming conversational and production-ready.

## 📍 Your Learning Journey

```
✅ Section 10: Setup & Foundation
✅ Section 20: Foundation
✅ Section 30: Routing & Tools
✅ Section 40: Self-Correction
👉 Section 50: Memory & Streaming (You are here!)
⏭️ Section 60: Persistence
⏭️ Section 70: Human-in-the-Loop
⏭️ Section 80: Production Mastery
```

**Progress**: 🟩🟩🟩🟩⬜⬜⬜⬜ (4/8 sections complete)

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

### Building On Previous Sections

This section adds conversation memory and real-time UX. You should understand:

- **State Reducers** (Section 40) - We'll use `add_messages` reducer for conversation history
- **Node functions** (Section 20) - You'll modify nodes to maintain message context
- **State schema** (Section 20) - We'll add a `messages` field with reducer

**New in this section:**
- Conversation memory with message history
- Streaming responses for better UX
- Multi-turn conversation context
- Real-time, progressive output

💡 **Concept progression**: Section 40 taught Reducers for lists. Now we apply that to message history for conversations.

---

# Part 1: Conversation Memory & Context Management

This part covers maintaining conversation history and managing token limits.

---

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

**Run Section 50 Tests:**

```bash
# From project root
python -m unittest tests.test_section_50 -v

# Or with uv
uv run python -m unittest tests.test_section_50 -v
```

**What These Tests Validate:**
- ✅ `add_messages` reducer maintains conversation history
- ✅ Token counting accurately tracks usage
- ✅ Context management prevents overflow
- ✅ Multi-turn conversations maintain context
- ✅ Streaming works with state updates

**Expected**: All 10 tests pass. See `tests/README.md` for debugging help.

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

---

# Part 2: Streaming for Responsive UX

This part covers basic streaming patterns for real-time, responsive user experience.

---

## Streaming Basics ⭐ CRITICAL

**Duration**: 30 minutes
**Importance**: Essential for production user experience

### Why Streaming Matters

**The problem without streaming:**

```python
# User asks question
result = app.invoke({"question": "Explain K8s networking"})
# User waits... 10 seconds...  20 seconds... 30 seconds...
print(result["answer"])  # Finally!
```

**User experience:**
- Looks frozen/broken
- No feedback during processing
- Users don't know if it's working
- Poor perception of performance
- Leads to repeated clicks, abandoned requests

**With streaming:**
- Users see immediate progress
- Tokens appear as they're generated
- Clear feedback at each step ("Searching docs...", "Analyzing results...")
- Perceived as much faster
- Professional, responsive interface

**Modern expectations:** Users expect streaming (ChatGPT, Claude, etc. all stream). Your agent should too!

### Token-by-Token Streaming

Stream LLM responses as tokens are generated, not all at once.

#### Basic Streaming Pattern

```python
from langgraph.types import StreamWriter

# In your node function
def answer_with_search(state: AgentState, writer: StreamWriter) -> dict:
    """Generate answer with streaming"""

    # Build prompt as before
    prompt = f"Answer this K8s question: {state['question']}"

    # Stream the LLM response
    full_answer = ""
    for chunk in llm.stream(prompt):
        if chunk.content:
            # Write chunk to stream
            writer({"answer_chunk": chunk.content})
            # Build full answer
            full_answer += chunk.content

    # Return complete answer for state
    return {"answer": full_answer}
```

#### Invoking with Streaming

```python
# Client side: Receive and display streams
import sys

# Stream mode: Get token-by-token updates
for event in app.stream(
    {"question": "What is a pod?"},
    stream_mode="updates"  # Or "messages" for message-level streaming
):
    # Each event contains updates from nodes
    for node_name, node_output in event.items():
        if "answer_chunk" in node_output:
            # Print without newline, flush immediately
            print(node_output["answer_chunk"], end="", flush=True)

print()  # Final newline
```

### Progress Updates for Multi-Step Operations

Beyond LLM streaming, provide progress for long operations.

#### Pattern: Custom Progress Messages

```python
def search_k8s_docs(state: AgentState, writer: StreamWriter) -> dict:
    """Search with progress updates"""

    # Notify user: Starting search
    writer({"status": "🔍 Searching Kubernetes documentation..."})

    try:
        results = search_tool.invoke(state["search_query"])

        # Notify user: Search complete
        writer({"status": f"✅ Found {len(results)} relevant sources"})

        return {"search_results": results}

    except Exception as e:
        writer({"status": f"⚠️  Search failed: {e}"})
        return {"search_results": []}


def answer_with_search(state: AgentState, writer: StreamWriter) -> dict:
    """Generate answer with progress"""

    # Notify user: Analyzing results
    writer({"status": "🤔 Analyzing documentation and generating answer..."})

    # Stream the answer (as shown above)
    full_answer = ""
    for chunk in llm.stream(prompt):
        if chunk.content:
            writer({"answer_chunk": chunk.content})
            full_answer += chunk.content

    writer({"status": "✅ Answer complete!"})

    return {"answer": full_answer}
```

#### Client: Handle Progress + Streaming

```python
import sys

current_status = ""
answer_buffer = ""

for event in app.stream({"question": "How do I debug CrashLoopBackOff?"}, stream_mode="updates"):
    for node_name, output in event.items():

        # Progress updates
        if "status" in output:
            # Clear previous status, show new one
            status = output["status"]
            print(f"\r{status}", end="", flush=True)
            current_status = status

        # Answer streaming
        if "answer_chunk" in output:
            # First chunk: Clear status, start answer
            if not answer_buffer:
                print(f"\r{' ' * len(current_status)}\r", end="")  # Clear status line
                print("\n💡 Answer:\n", flush=True)

            # Print chunk
            chunk = output["answer_chunk"]
            print(chunk, end="", flush=True)
            answer_buffer += chunk

print()  # Final newline
```

**Output looks like:**
```
🔍 Searching Kubernetes documentation...
✅ Found 3 relevant sources
🤔 Analyzing documentation and generating answer...

💡 Answer:
CrashLoopBackOff occurs when a container in a pod repeatedly crashes...
[streams in real-time]
...you can debug this using these kubectl commands...
```

### Stream Modes

LangGraph supports different streaming modes:

#### 1. `stream_mode="updates"` (Recommended)

Streams node outputs as they complete:

```python
for event in app.stream(state, stream_mode="updates"):
    # event = {"node_name": {"field": "value"}}
    for node_name, output in event.items():
        print(f"Node '{node_name}' output: {output}")
```

**Use for:** Custom progress messages, token streaming

#### 2. `stream_mode="messages"`

Streams LLM message generation:

```python
for event in app.stream(state, stream_mode="messages"):
    # event = (message_chunk, metadata)
    message, metadata = event
    if message.content:
        print(message.content, end="", flush=True)
```

**Use for:** Simple LLM response streaming

#### 3. `stream_mode="values"`

Streams complete state after each node:

```python
for state in app.stream(initial_state, stream_mode="values"):
    print(f"Current state: {state}")
```

**Use for:** Debugging, monitoring full state evolution

#### 4. Multiple modes:

```python
for event in app.stream(state, stream_mode=["messages", "updates"]):
    # Process both message chunks and custom updates
    pass
```

### Best Practices

#### 1. Always Stream LLM Responses in Production

```python
# ❌ Bad: No streaming
response = llm.invoke(prompt)
return {"answer": response.content}

# ✅ Good: Stream tokens
full_answer = ""
for chunk in llm.stream(prompt):
    if chunk.content:
        writer({"answer_chunk": chunk.content})
        full_answer += chunk.content
return {"answer": full_answer}
```

#### 2. Provide Progress for Long Operations

```python
# ❌ Bad: Silent during search
results = search_tool.invoke(query)

# ✅ Good: Show progress
writer({"status": "🔍 Searching..."})
results = search_tool.invoke(query)
writer({"status": f"✅ Found {len(results)} results"})
```

#### 3. Clear Status Before Streaming Content

```python
# Show progress first
writer({"status": "Generating answer..."})

# Clear status before streaming
writer({"status": ""})  # Or use \r to overwrite

# Now stream answer
for chunk in llm.stream(prompt):
    writer({"answer_chunk": chunk.content})
```

#### 4. Handle Errors in Streams

```python
try:
    for chunk in llm.stream(prompt):
        writer({"answer_chunk": chunk.content})
except Exception as e:
    writer({"status": f"⚠️  Error: {e}"})
    writer({"answer_chunk": "\n\n[Error occurred during generation]"})
```

### Hands-On Exercise

**Goal:** Add streaming to your K8s Troubleshooter

**Step 1: Update node functions to accept `writer`**

```python
def answer_with_search(state: AgentState, writer: StreamWriter) -> dict:
    # Add writer parameter
    pass
```

**Step 2: Add progress messages**

```python
writer({"status": "🔍 Searching K8s docs..."})
# ... search ...
writer({"status": "✅ Search complete"})
```

**Step 3: Stream LLM response**

```python
full_answer = ""
for chunk in llm.stream(prompt):
    if chunk.content:
        writer({"answer_chunk": chunk.content})
        full_answer += chunk.content
return {"answer": full_answer}
```

**Step 4: Test with streaming client**

```python
for event in app.stream(
    {"question": "What is a pod?"},
    stream_mode="updates"
):
    for node_name, output in event.items():
        if "status" in output:
            print(f"\r{output['status']}", end="", flush=True)
        if "answer_chunk" in output:
            print(output["answer_chunk"], end="", flush=True)
```

**Step 5: Compare UX**

Run the same question with and without streaming:

```python
# Without streaming (blocking)
import time
start = time.time()
result = app.invoke({"question": "Explain K8s networking"})
print(f"Took {time.time() - start:.2f}s")
print(result["answer"])

# With streaming (responsive)
start = time.time()
for event in app.stream({"question": "Explain K8s networking"}, stream_mode="updates"):
    # User sees progress immediately!
    pass
print(f"Took {time.time() - start:.2f}s (but felt faster!)")
```

### Common Streaming Issues

**Problem: Nothing streams until the end**

**Solution:** Ensure you're calling `writer()` inside loops:

```python
# ❌ Wrong: Writes after loop completes
full = ""
for chunk in llm.stream(prompt):
    full += chunk.content
writer({"answer": full})  # Too late!

# ✅ Correct: Writes each chunk
for chunk in llm.stream(prompt):
    writer({"answer_chunk": chunk.content})  # Real-time!
```

**Problem: Progress messages don't show**

**Solution:** Use `stream_mode="updates"` not `stream_mode="messages"`:

```python
# "messages" mode only shows LLM content
# "updates" mode shows custom writer() calls
for event in app.stream(state, stream_mode="updates"):  # ✅
    pass
```

**Problem: Output is buffered, not real-time**

**Solution:** Use `flush=True` in print:

```python
print(chunk, end="", flush=True)  # ✅ Immediate
print(chunk, end="")  # ❌ Buffered
```

**Problem: Concurrent writes cause garbled output**

**Solution:** LangGraph handles this internally. If you see issues:
- Ensure only one writer per node
- Don't write from multiple threads

### Production Streaming Patterns

For production deployments, you'll need more advanced patterns like:
- FastAPI with Server-Sent Events (SSE)
- WebSocket streaming
- Rich terminal interfaces
- Error recovery strategies
- Performance optimization

**These production patterns are covered in Section 80** where you'll learn advanced debugging and deployment techniques.

For now, focus on mastering the core streaming concepts above. They're sufficient for development and will prepare you for production patterns later.

### Why Streaming Matters

Streaming transforms user experience from **"Is this broken?"** to **"This is working great!"**

**Metrics:**
- Perceived performance: 2-3x faster
- User satisfaction: Significantly higher
- Abandonment rate: Much lower
- Professional appearance: Essential for production

**Modern users expect streaming.** Not providing it makes your agent feel outdated.

### Summary

**Part 1: Memory & Context - What you learned:**
- Conversation memory with `add_messages` reducer
- Token counting with tiktoken
- Context management and summarization
- Multi-turn conversation patterns

**Part 2: Streaming Basics - What you learned:**
- Why streaming is critical for UX
- Token-by-token LLM streaming with `llm.stream()`
- Basic progress updates with `StreamWriter`
- Different stream modes (updates, messages, values)
- Common streaming issues and solutions

**Best practices:**
- Always stream LLM responses for better UX
- Monitor token usage to stay within limits
- Use `flush=True` for real-time output
- Test multi-turn conversations thoroughly

**Your agent is now conversational and responsive! 🚀**

**Next:** Section 60 adds persistence so conversations survive across sessions, and Section 80 covers advanced production streaming patterns.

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
