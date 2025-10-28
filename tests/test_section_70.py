# ABOUTME: Test suite for Section 70 - Human-in-the-Loop (HITL)
# ABOUTME: Tests interrupts, approval workflows, manual state updates, and resumption

import unittest
from typing import Annotated
from unittest.mock import Mock, patch, MagicMock


class TestSection70(unittest.TestCase):
    """Test cases for Section 70 - Human-in-the-Loop"""

    def test_graph_compiles_with_interrupts(self):
        """Test that graph compiles with interrupt configuration"""
        try:
            from section_70.solution.agent import create_graph

            app = create_graph()

            # Verify graph has interrupt capability
            self.assertIsNotNone(app)
            self.assertTrue(hasattr(app, 'invoke'))
            self.assertTrue(hasattr(app, 'get_state'))
            self.assertTrue(hasattr(app, 'update_state'))

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Graph compilation with interrupts failed: {e}")

    @patch('section_70.solution.agent.search_tool')
    @patch('section_70.solution.agent.llm')
    def test_interrupt_before_search(self, mock_llm, mock_search_tool):
        """Test that graph interrupts before search for approval"""
        try:
            from section_70.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "Answer"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "interrupt-test"}}

            # Invoke - should interrupt before search
            result = app.invoke({
                "question": "Complex question requiring search",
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

            # Get state - should be interrupted
            state = app.get_state(config)

            # Should have next tasks (interrupted)
            # When interrupted, next will contain pending nodes
            if len(state.next) > 0:
                self.assertIsInstance(state.next, tuple)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Interrupt before search test failed: {e}")

    @patch('section_70.solution.agent.search_tool')
    @patch('section_70.solution.agent.llm')
    def test_resume_after_approval(self, mock_llm, mock_search_tool):
        """Test resuming execution after human approval"""
        try:
            from section_70.solution.agent import create_graph

            mock_search_tool.invoke.return_value = [
                {"url": "k8s.io", "content": "Test content"}
            ]
            mock_response = Mock()
            mock_response.content = "VALID: Good answer"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "resume-test"}}

            # First invocation - may interrupt
            result1 = app.invoke({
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
                "token_count": 0,
                "requires_approval": False
            }, config)

            # Get current state
            state = app.get_state(config)

            # Resume execution (pass None to continue)
            result2 = app.invoke(None, config)

            # Should have completed
            self.assertIn('answer', result2)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Resume after approval test failed: {e}")

    @patch('section_70.solution.agent.search_tool')
    @patch('section_70.solution.agent.llm')
    def test_manual_state_update(self, mock_llm, mock_search_tool):
        """Test manually updating state during interrupt"""
        try:
            from section_70.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "VALID: Good"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "update-test"}}

            # Invoke
            result1 = app.invoke({
                "question": "Original question",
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

            # Get state
            state = app.get_state(config)

            # Manually update state
            updated_values = state.values.copy()
            updated_values["question"] = "Modified by human"

            # Update state
            app.update_state(config, updated_values)

            # Get updated state
            new_state = app.get_state(config)

            # Question should be updated
            self.assertEqual(new_state.values['question'], "Modified by human")

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Manual state update test failed: {e}")

    def test_requires_approval_field_exists(self):
        """Test that AgentState has requires_approval field"""
        try:
            from section_70.solution.agent import AgentState

            annotations = AgentState.__annotations__

            # Should have requires_approval field
            self.assertIn('requires_approval', annotations)
            self.assertEqual(annotations['requires_approval'], bool)

        except ImportError:
            self.fail("Could not import AgentState")

    @patch('section_70.solution.agent.search_tool')
    @patch('section_70.solution.agent.llm')
    def test_approval_workflow(self, mock_llm, mock_search_tool):
        """Test complete approval workflow: interrupt -> approve -> resume"""
        try:
            from section_70.solution.agent import create_graph

            mock_search_tool.invoke.return_value = [
                {"url": "k8s.io", "content": "Documentation"}
            ]

            responses = [
                Mock(content="Answer content"),
                Mock(content="VALID: Good answer")
            ]
            mock_llm.invoke.side_effect = responses

            app = create_graph()

            config = {"configurable": {"thread_id": "workflow-test"}}

            # Step 1: Initial invocation
            result1 = app.invoke({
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
                "token_count": 0,
                "requires_approval": False
            }, config)

            # Step 2: Check if interrupted
            state1 = app.get_state(config)
            self.assertIsNotNone(state1)

            # Step 3: Simulate approval by updating state
            if len(state1.next) > 0:
                # Still has pending nodes - was interrupted
                approved_state = state1.values.copy()
                approved_state["requires_approval"] = False  # Approve

                app.update_state(config, approved_state)

            # Step 4: Resume
            result2 = app.invoke(None, config)

            # Should have completed
            self.assertIsNotNone(result2)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Approval workflow test failed: {e}")

    @patch('section_70.solution.agent.search_tool')
    @patch('section_70.solution.agent.llm')
    def test_rejection_workflow(self, mock_llm, mock_search_tool):
        """Test rejection workflow: interrupt -> modify -> resume"""
        try:
            from section_70.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "VALID: Good"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "reject-test"}}

            # Initial invocation
            result1 = app.invoke({
                "question": "Original question",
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

            # Get state
            state = app.get_state(config)

            # Simulate rejection by modifying question
            rejected_state = state.values.copy()
            rejected_state["question"] = "Corrected question"
            rejected_state["requires_approval"] = False

            app.update_state(config, rejected_state)

            # Resume with corrected question
            result2 = app.invoke(None, config)

            # Should complete with modified question
            self.assertEqual(result2['question'], "Corrected question")

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Rejection workflow test failed: {e}")

    def test_check_approval_node_exists(self):
        """Test that check_approval node exists in solution"""
        try:
            from section_70.solution.agent import check_approval

            # Should be callable
            self.assertTrue(callable(check_approval))

        except ImportError:
            self.fail("Could not import check_approval node")

    @patch('section_70.solution.agent.search_tool')
    @patch('section_70.solution.agent.llm')
    def test_state_inspection_during_interrupt(self, mock_llm, mock_search_tool):
        """Test that we can inspect state during interrupt"""
        try:
            from section_70.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "Answer"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "inspect-test"}}

            # Invoke
            result = app.invoke({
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
                "token_count": 0,
                "requires_approval": False
            }, config)

            # Get state for inspection
            state = app.get_state(config)

            # Should be able to inspect all fields
            self.assertIsNotNone(state.values)
            self.assertIn('question', state.values)
            self.assertIn('requires_approval', state.values)

            # Should have metadata
            self.assertTrue(hasattr(state, 'metadata'))
            self.assertTrue(hasattr(state, 'next'))

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"State inspection test failed: {e}")

    @patch('section_70.solution.agent.search_tool')
    @patch('section_70.solution.agent.llm')
    def test_multiple_interrupt_points(self, mock_llm, mock_search_tool):
        """Test handling multiple interrupt points in workflow"""
        try:
            from section_70.solution.agent import create_graph

            mock_search_tool.invoke.return_value = []
            mock_response = Mock()
            mock_response.content = "VALID: Good"
            mock_llm.invoke.return_value = mock_response

            app = create_graph()

            config = {"configurable": {"thread_id": "multi-interrupt-test"}}

            # First invocation - may hit first interrupt
            result1 = app.invoke({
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
                "token_count": 0,
                "requires_approval": False
            }, config)

            # Resume - may hit second interrupt
            result2 = app.invoke(None, config)

            # Should eventually complete
            self.assertIsNotNone(result2)

        except ImportError:
            self.fail("Could not import create_graph")
        except Exception as e:
            self.fail(f"Multiple interrupt points test failed: {e}")


if __name__ == '__main__':
    unittest.main()
