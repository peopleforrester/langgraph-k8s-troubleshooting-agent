# Testing Guide - LangGraph K8s Troubleshooting Agent

**Test Suite**: 80 tests across 7 sections
**Test Framework**: Python's built-in `unittest`
**Coverage**: All sections 20-80

---

## 📋 Overview

This repository includes comprehensive automated tests to verify your implementations. Each section (20-80) has its own test file that validates the key concepts and functionality you've built.

### Test Structure

```
tests/
├── README.md (this file)
├── test_section_20.py  - 10 tests (Foundation)
├── test_section_30.py  - 11 tests (Routing & Tools)
├── test_section_40.py  - 11 tests (State Management)
├── test_section_50.py  - 10 tests (Memory & Streaming)
├── test_section_60.py  - 10 tests (Persistence)
├── test_section_70.py  - 10 tests (Human-in-the-Loop)
└── test_section_80.py  - 18 tests (Production Ready)
```

**Total**: 80 comprehensive tests

---

## 🚀 Running Tests

### Run All Tests

```bash
# Using unittest (recommended)
python -m unittest discover -s tests -v

# Or with uv
uv run python -m unittest discover -s tests -v

# Using pytest (if installed)
pytest tests/ -v
```

**Expected output**:
```
test_agent_state_structure (test_section_20.TestSection20) ... ok
test_answer_k8s_question_pod (test_section_20.TestSection20) ... ok
...
----------------------------------------------------------------------
Ran 80 tests in 2.5s

OK
```

---

### Run Tests for a Specific Section

```bash
# Section 20 only
python -m unittest tests.test_section_20 -v

# Or with pytest
pytest tests/test_section_20.py -v
```

**When to use**:
- After completing a section
- While debugging a specific section
- To verify your implementation before moving forward

---

### Run a Single Test

```bash
# Run one specific test
python -m unittest tests.test_section_20.TestSection20.test_graph_compiles -v

# With pytest
pytest tests/test_section_20.py::TestSection20::test_graph_compiles -v
```

**When to use**:
- Debugging a specific failing test
- Verifying a particular feature works

---

### Run Tests Up To Current Section

```bash
# Test everything through Section 30
python -m unittest tests.test_section_20 tests.test_section_30 -v

# Or use pytest with keyword matching
pytest tests/ -k "section_20 or section_30" -v
```

**When to use**:
- Verify you haven't broken earlier sections
- Regression testing while working on later sections

---

## ✅ Success Criteria

### All Tests Should Pass

When you complete a section correctly, **ALL** its tests should pass:

```
----------------------------------------------------------------------
Ran 10 tests in 0.8s

OK
```

### What "Passing" Means

- ✅ Your code implements all required functionality
- ✅ State management works correctly
- ✅ Node functions return expected output
- ✅ Graph compiles without errors
- ✅ Integration between components works

---

## 🐛 Common Test Failures

### 1. ImportError: No module named 'section_XX'

**Error**:
```
ImportError: No module named 'section_20.solution.agent'
```

**Cause**: Test can't find your implementation file

**Fix**:
```bash
# Make sure you're in the project root directory
cd /path/to/langgraph-k8s-troubleshooting-agent

# Verify file exists
ls section_20/solution/agent.py

# Run tests from project root
python -m unittest tests.test_section_20 -v
```

---

### 2. AttributeError: Function Not Found

**Error**:
```
AttributeError: module 'section_20.solution.agent' has no attribute 'create_graph'
```

**Cause**: Required function not implemented

**Fix**:
- Check the TODO comments in `starter/agent.py`
- Implement the missing function
- Ensure function name matches exactly (case-sensitive)

**Example**:
```python
# Make sure function is defined
def create_graph():
    """Create and return the graph."""
    # ... implementation
    return graph.compile()
```

---

### 3. TypeError: Missing Required Field

**Error**:
```
TypeError: __init__() missing 1 required positional argument: 'question'
```

**Cause**: State schema incomplete or incorrect

**Fix**:
- Verify your `AgentState` TypedDict has all required fields
- Check field names match exactly
- Ensure you're using TypedDict correctly

