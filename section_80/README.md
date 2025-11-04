# Section 80: Tool Mastery - Advanced Debugging & Optimization

**Duration**: 6-8 hours
**Theme**: "Mastering Your Debugging Tools"

## Learning Objectives

- Master LangGraph Studio for interactive debugging
- Analyze LangSmith traces for performance optimization
- Combine debugging tools for comprehensive troubleshooting
- Debug complex production issues using traces
- Optimize agent performance using observability data
- Apply debugging strategies to real-world scenarios
- Build professional debugging workflows

## Course Narrative

You've built a sophisticated K8s Troubleshooting Agent through 7 sections. You've learned:
- **Section 20**: Graph structure visualization
- **Section 40**: Interactive debugging with Studio
- **Section 60**: Production tracing with LangSmith
- **Section 70**: Debugging HITL workflows

**Now**: Master these tools for production-level debugging and optimization.

**The reality**: Your agent works, but:
- "Why is it slow for some queries?"
- "How do I find the bottleneck?"
- "What's causing this production error?"
- "How can I reduce costs?"

**Tool mastery answers these questions.**

---

## 📍 Your Learning Journey

```
✅ Section 10: Setup & Foundation
✅ Section 20: Foundation
✅ Section 30: Routing & Tools
✅ Section 40: Self-Correction
✅ Section 50: Memory & Streaming
✅ Section 60: Persistence
✅ Section 70: Human-in-the-Loop
👉 Section 80: Production Mastery (You are here!)
```

**Progress**: 🟩🟩🟩🟩🟩🟩🟩⬜ (7/8 sections complete) - **Final Section!** 🎉

---

## Prerequisites

- Completed Sections 20-70 (all previous sections)
- Agent is fully functional with all features
- Comfortable with Studio (Section 40) and LangSmith (Section 60)

### Building On All Previous Sections

This is the capstone section that ties everything together. You've built:

- **Graph Foundation** (Section 20) - Basic StateGraph structure
- **Smart Routing** (Section 30) - Conditional logic and tool integration
- **Self-Correction** (Section 40) - Reducers and validation loops + Studio debugging
- **Memory & UX** (Section 50) - Conversation history and streaming
- **Persistence** (Section 60) - Checkpointing and LangSmith tracing
- **Human Oversight** (Section 70) - HITL patterns with interrupts

**New in this section:**
- Advanced Studio debugging techniques (comparative debugging, state mutation tracking)
- Production trace analysis with LangSmith (performance, costs, errors)
- Combining tools for complete debugging workflows
- Real-world optimization strategies

💡 **This is where it all comes together**: You've learned each tool individually. Now you'll master using them in combination to build, debug, and optimize production AI agents.

---

## Part 1: LangGraph Studio Deep Dive (60%)

### Advanced Studio Techniques

#### 1. Comparative Debugging

**Scenario:** Route logic changed, need to verify behavior

**Technique:**
1. Run old version in Studio
2. Note execution path + state at each node
3. Make code changes (Studio hot-reloads!)
4. Run same query again
5. Compare: Which nodes changed? How did state differ?

**Example:**
```
Before change:
route → answer_direct (is_simple=True)

After change:
route → search → answer_with_search (is_simple=False)

Analysis: Routing logic now classifies question as complex
```

#### 2. State Mutation Tracking

**Problem:** State not updating as expected

**Studio technique:**
1. Enable "Show State Diffs" in Studio
2. Step through execution
3. At each node, see exactly what changed:
   - Green: Fields added/updated
   - Red: Fields removed
   - Yellow: Fields unchanged

**Use case:** "Why didn't `is_valid` change to True?"
→ See that validate node didn't return `is_valid` field!

#### 3. Breakpoint Debugging

**Studio as interactive debugger:**
1. Set interrupt before specific node
2. When execution pauses, inspect full state
3. Modify state manually if needed
4. Resume execution
5. Verify fix worked

**Pattern:**
```python
# In langgraph.json
{
  "graphs": {
    "debug": "./section_80/solution/agent.py:create_graph"
  }
}

# Studio will pause before validation
# Manually set: is_valid=True
# Watch what happens next
```

#### 4. Performance Profiling in Studio

Studio shows timing for each node:
- Which node is slowest?
- Is search taking too long?
- Is LLM call the bottleneck?

