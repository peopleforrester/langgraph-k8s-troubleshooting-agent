# LangGraph K8s Troubleshooting Agent

![Tests](https://github.com/YOUR_USERNAME/langgraph-k8s-troubleshooting-agent/workflows/Tests/badge.svg)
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
Section 10: Setup & Foundation
     │
     └─> Environment ready, APIs configured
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
# Clone repository
git clone https://github.com/michaelrishiforrester/langgraph-k8s-troubleshooting-agent.git
cd langgraph-k8s-troubleshooting-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
# Or with uv: uv pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys

# Verify setup (recommended)
python scripts/verify_setup.py
```

**✅ If verification passes**, you're ready to start coding!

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

- [ ] **Step 2**: Complete Section 10 setup (30 min)
  - Navigate to `section_10/README.md`
  - Follow environment setup instructions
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

**Quick References:**
- 📋 [Quick Reference Cheat Sheet](docs/QUICK_REFERENCE.md) - Copy-paste patterns
- 📚 [Common Patterns](docs/common-patterns.md) - Detailed explanations
- ❓ [FAQ](docs/FAQ.md) - Frequently asked questions
- 🔀 [Git Workflow](docs/git-workflow.md) - Branch navigation guide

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
- Curriculum design based on production patterns from leading tech companies
- Documentation search powered by Tavily

## 📧 Support

- GitHub Issues: Report bugs or ask questions
- Discussions: Share your agent customizations

---

**Happy Learning! 🚀**

Start with Section 20 and build your way to production-ready AI agents.
