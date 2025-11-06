# ABOUTME: Section 80 Solution - Production-Ready K8s Troubleshooter
# ABOUTME: Adds comprehensive error handling, input validation, logging,
# ABOUTME: retry logic, and performance monitoring

import logging
import json
import time
from typing import TypedDict, Literal, Annotated, Optional, Tuple
from operator import add
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI
import tiktoken

load_dotenv()

# Configure comprehensive logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('k8s_agent.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class AgentState(TypedDict):
    """Production-ready state with all features from previous sections"""
    question: str
    answer: str
    search_query: str
    search_results: list
    needs_search: bool
    validation_attempts: Annotated[list, add]
    is_valid: bool
    validation_feedback: str
    messages: Annotated[list, add_messages]
    conversation_summary: str
    token_count: int
    requires_approval: bool
    error: Optional[str]  # Track errors for debugging
    metrics: Optional[dict]  # Performance metrics


class InputValidator:
    """Validate and sanitize user inputs"""

    @staticmethod
    def validate_question(question: str) -> Tuple[bool, Optional[str]]:
        """
        Validate question format and content.

        Args:
            question: User's question to validate

        Returns:
            Tuple of (is_valid, error_message)
        """
        if not question or not question.strip():
            return False, "Question cannot be empty"

        if len(question) > 500:
            return False, "Question too long (max 500 characters)"

        # Check for suspicious patterns (basic security)
        suspicious_patterns = ["<script>", "DROP TABLE", "'; --", "DELETE FROM"]
        if any(pattern in question for pattern in suspicious_patterns):
            return False, "Invalid input detected"

        return True, None

    @staticmethod
    def sanitize_question(question: str) -> str:
        """
        Clean and truncate user input.

        Args:
            question: Raw user input

        Returns:
            Sanitized question string
        """
        return question.strip()[:500]


class ErrorHandler:
    """Centralized error handling for graceful degradation"""

    @staticmethod
    def handle_llm_error(error: Exception, state: dict) -> dict:
        """
        Handle LLM API errors with appropriate responses.

        Args:
            error: The exception that occurred
            state: Current agent state

        Returns:
            Dictionary with error answer and error type
        """
        logger.error(f"LLM error: {error}")

        error_str = str(error).lower()

        if "rate" in error_str and "limit" in error_str:
            return {
                "answer": "⚠️ Rate limit reached. Please try again in a moment.",
                "error": "rate_limit"
            }
        elif "timeout" in error_str:
            return {
                "answer": ("⚠️ Request timeout. The question might be too complex. "
                           "Try simplifying it."),
                "error": "timeout"
            }
        else:
            return {
                "answer": ("⚠️ An error occurred processing your question. "
                           "Please try rephrasing it."),
                "error": str(error)
            }

    @staticmethod
    def handle_search_error(error: Exception) -> dict:
        """
        Handle search tool errors gracefully.

        Args:
            error: The search exception

        Returns:
            Dictionary with empty results and fallback message
        """
        logger.error(f"Search error: {error}")
        return {
            "search_results": [],
            "answer": "⚠️ Could not search documentation. Providing answer from knowledge base.",
            "error": "search_failed"
        }


# Initialize checkpointer
checkpointer = MemorySaver()


# Initialize tools with error handling
try:
    search_tool = TavilySearchResults(
        max_results=3,
        search_depth="advanced",
        include_domains=["kubernetes.io", "cncf.io"]
    )
except Exception:
    search_tool = None
    logger.warning("Search tool initialization failed")

try:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
except Exception:
    llm = None
    logger.warning("LLM initialization failed")


# Core functions from previous sections
def count_tokens(text: str, model: str = "gpt-4") -> int:
    """Count tokens in text"""
    try:
        encoding = tiktoken.encoding_for_model(model)
        return len(encoding.encode(str(text)))
    except Exception:
        return len(str(text).split()) * 2


