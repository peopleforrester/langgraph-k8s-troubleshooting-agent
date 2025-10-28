# ABOUTME: Section 40 Solution - Self-Correcting Troubleshooter
# ABOUTME: Adds validation, refinement loops, and state reducers for iterative improvement

import os
from typing import TypedDict, Literal, Annotated
from operator import add
from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_openai import ChatOpenAI

load_dotenv()


class AgentState(TypedDict):
    """Extended state with validation and refinement"""
    question: str
    answer: str
    search_query: str
    search_results: list
    needs_search: bool
    validation_attempts: Annotated[list, add]  # Reducer: appends to list
    is_valid: bool
    validation_feedback: str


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


# Nodes from Section 30 (routing and search)
def route_question(state: AgentState) -> dict:
    """Decide if we need to search docs or can answer directly"""
    question = state["question"].lower()
    simple_keywords = ["what is", "define", "explain"]
    basic_concepts = ["pod", "service", "deployment"]

    is_simple = any(kw in question for kw in simple_keywords)
    is_basic = any(concept in question for concept in basic_concepts)

    if is_simple and is_basic:
        return {"needs_search": False}
    else:
        return {"needs_search": True, "search_query": f"Kubernetes {state['question']}"}


def search_k8s_docs(state: AgentState) -> dict:
    """Search Kubernetes documentation"""
    try:
        results = search_tool.invoke(state["search_query"])
        return {"search_results": results}
    except Exception as e:
        return {"search_results": []}


def answer_with_search(state: AgentState) -> dict:
    """Generate answer using LLM and search results"""
    context = "\n\n".join([r['content'] for r in state["search_results"][:3]])
    prompt = f"""You are a Kubernetes expert. Answer using the docs.

Question: {state['question']}

Documentation:
{context}

Provide a clear answer with kubectl commands when appropriate."""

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
        answer = "A Service is an abstraction that defines a logical set of Pods..."
    elif "deployment" in question:
        answer = "A Deployment provides declarative updates for Pods and ReplicaSets..."
    else:
        answer = "I can answer questions about pods, services, and deployments."

    return {"answer": answer}


def route_decision(state: AgentState) -> Literal["search", "direct"]:
    """Conditional edge: which path to take?"""
    return "search" if state["needs_search"] else "direct"


# NEW: Validation nodes
def validate_answer(state: AgentState) -> dict:
    """Check if answer adequately addresses the K8s question"""
    prompt = f"""Evaluate this K8s troubleshooting answer:

Question: {state['question']}
Answer: {state['answer']}

Is this answer:
1. Technically accurate for Kubernetes?
2. Specific enough to be helpful?
3. Includes practical guidance (commands, best practices)?

Respond with:
VALID: [reason] or INVALID: [what's missing]"""

    try:
        response = llm.invoke(prompt)
        result = response.content
        is_valid = result.startswith("VALID")

        return {
            "is_valid": is_valid,
            "validation_feedback": result,
            "validation_attempts": [{"attempt": len(state.get("validation_attempts", [])) + 1}]
        }
    except Exception as e:
        return {
            "is_valid": True,  # Don't loop on validation errors
            "validation_feedback": f"Validation error: {e}",
            "validation_attempts": [{"attempt": 1}]
        }


def refine_answer(state: AgentState) -> dict:
    """Improve answer based on validation feedback"""
    prompt = f"""Improve this K8s troubleshooting answer:

Original Question: {state['question']}
Current Answer: {state['answer']}
Validation Feedback: {state['validation_feedback']}

Provide an improved answer that addresses the feedback."""

    try:
        response = llm.invoke(prompt)
        return {"answer": response.content}
    except Exception as e:
        return {"answer": state['answer']}  # Keep original on error


def should_retry(state: AgentState) -> Literal["retry", "finish"]:
    """Decide if we should retry validation or finish"""
    max_attempts = 3
    attempts = len(state.get("validation_attempts", []))

    if state["is_valid"]:
        return "finish"
    elif attempts >= max_attempts:
        return "finish"  # Give up after 3 tries
    else:
        return "retry"


def create_graph():
    """Build graph with validation and refinement loop"""
    graph = StateGraph(AgentState)

    # Add all nodes
    graph.add_node("route", route_question)
    graph.add_node("search", search_k8s_docs)
    graph.add_node("answer_with_search", answer_with_search)
    graph.add_node("answer_direct", answer_directly)
    graph.add_node("validate", validate_answer)
    graph.add_node("refine", refine_answer)

    # Entry point
    graph.set_entry_point("route")

    # Conditional routing (from Section 30)
    graph.add_conditional_edges(
        "route",
        route_decision,
        {"search": "search", "direct": "answer_direct"}
    )

    # Search path
    graph.add_edge("search", "answer_with_search")

    # Both answer paths go to validation
    graph.add_edge("answer_with_search", "validate")
    graph.add_edge("answer_direct", "validate")

    # Conditional loop based on validation
    graph.add_conditional_edges(
        "validate",
        should_retry,
        {
            "retry": "refine",   # Go to refinement
            "finish": END        # Exit
        }
    )

    # Refine goes back to validate (creates loop!)
    graph.add_edge("refine", "validate")

    return graph.compile()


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
    print("🚀 K8s Troubleshooter v0.3 - Self-Correction\n")
    print("📊 Creating and compiling graph with validation loop...")

    app = create_graph()
    print("✅ Graph compiled successfully!\n")

    visualize_graph(app)
    print()

    test_questions = [
        "How do I troubleshoot a CrashLoopBackOff error?",
    ]

    for i, question in enumerate(test_questions, 1):
        print(f"[{i}] ❓ Question: {question}")

        result = app.invoke({
            "question": question,
            "answer": "",
            "search_query": "",
            "search_results": [],
            "needs_search": False,
            "validation_attempts": [],
            "is_valid": False,
            "validation_feedback": ""
        })

        print(f"    💡 Answer: {result['answer'][:150]}...")
        print(f"    ✓  Valid: {result['is_valid']}")
        print(f"    🔄 Validation Attempts: {len(result['validation_attempts'])}\n")

    print("✅ Self-correcting agent is working with validation loops!")
