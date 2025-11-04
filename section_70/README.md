# Section 70: Human-in-the-Loop - Interactive Troubleshooter

## Learning Objectives

- Implement interrupts in LangGraph workflows
- Create approval workflows with human intervention
- Use `interrupt_before` and `interrupt_after` parameters
- Manually inspect and update state during execution
- Resume execution after human approval
- Build interactive debugging workflows
- Handle rejection and modification scenarios

## Course Narrative

**What you've built:**
- ✅ **Sections 20-30:** Foundation with tools and routing
- ✅ **Section 40:** Self-correction with loops (Studio debugging)
- ✅ **Section 50:** Conversations with memory and streaming
- ✅ **Section 60:** Persistence and production observability (LangSmith)

**The reality check:** Your agent is sophisticated, but it's fully autonomous. It searches, generates answers, and executes without human oversight. What if:
- It's about to perform a dangerous operation?
- You want to review its plan before it acts?
- You need to correct its course mid-execution?

**The solution - Human-in-the-Loop (HITL):**

This section adds **human oversight** with interrupts:
- Pause execution at critical decision points
- Inspect state before proceeding
- Approve, reject, or modify the agent's plan
- Resume execution with human input

**Key use cases:**
- **Safety:** Require approval for dangerous operations ("delete pods")
- **Debugging:** Pause at any node to inspect state
- **Quality:** Review answers before sending to users
- **Control:** Let humans correct agent mistakes mid-execution

**With observability:** Since Section 60 enabled LangSmith tracing, you can now:
- See interrupts in traces
- Analyze approval patterns
- Debug HITL workflows in production
- Track human response times

**The pattern:**
1. Agent runs until interrupt
2. Human reviews state
3. Human approves/modifies
4. Agent continues with human input

Your agent is now supervised, safe, and interactive.

## 📍 Your Learning Journey

```
✅ Section 10: Setup & Foundation
✅ Section 20: Foundation
✅ Section 30: Routing & Tools
✅ Section 40: Self-Correction
✅ Section 50: Memory & Streaming
✅ Section 60: Persistence
👉 Section 70: Human-in-the-Loop (You are here!)
⏭️ Section 80: Production Mastery
```

**Progress**: 🟩🟩🟩🟩🟩🟩⬜⬜ (6/8 sections complete)

## What You'll Build

**K8s Troubleshooter v0.6** - An interactive agent that:
- Pauses execution before expensive operations
- Requires human approval for sensitive actions
- Allows state inspection during interrupts
- Supports manual state modifications
- Resumes execution after human input
- Handles both approval and rejection workflows
- Enables interactive debugging

## Prerequisites

- Completed Sections 20, 30, 40, 50, and 60
- Understanding of checkpointing and persistence
- API keys configured

### Building On Previous Sections

This section adds human oversight to automated workflows. You should understand:

- **Checkpointing** (Section 60) - HITL requires checkpointing to pause and resume execution
- **Thread IDs** (Section 60) - Each user approval session needs its own thread
- **Graph execution flow** (Section 20) - We'll add interrupt points before sensitive operations

**New in this section:**
- Human-in-the-Loop (HITL) patterns
- Interrupts for pausing execution
- State inspection and modification
- Approval workflows for high-stakes actions

💡 **Critical connection**: Checkpointing (Section 60) enables HITL. Without persistence, we couldn't pause and resume execution.

## Key New Concepts

### Human-in-the-Loop (HITL)

HITL allows humans to:
- Approve/reject agent actions
- Inspect intermediate state
- Modify state manually
- Provide additional context
- Override agent decisions

### Interrupts

Interrupts pause graph execution at specific nodes:

```python
# Interrupt BEFORE a node executes
app = graph.compile(
    checkpointer=checkpointer,
    interrupt_before=["search", "refine"]
)

# Interrupt AFTER a node executes
app = graph.compile(
    checkpointer=checkpointer,
    interrupt_after=["answer"]
)
```

### Workflow Patterns

**1. Approval Pattern:**
```python
# Invoke - graph pauses at interrupt
result = app.invoke(state, config)

# Inspect state
snapshot = app.get_state(config)
print(f"Pending: {snapshot.next}")

# Approve - resume execution
result = app.invoke(None, config)
```

**2. Rejection Pattern:**
```python
# Invoke - graph pauses
result = app.invoke(state, config)

# Get state
snapshot = app.get_state(config)

# Modify state
modified_state = snapshot.values.copy()
modified_state["question"] = "Corrected question"

# Update state
app.update_state(config, modified_state)

# Resume with modified state
result = app.invoke(None, config)
```

**3. Inspection Pattern:**
```python
# Get state at any time
snapshot = app.get_state(config)

print(f"Current question: {snapshot.values['question']}")
print(f"Pending nodes: {snapshot.next}")
print(f"Step: {snapshot.metadata['step']}")
```

