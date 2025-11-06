# ABOUTME: Section 60 Starter - Persistent Troubleshooter with Checkpointing
# ABOUTME: Students will add state persistence, checkpointing, and thread management

from typing import TypedDict, Annotated
from operator import add
from dotenv import load_dotenv

load_dotenv()

# Imports students will need for implementation:
# import tiktoken
# from langgraph.graph import StateGraph, END
# from langgraph.graph.message import add_messages
# from langgraph.checkpoint.memory import MemorySaver
# from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain_openai import ChatOpenAI
# Optional: LangSmith tracing
# Set LANGCHAIN_TRACING_V2=true in .env to enable
# Set LANGCHAIN_API_KEY=your-key in .env
# Optional: LangSmith tracing
# Set LANGCHAIN_TRACING_V2=true in .env to enable
# Set LANGCHAIN_API_KEY=your-key in .env



class AgentState(TypedDict):
    """State with conversation memory and persistence"""
    question: str
    answer: str
    search_query: str
    search_results: list
    needs_search: bool
    validation_attempts: Annotated[list, add]
    is_valid: bool
    validation_feedback: str
    # TODO: Add messages with add_messages reducer: Annotated[list, add_messages]
    conversation_summary: str
    token_count: int


# TODO: Initialize checkpointer for persistence
# Hint: Create a MemorySaver instance
# checkpointer = ...
pass  # TODO: Create checkpointer


# Initialize tools (from previous sections)
# TODO: Copy tool initialization from Section 50
search_tool = None  # TODO: Initialize TavilySearchResults
llm = None  # TODO: Initialize ChatOpenAI


# Copy all functions from Section 50
# (count_tokens, manage_context, route_question, search_k8s_docs,
#  answer_with_memory, answer_directly, route_decision,
#  validate_answer, refine_answer, should_retry)
# ... (For brevity, assume these are copied)


# TODO: Update create_graph to use checkpointer
def create_graph():
    """
    Build graph with checkpointing for persistence.

    Key changes from Section 50:
    - Compile graph with checkpointer parameter
    - Enable state persistence across invocations
    - Support thread-based sessions

    Returns:
        Compiled graph with checkpointing enabled
    """
    # TODO: Initialize StateGraph with AgentState
    # TODO: Add all nodes from Section 50
    # TODO: Add all edges from Section 50
    # TODO: **KEY CHANGE**: Compile with checkpointer parameter
    #       graph.compile(checkpointer=checkpointer)

    pass  # TODO: Implement graph with checkpointer


def visualize_graph(app):
    """Save graph visualization"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_60_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_60_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")


if __name__ == "__main__":
    print("🚀 K8s Troubleshooter v0.5 - Persistence & Checkpointing (Starter)\n")

    # TODO: Uncomment and test when implemented
    # app = create_graph()
    # print("✅ Graph compiled with checkpointing!\n")

    # # Demonstrate persistence with thread IDs
    # thread1 = {"configurable": {"thread_id": "user-session-1"}}
    # thread2 = {"configurable": {"thread_id": "user-session-2"}}

    # initial_state = {
    #     "question": "",
    #     "answer": "",
    #     "search_query": "",
    #     "search_results": [],
    #     "needs_search": False,
    #     "validation_attempts": [],
    #     "is_valid": False,
    #     "validation_feedback": "",
    #     "messages": [],
    #     "conversation_summary": "",
    #     "token_count": 0
    # }

    # # Session 1: Ask about pods
    # print("📍 Session 1 - Question 1")
    # state1 = initial_state.copy()
    # state1["question"] = "What is a pod?"
    # result1 = app.invoke(state1, thread1)
    # print(f"   💡 Answer: {result1['answer'][:80]}...\n")

    # # Session 2: Ask about services (different session)
    # print("📍 Session 2 - Question 1")
    # state2 = initial_state.copy()
    # state2["question"] = "What is a service?"
    # result2 = app.invoke(state2, thread2)
    # print(f"   💡 Answer: {result2['answer'][:80]}...\n")

    # # Session 1: Continue conversation (references pods)
    # print("📍 Session 1 - Question 2 (continuation)")
    # # Get state from session 1
    # saved_state = app.get_state(thread1)
    # state1_continued = saved_state.values.copy()
    # state1_continued["question"] = "How do I scale it?"
    # result1_continued = app.invoke(state1_continued, thread1)
    # print(f"   💡 Answer: {result1_continued['answer'][:80]}...\n")

    print("TODO: Implement checkpointing to enable persistent multi-session conversations!")