def manage_context(state: AgentState) -> dict:
    """Summarize conversation if context is too long"""
    messages = state.get("messages", [])
    total_tokens = sum(count_tokens(str(m)) for m in messages)

    MAX_TOKENS = 4000

    if total_tokens < MAX_TOKENS:
        return {"token_count": total_tokens}

    old_messages = messages[:-5] if len(messages) > 5 else []
    recent_messages = messages[-5:] if len(messages) > 5 else messages

    if old_messages and llm:
        summary_prompt = f"""Summarize this K8s troubleshooting conversation concisely:

{old_messages}

Focus on: Issues discussed, solutions provided, current context."""

        try:
            summary = llm.invoke(summary_prompt).content
            return {
                "conversation_summary": summary,
                "messages": recent_messages,
                "token_count": count_tokens(str(summary)) + sum(

                    count_tokens(str(m)) for m in recent_messages)
            }
        except Exception as e:
            logger.error(f"Context summarization failed: {e}")
            return {"token_count": total_tokens}

    return {"token_count": total_tokens}


def route_question(state: AgentState) -> dict:
    """Decide if we need to search docs"""
    question = state["question"].lower()
    simple_keywords = ["what is", "define", "explain"]
    basic_concepts = ["pod", "service", "deployment"]

    is_simple = any(kw in question for kw in simple_keywords)
    is_basic = any(concept in question for concept in basic_concepts)

    if is_simple and is_basic:
        return {"needs_search": False}
    else:
        return {"needs_search": True, "search_query": f"Kubernetes {state['question']}"}


def check_approval(state: AgentState) -> dict:
    """Determine if human approval is required"""
    question = state["question"].lower()

    dangerous_keywords = ["delete", "remove", "destroy", "terminate"]
    complex_keywords = ["troubleshoot", "debug", "investigate", "analyze"]

    needs_approval = (
        any(keyword in question for keyword in dangerous_keywords)
        or (state.get("needs_search", False)
            and any(keyword in question for keyword in complex_keywords))
    )

    return {"requires_approval": needs_approval}


# PRODUCTION: Safe search with error handling
def safe_search_k8s_docs(state: AgentState) -> dict:
    """
    Search with comprehensive error handling.

    Args:
        state: Current agent state

    Returns:
        Dictionary with search results or error
    """
    try:
        if not search_tool:
            return ErrorHandler.handle_search_error(Exception("Search tool not initialized"))

        results = search_tool.invoke(state["search_query"])
        logger.info(f"Search successful: {len(results)} results found")
        return {"search_results": results}
    except Exception as e:
        return ErrorHandler.handle_search_error(e)


# PRODUCTION: Safe answer generation with retry logic
def safe_answer_with_search(state: AgentState) -> dict:
    """
    Generate answer with error handling and retry logic.

    Args:
        state: Current agent state

    Returns:
        Dictionary with answer or error
    """
    max_retries = 3
    retry_count = 0

    while retry_count < max_retries:
        try:
            if not llm:
                raise Exception("LLM not initialized")

            context = "\n".join([
                f"{r['content']}" for r in state.get("search_results", [])[:3]
            ])

            recent_messages = (state.get("messages", [])[-5:]
                               if len(state.get("messages", [])) > 5
                               else state.get("messages", []))
            messages_context = "\n".join(
                [f"{m.get('role', 'user')}: {m.get('content', '')}"
                 for m in recent_messages])

            prompt = f"""You are helping troubleshoot Kubernetes issues.

Recent conversation:
{messages_context}

Documentation:
{context}

Question: {state['question']}

Provide a clear, practical answer with kubectl commands when appropriate."""

            response = llm.invoke(prompt)
            logger.info("Answer generated successfully")
            return {"answer": response.content}

        except Exception as e:
            retry_count += 1
            logger.warning(f"Answer generation failed (attempt {retry_count}): {e}")

            if retry_count >= max_retries:
                return ErrorHandler.handle_llm_error(e, state)

    return {"answer": "Failed to generate answer after retries", "error": "max_retries"}


