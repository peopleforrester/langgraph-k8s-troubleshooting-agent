# Common Patterns Reference

This document captures recurring patterns used throughout the LangGraph K8s Troubleshooting Agent course. Use this as a quick reference when implementing your own agents.

## Table of Contents

1. [StateGraph Construction Pattern](#stategraph-construction-pattern)
2. [State Management Patterns](#state-management-patterns)
3. [Node Function Patterns](#node-function-patterns)
4. [Conditional Edge Patterns](#conditional-edge-patterns)
5. [Reducer Patterns](#reducer-patterns)
6. [Error Handling Patterns](#error-handling-patterns)
7. [Testing Patterns](#testing-patterns)
8. [Type Hint Patterns](#type-hint-patterns)

---

## StateGraph Construction Pattern

**When to use**: Every LangGraph agent (Sections 20-80)

**Pattern**:
```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

# 1. Define state schema
class AgentState(TypedDict):
    """State fields for your agent"""
    question: str
    answer: str

# 2. Create graph building function
def create_graph():
    """Build and compile the agent graph"""
    # Initialize with state schema
    graph = StateGraph(AgentState)

    # Add nodes
    graph.add_node("node_name", node_function)

    # Set entry point
    graph.set_entry_point("node_name")

    # Add edges (regular or conditional)
    graph.add_edge("node_name", END)

    # Compile and return
    return graph.compile()

# 3. Use the compiled graph
if __name__ == "__main__":
    app = create_graph()
    result = app.invoke({"question": "...", "answer": ""})
```

**Key points**:
- Always define state schema with `TypedDict` before creating graph
- Use `create_graph()` function pattern for reusability (required for LangGraph Studio)
- Compile graph before use with `.compile()`
- Must have at least one entry point
- Must have at least one path to `END`

**First seen**: Section 20 (section_20/solution/agent.py:65-83)

---

## State Management Patterns

### Basic State Definition

**When to use**: All sections

**Pattern**:
```python
from typing import TypedDict

class AgentState(TypedDict):
    """Document what state represents"""
    # Required fields - always present
    question: str
    answer: str

    # Optional fields - may be empty
    search_results: list
    needs_search: bool
```

**Key points**:
- Use `TypedDict` for state schema
- Document purpose in docstring
- Group related fields together
- Initialize all fields when invoking graph

**First seen**: Section 20 (section_20/solution/agent.py:8-11)

### State Update Pattern

**When to use**: All node functions

**Pattern**:
```python
def node_function(state: AgentState) -> dict:
    """
    Node functions return partial state updates.

    Args:
        state: Current agent state

    Returns:
        dict: Fields to update (not full state)
    """
    # Read from state
    question = state["question"]

    # Do work...
    answer = process(question)

    # Return ONLY fields to update
    return {"answer": answer}
```

**Key points**:
- Node functions receive full state but return partial updates
- Return dict with only fields you want to update
- LangGraph merges your dict into existing state
- Never return full state - wastes tokens and code

**First seen**: Section 20 (section_20/solution/agent.py:14-62)

---

## Node Function Patterns

### Simple Processing Node

**When to use**: Transformation, computation, simple logic

**Pattern**:
```python
def process_node(state: AgentState) -> dict:
    """
    Brief description of what this node does.

    Args:
        state: Current agent state with required fields

    Returns:
        dict: Updated state fields
    """
    # 1. Extract needed data from state
    input_data = state["field_name"]

    # 2. Do the work
    result = process(input_data)

    # 3. Return state update
    return {"output_field": result}
```

**First seen**: Section 20 (section_20/solution/agent.py:14-62)

### Routing/Decision Node

**When to use**: Determining which path to take

**Pattern**:
```python
def routing_node(state: AgentState) -> dict:
    """
    Analyze state and set flags for conditional edges.

    Args:
        state: Current agent state

    Returns:
        dict: State with routing flags set
    """
    # Analyze state
    question = state["question"].lower()

    # Make routing decision
    if simple_question(question):
        return {"needs_search": False}
    else:
        return {
            "needs_search": True,
            "search_query": f"Kubernetes {state['question']}"
        }
```

**Key points**:
- Sets boolean flags or enum values
- Used with conditional edges
- Decision logic should be clear and testable

**First seen**: Section 30 (section_30/solution/agent.py:42-70)

### External Tool Integration Node

**When to use**: Calling external APIs, search, tools

**Pattern**:
```python
def tool_node(state: AgentState) -> dict:
    """
    Call external tool and handle errors gracefully.

    Args:
        state: Current agent state

    Returns:
        dict: State with tool results or error handling
    """
    try:
        # Extract parameters from state
        query = state["search_query"]

        # Call external tool
        results = external_tool.invoke(query)

        # Return successful result
        return {"search_results": results}

    except Exception as e:
        # Handle errors gracefully - don't crash the graph
        print(f"⚠️  Tool failed: {e}")
        return {
            "search_results": [],
            "error_message": str(e)
        }
```

**Key points**:
- Always use try/except for external calls
- Return empty/default values on error to keep graph running
- Log errors for debugging
- Consider retries for transient failures

**First seen**: Section 30 (section_30/solution/agent.py:73-88)

### LLM Integration Node

**When to use**: Generating text with language models

**Pattern**:
```python
def llm_node(state: AgentState) -> dict:
    """
    Generate response using LLM with structured prompt.

    Args:
        state: Current agent state

    Returns:
        dict: State with LLM-generated content
    """
    # Build structured prompt
    prompt = f"""You are a Kubernetes expert.

Question: {state['question']}

Context:
{state['additional_context']}

Provide a clear, actionable answer."""

    try:
        # Invoke LLM
        response = llm.invoke(prompt)
        return {"answer": response.content}

    except Exception as e:
        return {"answer": f"Error: {str(e)}"}
```

**Key points**:
- Use clear, structured prompts
- Include relevant context from state
- Handle API errors gracefully
- Extract `.content` from response

**First seen**: Section 30 (section_30/solution/agent.py:91-123)

---

## Conditional Edge Patterns

### Basic Conditional Routing

**When to use**: Branching logic based on state

**Pattern**:
```python
from typing import Literal

# 1. Define routing function
def route_decision(state: AgentState) -> Literal["path_a", "path_b"]:
    """
    Decide which path to take based on state.

    Args:
        state: Current agent state

    Returns:
        str: Name of next node (must match conditional_edges mapping)
    """
    if state["needs_search"]:
        return "path_a"
    else:
        return "path_b"

# 2. Add conditional edges to graph
def create_graph():
    graph = StateGraph(AgentState)

    graph.add_node("router", routing_node)
    graph.add_node("path_a", path_a_node)
    graph.add_node("path_b", path_b_node)

    # Conditional edge from router
    graph.add_conditional_edges(
        "router",                  # Source node
        route_decision,            # Routing function
        {
            "path_a": "path_a",    # Mapping: return value -> node name
            "path_b": "path_b"
        }
    )
```

**Key points**:
- Routing function returns string matching mapping keys
- Use `Literal` type hint for valid return values
- Mapping keys must match routing function returns
- Mapping values must match node names in graph

**First seen**: Section 30 (section_30/solution/agent.py:175-216)

### Loop with Exit Condition

**When to use**: Iterative refinement, validation loops

**Pattern**:
```python
from typing import Literal
from langgraph.graph import END

def should_continue(state: AgentState) -> Literal["continue", "finish"]:
    """
    Decide if loop should continue or exit.

    Args:
        state: Current agent state

    Returns:
        str: "continue" to loop, "finish" to exit
    """
    # Exit condition 1: Success
    if state["is_valid"]:
        return "finish"

    # Exit condition 2: Max attempts
    max_attempts = 3
    if len(state["attempts"]) >= max_attempts:
        return "finish"

    # Continue looping
    return "continue"

# In create_graph():
graph.add_conditional_edges(
    "check_node",
    should_continue,
    {
        "continue": "refine_node",  # Loop back
        "finish": END               # Exit graph
    }
)

# Create the loop
graph.add_edge("refine_node", "check_node")
```

**Key points**:
- Always have explicit exit conditions
- Use END for terminal condition
- Track attempts/iterations to prevent infinite loops
- Test exit conditions thoroughly

**First seen**: Section 40 (section_40/solution/agent.py:159-212)

---

## Reducer Patterns

### List Accumulation (add reducer)

**When to use**: Tracking history, attempts, events

**Pattern**:
```python
from typing import Annotated
from operator import add

class AgentState(TypedDict):
    """State with accumulated list"""
    # Without reducer - new value replaces old
    last_event: dict

    # With add reducer - new value appends to list
    validation_attempts: Annotated[list, add]

# Usage in node
def validation_node(state: AgentState) -> dict:
    """Each call appends to validation_attempts"""
    attempt_num = len(state.get("validation_attempts", [])) + 1

    # Return single item in list - reducer will append
    return {
        "validation_attempts": [{
            "attempt": attempt_num,
            "timestamp": datetime.now().isoformat()
        }]
    }
```

**Key points**:
- Import `add` from `operator`
- Use `Annotated[list, add]` syntax
- Return new items in a list (reducer appends)
- Initialize as empty list when invoking graph
- Use `.get()` with default when reading (handles first iteration)

**First seen**: Section 40 (section_40/solution/agent.py:22)

### Counter/Sum Accumulation

**Pattern**:
```python
from typing import Annotated
from operator import add

class AgentState(TypedDict):
    """State with accumulated counter"""
    token_count: Annotated[int, add]

# Usage
def node(state: AgentState) -> dict:
    """Each call adds to token_count"""
    tokens_used = 150
    return {"token_count": tokens_used}  # Adds to existing count
```

**First seen**: Section 50 (token counting example)

---

## Error Handling Patterns

### Graceful Degradation

**When to use**: External tool/API failures

**Pattern**:
```python
def external_call_node(state: AgentState) -> dict:
    """Call external service with graceful fallback"""
    try:
        # Try primary method
        result = external_service.call(state["query"])
        return {"result": result, "error": None}

    except SpecificAPIError as e:
        # Handle known errors
        print(f"⚠️  API error: {e}")
        return {
            "result": None,
            "error": f"API error: {e}",
            "use_fallback": True
        }

    except Exception as e:
        # Handle unexpected errors
        print(f"❌ Unexpected error: {e}")
        return {
            "result": None,
            "error": f"Unexpected: {e}",
            "use_fallback": True
        }
```

**Key points**:
- Catch specific exceptions first
- Always catch generic `Exception` as fallback
- Return error information in state (don't just log)
- Set flags for conditional routing around failures
- Log errors for debugging

**First seen**: Section 30 (section_30/solution/agent.py:83-88)

### Initialization with Error Handling

**Pattern**:
```python
# Initialize tools with graceful failure
try:
    search_tool = TavilySearchResults(max_results=3)
except Exception:
    # Fallback for testing or missing API keys
    search_tool = None

# Check before use
def search_node(state: AgentState) -> dict:
    """Use tool if available"""
    if search_tool is None:
        return {
            "search_results": [],
            "error": "Search tool not initialized"
        }

    try:
        results = search_tool.invoke(state["query"])
        return {"search_results": results}
    except Exception as e:
        return {"search_results": [], "error": str(e)}
```

**First seen**: Section 30 (section_30/solution/agent.py:24-39)

---

## Testing Patterns

### Testing State Structure

**Pattern**:
```python
import unittest

class TestAgentState(unittest.TestCase):
    """Test state schema definition"""

    def test_state_structure(self):
        """Verify AgentState has required fields"""
        from your_module import AgentState

        # Check it's a TypedDict
        self.assertTrue(hasattr(AgentState, '__annotations__'))

        # Check required fields exist
        annotations = AgentState.__annotations__
        self.assertIn('question', annotations)
        self.assertIn('answer', annotations)

        # Check field types
        self.assertEqual(annotations['question'], str)
        self.assertEqual(annotations['answer'], str)
```

**First seen**: Section 20 (tests/test_section_20.py:11-29)

### Testing Node Functions

**Pattern**:
```python
def test_node_function(self):
    """Test node processes state correctly"""
    from your_module import node_function

    # Create test state
    state = {
        "question": "test question",
        "answer": ""
    }

    # Call node
    result = node_function(state)

    # Verify result structure
    self.assertIsInstance(result, dict)
    self.assertIn('answer', result)

    # Verify result content
    self.assertGreater(len(result['answer']), 0)
    self.assertIn('expected_keyword', result['answer'].lower())
```

**First seen**: Section 20 (tests/test_section_20.py:31-57)

### Testing Graph Compilation

**Pattern**:
```python
def test_graph_compiles(self):
    """Verify graph builds without errors"""
    from your_module import create_graph

    # Should not raise exception
    app = create_graph()

    # Verify it's compiled
    self.assertIsNotNone(app)

    # Verify it has nodes
    graph_dict = app.get_graph().to_dict()
    self.assertGreater(len(graph_dict['nodes']), 0)
```

**First seen**: Section 20 tests

### Testing Graph Execution

**Pattern**:
```python
def test_graph_execution(self):
    """Test end-to-end graph execution"""
    from your_module import create_graph

    app = create_graph()

    # Prepare input state
    input_state = {
        "question": "What is a pod?",
        "answer": "",
        # ... initialize all required fields
    }

    # Execute graph
    result = app.invoke(input_state)

    # Verify output
    self.assertIn('answer', result)
    self.assertGreater(len(result['answer']), 0)
    self.assertIn('pod', result['answer'].lower())
```

**First seen**: Section 20 tests

---

## Type Hint Patterns

### Node Function Signatures

**Pattern**:
```python
from typing import TypedDict

class AgentState(TypedDict):
    """State schema"""
    question: str
    answer: str

# Standard node function signature
def node_function(state: AgentState) -> dict:
    """
    Process state and return updates.

    Args:
        state: Current agent state

    Returns:
        dict: Partial state update
    """
    return {"answer": "..."}
```

**Key points**:
- Always type hint state parameter with your state class
- Return type is `dict` (partial state update)
- Include docstring with Args and Returns

### Conditional Edge Return Types

**Pattern**:
```python
from typing import Literal

def routing_function(state: AgentState) -> Literal["option_a", "option_b"]:
    """
    Choose next node based on state.

    Args:
        state: Current agent state

    Returns:
        str: Name of next node (one of the literal values)
    """
    if condition:
        return "option_a"
    else:
        return "option_b"
```

**Key points**:
- Use `Literal` to enumerate valid return values
- Makes type checking catch routing errors
- Provides autocomplete in IDEs

### State with Reducers

**Pattern**:
```python
from typing import Annotated
from operator import add

class AgentState(TypedDict):
    """State with various field types"""
    # Simple fields
    question: str
    answer: str
    count: int

    # List with reducer
    attempts: Annotated[list, add]

    # Counter with reducer
    total_tokens: Annotated[int, add]

    # Optional fields (can be None)
    error: str | None
```

**First seen**: Section 40 for reducers

---

## Pattern Evolution Across Sections

**Section 20**: Basic patterns - StateGraph, nodes, simple state
**Section 30**: Adds routing, external tools, error handling
**Section 40**: Adds reducers, loops, validation patterns
**Section 50**: Adds conversation memory, streaming patterns
**Section 60**: Adds persistence, checkpointing patterns
**Section 70**: Adds human-in-the-loop, interrupt patterns
**Section 80**: Production patterns, monitoring, optimization

---

## Quick Reference Checklist

When building a new agent, ensure you:

- [ ] Define state schema with `TypedDict`
- [ ] Use `create_graph()` function pattern
- [ ] Add docstrings to all node functions
- [ ] Include error handling in external calls
- [ ] Use reducers for accumulating data
- [ ] Add exit conditions to any loops
- [ ] Type hint all function parameters and returns
- [ ] Write tests for state structure
- [ ] Write tests for node functions
- [ ] Test graph compilation and execution
- [ ] Use `Literal` for conditional edge returns
- [ ] Initialize all state fields when invoking graph

---

## Common Mistakes to Avoid

1. **Returning full state from nodes** - Return only fields to update
2. **Forgetting loop exit conditions** - Always have multiple exit paths
3. **Not handling external API errors** - Wrap in try/except
4. **Missing reducer annotation** - Use `Annotated[list, add]` not just `list`
5. **Wrong conditional edge mapping** - Keys must match routing function returns
6. **Not compiling graph** - Always call `.compile()` before use
7. **Missing state initialization** - Initialize all fields when calling `.invoke()`

---

## Additional Resources

- **LangGraph Docs**: https://langchain-ai.github.io/langgraph/
- **Section READMEs**: Detailed explanations for each pattern
- **Test Suite**: Examples of how to test each pattern
- **LangGraph Studio**: Visual debugging of patterns in action

---

**Last Updated**: Section 40 patterns complete, evolving through Section 80
