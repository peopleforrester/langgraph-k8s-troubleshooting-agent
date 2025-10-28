# ABOUTME: Test suite for Section 20 - Foundation (Hello World K8s Agent)
# ABOUTME: Tests basic StateGraph construction, node functions, and simple Q&A functionality

import unittest
from typing import TypedDict


class TestSection20(unittest.TestCase):
    """Test cases for Section 20 - Foundation"""

    def test_agent_state_structure(self):
        """Test that AgentState has correct fields"""
        try:
            from section_20.solution.agent import AgentState

            # Verify it's a TypedDict
            self.assertTrue(hasattr(AgentState, '__annotations__'))

            # Verify required fields exist
            annotations = AgentState.__annotations__
            self.assertIn('question', annotations)
            self.assertIn('answer', annotations)

            # Verify field types
            self.assertEqual(annotations['question'], str)
            self.assertEqual(annotations['answer'], str)

        except ImportError:
            self.fail("Could not import AgentState from section_20.solution.agent")

    def test_answer_k8s_question_pod(self):
        """Test answering a question about pods"""
        try:
            from section_20.solution.agent import answer_k8s_question

            state = {
                "question": "What is a pod?",
                "answer": ""
            }

            result = answer_k8s_question(state)

            # Verify result is a dict
            self.assertIsInstance(result, dict)

            # Verify answer field exists
            self.assertIn('answer', result)

            # Verify answer mentions pod
            answer = result['answer'].lower()
            self.assertIn('pod', answer)

            # Verify answer is not empty
            self.assertGreater(len(result['answer']), 20)

        except ImportError:
            self.fail("Could not import answer_k8s_question from section_20.solution.agent")

    def test_answer_k8s_question_service(self):
        """Test answering a question about services"""
        try:
            from section_20.solution.agent import answer_k8s_question

            state = {
                "question": "Tell me about services",
                "answer": ""
            }

            result = answer_k8s_question(state)

            # Verify answer mentions service
            answer = result['answer'].lower()
            self.assertIn('service', answer)

            # Verify it's a meaningful answer
            self.assertGreater(len(result['answer']), 20)

        except ImportError:
            self.fail("Could not import answer_k8s_question")

    def test_answer_k8s_question_deployment(self):
        """Test answering a question about deployments"""
        try:
            from section_20.solution.agent import answer_k8s_question

            state = {
                "question": "How do deployments work?",
                "answer": ""
            }

            result = answer_k8s_question(state)

            # Verify answer mentions deployment
            answer = result['answer'].lower()
            self.assertIn('deployment', answer)

            # Verify it's a meaningful answer
            self.assertGreater(len(result['answer']), 20)

        except ImportError:
            self.fail("Could not import answer_k8s_question")

    def test_answer_k8s_question_unknown(self):
        """Test handling unknown questions with fallback"""
        try:
            from section_20.solution.agent import answer_k8s_question

            state = {
                "question": "What is quantum computing?",
                "answer": ""
            }

            result = answer_k8s_question(state)

            # Verify it returns some answer (fallback)
            self.assertIn('answer', result)
            self.assertGreater(len(result['answer']), 0)

        except ImportError:
            self.fail("Could not import answer_k8s_question")

    def test_create_graph_function_exists(self):
        """Test that create_graph function exists and is callable"""
        try:
            from section_20.solution.agent import create_graph

            # Verify it's callable
            self.assertTrue(callable(create_graph))

        except ImportError:
            self.fail("Could not import create_graph from section_20.solution.agent")

    def test_graph_compiles(self):
        """Test that the graph compiles without errors"""
        try:
            from section_20.solution.agent import create_graph

            # Create and compile the graph
            app = create_graph()

            # Verify app is not None
            self.assertIsNotNone(app)

            # Verify app has invoke method
            self.assertTrue(hasattr(app, 'invoke'))

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph compilation failed: {e}")

    def test_graph_execution_pod_question(self):
        """Test full graph execution with a pod question"""
        try:
            from section_20.solution.agent import create_graph

            app = create_graph()

            # Execute with pod question
            result = app.invoke({
                "question": "What is a pod?",
                "answer": ""
            })

            # Verify result has answer
            self.assertIn('answer', result)
            self.assertIn('question', result)

            # Verify answer is about pods
            answer = result['answer'].lower()
            self.assertIn('pod', answer)

            # Verify question is preserved
            self.assertEqual(result['question'], "What is a pod?")

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")

    def test_graph_execution_service_question(self):
        """Test full graph execution with a service question"""
        try:
            from section_20.solution.agent import create_graph

            app = create_graph()

            # Execute with service question
            result = app.invoke({
                "question": "Tell me about services",
                "answer": ""
            })

            # Verify answer is about services
            answer = result['answer'].lower()
            self.assertIn('service', answer)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")

    def test_graph_execution_deployment_question(self):
        """Test full graph execution with a deployment question"""
        try:
            from section_20.solution.agent import create_graph

            app = create_graph()

            # Execute with deployment question
            result = app.invoke({
                "question": "How do deployments work?",
                "answer": ""
            })

            # Verify answer is about deployments
            answer = result['answer'].lower()
            self.assertIn('deployment', answer)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")


if __name__ == '__main__':
    unittest.main()