## Implementation Steps

### Step 1: Add Approval Field to State

```python
class AgentState(TypedDict):
    # ... existing fields from Section 60 ...
    requires_approval: bool  # NEW: Track if approval is needed
```

### Step 2: Create Approval Check Node

```python
def check_approval(state: AgentState) -> dict:
    """Determine if human approval is required"""
    question = state["question"].lower()

    # Require approval for dangerous/complex operations
    dangerous_keywords = ["delete", "remove", "destroy", "terminate"]
    complex_keywords = ["troubleshoot", "debug", "investigate"]

    needs_approval = (
        any(keyword in question for keyword in dangerous_keywords) or
        (state.get("needs_search", False) and
         any(keyword in question for keyword in complex_keywords))
    )

    return {"requires_approval": needs_approval}
```

### Step 3: Update Graph Structure

```python
def create_graph():
    graph = StateGraph(AgentState)

    # Add all nodes from Section 60
    # ...

    # Add new check_approval node
    graph.add_node("check_approval", check_approval)

    # Update flow: route → check_approval → (search | direct)
    graph.add_edge("route", "check_approval")

    graph.add_conditional_edges(
        "check_approval",  # Changed from "route"
        route_decision,
        {"search": "search", "direct": "answer_direct"}
    )

    # ... rest of graph ...
```

### Step 4: Compile with Interrupts

The **key change** is adding `interrupt_before` parameter:

```python
return graph.compile(
    checkpointer=checkpointer,
    interrupt_before=["search"]  # Pause before search
)
```

## Graph Flow

```
manage_context → route → check_approval → (search | direct)
                                              ⏸️ INTERRUPT
                                              ↓
                                         [HUMAN APPROVAL]
                                              ↓
                                           answer → validate → (retry | finish)
```

## Usage Patterns

### Basic Approval Workflow

```python
app = create_graph()
config = {"configurable": {"thread_id": "user-123"}}

# Step 1: Invoke
result1 = app.invoke(initial_state, config)

# Step 2: Check if interrupted
state = app.get_state(config)
if len(state.next) > 0:
    print(f"Interrupted before: {state.next}")
    print(f"Question: {state.values['question']}")

    # Step 3: Human approves
    print("✅ Approved - resuming...")
    result2 = app.invoke(None, config)
else:
    print("✅ Completed without interruption")
```

### Modification Workflow

```python
# Invoke - interrupts before search
result1 = app.invoke(state, config)

# Get state
snapshot = app.get_state(config)

# Modify question
modified = snapshot.values.copy()
modified["question"] = "Better question"

# Update state
app.update_state(config, modified)

# Resume with modifications
result2 = app.invoke(None, config)
```

### Rejection Workflow

```python
# Invoke
result1 = app.invoke(state, config)

# Get state
snapshot = app.get_state(config)

# Reject - set needs_search to False
modified = snapshot.values.copy()
modified["needs_search"] = False
modified["answer"] = "I cannot help with that"

# Update and skip search
app.update_state(config, modified, as_node="answer_direct")

# Resume
result2 = app.invoke(None, config)
```

## Testing

**Run Section 70 Tests:**

```bash
# From project root
python -m unittest tests.test_section_70 -v

# Or with uv
uv run python -m unittest tests.test_section_70 -v
```

**What These Tests Validate:**
- ✅ State includes requires_approval field
- ✅ Graph compiles with interrupt_before parameter
- ✅ Interrupts pause execution correctly
- ✅ State can be inspected during interrupts
- ✅ State updates persist through interrupts
- ✅ Execution resumes properly after approval
- ✅ Rejection workflows handle correctly

**Expected**: All 10 tests pass. See `tests/README.md` for debugging help.

## Success Criteria

- ✅ AgentState has requires_approval field
- ✅ check_approval node determines approval needs
- ✅ Graph compiles with interrupt_before parameter
- ✅ Execution pauses at interrupt points
- ✅ State can be inspected during interrupts
- ✅ State can be manually updated
- ✅ Execution resumes after approval
- ✅ All tests pass

## Common Issues

**Problem:** Graph doesn't interrupt
**Solution:** Ensure `interrupt_before` includes correct node names and checkpointer is configured

**Problem:** Cannot resume after interrupt
**Solution:** Pass `None` as first argument to `app.invoke(None, config)`

**Problem:** State updates not persisting
**Solution:** Use `app.update_state(config, new_state)` not direct modification

**Problem:** Interrupt happens at wrong node
**Solution:** Check node names in `interrupt_before` list match actual node names

## Advanced Patterns

### Multiple Interrupt Points

