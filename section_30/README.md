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

## 📍 Your Learning Journey

```
✅ Section 10: Setup & Foundation
✅ Section 20: Foundation
👉 Section 30: Routing & Tools (You are here!)
⏭️ Section 40: Self-Correction
⏭️ Section 50: Memory & Streaming
⏭️ Section 60: Persistence
⏭️ Section 70: Human-in-the-Loop
⏭️ Section 80: Production Mastery
```

**Progress**: 🟩🟩⬜⬜⬜⬜⬜⬜ (2/8 sections complete)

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

### Building On Section 20

This section extends concepts from Section 20. You should be comfortable with:

- **StateGraph construction** (Section 20) - We'll add conditional edges to your graph
- **Node functions** (Section 20) - You'll write new nodes for routing and searching
- **State schema with TypedDict** (Section 20) - We'll add new fields like `needs_search` and `search_results`
- **Graph compilation and invocation** (Section 20) - Same pattern, more complex graph

**New in this section:**
- Conditional routing (graphs can branch!)
- External tool integration (Tavily search)
- LLM integration via LangChain (ChatOpenAI)

💡 **If Section 20 concepts aren't clear**, review `section_20/README.md` before continuing.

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

---

## 🎯 Routing Deep Dive

Routing is the **decision-making core** of your agent. Let's explore different routing strategies and when to use each.

### Keyword-Based Routing (Current Implementation)

The starter code uses keyword matching:

```python
def route_question(state: AgentState) -> dict:
    question = state["question"].lower()

    # Keywords that suggest complexity
    complex_keywords = [
        "troubleshoot", "debug", "error", "crash",
        "not working", "failed", "issue"
    ]

    # Keywords for basic concepts
    basic_keywords = ["what is", "define", "explain"]

    needs_search = any(kw in question for kw in complex_keywords)
    is_basic = any(kw in question for kw in basic_keywords)

    return {"needs_search": needs_search and not is_basic}
```

**Pros**:
- ⚡ Fast (no API calls)
- 💰 Free (no LLM cost)
- 🎯 Predictable behavior
- ✅ Good for known patterns

**Cons**:
- ❌ Limited to predefined patterns
- ❌ Can't handle nuanced questions
- ❌ Requires manual keyword maintenance

**Best for**: Well-defined domains with predictable question patterns.

---

### LLM-Based Routing (Advanced)

Use an LLM to classify questions:

```python
def route_question_with_llm(state: AgentState) -> dict:
    """Use LLM to intelligently classify question complexity."""
    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    prompt = f"""Classify this Kubernetes question as SIMPLE or COMPLEX:

Question: {state['question']}

SIMPLE: Basic definitions, "what is X", conceptual questions
COMPLEX: Troubleshooting, debugging, "how to fix", specific errors

Respond with only: SIMPLE or COMPLEX"""

    response = llm.invoke(prompt)
    classification = response.content.strip().upper()

    return {"needs_search": classification == "COMPLEX"}
```

**Pros**:
- ✅ Handles nuanced questions
- ✅ Adapts to context
- ✅ No manual keyword maintenance
- ✅ Better accuracy for edge cases

**Cons**:
- 💰 Costs ~$0.15 per 1M tokens
- ⏱️ Slower (~500ms latency)
- 🎲 Less predictable
- 🔑 Requires API key

**Best for**: Production systems with budget for LLM calls, complex domains.

---

### Hybrid Routing (Production Pattern)

Combine both approaches:

```python
def route_question_hybrid(state: AgentState) -> dict:
    """Fast keyword check first, LLM for ambiguous cases."""
    question = state["question"].lower()

    # Fast path: obvious cases
    if any(kw in question for kw in ["what is", "define"]):
        return {"needs_search": False}

    if any(kw in question for kw in ["crashloopbackoff", "oomkilled"]):
        return {"needs_search": True}

    # Ambiguous: use LLM
    return route_question_with_llm(state)
```

**Best of both worlds**: Fast for 80% of cases, intelligent for edge cases.

---

### When to Use Each Strategy

| Scenario | Strategy | Why |
|----------|----------|-----|
| Prototype/MVP | Keyword | Fast to build, no cost |
| Well-defined domain | Keyword | Predictable patterns |
| Open-ended questions | LLM | Handles nuance |
| Production (high traffic) | Hybrid | Cost-effective + accurate |
| Tight budget | Keyword | Zero cost |
| Latency-sensitive | Keyword | No API latency |

---

### Routing Decision Visualization

Use LangGraph Studio to see routing in action:

