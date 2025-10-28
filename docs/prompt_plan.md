# Claude Code Instructions: LangGraph Curriculum Repository
## Build Progressive K8s/CNCF Troubleshooting Agent

---

## PROJECT OVERVIEW

**Objective:** Build a complete Git repository for a LangGraph beginner curriculum (Sections 10-80) with a progressive project that evolves from simple Q&A to a production-ready Kubernetes and CNCF tools documentation/troubleshooting agent.

**Repository Name:** `langgraph-k8s-troubleshooting-agent`

**Progressive Project:** "K8s Troubleshooter" - An AI agent that helps developers troubleshoot Kubernetes and CNCF ecosystem issues through documentation search, best practices guidance, and iterative problem-solving.

---

## REPOSITORY STRUCTURE

```
langgraph-k8s-troubleshooting-agent/
├── README.md                          # Main project overview
├── requirements.txt                   # Dependencies for all sections
├── .env.example                       # Environment variables template
├── .gitignore                         # Standard Python gitignore
├── docs/                              # Curriculum documentation
│   ├── curriculum-outline.md          # Full course outline
│   ├── setup-guide.md                 # Environment setup instructions
│   ├── troubleshooting.md             # Common issues and solutions
│   └── assessment-rubric.md           # Grading criteria
├── section-10/                        # Course introduction (no code)
│   └── prerequisites-checklist.md
├── section-20/                        # Foundation
│   ├── starter/                       # Starting point for students
│   ├── solution/                      # Reference solution
│   └── README.md                      # Section-specific instructions
├── section-30/                        # Routing & Tools
│   ├── starter/
│   ├── solution/
│   └── README.md
├── section-40/                        # State Management
│   ├── starter/
│   ├── solution/
│   └── README.md
├── section-50/                        # Memory & Streaming
│   ├── starter/
│   ├── solution/
│   └── README.md
├── section-60/                        # Persistence & LangSmith
│   ├── starter/
│   ├── solution/
│   └── README.md
├── section-70/                        # Human-in-the-Loop
│   ├── starter/
│   ├── solution/
│   └── README.md
├── section-80/                        # Debugging & Polish
│   ├── starter/
│   ├── solution/
│   └── README.md
└── tests/                             # Test suite (optional)
    └── test_agent.py
```

---

## GIT BRANCH STRATEGY

Create branches for each section's starting and ending state:

```
main                           # Contains full documentation and section folders
├── section-20-start          # Empty starter for Section 20
├── section-20-complete       # Finished Section 20 solution
├── section-30-start          # = section-20-complete (starting point)
├── section-30-complete       # Finished Section 30 solution
├── section-40-start          # = section-30-complete
├── section-40-complete       # Finished Section 40 solution
├── section-50-start          # = section-40-complete
├── section-50-complete       # Finished Section 50 solution
├── section-60-start          # = section-50-complete
├── section-60-complete       # Finished Section 60 solution
├── section-70-start          # = section-60-complete
├── section-70-complete       # Finished Section 70 solution
├── section-80-start          # = section-70-complete
└── section-80-complete       # Final v1.0 production-ready agent
```

---

## DEPENDENCIES (requirements.txt)

```txt
# LangGraph and LangChain Core
langgraph>=1.0.0,<2.0.0
langchain>=0.2.0
langchain-core>=0.2.0
langchain-community>=0.2.0
langchain-openai>=0.1.0

# Tools and Utilities
tavily-python>=0.3.0          # Web search tool
python-dotenv>=1.0.0          # Environment management
pydantic>=2.0.0               # Data validation

# Observability
langgraph-studio              # Local debugging
langsmith                     # Cloud tracing

# Testing
pytest>=7.0.0
pytest-asyncio>=0.21.0

# Optional: For advanced features
tiktoken>=0.5.0               # Token counting
```

---

## CORE AGENT CONCEPT: K8s Troubleshooter

### Agent Purpose
Help developers troubleshoot Kubernetes and CNCF ecosystem issues by:
1. Searching official K8s/CNCF documentation
2. Providing best practices and common solutions
3. Iteratively refining troubleshooting steps
4. Remembering past issues and solutions
5. Asking for human confirmation on destructive operations

### State Schema (Final Version)
```python
from typing import TypedDict, Annotated, List, Optional
from langgraph.graph.message import add_messages

class K8sAgentState(TypedDict):
    """State for K8s Troubleshooting Agent"""
    # Core fields
    messages: Annotated[List, add_messages]  # Conversation history
    problem_description: str                  # User's current issue
    
    # Search and analysis
    search_query: str                         # Current search terms
    search_results: List[dict]                # Documentation search results
    needs_search: bool                        # Whether to search docs
    
    # Troubleshooting logic
    proposed_solution: str                    # Current solution suggestion
    solution_validated: bool                  # Whether solution is valid
    validation_attempts: int                  # Retry counter
    
    # Context management
    conversation_summary: Optional[str]       # Summarized context
    token_count: int                          # Current context size
    
    # Persistence
    user_preferences: dict                    # User settings
    past_issues: List[dict]                   # Historical problems
    
    # HITL
    requires_approval: bool                   # Needs human confirmation
    approval_context: str                     # What needs approval
    
    # Metadata
    current_k8s_version: Optional[str]        # K8s version context
    tools_in_use: List[str]                   # CNCF tools mentioned
```

---

## SECTION-BY-SECTION BUILD INSTRUCTIONS

### SECTION 20: Foundation - "Your First K8s Helper"

