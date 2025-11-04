# Section 20: Foundation - Your First K8s Helper

## Learning Objectives

By the end of this section, you will be able to:
- Understand what StateGraph is and how it works
- Define a state schema using TypedDict
- Create node functions that process state
- Build, compile, and invoke a simple graph
- Visualize your graph structure
- Understand the basic flow of a LangGraph application

## Course Narrative

Welcome to your first build! In Section 10, you set up your environment and learned what LangGraph is conceptually. Now it's time to build something real.

**Where you are:** This is the foundation. Everything you build in Sections 30-80 will build on the core concepts you learn here.

**What you're building:** A simple K8s troubleshooting agent with hardcoded answers. It may seem basic, but you'll learn the fundamental building blocks: StateGraph, nodes, edges, and state flow.

**The journey ahead:**
- **Section 20 (now):** Master StateGraph basics
- **Section 30:** Add real tools (search, LLM)
- **Section 40:** Debug with LangGraph Studio
- **Section 50:** Add memory and streaming
- **Section 60:** Production tracing with LangSmith
- **Section 70:** Human-in-the-loop workflows
- **Section 80:** Master all your debugging tools

**Start simple.** This foundation is critical for everything that follows.

## 📍 Your Learning Journey

```
✅ Section 10: Setup & Foundation
👉 Section 20: Foundation (You are here!)
⏭️ Section 30: Routing & Tools
⏭️ Section 40: Self-Correction
⏭️ Section 50: Memory & Streaming
⏭️ Section 60: Persistence
⏭️ Section 70: Human-in-the-Loop
⏭️ Section 80: Production Mastery
```

**Progress**: 🟩⬜⬜⬜⬜⬜⬜⬜ (1/8 sections complete)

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

### 4. Visualizing Your First Graph ⭐ OBSERVABILITY #1

**Duration**: 20 minutes
**Importance**: Critical for understanding graph structure

#### Why Visualization Matters

When building LangGraph applications, **seeing** your graph structure is essential:

- **Mental Model Verification**: Does the visual match what you intended?
- **Debugging**: Quickly spot missing edges or incorrect routing
- **Communication**: Share graph structure with teammates
- **Learning**: Understand complex flows visually before diving into code

**Think of it like this:** You wouldn't build a building without blueprints. Similarly, don't build agents without visualizing their structure!

#### Generating Visualizations

LangGraph provides built-in visualization using Mermaid diagrams:

```python
def visualize_graph(app):
    """
    Generate and save a visual representation of the graph.
    This helps verify the structure matches your design.

    Args:
        app: Compiled graph application
    """
    try:
        # Generate PNG image of the graph
        png_data = app.get_graph().draw_mermaid_png()

        # Save to file
        output_path = "section_20_graph.png"
        with open(output_path, "wb") as f:
            f.write(png_data)

        print(f"✅ Graph visualization saved to {output_path}")
        print("   Open this file to see your graph structure!")

    except Exception as e:
        print(f"⚠️  Visualization failed: {e}")
        print("   This is optional but helpful. Install graphviz if needed:")
        print("   - macOS: brew install graphviz")
        print("   - Ubuntu: sudo apt-get install graphviz")
        print("   - Windows: Download from graphviz.org")
```

#### What You Should See

For Section 20's simple graph, the visualization should show:

```
┌─────────┐
│  START  │
└────┬────┘
     │
     ↓
┌─────────┐
│ answer  │  (Your answer_k8s_question node)
└────┬────┘
     │
     ↓
┌─────────┐
│   END   │
└─────────┘
```

**Key elements to identify:**
- **START node**: Where execution begins
- **answer node**: Your processing logic
- **END node**: Where execution terminates
- **Arrows**: Flow direction (always top to bottom for simple graphs)

#### Understanding the Visual

**Nodes (boxes):**
- Each box represents a node function
- Name matches what you used in `add_node("name", function)`
- START and END are special system nodes

**Edges (arrows):**
- Show execution flow
- Created by `set_entry_point`, `set_finish_point`, and `add_edge`
- In simple graphs, flow is always linear

**Colors (if shown):**
- Different node types may have different colors
- Entry/exit points often highlighted
- (Colors depend on visualization tool)

#### Hands-On Exercise

**Step 1: Add visualization to your code**

In your `agent.py` (or test script), add:

