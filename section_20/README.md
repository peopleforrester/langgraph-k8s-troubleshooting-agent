# Section 20: Foundation - Your First K8s Helper

## Learning Objectives

By the end of this section, you will be able to:
- Understand what StateGraph is and how it works
- Define a state schema using TypedDict
- Create node functions that process state
- Build, compile, and invoke a simple graph
- Visualize your graph structure
- Understand the basic flow of a LangGraph application

## The Challenge

Build a basic Kubernetes troubleshooting assistant that can answer simple questions about K8s concepts using hardcoded responses.

## What You'll Build

**K8s Troubleshooter v0.1** - A simple Q&A agent with:
- **State**: question and answer fields
- **One node**: Provides hardcoded answers to basic K8s questions
- **Linear flow**: Entry → Answer → Exit

## Prerequisites

- Completed environment setup (see `docs/setup-guide.md`)
- Basic Python knowledge (functions, dictionaries, type hints)
- LangGraph installed (`uv pip install langgraph`)

## Getting Started

### 1. Review the Starter Code

Navigate to `starter/agent.py` and review the TODOs. You'll implement:
- `AgentState` TypedDict
- `answer_k8s_question()` function
- `create_graph()` function

### 2. Key Concepts to Learn

#### StateGraph Basics

A **StateGraph** is the core building block of LangGraph. It manages:
- **State**: Data that flows through your application
- **Nodes**: Functions that process and update state
- **Edges**: Connections between nodes

```python
from langgraph.graph import StateGraph, END

# 1. Define state schema
class State(TypedDict):
    field_name: type

# 2. Create node functions
def my_node(state: State) -> dict:
    # Process state, return updates
    return {"field": new_value}

# 3. Build graph
graph = StateGraph(State)
graph.add_node("node_name", my_node)
graph.set_entry_point("node_name")
graph.set_finish_point("node_name")

# 4. Compile and use
app = graph.compile()
result = app.invoke(initial_state)
```

#### State Schema with TypedDict

TypedDict provides type hints for your state:

```python
from typing import TypedDict

class AgentState(TypedDict):
    question: str  # User's K8s question
    answer: str    # Agent's response
```

**Why TypedDict?**
- Provides type checking
- Documents state structure
- Enables IDE autocomplete
- Validates state updates

#### Node Functions

Nodes are functions that:
1. Receive the current state
2. Process it
3. Return a dictionary with state updates

```python
def answer_node(state: AgentState) -> dict:
    question = state["question"]
    # ... processing logic ...
    return {"answer": "Response here"}
```

**Important**: Always return a dict, even if empty!

### 3. Implementation Steps

#### Step 1: Define State Schema

```python
class AgentState(TypedDict):
    question: str  # User's K8s question
    answer: str    # Agent's response
```

#### Step 2: Create Answer Node

Implement keyword-based matching:

```python
def answer_k8s_question(state: AgentState) -> dict:
    question = state["question"].lower()

    if "pod" in question:
        answer = "A Pod is the smallest deployable unit in Kubernetes..."
    elif "service" in question:
        answer = "A Service is an abstraction that defines..."
    elif "deployment" in question:
        answer = "A Deployment provides declarative updates..."
    else:
        answer = "I can help with pods, services, and deployments!"

    return {"answer": answer}
```

**Pro Tips:**
- Convert to lowercase for easier matching
- Provide specific answers for each K8s concept
- Include a fallback for unknown questions
- Keep answers concise but informative

#### Step 3: Build Graph

```python
def create_graph():
    # Initialize with state schema
    graph = StateGraph(AgentState)

    # Add node
    graph.add_node("answer", answer_k8s_question)

    # Set entry and exit
    graph.set_entry_point("answer")
    graph.set_finish_point("answer")

    # Compile
    return graph.compile()
```

#### Step 4: Test It

```python
app = create_graph()

result = app.invoke({
    "question": "What is a pod?",
    "answer": ""
})

print(result["answer"])
```

