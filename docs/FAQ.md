# Frequently Asked Questions (FAQ)

Common questions and answers for the LangGraph K8s Troubleshooting Agent course.

## Table of Contents

1. [General Questions](#general-questions)
2. [Prerequisites & Background](#prerequisites--background)
3. [Installation & Setup](#installation--setup)
4. [API Keys & Costs](#api-keys--costs)
5. [Development & Debugging](#development--debugging)
6. [Tools: Studio vs LangSmith](#tools-studio-vs-langsmith)
7. [Common Errors](#common-errors)
8. [Performance & Optimization](#performance--optimization)
9. [Course Structure](#course-structure)
10. [Troubleshooting](#troubleshooting)

---

## General Questions

### Q: What is this course about?

**A:** This course teaches you to build production-ready AI agents using LangGraph. You'll create a Kubernetes troubleshooting assistant that demonstrates key patterns: routing, state management, memory, validation loops, persistence, and human-in-the-loop workflows.

### Q: How long does the course take?

**A:** Approximately 40-48 hours total over 8 weeks:
- Section 10: 3-4 hours (setup and reading)
- Sections 20-80: 4-6 hours each
- Plan for 5-6 hours per week

### Q: Is this course for beginners?

**A:** You need **intermediate Python** knowledge (type hints, classes, exception handling) and basic **LLM understanding** (what GPT-4 is, how prompts work). You do NOT need LangChain expertise or advanced Kubernetes knowledge.

### Q: Can I take this course self-paced?

**A:** Yes! All materials are designed for self-paced learning. Work through sections at your own speed.

---

## Prerequisites & Background

### Q: I'm not a Kubernetes expert. Can I still take this course?

**A:** Absolutely! K8s is just the domain example. We teach you enough K8s concepts to understand the examples. The focus is on **LangGraph patterns** that apply to any domain (customer support, research assistants, data analysis, etc.).

### Q: Do I need to know LangChain?

**A:** No! We teach the LangChain components you need as we go. By the end, you'll understand the parts of LangChain relevant to building agents, but deep LangChain knowledge isn't required upfront.

### Q: What Python version do I need?

**A:** Python 3.10 or higher. Python 3.11 is recommended for best performance and type checking.

```bash
python3 --version  # Should show 3.10.x or higher
```

### Q: Can I use Windows?

**A:** Yes, but we recommend **WSL2 (Windows Subsystem for Linux)** for the best experience. Native Windows should work but may require adjustments to shell commands.

### Q: I don't have experience with async/await. Will I struggle?

**A:** No! LangGraph handles async internally. You write synchronous node functions. Async knowledge is helpful but not required.

---

## Installation & Setup

### Q: What dependencies do I need?

**A:** Core dependencies:
```bash
pip install langgraph>=0.2.0
pip install langchain-core>=0.2.0
pip install langchain-openai>=0.1.0
pip install langchain-community>=0.2.0
pip install python-dotenv
pip install tavily-python
pip install tiktoken
```

Optional but recommended:
```bash
pip install matplotlib  # For graph visualization
pip install "langgraph-cli[inmem]"  # For LangGraph Studio
```

See `section_10/README.md` for complete setup instructions.

### Q: How do I verify my setup is correct?

**A:** Run the automated verification script:
```bash
uv run python scripts/verify_setup.py
```

This checks:
- Python version
- All dependencies installed
- Environment variables configured
- API keys present (format validation)

### Q: Can I use `uv` instead of `pip`?

**A:** Yes! `uv` is recommended for faster package management:
```bash
uv pip install langgraph
uv run python section_20/solution/agent.py
```

### Q: Do I need Docker?

**A:** No! Docker is optional. All sections work with just Python and the dependencies listed above.

### Q: Where do I put my API keys?

**A:** Create a `.env` file in the project root:

```bash
# .env file
OPENAI_API_KEY=sk-your-key-here
TAVILY_API_KEY=tvly-your-key-here
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=lsv2-your-key-here
LANGCHAIN_PROJECT=k8s-troubleshooter
```

**Important:** Never commit `.env` to Git! It should be in `.gitignore`.

---

## API Keys & Costs

### Q: How much will this course cost me in API calls?

**A:** Approximately **$1-3 total** for the entire course:

**OpenAI (GPT-4o-mini):**
- $0.15 per 1M input tokens, $0.60 per 1M output tokens
- Course usage: ~100-200 queries × ~500 tokens/query = ~$0.50-1.50
- New accounts get $5 free credit

**Tavily (Search):**
- Free tier: 1,000 searches/month
- Course usage: ~100-200 searches total
- **Cost: $0** (within free tier)

**LangSmith (Tracing):**
- Free tier: 5,000 traces/month
- Course usage: ~500-1000 traces
- **Cost: $0** (within free tier)

### Q: Can I use a different LLM instead of OpenAI?

**A:** Yes! You can use:
- **Anthropic Claude**: `from langchain_anthropic import ChatAnthropic`
- **Google Gemini**: `from langchain_google_genai import ChatGoogleGenerativeAI`
- **Local models (Ollama)**: `from langchain_community.llms import Ollama`

Replace `ChatOpenAI(model="gpt-4o-mini")` with your chosen model. Prompts may need slight adjustments.

### Q: My OpenAI API key isn't working. What do I check?

**A:** Common issues:

1. **Key format**: Should start with `sk-`
2. **Environment variable**: Check `.env` file has `OPENAI_API_KEY=sk-...`
3. **Account credits**: Go to https://platform.openai.com/account/usage
4. **Rate limits**: New accounts have lower rate limits
5. **Test it**:
   ```bash
   python -c "from langchain_openai import ChatOpenAI; llm = ChatOpenAI(); print(llm.invoke('test').content)"
   ```

### Q: Where do I get a Tavily API key?

**A:**
1. Go to https://tavily.com
2. Sign up for free account
3. Dashboard → API Keys
4. Copy key (starts with `tvly-`)
5. Add to `.env`: `TAVILY_API_KEY=tvly-...`

---

## Development & Debugging

### Q: My graph isn't working. How do I debug it?

**A:** Follow this debugging process:

**Step 1: Check graph compiles**
```python
app = create_graph()
print("Graph compiled successfully!")
```

**Step 2: Visualize the graph**
```python
png_data = app.get_graph().draw_mermaid_png()
with open("graph.png", "wb") as f:
    f.write(png_data)
```

**Step 3: Use LangGraph Studio** (Section 40+)
```bash
langgraph dev
# Open http://localhost:2024/studio
```

**Step 4: Add print debugging**
```python
def node_function(state):
    print(f"DEBUG: Entering node with state: {state}")
    # ... your code ...
    print(f"DEBUG: Exiting node, returning: {result}")
    return result
```

**Step 5: Check LangSmith traces** (Section 60+)
- Go to https://smith.langchain.com
- View execution trace
- Inspect state at each step

### Q: When should I use LangGraph Studio vs LangSmith?

**A:** Use the right tool for the job:

**LangGraph Studio** (Section 40):
- **When**: During development and local debugging
- **Use for**:
  - Stepping through execution one node at a time
  - Inspecting state at each node
  - Understanding graph flow visually
  - Quick iteration during coding
- **Setup**: `langgraph dev` (runs locally)
- **Cost**: Free

**LangSmith** (Section 60):
- **When**: In production or analyzing historical runs
- **Use for**:
  - Tracking all production executions
  - Analyzing performance over time
  - Finding errors in deployed agents
  - Comparing different versions
- **Setup**: Environment variables + cloud account
- **Cost**: Free tier (5,000 traces/month)

**Rule of thumb:**
- Developing a feature? → Studio
- Deployed and monitoring? → LangSmith
- Both tools complement each other!

### Q: Tests are failing. What should I check?

**A:** Debugging test failures:

**Step 1: Run tests with verbose output**
```bash
python -m unittest tests.test_section_20 -v
```

**Step 2: Run individual test**
```bash
python -m unittest tests.test_section_20.TestSection20.test_graph_compiles -v
```

**Step 3: Check test error message**
```
AssertionError: 'pod' not in answer
```
This tells you exactly what's missing!

**Step 4: Compare with solution**
```bash
git diff section-20-complete -- section_20/solution/agent.py
```

**Step 5: Check imports**
```python
# Did you import everything needed?
from typing import TypedDict
from langgraph.graph import StateGraph, END
```

See `docs/git-workflow.md` for more on comparing with solutions.

### Q: My graph has an infinite loop. How do I stop it?

**A:** **Prevention:**
1. Always have exit conditions in conditional edges
2. Track iteration count in state
3. Set maximum attempts

**Example:**
```python
def should_continue(state: AgentState) -> Literal["continue", "finish"]:
    # Exit condition 1: Success
    if state["is_valid"]:
        return "finish"

    # Exit condition 2: Max attempts
    if len(state["attempts"]) >= 3:
        return "finish"

    # Continue looping
    return "continue"
```

**Recovery:**
- Press `Ctrl+C` to stop execution
- Check conditional edge logic
- Add max_iterations tracking

---

## Tools: Studio vs LangSmith

### Q: Do I need both LangGraph Studio and LangSmith?

**A:** For this course, yes, but they serve different purposes:

**LangGraph Studio:**
- Local tool for development
- Required from Section 40
- Free, runs on your machine
- Best for: Building and debugging graphs

**LangSmith:**
- Cloud service for observability
- Required from Section 60
- Free tier available
- Best for: Production monitoring and analytics

Think of Studio as your IDE debugger, and LangSmith as your production monitoring dashboard.

### Q: Can I use LangSmith without Studio?

**A:** Yes! LangSmith can trace any LangGraph execution without Studio. Just set environment variables:

```bash
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=lsv2-your-key
LANGCHAIN_PROJECT=my-project
```

### Q: Studio won't start. What's wrong?

**A:** Common issues:

**1. Port already in use**
```bash
# Kill existing process on port 2024
lsof -ti:2024 | xargs kill -9

# Or use different port
langgraph dev --port 8000
```

**2. langgraph command not found**
```bash
# Install CLI
pip install "langgraph-cli[inmem]"

# Verify
which langgraph
langgraph --version
```

**3. langgraph.json misconfigured**
```json
{
  "dependencies": ["."],
  "graphs": {
    "k8s_agent": "./section_40/solution/agent.py:create_graph"
  },
  "env": ".env"
}
```

Check:
- Path is relative to project root
- Function name matches (`create_graph`)
- `.env` file exists

---

## Common Errors

### Q: ImportError: No module named 'langgraph'

**A:** LangGraph not installed:
```bash
pip install langgraph>=0.2.0

# Verify
python -c "import langgraph; print(langgraph.__version__)"
```

### Q: Error: OpenAI API key not found

**A:** Check environment variables:
```bash
# Load .env in your code
from dotenv import load_dotenv
load_dotenv()

# Verify key loaded
import os
print(os.getenv("OPENAI_API_KEY"))  # Should print your key

# Check .env file exists
ls -la .env
```

### Q: TypeError: 'AgentState' object is not subscriptable

**A:** Use `TypedDict`, not regular class:

**Wrong:**
```python
class AgentState:  # ❌ Regular class
    question: str
```

**Right:**
```python
from typing import TypedDict

class AgentState(TypedDict):  # ✅ TypedDict
    question: str
```

### Q: Error: Reducer not appending to list

**A:** Use `Annotated` with `add` operator:

**Wrong:**
```python
class AgentState(TypedDict):
    attempts: list  # ❌ Overwrites instead of appending
```

**Right:**
```python
from typing import Annotated
from operator import add

class AgentState(TypedDict):
    attempts: Annotated[list, add]  # ✅ Appends with reducer
```

### Q: Error: Graph has no path to END

**A:** Every node must have a path to `END`:

```python
# Check your edges
graph.add_edge("node_a", "node_b")
graph.add_edge("node_b", END)  # Must eventually reach END
```

Use graph visualization to verify all paths lead to `END`.

### Q: RateLimitError from OpenAI

**A:** You're hitting API rate limits:

**Solutions:**
1. **Wait and retry** - Rate limits reset after time
2. **Use cheaper model** - Switch to `gpt-3.5-turbo`
3. **Add exponential backoff**:
   ```python
   import time
   from openai import RateLimitError

   for attempt in range(3):
       try:
           response = llm.invoke(prompt)
           break
       except RateLimitError:
           time.sleep(2 ** attempt)  # 1s, 2s, 4s
   ```
4. **Check usage** - https://platform.openai.com/account/usage

### Q: Error: git rejected my commit with "SECRETS DETECTED"

**A:** The pre-commit hook found an API key in your staged files:

**Solutions:**
1. **Review the file** mentioned in the error message
2. **Remove hardcoded keys**:
   ```python
   # ❌ Bad - hardcoded
   api_key = "sk-proj-abc123..."

   # ✅ Good - from environment
   import os
   api_key = os.getenv("OPENAI_API_KEY")
   ```
3. **Use .env file** for all API keys
4. **Retry commit** after removing secrets

**If you really need to commit (NOT RECOMMENDED):**
```bash
git commit --no-verify  # Bypasses hook
```

### Q: Error: tests fail with "ModuleNotFoundError"

**A:** Python can't find the course modules:

**Solutions:**
1. **Check virtual environment is activated**:
   ```bash
   which python  # Should show path to venv/bin/python
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run tests from repository root**:
   ```bash
   # ✅ Correct - from root
   python -m unittest tests.test_section_20

   # ❌ Wrong - from inside directory
   cd section_20 && python -m unittest ...
   ```

### Q: Error: LangGraph Studio shows "Connection refused"

**A:** Studio isn't running or port conflict:

**Solutions:**
1. **Start Studio**:
   ```bash
   langgraph dev
   ```

2. **Check it's running**:
   ```bash
   curl http://localhost:8000
   # Should return HTML (not connection refused)
   ```

3. **Port conflict** - Change port:
   ```bash
   langgraph dev --port 8001
   ```

4. **Check langgraph.json** exists in repository root

### Q: Warning: "Your branch is behind origin/main"

**A:** Remote repository has changes you don't have locally:

**Solution:**
```bash
# Pull changes
git pull origin main

# If you have uncommitted changes
git stash  # Save your changes
git pull origin main
git stash pop  # Restore your changes
```

### Q: My graph runs but produces wrong answers

**A:** Logic error, not syntax error:

**Debugging steps:**
1. **Add print statements**:
   ```python
   def my_node(state: AgentState) -> AgentState:
       print(f"DEBUG: state = {state}")
       # Your logic here
       print(f"DEBUG: returning {result}")
       return result
   ```

2. **Use LangGraph Studio** (Section 40):
   ```bash
   langgraph dev
   # Visit http://localhost:8000
   # Step through execution visually
   ```

3. **Check state updates**:
   ```python
   # Verify you're returning dict with correct keys
   def my_node(state: AgentState) -> AgentState:
       return {"answer": "..."} # ✅ Returns dict
       # return "..." # ❌ Wrong - returns string
   ```

4. **Inspect full trace** with LangSmith (Section 60)

### Q: Error: "Cannot pickle" or "Cannot serialize"

**A:** You're trying to save something that can't be pickled:

**Common causes:**
- Lambda functions in state
- Open file handles
- Certain external objects

**Solutions:**
```python
# ❌ Bad - lambda can't be pickled
class AgentState(TypedDict):
    processor: Callable  # Contains lambda

# ✅ Good - use named function
def process_data(x):
    return x * 2

class AgentState(TypedDict):
    data: str  # Simple types only
```

### Q: Tests pass but my agent.py doesn't work

**A:** Tests verify patterns, not full functionality:

**Common issues:**
1. **Missing .env file**:
   ```bash
   cp .env.example .env
   # Edit .env with your actual API keys
   ```

2. **Not loading .env in agent.py**:
   ```python
   from dotenv import load_dotenv
   load_dotenv()  # Add this at top of agent.py
   ```

3. **Running wrong file**:
   ```bash
   # ✅ Run solution
   python section_20/solution/agent.py

   # ❌ Running starter (incomplete)
   python section_20/starter/agent.py
   ```

---

## Performance & Optimization

### Q: My agent is slow. How can I speed it up?

**A:** Common optimizations:

**1. Use faster LLM models**
```python
# Slower but higher quality
llm = ChatOpenAI(model="gpt-4")

# Faster and cheaper
llm = ChatOpenAI(model="gpt-4o-mini")  # Recommended for course
```

**2. Reduce search results**
```python
search_tool = TavilySearchResults(
    max_results=3  # Start with 3, not 10
)
```

**3. Parallelize independent nodes** (Advanced - Section 80)
```python
# LangGraph automatically parallelizes when possible
# Make sure nodes don't have unnecessary dependencies
```

**4. Cache LLM responses** (Advanced - Section 80)
```python
from langchain.cache import InMemoryCache
from langchain.globals import set_llm_cache

set_llm_cache(InMemoryCache())
```

### Q: How can I track token usage and costs?

**A:** Use LangSmith (Section 60):

1. Enable tracing:
   ```bash
   LANGCHAIN_TRACING_V2=true
   ```

2. View traces at https://smith.langchain.com
3. Each trace shows:
   - Token counts (input/output)
   - Estimated cost
   - Latency
   - Success/failure

Or track manually (Section 50):
```python
import tiktoken

def count_tokens(text: str, model: str = "gpt-4o-mini") -> int:
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

# Track in state
class AgentState(TypedDict):
    total_tokens: Annotated[int, add]
```

### Q: Can I run this course offline?

**A:** Partially. You need internet for:
- OpenAI API calls (LLM)
- Tavily API calls (search)
- LangSmith (optional, tracing)

But you can:
- Use local LLMs (Ollama) instead of OpenAI
- Skip search tool (answer directly)
- Disable LangSmith tracing

For learning the patterns, internet is required initially.

---

## Course Structure

### Q: Can I skip sections?

**A:** Not recommended! Each section builds on previous concepts:

- Section 20: Foundation (required for all)
- Section 30: Adds routing (required for 40-80)
- Section 40: Adds loops and Studio (required for debugging)
- Section 50: Adds memory (required for 60-70)
- Section 60: Adds persistence (required for 70)
- Section 70: Adds HITL (capstone concept)
- Section 80: Ties everything together

**Minimum path:** 20 → 30 → 40 → 60 → 80

### Q: How are sections organized?

**A:** Each section has:

```
section_XX/
├── starter/          # Your starting point (with TODOs)
│   └── agent.py
├── solution/         # Reference implementation
│   └── agent.py
└── README.md         # Instructions and concepts

tests/
└── test_section_XX.py  # Test suite

docs/
└── [various guides]    # Supporting documentation
```

See `docs/git-workflow.md` for how to navigate sections with Git.

### Q: Should I use starter code or write from scratch?

**A:** **Use starter code** for Sections 20-40 (learn the patterns). **Write from scratch** for Sections 50-80 (practice the patterns).

Starter code provides:
- TODO comments guiding you
- Proper structure and imports
- Tests that define requirements

### Q: What if I want to use a different domain instead of Kubernetes?

**A:** Great idea! After completing the course, adapt the patterns to your domain:

**Examples:**
- **Customer Support**: Search knowledge base, validate answers, get approval for refunds
- **Research Assistant**: Search papers, summarize, validate citations, ask for direction
- **Data Analyst**: Query databases, validate results, get approval for large operations
- **Code Assistant**: Search docs, generate code, validate syntax, get approval for destructive changes

The patterns (routing, memory, validation, HITL, persistence) transfer directly!

---

## Troubleshooting

### Q: Where can I get help?

**A:**

1. **Check solution code**:
   ```bash
   git diff section-20-complete -- section_20/solution/agent.py
   ```

2. **Read section README**: Detailed explanations in `section_XX/README.md`

3. **Check this FAQ**: Common issues documented here

4. **Check docs/**:
   - `docs/common-patterns.md` - Pattern reference
   - `docs/git-workflow.md` - Git help
   - `docs/setup-guide.md` - Installation help

5. **GitHub Discussions**: Ask questions in course repository

6. **Office Hours**: If instructor-led course

### Q: My question isn't here. What do I do?

**A:**

1. **Check section README** - Most answers are in the relevant section
2. **Check LangGraph docs** - https://langchain-ai.github.io/langgraph/
3. **Search GitHub issues** - Someone may have asked before
4. **Open a new issue** - Help improve this FAQ!

### Q: I found a bug in the course materials. How do I report it?

**A:**

**Option 1: GitHub Issue**
1. Go to course repository
2. Open new issue
3. Include:
   - Section number
   - What you expected
   - What actually happened
   - Error messages (if any)

**Option 2: Pull Request**
1. Fork repository
2. Fix the bug
3. Submit pull request with description

### Q: Can I contribute to improving this course?

**A:** Absolutely! Contributions welcome:

- Fix typos or errors
- Improve documentation
- Add examples
- Suggest better explanations
- Add test cases

See `CONTRIBUTING.md` for guidelines (if available).

---

## Quick Reference

### Essential Commands

```bash
# Setup
python -m venv venv
source venv/bin/activate
pip install langgraph langchain-openai python-dotenv tavily-python

# Run tests
python -m unittest tests.test_section_20 -v

# Start Studio
langgraph dev

# Run agent
python section_20/solution/agent.py

# Verify setup
uv run python scripts/verify_setup.py
```

### Essential Files

- `.env` - API keys (never commit!)
- `langgraph.json` - Studio configuration
- `section_XX/README.md` - Section instructions
- `docs/common-patterns.md` - Pattern reference
- `docs/git-workflow.md` - Git guide
- `tests/test_section_XX.py` - Test suite

### Essential Links

- **LangGraph Docs**: https://langchain-ai.github.io/langgraph/
- **LangSmith**: https://smith.langchain.com
- **OpenAI Platform**: https://platform.openai.com
- **Tavily**: https://tavily.com

---

## Still Have Questions?

If your question isn't answered here:

1. Check the section README you're currently working on
2. Review `docs/common-patterns.md` for code patterns
3. Review `docs/git-workflow.md` for Git help
4. Search GitHub Discussions in course repository
5. Open a new GitHub Discussion with tag `question`

**We're here to help you succeed!** 🚀
