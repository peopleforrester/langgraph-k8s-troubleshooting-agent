# ABOUTME: Test suite for Section 30 - Routing & Tools (Smart Documentation Search)
# ABOUTME: Tests routing logic, tool integration, and conditional edges with mocked external APIs

import unittest
from typing import TypedDict, Literal
from unittest.mock import Mock, patch, MagicMock


class TestSection30(unittest.TestCase):
    """Test cases for Section 30 - Routing & Tools"""

    def test_agent_state_structure(self):
        """Test that AgentState has expanded fields for routing and search"""
        try:
            from section_30.solution.agent import AgentState

            # Verify it's a TypedDict
            self.assertTrue(hasattr(AgentState, '__annotations__'))

            # Verify required fields exist
            annotations = AgentState.__annotations__
            self.assertIn('question', annotations)
            self.assertIn('answer', annotations)
            self.assertIn('search_query', annotations)
            self.assertIn('search_results', annotations)
            self.assertIn('needs_search', annotations)

            # Verify field types
            self.assertEqual(annotations['question'], str)
            self.assertEqual(annotations['answer'], str)
            self.assertEqual(annotations['search_query'], str)
            self.assertEqual(annotations['needs_search'], bool)

        except ImportError:
            self.fail("Could not import AgentState from section_30.solution.agent")

    def test_route_question_simple(self):
        """Test routing for simple questions (should not need search)"""
        try:
            from section_30.solution.agent import route_question

            state = {
                "question": "What is a pod?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False
            }

            result = route_question(state)

            # Verify result is a dict
            self.assertIsInstance(result, dict)

            # Simple question should not need search
            self.assertIn('needs_search', result)
            self.assertFalse(result['needs_search'])

        except ImportError:
            self.fail("Could not import route_question from section_30.solution.agent")

    def test_route_question_complex(self):
        """Test routing for complex questions (should need search)"""
        try:
            from section_30.solution.agent import route_question

            state = {
                "question": "How do I troubleshoot a CrashLoopBackOff error in production?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False
            }

            result = route_question(state)

            # Complex question should need search
            self.assertIn('needs_search', result)
            self.assertTrue(result['needs_search'])

            # Should have search query
            self.assertIn('search_query', result)
            self.assertGreater(len(result['search_query']), 0)

        except ImportError:
            self.fail("Could not import route_question")

    @patch('section_30.solution.agent.search_tool')
    def test_search_k8s_docs(self, mock_search_tool):
        """Test searching K8s documentation with mocked Tavily"""
        try:
            from section_30.solution.agent import search_k8s_docs

            # Mock search results
            mock_search_tool.invoke.return_value = [
                {
                    "url": "https://kubernetes.io/docs/concepts/workloads/pods/",
                    "content": "Pods are the smallest deployable units..."
                },
                {
                    "url": "https://kubernetes.io/docs/tasks/debug/",
                    "content": "Debugging Pods involves checking logs..."
                }
            ]

            state = {
                "question": "How do I debug a pod?",
                "answer": "",
                "search_query": "Kubernetes debugging pods",
                "search_results": [],
                "needs_search": True
            }

            result = search_k8s_docs(state)

            # Verify search was called
            mock_search_tool.invoke.assert_called_once_with("Kubernetes debugging pods")

            # Verify results are returned
            self.assertIn('search_results', result)
            self.assertEqual(len(result['search_results']), 2)

        except ImportError:
            self.fail("Could not import search_k8s_docs")

    @patch('section_30.solution.agent.llm')
    def test_answer_with_search(self, mock_llm):
        """Test generating answer from search results with mocked LLM"""
        try:
            from section_30.solution.agent import answer_with_search

            # Mock LLM response
            mock_response = Mock()
            mock_response.content = "To debug a pod, first check the logs using kubectl logs..."
            mock_llm.invoke.return_value = mock_response

            state = {
                "question": "How do I debug a pod?",
                "answer": "",
                "search_query": "Kubernetes debugging pods",
                "search_results": [
                    {"url": "https://k8s.io", "content": "Debug pods by checking logs..."}
                ],
                "needs_search": True
            }

            result = answer_with_search(state)

            # Verify LLM was called
            self.assertTrue(mock_llm.invoke.called)

            # Verify answer is returned
            self.assertIn('answer', result)
            self.assertGreater(len(result['answer']), 0)
            self.assertIn('kubectl', result['answer'].lower())

        except ImportError:
            self.fail("Could not import answer_with_search")

    def test_answer_directly(self):
        """Test answering simple questions without search"""
        try:
            from section_30.solution.agent import answer_directly

            state = {
                "question": "What is a pod?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False
            }

            result = answer_directly(state)

            # Verify answer is returned
            self.assertIn('answer', result)
            self.assertGreater(len(result['answer']), 0)

            # Should mention pods
            answer = result['answer'].lower()
            self.assertIn('pod', answer)

        except ImportError:
            self.fail("Could not import answer_directly")

    def test_route_decision_function(self):
        """Test the conditional routing function"""
        try:
            from section_30.solution.agent import route_decision

            # Test search path
            state_search = {"needs_search": True}
            self.assertEqual(route_decision(state_search), "search")

            # Test direct path
            state_direct = {"needs_search": False}
            self.assertEqual(route_decision(state_direct), "direct")

        except ImportError:
            self.fail("Could not import route_decision")

    def test_create_graph_function_exists(self):
        """Test that create_graph function exists and is callable"""
        try:
            from section_30.solution.agent import create_graph

            # Verify it's callable
            self.assertTrue(callable(create_graph))

        except ImportError:
            self.fail("Could not import create_graph from section_30.solution.agent")

    @patch('section_30.solution.agent.search_tool')
    @patch('section_30.solution.agent.llm')
    def test_graph_compiles(self, mock_llm, mock_search_tool):
        """Test that the graph compiles without errors"""
        try:
            from section_30.solution.agent import create_graph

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

    @patch('section_30.solution.agent.search_tool')
    @patch('section_30.solution.agent.llm')
    def test_graph_execution_direct_path(self, mock_llm, mock_search_tool):
        """Test full graph execution with direct answer path"""
        try:
            from section_30.solution.agent import create_graph

            app = create_graph()

            # Execute with simple question (should go direct path)
            result = app.invoke({
                "question": "What is a pod?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False
            })

            # Verify we got an answer
            self.assertIn('answer', result)
            self.assertGreater(len(result['answer']), 0)

            # Search should not have been called
            mock_search_tool.invoke.assert_not_called()

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")

    @patch('section_30.solution.agent.search_tool')
    @patch('section_30.solution.agent.llm')
    def test_graph_execution_search_path(self, mock_llm, mock_search_tool):
        """Test full graph execution with search path"""
        try:
            from section_30.solution.agent import create_graph

            # Mock search and LLM
            mock_search_tool.invoke.return_value = [
                {"url": "https://k8s.io", "content": "Troubleshooting guide..."}
            ]
            mock_response = Mock()
            mock_response.content = "To troubleshoot CrashLoopBackOff, check pod logs..."
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            # Execute with complex question (should go search path)
            result = app.invoke({
                "question": "How do I fix CrashLoopBackOff?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False
            })

            # Verify we got an answer
            self.assertIn('answer', result)
            self.assertGreater(len(result['answer']), 0)

            # Search should have been called
            self.assertTrue(mock_search_tool.invoke.called)

            # LLM should have been called
            self.assertTrue(mock_llm.invoke.called)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")


if __name__ == '__main__':
    unittest.main()
