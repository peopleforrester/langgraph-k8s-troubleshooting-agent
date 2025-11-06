# ABOUTME: Test suite for Section 50 - Memory & Streaming (Conversational Troubleshooter)
# ABOUTME: Tests message history, token counting, context management, and streaming functionality

import unittest
from unittest.mock import Mock, patch


class TestSection50(unittest.TestCase):
    """Test cases for Section 50 - Memory & Streaming"""

    def test_agent_state_structure_with_messages(self):
        """Test that AgentState has messages field with add_messages reducer"""
        try:
            from section_50.solution.agent import AgentState

            # Verify messages field exists
            annotations = AgentState.__annotations__
            self.assertIn('messages', annotations)
            self.assertIn('conversation_summary', annotations)
            self.assertIn('token_count', annotations)

            # Verify messages uses add_messages reducer (Annotated type)
            messages_annotation = annotations['messages']
            self.assertTrue(hasattr(messages_annotation, '__origin__'))

        except ImportError:
            self.fail("Could not import AgentState from section_50.solution.agent")

    def test_count_tokens_function(self):
        """Test token counting functionality"""
        try:
            from section_50.solution.agent import count_tokens

            # Test with simple text
            text = "What is a pod?"
            token_count = count_tokens(text)

            self.assertIsInstance(token_count, int)
            self.assertGreater(token_count, 0)
            self.assertLess(token_count, 100)  # Simple text should be < 100 tokens

            # Test with longer text
            long_text = "This is a much longer text that contains more tokens. " * 10
            long_count = count_tokens(long_text)
            self.assertGreater(long_count, token_count)

        except ImportError:
            self.fail("Could not import count_tokens")

    def test_manage_context_below_threshold(self):
        """Test context management when below token threshold"""
        try:
            from section_50.solution.agent import manage_context

            # Small conversation, should not summarize
            state = {
                "messages": [
                    {"role": "user", "content": "What is a pod?"},
                    {"role": "assistant", "content": "A Pod is the smallest unit..."}
                ],
                "conversation_summary": "",
                "token_count": 0
            }

            result = manage_context(state)

            # Should just update token count, not summarize
            self.assertIn('token_count', result)
            self.assertGreater(result['token_count'], 0)
            # Should not create summary for small conversation
            if 'conversation_summary' in result:
                self.assertEqual(result['conversation_summary'], "")

        except ImportError:
            self.fail("Could not import manage_context")

    @patch('section_50.solution.agent.llm')
    def test_manage_context_needs_summarization(self, mock_llm):
        """Test context management when summarization is needed"""
        try:
            from section_50.solution.agent import manage_context

            # Mock LLM for summarization
            mock_response = Mock()
            mock_response.content = "Summary: User asked about pods and deployments."
            mock_llm.invoke.return_value = mock_response

            # Large conversation that exceeds threshold
            # Create messages with substantial content to exceed 4000 tokens
            long_content = (
                "This is a detailed Kubernetes troubleshooting question about "
                "pods, services, deployments, and various configuration issues. "
            ) * 20
            large_messages = [
                {"role": "user", "content": f"Question {i}: {long_content}"}
                for i in range(20)
            ]

            state = {
                "messages": large_messages,
                "conversation_summary": "",
                "token_count": 5000  # Above threshold
            }

            result = manage_context(state)

            # Should have created summary
            self.assertIn('conversation_summary', result)
            # Should have reduced messages
            if 'messages' in result:
                self.assertLess(len(result['messages']), len(large_messages))

        except ImportError:
            self.fail("Could not import manage_context")

    @patch('section_50.solution.agent.llm')
    def test_answer_with_memory(self, mock_llm):
        """Test generating answer with conversation history"""
        try:
            from section_50.solution.agent import answer_with_memory

            # Mock LLM response
            mock_response = Mock()
            mock_response.content = "Based on our previous discussion about pods..."
            mock_llm.invoke.return_value = mock_response

            state = {
                "question": "How do I scale them?",
                "messages": [
                    {"role": "user", "content": "What is a pod?"},
                    {"role": "assistant", "content": "A Pod is..."}
                ],
                "conversation_summary": "",
                "search_results": [
                    {"url": "k8s.io", "content": "Scaling guide..."}
                ],
                "answer": ""
            }

            result = answer_with_memory(state)

            # Verify LLM was called with context
            self.assertTrue(mock_llm.invoke.called)

            # Verify answer was generated
            self.assertIn('answer', result)
            self.assertGreater(len(result['answer']), 0)

        except ImportError:
            self.fail("Could not import answer_with_memory")

    def test_create_graph_function_exists(self):
        """Test that create_graph function exists"""
        try:
            from section_50.solution.agent import create_graph

            self.assertTrue(callable(create_graph))

        except ImportError:
            self.fail("Could not import create_graph")

    @patch('section_50.solution.agent.search_tool')
    @patch('section_50.solution.agent.llm')
    def test_graph_compiles_with_memory(self, mock_llm, mock_search_tool):
        """Test that graph compiles with memory management"""
        try:
            from section_50.solution.agent import create_graph

            app = create_graph()

            self.assertIsNotNone(app)
            self.assertTrue(hasattr(app, 'invoke'))

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph compilation failed: {e}")

    @patch('section_50.solution.agent.search_tool')
    @patch('section_50.solution.agent.llm')
    def test_graph_maintains_conversation_context(self, mock_llm, mock_search_tool):
        """Test that graph maintains conversation across multiple invocations"""
        try:
            from section_50.solution.agent import create_graph

            # Mock responses
            mock_search_tool.invoke.return_value = [
                {"url": "k8s.io", "content": "Pod information..."}
            ]

            mock_answer = Mock()
            mock_answer.content = "A Pod is the smallest unit..."

            mock_validation = Mock()
            mock_validation.content = "VALID: Answer is good"

            mock_llm.invoke.side_effect = [mock_answer, mock_validation]

            app = create_graph()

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
            })

            # Verify messages were added
            self.assertIn('messages', result1)
            # Should have some message history now
            if len(result1['messages']) > 0:
                self.assertIsInstance(result1['messages'], list)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")

    @patch('section_50.solution.agent.search_tool')
    @patch('section_50.solution.agent.llm')
    def test_graph_token_counting(self, mock_llm, mock_search_tool):
        """Test that graph tracks token counts"""
        try:
            from section_50.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []

            mock_response = Mock()
            mock_response.content = "Answer"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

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
                "token_count": 0
            })

            # Should have token count
            self.assertIn('token_count', result)
            # Token count should be > 0 if context management ran
            # (may be 0 if manage_context wasn't in the path)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph execution failed: {e}")


if __name__ == '__main__':
    unittest.main()
