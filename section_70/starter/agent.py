# ABOUTME: Section 70 Starter - Human-in-the-Loop Troubleshooter
# ABOUTME: Students will add interrupts, approval workflows, and manual state updates

from typing import TypedDict, Annotated
from operator import add
from dotenv import load_dotenv
import tiktoken

load_dotenv()

# Imports students will need for implementation:
# from langgraph.graph import StateGraph, END
# from langgraph.graph.message import add_messages
# from langgraph.checkpoint.memory import MemorySaver
# from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain_openai import ChatOpenAI


# Imports will be needed for implementation - see solution

# TODO: Extend state schema with approval tracking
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
    # TODO: Add requires_approval field (bool) to track if human approval is needed
    pass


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


# Copy all functions from Section 60
# (count_tokens, manage_context, route_question, search_k8s_docs,
#  answer_with_memory, answer_directly, route_decision,
#  validate_answer, refine_answer, should_retry)
# ... (For brevity, assume these are copied)


# TODO: Create approval check node
def check_approval(state: AgentState) -> dict:
    """
    Determine if human approval is required before proceeding.

    Approval is needed for:
    - Complex searches that may consume resources
    - Questions about sensitive operations (delete, remove, etc.)
    - Troubleshooting/debugging requests

    Args:
        state: Current agent state

    Returns:
        dict: Updated state with requires_approval flag
    """
    # TODO: Get question from state and convert to lowercase
    # TODO: Define lists of keywords that require approval:
    #       - dangerous_keywords: ["delete", "remove", "destroy", "terminate"]
    #       - complex_keywords: ["troubleshoot", "debug", "investigate", "analyze"]
    # TODO: Check if question contains dangerous keywords
    # TODO: Check if question needs search AND contains complex keywords
    # TODO: Set needs_approval = True if either condition is met
    # TODO: Return {"requires_approval": needs_approval}

    pass  # TODO: Implement approval logic


# TODO: Update create_graph to enable interrupts
def create_graph():
    """
    Build graph with human-in-the-loop interrupts.

    Key changes from Section 60:
    - Add check_approval node after routing
    - Configure interrupt_before parameter for search node
    - Enables human to inspect and approve before expensive operations

    Returns:
        Compiled graph with interrupt capability
    """
    # TODO: Initialize StateGraph with AgentState
    # TODO: Add all nodes from Section 60
    # TODO: Add NEW check_approval node
    # TODO: Set entry point to manage_context
    # TODO: Add edge from manage_context to route
    # TODO: Add edge from route to check_approval
    # TODO: Add conditional edges from check_approval (not route!)
    # TODO: Continue with rest of Section 60 edges
    # TODO: **KEY CHANGE**: Compile with interrupt_before parameter
    #       graph.compile(checkpointer=checkpointer, interrupt_before=["search"])

    pass  # TODO: Implement graph with interrupts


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
    print("🚀 K8s Troubleshooter v0.6 - Human-in-the-Loop (Starter)\n")

    # TODO: Uncomment and test when implemented
    # app = create_graph()
    # print("✅ Graph compiled with interrupts!\n")

    # # Demonstrate human-in-the-loop workflow
    # config = {"configurable": {"thread_id": "demo-session"}}

    # initial_state = {
    #     "question": "How do I troubleshoot a CrashLoopBackOff?",
    #     "answer": "",
    #     "search_query": "",
    #     "search_results": [],
    #     "needs_search": False,
    #     "validation_attempts": [],
    #     "is_valid": False,
    #     "validation_feedback": "",
    #     "messages": [],
    #     "conversation_summary": "",
    #     "token_count": 0,
    #     "requires_approval": False
    # }

    # print("📍 Step 1: Initial invocation (will interrupt before search)")
    # result1 = app.invoke(initial_state, config)

    # # Get state at interrupt point
    # state = app.get_state(config)

    # if len(state.next) > 0:
    #     print(f"   ⏸️  Interrupted before: {state.next}")
    #     print(f"   ❓ Question: {state.values['question']}")
    #     print(f"   🔍 Search query: {state.values.get('search_query', 'N/A')}")
    #     print(f"   ✅ Requires approval: {state.values.get('requires_approval', False)}\n")

    #     # Simulate human approval
    #     print("📍 Step 2: Human approves - resuming execution")
    #     result2 = app.invoke(None, config)

    #     print(f"   💡 Answer: {result2['answer'][:80]}...\n")
    #     print("✅ Human-in-the-loop workflow completed!")
    # else:
    #     print("   ✅ Completed without interruption\n")
    #     print(f"   💡 Answer: {result1['answer'][:80]}...")

    print("TODO: Implement human-in-the-loop interrupts and approval workflows!")
    print("\n💡 Key concepts:")
    print("   - interrupt_before: Pause execution before specific nodes")
    print("   - get_state(): Inspect state during interrupt")
    print("   - update_state(): Manually modify state")
    print("   - invoke(None, config): Resume after interrupt")