**Example**:
```python
from typing import TypedDict

class AgentState(TypedDict):
    question: str    # Required field
    answer: str      # Required field
```

---

### 4. AssertionError: Expected vs Actual

**Error**:
```
AssertionError: 'pod' not in 'A Pod is a container.'
```

**Cause**: Your implementation returns different output than expected

**Fix**:
- Read the test to understand what's expected
- Check your logic matches the requirements
- Verify hardcoded responses include expected keywords

**Example Test**:
```python
def test_answer_k8s_question_pod(self):
    result = answer_k8s_question({"question": "What is a pod?"})
    self.assertIn("pod", result["answer"].lower())
```

Fix by ensuring "pod" appears in your answer.

---

### 5. Graph Compilation Errors

**Error**:
```
ValueError: Node 'answer' not found in graph
```

**Cause**: Graph structure doesn't match expected configuration

**Fix**:
- Verify all nodes are added: `graph.add_node("node_name", function)`
- Check all edges are correct: `graph.add_edge("from", "to")`
- Ensure node names match between edges and node definitions
- Make sure you compiled the graph: `graph.compile()`

---

## 📊 Understanding Test Output

### Verbose Output (-v flag)

```
test_agent_state_structure (test_section_20.TestSection20)
Test that AgentState has correct fields ... ok

test_graph_compiles (test_section_20.TestSection20)
Test that the graph compiles without errors ... ok
```

**Format**: `test_name (test_file.TestClass) description ... status`

### Status Indicators

- `ok` - Test passed ✅
- `FAIL` - Test failed ❌
- `ERROR` - Test encountered an error ⚠️
- `SKIP` - Test was skipped (s)

### Example Failure Output

```
FAIL: test_answer_k8s_question_pod (test_section_20.TestSection20)
Test answering a question about pods
----------------------------------------------------------------------
Traceback (most recent call last):
  File "tests/test_section_20.py", line 45, in test_answer_k8s_question_pod
    self.assertIn("pod", result["answer"].lower())
AssertionError: 'pod' not found in 'A container runs in Kubernetes.'
```

**How to read**:
1. **Test name**: `test_answer_k8s_question_pod`
2. **Description**: "Test answering a question about pods"
3. **Error location**: `line 45 in test_answer_k8s_question_pod`
4. **What failed**: `self.assertIn("pod", result["answer"].lower())`
5. **Why it failed**: 'pod' not found in output

---

## 🎯 Testing Best Practices

### 1. Test After Each Implementation Step

Don't wait until the end. Test incrementally:

```bash
# Implement AgentState
python -m unittest tests.test_section_20.TestSection20.test_agent_state_structure -v

# Implement answer_k8s_question
python -m unittest tests.test_section_20.TestSection20.test_answer_k8s_question_pod -v

# ... continue step by step
```

### 2. Read Test Code to Understand Requirements

Tests are documentation! Read them to understand what's expected:

```python
def test_graph_execution_pod_question(self):
    """Test full graph execution with a pod question."""
    result = app.invoke({"question": "What is a pod?"})

    # Verify result structure
    self.assertIn("answer", result)

    # Verify answer quality
    self.assertIn("pod", result["answer"].lower())
```

This tells you:
- Input format: `{"question": "What is a pod?"}`
- Expected output: Dictionary with "answer" key
- Content requirement: Answer should mention "pod"

### 3. Use Test Output to Debug

When a test fails, the error message tells you exactly what to fix:

```
AssertionError: Expected 'search' or 'direct' but got 'unknown'
```

This tells you your routing function is returning the wrong value.

### 4. Don't Modify Test Files

❌ **Don't do this**:
```python
# In test_section_20.py
def test_answer_k8s_question_pod(self):
    # self.assertIn("pod", result["answer"].lower())  # Commented out
    pass  # Made test always pass
```

✅ **Do this instead**:
- Fix your implementation to pass the test
- Tests validate your learning - changing them defeats the purpose

### 5. Run Full Test Suite Before Moving On

Before starting the next section:

```bash
# Verify current section passes
python -m unittest tests.test_section_30 -v

# Verify you didn't break earlier sections
python -m unittest tests.test_section_20 tests.test_section_30 -v
```

---

