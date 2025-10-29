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

## What You'll Master

**Debugging Mastery v1.0** - Complete toolkit for production AI agents:
- Advanced Studio techniques for interactive debugging
- Deep trace analysis with LangSmith
- Performance profiling and optimization
- Production incident investigation
- Cost optimization strategies
- Combining tools for complex debugging scenarios
- Professional debugging workflows

## Prerequisites

- Completed Sections 20, 30, 40, 50, 60, and 70
- LangGraph Studio installed (`langgraph-cli`)
- LangSmith account active with tracing enabled
- Familiarity with all three observability tools

## Key New Concepts

### 1. Input Validation

Validate user inputs before processing:

```python
class InputValidator:
    @staticmethod
    def validate_question(question: str) -> Tuple[bool, Optional[str]]:
        # Check empty
        if not question or not question.strip():
            return False, "Question cannot be empty"

        # Check length
        if len(question) > 500:
            return False, "Question too long"

        # Check for suspicious patterns
        suspicious = ["<script>", "DROP TABLE", "'; --"]
        if any(pattern in question for pattern in suspicious):
            return False, "Invalid input detected"

        return True, None
```

### 2. Error Handling Classes

Centralized error management:

```python
class ErrorHandler:
    @staticmethod
    def handle_llm_error(error: Exception, state: dict) -> dict:
        logger.error(f"LLM error: {error}")

        if "rate_limit" in str(error).lower():
            return {
                "answer": "Rate limit reached. Try again later.",
                "error": "rate_limit"
            }
        # ... more cases
```

### 3. Retry Logic

Automatic retries for transient failures:

```python
def safe_answer_with_search(state: AgentState) -> dict:
    max_retries = 3
    retry_count = 0

    while retry_count < max_retries:
        try:
            response = llm.invoke(prompt)
            return {"answer": response.content}
        except Exception as e:
            retry_count += 1
            logger.warning(f"Attempt {retry_count} failed: {e}")

            if retry_count >= max_retries:
                return ErrorHandler.handle_llm_error(e, state)
```

### 4. Comprehensive Logging

Professional logging configuration:

```python
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('k8s_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)
```

### 5. Performance Metrics

Track system performance:

```python
def add_performance_metrics(state: AgentState) -> dict:
    metrics = {
        "search_count": len(state["search_results"]),
        "validation_attempts": len(state["validation_attempts"]),
        "token_count": state["token_count"],
        "timestamp": time.time()
    }
    logger.info(f"Metrics: {json.dumps(metrics)}")
    return {"metrics": metrics}
```

## Implementation Steps

### Step 1: Add Input Validation

```python
class InputValidator:
    @staticmethod
    def validate_question(question: str) -> Tuple[bool, Optional[str]]:
        if not question or not question.strip():
            return False, "Question cannot be empty"

        if len(question) > 500:
            return False, "Question too long (max 500 characters)"

        suspicious_patterns = ["<script>", "DROP TABLE", "'; --", "DELETE FROM"]
        if any(pattern in question for pattern in suspicious_patterns):
            return False, "Invalid input detected"

        return True, None

    @staticmethod
    def sanitize_question(question: str) -> str:
        return question.strip()[:500]
```

### Step 2: Create Error Handler Class

```python
class ErrorHandler:
    @staticmethod
    def handle_llm_error(error: Exception, state: dict) -> dict:
        logger.error(f"LLM error: {error}")

        error_str = str(error).lower()

        if "rate" in error_str and "limit" in error_str:
            return {
                "answer": "⚠️ Rate limit reached. Please try again in a moment.",
                "error": "rate_limit"
            }
        elif "timeout" in error_str:
            return {
                "answer": "⚠️ Request timeout. Try simplifying your question.",
                "error": "timeout"
            }
        else:
            return {
                "answer": "⚠️ An error occurred. Please try rephrasing your question.",
                "error": str(error)
            }

    @staticmethod
    def handle_search_error(error: Exception) -> dict:
        logger.error(f"Search error: {error}")
        return {
            "search_results": [],
            "answer": "⚠️ Could not search documentation. Providing answer from knowledge base.",
            "error": "search_failed"
        }
```

### Step 3: Add Retry Logic

```python
def safe_answer_with_search(state: AgentState) -> dict:
    max_retries = 3
    retry_count = 0

    while retry_count < max_retries:
        try:
            # Build prompt and generate answer
            response = llm.invoke(prompt)
            logger.info("Answer generated successfully")
            return {"answer": response.content}
        except Exception as e:
            retry_count += 1
            logger.warning(f"Answer generation failed (attempt {retry_count}): {e}")

            if retry_count >= max_retries:
                return ErrorHandler.handle_llm_error(e, state)

    return {"answer": "Failed after retries", "error": "max_retries"}
```