def answer_directly(state: AgentState) -> dict:
    """Answer simple questions without search"""
    question = state["question"].lower()

    if "pod" in question:
        answer = "A Pod is the smallest deployable unit in Kubernetes..."
    elif "service" in question:
        answer = "A Service provides stable networking for Pods..."
    elif "deployment" in question:
        answer = "A Deployment manages the deployment and scaling of Pods..."
    else:
        answer = "I can answer questions about pods, services, and deployments."

    return {"answer": answer}


def route_decision(state: AgentState) -> Literal["search", "direct"]:
    """Routing decision"""
    return "search" if state["needs_search"] else "direct"


def validate_answer(state: AgentState) -> dict:
    """Validate answer quality"""
    prompt = f"""Evaluate this K8s answer:

Question: {state['question']}
Answer: {state['answer']}

Is it accurate, specific, and helpful?
Respond: VALID: [reason] or INVALID: [what's missing]"""

    try:
        if not llm:
            return {
                "is_valid": True,
                "validation_feedback": "Validation skipped - LLM unavailable",
                "validation_attempts": [{"attempt": 1}]
            }

        response = llm.invoke(prompt)
        is_valid = response.content.startswith("VALID")

        return {
            "is_valid": is_valid,
            "validation_feedback": response.content,
            "validation_attempts": [{"attempt": len(state.get("validation_attempts", [])) + 1}]
        }
    except Exception as e:
        logger.error(f"Validation error: {e}")
        return {
            "is_valid": True,
            "validation_feedback": "Validation skipped",
            "validation_attempts": [{"attempt": 1}]
        }


def refine_answer(state: AgentState) -> dict:
    """Refine answer based on feedback"""
    prompt = f"""Improve this answer:

Question: {state['question']}
Current: {state['answer']}
Feedback: {state['validation_feedback']}"""

    try:
        if not llm:
            return {"answer": state['answer']}

        response = llm.invoke(prompt)
        return {"answer": response.content}
    except Exception as e:
        logger.error(f"Refinement error: {e}")
        return {"answer": state['answer']}


def should_retry(state: AgentState) -> Literal["retry", "finish"]:
    """Retry decision"""
    max_attempts = 3
    attempts = len(state.get("validation_attempts", []))

    if state["is_valid"] or attempts >= max_attempts:
        return "finish"
    return "retry"


# PRODUCTION: Performance metrics tracking
def add_performance_metrics(state: AgentState) -> dict:
    """
    Add performance tracking metrics.

    Args:
        state: Current agent state

    Returns:
        Dictionary with metrics
    """
    metrics = {
        "search_count": len(state.get("search_results", [])),
        "validation_attempts": len(state.get("validation_attempts", [])),
        "token_count": state.get("token_count", 0),
        "timestamp": time.time()
    }

    logger.info(f"Performance metrics: {json.dumps(metrics)}")
    return {"metrics": metrics}


# PRODUCTION: Input validation node
def validate_input(state: AgentState) -> dict:
    """
    Validate user input before processing.

    Args:
        state: Current agent state

    Returns:
        Dictionary with sanitized question or error
    """
    is_valid, error_msg = InputValidator.validate_question(state["question"])

    if not is_valid:
        logger.warning(f"Invalid input: {error_msg}")
        return {
            "answer": f"Invalid input: {error_msg}",
            "error": "validation_failed"
        }

    sanitized = InputValidator.sanitize_question(state["question"])
    logger.info(f"Input validated: {sanitized[:50]}...")
    return {"question": sanitized}