## 🔍 Test Coverage by Section

### Section 20: Foundation (10 tests)
- State structure validation
- Node function correctness
- Graph compilation
- Basic execution flow

### Section 30: Routing & Tools (11 tests)
- Extended state schema
- Routing logic
- Tool integration (search)
- Conditional edge behavior

### Section 40: State Management (11 tests)
- State reducers
- Validation loops
- Retry logic
- Graph cycles

### Section 50: Memory & Streaming (10 tests)
- Message history management
- Token counting
- Context management
- Multi-turn conversations

### Section 60: Persistence (10 tests)
- Checkpointing setup
- State persistence
- Multi-session support
- State recovery

### Section 70: Human-in-the-Loop (10 tests)
- Interrupt configuration
- Approval workflows
- State inspection
- Resume after interrupt

### Section 80: Production Ready (18 tests)
- Error handling
- Input validation
- Retry mechanisms
- Production safety

---

## 🚨 Troubleshooting

### Tests Won't Run

**Problem**: `python -m unittest` command not found

**Solution**:
```bash
# Make sure Python is installed
python --version

# Try python3 instead
python3 -m unittest discover -s tests -v

# Or use uv
uv run python -m unittest discover -s tests -v
```

---

### Import Errors

**Problem**: `ModuleNotFoundError: No module named 'langgraph'`

**Solution**:
```bash
# Install dependencies
pip install -r requirements.txt

# Or with uv
uv sync

# Verify installation
python -c "import langgraph; print('OK')"
```

---

### All Tests Fail

**Problem**: Every test fails with ImportError

**Solution**:
```bash
# Make sure you're in the project root
pwd  # Should end in: langgraph-k8s-troubleshooting-agent

# Check Python path
python -c "import sys; print(sys.path)"

# Run with explicit path
PYTHONPATH=. python -m unittest discover -s tests -v
```

---

### Slow Test Execution

**Problem**: Tests take a long time to run

**Causes**:
- Making real API calls (expensive and slow)
- Solution code calls LLMs without mocking

**Quick solution for development**:
```bash
# Run specific sections only
python -m unittest tests.test_section_20 -v

# Skip slow integration tests (if you add markers)
pytest tests/ -m "not slow" -v
```

---

## 💡 Tips for Success

### 1. Start with Starter Code
Each section has `starter/agent.py` with TODOs. Start there, not from scratch.

### 2. Compare with Solution
If stuck, compare your code with `solution/agent.py`:
```bash
# See differences
diff section_20/starter/agent.py section_20/solution/agent.py
```

### 3. Test One Thing at a Time
Don't implement everything then test. Test each function as you write it.

### 4. Use Git Branches
Save your progress:
```bash
# Before starting a section
git checkout -b section-30-attempt

# After passing tests
git add .
git commit -m "Complete Section 30"
```

### 5. Check Test File for Hints
Test files show exactly what's expected. Read them!

---

## 📚 Additional Resources

- **Section 10 README**: Setup and environment verification
- **Main README**: Course overview and structure
- **docs/troubleshooting.md**: Common issues and solutions
- **CONTRIBUTING.md**: How to report issues with tests

---

## 🎓 Testing Philosophy

Tests in this course serve multiple purposes:

1. **Validation**: Confirm your implementation is correct
2. **Documentation**: Show what's expected through examples
3. **Regression Prevention**: Ensure changes don't break existing functionality
4. **Learning Tool**: Understand requirements by reading tests

**Remember**: Tests are your friends! They guide you toward correct implementations and give immediate feedback.

---

## 🆘 Getting Help

If tests are failing and you're stuck:

1. **Read the test code** - Understand what it's checking
2. **Read error messages carefully** - They tell you what's wrong
3. **Compare with solution** - See the reference implementation
4. **Check the section README** - Review the concept explanations
5. **Run verification script**: `python scripts/verify_setup.py`
6. **Ask for help** - Open an issue on GitHub with:
   - Which test is failing
   - Error message
   - What you've tried
   - Your environment (Python version, OS)

---

**Happy Testing!** 🧪✅

Every test you pass is progress. Every test you fail is a learning opportunity. Keep going! 🚀
