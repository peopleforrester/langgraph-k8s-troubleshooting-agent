# Section 30: Routing & Tools - Smart Documentation Search

## Learning Objectives

By the end of this section, you will be able to:
- Integrate external tools (Tavily search) into your agent
- Implement conditional routing logic
- Use conditional edges in LangGraph
- Work with LLMs via LangChain (ChatOpenAI)
- Build multi-path workflows (search vs. direct answer)
- Understand when to use tools vs. hardcoded logic

## Course Narrative

**What you've learned:** In Section 20, you built your first agent with hardcoded answers. You mastered StateGraph basics, nodes, and linear flow.

**What's changing:** Your agent was smart enough to answer questions, but it could only handle what you programmed. Real troubleshooting agents need to search for information and make decisions.

**The breakthrough:** In this section, you'll add two game-changing capabilities:
1. **Conditional routing** - Your graph can branch! Different questions take different paths.
2. **Real tools** - Web search (Tavily) and LLM reasoning (GPT-4) make your agent truly intelligent.

**Why it matters:** This is where agents become powerful. Instead of `if/else` statements, you're building a system that decides what to do based on the question.

**The progression:**
- ✅ **Section 20:** Linear graph with hardcoded logic
- **Section 30 (now):** Branching graph with real tools
- **Next:** Debugging, memory, production features

Your agent just leveled up.

## The Challenge

Upgrade the K8s Troubleshooter from Section 20 to intelligently decide when to search documentation vs. answer directly, and use an LLM to generate contextual answers from search results.

## What You'll Build

**K8s Troubleshooter v0.2** - A smart agent with:
- **Routing logic**: Decides if question needs documentation search
- **Web search**: Searches K8s/CNCF docs using Tavily
- **LLM integration**: Generates answers from search results using GPT-4o-mini
- **Two paths**: Simple questions → direct answer, Complex questions → search → LLM answer
- **Conditional edges**: Graph branches based on question complexity

## Prerequisites

- Completed Section 20
- API keys for OpenAI and Tavily (see `docs/setup-guide.md`)
- Updated `.env` file with API keys

## Getting Started

### 1. Set Up API Keys

Ensure your `.env` file has:
```bash
OPENAI_API_KEY=sk-your-key-here
TAVILY_API_KEY=tvly-your-key-here
```

### 2. Key New Concepts

#### Conditional Edges

Conditional edges let your graph branch based on state:

```python
def route_decision(state: AgentState) -> Literal["search", "direct"]:
    return "search" if state["needs_search"] else "direct"

graph.add_conditional_edges(
    "route",
    route_decision,
    {
        "search": "search_node",
        "direct": "answer_node"
    }
)
```

#### Tool Integration

External tools extend your agent's capabilities:

```python
from langchain_community.tools.tavily_search import TavilySearchResults

search_tool = TavilySearchResults(
    max_results=3,
    include_domains=["kubernetes.io", "cncf.io"]
)

results = search_tool.invoke("Kubernetes troubleshooting")
```

#### LLM Integration

Use LLMs to process information and generate responses:

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
response = llm.invoke("Your prompt here")
answer = response.content
```

### 3. Implementation Steps

#### Step 1: Expand State Schema

Add fields for routing and search:

```python
class AgentState(TypedDict):
    question: str
    answer: str
    search_query: str        # NEW: Query to search for
    search_results: list      # NEW: Search results
    needs_search: bool        # NEW: Routing flag
```

#### Step 2: Initialize Tools

```python
search_tool = TavilySearchResults(
    max_results=3,
    search_depth="advanced",
    include_domains=["kubernetes.io", "cncf.io"]
)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
```

#### Step 3: Create Routing Node

Decide if question needs search:

```python
def route_question(state: AgentState) -> dict:
    question = state["question"].lower()

    # Simple questions: "what is a pod?"
    simple_keywords = ["what is", "define", "explain"]
    basic_concepts = ["pod", "service", "deployment"]

    is_simple = any(kw in question for kw in simple_keywords)
    is_basic = any(concept in question for concept in basic_concepts)

    if is_simple and is_basic:
        return {"needs_search": False}
    else:
        search_query = f"Kubernetes {state['question']}"
        return {"needs_search": True, "search_query": search_query}
```

#### Step 4: Create Search Node

```python
def search_k8s_docs(state: AgentState) -> dict:
    try:
        results = search_tool.invoke(state["search_query"])
        return {"search_results": results}
    except Exception as e:
        return {"search_results": [], "answer": f"Search failed: {e}"}
```

#### Step 5: Create LLM Answer Node

```python
def answer_with_search(state: AgentState) -> dict:
    # Extract content from search results
    context = "\n\n".join([
        f"{r['content']}" for r in state["search_results"][:3]
    ])

    # Build prompt
    prompt = f"""You are a Kubernetes expert. Answer using the docs.

Question: {state['question']}

Documentation:
{context}

Provide a clear answer with kubectl commands when appropriate."""

    response = llm.invoke(prompt)
    return {"answer": response.content}