**Version:** v0.1-hello-world

**What to Build:**
1. Basic StateGraph with single Q&A node
2. Simple state: `{"question": str, "answer": str}`
3. Hardcoded responses to basic K8s questions

**Files to Create:**

**`section-20/starter/agent.py`** (MINIMAL STARTER)
```python
"""
Section 20 Starter: Hello World K8s Agent
TODO: Students will build their first LangGraph application
"""

from typing import TypedDict
from langgraph.graph import StateGraph

# TODO: Define state schema
class AgentState(TypedDict):
    pass  # Students fill this in

# TODO: Create node function
def answer_node(state: AgentState):
    pass  # Students implement this

# TODO: Build graph
def create_graph():
    pass  # Students build StateGraph here

if __name__ == "__main__":
    # TODO: Test the graph
    pass
```

**`section-20/solution/agent.py`** (COMPLETE SOLUTION)
```python
"""
Section 20 Solution: Hello World K8s Agent
A simple Q&A agent that answers basic Kubernetes questions
"""

from typing import TypedDict
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    """Simple state for Q&A"""
    question: str
    answer: str

def answer_k8s_question(state: AgentState) -> dict:
    """
    Answer basic Kubernetes questions with hardcoded responses.
    In later sections, we'll make this smarter with search and LLMs.
    """
    question = state["question"].lower()
    
    # Simple keyword matching for demo
    if "pod" in question:
        answer = "A Pod is the smallest deployable unit in Kubernetes. It represents a single instance of a running process in your cluster."
    elif "service" in question:
        answer = "A Service is an abstraction that defines a logical set of Pods and a policy to access them. It provides stable networking."
    elif "deployment" in question:
        answer = "A Deployment provides declarative updates for Pods and ReplicaSets. It manages the deployment and scaling of your application."
    else:
        answer = "I'm a basic K8s helper. Try asking about pods, services, or deployments!"
    
    return {"answer": answer}

def create_graph():
    """Build the simplest possible LangGraph"""
    # Initialize graph
    graph = StateGraph(AgentState)
    
    # Add single node
    graph.add_node("answer", answer_k8s_question)
    
    # Set entry and exit points
    graph.set_entry_point("answer")
    graph.set_finish_point("answer")
    
    # Compile
    return graph.compile()

def visualize_graph(app):
    """Save graph visualization"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")

if __name__ == "__main__":
    # Create the graph
    app = create_graph()
    
    # Visualize it
    visualize_graph(app)
    
    # Test it
    print("🚀 K8s Troubleshooter v0.1 - Hello World\n")
    
    test_questions = [
        "What is a pod?",
        "Tell me about services",
        "How do deployments work?",
    ]
    
    for question in test_questions:
        print(f"❓ Question: {question}")
        result = app.invoke({"question": question, "answer": ""})
        print(f"💡 Answer: {result['answer']}\n")
```

**`section-20/README.md`**
```markdown
# Section 20: Foundation - Your First K8s Helper

## Learning Objectives
- Understand what StateGraph is and how it works
- Define a state schema using TypedDict
- Create a node function that processes state
- Build, compile, and invoke a simple graph
- Visualize your graph structure

## The Challenge
Build a basic Kubernetes troubleshooting assistant that can answer simple questions about K8s concepts.

## What You'll Build
**K8s Troubleshooter v0.1** - A simple Q&A agent with:
- State: question and answer fields
- One node: Provides hardcoded answers to basic K8s questions
- Linear flow: Entry → Answer → Exit

## Getting Started

### 1. Review the Starter Code
Look at `starter/agent.py` - it has TODO comments showing what you need to implement.

### 2. Key Concepts to Learn

**StateGraph Basics:**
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

### 3. Implementation Steps

**Step 1: Define State Schema**
```python
class AgentState(TypedDict):
    question: str  # User's K8s question
    answer: str    # Agent's response
```

**Step 2: Create Answer Node**
```python
def answer_k8s_question(state: AgentState) -> dict:
    question = state["question"].lower()
    
    # Use simple keyword matching
    if "pod" in question:
        answer = "A Pod is..."
    elif "service" in question:
        answer = "A Service is..."
    # ... more patterns
    
    return {"answer": answer}
```

**Step 3: Build Graph**
```python
graph = StateGraph(AgentState)
graph.add_node("answer", answer_k8s_question)
graph.set_entry_point("answer")
graph.set_finish_point("answer")
app = graph.compile()
```

**Step 4: Test It**
```python
result = app.invoke({
    "question": "What is a pod?",
    "answer": ""
})
print(result["answer"])
```

### 4. Visualization
Add graph visualization to see your creation:
```python
png_data = app.get_graph().draw_mermaid_png()
with open("graph.png", "wb") as f:
    f.write(png_data)
```

## Testing Your Agent

Run your agent with these test questions:
- "What is a pod?"
- "Tell me about services"
- "How do deployments work?"
- "What is kubectl?" (should give fallback response)

## Success Criteria
- ✅ Agent answers at least 3 different K8s concepts
- ✅ Graph compiles without errors
- ✅ Visualization shows correct structure (single node)
- ✅ Returns sensible fallback for unknown questions

## Common Issues

**Problem:** "TypeError: StateGraph() missing required positional argument"
**Solution:** Make sure you pass the state class: `StateGraph(AgentState)`

**Problem:** "Node function returns None"
**Solution:** Always return a dict with state updates, even if empty: `return {}`

**Problem:** "Can't visualize graph"
**Solution:** Install graphviz: `brew install graphviz` (Mac) or `apt-get install graphviz` (Linux)

## What's Next?
In Section 30, we'll add web search to actually look up K8s documentation instead of using hardcoded answers!

## Reference Solution
Check `solution/agent.py` if you get stuck, but try implementing it yourself first!
```

