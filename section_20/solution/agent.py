# ABOUTME: Section 20 Solution - Hello World K8s Agent
# ABOUTME: A simple Q&A agent that answers basic Kubernetes questions using hardcoded responses

from typing import TypedDict
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    """Simple state for Q&A - contains question and answer fields"""
    question: str
    answer: str


def answer_k8s_question(state: AgentState) -> dict:
    """
    Answer basic Kubernetes questions with hardcoded responses.
    In later sections, we'll make this smarter with search and LLMs.

    Args:
        state: Current agent state containing the user's question

    Returns:
        dict: Dictionary containing the 'answer' field with the response
    """
    question = state["question"].lower()

    # Simple keyword matching for demonstration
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
            "I'm a basic K8s helper. I can answer questions about pods, services, deployments, "
            "namespaces, and configmaps. Try asking about one of those!"
        )

    return {"answer": answer}


def create_graph():
    """
    Build the simplest possible LangGraph with a single node.

    Returns:
        Compiled graph application ready to process questions
    """
    # Initialize graph with our state schema
    graph = StateGraph(AgentState)

    # Add single node for answering questions
    graph.add_node("answer", answer_k8s_question)

    # Set entry and exit points
    graph.set_entry_point("answer")
    graph.set_finish_point("answer")

    # Compile and return
    return graph.compile()


def visualize_graph(app):
    """
    Save graph visualization to a PNG file.

    Args:
        app: Compiled graph application
    """
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_20_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_20_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")
        print("   (This is optional - requires graphviz to be installed)")


if __name__ == "__main__":
    # Create the graph
    print("🚀 K8s Troubleshooter v0.1 - Hello World\n")
    print("📊 Creating and compiling graph...")

    app = create_graph()
    print("✅ Graph compiled successfully!\n")

    # Visualize it
    visualize_graph(app)
    print()

    # Test it with sample questions
    test_questions = [
        "What is a pod?",
        "Tell me about services",
        "How do deployments work?",
        "What is kubectl?",  # Unknown question - will trigger fallback
    ]

    for i, question in enumerate(test_questions, 1):
        print(f"[{i}/{len(test_questions)}] ❓ Question: {question}")
        result = app.invoke({"question": question, "answer": ""})
        print(f"         💡 Answer: {result['answer']}\n")

    print("✅ All tests completed! Your first LangGraph agent is working!")
