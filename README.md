# LangGraph K8s Troubleshooting Agent

![Tests](https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent/workflows/Tests/badge.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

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

## 🗺️ Learning Journey Visualization

```
Section 10: Setup & Foundation (REQUIRED START) ⚠️
     │
     └─> Environment ready, APIs configured, Security enabled
         │
         ▼
┌────────────────────────────────────────────────────────────────┐
│  Section 20: Foundation (v0.1)                                 │
│  • StateGraph basics                                           │
│  • Nodes and edges                                             │
│  • State management                                            │
│  Tool: Graph Visualization (PNG)                               │
└────────────┬───────────────────────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────────────────────┐
│  Section 30: Routing & Tools (v0.2)                           │
│  • Conditional routing                                         │
│  • External tool integration (Tavily)                          │
│  • LLM integration (ChatOpenAI)                                │
└────────────┬───────────────────────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────────────────────┐
│  Section 40: Self-Correction (v0.3)                           │
│  • State reducers                                              │
│  • Validation loops and cycles                                 │
│  • Iterative refinement                                        │
│  Tool: LangGraph Studio (Interactive Debugging) ◄─────────────┐
└────────────┬───────────────────────────────────────────────────┤
             │                                                    │
             ▼                                                    │
┌────────────────────────────────────────────────────────────────┤
│  Section 50: Memory & Streaming (v0.4)                        │
│  • Conversation history (add_messages)                         │
│  • Token counting and management                               │
│  • Streaming responses (UX)                                    │
└────────────┬───────────────────────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────────────────────┐
│  Section 60: Persistence (v0.5)                               │
│  • Checkpointing (MemorySaver, SqliteSaver)                   │
│  • Thread IDs for multi-user                                   │
│  • Session resumption                                          │
│  Tool: LangSmith (Production Tracing) ◄───────────────────────┐
└────────────┬───────────────────────────────────────────────────┤
             │                                                    │
             ▼                                                    │
┌────────────────────────────────────────────────────────────────┤
│  Section 70: Human-in-the-Loop (v0.6)                         │
│  • Interrupts for approval                                     │
│  • State inspection                                            │
│  • Resume after human input                                    │
└────────────┬───────────────────────────────────────────────────┘
             │
             ▼
┌────────────────────────────────────────────────────────────────┐
│  Section 80: Production Mastery (v1.0) ★                      │
│  • Advanced Studio techniques                                  │
│  • LangSmith trace analysis                                    │
│  • Performance optimization                                    │
│  • Production streaming patterns                               │
│  • Complete debugging workflows                                │
└────────────┬───────────────────────────────────────────────────┘
             │
             ▼
     🎓 Production-Ready AI Agent Developer!
```

**Key Milestones:**
- 📍 **Sections 20-30**: Core graph building and tool integration
- 🔍 **Section 40**: Introduces Studio for interactive debugging
- 💾 **Sections 50-60**: Memory and persistence for real conversations
- 📊 **Section 60**: Introduces LangSmith for production observability
- 👤 **Section 70**: Human oversight for critical operations
- 🚀 **Section 80**: Production patterns and advanced debugging

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- OpenAI API key (for LLM)
- Tavily API key (for web search)
- LangSmith account (optional, for tracing)

### Installation

```bash
# 1. Clone repository
git clone https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent.git
cd langgraph-k8s-troubleshooting-agent

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
# Or with uv: uv pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your API keys (see section_10/README.md for details)

# 5. Install security hook (prevents accidental API key commits)
bash scripts/install_hooks.sh

# 6. Verify setup (recommended)
python scripts/verify_setup.py
```

**✅ If verification passes**, you're ready to start coding!

**⚠️ IMPORTANT**: Before coding, complete Section 10 setup by reading `section_10/README.md`. It contains critical information about:
- Getting API keys (OpenAI, Tavily, LangSmith)
- Security best practices
- Course terminology
- Prerequisites check

### Running the Agent

```bash
# Start with Section 20 (Hello World)
cd section_20/solution
python agent.py

# Or jump to final version
cd section_80/solution
python agent.py
```

## 👋 First Time Here?

Choose your path based on your goals:

### 🎓 **New to LangGraph? Start Here:**

Follow this three-step journey:

- [ ] **Step 1**: Read the overview above (5 min)
  - Understand what you'll build and why
  - See the technology stack
  - Review the architecture diagram

- [ ] **Step 2**: Complete Section 10 setup (30-60 min) **MANDATORY**
  - Navigate to `section_10/README.md`
  - Follow environment setup instructions
  - Get your API keys from providers
  - Install security hook
  - Run the verification script to confirm readiness

- [ ] **Step 3**: Build your first agent in Section 20 (2-3 hours)
  - Navigate to `section_20/README.md`
  - Follow the hands-on tutorial
  - Run tests to verify your implementation

**Then**: Progress through Sections 30-80 sequentially, building new features each time.

### 🔄 **Returning Student? Pick Up Where You Left Off:**

- [ ] Review the section you're currently on
- [ ] Check the `📖 Learning Path` below to see what's next
- [ ] Run section-specific tests to verify your code: `python -m unittest tests.test_section_XX -v`
- [ ] Reference `tests/README.md` for testing guidance

### 👨‍🏫 **Instructor or Exploring the Codebase?**

- [ ] Review `docs/curriculum-outline.md` for complete teaching plan
- [ ] Check `docs/assessment-rubric.md` for grading criteria
- [ ] Explore `section_80/solution/` to see the final production-ready agent
- [ ] Use git branches to navigate between section checkpoints

## 📖 Learning Path

### For Students

Follow the sections sequentially:

**Start Here: Section 10** (Setup - 30-60 min)
- Environment setup and API key configuration
- Security hook installation
- Course overview and terminology

**Then Build:**

1. **Section 20**: Foundation - Build your first graph (2-3 hours)
2. **Section 30**: Add routing and tools (4-6 hours)
3. **Section 40**: Implement state management (4-6 hours)
4. **Section 50**: Add memory and streaming (4-6 hours)
5. **Section 60**: Enable persistence and tracing (4-6 hours)
6. **Section 70**: Build HITL workflows (4-6 hours)
7. **Section 80**: Polish to production quality (4-6 hours)

### Section Structure

Each coding section (20-80) contains:

```
section_XX/
├── starter/           # Your starting point
│   └── agent.py      # Has TODO comments guiding you (19-42 TODOs per section)
├── solution/          # Reference implementation
│   └── agent.py      # Complete working code (no TODOs)
└── README.md          # Detailed instructions, concepts, and learning objectives
```

**How to Use:**
1. Read `section_XX/README.md` first
2. Work through TODOs in `section_XX/starter/agent.py`
3. Run tests: `python -m unittest tests.test_section_XX -v`
4. Compare with `section_XX/solution/agent.py` if stuck
5. Verify with manual testing: `python section_XX/starter/agent.py`

### Quick References (Keep These Handy!)

- 📋 **[Quick Reference Cheat Sheet](docs/QUICK_REFERENCE.md)** - Copy-paste patterns for common tasks
- 📚 **[Common Patterns](docs/common-patterns.md)** - Detailed explanations of LangGraph patterns
- ❓ **[FAQ](docs/FAQ.md)** - Frequently asked questions and troubleshooting
- 🔀 **[Git Workflow](docs/git-workflow.md)** - Branch navigation guide
- 📖 **[Tests README](tests/README.md)** - Testing guide and best practices

### For Instructors

- See `docs/curriculum-outline.md` for complete teaching plan
- Use git branches for section checkpoints
- Assessment rubrics in `docs/assessment-rubric.md`

## 🔒 Security Features

This repository includes security features to protect your API keys:

### Pre-Commit Hook
Automatically scans staged files for API keys before allowing commits:
- Detects OpenAI, Tavily, LangSmith API keys
- Blocks commits containing secrets
- Prevents accidental credential leaks

**Installation:**
```bash
bash scripts/install_hooks.sh
```

**What it scans for:**
- `sk-proj-*` (OpenAI API keys)
- `tvly-*` (Tavily API keys)
- `ls__*` (LangSmith API keys)
- Generic API key patterns
- Passwords and tokens

**If blocked:** Review the file mentioned, remove hardcoded keys, use `.env` instead, then retry commit.

**More info:** See `section_10/README.md` Security Best Practices section.

## 🛠️ Technology Stack

- **LangGraph 1.0+**: Agent orchestration framework
- **LangChain**: LLM and tool integrations
- **OpenAI GPT-4o-mini**: Language model (fast and cost-effective)
- **Tavily**: Web search for K8s documentation
- **LangSmith**: Observability and tracing (optional)
- **LangGraph Studio**: Local debugging tool (introduced Section 40)

## 📊 Architecture Diagram

Final agent architecture (by Section 80):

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

## 🐛 Debugging Tools

### Print Statements (All Sections)
```python
def my_node(state: AgentState) -> AgentState:
    print(f"DEBUG: Current state: {state}")
    # Your logic
    return {"result": "..."}
```

### LangGraph Studio (Section 40+)
Visual debugging tool for interactive graph exploration:
```bash
langgraph dev
# Open http://localhost:8000 in browser
```

**Features:**
- Visualize graph structure
- Step through execution node by node
- Inspect state at each step
- Test different inputs interactively

### LangSmith Traces (Section 60+)
Production-grade observability and tracing:
```bash
# Enable in .env:
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=<your-langsmith-api-key>

# Run your agent - traces appear automatically
# View at: https://smith.langchain.com
```

**Features:**
- Token usage and costs
- Latency per node
- LLM prompts and responses
- Error tracking and debugging

## 🧪 Testing

### Run All Tests
```bash
python -m unittest discover -s tests -v
```

### Run Specific Section
```bash
python -m unittest tests.test_section_20 -v
```

### Run Single Test
```bash
python -m unittest tests.test_section_20.TestSection20.test_graph_compiles -v
```

### Testing Workflow
1. Write code in `section_XX/starter/agent.py`
2. Run tests: `python -m unittest tests.test_section_XX -v`
3. Fix errors until all tests pass
4. Run agent manually: `python section_XX/starter/agent.py`
5. Compare with solution if needed

See `tests/README.md` for detailed testing guide.

## 📝 Example Usage

Final production agent (Section 80):

```python
from section_80.solution.agent import create_production_graph

# Create agent with all features
app = create_production_graph()

# Configure with thread ID for persistence
config = {"configurable": {"thread_id": "user-123"}}

# Ask a question
result = app.invoke({
    "question": "My pod is stuck in Pending state, how do I debug it?"
}, config=config)

print(result["answer"])
# Shows detailed troubleshooting steps with kubectl commands

# Follow-up question (remembers context)
result = app.invoke({
    "question": "What if it's an ImagePullError?"
}, config=config)

print(result["answer"])
# Provides targeted advice with context from previous question
```

## 🎯 Common Workflows

### When You Get Stuck
1. Check solution: `cat section_20/solution/agent.py`
2. Check FAQ: `grep -i "error message" docs/FAQ.md`
3. Check Quick Reference: `cat docs/QUICK_REFERENCE.md`
4. Review section README: `section_XX/README.md`

### When Tests Fail
1. Read error message carefully
2. Check what test expects: `cat tests/test_section_XX.py`
3. Add debug prints to your code
4. Compare with solution code
5. Use LangGraph Studio (Section 40+) for visual debugging

### When You Want to Experiment
1. Create test script in repository root:
   ```bash
   cat > test_experiment.py << 'EOF'
   from section_20.solution.agent import create_graph

   app = create_graph()
   result = app.invoke({"question": "Test question"})
   print(result)
   EOF

   python test_experiment.py
   ```

2. Or use Studio for interactive testing: `langgraph dev`

## 🚨 Troubleshooting Quick Links

**Common Issues:**
- `ImportError: No module named 'langgraph'` → Run `pip install -r requirements.txt`
- `Error: OpenAI API key not found` → Check `.env` file exists and has correct format
- `Git rejected commit with "SECRETS DETECTED"` → Remove hardcoded API keys, use `.env`
- `Tests fail with ModuleNotFoundError` → Run tests from repository root
- `LangGraph Studio connection refused` → Run `langgraph dev` first

**See full troubleshooting guide:** `docs/FAQ.md`

## 🤝 Contributing

This is a learning project, but contributions welcome:
- Bug fixes
- Additional examples
- Documentation improvements
- Additional test cases
- Typo fixes

See `CONTRIBUTING.md` for guidelines.

## 📄 License

MIT License - See LICENSE file for details.

## 🙏 Acknowledgments

- Built with LangGraph by LangChain
- Curriculum design based on production patterns from leading tech companies
- Documentation search powered by Tavily
- Course structure inspired by progressive learning methodologies

## 📧 Support

- **GitHub Issues**: Report bugs or ask questions
- **GitHub Discussions**: Share your agent customizations and success stories
- **Documentation**: Comprehensive guides in `docs/` directory
- **FAQ**: Common questions answered in `docs/FAQ.md`

---

## 🎓 Learning Checklist

Use this checklist to track your progress:

- [ ] **Section 10**: Environment setup, API keys, security hook installed
- [ ] **Section 20**: First graph built, tests passing
- [ ] **Section 30**: Routing and Tavily search working
- [ ] **Section 40**: Validation loops, LangGraph Studio explored
- [ ] **Section 50**: Memory working, streaming responses
- [ ] **Section 60**: Checkpointing working, LangSmith traces visible
- [ ] **Section 70**: HITL working, interrupts and resumes functional
- [ ] **Section 80**: Production agent complete, all tests passing

---

**Happy Learning! 🚀**

**Remember:** Start with Section 10 setup (`section_10/README.md`), then build sequentially from Section 20 to 80. Each section takes 2-6 hours. By the end, you'll have a production-ready AI agent and transferable patterns for any domain!

**Pro Tips:**
- Keep `docs/QUICK_REFERENCE.md` open while coding
- Use LangGraph Studio (Section 40+) for debugging
- Run tests frequently: `python -m unittest tests.test_section_XX -v`
- Compare with solution code when stuck
- Join GitHub Discussions to share your progress!