### Step 4: Configure Logging

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('k8s_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)
```

### Step 5: Add Performance Metrics

```python
def add_performance_metrics(state: AgentState) -> dict:
    metrics = {
        "search_count": len(state.get("search_results", [])),
        "validation_attempts": len(state.get("validation_attempts", [])),
        "token_count": state.get("token_count", 0),
        "timestamp": time.time()
    }

    logger.info(f"Performance metrics: {json.dumps(metrics)}")
    return {"metrics": metrics}
```

### Step 6: Build Production Graph

```python
def create_production_graph():
    graph = StateGraph(AgentState)

    # Add all nodes with safety wrappers
    graph.add_node("validate_input", validate_input)
    graph.add_node("manage_context", manage_context)
    graph.add_node("route", route_question)
    graph.add_node("check_approval", check_approval)
    graph.add_node("search", safe_search_k8s_docs)  # Safe wrapper
    graph.add_node("answer_with_search", safe_answer_with_search)  # Retry logic
    graph.add_node("answer_direct", answer_directly)
    graph.add_node("validate", validate_answer)
    graph.add_node("refine", refine_answer)
    graph.add_node("add_metrics", add_performance_metrics)  # Metrics

    # Wire up flow
    graph.set_entry_point("validate_input")
    graph.add_edge("validate_input", "manage_context")
    # ... rest of edges from Section 70 ...
    graph.add_edge("add_metrics", END)

    return graph.compile(
        checkpointer=checkpointer,
        interrupt_before=["search"]
    )
```

### Step 7: Create Production CLI

```python
def main():
    print("🚀 K8s Troubleshooter v1.0 - Production Ready")
    print("=" * 60)
    print("\nEnter your Kubernetes questions. Type 'quit' to exit.\n")

    app = create_production_graph()
    thread_id = "cli-session"

    while True:
        try:
            question = input("\n❓ Your question: ").strip()

            if question.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break

            if not question:
                continue

            config = {"configurable": {"thread_id": thread_id}}
            result = app.invoke({"question": question}, config=config)

            print(f"\n💡 Answer:\n{result['answer']}")

            if result.get("metrics"):
                print(f"\n📊 Metrics: {result['metrics']}")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            print(f"\n⚠️ Error: {e}")
```

## Graph Flow

```
validate_input → manage_context → route → check_approval → (search | direct)
                                                               ⏸️ INTERRUPT
                                                               ↓
                                                          answer → validate → (retry | finish)
                                                                                      ↓
                                                                                 add_metrics → END
```

## Testing

```bash
PYTHONPATH=. .venv/bin/python -m unittest tests.test_section_80 -v
```

All 19 tests should pass.

## Success Criteria

- ✅ Input validation rejects invalid/malicious input
- ✅ Error handling prevents crashes
- ✅ Retry logic handles transient failures
- ✅ Logging captures all operations
- ✅ Performance metrics tracked
- ✅ CLI provides professional UX
- ✅ All features from Sections 20-70 work together
- ✅ All tests pass

## Production Checklist

Before deploying to production:

- [ ] All error paths tested
- [ ] Logging configured appropriately
- [ ] API keys secured (not in code)
- [ ] Rate limiting implemented
- [ ] Input validation comprehensive
- [ ] Metrics exportable for monitoring
- [ ] Documentation complete
- [ ] Load testing performed

## Common Issues

**Problem:** Infinite retry loops
**Solution:** Set max_retries limit (default: 3)

**Problem:** Log file grows too large
**Solution:** Use RotatingFileHandler with size limits

**Problem:** Sensitive data in logs
**Solution:** Sanitize inputs before logging

**Problem:** Metrics slow down execution
**Solution:** Track metrics asynchronously or batch them

## Monitoring in Production

### Log Analysis

```bash
# View errors only
grep "ERROR" k8s_agent.log

# Count by error type
grep "ERROR" k8s_agent.log | awk '{print $NF}' | sort | uniq -c

# Track performance
grep "Performance metrics" k8s_agent.log | tail -10
```

### Metrics Dashboard

Export metrics to monitoring system:
- Search count: Track API usage
- Validation attempts: Monitor answer quality
- Token count: Manage costs
- Timestamp: Response time analysis

## What You've Built

Congratulations! You've built a complete production-ready LangGraph agent that:

**v0.1 (Section 20)**: Simple hardcoded Q&A
**v0.2 (Section 30)**: Smart routing + documentation search
**v0.3 (Section 40)**: Self-correction with validation loops
**v0.4 (Section 50)**: Conversation memory + context management
**v0.5 (Section 60)**: Persistence + session management
**v0.6 (Section 70)**: Human-in-the-loop approval
**v1.0 (Section 80)**: Production-ready with full error handling

## Next Steps

To continue improving your agent:

1. **Deployment**: Deploy to cloud platform (AWS, GCP, Azure)
2. **Monitoring**: Integrate with Prometheus/Grafana
3. **Scaling**: Add load balancing and caching
4. **Security**: Implement authentication and rate limiting
5. **Features**: Add multi-language support, voice interface

## Resources

- [Python Logging Best Practices](https://docs.python.org/3/howto/logging.html)
- [Error Handling Patterns](https://docs.python.org/3/tutorial/errors.html)
- [Production Deployment Guide](https://langchain-ai.github.io/langgraph/deployment/)

## Final Thoughts

You've completed the entire LangGraph curriculum! You now have:
- Deep understanding of StateGraph architecture
- Practical experience building complex agents
- Production-ready code patterns
- Complete K8s troubleshooting agent

**Well done! 🎉**

---

**Congratulations on completing the K8s Troubleshooter project!** 🚀

You've built a sophisticated AI agent from the ground up, learning every aspect of LangGraph along the way.
