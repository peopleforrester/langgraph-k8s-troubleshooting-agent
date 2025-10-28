# LangGraph K8s Troubleshooting Agent - Curriculum Outline

## Course Overview

**Duration**: 20-30 hours of hands-on learning
**Level**: Beginner to Intermediate
**Prerequisites**: Basic Python knowledge, familiarity with AI/LLM concepts, basic understanding of Kubernetes
**Project**: Build a production-ready Kubernetes troubleshooting agent using LangGraph

## Learning Objectives

By the end of this curriculum, students will be able to:
1. Build and compile LangGraph StateGraphs
2. Implement conditional routing and decision-making logic
3. Manage complex state with reducers and annotations
4. Create iterative loops for self-correction
5. Implement conversation memory and context management
6. Add persistence with checkpointing and stores
7. Build human-in-the-loop (HITL) workflows
8. Deploy production-ready agents with proper error handling
9. Debug agents using LangGraph Studio and LangSmith
10. Apply best practices for agent development

---

## Section 10: Prerequisites and Setup (No Code)

**Duration**: 1-2 hours
**Type**: Reading and environment setup

### Topics Covered
- What is LangGraph and why use it?
- Understanding StateGraphs vs traditional chains
- LangGraph vs other agent frameworks
- Use cases: When to use LangGraph

### Activities
- Install Python 3.10+
- Set up virtual environment
- Install dependencies
- Get API keys (OpenAI, Tavily, LangSmith)
- Verify installation

### Deliverables
- Working development environment
- Completed prerequisites checklist

---

## Section 20: Foundation - "Your First K8s Helper"

**Duration**: 3-4 hours
**Version**: v0.1-hello-world
**Branch**: `section-20-start` → `section-20-complete`

### Learning Objectives
- Understand StateGraph basics
- Define state schemas with TypedDict
- Create node functions
- Build, compile, and invoke graphs
- Visualize graph structure

### Topics Covered
- StateGraph construction
- State schema definition
- Node functions and state updates
- Entry and exit points
- Graph compilation
- Basic invocation

### Project Features
- Simple Q&A agent
- Hardcoded responses to K8s questions
- Single node, linear flow

### Key Code Concepts
```python
class AgentState(TypedDict):
    question: str
    answer: str

def answer_node(state: AgentState) -> dict:
    return {"answer": "..."}

graph = StateGraph(AgentState)
graph.add_node("answer", answer_node)
app = graph.compile()
```

### Assessment
- Agent answers at least 3 K8s concepts
- Graph visualization shows correct structure
- Handles unknown questions gracefully

---

## Section 30: Routing & Tools - "Smart Documentation Search"

**Duration**: 4-5 hours
**Version**: v0.2-routing-and-search
**Branch**: `section-30-start` → `section-30-complete`

### Learning Objectives
- Integrate external tools (Tavily search)
- Implement conditional routing
- Use conditional edges
- Work with LLMs via LangChain

### Topics Covered
- Tool integration
- Conditional edges and routing functions
- LLM integration (ChatOpenAI)
- Search result processing
- Prompt engineering basics

### Project Features
- Web search for K8s documentation
- Intelligent routing (direct vs search)
- LLM-powered answer generation

### Key Code Concepts
```python
def route_decision(state: AgentState) -> Literal["search", "direct"]:
    return "search" if state["needs_search"] else "direct"

graph.add_conditional_edges(
    "route",
    route_decision,
    {"search": "search", "direct": "answer_direct"}
)
```

### Assessment
- Successfully searches K8s documentation
- Routes correctly based on question complexity
- Generates contextual answers from search results

---

## Section 40: State Management - "Self-Correcting Troubleshooter"

**Duration**: 4-5 hours
**Version**: v0.3-self-correction
**Branch**: `section-40-start` → `section-40-complete`

### Learning Objectives
- Use state reducers (Annotated types)
- Implement iterative loops
- Create self-validation logic
- Understand cycle detection
- Debug with LangGraph Studio

### Topics Covered
- State reducers with `Annotated[list, add]`
- Iterative loops and cycles
- Validation patterns
- Retry logic with max attempts
- LangGraph Studio debugging

### Project Features
- Answer quality validation
- Iterative refinement loop
- Max retry logic (3 attempts)

### Key Code Concepts
```python
class AgentState(TypedDict):
    validation_attempts: Annotated[list, add]
    is_valid: bool

def should_retry(state: AgentState) -> Literal["retry", "finish"]:
    if state["is_valid"] or len(state["validation_attempts"]) >= 3:
        return "finish"
    return "retry"

graph.add_edge("refine", "validate")  # Creates loop
```

### Assessment
- Agent validates its own answers
- Refines answers up to 3 times
- Loop terminates correctly

---

## Section 50: Memory & Streaming - "Conversational Troubleshooter"

**Duration**: 4-5 hours
**Version**: v0.4-memory-and-streaming
**Branch**: `section-50-start` → `section-50-complete`

### Learning Objectives
- Implement conversation memory with `add_messages`
- Manage context window limits
- Add context summarization
- Stream responses token-by-token
- Provide progress updates

### Topics Covered
- Message history with reducers
- Token counting with tiktoken
- Context window management
- Streaming modes (messages, updates)
- Progress indicators

### Project Features
- Multi-turn conversations
- Automatic context summarization
- Token-by-token streaming
- Progress updates

### Key Code Concepts
```python
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]
    conversation_summary: str
    token_count: int

for chunk in app.stream(inputs, stream_mode=["messages", "updates"]):
    # Handle streaming output
```