1. **Open Studio**: `langgraph dev`
2. **Select section_30 graph**
3. **Run test questions**:
   - "What is a pod?" → Watch it route to `answer_direct`
   - "How do I debug CrashLoopBackOff?" → Watch it route to `search`
4. **Inspect state**: See `needs_search` field at each step

**Studio shows you**:
- Which path was chosen
- Why (inspect `needs_search` boolean)
- State at each node
- Timing for each step

---

## 🛠️ Tool Integration Patterns

Tools make your agent powerful. But when should you use them?

### When to Use External Tools vs Hardcoded Logic

**Use hardcoded responses when**:
- ✅ Answer is static (definitions, facts)
- ✅ You control the knowledge (internal docs)
- ✅ Speed matters (no API latency)
- ✅ Cost matters (no API charges)

**Use external tools when**:
- ✅ Knowledge changes frequently (latest K8s docs)
- ✅ Answer requires current information
- ✅ You don't have the data
- ✅ Domain is too large to hardcode

**Example decision**:
```python
# "What is a pod?" → Hardcode (definition won't change)
# "What's new in Kubernetes 1.31?" → Tool (need current info)
# "How to troubleshoot OOMKilled?" → Tool (complex, needs docs)
```

---

### Tool Selection: Tavily vs Alternatives

**Why Tavily?**
- ✅ Designed for AI agents (structured output)
- ✅ Filters noise (returns relevant content)
- ✅ Free tier: 1,000 searches/month
- ✅ Fast (~1-2 second response)
- ✅ LangChain integration

**Alternatives**:

| Tool | Use Case | Cost |
|------|----------|------|
| **Tavily** | General web search | $1/1K searches |
| **Google Search API** | Broader results | $5/1K queries |
| **Bing Search** | Microsoft ecosystem | $7/1K queries |
| **Custom scraper** | Specific sites | Infrastructure cost |

**For K8s troubleshooting**: Tavily is ideal because it:
- Finds official docs (kubernetes.io)
- Returns clean, relevant text
- Handles technical queries well

---

### Tool Error Handling

Always handle tool failures gracefully:

```python
def search_k8s_docs(state: AgentState) -> dict:
    """Search with error handling."""
    try:
        search_tool = TavilySearchResults(max_results=3)
        results = search_tool.invoke(state["search_query"])
        return {"search_results": results}

    except Exception as e:
        # Don't crash - return helpful error
        return {
            "search_results": [],
            "answer": f"Search temporarily unavailable. Please try: kubectl docs for {state['search_query']}"
        }
```

**Why this matters**: Production agents can't crash on API failures.

---

### Tool Rate Limiting

**Tavily free tier**: 1,000 searches/month

**Strategies to stay under limit**:

1. **Cache results** (Section 50):
   ```python
   # Don't search twice for same question
   if question in cache:
       return cache[question]
   ```

2. **Route intelligently**: Don't search for basic questions

3. **Batch similar questions**: Group related searches

4. **Monitor usage**:
   ```python
   import os
   SEARCH_COUNT = 0

   def search_with_tracking(query):
       global SEARCH_COUNT
       SEARCH_COUNT += 1
       if SEARCH_COUNT > 900:  # Warn at 90%
           print("⚠️ Approaching search limit!")
       # ... do search
   ```

---

## 🐛 Debugging Routing Decisions

Your agent routed wrong? Here's how to debug.

### Why Did It Route This Way?

**Debug pattern**:
```python
def route_question(state: AgentState) -> dict:
    question = state["question"].lower()

    # Log routing logic
    print(f"🔍 Routing: {question}")

    needs_search = any(kw in question for kw in complex_keywords)

    # Show decision
    print(f"  → needs_search: {needs_search}")
    print(f"  → Matched keywords: {[kw for kw in complex_keywords if kw in question]}")

    return {"needs_search": needs_search}
```

**What you'll see**:
```
🔍 Routing: how do i troubleshoot crashloopbackoff?
  → needs_search: True
  → Matched keywords: ['troubleshoot']
```

---

### Using Studio to Inspect Routing

**Studio is your routing microscope**:

1. **Run a question**: "How do pods communicate?"
2. **Click the `route` node**
3. **Inspect output**:
   ```json
   {
     "needs_search": true,
     "search_query": "Kubernetes pod communication"
   }
   ```
4. **Check conditional edge**: Did it go to `search` or `answer_direct`?

**Pro tip**: Run the same question with different routing logic to compare.

---

### Common Routing Mistakes

**Mistake 1: Too aggressive routing**
```python
# ❌ Everything triggers search
needs_search = "kubernetes" in question  # Too broad!
```

**Fix**: Be specific about what needs search.