```python
app = graph.compile(
    checkpointer=checkpointer,
    interrupt_before=["search", "refine", "answer_with_memory"]
)
```

### Conditional Interrupts

```python
def check_approval(state: AgentState) -> dict:
    # Only interrupt for specific users or questions
    if state.get("user_role") == "admin":
        return {"requires_approval": False}

    # Complex logic for approval
    needs_approval = complex_check(state)
    return {"requires_approval": needs_approval}
```

### Interrupt After Execution

```python
# Useful for reviewing outputs before continuing
app = graph.compile(
    checkpointer=checkpointer,
    interrupt_after=["answer_with_memory"]
)
```

### State Branching

```python
# Save current state
snapshot = app.get_state(config)

# Try option A
option_a = snapshot.values.copy()
option_a["answer"] = "Option A answer"
app.update_state(config, option_a)
result_a = app.invoke(None, config)

# Restore and try option B
app.update_state(config, snapshot.values)
option_b = snapshot.values.copy()
option_b["answer"] = "Option B answer"
app.update_state(config, option_b)
result_b = app.invoke(None, config)
```

## Debugging with Interrupts

### 1. Inspect State at Any Point

```python
# Add interrupt_before for node you want to debug
app = graph.compile(
    checkpointer=checkpointer,
    interrupt_before=["problematic_node"]
)

# Run and inspect
result = app.invoke(state, config)
snapshot = app.get_state(config)
print(f"State before problematic_node: {snapshot.values}")
```

### 2. Test Different Inputs

```python
# Interrupt, modify, and test
result = app.invoke(state, config)
snapshot = app.get_state(config)

# Try different inputs
for test_input in test_cases:
    modified = snapshot.values.copy()
    modified["question"] = test_input
    app.update_state(config, modified)
    result = app.invoke(None, config)
    print(f"Input: {test_input}, Result: {result['answer']}")
```

### 3. Step-Through Execution

```python
# Interrupt before every node
app = graph.compile(
    checkpointer=checkpointer,
    interrupt_before=["node1", "node2", "node3", ...]
)

# Step through one at a time
result = app.invoke(initial_state, config)
while True:
    snapshot = app.get_state(config)
    if len(snapshot.next) == 0:
        break
    print(f"At node: {snapshot.next}")
    input("Press Enter to continue...")
    result = app.invoke(None, config)
```

## Debugging HITL with LangSmith Traces

**Now that tracing is enabled (from Section 60)**, you can use LangSmith to debug human-in-the-loop behavior.

### Why Trace HITL Operations

Human-in-the-loop adds complexity:
- "Why did it interrupt here?"
- "What was the state when approval was requested?"
- "How long did the human take to respond?"
- "Did the approval change the execution path?"

**LangSmith traces show you exactly what happened.**

### Viewing Interrupts in Traces

**Step 1: Run query that triggers interrupt**

```bash
cd section_70/solution
python agent.py
# Ask: "Delete all pods in production namespace"  # Triggers approval
```

**Step 2: Open LangSmith**

Go to https://smith.langchain.com → k8s-troubleshooter project

**Step 3: Find the trace**

Look for most recent trace with "interrupted" status

**Step 4: Analyze interrupt behavior**

Click through the trace to see:

1. **Before interrupt:**
   - Click `check_approval` node
   - See output: `requires_approval: True`
   - State shows dangerous keyword detected

2. **At interrupt point:**
   - Trace shows status: "Interrupted"
   - `next` field shows: `["search"]` (pending node)
   - Full state at interrupt is visible

3. **After resume:**
   - Find continuation trace (same thread_id)
   - See how state was modified (if any)
   - See execution completed from interrupt point

### Practical Debugging Scenarios

#### Scenario 1: "Why didn't it interrupt?"

**Problem:** Expected approval but query executed immediately

**Debug with LangSmith:**

1. Find trace for the query
2. Click `check_approval` node
3. Check output: `requires_approval: False`
4. **Root cause:** Keywords not matching

**Example trace inspection:**
```
check_approval node:
  Input: {"question": "Remove old pods"}
  Output: {"requires_approval": False}  # ⚠️ Should be True!

Root cause: "remove" not in dangerous_keywords list
Solution: Add "remove" to dangerous_keywords
```

#### Scenario 2: "What state was saved at interrupt?"

**Problem:** After approval, execution failed - what was the state?

**Debug with LangSmith:**

1. Find interrupted trace
2. Check state at interrupt point
3. See exactly what was saved:
   - `requires_approval: True`
   - `question: "..."`
   - `search_query: "..."`
   - All conversation history

**Use case:** Verify state is correct before resume

#### Scenario 3: "How long did approval take?"

**Problem:** Track human response times

**Debug with LangSmith:**

