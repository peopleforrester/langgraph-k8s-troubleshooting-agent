# Troubleshooting Guide - LangGraph K8s Troubleshooting Agent

This guide covers common issues and their solutions organized by category.

---

## Installation Issues

### Problem: `ModuleNotFoundError: No module named 'langgraph'`

**Symptoms**:
```
ImportError: No module named 'langgraph'
```

**Solutions**:
1. Ensure virtual environment is activated:
   ```bash
   source venv/bin/activate  # macOS/Linux
   venv\Scripts\activate     # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Verify installation:
   ```bash
   pip list | grep langgraph
   ```

---

### Problem: Python Version Too Old

**Symptoms**:
```
ERROR: Package requires Python >=3.10
```

**Solutions**:
1. Check your Python version:
   ```bash
   python --version
   ```
2. Install Python 3.10 or higher from [python.org](https://python.org)
3. Create a new virtual environment with the correct version:
   ```bash
   python3.10 -m venv venv
   ```

---

### Problem: Package Conflicts

**Symptoms**:
```
ERROR: Cannot install package due to conflicts
```

**Solutions**:
1. Create a fresh virtual environment:
   ```bash
   rm -rf venv
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Or use `uv` for better dependency resolution:
   ```bash
   pip install uv
   uv pip install -r requirements.txt
   ```

---

## API Key Issues

### Problem: OpenAI API Key Not Working

**Symptoms**:
```
AuthenticationError: Invalid API key
```

**Solutions**:
1. Verify key format (should start with `sk-`):
   ```bash
   echo $OPENAI_API_KEY
   ```
2. Check `.env` file has no quotes around the key:
   ```bash
   # WRONG
   OPENAI_API_KEY="sk-..."

   # RIGHT
   OPENAI_API_KEY=sk-...
   ```
3. Reload environment variables:
   ```bash
   # Restart your terminal or:
   source .env
   ```
4. Test the key:
   ```python
   from dotenv import load_dotenv
   import os
   load_dotenv()
   print(os.getenv("OPENAI_API_KEY"))
   ```

---

### Problem: Tavily API Key Not Working

**Symptoms**:
```
TavilyError: Invalid API key
```

**Solutions**:
1. Verify key format (should start with `tvly-`):
   ```bash
   echo $TAVILY_API_KEY
   ```