```python
if __name__ == "__main__":
    # Create and compile graph
    app = create_graph()
    print("✅ Graph compiled!")

    # VISUALIZE IT
    visualize_graph(app)

    # Now test it...
    result = app.invoke({"question": "What is a pod?", "answer": ""})
    print(f"Answer: {result['answer']}")
```

**Step 2: Run and generate visualization**

```bash
python section_20/solution/agent.py
# or
python section_20/starter/agent.py  # after implementing
```

**Step 3: Open the generated PNG**

```bash
# macOS:
open section_20_graph.png

# Linux:
xdg-open section_20_graph.png

# Windows:
start section_20_graph.png
```

**Step 4: Verify your mental model**

Ask yourself:
- ✅ Does the graph have exactly one node (answer)?
- ✅ Does START connect to answer?
- ✅ Does answer connect to END?
- ✅ Is there only one path through the graph?

**If any answer is NO, your implementation doesn't match the design!**

#### Common Visualization Issues

**Problem: "ModuleNotFoundError: No module named 'pygraphviz'"**

**Solution:** Install graphviz system package first, then Python package:

```bash
# macOS:
brew install graphviz
pip install pygraphviz

# Ubuntu/Debian:
sudo apt-get install graphviz libgraphviz-dev
pip install pygraphviz

# If pygraphviz fails, try this alternative:
pip install pydot
# LangGraph will use pydot as fallback
```

**Problem: Visualization shows unexpected nodes**

**Solution:** Review your `create_graph()` function. Did you:
- Add nodes you didn't intend to?
- Forget to set entry or finish points?
- Add edges incorrectly?

**Problem: Can't open PNG file**

**Solution:** Try text-based visualization instead:

```python
# In your visualize_graph function, add this fallback:
try:
    png_data = app.get_graph().draw_mermaid_png()
    # ... save PNG ...
except Exception as e:
    # Fallback: Print text representation
    print("\nGraph structure (text):")
    print(app.get_graph().draw_mermaid())
```

#### Why This Matters (Observability #1)

This is your **first** introduction to **observability** in LangGraph:

**Observability = Understanding what your agent is doing**

Throughout this course, you'll learn three levels of observability:

1. **Observability #1 (Section 20)**: Visualize graph structure
   - See the "blueprint" of your agent
   - Verify design before running

2. **Observability #2 (Section 40)**: LangGraph Studio
   - Watch execution in real-time
   - Inspect state at each node
   - Debug interactively

3. **Observability #3 (Section 60)**: LangSmith Tracing
   - Record every execution
   - Analyze performance and costs
   - Debug production issues

**Start building this habit now:** Always visualize your graph after creating it!

#### Exercise Challenge

Before moving on, try this:

1. Generate your graph visualization
2. Without looking at code, draw the graph on paper from memory
3. Compare your drawing to the actual visualization
4. If they don't match, why not? What did you misunderstand?

**This exercise builds mental models - crucial for complex graphs later!**

#### Summary

**What you learned:**
- Why visualization is critical for agent development
- How to generate graph visualizations with `draw_mermaid_png()`
- How to interpret node/edge diagrams
- Common visualization issues and solutions
- The importance of matching mental models to actual structure

**Best practice going forward:**
- Always visualize graphs after building them
- Keep visualizations in your project for documentation
- Use them to explain your design to others
- Compare expected vs. actual structure when debugging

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

**Run Section 20 Tests:**

```bash
# From project root
python -m unittest tests.test_section_20 -v

# Or with uv
uv run python -m unittest tests.test_section_20 -v
```

**Expected Output:**
```
test_agent_state_structure ... ok
test_answer_k8s_question_deployment ... ok
test_answer_k8s_question_pod ... ok
test_answer_k8s_question_service ... ok
test_answer_k8s_question_unknown ... ok
test_create_graph_function_exists ... ok
test_graph_compiles ... ok
test_graph_execution_deployment_question ... ok
test_graph_execution_pod_question ... ok
test_graph_execution_service_question ... ok
----------------------------------------------------------------------
Ran 10 tests in 0.5s

OK
```

**What These Tests Validate:**
- ✅ `AgentState` has correct structure
- ✅ `answer_k8s_question()` handles different K8s concepts
- ✅ `create_graph()` exists and returns compiled graph
- ✅ Graph executes successfully end-to-end
- ✅ Fallback responses for unknown questions

**If tests fail**, see:
- Error messages for specific issues
- `tests/README.md` for debugging guide
- `solution/agent.py` for reference implementation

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
