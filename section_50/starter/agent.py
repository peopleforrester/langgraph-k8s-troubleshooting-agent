# ABOUTME: Section 50 Starter - Conversational Troubleshooter with Memory & Streaming
# ABOUTME: Students will add conversation history, token counting, and context management

from typing import TypedDict, Annotated
from operator import add
from dotenv import load_dotenv
import tiktoken

load_dotenv()

# Imports students will need for implementation:
# from langgraph.graph import StateGraph, END
# from langgraph.graph.message import add_messages
# from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain_openai import ChatOpenAI

# TODO: Extend state schema with memory fields
# Hint: Use Annotated[list, add_messages] for messages to maintain conversation history
class AgentState(TypedDict):
    """State with conversation memory and token tracking"""
    question: str
    answer: str
    search_query: str
    search_results: list
    needs_search: bool
    validation_attempts: Annotated[list, add]
    is_valid: bool
    validation_feedback: str
    # TODO: Add messages field with add_messages reducer (Annotated[list, add_messages])
    # TODO: Add conversation_summary (str)
    # TODO: Add token_count (int)
    pass


# Initialize tools (from previous sections)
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


# TODO: Implement token counting function
def count_tokens(text: str, model: str = "gpt-4") -> int:
    """
    Count tokens in text using tiktoken.

    Args:
        text: Text to count tokens for
        model: Model name for encoding

    Returns:
        int: Number of tokens
    """
    # TODO: Use tiktoken.encoding_for_model to get encoding
    # TODO: Encode text and count tokens
    # TODO: Add fallback for errors (rough estimate: split by spaces * 2)
    pass  # TODO: Implement token counting


# TODO: Implement context management with summarization
def manage_context(state: AgentState) -> dict:
    """
    Manage conversation context, summarize if too long.

    Args:
        state: Current agent state with messages

    Returns:
        dict: Updated state with token_count and possibly summarized messages
    """
    # TODO: Get messages from state
    # TODO: Count total tokens in all messages
    # TODO: Set MAX_TOKENS threshold (4000)
    # TODO: If below threshold, return token_count only
    # TODO: If above threshold:
    #   - Split messages into old (all but last 5) and recent (last 5)
    #   - Use LLM to summarize old messages
    #   - Return conversation_summary, recent messages, and updated token_count
    pass  # TODO: Implement context management


# Copy nodes from Section 40 (route, search, answer_directly, validate, refine, etc.)
# ... (For brevity, assume these are copied)


# TODO: Update answer function to use conversation history
def answer_with_memory(state: AgentState) -> dict:
    """
    Generate answer considering conversation history.

    Args:
        state: Current agent state with messages and search results

    Returns:
        dict: Updated state with answer
    """
    # TODO: Build context prefix from conversation_summary if exists
    # TODO: Get search context from search_results
    # TODO: Get recent messages (last 5) from state
    # TODO: Build prompt including:
    #   - Summary context
    #   - Recent conversation
    #   - Search results
    #   - Current question
    # TODO: Invoke LLM and return answer
    pass  # TODO: Implement answer with memory


# TODO: Build graph with context management
def create_graph():
    """
    Build graph with memory management and context summarization.

    Flow:
    manage_context → route → (search → answer_with_memory) OR (direct)
    → validate → (retry → refine → validate) OR finish

    Returns:
        Compiled graph application
    """
    # TODO: Initialize StateGraph with AgentState
    # TODO: Add manage_context node as first step
    # TODO: Add all nodes from Section 40
    # TODO: Update answer node to use answer_with_memory
    # TODO: Set entry point to manage_context
    # TODO: Add edge from manage_context to route
    # TODO: Add routing logic from Section 40
    # TODO: Connect search → answer_with_memory
    # TODO: Connect answer paths to validate
    # TODO: Add validation loop from Section 40
    # TODO: Compile and return

    pass  # TODO: Implement graph with memory


def visualize_graph(app):
    """Save graph visualization"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_50_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_50_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")


if __name__ == "__main__":
    print("🚀 K8s Troubleshooter v0.4 - Memory & Streaming (Starter)\n")

    # TODO: Uncomment and test when implemented
    # app = create_graph()
    # visualize_graph(app)

    # # Simulate multi-turn conversation
    # conversation_state = {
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

    # questions = [
    #     "What is a pod?",
    #     "How do I scale it?"  # References previous context
    # ]

    # for i, question in enumerate(questions, 1):
    #     print(f"[{i}] ❓ Question: {question}")
    #     conversation_state["question"] = question

    #     result = app.invoke(conversation_state)

    #     print(f"    💡 Answer: {result['answer'][:100]}...")
    #     print(f"    📊 Messages: {len(result.get('messages', []))}")
    #     print(f"    🔢 Tokens: {result.get('token_count', 0)}\n")

    #     # Update state for next turn
    #     conversation_state = result

    print("TODO: Implement conversation memory and context management!")