### Assessment
- Maintains conversation context
- Summarizes when token limit reached
- Streams responses in real-time

---

## Section 60: Persistence & LangSmith - "Resumable Sessions"

**Duration**: 5-6 hours
**Version**: v0.5-persistence-and-tracing
**Branch**: `section-60-start` → `section-60-complete`

### Learning Objectives
- Add checkpointing with MemorySaver
- Use LangGraph Store for user data
- Configure LangSmith tracing
- Manage sessions with thread_id
- Resume conversations

### Topics Covered
- Checkpointing vs Store
- MemorySaver implementation
- InMemoryStore usage
- thread_id configuration
- LangSmith integration
- Trace analysis

### Project Features
- Session persistence
- User preferences storage
- Historical issue tracking
- Full observability with LangSmith

### Key Code Concepts
```python
checkpointer = MemorySaver()
store = InMemoryStore()

app = graph.compile(checkpointer=checkpointer, store=store)

config = {"configurable": {"thread_id": "session-123"}}
app.invoke(inputs, config=config)
```

### Assessment
- Sessions persist across invocations
- User context loads correctly
- LangSmith traces are visible

---

## Section 70: Human-in-the-Loop - "Approval-Required Actions"

**Duration**: 4-5 hours
**Version**: v0.6-human-approval
**Branch**: `section-70-start` → `section-70-complete`

### Learning Objectives
- Implement interrupt() for HITL
- Create approval workflows
- Handle expensive operations
- Resume after interrupts
- Manage user decisions

### Topics Covered
- interrupt() function
- Approval patterns
- Cost estimation
- Command suggestion workflows
- Interrupt/resume mechanics

### Project Features
- Approval for expensive searches
- kubectl command approval
- Cost estimation
- User decision handling

### Key Code Concepts
```python
from langgraph.types import interrupt

def check_approval(state: AgentState) -> dict:
    if state["requires_approval"]:
        decision = interrupt("Approval required. Continue?")
        if decision == "reject":
            return {"needs_search": False}
    return {}
```

### Assessment
- Interrupts at correct points
- Resumes properly after approval
- Handles rejection gracefully

---

## Section 80: Debugging & Polish - "Production-Ready Agent"

**Duration**: 6-8 hours
**Version**: v1.0-production-ready
**Branch**: `section-80-start` → `section-80-complete`

### Learning Objectives
- Implement comprehensive error handling
- Add input validation
- Set up logging and monitoring
- Create production CLI
- Optimize performance
- Write production documentation

### Topics Covered
- Error handling patterns
- Input validation and sanitization
- Logging configuration
- Retry logic
- Performance metrics
- Security best practices
- CLI interface design

### Project Features
- Full error handling
- Input validation
- Retry logic for failures
- Performance tracking
- Production CLI
- Comprehensive logging

### Key Code Concepts
```python
class InputValidator:
    @staticmethod
    def validate_question(question: str) -> tuple[bool, str]:
        # Validation logic

class ErrorHandler:
    @staticmethod
    def handle_llm_error(error: Exception, state: dict) -> dict:
        # Error recovery logic

# Logging
logging.basicConfig(level=logging.INFO, ...)
logger.info("Processing question...")
```

### Assessment
- Handles all error cases gracefully
- Input validation prevents injection
- Logs all operations properly
- CLI is user-friendly
- Performance is acceptable

---

## Teaching Methodology

### Progressive Complexity
Each section builds directly on the previous:
- Section 20: Foundation (single node)
- Section 30: Add tools and routing (3-4 nodes)
- Section 40: Add validation loop (5-6 nodes)
- Section 50: Add memory (enhanced state)
- Section 60: Add persistence (checkpointing)
- Section 70: Add HITL (interrupts)
- Section 80: Production polish (error handling)

### Hands-On Learning
- Start with minimal starter code
- Students implement TODOs
- Reference solution available
- Test-driven approach encouraged

### Real-World Context
- K8s troubleshooting is a real problem
- Tools used are production-grade
- Patterns mirror industry best practices

### Assessment Strategy
- Each section has clear success criteria
- Students can self-assess progress
- Instructors use rubrics for grading

---

## Recommended Schedule

### Option 1: Intensive Course (1 Week)
- Day 1: Sections 10-20
- Day 2: Section 30
- Day 3: Section 40
- Day 4: Section 50
- Day 5: Sections 60-70
- Day 6: Section 80
- Day 7: Final project polish

### Option 2: Weekend Workshop (2 Days)
- Day 1: Sections 10-40
- Day 2: Sections 50-80

### Option 3: Self-Paced (4 Weeks)
- Week 1: Sections 10-30
- Week 2: Sections 40-50
- Week 3: Sections 60-70
- Week 4: Section 80 + customization

---

## Additional Resources

### Documentation
- LangGraph Documentation: https://langchain-ai.github.io/langgraph/
- LangChain Documentation: https://python.langchain.com/
- Kubernetes Documentation: https://kubernetes.io/docs/

### Community
- LangChain Discord
- GitHub Discussions
- LangSmith Community

### Advanced Topics (Beyond This Course)
- Multi-agent systems
- Custom checkpointers (Redis, Postgres)
- Deployment to production (Docker, K8s)
- Advanced streaming patterns
- Custom tools and integrations
- Fine-tuning for specific domains

---

## Course Completion

Students who complete all sections will have:
1. A fully functional K8s troubleshooting agent
2. Deep understanding of LangGraph concepts
3. Production-ready codebase they can customize
4. Portfolio project to showcase
5. Foundation for building other agent applications
