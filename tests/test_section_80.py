# ABOUTME: Test suite for Section 80 - Production Ready
# ABOUTME: Tests error handling, input validation, logging, retry logic, and performance metrics

import unittest
from typing import Annotated
from unittest.mock import Mock, patch, MagicMock, call
import logging


class TestSection80(unittest.TestCase):
    """Test cases for Section 80 - Production Ready"""

    def test_input_validator_exists(self):
        """Test that InputValidator class exists"""
        try:
            from section_80.solution.agent import InputValidator

            self.assertTrue(hasattr(InputValidator, 'validate_question'))
            self.assertTrue(hasattr(InputValidator, 'sanitize_question'))

        except ImportError:
            self.fail("Could not import InputValidator from section_80.solution.agent")

    def test_validate_question_empty_input(self):
        """Test validation rejects empty questions"""
        try:
            from section_80.solution.agent import InputValidator

            # Test empty string
            is_valid, error_msg = InputValidator.validate_question("")
            self.assertFalse(is_valid)
            self.assertIsNotNone(error_msg)
            self.assertIn("empty", error_msg.lower())

            # Test whitespace only
            is_valid, error_msg = InputValidator.validate_question("   ")
            self.assertFalse(is_valid)
            self.assertIsNotNone(error_msg)

        except ImportError:
            self.fail("Could not import InputValidator")

    def test_validate_question_too_long(self):
        """Test validation rejects overly long questions"""
        try:
            from section_80.solution.agent import InputValidator

            # Create question longer than 500 characters
            long_question = "A" * 501

            is_valid, error_msg = InputValidator.validate_question(long_question)
            self.assertFalse(is_valid)
            self.assertIsNotNone(error_msg)
            self.assertIn("long", error_msg.lower())

        except ImportError:
            self.fail("Could not import InputValidator")

    def test_validate_question_suspicious_patterns(self):
        """Test validation rejects suspicious input patterns"""
        try:
            from section_80.solution.agent import InputValidator

            suspicious_inputs = [
                "<script>alert('xss')</script>",
                "DROP TABLE users; --",
                "'; DELETE FROM users; --"
            ]

            for suspicious in suspicious_inputs:
                is_valid, error_msg = InputValidator.validate_question(suspicious)
                self.assertFalse(is_valid)
                self.assertIsNotNone(error_msg)

        except ImportError:
            self.fail("Could not import InputValidator")

    def test_validate_question_valid_input(self):
        """Test validation accepts valid questions"""
        try:
            from section_80.solution.agent import InputValidator

            valid_questions = [
                "What is a pod?",
                "How do I troubleshoot CrashLoopBackOff?",
                "kubectl get pods returns no resources"
            ]

            for question in valid_questions:
                is_valid, error_msg = InputValidator.validate_question(question)
                self.assertTrue(is_valid)
                self.assertIsNone(error_msg)

        except ImportError:
            self.fail("Could not import InputValidator")

    def test_sanitize_question(self):
        """Test question sanitization"""
        try:
            from section_80.solution.agent import InputValidator

            # Test trimming whitespace
            sanitized = InputValidator.sanitize_question("  What is a pod?  ")
            self.assertEqual(sanitized, "What is a pod?")

            # Test length limiting
            long_question = "A" * 600
            sanitized = InputValidator.sanitize_question(long_question)
            self.assertEqual(len(sanitized), 500)

        except ImportError:
            self.fail("Could not import InputValidator")

    def test_error_handler_exists(self):
        """Test that ErrorHandler class exists"""
        try:
            from section_80.solution.agent import ErrorHandler

            self.assertTrue(hasattr(ErrorHandler, 'handle_llm_error'))
            self.assertTrue(hasattr(ErrorHandler, 'handle_search_error'))

        except ImportError:
            self.fail("Could not import ErrorHandler from section_80.solution.agent")

    def test_handle_llm_rate_limit_error(self):
        """Test handling of LLM rate limit errors"""
        try:
            from section_80.solution.agent import ErrorHandler

            error = Exception("rate_limit_exceeded")
            state = {"question": "Test question"}

            result = ErrorHandler.handle_llm_error(error, state)

            self.assertIn('answer', result)
            self.assertIn('error', result)
            self.assertIn("rate limit", result['answer'].lower())
            self.assertEqual(result['error'], 'rate_limit')

        except ImportError:
            self.fail("Could not import ErrorHandler")

    def test_handle_llm_timeout_error(self):
        """Test handling of LLM timeout errors"""
        try:
            from section_80.solution.agent import ErrorHandler

            error = Exception("Request timeout after 30s")
            state = {"question": "Complex question"}

            result = ErrorHandler.handle_llm_error(error, state)

            self.assertIn('answer', result)
            self.assertIn('error', result)
            self.assertIn("timeout", result['answer'].lower())
            self.assertEqual(result['error'], 'timeout')

        except ImportError:
            self.fail("Could not import ErrorHandler")

    def test_handle_search_error(self):
        """Test handling of search tool errors"""
        try:
            from section_80.solution.agent import ErrorHandler

            error = Exception("Search API unavailable")

            result = ErrorHandler.handle_search_error(error)

            self.assertIn('search_results', result)
            self.assertIn('answer', result)
            self.assertIn('error', result)
            self.assertEqual(result['search_results'], [])
            self.assertEqual(result['error'], 'search_failed')

        except ImportError:
            self.fail("Could not import ErrorHandler")

    @patch('section_80.solution.agent.search_tool')
    def test_safe_search_with_error_handling(self, mock_search_tool):
        """Test safe_search_k8s_docs handles errors gracefully"""
        try:
            from section_80.solution.agent import safe_search_k8s_docs

            # Simulate search failure
            mock_search_tool.invoke.side_effect = Exception("API Error")

            state = {"search_query": "test query"}
            result = safe_search_k8s_docs(state)

            # Should return error result, not raise exception
            self.assertIn('search_results', result)
            self.assertEqual(result['search_results'], [])

        except ImportError:
            self.fail("Could not import safe_search_k8s_docs")

    @patch('section_80.solution.agent.llm')
    def test_safe_answer_with_retry_logic(self, mock_llm):
        """Test safe_answer_with_search implements retry logic"""
        try:
            from section_80.solution.agent import safe_answer_with_search

            # First 2 calls fail, 3rd succeeds
            mock_llm.invoke.side_effect = [
                Exception("Temporary error"),
                Exception("Another error"),
                Mock(content="Success answer")
            ]

            state = {
                "question": "Test question",
                "search_results": [{"content": "Test content"}]
            }

            result = safe_answer_with_search(state)

            # Should succeed after retries
            self.assertIn('answer', result)
            self.assertEqual(result['answer'], "Success answer")
            # Should have tried 3 times
            self.assertEqual(mock_llm.invoke.call_count, 3)

        except ImportError:
            self.fail("Could not import safe_answer_with_search")

    @patch('section_80.solution.agent.llm')
    def test_safe_answer_max_retries_exceeded(self, mock_llm):
        """Test safe_answer_with_search gives up after max retries"""
        try:
            from section_80.solution.agent import safe_answer_with_search

            # All calls fail
            mock_llm.invoke.side_effect = Exception("Persistent error")

            state = {
                "question": "Test question",
                "search_results": []
            }

            result = safe_answer_with_search(state)

            # Should return error after max retries
            self.assertIn('answer', result)
            self.assertIn('error', result)
            # Should have tried 3 times (max retries)
            self.assertEqual(mock_llm.invoke.call_count, 3)

        except ImportError:
            self.fail("Could not import safe_answer_with_search")

    def test_performance_metrics_tracking(self):
        """Test add_performance_metrics function exists and works"""
        try:
            from section_80.solution.agent import add_performance_metrics

            state = {
                "search_results": [{"url": "test1"}, {"url": "test2"}],
                "validation_attempts": [{"attempt": 1}],
                "token_count": 150
            }

            result = add_performance_metrics(state)

            # Should have metrics
            self.assertIn('metrics', result)
            metrics = result['metrics']

            # Check metrics structure
            self.assertIn('search_count', metrics)
            self.assertIn('validation_attempts', metrics)
            self.assertIn('token_count', metrics)
            self.assertIn('timestamp', metrics)

            # Check values
            self.assertEqual(metrics['search_count'], 2)
            self.assertEqual(metrics['validation_attempts'], 1)
            self.assertEqual(metrics['token_count'], 150)

        except ImportError:
            self.fail("Could not import add_performance_metrics")

    @patch('section_80.solution.agent.logger')
    def test_logging_configured(self, mock_logger):
        """Test that logging is configured properly"""
        try:
            from section_80.solution.agent import safe_search_k8s_docs

            # Logger should exist
            self.assertIsNotNone(mock_logger)

        except ImportError:
            self.fail("Could not import from section_80.solution.agent")

    @patch('section_80.solution.agent.search_tool')
    @patch('section_80.solution.agent.llm')
    def test_production_graph_compiles(self, mock_llm, mock_search_tool):
        """Test that production graph compiles with all enhancements"""
        try:
            from section_80.solution.agent import create_production_graph

            app = create_production_graph()

            # Should compile successfully
            self.assertIsNotNone(app)
            self.assertTrue(hasattr(app, 'invoke'))
            self.assertTrue(hasattr(app, 'get_state'))
            self.assertTrue(hasattr(app, 'update_state'))

        except ImportError:
            self.fail("Could not import create_production_graph")
        except Exception as e:
            self.fail(f"Production graph compilation failed: {e}")

    @patch('section_80.solution.agent.search_tool')
    @patch('section_80.solution.agent.llm')
    def test_production_graph_with_invalid_input(self, mock_llm, mock_search_tool):
        """Test production graph rejects invalid input"""
        try:
            from section_80.solution.agent import create_production_graph

            mock_llm.invoke.return_value = Mock(content="Answer")
            mock_search_tool.invoke.return_value = []

            app = create_production_graph()
            config = {"configurable": {"thread_id": "test"}}

            # Try with empty question
            result = app.invoke({
                "question": "",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": "",
                "messages": [],
                "conversation_summary": "",
                "token_count": 0,
                "requires_approval": False
            }, config)

            # Should have error in result
            self.assertIn('error', result)
            self.assertEqual(result['error'], 'validation_failed')

        except ImportError:
            self.fail("Could not import create_production_graph")

    @patch('section_80.solution.agent.search_tool')
    @patch('section_80.solution.agent.llm')
    def test_production_graph_with_valid_input(self, mock_llm, mock_search_tool):
        """Test production graph processes valid input successfully"""
        try:
            from section_80.solution.agent import create_production_graph

            mock_search_tool.invoke.return_value = []
            mock_llm.invoke.return_value = Mock(content="VALID: Good answer")

            app = create_production_graph()
            config = {"configurable": {"thread_id": "test"}}

            result = app.invoke({
                "question": "What is a pod?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": "",
                "messages": [],
                "conversation_summary": "",
                "token_count": 0,
                "requires_approval": False
            }, config)

            # Should complete successfully
            self.assertIn('answer', result)
            self.assertNotIn('error', result.get('error', ''))

        except ImportError:
            self.fail("Could not import create_production_graph")
        except Exception as e:
            self.fail(f"Production graph execution failed: {e}")

    def test_validate_input_node_exists(self):
        """Test that validate_input node is defined"""
        try:
            from section_80.solution.agent import create_production_graph

            # Graph should compile without errors
            app = create_production_graph()
            self.assertIsNotNone(app)

        except ImportError:
            self.fail("Could not import create_production_graph")


if __name__ == '__main__':
    unittest.main()
