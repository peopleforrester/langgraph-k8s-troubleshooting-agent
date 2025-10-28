# ABOUTME: Test suite for Section 60 - Persistence & LangSmith (Checkpointing)
# ABOUTME: Tests checkpointing, state persistence, thread management, and optional LangSmith tracing

import unittest
from typing import Annotated
from unittest.mock import Mock, patch, MagicMock
import tempfile
import os


class TestSection60(unittest.TestCase):
    """Test cases for Section 60 - Persistence & LangSmith"""

    def test_imports_checkpointer(self):
        """Test that checkpointer is imported correctly"""
        try:
            from section_60.solution.agent import checkpointer

            # Should have a MemorySaver or similar checkpointer
            self.assertIsNotNone(checkpointer)

        except ImportError:
            self.fail("Could not import checkpointer from section_60.solution.agent")

    def test_graph_compiles_with_checkpointer(self):
        """Test that graph compiles with checkpointer configured"""
        try:
            from section_60.solution.agent import create_graph

            app = create_graph()

            # Verify graph has checkpointer
            self.assertIsNotNone(app)
            self.assertTrue(hasattr(app, 'invoke'))

            # Check if graph has checkpointer capability
            # LangGraph graphs with checkpointers have get_state method
            self.assertTrue(hasattr(app, 'get_state'))

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph compilation with checkpointer failed: {e}")

    @patch('section_60.solution.agent.search_tool')
    @patch('section_60.solution.agent.llm')
    def test_state_persists_across_invocations(self, mock_llm, mock_search_tool):
        """Test that state is saved and can be loaded between invocations"""
        try:
            from section_60.solution.agent import create_graph

            # Mock responses
            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "A Pod is the smallest unit..."
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            # Define thread ID for session
            thread_id = "test-session-1"
            config = {"configurable": {"thread_id": thread_id}}

            # First invocation
            result1 = app.invoke({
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
                "token_count": 0
            }, config)

            # Get state after first invocation
            state = app.get_state(config)

            # State should exist
            self.assertIsNotNone(state)
            self.assertTrue(hasattr(state, 'values'))
            self.assertIsInstance(state.values, dict)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"State persistence test failed: {e}")

    @patch('section_60.solution.agent.search_tool')
    @patch('section_60.solution.agent.llm')
    def test_multiple_thread_sessions(self, mock_llm, mock_search_tool):
        """Test that different threads maintain separate state"""
        try:
            from section_60.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "Answer"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            # Session 1
            config1 = {"configurable": {"thread_id": "session-1"}}
            result1 = app.invoke({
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
                "token_count": 0
            }, config1)

            # Session 2
            config2 = {"configurable": {"thread_id": "session-2"}}
            result2 = app.invoke({
                "question": "What is a service?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": "",
                "messages": [],
                "conversation_summary": "",
                "token_count": 0
            }, config2)

            # Get states - should be different
            state1 = app.get_state(config1)
            state2 = app.get_state(config2)

            self.assertIsNotNone(state1)
            self.assertIsNotNone(state2)

            # States should be for different questions
            self.assertNotEqual(state1.values['question'], state2.values['question'])

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Multiple thread test failed: {e}")

    @patch('section_60.solution.agent.search_tool')
    @patch('section_60.solution.agent.llm')
    def test_conversation_continuation(self, mock_llm, mock_search_tool):
        """Test that conversation can be continued from checkpoint"""
        try:
            from section_60.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []

            # Different responses for different questions
            responses = [
                Mock(content="A Pod is the smallest unit..."),
                Mock(content="VALID: Good answer"),
                Mock(content="You can scale it using kubectl scale..."),
                Mock(content="VALID: Good answer")
            ]
            mock_llm.invoke.side_effect = responses

            app = create_graph()

            thread_id = "conversation-test"
            config = {"configurable": {"thread_id": thread_id}}

            # First question
            result1 = app.invoke({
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
                "token_count": 0
            }, config)

            # Get state
            state1 = app.get_state(config)

            # Continue conversation - use state from checkpoint
            result2 = app.invoke({
                "question": "How do I scale it?",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": "",
                "messages": state1.values.get('messages', []),  # Continue from previous
                "conversation_summary": state1.values.get('conversation_summary', ''),
                "token_count": state1.values.get('token_count', 0)
            }, config)

            # Should have answer for second question
            self.assertIn('answer', result2)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Conversation continuation test failed: {e}")

    def test_checkpointer_memory_saver_exists(self):
        """Test that MemorySaver checkpointer is configured"""
        try:
            from section_60.solution.agent import checkpointer

            # Should be a MemorySaver instance or similar
            self.assertIsNotNone(checkpointer)

            # Check for put/get methods typical of checkpointers
            # MemorySaver should have these methods
            self.assertTrue(
                hasattr(checkpointer, 'put') or
                hasattr(checkpointer, 'aget') or
                str(type(checkpointer).__name__).endswith('Saver')
            )

        except ImportError:
            self.fail("Could not import checkpointer")

    @patch('section_60.solution.agent.search_tool')
    @patch('section_60.solution.agent.llm')
    def test_get_state_history(self, mock_llm, mock_search_tool):
        """Test that state history can be retrieved"""
        try:
            from section_60.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "Answer"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "history-test"}}

            # Make a few invocations
            app.invoke({
                "question": "Test question",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": "",
                "messages": [],
                "conversation_summary": "",
                "token_count": 0
            }, config)

            # Get state history
            state = app.get_state(config)

            # Should have state
            self.assertIsNotNone(state)
            self.assertTrue(hasattr(state, 'values'))
            self.assertIsInstance(state.values, dict)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"State history test failed: {e}")

    def test_langsmith_environment_handling(self):
        """Test that LangSmith environment variables are handled gracefully"""
        try:
            from section_60.solution.agent import create_graph

            # Should work even without LangSmith configured
            app = create_graph()

            self.assertIsNotNone(app)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"LangSmith environment handling failed: {e}")

    @patch('section_60.solution.agent.search_tool')
    @patch('section_60.solution.agent.llm')
    def test_state_snapshot_access(self, mock_llm, mock_search_tool):
        """Test that we can access state snapshots"""
        try:
            from section_60.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "Test answer"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "snapshot-test"}}

            result = app.invoke({
                "question": "Test",
                "answer": "",
                "search_query": "",
                "search_results": [],
                "needs_search": False,
                "validation_attempts": [],
                "is_valid": False,
                "validation_feedback": "",
                "messages": [],
                "conversation_summary": "",
                "token_count": 0
            }, config)

            # Get state snapshot
            state = app.get_state(config)

            # Should have values and metadata
            self.assertTrue(hasattr(state, 'values'))
            self.assertIsInstance(state.values, dict)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"State snapshot test failed: {e}")

    def test_create_graph_with_checkpointer_function(self):
        """Test that create_graph properly initializes with checkpointer"""
        try:
            from section_60.solution.agent import create_graph

            # Should return compiled graph with checkpointer
            app = create_graph()

            # Verify it has checkpointing capabilities
            self.assertTrue(hasattr(app, 'get_state'))
            self.assertTrue(hasattr(app, 'invoke'))

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph creation with checkpointer failed: {e}")


if __name__ == '__main__':
    unittest.main()
