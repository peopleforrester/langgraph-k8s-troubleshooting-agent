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
- Curriculum design based on production patterns from leading tech companies
- Documentation search powered by Tavily

## 📧 Support

- GitHub Issues: Report bugs or ask questions
- Discussions: Share your agent customizations

---

**Happy Learning! 🚀**

Start with Section 20 and build your way to production-ready AI agents.