```

#### Step 6: Build Graph with Conditional Edges

```python
def create_graph():
    graph = StateGraph(AgentState)

    # Add nodes
    graph.add_node("route", route_question)
    graph.add_node("search", search_k8s_docs)
    graph.add_node("answer_with_search", answer_with_search)
    graph.add_node("answer_direct", answer_directly)

    # Entry point
    graph.set_entry_point("route")

    # Conditional routing
    graph.add_conditional_edges(
        "route",
        route_decision,
        {"search": "search", "direct": "answer_direct"}
    )

    # Paths to END
    graph.add_edge("search", "answer_with_search")
    graph.add_edge("answer_with_search", END)
    graph.add_edge("answer_direct", END)

    return graph.compile()
```

### 4. Graph Flow

```
                    [START]
                       ↓
                   [route]
                       ↓
           ┌───────────┴───────────┐
           ↓                       ↓
    needs_search=False      needs_search=True
           ↓                       ↓
    [answer_direct]           [search]
           ↓                       ↓
           ↓              [answer_with_search]
           ↓                       ↓
           └───────────┬───────────┘
                       ↓
                     [END]
```

## Testing Your Agent

### Manual Testing

```bash
cd section_30/solution
python agent.py
```

Test with:
- Simple: "What is a pod?" → Should answer directly
- Complex: "How do I troubleshoot CrashLoopBackOff?" → Should search

### Automated Testing

**Run Section 30 Tests:**

```bash
# From project root
python -m unittest tests.test_section_30 -v

# Or with uv
uv run python -m unittest tests.test_section_30 -v
```

**Expected Output:**
```
test_agent_state_structure ... ok
test_answer_directly ... ok
test_answer_with_search ... ok
test_create_graph_function_exists ... ok
test_graph_compiles ... ok
test_graph_execution_direct_path ... ok
test_graph_execution_search_path ... ok
test_route_decision_function ... ok
test_route_question_complex ... ok
test_route_question_simple ... ok
test_search_k8s_docs ... ok
----------------------------------------------------------------------
Ran 11 tests in 1.2s

OK
```

**What These Tests Validate:**
- ✅ Extended `AgentState` with routing fields
- ✅ Routing logic correctly categorizes questions
- ✅ Search functionality integrates properly
- ✅ LLM generates answers from search results
- ✅ Both execution paths (direct and search) work
- ✅ Graph compiles with conditional edges

**If tests fail**, see:
- Error messages for specific issues
- `tests/README.md` for debugging guide
- `solution/agent.py` for reference implementation

All 11 tests should pass.

## Success Criteria

- ✅ Routes simple questions to direct answer
- ✅ Routes complex questions to search path
- ✅ Successfully searches K8s documentation
- ✅ LLM generates contextual answers from search results
- ✅ Graph has conditional edges
- ✅ All tests pass
- ✅ Both paths (search/direct) work correctly

## Common Issues

### Problem: "No module named 'dotenv'"

**Solution:**
```bash
uv pip install python-dotenv langchain-community langchain-openai tavily-python
```

### Problem: "Did not find tavily_api_key"

**Solution:** Add to `.env`:
```
TAVILY_API_KEY=tvly-your-key-here
```

### Problem: "Did not find openai_api_key"

**Solution:** Add to `.env`:
```
OPENAI_API_KEY=sk-your-key-here
```

### Problem: Expensive API calls during testing

**Solution:** Tests mock the APIs. For manual testing, use GPT-4o-mini (cheaper).

## Understanding the Flow

1. **User asks question** → Initial state created
2. **Route node** → Analyzes question complexity
3. **Routing decision**:
   - Simple + Basic → `answer_direct` path
   - Complex/Specific → `search` path
4. **Search path**: search → answer_with_search → END
5. **Direct path**: answer_direct → END

## What's Next?

In **Section 40**, we'll add:
- Self-validation of answers
- Iterative refinement loops
- Retry logic with max attempts
- LangGraph Studio debugging

## Additional Practice

Try enhancing your agent:

1. **Better routing**: Use LLM to classify questions
2. **More domains**: Add docs.docker.com, prometheus.io
3. **Fallback chain**: Try direct → search → web if still no answer
4. **Caching**: Store search results to avoid repeated searches

## Troubleshooting

- Check API keys are in `.env`
- Verify Tavily free tier limit (1,000 searches/month)
- Monitor OpenAI costs (GPT-4o-mini is ~$0.15/1M tokens)
- Use LangSmith to trace API calls (optional)

## Resources

- [Tavily Documentation](https://docs.tavily.com/)
- [LangChain ChatOpenAI](https://python.langchain.com/docs/integrations/chat/openai)
- [Conditional Edges in LangGraph](https://langchain-ai.github.io/langgraph/concepts/#conditional-edges)

---

**Ready to build?** Open `starter/agent.py` and implement routing and search! Check the solution if you get stuck.

Good luck! 🚀