---

### SECTION 30: Routing & Tools - "Smart Documentation Search"

**Version:** v0.2-routing-and-search

**What to Build:**
1. Add web search tool (Tavily) for K8s documentation
2. Add routing logic: Can I answer directly? Or need to search?
3. Conditional edges based on question complexity

**Key New Code for `section-30/solution/agent.py`:**

```python
from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI
import os

class AgentState(TypedDict):
    question: str
    answer: str
    search_query: str
    search_results: list
    needs_search: bool

# Initialize tools
search_tool = TavilySearchResults(
    max_results=3,
    search_depth="advanced",
    include_domains=["kubernetes.io", "cncf.io"]
)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def route_question(state: AgentState) -> dict:
    """Decide if we need to search docs or can answer directly"""
    question = state["question"].lower()
    
    # Simple questions we can answer directly
    simple_keywords = ["what is", "define", "explain"]
    basic_concepts = ["pod", "service", "deployment", "namespace"]
    
    is_simple = any(kw in question for kw in simple_keywords)
    is_basic = any(concept in question for concept in basic_concepts)
    
    if is_simple and is_basic:
        return {"needs_search": False}
    else:
        # Complex or specific questions need documentation search
        search_query = f"Kubernetes {state['question']}"
        return {"needs_search": True, "search_query": search_query}

def search_k8s_docs(state: AgentState) -> dict:
    """Search Kubernetes and CNCF documentation"""
    try:
        results = search_tool.invoke(state["search_query"])
        return {"search_results": results}
    except Exception as e:
        return {"search_results": [], "answer": f"Search failed: {str(e)}"}

def answer_with_search(state: AgentState) -> dict:
    """Generate answer using search results"""
    context = "\n".join([
        f"Source: {r['url']}\n{r['content']}"
        for r in state["search_results"][:3]
    ])
    
    prompt = f"""You are a Kubernetes expert. Answer this question using the provided documentation.

Question: {state['question']}

Documentation:
{context}

Provide a clear, practical answer. Include relevant kubectl commands when appropriate."""

    response = llm.invoke(prompt)
    return {"answer": response.content}

def answer_directly(state: AgentState) -> dict:
    """Answer simple questions without search"""
    # Same hardcoded logic from Section 20
    question = state["question"].lower()
    
    if "pod" in question:
        answer = "A Pod is the smallest deployable unit in Kubernetes..."
    elif "service" in question:
        answer = "A Service is an abstraction that defines a logical set of Pods..."
    # etc.
    
    return {"answer": answer}

def route_decision(state: AgentState) -> Literal["search", "direct"]:
    """Conditional edge: which path to take?"""
    return "search" if state["needs_search"] else "direct"

def create_graph():
    graph = StateGraph(AgentState)
    
    # Add nodes
    graph.add_node("route", route_question)
    graph.add_node("search", search_k8s_docs)
    graph.add_node("answer_with_search", answer_with_search)
    graph.add_node("answer_direct", answer_directly)
    
    # Build the flow
    graph.set_entry_point("route")
    
    # Conditional routing after route node
    graph.add_conditional_edges(
        "route",
        route_decision,
        {
            "search": "search",
            "direct": "answer_direct"
        }
    )
    
    # Search path
    graph.add_edge("search", "answer_with_search")
    graph.add_edge("answer_with_search", END)
    
    # Direct path
    graph.add_edge("answer_direct", END)
    
    return graph.compile()
```

---

### SECTION 40: State Management - "Self-Correcting Troubleshooter"

**Version:** v0.3-self-correction

**What to Build:**
1. Add validation node to check answer quality
2. Add iterative loop: If answer is poor, search again or refine
3. Use state reducers to track validation attempts
4. Introduce LangGraph Studio for debugging

**Key New Code:**

```python
from typing import Annotated
from operator import add

class AgentState(TypedDict):
    # Previous fields...
    validation_attempts: Annotated[list, add]  # Track attempts with reducer
    is_valid: bool
    validation_feedback: str

def validate_answer(state: AgentState) -> dict:
    """Check if answer adequately addresses the K8s question"""
    prompt = f"""Evaluate this K8s troubleshooting answer:

Question: {state['question']}
Answer: {state['answer']}

Is this answer:
1. Technically accurate for Kubernetes?
2. Specific enough to be helpful?
3. Includes practical guidance (commands, best practices)?

Respond with:
VALID: [reason] or INVALID: [what's missing]"""

    response = llm.invoke(prompt)
    result = response.content
    
    is_valid = result.startswith("VALID")
    
    return {
        "is_valid": is_valid,
        "validation_feedback": result,
        "validation_attempts": [{"attempt": len(state.get("validation_attempts", [])) + 1}]
    }

def refine_answer(state: AgentState) -> dict:
    """Improve answer based on validation feedback"""
    prompt = f"""Improve this K8s troubleshooting answer:

Original Question: {state['question']}
Current Answer: {state['answer']}
Validation Feedback: {state['validation_feedback']}

Provide an improved answer that addresses the feedback."""

    response = llm.invoke(prompt)
    return {"answer": response.content}

def should_retry(state: AgentState) -> Literal["retry", "finish"]:
    """Decide if we should retry validation or finish"""
    max_attempts = 3
    attempts = len(state.get("validation_attempts", []))
    
    if state["is_valid"]:
        return "finish"
    elif attempts >= max_attempts:
        return "finish"  # Give up after 3 tries
    else:
        return "retry"

# Graph with loop
def create_graph():
    graph = StateGraph(AgentState)
    
    # ... previous nodes ...
    graph.add_node("validate", validate_answer)
    graph.add_node("refine", refine_answer)
    
    # After answer nodes, go to validation
    graph.add_edge("answer_with_search", "validate")
    graph.add_edge("answer_direct", "validate")
    
    # Conditional loop based on validation
    graph.add_conditional_edges(
        "validate",
        should_retry,
        {
            "retry": "refine",      # Go back and improve
            "finish": END
        }
    )
    
    # Refine goes back to validate (creates loop)
    graph.add_edge("refine", "validate")
    
    return graph.compile()
```