### 4. Visualization

Generate a visual representation of your graph:

```python
def visualize_graph(app):
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph saved to graph.png")
    except Exception as e:
        print(f"⚠️  Visualization requires graphviz: {e}")
```

Your graph should look like:
```
[START] → [answer] → [END]
```

## Testing Your Agent

### Manual Testing

Run the starter code with these test questions:

```python
test_questions = [
    "What is a pod?",
    "Tell me about services",
    "How do deployments work?",
    "What is kubectl?",  # Should trigger fallback
]

for question in test_questions:
    result = app.invoke({"question": question, "answer": ""})
    print(f"Q: {question}")
    print(f"A: {result['answer']}\n")
```

### Automated Testing

Run the test suite:

```bash
# From project root
PYTHONPATH=. .venv/bin/python -m unittest tests.test_section_20 -v
```

All 10 tests should pass when your implementation is correct.

## Success Criteria

Your implementation is complete when:
- ✅ Agent answers at least 3 different K8s concepts (pod, service, deployment)
- ✅ Graph compiles without errors
- ✅ Visualization shows correct structure (single node)
- ✅ Returns sensible fallback for unknown questions
- ✅ All tests pass
- ✅ Code is clean with type hints

## Common Issues

### Problem: "TypeError: StateGraph() missing required positional argument"

**Solution:** Make sure you pass the state class:
```python
graph = StateGraph(AgentState)  # ✅ Correct
graph = StateGraph()  # ❌ Wrong
```

### Problem: "Node function returns None"

**Solution:** Always return a dict:
```python
def my_node(state):
    return {"answer": "..."}  # ✅ Correct

def my_node(state):
    answer = "..."  # ❌ Wrong - returns None
```

### Problem: "Can't visualize graph"

**Solution:** Install graphviz:
```bash
# macOS
brew install graphviz

# Ubuntu/Debian
sudo apt-get install graphviz
```

Or use text format:
```python
print(app.get_graph().draw_mermaid())
```

### Problem: "ModuleNotFoundError: No module named 'langgraph'"

**Solution:** Activate venv and install dependencies:
```bash
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
uv pip install langgraph
```

## Understanding the Flow

When you invoke the graph:

1. **Input**: You provide initial state `{"question": "...", "answer": ""}`
2. **Entry**: Graph starts at entry point (`answer` node)
3. **Processing**: Node function processes the question
4. **Update**: Node returns `{"answer": "..."}` which updates state
5. **Exit**: Graph reaches finish point
6. **Output**: Complete state is returned

```
Initial State        Node Processing         Final State
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ question: "?"│ →  │ answer_node  │ →  │ question: "?"│
│ answer: ""   │    │              │    │ answer: "..." │
└──────────────┘    └──────────────┘    └──────────────┘
```

## What's Next?

In **Section 30**, we'll add:
- Web search for K8s documentation (Tavily)
- Conditional routing (direct vs. search)
- LLM integration for better answers

But first, master the basics here! Understanding StateGraph fundamentals is crucial for everything that follows.

## Additional Practice

Try extending your agent:

1. **Add more K8s concepts**: namespaces, configmaps, secrets
2. **Improve matching**: use regular expressions
3. **Add metadata**: track number of questions answered
4. **Add logging**: print when each node executes

## Troubleshooting

If you're stuck:
1. Check the solution in `solution/agent.py`
2. Run tests to see what's failing
3. Review error messages carefully
4. Compare your code to examples above
5. Ask for help in discussions

## Resources

- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [TypedDict Guide](https://docs.python.org/3/library/typing.html#typing.TypedDict)
- [Kubernetes Basics](https://kubernetes.io/docs/concepts/)

---

**Ready to build?** Open `starter/agent.py` and start implementing! Remember: small steps, test often, and don't hesitate to check the solution if you're stuck.

Good luck! 🚀
