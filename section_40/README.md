# Section 40: State Management - Self-Correcting Troubleshooter

## Learning Objectives

- Use state reducers with `Annotated[list, add]`
- Implement iterative loops and cycles in graphs
- Create self-validation logic
- Understand retry logic with max attempts
- Debug graphs with cycles using LangGraph Studio

## Course Narrative

**Your journey so far:**
- ✅ **Section 20:** Built a basic agent (linear flow)
- ✅ **Section 30:** Added tools and routing (branching flow)

**The challenge:** Your agent works, but how do you debug it when something goes wrong? When you add loops (validation, retries), visualizing execution becomes critical.

**The breakthrough - Observability #2:** LangGraph Studio lets you:
- See your graph execute in real-time
- Inspect state at every node
- Step through execution interactively
- Understand exactly what your agent is doing

**What you're adding:**
1. **Self-correction loops** - Your agent validates its own answers and retries if needed
2. **State reducers** - Track attempts and history across loop iterations
3. **Studio debugging** - Master the tool you'll use for every future project

**Why Studio matters:** Section 20 showed you the graph structure (Observability #1). Studio shows you the graph *running* (Observability #2). This is where debugging becomes visual and intuitive.

**The observability progression:**
- ✅ **Section 20:** Visualize static graph structure
- **Section 40 (now):** Debug with interactive Studio
- **Section 60:** Production tracing with LangSmith

This is your debugging superpower.

## 📍 Your Learning Journey

```
✅ Section 10: Setup & Foundation
✅ Section 20: Foundation
✅ Section 30: Routing & Tools
👉 Section 40: Self-Correction (You are here!)
⏭️ Section 50: Memory & Streaming
⏭️ Section 60: Persistence
⏭️ Section 70: Human-in-the-Loop
⏭️ Section 80: Production Mastery
```

**Progress**: 🟩🟩🟩⬜⬜⬜⬜⬜ (3/8 sections complete)

## What You'll Build

**K8s Troubleshooter v0.3** - A self-correcting agent that:
- Validates its own answers for quality
- Refines poor answers iteratively
- Uses state reducers to track validation attempts
- Implements max retry logic (3 attempts)
- Creates loops in the graph for iterative improvement

## Prerequisites

- Completed Sections 20 and 30
- Understanding of conditional edges
- API keys configured

### Building On Previous Sections

This section introduces advanced state management patterns. You should understand:

- **State schema and updates** (Section 20) - We'll use Reducers for advanced updates
- **Conditional routing** (Section 30) - We'll create validation loops with cycles
- **Node functions** (Section 20) - You'll write validation and refinement nodes

**New in this section:**
- State Reducers (for lists, counters, complex updates)
- Iterative loops and cycles (validation → refine → validate)
- LangGraph Studio for interactive debugging

💡 **Quick review**: Section 20 covered basic state, Section 30 added routing. Now we add self-correction loops.

## Key New Concepts

### State Reducers

Reducers control how state fields are updated when multiple nodes return the same field:

```python
from typing import Annotated
from operator import add

class AgentState(TypedDict):
    validation_attempts: Annotated[list, add]  # Appends to list
```

Without reducer: New value replaces old
With `add` reducer: New value appends to list

### Cycles in Graphs

Graphs can have loops for iterative processes:

```python
graph.add_edge("refine", "validate")  # Creates cycle!
```

Must have an exit condition to avoid infinite loops.

## Implementation Steps

### Step 1: Add Validation Fields

```python
class AgentState(TypedDict):
    # ... existing fields ...
    validation_attempts: Annotated[list, add]
    is_valid: bool
    validation_feedback: str
```

### Step 2: Create Validation Node

```python
def validate_answer(state: AgentState) -> dict:
    prompt = f"""Evaluate this K8s answer:
Question: {state['question']}
Answer: {state['answer']}

Is it accurate, specific, and includes kubectl commands?
Respond: VALID: [reason] or INVALID: [what's missing]"""

    response = llm.invoke(prompt)
    is_valid = response.content.startswith("VALID")

    return {
        "is_valid": is_valid,
        "validation_feedback": response.content,
        "validation_attempts": [{"attempt": len(state["validation_attempts"]) + 1}]
    }
```

### Step 3: Create Refinement Node

```python
def refine_answer(state: AgentState) -> dict:
    prompt = f"""Improve this answer:
Question: {state['question']}
Current: {state['answer']}
Feedback: {state['validation_feedback']}"""

    response = llm.invoke(prompt)
    return {"answer": response.content}
```

### Step 4: Add Retry Logic

```python
def should_retry(state: AgentState) -> Literal["retry", "finish"]:
    max_attempts = 3
    attempts = len(state["validation_attempts"])

    if state["is_valid"] or attempts >= max_attempts:
        return "finish"
    return "retry"
```

### Step 5: Build Graph with Loop

```python
# After answer nodes, validate
graph.add_edge("answer_with_search", "validate")
graph.add_edge("answer_direct", "validate")

# Conditional loop
graph.add_conditional_edges(
    "validate",
    should_retry,
    {"retry": "refine", "finish": END}
)

# Create loop
graph.add_edge("refine", "validate")
```

## Graph Flow

```
route → (search → answer) OR (direct) → validate
                                           ↓
                                    is_valid? ─No, <3 attempts─→ refine
                                           ↓                        ↓
                                          Yes                       ↓
                                           ↓←──────────────────────┘
                                          END
```

## Testing

**Run Section 40 Tests:**

```bash
# From project root
python -m unittest tests.test_section_40 -v

# Or with uv
uv run python -m unittest tests.test_section_40 -v
```

**What These Tests Validate:**
- ✅ State reducers correctly append validation attempts
- ✅ Validation logic identifies good vs poor answers
- ✅ Refinement loop improves answers
- ✅ Max retry limit prevents infinite loops
- ✅ Graph compiles with cycles
- ✅ Should_retry routing works correctly

**Expected**: All 11 tests pass. See `tests/README.md` for debugging help.

## Success Criteria

- ✅ State uses reducers for validation_attempts
- ✅ Validates answer quality
- ✅ Refines poor answers
- ✅ Max 3 validation attempts
- ✅ Loop works correctly
- ✅ All tests pass

## Common Issues

**Problem:** Infinite loop
**Solution:** Ensure `should_retry` has proper exit conditions

**Problem:** Reducer not working
**Solution:** Use `Annotated[list, add]` not just `list`

**Problem:** Tests timeout
**Solution:** Mock LLM in tests to avoid API calls

## Inspecting State with LangGraph Studio ⭐ OBSERVABILITY #2

**Duration**: 30 minutes
**Importance**: Critical for debugging complex graphs

### Why LangGraph Studio?

In Section 20, you learned to **visualize** graph structure (Observability #1).

Now you need to **watch execution** in real-time and **inspect state** as it changes (Observability #2).

**The problem:** With validation loops, you have questions like:
- "Why did it loop 3 times instead of 2?"
- "What changed in state at each iteration?"
- "When did `is_valid` become True?"
- "Why didn't the loop terminate earlier?"

**Print statements aren't enough** for complex graphs with cycles.

**LangGraph Studio** solves this by providing:
- Visual execution highlighting (see which node is running)
- Real-time state inspection (see state at each step)
- Step-through debugging (pause between nodes)
- Reducer behavior visualization (how state updates accumulate)

### Installation

```bash
# Install LangGraph CLI (includes Studio)
pip install "langgraph-cli[inmem]"

# Verify installation
langgraph --version
```

**Note:** Studio runs in your browser, so you don't need a separate app.

### Running Studio

**Step 1: Create langgraph.json config**

In your project root, create `langgraph.json`:

```json
{
  "dependencies": ["."],
  "graphs": {
    "k8s_agent": "./section_40/solution/agent.py:create_graph"
  },
  "env": ".env"
}
```

This tells Studio:
- Look for dependencies in current directory
- Find the graph at `section_40/solution/agent.py` function `create_graph`
- Load environment variables from `.env`

**Step 2: Start Studio**

```bash
# From project root
langgraph dev

# Expected output:
# Ready!
# - API: http://localhost:2024
# - Studio UI: http://localhost:2024/studio
# - Docs: http://localhost:2024/docs
```

**Step 3: Open Studio in browser**

Navigate to: `http://localhost:2024/studio`

### Using Studio to Debug Your Agent

#### 1. Visual Graph with Execution Highlighting

When you open Studio, you'll see:
- Your graph visualized (nodes and edges)
- As you run queries, nodes **highlight** when executing
- See the execution path light up in real-time

**Try this:**
1. In Studio, enter: "What is a pod?"
2. Watch as:
   - `route` node highlights
   - `answer_direct` node highlights
   - `validate` node highlights
   - If not valid, `refine` → `validate` loop lights up

**This answers: "Which path did my query take?"**

#### 2. State Inspector

Click on any node during/after execution to see:
- **Input state**: What the node received
- **Output state**: What the node returned
- **Full state**: Complete state after this node

**Try this:**
1. Run a query that requires validation
2. Click on the `validate` node
3. Inspect:
   - `validation_attempts`: List grows with each attempt
   - `is_valid`: Changes from False to True
   - `validation_feedback`: See LLM's feedback

**This answers: "What was the state at this exact point?"**

#### 3. Step-Through Execution

Instead of watching the whole execution:
1. Start a new thread
2. Click "Step" button to execute one node at a time
3. Inspect state after each step
4. Understand exactly how state evolves

**Try this:**
1. Enter a question
2. Click "Step" (not "Run")
3. After `route` node: Check `needs_search` value
4. Step again
5. After `validate` node: Check `is_valid` value
6. Keep stepping through validation loop

**This answers: "Why did execution go this way?"**

#### 4. Understanding Reducer Behavior Visually

This is where Studio really shines with Section 40's reducers!

**Your state has:**
```python
validation_attempts: Annotated[list, add]  # Reducer!
```

**Without Studio:** Hard to track how this list grows

**With Studio:**
1. Step through validation loop
2. After each `validate` node, inspect `validation_attempts`
3. See it grow: `[]` → `[{attempt: 1}]` → `[{attempt: 1}, {attempt: 2}]`

**This answers: "How does the reducer accumulate values?"**

#### 5. Debugging the Validation Loop

Let's debug a specific scenario: **Why did it loop 3 times?**

**Scenario:** You expect 1 validation attempt, but it takes 3.

**Debug with Studio:**

1. **Start trace:**
   - Enter problematic question
   - Click "Run"

2. **Check first validation:**
   - Click `validate` node (first execution)
   - Inspect output: `is_valid: False`
   - Read `validation_feedback`: "Missing kubectl commands"
   - **Aha!** Answer didn't include commands

3. **Check first refinement:**
   - Click `refine` node
   - See how it attempted to add kubectl commands
   - Check output answer

4. **Check second validation:**
   - Click `validate` node (second execution)
   - Still `is_valid: False`
   - Read feedback: "Commands are incorrect syntax"
   - **Aha!** It added commands but they're wrong

5. **Check third validation:**
   - Finally `is_valid: True`
   - **Root cause identified:** LLM needed 2 refinements to get syntax right

**This answers: "What exactly was wrong at each iteration?"**

#### 6. Monitoring State Evolution

Studio shows state evolution across the entire execution:

1. Click "State History" tab
2. See state at every node execution
3. Compare state between nodes
4. Identify when critical fields changed

**Use cases:**
- "When did `search_results` get populated?"
- "How many times was `needs_search` checked?"
- "What was `validation_attempts` length when loop terminated?"

### Hands-On Exercise: Debug Your Validation Loop

**Goal:** Understand why your self-correction loop behaves the way it does

**Steps:**

1. **Start Studio:**
   ```bash
   langgraph dev
   ```

2. **Run a complex query:**
   - "How do I troubleshoot CrashLoopBackOff in Kubernetes?"
   - This should trigger search + validation loop

3. **Answer these questions using Studio:**
   - How many validation attempts occurred?
   - Why did the first validation fail?
   - What changed between first and second answer?
   - At what iteration did `is_valid` become True?
   - What was the final `validation_feedback`?

4. **Try different queries:**
   - Simple: "What is a pod?" (should validate quickly)
   - Complex: "Explain K8s security best practices" (may need refinement)
   - Specific: "Show kubectl command to check pod logs" (validation focused)

5. **Experiment with state:**
   - Modify `max_attempts` in code from 3 to 2
   - Watch Studio show loop terminate earlier
   - See `validation_attempts` list length cap at 2

### Common Studio Issues

**Problem: "langgraph: command not found"**

**Solution:**
```bash
# Ensure langgraph-cli is installed
pip install "langgraph-cli[inmem]"

# Check installation
which langgraph
pip show langgraph-cli
```

**Problem: "Graph not found at path"**

**Solution:** Check `langgraph.json`:
- Path should be relative to project root
- Format: `"./section_40/solution/agent.py:create_graph"`
- Function must be exported (not inside `if __name__`)

**Problem: Studio shows empty graph**

**Solution:**
- Ensure `create_graph()` returns compiled graph
- Check that `.env` has required API keys
- Look at terminal for error messages

**Problem: Can't see state changes**

**Solution:**
- Click on individual nodes to see their state
- Use "Step" mode instead of "Run" for detailed view
- Check "State History" tab for full evolution

### Studio vs. Print Statements

**Print statements:**
```python
def validate_answer(state):
    print(f"Validating... attempts so far: {len(state['validation_attempts'])}")
    # ... validation logic
    print(f"Result: is_valid={is_valid}")
```

**Problems:**
- Output gets messy with multiple nodes
- Hard to see state at specific points
- Can't pause execution
- No visual representation
- Clutters code

**Studio:**
- Clean visual interface
- Inspect any node at any time
- Pause and step through
- See graph structure and execution path
- No code changes needed

**Use Studio for development. Use logging for production.**

### Best Practices

**During development:**
1. ✅ Always run Studio when building new graphs
2. ✅ Step through first execution to understand flow
3. ✅ Inspect state at every node initially
4. ✅ Use Studio to verify reducer behavior
5. ✅ Debug loops and cycles with Studio first

**Common workflow:**
1. Write graph code
2. Start Studio (`langgraph dev`)
3. Run test query
4. Step through execution
5. Fix issues in code
6. Studio auto-reloads (hot reload!)
7. Test again

### Why This Matters (Observability #2)

You now have **two observability tools**:

1. **Visualization (Section 20)**: See graph **structure**
   - Use when: Building new graphs, verifying design

2. **Studio (Section 40)**: See graph **execution**
   - Use when: Debugging behavior, understanding state changes

**Coming in Section 60:**

3. **LangSmith (Section 60)**: See **historical** traces
   - Use when: Analyzing production issues, optimizing performance

**Each tool serves a different purpose. Master all three!**

### Exercise Challenge

**Goal:** Find a bug using only Studio (no code reading)

**Setup:**
Imagine your validation loop always runs exactly 3 times, even for perfect answers.

**Task:**
1. Run a simple query: "What is a pod?"
2. Use Studio to identify:
   - Does the answer need refinement?
   - Why does validation fail initially?
   - What's wrong with the `should_retry` logic?

**Hint:** Inspect the `should_retry` conditional edge and its inputs

**Solution approach:**
1. Check `validation_attempts` list length
2. Check `is_valid` value
3. Identify: Loop continues even when `is_valid=True`
4. Root cause: `should_retry` logic bug (checks length before checking validity)

**This builds debugging skills essential for complex agents!**

### Summary

**What you learned:**
- Install and run LangGraph Studio
- Navigate Studio's visual interface
- Inspect state at any node
- Step through execution one node at a time
- Debug validation loops and cycles
- Understand reducer behavior visually
- Compare Studio vs. print debugging

**Best practice going forward:**
- Use Studio during all development
- Step through new graphs to understand flow
- Inspect state when behavior is unexpected
- Leverage hot reload for fast iteration
- Build mental model of state evolution

**You're now equipped to debug complex stateful agents! 🚀**

## What's Next

Section 50 adds:
- Conversation memory with `add_messages`
- Token counting and summarization
- Streaming responses

## Resources

- [State Reducers](https://langchain-ai.github.io/langgraph/concepts/#reducers)
- [Cycles in LangGraph](https://langchain-ai.github.io/langgraph/concepts/#cycles)

---

Good luck building your self-correcting agent! 🚀