---

### SECTION 50: Memory & Streaming - "Conversational Troubleshooter"

**Version:** v0.4-memory-and-streaming

**What to Build:**
1. Add conversation history using `add_messages` reducer
2. Implement context summarization when tokens exceed limit
3. Add token-by-token streaming for LLM responses
4. Add custom progress updates ("Searching docs...", "Analyzing...")

**Key New Code:**

```python
from langgraph.graph.message import add_messages
from typing import Annotated
import tiktoken

class AgentState(TypedDict):
    messages: Annotated[list, add_messages]  # Conversation history
    conversation_summary: str
    token_count: int
    # ... other fields ...

def count_tokens(text: str, model: str = "gpt-4") -> int:
    """Count tokens in text"""
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

def manage_context(state: AgentState) -> dict:
    """Summarize conversation if context is too long"""
    messages = state["messages"]
    total_tokens = sum(count_tokens(str(m)) for m in messages)
    
    MAX_TOKENS = 4000  # Leave room for response
    
    if total_tokens < MAX_TOKENS:
        return {"token_count": total_tokens}
    
    # Need to summarize
    old_messages = messages[:-5]  # Keep last 5 messages
    summary_prompt = f"""Summarize this K8s troubleshooting conversation concisely:

{old_messages}

Focus on: Issues discussed, solutions provided, current context."""

    summary = llm.invoke(summary_prompt).content
    
    return {
        "conversation_summary": summary,
        "messages": messages[-5:],  # Keep recent messages
        "token_count": count_tokens(summary) + sum(count_tokens(str(m)) for m in messages[-5:])
    }

def answer_with_memory(state: AgentState) -> dict:
    """Generate answer considering conversation history"""
    # Include summary in context if it exists
    context_prefix = ""
    if state.get("conversation_summary"):
        context_prefix = f"Previous conversation summary: {state['conversation_summary']}\n\n"
    
    # Build search context
    search_context = "\n".join([
        f"{r['content']}" for r in state.get("search_results", [])[:3]
    ])
    
    # Include recent conversation
    recent_messages = state["messages"][-5:] if len(state["messages"]) > 5 else state["messages"]
    
    prompt = f"""{context_prefix}You are helping troubleshoot Kubernetes issues.

Recent conversation:
{recent_messages}

Documentation found:
{search_context}

Current question: {state['question']}

Provide a helpful answer. Reference previous context if relevant."""

    response = llm.invoke(prompt)
    return {"answer": response.content}

# Streaming version
def create_streaming_app():
    """Create app with streaming enabled"""
    graph = create_graph()
    app = graph.compile()
    
    # Invoke with streaming
    def stream_response(question: str):
        inputs = {"question": question, "messages": []}
        
        # Stream with multiple modes
        for chunk in app.stream(inputs, stream_mode=["messages", "updates"]):
            if "messages" in chunk:
                # Token-by-token LLM streaming
                print(chunk["messages"], end="", flush=True)
            elif "updates" in chunk:
                # State updates (progress indicators)
                node = list(chunk["updates"].keys())[0]
                print(f"\n🔄 {node}...", flush=True)
    
    return stream_response
```

---

### SECTION 60: Persistence & LangSmith - "Resumable Sessions"

**Version:** v0.5-persistence-and-tracing

**What to Build:**
1. Add checkpointing with MemorySaver
2. Add LangGraph Store for user preferences (K8s version, cluster info)
3. Enable LangSmith tracing
4. Test resume functionality

**Key New Code:**

