# Section 60: Persistence & LangSmith - Checkpointing

## Learning Objectives

- Implement state persistence with checkpointing
- Use `MemorySaver` for in-memory state storage
- Manage multi-session conversations with thread IDs
- Understand checkpoint snapshots and state recovery
- Configure optional LangSmith tracing
- Debug persistent agent behavior

## What You'll Build

**K8s Troubleshooter v0.5** - A persistent agent that:
- Saves state after each graph execution
- Supports multiple concurrent user sessions via thread IDs
- Recovers conversation context across invocations
- Enables conversation continuation from any checkpoint
- Optionally integrates with LangSmith for tracing
- Maintains separate state for different users/sessions

## Prerequisites

- Completed Sections 20, 30, 40, and 50
- Understanding of conversation memory
- API keys configured

## Key New Concepts

### Checkpointing

Checkpointing saves agent state after each step, enabling:
- State recovery after crashes
- Conversation continuation
- Multi-session support
- Time-travel debugging
- Audit trails

```python
from langgraph.checkpoint.memory import MemorySaver

checkpointer = MemorySaver()

app = graph.compile(checkpointer=checkpointer)
```

### Thread-Based Sessions

Each conversation thread has a unique ID:

```python
# Session 1
config1 = {"configurable": {"thread_id": "user-123"}}
result1 = app.invoke(state, config1)

# Session 2 (separate state)
config2 = {"configurable": {"thread_id": "user-456"}}
result2 = app.invoke(state, config2)
```

### State Snapshots

Access saved state at any time:

```python
# Get current state
state_snapshot = app.get_state(config)

# Access saved values
current_state = state_snapshot.values
messages = current_state['messages']
token_count = current_state['token_count']

# Continue from checkpoint
result = app.invoke(current_state, config)
```

### Checkpointer Types

1. **MemorySaver**: In-memory (development, testing)
2. **SqliteSaver**: Persistent on-disk (production)
3. **PostgresSaver**: Distributed persistence (cloud)

We use `MemorySaver` in this section (simple, no setup required).

## Implementation Steps

### Step 1: Import MemorySaver

```python
from langgraph.checkpoint.memory import MemorySaver
```

### Step 2: Create Checkpointer Instance

```python
# Initialize checkpointer for persistence
checkpointer = MemorySaver()
```

This creates an in-memory checkpoint storage.

### Step 3: Compile Graph with Checkpointer

The **only change** from Section 50 is adding `checkpointer` parameter:

```python
def create_graph():
    graph = StateGraph(AgentState)

    # Add all nodes (same as Section 50)
    # Add all edges (same as Section 50)

    # KEY CHANGE: Compile with checkpointer
    return graph.compile(checkpointer=checkpointer)
```

### Step 4: Use Thread IDs in Invocations

Pass `config` with `thread_id` to every invocation:

```python
# Create config for this session
config = {"configurable": {"thread_id": "session-123"}}

# Invoke with config
result = app.invoke(initial_state, config)

# Get saved state
saved_state = app.get_state(config)

# Continue conversation
continued_result = app.invoke(saved_state.values, config)
```

## Graph Flow

```
Same as Section 50, but with checkpointing:

manage_context → route → (search → answer_with_memory) OR (direct)
                           ↓
                        validate → (retry → refine) OR finish

[After each step, state is saved to checkpoint]
```

## Multi-Session Pattern

```python
# Session 1: User A asks about pods
config_a = {"configurable": {"thread_id": "user-a"}}
app.invoke({"question": "What is a pod?", ...}, config_a)

# Session 2: User B asks about services (separate state)
config_b = {"configurable": {"thread_id": "user-b"}}
app.invoke({"question": "What is a service?", ...}, config_b)

# Session 1 continuation: User A follows up
state_a = app.get_state(config_a)
app.invoke({**state_a.values, "question": "How do I scale it?"}, config_a)
```

## Testing

```bash
PYTHONPATH=. .venv/bin/python -m unittest tests.test_section_60 -v
```

All 10 tests should pass.

## Success Criteria

- ✅ Checkpointer initialized with MemorySaver
- ✅ Graph compiles with checkpointer parameter
- ✅ State persists across invocations
- ✅ Multiple threads maintain separate state
- ✅ Conversations can be continued from checkpoints
- ✅ get_state() returns valid snapshots
- ✅ All tests pass

## Common Issues

**Problem:** State not persisting
**Solution:** Ensure you pass `config` with `thread_id` to all `app.invoke()` calls

**Problem:** Sessions interfering with each other
**Solution:** Use unique `thread_id` for each user/session

**Problem:** "No checkpointer" error
**Solution:** Verify `checkpointer=checkpointer` in `graph.compile()`

**Problem:** Can't access previous state
**Solution:** Use `app.get_state(config)` to retrieve saved state

## Optional: LangSmith Integration

LangSmith provides tracing, monitoring, and debugging:

### Setup

1. Create account at https://smith.langchain.com
2. Get API key from settings
3. Add to `.env`:

```bash
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-api-key-here
LANGCHAIN_PROJECT=k8s-troubleshooter
```

4. Run your agent - traces automatically appear in LangSmith dashboard

### Benefits

- Visual graph execution traces
- Token usage tracking
- Latency measurements
- Error debugging
- Conversation replay

**Note:** LangSmith is optional. The agent works without it.

## Debugging with Checkpoints

### 1. Inspect State at Any Point

```python
config = {"configurable": {"thread_id": "debug-session"}}
snapshot = app.get_state(config)

print(f"Current question: {snapshot.values['question']}")
print(f"Messages: {len(snapshot.values['messages'])}")
print(f"Token count: {snapshot.values['token_count']}")
```

### 2. Replay Conversations

```python
# Get state after step 5
snapshot = app.get_state(config)

# Modify and re-run
new_state = snapshot.values.copy()
new_state["question"] = "Different question"
result = app.invoke(new_state, config)
```

### 3. Time Travel

```python
# Get state history
for state in app.get_state_history(config):
    print(f"Step {state.metadata['step']}: {state.values['question']}")
```

## Persistence Comparison

| Checkpointer | Storage | Persistence | Use Case |
|-------------|---------|-------------|----------|
| MemorySaver | RAM | Session only | Development, testing |
| SqliteSaver | File | Permanent | Single-machine production |
| PostgresSaver | Database | Distributed | Cloud, multi-instance |

## What's Next

Section 70 adds:
- Human-in-the-loop interactions
- Approval workflows
- Interactive debugging
- Manual intervention points

## Resources

- [LangGraph Checkpointing](https://langchain-ai.github.io/langgraph/concepts/#checkpointing)
- [MemorySaver Documentation](https://langchain-ai.github.io/langgraph/reference/checkpoints/#memorysaver)
- [LangSmith Tracing](https://docs.smith.langchain.com/)
- [Thread Management](https://langchain-ai.github.io/langgraph/how-tos/persistence/)

## Exercise Challenges

1. **SqliteSaver**: Replace MemorySaver with SqliteSaver for persistent storage
   ```python
   from langgraph.checkpoint.sqlite import SqliteSaver
   checkpointer = SqliteSaver("checkpoints.db")
   ```

2. **State History**: List all previous states for a thread
   ```python
   for state in app.get_state_history(config, limit=10):
       print(state)
   ```

3. **Checkpoint Cleanup**: Implement a function to delete old sessions

4. **State Export**: Save conversation history to JSON for analysis

5. **LangSmith Integration**: Enable tracing and explore the dashboard

---

Good luck building your persistent agent with checkpointing! 🚀