**Optimization workflow:**
1. Run slow query in Studio
2. Note node timings
3. Click slowest node
4. Analyze what it's doing
5. Optimize (reduce API calls, cache results, etc.)
6. Re-run and verify improvement

#### 5. Reducer Visualization

**For complex state with reducers:**
- Watch `validation_attempts` list grow
- See `messages` history accumulate
- Verify reducer logic works correctly

**Studio shows:**
- Before: `validation_attempts: [{attempt: 1}]`
- After: `validation_attempts: [{attempt: 1}, {attempt: 2}]`

Clear visual proof reducer is working!

### Studio Best Practices

**During development:**
- Always run Studio when building new features
- Use Step mode for first execution
- Set breakpoints at decision points
- Compare before/after changes

**When debugging:**
- Reproduce issue in Studio first
- Use state inspection to find root cause
- Test fix in Studio before deploying
- Document findings for team

---

## Part 2: LangSmith Trace Analysis (30%)

### Advanced Trace Analysis Patterns

#### 1. Performance Optimization

**Goal:** Reduce average query time from 15s to 5s

**LangSmith analysis:**
1. Filter traces by: last 7 days, status=success
2. Sort by: duration (longest first)
3. Find common pattern:
   - 80% of time in `search` node
   - Making 5 API calls per search
4. **Optimization:** Reduce to 3 API calls
5. **Verify:** Average time now 7s (53% improvement!)

**Metrics to track:**
- p50, p95, p99 latencies
- Slowest node per query type
- API call counts
- Token usage per query

#### 2. Cost Analysis

**Goal:** Understand and reduce API costs

**LangSmith dashboard analysis:**
1. Go to project overview
2. See total token usage: 2.5M tokens/month
3. Estimated cost: $3.75/month
4. Drill down:
   - Which queries use most tokens?
   - Which node generates longest prompts?
   - Are we including unnecessary context?

**Optimization strategies:**
- Trim conversation history more aggressively
- Use cheaper model (gpt-4o-mini vs gpt-4)
- Cache common queries
- Reduce `max_results` in search

**After optimization:**
- Token usage: 1.2M tokens/month
- Cost: $1.80/month (52% reduction!)

#### 3. Error Pattern Analysis

**Goal:** Find and fix recurring errors

**LangSmith filtering:**
1. Filter by: status=error, last 30 days
2. Group by: error type
3. Find: 45 traces with "RateLimitError"
4. Click into one trace
5. See: All errors at 2-3 PM (peak usage)

**Root cause:** No rate limiting, all users hit API simultaneously

**Solution:** Implement request queuing

#### 4. User Behavior Analysis

**Goal:** Understand how users interact with agent

**LangSmith analysis:**
1. Group traces by thread_id (user session)
2. Calculate:
   - Average questions per session: 3.2
   - Most common question types
   - Which features unused