```python
from langgraph.checkpoint.memory import MemorySaver
from langgraph.store.memory import InMemoryStore
import os

# Enable LangSmith tracing
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_PROJECT"] = "k8s-troubleshooter"

class AgentState(TypedDict):
    # ... previous fields ...
    user_preferences: dict  # K8s version, cluster context
    past_issues: list       # Historical problems

def load_user_context(state: AgentState, *, store) -> dict:
    """Load user preferences from Store"""
    # Access store via Runtime context
    user_id = "default_user"  # In production, get from auth
    
    # Get user preferences
    prefs = store.get(("preferences", user_id), "k8s_context")
    
    if prefs:
        return {"user_preferences": prefs.value}
    else:
        # Initialize defaults
        default_prefs = {
            "k8s_version": "1.28",
            "cluster_type": "unknown",
            "common_tools": []
        }
        store.put(("preferences", user_id), "k8s_context", default_prefs)
        return {"user_preferences": default_prefs}

def save_issue_to_history(state: AgentState, *, store) -> dict:
    """Save resolved issue to user's history"""
    user_id = "default_user"
    
    issue_record = {
        "question": state["question"],
        "answer": state["answer"],
        "search_performed": state.get("needs_search", False),
        "validated": state.get("is_valid", False)
    }
    
    # Append to history
    history = store.get(("history", user_id), "issues") or {"value": []}
    history["value"].append(issue_record)
    store.put(("history", user_id), "issues", history["value"][-20:])  # Keep last 20
    
    return {"past_issues": history["value"][-5:]}  # Return recent 5

def create_persistent_graph():
    """Create graph with checkpointing and store"""
    
    # Initialize persistence
    checkpointer = MemorySaver()
    store = InMemoryStore()
    
    # Build graph
    graph = StateGraph(AgentState)
    
    # Add all nodes...
    # ... (previous nodes)
    
    graph.add_node("load_context", load_user_context)
    graph.add_node("save_history", save_issue_to_history)
    
    # Flow: Start with loading context
    graph.set_entry_point("load_context")
    graph.add_edge("load_context", "route")
    # ... rest of graph ...
    # End with saving history
    graph.add_edge("validate", "save_history")
    graph.add_edge("save_history", END)
    
    # Compile with persistence
    return graph.compile(checkpointer=checkpointer, store=store)

# Usage with thread_id for session management
def run_with_persistence(question: str, thread_id: str = "session-1"):
    """Run agent with persistent state"""
    app = create_persistent_graph()
    
    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }
    
    result = app.invoke({"question": question}, config=config)
    return result

# Resume example
if __name__ == "__main__":
    # First question
    print("Session 1:")
    run_with_persistence("What is a pod?", thread_id="user-123")
    
    # Continue conversation (remembers context)
    print("\nSession 1 continued:")
    run_with_persistence("How do I troubleshoot a pending pod?", thread_id="user-123")
    
    # Check LangSmith for traces!
    print("\n✅ Check LangSmith at https://smith.langchain.com for execution traces")
```

---

### SECTION 70: Human-in-the-Loop - "Approval-Required Actions"

**Version:** v0.6-human-approval

**What to Build:**
1. Add interrupt before expensive operations (>5 doc searches)
2. Add approval workflow for suggesting kubectl commands
3. Test interrupt/resume with different user responses

**Key New Code:**

```python
from langgraph.types import interrupt

class AgentState(TypedDict):
    # ... previous fields ...
    requires_approval: bool
    approval_context: str
    estimated_cost: float
    suggested_commands: list

def estimate_search_cost(state: AgentState) -> dict:
    """Estimate cost/complexity of search operation"""
    question = state["question"]
    
    # Heuristic: Complex questions need more searches
    complexity_keywords = ["compare", "best practice", "troubleshoot", "debug", "optimize"]
    is_complex = any(kw in question.lower() for kw in complexity_keywords)
    
    estimated_searches = 5 if is_complex else 2
    cost_per_search = 0.02  # Approximate API cost
    total_cost = estimated_searches * cost_per_search
    
    return {
        "estimated_cost": total_cost,
        "requires_approval": total_cost > 0.05  # $0.05 threshold
    }

def check_approval(state: AgentState) -> dict:
    """Request human approval for expensive operations"""
    if state["requires_approval"]:
        approval_msg = f"""
🔔 Approval Required

This troubleshooting query will require approximately {state['estimated_cost']:.2f} in API costs.
Question: {state['question']}

Options:
1. Approve - Continue with full search
2. Modify - Simplify the query
3. Reject - Skip search, provide basic answer

What would you like to do?
"""
        
        # This creates an interrupt - execution pauses here
        human_decision = interrupt(approval_msg)
        
        if human_decision == "reject":
            return {"needs_search": False}
        elif human_decision == "modify":
            # User can modify state here
            return {}  # State will be updated externally
        else:  # approve
            return {}  # Continue normally
    
    return {}  # No approval needed

def suggest_kubectl_commands(state: AgentState) -> dict:
    """Suggest kubectl commands - requires approval before showing"""
    if "kubectl" in state["question"].lower() or "command" in state["question"].lower():
        # Generate kubectl commands based on question
        prompt = f"""Generate kubectl commands for this K8s issue:

Question: {state['question']}
Answer: {state['answer']}

Provide 2-3 relevant kubectl commands with explanations."""

        response = llm.invoke(prompt)
        commands = response.content
        
        # Interrupt for command approval
        approval = interrupt(f"""
⚠️  Generated kubectl commands (review before using):

{commands}

These commands will be shown to the user. Approve?
""")
        
        if approval.lower() == "yes":
            return {"suggested_commands": [commands]}
        else:
            return {"suggested_commands": []}
    
    return {}

# Graph with approval nodes
def create_hitl_graph():
    graph = StateGraph(AgentState)
    
    # ... previous nodes ...
    graph.add_node("estimate_cost", estimate_search_cost)
    graph.add_node("check_approval", check_approval)
    graph.add_node("suggest_commands", suggest_kubectl_commands)
    
    # Flow: Check approval before search
    graph.set_entry_point("load_context")
    graph.add_edge("load_context", "route")
    graph.add_edge("route", "estimate_cost")
    graph.add_edge("estimate_cost", "check_approval")
    
    # After approval, continue with search or direct answer
    graph.add_conditional_edges(
        "check_approval",
        lambda s: "search" if s["needs_search"] else "direct",
        {"search": "search", "direct": "answer_direct"}
    )
    
    # ... rest of graph ...
    
    # Before finishing, suggest commands
    graph.add_edge("validate", "suggest_commands")
    graph.add_edge("suggest_commands", "save_history")
    graph.add_edge("save_history", END)
    
    return graph.compile(checkpointer=MemorySaver(), store=InMemoryStore())
```