2. Check you haven't exceeded free tier (1,000 searches/month)
3. Generate a new key at [tavily.com](https://tavily.com)

---

### Problem: LangSmith Tracing Not Working

**Symptoms**:
- No traces appearing in LangSmith
- No errors, but tracing seems inactive

**Solutions**:
1. Verify environment variables are set:
   ```bash
   echo $LANGCHAIN_TRACING_V2
   echo $LANGCHAIN_API_KEY
   ```
2. Ensure tracing is enabled in `.env`:
   ```bash
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=ls-your-key-here
   LANGCHAIN_PROJECT=k8s-troubleshooter
   ```
3. Check your LangSmith quota (free tier: 5,000 traces/month)
4. View traces at: https://smith.langchain.com

---

## Graph Execution Issues

### Problem: Graph Doesn't Compile

**Symptoms**:
```
ValueError: Graph is missing required nodes/edges
```

**Solutions**:
1. Verify all nodes are added before compiling:
   ```python
   graph.add_node("node_name", node_function)
   ```
2. Ensure entry point is set:
   ```python
   graph.set_entry_point("node_name")
   ```
3. Check for missing edges:
   ```python
   graph.add_edge("from_node", "to_node")
   ```
4. Visualize the graph to debug:
   ```python
   app.get_graph().draw_mermaid_png()
   ```

---

### Problem: Infinite Loop in Graph

**Symptoms**:
- Graph never terminates
- Process hangs indefinitely
- Max recursion depth exceeded

**Solutions**:
1. Add max attempt counter:
   ```python
   def should_continue(state):
       if state.get("attempts", 0) >= 3:
           return "finish"
       return "retry"
   ```
2. Check conditional edges have all possible paths:
   ```python
   graph.add_conditional_edges(
       "node",
       routing_function,
       {"option1": "next_node", "option2": END}  # Don't forget END!
   )
   ```
3. Use LangGraph Studio to visualize execution:
   ```bash
   langgraph dev
   ```

---

### Problem: State Not Updating

**Symptoms**:
- Node runs but state doesn't change
- Previous values persist

**Solutions**:
1. Ensure node function returns a dict:
   ```python
   def my_node(state):
       return {"field": new_value}  # Must return dict!
   ```
2. Check field names match state schema:
   ```python
   class AgentState(TypedDict):
       field_name: str  # Must match exactly
   ```
3. For reducers, use proper annotation:
   ```python
   from typing import Annotated
   from langgraph.graph.message import add_messages

   messages: Annotated[list, add_messages]
   ```

---

## LLM and Tool Issues

### Problem: Rate Limit Exceeded

**Symptoms**:
```
RateLimitError: You exceeded your rate limit
```

**Solutions**:
1. Add delays between requests:
   ```python
   import time
   time.sleep(1)  # Wait 1 second
   ```
2. Implement exponential backoff:
   ```python
   from tenacity import retry, stop_after_attempt, wait_exponential

   @retry(stop=stop_after_attempt(3), wait=wait_exponential())
   def call_llm(prompt):
       return llm.invoke(prompt)
   ```
3. Use GPT-4o-mini (higher rate limits, lower cost)
4. Check your OpenAI usage at platform.openai.com

---

### Problem: Search Returns No Results

**Symptoms**:
- Tavily search returns empty list
- No documentation found

**Solutions**:
1. Verify search query is not empty:
   ```python
   if not search_query:
       return {"error": "Empty search query"}
   ```
2. Check domain filters:
   ```python
   TavilySearchResults(
       include_domains=["kubernetes.io", "cncf.io"]  # Not too restrictive
   )
   ```
3. Broaden the search query:
   ```python
   query = f"Kubernetes {user_question}"  # Add context
   ```
4. Check Tavily quota (1,000 searches/month free)

---

### Problem: LLM Responses Are Poor Quality

**Symptoms**:
- Generic or unhelpful answers
- Missing important details
- Hallucinations

**Solutions**:
1. Improve prompt engineering:
   ```python
   prompt = f"""You are a Kubernetes expert. Answer this question:

   Question: {question}

   Documentation: {search_results}

   Provide specific kubectl commands and practical examples."""
   ```
2. Add validation and refinement (Section 40)
3. Increase temperature for creativity or decrease for consistency:
   ```python
   llm = ChatOpenAI(temperature=0)  # More deterministic
   ```
4. Switch to a better model (GPT-4 instead of GPT-3.5)

---

## Memory and Persistence Issues

### Problem: Conversation Context Not Maintained

**Symptoms**:
- Agent forgets previous messages
- No continuity between turns

**Solutions**:
1. Ensure `add_messages` reducer is used:
   ```python
   from langgraph.graph.message import add_messages

   messages: Annotated[list, add_messages]
   ```
2. Pass messages in state:
   ```python
   result = app.invoke({"messages": conversation_history})
   ```
3. Check memory isn't being truncated too aggressively

---

### Problem: Checkpointing Not Working

**Symptoms**:
- State doesn't persist between runs
- Sessions don't resume

**Solutions**:
1. Verify checkpointer is passed to compile:
   ```python
   from langgraph.checkpoint.memory import MemorySaver

   checkpointer = MemorySaver()
   app = graph.compile(checkpointer=checkpointer)
   ```
2. Use consistent thread_id:
   ```python
   config = {"configurable": {"thread_id": "session-123"}}
   app.invoke(inputs, config=config)  # Same thread_id for same session
   ```
3. For production, use persistent checkpointer (Redis, Postgres)

---

### Problem: Store Not Saving Data

**Symptoms**:
- User preferences not persisting
- Historical data lost

**Solutions**:
1. Verify store is passed to compile:
   ```python
   from langgraph.store.memory import InMemoryStore

   store = InMemoryStore()
   app = graph.compile(checkpointer=checkpointer, store=store)
   ```
2. Access store in node functions:
   ```python
   def my_node(state: AgentState, *, store):
       data = store.get(("namespace", "key"), "field")
       store.put(("namespace", "key"), "field", new_data)
   ```
3. Use proper namespace and key structure

---

## Human-in-the-Loop Issues

### Problem: Interrupt Not Triggering

**Symptoms**:
- No interruption occurs
- Agent continues without approval

**Solutions**:
1. Verify interrupt is imported and called:
   ```python
   from langgraph.types import interrupt

   decision = interrupt("Approval required?")
   ```
2. Check condition logic:
   ```python
   if state["requires_approval"]:  # Make sure this evaluates to True
       decision = interrupt("...")
   ```
3. Use proper config for resuming:
   ```python
   app.invoke(inputs, config=config)  # Must use same config
   ```

---

### Problem: Can't Resume After Interrupt

**Symptoms**:
```
ValueError: Cannot resume - no checkpoint found
```

**Solutions**:
1. Use same thread_id when resuming:
   ```python
   config = {"configurable": {"thread_id": "same-id-as-before"}}
   app.invoke(updated_state, config=config)
   ```
2. Ensure checkpointer is configured
3. Don't create a new app instance between interrupt and resume

---

## Visualization Issues

### Problem: Can't Generate Graph PNG

**Symptoms**:
```
ImportError: Graphviz not found
```

**Solutions**:
1. Install graphviz system package:
   ```bash
   # macOS
   brew install graphviz

   # Ubuntu/Debian
   sudo apt-get install graphviz

   # Windows
   # Download from https://graphviz.org/download/
   ```
2. Install Python package:
   ```bash
   pip install graphviz
   ```
3. Alternative: Use mermaid format:
   ```python
   print(app.get_graph().draw_mermaid())
   ```

---

### Problem: LangGraph Studio Won't Start

**Symptoms**:
```
Error: Could not start LangGraph Studio
```

**Solutions**:
1. Check port 8000 is available:
   ```bash
   lsof -i :8000  # macOS/Linux
   netstat -ano | findstr :8000  # Windows
   ```
2. Try a different port:
   ```bash
   langgraph dev --port 8001
   ```
3. Ensure you're in the project root directory
4. Check langgraph-studio is installed:
   ```bash
   pip install langgraph-studio
   ```

---

## Performance Issues

### Problem: Agent is Too Slow

**Symptoms**:
- Responses take >30 seconds
- High API costs

**Solutions**:
1. Use faster/cheaper models:
   ```python
   llm = ChatOpenAI(model="gpt-4o-mini")  # Much faster than GPT-4
   ```
2. Reduce search results:
   ```python
   search_tool = TavilySearchResults(max_results=3)  # Fewer results
   ```
3. Cache search results:
   ```python
   # Store search results in state to avoid re-searching
   ```
4. Limit validation attempts:
   ```python
   max_attempts = 2  # Instead of 3
   ```
5. Use streaming for better perceived performance:
   ```python
   for chunk in app.stream(inputs):
       print(chunk, end="", flush=True)
   ```

---

### Problem: High API Costs

**Symptoms**:
- OpenAI bills higher than expected
- Exceeded budget

**Solutions**:
1. Switch to GPT-4o-mini (10x cheaper)
2. Use LangSmith to identify expensive calls
3. Implement caching for repeated queries
4. Reduce context window size:
   ```python
   # Keep only recent messages
   messages = messages[-10:]
   ```
5. Set max tokens limit:
   ```python
   llm = ChatOpenAI(max_tokens=500)
   ```

---

## Testing Issues

### Problem: Tests Failing

**Symptoms**:
```
AssertionError: Expected X but got Y
```

**Solutions**:
1. Read the error message carefully
2. Check test expectations match implementation
3. Run tests in verbose mode:
   ```bash
   pytest -v tests/
   ```
4. Run single test for debugging:
   ```bash
   pytest tests/test_section_20.py::test_specific_function -v
   ```
5. Use pytest debugging:
   ```bash
   pytest --pdb tests/
   ```

---

### Problem: Can't Mock LLM Calls

**Symptoms**:
- Tests make real API calls
- Tests are slow/expensive

**Solutions**:
1. Use pytest fixtures to mock:
   ```python
   from unittest.mock import Mock

   @pytest.fixture
   def mock_llm(monkeypatch):
       mock = Mock()
       mock.invoke.return_value.content = "Mocked response"
       monkeypatch.setattr("module.llm", mock)
       return mock
   ```
2. Use environment variable for test mode:
   ```python
   if os.getenv("TESTING") == "true":
       # Use mock LLM
   ```

---

## Common Error Messages

### `TypeError: 'NoneType' object is not subscriptable`
**Cause**: Node function returned None instead of dict
**Fix**: Always return a dict from node functions

### `KeyError: 'field_name'`
**Cause**: Accessing field that doesn't exist in state
**Fix**: Use `.get()` or check field exists first

### `RecursionError: maximum recursion depth exceeded`
**Cause**: Infinite loop in graph
**Fix**: Add max attempt counter and exit condition

### `ValidationError: 1 validation error for AgentState`
**Cause**: State field type mismatch
**Fix**: Ensure returned values match TypedDict types

---

## Getting More Help

If your issue isn't covered here:

1. **Check LangGraph Documentation**: https://langchain-ai.github.io/langgraph/
2. **Search GitHub Issues**: https://github.com/langchain-ai/langgraph/issues
3. **LangChain Discord**: Join the community
4. **Stack Overflow**: Tag with `langgraph` and `langchain`
5. **Create an Issue**: In this repository with:
   - Error message
   - Steps to reproduce
   - Your environment (OS, Python version, package versions)
   - Relevant code snippet

---

## Debugging Tips

### Enable Verbose Logging

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Print State Between Nodes

```python
def debug_node(state):
    print(f"State at this point: {state}")
    return {}

graph.add_node("debug", debug_node)
```

### Use LangSmith for Tracing

- View full execution traces
- See LLM inputs/outputs
- Measure latency
- Identify bottlenecks

### Test Nodes Independently

```python
# Test a single node without the graph
state = {"question": "test"}
result = answer_node(state)
print(result)
```

### Use Breakpoints

```python
import pdb; pdb.set_trace()  # Execution will pause here
```

---

## Prevention Tips

1. **Always validate inputs** before processing
2. **Add error handling** to all external API calls
3. **Use type hints** for better IDE support
4. **Write tests** as you build (TDD)
5. **Check LangSmith traces** after implementing new features
6. **Start simple** - add complexity gradually
7. **Read error messages carefully** - they usually tell you what's wrong
8. **Keep dependencies updated** - but test after updating

---

**Still stuck?** Open an issue with the details and we'll help you out!
