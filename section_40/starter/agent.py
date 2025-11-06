# ABOUTME: Section 40 Starter - Self-Correcting Troubleshooter
# ABOUTME: Students will add validation, refinement loops, and state reducers

from typing import TypedDict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Imports will be needed for implementation:
# from typing import Literal, Annotated
# from operator import add
# from langgraph.graph import StateGraph, END
# from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain_openai import ChatOpenAI


# TODO: Expand state schema with validation fields
# Hint: Use Annotated[list, add] for validation_attempts to use a reducer
class AgentState(TypedDict):
    """Extended state with validation and refinement"""
    question: str
    answer: str
    search_query: str
    search_results: list
    needs_search: bool
    # TODO: Add validation_attempts with reducer (Annotated[list, add])
    # TODO: Add is_valid (bool)
    # TODO: Add validation_feedback (str)
    pass


# Initialize tools (from Section 30)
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


# Copy nodes from Section 30 (route, search, answer_with_search, answer_directly, route_decision)
# ... (For brevity, assume these are copied from Section 30)


# TODO: Create validation node
def validate_answer(state: AgentState) -> dict:
    """
    Check if answer adequately addresses the K8s question.

    Args:
        state: Current agent state with question and answer

    Returns:
        dict: Updated state with is_valid, validation_feedback, and validation_attempts
    """
    # TODO: Build a prompt asking LLM to evaluate the answer
    # TODO: Check if answer is technically accurate, specific, and includes practical guidance
    # TODO: LLM should respond with "VALID: [reason]" or "INVALID: [what's missing]"
    # TODO: Parse response to determine is_valid
    # TODO: Record this attempt in validation_attempts
    # TODO: Return dict with is_valid, validation_feedback, and validation_attempts

    pass  # TODO: Implement validation


# TODO: Create refinement node
def refine_answer(state: AgentState) -> dict:
    """
    Improve answer based on validation feedback.

    Args:
        state: Current agent state with validation_feedback

    Returns:
        dict: Updated state with improved answer
    """
    # TODO: Build prompt with original question, current answer, and feedback
    # TODO: Ask LLM to provide an improved answer
    # TODO: Return dict with updated answer

    pass  # TODO: Implement refinement


# TODO: Create retry decision function
def should_retry(state: AgentState) -> Literal["retry", "finish"]:
    """
    Decide if we should retry validation or finish.

    Args:
        state: Current agent state

    Returns:
        str: "retry" or "finish"
    """
    # TODO: Check if answer is valid
    # TODO: Check how many validation attempts have been made
    # TODO: If valid or >= 3 attempts, return "finish"
    # TODO: Otherwise return "retry"

    pass  # TODO: Implement retry decision


# TODO: Build graph with validation loop
def create_graph():
    """
    Build graph with validation and refinement loop.
    Flow: route → (search → answer) OR (direct) → validate → (retry → refine → validate) OR finish

    Returns:
        Compiled graph application
    """
    # TODO: Initialize StateGraph with AgentState
    # TODO: Add all nodes from Section 30 (route, search, etc.)
    # TODO: Add validate node
    # TODO: Add refine node
    # TODO: Set entry point
    # TODO: Add routing logic from Section 30
    # TODO: After answer nodes, go to validate
    # TODO: Add conditional edge from validate using should_retry
    # TODO: If retry, go to refine; if finish, go to END
    # TODO: Add edge from refine back to validate (creates loop!)
    # TODO: Compile and return

    pass  # TODO: Implement graph with loop


def visualize_graph(app):
    """Save graph visualization"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_40_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_40_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")


if __name__ == "__main__":
    print("🚀 K8s Troubleshooter v0.3 - Self-Correction (Starter)\n")

    # TODO: Uncomment and test when implemented
    # app = create_graph()
    # visualize_graph(app)

    # test_questions = [
    #     "How do I troubleshoot a CrashLoopBackOff error?",
    # ]

    # for question in test_questions:
    #     print(f"❓ Question: {question}")
    #     result = app.invoke({
    #         "question": question,
    #         "answer": "",
    #         "search_query": "",
    #         "search_results": [],
    #         "needs_search": False,
    #         "validation_attempts": [],
    #         "is_valid": False,
    #         "validation_feedback": ""
    #     })
    #     print(f"💡 Answer: {result['answer']}")
    #     print(f"   Valid: {result['is_valid']}")
    #     print(f"   Attempts: {len(result['validation_attempts'])}\n")

    print("TODO: Implement validation and refinement to add self-correction!")