---

### SECTION 80: Debugging & Polish - "Production-Ready Agent"

**Version:** v1.0-production-ready

**What to Build:**
1. Comprehensive error handling throughout
2. Input validation
3. Logging and monitoring
4. Documentation and README
5. Testing suite
6. Performance optimizations based on LangSmith traces

**Key New Code:**

```python
import logging
from typing import Optional
import json

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('k8s_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class InputValidator:
    """Validate user inputs"""
    
    @staticmethod
    def validate_question(question: str) -> tuple[bool, Optional[str]]:
        """Validate question format"""
        if not question or not question.strip():
            return False, "Question cannot be empty"
        
        if len(question) > 500:
            return False, "Question too long (max 500 characters)"
        
        # Check for injection attempts (basic)
        suspicious_patterns = ["<script>", "DROP TABLE", "'; --"]
        if any(pattern in question for pattern in suspicious_patterns):
            return False, "Invalid input detected"
        
        return True, None
    
    @staticmethod
    def sanitize_question(question: str) -> str:
        """Clean user input"""
        return question.strip()[:500]

class ErrorHandler:
    """Centralized error handling"""
    
    @staticmethod
    def handle_llm_error(error: Exception, state: dict) -> dict:
        """Handle LLM API errors gracefully"""
        logger.error(f"LLM error: {error}")
        
        if "rate_limit" in str(error).lower():
            return {
                "answer": "⚠️ Rate limit reached. Please try again in a moment.",
                "error": "rate_limit"
            }
        elif "timeout" in str(error).lower():
            return {
                "answer": "⚠️ Request timed out. The question might be too complex. Try simplifying it.",
                "error": "timeout"
            }
        else:
            return {
                "answer": "⚠️ An error occurred. Please try rephrasing your question.",
                "error": str(error)
            }
    
    @staticmethod
    def handle_search_error(error: Exception) -> dict:
        """Handle search tool errors"""
        logger.error(f"Search error: {error}")
        return {
            "search_results": [],
            "answer": "⚠️ Could not search documentation. Providing answer from knowledge base.",
            "error": "search_failed"
        }

# Wrapped nodes with error handling
def safe_search_k8s_docs(state: AgentState) -> dict:
    """Search with error handling"""
    try:
        results = search_tool.invoke(state["search_query"])
        logger.info(f"Search successful: {len(results)} results found")
        return {"search_results": results}
    except Exception as e:
        return ErrorHandler.handle_search_error(e)

def safe_answer_with_search(state: AgentState) -> dict:
    """Generate answer with error handling and retry logic"""
    max_retries = 3
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            context = "\n".join([
                f"{r['content']}" for r in state.get("search_results", [])[:3]
            ])
            
            prompt = f"""You are a Kubernetes expert. Answer this question:

Question: {state['question']}

Documentation:
{context}

Provide a clear, practical answer with kubectl commands when appropriate."""

            response = llm.invoke(prompt)
            logger.info("Answer generated successfully")
            return {"answer": response.content}
            
        except Exception as e:
            retry_count += 1
            logger.warning(f"Answer generation failed (attempt {retry_count}): {e}")
            
            if retry_count >= max_retries:
                return ErrorHandler.handle_llm_error(e, state)
    
    return {"answer": "Failed to generate answer after retries"}

def add_performance_metrics(state: AgentState) -> dict:
    """Add performance tracking"""
    import time
    
    metrics = {
        "search_count": len(state.get("search_results", [])),
        "validation_attempts": len(state.get("validation_attempts", [])),
        "token_count": state.get("token_count", 0),
        "timestamp": time.time()
    }
    
    logger.info(f"Performance metrics: {json.dumps(metrics)}")
    return {"metrics": metrics}

# Production graph with all enhancements
def create_production_graph():
    """Final production-ready graph"""
    
    # Add input validation node
    def validate_input(state: AgentState) -> dict:
        is_valid, error_msg = InputValidator.validate_question(state["question"])
        
        if not is_valid:
            logger.warning(f"Invalid input: {error_msg}")
            return {
                "answer": f"Invalid input: {error_msg}",
                "error": "validation_failed"
            }
        
        sanitized = InputValidator.sanitize_question(state["question"])
        return {"question": sanitized}
    
    graph = StateGraph(AgentState)
    
    # Add all nodes with error handling
    graph.add_node("validate_input", validate_input)
    graph.add_node("load_context", load_user_context)
    graph.add_node("route", route_question)
    graph.add_node("estimate_cost", estimate_search_cost)
    graph.add_node("check_approval", check_approval)
    graph.add_node("search", safe_search_k8s_docs)
    graph.add_node("answer_with_search", safe_answer_with_search)
    graph.add_node("answer_direct", answer_directly)
    graph.add_node("validate", validate_answer)
    graph.add_node("refine", refine_answer)
    graph.add_node("suggest_commands", suggest_kubectl_commands)
    graph.add_node("add_metrics", add_performance_metrics)
    graph.add_node("save_history", save_issue_to_history)
    
    # Build complete flow
    graph.set_entry_point("validate_input")
    graph.add_edge("validate_input", "load_context")
    graph.add_edge("load_context", "route")
    graph.add_edge("route", "estimate_cost")
    graph.add_edge("estimate_cost", "check_approval")
    
    graph.add_conditional_edges(
        "check_approval",
        lambda s: "search" if s.get("needs_search", False) else "direct",
        {"search": "search", "direct": "answer_direct"}
    )
    
    graph.add_edge("search", "answer_with_search")
    graph.add_edge("answer_with_search", "validate")
    graph.add_edge("answer_direct", "validate")
    
    graph.add_conditional_edges(
        "validate",
        should_retry,
        {"retry": "refine", "finish": "suggest_commands"}
    )
    
    graph.add_edge("refine", "validate")
    graph.add_edge("suggest_commands", "add_metrics")
    graph.add_edge("add_metrics", "save_history")
    graph.add_edge("save_history", END)
    
    # Compile with persistence
    return graph.compile(
        checkpointer=MemorySaver(),
        store=InMemoryStore()
    )

# CLI Interface
def main():
    """Production CLI interface"""
    print("🚀 K8s Troubleshooter v1.0 - Production Ready")
    print("=" * 60)
    print("\nEnter your Kubernetes questions. Type 'quit' to exit.\n")
    
    app = create_production_graph()
    thread_id = "cli-session"
    
    while True:
        try:
            question = input("\n❓ Your question: ").strip()
            
            if question.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            if not question:
                continue
            
            config = {"configurable": {"thread_id": thread_id}}
            
            print("\n🔄 Processing...")
            result = app.invoke({"question": question}, config=config)
            
            print(f"\n💡 Answer:\n{result['answer']}")
            
            if result.get("suggested_commands"):
                print(f"\n📝 Suggested commands:\n{result['suggested_commands'][0]}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            print(f"\n⚠️ An error occurred: {e}")
            print("Please try again or report this issue.\n")

if __name__ == "__main__":
    main()
```

