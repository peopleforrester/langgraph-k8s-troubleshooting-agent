# LangGraph K8s Troubleshooting Agent - Terminology Standards

**Last Updated**: 2025-10-31
**Purpose**: Ensure consistent terminology across all course materials

---

## 📋 Core Terminology Standards

### LangGraph Framework Terms

| Term | Correct Usage | Incorrect | Context Notes |
|------|---------------|-----------|---------------|
| **LangGraph** | Always capitalize L and G | langgraph, Langgraph | Except in code: `import langgraph` |
| **StateGraph** | CamelCase, no space | State Graph, stategraph | Class name: `StateGraph(AgentState)` |
| **Node** | Capitalize when referring to concept | node (in prose) | Lowercase in code: `def search_node(state)` |
| **Edge** | Capitalize when referring to concept | edge (in prose) | Lowercase in code: `graph.add_edge()` |
| **Reducer** | Capitalize when referring to concept | reducer (in prose) | Describes state update functions |

### Observability Tools

| Term | Correct Usage | Incorrect | Context Notes |
|------|---------------|-----------|---------------|
| **LangGraph Studio** | Full name on first mention per section | Langgraph Studio | After first mention, use "Studio" |
| **Studio** | Shorthand after full name introduced | studio (lowercase) | Capitalized in prose, URLs can be lowercase |
| **LangSmith** | Always capitalize L and S | Langsmith, langsmith | Except in code: package name `langsmith` |
| **Checkpointer** | Refers to the class/object | checkpointer | Example: `MemorySaver`, `SqliteSaver` |
| **Checkpoint** | Refers to saved state snapshot | checkpointer | Lowercase in casual usage acceptable |

### Patterns and Concepts

| Term | Correct Usage | Incorrect | Context Notes |
|------|---------------|-----------|---------------|
| **HITL** | All caps, acronym | hitl, Hitl | Stands for Human-in-the-Loop |
| **Human-in-the-Loop** | Hyphenated when spelled out | Human in the loop | Write as one hyphenated concept |
| **Thread ID** | Two words, capitalize both | thread id, ThreadID | In code: `thread_id` (snake_case) |
| **State** | Capitalize when referring to concept | state | Lowercase in code contexts |

### Technology and APIs

| Term | Correct Usage | Incorrect | Context Notes |
|------|---------------|-----------|---------------|
| **LLM** | All caps, acronym | llm, Llm | Large Language Model |
| **API** | All caps, acronym | api, Api | Application Programming Interface |
| **GPT-4** | Hyphenated, GPT in caps | GPT4, gpt-4 | OpenAI model names |
| **GPT-4o-mini** | Lowercase "o" and "mini" | GPT-4O-mini | OpenAI model name |
| **Tavily** | Capitalize T only | TAVILY, tavily | Search API service |
| **K8s** | Use "K8s" for Kubernetes | Kubernetes | Except in full formal references |
| **CNCF** | All caps, acronym | cncf, Cncf | Cloud Native Computing Foundation |

### Course-Specific Terms

| Term | Correct Usage | Incorrect | Context Notes |
|------|---------------|-----------|---------------|
| **Section XX** | Capitalize "Section" | section XX | Example: "Section 20", not "section 20" |
| **v0.1, v1.0** | Lowercase "v", dot notation | V0.1, version 0.1 | Agent version numbers |
| **Agent** | Capitalize when referring to system | agent | The complete K8s Troubleshooting Agent |

---

## 🔤 Capitalization Rules

### When to Capitalize

**Concept References (in prose):**
- "The Node function processes the State"
- "Studio provides interactive debugging"
- "The Reducer combines old and new values"

**First Mentions:**
- "LangGraph Studio (Studio) is a debugging tool"
- "Human-in-the-Loop (HITL) patterns pause execution"

**Section Headings:**
- All major words capitalized
- "## Routing Deep Dive"
- "## Tool Integration Patterns"

### When to Use Lowercase

**Code contexts:**
```python
from langgraph.graph import StateGraph
import langsmith

def search_node(state):
    thread_id = config["configurable"]["thread_id"]
```

**URLs and paths:**
- `http://localhost:8000/studio`
- `section_20/solution/agent.py`

**Package/module names:**
- `pip install langgraph`
- `import langsmith`
- `langgraph-cli`