# PRODUCTION: Complete production graph
def create_production_graph():
    """
    Build production-ready graph with all enhancements.

    Includes:
    - Input validation
    - Error handling
    - Retry logic
    - Performance metrics
    - Logging
    - All features from Sections 20-70

    Returns:
        Compiled production graph
    """
    graph = StateGraph(AgentState)

    # Add all nodes with safety wrappers
    graph.add_node("validate_input", validate_input)
    graph.add_node("manage_context", manage_context)
    graph.add_node("route", route_question)
    graph.add_node("check_approval", check_approval)
    graph.add_node("search", safe_search_k8s_docs)  # Safe wrapper
    graph.add_node("answer_with_search", safe_answer_with_search)  # Safe wrapper with retry
    graph.add_node("answer_direct", answer_directly)
    graph.add_node("validate", validate_answer)
    graph.add_node("refine", refine_answer)
    graph.add_node("add_metrics", add_performance_metrics)  # Performance tracking

    # Build complete flow
    graph.set_entry_point("validate_input")
    graph.add_edge("validate_input", "manage_context")
    graph.add_edge("manage_context", "route")
    graph.add_edge("route", "check_approval")

    # Routing from check_approval
    graph.add_conditional_edges(
        "check_approval",
        route_decision,
        {"search": "search", "direct": "answer_direct"}
    )

    # Paths
    graph.add_edge("search", "answer_with_search")
    graph.add_edge("answer_with_search", "validate")
    graph.add_edge("answer_direct", "validate")

    # Validation loop
    graph.add_conditional_edges(
        "validate",
        should_retry,
        {"retry": "refine", "finish": "add_metrics"}
    )
    graph.add_edge("refine", "validate")

    # Performance metrics at end
    graph.add_edge("add_metrics", END)

    # Compile with checkpointer and interrupts
    return graph.compile(
        checkpointer=checkpointer,
        interrupt_before=["search"]  # Human-in-the-loop from Section 70
    )


def visualize_graph(app):
    """Save graph visualization"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_80_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_80_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")


# PRODUCTION: CLI Interface
def main():
    """Production-ready CLI interface"""
    print("🚀 K8s Troubleshooter v1.0 - Production Ready")
    print("=" * 60)
    print("\nFeatures:")
    print("  ✓ Input validation and sanitization")
    print("  ✓ Comprehensive error handling")
    print("  ✓ Automatic retry logic")
    print("  ✓ Performance monitoring")
    print("  ✓ Conversation memory")
    print("  ✓ Human-in-the-loop approval")
    print("\nEnter your Kubernetes questions. Type 'quit' to exit.\n")

    app = create_production_graph()
    thread_id = "cli-session"

    while True:
        try:
            question = input("\n❓ Your question: ").strip()

            if question.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye! Check k8s_agent.log for session details.")
                break

            if not question:
                continue

            config = {"configurable": {"thread_id": thread_id}}

            print("\n🔄 Processing...")
            result = app.invoke({"question": question}, config=config)

            # Handle validation errors
            if result.get("error") == "validation_failed":
                print(f"\n❌ {result['answer']}")
                continue

            print(f"\n💡 Answer:\n{result['answer']}")

            # Show metrics if available
            if result.get("metrics"):
                metrics = result["metrics"]
                print(f"\n📊 Metrics: {metrics['search_count']} searches, "
                      f"{metrics['validation_attempts']} validations, "
                      f"{metrics['token_count']} tokens")

        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            print(f"\n⚠️ An error occurred: {e}")
            print("This has been logged. Please try again.\n")


if __name__ == "__main__":
    print("🚀 K8s Troubleshooter v1.0 - Production Ready\n")

    app = create_production_graph()
    visualize_graph(app)

    print("✅ Production graph compiled successfully!")
    print("📝 Logs will be written to k8s_agent.log")
    print("\n💡 Features enabled:")
    print("   - Input validation")
    print("   - Error handling with retry")
    print("   - Performance metrics")
    print("   - Conversation memory")
    print("   - Human-in-the-loop")
    print("\n🎉 Ready for production use!")