---

## DOCUMENTATION FILES TO CREATE

### Root README.md

```markdown
# LangGraph K8s Troubleshooting Agent

A progressive learning project that builds a production-ready Kubernetes troubleshooting agent using LangGraph. This repository accompanies a beginner-friendly curriculum (Sections 10-80) teaching LangGraph concepts through hands-on development.

## 🎯 What You'll Build

A sophisticated AI agent that helps developers troubleshoot Kubernetes and CNCF ecosystem issues by:
- Searching official K8s/CNCF documentation intelligently
- Providing contextual best practices and solutions
- Maintaining conversation memory across sessions
- Self-validating and refining answers
- Requiring human approval for expensive operations
- Suggesting relevant kubectl commands

## 📚 Project Evolution

Each section builds on the previous, creating increasingly sophisticated versions:

- **v0.1 (Section 20)**: Simple Q&A with hardcoded responses
- **v0.2 (Section 30)**: Smart routing + documentation search
- **v0.3 (Section 40)**: Self-correction with validation loops
- **v0.4 (Section 50)**: Conversation memory + streaming
- **v0.5 (Section 60)**: Session persistence + user context
- **v0.6 (Section 70)**: Human-in-the-loop approval flows
- **v1.0 (Section 80)**: Production-ready with full error handling

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- OpenAI API key (for LLM)
- Tavily API key (for web search)
- LangSmith account (optional, for tracing)

### Installation

```bash
# Clone repository
git clone https://github.com/yourusername/langgraph-k8s-troubleshooting-agent.git
cd langgraph-k8s-troubleshooting-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### Running the Agent

```bash
# Start with Section 20 (Hello World)
cd section-20/solution
python agent.py

# Or jump to final version
cd section-80/solution
python agent.py
```

## 📖 Learning Path

### For Students

Follow the sections sequentially:

1. **Section 20**: Foundation - Build your first graph
2. **Section 30**: Add routing and tools
3. **Section 40**: Implement state management
4. **Section 50**: Add memory and streaming
5. **Section 60**: Enable persistence and tracing
6. **Section 70**: Build HITL workflows
7. **Section 80**: Polish to production quality

Each section contains:
- `starter/`: Beginning code with TODOs
- `solution/`: Reference implementation
- `README.md`: Detailed instructions and concepts

### For Instructors

- See `docs/curriculum-outline.md` for complete teaching plan
- Use git branches for section checkpoints
- Assessment rubrics in `docs/assessment-rubric.md`

## 🛠️ Technology Stack

- **LangGraph 1.0+**: Agent orchestration framework
- **LangChain**: LLM and tool integrations
- **OpenAI GPT-4**: Language model
- **Tavily**: Web search for documentation
- **LangSmith**: Observability and tracing
- **LangGraph Studio**: Local debugging

## 📊 Architecture Diagram

```
User Question
      ↓
[Validate Input] → [Load Context] → [Route Decision]
                                           ↓
                          ┌────────────────┴────────────────┐
                          ↓                                  ↓
                    [Search Docs]                    [Answer Directly]
                          ↓                                  ↓
                [Answer with Search] ←──────────────────────┘
                          ↓
                  [Validate Answer]
                          ↓
                    Is Valid? ←──[Refine]─┐
                          ↓                │
                     Yes  │  No (retry)    │
                          ↓                │
                [Suggest Commands]         │
                          ↓                │
                   [Add Metrics]           │
                          ↓                │
                  [Save to History]        │
                          ↓                │
                        END ───────────────┘
```

## 🎓 Key Concepts Covered