---

## 📝 Common Writing Patterns

### Progressive Disclosure

**First mention (full name):**
> "LangGraph Studio is a local debugging tool that visualizes your agent's execution..."

**Subsequent mentions (shorthand):**
> "Open Studio and navigate to the graph view..."
> "Studio shows the execution path clearly..."

### Consistent Phrasing

| Concept | Standard Phrasing | Avoid |
|---------|-------------------|-------|
| Running Studio | "Start Studio with `langgraph dev`" | "Launch the studio", "Open langgraph studio" |
| Checkpointing | "Enable checkpointing with..." | "Turn on checkpoints", "Activate the checkpointer" |
| Thread IDs | "Pass a thread ID in the config" | "Add thread_id", "Include thread ID" |
| Graph compilation | "Compile the graph with..." | "Build the graph", "Create the graph" |

---

## 🚫 Common Mistakes to Avoid

### Case Issues

❌ **Wrong:** "The langgraph framework uses a StateGraph"
✅ **Correct:** "The LangGraph framework uses a StateGraph"

❌ **Wrong:** "View traces in langsmith"
✅ **Correct:** "View traces in LangSmith"

❌ **Wrong:** "Debug using studio"
✅ **Correct:** "Debug using Studio" (after first mention)

### Inconsistent Abbreviations

❌ **Wrong:** "HITL", then "Human in the loop", then "hitl"
✅ **Correct:** "Human-in-the-Loop (HITL)" first, then "HITL" consistently

❌ **Wrong:** "K8s" then "Kubernetes" interchangeably
✅ **Correct:** Choose one per context (prefer "K8s" for course)

### Spacing and Hyphenation

❌ **Wrong:** "State Graph", "StateGraph", "state-graph" inconsistently
✅ **Correct:** Always "StateGraph" (CamelCase, one word)

❌ **Wrong:** "Thread-ID", "threadid", "ThreadID"
✅ **Correct:** "Thread ID" (two words in prose), `thread_id` (in code)

---

## 🔍 Terminology Audit Checklist

When reviewing documents, check for:

- [ ] LangGraph/LangSmith capitalization correct
- [ ] Studio vs LangGraph Studio usage follows progressive disclosure
- [ ] Checkpointer vs Checkpoint used correctly
- [ ] HITL consistently capitalized
- [ ] Node/Edge/State capitalized when concept references
- [ ] Code examples use correct casing (lowercase snake_case)
- [ ] Acronyms (API, LLM, CNCF) consistently all-caps
- [ ] Version numbers use lowercase "v" (v0.1, v1.0)
- [ ] Section references capitalize "Section"
- [ ] URLs and paths use appropriate lowercase

---

## 📚 Quick Reference

**Most Common Issues:**

1. **"langgraph" in prose** → Should be "LangGraph"
2. **"studio" standalone** → Should be "Studio" after first mention
3. **"langsmith" in prose** → Should be "LangSmith"
4. **"section 20"** → Should be "Section 20"
5. **"node" as concept** → Should be "Node"
6. **"hitl"** → Should be "HITL" (all caps)

---

## 🛠️ Find/Replace Guidelines

### Safe Replacements

These can typically be replaced globally:

| Find | Replace | Exceptions |
|------|---------|------------|
| `(?<!import )langgraph(?! )` | LangGraph | Skip if after "import" or before "-cli" |
| `section (\d+)` | Section $1 | In prose only, not in paths |
| `langsmith(?!\.|\-)` | LangSmith | Skip if followed by `.` or `-` (package refs) |

### Manual Review Required

These need context-specific decisions:

- "studio" → May be "Studio" or stay lowercase (URLs, package names)
- "node"/"edge"/"state" → Capitalize if concept, lowercase if code
- "agent" → Capitalize if referring to "the Agent", lowercase if generic

---

## 📖 Terminology Evolution

As the course develops, new terms may be introduced. When adding new terminology:

1. Add to Section 10 terminology guide
2. Update this standards document
3. Use consistently in new content
4. Consider retroactive updates to existing content

---

**For questions about terminology**, refer to:
- Section 10 README: Student-facing terminology guide
- This document: Editorial standards for contributors
- CONTRIBUTING.md: Guidelines for pull requests
