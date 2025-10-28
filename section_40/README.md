# Section 40: State Management - Self-Correcting Troubleshooter

## Learning Objectives

- Use state reducers with `Annotated[list, add]`
- Implement iterative loops and cycles in graphs
- Create self-validation logic
- Understand retry logic with max attempts
- Debug graphs with cycles using LangGraph Studio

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

```bash
PYTHONPATH=. .venv/bin/python -m unittest tests.test_section_40 -v
```

All 11 tests should pass.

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

## Debugging with LangGraph Studio

```bash
langgraph dev
# Open http://localhost:8000
# View execution trace with loops
```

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
