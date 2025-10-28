# Section 70: Human-in-the-Loop - Interactive Troubleshooter

## Learning Objectives

- Implement interrupts in LangGraph workflows
- Create approval workflows with human intervention
- Use `interrupt_before` and `interrupt_after` parameters
- Manually inspect and update state during execution
- Resume execution after human approval
- Build interactive debugging workflows
- Handle rejection and modification scenarios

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

```bash
PYTHONPATH=. .venv/bin/python -m unittest tests.test_section_70 -v
```

All 10 tests should pass.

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

## What's Next

Section 80 adds:
- Production deployment patterns
- Error handling and retries
- Rate limiting and quotas
- Monitoring and alerting
- Security best practices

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
