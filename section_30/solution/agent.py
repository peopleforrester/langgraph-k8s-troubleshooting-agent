# ABOUTME: Section 30 Solution - Smart Documentation Search
# ABOUTME: Adds routing, web search (Tavily), and LLM integration for
# ABOUTME: intelligent K8s troubleshooting

from typing import TypedDict, Literal
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()


class AgentState(TypedDict):
    """Extended state for routing and search"""
    question: str
    answer: str
    search_query: str
    search_results: list
    needs_search: bool


# Initialize tools (with error handling for missing API keys)
try:
    search_tool = TavilySearchResults(
        max_results=3,
        search_depth="advanced",
        include_domains=["kubernetes.io", "cncf.io"]
    )
except Exception:
    # For testing or when API key is not set
    search_tool = None

try:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
except Exception:
    # For testing or when API key is not set
    llm = None


def route_question(state: AgentState) -> dict:
    """
    Decide if we need to search docs or can answer directly.
    Simple questions about basic concepts can be answered directly.
    Complex or specific questions need documentation search.

    Args:
        state: Current agent state with question

    Returns:
        dict: Updated state with needs_search and optionally search_query
    """
    question = state["question"].lower()

    # Keywords that indicate simple questions
    simple_keywords = ["what is", "define", "explain", "tell me about"]
    # Basic K8s concepts we can answer directly
    basic_concepts = ["pod", "service", "deployment", "namespace", "configmap"]

    is_simple = any(kw in question for kw in simple_keywords)
    is_basic = any(concept in question for concept in basic_concepts)

    if is_simple and is_basic:
        # Simple question about basic concept - answer directly
        return {"needs_search": False}
    else:
        # Complex or specific question - needs documentation search
        search_query = f"Kubernetes {state['question']}"
        return {"needs_search": True, "search_query": search_query}


def search_k8s_docs(state: AgentState) -> dict:
    """
    Search Kubernetes and CNCF documentation using Tavily.

    Args:
        state: Current agent state with search_query

    Returns:
        dict: Updated state with search_results
    """
    try:
        results = search_tool.invoke(state["search_query"])
        return {"search_results": results}
    except Exception as e:
        print(f"⚠️  Search failed: {e}")
        return {"search_results": [], "answer": f"Search failed: {str(e)}"}


def answer_with_search(state: AgentState) -> dict:
    """
    Generate answer using LLM and search results from K8s documentation.

    Args:
        state: Current agent state with search_results

    Returns:
        dict: Updated state with answer
    """
    # Extract content from search results
    context = "\n\n".join([
        f"Source: {r['url']}\n{r['content']}"
        for r in state["search_results"][:3]
    ])

    # Build prompt with question and documentation
    prompt = f"""You are a Kubernetes expert. Answer this question using the provided documentation.

Question: {state['question']}

Documentation:
{context}

Provide a clear, practical answer. Include relevant kubectl commands when appropriate.
Focus on actionable steps and best practices."""

    try:
        response = llm.invoke(prompt)
        return {"answer": response.content}
    except Exception as e:
        return {"answer": f"Error generating answer: {str(e)}"}


def answer_directly(state: AgentState) -> dict:
    """
    Answer simple questions without search using hardcoded responses.
    This is the same logic from Section 20.

    Args:
        state: Current agent state with question

    Returns:
        dict: Updated state with answer
    """
    question = state["question"].lower()

    if "pod" in question:
        answer = (
            "A Pod is the smallest deployable unit in Kubernetes. "
            "It represents a single instance of a running process in your cluster. "
            "Pods can contain one or more containers that share storage and network resources."
        )
    elif "service" in question:
        answer = (
            "A Service is an abstraction that defines a logical set of Pods "
            "and a policy to access them. "
            "It provides stable networking for your Pods, even as they are "
            "created and destroyed. "
            "Services enable load balancing and service discovery in "
            "Kubernetes."
        )
    elif "deployment" in question:
        answer = (
            "A Deployment provides declarative updates for Pods and ReplicaSets. "
            "It manages the deployment and scaling of your application, "
            "allowing you to describe the desired state and having Kubernetes maintain it."
        )
    elif "namespace" in question:
        answer = (
            "A Namespace provides a way to divide cluster resources between multiple users. "
            "It's a virtual cluster inside your physical cluster, useful for multi-tenancy."
        )
    elif "configmap" in question:
        answer = (
            "A ConfigMap is an API object used to store non-confidential "
            "configuration data in key-value pairs. "
            "Pods can consume ConfigMaps as environment variables, "
            "command-line arguments, or configuration files."
        )
    else:
        answer = (
            "I can answer questions about basic Kubernetes concepts like "
            "pods, services, deployments, namespaces, and configmaps. "
            "For complex troubleshooting questions, I'll search the "
            "documentation."
        )

    return {"answer": answer}


def route_decision(state: AgentState) -> Literal["search", "direct"]:
    """
    Conditional edge function: determine which path to take based on routing decision.

    Args:
        state: Current agent state with needs_search flag

    Returns:
        str: "search" if we need to search docs, "direct" if we can answer directly
    """
    return "search" if state["needs_search"] else "direct"


def create_graph():
    """
    Build graph with routing and conditional edges.
    Flow: route → (search → answer_with_search) OR (answer_direct) → END

    Returns:
        Compiled graph application
    """
    # Initialize graph with state schema
    graph = StateGraph(AgentState)

    # Add nodes
    graph.add_node("route", route_question)
    graph.add_node("search", search_k8s_docs)
    graph.add_node("answer_with_search", answer_with_search)
    graph.add_node("answer_direct", answer_directly)

    # Set entry point
    graph.set_entry_point("route")

    # Conditional routing after route node
    graph.add_conditional_edges(
        "route",
        route_decision,
        {
            "search": "search",
            "direct": "answer_direct"
        }
    )

    # Search path: search → answer_with_search → END
    graph.add_edge("search", "answer_with_search")
    graph.add_edge("answer_with_search", END)

    # Direct path: answer_direct → END
    graph.add_edge("answer_direct", END)

    # Compile and return
    return graph.compile()


def visualize_graph(app):
    """
    Save graph visualization to PNG file.

    Args:
        app: Compiled graph application
    """
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_30_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_30_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")
        print("   (This is optional - requires graphviz to be installed)")


if __name__ == "__main__":
    print("🚀 K8s Troubleshooter v0.2 - Routing and Search\n")
    print("📊 Creating and compiling graph...")

    app = create_graph()
    print("✅ Graph compiled successfully!\n")

    # Visualize it
    visualize_graph(app)
    print()

    # Test with different types of questions
    test_questions = [
        ("What is a pod?", "Simple - Direct answer"),
        ("How do I troubleshoot a CrashLoopBackOff error?", "Complex - Search needed"),
        ("What are best practices for resource limits?", "Specific - Search needed"),
    ]

    for i, (question, description) in enumerate(test_questions, 1):
        print(f"[{i}/{len(test_questions)}] ❓ Question: {question}")
        print(f"         📝 Type: {description}")

        result = app.invoke({
            "question": question,
            "answer": "",
            "search_query": "",
            "search_results": [],
            "needs_search": False
        })

        print(f"         🔍 Searched: {result.get('needs_search', False)}")
        print(f"         💡 Answer: {result['answer'][:150]}...")
        print()

    print("✅ All tests completed! Your routing and search agent is working!")
