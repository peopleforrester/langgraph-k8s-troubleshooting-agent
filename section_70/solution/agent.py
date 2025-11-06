# ABOUTME: Section 70 Solution - Human-in-the-Loop Troubleshooter
# ABOUTME: Adds interrupts, approval workflows, manual state updates, and interactive debugging

from typing import TypedDict, Literal, Annotated
from operator import add
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI
import tiktoken

load_dotenv()


class AgentState(TypedDict):
    """State with conversation memory, persistence, and approval tracking"""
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
    requires_approval: bool  # New: Track if human approval is needed


# Initialize checkpointer for persistence
checkpointer = MemorySaver()


# Initialize tools
try:
    search_tool = TavilySearchResults(
        max_results=3,
        search_depth="advanced",
        include_domains=["kubernetes.io", "cncf.io"]
    )
except Exception:
    search_tool = None

try:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
except Exception:
    llm = None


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
        except Exception:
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


# NEW: Check if approval is needed
def check_approval(state: AgentState) -> dict:
    """
    Determine if human approval is required before proceeding.

    Approval is needed for:
    - Complex searches that may consume resources
    - Questions about sensitive operations
    - First-time user interactions

    Args:
        state: Current agent state

    Returns:
        dict: Updated state with requires_approval flag
    """
    question = state["question"].lower()

    # Require approval for complex/dangerous operations
    dangerous_keywords = ["delete", "remove", "destroy", "terminate"]
    complex_keywords = ["troubleshoot", "debug", "investigate", "analyze"]

    needs_approval = (
        any(keyword in question for keyword in dangerous_keywords)
        or (state.get("needs_search", False)
            and any(keyword in question for keyword in complex_keywords))
    )

    return {"requires_approval": needs_approval}


def search_k8s_docs(state: AgentState) -> dict:
    """Search K8s documentation"""
    try:
        results = search_tool.invoke(state["search_query"])
        return {"search_results": results}
    except Exception:
        return {"search_results": []}


def answer_with_memory(state: AgentState) -> dict:
    """Generate answer considering conversation history"""
    context_prefix = ""
    if state.get("conversation_summary"):
        context_prefix = f"Previous conversation: {state['conversation_summary']}\n\n"

    search_context = "\n".join([r['content'] for r in state.get("search_results", [])[:3]])

    recent_messages = (state.get("messages", [])[-5:]
                       if len(state.get("messages", [])) > 5
                       else state.get("messages", []))
    messages_context = "\n".join(
        [f"{m.get('role', 'user')}: {m.get('content', '')}"
         for m in recent_messages])

    prompt = f"""{context_prefix}You are helping troubleshoot Kubernetes issues.

Recent conversation:
{messages_context}

Documentation found:
{search_context}

Current question: {state['question']}

Provide a helpful answer. Reference previous context if relevant."""

    try:
        response = llm.invoke(prompt)
        return {"answer": response.content}
    except Exception as e:
        return {"answer": f"Error: {str(e)}"}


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
        response = llm.invoke(prompt)
        is_valid = response.content.startswith("VALID")

        return {
            "is_valid": is_valid,
            "validation_feedback": response.content,
            "validation_attempts": [{"attempt": len(state.get("validation_attempts", [])) + 1}]
        }
    except Exception:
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
        response = llm.invoke(prompt)
        return {"answer": response.content}
    except Exception:
        return {"answer": state['answer']}


def should_retry(state: AgentState) -> Literal["retry", "finish"]:
    """Retry decision"""
    max_attempts = 3
    attempts = len(state.get("validation_attempts", []))

    if state["is_valid"] or attempts >= max_attempts:
        return "finish"
    return "retry"


def create_graph():
    """
    Build graph with human-in-the-loop interrupts.

    Key changes from Section 60:
    - Added check_approval node
    - Configured interrupt_before for search node
    - Enables human approval workflows
    """
    graph = StateGraph(AgentState)

    # Add all nodes
    graph.add_node("manage_context", manage_context)
    graph.add_node("route", route_question)
    graph.add_node("check_approval", check_approval)  # NEW
    graph.add_node("search", search_k8s_docs)
    graph.add_node("answer_with_memory", answer_with_memory)
    graph.add_node("answer_direct", answer_directly)
    graph.add_node("validate", validate_answer)
    graph.add_node("refine", refine_answer)

    # Entry: manage context first
    graph.set_entry_point("manage_context")
    graph.add_edge("manage_context", "route")

    # NEW: Check approval after routing
    graph.add_edge("route", "check_approval")

    # Routing from check_approval
    graph.add_conditional_edges(
        "check_approval",
        route_decision,
        {"search": "search", "direct": "answer_direct"}
    )

    # Paths
    graph.add_edge("search", "answer_with_memory")
    graph.add_edge("answer_with_memory", "validate")
    graph.add_edge("answer_direct", "validate")

    # Validation loop
    graph.add_conditional_edges(
        "validate",
        should_retry,
        {"retry": "refine", "finish": END}
    )
    graph.add_edge("refine", "validate")

    # Compile with checkpointer AND interrupt_before
    # This makes the graph pause before executing the search node
    # allowing human inspection and approval
    return graph.compile(
        checkpointer=checkpointer,
        interrupt_before=["search"]  # NEW: Interrupt for human approval
    )


def visualize_graph(app):
    """Save graph visualization"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_70_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_70_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")


if __name__ == "__main__":
    print("🚀 K8s Troubleshooter v0.6 - Human-in-the-Loop\n")

    app = create_graph()
    print("✅ Graph compiled with interrupts!\n")

    # Demonstrate human-in-the-loop workflow
    config = {"configurable": {"thread_id": "demo-session"}}

    initial_state = {
        "question": "How do I troubleshoot a CrashLoopBackOff?",
        "answer": "",
        "search_query": "",
        "search_results": [],
        "needs_search": False,
        "validation_attempts": [],
        "is_valid": False,
        "validation_feedback": "",
        "messages": [],
        "conversation_summary": "",
        "token_count": 0,
        "requires_approval": False
    }

    print("📍 Step 1: Initial invocation (will interrupt before search)")
    result1 = app.invoke(initial_state, config)

    # Get state at interrupt point
    state = app.get_state(config)

    if len(state.next) > 0:
        print(f"   ⏸️  Interrupted before: {state.next}")
        print(f"   ❓ Question: {state.values['question']}")
        print(f"   🔍 Search query: {state.values.get('search_query', 'N/A')}")
        print(f"   ✅ Requires approval: {state.values.get('requires_approval', False)}\n")

        # Simulate human approval
        print("📍 Step 2: Human approves - resuming execution")
        result2 = app.invoke(None, config)

        print(f"   💡 Answer: {result2['answer'][:80]}...\n")
        print("✅ Human-in-the-loop workflow completed!")
    else:
        print("   ✅ Completed without interruption\n")
        print(f"   💡 Answer: {result1['answer'][:80]}...")

    print("\n💡 Use app.get_state(config) to inspect state at any time")
    print("💡 Use app.update_state(config, new_state) to manually modify state")
    print("💡 Use app.invoke(None, config) to resume after interrupt")
