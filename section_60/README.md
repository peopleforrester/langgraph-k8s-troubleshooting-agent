# Section 60: Persistence & LangSmith - Checkpointing

## Learning Objectives

- Implement state persistence with checkpointing
- Use `MemorySaver` for in-memory state storage
- Manage multi-session conversations with thread IDs
- Understand checkpoint snapshots and state recovery
- Configure LangSmith tracing for production observability
- Debug persistent agent behavior with traces

## Course Narrative

**Your journey:**
- ✅ **Section 20:** Foundation (StateGraph, visualization - Observability #1)
- ✅ **Section 30:** Intelligence (tools, routing, LLM)
- ✅ **Section 40:** Reliability (self-correction, Studio - Observability #2)
- ✅ **Section 50:** Memory (conversations, streaming)

**The missing piece:** Your agent has memory *within* a session, but what happens when:
- The process restarts?
- You have multiple users?
- You need to debug what happened in production yesterday?

**The breakthrough - Observability #3:** This section adds two critical production features:

1. **Checkpointing** - Persistent state storage
   - Save conversation state after every step
   - Resume conversations across restarts
   - Support multiple concurrent users with thread IDs

2. **LangSmith tracing (REQUIRED)** - Production observability
   - Track every execution in production
   - Analyze performance and costs
   - Debug issues using historical traces
   - Monitor your agent at scale

**The complete observability stack:**
- ✅ **Observability #1 (Section 20):** Visualize graph structure
- ✅ **Observability #2 (Section 40):** Debug with Studio (development)
- **Observability #3 (Section 60 - now):** Trace with LangSmith (production)

**Why this matters:** Studio is great for development, but you can't run Studio in production. LangSmith gives you visibility into every production execution. This is how you debug real user issues.

**From here forward:** All subsequent sections use LangSmith. It's no longer optional—it's how professional agents are built.

## 📍 Your Learning Journey

```
✅ Section 10: Setup & Foundation
✅ Section 20: Foundation
✅ Section 30: Routing & Tools
✅ Section 40: Self-Correction
✅ Section 50: Memory & Streaming
👉 Section 60: Persistence (You are here!)
⏭️ Section 70: Human-in-the-Loop
⏭️ Section 80: Production Mastery
```

**Progress**: 🟩🟩🟩🟩🟩⬜⬜⬜ (5/8 sections complete)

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

### Building On Previous Sections

This section adds persistence and production observability. You should understand:

- **Conversation memory** (Section 50) - Checkpointing persists message history across sessions
- **State Reducers** (Section 40) - Checkpointer saves all state including reducer fields
- **Graph compilation** (Section 20) - We add checkpointer parameter: `compile(checkpointer=...)`

**New in this section:**
- Checkpointing for session persistence
- Thread IDs for multi-user support
- LangSmith for production tracing
- Resuming conversations across restarts

💡 **Why this matters**: Section 50 added memory within a session. Now we persist that memory across sessions and track everything in production.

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

**Run Section 60 Tests:**

```bash
# From project root
python -m unittest tests.test_section_60 -v

# Or with uv
uv run python -m unittest tests.test_section_60 -v
```

**What These Tests Validate:**
- ✅ MemorySaver checkpointer configured correctly
- ✅ State persists across invocations
- ✅ Thread-based sessions work independently
- ✅ Conversation continuation from checkpoints
- ✅ State history retrieval functions
- ✅ LangSmith integration handles gracefully

**Expected**: All 10 tests pass. See `tests/README.md` for debugging help.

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

## LangSmith Observability ⭐ OBSERVABILITY #3 (REQUIRED)

**Duration**: 45 minutes
**Importance**: Critical for production debugging and optimization

### Why Tracing Matters for Complex Systems

You've learned two observability tools so far:
1. **Visualization (Section 20)**: See graph structure
2. **Studio (Section 40)**: Debug in development, watch execution live

**But what about production?**

- "Why did this user's query fail yesterday?"
- "How many LLM calls does a typical session make?"
- "Which node is slowest in my graph?"
- "What exactly was the state when X happened?"
- "Why did routing go this way with user memory included?"

**Without tracing:** Guesswork, print statements, impossible to debug production issues

**With LangSmith tracing:** Every execution is recorded with full context

### What LangSmith Provides

**Observability #3 completes your toolkit:**

- **Historical traces**: See what happened in past executions
- **Full execution context**: Every LLM call, tool invocation, state transition
- **Performance metrics**: Latency, token usage, costs
- **Error debugging**: Exact error with full context
- **Production monitoring**: Track real user interactions

**This is essential for production agents.** You cannot debug production without it.

### Account Setup (Free Tier)

**Step 1: Create LangSmith account**

1. Go to https://smith.langchain.com
2. Sign up with GitHub or email
3. Confirm email
4. You're on free tier automatically (5,000 traces/month)

**Step 2: Get API key**

1. Click your profile (bottom left)
2. Go to "Settings" → "API Keys"
3. Click "Create API Key"
4. Give it a name: "K8s Troubleshooter Dev"
5. Copy the key (starts with `lsv2_`)

**Important:** Save this key! You can't view it again.

**Step 3: Add to `.env`**

Add these lines to your `.env` file:

```bash
# LangSmith Tracing (REQUIRED from Section 60 onwards)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=lsv2_your_api_key_here
LANGCHAIN_PROJECT=k8s-troubleshooter
```

**What these do:**
- `TRACING_V2=true`: Enables automatic tracing
- `API_KEY`: Authenticates your traces
- `PROJECT`: Groups traces into "k8s-troubleshooter" project

**Step 4: Verify installation**

Run your agent once:

```bash
cd section_60/solution
python agent.py
# Ask: "What is a pod?"
```

Then check LangSmith:
1. Go to https://smith.langchain.com
2. Click "Projects" → "k8s-troubleshooter"
3. You should see your trace!

**✅ If you see traces, setup complete!**

### Understanding Traces

#### Run Overview

Each trace shows:
- **Total duration**: How long execution took
- **Total cost**: Tokens used and estimated cost
- **Status**: Success, error, or interrupted
- **Input/output**: Full state before and after
- **Metadata**: Thread ID, user ID, timestamps

#### LLM Calls

Click any LLM call to see:
- **Prompt**: Exact text sent to model
- **Completion**: Full response received
- **Tokens**: Input tokens, output tokens, total
- **Cost**: Estimated cost for this call
- **Latency**: How long the call took
- **Model**: Which model was used (gpt-4o-mini, etc.)

**Use case:** "Why did the LLM generate this answer?"
→ Check the prompt, see what context was included

#### Tool Invocations

Click any tool call (Tavily search, etc.) to see:
- **Input**: What query was sent
- **Output**: What results came back
- **Duration**: How long the search took
- **Status**: Success or failure

**Use case:** "Did the search find relevant docs?"
→ Check search results, verify query was good

#### State Transitions

See how state changed at each node:
- **Before**: State entering the node
- **After**: State leaving the node
- **Delta**: What changed

**Use case:** "When did `is_valid` become True?"
→ Click through nodes, see exact transition point

#### Errors and Retries

Failed executions show:
- **Error type**: Exception class and message
- **Stack trace**: Where it failed
- **State at failure**: What was in state when error occurred
- **Retries**: If retry logic kicked in

**Use case:** "Why did this query fail for this user?"
→ See exact error with full context

### Reading Traces: Practical Examples

#### Example 1: Debug Slow Performance

**Problem:** User complains agent is slow

**Debug with LangSmith:**

1. Find their trace (filter by thread_id or timestamp)
2. Look at "Total duration": 45 seconds
3. Expand nodes to see breakdown:
   - `search`: 30 seconds ⚠️ (Slow!)
   - `answer_with_search`: 12 seconds
   - Others: < 1 second each
4. Click `search` node
5. See: Made 5 API calls to Tavily
6. **Root cause:** Search is doing too many queries

**Solution:** Reduce `max_results` in search tool

#### Example 2: Debug Wrong Routing

**Problem:** Question should search but answers directly

**Debug with LangSmith:**

1. Find trace for problematic question
2. Click `route` node
3. Check input: `question: "How do I debug CrashLoopBackOff?"`
4. Check output: `needs_search: False` ⚠️ (Wrong!)
5. Look at routing logic
6. **Root cause:** "debug" keyword not in routing logic

**Solution:** Update routing keywords

#### Example 3: Understand Token Usage

**Problem:** "How much are conversations costing?"

**Debug with LangSmith:**

1. Go to project dashboard
2. See aggregate metrics:
   - Total traces: 347
   - Total tokens: 1.2M
   - Estimated cost: $1.80
3. Filter by date range
4. Group by user (thread_id)
5. Find high-usage users
6. **Insights:** 80% of tokens from 20% of users

**Action:** Consider rate limiting or caching

#### Example 4: Debug Self-Correction Loop

**Problem:** "Why did validation loop 3 times?"

**Debug with LangSmith:**

1. Find trace with 3 validation attempts
2. Expand `validate` node (first execution)
3. Check LLM prompt: Included search results
4. Check LLM output: `is_valid: False, feedback: "Missing kubectl commands"`
5. Click `refine` node
6. Check how it attempted to add commands
7. Click `validate` node (second execution)
8. Check feedback: "Commands have incorrect syntax"
9. Click `validate` node (third execution)
10. Finally `is_valid: True`

**Root cause:** LLM needed 2 tries to get kubectl syntax right

**Solution:** Improve prompt with kubectl examples

### Hands-On Exercise: Debug Using Traces

**Goal:** Use LangSmith to answer specific debugging questions

**Steps:**

1. **Ensure tracing is enabled**
   ```bash
   # Check .env has LANGCHAIN_TRACING_V2=true
   ```

2. **Run several test queries**
   ```bash
   cd section_60/solution
   python agent.py
   ```

   Ask these questions:
   - "What is a pod?" (simple)
   - "How do I troubleshoot ImagePullBackOff?" (complex, search)
   - "Explain K8s networking in detail" (long answer)

3. **Open LangSmith dashboard**
   - Go to https://smith.langchain.com
   - Navigate to "k8s-troubleshooter" project
   - You should see 3 traces

4. **Answer these questions using traces:**

   **Q1:** How many LLM calls did the simple question ("What is a pod?") make?
   - Find trace
   - Count LLM call nodes
   - Answer: ___

   **Q2:** For the complex question, what search query was generated?
   - Find trace with `search` node
   - Click `search` node
   - Check input
   - Answer: ___

   **Q3:** What was the total token count for the detailed networking question?
   - Find trace
   - Look at run overview
   - Check total tokens
   - Answer: ___

   **Q4:** How long did the search operation take?
   - Find trace with search
   - Click `search` node
   - Check duration
   - Answer: ___ seconds

   **Q5:** What was in the conversation_summary field after context management?
   - Find trace
   - Click `manage_context` node
   - Check output state
   - Answer: ___

5. **Debug a synthetic issue:**

   Modify `route_question` to always set `needs_search=True`

   ```python
   def route_question(state):
       return {"needs_search": True}  # Force search always
   ```

   Run: "What is a pod?" (simple question)

   **Use LangSmith to verify:**
   - Did it search unnecessarily? (Should be yes)
   - What was the search query?
   - How much time did unnecessary search add?

   **Then revert the change**

### Common LangSmith Issues

**Problem: No traces appearing**

**Solution:**
```bash
# Check environment variables are set
env | grep LANGCHAIN

# Expected output:
# LANGCHAIN_TRACING_V2=true
# LANGCHAIN_API_KEY=lsv2_...
# LANGCHAIN_PROJECT=k8s-troubleshooter

# If not set, check .env and restart
```

**Problem: "Invalid API key" error**

**Solution:**
- Go to LangSmith settings
- Generate new API key
- Update `.env` with new key
- Restart agent

**Problem: Traces in wrong project**

**Solution:**
- Check `LANGCHAIN_PROJECT` in `.env`
- Create project in LangSmith if it doesn't exist
- Traces auto-create projects, but explicit is better

**Problem: Can't find specific trace**

**Solution:**
- Use filters: Thread ID, timestamp, status
- Use search: Search by input text
- Sort by: Date (newest first)

### Comparing Observability Tools

**When to use each:**

| Tool | Use When | Strength |
|------|----------|----------|
| **Visualization (Section 20)** | Designing new graphs | See structure |
| **Studio (Section 40)** | Developing/debugging live | Interactive, real-time |
| **LangSmith (Section 60)** | Production debugging, optimization | Historical, analytics |

**Typical workflow:**
1. **Design:** Visualize graph structure
2. **Develop:** Use Studio to debug interactively
3. **Deploy:** Use LangSmith to monitor production

**All three are essential!**

### Production Best Practices

**1. Always enable tracing in production**
```python
# In production config
LANGCHAIN_TRACING_V2=true  # ✅ Always on
```

**2. Use descriptive project names**
```python
# ❌ Bad
LANGCHAIN_PROJECT=test

# ✅ Good
LANGCHAIN_PROJECT=k8s-troubleshooter-prod
```

**3. Add metadata to traces**
```python
config = {
    "configurable": {
        "thread_id": "user-123"
    },
    "metadata": {
        "user_id": "user-123",
        "environment": "production",
        "version": "v0.5"
    }
}

result = app.invoke(state, config)
```

**4. Monitor costs**
- Check LangSmith dashboard weekly
- Set up cost alerts
- Identify expensive queries

**5. Use traces for optimization**
- Find slowest nodes
- Identify unnecessary LLM calls
- Optimize prompts using trace data

### Declaration: All Subsequent Sections Use Tracing

**From Section 60 onwards, LangSmith tracing is REQUIRED.**

Sections 70 and 80 will show you how to use traces for:
- Debugging human-in-the-loop interrupts
- Analyzing interrupt decision points
- Production incident investigation
- Performance optimization

**Keep your LangSmith account active and traces enabled!**

### Why This Matters (Observability #3)

You now have **complete observability**:

1. **Visualization**: See graph structure (design time)
2. **Studio**: Debug interactively (development time)
3. **LangSmith**: Analyze historically (production time)

**This is how production AI agents are built.**

Companies like Uber, LinkedIn, and Klarna use this exact observability stack. You're learning industry-standard practices.

### Summary

**What you learned:**
- Why tracing is essential for production agents
- Set up LangSmith account and API keys
- Enable automatic tracing with environment variables
- Read and interpret LangSmith traces
- Debug performance, routing, and token usage issues
- Use traces for production optimization
- Compare all three observability tools

**Best practice going forward:**
- Keep tracing enabled in all environments
- Check traces when debugging issues
- Use trace data to optimize performance
- Monitor costs via LangSmith dashboard
- Add metadata for better trace organization

**You're now equipped for production AI agent development! 🚀**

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