3. **Insights:**
   - 60% of queries are simple (don't need search)
   - Validation loop rarely needed (5% of queries)
   - Human approval triggered 15% of time

**Product decisions:**
- Optimize simple query path (most common)
- Consider removing validation (rarely helps)
- Review approval threshold (too aggressive?)

#### 5. A/B Testing with Traces

**Scenario:** Testing new prompt vs. old prompt

**Pattern:**
1. Add metadata: `{"prompt_version": "v2"}`
2. Deploy to 50% of users
3. After 1 week, compare in LangSmith:
   - Filter v1: `metadata.prompt_version = "v1"`
   - Filter v2: `metadata.prompt_version = "v2"`
4. Compare metrics:
   - Token usage: v1=500, v2=350 (30% reduction!)
   - Quality: Manual review shows v2 better
5. **Decision:** Roll out v2 to 100%

### LangSmith Best Practices

**Production monitoring:**
- Check dashboard daily
- Set up alerts for errors
- Review weekly performance reports
- Track cost trends

**Optimization workflow:**
1. Identify bottleneck in traces
2. Hypothesize cause
3. Test fix in Studio
4. Deploy to prod
5. Verify improvement in LangSmith
6. Repeat

---

## Part 3: Combining Tools (10%)

### Integrated Debugging Workflow

**Problem:** Production user reports agent is slow

**Step 1: LangSmith - Identify issue**
1. Find user's traces (thread_id from logs)
2. See: Queries taking 30-45 seconds
3. Identify: `search` node taking 35 seconds (!)
4. Note: Search query was: "kubernetes comprehensive guide networking security rbac"

**Step 2: Studio - Reproduce locally**
1. Run same query in Studio
2. Step through execution
3. At `search` node:
   - See it's searching for very broad query
   - Tavily times out, retries multiple times
4. **Root cause:** Query too broad

**Step 3: Studio - Test fix**
1. Modify routing logic:
   ```python
   # Limit search query length
   search_query = state['question'][:100]  # Truncate
   ```
2. Re-run in Studio
3. Search completes in 3 seconds!

**Step 4: Deploy + Verify in LangSmith**
1. Deploy fix to production
2. Check LangSmith after 24 hours
3. Verify: Average search time now 4 seconds
4. Success!

### When to Use Which Tool

| Situation | Tool | Why |
|-----------|------|-----|
| Designing new graph | Visualization | See structure |
| Developing new feature | Studio | Interactive testing |
| Query behaves oddly | Studio | Step through execution |
| Production error | LangSmith | Historical trace |
| Performance issues | LangSmith | Aggregate analysis |
| Cost optimization | LangSmith | Token usage metrics |
| Testing fix | Studio | Fast iteration |
| Verifying deployment | LangSmith | Real user data |

### Observability Decision Tree

**Quick Guide: "Which tool should I use right now?"**

```
START: What are you trying to do?
│
├─ 🎨 Design/Plan
│  ├─ "I want to see my graph structure"
│  │  └─ ✅ USE: Visualization (graph.get_graph().draw_mermaid_png())
│  │
│  └─ "I'm planning a new feature"
│     └─ ✅ USE: Visualization → Studio (prototype and test)
│
├─ 💻 Development/Testing
│  ├─ "I'm building a new feature"
│  │  └─ ✅ USE: Studio (interactive development with hot reload)
│  │
│  ├─ "Something's not working as expected"
│  │  └─ ✅ USE: Studio (step through, inspect state at each node)
│  │
│  ├─ "I need to test a fix quickly"
│  │  └─ ✅ USE: Studio (fast iteration cycle)
│  │
│  └─ "I want to debug state changes"
│     └─ ✅ USE: Studio (state diff view, breakpoints)
│
├─ 🚀 Production Issues
│  ├─ "User reported an error"
│  │  └─ ✅ USE: LangSmith (find trace, analyze what happened)
│  │
│  ├─ "Agent is slow/timing out"
│  │  └─ ✅ USE: LangSmith (analyze duration, find bottleneck)
│  │
│  ├─ "Costs are too high"
│  │  └─ ✅ USE: LangSmith (token usage dashboard, optimize expensive queries)
│  │
│  └─ "Errors spiking in production"
│     └─ ✅ USE: LangSmith (filter by errors, group by type, find pattern)
│
├─ 🔍 Analysis/Optimization
│  ├─ "How are users actually using my agent?"
│  │  └─ ✅ USE: LangSmith (aggregate traces, user behavior analysis)
│  │
│  ├─ "Which queries are slowest?"
│  │  └─ ✅ USE: LangSmith (sort by duration, p95/p99 latencies)
│  │
│  └─ "Is my recent change improving performance?"
│     └─ ✅ USE: LangSmith (before/after comparison, A/B testing with metadata)
│
└─ 🔄 Complete Workflow
   └─ "Detect → Investigate → Fix → Deploy"
      └─ ✅ USE: LangSmith (detect) → Studio (fix) → LangSmith (verify)
```

**Decision Flowchart:**

```
                    ┌─────────────────┐
                    │  Where are you? │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │                             │
         ┌────▼────┐                   ┌────▼────┐
         │ Local   │                   │Production│
         │Development│                 │/Deployed │
         └────┬────┘                   └────┬────┘
              │                             │
    ┌─────────┼─────────┐          ┌────────┼────────┐
    │                   │          │                 │
┌───▼───┐          ┌───▼───┐  ┌───▼────┐      ┌────▼─────┐
│Design │          │Debug  │  │Monitor │      │Analyze   │
│       │          │Test   │  │Errors  │      │Optimize  │
└───┬───┘          └───┬───┘  └───┬────┘      └────┬─────┘
    │                  │          │                 │
    ▼                  ▼          ▼                 ▼
Visualization       Studio    LangSmith        LangSmith
graph.png          localhost   Traces          Analytics
```

**Pro Tips:**

- **Studio is for "right now"** - Use when actively developing/debugging locally
- **LangSmith is for "what happened"** - Use for historical analysis and production monitoring
- **Start with Studio**, graduate to LangSmith when deploying
- **Use both together**: Reproduce production issues (LangSmith) locally (Studio)

### The Complete Debugging Loop

**1. Detect** (LangSmith)
→ Monitoring alerts you to issue

**2. Investigate** (LangSmith)
→ Find affected traces, identify pattern

**3. Reproduce** (Studio)
→ Recreate issue locally

**4. Fix** (Studio)
→ Test solution interactively

**5. Deploy** (Production)
→ Ship the fix

**6. Verify** (LangSmith)
→ Confirm issue resolved

**7. Monitor** (LangSmith)
→ Watch for regressions

---

## Hands-On: Master Debugging Exercise

**Goal:** Debug and optimize your K8s Troubleshooter end-to-end

### Challenge 1: Find the Performance Bottleneck

**Setup:**
```bash
cd section_80/solution
python agent.py
# Ask: "Explain Kubernetes networking, RBAC, security, and best practices in detail"
```

**Tasks:**
1. Use LangSmith to find slowest node
2. Use Studio to understand why it's slow
3. Optimize the slow node
4. Verify improvement in both tools

**Success criteria:**
- Identify exact bottleneck (which node, why)
- Reduce query time by >30%
- Document optimization

### Challenge 2: Debug State Management Issue

**Synthetic bug:**
Validation loop runs exactly 3 times, even for perfect answers.

**Tasks:**
1. Reproduce in Studio
2. Use Studio to inspect state at each validation
3. Find the bug in `should_retry` logic
4. Fix and verify

**Hints:**
- Check when `is_valid` becomes True
- Check `should_retry` logic
- Are we checking validity before attempts?

**Success criteria:**
- Identify root cause
- Fix loop to stop when valid
- Verify with test cases

### Challenge 3: Cost Optimization

**Goal:** Reduce token usage by 40%

**Tasks:**
1. Analyze token usage in LangSmith
2. Find highest-cost operations
3. Optimize prompts/context
4. Measure improvement

**Strategies to try:**
- Trim conversation history more aggressively
- Reduce search results included in prompts
- Use shorter system prompts
- Cache common answers

**Success criteria:**
- Document current token usage
- Implement optimizations
- Measure 40%+ reduction

### Challenge 4: Production Incident Investigation

**Scenario:** User reports: "Agent gave wrong kubectl command"

**Tasks:**
1. Find trace in LangSmith (search by question text)
2. Analyze what went wrong:
   - What was the search query?
   - What docs were found?
   - What was in the LLM prompt?
   - Why was command wrong?
3. Test fix in Studio
4. Document incident report

**Success criteria:**
- Complete root cause analysis
- Verify fix works
- Write incident summary

---

## Professional Debugging Workflows

### Workflow 1: Feature Development

1. **Design:** Visualize new graph structure
2. **Implement:** Write node functions
3. **Test:** Use Studio to verify each node
4. **Iterate:** Fix issues in Studio (hot reload)
5. **Validate:** Run test cases, check state
6. **Deploy:** Ship to production
7. **Monitor:** Watch traces in LangSmith

### Workflow 2: Bug Investigation

1. **Report:** User reports issue
2. **Find:** Locate trace in LangSmith
3. **Analyze:** Understand what went wrong
4. **Reproduce:** Recreate in Studio
5. **Fix:** Test solution in Studio
6. **Verify:** Deploy and check LangSmith
7. **Document:** Record findings

### Workflow 3: Performance Optimization

1. **Baseline:** Measure current performance (LangSmith)
2. **Profile:** Find bottlenecks (LangSmith + Studio)
3. **Hypothesize:** Form theory about cause
4. **Test:** Try optimization in Studio
5. **Measure:** Check improvement
6. **Deploy:** Ship if successful
7. **Verify:** Confirm in production (LangSmith)

---

## Production Streaming Patterns

In Section 50, you learned basic streaming concepts. Here are advanced patterns for production deployments.

### Web Applications with FastAPI

Stream responses using Server-Sent Events (SSE):

```python
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from langgraph.graph import StateGraph

app = FastAPI()
agent_app = StateGraph(...)  # Your compiled graph

@app.post("/query")
async def query_agent(question: str):
    """Stream agent responses to web clients"""

    async def generate():
        """Generator for SSE streaming"""
        try:
            for event in agent_app.stream(
                {"question": question},
                stream_mode="updates",
                config={"configurable": {"thread_id": "web-user"}}
            ):
                for node_name, output in event.items():
                    # Stream answer chunks
                    if "answer_chunk" in output:
                        yield f"data: {output['answer_chunk']}\n\n"

                    # Stream status updates
                    if "status" in output:
                        yield f"data: [STATUS] {output['status']}\n\n"

        except Exception as e:
            # Stream error to client
            yield f"data: [ERROR] {str(e)}\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
        }
    )
```

**Client-side (JavaScript):**

```javascript
const eventSource = new EventSource('/query?question=What+is+a+pod');

eventSource.onmessage = (event) => {
    if (event.data.startsWith('[STATUS]')) {
        // Update status indicator
        statusDiv.textContent = event.data.replace('[STATUS] ', '');
    } else if (event.data.startsWith('[ERROR]')) {
        // Handle error
        console.error(event.data);
        eventSource.close();
    } else {
        // Append answer chunk
        answerDiv.textContent += event.data;
    }
};

eventSource.onerror = () => {
    eventSource.close();
};
```

### Rich Terminal Interfaces

For CLI applications, use Rich for sophisticated UI:

```python
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

def run_agent_with_rich_ui(question: str):
    """Run agent with live-updating Rich UI"""

    with Live(console=console, refresh_per_second=10) as live:
        status_text = ""
        answer_text = ""

        for event in app.stream(
            {"question": question},
            stream_mode="updates"
        ):
            for node, output in event.items():
                # Update status
                if "status" in output:
                    status_text = output["status"]

                # Accumulate answer
                if "answer_chunk" in output:
                    answer_text += output["answer_chunk"]

                # Update display with styled panel
                content = f"[bold cyan]{status_text}[/bold cyan]\n\n{answer_text}"
                live.update(Panel(content, title="K8s Troubleshooter", border_style="blue"))
```

**With progress bars:**

```python
def run_with_progress():
    """Show progress for multi-step operations"""

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:

        task = progress.add_task("Processing...", total=None)

        for event in app.stream(state, stream_mode="updates"):
            for node, output in event.items():
                if "status" in output:
                    progress.update(task, description=output["status"])
```

### WebSocket Streaming

For real-time bidirectional communication:

```python
from fastapi import WebSocket
import json

@app.websocket("/ws/agent")
async def websocket_agent(websocket: WebSocket):
    """Bidirectional WebSocket for agent interaction"""
    await websocket.accept()

    try:
        while True:
            # Receive question from client
            data = await websocket.receive_text()
            question_data = json.loads(data)

            # Stream response
            for event in agent_app.stream(
                {"question": question_data["question"]},
                stream_mode="updates"
            ):
                for node_name, output in event.items():
                    # Send each update as JSON
                    await websocket.send_json({
                        "node": node_name,
                        "output": output
                    })

            # Signal completion
            await websocket.send_json({"status": "complete"})

    except Exception as e:
        await websocket.send_json({"error": str(e)})
        await websocket.close()
```

### Error Recovery in Streams

Robust error handling for production:

```python
def stream_with_recovery(question: str):
    """Stream with graceful error recovery"""

    try:
        for event in app.stream(
            {"question": question},
            stream_mode="updates",
            config={
                "recursion_limit": 50,
                "configurable": {"thread_id": "prod-user"}
            }
        ):
            try:
                for node_name, output in event.items():
                    # Process output
                    if "answer_chunk" in output:
                        yield output["answer_chunk"]

            except KeyError as e:
                # Handle missing expected fields
                yield f"\n[Warning: Unexpected output format]\n"
                continue

    except RecursionError:
        yield "\n[Error: Agent exceeded recursion limit]\n"

    except Exception as e:
        # Catch-all for unexpected errors
        yield f"\n[Error: {type(e).__name__}: {str(e)}]\n"
```

### Performance Optimization

**Buffer strategy for high-throughput:**

```python
from collections import deque
import asyncio

class StreamBuffer:
    """Buffer chunks for optimized streaming"""

    def __init__(self, buffer_size=10):
        self.buffer = deque(maxlen=buffer_size)
        self.flush_threshold = 0.8 * buffer_size

    def add(self, chunk):
        """Add chunk to buffer"""
        self.buffer.append(chunk)

        if len(self.buffer) >= self.flush_threshold:
            return self.flush()
        return None

    def flush(self):
        """Flush buffer and return combined chunks"""
        combined = "".join(self.buffer)
        self.buffer.clear()
        return combined

# Usage
buffer = StreamBuffer()
for event in app.stream(state, stream_mode="updates"):
    for node, output in event.items():
        if "answer_chunk" in output:
            flushed = buffer.add(output["answer_chunk"])
            if flushed:
                print(flushed, end="", flush=True)

# Final flush
if buffer.buffer:
    print(buffer.flush(), end="", flush=True)
```

### Best Practices Summary

**Production streaming should:**
1. **Handle errors gracefully** - Never crash the stream
2. **Provide feedback** - Status updates, progress indicators
3. **Optimize buffering** - Balance latency vs throughput
4. **Test thoroughly** - Simulate slow networks, interruptions
5. **Monitor performance** - Track stream latency in LangSmith
6. **Use appropriate protocol** - SSE for one-way, WebSocket for bidirectional
7. **Clean up resources** - Close connections properly

**Common pitfalls to avoid:**
- Not handling network interruptions
- Buffering too much (defeats streaming purpose)
- Missing error states in UI
- Not testing with realistic data sizes
- Ignoring connection timeouts

---

## Testing

**Run Section 80 Tests:**

```bash
# From project root
python -m unittest tests.test_section_80 -v

# Or with uv
uv run python -m unittest tests.test_section_80 -v
```

**What These Tests Validate:**
- ✅ Production error handling mechanisms
- ✅ Input validation and sanitization
- ✅ Retry logic with exponential backoff
- ✅ Safe execution with error boundaries
- ✅ Performance metrics tracking
- ✅ Logging configuration
- ✅ Production-ready graph compilation

**Expected**: All 18 tests pass. See `tests/README.md` for debugging help.

**Note**: Section 80 tests validate production-ready patterns including error handling, validation, and safety mechanisms that ensure your agent is ready for real-world deployment.

---

## Final Project: Your Debugging Portfolio

**Goal:** Demonstrate mastery of all debugging tools

**Deliverables:**

1. **Performance Report**
   - Current metrics (latency, cost, errors)
   - Identified bottlenecks
   - Optimization recommendations
   - Expected improvements

2. **Debug Session Recording**
   - Record Studio session debugging an issue
   - Narrate your thought process
   - Show how you used state inspection
   - Demonstrate fix working

3. **Trace Analysis**
   - Export LangSmith traces
   - Analyze patterns (user behavior, errors, costs)
   - Create visualizations
   - Make data-driven recommendations

4. **Incident Report**
   - Real or synthetic production issue
   - Root cause analysis using traces
   - Fix implementation
   - Verification steps

**Assessment Criteria:**
- Effective use of Studio for interactive debugging
- Proper trace analysis with LangSmith
- Clear documentation of findings
- Measurable improvements
- Professional presentation

---

## Summary

You've now mastered the complete observability stack for production AI agents:

**Three Pillars of Observability:**
1. **Visualization** - See graph structure (design time)
2. **Studio** - Debug interactively (development time)
3. **LangSmith** - Analyze historically (production time)

**Professional Skills:**
- Interactive debugging with Studio
- Production trace analysis
- Performance optimization
- Cost reduction strategies
- Incident investigation
- A/B testing with traces

**What's Next:**
- Apply these skills to your own agents
- Build debugging into your development workflow
- Monitor production with LangSmith
- Continuously optimize based on data

**You're now equipped to build, debug, and optimize production AI agents!** 🚀

---

**Congratulations on completing the K8s Troubleshooter curriculum!**

You've built a sophisticated agent from scratch and learned every aspect of LangGraph along the way. You now have production-ready skills used by companies like Uber, LinkedIn, and Klarna.

**Keep building!** 🎉