**Mistake 2: Case sensitivity**
```python
# ❌ Won't match "TROUBLESHOOT"
if "troubleshoot" in question:
```

**Fix**: `question.lower()`

**Mistake 3: Typos break routing**
```python
# ❌ User types "trobbleshoot"
if "troubleshoot" in question:
```

**Fix**: Use fuzzy matching or multiple spellings.

---

### Testing Routing Logic

**Create test cases**:
```python
test_cases = [
    ("What is a pod?", False),  # Should NOT search
    ("How to debug CrashLoopBackOff?", True),  # Should search
    ("Explain deployments", False),
    ("Pod keeps restarting", True),
]

for question, expected_search in test_cases:
    state = {"question": question}
    result = route_question(state)

    if result["needs_search"] != expected_search:
        print(f"❌ FAIL: {question}")
        print(f"   Expected: {expected_search}, Got: {result['needs_search']}")
    else:
        print(f"✅ PASS: {question}")
```

**Run these before every commit!**

---

## ⚡ Performance Considerations

Speed and cost matter in production.

### Tool Call Overhead

**Timing breakdown**:
```
Simple question (no search):
- Route: ~5ms
- Answer directly: ~10ms
- Total: ~15ms ✅ Fast!

Complex question (with search):
- Route: ~5ms
- Search (Tavily): ~1500ms 🐌
- LLM answer: ~800ms
- Total: ~2305ms
```

**Insight**: Search adds ~2 seconds. Design UX accordingly (show loading spinner).

---

### API Rate Limits

**Know your limits**:

| Service | Free Tier | Rate Limit |
|---------|-----------|------------|
| **Tavily** | 1,000 searches/month | ~33/day |
| **OpenAI (GPT-4o-mini)** | Pay-as-you-go | 500 RPM |
| **OpenAI (GPT-4)** | Pay-as-you-go | 10,000 RPM |

**What happens when you hit limits**:
- Tavily: HTTP 429 error
- OpenAI: RateLimitError exception

**Solution**: Implement backoff (covered in Section 80).

---

### Caching Strategies

**Cache search results** (you'll implement this in Section 50):

```python
search_cache = {}

def search_with_cache(query):
    if query in search_cache:
        print("💾 Using cached result")
        return search_cache[query]

    result = tavily_search(query)
    search_cache[query] = result
    return result
```

**Savings**: If 20% of questions repeat, save 20% of searches!

---

### Cost Optimization

**Monthly cost estimate** (1,000 queries):

```
Routing (keyword): $0 ✅
or
Routing (LLM): ~$0.15 (gpt-4o-mini)

Search (50% of questions): $0.50 (500 searches × $1/1K)

Answers (LLM): ~$1.50 (1K answers × ~500 tokens × $0.15/1M)

Total: ~$2/month for 1,000 queries ✅ Cheap!
```

**Optimization tips**:
1. Use keyword routing (free)
2. Use GPT-4o-mini not GPT-4 (10x cheaper)
3. Cache frequent questions
4. Reduce search results: `max_results=3` instead of `5`

---

## 🚀 Advanced Exercise: Custom Routing

**Challenge**: Implement a three-way router.

### Requirements

Instead of binary (search/direct), route to:
1. **Direct answer**: Basic questions
2. **Search docs**: Technical questions
3. **Ask human**: Dangerous operations

### Implementation

```python
from typing import Literal

def route_three_way(state: AgentState) -> Literal["direct", "search", "human"]:
    """Three-way routing logic."""
    question = state["question"].lower()

    # Dangerous operations need human approval
    dangerous = ["delete", "remove", "destroy", "terminate"]
    if any(word in question for word in dangerous):
        return "human"

    # Complex technical questions need docs
    complex = ["troubleshoot", "debug", "error", "failed"]
    if any(word in question for word in complex):
        return "search"

    # Everything else: direct answer
    return "direct"

# Update your graph:
graph.add_conditional_edges(
    "route",
    route_three_way,
    {
        "direct": "answer_direct",
        "search": "search",
        "human": "ask_human_approval"  # You'll build this in Section 70!
    }
)
```

### Test Cases

```python
assert route_three_way({"question": "What is a pod?"}) == "direct"
assert route_three_way({"question": "Pod keeps crashing"}) == "search"
assert route_three_way({"question": "Delete all pods"}) == "human"
```

### Bonus Challenges

1. **LLM routing**: Use GPT-4o-mini to classify questions into 3 categories
2. **Confidence scores**: Return routing confidence (0-100%)
3. **Fallback chain**: Try direct → search → human if still unsure
4. **A/B testing**: Compare keyword vs LLM routing accuracy

---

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
