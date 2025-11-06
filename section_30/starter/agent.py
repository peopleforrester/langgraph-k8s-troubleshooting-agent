# ABOUTME: Section 30 Starter - Smart Documentation Search
# ABOUTME: Students will add routing, web search (Tavily), and LLM integration to the K8s agent

from typing import TypedDict, Literal
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Imports students will need for implementation:
# from langgraph.graph import StateGraph, END
# from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain_openai import ChatOpenAI


# TODO: Define expanded state schema
# Hint: Add fields for search_query, search_results, and needs_search
class AgentState(TypedDict):
    """Extended state for routing and search"""
    question: str
    answer: str
    # TODO: Add search-related fields here
    pass


# TODO: Initialize tools
# Hint: Create TavilySearchResults with max_results=3 and domain filters for K8s docs
# Hint: Create ChatOpenAI with model="gpt-4o-mini" and temperature=0
search_tool = None  # TODO: Initialize TavilySearchResults
llm = None  # TODO: Initialize ChatOpenAI


# TODO: Create routing node
def route_question(state: AgentState) -> dict:
    """
    Decide if we need to search docs or can answer directly.

    Args:
        state: Current agent state

    Returns:
        dict: Updated state with needs_search and optionally search_query
    """
    # TODO: Get question and convert to lowercase
    # TODO: Check if it's a simple question (has "what is", "define", etc.)
    # TODO: Check if it's about basic concepts (pod, service, deployment)
    # TODO: If simple and basic, set needs_search=False
    # TODO: Otherwise, set needs_search=True and create search_query

    pass  # TODO: Implement routing logic


# TODO: Create search node
def search_k8s_docs(state: AgentState) -> dict:
    """
    Search Kubernetes and CNCF documentation.

    Args:
        state: Current agent state with search_query

    Returns:
        dict: Updated state with search_results
    """
    # TODO: Try to invoke search_tool with the search_query
    # TODO: Handle exceptions and return empty results on error
    # TODO: Return dict with search_results field

    pass  # TODO: Implement search


# TODO: Create answer with search node
def answer_with_search(state: AgentState) -> dict:
    """
    Generate answer using LLM and search results.

    Args:
        state: Current agent state with search_results

    Returns:
        dict: Updated state with answer
    """
    # TODO: Extract content from search_results
    # TODO: Build a prompt with question and documentation context
    # TODO: Invoke LLM with the prompt
    # TODO: Return dict with answer field

    pass  # TODO: Implement LLM answer generation


# TODO: Create direct answer node (reuse from Section 20)
def answer_directly(state: AgentState) -> dict:
    """
    Answer simple questions without search (from Section 20).

    Args:
        state: Current agent state

    Returns:
        dict: Updated state with answer
    """
    # TODO: Copy logic from Section 20's answer_k8s_question
    # TODO: Handle pod, service, deployment, etc.

    pass  # TODO: Implement direct answers


# TODO: Create routing decision function
def route_decision(state: AgentState) -> Literal["search", "direct"]:
    """
    Conditional edge: which path to take?

    Args:
        state: Current agent state

    Returns:
        str: "search" or "direct"
    """
    # TODO: Check state["needs_search"]
    # TODO: Return "search" if True, else "direct"

    pass  # TODO: Implement routing decision


# TODO: Build graph with conditional edges
def create_graph():
    """
    Build graph with routing and conditional edges.

    Returns:
        Compiled graph application
    """
    # TODO: Initialize StateGraph with AgentState
    # TODO: Add nodes: route, search, answer_with_search, answer_direct
    # TODO: Set entry point to route
    # TODO: Add conditional edges from route using route_decision
    # TODO: Add edge from search to answer_with_search
    # TODO: Add edges to END from both answer nodes
    # TODO: Compile and return

    pass  # TODO: Implement graph construction


def visualize_graph(app):
    """Save graph visualization"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_30_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_30_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")


if __name__ == "__main__":
    print("🚀 K8s Troubleshooter v0.2 - Routing and Search (Starter)\n")

    # TODO: Uncomment and test when implemented
    # app = create_graph()
    # visualize_graph(app)

    # test_questions = [
    #     "What is a pod?",  # Should go direct
    #     "How do I troubleshoot a CrashLoopBackOff error?",  # Should search
    #     "What are best practices for resource limits?",  # Should search
    # ]

    # for question in test_questions:
    #     print(f"❓ Question: {question}")
    #     result = app.invoke({
    #         "question": question,
    #         "answer": "",
    #         "search_query": "",
    #         "search_results": [],
    #         "needs_search": False
    #     })
    #     print(f"💡 Answer: {result['answer']}")
    #     print(f"   Searched: {result.get('needs_search', False)}\n")

    print("TODO: Implement the functions above to add routing and search!")