1. Find interrupted trace
2. Note timestamp of interrupt
3. Find resume trace (same thread_id)
4. Calculate time difference

**Insights:**
- Average approval time: 30 seconds
- Longest wait: 5 minutes
- Consider timeout after 2 minutes

#### Scenario 4: "Did state modification work?"

**Problem:** Modified state before resume, verify it worked

**Debug with LangSmith:**

1. Find interrupted trace
2. Check state: `search_query: "Kubernetes delete pods"`
3. Modify state: Change to `"Kubernetes safe pod removal"`
4. Find resume trace
5. Verify: `search_query: "Kubernetes safe pod removal"` ✅

### Comparing Interrupted vs. Non-Interrupted Traces

**Non-interrupted trace:**
```
route → check_approval → answer_direct → validate → END
(no pauses)
```

**Interrupted trace:**
```
route → check_approval → [INTERRUPT]
(pause for human)
[RESUME] → search → answer → validate → END
```

**In LangSmith:**
- Interrupted traces show "interrupted" status
- Resume shows as separate trace with same thread_id
- Can correlate the two traces
- See total time including human delay

### Best Practices for HITL Tracing

**1. Add metadata for approval tracking**

```python
config = {
    "configurable": {"thread_id": "user-123"},
    "metadata": {
        "requires_approval": state.get("requires_approval"),
        "approval_reason": "dangerous operation",
        "user_role": "admin"
    }
}
```

**2. Track approval decisions in state**

```python
class AgentState(TypedDict):
    # ...
    approval_history: Annotated[list, add]  # Track all approvals

def check_approval(state):
    needs_approval = # ... check logic
    if needs_approval:
        return {
            "requires_approval": True,
            "approval_history": [{
                "timestamp": time.time(),
                "reason": "dangerous keywords detected",
                "question": state["question"]
            }]
        }
```

Then in traces, see full approval history!

**3. Use trace filtering**

In LangSmith dashboard:
- Filter by: `metadata.requires_approval = true`
- See all queries that needed approval
- Analyze patterns: What triggers approval most?

**4. Monitor approval rates**

Track metrics:
- % of queries requiring approval
- Average approval time
- Most common approval reasons

### Exercise: Debug Your HITL Flow

**Goal:** Use LangSmith to verify HITL works correctly

**Steps:**

1. **Run approval flow**
   ```bash
   python section_70/solution/agent.py
   # Ask: "Delete all deployments in production"
   ```

2. **Before approving, check LangSmith:**
   - Find interrupted trace
   - Verify `check_approval` output
   - Check `requires_approval` field
   - Note the `next` pending nodes

3. **Approve and resume**
   ```python
   # In your code, resume execution
   result = app.invoke(None, config)
   ```

4. **Check resume trace:**
   - Find continuation trace (same thread_id)
   - Verify it picked up where it left off
   - Check if search executed
   - Verify final answer

5. **Answer these questions:**
   - What was the exact state at interrupt?
   - How many nodes executed before interrupt?
   - How many nodes executed after resume?
   - What was the total execution time?

### When to Check Traces for HITL

**During development:**
- Verify interrupts trigger at right points
- Check state is correct at interrupt
- Ensure resume works properly

**In production:**
- Monitor approval patterns
- Track approval times
- Debug failed approvals
- Analyze user behavior

### Summary: HITL + Tracing = Complete Visibility

You now have full observability for human-in-the-loop:

1. **Studio (Section 40)**: Debug HITL in development
   - See interrupt points visually
   - Step through before/after interrupt

2. **LangSmith (Section 60+)**: Analyze HITL in production
   - Historical interrupt records
   - Approval time tracking
   - State at interrupt point
   - Resume behavior verification

**Use both tools together for comprehensive HITL debugging!**

## What's Next

Section 80: **Tool Mastery** - Deep dive into debugging with Studio and LangSmith
- Studio advanced techniques
- LangSmith trace analysis patterns
- Combining tools for complex debugging
- Production incident investigation
- Performance optimization strategies

## Resources

- [LangGraph Interrupts](https://langchain-ai.github.io/langgraph/concepts/#interrupts)
- [Human-in-the-Loop Patterns](https://langchain-ai.github.io/langgraph/how-tos/human-in-the-loop/)
- [State Updates](https://langchain-ai.github.io/langgraph/reference/graphs/#langgraph.graph.StateGraph.update_state)

## Exercise Challenges

1. **Multi-level Approval**: Require different approval levels for different operation types

2. **Timeout Logic**: Automatically reject if approval not given within time limit

3. **Approval History**: Track all approvals/rejections in state

4. **Batch Approval**: Allow approving multiple pending operations at once

5. **Conditional Interrupts**: Only interrupt during business hours or for specific users

---

Good luck building your interactive agent with human-in-the-loop! 🚀
