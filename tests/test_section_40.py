# ABOUTME: Test suite for Section 40 - State Management (Self-Correcting Troubleshooter)
# ABOUTME: Tests state reducers, validation loops, and iterative refinement with max retry logic

import unittest
from typing import Annotated
from unittest.mock import Mock, patch


class TestSection40(unittest.TestCase):
    """Test cases for Section 40 - State Management"""

    def test_agent_state_structure_with_reducer(self):
        """Test that AgentState has validation fields with reducer"""
        try:
            from section_40.solution.agent import AgentState

            # Verify it's a TypedDict
            self.assertTrue(hasattr(AgentState, '__annotations__'))

            # Verify validation fields exist
            annotations = AgentState.__annotations__
            self.assertIn('validation_attempts', annotations)
            self.assertIn('is_valid', annotations)
            self.assertIn('validation_feedback', annotations)

            # Verify validation_attempts uses Annotated (for reducer)
            # This checks if the annotation is an Annotated type
            validation_annotation = annotations['validation_attempts']
            self.assertTrue(hasattr(validation_annotation, '__origin__'))

        except ImportError:
            self.fail("Could not import AgentState from section_40.solution.agent")

    @patch('section_40.solution.agent.llm')
    def test_validate_answer_valid(self, mock_llm):
        """Test validating a good answer"""
        try:
            from section_40.solution.agent import validate_answer

            # Mock LLM to return VALID
            mock_response = Mock()
            mock_response.content = "VALID: Answer is technically accurate and helpful"
            mock_llm.invoke.return_value = mock_response

            state = {
                "question": "What is a pod?",
                "answer": "A Pod is the smallest deployable unit in Kubernetes...",
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": ""
            }

            result = validate_answer(state)

            # Verify LLM was called
            self.assertTrue(mock_llm.invoke.called)

            # Verify validation result
            self.assertIn('is_valid', result)
            self.assertTrue(result['is_valid'])

            # Verify feedback
            self.assertIn('validation_feedback', result)
            self.assertIn('VALID', result['validation_feedback'])

            # Verify attempt was recorded
            self.assertIn('validation_attempts', result)
            self.assertGreater(len(result['validation_attempts']), 0)

        except ImportError:
            self.fail("Could not import validate_answer")

    @patch('section_40.solution.agent.llm')
    def test_validate_answer_invalid(self, mock_llm):
        """Test validating a poor answer"""
        try:
            from section_40.solution.agent import validate_answer

            # Mock LLM to return INVALID
            mock_response = Mock()
            mock_response.content = "INVALID: Answer lacks specific kubectl commands"
            mock_llm.invoke.return_value = mock_response

            state = {
                "question": "How do I debug a pod?",
                "answer": "You should check logs.",
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": ""
            }

            result = validate_answer(state)

            # Verify validation result
            self.assertIn('is_valid', result)
            self.assertFalse(result['is_valid'])

            # Verify feedback explains what's missing
            self.assertIn('validation_feedback', result)
            self.assertIn('INVALID', result['validation_feedback'])

        except ImportError:
            self.fail("Could not import validate_answer")

    @patch('section_40.solution.agent.llm')
    def test_refine_answer(self, mock_llm):
        """Test refining an answer based on feedback"""
        try:
            from section_40.solution.agent import refine_answer

            # Mock LLM to return improved answer
            mock_response = Mock()
            mock_response.content = (
                "To debug a pod, use kubectl logs <pod-name> to check logs, "
                "kubectl describe pod <pod-name> to see events, and "
                "kubectl get pod <pod-name> -o yaml to view full configuration."
            )
            mock_llm.invoke.return_value = mock_response

            state = {
                "question": "How do I debug a pod?",
                "answer": "You should check logs.",
                "validation_feedback": "INVALID: Lacks specific kubectl commands",
                "validation_attempts": [{"attempt": 1}],
                "is_valid": False
            }

            result = refine_answer(state)

            # Verify LLM was called
            self.assertTrue(mock_llm.invoke.called)

            # Verify answer was refined
            self.assertIn('answer', result)
            self.assertIn('kubectl', result['answer'])
            self.assertGreater(len(result['answer']), len(state['answer']))

        except ImportError:
            self.fail("Could not import refine_answer")

    def test_should_retry_valid_answer(self):
        """Test should_retry when answer is valid"""
        try:
            from section_40.solution.agent import should_retry

            state = {
                "is_valid": True,
                "validation_attempts": [{"attempt": 1}]
            }

            result = should_retry(state)

            # Should finish when valid
            self.assertEqual(result, "finish")

        except ImportError:
            self.fail("Could not import should_retry")

    def test_should_retry_max_attempts(self):
        """Test should_retry when max attempts reached"""
        try:
            from section_40.solution.agent import should_retry

            state = {
                "is_valid": False,
                "validation_attempts": [
                    {"attempt": 1},
                    {"attempt": 2},
                    {"attempt": 3}
                ]
            }

            result = should_retry(state)

            # Should finish after 3 attempts even if not valid
            self.assertEqual(result, "finish")

        except ImportError:
            self.fail("Could not import should_retry")

    def test_should_retry_needs_retry(self):
        """Test should_retry when answer needs improvement"""
        try:
            from section_40.solution.agent import should_retry

            state = {
                "is_valid": False,
                "validation_attempts": [{"attempt": 1}]
            }

            result = should_retry(state)

            # Should retry when not valid and under max attempts
            self.assertEqual(result, "retry")

        except ImportError:
            self.fail("Could not import should_retry")

    def test_create_graph_function_exists(self):
        """Test that create_graph function exists"""
        try:
            from section_40.solution.agent import create_graph

            self.assertTrue(callable(create_graph))

        except ImportError:
            self.fail("Could not import create_graph")

    @patch('section_40.solution.agent.search_tool')
    @patch('section_40.solution.agent.llm')
    def test_graph_compiles_with_loop(self, mock_llm, mock_search_tool):
        """Test that graph compiles with validation loop"""
        try:
            from section_40.solution.agent import create_graph

            app = create_graph()

            # Verify app exists and has invoke method
            self.assertIsNotNone(app)
            self.assertTrue(hasattr(app, 'invoke'))

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph compilation failed: {e}")

    @patch('section_40.solution.agent.search_tool')
    @patch('section_40.solution.agent.llm')
    def test_graph_execution_validation_success(self, mock_llm, mock_search_tool):
        """Test graph execution where validation passes on first try"""
        try:
            from section_40.solution.agent import create_graph

            # Mock search
            mock_search_tool.invoke.return_value = [
                {"url": "https://k8s.io", "content": "Pod debugging guide..."}
            ]

            # Mock LLM for answer generation
            mock_answer_response = Mock()
            mock_answer_response.content = (
                "To debug a pod, use kubectl logs, kubectl describe, and kubectl get commands."
            )

            # Mock LLM for validation (VALID on first try)
            mock_validation_response = Mock()
            mock_validation_response.content = "VALID: Answer is comprehensive and accurate"

            # Set up side_effect to return different responses
            mock_llm.invoke.side_effect = [
                mock_answer_response,  # First call: answer generation
                mock_validation_response  # Second call: validation
            ]

            app = create_graph()

            result = app.invoke({
                "question": "How do I debug a pod?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": ""
            })

            # Verify we got an answer
            self.assertIn('answer', result)
            self.assertGreater(len(result['answer']), 0)

            # Verify validation occurred
            self.assertIn('is_valid', result)
            self.assertTrue(result['is_valid'])

            # Should have 1 validation attempt
            self.assertEqual(len(result['validation_attempts']), 1)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")

    @patch('section_40.solution.agent.search_tool')
    @patch('section_40.solution.agent.llm')
    def test_graph_execution_validation_retry(self, mock_llm, mock_search_tool):
        """Test graph execution with validation retry loop"""
        try:
            from section_40.solution.agent import create_graph

            # Mock search
            mock_search_tool.invoke.return_value = [
                {"url": "https://k8s.io", "content": "Pod debugging guide..."}
            ]

            # Mock responses
            mock_answer = Mock()
            mock_answer.content = "Initial answer"

            mock_invalid = Mock()
            mock_invalid.content = "INVALID: Needs kubectl commands"

            mock_refined = Mock()
            mock_refined.content = "Refined answer with kubectl logs command"

            mock_valid = Mock()
            mock_valid.content = "VALID: Now includes commands"

            # Set up call sequence: answer -> validate(invalid) -> refine -> validate(valid)
            mock_llm.invoke.side_effect = [
                mock_answer,    # answer_with_search
                mock_invalid,   # validate (invalid)
                mock_refined,   # refine
                mock_valid      # validate (valid)
            ]

            app = create_graph()

            result = app.invoke({
                "question": "How do I debug a pod?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": ""
            })

            # Verify final answer was refined
            self.assertIn('answer', result)

            # Verify validation loop executed
            self.assertIn('validation_attempts', result)
            # Should have 2 validation attempts (initial + after refinement)
            self.assertGreaterEqual(len(result['validation_attempts']), 2)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")


if __name__ == '__main__':
    unittest.main()
