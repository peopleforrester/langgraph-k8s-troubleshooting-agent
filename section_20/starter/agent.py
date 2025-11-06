# ABOUTME: Section 20 Starter - Hello World K8s Agent
# ABOUTME: Students will build their first LangGraph application with basic Q&A functionality

from typing import TypedDict

# Imports students will need:
# from langgraph.graph import StateGraph, END


# TODO: Define state schema
# Hint: You need two fields - one for the question and one for the answer
class AgentState(TypedDict):
    """State for our simple K8s Q&A agent"""
    pass  # TODO: Add your state fields here


# TODO: Create node function
# Hint: This function should take the state, look at the question,
# and return a dict with an answer based on keyword matching
def answer_k8s_question(state: AgentState) -> dict:
    """
    Answer basic Kubernetes questions with hardcoded responses.

    Args:
        state: Current agent state containing the question

    Returns:
        dict: Dictionary with the answer field updated
    """
    # TODO: Get the question from state
    # TODO: Convert to lowercase for easier matching
    # TODO: Check for keywords like "pod", "service", "deployment"
    # TODO: Return appropriate answers for each keyword
    # TODO: Include a fallback answer for unknown questions

    pass  # TODO: Implement this function


# TODO: Build graph
def create_graph():
    """
    Build and compile the simplest possible LangGraph.

    Returns:
        Compiled graph application
    """
    # TODO: Initialize StateGraph with your AgentState
    # TODO: Add the answer_k8s_question node
    # TODO: Set entry point to the answer node
    # TODO: Set finish point to the answer node
    # TODO: Compile and return the graph

    pass  # TODO: Implement this function


def visualize_graph(app):
    """Save graph visualization to file"""
    try:
        png_data = app.get_graph().draw_mermaid_png()
        with open("section_20_graph.png", "wb") as f:
            f.write(png_data)
        print("✅ Graph visualization saved to section_20_graph.png")
    except Exception as e:
        print(f"⚠️  Could not save graph visualization: {e}")


if __name__ == "__main__":
    # TODO: Test the graph
    # Hint: Create the graph, visualize it, then test with sample questions

    print("🚀 K8s Troubleshooter v0.1 - Hello World (Starter)\n")

    # TODO: Uncomment and complete the following:
    # app = create_graph()
    # visualize_graph(app)

    # test_questions = [
    #     "What is a pod?",
    #     "Tell me about services",
    #     "How do deployments work?",
    # ]

    # for question in test_questions:
    #     print(f"❓ Question: {question}")
    #     result = app.invoke({"question": question, "answer": ""})
    #     print(f"💡 Answer: {result['answer']}\n")

    print("TODO: Implement the functions above to make this work!")