- StateGraph construction and compilation
- Conditional routing and edges
- State management with reducers
- Iterative loops and cycles
- Conversation memory and context management
- Checkpointing and persistence
- LangGraph Store for user data
- Human-in-the-loop patterns
- Error handling and graceful degradation
- LangSmith observability
- Production best practices

## 🐛 Debugging

### LangGraph Studio
```bash
langgraph dev
# Open http://localhost:8000 in browser
```

### LangSmith Traces
- Enable: Set `LANGCHAIN_TRACING_V2=true`
- View: https://smith.langchain.com
- Filter by project: "k8s-troubleshooter"

## 🧪 Testing

```bash
# Run tests
pytest tests/

# Run specific section tests
pytest tests/test_section_20.py
```

## 📝 Example Usage

```python
from section_80.solution.agent import create_production_graph

# Create agent
app = create_production_graph()

# Ask a question
config = {"configurable": {"thread_id": "user-123"}}
result = app.invoke({
    "question": "My pod is stuck in Pending state, how do I debug it?"
}, config=config)

print(result["answer"])
# Shows detailed troubleshooting steps with kubectl commands
```

## 🤝 Contributing

This is a learning project, but contributions welcome:
- Bug fixes
- Additional examples
- Documentation improvements
- Additional test cases

## 📄 License

MIT License - See LICENSE file

## 🙏 Acknowledgments

- Built with LangGraph by LangChain
- Curriculum design based on production patterns from Uber, LinkedIn, Klarna
- Documentation search powered by Tavily

## 📧 Support

- GitHub Issues: Report bugs or ask questions
- Discussions: Share your agent customizations
- Community: Join LangChain Discord

---

**Happy Learning! 🚀**

Start with Section 20 and build your way to production-ready AI agents.
```

---

## IMPLEMENTATION INSTRUCTIONS FOR CLAUDE CODE

### Step 1: Initialize Repository
```bash
# Create repo structure
mkdir -p langgraph-k8s-troubleshooting-agent
cd langgraph-k8s-troubleshooting-agent
git init

# Create directory structure
mkdir -p {docs,section-{20,30,40,50,60,70,80}/{starter,solution},tests}

# Create files
touch README.md requirements.txt .env.example .gitignore
touch docs/{curriculum-outline.md,setup-guide.md,troubleshooting.md,assessment-rubric.md}
```

### Step 2: Create Core Files

Create requirements.txt, .env.example, .gitignore, and all documentation files as specified above.

### Step 3: Build Section-by-Section

For each section (20-80):

1. **Create starter code**: Minimal skeleton with TODO comments
2. **Create solution code**: Complete working implementation
3. **Create README**: Section-specific instructions and concepts
4. **Test both versions**: Ensure starter is beginner-friendly, solution works

### Step 4: Create Git Branches

```bash
# Commit section 20
git add section-20/
git commit -m "Section 20: Foundation - Hello World"
git tag section-20-complete

# Create branch for section 30 start (same as section 20 complete)
git checkout -b section-30-start
git checkout main

# Commit section 30
git add section-30/
git commit -m "Section 30: Routing and Tools"
git tag section-30-complete

# Repeat for all sections...
```

### Step 5: Quality Checks

For each section, verify:
- [ ] Starter code runs without errors
- [ ] Starter has clear TODO comments
- [ ] Solution code is fully functional
- [ ] README explains concepts clearly
- [ ] Code follows best practices
- [ ] Error handling included
- [ ] Visualizations work
- [ ] Tests pass

### Step 6: Documentation

Create comprehensive docs/:
- Full curriculum outline (provided earlier)
- Setup guide with prerequisites
- Troubleshooting common issues
- Assessment rubrics

### Step 7: Final Polish

- [ ] All READMEs are clear and typo-free
- [ ] Code is consistently formatted (use Black)
- [ ] All dependencies listed in requirements.txt
- [ ] .env.example has all needed variables
- [ ] Main README is comprehensive
- [ ] Git history is clean
- [ ] All branches created

---

## EXECUTION CHECKLIST

Execute in this order:

1. [ ] Create repository structure
2. [ ] Set up requirements.txt and .env.example
3. [ ] Build Section 20 (starter + solution + README)
4. [ ] Build Section 30 (building on Section 20)
5. [ ] Build Section 40 (building on Section 30)
6. [ ] Build Section 50 (building on Section 40)
7. [ ] Build Section 60 (building on Section 50)
8. [ ] Build Section 70 (building on Section 60)
9. [ ] Build Section 80 (final production version)
10. [ ] Create all git branches and tags
11. [ ] Write all documentation
12. [ ] Test end-to-end
13. [ ] Push to GitHub

---

## SUCCESS CRITERIA

Repository is complete when:

✅ All 7 sections (20-80) have starter and solution code
✅ Each section builds progressively on the previous
✅ All code runs without errors
✅ Documentation is comprehensive
✅ Git branches match section progression
✅ Tests pass
✅ Can follow along from Section 20 → 80 building a working K8s agent
✅ Production version (Section 80) is robust and feature-complete

---

## NOTES FOR CLAUDE CODE

- **Focus on progressive complexity**: Each section should add ONE major concept
- **K8s context**: All examples should use Kubernetes/CNCF terminology
- **Error handling**: Production version must handle failures gracefully
- **Comments**: Extensive comments explaining LangGraph patterns
- **Beginner-friendly**: Starter code should not intimidate beginners
- **Professional quality**: Solution code should be production-grade

**Time Estimate**: 20-30 hours for complete implementation
**Priority**: Get Section 20 working first, then iterate through sections
